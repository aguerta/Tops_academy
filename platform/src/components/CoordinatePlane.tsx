import React, { useId } from 'react';
import { CurveSpec, GraphSpec } from '../types';
import { evaluateCartesianExpression } from './canvas/TopologyValidator';

interface CoordinatePlaneProps {
  graph: GraphSpec;
  className?: string;
  compact?: boolean;
}

function evalStaticNum(raw: number | string | undefined): number | null {
  if (raw === undefined || raw === null) return null;
  if (typeof raw === 'number') return Number.isFinite(raw) ? raw : null;
  return evaluateCartesianExpression(String(raw), {});
}

function computeNiceTicks(minVal: number, maxVal: number, preferredStep?: number, maxTicks = 10): number[] {
  const span = Math.max(1e-6, maxVal - minVal);
  let tickStep: number;
  if (preferredStep && preferredStep > 0) {
    tickStep = preferredStep;
  } else {
    const raw = span / 6;
    const pow10 = Math.pow(10, Math.floor(Math.log10(raw)));
    const norm = raw / pow10;
    const nice = norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 2.5 ? 2.5 : norm <= 5 ? 5 : 10;
    tickStep = nice * pow10;
  }
  while (span / tickStep > maxTicks) {
    tickStep *= 2;
  }
  const ticks: number[] = [];
  const start = Math.ceil(minVal / tickStep - 1e-9) * tickStep;
  for (let t = start; t <= maxVal + 1e-9; t += tickStep) {
    const rounded = Math.abs(t) < 1e-9 ? 0 : Number(t.toFixed(4));
    ticks.push(rounded);
  }
  return ticks;
}

function formatTick(v: number): string {
  if (Math.abs(v) < 1e-9) return '0';
  if (Math.abs(v) >= 1000) return String(Math.round(v));
  return Number(v.toFixed(2)).toString();
}

function strokeDashFor(style?: 'solid' | 'dashed' | 'dotted'): string | undefined {
  if (style === 'dashed') return '6 4';
  if (style === 'dotted') return '2 4';
  return undefined;
}

/**
 * Renders crisp textbook-style SVG subscripts for tokens like `k_RD`, `u_k`, `x_1`, `c_0`.
 */
function renderSvgLabel(raw: string): React.ReactNode {
  const withGreek = raw
    .replace(/(?<![A-Za-z])theta(?=[0-9_]|\b)/g, 'θ')
    .replace(/(?<![A-Za-z])lambda(?=[0-9_]|\b)/g, 'λ')
    .replace(/(?<![A-Za-z])lam(?=[0-9_]|\b)/g, 'λ')
    .replace(/(?<![A-Za-z])alpha(?=[0-9_]|\b)/g, 'α')
    .replace(/(?<![A-Za-z])beta(?=[0-9_]|\b)/g, 'β')
    .replace(/(?<![A-Za-z])gamma(?=[0-9_]|\b)/g, 'γ')
    .replace(/(?<![A-Za-z])delta(?=[0-9_]|\b)/g, 'δ')
    .replace(/(?<![A-Za-z])Delta(?=[0-9_]|\b)/g, 'Δ')
    .replace(/(?<![A-Za-z])sigma(?=[0-9_]|\b)/g, 'σ')
    .replace(/(?<![A-Za-z])mu(?=[0-9_]|\b)/g, 'μ')
    .replace(/(?<![A-Za-z])pi(?=[0-9_]|\b)/g, 'π')
    .replace(/(?<![A-Za-z])phi(?=[0-9_]|\b)/g, 'φ')
    .replace(/(?<![A-Za-z])epsilon(?=[0-9_]|\b)/g, 'ε')
    .replace(/(?<![A-Za-z])eps(?=[0-9_]|\b)/g, 'ε');
  const parts = withGreek.split(/([A-Za-z0-9α-ωΑ-Ω]+_[A-Za-z0-9]+)/g);
  if (parts.length === 1) return withGreek;
  return parts.map((part, i) => {
    const idx = part.indexOf('_');
    if (idx > 0 && idx < part.length - 1) {
      const base = part.slice(0, idx);
      const sub = part.slice(idx + 1);
      return (
        <React.Fragment key={i}>
          {base}
          <tspan dy="2.5" fontSize="74%">
            {sub}
          </tspan>
          <tspan dy="-2.5" fontSize="100%">
            {'\u200B'}
          </tspan>
        </React.Fragment>
      );
    }
    return <React.Fragment key={i}>{part}</React.Fragment>;
  });
}

const SVG_HALO_STYLE: React.CSSProperties = {
  paintOrder: 'stroke',
  stroke: '#ffffff',
  strokeWidth: 3.5,
  strokeLinejoin: 'round',
};

/**
 * Splits an explicit curve into continuous SVG polyline segments, breaking cleanly on:
 * - explicit `discontinuities` x-values
 * - out-of-bounds / undefined points
 * - sharp finite jump discontinuities (e.g. Sweezy MR jump, Bertrand profit cross-sections, càdlàg steps)
 */
