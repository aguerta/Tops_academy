"""Shared deterministic Graph QA checks for Atlas v2 (Rule R-24).

Single source of truth used by BOTH:
- `src.validator` (Stage 6 strict validation & standalone JSON auditing)
- `.agents/skills/content-to-course/engine/graph_checks.py` (Stage 3 C2C diagnostics)

Zero LLM tokens, < 5 ms. Enforces:
1. [GRAPH-SCHEMA]: canonical keys only (no x_axis/y_axis, x_min/x_max, fn, or piecewise_paths.points);
   valid state_graph nodes/edges references.
2. [GRAPH-DUP-OPT]: no two Nivel B options share a canonicalized identical graph.
3. [GRAPH-OPT-COUNT]: visual Nivel B items must have 5..6 options (no 7-option clutter).
4. [GRAPH-OOB]: Cartesian points, segments, piecewise_paths endpoints, and annotations lie inside
   [x_range] x [y_range] (3% margin); domain-clipped curves span >= 12% of x_range.
5. [GRAPH-SPOILER]: Nivel B option labels stay brief (<= 72 chars) and neutral (no spoiling words
   or fixed A..G / 1..7 prefixes); annotations avoid evaluative giveaways.
6. [GRAPH-TRIVIAL]: reject sparse Cartesian graphs (0 curves/piecewise/panels, <= 1 seg, <= 3 pts).
7. [GRAPH-REDUNDANT-EQ]: Nivel A numeric/symbolic stem must not duplicate all graph constants.
"""

from __future__ import annotations

import json
import math
import re
from typing import Any, Dict, List, Optional, Tuple

_SPOILER_TEXT_RE = re.compile(
    r"\b(?:inv[áa]lid[oa]|v[áa]lid[oa]|err[óo]ne[oa]|incorrect[oa]|correct[oa]|"
    r"rompe|excediendo|intercambia|invierte|omite|constante\s+sin|sin\s+fluctuaci[óo]n)\b",
    re.IGNORECASE,
)
_FIXED_PREFIX_RE = re.compile(
    r"^\s*(?:grafo|trayectoria|gr[áa]fic[oa]|diagrama)\s+[A-G1-7]\s*:",
    re.IGNORECASE,
)
_SPOILER_ANN_RE = re.compile(
    r"(?:inv[áa]lid|deriva\s*[><=]|solo\s+marginal|\bfijo\b)",
    re.IGNORECASE,
)


def _round_nested(obj: Any) -> Any:
    if isinstance(obj, float):
        if not math.isfinite(obj):
            return str(obj)
        return round(obj, 4)
    if isinstance(obj, int) or isinstance(obj, bool) or obj is None:
        return obj
    if isinstance(obj, str):
        return obj.strip()
    if isinstance(obj, list):
        items = [_round_nested(x) for x in obj]
        try:
            return sorted(items, key=lambda v: json.dumps(v, sort_keys=True, ensure_ascii=False))
        except Exception:
            return items
    if isinstance(obj, dict):
        return {k: _round_nested(obj[k]) for k in sorted(obj.keys())}
    return str(obj)


def _canonical_graph_sig(graph: Dict[str, Any]) -> str:
    return json.dumps(_round_nested(graph), sort_keys=True, ensure_ascii=False)


def _to_float(val: Any) -> Optional[float]:
    if isinstance(val, bool):
        return None
    if isinstance(val, (int, float)):
        return float(val) if math.isfinite(float(val)) else None
    if isinstance(val, str):
        try:
            f = float(val.strip())
            return f if math.isfinite(f) else None
        except ValueError:
            return None
    return None


