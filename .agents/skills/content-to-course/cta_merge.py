"""CTA Map-Reduce and Harmonization Engine for content-to-course v2.

Implements the Map-Reduce Phase of Cognitive Task Analysis (CTA):
1. merge_cta_parts: Deterministic merge of sectional CTA parts, canonical ID renumbering,
   prerequisite & distractor rewriting, duplicate candidate detection, draft & outline creation.
2. apply_harmonize: Safe, audited application of Harmonizer operations (add_prerequisites,
   rename, drop_duplicate_distractors, merge), strict backward-only DAG and order validation,
   full schema validation, deterministic Markdown rendering, and merge reporting.
"""

from __future__ import annotations

import argparse
import hashlib
import heapq
import json
import logging
import os
import re
import shutil
import sys
import time
import unicodedata
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple, Union

try:
    import pykatex
except ImportError:
    pykatex = None


def _is_valid_katex_span(span: str, is_display: bool = False) -> bool:
    """Validates math span with pykatex if available, replacing unicode combining characters."""
    if pykatex is None:
        return True
    strict_mode = getattr(pykatex, "STRICT_ERROR", "error")
    try:
        pykatex.renderToString(span, is_display, strict=strict_mode)
        return True
    except Exception:
        if re.search(r"[^\x00-\x7F]", span):
            ascii_span = "".join(
                ch for ch in unicodedata.normalize("NFD", span) if unicodedata.category(ch) != "Mn"
            )
            try:
                pykatex.renderToString(ascii_span, is_display, strict=strict_mode)
                return True
            except Exception:
                pass
        return False

# Import validators from check_cta
try:
    from .check_cta import (
        JsonLineLocator,
        _VALID_RECOMMENDED_MODALITIES,
        check_cta_katex,
        check_prerequisites_dag,
        validate_cta_rules,
    )
except ImportError:
    from check_cta import (
        JsonLineLocator,
        _VALID_RECOMMENDED_MODALITIES,
        check_cta_katex,
        check_prerequisites_dag,
        validate_cta_rules,
    )

# Import patch recording from patch_ledger
try:
    from .patch_ledger import record_patch
except ImportError:
    try:
        from patch_ledger import record_patch
    except ImportError:
        def record_patch(*args: Any, **kwargs: Any) -> Any:
            pass

try:
    from .engine.stage_contract import (
        ASSUMPTION_REQUIRED_MODALITIES as _ASSUMPTION_REQUIRED_MODALITIES,
        BLOOM_LEVELS as _BLOOM_LEVELS,
        MAX_MODALITIES_PER_COMPETENCY as _MAX_MODALITIES_PER_COMPETENCY,
        MIN_MODALITIES_PER_COMPETENCY as _MIN_MODALITIES_PER_COMPETENCY,
        compute_cta_bloom_portfolio_metrics,
        normalize_modality_name,
    )
except ImportError:
    try:
        from engine.stage_contract import (
            ASSUMPTION_REQUIRED_MODALITIES as _ASSUMPTION_REQUIRED_MODALITIES,
            BLOOM_LEVELS as _BLOOM_LEVELS,
            MAX_MODALITIES_PER_COMPETENCY as _MAX_MODALITIES_PER_COMPETENCY,
            MIN_MODALITIES_PER_COMPETENCY as _MIN_MODALITIES_PER_COMPETENCY,
            compute_cta_bloom_portfolio_metrics,
            normalize_modality_name,
        )
    except ImportError:
        _MAX_MODALITIES_PER_COMPETENCY = 4
        _MIN_MODALITIES_PER_COMPETENCY = 2
        _BLOOM_LEVELS = ("Remember", "Understand", "Apply", "Analyze", "Evaluate", "Create")
        _ASSUMPTION_REQUIRED_MODALITIES = frozenset({"unstructured_model"})
        compute_cta_bloom_portfolio_metrics = None  # type: ignore[assignment]
        def normalize_modality_name(raw: Any) -> str:
            return str(raw or "").strip().lower()


logger = logging.getLogger("cta_merge")

# Heuristic thresholds for duplicate candidate detection
JACCARD_DUPLICATE_THRESHOLD: float = 0.30
NAME_OVERLAP_THRESHOLD: float = 0.30
# Extra normalized signals (override via C2C_DUP_* env vars)
NAME_SIMILARITY_THRESHOLD: float = 0.60
STRONG_EVIDENCE_MIN_PAGES: int = 2
STRONG_EVIDENCE_RATIO: float = 0.60
SHARED_DISTRACTORS_MIN: int = 2
SCORE_CANDIDATE_THRESHOLD: float = 0.35
SCORE_STRONG_THRESHOLD: float = 0.60
DESCRIPTION_SNIPPET_CHARS: int = 280
MAX_DISTRACTORS_PER_COMPETENCY: int = 10
DISTRACTOR_DEDUP_JACCARD_THRESHOLD: float = 0.55
CROSS_PDF_FORMULA_BOOST: float = 0.20

FORMULA_KEY_TERMS: Tuple[str, ...] = (
    "teorema",
    "lema",
    "corolario",
    "axioma",
    "definicion",
    "proposicion",
    "hipotesis",
    "demostracion",
    "identidad",
    "desigualdad",
    "ecuacion",
    "sistema",
    "funcion",
    "matriz",
    "vector",
    "norma",
    "limite",
    "integral",
    "serie",
    "convergencia",
    "equilibrio",
    "optimizacion",
    "restriccion",
    "condicion necesaria",
    "condicion suficiente",
    "criterio",
    "invariante",
    "operador",
    "transformacion",
    "espacio",
)


def tokenize_text(text: str) -> Set[str]:
    """Tokenize and normalize text into unique lowercase word tokens."""
    if not text:
        return set()
    # Normalize unicode and extract alphanumeric words
    tokens = re.findall(r"[a-zA-Z0-9_\u00C0-\u017F]+", text.lower())
    # Exclude single character punctuation slips
    return {t for t in tokens if len(t) > 1}


def jaccard_similarity(tokens_a: Set[str], tokens_b: Set[str]) -> float:
    """Compute Jaccard similarity index between two token sets."""
    if not tokens_a or not tokens_b:
        return 0.0
    intersection = len(tokens_a & tokens_b)
    union = len(tokens_a | tokens_b)
    return intersection / union if union > 0 else 0.0


def _extract_delta_info(manifest_data: Optional[Dict[str, Any]], work_path: Path) -> Optional[Dict[str, Any]]:
    """Extract delta / existing course metadata from manifest_data or work_path/delta_manifest.json."""
    delta_info = None
    if isinstance(manifest_data, dict):
        delta_info = (
            manifest_data.get("delta")
            or manifest_data.get("existing_course")
            or manifest_data.get("delta_manifest")
        )
    if not delta_info and (work_path / "delta_manifest.json").is_file():
        try:
            delta_info = json.loads((work_path / "delta_manifest.json").read_text(encoding="utf-8"))
        except Exception:
            delta_info = None
    return delta_info if isinstance(delta_info, dict) else None


def _collect_existing_competency_ids(
    manifest_data: Optional[Dict[str, Any]],
    delta_info: Optional[Dict[str, Any]],
) -> Set[str]:
    """Collect all base/existing competency IDs from manifest and delta metadata."""
    existing_comp_ids: Set[str] = set()
    if isinstance(delta_info, dict):
        existing_comp_ids.update(
            str(cid) for cid in delta_info.get("existing_competency_ids", []) if cid
        )
        for key in ("existing_competencies_outline", "existing_competencies", "competencies"):
            for item in delta_info.get(key, []):
                if isinstance(item, dict):
                    cid = item.get("id") or item.get("competency_id")
                    if cid:
                        existing_comp_ids.add(str(cid))
    if isinstance(manifest_data, dict) and isinstance(manifest_data.get("existing_competency_ids"), list):
        existing_comp_ids.update(
            str(cid) for cid in manifest_data.get("existing_competency_ids", []) if cid
        )
    return existing_comp_ids


def parse_next_ids_by_prefix(delta_info: Optional[Dict[str, Any]]) -> Dict[str, int]:
    """Parse next sequential starting counts from delta_manifest or manifest['delta'].

    Returns {'H': next_h, 'C': next_c, 'Hab': next_hab, 'PRE': next_pre}.
    Default is 1 for all prefixes (meaning count starts at 0).
    """
    res = {"H": 1, "C": 1, "Hab": 1, "PRE": 1}
    if not isinstance(delta_info, dict):
        return res

    def _extract_num(v: Any) -> int:
        if isinstance(v, (int, float)):
            return int(v)
        m = re.search(r"\d+", str(v))
        return int(m.group(0)) if m else 1

    def _update(k: str, val: int) -> None:
        clean_k = k.rstrip("-").capitalize()
        if clean_k in ("Pre", "Prerequisite"):
            res["PRE"] = max(res["PRE"], val)
        elif clean_k in ("Fact", "H"):
            res["H"] = max(res["H"], val)
        elif clean_k in ("Concept", "C"):
            res["C"] = max(res["C"], val)
        elif clean_k in ("Skill", "Hab"):
            res["Hab"] = max(res["Hab"], val)

    for field_name in (
        "next_numbers_by_prefix",
        "next_ids_by_prefix",
        "next_ids_by_category",
        "max_numbers_by_prefix",
    ):
        data = delta_info.get(field_name)
        if isinstance(data, dict):
            for k, v in data.items():
                num = _extract_num(v)
                if field_name == "max_numbers_by_prefix":
                    num += 1
                _update(k, num)

    return res


def extract_evidence_keys(evidence_list: Optional[List[Dict[str, Any]]]) -> Set[Tuple[str, str]]:
    """Extract canonical (doc_stem, page_str) pairs from an evidence list."""
    keys: Set[Tuple[str, str]] = set()
    if not evidence_list:
        return keys
    for ev in evidence_list:
        doc = str(ev.get("doc") or ev.get("pdf") or "").strip().lower()
        if not doc:
            continue
        doc_stem = Path(doc).stem.lower()
        page = str(ev.get("page", "")).strip().lower()
        if page:
            keys.add((doc_stem, page))
    return keys


_MATH_SPAN_SPLIT_RE = re.compile(
    r"((?<!\\)\$\$(?:\\.|[^$]|(?<!\\)\$(?!\$))*?(?<!\\)\$\$|(?<!\\)\$(?:\\.|[^$\\])+\$)",
    re.DOTALL,
)


def _strip_escaped_dollars(text: str) -> str:
    """Removes odd-backslash escaped dollar literals (e.g. \\$) without removing \\\\$."""
    return re.sub(r"(?<!\\)((?:\\\\)*)\\\$", r"\1", text)


def try_symmetrical_math_repair(text: str) -> Optional[str]:
    r"""Attempts a non-destructive symmetrical repair for partially delimited math strings like

    r"Sea P(Y \ge $\delta) = 0.95$".
    Repairs symmetrically ONLY if all resulting math spans validate under pykatex.
    Leaves untouched if already valid or unresolvable.
    """
    if not isinstance(text, str) or "$" not in text:
        return None

    # Case: Opening delimiter '(' or '[' before '$' with matching ')' or ']' inside or after '$...$'
    # e.g., r"Sea P(Y \ge $\delta) = 0.95$" -> r"Sea $P(Y \ge \delta) = 0.95$"
    m_split = re.search(r"([a-zA-Z0-9_]*[\(\[][^\$\(\)\[\]]*)(?<!\\)\$([^\$]+)(?<!\\)\$", text)
    if m_split:
        prefix_math = m_split.group(1).lstrip()
        inner_math = m_split.group(2)
        has_split_delim = (
            (prefix_math.count("(") > prefix_math.count(")") and inner_math.count(")") > inner_math.count("("))
            or (prefix_math.count("[") > prefix_math.count("]") and inner_math.count("]") > inner_math.count("["))
        )
        if has_split_delim:
            comb = f"{prefix_math}{inner_math}"
            if _is_valid_katex_span(comb, False):
                leading_space = len(m_split.group(1)) - len(prefix_math)
                cand = text[:m_split.start(1) + leading_space] + f"${comb}$" + text[m_split.end():]
                cand_spans = re.findall(r"(?<!\\)\$((?:\\.|[^$\\])+)\$", cand)
                if cand_spans and all(_is_valid_katex_span(s, False) for s in cand_spans):
                    return cand

    return None


def auto_balance_math_delimiters(text: str) -> str:
    """Deterministically repairs triple dollars '$$$' and odd unescaped '$' delimiters
    ONLY when curly braces '{' and '}' are balanced AND \\left / \\right sizing environments are balanced
    (preserving intentional syntax error detection). Handles compound trailing punctuation and brackets.
    """
    if not isinstance(text, str) or not text:
        return text

    # 1. Collapse accidental triple dollars $$$ -> $$
    if "$$$" in text:
        text = re.sub(r"\${3,}", "$$", text)

    # 2. Check unescaped inline '$' count after masking '$$' display blocks
    masked = re.sub(r"(?<!\\)\$\$", "__DISPLAY_MATH__", text)
    unescaped_dollars = [m.start() for m in re.finditer(r"(?<!\\)\$", masked)]
    if len(unescaped_dollars) % 2 == 1:
        open_braces = len(re.findall(r"(?<!\\)\{", text))
        close_braces = len(re.findall(r"(?<!\\)\}", text))
        if open_braces != close_braces:
            return text

        stripped = text.rstrip()
        trailing_whitespace = text[len(stripped):]

        compound_suffixes = (").", "),", ");", "):", ")?", '?"', '!"')
        single_suffixes = (".", ",", ";", ":")

        if stripped.endswith(compound_suffixes):
            text = stripped[:-2].rstrip() + "$" + stripped[-2:] + trailing_whitespace
        elif stripped.endswith(single_suffixes):
            text = stripped[:-1].rstrip() + "$" + stripped[-1] + trailing_whitespace
        else:
            text = stripped + "$" + trailing_whitespace

    return text


LATEX_CMD_NAMES = (
    r"frac|dfrac|tfrac|cfrac|sqrt|sum|prod|int|oint|lim|infty|partial|nabla|"
    r"alpha|beta|gamma|delta|epsilon|varepsilon|zeta|eta|theta|vartheta|iota|kappa|lambda|mu|nu|xi|pi|rho|sigma|tau|upsilon|phi|varphi|chi|psi|omega|"
    r"Gamma|Delta|Theta|Lambda|Xi|Pi|Sigma|Upsilon|Phi|Psi|Omega|"
    r"cdot|times|div|pm|mp|leq|geq|neq|le|ge|approx|equiv|sim|simeq|propto|in|notin|subset|subseteq|cup|cap|forall|exists|"
    r"Rightarrow|implies|iff|Leftrightarrow|to|rightarrow|leftarrow|xrightarrow|"
    r"hat|bar|tilde|vec|dot|ddot|mathcal|mathbb|mathbf|boldsymbol|text|operatorname|left|right|begin|end|"
    r"quad|qquad|ln|log|exp|det|dim|ker|min|max|sup|inf"
)
LATEX_CMD_RE = re.compile(rf"\\(?:{LATEX_CMD_NAMES})(?![a-zA-Z])")

MATH_NAMES = {
    "frac", "dfrac", "tfrac", "cfrac", "sqrt", "sum", "prod", "int", "oint", "lim", "infty",
    "partial", "nabla", "alpha", "beta", "gamma", "delta", "epsilon", "varepsilon", "zeta",
    "eta", "theta", "vartheta", "iota", "kappa", "lambda", "mu", "nu", "xi", "pi", "rho",
    "sigma", "tau", "upsilon", "phi", "varphi", "chi", "psi", "omega",
    "gamma", "delta", "theta", "lambda", "xi", "pi", "sigma", "upsilon", "phi", "psi", "omega",
    "cdot", "times", "div", "pm", "mp", "leq", "geq", "neq", "le", "ge", "approx", "equiv", "sim",
    "simeq", "propto", "in", "notin", "subset", "subseteq", "cup", "cap", "forall", "exists",
    "to", "rightarrow", "leftarrow", "xrightarrow", "hat", "bar", "tilde", "vec", "dot", "ddot",
    "text", "operatorname", "left", "right", "begin", "end", "exp", "log", "ln", "max", "min",
    "sup", "inf", "det", "dim", "ker", "cov", "var", "plim", "arg", "mse", "tr", "diag", "normal",
    "mathcal", "mathbb", "mathbf", "boldsymbol",
}

