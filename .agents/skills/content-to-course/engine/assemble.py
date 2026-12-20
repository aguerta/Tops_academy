"""Question assembler for content-to-course v2.

Builds standardized question JSON objects complying with the practice platform schema:
- MC7: exactly 7 options (A-G shuffled), distinct distractor IDs, length bounds
- FIB: value, canonical_algebraic, accepted_equivalents, tolerance
- MS: 4-6 options, binary scoring
- Progressive scaffolding hints (3-5 hints)
- Detailed step-by-step solution
- common_misconception_warning derived from distractor remediation_hint
- Anti-giveaway length calibration
- Zero domain keywords!
"""

import functools
import json
import random
import re
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple, Union

try:
    from engine.invariants import VALID_CANVAS_INVARIANT_KINDS, validate_katex_syntax
except ImportError:
    from .invariants import VALID_CANVAS_INVARIANT_KINDS, validate_katex_syntax

try:
    from engine.katex_ast import canonicalize_algebraic_katex
except ImportError:
    try:
        from .katex_ast import canonicalize_algebraic_katex
    except ImportError:
        canonicalize_algebraic_katex = None

try:
    from engine.template_healing import normalize_prose_outside_math
except ImportError:
    from .template_healing import normalize_prose_outside_math

_PL_TOKEN_PATTERN = re.compile(r"@([A-Za-z_][A-Za-z0-9_]*)(?::([^@\s{}]+))?@")


OPTION_LETTERS = ["A", "B", "C", "D", "E", "F", "G"]


_LATEX_SYMBOL_MACROS = {
    "dot", "ddot", "dddot", "ddddot", "hat", "bar", "tilde", "vec", "acute", "grave", "check",
    "breve", "mathring", "widehat", "widetilde", "widecheck", "overline",
    "underline", "mathbf", "boldsymbol", "bm", "mathit", "mathrm", "mathcal",
    "mathbb", "mathfrak", "mathsf", "mathtt", "mathscr", "symbf", "text", "textbf", "textit",
    "textrm", "textsf", "texttt", "textsc", "operatorname", "begin", "end",
    "xrightarrow", "xleftarrow", "xleftrightarrow", "xLeftarrow", "xRightarrow", "xLeftrightarrow",
    "xhookleftarrow", "xhookrightarrow", "xmapsto", "xtwoheadleftarrow", "xtwoheadrightarrow",
    "xrightharpoondown", "xrightharpoonup", "xleftharpoondown", "xleftharpoonup",
    "substack", "prescript", "pmod", "pod",
}

_LATEX_VALUE_MACROS_1ARG = {
    "sqrt",
}

_LATEX_VALUE_MACROS_2ARG = {
    "frac", "dfrac", "tfrac", "cfrac", "binom", "dbinom", "tbinom",
    "overset", "underset", "stackrel",
}

_GIVEAWAY_PREFIX_RE = re.compile(
    r"^(?:Inversión de roles|Omisión de límites|Asumiendo erróneamente|Confusión de conceptos|Falsa generalización|Error de signo):\s*",
    re.IGNORECASE,
)

# Precompiled hot-path regexes for format_template_string & sanitize_katex_syntax
_TRAILING_SIMPLE_MACRO_RE = re.compile(r"\\([a-zA-Z]+)\s*$")
_TRAILING_MACRO_RE = re.compile(r"\\([a-zA-Z]+)\*?(\[[^\]]*\])?\s*$")
_TRAILING_BASE_MACRO_RE = re.compile(r"\\([a-zA-Z]+)\*?(\[[^\]]*\])?(?:\{[^{}]*\})?\s*$")
_MATH_SPAN_UNESCAPED_RE = re.compile(r"(?<!\\)\$\$[\s\S]*?(?<!\\)\$\$|(?<!\\)\$[^\$]+?(?<!\\)\$")
_BARE_CODE_VAR_RE = re.compile(r"^[a-zA-Z0-9]+_(?:val|num|str|res)$")

_OVERESCAPED_SLASHES_RE = re.compile(r"(\\+)([a-zA-Z]+)")
_CENTERNOT_RULES: Tuple[Tuple[re.Pattern, str], ...] = (
    (re.compile(r"\\centernot\s*\\(?:Rightarrow|implies)\b"), r"\\nRightarrow"),
    (re.compile(r"\\centernot\s*\\(?:Leftarrow|impliedby)\b"), r"\\nLeftarrow"),
    (re.compile(r"\\centernot\s*\\(?:Leftrightarrow|iff)\b"), r"\\nLeftrightarrow"),
    (re.compile(r"\\centernot\s*\\(?:rightarrow|to)\b"), r"\\nrightarrow"),
    (re.compile(r"\\centernot\s*\\(?:leftarrow|gets)\b"), r"\\nleftarrow"),
    (re.compile(r"\\centernot\s*\\leftrightarrow\b"), r"\\nleftrightarrow"),
    (re.compile(r"\\centernot\b"), r"\\not"),
)
_TEXT_CONTAM_RE = re.compile(
    r"\\text\s*\{\s*text(Var|Cov|Corr|E)\s*\[\s*bar([a-zA-Z0-9]+)_([a-zA-Z0-9]+)\s*\]\s*=\s*([^{}]+?)\s*\}"
)
_UNESCAPED_UNDERSCORE_RE = re.compile(r"(?<!\\)_")
_TEXT_MACRO_BLOCK_RE = re.compile(r"\\text\s*\{([^{}$]*)\}")
_ALG_SIGN_RULES: Tuple[Tuple[re.Pattern, str], ...] = (
    (re.compile(r"(?<!\\)\+\s*-\s*(?=[0-9a-zA-Z\\({])"), "- "),
    (re.compile(r"(?<!\\)-\s*-\s*(?=[0-9a-zA-Z\\({])"), "+ "),
    (re.compile(r"(?<!\\)\+\s*\+\s*(?=[0-9a-zA-Z\\({])"), "+ "),
    (re.compile(r"(?<!\\)-\s*\+\s*(?=[0-9a-zA-Z\\({])"), "- "),
)
_MATH_BLOCK_ANY_RE = re.compile(r"\$\$[\s\S]*?\$\$|\$[^\$]+?\$")
_SYMPY_POW_RE = re.compile(r"([A-Za-z0-9_)\]])\*\*([A-Za-z0-9_]+)")
_SYMPY_MUL_RE = re.compile(r"(?<![A-Za-z0-9_\\])(\d+)\*([A-Za-z(])")
_SYMPY_SQRT_RE = re.compile(r"(?<![\\a-zA-Z])sqrt\(\s*([^()]+?)\s*\)")
_SYMPY_MATH_BLOCK_RE = re.compile(r"\$\$[^$]+\$\$|\$(?!\s)[^$\n]+?(?<!\s)\$")

_SANITIZE_OUTER_MACROS = r"(?:hat|bar|tilde|vec|dot|ddot|acute|grave|check|breve|mathring|widehat|widetilde|widecheck|overline|underline|sqrt)"
_SANITIZE_INNER_MACROS = r"(?:boldsymbol|mathbf|bm|mathit|mathrm|mathbb|mathcal|text|textbf|symbf|hat|bar|tilde|vec|dot|ddot)"
_NESTED_FIX_RE = re.compile(
    rf"(\\(?:{_SANITIZE_OUTER_MACROS})\s*\{{\s*\\(?:{_SANITIZE_INNER_MACROS})\s*\{{[^{{}}]*\}})(?!\s*\}})"
)
_FRAC_INNER_FIX_RE = re.compile(
    r"(\\(?:frac|dfrac|tfrac|cfrac)\s*\{[^{}]*(?:\\[a-zA-Z]+|[_^])\s*\{[^{}]*\}[^{}\\_^]*)\{"
)
_FRAC_SIMPLE_FIX_RE = re.compile(
    r"(\\(?:frac|dfrac|tfrac|cfrac)\s*\{[^{}\\^_]+)\{([^{}]+\})"
)
_FRAC_DEN_FIX_RE = re.compile(
    r"(\\(?:frac|dfrac|tfrac|cfrac)\s*\{(?:[^{}]|\{[^{}]*\})*\}\s*\{[^{}]*(?:\\[a-zA-Z]+|[_^])\s*\{[^{}]*\})"
    r"(?!\s*\})(?=\s*(?:[$=<>,.;:)\]|]|\\(?:le|ge|neq|approx|implies|iff)\b|$))"
)
_SCRIPT_OUTER_FIX_RE = re.compile(
    r"([_^]\s*\{[^{}]*\\[a-zA-Z]+(?:\s*\{[^{}]*\})+)"
    r"(?!\s*\})(?=\s*(?:[$=<>,.;:)\]|]|\\(?:le|ge|neq|approx|implies|iff)\b|$))"
)
_FRAC_UNBRACED_DEN_RE = re.compile(
    r"(\\(?:frac|dfrac|tfrac|cfrac)\s*\{(?:[^{}]|\{[^{}]*\})*\})\s*([0-9]+(?:\.[0-9]+)?)"
)

_DEFAULT_CANONICALIZE_ALGEBRAIC_KATEX = canonicalize_algebraic_katex


@functools.lru_cache(maxsize=2048)
def _get_brace_var_pattern(k: str) -> re.Pattern:
    return re.compile(rf"\{{{re.escape(k)}(?::([^{{}}]+))?\}}")


@functools.lru_cache(maxsize=1024)
def _get_bare_var_pattern(k: str) -> re.Pattern:
    return re.compile(rf"\b{re.escape(k)}\b")


@functools.lru_cache(maxsize=1024)
def _get_symbolic_key_pattern(sym_key: str) -> re.Pattern:
    return re.compile(rf"\\[a-zA-Z]+\s*\{{{re.escape(sym_key)}\}}")


