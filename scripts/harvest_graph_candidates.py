"""Zero-token local PDF harvester (v2) for high-value graphical figures and exercises.

Scans one or more PDF files or directories using PyMuPDF (0 LLM tokens) to:
1. Classify each PDF as TEXT, OCR_SCAN (full-page raster scan + OCR text layer),
   SLIDES (Beamer/deck with template chrome), or SCANNED (pure image, no text layer).
2. Extract Table of Contents (TOC) or infer chapter/section headings when TOC=0.
3. Score each page using clean visual & textual signals while filtering out:
   - Full-page scanned background images (prevents 100% false positives on OCR PDFs)
   - Inline cross-references ("see Figure 19.1") vs. true start-of-line figure captions
   - LaTeX fraction bars, underlines, and pure table grids (Cuadro/Table)
   - Pure 2x2/3x3 payoff-matrix pages without geometric diagrams
4. Enforce chapter/window diversity across the book so top-K covers all chapters.
5. Support automatic TOC-guided sampling (`--toc-sample`) for pure-scanned PDFs with TOC
   (e.g., Romer 2005 with 485 TOC entries).
6. Emit JSON manifest + Markdown summary + 2x2 contact-sheet PNGs for visual triage.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import statistics
import time
from collections import defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

import pymupdf


# --- Bilingual (ES / EN) regex patterns ---

# True figure caption at start of line/block (requires descriptive words after number; rejects wrapped inline refs like "Figure 208.1.")
FIGURE_CAPTION_LINE_RE = re.compile(
    r"(?:^|\n)\s*(?:Figura|Figure|Fig\.|Gr[aá]fic[ao]|Diagrama|Diagram|Chart)\s+\d+(?:[.\-]\d+)?(?:\s*[:\-]|\s+[A-ZÁÉÍÓÚa-záéíóú]{2,}\s+[A-Za-zÁÉÍÓÚáéíóú])",
    re.IGNORECASE,
)

# Inline cross-reference fallback (much weaker weight)
FIGURE_REF_INLINE_RE = re.compile(
    r"\b(?:Figura|Figure|Fig\.|Gr[aá]fic[ao]|Diagrama)\s+\d+(?:[.\-]\d+)?",
    re.IGNORECASE,
)

TABLE_HEADER_RE = re.compile(
    r"\b(?:Cuadro|Tabla|Table)\s+\d+(?:[.\-]\d+)?",
    re.IGNORECASE,
)

CHAPTER_HEADING_RE = re.compile(
    r"(?:^|\n)\s*((?:Chapter|Cap[ií]tulo|Tema|Unidad|Part)\s+\d+[^\n]{0,55})",
    re.IGNORECASE,
)

EXERCISE_HEADER_RE = re.compile(
    r"(?:^|\n)\s*(?:\d+(?:\.\d+)*\.?\s+)?(?:Ejercicios|Problemas|Exercises|Problems|Problem\s+Set|Cuestiones|Pr[aá]ctica)\b",
    re.IGNORECASE,
)

GRAPH_ACTION_VERBS_RE = re.compile(
    r"\b("
    r"dibuje|dibujar|grafique|graficar|trace|trazar|bosqueje|bosquejar|"
    r"represente\s+gr[aá]ficamente|ilustre\s+gr[aá]ficamente|muestre\s+gr[aá]ficamente|"
    r"sketch|draw\s+(?:a|the|all)|plot\s+(?:the|a)|graph\s+(?:the|a)|"
    r"shade\s+(?:in|the)|darken\s+the|"
    r"illustrate\s+(?:graphically|in\s+a\s+diagram)|show\s+(?:graphically|in\s+a\s+phase)"
    r")\b",
    re.IGNORECASE,
)

DOMAIN_GRAPH_TERMS_RE = re.compile(
    r"\b("
    # Dynamical systems & macro
    r"diagrama\s+de\s+fases?|plano\s+de\s+fases?|retrato\s+de\s+fases?|isoclina|nulclina|"
    r"brazo\s+de\s+silla|senda\s+de\s+silla|punto\s+de\s+silla|estado\s+estacionario|"
    r"bifurcaci[oó]n|campo\s+vectorial|telara[ñn]a|trayectorias?|ciclo\s+l[ií]mite|hist[eé]resis|"
    r"phase\s+diagram|phase\s+plane|phase\s+portrait|isocline|nullcline|"
    r"saddle\s+path|saddle\s+point|steady\s+state|bifurcation|vector\s+field|cobweb|limit\s+cycle|"
    r"overshooting|undershooting|liquidity\s+trap|golden\s+rule|regla\s+de\s+oro|"
    # Microeconomics
    r"restricci[oó]n\s+presupuestaria|curvas?\s+de\s+indiferencia|caja\s+de\s+edgeworth|curva\s+de\s+contrato|"
    r"demanda\s+quebrada|soluci[oó]n\s+de\s+esquina|isocuanta|isocosto|slutsky|"
    r"efecto\s+sustituci[oó]n|efecto\s+ingreso|excedente\s+del\s+consumidor|p[eé]rdida\s+irrecuperable|"
    r"producto\s+marginal|producto\s+medio|costo\s+marginal|discriminaci[oó]n\s+de\s+precios|monopolio|"
    r"budget\s+constraint|indifference\s+curve|edgeworth\s+box|contract\s+curve|kinked|"
    r"corner\s+solution|single[- ]crossing|isoquant|isocost|consumer\s+surplus|deadweight\s+loss|"
    r"price\s+discrimination|monopoly|marginal\s+cost|marginal\s+revenue|marginal\s+product|"
    r"bliss\s+point|perfect\s+complements|non[- ]?convex|"
    # Game theory & IO
    r"funci[oó]n\s+de\s+reacci[oó]n|mejor\s+respuesta|best[- ]response|reaction\s+function|"
    r"cournot|bertrand|stackelberg|hotelling|sweezy|folk\s+theorem|feasible\s+payoffs?|"
    r"nash\s+bargaining|bargaining|pareto\s+frontier|frontera\s+de\s+pareto|"
    r"cheap\s+talk|signaling|se[ñn]alizaci[oó]n|maxmin|lower\s+envelope|envolvente|"
    r"evolutionary\s+stab|replicator|extensive\s+game|juego\s+extensivo|"
    r"information\s+set|conjunto\s+de\s+informaci[oó]n|subgame|subjuego|"
    # Stochastic processes
    r"estado\s+absorbente|barrera\s+absorbente|caminata\s+aleatoria|ruina\s+del\s+jugador|"
    r"absorbing\s+barrier|absorbing\s+state|random\s+walk|gambler|markov|poisson|"
    r"cram[eé]r|lundberg|martingal|brownian|birth\s+process|nacimiento\s+puro"
    r")\b",
    re.IGNORECASE,
)

GEOMETRIC_CAPTION_HINTS_RE = re.compile(
    r"\b("
    r"best\s+response|function|curve|diagram|phase|plane|graph|frontier|set\s+of|"
    r"payoffs?\s+(?:set|in|as\s+a\s+function)|feasible|bargaining|envelope|extensive|"
    r"tree|automaton|interval|axis|axes|equilibrium|contour|isoquant|isocost|budget|"
    r"edgeworth|cobweb|trajectory|trajectories|walk|ruin|ruina|caminata|trayectoria|"
    r"curva|gr[aá]fic|plano|fase|isoclina|demanda|oferta|monopolio|costo|producto"
    r")\b",
    re.IGNORECASE,
)

PAYOFF_PAIR_RE = re.compile(r"\b-?\d+\s*,\s*-?\d+\b")
NUMBERED_ITEM_RE = re.compile(r"(?:^|\n)\s*(?:\d{1,2}\.\s+|\([a-d]\)\s+|[a-d]\)\s+)")

TOC_GRAPH_PRIORITY_RE = re.compile(
    r"\b("
    r"ramsey|solow|diamond|phase|fase|diagram|gr[aá]fic|is[- ]lm|as[- ]ad|phillips|"
    r"din[aá]mic|dynamic|crecimiento|growth|consumo|inversi[oó]n|inflaci[oó]n|"
    r"ejercicios|problemas|problems|exercises|q\s+de\s+tobin|tobin|overshooting|"
    r"oligopol|monopol|edgeworth|slutsky|bargaining|folk|repeated|extensive|markov|poisson"
    r")\b",
    re.IGNORECASE,
)


@dataclass
class PageCandidate:
    page_num: int  # 1-indexed
    section: str
    score: float
    category: str
    body_drawings: int
    images: int
    figure_captions: list[str]
    graph_verbs: list[str]
    domain_terms: list[str]
    is_exercise_page: bool
    snippet: str


def _discover_pdfs(inputs: Iterable[str]) -> list[Path]:
    pdfs: list[Path] = []
    seen: set[Path] = set()
    for raw in inputs:
        p = Path(raw).resolve()
        if not p.exists():
            print(f"[WARN] Path not found: {raw}")
            continue
        if p.is_file() and p.suffix.lower() == ".pdf":
            if p not in seen:
                pdfs.append(p)
                seen.add(p)
        elif p.is_dir():
            for child in sorted(p.rglob("*.pdf")):
                rp = child.resolve()
                if rp not in seen:
                    pdfs.append(rp)
                    seen.add(rp)
    return pdfs


def _build_section_map(doc: pymupdf.Document) -> list[str]:
    """Return 0-indexed list mapping page index -> nearest TOC section title."""
    n = len(doc)
    sections = [""] * n
    toc = doc.get_toc(simple=True) or []
    if not toc:
        return sections
    valid = [(max(1, min(n, int(entry[2]))) - 1, str(entry[1]).strip()) for entry in toc if len(entry) >= 3]
    valid.sort(key=lambda x: x[0])
    for idx, (start_page, title) in enumerate(valid):
        end_page = valid[idx + 1][0] if idx + 1 < len(valid) else n
        for p in range(start_page, max(start_page + 1, end_page)):
            if p < n:
                sections[p] = title
    return sections


def _infer_heading_from_text(text: str) -> str:
    """Fallback heading extractor when embedded PDF TOC is empty."""
    head = "\n".join(text.splitlines()[:8])
    m = CHAPTER_HEADING_RE.search(head)
    if m:
        return re.sub(r"\s+", " ", m.group(1)).strip()[:55]
    # Check textbook running header like "3.1 Cournot's model of oligopoly" or "BUDGET CONSTRAINT (Ch. 2)"
    for line in text.splitlines()[:3]:
        clean = re.sub(r"\s+", " ", line).strip()
        if 8 <= len(clean) <= 65 and (
            re.match(r"^\d+\.\d+\s+[A-ZÁÉÍÓÚ]", clean)
            or re.search(r"\(Ch\.\s*\d+\)", clean, re.IGNORECASE)
        ):
            return clean[:55]
    return ""


def _analyze_body_drawings(page: pymupdf.Page, text: str) -> tuple[int, bool]:
    """Count meaningful vector diagram drawings while excluding fraction bars & table grids.

    Returns (meaningful_drawings, is_likely_table).
    """
    rect = page.rect
    y_top = rect.y0 + rect.height * 0.08
    y_bot = rect.y1 - rect.height * 0.08
    meaningful = 0
    axis_aligned_thin = 0
    non_rect_or_curved = 0

    for d in page.get_drawings():
        r = d.get("rect")
        if r is None:
            continue
        if r.y1 < y_top or r.y0 > y_bot:
            continue
        # Skip thin full-width header/footer separator rules
        if r.height < 2.2 and r.width > rect.width * 0.65:
            continue
        # Skip tiny LaTeX math symbols / fraction bars / square roots / underlines
        if max(r.width, r.height) < 18.0:
            continue
        if r.height < 2.2 and r.width < 55.0:
            continue

        meaningful += 1
        is_thin_axis = r.height <= 2.2 or r.width <= 2.2
        items = d.get("items") or []
        has_curve_or_diag = False
        for it in items:
            op = it[0]
            if op in ("c", "qu"):
                has_curve_or_diag = True
                break
            if op == "l" and len(it) >= 3:
                p1, p2 = it[1], it[2]
                if abs(p1.x - p2.x) > 2.0 and abs(p1.y - p2.y) > 2.0:
                    has_curve_or_diag = True
                    break

        if has_curve_or_diag:
            non_rect_or_curved += 1
        elif is_thin_axis:
            axis_aligned_thin += 1

    # Detect LaTeX / financial tables (thin horizontal/vertical grid lines, zero curves/diagonals)
    is_table_grid = (
        meaningful >= 6
        and non_rect_or_curved == 0
        and (axis_aligned_thin / max(1, meaningful)) >= 0.70
        and bool(TABLE_HEADER_RE.search(text) or text.count("%") >= 5 or len(PAYOFF_PAIR_RE.findall(text)) >= 4)
    )
    if is_table_grid:
        return 0, True
    return meaningful, False


def _inspect_page_images(page: pymupdf.Page) -> tuple[int, float]:
    """Count embedded non-background raster figures and report max page-area coverage.

    Excludes:
    - tiny icons/logos (< 60x50 pt)
    - full-page scanned raster layers (>= 72% of page area, typical of OCR'd scanned books)
    """
    rect = page.rect
    page_area = max(1.0, rect.width * rect.height)
    meaningful_count = 0
    max_coverage = 0.0

    for info in page.get_image_info(xrefs=False):
        bbox = info.get("bbox")
        if not bbox:
            continue
        w = max(0.0, bbox[2] - bbox[0])
        h = max(0.0, bbox[3] - bbox[1])
        coverage = (w * h) / page_area
        if coverage > max_coverage:
            max_coverage = coverage
        # Ignore full-page background scans and tiny icons
        if coverage >= 0.72:
            continue
        if w >= 60 and h >= 50:
            meaningful_count += 1

    return meaningful_count, max_coverage


def _extract_caption_lines(text: str) -> tuple[list[str], list[str], bool]:
    """Extract true start-of-line figure captions, their full lines, and whether any is geometric."""
    captions: list[str] = []
    caption_lines: list[str] = []
    seen: set[str] = set()
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = FIGURE_CAPTION_LINE_RE.match(line)
        if m:
            cap_id = re.sub(r"\s+", " ", m.group(0)).strip()
            # Keep short identifier like "Figure 59.1"
            short = re.match(
                r"(?:Figura|Figure|Fig\.|Gr[aá]fic[ao]|Diagrama|Diagram|Chart)\s+\d+(?:[.\-]\d+)?",
                cap_id,
                re.IGNORECASE,
            )
            label = short.group(0) if short else cap_id
            if label.lower() not in seen:
                seen.add(label.lower())
                captions.append(label)
            # Combine caption line with next line for context
            ctx = line.strip() + (" " + lines[i + 1].strip() if i + 1 < len(lines) else "")
            caption_lines.append(ctx)

    has_geom_caption = any(GEOMETRIC_CAPTION_HINTS_RE.search(cl) for cl in caption_lines)
    return captions, caption_lines, has_geom_caption


def _is_payoff_matrix_only(text: str, caption_lines: list[str], has_geom_caption: bool) -> bool:
    """Detect game-theory pages whose only 'Figure X.Y' is a 2x2/3x3 payoff table, not a graph."""
    geom_strict_re = re.compile(
        r"\b(?:best\s+response|function|curve|diagram|frontier|envelope|bargaining|tree|automaton|feasible|set\s+of|cross\s+sections|axis|axes|equilibrium\s+outcome)\b",
        re.I,
    )
    has_strict_geom = any(geom_strict_re.search(cl) for cl in caption_lines)
    if caption_lines and not has_strict_geom and any(
        re.search(r"\b(?:strategic\s+form|strategic\s+game|payoff\s+table|payoffs?\s+in\s+the|expected\s+payoffs?)\b", cl, re.I)
        for cl in caption_lines
    ):
        return True
    if has_geom_caption:
        return False
    pairs = len(PAYOFF_PAIR_RE.findall(text))
    if pairs >= 4 and caption_lines:
        return True
    if caption_lines and any(
        re.search(r"\b(?:strategic\s+game|payoff\s+table|prisoner|matching\s+pennies|bos|hawk[- ]dove)\b", cl, re.I)
        for cl in caption_lines
    ):
        return True
    return False


def _make_snippet(text: str, max_len: int = 220) -> str:
    cleaned = re.sub(r"\s+", " ", text).strip()
    if len(cleaned) <= max_len:
        return cleaned
    return cleaned[: max_len - 3] + "..."


def _parse_page_ranges(spec: str, max_page: int) -> set[int] | None:
    if not spec.strip():
        return None
    pages: set[int] = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            lo = max(1, int(a.strip()))
            hi = min(max_page, int(b.strip()))
            pages.update(range(lo, hi + 1))
        else:
            p = int(part)
            if 1 <= p <= max_page:
                pages.add(p)
    return pages


def _classify_and_score(
    pdf_kind: str,
    excess_drawings: int,
    images: int,
    true_captions: list[str],
    has_geom_caption: bool,
    payoff_matrix_only: bool,
    verbs: list[str],
    terms: list[str],
    is_exercise_page: bool,
) -> tuple[float, str]:
    score = 0.0
    draw_threshold = 4 if pdf_kind == "SLIDES" else 8

    # Visual signal (clean: full-page OCR images & table grids already excluded!)
    has_visual = False
    if excess_drawings >= draw_threshold:
        score += min(5.0, 2.2 + math.log2(max(1.0, excess_drawings / 4.0)))
        has_visual = True
    if images >= 1:
        score += min(4.5, 2.5 + images * 0.8)
        has_visual = True

    # True start-of-line figure caption signal (NOT inline cross-refs)
    if true_captions:
        if payoff_matrix_only:
            score += 0.6  # heavy down-weight for pure 2x2 payoff tables
        else:
            cap_base = 4.2 if has_geom_caption else 2.6
            score += min(6.2, cap_base + 0.9 * (len(true_captions) - 1))

    # Exercise-action verb signal
    if verbs:
        score += min(5.5, 3.0 + 1.0 * (len(verbs) - 1))

    # Domain graphical terminology signal
    if terms:
        score += min(5.2, 1.8 + 0.85 * (len(terms) - 1))

    # Synergy bonuses (only on genuine visual OR genuine geometric figure caption)
    if is_exercise_page and (verbs or terms):
        score += 2.2
    if (has_visual or (true_captions and has_geom_caption)) and terms:
        score += 2.2
    if pdf_kind == "OCR_SCAN" and not true_captions and not verbs:
        # Pure prose OCR pages without a true caption or draw-verb should not dominate
        score *= 0.65

    # Category assignment
    if true_captions and has_geom_caption and not payoff_matrix_only:
        category = "figure_geometric"
    elif is_exercise_page and verbs:
        category = "exercise_graph"
    elif verbs:
        category = "prompt_graph"
    elif has_visual and terms:
        category = "diagram_domain"
    elif true_captions and not payoff_matrix_only:
        category = "diagram_caption"
    elif has_visual:
        category = "diagram_visual"
    else:
        category = "other"

    return round(score, 2), category


def _select_diversified_top_k(
    candidates: list[PageCandidate],
    n_pages: int,
    top_k: int,
    diversify: bool,
) -> list[PageCandidate]:
    """Select top_k candidates with round-robin diversity across page windows/chapters."""
    if not candidates:
        return []
    candidates_sorted = sorted(candidates, key=lambda c: (-c.score, c.page_num))
    if not diversify or len(candidates_sorted) <= top_k or n_pages < 40:
        return candidates_sorted[:top_k]

    # Bucket into ~8-12 evenly spaced book segments (or fewer if top_k is small)
    n_buckets = max(4, min(top_k, max(6, n_pages // 45)))
    bucket_size = max(1.0, n_pages / n_buckets)
    buckets: dict[int, list[PageCandidate]] = defaultdict(list)
    for cand in candidates_sorted:
        b_idx = min(n_buckets - 1, int((cand.page_num - 1) / bucket_size))
        buckets[b_idx].append(cand)

    # Round-robin pick best remaining from each bucket (ordered by bucket's best score)
    selected: list[PageCandidate] = []
    selected_pages: set[int] = set()
    active_buckets = sorted(buckets.keys(), key=lambda b: -buckets[b][0].score)

    while len(selected) < top_k:
        progressed = False
        for b in list(active_buckets):
            if not buckets[b]:
                continue
            pick = buckets[b].pop(0)
            if pick.page_num not in selected_pages:
                selected.append(pick)
                selected_pages.add(pick.page_num)
                progressed = True
                if len(selected) >= top_k:
                    break
        if not progressed:
            break

    selected.sort(key=lambda c: (-c.score, c.page_num))
    return selected


def _sample_scanned_by_toc(
    toc_raw: list,
    n_pages: int,
    top_k: int,
) -> list[PageCandidate]:
    """Select diversified chapter/section pages from TOC for pure-image scanned PDFs."""
    if not toc_raw:
        return []
    entries = []
    for e in toc_raw:
        if len(e) < 3:
            continue
        lvl, title, p = int(e[0]), str(e[1]).strip(), int(e[2])
        if 1 <= p <= n_pages:
            pri = 2 if TOC_GRAPH_PRIORITY_RE.search(title) else (1 if lvl <= 2 else 0)
            entries.append((pri, lvl, p, title))

    # Deduplicate by page, preferring higher priority
    by_page: dict[int, tuple[int, int, str]] = {}
    for pri, lvl, p, title in entries:
        if p not in by_page or pri > by_page[p][0]:
            by_page[p] = (pri, lvl, title)

    cands = [
        PageCandidate(
            page_num=p,
            section=title,
            score=round(5.0 + pri * 2.0 + (0.5 if lvl == 1 else 0.0), 2),
            category="scanned_toc_sample",
            body_drawings=0,
            images=0,
            figure_captions=[],
            graph_verbs=[],
            domain_terms=[],
            is_exercise_page=bool(EXERCISE_HEADER_RE.search(title)),
            snippet=f"[Scanned TOC sample] {title}",
        )
        for p, (pri, lvl, title) in by_page.items()
    ]
    return _select_diversified_top_k(cands, n_pages, top_k, diversify=True)


def _render_contact_sheets(
    doc: pymupdf.Document,
    candidates: list[PageCandidate],
    out_dir: Path,
    slug: str,
    cols: int = 2,
    rows: int = 2,
    dpi: int = 110,
) -> list[str]:
    """Render candidate pages into 2x2 contact-sheet PNGs purely with PyMuPDF."""
    per_sheet = cols * rows
    sheet_paths: list[str] = []
    if not candidates:
        return sheet_paths

    cell_w, cell_h = 620, 820
    margin = 16
    header_h = 26
    sheet_w = cols * cell_w + (cols + 1) * margin
    sheet_h = rows * (cell_h + header_h) + (rows + 1) * margin

    for s_idx in range(0, len(candidates), per_sheet):
        chunk = candidates[s_idx : s_idx + per_sheet]
        sheet_doc = pymupdf.open()
        sheet_page = sheet_doc.new_page(width=sheet_w, height=sheet_h)
        sheet_page.draw_rect(sheet_page.rect, color=None, fill=(0.95, 0.96, 0.97))

        for i, cand in enumerate(chunk):
            r = i // cols
            c = i % cols
            x0 = margin + c * (cell_w + margin)
            y0 = margin + r * (cell_h + header_h + margin)

            label = f"p.{cand.page_num} | {cand.category} | score={cand.score}"
            if cand.section:
                label += f" | {cand.section[:34]}"
            sheet_page.insert_text(
                (x0 + 4, y0 + 18),
                label,
                fontsize=11,
                color=(0.1, 0.15, 0.25),
            )

            src_page = doc[cand.page_num - 1]
            pix = src_page.get_pixmap(dpi=dpi, alpha=False)
            target_rect = pymupdf.Rect(x0, y0 + header_h, x0 + cell_w, y0 + header_h + cell_h)
            sheet_page.draw_rect(target_rect, color=(0.75, 0.78, 0.82), fill=(1, 1, 1), width=1)
            sheet_page.insert_image(target_rect, stream=pix.tobytes("png"), keep_proportion=True)

        sheet_file = out_dir / f"{slug}_sheet_{s_idx // per_sheet + 1:02d}.png"
        sheet_pix = sheet_page.get_pixmap(dpi=100, alpha=False)
        sheet_pix.save(str(sheet_file))
        sheet_doc.close()
        sheet_paths.append(str(sheet_file))

    return sheet_paths


def analyze_pdf(
    pdf_path: Path,
    top_k: int,
    min_score: float,
    chapter_filter: re.Pattern[str] | None,
    page_filter: str,
    render_sheets: bool,
    sheets_dir: Path,
    diversify: bool = True,
    toc_sample: bool = True,
) -> dict:
    t0 = time.perf_counter()
    doc = pymupdf.open(str(pdf_path))
    n_pages = len(doc)
    sections = _build_section_map(doc)
    toc_raw = doc.get_toc(simple=True) or []
    allowed_pages = _parse_page_ranges(page_filter, n_pages)

    # Probe 12 evenly spaced pages to classify PDF type accurately
    sample_indices = sorted(
        {int(i * (n_pages - 1) / max(1, min(11, n_pages - 1))) for i in range(min(12, n_pages))}
    )
    sample_texts: list[int] = []
    sample_draws: list[int] = []
    sample_coverages: list[float] = []
    for idx in sample_indices:
        p = doc[idx]
        txt = p.get_text("text") or ""
        sample_texts.append(len(txt.strip()))
        d_cnt, _ = _analyze_body_drawings(p, txt)
        sample_draws.append(d_cnt)
        _, cov = _inspect_page_images(p)
        sample_coverages.append(cov)

    avg_text_chars = sum(sample_texts) / max(1, len(sample_texts))
    med_img_coverage = statistics.median(sample_coverages) if sample_coverages else 0.0
    baseline_drawings = int(statistics.median(sample_draws)) if sample_draws else 0
    chrome_baseline = baseline_drawings if baseline_drawings >= 12 else 0

    is_scanned = avg_text_chars < 30.0
    is_ocr_scan = (not is_scanned) and (med_img_coverage >= 0.72)

    if is_scanned:
        pdf_kind = "SCANNED"
    elif is_ocr_scan:
        pdf_kind = "OCR_SCAN"
    elif chrome_baseline >= 12:
        pdf_kind = "SLIDES"
    else:
        pdf_kind = "TEXT"

    all_scored: list[PageCandidate] = []
    exercise_mode_decay = 0
    last_inferred_section = ""

    if is_scanned:
        if allowed_pages:
            for p_num in sorted(allowed_pages)[:top_k]:
                all_scored.append(
                    PageCandidate(
                        page_num=p_num,
                        section=sections[p_num - 1],
                        score=5.0,
                        category="scanned_slice",
                        body_drawings=0,
                        images=0,
                        figure_captions=[],
                        graph_verbs=[],
                        domain_terms=[],
                        is_exercise_page=False,
                        snippet="[Scanned page — visual triage via contact sheet]",
                    )
                )
        elif toc_sample and toc_raw:
            all_scored = _sample_scanned_by_toc(toc_raw, n_pages, top_k=top_k)
    else:
        for idx in range(n_pages):
            page_num = idx + 1
            if allowed_pages is not None and page_num not in allowed_pages:
                continue

            page = doc[idx]
            text = page.get_text("text") or ""

            section = sections[idx]
            if not section:
                inferred = _infer_heading_from_text(text)
                if inferred:
                    last_inferred_section = inferred
                section = last_inferred_section

            if chapter_filter and section and not chapter_filter.search(section):
                continue

            if EXERCISE_HEADER_RE.search(text):
                exercise_mode_decay = 4
            elif exercise_mode_decay > 0:
                exercise_mode_decay -= 1

            numbered_hits = len(NUMBERED_ITEM_RE.findall(text))
            is_exercise_page = exercise_mode_decay > 0 or numbered_hits >= 4

            true_captions, caption_lines, has_geom_caption = _extract_caption_lines(text)
            payoff_matrix_only = _is_payoff_matrix_only(text, caption_lines, has_geom_caption)
            verbs = sorted({re.sub(r"\s+", " ", m.group(0)).strip().lower() for m in GRAPH_ACTION_VERBS_RE.finditer(text)})
            terms = sorted({re.sub(r"\s+", " ", m.group(0)).strip().lower() for m in DOMAIN_GRAPH_TERMS_RE.finditer(text)})

            body_drawings, _is_table = _analyze_body_drawings(page, text)
            excess_drawings = max(0, body_drawings - chrome_baseline)
            images, _cov = _inspect_page_images(page)

            score, category = _classify_and_score(
                pdf_kind=pdf_kind,
                excess_drawings=excess_drawings,
                images=images,
                true_captions=true_captions,
                has_geom_caption=has_geom_caption,
                payoff_matrix_only=payoff_matrix_only,
                verbs=verbs,
                terms=terms,
                is_exercise_page=is_exercise_page,
            )

            if score >= min_score:
                all_scored.append(
                    PageCandidate(
                        page_num=page_num,
                        section=section,
                        score=score,
                        category=category,
                        body_drawings=body_drawings,
                        images=images,
                        figure_captions=true_captions[:6],
                        graph_verbs=verbs[:6],
                        domain_terms=terms[:8],
                        is_exercise_page=is_exercise_page,
                        snippet=_make_snippet(text),
                    )
                )

    top_candidates = _select_diversified_top_k(
        all_scored,
        n_pages=n_pages,
        top_k=top_k,
        diversify=(diversify and not is_scanned),
    )

    slug = re.sub(r"[^a-zA-Z0-9]+", "_", pdf_path.stem).strip("_").lower()[:50]
    sheet_paths: list[str] = []
    if render_sheets and top_candidates:
        sheets_dir.mkdir(parents=True, exist_ok=True)
        sheet_paths = _render_contact_sheets(doc, top_candidates, sheets_dir, slug)

    doc.close()
    elapsed = round(time.perf_counter() - t0, 2)

    return {
        "file": str(pdf_path),
        "name": pdf_path.name,
        "slug": slug,
        "pages": n_pages,
        "pdf_kind": pdf_kind,
        "is_scanned": is_scanned,
        "is_ocr_scan": is_ocr_scan,
        "median_image_coverage": round(med_img_coverage, 3),
        "chrome_baseline_drawings": chrome_baseline,
        "elapsed_sec": elapsed,
        "toc_entries": len(toc_raw),
        "toc_preview": [
            {"level": e[0], "title": str(e[1]).strip(), "page": int(e[2])}
            for e in toc_raw
            if len(e) >= 3 and int(e[0]) <= 2
        ][:40],
        "candidates_above_threshold": len(all_scored),
        "top_candidates": [asdict(c) for c in top_candidates],
        "contact_sheets": sheet_paths,
    }


def _clean_md_cell(s: str) -> str:
    return re.sub(r"\s+", " ", s).replace("|", "/").strip()


def write_markdown_summary(results: list[dict], out_path: Path) -> None:
    lines: list[str] = [
        "# Graphical Candidate Harvest Summary (0-Token Local Scan v2)",
        "",
        f"Total PDFs scanned: **{len(results)}**",
        "",
        "| PDF | Pages | Type | Time (s) | TOC | Candidates | Top Score | Contact Sheets |",
        "| :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for r in results:
        top_score = r["top_candidates"][0]["score"] if r["top_candidates"] else 0.0
        kind = r.get("pdf_kind", "TEXT")
        lines.append(
            f"| `{_clean_md_cell(r['name'])}` | {r['pages']} | `{kind}` | {r['elapsed_sec']} | {r['toc_entries']} "
            f"| {r['candidates_above_threshold']} | {top_score} | {len(r['contact_sheets'])} |"
        )

    for r in results:
        lines.extend(["", f"## `{_clean_md_cell(r['name'])}` ({r['pages']} pp., `{r.get('pdf_kind', 'TEXT')}`)", ""])
        if r.get("is_scanned") and not r["top_candidates"]:
            lines.append("_Scanned PDF (no text layer and no TOC). Re-run with `--pages \"1-12\"` for visual triage._")
            continue
        if not r["top_candidates"]:
            lines.append("_No pages exceeded the minimum score threshold._")
            continue
        lines.append("| Page | Score | Category | Draw | Img | Captions / Verbs / Terms | Section |")
        lines.append("| ---: | ---: | :--- | ---: | ---: | :--- | :--- |")
        for c in r["top_candidates"]:
            signals = []
            if c["figure_captions"]:
                signals.append("Cap: " + ", ".join(c["figure_captions"][:3]))
            if c["graph_verbs"]:
                signals.append("Verb: " + ", ".join(c["graph_verbs"][:3]))
            if c["domain_terms"]:
                signals.append("Term: " + ", ".join(c["domain_terms"][:4]))
            sig_str = _clean_md_cell(" ; ".join(signals))
            sec_str = _clean_md_cell((c["section"] or "-")[:45])
            lines.append(
                f"| {c['page_num']} | {c['score']} | `{c['category']}` | {c['body_drawings']} "
                f"| {c['images']} | {sig_str} | {sec_str} |"
            )

    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Zero-token local graphical candidate harvester (v2) for PDFs.")
    parser.add_argument("--inputs", nargs="+", required=True, help="PDF files or directories to scan.")
    parser.add_argument("--out", default="scratch/graph_harvest_v3", help="Output directory for manifest, summary, sheets.")
    parser.add_argument("--top-k", type=int, default=16, help="Max candidate pages to retain per PDF.")
    parser.add_argument("--min-score", type=float, default=4.0, help="Minimum composite score to keep a page.")
    parser.add_argument("--chapter-filter", default="", help="Optional regex to filter TOC/inferred section titles.")
    parser.add_argument("--pages", default="", help="Optional 1-indexed page ranges, e.g. '1-12,55-75'.")
    parser.add_argument("--render-sheets", action="store_true", help="Render 2x2 contact sheet PNGs for top candidates.")
    parser.add_argument("--no-diversity", action="store_true", help="Disable chapter/window round-robin diversity.")
    parser.add_argument("--no-toc-sample", action="store_true", help="Disable automatic TOC sampling on pure scanned PDFs.")
    args = parser.parse_args()

    pdfs = _discover_pdfs(args.inputs)
    if not pdfs:
        print("[ERROR] No PDF files found.")
        return

    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    sheets_dir = out_dir / "sheets"
    chap_re = re.compile(args.chapter_filter, re.IGNORECASE) if args.chapter_filter else None

    results: list[dict] = []
    total_t0 = time.perf_counter()
    for pdf in pdfs:
        print(f"[SCAN] {pdf.name} ...")
        res = analyze_pdf(
            pdf_path=pdf,
            top_k=args.top_k,
            min_score=args.min_score,
            chapter_filter=chap_re,
            page_filter=args.pages,
            render_sheets=args.render_sheets,
            sheets_dir=sheets_dir,
            diversify=not args.no_diversity,
            toc_sample=not args.no_toc_sample,
        )
        results.append(res)
        print(
            f"       {res['pages']} pp [{res['pdf_kind']}] in {res['elapsed_sec']}s -> "
            f"{res['candidates_above_threshold']} hits (top {len(res['top_candidates'])} kept, "
            f"{len(res['contact_sheets'])} sheets)"
        )

    manifest_path = out_dir / "manifest.json"
    summary_path = out_dir / "summary.md"
    manifest_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    write_markdown_summary(results, summary_path)

    total_sec = round(time.perf_counter() - total_t0, 2)
    print(f"\n[DONE] Scanned {len(results)} PDF(s) in {total_sec}s.")
    print(f"       Manifest: {manifest_path}")
    print(f"       Summary : {summary_path}")


if __name__ == "__main__":
    main()