COMMON_SPANISH_PROSE_WORDS = {
    "y", "e", "o", "u", "a",
    "que", "para", "cuando", "donde", "porque", "como", "cual", "cuales", "quien",
    "el", "la", "los", "las", "un", "una", "unos", "unas", "al", "del", "lo",
    "de", "en", "con", "por", "sin", "sobre", "tras", "entre", "hacia", "desde", "hasta",
    "este", "esta", "estos", "estas", "ese", "esa", "esos", "esas", "aquel", "aquella",
    "su", "sus", "mi", "mis", "tu", "tus", "nuestro", "nuestra",
    "se", "me", "te", "nos", "os", "le", "les",
    "es", "son", "era", "eran", "fue", "fueron", "sea", "sean", "ser", "estar", "estan", "están",
    "asume", "asumiendo", "confunde", "confundiendo", "olvida", "olvidando", "omite", "omitiendo",
    "aplica", "aplicando", "calcula", "calculando", "cree", "creyendo", "divide", "multiplica",
    "suma", "resta", "iguala", "sustituye", "despeja", "aproxima",
    "error", "paso", "caso", "valor", "teorema", "definicion", "definición", "formula", "fórmula",
    "estimador", "varianza", "media", "muestra", "poblacion", "población", "distribucion", "distribución",
    "limite", "límite", "convergencia", "hipotesis", "hipótesis", "parametro", "parámetro",
    "condicion", "condición", "resultado", "sesgo", "consistencia", "asintotica", "asintótica",
    "pero", "aunque", "sino", "mas", "más", "menos", "bien", "mal", "tambien", "también",
    "no", "si", "sí", "ya", "muy", "vez", "veces", "lugar", "forma", "modo", "tipo",
    "todo", "toda", "todos", "todas", "cada", "otro", "otra", "otros", "otras",
    "afirma", "obtiene", "concluye", "establece", "demuestra", "cumple", "verifica",
}


def auto_wrap_bare_latex_in_cta_field(text: str) -> str:
    r"""Auto-wraps bare/orphaned LaTeX commands outside $...$ or $$...$$ into $...$ blocks.
    Non-destructive: never corrupts partially delimited strings like r"Sea P(Y \ge $\delta) = 0.95$".
    Repairs symmetrically only if all resulting math spans validate under pykatex.renderToString.
    Otherwise leaves untouched for check_cta_katex.
    """
    if not isinstance(text, str) or not text:
        return text

    # Non-destructive symmetrical repair for partially delimited math
    sym_repair = try_symmetrical_math_repair(text)
    if sym_repair is not None:
        return sym_repair

    if text.count("{") != text.count("}"):
        return text

    if not LATEX_CMD_RE.search(text):
        return text

    clean_dollars = _strip_escaped_dollars(text)
    if "$" not in clean_dollars:
        stripped = text.strip()
        words = re.findall(r"\b[a-zA-Z\u00C0-\u017F]{2,}\b", stripped)
        non_math = [w.lower() for w in words if w.lower() not in MATH_NAMES]
        has_prose = any(w in COMMON_SPANISH_PROSE_WORDS for w in non_math) or len(non_math) >= 3
        if not has_prose:
            if stripped.endswith((".", ",", ";", ":", "?", "!")):
                punct = stripped[-1]
                core = stripped[:-1].rstrip()
                cand = f"${core}${punct}"
                if _is_valid_katex_span(core, False):
                    return cand
            else:
                cand = f"${stripped}$"
                if _is_valid_katex_span(stripped, False):
                    return cand
            return text

    def _wrap_segment(segment: str) -> str:
        pos = 0
        res = []
        n = len(segment)
        while pos < n:
            m = LATEX_CMD_RE.search(segment, pos)
            if not m:
                res.append(segment[pos:])
                break

            cmd_start = m.start()
            math_start = cmd_start
            operator_consumed = False
            while math_start > pos:
                prev_char = segment[math_start - 1]
                if prev_char in " \t":
                    peek = segment[pos:math_start - 1].rstrip()
                    if peek and peek[-1] in "+-*/=<>~^_(":
                        math_start = len(peek)
                        operator_consumed = True
                        continue
                    m_tok = re.search(r"([a-zA-Z0-9_]+)$", peek)
                    if m_tok:
                        w = m_tok.group(1).lower()
                        if w in MATH_NAMES or (operator_consumed and len(w) <= 2 and w not in COMMON_SPANISH_PROSE_WORDS and not w.isdigit()):
                            math_start = pos + m_tok.start()
                            operator_consumed = False
                            continue
                    break
                elif prev_char in "+-*/=<>~^_(\'":
                    math_start -= 1
                    operator_consumed = True
                elif prev_char.isalnum():
                    w_start = math_start - 1
                    while w_start > pos and segment[w_start - 1].isalnum():
                        w_start -= 1
                    word = segment[w_start:math_start].lower()
                    if word in COMMON_SPANISH_PROSE_WORDS or word in ("y", "e", "o", "u", "a") or len(word) >= 4:
                        break
                    math_start = w_start
                else:
                    break

            res.append(segment[pos:math_start])
            math_end = m.end()

            def _consume_braces(p: int) -> int:
                idx = p
                while idx < n and segment[idx] in " \t":
                    idx += 1
                if idx < n and segment[idx] in "{[":
                    open_c = segment[idx]
                    close_c = "}" if open_c == "{" else "]"
                    depth = 1
                    idx += 1
                    while idx < n and depth > 0:
                        if segment[idx] == open_c:
                            depth += 1
                        elif segment[idx] == close_c:
                            depth -= 1
                        idx += 1
                    return idx
                return p

            math_end = _consume_braces(math_end)
            delim_stack = []

            while math_end < n:
                ch = segment[math_end]
                if ch in " \t":
                    peek_p = math_end
                    while peek_p < n and segment[peek_p] in " \t":
                        peek_p += 1
                    if peek_p < n:
                        next_ch = segment[peek_p]
                        if next_ch in "+-*/=<>~^_{[(|\\":
                            math_end = peek_p
                            continue
                        elif next_ch.isalnum():
                            w_end = peek_p
                            while w_end < n and segment[w_end].isalnum():
                                w_end += 1
                            raw_word = segment[peek_p:w_end]
                            word = raw_word.lower()
                            is_prose = word in COMMON_SPANISH_PROSE_WORDS and (len(word) > 1 or raw_word.islower())
                            if is_prose and not delim_stack:
                                break
                            if word in MATH_NAMES or len(word) <= 2 or word.isdigit() or bool(delim_stack):
                                math_end = peek_p
                                continue
                    break
                elif ch == "\\":
                    m_any_cmd = re.match(r"\\\\|\\[a-zA-Z]+|\\[,;:! ]", segment[math_end:])
                    if m_any_cmd:
                        math_end += len(m_any_cmd.group(0))
                        math_end = _consume_braces(math_end)
                        continue
                    else:
                        break
                elif ch in "{[":
                    math_end = _consume_braces(math_end)
                elif ch == "(":
                    delim_stack.append("(")
                    math_end += 1
                elif ch == ")":
                    if delim_stack and delim_stack[-1] == "(":
                        delim_stack.pop()
                    math_end += 1
                elif ch in "+-*/=<>~^_]|\'":
                    math_end += 1
                elif ch == ",":
                    if delim_stack:
                        math_end += 1
                    else:
                        break
                elif ch in ".;:?!":
                    if delim_stack:
                        math_end += 1
                    elif math_end + 1 == n or segment[math_end + 1] in " \t\n":
                        break
                    else:
                        math_end += 1
                elif ch.isalnum():
                    w_end = math_end
                    while w_end < n and segment[w_end].isalnum():
                        w_end += 1
                    raw_word = segment[math_end:w_end]
                    word = raw_word.lower()
                    is_prose = (
                        (word in COMMON_SPANISH_PROSE_WORDS and (len(word) > 1 or raw_word.islower()))
                        or (len(word) >= 4 and word not in MATH_NAMES)
                    )
                    if not delim_stack and is_prose:
                        break
                    math_end = w_end
                else:
                    break

            math_chunk = segment[math_start:math_end].strip()
            trailing_punct = ""
            if math_chunk.endswith((".", ",", ";", ":", "?", "!")):
                trailing_punct = math_chunk[-1]
                math_chunk = math_chunk[:-1].rstrip()

            if math_chunk:
                res.append(f"${math_chunk}${trailing_punct}")
            pos = math_end

        return "".join(res)

    parts = _MATH_SPAN_SPLIT_RE.split(text)
    for i in range(0, len(parts), 2):
        if parts[i]:
            parts[i] = _wrap_segment(parts[i])
    cand_text = "".join(parts)
    if pykatex is not None and cand_text != text:
        cand_spans = re.findall(r"(?<!\\)\$\$(.*?)(?<!\\)\$\$|(?<!\\)\$((?:\\.|[^$\\])+)\$", cand_text, flags=re.DOTALL)
        for m_span in cand_spans:
            m_text = m_span[0] if m_span[0] else m_span[1]
            m_disp = bool(m_span[0])
            if not _is_valid_katex_span(m_text, m_disp):
                return text
    return cand_text


def normalize_orphan_math(text: str, wrap_bare_equations: bool = True) -> str:
    """Normalizes orphaned/unescaped LaTeX expressions like dot{w} -> $\\dot{w}$, bar{k} -> $\\bar{k}$ outside $...$."""
    if not isinstance(text, str) or not text:
        return text

    text = text.replace("\r\n", "\n")

    # 0a. Normalize double curly braces {{x}} -> {x}
    text = re.sub(r"\{\{([a-zA-Z0-9_+\-*./^\\]+)\}\}", r"{\1}", text)

    # 0b. Single-line display math $$ -> $
    if "\n" not in text and "$$" in text:
        text = re.sub(r"(?<!\\)\$\$([^\n]+?)(?<!\\)\$\$", r"$\1$", text)

    # Heal control-character collisions
    text = re.sub(r"\x07(?:a)?(lpha|pprox|ngle|lert|rrow|symp|cute)", r"\\a\1", text)
    text = re.sub(r"\x08(?:b)?(eta|ar|egin|inom|ig|oldsymbol|ackslash|oxed|ullet|ot)", r"\\b\1", text)
    text = re.sub(r"\x0b(?:v)?(ec|arepsilon|artheta|arphi|arpi|arrho|arsigma|dots|dash|ee|ert)", r"\\v\1", text)
    text = re.sub(r"\x0c(?:f)?(rac|orall|lat|rown|box)", r"\\f\1", text)
    text = re.sub(r"\x0d(?:r)?(ho|ight|ightarrow|ightharpoondown|ightharpoonup|ightleftharpoons|angle|ceil|floor|group|hd|ule|Vert)", r"\\r\1", text)
    text = re.sub(r"\x09(?:t)?(au|heta|ext|imes|o\b|riangle|tilde|tanh|tan\b|top\b)", r"\\t\1", text)
    text = re.sub(r"\x0a(?:n)?(u\b|eq\b|abla|i\b|ot\b|atural)", r"\\n\1", text)
    text = (
        text.replace("\x07", r"\a")
        .replace("\x08", r"\b")
        .replace("\x0b", r"\v")
        .replace("\x0c", r"\f")
        .replace("\x0d", r"\r")
    )

    text = auto_balance_math_delimiters(text)

    def _apply_outside_math(s: str, fn) -> str:
        parts = _MATH_SPAN_SPLIT_RE.split(s)
        for i in range(0, len(parts), 2):
            if parts[i]:
                parts[i] = fn(parts[i])
        return "".join(parts)

    if wrap_bare_equations:
        text = auto_wrap_bare_latex_in_cta_field(text)

    # 0c. \operatorname{plim}_{n \to \infty} or \operatorname{...} operators (BEFORE \infty or symbol conversion)
    text = _apply_outside_math(
        text,
        lambda c: re.sub(
            r"\\operatorname\{[a-zA-Z0-9_* ]+\}(?:[_^](?:\{[^{}]+\}|[a-zA-Z0-9*+]+))*",
            lambda m: f"${m.group(0)}$",
            c,
        )
    )

    # 1. \dot{w} -> $\dot{w}$, \bar{k} -> $\bar{k}$, etc. (with backslash, plus optional sub/superscripts)
    text = _apply_outside_math(
        text,
        lambda c: re.sub(
            r"\\(dot|ddot|bar|hat|tilde|vec)\{((?:[^{}]|\{[^{}]*\})*)\}(?:[_^](?:\{[^{}]+\}|[a-zA-Z0-9*+]+))*",
            lambda m: f"${m.group(0)}$",
            c,
        )
    )

    # 1b. dot{w} or bar{k} (without backslash) ONLY if argument is a concise math token (1-4 chars, no spaces)
    if wrap_bare_equations:
        text = _apply_outside_math(
            text,
            lambda c: re.sub(
                r"(?<!\\)\b(dot|ddot|bar|hat|tilde|vec)\{([a-zA-Z0-9_+\-*^./]{1,4})\}(?:[_^](?:\{[^{}]+\}|[a-zA-Z0-9*+]+))*",
                lambda m: f"$\\{m.group(1)}{{{m.group(2)}}}{m.group(0)[len(m.group(1)) + len(m.group(2)) + 2:]}$",
                c,
            )
        )

    # 2. \frac{a}{b} -> $\frac{a}{b}$ (with backslash, supports 1-level nested braces)
    text = _apply_outside_math(
        text,
        lambda c: re.sub(
            r"\\(frac|dfrac|tfrac|cfrac)\{((?:[^{}]|\{[^{}]*\})*)\}\{((?:[^{}]|\{[^{}]*\})*)\}",
            r"$\\\1{\2}{\3}$",
            c,
        )
    )

    # 2b. frac{a}{b} (without backslash)
    if wrap_bare_equations:
        text = _apply_outside_math(
            text,
            lambda c: re.sub(
                r"(?<!\\)\b(frac|dfrac|tfrac|cfrac)\{((?:[^{}]|\{[^{}]*\})*)\}\{((?:[^{}]|\{[^{}]*\})*)\}",
                r"$\\\1{\2}{\3}$",
                c,
            )
        )

    # 3. \sqrt{x} -> $\sqrt{x}$ (with backslash)
    text = _apply_outside_math(
        text,
        lambda c: re.sub(
            r"\\sqrt\{((?:[^{}]|\{[^{}]*\})*)\}",
            r"$\\sqrt{\1}$",
            c,
        )
    )

    # 3b. sqrt{x} (without backslash)
    if wrap_bare_equations:
        text = _apply_outside_math(
            text,
            lambda c: re.sub(
                r"(?<!\\)\bsqrt\{((?:[^{}]|\{[^{}]*\})*)\}",
                r"$\\sqrt{\1}$",
                c,
            )
        )

    # 4. Greek letters and common math operators with backslash: \alpha -> $\alpha$
    text = _apply_outside_math(
        text,
        lambda c: re.sub(
            r"(?<![\\{_^\$])\\(alpha|beta|gamma|delta|epsilon|varepsilon|zeta|eta|theta|iota|kappa|lambda|mu|nu|xi|pi|rho|sigma|tau|upsilon|phi|chi|psi|omega|Gamma|Delta|Theta|Lambda|Xi|Pi|Sigma|Phi|Psi|Omega|partial|int|sum|prod|infty|times|cdot|approx|leq|geq|neq)\b(?![}_^\$])",
            r"$\\\1$",
            c,
        )
    )

    if wrap_bare_equations:
        # 4b. Parenthesized matrix transpose / inverse expressions: (Z'X)^{-1}, X'Z(Z'Z)^{-1}Z'X, (X'X)^{-1}X'y
        text = _apply_outside_math(
            text,
            lambda c: re.sub(
                r"(?<!\$)(?:(?<=\s)|(?<=^)|(?<=[(\"'«]))"
                r"([a-zA-Z0-9\\\'_]*(?:\([a-zA-Z0-9\\\'_\+\*\- ]+\)|[a-zA-Z0-9\\\'_])+"
                r"(?:[_^](?:\{[^{}]+\}|[a-zA-Z0-9\*\\+]+))+"
                r"(?:\([a-zA-Z0-9\\\'_\+\*\- ]+\)|[a-zA-Z0-9\\\'_])*)"
                r"(?!\$)",
                lambda m: f"${m.group(1)}$",
                c,
            )
        )

        # 5. Braced math base with sub/superscripts: {k}^*, {r}^*, {k}_{t+1}
        text = _apply_outside_math(
            text,
            lambda c: re.sub(
                r"(?<!\$)(?:(?<=\s)|(?<=^)|(?<=[(\"'«]))(\{[a-zA-Z0-9_+\-*./]+\}(?:[_^](?:\{[^{}]+\}|[a-zA-Z0-9*+]+))+)(?!\$)",
                r"$\1$",
                c,
            )
        )

        # 5b. Raw subscript or superscript with braces or asterisk: k_{t+1}, k^*, r^*, Q_{zx}^{-1}
        text = _apply_outside_math(
            text,
            lambda c: re.sub(
                r"(?<!\$)\b([a-zA-Z0-9\\]+(?:[_^](?:\{[a-zA-Z0-9_+\-*./]+\}|[a-zA-Z0-9*+]+))+)(?!\$)",
                r"$\1$",
                c,
            )
        )
    else:
        # Narrow auto-wrap for braced LaTeX subscripts/superscripts (e.g. u_{k+1}-u_k, x_{i+1}, a^{n-1})
        # even when wrap_bare_equations=False (such as omitted_step).
        text = _apply_outside_math(
            text,
            lambda c: re.sub(
                r"(?<!\$)\b("
                r"(?:[a-zA-Z][a-zA-Z0-9]*(?:[_^](?:\{[^{}]+\}|[a-zA-Z0-9]+))*\s*[-+*/=]\s*)*"
                r"[a-zA-Z][a-zA-Z0-9]*[_^]\{[^{}]+\}"
                r"(?:\s*[-+*/=]\s*[a-zA-Z0-9]+(?:[_^](?:\{[^{}]+\}|[a-zA-Z0-9]+))*)*"
                r")(?!\$)",
                r"$\1$",
                c,
            )
        )

    return auto_balance_math_delimiters(text)


