import React, { useMemo } from 'react';
import { AdversarialBreakSpec } from '../types';
import { evaluateAdversarialReadouts } from '../services/symbolicValidator';
import { MathText } from './MathText';

const GREEK_WORDS = new Set([
  'alpha', 'beta', 'gamma', 'delta', 'epsilon', 'zeta', 'eta', 'theta',
  'iota', 'kappa', 'lambda', 'mu', 'nu', 'xi', 'pi', 'rho', 'sigma',
  'tau', 'upsilon', 'phi', 'chi', 'psi', 'omega',
  'Gamma', 'Delta', 'Theta', 'Lambda', 'Xi', 'Pi', 'Sigma', 'Phi', 'Psi', 'Omega',
]);

const MATH_OPERATORS = new Set(['+', '-', '*', '/', '=', '|', '<', '>', '≤', '≥', '≠']);

function convertMathFragmentToLatex(expr: string): string {
  let out = expr;

  // F_xdot -> F_{\dot{x}} (must wrap in braces for KaTeX subscript)
  out = out.replace(/_([a-zA-Z])dot\b/g, '_{\\dot{$1}}');
  // k_dot -> \dot{k}, p_dot -> \dot{p} (must run before general multi-char subscript)
  out = out.replace(/([a-zA-Z])_dot\b/g, '\\dot{$1}');
  // F_{xdot,xdot} -> F_{\dot{x},\dot{x}}
  out = out.replace(/([a-zA-Z])dot\b/g, '\\dot{$1}');
  // Multi-character subscripts without braces: R_XY -> R_{XY}, x_next -> x_{next}
  out = out.replace(/_([a-zA-Z0-9]{2,})/g, '_{$1}');
  // Derivatives & simple differentials: d/dt -> \frac{d}{dt}, dk/dt -> \frac{dk}{dt}, dC/C -> \frac{dC}{C}
  out = out.replace(/\bd\/d([a-zA-Z])\b/g, '\\frac{d}{d$1}');
  out = out.replace(/\bd([a-zA-Z])\/d([a-zA-Z])\b/g, '\\frac{d$1}{d$2}');
  out = out.replace(/\bd([a-zA-Z])\/\1\b/g, '\\frac{d$1}{$1}');
  // Greek letter names
  out = out.replace(
    /\b(alpha|beta|gamma|delta|epsilon|zeta|eta|theta|iota|kappa|lambda|mu|nu|xi|pi|rho|sigma|tau|upsilon|phi|chi|psi|omega|Gamma|Delta|Theta|Lambda|Xi|Pi|Sigma|Phi|Psi|Omega)\b/g,
    '\\$1'
  );
  // Common operators
  out = out.replace(/\bVar\(/g, '\\operatorname{Var}(');
  out = out.replace(/\s*\*\s*/g, ' \\cdot ');

  return out;
}

function isMathToken(token: string): boolean {
  if (MATH_OPERATORS.has(token)) return true;
  if (/[_^*/=|<>[\]()]/.test(token)) {
    // Exclude pure parenthetical prose like "(%)"
    if (/^\([^a-zA-Z0-9]+\)$/.test(token)) return false;
    return true;
  }
  if (GREEK_WORDS.has(token)) return true;
  if (/^[a-zA-Z0-9]$/.test(token)) return true;
  return false;
}

/**
 * Formats computed readout labels so that un-delimited math expressions
 * (e.g. "F_x - d/dt(F_xdot)", "R_X(t,t) = x - a^2", "k_dot") render as KaTeX
 * equations via MathText, while preserving existing $...$ delimiters and prose.
 */
export function formatReadoutLabel(label: string): string {
  const trimmed = (label || '').trim();
  if (!trimmed || trimmed.includes('$')) return label;

  const hasMathCue =
    /[_^*/=|<>[\]()]/.test(trimmed) ||
    /\b(alpha|beta|gamma|delta|theta|lambda|mu|rho|sigma|tau|phi|psi|omega|Gamma|Delta|Theta|Lambda|Sigma|Phi|Psi|Omega)\b/.test(
      trimmed
    );
  if (!hasMathCue) return label;

  const tokens = trimmed.split(/\s+/);
  const segments: Array<{ isMath: boolean; tokens: string[] }> = [];

  for (const tok of tokens) {
    const math = isMathToken(tok);
    const prev = segments[segments.length - 1];
    if (prev && prev.isMath === math) {
      prev.tokens.push(tok);
    } else {
      segments.push({ isMath: math, tokens: [tok] });
    }
  }

  return segments
    .map((seg) => {
      const joined = seg.tokens.join(' ');
      return seg.isMath ? `$${convertMathFragmentToLatex(joined)}$` : joined;
    })
    .join(' ');
}

export interface AdversarialAnswerState {
  selectedStepId: string | null;
  selectedReasonId: string | null;
  witnessValues: Record<string, string>;
}

interface AdversarialArenaProps {
  spec: AdversarialBreakSpec;
  value: AdversarialAnswerState;
  disabled?: boolean;
  onChange: (next: AdversarialAnswerState) => void;
}

export const AdversarialArena: React.FC<AdversarialArenaProps> = ({
  spec,
  value,
  disabled = false,
  onChange,
}) => {
  if (spec.mode === 'find_fallacy') {
    const steps = spec.steps || [];
    const reasons = spec.reason_options || [];

    return (
      <div data-testid="adversarial-arena-root" className="space-y-4">
        {spec.prompt && (
          <div className="text-xs sm:text-sm font-semibold text-ka-text-secondary">
            <MathText text={spec.prompt} inline />
          </div>
        )}

        <div className="space-y-2" role="radiogroup" aria-label="Pasos de la derivación">
          {steps.map((st, idx) => {
            const selected = value.selectedStepId === st.id;
            return (
              <button
                key={st.id}
                type="button"
                disabled={disabled}
                role="radio"
                aria-checked={selected}
                data-testid={`adv-step-${st.id}`}
                onClick={() =>
                  onChange({
                    ...value,
                    selectedStepId: selected ? null : st.id,
                  })
                }
                className={`w-full text-left p-3 rounded-lg border-2 transition-all flex items-start gap-3 cursor-pointer disabled:cursor-not-allowed ${
                  selected
                    ? 'border-ka-blue bg-blue-50/70 shadow-xs'
                    : 'border-slate-200 bg-white hover:border-slate-300'
                }`}
              >
                <span
                  className={`px-2 py-0.5 rounded text-xs font-bold shrink-0 mt-0.5 ${
                    selected ? 'bg-ka-blue text-white' : 'bg-slate-100 text-slate-700'
                  }`}
                >
                  {st.label || `Paso ${idx + 1}`}
                </span>
                <div className="text-sm text-ka-text-primary leading-relaxed min-w-0 flex-1">
                  <MathText text={st.content} inline />
                </div>
              </button>
            );
          })}
        </div>

        {reasons.length > 0 && (
          <div className="space-y-2 pt-2 border-t border-slate-200">
            <div className="text-xs font-bold text-slate-600 uppercase tracking-wider">
              Justifica por qué ese paso falla:
            </div>
            <div className="space-y-1.5" role="radiogroup" aria-label="Razón de la falacia">
              {reasons.map((r) => {
                const selected = value.selectedReasonId === r.id;
                return (
                  <button
                    key={r.id}
                    type="button"
                    disabled={disabled}
                    role="radio"
                    aria-checked={selected}
                    data-testid={`adv-reason-${r.id}`}
                    onClick={() =>
                      onChange({
                        ...value,
                        selectedReasonId: selected ? null : r.id,
                      })
                    }
                    className={`w-full text-left p-2.5 rounded-lg border transition-all text-xs sm:text-sm cursor-pointer disabled:cursor-not-allowed ${
                      selected
                        ? 'border-ka-blue bg-blue-50/70 text-ka-text-primary font-medium'
                        : 'border-slate-200 bg-slate-50 hover:bg-slate-100 text-slate-700'
                    }`}
                  >
                    <MathText text={r.content} inline />
                  </button>
                );
              })}
            </div>
          </div>
        )}
      </div>
    );
  }

  // mode === 'counterexample'
  const inputs = spec.inputs || [];
  const readouts = useMemo(
    () => evaluateAdversarialReadouts(spec.computed_readouts, value.witnessValues),
    [spec.computed_readouts, value.witnessValues]
  );

  return (
    <div data-testid="adversarial-arena-root" className="space-y-4 max-w-2xl">
      {spec.prompt && (
        <div className="text-xs sm:text-sm font-semibold text-ka-text-secondary">
          <MathText text={spec.prompt} inline />
        </div>
      )}

      <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
        {inputs.map((inp) => {
          const iid = inp.id || inp.name || '';
          const val = value.witnessValues[iid] ?? '';
          return (
            <div
              key={iid}
              className="p-3 rounded-lg border border-slate-200 bg-white space-y-1.5"
            >
              <label
                htmlFor={`adv-input-${iid}`}
                className="block text-xs font-bold text-slate-700"
              >
                <MathText text={formatReadoutLabel(inp.label || iid)} inline />
                {(inp.min !== undefined || inp.max !== undefined) && (
                  <span className="ml-1.5 font-normal text-slate-500">
                    [{inp.min ?? '-∞'}, {inp.max ?? '+∞'}]
                    {inp.type === 'integer' ? ' (entero)' : ''}
                  </span>
                )}
              </label>
              <input
                id={`adv-input-${iid}`}
                data-testid={`adv-input-${iid}`}
                type="text"
                inputMode="decimal"
                disabled={disabled}
                value={val}
                placeholder={inp.placeholder || 'Valor numérico'}
                onChange={(e) =>
                  onChange({
                    ...value,
                    witnessValues: { ...value.witnessValues, [iid]: e.target.value },
                  })
                }
                className="w-full p-2 text-sm font-mono border border-slate-300 rounded outline-none focus:border-ka-blue focus:ring-2 focus:ring-blue-100"
              />
            </div>
          );
        })}
      </div>

      {readouts.length > 0 && (
        <div
          data-testid="adv-computed-readouts"
          className="p-3 rounded-lg border border-slate-200 bg-slate-50 space-y-2"
        >
          <div className="text-[11px] font-bold uppercase tracking-wider text-slate-600">
            Lectura computada en vivo
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
            {readouts.map((ro, idx) => (
              <div
                key={ro.id}
                data-testid={`adv-readout-${idx}`}
                className="flex items-center justify-between gap-3 px-3 py-2 rounded bg-white border border-slate-200 text-sm"
              >
                <span className="font-semibold text-slate-700 min-w-0 leading-normal">
                  <MathText text={formatReadoutLabel(ro.label)} inline />
                </span>
                <span className="font-mono font-bold text-ka-blue shrink-0">
                  {ro.formatted}
                  {ro.unit ? ` ${ro.unit}` : ''}
                </span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};