function buildExplicitCurveSegments(
  expr: string,
  domain: [number, number],
  xMin: number,
  xMax: number,
  yMin: number,
  yMax: number,
  toSvgX: (x: number) => number,
  toSvgY: (y: number) => number,
  discontinuities?: number[],
  secondaryOrigin?: boolean
): Array<Array<[number, number]>> {
  const dMin = Math.max(xMin, domain[0]);
  const dMax = Math.min(xMax, domain[1]);
  if (dMax <= dMin) return [];

  const ySpan = Math.max(1e-6, yMax - yMin);
  const samples = 220;
  const dx = (dMax - dMin) / samples;
  const discs = (discontinuities || []).filter((d) => Number.isFinite(d));

  const rawPts: Array<{ x: number; y: number } | null> = [];
  for (let i = 0; i <= samples; i++) {
    const x = dMin + i * dx;
    const y = evaluateCartesianExpression(expr, { x });
    if (y === null || y < yMin - ySpan * 1.5 || y > yMax + ySpan * 1.5) {
      rawPts.push(null);
    } else {
      rawPts.push({ x, y });
    }
  }

  const segments: Array<Array<[number, number]>> = [];
  let active: Array<[number, number]> = [];
  let prevSlope: number | null = null;

  for (let i = 0; i < rawPts.length; i++) {
    const cur = rawPts[i];
    if (!cur) {
      if (active.length >= 2) segments.push(active);
      active = [];
      prevSlope = null;
      continue;
    }

    const prev = i > 0 ? rawPts[i - 1] : null;
    if (prev && active.length > 0) {
      const crossedExplicitDisc = discs.some((d) => prev.x <= d && d <= cur.x);
      const dy = Math.abs(cur.y - prev.y);
      const curSlope = dy / Math.max(1e-9, Math.abs(cur.x - prev.x));
      // Break on asymptote OR sudden finite-step jump (slope spikes >= 15x local slope AND jump >= 6% of ySpan)
      const isSuddenJump =
        dy > ySpan * 0.9 ||
        (prevSlope !== null && dy > ySpan * 0.06 && curSlope > Math.max(prevSlope * 15, (ySpan / Math.max(1e-6, xMax - xMin)) * 25));

      if (crossedExplicitDisc || isSuddenJump) {
        if (active.length >= 2) segments.push(active);
        active = [];
        prevSlope = null;
      } else {
        prevSlope = curSlope;
      }
    }

    const plotX = secondaryOrigin ? xMin + xMax - cur.x : cur.x;
    const plotY = secondaryOrigin ? yMin + yMax - cur.y : cur.y;
    active.push([toSvgX(plotX), toSvgY(plotY)]);
  }
  if (active.length >= 2) segments.push(active);
  return segments;
}

function buildParametricCurveSegments(
  xExpr: string,
  yExpr: string,
  tRange: [number, number],
  xMin: number,
  xMax: number,
  yMin: number,
  yMax: number,
  toSvgX: (x: number) => number,
  toSvgY: (y: number) => number,
  secondaryOrigin?: boolean
): Array<Array<[number, number]>> {
  const [t0, t1] = tRange;
  const xSpan = Math.max(1e-6, xMax - xMin);
  const ySpan = Math.max(1e-6, yMax - yMin);
  const samples = 240;
  const segments: Array<Array<[number, number]>> = [];
  let active: Array<[number, number]> = [];

  for (let i = 0; i <= samples; i++) {
    const t = t0 + (i / samples) * (t1 - t0);
    const x = evaluateCartesianExpression(xExpr, { t });
    const y = evaluateCartesianExpression(yExpr, { t });
    if (
      x === null ||
      y === null ||
      x < xMin - xSpan * 1.2 ||
      x > xMax + xSpan * 1.2 ||
      y < yMin - ySpan * 1.2 ||
      y > yMax + ySpan * 1.2
    ) {
      if (active.length >= 2) segments.push(active);
      active = [];
      continue;
    }
    const plotX = secondaryOrigin ? xMin + xMax - x : x;
    const plotY = secondaryOrigin ? yMin + yMax - y : y;
    active.push([toSvgX(plotX), toSvgY(plotY)]);
  }
  if (active.length >= 2) segments.push(active);
  return segments;
}

function renderMidArrow(pts: Array<[number, number]>, color: string, key: string) {
  if (pts.length < 2) return null;
  const midIdx = Math.max(1, Math.floor(pts.length / 2));
  const [x1, y1] = pts[midIdx - 1];
  const [x2, y2] = pts[midIdx];
  const dx = x2 - x1;
  const dy = y2 - y1;
  if (Math.hypot(dx, dy) < 0.5) return null;
  const angleDeg = (Math.atan2(dy, dx) * 180) / Math.PI;
  const mx = (x1 + x2) / 2;
  const my = (y1 + y2) / 2;
  return (
    <path
      key={key}
      d="M -5 -3.5 L 4 0 L -5 3.5 z"
      fill={color}
      transform={`translate(${mx.toFixed(1)}, ${my.toFixed(1)}) rotate(${angleDeg.toFixed(1)})`}
    />
  );
}

interface SinglePanelProps {
  graph: GraphSpec;
  compact?: boolean;
  alignX?: number[];
}