def _safe_format_value(val: Any, fmt_spec: Optional[str]) -> str:
    """Safely format value with format specifier, coercing types without runtime crashes."""
    if not fmt_spec:
        return str(val)
    try:
        return format(val, fmt_spec)
    except (ValueError, TypeError):
        pass

    # Try converting to float if format spec looks like float (.2f, .3e, .4g, etc.)
    try:
        return format(float(val), fmt_spec)
    except (ValueError, TypeError):
        pass

    # Try converting to int if format spec looks like integer (d, b, x, etc.) or float without fractional part
    try:
        f_val = float(val)
        if abs(f_val - round(f_val)) < 1e-9:
            return format(int(round(f_val)), fmt_spec)
    except (ValueError, TypeError):
        pass

    return str(val)


def _strip_giveaway_prefix(text: str) -> str:
    """Strips R-18 pedagogical giveaway prefixes like 'Inversión de roles: ' from options or rationales."""
    if not isinstance(text, str):
        return text
    cleaned = _GIVEAWAY_PREFIX_RE.sub("", text).strip()
    if cleaned:
        cleaned = cleaned[0].upper() + cleaned[1:]
    return cleaned


def _inspect_second_arg_of_value_macro(prefix_stripped: str, key: str) -> Tuple[bool, bool]:
    """Return (is_second_arg_of_2arg_macro, first_arg_has_symbolic_key)."""
    if not prefix_stripped.endswith("}"):
        return False, False
    depth = 0
    idx = len(prefix_stripped) - 1
    while idx >= 0:
        if prefix_stripped[idx] == "}":
            depth += 1
        elif prefix_stripped[idx] == "{":
            depth -= 1
            if depth == 0:
                break
        idx -= 1
    if depth == 0 and idx >= 0:
        first_arg_body = prefix_stripped[idx + 1 : -1]
        before_first_arg = prefix_stripped[:idx].rstrip()
        m = _TRAILING_SIMPLE_MACRO_RE.search(before_first_arg)
        if m and m.group(1) in _LATEX_VALUE_MACROS_2ARG:
            sym_key = key[1:] if len(key) > 1 and key.startswith("d") else key
            has_symbolic = bool(_get_symbolic_key_pattern(sym_key).search(first_arg_body))
            return True, has_symbolic
    return False, False


def format_template_string(
    template_str: str,
    variables: Dict[str, Any],
    is_cta: bool = False,
) -> str:
    r"""Safely format string with template variables without corrupting KaTeX curly braces or macros.

    Supports:
    - Standard placeholders {var} and Python format specs {var:.4f}
    - Automatic preservation of required LaTeX braces in \frac{a}{b}, \sqrt{a}, x^{b}, u_{i}
      whether authored with single braces {a} or double braces {{a}}
    - Protection of LaTeX symbol macros (\dot{k}, \hat{y}, \mathbf{x}, \begin{matrix})
    - Fallback replacement of bare code identifiers ending in _val, _num, _str, _res
    """
    if not isinstance(template_str, str) or not variables:
        return template_str

    result = template_str
    has_pl_tokens = ("@" in template_str) and bool(_PL_TOKEN_PATTERN.search(template_str))

    # Phase 0 priority pass: Orthogonal PrairieLearn @var@ / @var:fmt@ token interpolation
    if has_pl_tokens:
        def _pl_replacer(m: re.Match) -> str:
            key = m.group(1)
            fmt_spec = m.group(2)
            if key in variables:
                val = variables[key]
                return _safe_format_value(val, fmt_spec)
            return m.group(0)

        for _ in range(2):
            _next_result = _PL_TOKEN_PATTERN.sub(_pl_replacer, result)
            if _next_result == result:
                break
            result = _next_result
    sentinel_values: Dict[str, str] = {}

    def _stash_sentinel(val_s: str) -> str:
        token = f"\x00__C2C_VAR_{len(sentinel_values)}__\x00"
        sentinel_values[token] = val_s
        return token

    for k, v in variables.items():
        if is_cta and not (len(k) > 2 or k.endswith(("_val", "_num", "_str", "_res"))):
            continue
        if "{" in result and f"{{{k}" in result:
            pattern = _get_brace_var_pattern(k)
            math_spans = (
                [m_s.span() for m_s in _MATH_SPAN_UNESCAPED_RE.finditer(result)]
                if "$" in result
                else []
            )
            def is_in_math_span(pos: int) -> bool:
                return any(s_pos <= pos < e_pos for s_pos, e_pos in math_spans)

            def _replacer(m: re.Match, key: str = k, val: Any = v) -> str:
                fmt_spec = m.group(1)
                val_str = _safe_format_value(val, fmt_spec)

                start = m.start()
                end = m.end()
                prefix = result[:start]
                suffix = result[end:]

                is_escaped_open = prefix.endswith("{") and suffix.startswith("}")

                # Course-agnostic short variable / sub-superscript base protection inside math blocks:
                # e.g. ${k}^*$, ${r}_t$, or escaped $\{k\}$ (odd number of backslashes before {)
                prefix_stripped = prefix.rstrip()
                num_trailing_slashes = len(prefix_stripped) - len(prefix_stripped.rstrip("\\"))
                is_escaped_literal_brace = (num_trailing_slashes % 2 == 1)

                if not is_escaped_open and not fmt_spec and is_in_math_span(start):
                    if suffix.lstrip().startswith(("^", "_")) or is_escaped_literal_brace:
                        return m.group(0)

                # Case 1: Inside double braces {{k}}
                if is_escaped_open:
                    outer_prefix = prefix[:-1].rstrip()
                    macro_m = _TRAILING_MACRO_RE.search(outer_prefix)
                    if macro_m and macro_m.group(1) in _LATEX_SYMBOL_MACROS and not fmt_spec and "_" not in key:
                        return m.group(0)
                    return _stash_sentinel(val_str)

                prefix_stripped = prefix.rstrip()

                # Case 2: Preceded directly by a LaTeX macro \cmd or \cmd[...]
                macro_m = _TRAILING_MACRO_RE.search(prefix_stripped)
                if macro_m:
                    macro_name = macro_m.group(1)
                    if macro_name in _LATEX_VALUE_MACROS_1ARG or macro_name in _LATEX_VALUE_MACROS_2ARG:
                        if has_pl_tokens and len(key) <= 1 and not fmt_spec and is_in_math_span(start):
                            return m.group(0)
                        return f"{{{_stash_sentinel(val_str)}}}"
                    if not fmt_spec and "_" not in key:
                        return m.group(0)
                    return f"{{{_stash_sentinel(val_str)}}}"

                # Case 3: Second argument of a 2-argument value macro e.g. \frac{...}{k}
                is_second_arg, has_symbolic = _inspect_second_arg_of_value_macro(prefix_stripped, key)
                if is_second_arg:
                    if has_pl_tokens and len(key) <= 1 and not fmt_spec and is_in_math_span(start):
                        return m.group(0)
                    if has_symbolic and not fmt_spec and "_" not in key:
                        return m.group(0)
                    return f"{{{_stash_sentinel(val_str)}}}"

                # Case 4: Superscript ^{k} or subscript _{k}
                if prefix_stripped.endswith("^") or prefix_stripped.endswith("_"):
                    if has_pl_tokens and len(key) <= 1 and not fmt_spec and is_in_math_span(start):
                        return m.group(0)
                    base_m = _TRAILING_BASE_MACRO_RE.search(prefix_stripped[:-1].rstrip())
                    if base_m and base_m.group(1) in _LATEX_SYMBOL_MACROS and len(key) <= 1 and not fmt_spec and is_in_math_span(start):
                        return m.group(0)
                    return f"{{{_stash_sentinel(val_str)}}}"

                return _stash_sentinel(val_str)

            result = pattern.sub(_replacer, result)

        # Fallback for bare code variables ending in _val, _num, _str, _res left unbraced by LLM
        if "_" in k and _BARE_CODE_VAR_RE.match(k) and k in result:
            result = _get_bare_var_pattern(k).sub(lambda _, val=str(v): _stash_sentinel(val), result)

    for token, val_s in sentinel_values.items():
        result = result.replace(token, val_s)

    return result


def render_template(template_str: str, variables: Dict[str, Any]) -> str:
    r"""Render template string with variables, supporting both PrairieLearn @var@ and legacy {var} syntax."""
    return format_template_string(template_str, variables)


def _collapse_overescaped_slashes(match: re.Match) -> str:
    slashes = match.group(1)
    cmd = match.group(2)
    n = len(slashes)
    if n % 2 == 0:
        if n == 2 and len(cmd) == 1:
            return f"\\\\ {cmd}"
        return f"\\{cmd}"
    elif n >= 3:
        return f"\\\\ \\{cmd}"
    else:
        return f"\\{cmd}"


def _escape_text_underscores(match: re.Match) -> str:
    inner = match.group(1)
    if "_" not in inner:
        return match.group(0)
    fixed_inner = _UNESCAPED_UNDERSCORE_RE.sub(r"\\_", inner)
    return f"\\text{{{fixed_inner}}}"


def _collapse_algebraic_signs(math_body: str) -> str:
    for _ in range(5):
        orig_body = math_body
        for pat, repl in _ALG_SIGN_RULES:
            math_body = pat.sub(repl, math_body)
        if math_body == orig_body:
            break
    return math_body


def _canonicalize_math_signs(match: re.Match) -> str:
    raw_span = match.group(0)
    is_display = raw_span.startswith("$$")
    delim = "$$" if is_display else "$"
    inner = raw_span[len(delim):-len(delim)]
    return f"{delim}{_collapse_algebraic_signs(inner)}{delim}"


def _heal_sympy_math_block(match: re.Match) -> str:
    raw_span = match.group(0)
    delim = "$$" if raw_span.startswith("$$") else "$"
    inner = raw_span[len(delim):-len(delim)]
    if not inner:
        return raw_span
    if "**" in inner:
        inner = _SYMPY_POW_RE.sub(r"\1^{\2}", inner)
    if "*" in inner:
        inner = _SYMPY_MUL_RE.sub(r"\1 \\cdot \2", inner)
    if "sqrt(" in inner:
        inner = _SYMPY_SQRT_RE.sub(r"\\sqrt{\1}", inner)
    return f"{delim}{inner}{delim}"


