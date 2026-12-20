import React, { useId, useRef, useState } from 'react';
import {
  BuilderCurveItem,
  BuilderPointItem,
  BuilderPolygonItem,
  BuilderPolylineItem,
  BuilderTool,
  InvariantCanvasSpec,
} from '../../types';
import {
  evaluateCartesianExpression,
  normalizeBuilderCurveExpr,
  parseVerticalEquation,
} from './TopologyValidator';

export interface BlankCanvasBuilderState {
  builderCurves: BuilderCurveItem[];
  builderPolylines: BuilderPolylineItem[];
  builderPoints: BuilderPointItem[];
  builderPolygons: BuilderPolygonItem[];
  regionArrows: Record<string, string>;
}

interface BlankCanvasBuilderProps {
  spec: InvariantCanvasSpec;
  value: BlankCanvasBuilderState;
  disabled?: boolean;
  onChange: (next: BlankCanvasBuilderState) => void;
}

const PALETTE = ['#1865f2', '#dc2626', '#0f766e', '#7c3aed', '#d97706'];
const DIRS_2D = ['ne', 'nw', 'sw', 'se'] as const;
const DIRS_1D = ['right', 'left'] as const;

function computeNiceTicks(minVal: number, maxVal: number, preferredStep?: number): number[] {
  const span = Math.max(1e-6, maxVal - minVal);
  let step: number;
  if (preferredStep && preferredStep > 0) {
    step = preferredStep;
  } else {
    const raw = span / 6;
    const pow10 = Math.pow(10, Math.floor(Math.log10(raw)));
    const norm = raw / pow10;
    const nice = norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 2.5 ? 2.5 : norm <= 5 ? 5 : 10;
    step = nice * pow10;
  }
  while (span / step > 14) step *= 2;
  const ticks: number[] = [];
  const start = Math.ceil(minVal / step - 1e-9) * step;
  for (let t = start; t <= maxVal + 1e-9; t += step) {
    ticks.push(Math.abs(t) < 1e-9 ? 0 : Number(t.toFixed(4)));
  }
  return ticks;
}

function formatCoord(v: number): string {
  if (Math.abs(v) < 1e-9) return '0';
  return Number(v.toFixed(2)).toString();
}

function renderCompassVector(dir: string | undefined, cx: number, cy: number, arrowId: string) {
  if (!dir) {
    return (
      <g>
        <circle cx={cx} cy={cy} r={14} fill="#f8fafc" stroke="#94a3b8" strokeWidth={1.6} strokeDasharray="3 2" />
        <text x={cx} y={cy + 4} textAnchor="middle" fontSize={12} fontWeight={700} fill="#64748b">
          ?
        </text>
      </g>
    );
  }
  if (dir === 'left' || dir === 'right') {
    const dx = dir === 'right' ? 14 : -14;
    return (
      <g>
        <circle cx={cx} cy={cy} r={16} fill="#eff6ff" stroke="#1865f2" strokeWidth={1.6} />
        <line
          x1={cx - dx * 0.6}
          y1={cy}
          x2={cx + dx * 0.75}
          y2={cy}
          stroke="#1865f2"
          strokeWidth={2.4}
          markerEnd={`url(#${arrowId})`}
        />
      </g>
    );
  }
  // 2D orthogonal pair + resultant diagonal feel
  const hx = dir === 'ne' || dir === 'se' ? 13 : -13;
  const vy = dir === 'ne' || dir === 'nw' ? -13 : 13;
  return (
    <g>
      <circle cx={cx} cy={cy} r={19} fill="#eff6ff" stroke="#1865f2" strokeWidth={1.6} />
      <line x1={cx} y1={cy} x2={cx + hx} y2={cy} stroke="#1865f2" strokeWidth={2.2} markerEnd={`url(#${arrowId})`} />
      <line x1={cx} y1={cy} x2={cx} y2={cy + vy} stroke="#1865f2" strokeWidth={2.2} markerEnd={`url(#${arrowId})`} />
    </g>
  );
}