def _check_single_graph(
    graph: Dict[str, Any],
    context_label: str,
) -> List[Tuple[str, str, str]]:
    """Return list of (code, message, hint) tuples for a single GraphSpec dict."""
    issues: List[Tuple[str, str, str]] = []
    if not isinstance(graph, dict):
        return [("GRAPH-SCHEMA", f"{context_label}: 'graph' debe ser un dict.", "Retornar un GraphSpec válido.")]

    if "x_axis" in graph or "y_axis" in graph:
        issues.append((
            "GRAPH-SCHEMA",
            f"{context_label}: usa claves obsoletas 'x_axis'/'y_axis'.",
            "Usar 'x_range', 'y_range', 'x_label' y 'y_label' según Atlas v2.",
        ))

    if graph.get("type") == "state_graph":
        nodes = graph.get("nodes")
        edges = graph.get("edges")
        if not isinstance(nodes, list) or len(nodes) < 2:
            issues.append((
                "GRAPH-SCHEMA",
                f"{context_label}: state_graph requiere >= 2 nodos en 'nodes'.",
                "Definir al menos 2 nodos con {id, x, y, label?}.",
            ))
            return issues
        node_ids = {str(n.get("id")) for n in nodes if isinstance(n, dict) and n.get("id") is not None}
        if not isinstance(edges, list) or len(edges) < 1:
            issues.append((
                "GRAPH-SCHEMA",
                f"{context_label}: state_graph requiere >= 1 arista en 'edges'.",
                "Definir aristas dirigidas con {from, to, label?}.",
            ))
        else:
            for e_idx, edge in enumerate(edges):
                if not isinstance(edge, dict):
                    issues.append(("GRAPH-SCHEMA", f"{context_label}: edges[{e_idx}] no es dict.", "Usar {from, to}."))
                    continue
                src = str(edge.get("from"))
                dst = str(edge.get("to"))
                if src not in node_ids or dst not in node_ids:
                    issues.append((
                        "GRAPH-SCHEMA",
                        f"{context_label}: edges[{e_idx}] referencia nodo inexistente ({src}->{dst}).",
                        "Verificar que 'from' y 'to' coincidan con ids de 'nodes'.",
                    ))
        return issues

    # Multi-panel recursion
    panels = graph.get("panels")
    if isinstance(panels, list) and panels:
        for p_idx, panel in enumerate(panels):
            if isinstance(panel, dict):
                issues.extend(_check_single_graph(panel, f"{context_label}.panels[{p_idx}]"))
        return issues

    # Cartesian validation
    xr = graph.get("x_range")
    yr = graph.get("y_range")
    x_min = x_max = y_min = y_max = None
    dx = dy = 0.0
    if isinstance(xr, list) and len(xr) == 2:
        x_min, x_max = _to_float(xr[0]), _to_float(xr[1])
    if isinstance(yr, list) and len(yr) == 2:
        y_min, y_max = _to_float(yr[0]), _to_float(yr[1])
    if None in (x_min, x_max, y_min, y_max) or x_max <= x_min or y_max <= y_min:  # type: ignore[operator]
        issues.append((
            "GRAPH-SCHEMA",
            f"{context_label}: 'x_range' o 'y_range' ausente o inválido.",
            "Declarar x_range=[min, max] e y_range=[min, max] con min < max.",
        ))
    else:
        dx = float(x_max - x_min)  # type: ignore[operator]
        dy = float(y_max - y_min)  # type: ignore[operator]

    curves = graph.get("curves") or []
    segments = graph.get("segments") or []
    points = graph.get("points") or []
    pws = graph.get("piecewise_paths") or []
    polygons = graph.get("polygons") or []
    shaded = graph.get("shaded_regions") or []
    anns = graph.get("annotations") or []

    # [GRAPH-SCHEMA] curves & piecewise_paths
    for c_idx, curve in enumerate(curves):
        if not isinstance(curve, dict):
            continue
        if "x_min" in curve or "x_max" in curve:
            issues.append((
                "GRAPH-SCHEMA",
                f"{context_label}.curves[{c_idx}]: usa 'x_min'/'x_max' no canónicos.",
                "Reemplazar por 'domain': [a, b].",
            ))
        if "fn" in curve and "expression" not in curve:
            issues.append((
                "GRAPH-SCHEMA",
                f"{context_label}.curves[{c_idx}]: usa 'fn' legado en vez de 'expression'.",
                "Usar 'expression' en sintaxis matemática de x.",
            ))
        dom = curve.get("domain")
        if dx > 0 and isinstance(dom, list) and len(dom) == 2:
            d0, d1 = _to_float(dom[0]), _to_float(dom[1])
            if d0 is not None and d1 is not None and (d1 - d0) < 0.12 * dx:
                issues.append((
                    "GRAPH-OOB",
                    f"{context_label}.curves[{c_idx}]: dominio [{d0}, {d1}] cubre < 12% de x_range (muñón flotante).",
                    "Ajustar 'x_range' o ampliar 'domain' para mostrar la curva completa.",
                ))

    for pw_idx, pw in enumerate(pws):
        if not isinstance(pw, dict):
            continue
        pw_segs = pw.get("segments")
        if not isinstance(pw_segs, list) or not pw_segs:
            issues.append((
                "GRAPH-SCHEMA",
                f"{context_label}.piecewise_paths[{pw_idx}]: falta 'segments' no vacío (no usar 'points' suelto).",
                "Usar {'segments': [{'from': [x1,y1], 'to': [x2,y2], 'left'?: 'open'|'closed', 'right'?: 'open'|'closed'}]}.",
            ))

    # [GRAPH-TRIVIAL]
    if not curves and not pws and not polygons and not shaded and len(segments) <= 1 and len(points) <= 3:
        issues.append((
            "GRAPH-TRIVIAL",
            f"{context_label}: gráfico cartesiano trivial/disperso (0 curvas/piecewise, <=1 segmento, <=3 puntos).",
            "Omitir 'graph' si el enunciado ya da todos los parámetros o agregar las curvas/tramos necesarios.",
        ))

    # [GRAPH-OOB] points, segments, piecewise_paths, annotations (3% margin)
    if dx > 0 and dy > 0:
        x_lo = float(x_min) - 0.03 * dx  # type: ignore[arg-type]
        x_hi = float(x_max) + 0.03 * dx  # type: ignore[arg-type]
        y_lo = float(y_min) - 0.03 * dy  # type: ignore[arg-type]
        y_hi = float(y_max) + 0.03 * dy  # type: ignore[arg-type]

        def _oob(xv: Any, yv: Any) -> bool:
            xf, yf = _to_float(xv), _to_float(yv)
            if xf is None or yf is None:
                return False
            return xf < x_lo or xf > x_hi or yf < y_lo or yf > y_hi

        for p_idx, pt in enumerate(points):
            if isinstance(pt, dict) and _oob(pt.get("x"), pt.get("y")):
                issues.append((
                    "GRAPH-OOB",
                    f"{context_label}.points[{p_idx}] ({pt.get('x')}, {pt.get('y')}) fuera de x_range/y_range.",
                    "Ampliar x_range/y_range para incluir todos los puntos.",
                ))
        for s_idx, seg in enumerate(segments):
            if not isinstance(seg, dict):
                continue
            fr, to = seg.get("from"), seg.get("to")
            if isinstance(fr, list) and len(fr) == 2 and _oob(fr[0], fr[1]):
                issues.append((
                    "GRAPH-OOB",
                    f"{context_label}.segments[{s_idx}].from {fr} fuera de x_range/y_range.",
                    "Ajustar x_range/y_range o recortar el segmento.",
                ))
            elif isinstance(to, list) and len(to) == 2 and _oob(to[0], to[1]):
                issues.append((
                    "GRAPH-OOB",
                    f"{context_label}.segments[{s_idx}].to {to} fuera de x_range/y_range.",
                    "Ajustar x_range/y_range o recortar el segmento.",
                ))
        for pw_idx, pw in enumerate(pws):
            if not isinstance(pw, dict):
                continue
            for s_idx, seg in enumerate(pw.get("segments") or []):
                if not isinstance(seg, dict):
                    continue
                fr, to = seg.get("from"), seg.get("to")
                if (isinstance(fr, list) and len(fr) == 2 and _oob(fr[0], fr[1])) or (
                    isinstance(to, list) and len(to) == 2 and _oob(to[0], to[1])
                ):
                    issues.append((
                        "GRAPH-OOB",
                        f"{context_label}.piecewise_paths[{pw_idx}].segments[{s_idx}] fuera de x_range/y_range.",
                        "Ajustar x_range/y_range para contener todos los tramos.",
                    ))
                    break
        for a_idx, ann in enumerate(anns):
            if isinstance(ann, dict) and _oob(ann.get("x"), ann.get("y")):
                issues.append((
                    "GRAPH-OOB",
                    f"{context_label}.annotations[{a_idx}] ({ann.get('x')}, {ann.get('y')}) fuera de x_range/y_range.",
                    "Reubicar la anotación dentro de [x_range] x [y_range].",
                ))

    # [GRAPH-SPOILER] on annotations
    for a_idx, ann in enumerate(anns):
        if isinstance(ann, dict):
            atxt = str(ann.get("text") or "")
            if _SPOILER_ANN_RE.search(atxt):
                issues.append((
                    "GRAPH-SPOILER",
                    f"{context_label}.annotations[{a_idx}]: texto evaluativo/spoiler '{atxt[:40]}'.",
                    "Usar solo etiquetas geométricas neutras en annotations.",
                ))

    return issues