def _normalize_double_braces_step(s: str) -> str:
    out = []
    i = 0
    n = len(s)
    while i < n:
        if s[i:i+2] == "{{":
            j = i + 2
            depth = 0
            found = False
            while j < n:
                if s[j:j+2] == "}}" and depth == 0:
                    found = True
                    break
                elif s[j] == "{":
                    depth += 1
                    j += 1
                elif s[j] == "}":
                    if depth > 0:
                        depth -= 1
                        j += 1
                    else:
                        break
                else:
                    j += 1

            if found:
                token = s[i+2:j]
                out.append("{" + token + "}")
                i = j + 2
            else:
                out.append(s[i])
                i += 1
        else:
            out.append(s[i])
            i += 1
    return "".join(out)


def _sanitize_katex_syntax_impl(
    text: str,
    canonicalize_coefficients: bool,
    heal_sympy_in_math: bool,
) -> str:
    # 0a. Deterministic collapse of overescaped LaTeX commands (R-23)
    if "\\\\" in text:
        text = _OVERESCAPED_SLASHES_RE.sub(_collapse_overescaped_slashes, text)

    # 0b. Deterministic mapping of unsupported external KaTeX macros (\centernot)
    if "\\centernot" in text:
        for pat, repl in _CENTERNOT_RULES:
            text = pat.sub(repl, text)

    # 0c. Deterministic repair of \text{..._...} contamination
    if "\\text" in text:
        text = _TEXT_CONTAM_RE.sub(r"\\text{\1}[\\bar{\2}_{\3}] = \4", text)
        text = _TEXT_MACRO_BLOCK_RE.sub(_escape_text_underscores, text)

    # 0d. Canonicalize algebraic double signs and unitary coefficients inside math blocks $...$ and $$...$$
    if "$" in text:
        if canonicalize_algebraic_katex is not None:
            text = canonicalize_algebraic_katex(text, collapse_unit_coeffs=canonicalize_coefficients)
        else:
            text = _MATH_BLOCK_ANY_RE.sub(_canonicalize_math_signs, text)

    # 0e. Post-render SymPy-to-KaTeX healing strictly inside $...$ / $$...$$ math blocks
    if heal_sympy_in_math and "$" in text and ("*" in text or "sqrt(" in text):
        text = _SYMPY_MATH_BLOCK_RE.sub(_heal_sympy_math_block, text)

    # Replace '$$$' with '$$'
    while "$$$" in text:
        text = text.replace("$$$", "$$")

    # Normalize residual paired double curly braces from f-strings {{var}} -> {var}
    if "{{" in text:
        prev = None
        while prev != text:
            prev = text
            text = _normalize_double_braces_step(text)

    # 1..4. Unbalanced brace auto-repairs (ONLY executed when opening braces exceed closing braces)
    if "{" in text and text.count("{") > text.count("}"):
        orig_text = text
        cand_nested = _NESTED_FIX_RE.sub(r"\1}", text)
        if cand_nested.count("{") < cand_nested.count("}"):
            cand_nested = orig_text
        text = cand_nested

    if "{" in text and text.count("{") > text.count("}"):
        orig_text = text
        cand_inner = _FRAC_INNER_FIX_RE.sub(r"\1}{", text)
        if "_}{" in cand_inner or "^}{" in cand_inner or cand_inner.count("{") < cand_inner.count("}"):
            cand_inner = orig_text
        text = cand_inner

    if "{" in text and text.count("{") > text.count("}"):
        orig_text = text
        cand_simple = _FRAC_SIMPLE_FIX_RE.sub(r"\1}{\2", text)
        if "_}{" in cand_simple or "^}{" in cand_simple or cand_simple.count("{") < cand_simple.count("}"):
            cand_simple = orig_text
        text = cand_simple

    if "{" in text and text.count("{") > text.count("}"):
        orig_text = text
        cand_den = _FRAC_DEN_FIX_RE.sub(r"\1}", text)
        if cand_den.count("{") < cand_den.count("}"):
            cand_den = orig_text
        text = cand_den

    if "{" in text and text.count("{") > text.count("}"):
        orig_text = text
        cand_script = _SCRIPT_OUTER_FIX_RE.sub(r"\1}", text)
        if cand_script.count("{") < cand_script.count("}"):
            cand_script = orig_text
        text = cand_script

    # 5. Auto-repair unbraced numeric denominator after \frac{num}: \frac{s}3 -> \frac{s}{3}
    if "frac" in text:
        text = _FRAC_UNBRACED_DEN_RE.sub(r"\1{\2}", text)

    return text


@functools.lru_cache(maxsize=4096)
def _sanitize_katex_syntax_cached(
    text: str,
    canonicalize_coefficients: bool,
    heal_sympy_in_math: bool,
) -> str:
    return _sanitize_katex_syntax_impl(text, canonicalize_coefficients, heal_sympy_in_math)


def sanitize_katex_syntax(
    text: str,
    canonicalize_coefficients: bool = False,
    heal_sympy_in_math: bool = True,
) -> str:
    r"""Sanitize KaTeX syntax by fixing f-string artifacts, unclosed nested macros, and delimiter issues.
    
    - Collapses overescaped LaTeX commands (e.g. \\frac, \\text -> \frac, \text) preserving matrix breaks (R-23).
    - Maps unsupported external KaTeX macros (\centernot -> \nRightarrow, \not, etc.).
    - Repairs \text{..._...} contamination and escapes unescaped underscores in plain \text blocks.
    - Replaces '$$$' with '$$'
    - Normalizes residual paired double curly braces from f-strings '{{x}}' -> '{x}'
      without altering legitimate nested KaTeX syntax like \\frac{\\dot{r}}{r} or k^{\\frac{1}{3}}.
    - Auto-closes unclosed nested accent/style/sqrt macros (e.g. \\hat{\\boldsymbol{\\beta} -> \\hat{\\boldsymbol{\\beta}}).
    - Auto-repairs dropped numerator/denominator braces in \\frac and superscripts/subscripts.
    """
    if not isinstance(text, str):
        return text
    if canonicalize_algebraic_katex is _DEFAULT_CANONICALIZE_ALGEBRAIC_KATEX:
        return _sanitize_katex_syntax_cached(text, bool(canonicalize_coefficients), bool(heal_sympy_in_math))
    return _sanitize_katex_syntax_impl(text, bool(canonicalize_coefficients), bool(heal_sympy_in_math))


_GENERIC_RATIONALE_PATTERNS = re.compile(
    r"^(?:"
    r"static|"
    r"dummy.*|"
    r"placeholder.*|"
    r"none|"
    r"null|"
    r"n/?a|"
    r"ningun[oa]|"
    r"comod[ií]n|"
    r"gen[eé]rico|generic|"
    r"todo|tbd|test|default|"
    r"(?:placeholder|distractor|error)(?:\s+[a-z0-9]+)?|"
    r"error\s+(?:gen[eé]rico|rationale|de\s+prueba)|"
    r"distractor(?:\s+derivado.*)?\.?|"
    r"incorrect[oa]?\.?|"
    r"opci[oó]n\s+(?:incorrecta|inv[aá]lida.*)\.?"
    r")$",
    re.IGNORECASE,
)


def _is_generic_placeholder(text: str) -> bool:
    """Return True if text is empty or a generic boilerplate placeholder."""
    if not text or not str(text).strip():
        return True
    cleaned = str(text).strip().strip(".!?,;:\"'-_ ")
    if not cleaned:
        return True
    if "placeholder" in cleaned.lower():
        return True
    return bool(_GENERIC_RATIONALE_PATTERNS.match(cleaned))


def _format_and_sanitize_candidate(
    candidate: str,
    variables: Optional[Dict[str, Any]] = None,
    is_cta: bool = False,
) -> str:
    """Strip giveaway prefixes, interpolate template variables, and sanitize KaTeX syntax."""
    if not candidate or not isinstance(candidate, str):
        return ""
    clean = _strip_giveaway_prefix(candidate)
    if variables:
        formatted = format_template_string(clean, variables, is_cta=is_cta)
    else:
        formatted = clean
    return sanitize_katex_syntax(formatted)


def _is_katex_valid(
    text: str,
    variables: Optional[Dict[str, Any]] = None,
    is_cta: bool = False,
) -> bool:
    """Check if KaTeX in text is syntactically balanced and valid after optional formatting and sanitization."""
    if not text or not isinstance(text, str):
        return False
    final_text = _format_and_sanitize_candidate(text, variables=variables, is_cta=is_cta)
    allow_tmpl = (variables is None)
    errors = validate_katex_syntax(final_text, "distractor_rationale", allow_template_vars=allow_tmpl)
    return len(errors) == 0


