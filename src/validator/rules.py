"""Structural, pedagogical, and referential integrity rules (Pass 2).

Implements:
- R-05: Duplicate Competency IDs (ERR_DUP_COMPETENCY)
- R-06: Duplicate Question IDs (ERR_DUP_QUESTION)
- R-07: Missing Competency Reference (ERR_MISSING_COMPETENCY)
- R-08: Question count minimums: Skill >= 30 (ERR_COUNT_SKILL)
- R-09: Question count minimums: Fact/Concept >= 20 (ERR_COUNT_CONCEPT)
- R-10: Multiple choice option count == 7 (ERR_MC_COUNT)
- R-11: Multiple choice correct count == 1 (ERR_MC_CORRECT)
- R-12: Multiple select option count between 4 and 6 (ERR_MS_COUNT)
- R-13: Multiple select correct count between 1 and n-1 (ERR_MS_CORRECT)
- R-14: Hint count scaffolding between 3 and 5 (ERR_HINT_COUNT)
- R-04: Answer key presence for fill_in_the_blank (ERR_MISSING_ANSWER)
Extended Quality Rules:
- R-17: Formative Rationale without Placeholders (ERR_PLACEHOLDER_RATIONALE)
- R-18: Confinement of Psychometric Meta-Information, Boilerplate and Padding (ERR_META_GIVEAWAY, ERR_SYNTHETIC_BOILERPLATE, ERR_SYNTHETIC_PAD)
- R-19: Answer Leak Prevention in Fill-in-the-Blank (ERR_ANSWER_LEAK)
- R-20: LaTeX Syntax, Delimiters, Double Braces, Unreplaced Vars, and Prose Overflow (ERR_LATEX_SYNTAX, ERR_KATEX_PROSE_OVERFLOW)
- R-22: Mandatory Diagnostic Error Rationale in Multiple Select (ERR_MS_MISSING_RATIONALE)
- R-23: KaTeX Over-escape, Unsupported Macros, and Inline Linebreak (ERR_LATEX_OVERESCAPE, ERR_LATEX_INLINE_NEWLINE, ERR_LATEX_UNSUPPORTED_MACRO)
- R-24: Vacuous Quantifiers bound to Numeric Constants (ERR_VACUOUS_QUANTIFIER)
- R-25: Socratic Hint Answer Leak in Hints 1-2 (ERR_HINT_ANSWER_LEAK_S12)
- R-26: Option Parenthetical Design Telltales (ERR_OPTION_PARENTHETICAL_TELLTALE)
- R-27: Newton Differential Dot over Numeric Literals (ERR_NUMERIC_NEWTON_DOT)
- R-28: Atlas v2 Graph QA Rules (ERR_GRAPH_SCHEMA, ERR_GRAPH_OPT_COUNT, ERR_GRAPH_DUP_OPT, ERR_GRAPH_OOB, ERR_GRAPH_SPOILER, ERR_GRAPH_TRIVIAL, ERR_GRAPH_REDUNDANT_EQ)
Strict Mode Rules:
- S-01: Step-by-step solution required (ERR_STRICT_MISSING_SOLUTION)
- S-02: Misconception warning required (ERR_STRICT_MISSING_MISCONCEPTION)
- S-03: Explicit difficulty required (ERR_STRICT_MISSING_DIFFICULTY)
"""
from __future__ import annotations

import re
from collections import Counter
from typing import Any
from .models import ValidationError
from .graph_rules import collect_graph_issues, has_visual_options



def check_semantic_rules(data: dict[str, Any], strict: bool = False) -> list[ValidationError]:
    """Validates structural and pedagogical rules on parsed course data."""
    errors: list[ValidationError] = []

    competencies = data.get("competencies")
    questions = data.get("questions")

    if not isinstance(competencies, list) or not isinstance(questions, list):
        # Schema validator handles non-list structure
        return errors

    # --- Rule R-05: Duplicate Competency IDs ---
    seen_comp_ids: set[str] = set()
    for comp in competencies:
        if isinstance(comp, dict) and "id" in comp:
            comp_id = comp["id"]
            if comp_id in seen_comp_ids:
                errors.append(ValidationError(
                    rule_id="R-05",
                    code="ERR_DUP_COMPETENCY",
                    message=f"Duplicate competency ID found: '{comp_id}'",
                    item_id=comp_id
                ))
            else:
                seen_comp_ids.add(comp_id)

    # --- Rule R-06: Duplicate Question IDs ---
    seen_q_ids: set[str] = set()
    for q in questions:
        if isinstance(q, dict) and "id" in q:
            q_id = q["id"]
            if q_id in seen_q_ids:
                errors.append(ValidationError(
                    rule_id="R-06",
                    code="ERR_DUP_QUESTION",
                    message=f"Duplicate question ID found: '{q_id}'",
                    item_id=q_id
                ))
            else:
                seen_q_ids.add(q_id)

    # --- Rule R-07: Referential Integrity (Competency Reference) ---
    declared_comp_ids = {c["id"] for c in competencies if isinstance(c, dict) and "id" in c}
    q_counts_by_comp: Counter[str] = Counter()

    for q in questions:
        if not isinstance(q, dict):
            continue
        q_id = q.get("id", "UNKNOWN")
        comp_id = q.get("competency_id")
        if not comp_id and isinstance(q.get("competency_ref"), dict):
            comp_id = q["competency_ref"].get("id")

        if comp_id:
            if comp_id not in declared_comp_ids:
                errors.append(ValidationError(
                    rule_id="R-07",
                    code="ERR_MISSING_COMPETENCY",
                    message=f"Question '{q_id}' references unknown competency '{comp_id}'",
                    item_id=q_id
                ))
            else:
                q_counts_by_comp[comp_id] += 1
        else:
            errors.append(ValidationError(
                rule_id="R-07",
                code="ERR_MISSING_COMPETENCY",
                message=f"Question '{q_id}' has no competency_id specified",
                item_id=q_id
            ))

    # --- Rules R-08 & R-09: Minimum Questions per Competency ---
    for comp in competencies:
        if not isinstance(comp, dict) or "id" not in comp:
            continue
        c_id = comp["id"]
        category = comp.get("category", "")
        count = q_counts_by_comp[c_id]

        if category == "Skill":
            if count < 30:
                errors.append(ValidationError(
                    rule_id="R-08",
                    code="ERR_COUNT_SKILL",
                    message=f"Competency '{c_id}' (category 'Skill') has {count} questions; minimum required is 30",
                    item_id=c_id
                ))
        elif category in ("Fact", "Concept"):
            if count < 20:
                errors.append(ValidationError(
                    rule_id="R-09",
                    code="ERR_COUNT_CONCEPT",
                    message=f"Competency '{c_id}' (category '{category}') has {count} questions; minimum required is 20",
                    item_id=c_id
                ))

    # --- Rules R-10 through R-14 & R-04: Per-Question Structural Constraints ---
    for q in questions:
        if not isinstance(q, dict):
            continue
        q_id = q.get("id", "UNKNOWN")
        itype = q.get("interaction_type")
        options = q.get("options")
        hints = q.get("hints")

        # R-14: Hint Count Scaffolding
        if isinstance(hints, list):
            h_count = len(hints)
            if h_count < 3 or h_count > 5:
                errors.append(ValidationError(
                    rule_id="R-14",
                    code="ERR_HINT_COUNT",
                    message=f"Question '{q_id}' has {h_count} hints; must have between 3 and 5 hints",
                    item_id=q_id
                ))

        # R-10 & R-11: Multiple Choice (textual: exactly 7 options; Nivel B visual: 5..6 options; 1 correct)
        if itype == "multiple_choice_7_options":
            if isinstance(options, list):
                n_opts = len(options)
                is_visual_mc = has_visual_options(q)
                valid_mc_count = (5 <= n_opts <= 6) if is_visual_mc else (n_opts == 7)
                if not valid_mc_count:
                    expected_desc = "between 5 and 6 options (Nivel B visual)" if is_visual_mc else "exactly 7 options"
                    errors.append(ValidationError(
                        rule_id="R-10",
                        code="ERR_MC_COUNT",
                        message=f"Question '{q_id}' has {n_opts} options; multiple-choice items must have {expected_desc}",
                        item_id=q_id
                    ))
                k_correct = sum(1 for opt in options if isinstance(opt, dict) and opt.get("is_correct") is True)
                if k_correct != 1:
                    errors.append(ValidationError(
                        rule_id="R-11",
                        code="ERR_MC_CORRECT",
                        message=f"Question '{q_id}' has {k_correct} correct options; multiple-choice items must have exactly 1 correct option",
                        item_id=q_id
                    ))
            else:
                errors.append(ValidationError(
                    rule_id="R-10",
                    code="ERR_MC_COUNT",
                    message=f"Question '{q_id}' has 0 options; multiple-choice items must have exactly 7 options",
                    item_id=q_id
                ))

        # R-12 & R-13: Multiple Select
        # strict=True: textual == 7 options (2..5 correct); Nivel B visual == 5..6 options (2..min(5, n-1) correct)
        # strict=False: legacy compatibility (4 to 7 options, 1 to n-1 correct)
        elif itype == "multiple_select":
            if isinstance(options, list):
                n_opts = len(options)
                is_visual_ms = has_visual_options(q)
                if strict:
                    valid_ms_count = (5 <= n_opts <= 6) if is_visual_ms else (n_opts == 7)
                    if not valid_ms_count:
                        expected_desc = "between 5 and 6 options (Nivel B visual)" if is_visual_ms else "exactly 7 options"
                        errors.append(ValidationError(
                            rule_id="R-12",
                            code="ERR_MS_COUNT",
                            message=f"Question '{q_id}' has {n_opts} options; multiple-select items must have {expected_desc}",
                            item_id=q_id
                        ))
                elif n_opts < 4 or n_opts > 7:
                    errors.append(ValidationError(
                        rule_id="R-12",
                        code="ERR_MS_COUNT",
                        message=f"Question '{q_id}' has {n_opts} options; multiple-select items must have between 4 and 7 options",
                        item_id=q_id
                    ))
                if n_opts > 0:
                    k_correct = sum(1 for opt in options if isinstance(opt, dict) and opt.get("is_correct") is True)
                    if strict:
                        max_k = min(5, n_opts - 1) if is_visual_ms else 5
                        if k_correct < 2 or k_correct > max_k:
                            errors.append(ValidationError(
                                rule_id="R-13",
                                code="ERR_MS_CORRECT",
                                message=f"Question '{q_id}' has {k_correct} correct options out of {n_opts}; multiple-select items must have between 2 and {max_k} correct options",
                                item_id=q_id
                            ))
                    elif k_correct < 1 or k_correct >= n_opts:
                        errors.append(ValidationError(
                            rule_id="R-13",
                            code="ERR_MS_CORRECT",
                            message=f"Question '{q_id}' has {k_correct} correct options out of {n_opts}; multiple-select items must have between 1 and n-1 correct options",
                            item_id=q_id
                        ))
            else:
                errors.append(ValidationError(
                    rule_id="R-12",
                    code="ERR_MS_COUNT",
                    message=f"Question '{q_id}' has 0 options; multiple-select items must have {'exactly 7' if strict else 'between 4 and 7'} options",
                    item_id=q_id
                ))

        # R-04: Fill-in-the-Blank & Open Symbolic Answer Key Validation
        elif itype in ("fill_in_the_blank", "open_symbolic"):
            ans = q.get("correct_answer")
            is_valid_ans = False

            if isinstance(ans, str) and bool(ans.strip()):
                is_valid_ans = True
            elif isinstance(ans, (int, float)) and not isinstance(ans, bool):
                is_valid_ans = True
            elif isinstance(ans, list) and len(ans) > 0 and any(isinstance(x, str) and bool(x.strip()) for x in ans):
                is_valid_ans = True
            elif isinstance(ans, dict) and len(ans) > 0:
                val = ans.get("value")
                expr = ans.get("expression")
                canon = ans.get("canonical_algebraic")
                has_valid_val = (
                    (isinstance(val, str) and bool(val.strip()))
                    or (isinstance(val, (int, float)) and not isinstance(val, bool))
                    or (isinstance(val, list) and len(val) > 0 and any(isinstance(x, str) and bool(x.strip()) for x in val))
                )
                has_valid_expr = isinstance(expr, str) and bool(expr.strip())
                has_valid_canon = isinstance(canon, str) and bool(canon.strip())
                if has_valid_val or has_valid_expr or has_valid_canon:
                    is_valid_ans = True

            if not is_valid_ans:
                errors.append(ValidationError(
                    rule_id="R-04",
                    code="ERR_MISSING_ANSWER",
                    message=f"Question '{q_id}' of type '{itype}' must specify a valid non-empty 'correct_answer' with expression or value",
                    item_id=q_id
                ))

        # R-04: Structured Bloom Superior modalities
        elif itype == "proof_dag":
            dag = q.get("proof_dag")
            steps = dag.get("steps") if isinstance(dag, dict) else None
            valid_steps = [s for s in (steps or []) if isinstance(s, dict) and not s.get("is_fallacy")]
            if not isinstance(dag, dict) or not isinstance(steps, list) or len(valid_steps) < 2:
                errors.append(ValidationError(
                    rule_id="R-04",
                    code="ERR_SCHEMA",
                    message=f"Question '{q_id}' of type 'proof_dag' must provide 'proof_dag.steps' with at least 2 valid steps",
                    item_id=q_id
                ))
        elif itype == "adversarial_break":
            adv = q.get("adversarial_break")
            mode = adv.get("mode") if isinstance(adv, dict) else None
            ok_adv = isinstance(adv, dict) and (
                (mode == "find_fallacy" and isinstance(adv.get("steps"), list) and len(adv["steps"]) >= 2)
                or (mode == "counterexample" and isinstance(adv.get("inputs"), list) and isinstance(adv.get("predicates"), list) and isinstance(adv.get("sample_witness"), dict))
            )
            if not ok_adv:
                errors.append(ValidationError(
                    rule_id="R-04",
                    code="ERR_SCHEMA",
                    message=f"Question '{q_id}' of type 'adversarial_break' must declare valid 'find_fallacy' or 'counterexample' specification",
                    item_id=q_id
                ))
        elif itype == "unstructured_model":
            um = q.get("unstructured_model")
            ok_um = (
                isinstance(um, dict)
                and isinstance(um.get("phase1_variables"), dict)
                and isinstance(um.get("phase2_assumptions"), dict)
                and isinstance(um.get("phase3_formulation"), dict)
            )
            if not ok_um:
                errors.append(ValidationError(
                    rule_id="R-04",
                    code="ERR_SCHEMA",
                    message=f"Question '{q_id}' of type 'unstructured_model' must declare phase1_variables, phase2_assumptions, and phase3_formulation",
                    item_id=q_id
                ))
        elif itype == "invariant_canvas":
            ic = q.get("invariant_canvas")
            mode = ic.get("mode") if isinstance(ic, dict) else None
            ok_ic = isinstance(ic, dict) and (
                (mode == "cartesian" and isinstance(ic.get("invariants"), list) and len(ic["invariants"]) >= 1)
                or (mode == "tree" and isinstance(ic.get("nodes"), list) and isinstance(ic.get("edges"), list) and isinstance(ic.get("tree_invariants"), dict))
            )
            if not ok_ic:
                errors.append(ValidationError(
                    rule_id="R-04",
                    code="ERR_SCHEMA",
                    message=f"Question '{q_id}' of type 'invariant_canvas' must declare a valid 'cartesian' or 'tree' specification",
                    item_id=q_id
                ))
        elif itype == "concept_matching":
            cm = q.get("concept_matching")
            ok_cm = (
                isinstance(cm, dict)
                and isinstance(cm.get("premises"), list) and len(cm["premises"]) >= 2
                and isinstance(cm.get("targets"), list) and len(cm["targets"]) >= len(cm["premises"])
                and isinstance(cm.get("correct_pairs"), dict) and len(cm["correct_pairs"]) >= len(cm["premises"])
            )
            if not ok_cm:
                errors.append(ValidationError(
                    rule_id="R-04",
                    code="ERR_SCHEMA",
                    message=f"Question '{q_id}' of type 'concept_matching' must declare premises, targets, and correct_pairs",
                    item_id=q_id
                ))

    return errors