const SingleCoordinatePanel: React.FC<SinglePanelProps> = ({ graph, compact = false, alignX }) => {
  const uid = useId().replace(/:/g, '');
  const hasSecondary = Boolean(graph.secondary_axes);
  const width = graph.width || (compact ? 290 : 380);
  const height = graph.height || (compact ? 230 : 320);
  const padLeft = compact ? 34 : 42;
  const padRight = hasSecondary ? (compact ? 44 : 52) : (compact ? 24 : 32);
  const padTop = hasSecondary ? (compact ? 36 : 42) : (compact ? 25 : 30);
  const padBottom = compact ? 36 : 42;

  const [xMin, xMax] = graph.x_range || [-7, 7];
  const [yMin, yMax] = graph.y_range || [-7, 7];
  const xSpan = Math.max(1e-6, xMax - xMin);
  const ySpan = Math.max(1e-6, yMax - yMin);

  const plotW = width - padLeft - padRight;
  const plotH = height - padTop - padBottom;

  const toSvgX = (x: number) => padLeft + ((x - xMin) / xSpan) * plotW;

  // Shared collision-avoidance registry for curve, point, and annotation labels
  const placedLabels: Array<{ x: number; y: number; w: number }> = [];
  const placeLabel = (
    rawX: number,
    rawY: number,
    text: string,
    anchor: 'start' | 'middle' | 'end' = 'start'
  ): { x: number; y: number } => {
    const estW = Math.max(28, text.length * (compact ? 7.2 : 8.0));
    const minX = anchor === 'start' ? padLeft + 6 : anchor === 'end' ? padLeft + estW : padLeft + estW / 2;
    const maxX = anchor === 'end' ? width - padRight - 6 : anchor === 'start' ? width - padRight - 6 : width - padRight - estW / 2;
    const x = Math.min(Math.max(minX, rawX), Math.max(minX, maxX));
    const minY = padTop + 12;
    const maxY = height - padBottom - 6;
    let y = Math.min(maxY, Math.max(minY, rawY));
    const centerX = anchor === 'start' ? x + estW / 2 : anchor === 'end' ? x - estW / 2 : x;
    for (let attempt = 0; attempt < 10; attempt++) {
      const hit = placedLabels.find(
        (p) => Math.abs(centerX - p.x) < (estW + p.w) * 0.58 && Math.abs(y - p.y) < 18
      );
      if (!hit) break;
      if (attempt % 2 === 0 && hit.y - 18 >= minY) {
        y = hit.y - 18;
      } else if (hit.y + 18 <= maxY) {
        y = hit.y + 18;
      } else {
        y = Math.max(minY, hit.y - 18);
      }
    }
    placedLabels.push({ x: centerX, y, w: estW });
    return { x, y };
  };
  const toSvgY = (y: number) => padTop + ((yMax - y) / ySpan) * plotH;

  const xTicks = computeNiceTicks(xMin, xMax, graph.step, compact ? 6 : 10);
  const yTicks = computeNiceTicks(
    yMin,
    yMax,
    graph.step && Math.abs(xSpan - ySpan) < 1e-6 ? graph.step : undefined,
    compact ? 6 : 10
  );

  // Axis lines stay inside the plot frame even when 0 is outside [min, max]
  const axisYVal = yMin <= 0 && yMax >= 0 ? 0 : yMin;
  const axisXVal = xMin <= 0 && xMax >= 0 ? 0 : xMin;
  const originX = toSvgX(axisXVal);
  const originY = toSvgY(axisYVal);

  const clipId = `cp-clip-${uid}`;
  const axisArrowId = `cp-axis-arrow-${uid}`;
  const vecArrowId = `cp-vec-arrow-${uid}`;

  const curves = graph.curves || [];
  const curveById = new Map(curves.filter((c) => c.id).map((c) => [c.id!, c]));

  const buildShadedBandPath = (
    topCurveId: string | undefined,
    botCurveId: string | undefined,
    topConst: number | string | undefined,
    botConst: number | string | undefined,
    domain?: [number | string, number | string]
  ) => {
    const d0 = domain ? (evalStaticNum(domain[0]) ?? xMin) : xMin;
    const d1 = domain ? (evalStaticNum(domain[1]) ?? xMax) : xMax;
    const dMin = Math.max(xMin, Math.min(d0, d1));
    const dMax = Math.min(xMax, Math.max(d0, d1));
    if (dMax - dMin <= 1e-6) return '';
    const topCv = topCurveId ? curveById.get(topCurveId) : undefined;
    const botCv = botCurveId ? curveById.get(botCurveId) : undefined;
    const topExpr = topCv?.expression || topCv?.fn;
    const botExpr = botCv?.expression || botCv?.fn;
    const topPts: Array<[number, number]> = [];
    const botPts: Array<[number, number]> = [];
    const samples = 72;
    for (let i = 0; i <= samples; i++) {
      const x = dMin + (i / samples) * (dMax - dMin);
      const yt = topExpr ? evaluateCartesianExpression(topExpr, { x }) : evalStaticNum(topConst);
      const yb = botExpr ? evaluateCartesianExpression(botExpr, { x }) : evalStaticNum(botConst);
      if (yt !== null && yb !== null) {
        topPts.push([toSvgX(x), toSvgY(yt)]);
        botPts.push([toSvgX(x), toSvgY(yb)]);
      }
    }
    if (topPts.length < 2) return '';
    const fwd = topPts.map(([sx, sy], i) => `${i === 0 ? 'M' : 'L'} ${sx.toFixed(1)} ${sy.toFixed(1)}`).join(' ');
    const rev = [...botPts].reverse().map(([sx, sy]) => `L ${sx.toFixed(1)} ${sy.toFixed(1)}`).join(' ');
    return `${fwd} ${rev} Z`;
  };

  const renderCurve = (curve: CurveSpec, idx: number) => {
    const color = curve.color || (idx === 0 ? '#1865f2' : '#0f766e');
    const strokeW = curve.width || (compact ? 2.2 : 2.6);
    const dash = strokeDashFor(curve.style);
    const isSec = curve.origin === 'secondary';
    const kind = curve.kind || 'explicit';

    let segs: Array<Array<[number, number]>> = [];
    if (kind === 'vertical') {
      const xv = evalStaticNum(curve.x_const);
      if (xv === null) return null;
      const plotX = isSec ? xMin + xMax - xv : xv;
      const sx = toSvgX(plotX);
      segs = [[[sx, toSvgY(yMin)], [sx, toSvgY(yMax)]]];
    } else if (kind === 'parametric' && curve.x_expr && curve.y_expr) {
      segs = buildParametricCurveSegments(
        curve.x_expr,
        curve.y_expr,
        curve.t_range || [0, 2 * Math.PI],
        xMin,
        xMax,
        yMin,
        yMax,
        toSvgX,
        toSvgY,
        isSec
      );
    } else {
      const exprStr = curve.expression || curve.fn;
      if (!exprStr) return null;
      segs = buildExplicitCurveSegments(
        exprStr,
        curve.domain ||
          (curve.x_min !== undefined || curve.x_max !== undefined
            ? [curve.x_min ?? xMin, curve.x_max ?? xMax]
            : [xMin, xMax]),
        xMin,
        xMax,
        yMin,
        yMax,
        toSvgX,
        toSvgY,
        curve.discontinuities,
        isSec
      );
    }

    if (segs.length === 0) return null;
    const firstSeg = segs[0];
    const autoLabelPt = firstSeg[Math.min(firstSeg.length - 1, Math.floor(firstSeg.length * 0.72))];
    const labelPos = curve.label_pos ? [toSvgX(curve.label_pos[0]), toSvgY(curve.label_pos[1])] : autoLabelPt;

    return (
      <g key={curve.id || `cv-${idx}`}>
        {segs.map((pts, sIdx) => {
          const d = pts.map(([px, py], i) => `${i === 0 ? 'M' : 'L'} ${px.toFixed(1)} ${py.toFixed(1)}`).join(' ');
          return (
            <g key={`seg-${sIdx}`}>
              <path
                d={d}
                fill="none"
                stroke={color}
                strokeWidth={strokeW}
                strokeDasharray={dash}
                strokeLinecap="round"
                strokeLinejoin="round"
                markerEnd={curve.arrow === 'end' || curve.arrow === 'both' ? `url(#${vecArrowId})` : undefined}
                markerStart={curve.arrow === 'start' || curve.arrow === 'both' ? `url(#${vecArrowId})` : undefined}
              />
              {curve.arrow === 'mid' && renderMidArrow(pts, color, `ma-${idx}-${sIdx}`)}
            </g>
          );
        })}
        {curve.label && labelPos && (() => {
          const rawLx = Math.min(width - padRight - 6, Math.max(padLeft + 6, labelPos[0] + 5));
          const anchor: 'start' | 'end' = rawLx > width - padRight - 64 ? 'end' : 'start';
          const rawLy = Math.max(padTop + 13, Math.min(height - padBottom - 6, labelPos[1] - 6));
          const pos = placeLabel(anchor === 'end' ? rawLx - 4 : rawLx, rawLy, curve.label, anchor);
          return (
            <text
              x={pos.x}
              y={pos.y}
              fill={color}
              fontSize={compact ? 11 : 12}
              fontStyle="italic"
              fontWeight="700"
              textAnchor={anchor}
              style={SVG_HALO_STYLE}
            >
              {renderSvgLabel(curve.label)}
            </text>
          );
        })()}
      </g>
    );
  };

  return (
    <div className="w-full">
      {graph.title && (
        <div className={`text-center font-semibold text-slate-700 mb-1 ${compact ? 'text-[11px]' : 'text-xs'}`}>
          {graph.title}
        </div>
      )}
      <svg
        data-testid="coordinate-plane"
        role="img"
        aria-label={
          graph.title ||
          `Plano cartesiano ${graph.x_label || 'x'} en [${xMin}, ${xMax}], ${graph.y_label || 'y'} en [${yMin}, ${yMax}]`
        }
        className={`coordinate-plane block w-full h-auto mx-auto ${compact ? 'max-w-[440px]' : 'max-w-[540px]'}`}
        viewBox={`0 0 ${width} ${height}`}
      >
        <defs>
          <clipPath id={clipId}>
            <rect x={padLeft} y={padTop} width={plotW} height={plotH} />
          </clipPath>
          <marker
            id={axisArrowId}
            viewBox="0 0 10 10"
            refX="6"
            refY="5"
            markerWidth="6"
            markerHeight="6"
            orient="auto-start-reverse"
          >
            <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#21242c" />
          </marker>
          <marker
            id={vecArrowId}
            viewBox="0 0 10 10"
            refX="7"
            refY="5"
            markerWidth="6"
            markerHeight="6"
            orient="auto-start-reverse"
          >
            <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="#334155" />
          </marker>
        </defs>

        {/* Grid lines */}
        {xTicks.map((x) => (
          <line
            key={`gx-${x}`}
            x1={toSvgX(x)}
            y1={padTop}
            x2={toSvgX(x)}
            y2={height - padBottom}
            stroke={Math.abs(x) < 1e-9 ? '#cbd5e1' : '#e2e8f0'}
            strokeWidth="1"
          />
        ))}
        {yTicks.map((y) => (
          <line
            key={`gy-${y}`}
            x1={padLeft}
            y1={toSvgY(y)}
            x2={width - padRight}
            y2={toSvgY(y)}
            stroke={Math.abs(y) < 1e-9 ? '#cbd5e1' : '#e2e8f0'}
            strokeWidth="1"
          />
        ))}

        {/* Cross-panel alignment vertical guides (G6) */}
        {(alignX || []).map((ax, i) => (
          <line
            key={`align-${i}`}
            x1={toSvgX(ax)}
            y1={padTop}
            x2={toSvgX(ax)}
            y2={height - padBottom}
            stroke="#94a3b8"
            strokeWidth="1.2"
            strokeDasharray="3 3"
          />
        ))}

        {/* Clipped geometric layers */}
        <g clipPath={`url(#${clipId})`}>
          {/* Shaded regions */}
          {(graph.shaded_regions || []).map((sr, idx) => {
            const d = buildShadedBandPath(sr.curve_top, sr.curve_bottom, sr.y_top, sr.y_bottom, sr.domain);
            if (!d) return null;
            return <path key={`sr-${sr.id || idx}`} d={d} fill={sr.fill || 'rgba(24, 101, 242, 0.16)'} />;
          })}

          {/* Polygons */}
          {(graph.polygons || []).map((pg, idx) => {
            const pts = (pg.vertices || [])
              .map(([vx, vy]) => {
                const nx = evalStaticNum(vx);
                const ny = evalStaticNum(vy);
                return nx !== null && ny !== null ? `${toSvgX(nx).toFixed(1)},${toSvgY(ny).toFixed(1)}` : null;
              })
              .filter(Boolean) as string[];
            if (pts.length < 3) return null;
            return (
              <polygon
                key={`pg-${pg.id || idx}`}
                points={pts.join(' ')}
                fill={pg.fill || 'rgba(16, 185, 129, 0.18)'}
                stroke={pg.stroke || '#059669'}
                strokeWidth={1.8}
                strokeLinejoin="round"
              />
            );
          })}

          {/* Segments / Vectors / Phase Force Arrows (G3) */}
          {(graph.segments || []).map((seg, idx) => {
            const fx = evalStaticNum(seg.from?.[0]);
            const fy = evalStaticNum(seg.from?.[1]);
            const tx = evalStaticNum(seg.to?.[0]);
            const ty = evalStaticNum(seg.to?.[1]);
            if (fx === null || fy === null || tx === null || ty === null) return null;
            const x1 = toSvgX(fx);
            const y1 = toSvgY(fy);
            const x2 = toSvgX(tx);
            const y2 = toSvgY(ty);
            const color = seg.color || '#334155';
            const isGuide = (seg.style as string) === 'dashed' || (seg.style as string) === 'dotted';
            return (
              <g key={`seg-${seg.id || idx}`}>
                <line
                  x1={x1}
                  y1={y1}
                  x2={x2}
                  y2={y2}
                  stroke={color}
                  strokeWidth={seg.width ?? (isGuide ? (compact ? 1.5 : 1.75) : 2)}
                  strokeOpacity={isGuide ? 0.8 : 1}
                  strokeDasharray={strokeDashFor(seg.style)}
                  markerEnd={seg.arrow === 'end' || seg.arrow === 'both' ? `url(#${vecArrowId})` : undefined}
                  markerStart={seg.arrow === 'start' || seg.arrow === 'both' ? `url(#${vecArrowId})` : undefined}
                />
                {seg.arrow === 'mid' && renderMidArrow([[x1, y1], [x2, y2]], color, `sma-${idx}`)}
                {seg.label && (
                  <text
                    x={(x1 + x2) / 2 + 5}
                    y={(y1 + y2) / 2 - 5}
                    fontSize={compact ? 9 : 11}
                    fontWeight="600"
                    fill={color}
                  >
                    {seg.label}
                  </text>
                )}
              </g>
            );
          })}

          {/* Curves (explicit, vertical, parametric) */}
          {curves.map((c, idx) => renderCurve(c, idx))}

          {/* Piecewise / Step / Correspondence Paths with open/closed jumps (G7) */}
          {(graph.piecewise_paths || []).map((pw, pIdx) => {
            const color = pw.color || '#1865f2';
            const strokeW = pw.width || (compact ? 2.2 : 2.6);
            const rawPts = (pw as { points?: Array<[number, number]> }).points;
            const resolvedSegs: typeof pw.segments =
              Array.isArray(pw.segments) && pw.segments.length > 0
                ? pw.segments
                : Array.isArray(rawPts) && rawPts.length >= 2
                ? rawPts.slice(0, -1).map((pt, i) => ({
                    from: pt,
                    to: rawPts[i + 1],
                    style: (pw as { style?: 'solid' | 'dashed' | 'dotted' }).style,
                  }))
                : [];
            return (
              <g key={pw.id || `pw-${pIdx}`}>
                {resolvedSegs.map((seg, sIdx) => {
                  const x1 = toSvgX(seg.from[0]);
                  const y1 = toSvgY(seg.from[1]);
                  const x2 = toSvgX(seg.to[0]);
                  const y2 = toSvgY(seg.to[1]);
                  const isGuide = (seg.style as string) === 'dashed' || (seg.style as string) === 'dotted';
                  return (
                    <g key={`pws-${sIdx}`}>
                      <line
                        x1={x1}
                        y1={y1}
                        x2={x2}
                        y2={y2}
                        stroke={color}
                        strokeWidth={isGuide ? (compact ? 1.5 : 1.75) : strokeW}
                        strokeOpacity={isGuide ? 0.8 : 1}
                        strokeDasharray={strokeDashFor(seg.style)}
                        strokeLinecap="round"
                        markerEnd={seg.arrow === 'end' || seg.arrow === 'both' ? `url(#${vecArrowId})` : undefined}
                        markerStart={seg.arrow === 'start' || seg.arrow === 'both' ? `url(#${vecArrowId})` : undefined}
                      />
                      {seg.arrow === 'mid' && renderMidArrow([[x1, y1], [x2, y2]], color, `pma-${pIdx}-${sIdx}`)}
                      {seg.left === 'closed' && <circle cx={x1} cy={y1} r={compact ? 3.5 : 4.2} fill={color} />}
                      {seg.left === 'open' && (
                        <circle cx={x1} cy={y1} r={compact ? 3.5 : 4.2} fill="#ffffff" stroke={color} strokeWidth={2} />
                      )}
                      {seg.right === 'closed' && <circle cx={x2} cy={y2} r={compact ? 3.5 : 4.2} fill={color} />}
                      {seg.right === 'open' && (
                        <circle cx={x2} cy={y2} r={compact ? 3.5 : 4.2} fill="#ffffff" stroke={color} strokeWidth={2} />
                      )}
                    </g>
                  );
                })}
              </g>
            );
          })}
        </g>

        {/* Primary X & Y Axes */}
        <line
          x1={padLeft - 4}
          y1={originY}
          x2={width - padRight + (hasSecondary ? 0 : 8)}
          y2={originY}
          stroke="#21242c"
          strokeWidth="1.8"
          markerEnd={hasSecondary ? undefined : `url(#${axisArrowId})`}
        />
        <line
          x1={originX}
          y1={height - padBottom + 4}
          x2={originX}
          y2={padTop - (hasSecondary ? 0 : 8)}
          stroke="#21242c"
          strokeWidth="1.8"
          markerEnd={hasSecondary ? undefined : `url(#${axisArrowId})`}
        />

        {/* Edgeworth Box Secondary Axes Frame (G8) */}
        {graph.secondary_axes && (
          <g data-testid="edgeworth-secondary-axes">
            <line
              x1={padLeft}
              y1={padTop}
              x2={width - padRight}
              y2={padTop}
              stroke="#0f766e"
              strokeWidth="1.8"
            />
            <line
              x1={width - padRight}
              y1={padTop}
              x2={width - padRight}
              y2={height - padBottom}
              stroke="#0f766e"
              strokeWidth="1.8"
            />
            <text
              x={padLeft + plotW / 2}
              y={13}
              textAnchor="middle"
              fontSize={compact ? 10 : 11}
              fontWeight="700"
              fill="#0f766e"
            >
              ← {graph.secondary_axes.x_label}
            </text>
            <text
              x={width - 11}
              y={padTop + plotH / 2}
              textAnchor="middle"
              fontSize={compact ? 10 : 11}
              fontWeight="700"
              fill="#0f766e"
              transform={`rotate(90, ${width - 11}, ${padTop + plotH / 2})`}
            >
              {graph.secondary_axes.y_label} →
            </text>
            {xTicks.map((x) => (
              <text
                key={`sec-tx-${x}`}
                x={toSvgX(x)}
                y={padTop - 5}
                fontSize={compact ? 9.5 : 10.5}
                fill="#0f766e"
                textAnchor="middle"
              >
                {formatTick(xMax - (x - xMin))}
              </text>
            ))}
            {yTicks.map((y) => (
              <text
                key={`sec-ty-${y}`}
                x={width - padRight + 5}
                y={toSvgY(y) + 3}
                fontSize={compact ? 9.5 : 10.5}
                fill="#0f766e"
                textAnchor="start"
              >
                {formatTick(yMax - (y - yMin))}
              </text>
            ))}
          </g>
        )}

        {/* Primary Axis Labels */}
        <text
          x={hasSecondary ? padLeft + plotW / 2 : width - 6}
          y={hasSecondary ? height - 4 : height - 4}
          fontSize={compact ? 12 : 13}
          fontStyle="italic"
          fontWeight="bold"
          fill="#21242c"
          textAnchor={hasSecondary ? 'middle' : 'end'}
          style={SVG_HALO_STYLE}
        >
          {renderSvgLabel(graph.x_label || 'x')}
        </text>
        <text
          x={originX}
          y={hasSecondary ? Math.max(12, padTop - 20) : Math.max(12, padTop - 11)}
          fontSize={compact ? 12 : 13}
          fontStyle="italic"
          fontWeight="bold"
          fill="#21242c"
          textAnchor="middle"
          style={SVG_HALO_STYLE}
        >
          {renderSvgLabel(graph.y_label || 'y')}
        </text>

        {/* Tick labels on X axis */}
        {xTicks
          .filter((x) => !(Math.abs(x) < 1e-9 && axisXVal === 0 && axisYVal === 0 && xMin < 0 && yMin < 0))
          .map((x) => (
            <text
              key={`tick-x-${x}`}
              x={toSvgX(x)}
              y={height - padBottom + 14}
              fontSize={compact ? 10.5 : 11.5}
              fill="#59606d"
              textAnchor="middle"
            >
              {formatTick(x)}
            </text>
          ))}

        {/* Tick labels on Y axis */}
        {yTicks
          .filter((y) => !(Math.abs(y) < 1e-9 && axisXVal === 0 && axisYVal === 0 && xMin < 0 && yMin < 0))
          .map((y) => (
            <text
              key={`tick-y-${y}`}
              x={padLeft - 6}
              y={toSvgY(y) + 3.5}
              fontSize={compact ? 10.5 : 11.5}
              fill="#59606d"
              textAnchor="end"
            >
              {formatTick(y)}
            </text>
          ))}

        {/* Points (Open and Closed) with unified label collision avoidance */}
        {(() => {
          const pts = graph.points || [];
          const labelCoords: Record<number, { x: number; y: number; textAnchor: 'start' | 'end' }> = {};
          const order = pts
            .map((pt, idx) => ({ idx, pt, cx: toSvgX(pt.x), cy: toSvgY(pt.y) }))
            .filter((item) => Boolean(item.pt.label))
            .sort((a, b) => a.cy - b.cy);

          for (const { idx, pt, cx, cy } of order) {
            const nearRight = cx > width - padRight - 72;
            const nearTop = cy < padTop + 18;
            const anchor: 'start' | 'end' = nearRight ? 'end' : 'start';
            const pos = placeLabel(nearRight ? cx - 8 : cx + 7, nearTop ? cy + 14 : cy - 6, pt.label || '', anchor);
            labelCoords[idx] = { x: pos.x, y: pos.y, textAnchor: anchor };
          }

          return pts.map((pt, idx) => {
            const cx = toSvgX(pt.x);
            const cy = toSvgY(pt.y);
            const color = pt.color || '#1865f2';
            const r = compact ? 4.5 : 5.5;
            const lbl = labelCoords[idx];
            return (
              <g key={`pt-${idx}`}>
                {pt.type === 'open' ? (
                  <circle cx={cx} cy={cy} r={r} fill="#ffffff" stroke={color} strokeWidth="2.2" className="open-point" />
                ) : (
                  <circle cx={cx} cy={cy} r={r} fill={color} className="closed-point" />
                )}
                {pt.label && lbl && (
                  <text
                    x={lbl.x}
                    y={lbl.y}
                    fill="#0f172a"
                    fontSize={compact ? 11 : 12}
                    fontWeight="700"
                    textAnchor={lbl.textAnchor}
                    style={SVG_HALO_STYLE}
                  >
                    {renderSvgLabel(pt.label)}
                  </text>
                )}
              </g>
            );
          });
        })()}

        {/* Annotations */}
        {(graph.annotations || []).map((ann, idx) => {
          const anchor = (ann.align || 'middle') as 'start' | 'middle' | 'end';
          const pos = placeLabel(toSvgX(ann.x), toSvgY(ann.y), ann.text || '', anchor);
          return (
            <text
              key={`ann-${idx}`}
              x={pos.x}
              y={pos.y}
              fill={ann.color || '#334155'}
              fontSize={compact ? 11 : 12}
              fontWeight="700"
              textAnchor={anchor}
              style={SVG_HALO_STYLE}
            >
              {renderSvgLabel(ann.text)}
            </text>
          );
        })}
      </svg>
    </div>
  );
};