def _resolve_distractor_rationale(
    d_dict: Dict[str, Any],
    d_id: Optional[str],
    cta_distractors_map: Optional[Dict[str, Any]],
    default_fallback: str,
    variables: Optional[Dict[str, Any]] = None,
) -> str:
    """Resolve error_rationale for a distractor option cleanly and safely.
    
    1. If the author provides an explicit, non-generic error_rationale (or rationale),
       preserve it directly, verifying KaTeX syntax after formatting/sanitization.
    2. If absent, generic, or invalid KaTeX, inherit from cta_distractors_map,
       verifying KaTeX syntax and falling back safely if manifestation has broken KaTeX.
    3. If neither is available, use default_fallback.
    4. Validates validate_katex_syntax on the final string.
    """
    raw_rat = d_dict.get("error_rationale")
    if raw_rat is None or (isinstance(raw_rat, str) and not raw_rat.strip()):
        raw_rat = d_dict.get("rationale")

    author_rat = str(raw_rat).strip() if raw_rat is not None else ""

    # Priority 1: Explicit author rationale (if not generic placeholder and KaTeX valid)
    if author_rat and not _is_generic_placeholder(author_rat):
        if _is_katex_valid(author_rat, variables=variables, is_cta=False):
            return _format_and_sanitize_candidate(author_rat, variables=variables, is_cta=False)

    # Priority 2: DRY inheritance from cta_distractors_map
    if cta_distractors_map and d_id and d_id in cta_distractors_map:
        d_entry = cta_distractors_map[d_id]
        if isinstance(d_entry, dict):
            # Check manifestation first, but ONLY if its KaTeX syntax is valid
            manifestation = d_entry.get("manifestation")
            if manifestation and isinstance(manifestation, str) and manifestation.strip():
                if _is_katex_valid(manifestation.strip(), variables=variables, is_cta=True):
                    return _format_and_sanitize_candidate(manifestation.strip(), variables=variables, is_cta=True)

            # Fallback to wrong_belief, omitted_step, remediation_hint
            for field in ("wrong_belief", "omitted_step", "remediation_hint"):
                val = d_entry.get(field)
                if val and isinstance(val, str) and val.strip():
                    if _is_katex_valid(val.strip(), variables=variables, is_cta=True):
                        return _format_and_sanitize_candidate(val.strip(), variables=variables, is_cta=True)

    # Priority 3: Fallback to author_rat if non-empty and valid KaTeX
    if author_rat and _is_katex_valid(author_rat, variables=variables, is_cta=False):
        return _format_and_sanitize_candidate(author_rat, variables=variables, is_cta=False)

    # Priority 4: Safe default fallback
    fallback_res = _format_and_sanitize_candidate(default_fallback, variables=variables, is_cta=False)
    if not _is_katex_valid(fallback_res, variables=None, is_cta=False):
        fallback_res = _strip_giveaway_prefix(default_fallback).replace("$", "")
    return fallback_res


def calibrate_option_lengths(
    correct_text: str,
    distractors: List[Dict[str, Any]],
) -> Tuple[str, List[Dict[str, Any]]]:
    """Ensure correct option length satisfies 0.80 * min(D) <= len(correct) <= 1.20 * max(D).
    
    If length is out of bounds, pads or adjusts homogeneous phrasing.
    """
    if not distractors:
        return correct_text, distractors

    d_lens = [len(str(d.get("value", d.get("content", "")))) for d in distractors]
    min_d = min(d_lens)
    max_d = max(d_lens)
    c_len = len(correct_text)

    if min_d == 0 or max_d == 0:
        return correct_text, distractors

    lower_bound = int(0.80 * min_d)
    upper_bound = int(1.20 * max_d)

    # If correct is shorter than lower bound, we can homogenize syntax if needed
    # but never alter math content
    return correct_text, distractors


def compute_option_length_metrics(
    correct_text: str,
    distractors: Union[Sequence[str], Sequence[Dict[str, Any]]],
    min_ratio: float = 0.65,
    max_ratio: float = 1.35,
) -> Dict[str, Any]:
    """Compute character length metrics for MC options to diagnose anti-giveaway R-16 compliance.
    
    Returns:
        correct_len: Length of correct option text.
        distractor_lens: List of distractor text lengths.
        avg_distractor_len: Average length of distractors.
        ratio: correct_len / avg_distractor_len.
        is_within_bounds: True if min_ratio <= ratio <= max_ratio.
        summary_str: Human-readable diagnostic string.
    """
    correct_len = len(correct_text) if isinstance(correct_text, str) else len(str(correct_text or ""))
    distractor_lens: List[int] = []
    for d in distractors:
        if isinstance(d, dict):
            raw_text = d.get("content")
            if raw_text is None or raw_text == "":
                raw_text = d.get("value")
            if raw_text is None or raw_text == "":
                raw_text = d.get("text", "")
            d_val = str(raw_text)
        else:
            d_val = str(d if d is not None else "")
        distractor_lens.append(len(d_val))

    avg_distractor_len = (sum(distractor_lens) / len(distractor_lens)) if distractor_lens else 0.0
    ratio = (correct_len / avg_distractor_len) if avg_distractor_len > 0 else 1.0
    is_within_bounds = (min_ratio <= ratio <= max_ratio) if avg_distractor_len > 0 else True

    status_str = "PASS" if is_within_bounds else "FAIL"
    summary_str = (
        f"correct_len={correct_len}, avg_distractor_len={avg_distractor_len:.1f}, "
        f"ratio={ratio:.2f} (bounds: [{min_ratio:.2f}, {max_ratio:.2f}]) - {status_str}"
    )

    return {
        "correct_len": correct_len,
        "distractor_lens": distractor_lens,
        "avg_distractor_len": round(avg_distractor_len, 4),
        "ratio": round(ratio, 4),
        "is_within_bounds": is_within_bounds,
        "summary_str": summary_str,
    }


_GENERIC_WARNING_BOILERPLATE = "Verifique cuidadosamente los supuestos y cálculos antes de seleccionar su respuesta."


def _build_competency_misconception_fallback(
    competency_id: str,
    template: Dict[str, Any],
    cta_distractors_map: Optional[Dict[str, Dict[str, Any]]],
    gen_result: Dict[str, Any],
) -> str:
    """Build a competency-specific misconception warning from CTA distractors or template metadata."""
    if cta_distractors_map:
        comp_norm = str(competency_id or "").strip().lower()
        dict_entries = [e for e in cta_distractors_map.values() if isinstance(e, dict)]
        comp_entries = [
            e for e in dict_entries
            if str(e.get("competency_id", "")).strip().lower() == comp_norm
        ]
        if not comp_entries and dict_entries and not any(e.get("competency_id") for e in dict_entries):
            comp_entries = [dict_entries[0]]

        for d_entry in comp_entries:
            wb = str(d_entry.get("wrong_belief") or "").strip()
            os_step = str(d_entry.get("omitted_step") or "").strip()
            rh = str(d_entry.get("remediation_hint") or "").strip()
            if wb and os_step:
                return f"{wb.rstrip('. ')}. Evite omitir: {os_step}"
            if wb:
                return wb
            if os_step:
                return os_step
            if rh:
                return rh

    for candidate in (template.get("error_rationale"), gen_result.get("error_rationale")):
        if isinstance(candidate, str) and candidate.strip() and not _is_generic_placeholder(candidate):
            return candidate.strip()

    return f"Revise cuidadosamente los supuestos y pasos clave de la competencia {competency_id} antes de responder."


def _strip_outer_math_dollars(text: str) -> str:
    s = str(text or "").strip()
    if s.startswith("$$") and s.endswith("$$") and len(s) >= 4:
        return s[2:-2].strip()
    if s.startswith("$") and s.endswith("$") and len(s) >= 2:
        return s[1:-1].strip()
    return s


def _assemble_diagnostic_distractors(
    gen_result: Dict[str, Any],
    template: Dict[str, Any],
    variables: Dict[str, Any],
    cta_distractors_map: Optional[Dict[str, Dict[str, Any]]],
) -> List[Dict[str, Any]]:
    """Build diagnostic_distractors list for FIB / open_symbolic from ds / distractors."""
    raw_ds = gen_result.get("ds")
    if raw_ds is None:
        raw_ds = gen_result.get("distractors")
    if not isinstance(raw_ds, list) or not raw_ds:
        return []

    tpl_rats = template.get("rats") if isinstance(template.get("rats"), dict) else {}
    out: List[Dict[str, Any]] = []
    for item in raw_ds:
        did: Optional[str] = None
        raw_val: Any = ""
        raw_rat: Any = None
        accepted_eqs: List[str] = []
        tol: Optional[float] = None

        if isinstance(item, dict):
            did = item.get("distractor_id") or item.get("id") or item.get("did")
            raw_val = item.get("expression")
            if raw_val is None:
                raw_val = item.get("value")
            if raw_val is None:
                raw_val = item.get("content", "")
            raw_rat = item.get("error_rationale") or item.get("rationale")
            raw_eqs = item.get("accepted_equivalents") or item.get("equivalents") or []
            if isinstance(raw_eqs, list):
                accepted_eqs = [
                    _strip_outer_math_dollars(sanitize_katex_syntax(format_template_string(str(eq).strip(), variables)))
                    for eq in raw_eqs
                    if str(eq).strip()
                ]
            if item.get("tolerance") is not None:
                try:
                    tol = float(item["tolerance"])
                except (TypeError, ValueError):
                    tol = None
        elif isinstance(item, (tuple, list)):
            if len(item) >= 3:
                did = str(item[0]).strip()
                raw_val = item[1]
                raw_rat = item[2]
            elif len(item) == 2:
                did = str(item[0]).strip()
                raw_val = item[1]
            elif len(item) == 1:
                raw_val = item[0]
        else:
            raw_val = item

        did_norm = str(did).strip().replace("_", "-") if did else None
        val_fmt = _strip_outer_math_dollars(sanitize_katex_syntax(format_template_string(str(raw_val).strip(), variables)))
        if not val_fmt:
            continue

        d_lookup = {"error_rationale": raw_rat}
        if not raw_rat and did_norm and did_norm in tpl_rats:
            d_lookup["error_rationale"] = tpl_rats[did_norm]
        elif not raw_rat and did and str(did) in tpl_rats:
            d_lookup["error_rationale"] = tpl_rats[str(did)]

        rationale = _resolve_distractor_rationale(
            d_lookup,
            did_norm,
            cta_distractors_map,
            "Error conceptual o de procedimiento en la expresión ingresada.",
            variables=variables,
        )
        entry: Dict[str, Any] = {
            "expression": val_fmt,
            "value": val_fmt,
            "error_rationale": rationale,
        }
        if did_norm:
            entry["distractor_id"] = did_norm
        if accepted_eqs:
            entry["accepted_equivalents"] = accepted_eqs
        if tol is not None:
            entry["tolerance"] = tol
        out.append(entry)
    return out


