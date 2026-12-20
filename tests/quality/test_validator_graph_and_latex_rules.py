"""Unit tests for unified Atlas v2 Graph QA (R-28), visual cardinality (R-10/R-12/R-13),
and even-dollar truncated inline LaTeX detection (R-20).
"""

from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
C2C_DIR = REPO_ROOT / ".agents" / "skills" / "content-to-course"
if str(C2C_DIR) not in sys.path:
    sys.path.insert(0, str(C2C_DIR))

from engine.graph_checks import validate_question_graphs
from src.validator.graph_rules import collect_graph_issues
from src.validator.rules import check_extended_quality_rules, check_semantic_rules


def _valid_cartesian_graph(c: float = 4.0) -> dict:
    return {
        "x_range": [0, 10],
        "y_range": [0, 12],
        "x_label": "x",
        "y_label": "y",
        "curves": [
            {"id": "f", "expression": f"x + {c}", "color": "#2563eb"},
            {"id": "g", "expression": "2*x", "color": "#dc2626"},
        ],
        "points": [{"x": c, "y": 2 * c, "type": "closed", "label": "E"}],
    }


def _make_base_course(questions: list[dict]) -> dict:
    return {
        "competencies": [{"id": "C-01", "name": "Comp 1", "category": "Concept"}],
        "questions": questions,
    }


def _make_visual_options(count: int, n_correct: int) -> list[dict]:
    return [
        {
            "id": f"opt_{i}",
            "option_id": chr(65 + i),
            "content": f"Curva de nivel {i + 1}",
            "is_correct": i < n_correct,
            "error_rationale": None if i < n_correct else f"Omite el desplazamiento ${i + 1}$.",
            "graph": _valid_cartesian_graph(float(i + 1)),
        }
        for i in range(count)
    ]


def test_r12_r13_visual_ms_accepts_5_and_6_options_rejects_7() -> None:
    q6 = {
        "id": "Q-V6",
        "competency_id": "C-01",
        "interaction_type": "multiple_select",
        "options": _make_visual_options(6, 2),
    }
    errs6 = check_semantic_rules(_make_base_course([q6]), strict=True)
    assert not [e for e in errs6 if e.rule_id in ("R-12", "R-13")]

    q5_bad_k = {
        "id": "Q-V5-BADK",
        "competency_id": "C-01",
        "interaction_type": "multiple_select",
        "options": _make_visual_options(5, 5),
    }
    errs5_k = check_semantic_rules(_make_base_course([q5_bad_k]), strict=True)
    assert any(e.rule_id == "R-13" for e in errs5_k)

    q7_vis = {
        "id": "Q-V7",
        "competency_id": "C-01",
        "interaction_type": "multiple_select",
        "options": _make_visual_options(7, 2),
    }
    errs7 = check_semantic_rules(_make_base_course([q7_vis]), strict=True)
    assert any(e.rule_id == "R-12" for e in errs7)


def test_r10_visual_mc_accepts_6_options_and_textual_requires_7() -> None:
    q_vis6 = {
        "id": "Q-MC-V6",
        "competency_id": "C-01",
        "interaction_type": "multiple_choice_7_options",
        "options": _make_visual_options(6, 1),
    }
    errs_vis = check_semantic_rules(_make_base_course([q_vis6]), strict=True)
    assert not [e for e in errs_vis if e.rule_id in ("R-10", "R-11")]

    q_txt6 = {
        "id": "Q-MC-T6",
        "competency_id": "C-01",
        "interaction_type": "multiple_choice_7_options",
        "options": [
            {"id": f"opt_{i}", "content": f"Opcion {i}", "is_correct": i == 0}
            for i in range(6)
        ],
    }
    errs_txt = check_semantic_rules(_make_base_course([q_txt6]), strict=True)
    assert any(e.rule_id == "R-10" for e in errs_txt)


def test_r20_catches_truncated_even_dollar_and_allows_single_letter_vars() -> None:
    q_bad = {
        "id": "Q-BAD-LATEX",
        "competency_id": "C-01",
        "interaction_type": "multiple_choice_7_options",
        "stem": "Diagrama de estados con fronteras $ y $.",
        "options": [],
    }
    errs_bad = check_extended_quality_rules(_make_base_course([q_bad]), strict=True)
    assert any(e.rule_id == "R-20" and "$ y $" in e.message for e in errs_bad)

    q_ok = {
        "id": "Q-OK-VARS",
        "competency_id": "C-01",
        "interaction_type": "fill_in_the_blank",
        "stem": "Sea $Y$ el PIB, $y$ el producto per cápita, $A$ la PTF y $e$ el tipo de cambio.",
        "detailed_solution": "Se evalúa $Y$, $y$, $A$ y $e$ en el estado estacionario.",
    }
    errs_ok = check_extended_quality_rules(_make_base_course([q_ok]), strict=True)
    assert not [e for e in errs_ok if e.rule_id == "R-20"]


def test_r28_shared_graph_rules_and_c2c_adapter_stay_in_sync() -> None:
    opts = _make_visual_options(5, 2)
    # Duplicate graph across options 0 and 1
    opts[1]["graph"] = _valid_cartesian_graph(1.0)
    q = {
        "id": "Q-DUP",
        "competency_id": "C-01",
        "interaction_type": "multiple_select",
        "stem": "Seleccione las gráficas compatibles.",
        "options": opts,
    }
    # Shared core issues
    issues = collect_graph_issues(q, "multiple_select", strict=True)
    assert any(code == "GRAPH-DUP-OPT" for code, _, _ in issues)

    # C2C Stage 3 adapter sees the exact same code
    c2c_errs = validate_question_graphs(q, "multiple_select", "C-01", "Q-DUP", strict=True)
    assert any("GRAPH-DUP-OPT" in e for e in c2c_errs)

    # Stage 6 validator emits R-28 with ERR_GRAPH_DUP_OPT
    val_errs = check_extended_quality_rules(_make_base_course([q]), strict=True)
    assert any(e.rule_id == "R-28" and e.code == "ERR_GRAPH_DUP_OPT" for e in val_errs)