const StateGraphPanel: React.FC<{ graph: GraphSpec; compact?: boolean }> = ({
  graph,
  compact = false,
}) => {
  const uid = useId().replace(/:/g, '');
  const nodes = graph.nodes || [];
  const edges = graph.edges || [];
  if (nodes.length === 0) return null;

  const xs = nodes.map((n) => n.x);
  const ys = nodes.map((n) => n.y);
  const minX = Math.min(...xs);
  const maxX = Math.max(...xs);
  const minY = Math.min(...ys);
  const maxY = Math.max(...ys);
  const spanX = maxX - minX;
  const spanY = maxY - minY;
  const isFlatRow = spanY < 1e-6;
  const hasTopLoop = edges.some(
    (e) => (e.self_loop || e.from === e.to) && (e.self_loop === 'top' || !e.self_loop)
  );
  const hasBottomLoop = edges.some((e) => (e.self_loop || e.from === e.to) && e.self_loop === 'bottom');
  const hasBidirectional = edges.some((e) => edges.some((o) => o.from === e.to && o.to === e.from && o.from !== o.to));

  const nodeR = compact ? 17 : 20;
  const maxRx = Math.max(
    nodeR,
    ...nodes.map((n) => {
      const s = String(n.label ?? n.id);
      return s.length > 4 ? Math.max(nodeR, Math.min(54, s.length * (compact ? 3.8 : 4.2))) : nodeR;
    })
  );
  const distinctCols = new Set(nodes.map((n) => Math.round(n.x * 100))).size;
  const padX = Math.max(compact ? 42 : 52, maxRx + 14);
  const baseWidth = graph.width || (compact ? 340 : 440);
  const minWidthForNodes = padX * 2 + Math.max(1, distinctCols - 1) * (2 * maxRx + 28);
  const width = Math.max(baseWidth, Math.min(680, minWidthForNodes));
  const flatHeight = hasTopLoop || hasBottomLoop
    ? (hasTopLoop && hasBottomLoop ? (compact ? 175 : 200) : (compact ? 145 : 165))
    : hasBidirectional
      ? (compact ? 130 : 145)
      : (compact ? 110 : 125);
  const height = graph.height || (isFlatRow ? flatHeight : (compact ? 210 : 280));
  const padY = isFlatRow ? (compact ? 22 : 26) : (compact ? 38 : 48);
  const innerW = Math.max(1, width - 2 * padX);
  const innerH = Math.max(1, height - 2 * padY);

  const flatBaselineY = isFlatRow
    ? hasTopLoop && !hasBottomLoop
      ? height * 0.62
      : hasBottomLoop && !hasTopLoop
        ? height * 0.38
        : height / 2
    : height / 2;

  const toSvgX = (x: number) => (spanX < 1e-6 ? width / 2 : padX + ((x - minX) / spanX) * innerW);
  const toSvgY = (y: number) => (isFlatRow ? flatBaselineY : padY + ((maxY - y) / spanY) * innerH);

  const nodePos = new Map(
    nodes.map((n) => {
      const lbl = String(n.label ?? n.id);
      const isWide = lbl.length > 4;
      const rx = isWide ? Math.max(nodeR, Math.min(48, lbl.length * (compact ? 3.5 : 4.0))) : nodeR;
      return [n.id, { x: toSvgX(n.x), y: toSvgY(n.y), rx, ry: nodeR, node: n }];
    })
  );
  const ellipseRadius = (ux: number, uy: number, rx: number, ry: number) =>
    1 / Math.max(1e-6, Math.hypot(ux / Math.max(1, rx), uy / Math.max(1, ry)));
  const directedPairs = new Set(edges.map((e) => `${e.from}->${e.to}`));

  // Unique arrow markers per edge color
  const edgeColors = Array.from(new Set(edges.map((e) => e.color || '#334155')));
  const markerIdFor = (color: string) => `sg-arrow-${uid}-${edgeColors.indexOf(color)}`;

  return (
    <div className="w-full">
      {graph.title && (
        <div className={`text-center font-semibold text-slate-700 mb-1 ${compact ? 'text-[11px]' : 'text-xs'}`}>
          {graph.title}
        </div>
      )}
      <svg
        data-testid="state-graph"
        role="img"
        aria-label={graph.title || `Grafo dirigido de estados con ${nodes.length} nodos`}
        className={`coordinate-plane block w-full h-auto mx-auto ${compact ? '' : 'max-w-[600px]'}`}
        viewBox={`0 0 ${width} ${height}`}
      >
        <defs>
          {edgeColors.map((col, idx) => (
            <marker
              key={`mk-${idx}`}
              id={`sg-arrow-${uid}-${idx}`}
              viewBox="0 0 10 10"
              refX="8"
              refY="5"
              markerWidth="6.5"
              markerHeight="6.5"
              orient="auto"
            >
              <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill={col} />
            </marker>
          ))}
        </defs>

        {/* Directed Edges & Self-Loops */}
        {edges.map((edge, idx) => {
          const fromP = nodePos.get(edge.from);
          const toP = nodePos.get(edge.to);
          if (!fromP || !toP) return null;
          const color = edge.color || '#334155';
          const dash = strokeDashFor(edge.style);
          const strokeW = compact ? 1.8 : 2.1;
          const mk = `url(#${markerIdFor(color)})`;

          // Self-loop rendering
          if (edge.self_loop || edge.from === edge.to) {
            const side =
              edge.self_loop === 'bottom' || edge.self_loop === 'left' || edge.self_loop === 'right'
                ? edge.self_loop
                : 'top';
            const loopR = compact ? 22 : 28;
            let d = '';
            let lx = fromP.x;
            let ly = fromP.y;
            if (side === 'top') {
              d = `M ${fromP.x - nodeR * 0.5} ${fromP.y - nodeR * 0.85} C ${fromP.x - loopR} ${fromP.y - nodeR - loopR}, ${fromP.x + loopR} ${fromP.y - nodeR - loopR}, ${fromP.x + nodeR * 0.55} ${fromP.y - nodeR * 0.92}`;
              ly = fromP.y - nodeR - loopR * 0.96 - 4;
            } else if (side === 'bottom') {
              d = `M ${fromP.x - nodeR * 0.5} ${fromP.y + nodeR * 0.85} C ${fromP.x - loopR} ${fromP.y + nodeR + loopR}, ${fromP.x + loopR} ${fromP.y + nodeR + loopR}, ${fromP.x + nodeR * 0.55} ${fromP.y + nodeR * 0.92}`;
              ly = fromP.y + nodeR + loopR * 1.05 + 4;
            } else if (side === 'left') {
              d = `M ${fromP.x - nodeR * 0.85} ${fromP.y - nodeR * 0.5} C ${fromP.x - nodeR - loopR} ${fromP.y - loopR}, ${fromP.x - nodeR - loopR} ${fromP.y + loopR}, ${fromP.x - nodeR * 0.92} ${fromP.y + nodeR * 0.55}`;
              lx = fromP.x - nodeR - loopR * 1.02 - 4;
            } else {
              d = `M ${fromP.x + nodeR * 0.85} ${fromP.y - nodeR * 0.5} C ${fromP.x + nodeR + loopR} ${fromP.y - loopR}, ${fromP.x + nodeR + loopR} ${fromP.y + loopR}, ${fromP.x + nodeR * 0.92} ${fromP.y + nodeR * 0.55}`;
              lx = fromP.x + nodeR + loopR * 1.02 + 4;
            }
            return (
              <g key={`e-${idx}`}>
                <path d={d} fill="none" stroke={color} strokeWidth={strokeW} strokeDasharray={dash} markerEnd={mk} />
                {edge.label && (
                  <text
                    x={lx}
                    y={ly + 3}
                    textAnchor="middle"
                    fontSize={compact ? 11.5 : 13}
                    fontWeight="700"
                    fill={color}
                    style={SVG_HALO_STYLE}
                  >
                    {renderSvgLabel(edge.label)}
                  </text>
                )}
              </g>
            );
          }

          // Edge between distinct nodes (quadratic Bézier with auto-curve for bidirectional pairs)
          const dx = toP.x - fromP.x;
          const dy = toP.y - fromP.y;
          const dist = Math.max(1e-6, Math.hypot(dx, dy));
          const ux = dx / dist;
          const uy = dy / dist;
          const nx = -uy;
          const ny = ux;
          const hasReverse = directedPairs.has(`${edge.to}->${edge.from}`);
          const curve = edge.curve !== undefined ? edge.curve : hasReverse ? (compact ? 22 : 28) : 0;

          const mx = (fromP.x + toP.x) / 2;
          const my = (fromP.y + toP.y) / 2;
          const cx = mx + nx * curve;
          const cy = my + ny * curve;

          // Trim endpoints to ellipse/circle boundaries along tangent to control point
          const sdx = cx - fromP.x;
          const sdy = cy - fromP.y;
          const sDist = Math.max(1e-6, Math.hypot(sdx, sdy));
          const sux = sdx / sDist;
          const suy = sdy / sDist;
          const sRad = ellipseRadius(sux, suy, fromP.rx, fromP.ry);
          const sx = fromP.x + sux * (sRad + 1.5);
          const sy = fromP.y + suy * (sRad + 1.5);

          const edx = toP.x - cx;
          const edy = toP.y - cy;
          const eDist = Math.max(1e-6, Math.hypot(edx, edy));
          const eux = edx / eDist;
          const euy = edy / eDist;
          const eRad = ellipseRadius(eux, euy, toP.rx, toP.ry);
          const ex = toP.x - eux * (eRad + 4.5);
          const ey = toP.y - euy * (eRad + 4.5);

          const lx = 0.25 * sx + 0.5 * cx + 0.25 * ex + (Math.abs(curve) < 1e-3 ? nx * 18 : 0);
          const ly = 0.25 * sy + 0.5 * cy + 0.25 * ey + (Math.abs(curve) < 1e-3 ? ny * 18 : 0);

          return (
            <g key={`e-${idx}`}>
              <path
                d={`M ${sx.toFixed(1)} ${sy.toFixed(1)} Q ${cx.toFixed(1)} ${cy.toFixed(1)} ${ex.toFixed(1)} ${ey.toFixed(1)}`}
                fill="none"
                stroke={color}
                strokeWidth={strokeW}
                strokeDasharray={dash}
                strokeLinecap="round"
                markerEnd={mk}
              />
              {edge.label && (
                <text
                  x={lx}
                  y={ly + 3}
                  textAnchor="middle"
                  fontSize={compact ? 11.5 : 13}
                  fontWeight="700"
                  fill={color}
                  style={SVG_HALO_STYLE}
                >
                  {renderSvgLabel(edge.label)}
                </text>
              )}
            </g>
          );
        })}

        {/* State Nodes */}
        {nodes.map((node) => {
          const p = nodePos.get(node.id)!;
          const isHL = Boolean(node.highlight);
          const strokeCol = node.color || (isHL ? '#1865f2' : '#0f172a');
          const lblText = String(node.label ?? node.id);
          const isWide = lblText.length > 4;
          const rx = isWide ? Math.max(nodeR, Math.min(54, lblText.length * (compact ? 3.8 : 4.2))) : nodeR;
          return (
            <g key={`n-${node.id}`} data-testid={`state-node-${node.id}`}>
              {isWide ? (
                <ellipse
                  cx={p.x}
                  cy={p.y}
                  rx={rx}
                  ry={nodeR}
                  fill={isHL ? '#dbeafe' : '#ffffff'}
                  stroke={strokeCol}
                  strokeWidth={isHL ? 2.5 : 2}
                />
              ) : (
                <circle
                  cx={p.x}
                  cy={p.y}
                  r={nodeR}
                  fill={isHL ? '#dbeafe' : '#ffffff'}
                  stroke={strokeCol}
                  strokeWidth={isHL ? 2.5 : 2}
                />
              )}
              {node.absorbing && (
                isWide ? (
                  <ellipse
                    cx={p.x}
                    cy={p.y}
                    rx={Math.max(4, rx - 4)}
                    ry={Math.max(4, nodeR - 4)}
                    fill="none"
                    stroke={strokeCol}
                    strokeWidth={1.5}
                  />
                ) : (
                  <circle
                    cx={p.x}
                    cy={p.y}
                    r={Math.max(4, nodeR - 4)}
                    fill="none"
                    stroke={strokeCol}
                    strokeWidth={1.5}
                  />
                )
              )}
              <text
                x={p.x}
                y={p.y + (compact ? 3.5 : 4)}
                textAnchor="middle"
                fontSize={isWide ? (compact ? 10 : 11) : (compact ? 12.5 : 14)}
                fontWeight="700"
                fill="#0f172a"
              >
                {renderSvgLabel(lblText)}
              </text>
            </g>
          );
        })}
      </svg>
    </div>
  );
};