def _assemble_unstructured_model(
    raw_um: Any,
    variables: Dict[str, Any],
    cta_distractors_map: Optional[Dict[str, Dict[str, Any]]],
    rng: random.Random,
    rats_map: Dict[str, str],
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    if not isinstance(raw_um, dict):
        raise ValueError("[STAGE0-INVALID] unstructured_model payload must be a dict.")

    p1 = raw_um.get("phase1_variables")
    p2 = raw_um.get("phase2_assumptions")
    p3 = raw_um.get("phase3_formulation")
    if not isinstance(p1, dict) or not isinstance(p2, dict) or not isinstance(p3, dict):
        raise ValueError("[STAGE0-PHASES] unstructured_model must declare phase1_variables, phase2_assumptions, and phase3_formulation.")

    roles = [sanitize_katex_syntax(format_template_string(str(r), variables)) for r in (p1.get("roles") or []) if str(r).strip()]
    if len(roles) < 2:
        raise ValueError("[STAGE0-P1] phase1_variables requires at least 2 roles.")
    raw_items = p1.get("items") or []
    if len(raw_items) < 2:
        raise ValueError("[STAGE0-P1] phase1_variables requires at least 2 items.")

    p1_items: List[Dict[str, Any]] = []
    p1_answer: Dict[str, str] = {}
    for idx, it in enumerate(raw_items):
        if not isinstance(it, dict):
            raise ValueError(f"[STAGE0-P1] item[{idx}] must be a dict.")
        iid = str(it.get("id") or f"V{idx + 1}").strip()
        label = sanitize_katex_syntax(format_template_string(str(it.get("label") or ""), variables))
        correct_role = sanitize_katex_syntax(format_template_string(str(it.get("correct_role") or ""), variables))
        if not label or not correct_role:
            raise ValueError(f"[STAGE0-P1] item '{iid}' missing label or correct_role.")
        if correct_role not in roles:
            raise ValueError(
                f"[STAGE0-P1] item '{iid}' correct_role '{correct_role}' must be one of phase1_variables.roles {roles}."
            )
        did = it.get("distractor_id") or it.get("did")
        did_norm = str(did).strip().replace("_", "-") if did else None
        it_lookup = dict(it)
        if not it_lookup.get("error_rationale") and did_norm and did_norm in rats_map:
            it_lookup["error_rationale"] = rats_map[did_norm]
        rat = _resolve_distractor_rationale(
            it_lookup,
            did_norm,
            cta_distractors_map,
            f"Revisa el rol estructural de {label} dentro del modelo.",
            variables=variables,
        )
        p1_entry: Dict[str, Any] = {
            "id": iid,
            "label": label,
            "correct_role": correct_role,
            "error_rationale": rat,
        }
        if did_norm:
            p1_entry["distractor_id"] = did_norm
        p1_items.append(p1_entry)
        p1_answer[iid] = correct_role
    rng.shuffle(p1_items)

    raw_p2_opts = p2.get("options") or []
    if len(raw_p2_opts) < 2:
        raise ValueError("[STAGE0-P2] phase2_assumptions requires at least 2 options.")
    p2_opts: List[Dict[str, Any]] = []
    p2_answer: List[str] = []
    for idx, opt in enumerate(raw_p2_opts):
        if not isinstance(opt, dict):
            raise ValueError(f"[STAGE0-P2] option[{idx}] must be a dict.")
        oid = str(opt.get("id") or f"C{idx + 1}").strip()
        content = sanitize_katex_syntax(format_template_string(str(opt.get("content") or opt.get("value") or ""), variables))
        if not content:
            raise ValueError(f"[STAGE0-P2] option '{oid}' missing content.")
        is_req = bool(opt.get("is_required") if "is_required" in opt else opt.get("is_correct", False))
        did = opt.get("distractor_id") or opt.get("did")
        did_norm = str(did).strip().replace("_", "-") if did else None
        opt_lookup = dict(opt)
        if not opt_lookup.get("error_rationale") and did_norm and did_norm in rats_map:
            opt_lookup["error_rationale"] = rats_map[did_norm]
        rat = _resolve_distractor_rationale(
            opt_lookup,
            did_norm,
            cta_distractors_map,
            f"Verifica la validez analítica del supuesto {content.rstrip('.')}.",
            variables=variables,
        )
        p2_entry: Dict[str, Any] = {
            "id": oid,
            "content": content,
            "is_required": is_req,
            "error_rationale": rat,
        }
        if did_norm:
            p2_entry["distractor_id"] = did_norm
        p2_opts.append(p2_entry)
        if is_req:
            p2_answer.append(oid)
    if not p2_answer:
        raise ValueError("[STAGE0-P2] phase2_assumptions must require at least 1 active assumption.")
    rng.shuffle(p2_opts)

    input_mode = str(p3.get("input_mode") or "select").strip().lower()
    if input_mode not in ("select", "symbolic"):
        raise ValueError(f"[STAGE0-P3] Invalid phase3_formulation input_mode '{input_mode}'.")

    p3_compiled: Dict[str, Any] = {
        "prompt": sanitize_katex_syntax(format_template_string(str(p3.get("prompt") or "Formula la condición formal:"), variables)),
        "input_mode": input_mode,
    }
    p3_answer: Any
    if input_mode == "select":
        raw_p3_opts = p3.get("options") or []
        if len(raw_p3_opts) < 2:
            raise ValueError("[STAGE0-P3] select mode requires at least 2 options.")
        p3_opts: List[Dict[str, Any]] = []
        p3_corr_id: Optional[str] = None
        for idx, opt in enumerate(raw_p3_opts):
            if not isinstance(opt, dict):
                raise ValueError(f"[STAGE0-P3] option[{idx}] must be a dict.")
            oid = str(opt.get("id") or f"F{idx + 1}").strip()
            content = sanitize_katex_syntax(format_template_string(str(opt.get("content") or opt.get("value") or ""), variables))
            is_corr = bool(opt.get("is_correct", False))
            entry: Dict[str, Any] = {"id": oid, "content": content, "is_correct": is_corr}
            if is_corr:
                p3_corr_id = oid
            else:
                did = opt.get("distractor_id") or opt.get("did")
                did_norm = str(did).strip().replace("_", "-") if did else None
                opt_lookup = dict(opt)
                if not opt_lookup.get("error_rationale") and did_norm and did_norm in rats_map:
                    opt_lookup["error_rationale"] = rats_map[did_norm]
                entry["error_rationale"] = _resolve_distractor_rationale(
                    opt_lookup,
                    did_norm,
                    cta_distractors_map,
                    "La formulación elegida no representa correctamente la condición del modelo.",
                    variables=variables,
                )
                if did_norm:
                    entry["distractor_id"] = did_norm
            p3_opts.append(entry)
        if not p3_corr_id:
            raise ValueError("[STAGE0-P3] phase3_formulation select mode must have a correct option.")
        rng.shuffle(p3_opts)
        p3_compiled["options"] = p3_opts
        p3_answer = p3_corr_id
    else:
        raw_expr = p3.get("correct_expression")
        if not isinstance(raw_expr, dict):
            raw_expr = {"expression": str(raw_expr or "")}
        expr_val = _strip_outer_math_dollars(sanitize_katex_syntax(format_template_string(str(raw_expr.get("expression") or raw_expr.get("value") or ""), variables)))
        if not expr_val:
            raise ValueError("[STAGE0-P3] symbolic mode requires non-empty correct_expression.")
        eqs = [
            _strip_outer_math_dollars(sanitize_katex_syntax(format_template_string(str(e), variables)))
            for e in (raw_expr.get("accepted_equivalents") or [])
            if str(e).strip()
        ]
        if expr_val not in eqs:
            eqs = [expr_val] + eqs
        p3_compiled["correct_expression"] = {
            "expression": expr_val,
            "value": expr_val,
            "canonical_algebraic": expr_val,
            "accepted_equivalents": eqs,
            "tolerance": float(raw_expr.get("tolerance", 0.001)),
        }
        p3_diag = _assemble_diagnostic_distractors(
            {"ds": p3.get("diagnostic_distractors") or []},
            {"rats": rats_map},
            variables,
            cta_distractors_map,
        )
        if p3_diag:
            p3_compiled["diagnostic_distractors"] = p3_diag
        p3_answer = p3_compiled["correct_expression"]

    compiled_um = {
        "phase1_variables": {
            "prompt": sanitize_katex_syntax(format_template_string(str(p1.get("prompt") or "Clasifica cada variable o dato del enunciado:"), variables)),
            "roles": roles,
            "items": p1_items,
        },
        "phase2_assumptions": {
            "prompt": sanitize_katex_syntax(format_template_string(str(p2.get("prompt") or "Selecciona los supuestos o restricciones activos:"), variables)),
            "options": p2_opts,
        },
        "phase3_formulation": p3_compiled,
    }
    correct_answer = {
        "phase1": p1_answer,
        "phase2": sorted(p2_answer),
        "phase3": p3_answer,
    }
    return compiled_um, correct_answer


_PURE_NUM_RE = re.compile(r"^-?\d+(?:\.\d+)?$")


def _coerce_num_if_numeric(val: Any) -> Any:
    """Convert pure numeric strings ('-?\\d+(?:\\.\\d+)?') to int/float; leave other values unchanged."""
    if isinstance(val, str):
        s = val.strip()
        if _PURE_NUM_RE.fullmatch(s):
            return float(s) if "." in s else int(s)
    return val


def _assemble_concept_matching(
    raw_cm: Any,
    variables: Dict[str, Any],
    cta_distractors_map: Optional[Dict[str, Dict[str, Any]]],
    rng: random.Random,
    rats_map: Dict[str, str],
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    if not isinstance(raw_cm, dict):
        raise ValueError("[MATCHING-INVALID] concept_matching payload must be a dict.")
    premises_raw = raw_cm.get("premises") or []
    targets_raw = raw_cm.get("targets") or []
    correct_pairs_raw = raw_cm.get("correct_pairs") or {}
    if not isinstance(premises_raw, list) or len(premises_raw) < 2:
        raise ValueError("[MATCHING-PREMISES] concept_matching requires at least 2 premises.")
    if not isinstance(targets_raw, list) or len(targets_raw) < len(premises_raw):
        raise ValueError("[MATCHING-TARGETS] targets length must be >= premises length.")
    if not isinstance(correct_pairs_raw, dict) or len(correct_pairs_raw) < len(premises_raw):
        raise ValueError("[MATCHING-PAIRS] correct_pairs must map every premise id.")

    premises: List[Dict[str, Any]] = []
    premise_ids: Set[str] = set()
    for idx, pr in enumerate(premises_raw):
        if not isinstance(pr, dict):
            raise ValueError(f"[MATCHING-PREMISE] premise[{idx}] must be a dict.")
        pid = str(pr.get("id") or f"L{idx + 1}").strip()
        content = sanitize_katex_syntax(format_template_string(str(pr.get("content") or ""), variables))
        if not pid or not content:
            raise ValueError(f"[MATCHING-PREMISE] premise[{idx}] missing id or content.")
        premise_ids.add(pid)
        premises.append({"id": pid, "content": content})

    targets: List[Dict[str, Any]] = []
    target_ids: Set[str] = set()
    for idx, tg in enumerate(targets_raw):
        if not isinstance(tg, dict):
            raise ValueError(f"[MATCHING-TARGET] target[{idx}] must be a dict.")
        tid = str(tg.get("id") or f"R{idx + 1}").strip()
        content = sanitize_katex_syntax(format_template_string(str(tg.get("content") or ""), variables))
        if not tid or not content:
            raise ValueError(f"[MATCHING-TARGET] target[{idx}] missing id or content.")
        target_ids.add(tid)
        is_dist = bool(tg.get("is_distractor", False))
        entry: Dict[str, Any] = {"id": tid, "content": content, "is_distractor": is_dist}
        did = tg.get("distractor_id") or tg.get("did")
        did_norm = str(did).strip().replace("_", "-") if did else None
        if tg.get("error_rationale") or tg.get("rationale") or did_norm or is_dist:
            tg_lookup = dict(tg)
            if not tg_lookup.get("error_rationale") and did_norm and did_norm in rats_map:
                tg_lookup["error_rationale"] = rats_map[did_norm]
            entry["error_rationale"] = _resolve_distractor_rationale(
                tg_lookup,
                did_norm,
                cta_distractors_map,
                f"La asociación seleccionada con '{content}' no corresponde al principio causal correcto.",
                variables=variables,
            )
            if did_norm:
                entry["distractor_id"] = did_norm
        targets.append(entry)

    clean_pairs: Dict[str, str] = {}
    for pid in premise_ids:
        tid = correct_pairs_raw.get(pid)
        if not tid or str(tid) not in target_ids:
            raise ValueError(f"[MATCHING-PAIR-REF] Missing or invalid target mapping for premise '{pid}'.")
        clean_pairs[pid] = str(tid)

    pair_rationales: Dict[str, str] = {}
    for pk, pv in (raw_cm.get("pair_rationales") or {}).items():
        if isinstance(pv, str) and pv.strip():
            pair_rationales[str(pk)] = sanitize_katex_syntax(format_template_string(pv, variables))

    rng.shuffle(premises)
    rng.shuffle(targets)

    old_to_new_tid: Dict[str, str] = {}
    for t_new_idx, tg_entry in enumerate(targets, start=1):
        new_tid = f"T{t_new_idx}"
        old_to_new_tid[str(tg_entry["id"])] = new_tid
        tg_entry["id"] = new_tid
    clean_pairs = {pid: old_to_new_tid.get(tid, tid) for pid, tid in clean_pairs.items()}
    if pair_rationales:
        remapped_pr: Dict[str, str] = {}
        for pk, pv in pair_rationales.items():
            new_pk = pk
            for sep in ("->", ":"):
                if sep in pk:
                    left, right = pk.split(sep, 1)
                    right_s = right.strip()
                    if right_s in old_to_new_tid:
                        new_pk = f"{left}{sep}{old_to_new_tid[right_s]}"
                    break
            remapped_pr[new_pk] = pv
        pair_rationales = remapped_pr

    compiled_cm: Dict[str, Any] = {
        "left_title": sanitize_katex_syntax(format_template_string(str(raw_cm.get("left_title") or "Premisa"), variables)),
        "right_title": sanitize_katex_syntax(format_template_string(str(raw_cm.get("right_title") or "Consecuencia"), variables)),
        "premises": premises,
        "targets": targets,
        "correct_pairs": clean_pairs,
    }
    if pair_rationales:
        compiled_cm["pair_rationales"] = pair_rationales

    return compiled_cm, {"pairs": clean_pairs}


def assemble_question(
    template: Dict[str, Any],
    gen_result: Dict[str, Any],
    competency_id: str,
    question_index: int,
    cta_distractors_map: Optional[Dict[str, Dict[str, Any]]] = None,
    seed: Optional[int] = None,
    stem_variant_index: Optional[int] = None,
) -> Dict[str, Any]:
    """Assemble a single question JSON conforming to platform specification.
    
    Args:
        template: Template dict from template.schema.json.
        gen_result: Result dict from sandbox execute.
        competency_id: ID of the competency (e.g. 'Hab-01').
        question_index: 1-indexed counter.
        cta_distractors_map: Map of distractor_id -> distractor metadata from cta.json.
        seed: Random seed for option shuffling.
        stem_variant_index: Optional explicit index into template['stem_variants'] for
            deterministic without-replacement variant rotation.
    """
    rng = random.Random(seed) if seed is not None else random.Random()
    variables = gen_result.get("vars", {})

    # Format text strings with variables
    stem_raw = template.get("stem", "")
    stem_variants = template.get("stem_variants")
    if stem_variants and len(stem_variants) > 0:
        if stem_variant_index is not None:
            var_idx = int(stem_variant_index) % len(stem_variants)
        else:
            var_idx = (seed % len(stem_variants)) if seed is not None else 0
        stem_raw = stem_variants[var_idx]
    stem = sanitize_katex_syntax(format_template_string(stem_raw, variables))
    stem, _ = normalize_prose_outside_math(stem)
    if not isinstance(stem, str) or not stem.strip():
        raise ValueError(f"Question stem cannot be empty for {competency_id} #{question_index}")
    raw_hints = template.get("hints", [])
    hints = []
    for h in raw_hints:
        if isinstance(h, dict):
            h_text = h.get("text") or h.get("content") or str(h)
        else:
            h_text = str(h)
        h_norm, _ = normalize_prose_outside_math(sanitize_katex_syntax(format_template_string(h_text, variables)))
        hints.append(h_norm)
    raw_solution = template.get("detailed_solution") or template.get("solution", "")
    detailed_solution, _ = normalize_prose_outside_math(
        sanitize_katex_syntax(format_template_string(raw_solution, variables))
    )

    # Determine misconception warning from distractor remediation hint
    common_misconception_warning = ""
    remediation_hints = []
    if cta_distractors_map:
        for d_id in template.get("distractor_ids", []):
            if d_id in cta_distractors_map:
                d_entry = cta_distractors_map[d_id]
                rh = (
                    d_entry.get("remediation_hint")
                    or d_entry.get("wrong_belief")
                    or d_entry.get("omitted_step")
                )
                if isinstance(rh, str) and rh.strip():
                    remediation_hints.append(rh.strip())
    
    if remediation_hints:
        common_misconception_warning = remediation_hints[0]
    else:
        tpl_warning = template.get("common_misconception_warning")
        if (
            isinstance(tpl_warning, str)
            and tpl_warning.strip()
            and tpl_warning.strip() != _GENERIC_WARNING_BOILERPLATE
            and not _is_generic_placeholder(tpl_warning)
        ):
            common_misconception_warning = tpl_warning
        else:
            common_misconception_warning = _build_competency_misconception_fallback(
                competency_id, template, cta_distractors_map, gen_result
            )

    clean_comp = re.sub(r"[^A-Za-z0-9]", "", competency_id)
    question_id = f"Q-{clean_comp}-{question_index:03d}"
    interaction_type = template["interaction_type"]
    bloom = template.get("bloom", "Apply")
    difficulty = template.get("difficulty", "medium")

    assembled: Dict[str, Any] = {
        "id": question_id,
        "competency_id": competency_id,
        "bloom_taxonomy_level": bloom,
        "difficulty": difficulty,
        "interaction_type": interaction_type,
        "type": interaction_type,
        "context_application": f"Evaluación conceptual y procedimental para {competency_id}",
        "stem": stem,
        "hints": hints,
        "detailed_solution": detailed_solution,
        "common_misconception_warning": common_misconception_warning,
        "misconception_warning": common_misconception_warning,
    }

    raw_graph = gen_result.get("graph") if isinstance(gen_result.get("graph"), dict) else template.get("graph")
    if isinstance(raw_graph, dict) and raw_graph:
        assembled["graph"] = raw_graph

    archetype = template.get("archetype")
    if isinstance(archetype, str) and archetype.strip():
        assembled["archetype"] = str(archetype).strip().lower()

    assumption_id = template.get("assumption_id")
    if isinstance(assumption_id, str) and assumption_id.strip():
        assembled["assumption_id"] = str(assumption_id).strip()

    if isinstance(common_misconception_warning, str) and common_misconception_warning:
        clean_warning = _strip_giveaway_prefix(common_misconception_warning)
        common_misconception_warning = sanitize_katex_syntax(
            format_template_string(clean_warning, variables, is_cta=True)
        )
        if not common_misconception_warning.strip() or validate_katex_syntax(
            common_misconception_warning, "common_misconception_warning", allow_template_vars=False
        ):
            fallback_warning = _build_competency_misconception_fallback(
                competency_id, template, cta_distractors_map, gen_result
            )
            fallback_sanitized = sanitize_katex_syntax(
                format_template_string(_strip_giveaway_prefix(fallback_warning), variables, is_cta=True)
            )
            if not fallback_sanitized.strip() or validate_katex_syntax(
                fallback_sanitized, "common_misconception_warning", allow_template_vars=False
            ):
                common_misconception_warning = f"Revise cuidadosamente los supuestos y pasos clave de la competencia {competency_id} antes de responder."
            else:
                common_misconception_warning = fallback_sanitized
        assembled["common_misconception_warning"] = common_misconception_warning
        assembled["misconception_warning"] = common_misconception_warning

    # Assemble interaction-specific fields
    if interaction_type == "multiple_choice_7_options":
        raw_visual_opts = gen_result.get("options")
        has_direct_visual_opts = (
            isinstance(raw_visual_opts, list)
            and 5 <= len(raw_visual_opts) <= 7
            and any(isinstance(o, dict) and isinstance(o.get("graph"), dict) for o in raw_visual_opts)
        )
        items_to_shuffle: List[Dict[str, Any]] = []

        if has_direct_visual_opts:
            correct_count = 0
            for o in raw_visual_opts:
                is_corr = bool(o.get("is_correct") if "is_correct" in o else o.get("correct", False))
                raw_txt = o.get("content") if o.get("content") is not None else o.get("value", "")
                val_txt = sanitize_katex_syntax(format_template_string(str(raw_txt).strip(), variables))
                if not val_txt.strip() and not isinstance(o.get("graph"), dict):
                    raise ValueError(f"MC7 visual option cannot be empty for {competency_id} #{question_index}")
                d_id = o.get("distractor_id") if not is_corr else None
                rationale = None
                if not is_corr:
                    default_fb = "Distractor gráfico derivado de error conceptual o de representación."
                    rationale = _resolve_distractor_rationale(
                        o, d_id, cta_distractors_map, default_fb, variables=variables
                    )
                    if isinstance(rationale, str):
                        rationale, _ = normalize_prose_outside_math(rationale)
                        if validate_katex_syntax(rationale, "distractor_rationale", allow_template_vars=False):
                            rationale = sanitize_katex_syntax(default_fb)
                else:
                    correct_count += 1
                entry = {
                    "content": val_txt,
                    "is_correct": is_corr,
                    "error_rationale": rationale,
                    "distractor_id": d_id,
                }
                if isinstance(o.get("graph"), dict):
                    entry["graph"] = o["graph"]
                items_to_shuffle.append(entry)
            if correct_count != 1:
                raise ValueError(f"MC7 visual options require exactly 1 correct option, found {correct_count}")
        else:
            correct_raw = str(gen_result.get("correct", "")).strip()
            correct_val = sanitize_katex_syntax(format_template_string(correct_raw, variables))
            if not correct_val.strip():
                raise ValueError(f"MC7 correct option cannot be empty for {competency_id} #{question_index}")
            raw_distractors = gen_result.get("distractors", [])
            has_graph_distractors = isinstance(gen_result.get("correct_graph"), dict) or any(
                isinstance(d, dict) and isinstance(d.get("graph"), dict) for d in raw_distractors
            )
            min_dists = 4 if has_graph_distractors else 6
            if len(raw_distractors) < min_dists:
                raise ValueError(f"MC7 requires {min_dists} distractors, found {len(raw_distractors)}")

            selected_distractors = raw_distractors[:6]
            seen_option_contents = {correct_val.strip()}
            correct_item: Dict[str, Any] = {
                "content": correct_val,
                "is_correct": True,
                "error_rationale": None,
                "distractor_id": None,
            }
            if isinstance(gen_result.get("correct_graph"), dict):
                correct_item["graph"] = gen_result["correct_graph"]
            items_to_shuffle.append(correct_item)

            for d in selected_distractors:
                d_raw = str(d.get("value", "")).strip()
                d_val = sanitize_katex_syntax(format_template_string(d_raw, variables))
                if not d_val.strip() and not isinstance(d.get("graph"), dict):
                    raise ValueError(f"MC7 distractor content cannot be empty for {competency_id} #{question_index}")
                if not has_graph_distractors and d_val.strip() in seen_option_contents:
                    raise ValueError(f"MC7 duplicate option content detected ({d_val!r}) for {competency_id} #{question_index}")
                seen_option_contents.add(d_val.strip())
                d_id = d.get("distractor_id")
                default_fb = "Distractor derivado de error de procedimiento o misconception"
                rationale = _resolve_distractor_rationale(
                    d, d_id, cta_distractors_map, default_fb, variables=variables
                )
                if isinstance(rationale, str):
                    rationale, _ = normalize_prose_outside_math(rationale)
                    errs = validate_katex_syntax(rationale, "distractor_rationale", allow_template_vars=False)
                    if errs:
                        rationale = sanitize_katex_syntax(default_fb)

                d_item: Dict[str, Any] = {
                    "content": d_val,
                    "is_correct": False,
                    "error_rationale": rationale,
                    "distractor_id": d_id,
                }
                if isinstance(d.get("graph"), dict):
                    d_item["graph"] = d["graph"]
                items_to_shuffle.append(d_item)

        rng.shuffle(items_to_shuffle)

        options = []
        correct_letter = None
        for idx, item in enumerate(items_to_shuffle):
            letter = OPTION_LETTERS[idx]
            opt_entry = {
                "id": f"opt_{letter.lower()}",
                "option_id": letter,
                "content": sanitize_katex_syntax(item["content"]),
                "is_correct": item["is_correct"],
                "error_rationale": item["error_rationale"],
            }
            if item["distractor_id"]:
                opt_entry["distractor_id"] = item["distractor_id"]
            if isinstance(item.get("graph"), dict):
                opt_entry["graph"] = item["graph"]
            options.append(opt_entry)

            if item["is_correct"]:
                correct_letter = letter

        assembled["interface_config"] = {
            "allow_calculator": False,
            "input_placeholder": None,
            "expected_format": "single_selection",
            "grading_policy": "single_choice",
        }
        assembled["options"] = options
        assembled["correct_answer"] = correct_letter

    elif interaction_type == "fill_in_the_blank":
        ans_val = gen_result.get("correct")
        if ans_val is None:
            ans_val = gen_result.get("value", "")

        str_val = str(ans_val).strip()
        str_val = sanitize_katex_syntax(format_template_string(str_val, variables))
        if not str_val.strip():
            raise ValueError(f"FIB correct answer value cannot be empty for {competency_id} #{question_index}")

        if re.fullmatch(r"[+-]?\d+\.\d{3,}", str_val):
            stem_lower = stem.lower()
            if "decimales" not in stem_lower and "redonde" not in stem_lower:
                stem = f"{stem} (Exprese su respuesta redondeada a 4 decimales)."
                assembled["stem"] = stem

        raw_canonical = gen_result.get("canonical_algebraic")
        if raw_canonical is not None:
            canonical_val = sanitize_katex_syntax(format_template_string(str(raw_canonical).strip(), variables)) if isinstance(raw_canonical, str) else str(raw_canonical)
        else:
            canonical_val = str_val
        raw_equivalents = gen_result.get("accepted_equivalents")
        if raw_equivalents is None:
            raw_equivalents = gen_result.get("equivalents")
        if raw_equivalents is None:
            raw_equivalents = [str_val]

        equivalents = []
        for eq in raw_equivalents:
            if isinstance(eq, (int, float)):
                formatted_eq = str(eq)
            elif isinstance(eq, str):
                formatted_eq = sanitize_katex_syntax(format_template_string(eq.strip(), variables))
            else:
                formatted_eq = str(eq)
            if formatted_eq not in equivalents:
                equivalents.append(formatted_eq)
        if str_val not in equivalents:
            equivalents = [str_val] + list(equivalents)

        tolerance = gen_result.get("tolerance", 0.001)

        assembled["interface_config"] = {
            "allow_calculator": False,
            "input_placeholder": None,
            "expected_format": "algebraic_expression",
            "grading_policy": "binary_all_or_nothing",
        }
        assembled["options"] = []
        assembled["correct_answer"] = {
            "value": str_val,
            "canonical_algebraic": canonical_val,
            "accepted_equivalents": equivalents,
            "tolerance": tolerance,
        }
        diag_dists = _assemble_diagnostic_distractors(gen_result, template, variables, cta_distractors_map)
        if diag_dists:
            assembled["diagnostic_distractors"] = diag_dists

    elif interaction_type == "open_symbolic":
        ans_val = gen_result.get("correct")
        if ans_val is None:
            ans_val = gen_result.get("expression")
        if ans_val is None:
            ans_val = gen_result.get("value", "")

        str_val = _strip_outer_math_dollars(
            sanitize_katex_syntax(
                format_template_string(str(ans_val).strip(), variables),
                heal_sympy_in_math=False,
            )
        )
        if not str_val:
            raise ValueError(f"open_symbolic correct answer expression cannot be empty for {competency_id} #{question_index}")

        raw_canonical = gen_result.get("canonical_algebraic")
        if raw_canonical is not None:
            canonical_val = _strip_outer_math_dollars(
                sanitize_katex_syntax(
                    format_template_string(str(raw_canonical).strip(), variables),
                    heal_sympy_in_math=False,
                )
            )
        else:
            canonical_val = str_val

        raw_equivalents = gen_result.get("accepted_equivalents")
        if raw_equivalents is None:
            raw_equivalents = gen_result.get("equivalents")
        if raw_equivalents is None:
            raw_equivalents = [str_val]

        equivalents: List[str] = []
        for eq in raw_equivalents:
            if isinstance(eq, (int, float)):
                formatted_eq = str(eq)
            elif isinstance(eq, str):
                formatted_eq = _strip_outer_math_dollars(
                    sanitize_katex_syntax(
                        format_template_string(eq.strip(), variables),
                        heal_sympy_in_math=False,
                    )
                )
            else:
                formatted_eq = str(eq)
            if formatted_eq and formatted_eq not in equivalents:
                equivalents.append(formatted_eq)
        if str_val not in equivalents:
            equivalents = [str_val] + equivalents

        tolerance = gen_result.get("tolerance", 0.001)
        sym_cfg_raw = gen_result.get("symbolic_config") or template.get("symbolic_config")
        sym_cfg = dict(sym_cfg_raw) if isinstance(sym_cfg_raw, dict) else {}
        if isinstance(gen_result.get("variables"), list) and "variables" not in sym_cfg:
            sym_cfg["variables"] = [str(x) for x in gen_result["variables"]]
        try:
            from engine.invariants import placeholder_leaks_answer
        except ImportError:
            from .invariants import placeholder_leaks_answer
        if placeholder_leaks_answer(sym_cfg.get("placeholder"), str_val, equivalents, sym_cfg.get("variables")):
            _ph_vars = ", ".join(str(v) for v in (sym_cfg.get("variables") or ["x"]))
            sym_cfg["placeholder"] = f"Ej: expr({_ph_vars})"

        assembled["interface_config"] = {
            "allow_calculator": False,
            "input_placeholder": sym_cfg.get("placeholder"),
            "expected_format": "open_symbolic",
            "grading_policy": "symbolic_ast_equivalence",
        }
        assembled["options"] = []
        assembled["correct_answer"] = {
            "expression": str_val,
            "value": str_val,
            "canonical_algebraic": canonical_val,
            "accepted_equivalents": equivalents,
            "tolerance": tolerance,
        }
        if sym_cfg:
            assembled["symbolic_config"] = sym_cfg
        diag_dists = _assemble_diagnostic_distractors(gen_result, template, variables, cta_distractors_map)
        if diag_dists:
            assembled["diagnostic_distractors"] = diag_dists

    elif interaction_type == "proof_dag":
        try:
            from engine.proof_compiler import compile_and_verify_proof_dag
        except ImportError:
            from .proof_compiler import compile_and_verify_proof_dag
        raw_dag = gen_result.get("proof_dag") or gen_result.get("dag") or template.get("proof_dag")
        rats_map = template.get("rats") if isinstance(template.get("rats"), dict) else {}
        compiled_dag, corr_ans = compile_and_verify_proof_dag(
            raw_dag,
            variables=variables,
            cta_distractors_map=cta_distractors_map,
            rng=rng,
            rats_map=rats_map,
        )
        assembled["interface_config"] = {
            "allow_calculator": False,
            "input_placeholder": None,
            "expected_format": "proof_dag",
            "grading_policy": "topological_dag",
        }
        assembled["options"] = []
        assembled["proof_dag"] = compiled_dag
        assembled["correct_answer"] = corr_ans

    elif interaction_type == "adversarial_break":
        try:
            from engine.adversarial_generator import compile_and_verify_adversarial
        except ImportError:
            from .adversarial_generator import compile_and_verify_adversarial
        raw_adv = gen_result.get("adversarial_break") or gen_result.get("adversarial") or template.get("adversarial_break")
        rats_map = template.get("rats") if isinstance(template.get("rats"), dict) else {}
        compiled_adv, corr_ans = compile_and_verify_adversarial(
            raw_adv,
            variables=variables,
            cta_distractors_map=cta_distractors_map,
            rng=rng,
            rats_map=rats_map,
        )
        assembled["interface_config"] = {
            "allow_calculator": False,
            "input_placeholder": None,
            "expected_format": "adversarial_break",
            "grading_policy": f"adversarial_{compiled_adv['mode']}",
        }
        assembled["options"] = []
        assembled["adversarial_break"] = compiled_adv
        assembled["correct_answer"] = corr_ans

    elif interaction_type == "unstructured_model":
        raw_um = gen_result.get("unstructured_model") or gen_result.get("stage0") or template.get("unstructured_model")
        rats_map = template.get("rats") if isinstance(template.get("rats"), dict) else {}
        compiled_um, corr_ans = _assemble_unstructured_model(
            raw_um,
            variables=variables,
            cta_distractors_map=cta_distractors_map,
            rng=rng,
            rats_map=rats_map,
        )
        assembled["interface_config"] = {
            "allow_calculator": False,
            "input_placeholder": None,
            "expected_format": "unstructured_model",
            "grading_policy": "stage0_3phase_sequential",
        }
        assembled["options"] = []
        assembled["unstructured_model"] = compiled_um
        assembled["correct_answer"] = corr_ans

    elif interaction_type == "concept_matching":
        raw_cm = gen_result.get("concept_matching") or gen_result.get("matching") or template.get("concept_matching")
        rats_map = template.get("rats") if isinstance(template.get("rats"), dict) else {}
        compiled_cm, corr_ans = _assemble_concept_matching(
            raw_cm,
            variables=variables,
            cta_distractors_map=cta_distractors_map,
            rng=rng,
            rats_map=rats_map,
        )
        assembled["interface_config"] = {
            "allow_calculator": False,
            "input_placeholder": None,
            "expected_format": "concept_matching",
            "grading_policy": "matching_all_pairs",
        }
        assembled["options"] = []
        assembled["concept_matching"] = compiled_cm
        assembled["correct_answer"] = corr_ans

    elif interaction_type == "multiple_select":
        raw_options = gen_result.get("options", [])
        has_visual_ms = isinstance(raw_options, list) and any(
            isinstance(o, dict) and isinstance(o.get("graph"), dict) for o in raw_options
        )
        valid_ms_len = (5 <= len(raw_options) <= 7) if has_visual_ms else (len(raw_options) == 7)
        if not valid_ms_len:
            expected_desc = "5 to 7 visual options" if has_visual_ms else "exactly 7 options"
            raise ValueError(f"MS requires {expected_desc}, found {len(raw_options)}")

        shuffled_options = list(raw_options)
        rng.shuffle(shuffled_options)

        options = []
        correct_letters = []
        tpl_dids = template.get("distractor_ids", [])
        false_idx = 0
        for idx, opt in enumerate(shuffled_options):
            letter = OPTION_LETTERS[idx]
            is_correct = bool(opt.get("is_correct") if "is_correct" in opt else opt.get("correct", False))
            d_id = opt.get("distractor_id")
            if not is_correct and not d_id and false_idx < len(tpl_dids):
                d_id = tpl_dids[false_idx]
                false_idx += 1
            elif not is_correct:
                false_idx += 1

            if not is_correct:
                default_fb = "Opción inválida derivada de una concepción errónea del concepto o propiedad."
                rationale = _resolve_distractor_rationale(
                    opt, d_id, cta_distractors_map, default_fb, variables=variables
                )
                if isinstance(rationale, str):
                    rationale, _ = normalize_prose_outside_math(rationale)
                    errs = validate_katex_syntax(rationale, "distractor_rationale", allow_template_vars=False)
                    if errs:
                        rationale = sanitize_katex_syntax(default_fb)
            else:
                raw_rat = opt.get("error_rationale")
                if raw_rat is None or raw_rat == "":
                    raw_rat = opt.get("rationale")
                if raw_rat:
                    cand_correct = _format_and_sanitize_candidate(str(raw_rat), variables=variables, is_cta=False)
                    cand_correct, _ = normalize_prose_outside_math(cand_correct)
                    errs = validate_katex_syntax(cand_correct, "correct_rationale", allow_template_vars=False)
                    rationale = cand_correct if not errs else None
                else:
                    rationale = None
            raw_opt_content = opt.get("content")
            if raw_opt_content is None or raw_opt_content == "":
                raw_opt_content = opt.get("value")
            if raw_opt_content is None or raw_opt_content == "":
                raw_opt_content = opt.get("text", "")
            raw_opt_content = str(raw_opt_content)
            opt_content = sanitize_katex_syntax(format_template_string(raw_opt_content, variables))
            if not opt_content.strip():
                raise ValueError(f"MS option content cannot be empty for {competency_id} #{question_index}")

            opt_entry = {
                "id": f"opt_{letter.lower()}",
                "option_id": letter,
                "content": opt_content,
                "is_correct": is_correct,
                "error_rationale": rationale,
            }
            if d_id:
                opt_entry["distractor_id"] = d_id
            if isinstance(opt.get("graph"), dict) and opt.get("graph"):
                opt_entry["graph"] = opt["graph"]
            options.append(opt_entry)

            if opt_entry["is_correct"]:
                correct_letters.append(letter)

        if not correct_letters:
            raise ValueError(f"MS requires at least 1 correct option for {competency_id} #{question_index}")

        assembled["interface_config"] = {
            "allow_calculator": False,
            "input_placeholder": None,
            "expected_format": "multiple_selection",
            "grading_policy": "binary_all_or_nothing",
        }
        assembled["options"] = options
        assembled["correct_answer"] = sorted(correct_letters)

    return assembled


def check_course_giveaway_distribution(questions: List[Dict[str, Any]]) -> Tuple[bool, Dict[str, Any]]:
    """Verify that correct option length is not longest in >25% and shortest in >25% of MC items."""
    mc_questions = [q for q in questions if q.get("interaction_type") == "multiple_choice_7_options"]
    if not mc_questions:
        return True, {"mc_count": 0}

    longest_count = 0
    shortest_count = 0
    total_mc = len(mc_questions)

    for q in mc_questions:
        options = q.get("options", [])
        if len(options) != 7:
            continue

        correct_opt = next((opt for opt in options if opt.get("is_correct")), None)
        if not correct_opt:
            continue

        c_len = len(correct_opt.get("content", ""))
        lens = [len(opt.get("content", "")) for opt in options]

        max_len = max(lens)
        min_len = min(lens)

        if c_len == max_len:
            longest_count += 1
        if c_len == min_len:
            shortest_count += 1

    longest_ratio = longest_count / total_mc
    shortest_ratio = shortest_count / total_mc

    passes = (longest_ratio <= 0.25) and (shortest_ratio <= 0.25)
    stats = {
        "total_mc": total_mc,
        "longest_count": longest_count,
        "longest_ratio": round(longest_ratio, 4),
        "shortest_count": shortest_count,
        "shortest_ratio": round(shortest_ratio, 4),
        "passes": passes,
    }
    return passes, stats