def has_visual_options(question: Dict[str, Any]) -> bool:
    """Return True if a question contains any option with a GraphSpec dict."""
    opts = question.get("options") if isinstance(question, dict) else None
    return isinstance(opts, list) and any(
        isinstance(o, dict) and isinstance(o.get("graph"), dict) for o in opts
    )


def collect_graph_issues(
    assembled_q: Dict[str, Any],
    interaction_type: str,
    strict: bool = True,
) -> List[Tuple[str, str, str]]:
    """Return deduplicated list of (code, message, hint) tuples for a question's graphs."""
    if not strict or not isinstance(assembled_q, dict):
        return []

    raw_issues: List[Tuple[str, str, str]] = []
    stim_graph = assembled_q.get("graph")
    if isinstance(stim_graph, dict):
        raw_issues.extend(_check_single_graph(stim_graph, "graph"))

    opts = assembled_q.get("options") or []
    visual_opts = [
        (i, o) for i, o in enumerate(opts)
        if isinstance(opts, list) and isinstance(o, dict) and isinstance(o.get("graph"), dict)
    ]

    # [GRAPH-REDUNDANT-EQ]: Nivel A numeric/symbolic stem duplicates all graph constants
    if (
        isinstance(stim_graph, dict)
        and not visual_opts
        and str(interaction_type or "").lower() in ("fill_in_the_blank", "fib", "open_symbolic")
        and stim_graph.get("type") != "state_graph"
    ):
        stem_str = str(assembled_q.get("stem") or "")
        has_eq_in_stem = bool(re.search(r"[A-Za-z_]+\([a-zA-Z0-9_,]+\)\s*=\s*[-+0-9]", stem_str))
        if has_eq_in_stem:
            graph_blobs = [str(c.get("expression") or "") for c in (stim_graph.get("curves") or []) if isinstance(c, dict)]
            graph_blobs.extend(str(a.get("text") or "") for a in (stim_graph.get("annotations") or []) if isinstance(a, dict))
            graph_nums = {
                n for blob in graph_blobs
                for n in re.findall(r"\b\d+(?:\.\d+)?\b", blob)
                if n not in ("0", "1", "2") and (len(n) >= 2 or "." in n)
            }
            if graph_nums and all(n in stem_str for n in graph_nums):
                raw_issues.append((
                    "GRAPH-REDUNDANT-EQ",
                    "El enunciado ya entrega la ecuación y todos los parámetros del gráfico.",
                    "Deja al menos 1 parámetro clave exclusivamente en el gráfico o bien omite 'graph'.",
                ))

    if visual_opts:
        # [GRAPH-OPT-COUNT]
        if not (5 <= len(opts) <= 6):
            raw_issues.append((
                "GRAPH-OPT-COUNT",
                f"Ítem visual Nivel B ({interaction_type}) debe tener entre 5 y 6 opciones (encontradas {len(opts)}).",
                "Ajustar 'options' a exactamente 5 o 6 gráficos distintos.",
            ))

        sigs: Dict[str, int] = {}
        for idx, opt in visual_opts:
            og = opt["graph"]
            raw_issues.extend(_check_single_graph(og, f"options[{idx}].graph"))
            sig = _canonical_graph_sig(og)
            if sig in sigs:
                raw_issues.append((
                    "GRAPH-DUP-OPT",
                    f"options[{idx}].graph duplica exactamente options[{sigs[sig]}].graph.",
                    "Asegurar que cada opción visual codifique una curva o topología distinta.",
                ))
            else:
                sigs[sig] = idx

            txt = str(opt.get("content") or opt.get("value") or opt.get("text") or "").strip()
            if txt:
                if len(txt) > 72:
                    raw_issues.append((
                        "GRAPH-SPOILER",
                        f"options[{idx}]: etiqueta visual demasiado larga ({len(txt)} > 72c); riesgo de spoiler.",
                        "Acortar la etiqueta a una descripción breve y neutra (<= 72c).",
                    ))
                elif _FIXED_PREFIX_RE.search(txt):
                    raw_issues.append((
                        "GRAPH-SPOILER",
                        f"options[{idx}]: prefijo fijo '{txt[:24]}' choca tras barajar opciones.",
                        "Quitar prefijos 'Grafo A/B/1/2:' o 'Trayectoria A:'.",
                    ))
                elif _SPOILER_TEXT_RE.search(txt):
                    raw_issues.append((
                        "GRAPH-SPOILER",
                        f"options[{idx}]: etiqueta visual contiene spoiler '{txt[:48]}'.",
                        "Usar etiqueta neutra; mover el diagnóstico a 'error_rationale'.",
                    ))

    deduped: List[Tuple[str, str, str]] = []
    seen = set()
    for code, msg, hint in raw_issues:
        key = (code, msg)
        if key in seen:
            continue
        seen.add(key)
        deduped.append((code, msg, hint))
    return deduped