def check_strict_rules(data: dict[str, Any]) -> list[ValidationError]:
    """Evaluates strict-mode criteria: verifies mandatory solutions,
    misconception warnings, and valid difficulty levels for every question.
    """
    errors: list[ValidationError] = []
    questions = data.get("questions", [])
    if not isinstance(questions, list):
        return errors

    for q in questions:
        if not isinstance(q, dict):
            continue
        q_id = q.get("id", "UNKNOWN")

        # S-01: Step-by-step solution required
        sol = q.get("solution") or q.get("detailed_solution")
        if not sol or not isinstance(sol, str) or not sol.strip():
            errors.append(ValidationError(
                rule_id="S-01",
                code="ERR_STRICT_MISSING_SOLUTION",
                message=f"Question '{q_id}' must provide a non-empty step-by-step 'solution' or 'detailed_solution' in strict mode",
                item_id=q_id
            ))

        # S-02: Misconception warning required
        misc = q.get("misconception_warning") or q.get("common_misconception_warning")
        if not misc or not isinstance(misc, str) or not misc.strip():
            errors.append(ValidationError(
                rule_id="S-02",
                code="ERR_STRICT_MISSING_MISCONCEPTION",
                message=f"Question '{q_id}' must provide a non-empty 'misconception_warning' in strict mode",
                item_id=q_id
            ))

        # S-03: Explicit difficulty required
        diff = q.get("difficulty")
        if diff not in ("easy", "medium", "hard"):
            errors.append(ValidationError(
                rule_id="S-03",
                code="ERR_STRICT_MISSING_DIFFICULTY",
                message=f"Question '{q_id}' must specify a valid difficulty level ('easy', 'medium', 'hard') in strict mode",
                item_id=q_id
            ))

    return errors


def check_vacuous_quantifiers(text: str) -> list[str]:
    """Detects quantifiers tied directly to numeric constants (Rule R-24).
    e.g. \\forall \\varepsilon = 0.05 or \\exists \\delta = 0.1
    """
    if not isinstance(text, str):
        return []
    pattern = re.compile(r"\\(?:forall|exists)\s*(?:\\[a-zA-Z]+|[a-zA-Z])\s*=\s*[-+]?\d+(?:\.\d+)?")
    return [m.group(0) for m in pattern.finditer(text)]


def check_hint_answer_leak(hints: list[Any], correct_text: str) -> list[tuple[int, str]]:
    """Checks if hints[0] or hints[1] leak the correct answer when len(correct_text) >= 15 (Rule R-25).
    Returns list of (hint_index, leaked_snippet).
    """
    leaks: list[tuple[int, str]] = []
    if not isinstance(hints, list) or not isinstance(correct_text, str):
        return leaks

    clean_correct = correct_text.replace("$", " ")
    norm_correct = re.sub(r"\s+", " ", clean_correct).strip()
    if len(norm_correct) < 15:
        return leaks

    norm_correct_low = norm_correct.lower()
    norm_correct_nospace = re.sub(r"\s+", "", clean_correct).lower()

    for idx in range(min(2, len(hints))):
        h = hints[idx]
        if isinstance(h, str):
            h_text = h
        elif isinstance(h, dict):
            h_text = str(h.get("text") or h.get("content") or h.get("hint") or "")
        else:
            continue

        clean_h = h_text.replace("$", " ")
        norm_h_low = re.sub(r"\s+", " ", clean_h).strip().lower()
        norm_h_nospace = re.sub(r"\s+", "", clean_h).lower()

        if norm_correct_low in norm_h_low or (len(norm_correct_nospace) >= 15 and norm_correct_nospace in norm_h_nospace):
            leaks.append((idx, norm_correct))
    return leaks