export const CoordinatePlane: React.FC<CoordinatePlaneProps> = ({
  graph,
  className = '',
  compact = false,
}) => {
  const panels = graph.panels && graph.panels.length >= 2 ? graph.panels : null;
  const isHorizontal = graph.panel_layout === 'horizontal';

  return (
    <div
      data-testid="graph-container"
      className={`inline-block my-1 sm:my-2 p-1.5 sm:p-2 bg-white rounded-lg border border-ka-border-card shadow-sm max-w-full ${className}`}
    >
      {panels ? (
        <div
          data-testid="dual-panel-graph"
          className={`grid gap-2 ${isHorizontal ? 'grid-cols-1 sm:grid-cols-2' : 'grid-cols-1'}`}
        >
          {panels.map((subGraph, idx) =>
            subGraph.type === 'state_graph' ? (
              <StateGraphPanel key={`panel-${idx}`} graph={subGraph} compact={compact || isHorizontal} />
            ) : (
              <SingleCoordinatePanel
                key={`panel-${idx}`}
                graph={subGraph}
                compact={compact || isHorizontal}
                alignX={isHorizontal ? undefined : graph.align_x}
              />
            )
          )}
        </div>
      ) : graph.type === 'state_graph' ? (
        <StateGraphPanel graph={graph} compact={compact} />
      ) : (
        <SingleCoordinatePanel graph={graph} compact={compact} />
      )}
    </div>
  );
};