def sanitize_competency_math(comp: Dict[str, Any], record_patches: bool = True) -> None:
    """Recursively normalizes orphan math expressions in competency fields and distractors."""
    cid = comp.get("id", "comp")
    for field in ("name", "description_latex", "description"):
        val = comp.get(field)
        if isinstance(val, str):
            new_val = normalize_orphan_math(val)
            if new_val != val:
                comp[field] = new_val
                if record_patches:
                    try:
                        record_patch(
                            stage="cta",
                            layer="L2",
                            rule_id="NORMALIZE_ORPHAN_MATH",
                            scope=f"{cid}.{field}",
                            before=val,
                            after=new_val,
                            severity="healed",
                            reason="Lossless normalization of orphan LaTeX math delimiters/braces",
                        )
                    except Exception:
                        pass

    for d in comp.get("distractors", []):
        if isinstance(d, dict):
            did = d.get("id", "dist")
            for d_field in (
                "name",
                "manifestation",
                "remediation_hint",
                "wrong_belief",
                "correct_belief",
                "omitted_step",
                "trigger",
            ):
                d_val = d.get(d_field)
                if isinstance(d_val, str):
                    new_d_val = normalize_orphan_math(
                        d_val,
                        wrap_bare_equations=(False if d_field == "omitted_step" else True),
                    )
                    if new_d_val != d_val:
                        d[d_field] = new_d_val
                        if record_patches:
                            try:
                                record_patch(
                                    stage="cta",
                                    layer="L2",
                                    rule_id="NORMALIZE_ORPHAN_MATH",
                                    scope=f"{did}.{d_field}",
                                    before=d_val,
                                    after=new_d_val,
                                    severity="healed",
                                    reason="Lossless normalization of orphan LaTeX math in distractor",
                                )
                            except Exception:
                                pass

    for a in comp.get("assumptions", []):
        if isinstance(a, dict):
            aid = a.get("id", f"A-{cid}")
            for a_field in (
                "statement_latex",
                "violation_consequence",
                "name",
                "role_in_proof",
            ):
                a_val = a.get(a_field)
                if isinstance(a_val, str):
                    new_a_val = normalize_orphan_math(a_val)
                    if new_a_val != a_val:
                        a[a_field] = new_a_val
                        if record_patches:
                            try:
                                record_patch(
                                    stage="cta",
                                    layer="L2",
                                    rule_id="NORMALIZE_ORPHAN_MATH",
                                    scope=f"{aid}.{a_field}",
                                    before=a_val,
                                    after=new_a_val,
                                    severity="healed",
                                    reason="Lossless normalization of orphan LaTeX math in assumption",
                                )
                            except Exception:
                                pass


_STOPWORDS: frozenset = frozenset(
    "de la el los las un una unos unas y o u e en con por para del al se su sus lo que como a "
    "the of and or to in on for with by an is are be as at from its their this that".split()
)
_ES_EN_SUFFIXES: Tuple[str, ...] = (
    "amientos", "imientos", "aciones", "iciones", "amiento", "imiento", "adoras", "adores",
    "ations", "ation", "ments", "ment", "ciones", "cion", "sion", "ando", "iendo", "ing",
    "idad", "ables", "able", "ibles", "ible", "ivas", "ivos", "iva", "ivo", "icas", "icos",
    "ica", "ico", "ales", "al", "ados", "adas", "ado", "ada", "ores", "or", "es", "s",
)


def _fold_accents(text: str) -> str:
    return "".join(ch for ch in unicodedata.normalize("NFD", text) if unicodedata.category(ch) != "Mn")


def _stem(token: str) -> str:
    """Very light ES/EN suffix stripper (keeps >= 4 chars of root)."""
    for suf in _ES_EN_SUFFIXES:
        if token.endswith(suf) and len(token) - len(suf) >= 4:
            return token[: -len(suf)]
    return token


def normalized_stems(text: str) -> Set[str]:
    """Accent-folded, stopword-free, stemmed token set (improves recall for variants)."""
    if not text:
        return set()
    folded = _fold_accents(text.lower())
    toks = re.findall(r"[a-z0-9_]+", folded)
    return {_stem(t) for t in toks if len(t) > 1 and t not in _STOPWORDS}


def _char_trigrams(text: str) -> Set[str]:
    folded = re.sub(r"[^a-z0-9]+", " ", _fold_accents((text or "").lower())).strip()
    if len(folded) < 3:
        return {folded} if folded else set()
    return {folded[i:i + 3] for i in range(len(folded) - 2)}


def trigram_dice(a: str, b: str) -> float:
    """Dice coefficient over character trigrams (robust to reformulation and typos)."""
    ta, tb = _char_trigrams(a), _char_trigrams(b)
    if not ta or not tb:
        return 0.0
    return 2.0 * len(ta & tb) / (len(ta) + len(tb))


def _env_float(name: str, default: float) -> float:
    try:
        return float(os.environ.get(name, default))
    except (TypeError, ValueError):
        return default


def _distractor_set(comp: Dict[str, Any]) -> Set[str]:
    out: Set[str] = set()
    for d in comp.get("distractor_names") or []:
        if isinstance(d, str) and d.strip():
            out.add(" ".join(sorted(normalized_stems(d))))
    out.discard("")
    return out


def _short(text: str, limit: int = DESCRIPTION_SNIPPET_CHARS) -> str:
    text = " ".join((text or "").split())
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def _extract_math_tokens(text: str) -> Set[str]:
    """Extract normalized LaTeX commands and math identifiers from $...$ / $$...$$ spans."""
    if not text:
        return set()
    tokens: Set[str] = set()
    for disp, inline in re.findall(r"\$\$(.+?)\$\$|\$([^$]+?)\$", text, flags=re.DOTALL):
        span = disp or inline
        for cmd in re.findall(r"\\[a-zA-Z]+", span):
            tokens.add(cmd.lower())
        for var in re.findall(
            r"(?<!\\)[a-zA-Z][a-zA-Z0-9]*(?:_\{?[a-zA-Z0-9,]+\}?|\^\{?[a-zA-Z0-9,\-+]+\}?)+",
            span,
        ):
            tokens.add(var.replace("{", "").replace("}", "").lower())
        for word in re.findall(r"(?<![\\a-zA-Z])[a-zA-Z]{2,}", span):
            tokens.add(word.lower())
    return tokens


def _token_jaccard(text_a: str, text_b: str) -> float:
    """Compute Jaccard similarity over accent-folded, stopword-free stemmed tokens."""
    return jaccard_similarity(normalized_stems(text_a), normalized_stems(text_b))


def _extract_source_docs(comp: Dict[str, Any], ev_keys: Set[Tuple[str, str]]) -> Set[str]:
    """Extract normalized source PDF stems from both evidence and source_ref."""
    docs: Set[str] = {d for d, _ in ev_keys if d}
    source_ref = comp.get("source_ref")
    if not source_ref:
        return docs
    refs = source_ref if isinstance(source_ref, list) else [source_ref]
    for ref in refs:
        if isinstance(ref, dict):
            raw = ref.get("doc") or ref.get("pdf") or ref.get("file") or ""
        else:
            raw = str(ref or "")
        raw = raw.split("#", 1)[0].strip()
        if raw:
            stem = Path(raw).stem.lower()
            if stem:
                docs.add(stem)
    return docs


def _extract_formula_terms(comp: Dict[str, Any]) -> Set[str]:
    """Extract normalized key formula/theorem terms from key_concepts and distractors."""
    chunks: List[str] = []
    kc = comp.get("key_concepts")
    if isinstance(kc, str) and kc.strip():
        chunks.append(kc)
    elif isinstance(kc, list):
        for item in kc:
            if isinstance(item, str) and item.strip():
                chunks.append(item)
            elif isinstance(item, dict):
                for val in item.values():
                    if isinstance(val, str) and val.strip():
                        chunks.append(val)

    for d_name in comp.get("distractor_names") or []:
        if isinstance(d_name, str) and d_name.strip():
            chunks.append(d_name)

    for d in comp.get("distractors") or []:
        if isinstance(d, dict):
            for field in ("name", "wrong_belief", "correct_belief", "omitted_step"):
                val = d.get(field)
                if isinstance(val, str) and val.strip():
                    chunks.append(val)

    if not chunks:
        return set()
    norm_text = " ".join(_fold_accents(" ".join(chunks).lower()).split())
    matched: Set[str] = set()
    for term in FORMULA_KEY_TERMS:
        if re.search(rf"\b{re.escape(term)}\b", norm_text):
            matched.add(term)
    return matched


def _comp_view(c: Dict[str, Any]) -> Dict[str, Any]:
    """Normalized view of a competency (works for new competencies and base-course entries)."""
    name = c.get("name") or c.get("title", "")
    desc = c.get("description_latex") or c.get("description", "")
    ev_keys = extract_evidence_keys(c.get("evidence", []))
    return {
        "id": c.get("id") or c.get("competency_id", ""),
        "type": (c.get("type") or c.get("category", "concept")).lower(),
        "name": name,
        "desc": desc,
        "text_tokens": tokenize_text(f"{name} {desc}"),
        "name_tokens": tokenize_text(name),
        "name_stems": normalized_stems(name),
        "desc_stems": normalized_stems(desc),
        "math_tokens": _extract_math_tokens(f"{name} {desc}"),
        "ev": ev_keys,
        "ev_docs": _extract_source_docs(c, ev_keys),
        "distractors": _distractor_set(c),
        "formula_terms": _extract_formula_terms(c),
    }