def check_option_parenthetical_telltale(option_text: str) -> list[str]:
    """Detects parenthetical self-incriminating design notes in option text (Rule R-26).
    e.g. (sesgo...), (confusión con...), (error al...), (omitiendo...), (despeje erróneo...)
    """
    if not isinstance(option_text, str):
        return []
    pattern = re.compile(
        r"\([^)]*?\b(?:sesgo\b|confusi[oó]n\s+con\b|error\s+al\b|omitiendo\b|despeje\s+err[oó]neo\b)[^)]*?\)",
        re.IGNORECASE
    )
    return [m.group(0) for m in pattern.finditer(option_text)]


def check_numeric_newton_dot(text: str) -> list[str]:
    """Detects Newton differential dots over numeric literals (Rule R-27).
    e.g. \\dot{5}, \\ddot{12}, \\dot{-3.5}, or \\dot5
    """
    if not isinstance(text, str):
        return []
    pattern = re.compile(r"\\d?dot\{\s*[-+]?\d+(?:\.\d+)?\s*\}|\\d?dot\s*[-+]?\d+(?:\.\d+)?")
    return [m.group(0) for m in pattern.finditer(text)]


def check_extended_quality_rules(data: dict[str, Any], strict: bool = True) -> list[ValidationError]:
    """Validates extended pedagogical and structural quality rules:
    - R-17: Placeholder/Generic Error Rationale (ERR_PLACEHOLDER_RATIONALE)
    - R-18: Meta-information / Psychometric Giveaway in option content (ERR_META_GIVEAWAY)
    - R-19: Answer Leak in fill_in_the_blank question stem (ERR_ANSWER_LEAK)
    - R-20: LaTeX Syntax, Delimiters, Residual Double Braces, and Template Variables (ERR_LATEX_SYNTAX)
    - R-22: Mandatory Diagnostic Error Rationale in multiple_select (ERR_MS_MISSING_RATIONALE)
    - R-23: KaTeX Over-escape, Unsupported Macros, and Inline Linebreak (ERR_LATEX_OVERESCAPE, ERR_LATEX_INLINE_NEWLINE, ERR_LATEX_UNSUPPORTED_MACRO)
    - R-24: Vacuous Quantifiers directly bound to numeric constants (ERR_VACUOUS_QUANTIFIER)
    - R-25: Socratic Hint Answer Leak in Hints 1-2 (ERR_HINT_ANSWER_LEAK_S12)
    - R-26: Option Parenthetical Design Telltales (ERR_OPTION_PARENTHETICAL_TELLTALE)
    - R-27: Newton Differential Dot over Numeric Literals (ERR_NUMERIC_NEWTON_DOT)
    - R-28: Atlas v2 Graph QA Rules (ERR_GRAPH_*)
- R-28: Atlas v2 Graph QA Rules (ERR_GRAPH_SCHEMA, ERR_GRAPH_OPT_COUNT, ERR_GRAPH_DUP_OPT, ERR_GRAPH_OOB, ERR_GRAPH_SPOILER, ERR_GRAPH_TRIVIAL, ERR_GRAPH_REDUNDANT_EQ)
    """
    errors: list[ValidationError] = []

    generic_placeholders = {
        "placeholder", "distractor", "error", "n/a", "na", "none", "null",
        "ninguno", "ninguna", "comodin", "comodín", "generic", "generico",
        "genérico", "todo", "tbd", "opcion incorrecta", "opción incorrecta",
        "incorrect", "incorrecto", "incorrecta", "test", "dummy", "default",
    }

    def is_placeholder_rationale(rationale: Any) -> bool:
        if not isinstance(rationale, str):
            return True
        cleaned = rationale.strip().strip(".!?,;:\"'-_ ").lower()
        if not cleaned:
            return True
        if cleaned in generic_placeholders:
            return True
        if re.match(r"^(?:placeholder|distractor|error)(?:\s+[a-z0-9]+)?$", cleaned):
            return True
        if re.match(r"^error\s+(?:gen[eé]rico|rationale|de\s+prueba)$", cleaned):
            return True
        if "placeholder" in cleaned:
            return True
        if re.match(r"^n/?a$", cleaned):
            return True
        if re.match(r"^none$", cleaned):
            return True
        return False

    meta_giveaway_regex = re.compile(
        r"^\s*confundiendo\b|\b(?:sumando|restando|calculado|calculando|asumiendo|multiplicando|dividiendo)\s+err[oó]neamente\b",
        re.IGNORECASE
    )

    hint_leak_patterns = [
        re.compile(r"\b(?:descarte|elimine|descartar|eliminar|descarta|elimina)\b.{1,50}\b(?:respuestas|opciones|alternativas|las\s+que|aquellas)\b", re.IGNORECASE),
        re.compile(r"\b(?:descarte|elimine|descarta|elimina)\s+(?:las|cualquier|todas|los)\b", re.IGNORECASE),
        re.compile(r"\b(?:descarte|elimine|descarta|elimina)\s+(?:opciones|respuestas)\b", re.IGNORECASE),
    ]

    synthetic_pad_patterns = [
        re.compile(r"bajo las premisas y condiciones del modelo", re.IGNORECASE),
        re.compile(r"en el marco de las condiciones establecidas", re.IGNORECASE),
        re.compile(r"\bopci[oó]n\s+alterna\b", re.IGNORECASE),
        re.compile(r"\bdistractor\s+homog[eé]neo\b", re.IGNORECASE),
    ]

    antonym_pairs = [
        ("converge", "diverge"),
        ("convergencia", "divergencia"),
        ("equilibrio", "desequilibrio"),
        ("estabilidad", "inestabilidad"),
        ("estable", "inestable"),
        ("crece", "decrece"),
        ("creciente", "decreciente"),
        ("aumenta", "disminuye"),
        ("positivo", "negativo"),
        ("máximo", "mínimo"),
    ]

    def unwrap_math_text_blocks(text: str) -> str:
        """Unwraps \\text{...}, \\textrm{...}, \\mathrm{...} from math blocks ($...$ or $$...$$)
        so that repetitive prose camouflaged in math mode is exposed to boilerplate linters.
        """
        math_pattern = re.compile(r"(\$\$[\s\S]*?\$\$|\$[^\$]+?\$)")
        text_cmd_pattern = re.compile(r"\\(text|textrm|mathrm)\s*\{")

        def unwrap_single_math_block(math_str: str) -> str:
            delim = "$$" if math_str.startswith("$$") else "$"
            inner_math = math_str[len(delim):-len(delim)]

            if not text_cmd_pattern.search(inner_math):
                return math_str

            parts: list[str] = []
            last_idx = 0
            while last_idx < len(inner_math):
                m = text_cmd_pattern.search(inner_math, last_idx)
                if not m:
                    rest = inner_math[last_idx:]
                    if rest.strip():
                        parts.append(f"{delim}{rest}{delim}")
                    break

                before = inner_math[last_idx:m.start()]
                if before.strip():
                    parts.append(f"{delim}{before}{delim}")

                start = m.end()
                depth = 1
                curr = start
                while curr < len(inner_math) and depth > 0:
                    if inner_math[curr] == "\\":
                        curr += 2
                        continue
                    if inner_math[curr] == "{":
                        depth += 1
                    elif inner_math[curr] == "}":
                        depth -= 1
                        if depth == 0:
                            break
                    curr += 1

                if depth == 0:
                    prose = inner_math[start:curr]
                    parts.append(f" {prose} ")
                    last_idx = curr + 1
                else:
                    rest = inner_math[m.start():]
                    if rest.strip():
                        parts.append(f"{delim}{rest}{delim}")
                    break

            return "".join(parts).strip()

        return math_pattern.sub(lambda m: unwrap_single_math_block(m.group(0)), text)

    def check_boilerplate_distractors_local(correct: str | None, dists: list[str]) -> list[str]:
        errs: list[str] = []
        if not dists:
            return errs

        def _skel(s: str) -> str:
            sl = s.lower()
            sl = re.sub(r"\b\d+(?:\.\d+)?\b", "<NUM>", sl)
            sl = re.sub(r"[^\w\s<>+\-*/=^\\{}()]", " ", sl)
            return re.sub(r"\s+", " ", sl).strip()

        counts: dict[str, list[str]] = {}
        for d in dists:
            if re.search(r"\b(?:distractor|dummy|placeholder)\b", d, re.IGNORECASE):
                continue
            d_unwrapped = unwrap_math_text_blocks(d)
            if len(re.sub(r"[^a-zA-ZáéíóúñÁÉÍÓÚÑ]", "", re.sub(r"\$\$[\s\S]*?\$\$|\$[^\$]*\$", " ", d_unwrapped))) < 10:
                continue
            sk = _skel(d_unwrapped)
            if len(sk) >= 20:
                counts.setdefault(sk, []).append(d)
        for sk, group in counts.items():
            if len(group) >= 4:
                errs.append(f"Synthetic boilerplate distractor pattern detected: repetitive trivial template across {len(group)} options ('{group[0][:60]}...')")
                break

        if correct:
            c_unwrapped = unwrap_math_text_blocks(correct)
            c_low = c_unwrapped.lower()
            for w1, w2 in antonym_pairs:
                has_w1 = bool(re.search(rf"\b{w1}\b", c_low))
                has_w2 = bool(re.search(rf"\b{w2}\b", c_low))
                if has_w1 and not has_w2:
                    c_norm = re.sub(rf"\b{w1}\b", "<SYM>", c_low)
                    c_sk = _skel(c_norm)
                    for d in dists:
                        d_unwrapped = unwrap_math_text_blocks(d)
                        d_low = d_unwrapped.lower()
                        if re.search(rf"\b{w2}\b", d_low):
                            d_norm = re.sub(rf"\b{w2}\b", "<SYM>", d_low)
                            d_sk = _skel(d_norm)
                            if c_sk == d_sk and len(c_sk) >= 15:
                                errs.append(f"Synthetic boilerplate distractor pattern detected: symmetric antonym pair ('{w1}' vs '{w2}') in '{d[:60]}...'")
                                break
                elif has_w2 and not has_w1:
                    c_norm = re.sub(rf"\b{w2}\b", "<SYM>", c_low)
                    c_sk = _skel(c_norm)
                    for d in dists:
                        d_unwrapped = unwrap_math_text_blocks(d)
                        d_low = d_unwrapped.lower()
                        if re.search(rf"\b{w1}\b", d_low):
                            d_norm = re.sub(rf"\b{w1}\b", "<SYM>", d_low)
                            d_sk = _skel(d_norm)
                            if c_sk == d_sk and len(c_sk) >= 15:
                                errs.append(f"Synthetic boilerplate distractor pattern detected: symmetric antonym pair ('{w2}' vs '{w1}') in '{d[:60]}...'")
                                break
        return errs


    def check_latex_and_templates(text: str, q_id: str, field_desc: str) -> list[ValidationError]:
        text_errors: list[ValidationError] = []

        # 1. Prohibición de delimitadores triples '$$$'
        if "$$$" in text:
            text_errors.append(ValidationError(
                rule_id="R-20",
                code="ERR_LATEX_SYNTAX",
                message=f"Question '{q_id}' in {field_desc}: Forbidden triple math delimiter '$$$' detected",
                item_id=q_id
            ))

        # 2. Número par y balanceado de delimitadores '$' y '$$'
        clean_text = re.sub(r"(?<!\\)(?:\\\\)*\\\$", "", text)
        if clean_text.count("$$") % 2 != 0:
            text_errors.append(ValidationError(
                rule_id="R-20",
                code="ERR_LATEX_SYNTAX",
                message=f"Question '{q_id}' in {field_desc}: Unbalanced display math delimiters '$$'",
                item_id=q_id
            ))
        clean_inline = clean_text.replace("$$", "")
        if clean_inline.count("$") % 2 != 0:
            text_errors.append(ValidationError(
                rule_id="R-20",
                code="ERR_LATEX_SYNTAX",
                message=f"Question '{q_id}' in {field_desc}: Unbalanced inline math delimiters '$'",
                item_id=q_id
            ))
        else:
            # 2b. Bloques inline '$' vacíos o con solo conectores en prosa (ej. 'fronteras $ y $.' con '$' par)
            # Evita falsos positivos con variables válidas de 1 letra como '$Y$', '$y$', '$A$', '$e$'.
            masked_display = re.sub(r"\$\$[\s\S]*?\$\$", "", clean_text)
            for m_empty in re.finditer(r"\$([^$]*)\$", masked_display):
                inner_math = m_empty.group(1)
                if (
                    not inner_math.strip()
                    or re.fullmatch(r"\s+(?:y|o|e|a)\s+", inner_math, re.IGNORECASE)
                    or re.fullmatch(r"\s*(?:de|del|en|con|al|el|la|los|las|para|por)\s*", inner_math, re.IGNORECASE)
                ):
                    text_errors.append(ValidationError(
                        rule_id="R-20",
                        code="ERR_LATEX_SYNTAX",
                        message=f"Question '{q_id}' in {field_desc}: Empty or truncated inline math block '${inner_math}$' detected",
                        item_id=q_id
                    ))
                    break

        # 3. Prohibición de llaves dobles residuales '{{' o '}}' dentro de expresiones matemáticas
        math_matches = re.findall(r"\$\$(.*?)\$\$|\$(.*?)\$", text, flags=re.DOTALL)
        has_double_brace_in_math = False
        has_unbalanced_braces_in_math = False
        unbalanced_sample = ""
        for mb in math_matches:
            block = mb[0] if mb[0] else mb[1]
            if "{{" in block and not re.search(r"\\[a-zA-Z]+\s*\{\{", block):
                has_double_brace_in_math = True
            if re.search(r"\{\{\s*[a-zA-Z0-9_]+\s*\}\}", block):
                has_double_brace_in_math = True
            clean_block = block.replace(r"\{", "").replace(r"\}", "")
            if clean_block.count("{") != clean_block.count("}"):
                has_unbalanced_braces_in_math = True
                unbalanced_sample = clean_block[:60]
                break

        if has_unbalanced_braces_in_math:
            text_errors.append(ValidationError(
                rule_id="R-20",
                code="ERR_LATEX_SYNTAX",
                message=f"Question '{q_id}' in {field_desc}: Unbalanced curly braces in LaTeX math block: '{unbalanced_sample}'",
                item_id=q_id
            ))

        if has_double_brace_in_math:
            text_errors.append(ValidationError(
                rule_id="R-20",
                code="ERR_LATEX_SYNTAX",
                message=f"Question '{q_id}' in {field_desc}: Residual double braces '{{{{' or '}}}}' found in mathematical expression",
                item_id=q_id
            ))

        # 4. Detección de comandos LaTeX matemáticos no escapados: dot{w}, bar{k}, frac{a}{b}, etc.
        MATH_ACCENT_COMMANDS = (
            r"dot|ddot|hat|bar|tilde|vec|breve|check|acute|grave|mathring|"
            r"textbf|textit|textrm|textsf|texttt|mathrm|mathbf|mathit|mathsf|mathtt|"
            r"mathcal|mathbb|mathfrak|mathscr|operatorname|sqrt|frac|dfrac|tfrac|"
            r"binom|overset|underset|stackrel"
        )
        for m_cmd in re.finditer(rf"(?<!\\)\b({MATH_ACCENT_COMMANDS})\s*\{{([^{{}}\n]+)\}}", text):
            cmd_name = m_cmd.group(1)
            arg = m_cmd.group(2).strip()
            text_errors.append(ValidationError(
                rule_id="R-20",
                code="ERR_LATEX_SYNTAX",
                message=f"Question '{q_id}' in {field_desc}: Unescaped LaTeX math command '{cmd_name}{{{arg}}}' detected. Must be prefixed with '\\' and enclosed in '$...$' (e.g. '$\\{cmd_name}{{{arg}}}$')",
                item_id=q_id
            ))

        # 5. Prohibición de variables de plantilla no sustituidas (patrón '{variable_name}' o '{variable_name:.4f}' no reemplazado)
        # Permite explícitamente notación matemática de conjuntos/tuplas mayúsculas (ej. {K}, {Y}, {K, L})
        math_spans = [m_span.span() for m_span in re.finditer(r"\$\$[\s\S]*?\$\$|\$[^\$]+?\$", text)]
        def is_in_math_span(pos: int) -> bool:
            return any(s_pos <= pos < e_pos for s_pos, e_pos in math_spans)

        unreplaced: list[str] = []
        for m in re.finditer(r"\{([a-zA-Z0-9_,\s:.+\-%]+)\}", text):
            inner = m.group(1).strip()
            # Si contiene letras y todas son mayúsculas (ej. {K}, {Y}, {K, L}, {A, B}) sin especificador de formato, es notación matemática/económica
            letters = re.findall(r"[a-zA-Z]", inner)
            if ":" not in inner and letters and all(c.isupper() for c in letters):
                continue
            # Solo evaluar como variable de plantilla si coincide con identificador típico (ej. {k_val}, {slope}, {r2_val:.4f})
            if not re.match(r"^[a-zA-Z_][a-zA-Z0-9_]*(?::[^{}\s]+)?$", inner):
                continue

            start = m.start()
            prefix = text[:start]

            # a) Followed immediately by subscript '_' or superscript '^' (e.g. {k}^*, {r}_t)
            after = text[m.end():].lstrip()
            if after.startswith(("^", "_")):
                continue

            # b) Course-agnostic short variable protection inside math blocks: e.g. $f({k}) = {r}$
            is_unescaped_cmd_arg = bool(re.search(rf"(?<!\\)\b({MATH_ACCENT_COMMANDS})\s*$", prefix.rstrip()))
            if is_in_math_span(start) and not is_unescaped_cmd_arg and ":" not in inner and not inner.endswith(("_val", "_num", "_str", "_res")) and inner.isalpha() and len(inner) <= 2:
                continue

            if ":" not in inner:
                # Valid LaTeX macro preceding: e.g. \text{, \frac{a}{b}, \frac{\dot{k}}{k}, \begin{cases}
                is_latex_arg = False
                if re.search(r"\\[a-zA-Z]+(?:\s*\{[^{}]*\})*\s*$", prefix):
                    is_latex_arg = True
                elif prefix.rstrip().endswith("}"):
                    s_pref = prefix.rstrip()
                    while s_pref.endswith("}"):
                        d_depth = 0
                        d_idx = len(s_pref) - 1
                        while d_idx >= 0:
                            if s_pref[d_idx] == "}":
                                d_depth += 1
                            elif s_pref[d_idx] == "{":
                                d_depth -= 1
                                if d_depth == 0:
                                    break
                            d_idx -= 1
                        if d_depth == 0 and d_idx >= 0:
                            s_pref = s_pref[:d_idx].rstrip()
                            if re.search(r"\\[a-zA-Z]+(\[[^\]]*\])?$", s_pref):
                                is_latex_arg = True
                                break
                        else:
                            break
                if is_latex_arg:
                    continue
                # Subscripts and superscripts: _{...}, ^{...}
                if re.search(r"[_^]\s*$", prefix):
                    continue
            # Escaped brace \{
            if re.search(r"\\\{\s*$", prefix):
                continue
            unreplaced.append(m.group(0))

        if unreplaced:
            preview = ", ".join(unreplaced[:3])
            text_errors.append(ValidationError(
                rule_id="R-20",
                code="ERR_LATEX_SYNTAX",
                message=f"Question '{q_id}' in {field_desc}: Unreplaced template variable(s) found: {preview}",
                item_id=q_id
            ))

        # 5. Linter de residuos de variables de código en texto estudiantil (_val, _num, _str)
        var_residues = re.findall(r"\b([a-zA-Z0-9]+_(?:val|num|str|res))\b", text)
        if var_residues:
            res_preview = ", ".join(sorted(set(var_residues))[:3])
            text_errors.append(ValidationError(
                rule_id="R-20",
                code="ERR_VARIABLE_RESIDUE",
                message=f"Question '{q_id}' in {field_desc}: Leaked raw code variable identifier(s) found: {res_preview}",
                item_id=q_id
            ))

        # 6. Linter de sustitución ciega que corrompe operadores diferenciales (\dot36 en lugar de \dot{r})
        if re.search(r"\\dot\d+", text) or re.search(r"\\dot\{\d+\}", text):
            text_errors.append(ValidationError(
                rule_id="R-19",
                code="ERR_ANSWER_LEAK_SYNTAX",
                message=f"Question '{q_id}' in {field_desc}: Corrupted differential operator or answer leak detected (e.g. \\dot<number>)",
                item_id=q_id
            ))

        # Rule R-27: Newton differential dots over numeric literals (\dot{5}, \ddot{12})
        for nd in check_numeric_newton_dot(text):
            text_errors.append(ValidationError(
                rule_id="R-27",
                code="ERR_NUMERIC_NEWTON_DOT",
                message=f"Question '{q_id}' in {field_desc}: Corrupted differential operator Newton dot over numeric literal detected: '{nd}'",
                item_id=q_id
            ))

        # Rule R-24: Vacuous quantifiers bound directly to numerical constant (\forall \varepsilon = 0.05)
        for vq in check_vacuous_quantifiers(text):
            text_errors.append(ValidationError(
                rule_id="R-24",
                code="ERR_VACUOUS_QUANTIFIER",
                message=f"Question '{q_id}' in {field_desc}: Vacuous quantifier bound directly to numerical constant detected: '{vq}'",
                item_id=q_id
            ))

        # 7. Unclosed nested accent/style macros (\hat{\boldsymbol{, \hat{\mathbf{, \bar{\mathbf{, \tilde{\boldsymbol{)
        nested_macro_pattern = re.compile(
            r"\\(hat|bar|tilde|vec|dot|ddot|check|acute|grave|mathring|widecheck|widehat|widetilde)"
            r"\s*\{\s*"
            r"\\(boldsymbol|mathbf|bm|mathit|mathrm|mathbb|mathcal|text|textbf)"
            r"\s*\{"
        )
        for m in nested_macro_pattern.finditer(text):
            start_pos = m.end()
            depth = 2
            idx = start_pos
            is_unclosed = False
            while idx < len(text):
                ch = text[idx]
                if ch == "\\":
                    idx += 2
                    continue
                if ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                    if depth == 1:
                        rest = text[idx + 1:].lstrip()
                        if not rest or not rest.startswith("}"):
                            is_unclosed = True
                            break
                    elif depth == 0:
                        break
                elif ch == "$" and depth > 0:
                    is_unclosed = True
                    break
                idx += 1
            else:
                if depth > 0:
                    is_unclosed = True

            if is_unclosed:
                snippet = text[m.start():min(len(text), m.start() + 40)]
                text_errors.append(ValidationError(
                    rule_id="R-20",
                    code="ERR_LATEX_SYNTAX",
                    message=f"Question '{q_id}' in {field_desc}: Unclosed nested accent/style macro detected: '{snippet}'",
                    item_id=q_id
                ))

        # 8. Macro arity validation (\frac, \binom, \overset, \underset, etc.)
        for m in re.finditer(r"\\(frac|dfrac|cfrac|binom|dbinom|tbinom|overset|underset)\b", text):
            macro_name = m.group(1)
            # Find and parse argument 1
            curr = m.end()
            while curr < len(text) and text[curr].isspace():
                curr += 1
            arg1_valid = False
            if curr < len(text) and text[curr] == "{":
                depth = 1
                curr += 1
                while curr < len(text):
                    if text[curr] == "\\":
                        curr += 2
                        continue
                    if text[curr] == "{":
                        depth += 1
                    elif text[curr] == "}":
                        depth -= 1
                        if depth == 0:
                            arg1_valid = True
                            curr += 1
                            break
                    elif text[curr] == "$":
                        break
                    curr += 1

            arg2_valid = False
            if arg1_valid:
                while curr < len(text) and text[curr].isspace():
                    curr += 1
                if curr < len(text) and text[curr] == "{":
                    depth = 1
                    curr += 1
                    while curr < len(text):
                        if text[curr] == "\\":
                            curr += 2
                            continue
                        if text[curr] == "{":
                            depth += 1
                        elif text[curr] == "}":
                            depth -= 1
                            if depth == 0:
                                arg2_valid = True
                                break
                        elif text[curr] == "$":
                            break
                        curr += 1

            if not arg1_valid or not arg2_valid:
                snippet = text[m.start():min(len(text), m.start() + 40)]
                text_errors.append(ValidationError(
                    rule_id="R-20",
                    code="ERR_LATEX_SYNTAX",
                    message=f"Question '{q_id}' in {field_desc}: Macro '\\{macro_name}' requires 2 braced arguments, but was incomplete or malformed: '{snippet}'",
                    item_id=q_id
                ))

        # 9. Unclosed LaTeX environments (\begin{env} ... \end{env})
        env_stack: list[str] = []
        for m in re.finditer(r"\\(begin|end)\s*\{([a-zA-Z*]+)\}", text):
            action, env = m.group(1), m.group(2)
            if action == "begin":
                env_stack.append(env)
            else:
                if not env_stack:
                    text_errors.append(ValidationError(
                        rule_id="R-20",
                        code="ERR_LATEX_SYNTAX",
                        message=f"Question '{q_id}' in {field_desc}: Unexpected LaTeX environment closure '\\end{{{env}}}' with no matching '\\begin'",
                        item_id=q_id
                    ))
                elif env_stack[-1] != env:
                    expected = env_stack.pop()
                    text_errors.append(ValidationError(
                        rule_id="R-20",
                        code="ERR_LATEX_SYNTAX",
                        message=f"Question '{q_id}' in {field_desc}: Mismatched LaTeX environment closure '\\end{{{env}}}', expected '\\end{{{expected}}}'",
                        item_id=q_id
                    ))
                else:
                    env_stack.pop()

        for unclosed_env in env_stack:
            text_errors.append(ValidationError(
                rule_id="R-20",
                code="ERR_LATEX_SYNTAX",
                message=f"Question '{q_id}' in {field_desc}: Unclosed LaTeX environment '\\begin{{{unclosed_env}}}' detected (missing '\\end{{{unclosed_env}}}')",
                item_id=q_id
            ))

        # 10. Unclosed scalable delimiters (\left( \right), \left[ \right], \left\{ \right\})
        matching_delims = {
            "(": ")",
            "[": "]",
            r"\{": r"\}",
        }
        delim_stack: list[str] = []

        def report_unclosed_delims(stack: list[str]) -> None:
            for unclosed_delim in stack:
                exp_r = matching_delims.get(unclosed_delim, "")
                right_desc = f"'\\right{exp_r}'" if exp_r else "'\\right'"
                text_errors.append(ValidationError(
                    rule_id="R-20",
                    code="ERR_LATEX_SYNTAX",
                    message=f"Question '{q_id}' in {field_desc}: Unclosed scalable delimiter '\\left{unclosed_delim}' detected (missing matching {right_desc})",
                    item_id=q_id
                ))

        token_pattern = re.compile(
            r"\$\$|(?<!\\)\$|\\(left|right)\s*(\(|\)|\[|\]|\\\{|\\\}|\||\.)"
        )
        for tm in token_pattern.finditer(text):
            tok = tm.group(0)
            if tok in ("$$", "$"):
                if delim_stack:
                    report_unclosed_delims(delim_stack)
                    delim_stack.clear()
            else:
                direction, delim = tm.group(1), tm.group(2)
                if direction == "left":
                    delim_stack.append(delim)
                else:
                    if not delim_stack:
                        text_errors.append(ValidationError(
                            rule_id="R-20",
                            code="ERR_LATEX_SYNTAX",
                            message=f"Question '{q_id}' in {field_desc}: Unexpected scalable delimiter closure '\\right{delim}' with no matching '\\left'",
                            item_id=q_id
                        ))
                    else:
                        open_delim = delim_stack.pop()
                        expected_close = matching_delims.get(open_delim)
                        if expected_close and delim != expected_close and delim != ".":
                            text_errors.append(ValidationError(
                                rule_id="R-20",
                                code="ERR_LATEX_SYNTAX",
                                message=f"Question '{q_id}' in {field_desc}: Mismatched scalable delimiter '\\right{delim}', expected '\\right{expected_close}' for '\\left{open_delim}'",
                                item_id=q_id
                            ))

        if delim_stack:
            report_unclosed_delims(delim_stack)
            delim_stack.clear()

        # 11. Rule R-23: Over-escaped LaTeX commands in memory (\\frac, \\text, etc.)
        for m in re.finditer(r"(?<!\\)(?:\\\\)+([a-zA-Z]+)", text):
            cmd_word = m.group(1)
            raw_match = m.group(0)
            num_slashes = len(raw_match) - len(cmd_word)
            slashes_str = "\\" * num_slashes
            text_errors.append(ValidationError(
                rule_id="R-23",
                code="ERR_LATEX_OVERESCAPE",
                message=f"Question '{q_id}' in {field_desc}: Over-escaped LaTeX command '{slashes_str}{cmd_word}' detected in memory (renders as linebreak + literal '{cmd_word}' in KaTeX)",
                item_id=q_id,
            ))

        # 12. Rule R-23: Forbidden linebreak inside inline math ($...$) outside matrix/cases
        text_no_escaped_dollars = re.sub(r"(?<!\\)(?:\\\\)*\\\$", "", text)
        no_disp = re.sub(r"\$\$[\s\S]*?\$\$", "", text_no_escaped_dollars)
        ENV_INNERMOST = re.compile(
            r"\\begin\s*\{+\s*([a-zA-Z]*matrix|cases|aligned|alignedat|array|split|gathered|gather|align)\*?\}*"
            r"(?:(?!\\begin)[\s\S])*?"
            r"\\end\s*\{+\s*\1\*?\}*"
        )
        for m_inl in re.finditer(r"\$([^\$]+)\$", no_disp):
            inner = m_inl.group(1)
            # Iteratively strip multiline/matrix environments from innermost to outermost
            while True:
                inner_stripped, count = ENV_INNERMOST.subn(" ", inner)
                if count == 0:
                    break
                inner = inner_stripped

            # Strip over-escaped commands to avoid duplicate reporting (already reported as ERR_LATEX_OVERESCAPE)
            inner_no_overescape = re.sub(r"(?<!\\)(?:\\\\)+[a-zA-Z]+", "", inner)
            # Check for illegal inline linebreak '\\'
            if re.search(r"\\\\(?![a-zA-Z])", inner_no_overescape):
                text_errors.append(ValidationError(
                    rule_id="R-23",
                    code="ERR_LATEX_INLINE_NEWLINE",
                    message=f"Question '{q_id}' in {field_desc}: Forbidden linebreak '\\\\' inside inline math '$...$' outside matrix/cases environment",
                    item_id=q_id,
                ))

        # 13. Rule R-23 / R-20: Unsupported macros (\centernot) and unescaped underscore in \text{...}
        if re.search(r"\\centernot\b", text):
            text_errors.append(ValidationError(
                rule_id="R-23",
                code="ERR_LATEX_UNSUPPORTED_MACRO",
                message=f"Question '{q_id}' in {field_desc}: Unsupported LaTeX package macro '\\centernot' detected in KaTeX web bundle (use '\\nRightarrow', '\\nrightarrow', or '\\not')",
                item_id=q_id,
            ))

        for m_txt in re.finditer(r"\\text\s*\{([^{}$]*)\}", text):
            if re.search(r"(?<!\\)_", m_txt.group(1)):
                text_errors.append(ValidationError(
                    rule_id="R-20",
                    code="ERR_LATEX_SYNTAX",
                    message=f"Question '{q_id}' in {field_desc}: Unescaped underscore '_' inside '\\text{{{m_txt.group(1)}}}' causes KaTeX ParseError",
                    item_id=q_id,
                ))

        # 14. Rule R-20: [KATEX-PROSE-OVERFLOW] KaTeX text macro length <= 45 chars
        prose_macro_pattern = re.compile(r"\\(text|textrm|mathrm)\s*\{")
        for m_prose in prose_macro_pattern.finditer(text):
            macro_name = m_prose.group(1)
            start_p = m_prose.end()
            depth_p = 1
            curr_p = start_p
            while curr_p < len(text) and depth_p > 0:
                if text[curr_p] == "\\":
                    curr_p += 2
                    continue
                if text[curr_p] == "{":
                    depth_p += 1
                elif text[curr_p] == "}":
                    depth_p -= 1
                    if depth_p == 0:
                        break
                curr_p += 1
            if depth_p == 0:
                inner_prose = text[start_p:curr_p]
                if len(inner_prose) > 45:
                    text_errors.append(ValidationError(
                        rule_id="R-20",
                        code="ERR_KATEX_PROSE_OVERFLOW",
                        message=(
                            f"Question '{q_id}' in {field_desc}: [KATEX-PROSE-OVERFLOW] "
                            f"KaTeX text macro '\\{macro_name}' content exceeds 45 characters "
                            f"({len(inner_prose)} > 45): '{inner_prose[:45]}...'"
                        ),
                        item_id=q_id,
                        details={"macro": macro_name, "length": len(inner_prose), "max_allowed": 45}
                    ))

        return text_errors

    # --- Rule R-20: Root Course Metadata ---
    course_id = str(data.get("course_id", "course"))
    course_title = data.get("course_title")
    if isinstance(course_title, str):
        errors.extend(check_latex_and_templates(course_title, course_id, "course_title"))

    course_desc = data.get("description")
    if isinstance(course_desc, str):
        errors.extend(check_latex_and_templates(course_desc, course_id, "description"))

    # --- Rule R-20: Course Competencies ---
    competencies = data.get("competencies")
    if isinstance(competencies, list):
        for comp in competencies:
            if not isinstance(comp, dict):
                continue
            comp_id = str(comp.get("id", "competency"))
            comp_name = comp.get("name")
            if isinstance(comp_name, str):
                errors.extend(check_latex_and_templates(comp_name, comp_id, "competency.name"))
            comp_desc = comp.get("description")
            if isinstance(comp_desc, str):
                errors.extend(check_latex_and_templates(comp_desc, comp_id, "competency.description"))

    questions = data.get("questions")
    if not isinstance(questions, list):
        return errors

    for q in questions:
        if not isinstance(q, dict):
            continue
        q_id = q.get("id", "UNKNOWN")
        itype = q.get("interaction_type")
        options = q.get("options")

        # --- Rule R-20: LaTeX Syntax in question text fields ---
        if isinstance(q.get("stem"), str):
            errors.extend(check_latex_and_templates(q["stem"], q_id, "stem"))

        hints = q.get("hints")
        if isinstance(hints, list):
            for i, h in enumerate(hints):
                h_str = ""
                if isinstance(h, str):
                    h_str = h
                    errors.extend(check_latex_and_templates(h, q_id, f"hints[{i}]"))
                elif isinstance(h, dict):
                    h_str = str(h.get("text") or h.get("content") or h.get("hint") or "")
                    for sub_k in ("text", "content", "hint"):
                        sub_val = h.get(sub_k)
                        if isinstance(sub_val, str):
                            errors.extend(check_latex_and_templates(sub_val, q_id, f"hints[{i}].{sub_k}"))
                if h_str:
                    for pat in hint_leak_patterns:
                        m_leak = pat.search(h_str)
                        if m_leak:
                            errors.append(ValidationError(
                                rule_id="R-19",
                                code="ERR_HINT_ANSWER_LEAK",
                                message=f"Question '{q_id}' in hints[{i}]: Scaffolding mechanically leaks answer selection: '{m_leak.group(0)}'",
                                item_id=q_id,
                            ))
                            break

            # --- Rule R-25: Hint Answer Leak in Hints 1-2 (ERR_HINT_ANSWER_LEAK_S12) ---
            candidate_correct_texts: list[str] = []
            if isinstance(options, list) and len(options) > 0:
                for opt in options:
                    if isinstance(opt, dict) and opt.get("is_correct") is True:
                        c_text = opt.get("content")
                        if isinstance(c_text, str) and c_text.strip():
                            candidate_correct_texts.append(c_text)
            elif itype in ("fill_in_the_blank", "open_symbolic"):
                ans = q.get("correct_answer")
                if isinstance(ans, str) and ans.strip():
                    candidate_correct_texts.append(ans)
                elif isinstance(ans, dict):
                    v = ans.get("value") or ans.get("expression")
                    if isinstance(v, str) and v.strip():
                        candidate_correct_texts.append(v)
                elif isinstance(ans, (int, float)) and not isinstance(ans, bool):
                    candidate_correct_texts.append(str(ans))

            for c_text in candidate_correct_texts:
                leaks = check_hint_answer_leak(hints, c_text)
                for h_idx, leaked_snippet in leaks:
                    errors.append(ValidationError(
                        rule_id="R-25",
                        code="ERR_HINT_ANSWER_LEAK_S12",
                        message=(
                            f"Question '{q_id}' in hints[{h_idx}]: Socratic hint mechanically leaks "
                            f"correct answer string: '{leaked_snippet[:60]}...'"
                        ),
                        item_id=q_id,
                        details={"hint_index": h_idx, "leaked_text": leaked_snippet}
                    ))

        sol = q.get("solution")
        if isinstance(sol, str):
            errors.extend(check_latex_and_templates(sol, q_id, "solution"))
        det_sol = q.get("detailed_solution")
        if isinstance(det_sol, str) and det_sol != sol:
            errors.extend(check_latex_and_templates(det_sol, q_id, "detailed_solution"))

        misc = q.get("misconception_warning")
        if isinstance(misc, str):
            errors.extend(check_latex_and_templates(misc, q_id, "misconception_warning"))
        comm_misc = q.get("common_misconception_warning")
        if isinstance(comm_misc, str) and comm_misc != misc:
            errors.extend(check_latex_and_templates(comm_misc, q_id, "common_misconception_warning"))

        # --- Rules R-17, R-18, R-20, R-22 on Options ---
        if isinstance(options, list):
            if itype in ("multiple_choice_7_options", "multiple_select"):
                correct_opt = next((opt.get("content") for opt in options if isinstance(opt, dict) and opt.get("is_correct") is True), None)
                distractor_opts = [str(opt.get("content", "")) for opt in options if isinstance(opt, dict) and opt.get("is_correct") is False]
                bp_errs = check_boilerplate_distractors_local(correct_opt, distractor_opts)
                for bpe in bp_errs:
                    errors.append(ValidationError(
                        rule_id="R-18",
                        code="ERR_SYNTHETIC_BOILERPLATE",
                        message=f"Question '{q_id}': {bpe}",
                        item_id=q_id,
                    ))

            for i, opt in enumerate(options):
                if not isinstance(opt, dict):
                    continue
                opt_id = opt.get("id") or opt.get("option_id") or f"opt_{i}"
                opt_content = opt.get("content")
                is_correct = opt.get("is_correct")

                # R-20 on option content
                if isinstance(opt_content, str):
                    errors.extend(check_latex_and_templates(opt_content, q_id, f"options[{opt_id}].content"))

                # R-20 on option error_rationale
                err_rationale = opt.get("error_rationale")
                if isinstance(err_rationale, str):
                    errors.extend(check_latex_and_templates(err_rationale, q_id, f"options[{opt_id}].error_rationale"))

                # R-18: Meta-information giveaway in visible option content
                if isinstance(opt_content, str) and meta_giveaway_regex.search(opt_content):
                    errors.append(ValidationError(
                        rule_id="R-18",
                        code="ERR_META_GIVEAWAY",
                        message=f"Question '{q_id}': Option '{opt_id}' contains psychometric meta-information error giveaway in visible content: '{opt_content[:60]}...'",
                        item_id=q_id
                    ))

                # R-18: Synthetic padding boilerplate phrases (ERR_SYNTHETIC_PAD)
                if isinstance(opt_content, str):
                    unwrapped_content = unwrap_math_text_blocks(opt_content)
                    for pad_pat in synthetic_pad_patterns:
                        m_pad = pad_pat.search(opt_content) or pad_pat.search(unwrapped_content)
                        if m_pad:
                            errors.append(ValidationError(
                                rule_id="R-18",
                                code="ERR_SYNTHETIC_PAD",
                                message=(
                                    f"Question '{q_id}': Option '{opt_id}' contains forbidden synthetic "
                                    f"padding boilerplate: '{m_pad.group(0)}'"
                                ),
                                item_id=q_id,
                                details={"phrase": m_pad.group(0), "option_id": opt_id}
                            ))
                            break

                # R-26: Option Parenthetical Design Telltales (ERR_OPTION_PARENTHETICAL_TELLTALE)
                if isinstance(opt_content, str):
                    for tell in check_option_parenthetical_telltale(opt_content):
                        errors.append(ValidationError(
                            rule_id="R-26",
                            code="ERR_OPTION_PARENTHETICAL_TELLTALE",
                            message=(
                                f"Question '{q_id}': Option '{opt_id}' contains self-incriminating "
                                f"parenthetical design telltale in visible content: '{tell}'"
                            ),
                            item_id=q_id,
                            details={"telltale": tell, "option_id": opt_id}
                        ))

                # R-17 & R-22: Error rationales on distractors (is_correct is False)
                if is_correct is False:
                    rationale = opt.get("error_rationale")
                    if itype == "multiple_choice_7_options":
                        if rationale is None or (isinstance(rationale, str) and not rationale.strip()):
                            errors.append(ValidationError(
                                rule_id="R-17",
                                code="ERR_PLACEHOLDER_RATIONALE",
                                message=f"Question '{q_id}': Option '{opt_id}' with is_correct=False must have a non-empty, descriptive 'error_rationale'",
                                item_id=q_id
                            ))
                        elif is_placeholder_rationale(rationale):
                            errors.append(ValidationError(
                                rule_id="R-17",
                                code="ERR_PLACEHOLDER_RATIONALE",
                                message=f"Question '{q_id}': Option '{opt_id}' contains a generic placeholder 'error_rationale': '{rationale}'",
                                item_id=q_id
                            ))
                    elif itype == "multiple_select":
                        if rationale is None or (isinstance(rationale, str) and not rationale.strip()):
                            errors.append(ValidationError(
                                rule_id="R-22",
                                code="ERR_MS_MISSING_RATIONALE",
                                message=f"Question '{q_id}': Option '{opt_id}' in multiple_select with is_correct=False must include diagnostic 'error_rationale'",
                                item_id=q_id
                            ))
                        elif is_placeholder_rationale(rationale):
                            errors.append(ValidationError(
                                rule_id="R-17",
                                code="ERR_PLACEHOLDER_RATIONALE",
                                message=f"Question '{q_id}': Option '{opt_id}' in multiple_select contains a generic placeholder 'error_rationale': '{rationale}'",
                                item_id=q_id
                            ))

        # --- Rule R-20 / R-23: LaTeX Quality & Over-escape Safeguards on correct_answer & diagnostic_distractors ---
        if itype in ("fill_in_the_blank", "open_symbolic") and q.get("correct_answer") is not None:
            def _check_ans_recursive(obj: Any, path: str) -> None:
                if isinstance(obj, str):
                    errors.extend(check_latex_and_templates(obj, q_id, path))
                elif isinstance(obj, list):
                    for idx, item in enumerate(obj):
                        _check_ans_recursive(item, f"{path}[{idx}]")
                elif isinstance(obj, dict):
                    for key, val in obj.items():
                        _check_ans_recursive(val, f"{path}.{key}")

            _check_ans_recursive(q["correct_answer"], "correct_answer")

        diag_dists = q.get("diagnostic_distractors")
        if isinstance(diag_dists, list):
            for d_idx, dd in enumerate(diag_dists):
                if not isinstance(dd, dict):
                    continue
                d_rat = dd.get("error_rationale")
                if d_rat is None or (isinstance(d_rat, str) and not d_rat.strip()):
                    errors.append(ValidationError(
                        rule_id="R-17",
                        code="ERR_PLACEHOLDER_RATIONALE",
                        message=f"Question '{q_id}': diagnostic_distractors[{d_idx}] must include a non-empty 'error_rationale'",
                        item_id=q_id
                    ))
                elif is_placeholder_rationale(d_rat):
                    errors.append(ValidationError(
                        rule_id="R-17",
                        code="ERR_PLACEHOLDER_RATIONALE",
                        message=f"Question '{q_id}': diagnostic_distractors[{d_idx}] contains a generic placeholder 'error_rationale': '{d_rat}'",
                        item_id=q_id
                    ))
                elif isinstance(d_rat, str):
                    errors.extend(check_latex_and_templates(d_rat, q_id, f"diagnostic_distractors[{d_idx}].error_rationale"))

        # --- Rule R-20 on new Bloom Superior payloads ---
        if itype == "proof_dag" and isinstance(q.get("proof_dag"), dict):
            dag = q["proof_dag"]
            for s_idx, step in enumerate(dag.get("steps") or []):
                if isinstance(step, dict):
                    if isinstance(step.get("content"), str):
                        errors.extend(check_latex_and_templates(step["content"], q_id, f"proof_dag.steps[{s_idx}].content"))
                    if isinstance(step.get("error_rationale"), str):
                        errors.extend(check_latex_and_templates(step["error_rationale"], q_id, f"proof_dag.steps[{s_idx}].error_rationale"))
        elif itype == "adversarial_break" and isinstance(q.get("adversarial_break"), dict):
            adv = q["adversarial_break"]
            for s_idx, step in enumerate(adv.get("steps") or []):
                if isinstance(step, dict):
                    if isinstance(step.get("content"), str):
                        errors.extend(check_latex_and_templates(step["content"], q_id, f"adversarial_break.steps[{s_idx}].content"))
                    if isinstance(step.get("error_rationale"), str):
                        errors.extend(check_latex_and_templates(step["error_rationale"], q_id, f"adversarial_break.steps[{s_idx}].error_rationale"))
        elif itype == "concept_matching" and isinstance(q.get("concept_matching"), dict):
            cm = q["concept_matching"]
            for p_idx, pr in enumerate(cm.get("premises") or []):
                if isinstance(pr, dict) and isinstance(pr.get("content"), str):
                    errors.extend(check_latex_and_templates(pr["content"], q_id, f"concept_matching.premises[{p_idx}].content"))
            for t_idx, tg in enumerate(cm.get("targets") or []):
                if isinstance(tg, dict):
                    if isinstance(tg.get("content"), str):
                        errors.extend(check_latex_and_templates(tg["content"], q_id, f"concept_matching.targets[{t_idx}].content"))
                    if isinstance(tg.get("error_rationale"), str):
                        errors.extend(check_latex_and_templates(tg["error_rationale"], q_id, f"concept_matching.targets[{t_idx}].error_rationale"))
        elif itype == "unstructured_model" and isinstance(q.get("unstructured_model"), dict):
            um = q["unstructured_model"]
            p1 = um.get("phase1_variables") if isinstance(um.get("phase1_variables"), dict) else {}
            p2 = um.get("phase2_assumptions") if isinstance(um.get("phase2_assumptions"), dict) else {}
            p3 = um.get("phase3_formulation") if isinstance(um.get("phase3_formulation"), dict) else {}
            for ph_name, ph_obj in (
                ("phase1_variables", p1),
                ("phase2_assumptions", p2),
                ("phase3_formulation", p3),
            ):
                if isinstance(ph_obj.get("prompt"), str):
                    errors.extend(check_latex_and_templates(ph_obj["prompt"], q_id, f"unstructured_model.{ph_name}.prompt"))
            for r_idx, role_val in enumerate(p1.get("roles") or []):
                if isinstance(role_val, str) and role_val:
                    errors.extend(check_latex_and_templates(role_val, q_id, f"unstructured_model.phase1_variables.roles[{r_idx}]"))
            for it_idx, it in enumerate(p1.get("items") or []):
                if isinstance(it, dict):
                    for fld in ("label", "error_rationale"):
                        if isinstance(it.get(fld), str):
                            errors.extend(check_latex_and_templates(it[fld], q_id, f"unstructured_model.phase1_variables.items[{it_idx}].{fld}"))
                    if isinstance(it.get("error_rationale"), str) and is_placeholder_rationale(it["error_rationale"]):
                        errors.append(ValidationError(
                            rule_id="R-17",
                            code="ERR_PLACEHOLDER_RATIONALE",
                            message=f"Question '{q_id}': unstructured_model.phase1_variables.items[{it_idx}] contains a generic placeholder 'error_rationale': '{it['error_rationale']}'",
                            item_id=q_id
                        ))
            for o_idx, opt in enumerate(p2.get("options") or []):
                if isinstance(opt, dict):
                    for fld in ("content", "error_rationale"):
                        if isinstance(opt.get(fld), str):
                            errors.extend(check_latex_and_templates(opt[fld], q_id, f"unstructured_model.phase2_assumptions.options[{o_idx}].{fld}"))
                    if isinstance(opt.get("error_rationale"), str) and is_placeholder_rationale(opt["error_rationale"]):
                        errors.append(ValidationError(
                            rule_id="R-17",
                            code="ERR_PLACEHOLDER_RATIONALE",
                            message=f"Question '{q_id}': unstructured_model.phase2_assumptions.options[{o_idx}] contains a generic placeholder 'error_rationale': '{opt['error_rationale']}'",
                            item_id=q_id
                        ))
            for o_idx, opt in enumerate(p3.get("options") or []):
                if isinstance(opt, dict):
                    for fld in ("content", "error_rationale"):
                        if isinstance(opt.get(fld), str):
                            errors.extend(check_latex_and_templates(opt[fld], q_id, f"unstructured_model.phase3_formulation.options[{o_idx}].{fld}"))
                    if not opt.get("is_correct") and isinstance(opt.get("error_rationale"), str) and is_placeholder_rationale(opt["error_rationale"]):
                        errors.append(ValidationError(
                            rule_id="R-17",
                            code="ERR_PLACEHOLDER_RATIONALE",
                            message=f"Question '{q_id}': unstructured_model.phase3_formulation.options[{o_idx}] contains a generic placeholder 'error_rationale': '{opt['error_rationale']}'",
                            item_id=q_id
                        ))
            ce = p3.get("correct_expression")
            if isinstance(ce, dict):
                for fld in ("expression", "value", "canonical_algebraic"):
                    if isinstance(ce.get(fld), str) and ce[fld]:
                        errors.extend(check_latex_and_templates(ce[fld], q_id, f"unstructured_model.phase3_formulation.correct_expression.{fld}"))
                for eq_idx, eq_val in enumerate(ce.get("accepted_equivalents") or []):
                    if isinstance(eq_val, str) and eq_val:
                        errors.extend(check_latex_and_templates(eq_val, q_id, f"unstructured_model.phase3_formulation.correct_expression.accepted_equivalents[{eq_idx}]"))
            for dist_key in ("distractors", "diagnostic_distractors"):
                for d_idx, dd in enumerate(p3.get(dist_key) or []):
                    if isinstance(dd, dict):
                        d_rat = dd.get("error_rationale")
                        if d_rat is None or (isinstance(d_rat, str) and not d_rat.strip()) or is_placeholder_rationale(d_rat):
                            errors.append(ValidationError(
                                rule_id="R-17",
                                code="ERR_PLACEHOLDER_RATIONALE",
                                message=f"Question '{q_id}': unstructured_model.phase3_formulation.{dist_key}[{d_idx}] must include a non-placeholder 'error_rationale'",
                                item_id=q_id
                            ))
                        elif isinstance(d_rat, str):
                            errors.extend(check_latex_and_templates(d_rat, q_id, f"unstructured_model.phase3_formulation.{dist_key}[{d_idx}].error_rationale"))
                        for expr_fld in ("expression", "value"):
                            if isinstance(dd.get(expr_fld), str) and dd[expr_fld]:
                                errors.extend(check_latex_and_templates(dd[expr_fld], q_id, f"unstructured_model.phase3_formulation.{dist_key}[{d_idx}].{expr_fld}"))
                        for eq_idx, eq_val in enumerate(dd.get("accepted_equivalents") or []):
                            if isinstance(eq_val, str) and eq_val:
                                errors.extend(check_latex_and_templates(eq_val, q_id, f"unstructured_model.phase3_formulation.{dist_key}[{d_idx}].accepted_equivalents[{eq_idx}]"))
        elif itype == "invariant_canvas" and isinstance(q.get("invariant_canvas"), dict):
            ic = q["invariant_canvas"]
            ic_mode = str(ic.get("mode") or "cartesian").strip().lower()
            if ic_mode == "cartesian":
                for axis_k in ("x_label", "y_label"):
                    if isinstance(ic.get(axis_k), str):
                        errors.extend(check_latex_and_templates(ic[axis_k], q_id, f"invariant_canvas.{axis_k}"))
                for coll_k in (
                    "fixed_curves",
                    "interactive_curves",
                    "interactive_points",
                    "fixed_points",
                    "sliders",
                    "segments",
                    "polygons",
                    "shaded_regions",
                ):
                    for c_idx, c_item in enumerate(ic.get(coll_k) or []):
                        if isinstance(c_item, dict) and isinstance(c_item.get("label"), str):
                            errors.extend(check_latex_and_templates(c_item["label"], q_id, f"invariant_canvas.{coll_k}[{c_idx}].label"))
                for i_idx, inv in enumerate(ic.get("invariants") or []):
                    if isinstance(inv, dict) and isinstance(inv.get("error_rationale"), str):
                        errors.extend(check_latex_and_templates(inv["error_rationale"], q_id, f"invariant_canvas.invariants[{i_idx}].error_rationale"))
            elif ic_mode == "tree":
                for n_idx, nd in enumerate(ic.get("nodes") or []):
                    if isinstance(nd, dict) and isinstance(nd.get("label"), str):
                        errors.extend(check_latex_and_templates(nd["label"], q_id, f"invariant_canvas.nodes[{n_idx}].label"))
                for e_idx, ed in enumerate(ic.get("edges") or []):
                    if isinstance(ed, dict) and isinstance(ed.get("label"), str):
                        errors.extend(check_latex_and_templates(ed["label"], q_id, f"invariant_canvas.edges[{e_idx}].label"))
                ti = ic.get("tree_invariants")
                if isinstance(ti, dict):
                    for rk in ("edge_error_rationale", "info_set_error_rationale"):
                        if isinstance(ti.get(rk), str):
                            errors.extend(check_latex_and_templates(ti[rk], q_id, f"invariant_canvas.tree_invariants.{rk}"))

        # --- Rule R-19: Answer Leak in fill_in_the_blank, open_symbolic, multiple_choice_7_options, and multiple_select ---
        if itype in ("fill_in_the_blank", "open_symbolic", "multiple_choice_7_options", "multiple_select"):
            stem = q.get("stem")
            if isinstance(stem, str):
                candidate_answers: list[str] = []
                if itype in ("fill_in_the_blank", "open_symbolic"):
                    ans = q.get("correct_answer")
                    if ans is not None:
                        if isinstance(ans, (int, float)) and not isinstance(ans, bool):
                            candidate_answers.append(str(ans))
                        elif isinstance(ans, str):
                            candidate_answers.append(ans)
                        elif isinstance(ans, list):
                            for item in ans:
                                if isinstance(item, (int, float)) and not isinstance(item, bool):
                                    candidate_answers.append(str(item))
                                elif isinstance(item, str):
                                    candidate_answers.append(item)
                        elif isinstance(ans, dict):
                            val = ans.get("value")
                            expr = ans.get("expression")
                            if isinstance(val, (int, float)) and not isinstance(val, bool):
                                candidate_answers.append(str(val))
                            elif isinstance(val, str):
                                candidate_answers.append(val)
                            elif isinstance(val, list):
                                for item in val:
                                    if isinstance(item, (int, float)) and not isinstance(item, bool):
                                        candidate_answers.append(str(item))
                                    elif isinstance(item, str):
                                        candidate_answers.append(item)
                            if isinstance(expr, str):
                                candidate_answers.append(expr)
                else:
                    for opt in (q.get("options") or []):
                        if isinstance(opt, dict) and opt.get("is_correct") is True:
                            c_text = opt.get("content") or opt.get("text")
                            if isinstance(c_text, str) and c_text.strip():
                                candidate_answers.append(c_text)

                # Detección de fuga literal de token X=@X@ en el stem
                m_token = re.search(r"\b([a-zA-Z_]\w*)\s*=\s*@\1@(?!\w)", stem)
                if m_token:
                    errors.append(ValidationError(
                        rule_id="R-19",
                        code="ERR_ANSWER_LEAK",
                        message=f"Question '{q_id}': Stem explicitly leaks literal PrairieLearn token '{m_token.group(0)}'",
                        item_id=q_id
                    ))

                for cand in candidate_answers:
                    clean_cand = cand.strip().strip("$").strip()
                    if not clean_cand:
                        continue

                    # Para MC7 y MS, evitar falsos positivos en variables simbólicas o escalares de un dígito o números simples
                    if itype in ("multiple_choice_7_options", "multiple_select"):
                        if len(clean_cand) <= 1 or clean_cand.isdigit():
                            continue

                    escaped_cand = re.escape(clean_cand)
                    leak_pattern = re.compile(
                        rf"(?:=\s*|\bes\s+(?:igual\s+a\s+)?)\$?{escaped_cand}\$?(?=[^0-9a-zA-Z]|$)",
                        re.IGNORECASE
                    )
                    if leak_pattern.search(stem):
                        errors.append(ValidationError(
                            rule_id="R-19",
                            code="ERR_ANSWER_LEAK",
                            message=f"Question '{q_id}': Stem explicitly leaks the correct answer '{clean_cand}' as '= {clean_cand}' or 'es {clean_cand}'",
                            item_id=q_id
                        ))
                        break
        elif itype == "invariant_canvas" and isinstance(q.get("invariant_canvas"), dict):
            ic = q["invariant_canvas"]
            ic_mode = str(ic.get("mode") or "cartesian").strip().lower()
            stem = q.get("stem")
            if ic_mode == "cartesian" and isinstance(stem, str) and stem:
                def _norm_c(val: Any) -> Any:
                    if isinstance(val, bool) or val is None:
                        return val
                    if isinstance(val, (int, float)):
                        return float(val)
                    if isinstance(val, str):
                        try:
                            return float(val.strip())
                        except ValueError:
                            return val.strip()
                    return val

                def _tok_c(val: Any) -> str:
                    if isinstance(val, (int, float)) and not isinstance(val, bool) and float(val).is_integer():
                        return rf"{re.escape(str(int(val)))}(?:\.0+)?"
                    return re.escape(str(val))

                fixed_coords = {
                    (_norm_c(fp.get("x")), _norm_c(fp.get("y")))
                    for fp in (ic.get("fixed_points") or [])
                    if isinstance(fp, dict)
                }
                for inv in (ic.get("invariants") or []):
                    if not isinstance(inv, dict):
                        continue
                    inv_kind = str(inv.get("kind") or "").strip()
                    if inv_kind not in ("point_coords", "kink_at"):
                        continue
                    tx = inv.get("target_x") if inv.get("target_x") is not None else (inv.get("x") if inv_kind == "kink_at" else None)
                    ty = inv.get("target_y")
                    if tx is None or ty is None or (_norm_c(tx), _norm_c(ty)) in fixed_coords:
                        continue
                    leak_pat = rf"\(\s*{_tok_c(tx)}\s*,\s*{_tok_c(ty)}\s*\)"
                    if re.search(leak_pat, stem):
                        errors.append(ValidationError(
                            rule_id="R-19",
                            code="ERR_ANSWER_LEAK",
                            message=f"Question '{q_id}': Stem explicitly leaks invariant_canvas target coordinate pair '({tx}, {ty})'",
                            item_id=q_id
                        ))
                        break

        # R-28: Atlas v2 Graph QA Rules (shared with C2C Stage 3 via src.validator.graph_rules)
        if strict and (isinstance(q.get("graph"), dict) or has_visual_options(q)):
            for g_code, g_msg, _g_hint in collect_graph_issues(q, str(itype or ""), strict=True):
                errors.append(ValidationError(
                    rule_id="R-28",
                    code=f"ERR_{g_code.replace('-', '_')}",
                    message=f"Question '{q_id}': [{g_code}] {g_msg}",
                    item_id=q_id
                ))

    return errors