export const BlankCanvasBuilder: React.FC<BlankCanvasBuilderProps> = ({
  spec,
  value,
  disabled = false,
  onChange,
}) => {
  const uid = useId().replace(/:/g, '');
  const svgRef = useRef<SVGSVGElement>(null);

  const tools: BuilderTool[] =
    spec.allowed_tools && spec.allowed_tools.length > 0
      ? spec.allowed_tools
      : ['curve', 'polyline', 'point', 'arrow_2d', 'polygon'];

  const [activeTool, setActiveTool] = useState<BuilderTool>(tools[0]);
  const [curveInput, setCurveInput] = useState('');
  const [curveStyle, setCurveStyle] = useState<'solid' | 'dashed'>('solid');
  const [curveError, setCurveError] = useState<string | null>(null);
  const [pointStyle, setPointStyle] = useState<'closed' | 'open'>('closed');
  const [draftVertices, setDraftVertices] = useState<Array<{ x: number; y: number; style?: 'closed' | 'open' }>>([]);
  const [hoverCoord, setHoverCoord] = useState<{ x: number; y: number } | null>(null);

  const W = spec.width || 560;
  const H = spec.height || 360;
  const padLeft = 46;
  const padRight = 24;
  const padTop = 26;
  const padBottom = 46;

  const [xMin, xMax] = spec.x_range || [0, 10];
  const [yMin, yMax] = spec.y_range || [0, 10];
  const xSpan = Math.max(1e-6, xMax - xMin);
  const ySpan = Math.max(1e-6, yMax - yMin);
  const plotW = W - padLeft - padRight;
  const plotH = H - padTop - padBottom;
  const snap = spec.snap ?? (xSpan <= 2 ? 0.05 : xSpan <= 15 ? 0.5 : 5);

  const toSvgX = (x: number) => padLeft + ((x - xMin) / xSpan) * plotW;
  const toSvgY = (y: number) => padTop + ((yMax - y) / ySpan) * plotH;
  const toMathX = (sx: number) => xMin + ((sx - padLeft) / plotW) * xSpan;
  const toMathY = (sy: number) => yMax - ((sy - padTop) / plotH) * ySpan;

  const snapCoord = (raw: number, minV: number, maxV: number) => {
    const snapped = Math.round(raw / snap) * snap;
    return Math.min(maxV, Math.max(minV, Number(snapped.toFixed(4))));
  };

  const xTicks = computeNiceTicks(xMin, xMax, spec.step);
  const yTicks = computeNiceTicks(yMin, yMax, spec.step && Math.abs(xSpan - ySpan) < 1e-6 ? spec.step : undefined);
  const axisXVal = xMin <= 0 && xMax >= 0 ? 0 : xMin;
  const axisYVal = yMin <= 0 && yMax >= 0 ? 0 : yMin;
  const originX = toSvgX(axisXVal);
  const originY = toSvgY(axisYVal);

  const clipId = `bcb-clip-${uid}`;
  const arrowId = `bcb-arrow-${uid}`;
  const axisArrowId = `bcb-axis-${uid}`;

  const curves = value.builderCurves || [];
  const polylines = value.builderPolylines || [];
  const points = value.builderPoints || [];
  const polygons = value.builderPolygons || [];
  const regionArrows = value.regionArrows || {};

  const getPointerMath = (e: React.PointerEvent<SVGSVGElement>) => {
    if (!svgRef.current) return null;
    const rect = svgRef.current.getBoundingClientRect();
    const sx = ((e.clientX - rect.left) / Math.max(1, rect.width)) * W;
    const sy = ((e.clientY - rect.top) / Math.max(1, rect.height)) * H;
    if (sx < padLeft - 8 || sx > W - padRight + 8 || sy < padTop - 8 || sy > H - padBottom + 8) return null;
    return {
      x: snapCoord(toMathX(sx), xMin, xMax),
      y: snapCoord(toMathY(sy), yMin, yMax),
    };
  };

  const handleAddCurve = (e?: React.FormEvent) => {
    e?.preventDefault();
    if (disabled) return;
    const raw = curveInput.trim();
    if (!raw) return;

    const vertX = parseVerticalEquation(raw);
    if (vertX === null) {
      const norm = normalizeBuilderCurveExpr(raw);
      const midX = (xMin + xMax) / 2;
      const test1 = evaluateCartesianExpression(norm, { x: midX });
      const test2 = evaluateCartesianExpression(norm, { x: xMin + xSpan * 0.25 });
      if (test1 === null && test2 === null) {
        setCurveError('Expresión no válida. Ejemplos: 2*sqrt(x) - 0.5*x  o  x = 2.56');
        return;
      }
    }
    setCurveError(null);
    const nextCurve: BuilderCurveItem = {
      id: `bc-${Date.now()}-${curves.length}`,
      expr: raw,
      style: curveStyle,
      color: PALETTE[curves.length % PALETTE.length],
    };
    onChange({ ...value, builderCurves: [...curves, nextCurve] });
    setCurveInput('');
  };

  const handleRemoveCurve = (id: string) => {
    if (disabled) return;
    onChange({ ...value, builderCurves: curves.filter((c) => c.id !== id) });
  };

  const handleCommitDraft = () => {
    if (disabled) return;
    if (activeTool === 'polyline' && draftVertices.length >= 2) {
      const nextPl: BuilderPolylineItem = {
        id: `pl-${Date.now()}-${polylines.length}`,
        vertices: draftVertices,
        color: PALETTE[(polylines.length + curves.length) % PALETTE.length],
        style: curveStyle,
        arrow: 'none',
      };
      onChange({ ...value, builderPolylines: [...polylines, nextPl] });
      setDraftVertices([]);
    } else if (activeTool === 'polygon' && draftVertices.length >= 3) {
      const nextPg: BuilderPolygonItem = {
        id: `pg-${Date.now()}-${polygons.length}`,
        vertices: draftVertices.map(({ x, y }) => ({ x, y })),
        color: PALETTE[polygons.length % PALETTE.length],
      };
      onChange({ ...value, builderPolygons: [...polygons, nextPg] });
      setDraftVertices([]);
    }
  };

  const handleSvgClick = (e: React.PointerEvent<SVGSVGElement>) => {
    if (disabled) return;
    const pt = getPointerMath(e);
    if (!pt) return;

    if (activeTool === 'point') {
      // Clicking very close to an existing point removes it
      const hitIdx = points.findIndex((p) => Math.abs(p.x - pt.x) <= snap * 0.6 && Math.abs(p.y - pt.y) <= snap * 0.6);
      if (hitIdx >= 0) {
        onChange({ ...value, builderPoints: points.filter((_, i) => i !== hitIdx) });
      } else {
        const nextPt: BuilderPointItem = {
          id: `pt-${Date.now()}-${points.length}`,
          x: pt.x,
          y: pt.y,
          style: pointStyle,
          color: '#dc2626',
        };
        onChange({ ...value, builderPoints: [...points, nextPt] });
      }
    } else if (activeTool === 'polyline' || activeTool === 'polygon') {
      setDraftVertices((prev) => [...prev, { x: pt.x, y: pt.y, style: pointStyle }]);
    }
  };

  const cycleCompassSlot = (slotId: string, mode: '1d' | '2d') => {
    if (disabled) return;
    const seq = mode === '1d' ? DIRS_1D : DIRS_2D;
    const cur = regionArrows[slotId];
    const idx = cur ? seq.indexOf(cur as never) : -1;
    const nextDir = seq[(idx + 1) % seq.length];
    onChange({ ...value, regionArrows: { ...regionArrows, [slotId]: nextDir } });
  };

  const buildStudentCurvePaths = (expr: string): string[] => {
    const vertX = parseVerticalEquation(expr);
    if (vertX !== null) {
      if (vertX < xMin - xSpan * 0.05 || vertX > xMax + xSpan * 0.05) return [];
      const sx = toSvgX(vertX).toFixed(1);
      return [`M ${sx} ${toSvgY(yMin).toFixed(1)} L ${sx} ${toSvgY(yMax).toFixed(1)}`];
    }
    const clean = normalizeBuilderCurveExpr(expr);
    const samples = 200;
    const segs: string[] = [];
    let cmd = '';
    let prevY: number | null = null;
    for (let i = 0; i <= samples; i++) {
      const x = xMin + (i / samples) * xSpan;
      const y = evaluateCartesianExpression(clean, { x });
      if (y === null || y < yMin - ySpan * 1.5 || y > yMax + ySpan * 1.5) {
        if (cmd) {
          segs.push(cmd);
          cmd = '';
        }
        prevY = null;
        continue;
      }
      if (prevY !== null && Math.abs(y - prevY) > ySpan * 0.9) {
        if (cmd) {
          segs.push(cmd);
          cmd = '';
        }
      }
      const sx = toSvgX(x).toFixed(1);
      const sy = toSvgY(y).toFixed(1);
      cmd += cmd ? ` L ${sx} ${sy}` : `M ${sx} ${sy}`;
      prevY = y;
    }
    if (cmd) segs.push(cmd);
    return segs;
  };

  const toolLabels: Record<BuilderTool, string> = {
    curve: '📐 Curva y=f(x) / x=c',
    polyline: '✏️ Trazo / Polilínea',
    point: '● Puntos',
    arrow_2d: '🧭 Flechas de Fase',
    arrow_1d: '↔ Flechas 1D',
    polygon: '⬟ Polígono / Región',
  };

  const hasCompass = Boolean(spec.compass_slots && spec.compass_slots.length > 0);

  return (
    <div data-testid="blank-canvas-builder" className="space-y-2.5 max-w-2xl">
      {/* Drawing Toolbar */}
      <div className="flex flex-wrap items-center gap-1.5 p-2 bg-slate-50 border border-slate-200 rounded-xl">
        {tools.map((tool) => {
          const active = activeTool === tool;
          return (
            <button
              key={tool}
              type="button"
              disabled={disabled}
              data-testid={`builder-tool-${tool}`}
              onClick={() => {
                setActiveTool(tool);
                setDraftVertices([]);
              }}
              className={`px-2.5 py-1.5 rounded-lg text-xs font-semibold transition-all cursor-pointer ${
                active
                  ? 'bg-ka-blue text-white shadow-xs'
                  : 'bg-white text-slate-700 border border-slate-200 hover:bg-slate-100'
              }`}
            >
              {toolLabels[tool]}
            </button>
          );
        })}

        {(activeTool === 'point' || activeTool === 'polyline') && (
          <button
            type="button"
            disabled={disabled}
            onClick={() => setPointStyle((s) => (s === 'closed' ? 'open' : 'closed'))}
            className="ml-auto px-2 py-1 rounded-md text-[11px] font-semibold bg-white border border-slate-300 text-slate-700 hover:bg-slate-100 cursor-pointer"
          >
            Vértice: {pointStyle === 'closed' ? '● Cerrado' : '○ Abierto'}
          </button>
        )}
      </div>

      {/* Curve Formula Bar */}
      {activeTool === 'curve' && (
        <form onSubmit={handleAddCurve} className="space-y-1.5 p-2.5 bg-white border border-slate-200 rounded-xl">
          <div className="flex flex-wrap items-center gap-2">
            <input
              type="text"
              data-testid="builder-curve-input"
              disabled={disabled}
              value={curveInput}
              onChange={(e) => setCurveInput(e.target.value)}
              placeholder={spec.builder_placeholder || 'Sintaxis: ej. 3*x - x^2  ó  x = 4'}
              className="flex-1 min-w-[200px] px-3 py-1.5 text-xs sm:text-sm font-mono border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-ka-blue"
            />
            <button
              type="button"
              disabled={disabled}
              onClick={() => setCurveStyle((s) => (s === 'solid' ? 'dashed' : 'solid'))}
              className="px-2.5 py-1.5 text-xs font-semibold rounded-lg border border-slate-300 bg-slate-50 text-slate-700 cursor-pointer"
            >
              {curveStyle === 'solid' ? '━━ Sólida' : '╌╌ Punteada'}
            </button>
            <button
              type="submit"
              disabled={disabled}
              data-testid="builder-add-curve-btn"
              className="px-3 py-1.5 text-xs font-bold rounded-lg bg-ka-blue hover:bg-ka-blue-hover text-white cursor-pointer"
            >
              + Graficar
            </button>
          </div>
          {curveError && <div className="text-xs text-red-600 font-medium">{curveError}</div>}
        </form>
      )}

      {/* Polyline / Polygon Draft Controls */}
      {(activeTool === 'polyline' || activeTool === 'polygon') && (
        <div className="flex flex-wrap items-center justify-between gap-2 px-3 py-2 bg-blue-50/70 border border-blue-200 rounded-xl text-xs text-slate-700">
          <span>
            Haz clic en la cuadrícula para agregar vértices ({draftVertices.length} en borrador).
          </span>
          <div className="flex items-center gap-1.5">
            <button
              type="button"
              disabled={disabled || draftVertices.length === 0}
              onClick={() => setDraftVertices((prev) => prev.slice(0, -1))}
              className="px-2 py-1 rounded bg-white border border-slate-300 font-semibold disabled:opacity-40 cursor-pointer"
            >
              Deshacer vértice
            </button>
            <button
              type="button"
              data-testid="builder-commit-draft-btn"
              disabled={disabled || draftVertices.length < (activeTool === 'polygon' ? 3 : 2)}
              onClick={handleCommitDraft}
              className="px-2.5 py-1 rounded bg-emerald-600 text-white font-bold disabled:opacity-40 cursor-pointer"
            >
              ✓ Fijar {activeTool === 'polygon' ? 'polígono' : 'trazo'}
            </button>
          </div>
        </div>
      )}

      {(activeTool === 'arrow_2d' || activeTool === 'arrow_1d') && hasCompass && (
        <div className="px-3 py-1.5 bg-blue-50/70 border border-blue-200 rounded-xl text-xs text-slate-700">
          Haz clic sobre cada marcador <strong>?</strong> de la región para asignar la dirección del flujo.
        </div>
      )}

      {/* Main Blank-Canvas SVG */}
      <div className="relative p-2 bg-white border border-slate-200 rounded-xl shadow-xs overflow-hidden">
        {hoverCoord && (
          <div className="absolute top-3 right-3 px-2 py-0.5 rounded bg-slate-900/80 text-white text-[11px] font-mono pointer-events-none">
            ({formatCoord(hoverCoord.x)}, {formatCoord(hoverCoord.y)})
          </div>
        )}
        <svg
          ref={svgRef}
          data-testid="builder-canvas-svg"
          viewBox={`0 0 ${W} ${H}`}
          className={`w-full h-auto block select-none ${
            activeTool === 'point' || activeTool === 'polyline' || activeTool === 'polygon'
              ? 'cursor-crosshair'
              : ''
          }`}
          role="img"
          aria-label="Lienzo en blanco para construcción gráfica"
          onPointerMove={(e) => setHoverCoord(getPointerMath(e))}
          onPointerLeave={() => setHoverCoord(null)}
          onPointerDown={handleSvgClick}
        >
          <defs>
            <clipPath id={clipId}>
              <rect x={padLeft} y={padTop} width={plotW} height={plotH} />
            </clipPath>
            <marker id={axisArrowId} viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
              <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#21242c" />
            </marker>
            <marker id={arrowId} viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
              <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="#1865f2" />
            </marker>
          </defs>

          {/* Grid */}
          {xTicks.map((gx) => (
            <line key={`gx-${gx}`} x1={toSvgX(gx)} y1={padTop} x2={toSvgX(gx)} y2={H - padBottom} stroke="#e2e8f0" strokeWidth={1} />
          ))}
          {yTicks.map((gy) => (
            <line key={`gy-${gy}`} x1={padLeft} y1={toSvgY(gy)} x2={W - padRight} y2={toSvgY(gy)} stroke="#e2e8f0" strokeWidth={1} />
          ))}

          {/* Clipped Student Construction Layer */}
          <g clipPath={`url(#${clipId})`}>
            {/* Optional minimal static reference segments (e.g. absorbing barrier y=0) */}
            {(spec.segments || []).map((seg, idx) => {
              const fx = Number(seg.from?.[0]);
              const fy = Number(seg.from?.[1]);
              const tx = Number(seg.to?.[0]);
              const ty = Number(seg.to?.[1]);
              if (![fx, fy, tx, ty].every(Number.isFinite)) return null;
              return (
                <line
                  key={`ref-seg-${idx}`}
                  x1={toSvgX(fx)}
                  y1={toSvgY(fy)}
                  x2={toSvgX(tx)}
                  y2={toSvgY(ty)}
                  stroke={seg.color || '#94a3b8'}
                  strokeWidth={1.6}
                  strokeDasharray={seg.style === 'dashed' ? '5 4' : undefined}
                />
              );
            })}

            {/* Student Polygons */}
            {polygons.map((pg) => (
              <polygon
                key={pg.id}
                points={pg.vertices.map((v) => `${toSvgX(v.x).toFixed(1)},${toSvgY(v.y).toFixed(1)}`).join(' ')}
                fill={`${pg.color}28`}
                stroke={pg.color}
                strokeWidth={2}
              />
            ))}

            {/* Student Typed Curves */}
            {curves.map((cv) =>
              buildStudentCurvePaths(cv.expr).map((d, idx) => (
                <path
                  key={`${cv.id}-${idx}`}
                  d={d}
                  fill="none"
                  stroke={cv.color}
                  strokeWidth={2.6}
                  strokeDasharray={cv.style === 'dashed' ? '6 4' : undefined}
                  strokeLinecap="round"
                />
              ))
            )}

            {/* Student Committed Polylines */}
            {polylines.map((pl) => {
              const d = pl.vertices
                .map((v, i) => `${i === 0 ? 'M' : 'L'} ${toSvgX(v.x).toFixed(1)} ${toSvgY(v.y).toFixed(1)}`)
                .join(' ');
              return (
                <g key={pl.id}>
                  <path
                    d={d}
                    fill="none"
                    stroke={pl.color}
                    strokeWidth={2.8}
                    strokeDasharray={pl.style === 'dashed' ? '6 4' : undefined}
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                  {pl.vertices.map((v, i) => (
                    <circle
                      key={`${pl.id}-v-${i}`}
                      cx={toSvgX(v.x)}
                      cy={toSvgY(v.y)}
                      r={4}
                      fill={v.style === 'open' ? '#ffffff' : pl.color}
                      stroke={pl.color}
                      strokeWidth={2}
                    />
                  ))}
                </g>
              );
            })}

            {/* Active Draft Polyline / Polygon Preview */}
            {draftVertices.length > 0 && (
              <g>
                {draftVertices.length >= 2 && (
                  <path
                    d={draftVertices
                      .map((v, i) => `${i === 0 ? 'M' : 'L'} ${toSvgX(v.x).toFixed(1)} ${toSvgY(v.y).toFixed(1)}`)
                      .join(' ')}
                    fill={activeTool === 'polygon' ? 'rgba(24,101,242,0.12)' : 'none'}
                    stroke="#1865f2"
                    strokeWidth={2.2}
                    strokeDasharray="4 3"
                  />
                )}
                {hoverCoord && (
                  <line
                    x1={toSvgX(draftVertices[draftVertices.length - 1].x)}
                    y1={toSvgY(draftVertices[draftVertices.length - 1].y)}
                    x2={toSvgX(hoverCoord.x)}
                    y2={toSvgY(hoverCoord.y)}
                    stroke="#94a3b8"
                    strokeWidth={1.5}
                    strokeDasharray="3 3"
                  />
                )}
                {draftVertices.map((v, i) => (
                  <circle
                    key={`dv-${i}`}
                    cx={toSvgX(v.x)}
                    cy={toSvgY(v.y)}
                    r={4.5}
                    fill={v.style === 'open' ? '#ffffff' : '#1865f2'}
                    stroke="#1865f2"
                    strokeWidth={2}
                  />
                ))}
              </g>
            )}
          </g>

          {/* Primary Axes */}
          <line x1={padLeft} y1={originY} x2={W - padRight + 6} y2={originY} stroke="#1e293b" strokeWidth={1.8} markerEnd={`url(#${axisArrowId})`} />
          <line x1={originX} y1={H - padBottom} x2={originX} y2={padTop - 6} stroke="#1e293b" strokeWidth={1.8} markerEnd={`url(#${axisArrowId})`} />

          {/* Ticks */}
          {xTicks.map((gx) => (
            <text key={`tx-${gx}`} x={toSvgX(gx)} y={H - padBottom + 15} textAnchor="middle" fontSize={10} fill="#64748b">
              {formatCoord(gx)}
            </text>
          ))}
          {yTicks.map((gy) => (
            <text key={`ty-${gy}`} x={padLeft - 7} y={toSvgY(gy) + 3.5} textAnchor="end" fontSize={10} fill="#64748b">
              {formatCoord(gy)}
            </text>
          ))}

          {/* Clean Axis Labels Outside Plot Area (Never Overlaps Curves) */}
          <text x={padLeft + plotW / 2} y={H - 8} textAnchor="middle" fontSize={11.5} fontWeight={700} fill="#1e293b">
            {spec.x_label || 'x'}
          </text>
          <text x={originX} y={14} textAnchor="middle" fontSize={11.5} fontWeight={700} fill="#1e293b">
            {spec.y_label || 'y'}
          </text>

          {/* Compass Slots for 1D/2D Phase Arrows (Neutral '?' until clicked — ZERO hints!) */}
          {(spec.compass_slots || []).map((slot) => {
            const cx = toSvgX(slot.x);
            const cy = toSvgY(slot.y);
            const dir = regionArrows[slot.id];
            return (
              <g
                key={slot.id}
                data-testid={`compass-slot-${slot.id}`}
                onPointerDown={(e) => {
                  e.stopPropagation();
                  cycleCompassSlot(slot.id, slot.mode);
                }}
                className={disabled ? '' : 'cursor-pointer'}
              >
                {renderCompassVector(dir, cx, cy, arrowId)}
                {slot.label && (
                  <text
                    x={cx}
                    y={cy + 29}
                    textAnchor="middle"
                    fontSize={10}
                    fontWeight={700}
                    fill="#475569"
                    style={{ paintOrder: 'stroke', stroke: '#ffffff', strokeWidth: 3 }}
                  >
                    {slot.label}
                  </text>
                )}
              </g>
            );
          })}

          {/* Student Placed Points */}
          {points.map((pt) => {
            const cx = toSvgX(pt.x);
            const cy = toSvgY(pt.y);
            const nearRight = cx > W - padRight - 65;
            return (
              <g key={pt.id}>
                <circle
                  cx={cx}
                  cy={cy}
                  r={5.5}
                  fill={pt.style === 'open' ? '#ffffff' : pt.color}
                  stroke={pt.color}
                  strokeWidth={2.4}
                />
                <text
                  x={nearRight ? cx - 8 : cx + 8}
                  y={cy - 6}
                  textAnchor={nearRight ? 'end' : 'start'}
                  fontSize={10}
                  fontWeight={700}
                  fill="#0f172a"
                  style={{ paintOrder: 'stroke', stroke: '#ffffff', strokeWidth: 3 }}
                >
                  ({formatCoord(pt.x)}, {formatCoord(pt.y)})
                </text>
              </g>
            );
          })}
        </svg>
      </div>

      {/* Drawn Objects Tray (Manage / Delete without cluttering canvas) */}
      {(curves.length > 0 || polylines.length > 0 || points.length > 0 || polygons.length > 0) && (
        <div className="flex flex-wrap gap-1.5 p-2 bg-slate-50 border border-slate-200 rounded-xl text-xs">
          {curves.map((cv) => (
            <span key={cv.id} className="inline-flex items-center gap-1.5 px-2 py-1 bg-white border border-slate-200 rounded-md font-mono">
              <span className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: cv.color }} />
              {cv.expr}
              {!disabled && (
                <button type="button" onClick={() => handleRemoveCurve(cv.id)} className="text-slate-400 hover:text-red-600 font-bold cursor-pointer">
                  ×
                </button>
              )}
            </span>
          ))}
          {polylines.map((pl, i) => (
            <span key={pl.id} className="inline-flex items-center gap-1.5 px-2 py-1 bg-white border border-slate-200 rounded-md">
              <span className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: pl.color }} />
              Trazo #{i + 1} ({pl.vertices.length} vértices)
              {!disabled && (
                <button
                  type="button"
                  onClick={() => onChange({ ...value, builderPolylines: polylines.filter((p) => p.id !== pl.id) })}
                  className="text-slate-400 hover:text-red-600 font-bold cursor-pointer"
                >
                  ×
                </button>
              )}
            </span>
          ))}
          {polygons.map((pg, i) => (
            <span key={pg.id} className="inline-flex items-center gap-1.5 px-2 py-1 bg-white border border-slate-200 rounded-md">
              <span className="w-2.5 h-2.5 rounded-sm" style={{ backgroundColor: pg.color }} />
              Polígono #{i + 1} ({pg.vertices.length}v)
              {!disabled && (
                <button
                  type="button"
                  onClick={() => onChange({ ...value, builderPolygons: polygons.filter((p) => p.id !== pg.id) })}
                  className="text-slate-400 hover:text-red-600 font-bold cursor-pointer"
                >
                  ×
                </button>
              )}
            </span>
          ))}
          {points.length > 0 && (
            <span className="inline-flex items-center gap-1.5 px-2 py-1 bg-white border border-slate-200 rounded-md">
              ● {points.length} punto(s)
              {!disabled && (
                <button
                  type="button"
                  onClick={() => onChange({ ...value, builderPoints: [] })}
                  className="text-slate-400 hover:text-red-600 font-bold cursor-pointer"
                >
                  Limpiar
                </button>
              )}
            </span>
          )}
        </div>
      )}
    </div>
  );
};