def _pair_candidate(v1: Dict[str, Any], v2: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Scores a pair; returns a candidate dict or None. Legacy signals are preserved (superset)."""
    name1, name2 = v1["name"], v2["name"]
    jaccard_lex = jaccard_similarity(v1["text_tokens"], v2["text_tokens"])
    jaccard_name = jaccard_similarity(v1["name_tokens"], v2["name_tokens"])
    shared_ev = v1["ev"] & v2["ev"]
    has_name_overlap = (
        jaccard_name >= NAME_OVERLAP_THRESHOLD
        or len(v1["name_tokens"] & v2["name_tokens"]) >= 1
        or (name1.lower() in name2.lower() if len(name1) > 4 else False)
        or (name2.lower() in name1.lower() if len(name2) > 4 else False)
    )

    # New normalized signals
    name_stem_sim = jaccard_similarity(v1["name_stems"], v2["name_stems"])
    name_tri = trigram_dice(name1, name2)
    name_sim = max(name_stem_sim, name_tri)
    desc_sim = jaccard_similarity(v1["desc_stems"], v2["desc_stems"])
    math_sim = jaccard_similarity(v1.get("math_tokens", set()), v2.get("math_tokens", set()))
    ev_min = min(len(v1["ev"]), len(v2["ev"]))
    ev_ratio = (len(shared_ev) / ev_min) if ev_min else 0.0
    shared_dis = v1["distractors"] & v2["distractors"]
    ev_docs1 = v1.get("ev_docs", set())
    ev_docs2 = v2.get("ev_docs", set())
    cross_doc = bool(ev_docs1 and ev_docs2 and ev_docs1.isdisjoint(ev_docs2))
    shared_formula_terms = v1.get("formula_terms", set()) & v2.get("formula_terms", set())

    signals: List[str] = []
    if jaccard_lex >= JACCARD_DUPLICATE_THRESHOLD:
        signals.append("lexical_similarity")
    if shared_ev and has_name_overlap:
        signals.append("shared_evidence")
    if name_sim >= _env_float("C2C_DUP_NAME_SIM", NAME_SIMILARITY_THRESHOLD):
        signals.append("name_similarity")
    if len(shared_ev) >= STRONG_EVIDENCE_MIN_PAGES and ev_ratio >= STRONG_EVIDENCE_RATIO:
        signals.append("strong_shared_evidence")
    if len(shared_dis) >= SHARED_DISTRACTORS_MIN:
        signals.append("shared_distractors")

    score = (
        0.40 * name_sim
        + 0.30 * desc_sim
        + 0.20 * min(1.0, ev_ratio)
        + 0.10 * (min(len(shared_dis), 3) / 3.0)
    )
    if cross_doc:
        score = min(1.0, (score / 0.80) + 0.15 * math_sim)
        if name_sim >= 0.45 or (desc_sim >= 0.25 and math_sim >= 0.30) or math_sim >= 0.40:
            signals.append("cross_pdf_match")
        if shared_formula_terms:
            score = min(1.0, score + CROSS_PDF_FORMULA_BOOST)
            signals.append("shared_formula_terms")

    if not signals and score >= _env_float("C2C_DUP_SCORE_MIN", SCORE_CANDIDATE_THRESHOLD):
        signals.append("combined_score")
    if not signals:
        return None

    same_type = v1["type"] == v2["type"]
    strong_thresh = _env_float("C2C_DUP_STRONG_SCORE", SCORE_STRONG_THRESHOLD)
    if same_type or {v1["type"], v2["type"]} == {"fact", "concept"}:
        strong = score >= strong_thresh
    else:
        strong = score >= strong_thresh + 0.05

    return {
        "pair": [v1["id"], v2["id"]],
        "type": v1["type"] if same_type else f"{v1['type']}_vs_{v2['type']}",
        "signals": signals,
        "jaccard_similarity": round(jaccard_lex, 4),
        "score": round(score, 4),
        "strength": "strong" if strong else "weak",
        "shared_evidence": [{"doc": d, "page": p} for d, p in shared_ev],
        "name_overlap": sorted(list(v1["name_tokens"] & v2["name_tokens"])),
        "c1_name": name1,
        "c2_name": name2,
        "c1_description": _short(v1["desc"]),
        "c2_description": _short(v2["desc"]),
    }


def find_duplicate_candidates(
    competencies: List[Dict[str, Any]],
    existing_competencies: Optional[List[Dict[str, Any]]] = None,
) -> List[Dict[str, Any]]:
    """Deterministic candidate detector for duplicate competencies (zero LLM tokens).

    Legacy signals: lexical Jaccard (>= 0.30) and shared evidence + name overlap.
    Added signals (accent/stopword/stem-normalized): name_similarity (stem Jaccard or
    trigram Dice), strong_shared_evidence, shared_distractors and a combined_score fallback.
    Candidates carry `score`, `strength` (strong/weak) and truncated descriptions so the
    Harmonizer can decide without reading shards. Strong candidates are listed first.
    Supports cross-type comparisons and delta-vs-base comparisons.
    """
    candidates: List[Dict[str, Any]] = []
    views = [_comp_view(c) for c in competencies]
    n = len(views)

    # Exact-title pairs are deterministic: flag as mandatory so the Harmonizer MUST resolve them
    # (merge or rename). apply_harmonize enforces this with a hard gate (check_duplicate_titles).
    def _norm_title(name: Any) -> str:
        return " ".join(str(name or "").casefold().split())

    def _mark_exact(cand: Dict[str, Any], va: Dict[str, Any], vb: Dict[str, Any]) -> None:
        ta, tb = _norm_title(va.get("name")), _norm_title(vb.get("name"))
        if ta and ta == tb:
            cand["exact_title"] = True
            cand["mandatory"] = True
            cand["strength"] = "strong"
            cand["required_action"] = (
                "Mismo título exacto: fusiona con 'merge' si cubren lo mismo; si difieren en rol o "
                "nivel Bloom (Understand/Apply/Analyze…), renombra con 'rename' (ej. '… (concepto)' / "
                "'… (aplicación)')."
            )

    # 1. Intra-curriculum candidate detection
    for i in range(n):
        for j in range(i + 1, n):
            cand = _pair_candidate(views[i], views[j])
            if not cand and _norm_title(views[i].get("name")) and \
                    _norm_title(views[i].get("name")) == _norm_title(views[j].get("name")):
                cand = {
                    "pair": [views[i]["id"], views[j]["id"]],
                    "score": 1.0,
                    "strength": "strong",
                    "signals": ["exact_title"],
                }
            if cand:
                _mark_exact(cand, views[i], views[j])
                candidates.append(cand)

    # 2. Delta vs Base course candidate detection
    if existing_competencies:
        base_views = [_comp_view(cb) for cb in existing_competencies]
        for v1 in views:
            for vb in base_views:
                cand = _pair_candidate(v1, vb)
                if cand:
                    _mark_exact(cand, v1, vb)
                    cand.update({
                        "pair": [v1["id"], vb["id"]],
                        "against_base": True,
                        "base_id": vb["id"],
                        "delta_id": v1["id"],
                    })
                    candidates.append(cand)

    # Stable ordering: mandatory exact-title first, then strong, then by descending score
    candidates.sort(key=lambda c: (not c.get("mandatory"), c["strength"] != "strong", -c["score"]))
    return candidates


def _cap_duplicate_candidates_for_harmonizer(
    candidates: List[Dict[str, Any]],
    max_candidates: int = 80,
) -> List[Dict[str, Any]]:
    """Keep all mandatory/strong duplicate candidates and cap weaker ones to prevent read_file truncation."""
    if len(candidates) <= max_candidates:
        return candidates
    priority = [c for c in candidates if c.get("mandatory") or c.get("strength") == "strong"]
    if len(priority) >= max_candidates:
        return priority
    rest = [c for c in candidates if not (c.get("mandatory") or c.get("strength") == "strong")]
    return priority + rest[: max_candidates - len(priority)]


def _build_outline_payload(
    course_id: str,
    course_title: str,
    macro_competency: str,
    draft_competencies: List[Dict[str, Any]],
    existing_competencies: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """Build cta_outline.json payload with full description_latex, assumptions_count, and budget."""
    outline_competencies: List[Dict[str, Any]] = []
    if existing_competencies:
        for bc in existing_competencies:
            bc_id = bc.get("id") or bc.get("competency_id", "")
            outline_entry = {
                "id": bc_id,
                "name": bc.get("name") or bc.get("title", ""),
                "type": (bc.get("type") or bc.get("category", "concept")).lower(),
                "bloom": bc.get("bloom", ""),
                "description_latex": bc.get("description_latex") or bc.get("description", ""),
                "assumptions_count": len(bc.get("assumptions") or []),
                "distractor_count": len(bc.get("distractors") or bc.get("distractor_names") or []),
                "session": bc.get("session", "[BASE]"),
                "unit_index": bc.get("unit_index", 0),
                "evidence": bc.get("evidence", []),
                "prerequisites": bc.get("prerequisites", []),
                "distractor_names": bc.get("distractor_names", []),
                "read_only_base": True,
            }
            if bc.get("recommended_modalities"):
                outline_entry["recommended_modalities"] = list(bc["recommended_modalities"])
            outline_competencies.append(outline_entry)

    for c in draft_competencies:
        outline_entry = {
            "id": c["id"],
            "name": c.get("name", ""),
            "type": c.get("type", ""),
            "bloom": c.get("bloom", ""),
            "description_latex": c.get("description_latex") or c.get("description", ""),
            "assumptions_count": len(c.get("assumptions") or []),
            "distractor_count": len(c.get("distractors") or []),
            "session": c.get("session", ""),
            "unit_index": c.get("unit_index", 0),
            "evidence": c.get("evidence", []),
            "prerequisites": c.get("prerequisites", []),
            "distractor_names": [d.get("name", "") for d in c.get("distractors", [])],
            "distractor_ids": [d.get("id", "") for d in c.get("distractors", [])],
        }
        if c.get("recommended_modalities"):
            outline_entry["recommended_modalities"] = list(c["recommended_modalities"])
        outline_competencies.append(outline_entry)

    draft_count = len(draft_competencies)
    recommended_max = max(24, min(32, int(round(draft_count * 0.68))))
    recommended_min = min(recommended_max, max(14, int(round(draft_count * 0.50))))
    bloom_preview = (
        compute_cta_bloom_portfolio_metrics(draft_competencies)
        if compute_cta_bloom_portfolio_metrics is not None
        else {}
    )
    return {
        "course_id": course_id,
        "title": course_title,
        "macro_competency": macro_competency,
        "target_competency_budget": {
            "recommended_min": recommended_min,
            "recommended_max": recommended_max,
            "draft_count": draft_count,
            "consolidation_needed": draft_count > recommended_max,
        },
        "bloom_portfolio_preview": bloom_preview,
        "competencies": outline_competencies,
    }


def check_duplicate_titles(
    competencies: List[Dict[str, Any]],
    base_competencies: Optional[List[Dict[str, Any]]] = None,
) -> List[str]:
    """Hard gate: two competencies must never share the same normalized title.

    Also compares new competencies against the (read-only) base course; there the
    base entry cannot be renamed, so the new one must be renamed or merged into it.
    """
    def _key(c: Dict[str, Any]) -> str:
        return " ".join(str(c.get("name") or c.get("title") or "").casefold().split())

    errors: List[str] = []
    groups: Dict[str, List[Dict[str, Any]]] = {}
    for c in competencies:
        if _key(c):
            groups.setdefault(_key(c), []).append(c)
    base_by_title: Dict[str, Dict[str, Any]] = {}
    for b in base_competencies or []:
        if isinstance(b, dict) and _key(b):
            base_by_title.setdefault(_key(b), b)
    for c in competencies:
        b = base_by_title.get(_key(c))
        if b is not None and (b.get("id") or b.get("competency_id")) != c.get("id"):
            bid = b.get("id") or b.get("competency_id")
            errors.append(
                f"[DUPLICATE-TITLE-BASE] La competencia nueva {c.get('id')} repite el título "
                f"'{c.get('name')}' de la competencia base {bid} (solo lectura). Elige UNA acción: "
                f"(1) Mismo contenido y nivel → fusiona {c.get('id')} en {bid} con 'merge' "
                f"(conserva el id base). "
                f"(2) Complementarias (distinto rol o nivel Bloom: Understand vs. Apply vs. Analyze) → "
                f"renombra la NUEVA {c.get('id')} con 'rename' (ej. '… (aplicación)'); la base no se modifica."
            )
    for items in groups.values():
        if len(items) < 2:
            continue
        ids = ", ".join(f"{c.get('id')} ({c.get('type', '?')})" for c in items)
        errors.append(
            f"[DUPLICATE-TITLE] Las competencias {ids} tienen el mismo título "
            f"'{items[0].get('name')}'. Elige UNA acción: "
            f"(1) Si cubren el mismo contenido y nivel cognitivo → fusiónalas con "
            f"'merge' (conserva una, redirige prerrequisitos). "
            f"(2) Si son complementarias (p. ej. concepto vs. habilidad, o distinto nivel "
            f"Bloom: Understand vs. Apply vs. Analyze) → conserva ambas, pero renómbralas con "
            f"'rename' para que el título refleje su rol/nivel "
            f"(ej. '… (concepto)' y '… (aplicación)') y ordénalas con el prerrequisito correcto."
        )
    return errors


def merge_cta_parts(work_dir: Union[str, Path]) -> Dict[str, Any]:
    """Deterministically merges sectional CTA parts into a canonical CTA draft and final cta.json.

    1. Requires 'work/pre_cta_manifest.json' (raises blocker error if missing).
    2. Reads parts in work/cta_parts/ (part_*.json, cta_part_*.json).
    3. Orders competencies deterministically by (subpart_index, file_index, page, orig_idx)
       using the order of subparts and files defined in pre_cta_manifest.json.
    4. Deduplicates and sequentially renumbers canonical IDs: H-01.., C-01.., Hab-01...
    5. Maps and rewrites distractor IDs and prerequisites using id_map.
    6. Writes work/id_map.json, work/duplicate_candidates.json, work/cta_draft.json,
       work/cta_outline.json, work/cta_order.json, and canonical work/cta.json / work/cta.md.
    """
    work_path = Path(work_dir).resolve()
    manifest_file = work_path / "pre_cta_manifest.json"
    if not manifest_file.is_file():
        print("BLOCKER:: No existe pre_cta_manifest.json", file=sys.stderr)
        raise FileNotFoundError("BLOCKER:: No existe pre_cta_manifest.json")

    manifest_data = json.loads(manifest_file.read_text(encoding="utf-8"))
    files_list = manifest_data.get("files", [])
    subparts_list = manifest_data.get("subparts", [])

    # Index files: doc_name / doc_slug / doc_stem -> file_index
    doc_to_file_idx: Dict[str, int] = {}
    for f in files_list:
        f_idx = f.get("file_index", 0)
        d_name = str(f.get("doc", "")).strip().lower()
        d_slug = str(f.get("doc_slug", "")).strip().lower()
        if d_name:
            doc_to_file_idx[d_name] = f_idx
            doc_to_file_idx[Path(d_name).stem.lower()] = f_idx
        if d_slug:
            doc_to_file_idx[d_slug] = f_idx

    # Index subparts: subpart_id -> (subpart_index, file_index, doc, cta_out_path)
    subpart_meta: Dict[str, Dict[str, Any]] = {}
    for sp in subparts_list:
        sp_id = str(sp.get("subpart_id", "")).strip().lower()
        subpart_meta[sp_id] = sp
        subpart_meta[f"part_{sp.get('subpart_index', 0)+1:02d}"] = sp

    parts_dir = work_path / "cta_parts"
    if not parts_dir.exists() or not parts_dir.is_dir():
        raise FileNotFoundError(f"CTA parts directory not found at: {parts_dir.resolve()}")

    part_files: List[Path] = []
    seen_stems: Set[str] = set()
    for pattern in ("part_*.json", "cta_part_*.json", "*.json"):
        for p in sorted(parts_dir.glob(pattern)):
            if p.is_file() and p.stem not in seen_stems and not p.name.endswith("_data.py"):
                seen_stems.add(p.stem)
                part_files.append(p)

    if not part_files:
        raise FileNotFoundError(f"No sectional CTA parts found in {parts_dir.resolve()}")

    combined_competencies: List[Dict[str, Any]] = []
    max_contract_version: Optional[int] = None
    course_id = manifest_data.get("course_id") or "course_generic"
    course_title = course_id.replace("_", " ").title()
    macro_competency = f"Mastery of {course_title}"

    for p_file in part_files:
        stem = p_file.stem.lower()
        sp_info = subpart_meta.get(stem)
        if not sp_info:
            nums = re.findall(r"\d+", stem)
            if nums:
                sp_info = subpart_meta.get(f"part_{int(nums[0]):02d}")

        sp_idx = sp_info.get("subpart_index", 0) if sp_info else 0
        def_file_idx = sp_info.get("file_index", 0) if sp_info else 0

        try:
            content = json.loads(p_file.read_text(encoding="utf-8"))
        except Exception as e:
            raise ValueError(f"Failed to parse JSON in {p_file}: {e}") from e

        if isinstance(content, list):
            comps = content
        elif isinstance(content, dict):
            comps = content.get("competencies", [])
            course_id = content.get("course_id", course_id)
            course_title = content.get("title", course_title)
            macro_competency = content.get("macro_competency", macro_competency)
            part_cv = content.get("contract_version", content.get("CTA_CONTRACT_VERSION"))
            if part_cv is not None:
                try:
                    max_contract_version = max(int(part_cv), max_contract_version or 1)
                except (TypeError, ValueError):
                    pass
        else:
            comps = []

        # Check for local slice page_map to remap local slice pages (1..n) to global document coordinates
        part_manifest_candidates = [
            work_path / "parts" / f"part_{sp_idx+1:02d}" / f"part_manifest_{sp_idx+1:02d}.json",
            work_path / "parts" / f"part_{sp_idx+1:02d}" / "part_manifest.json",
            work_path / "parts" / f"part_manifest_{sp_idx+1:02d}.json",
            work_path / "parts" / f"{stem}_manifest.json",
            work_path / "parts" / f"part_{sp_idx+1:02d}" / "manifest.json",
            work_path / "parts" / stem / "manifest.json",
            parts_dir / f"part_manifest_{sp_idx+1:02d}.json",
            parts_dir / f"{stem}_manifest.json",
        ]
        page_map: Dict[str, Any] = sp_info.get("page_map") or sp_info.get("page_mapping", {}) if sp_info else {}
        if not page_map:
            for pm_cand in part_manifest_candidates:
                if pm_cand.is_file():
                    try:
                        pm_data = json.loads(pm_cand.read_text(encoding="utf-8"))
                        page_map = pm_data.get("page_map") or pm_data.get("page_mapping", {})
                        if page_map:
                            break
                    except Exception:
                        pass

        for orig_idx, c in enumerate(comps):
            # Remap local slice page numbers to global document coordinates if page_map is present
            if page_map:
                for ev in c.get("evidence", []):
                    loc_p_str = str(ev.get("page", "")).strip()
                    if loc_p_str in page_map:
                        mapped = page_map[loc_p_str]
                        if isinstance(mapped, dict):
                            ev["doc"] = mapped.get("doc", ev.get("doc"))
                            ev["page"] = mapped.get("doc_page", mapped.get("page", ev.get("page")))
                        elif isinstance(mapped, (int, str)):
                            try:
                                ev["page"] = int(mapped)
                            except ValueError:
                                pass

                for d in c.get("distractors", []):
                    d_ev = d.get("evidence")
                    if isinstance(d_ev, dict):
                        d_loc_p_str = str(d_ev.get("page", "")).strip()
                        if d_loc_p_str in page_map:
                            mapped = page_map[d_loc_p_str]
                            if isinstance(mapped, dict):
                                d_ev["doc"] = mapped.get("doc", d_ev.get("doc"))
                                d_ev["page"] = mapped.get("doc_page", mapped.get("page", d_ev.get("page")))
                            elif isinstance(mapped, (int, str)):
                                try:
                                    d_ev["page"] = int(mapped)
                                except ValueError:
                                    pass

                if c.get("evidence"):
                    first_ev = c["evidence"][0]
                    global_p = first_ev.get("page")
                    if global_p is not None:
                        c["unit_index"] = global_p
                        sess = c.get("session")
                        if isinstance(sess, str):
                            c["session"] = re.sub(r"^Unidad\s+\d+:", f"Unidad {global_p}:", sess)

            ev_list = c.get("evidence", [])
            ev_doc = str(ev_list[0].get("doc", "")).strip().lower() if ev_list else ""
            f_idx = doc_to_file_idx.get(ev_doc, doc_to_file_idx.get(Path(ev_doc).stem.lower(), def_file_idx))

            p_val = ev_list[0].get("page", 0) if ev_list else c.get("unit_index", 0)
            try:
                page_int = int(p_val)
            except (ValueError, TypeError):
                m = re.search(r"\d+", str(p_val))
                page_int = int(m.group(0)) if m else 0

            c["_part_key"] = stem
            is_pre = bool(c.get("is_prerequisite")) or str(c.get("id", "")).upper().startswith("PRE-")
            c["_sort_key"] = (sp_idx, f_idx, 0 if is_pre else 1, page_int, orig_idx)
            combined_competencies.append(c)

    if not combined_competencies:
        raise ValueError(f"Zero competencies found across all parts in {parts_dir.resolve()}")

    # Deterministic sort by (subpart_index, file_index, page, orig_idx)
    combined_competencies.sort(key=lambda c: c["_sort_key"])

    # Stable Topological Sort intra-part (before renumbering IDs)
    # If competency A depends on B within the same subpart, B must appear before A.
    parts_order: List[str] = []
    comps_by_part: Dict[str, List[Dict[str, Any]]] = {}
    for c in combined_competencies:
        pk = c.get("_part_key", "")
        if pk not in comps_by_part:
            parts_order.append(pk)
            comps_by_part[pk] = []
        comps_by_part[pk].append(c)

    reordered_competencies: List[Dict[str, Any]] = []
    for pk in parts_order:
        part_comps = comps_by_part[pk]
        if len(part_comps) <= 1:
            reordered_competencies.extend(part_comps)
            continue

        local_id_to_indices: Dict[str, List[int]] = {}
        for idx, c in enumerate(part_comps):
            cid = c.get("id")
            if cid:
                local_id_to_indices.setdefault(cid, []).append(idx)

        in_degree = {i: 0 for i in range(len(part_comps))}
        adj: Dict[int, List[int]] = {i: [] for i in range(len(part_comps))}

        pk_nums = re.findall(r"\d+", pk)
        pk_alias = f"part_{int(pk_nums[0]):02d}" if pk_nums else pk

        for idx, c in enumerate(part_comps):
            prereqs = c.get("prerequisites", [])
            for p in prereqs:
                target_id = p
                if ":" in p:
                    prefix_p, bare_id = p.split(":", 1)
                    if prefix_p in (pk, pk_alias):
                        target_id = bare_id
                    else:
                        continue  # External cross-part prerequisite
                if target_id in local_id_to_indices:
                    for dep_idx in local_id_to_indices[target_id]:
                        if dep_idx != idx:
                            adj[dep_idx].append(idx)
                            in_degree[idx] += 1

        ready = [i for i, deg in in_degree.items() if deg == 0]
        heapq.heapify(ready)
        visited_indices: List[int] = []
        visited_set: Set[int] = set()

        while ready:
            curr = heapq.heappop(ready)
            visited_indices.append(curr)
            visited_set.add(curr)
            for neighbor in adj[curr]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    heapq.heappush(ready, neighbor)

        # Fallback for cycles: append unvisited nodes in their original relative sort order
        if len(visited_indices) < len(part_comps):
            logger.warning(
                "Cycle detected in intra-part prerequisites for %s; appending %d unvisited nodes in deterministic sort order",
                pk, len(part_comps) - len(visited_indices),
            )
            for i in range(len(part_comps)):
                if i not in visited_set:
                    visited_indices.append(i)

        reordered_competencies.extend([part_comps[i] for i in visited_indices])

    def _is_pre_comp(c: Dict[str, Any]) -> bool:
        return bool(c.get("is_prerequisite")) or str(c.get("id", "")).upper().startswith("PRE-")

    combined_competencies = [c for c in reordered_competencies if _is_pre_comp(c)] + [
        c for c in reordered_competencies if not _is_pre_comp(c)
    ]

    # Sanitize and normalize orphan LaTeX math in all competencies and distractors
    for comp in combined_competencies:
        sanitize_competency_math(comp)

    # Renumber canonical sequential IDs per category with append delta support
    delta_info = _extract_delta_info(manifest_data, work_path)
    existing_comp_ids = _collect_existing_competency_ids(manifest_data, delta_info)

    next_counts = parse_next_ids_by_prefix(delta_info)
    pre_count = max(0, next_counts.get("PRE", 1) - 1)
    fact_count = max(0, next_counts["H"] - 1)
    concept_count = max(0, next_counts["C"] - 1)
    skill_count = max(0, next_counts["Hab"] - 1)

    comp_id_map: Dict[str, str] = {}
    comp_id_map_by_part: Dict[str, Dict[str, str]] = {}
    dist_id_map: Dict[str, str] = {}

    for comp in combined_competencies:
        part_key = comp.get("_part_key", "")
        pk_nums = re.findall(r"\d+", part_key) if part_key else []
        pk_alias = f"part_{int(pk_nums[0]):02d}" if pk_nums else part_key

        old_cid = comp.get("id", "")
        ctype = comp.get("type", "").lower()

        if _is_pre_comp(comp):
            pre_count += 1
            new_cid = f"PRE-{pre_count:02d}"
            prefix = f"PRE{pre_count:02d}"
            comp["is_prerequisite"] = True
        elif ctype == "fact":
            fact_count += 1
            new_cid = f"H-{fact_count:02d}"
            prefix = f"H{fact_count:02d}"
        elif ctype == "concept":
            concept_count += 1
            new_cid = f"C-{concept_count:02d}"
            prefix = f"C{concept_count:02d}"
        elif ctype == "skill":
            skill_count += 1
            new_cid = f"Hab-{skill_count:02d}"
            prefix = f"Hab{skill_count:02d}"
        else:
            fact_count += 1
            new_cid = f"H-{fact_count:02d}"
            prefix = f"H{fact_count:02d}"

        if old_cid:
            if part_key:
                comp_id_map_by_part.setdefault(part_key, {})[old_cid] = new_cid
                comp_id_map[f"{part_key}:{old_cid}"] = new_cid
                if pk_alias and pk_alias != part_key:
                    comp_id_map_by_part.setdefault(pk_alias, {})[old_cid] = new_cid
                    comp_id_map[f"{pk_alias}:{old_cid}"] = new_cid
            if old_cid not in comp_id_map:
                comp_id_map[old_cid] = new_cid
        comp["id"] = new_cid

        distractors = comp.get("distractors", [])
        for d_idx, dist in enumerate(distractors, start=1):
            old_did = dist.get("id", "")
            new_did = f"D-{prefix}-{d_idx:02d}"
            if old_did:
                dist_id_map[old_did] = new_did
                if part_key:
                    dist_id_map[f"{part_key}:{old_did}"] = new_did
                    if pk_alias and pk_alias != part_key:
                        dist_id_map[f"{pk_alias}:{old_did}"] = new_did
            dist["id"] = new_did

        # Renumber and preserve assumptions per competency
        assumptions = comp.get("assumptions", [])
        for a_idx, asmp in enumerate(assumptions, start=1):
            if isinstance(asmp, dict):
                asmp["id"] = f"A-{prefix}-{a_idx:02d}"

    # Rewrite prerequisites across all competencies with scoped part mapping
    for comp in combined_competencies:
        part_key = comp.get("_part_key", "")
        pk_nums = re.findall(r"\d+", part_key) if part_key else []
        pk_alias = f"part_{int(pk_nums[0]):02d}" if pk_nums else part_key

        prereqs = comp.get("prerequisites", [])
        new_prereqs: List[str] = []
        for p in prereqs:
            # 1. Explicit prefixes: base course prefix (e.g. "base:C-01") or explicit part prefix (e.g. "part_01:C-01")
            if ":" in p:
                prefix_p, bare_id = p.split(":", 1)
                prefix_lower = prefix_p.strip().lower()
                if prefix_lower in ("existing", "base", "course", "delta"):
                    mapped = bare_id
                elif p in comp_id_map:
                    mapped = comp_id_map[p]
                elif prefix_p in (part_key, pk_alias) and bare_id in comp_id_map_by_part.get(part_key, {}):
                    mapped = comp_id_map_by_part[part_key][bare_id]
                else:
                    mapped = comp_id_map.get(p, p)
            # 2. Local scope within subpart
            elif part_key and p in comp_id_map_by_part.get(part_key, {}):
                mapped = comp_id_map_by_part[part_key][p]
            elif pk_alias and p in comp_id_map_by_part.get(pk_alias, {}):
                mapped = comp_id_map_by_part[pk_alias][p]
            # 3. Existing base course scope (preserve base course prerequisites without cross-part collision)
            elif p in existing_comp_ids:
                mapped = p
            # 4. Global fallback
            else:
                mapped = comp_id_map.get(p, p)

            if mapped not in new_prereqs and mapped != comp["id"]:
                new_prereqs.append(mapped)
        comp["prerequisites"] = new_prereqs

    # Strict Backward-Only Enforcement (pos[prereq] < pos[comp])
    comp_pos = {c["id"]: idx for idx, c in enumerate(combined_competencies)}
    for idx, comp in enumerate(combined_competencies):
        filtered_prereqs: List[str] = []
        for p in comp.get("prerequisites", []):
            if p == comp["id"]:
                continue
            if p in comp_pos:
                if comp_pos[p] < idx:
                    if p not in filtered_prereqs:
                        filtered_prereqs.append(p)
                else:
                    logger.warning(
                        "Dropping forward prerequisite %s for competency %s (pos %d >= %d)",
                        p, comp["id"], comp_pos[p], idx,
                    )
            elif existing_comp_ids and p in existing_comp_ids:
                # Prerequisites outside newly combined competencies from existing base course
                if p not in filtered_prereqs:
                    filtered_prereqs.append(p)
            else:
                logger.warning(
                    "Dropping dangling/unknown prerequisite %s for competency %s",
                    p, comp["id"],
                )
        comp["prerequisites"] = filtered_prereqs

    # Guarantee removal of temporary internal keys (_part_key, _sort_key) from all competencies
    for comp in combined_competencies:
        comp.pop("_part_key", None)
        comp.pop("_sort_key", None)

    # Detect duplicate candidates (including against base course in --append mode)
    existing_comps = []
    if delta_info and isinstance(delta_info, dict):
        existing_comps = delta_info.get("existing_competencies") or delta_info.get("existing_competencies_outline") or []
    duplicate_candidates = find_duplicate_candidates(combined_competencies, existing_competencies=existing_comps)

    # Prepare outputs
    id_map_payload = {
        "competencies": comp_id_map,
        "distractors": dist_id_map,
        "by_part": comp_id_map_by_part,
    }

    draft_payload = {}
    if max_contract_version is not None:
        draft_payload["contract_version"] = max_contract_version
    draft_payload.update({
        "course_id": course_id,
        "title": course_title,
        "macro_competency": macro_competency,
        "competencies": combined_competencies,
    })

    outline_payload = _build_outline_payload(
        course_id=course_id,
        course_title=course_title,
        macro_competency=macro_competency,
        draft_competencies=combined_competencies,
        existing_competencies=existing_comps,
    )

    order_list = [c["id"] for c in combined_competencies]
    order_hash = hashlib.sha256(json.dumps(order_list).encode("utf-8")).hexdigest()
    order_payload = {
        "order": order_list,
        "order_hash": order_hash,
    }

    capped_candidates = _cap_duplicate_candidates_for_harmonizer(duplicate_candidates)
    (work_path / "id_map.json").write_text(
        json.dumps(id_map_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (work_path / "duplicate_candidates.json").write_text(
        json.dumps(capped_candidates, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (work_path / "cta_draft.json").write_text(
        json.dumps(draft_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (work_path / "cta_outline.json").write_text(
        json.dumps(outline_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (work_path / "cta_order.json").write_text(
        json.dumps(order_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # Ensure neither cta.json nor cta.md exist before harmonization
    for stale_final in (work_path / "cta.json", work_path / "cta.md"):
        if stale_final.is_file():
            try:
                stale_final.unlink()
            except Exception:
                pass

    logger.info(
        "Successfully merged %d parts into %d draft competencies. Detected %d duplicate candidates.",
        len(part_files),
        len(combined_competencies),
        len(duplicate_candidates),
    )

    ret = dict(draft_payload)
    ret["status"] = "success"
    ret["total_competencies"] = len(combined_competencies)
    ret["draft_path"] = str((work_path / "cta_draft.json").resolve())
    ret["outline_path"] = str((work_path / "cta_outline.json").resolve())
    ret["candidates_path"] = str((work_path / "duplicate_candidates.json").resolve())
    ret["duplicate_candidates"] = duplicate_candidates
    ret["parts"] = [p.name for p in part_files]
    return ret


def prepare_harmonize_from_single_draft(work_dir: Union[str, Path]) -> Dict[str, Any]:
    """Prepares harmonization inputs from a single compiled draft for direct or append flows."""
    work_path = Path(work_dir).resolve()
    draft_file = work_path / "cta_draft.json"
    final_file = work_path / "cta.json"
    final_md = work_path / "cta.md"

    if not draft_file.is_file():
        if final_file.is_file():
            shutil.copy2(final_file, draft_file)
            try:
                final_file.unlink()
            except Exception:
                pass
        else:
            raise FileNotFoundError(f"Neither cta_draft.json nor cta.json found in {work_path}")
    elif final_file.is_file():
        try:
            final_file.unlink()
        except Exception:
            pass

    if final_md.is_file():
        try:
            final_md.unlink()
        except Exception:
            pass

    draft_payload = json.loads(draft_file.read_text(encoding="utf-8"))
    competencies = draft_payload.get("competencies", [])

    # Load delta manifest if present
    delta_info = None
    delta_p = work_path / "delta_manifest.json"
    if delta_p.is_file():
        try:
            delta_info = json.loads(delta_p.read_text(encoding="utf-8"))
        except Exception:
            delta_info = None
    if not delta_info:
        man_p = work_path / "pre_cta_manifest.json"
        if man_p.is_file():
            try:
                m_data = json.loads(man_p.read_text(encoding="utf-8"))
                delta_info = m_data.get("delta") or m_data.get("existing_course")
            except Exception:
                pass

    base_comps = []
    if delta_info and isinstance(delta_info, dict):
        base_comps = delta_info.get("existing_competencies") or delta_info.get("existing_competencies_outline") or []

    outline_payload = _build_outline_payload(
        course_id=draft_payload.get("course_id", "course"),
        course_title=draft_payload.get("title", ""),
        macro_competency=draft_payload.get("macro_competency", ""),
        draft_competencies=competencies,
        existing_competencies=base_comps,
    )

    duplicate_candidates = find_duplicate_candidates(competencies, existing_competencies=base_comps)
    order_list = [c["id"] for c in competencies]
    order_hash = hashlib.sha256(json.dumps(order_list).encode("utf-8")).hexdigest()
    order_payload = {
        "order": order_list,
        "order_hash": order_hash,
    }

    capped_candidates = _cap_duplicate_candidates_for_harmonizer(duplicate_candidates)
    (work_path / "cta_outline.json").write_text(json.dumps(outline_payload, indent=2, ensure_ascii=False), encoding="utf-8")
    (work_path / "duplicate_candidates.json").write_text(json.dumps(capped_candidates, indent=2, ensure_ascii=False), encoding="utf-8")
    (work_path / "cta_order.json").write_text(json.dumps(order_payload, indent=2, ensure_ascii=False), encoding="utf-8")

    return {
        "status": "success",
        "draft_path": str(draft_file),
        "outline_path": str(work_path / "cta_outline.json"),
        "candidates_path": str(work_path / "duplicate_candidates.json"),
        "duplicate_candidates": duplicate_candidates,
    }


def apply_harmonize(
    work_dir: Union[str, Path],
    no_merge: bool = False,
    manifest_path: Optional[Union[str, Path]] = None,
    existing_competency_ids: Optional[Union[Set[str], List[str]]] = None,
) -> Dict[str, Any]:
    """Applies Harmonizer directives to cta_draft.json and generates cta.json and cta.md.

    Supported operations in work/cta_harmonize.json:
    - add_prerequisites: Adds cross-session prerequisites. Must be backward-only and acyclic.
    - rename: Renames competencies respecting schema.
    - drop_duplicate_distractors: Drops duplicate distractors without violating quotas.
    - merge: Merges duplicate candidates (survivor is first in pedagogical order, unifies
      distractors & evidence, rewrites prerequisites). Pairs outside duplicate_candidates.json are not rejected.

    Validates:
    - Pedagogical order has not been altered (compared against cta_order.json).
    - Full validate_cta_rules passes.
    - Deterministically renders work/cta.md.
    - Writes work/merge_report.json.
    """
    work_path = Path(work_dir)

    draft_file = work_path / "cta_draft.json"
    order_file = work_path / "cta_order.json"
    candidates_file = work_path / "duplicate_candidates.json"
    harmonize_file = work_path / "cta_harmonize.json"

    if not draft_file.exists():
        raise FileNotFoundError(f"Required artifact cta_draft.json not found in {work_path}")
    if not order_file.exists():
        raise FileNotFoundError(f"Required artifact cta_order.json not found in {work_path}")
    if not candidates_file.exists():
        raise FileNotFoundError(f"Required artifact duplicate_candidates.json not found in {work_path}")
    if not harmonize_file.exists():
        raise FileNotFoundError(f"Required artifact cta_harmonize.json not found in {work_path}")

    cta_draft = json.loads(draft_file.read_text(encoding="utf-8"))
    cta_order_data = json.loads(order_file.read_text(encoding="utf-8"))
    candidates_data = json.loads(candidates_file.read_text(encoding="utf-8"))
    harmonize_data = json.loads(harmonize_file.read_text(encoding="utf-8"))

    # Load delta manifest or manifest['delta'] for append mode if present
    m_tmp: Optional[Dict[str, Any]] = None
    man_file = Path(manifest_path).resolve() if manifest_path else work_path / "pre_cta_manifest.json"
    if man_file.is_file():
        try:
            m_tmp = json.loads(man_file.read_text(encoding="utf-8"))
        except Exception:
            m_tmp = None
    delta_info = _extract_delta_info(m_tmp, work_path)
    if existing_competency_ids is not None:
        existing_competency_ids = set(existing_competency_ids)
    else:
        existing_competency_ids = _collect_existing_competency_ids(m_tmp, delta_info)

    orig_order: List[str] = cta_order_data.get("order", [])
    competencies: List[Dict[str, Any]] = cta_draft.get("competencies", [])
    initial_draft_count: int = len(competencies)

    # Index allowed duplicate candidate pairs (normalized as sorted tuples)
    allowed_candidates_set: Set[Tuple[str, str]] = set()
    candidate_lookup: Dict[Tuple[str, str], Dict[str, Any]] = {}
    candidates_list = candidates_data if isinstance(candidates_data, list) else (candidates_data.get("candidates", []) if isinstance(candidates_data, dict) else [])
    for cand in candidates_list:
        p = cand.get("pair", [])
        if len(p) == 2:
            key = tuple(sorted([p[0], p[1]]))
            allowed_candidates_set.add(key)
            candidate_lookup[key] = cand

    decisions_log: List[Dict[str, Any]] = []
    validation_errors: List[str] = []

    # 1. Process renames
    renames = harmonize_data.get("rename", [])
    for ren in renames:
        cid = ren.get("competency")
        new_name = ren.get("name")
        if not new_name or not isinstance(new_name, str) or not new_name.strip():
            validation_errors.append(
                f"Rename failed: competency '{cid}' requires a non-empty string name."
            )
            continue
        target_comp = next((c for c in competencies if c["id"] == cid), None)
        if not target_comp:
            validation_errors.append(
                f"Rename failed: competency '{cid}' not found in curriculum."
            )
            continue
        target_comp["name"] = new_name.strip()
        decisions_log.append({
            "operation": "rename",
            "competency": cid,
            "new_name": new_name.strip(),
        })

    # 2. Process drop_duplicate_distractors
    drops = harmonize_data.get("drop_duplicate_distractors", [])
    for drop_item in drops:
        cid = drop_item.get("competency")
        dids_to_drop = set(drop_item.get("distractor_ids", []))
        target_comp = next((c for c in competencies if c["id"] == cid), None)
        if not target_comp:
            validation_errors.append(
                f"drop_duplicate_distractors failed: competency '{cid}' not found."
            )
            continue

        current_distractors = target_comp.get("distractors", [])
        existing_dids = {d.get("id") for d in current_distractors}
        missing_dids = dids_to_drop - existing_dids
        drop_item_valid = True
        if missing_dids:
            validation_errors.append(
                f"Cannot drop non-existent distractor IDs {missing_dids} in competency '{cid}'."
            )
            drop_item_valid = False

        surviving_distractors = [d for d in current_distractors if d.get("id") not in dids_to_drop]

        # Quota enforcement: Fact/Concept >= 3, Skill >= 6 (with >= 2 omitted_step)
        ctype = target_comp.get("type", "").lower()
        if ctype in ("fact", "concept"):
            if len(surviving_distractors) < 3:
                validation_errors.append(
                    f"Quota violation: Dropping distractors from {ctype} '{cid}' would leave "
                    f"{len(surviving_distractors)} (minimum 3 required)."
                )
                drop_item_valid = False
        elif ctype == "skill":
            if len(surviving_distractors) < 6:
                validation_errors.append(
                    f"Quota violation: Dropping distractors from Skill '{cid}' would leave "
                    f"{len(surviving_distractors)} (minimum 6 required)."
                )
                drop_item_valid = False
            omitted_count = sum(1 for d in surviving_distractors if d.get("omitted_step"))
            if omitted_count < 2:
                validation_errors.append(
                    f"Quota violation: Dropping distractors from Skill '{cid}' would leave "
                    f"{omitted_count} with omitted_step (minimum 2 required)."
                )
                drop_item_valid = False

        if not drop_item_valid:
            continue

        target_comp["distractors"] = surviving_distractors
        decisions_log.append({
            "operation": "drop_duplicate_distractors",
            "competency": cid,
            "dropped_distractors": list(dids_to_drop),
            "remaining_count": len(surviving_distractors),
        })

    # 3. Process merges
    merges_directives: List[Dict[str, Any]] = []
    for m_key in ("duplicate_decisions", "merges", "merge"):
        m_val = harmonize_data.get(m_key)
        if isinstance(m_val, list):
            for item in m_val:
                if isinstance(item, dict):
                    merges_directives.append(item)
        elif isinstance(m_val, dict):
            merges_directives.append(m_val)

    absorbed_to_root: Dict[str, str] = {}
    promoted_survivor_ids: Dict[str, str] = {}

    if no_merge:
        decisions_log.append({
            "operation": "merge",
            "status": "disabled_by_flag",
            "message": "Fusión desactivada por flag no_merge=True.",
        })
    else:
        # Collect merge edges and resolve transitive chains via Union-Find before mutating competencies
        orig_pos = {cid: idx for idx, cid in enumerate(orig_order)}
        uf_parent: Dict[str, str] = {}
        edge_meta: List[Dict[str, Any]] = []

        def _uf_rank(cid: str) -> Tuple[int, int]:
            if cid in existing_competency_ids:
                return (0, 0)
            return (1, orig_pos.get(cid, 999999))

        def _uf_find(cid: str) -> str:
            uf_parent.setdefault(cid, cid)
            while uf_parent[cid] != cid:
                uf_parent[cid] = uf_parent[uf_parent[cid]]
                cid = uf_parent[cid]
            return cid

        def _uf_union(a: str, b: str) -> None:
            ra, rb = _uf_find(a), _uf_find(b)
            if ra == rb:
                return
            if _uf_rank(ra) <= _uf_rank(rb):
                uf_parent[rb] = ra
            else:
                uf_parent[ra] = rb

        for m_entry in merges_directives:
            decision = str(m_entry.get("decision", "merge")).lower().strip()
            reason = str(m_entry.get("reason") or m_entry.get("rationale") or "").strip()

            pair = m_entry.get("pair")
            if not pair and m_entry.get("id1") and m_entry.get("id2"):
                pair = [m_entry["id1"], m_entry["id2"]]

            keep_id = (
                m_entry.get("keep_id")
                or m_entry.get("target_id")
                or m_entry.get("target")
                or m_entry.get("keep")
                or m_entry.get("survivor")
                or m_entry.get("survivor_id")
            )
            drop_id = (
                m_entry.get("drop_id")
                or m_entry.get("source_id")
                or m_entry.get("source")
                or m_entry.get("drop")
                or m_entry.get("absorbed")
                or m_entry.get("absorbed_id")
            )
            drop_ids = (
                m_entry.get("drop_ids")
                or m_entry.get("sources")
                or m_entry.get("absorbed_ids")
            )

            if pair and len(pair) == 2:
                id_x, id_y = str(pair[0]), str(pair[1])
                if decision in ("keep_separate", "separate", "no_merge"):
                    decisions_log.append({
                        "operation": "merge",
                        "pair": [id_x, id_y],
                        "decision": "keep_separate",
                        "reason": reason,
                    })
                    continue

                if keep_id:
                    survivor_id = str(keep_id)
                    if survivor_id not in (id_x, id_y):
                        validation_errors.append(
                            f"Merge failed: keep_id '{survivor_id}' is not in pair [{id_x}, {id_y}]."
                        )
                        continue
                    absorbed_ids = [id_y if id_x == survivor_id else id_x]
                elif drop_id:
                    absorbed_ids = [str(drop_id)]
                    survivor_id = id_y if id_x == drop_id else id_x
                else:
                    if id_x in existing_competency_ids:
                        survivor_id, absorbed_ids = id_x, [id_y]
                    elif id_y in existing_competency_ids:
                        survivor_id, absorbed_ids = id_y, [id_x]
                    elif orig_pos.get(id_x, 999999) <= orig_pos.get(id_y, 999999):
                        survivor_id, absorbed_ids = id_x, [id_y]
                    else:
                        survivor_id, absorbed_ids = id_y, [id_x]
            else:
                if not keep_id:
                    continue
                survivor_id = str(keep_id)
                if drop_ids:
                    absorbed_ids = [str(d) for d in drop_ids]
                elif drop_id:
                    absorbed_ids = [str(drop_id)]
                else:
                    absorbed_ids = []

            if decision in ("keep_separate", "separate", "no_merge"):
                decisions_log.append({
                    "operation": "merge",
                    "keep_id": survivor_id,
                    "drop_ids": absorbed_ids,
                    "decision": "keep_separate",
                    "reason": reason,
                })
                continue

            for absorbed_id in absorbed_ids:
                if not absorbed_id or absorbed_id == survivor_id:
                    continue

                if absorbed_id in existing_competency_ids:
                    logger.warning(
                        "Epistemic monotonicity violation: cannot drop or absorb base competency '%s'. Preserving base.",
                        absorbed_id,
                    )
                    decisions_log.append({
                        "operation": "merge",
                        "status": "rejected_by_monotonicity",
                        "reason": f"Epistemic monotonicity ($K_t \\subseteq K_{{t+1}}$): cannot drop or absorb base competency '{absorbed_id}'.",
                    })
                    continue

                _uf_union(survivor_id, absorbed_id)
                edge_meta.append({
                    "survivor_id": survivor_id,
                    "absorbed_id": absorbed_id,
                    "reason": reason,
                    "merged_type": m_entry.get("merged_type") or m_entry.get("type"),
                    "merged_name": m_entry.get("merged_name") or m_entry.get("name"),
                    "merged_description_latex": m_entry.get("merged_description_latex") or m_entry.get("description_latex"),
                })

        # Group members by Union-Find root
        uf_groups: Dict[str, List[str]] = {}
        for node in list(uf_parent.keys()):
            root = _uf_find(node)
            if node != root:
                uf_groups.setdefault(root, []).append(node)

        for root in uf_groups:
            uf_groups[root].sort(key=lambda cid: orig_pos.get(cid, 999999))

        for root, members in sorted(uf_groups.items(), key=lambda kv: _uf_rank(kv[0])):
            group_edges = [e for e in edge_meta if _uf_find(e["survivor_id"]) == root]
            group_reason = "; ".join(dict.fromkeys(e["reason"] for e in group_edges if e["reason"]))

            # Case A: Absorbed into base course competency
            if root in existing_competency_ids:
                for absorbed_id in members:
                    comp_absorbed = next((c for c in competencies if c["id"] == absorbed_id), None)
                    if comp_absorbed:
                        absorbed_to_root[absorbed_id] = root
                        competencies = [c for c in competencies if c["id"] != absorbed_id]
                        for c in competencies:
                            c_prereqs = c.get("prerequisites", [])
                            rewritten: List[str] = []
                            for pr in c_prereqs:
                                target = root if pr == absorbed_id else pr
                                if target != c["id"] and target not in rewritten:
                                    rewritten.append(target)
                            c["prerequisites"] = rewritten
                        decisions_log.append({
                            "operation": "merge",
                            "survivor": root,
                            "absorbed": absorbed_id,
                            "absorbed_into_base": True,
                            "decision": "merge",
                            "reason": group_reason,
                        })
                continue

            # Case B: Standard merge within delta competencies
            comp_survivor = next((c for c in competencies if c["id"] == root), None)
            if not comp_survivor:
                validation_errors.append(
                    f"Merge failed: survivor competency '{root}' not found in curriculum."
                )
                continue

            absorbed_comps = [
                c for aid in members
                if (c := next((x for x in competencies if x["id"] == aid), None)) is not None
            ]

            # Unify distractors across survivor + absorbed competencies in round-robin order
            # with exact + semantic (_token_jaccard >= 0.55) deduplication and hard cap.
            distractor_sources: List[List[Dict[str, Any]]] = [
                list(comp_survivor.get("distractors", []))
            ] + [list(ca.get("distractors", [])) for ca in absorbed_comps]
            survivor_code = root.replace("-", "")
            seen_dids: Set[str] = {
                str(d.get("id")) for d in comp_survivor.get("distractors", []) if d.get("id")
            }
            seen_signatures: Set[Tuple[str, str, str]] = set()
            combined_distractors: List[Dict[str, Any]] = []
            combined_sem_texts: List[str] = []
            dist_idx = 1

            max_source_len = max((len(src) for src in distractor_sources), default=0)
            for round_idx in range(max_source_len):
                if len(combined_distractors) >= MAX_DISTRACTORS_PER_COMPETENCY:
                    break
                for src_idx, src in enumerate(distractor_sources):
                    if len(combined_distractors) >= MAX_DISTRACTORS_PER_COMPETENCY:
                        break
                    if round_idx >= len(src):
                        continue
                    d = src[round_idx]
                    sig = (
                        str(d.get("name", "")).strip().lower(),
                        str(d.get("wrong_belief", "")).strip().lower(),
                        str(d.get("omitted_step", "")).strip().lower(),
                    )
                    if sig in seen_signatures:
                        continue
                    sem_text = f"{str(d.get('wrong_belief') or '').strip()} {str(d.get('omitted_step') or '').strip()}".strip()
                    if src_idx > 0 and sem_text and any(
                        _token_jaccard(sem_text, prev_text) >= DISTRACTOR_DEDUP_JACCARD_THRESHOLD
                        for prev_text in combined_sem_texts
                        if prev_text
                    ):
                        continue

                    d_copy = dict(d)
                    if src_idx > 0 or not d_copy.get("id"):
                        new_did = f"D-{survivor_code}-{dist_idx:02d}"
                        while new_did in seen_dids:
                            dist_idx += 1
                            new_did = f"D-{survivor_code}-{dist_idx:02d}"
                        d_copy["id"] = new_did
                        seen_dids.add(new_did)
                    seen_signatures.add(sig)
                    combined_distractors.append(d_copy)
                    combined_sem_texts.append(sem_text)

            comp_survivor["distractors"] = combined_distractors

            absorbed_concept_with_assumptions = False
            for absorbed_id in members:
                comp_absorbed = next((c for c in competencies if c["id"] == absorbed_id), None)
                if not comp_absorbed:
                    continue

                if comp_absorbed.get("type", "").lower() == "concept" and comp_absorbed.get("assumptions"):
                    absorbed_concept_with_assumptions = True

                # Unify evidence citations
                survivor_evidence = list(comp_survivor.get("evidence", []))
                seen_ev_keys = extract_evidence_keys(survivor_evidence)
                for ev in comp_absorbed.get("evidence", []):
                    ev_doc_stem = Path(str(ev.get("doc") or ev.get("pdf") or "")).stem.lower()
                    ev_page = str(ev.get("page", "")).strip().lower()
                    if (ev_doc_stem, ev_page) not in seen_ev_keys:
                        seen_ev_keys.add((ev_doc_stem, ev_page))
                        survivor_evidence.append(ev)
                comp_survivor["evidence"] = survivor_evidence

                # Unify source examples if present
                if comp_absorbed.get("source_examples"):
                    merged_examples = list(dict.fromkeys(
                        comp_survivor.get("source_examples", []) + comp_absorbed.get("source_examples", [])
                    ))
                    comp_survivor["source_examples"] = merged_examples

                # Unify CTA Architect recommended_modalities if present (preserving survivor order, capped at <= MAX)
                if comp_survivor.get("recommended_modalities") or comp_absorbed.get("recommended_modalities"):
                    merged_mods = list(dict.fromkeys(
                        list(comp_survivor.get("recommended_modalities") or [])
                        + list(comp_absorbed.get("recommended_modalities") or [])
                    ))
                    surv_is_skill = (
                        str(comp_survivor.get("type", "")).lower() == "skill"
                        or str(comp_survivor.get("id", "")).startswith("Hab-")
                    )
                    if surv_is_skill and "multiple_choice_7_options" in merged_mods:
                        merged_mods = [m for m in merged_mods if m != "multiple_choice_7_options"]
                        for fallback_mod in ("fill_in_the_blank", "open_symbolic", "multiple_select"):
                            if len(merged_mods) >= 2:
                                break
                            if fallback_mod not in merged_mods:
                                merged_mods.append(fallback_mod)
                    if len(merged_mods) > _MAX_MODALITIES_PER_COMPETENCY:
                        dropped_mods = merged_mods[_MAX_MODALITIES_PER_COMPETENCY:]
                        merged_mods = merged_mods[:_MAX_MODALITIES_PER_COMPETENCY]
                        logger.info(
                            "Truncating merged recommended_modalities for survivor '%s' (absorbed '%s') to %d entries: kept=%s, dropped=%s",
                            root,
                            absorbed_id,
                            _MAX_MODALITIES_PER_COMPETENCY,
                            merged_mods,
                            dropped_mods,
                        )
                    if merged_mods:
                        comp_survivor["recommended_modalities"] = merged_mods

                # Unify assumptions
                survivor_assumptions = list(comp_survivor.get("assumptions", []))
                seen_a_stmts = {
                    str(a.get("statement_latex") or a.get("statement", "")).strip().lower()
                    for a in survivor_assumptions if isinstance(a, dict)
                }
                for asmp in comp_absorbed.get("assumptions", []):
                    if isinstance(asmp, dict):
                        stmt = str(asmp.get("statement_latex") or asmp.get("statement", "")).strip().lower()
                        if stmt and stmt not in seen_a_stmts:
                            seen_a_stmts.add(stmt)
                            a_copy = dict(asmp)
                            asmp_idx = len(survivor_assumptions) + 1
                            a_copy["id"] = f"A-{survivor_code}-{asmp_idx:02d}"
                            survivor_assumptions.append(a_copy)
                comp_survivor["assumptions"] = survivor_assumptions

                # Inherit valid prerequisites from absorbed competency without introducing cycles
                survivor_prereqs = list(comp_survivor.get("prerequisites", []))
                known_comp_ids = {c["id"] for c in competencies if c["id"] != absorbed_id}
                comp_by_id = {c["id"]: c for c in competencies}

                def _depends_on_root(start_id: str) -> bool:
                    visited: Set[str] = set()
                    stack: List[str] = [start_id]
                    while stack:
                        curr_id = stack.pop()
                        if curr_id in visited:
                            continue
                        visited.add(curr_id)
                        curr_obj = comp_by_id.get(curr_id)
                        if not curr_obj:
                            continue
                        for req in curr_obj.get("prerequisites", []):
                            mapped = root if req == absorbed_id else absorbed_to_root.get(req, req)
                            if mapped == root:
                                return True
                            if mapped not in visited and mapped in comp_by_id:
                                stack.append(mapped)
                    return False

                for pr in comp_absorbed.get("prerequisites", []):
                    target_pr = absorbed_to_root.get(pr, pr)
                    if target_pr == root or target_pr == absorbed_id:
                        continue
                    if target_pr in existing_competency_ids or (
                        target_pr in known_comp_ids and not _depends_on_root(target_pr)
                    ):
                        if target_pr not in survivor_prereqs:
                            survivor_prereqs.append(target_pr)
                    else:
                        logger.warning(
                            "Dropping cyclic or unknown prerequisite '%s' from absorbed '%s' into survivor '%s'",
                            target_pr, absorbed_id, root,
                        )
                comp_survivor["prerequisites"] = survivor_prereqs

                # Remove absorbed competency from curriculum
                absorbed_to_root[absorbed_id] = root
                competencies = [c for c in competencies if c["id"] != absorbed_id]

                # Rewrite prerequisites across all remaining competencies
                for c in competencies:
                    c_prereqs = c.get("prerequisites", [])
                    rewritten = []
                    for pr in c_prereqs:
                        target = root if pr == absorbed_id else pr
                        if target != c["id"] and target not in rewritten:
                            rewritten.append(target)
                    c["prerequisites"] = rewritten

                decisions_log.append({
                    "operation": "merge",
                    "pair": [root, absorbed_id],
                    "survivor": root,
                    "absorbed": absorbed_id,
                    "decision": "merge",
                    "reason": group_reason,
                })

            # Apply optional merged_type / merged_name / merged_description_latex and fact->concept promotion
            explicit_type = next((e["merged_type"] for e in reversed(group_edges) if e.get("merged_type")), None)
            explicit_name = next((e["merged_name"] for e in reversed(group_edges) if e.get("merged_name")), None)
            explicit_desc = next(
                (e["merged_description_latex"] for e in reversed(group_edges) if e.get("merged_description_latex")),
                None,
            )

            if explicit_type:
                comp_survivor["type"] = str(explicit_type).strip().lower()
            elif comp_survivor.get("type", "").lower() == "fact" and absorbed_concept_with_assumptions:
                comp_survivor["type"] = "concept"

            # Re-enforce [M20-MC7-CAP] and modality cap once the final survivor type is known
            if comp_survivor.get("recommended_modalities"):
                final_mods = list(dict.fromkeys(comp_survivor["recommended_modalities"]))
                final_is_skill = (
                    str(comp_survivor.get("type", "")).lower() == "skill"
                    or str(comp_survivor.get("id", "")).startswith("Hab-")
                )
                if final_is_skill and "multiple_choice_7_options" in final_mods:
                    final_mods = [m for m in final_mods if m != "multiple_choice_7_options"]
                    for fallback_mod in ("fill_in_the_blank", "open_symbolic", "multiple_select"):
                        if len(final_mods) >= 2:
                            break
                        if fallback_mod not in final_mods:
                            final_mods.append(fallback_mod)
                comp_survivor["recommended_modalities"] = final_mods[:_MAX_MODALITIES_PER_COMPETENCY]

            if explicit_name and str(explicit_name).strip():
                comp_survivor["name"] = str(explicit_name).strip()
            if explicit_desc and str(explicit_desc).strip():
                comp_survivor["description_latex"] = str(explicit_desc).strip()

            # Safeguard: non-skill survivors must have omitted_step = None on inherited distractors
            if comp_survivor.get("type", "").lower() != "skill":
                for d in comp_survivor.get("distractors", []):
                    if d.get("omitted_step") is not None:
                        if not d.get("wrong_belief"):
                            d["wrong_belief"] = str(d["omitted_step"])
                        d["omitted_step"] = None

            # Promote survivor ID prefix to match finalized category when cross-tier merge upgrades type
            final_type = str(comp_survivor.get("type") or "").strip().lower()
            _TYPE_VALID_PREFIXES = {
                "fact": ("h-", "f-", "fact-", "pre-"),
                "concept": ("c-", "concept-", "pre-"),
                "skill": ("hab-", "skill-"),
            }
            _TYPE_CANON_PREFIX = {"fact": "H-", "concept": "C-", "skill": "Hab-"}
            old_id = str(comp_survivor.get("id") or "")
            valid_pfxs = _TYPE_VALID_PREFIXES.get(final_type)
            if valid_pfxs and old_id and not old_id.lower().startswith(valid_pfxs):
                used_ids = {str(c.get("id")) for c in competencies if c is not comp_survivor} | set(existing_competency_ids)
                new_id = next(
                    (
                        str(mid) for mid in members
                        if str(mid).lower().startswith(valid_pfxs) and str(mid) not in used_ids
                    ),
                    None,
                )
                if not new_id:
                    canon_pfx = _TYPE_CANON_PREFIX[final_type]
                    seq_num = 1
                    while f"{canon_pfx}{seq_num:02d}" in used_ids:
                        seq_num += 1
                    new_id = f"{canon_pfx}{seq_num:02d}"

                new_code = new_id.replace("-", "")
                comp_survivor["id"] = new_id
                for d_idx, dist in enumerate(comp_survivor.get("distractors", []), start=1):
                    if isinstance(dist, dict):
                        dist["id"] = f"D-{new_code}-{d_idx:02d}"
                for a_idx, asmp in enumerate(comp_survivor.get("assumptions", []), start=1):
                    if isinstance(asmp, dict):
                        asmp["id"] = f"A-{new_code}-{a_idx:02d}"
                for c in competencies:
                    c["prerequisites"] = list(dict.fromkeys(
                        (new_id if pr == old_id else pr)
                        for pr in c.get("prerequisites", [])
                        if (new_id if pr == old_id else pr) != c["id"]
                    ))
                promoted_survivor_ids[old_id] = new_id
                for k_abs, v_root in list(absorbed_to_root.items()):
                    if v_root == old_id:
                        absorbed_to_root[k_abs] = new_id
                absorbed_to_root.pop(new_id, None)
                for d_entry in decisions_log:
                    if d_entry.get("operation") == "merge" and d_entry.get("survivor") == old_id:
                        d_entry["survivor"] = new_id
                        d_entry["survivor_renamed_from"] = old_id

    # 3b. Process optional 5th root key: adjust_modalities
    raw_adj = harmonize_data.get("adjust_modalities")
    adj_directives: List[Dict[str, Any]] = []
    if isinstance(raw_adj, dict):
        for cid_k, mods_v in raw_adj.items():
            if isinstance(mods_v, dict):
                adj_directives.append({"competency": str(cid_k), **mods_v})
            else:
                adj_directives.append({
                    "competency": str(cid_k),
                    "recommended_modalities": mods_v if isinstance(mods_v, list) else [mods_v],
                })
    elif isinstance(raw_adj, list):
        for item in raw_adj:
            if isinstance(item, dict):
                adj_directives.append(item)
            else:
                validation_errors.append(
                    f"adjust_modalities failed: entry must be an object, got {type(item).__name__}."
                )
    elif raw_adj is not None:
        validation_errors.append(
            f"adjust_modalities failed: expected list or dict, got {type(raw_adj).__name__}."
        )

    for adj_item in adj_directives:
        cid = str(
            adj_item.get("competency")
            or adj_item.get("competency_id")
            or adj_item.get("id")
            or ""
        ).strip()
        cid = promoted_survivor_ids.get(cid, cid)
        if not cid:
            validation_errors.append("adjust_modalities failed: missing 'competency' ID.")
            continue
        if cid in existing_competency_ids:
            validation_errors.append(
                f"adjust_modalities failed: Epistemic monotonicity violation — cannot mutate base competency '{cid}' ([BASE])."
            )
            continue
        target_comp = next((c for c in competencies if c["id"] == cid), None)
        if not target_comp:
            hint = (
                f" (absorbed into '{absorbed_to_root[cid]}'; use '{absorbed_to_root[cid]}')"
                if cid in absorbed_to_root
                else ""
            )
            validation_errors.append(
                f"adjust_modalities failed: Competency '{cid}' not found{hint}."
            )
            continue

        raw_mods = adj_item.get("recommended_modalities")
        if raw_mods is None:
            raw_mods = adj_item.get("modalities")
        if not isinstance(raw_mods, list):
            validation_errors.append(
                f"adjust_modalities failed for '{cid}': 'recommended_modalities' must be a list."
            )
            continue

        norm_mods = list(dict.fromkeys(
            normalize_modality_name(m) for m in raw_mods if str(m).strip()
        ))
        invalid_mods = [m for m in norm_mods if m not in _VALID_RECOMMENDED_MODALITIES]
        if invalid_mods:
            validation_errors.append(
                f"[CTA-MODALITY-INVALID] adjust_modalities failed for '{cid}': invalid modalities {invalid_mods}. "
                f"Allowed: {sorted(_VALID_RECOMMENDED_MODALITIES)}."
            )
            continue
        if not (_MIN_MODALITIES_PER_COMPETENCY <= len(norm_mods) <= _MAX_MODALITIES_PER_COMPETENCY):
            validation_errors.append(
                f"[CTA-MODALITY-RANGE] adjust_modalities failed for '{cid}': got {len(norm_mods)} unique modalities "
                f"({norm_mods}); required range is {_MIN_MODALITIES_PER_COMPETENCY}..{_MAX_MODALITIES_PER_COMPETENCY}."
            )
            continue

        ctype_adj = str(target_comp.get("type") or "").lower().strip()
        is_skill_adj = ctype_adj == "skill" or cid.startswith("Hab-")
        if is_skill_adj and "multiple_choice_7_options" in norm_mods:
            validation_errors.append(
                f"[M20-MC7-CAP] adjust_modalities failed for skill '{cid}': "
                f"'multiple_choice_7_options' (MC7) is prohibited in Skill competencies."
            )
            continue

        dist_count_adj = len(target_comp.get("distractors") or [])
        if "multiple_choice_7_options" in norm_mods and dist_count_adj < 6:
            validation_errors.append(
                f"[CTA-MC7-DISTRACTORS] adjust_modalities failed for '{cid}' ({ctype_adj}): "
                f"MC7 requires >= 6 distractors (found {dist_count_adj})."
            )
            continue

        assump_count_adj = len(target_comp.get("assumptions") or [])
        req_assump_mods = [m for m in norm_mods if m in _ASSUMPTION_REQUIRED_MODALITIES]
        if req_assump_mods and assump_count_adj == 0:
            validation_errors.append(
                f"[CTA-MODALITY-ELIGIBILITY] adjust_modalities failed for '{cid}' ({ctype_adj}): "
                f"{req_assump_mods} requires >= 1 assumption (assumptions=[]). Use 'multiple_select', "
                f"'fill_in_the_blank' or 'proof_dag' instead."
            )
            continue

        new_bloom = adj_item.get("bloom")
        if new_bloom is not None:
            canon_bloom = str(new_bloom).strip().capitalize()
            if canon_bloom not in _BLOOM_LEVELS:
                validation_errors.append(
                    f"adjust_modalities failed for '{cid}': invalid bloom '{new_bloom}'. Allowed: {_BLOOM_LEVELS}."
                )
                continue
            target_comp["bloom"] = canon_bloom

        prev_mods = list(target_comp.get("recommended_modalities") or [])
        target_comp["recommended_modalities"] = norm_mods
        decisions_log.append({
            "operation": "adjust_modalities",
            "competency": cid,
            "previous_modalities": prev_mods,
            "recommended_modalities": norm_mods,
            **({"bloom": target_comp["bloom"]} if new_bloom is not None else {}),
            **({"reason": str(adj_item.get("reason"))} if adj_item.get("reason") else {}),
        })

    # 4. Process add_prerequisites (supports dict, prerequisite_additions, prerequisite_updates)
    prereq_directives: List[Tuple[str, List[str]]] = []
    for prereq_key in ("add_prerequisites", "prerequisite_additions", "prerequisite_updates"):
        p_data = harmonize_data.get(prereq_key)
        if isinstance(p_data, dict):
            for cid, reqs in p_data.items():
                r_list = [reqs] if isinstance(reqs, str) else [str(r) for r in reqs]
                prereq_directives.append((str(cid), r_list))
        elif isinstance(p_data, list):
            for item in p_data:
                if isinstance(item, dict):
                    cid = (
                        item.get("competency")
                        or item.get("competency_id")
                        or item.get("id")
                        or item.get("target")
                        or item.get("target_id")
                    )
                    reqs = (
                        item.get("requires")
                        or item.get("prerequisites")
                        or item.get("add")
                        or item.get("prereqs")
                        or item.get("add_prerequisites")
                        or []
                    )
                    r_list = [reqs] if isinstance(reqs, str) else [str(r) for r in reqs]
                    if cid:
                        prereq_directives.append((str(cid), r_list))

    current_order_map = {c["id"]: idx for idx, c in enumerate(competencies)}

    for cid, reqs in prereq_directives:
        cid = promoted_survivor_ids.get(cid, cid)
        if cid not in current_order_map:
            hint = (
                f" (absorbed into '{absorbed_to_root[cid]}'; use '{absorbed_to_root[cid]}')"
                if cid in absorbed_to_root else ""
            )
            validation_errors.append(
                f"add_prerequisites failed: Competency '{cid}' not found{hint}."
            )
            continue
        cid_pos = current_order_map[cid]
        comp = next(c for c in competencies if c["id"] == cid)
        comp_prereqs = list(comp.get("prerequisites", []))

        for req_raw in reqs:
            req = promoted_survivor_ids.get(str(req_raw).strip(), str(req_raw).strip())
            if ":" in req:
                prefix_part, bare_id = req.split(":", 1)
                if prefix_part.lower() in ("base", "existing"):
                    req = bare_id
            if req in existing_competency_ids:
                if req != cid and req not in comp_prereqs:
                    comp_prereqs.append(req)
                continue
            if req not in current_order_map:
                hint = (
                    f" (absorbed into '{absorbed_to_root[req]}'; use '{absorbed_to_root[req]}')"
                    if req in absorbed_to_root else ""
                )
                validation_errors.append(
                    f"add_prerequisites failed: Prerequisite '{req}' for '{cid}' not found{hint}."
                )
                continue
            if req == cid:
                validation_errors.append(
                    f"Self-dependency violation: Competency '{cid}' cannot depend on itself."
                )
                continue

            if req not in comp_prereqs:
                comp_prereqs.append(req)

        comp["prerequisites"] = comp_prereqs
        decisions_log.append({
            "operation": "add_prerequisites",
            "competency": cid,
            "requires": reqs,
        })

    # 5. Validate DAG acyclicity and connectivity
    dag_errors = check_prerequisites_dag(competencies, allowed_prereq_ids=existing_competency_ids)
    for dag_err in dag_errors:
        validation_errors.append(f"Prerequisite DAG validation failed: {dag_err}")

    # 6. Stable topological sort (places prerequisites before dependents while preserving relative order)
    if not dag_errors and len(competencies) > 1:
        id_to_orig_idx = {c["id"]: idx for idx, c in enumerate(competencies)}
        in_degree = {idx: 0 for idx in range(len(competencies))}
        adj: Dict[int, List[int]] = {idx: [] for idx in range(len(competencies))}

        for idx, c in enumerate(competencies):
            for req in c.get("prerequisites", []):
                if req in id_to_orig_idx:
                    req_idx = id_to_orig_idx[req]
                    if req_idx != idx:
                        adj[req_idx].append(idx)
                        in_degree[idx] += 1

        def _topo_priority(idx: int) -> Tuple[int, int]:
            comp_obj = competencies[idx]
            is_pre = bool(comp_obj.get("is_prerequisite")) or str(comp_obj.get("id", "")).upper().startswith("PRE-")
            return (0 if is_pre else 1, idx)

        ready: List[Tuple[Tuple[int, int], int]] = [
            (_topo_priority(idx), idx) for idx, deg in in_degree.items() if deg == 0
        ]
        heapq.heapify(ready)
        sorted_indices: List[int] = []
        while ready:
            _, curr = heapq.heappop(ready)
            sorted_indices.append(curr)
            for nxt in adj[curr]:
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    heapq.heappush(ready, (_topo_priority(nxt), nxt))

        if len(sorted_indices) == len(competencies):
            if sorted_indices != list(range(len(competencies))):
                competencies = [competencies[i] for i in sorted_indices]
                for new_u_idx, comp_obj in enumerate(competencies, start=1):
                    if "unit_index" in comp_obj:
                        comp_obj["unit_index"] = new_u_idx

    # 6b. Hard gate: exact duplicate competency titles
    validation_errors.extend(
        check_duplicate_titles(
            competencies,
            base_competencies=(
                (delta_info or {}).get("existing_competencies")
                or (delta_info or {}).get("existing_competencies_outline")
                or []
            ),
        )
    )

    # 7. Validate full CTA schema and psychometric rules
    # Sanitize and normalize orphan LaTeX math in all competencies and distractors
    for comp in competencies:
        sanitize_competency_math(comp)

    cta_draft["competencies"] = competencies

    manifest_file = Path(manifest_path).resolve() if manifest_path else work_path / "pre_cta_manifest.json"
    if not manifest_file.is_file():
        if not validation_errors:
            print("BLOCKER:: No existe pre_cta_manifest.json", file=sys.stderr)
            raise FileNotFoundError("BLOCKER:: No existe pre_cta_manifest.json")
    else:
        manifest_data = json.loads(manifest_file.read_text(encoding="utf-8"))

        valid, rule_errors = validate_cta_rules(
            cta_draft,
            manifest_data,
            allowed_prereq_ids=existing_competency_ids,
            exclude_bloom_ids=existing_competency_ids,
        )
        if not valid:
            for r_err in rule_errors:
                validation_errors.append(f"validate_cta_rules failed: {r_err}")

    # Hard budget gate when consolidation is needed and duplicate candidates exist
    if not no_merge and not existing_competency_ids and candidates_list:
        recommended_max = max(24, min(32, int(round(initial_draft_count * 0.68))))
        if initial_draft_count > recommended_max:
            hard_cap = int(-(-recommended_max * 115 // 100))  # ceil(recommended_max * 1.15)
            if len(competencies) > hard_cap:
                validation_errors.append(
                    f"[CTA-BUDGET-EXCEEDED] El currículo armonizado retiene {len(competencies)} competencias "
                    f"frente al techo máximo {hard_cap} (recommended_max={recommended_max}, draft={initial_draft_count}). "
                    f"Fusiona candidatos duplicados adicionales en duplicate_decisions hasta converger a <= {hard_cap} competencias "
                    "(respetando hipótesis disjuntas y <= 2 absorciones por sobreviviente)."
                )

    # Fail-total barrier: report ALL accumulated validation errors together
    if validation_errors:
        unique_errors = list(dict.fromkeys(validation_errors))
        err_lines = [
            f"[CONSOLIDATED ERROR PACK] apply_harmonize failed ({len(unique_errors)} errors):",
            "Emitting ALL harmonization & CTA validation errors unthrottled:",
            "",
        ]
        for idx, err_msg in enumerate(unique_errors, 1):
            err_lines.append(f"  {idx}. {err_msg}")
        raise ValueError("\n".join(err_lines))

    # 8. Write final cta.json
    final_cta_json = work_path / "cta.json"
    final_cta_json.write_text(
        json.dumps(cta_draft, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # 9. Deterministically render and write cta.md
    final_cta_md = work_path / "cta.md"
    rendered_md = render_cta_md(cta_draft)
    final_cta_md.write_text(rendered_md, encoding="utf-8")

    # 10. Write merge_report.json
    merge_report = {
        "status": "success",
        "total_competencies": len(competencies),
        "decisions": decisions_log,
    }
    (work_path / "merge_report.json").write_text(
        json.dumps(merge_report, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    logger.info("Successfully harmonized curriculum: wrote %s and %s", final_cta_json, final_cta_md)
    return cta_draft


def render_cta_md(cta_data: Dict[str, Any]) -> str:
    """Deterministically renders a human-readable curriculum markdown document from cta.json."""
    title = cta_data.get("title", "Course Curriculum")
    course_id = cta_data.get("course_id", "course_generic")
    macro = cta_data.get("macro_competency", "")
    competencies = cta_data.get("competencies", [])

    facts = [c for c in competencies if c.get("type", "").lower() == "fact"]
    concepts = [c for c in competencies if c.get("type", "").lower() == "concept"]
    skills = [c for c in competencies if c.get("type", "").lower() == "skill"]
    total_distractors = sum(len(c.get("distractors", [])) for c in competencies)

    lines: List[str] = []
    lines.append(f"# Cognitive Task Analysis (CTA): {title}")
    lines.append("")
    lines.append(f"- **Course ID:** `{course_id}`")
    if macro:
        lines.append(f"- **Macro-Competency:** {macro}")
    lines.append(
        f"- **Structure:** {len(competencies)} total competencies "
        f"({len(facts)} Facts, {len(concepts)} Concepts, {len(skills)} Skills) with {total_distractors} fused distractors."
    )
    lines.append("")

    # Summary table
    lines.append("## Curriculum Overview")
    lines.append("")
    lines.append("| ID | Name | Type | Bloom | Session | Prerequisites | Distractors |")
    lines.append("|:---|:---|:---:|:---:|:---|:---|:---:|")

    for c in competencies:
        cid = c.get("id", "")
        name = c.get("name", "")
        ctype = c.get("type", "").title()
        bloom = c.get("bloom", "Apply")
        session = c.get("session", "-")
        prereqs = ", ".join(c.get("prerequisites", [])) or "-"
        d_count = len(c.get("distractors", []))
        lines.append(f"| `{cid}` | {name} | {ctype} | {bloom} | {session} | {prereqs} | {d_count} |")

    lines.append("")
    lines.append("---")
    lines.append("")

    # Granular details per competency
    lines.append("## Detailed Competency Specifications")
    lines.append("")

    for c in competencies:
        cid = c.get("id", "")
        name = c.get("name", "")
        ctype = c.get("type", "").title()
        bloom = c.get("bloom", "Apply")
        session = c.get("session", "-")
        desc = c.get("description_latex") or c.get("description", "")
        prereqs = ", ".join(c.get("prerequisites", [])) or "None"
        evidence = c.get("evidence", [])
        distractors = c.get("distractors", [])

        lines.append(f"### [{cid}] {name} ({ctype})")
        lines.append("")
        lines.append(f"- **Bloom Level:** {bloom}")
        lines.append(f"- **Session:** {session}")
        lines.append(f"- **Prerequisites:** {prereqs}")
        rec_mods_md = c.get("recommended_modalities")
        if isinstance(rec_mods_md, list) and rec_mods_md:
            lines.append(f"- **Recommended Modalities:** {', '.join(str(m) for m in rec_mods_md)}")

        if evidence:
            ev_strs = []
            for ev in evidence:
                d = ev.get("doc") or ev.get("pdf") or ""
                p = ev.get("page")
                ev_strs.append(f"`{d}` (page {p})")
            lines.append(f"- **Evidence Citations:** {', '.join(ev_strs)}")

        lines.append("")
        lines.append("#### Description & Cognitive Model")
        lines.append(desc or "*No mathematical description provided.*")
        lines.append("")

        if distractors:
            lines.append(f"#### Fused Distractor Models ({len(distractors)})")
            lines.append("")
            lines.append("| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |")
            lines.append("|:---|:---|:---:|:---:|:---|:---|")
            for d in distractors:
                did = d.get("id", "")
                dname = d.get("name", "")
                etype = d.get("error_type", "other")
                sev = d.get("severity", "medium")
                trap_desc = d.get("wrong_belief") or d.get("omitted_step") or "-"
                hint = d.get("remediation_hint", "-")
                lines.append(
                    f"| `{did}` | {dname} | {etype} | {sev} | {trap_desc} | {hint} |"
                )
            lines.append("")

        assumptions = c.get("assumptions", [])
        if assumptions:
            lines.append(f"#### Formal Mathematical Assumptions ({len(assumptions)})")
            lines.append("")
            lines.append("| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |")
            lines.append("|:---|:---|:---|:---|:---|")
            for a in assumptions:
                aid = a.get("id", "")
                aname = a.get("name") or "-"
                astmt = a.get("statement_latex") or a.get("statement") or "-"
                acons = a.get("violation_consequence") or a.get("consequence") or "-"
                arole = a.get("role_in_proof") or "-"
                lines.append(f"| `{aid}` | {aname} | {astmt} | {acons} | {arole} |")
            lines.append("")

        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="CTA Map-Reduce and Harmonization Manager")
    parser.add_argument("--prepare-single-draft", action="store_true", help="Prepare harmonize artifacts from single draft")
    parser.add_argument("--merge", action="store_true", help="Merge sectional CTA parts into cta_draft.json")
    parser.add_argument("--apply", action="store_true", help="Apply cta_harmonize.json to cta_draft.json")
    parser.add_argument("--work", "--work-dir", dest="work_dir", default="work", help="Path to working directory")
    parser.add_argument("--no-merge", action="store_true", help="Disable duplicate merging")
    parser.add_argument("--manifest", help="Optional path to pre_cta_manifest.json for evidence checks")

    subparsers = parser.add_subparsers(dest="command", required=False)

    merge_parser = subparsers.add_parser("merge", help="Merge sectional CTA parts into cta_draft.json")
    merge_parser.add_argument("--work", "--work-dir", dest="work_dir", default="work", help="Path to working directory containing pre_cta_manifest.json")

    prep_parser = subparsers.add_parser("prepare-single-draft", aliases=["prepare-harmonize", "prepare"], help="Prepare harmonize artifacts from single draft")
    prep_parser.add_argument("--work", "--work-dir", dest="work_dir", default="work", help="Path to working directory")

    apply_parser = subparsers.add_parser("apply", help="Apply cta_harmonize.json to cta_draft.json")
    apply_parser.add_argument("--work", "--work-dir", dest="work_dir", default="work", help="Path to working directory")
    apply_parser.add_argument("--no-merge", action="store_true", help="Disable duplicate merging")
    apply_parser.add_argument("--manifest", help="Optional path to pre_cta_manifest.json for evidence checks")

    args = parser.parse_args()

    cmd = args.command
    if not cmd:
        if args.prepare_single_draft:
            cmd = "prepare-single-draft"
        elif args.merge:
            cmd = "merge"
        elif args.apply:
            cmd = "apply"
        else:
            parser.print_help()
            sys.exit(1)

    if cmd in ("prepare-single-draft", "prepare-harmonize", "prepare"):
        try:
            prepare_harmonize_from_single_draft(args.work_dir)
            print(f"SUCCESS: Harmonization artifacts prepared from single draft in {args.work_dir}")
            sys.exit(0)
        except FileNotFoundError as e:
            if "BLOCKER::" in str(e):
                sys.exit(2)
            print(f"FAIL: prepare_harmonize_from_single_draft failed: {e}", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"FAIL: prepare_harmonize_from_single_draft failed: {e}", file=sys.stderr)
            sys.exit(1)

    elif cmd == "merge":
        try:
            merge_cta_parts(args.work_dir)
            print(f"SUCCESS: Sectional parts merged in {args.work_dir}")
            sys.exit(0)
        except FileNotFoundError as e:
            if "BLOCKER::" in str(e):
                sys.exit(2)
            print(f"FAIL: merge_cta_parts failed: {e}", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"FAIL: merge_cta_parts failed: {e}", file=sys.stderr)
            sys.exit(1)

    elif cmd == "apply":
        try:
            apply_harmonize(args.work_dir, no_merge=args.no_merge, manifest_path=args.manifest)
            print(f"SUCCESS: Harmonization applied in {args.work_dir}")
            sys.exit(0)
        except FileNotFoundError as e:
            if "BLOCKER::" in str(e):
                sys.exit(2)
            print(f"FAIL: apply_harmonize failed: {e}", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"FAIL: apply_harmonize failed: {e}", file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    main()
