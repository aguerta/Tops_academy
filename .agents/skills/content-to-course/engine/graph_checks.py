"""C2C diagnostic adapter over shared `src.validator.graph_rules` (Rule R-24).

Single source of truth lives in `src/validator/graph_rules.py` so Stage 3
(`check_templates.py`) and Stage 6 (`src.validator.cli --strict`) enforce
identical Atlas v2 graph rules with zero drift.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Dict, List

_REPO_ROOT = Path(__file__).resolve().parents[4]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from engine.template_diagnostics import format_diagnostic_error
from src.validator.graph_rules import (  # noqa: F401
    _check_single_graph,
    collect_graph_issues,
    has_visual_options,
)


def validate_question_graphs(
    assembled_q: Dict[str, Any],
    interaction_type: str,
    competency_id: str,
    tpl_id: str,
    strict: bool = True,
) -> List[str]:
    """Validate Nivel A (`graph`) and Nivel B (`options[*]['graph']`) deterministically."""
    deduped = collect_graph_issues(assembled_q, interaction_type, strict=strict)
    errors: List[str] = []
    for code, msg, hint in deduped:
        errors.append(format_diagnostic_error(
            f"{code}: VALIDACIÓN GRÁFICA ATLAS V2",
            competency_id,
            tpl_id,
            tpl_id,
            "graph",
            msg[:80],
            f"[-] [{code}] En '{tpl_id}': {msg}",
            [hint],
        ))
    return errors
