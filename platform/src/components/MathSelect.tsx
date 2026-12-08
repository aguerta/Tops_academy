import React, { useEffect, useRef, useState } from 'react';
import { Check, ChevronDown } from 'lucide-react';
import { MathText } from './MathText';

export interface MathSelectOption {
  value: string;
  label: string;
  prefix?: string;
}

interface MathSelectProps {
  id?: string;
  testId?: string;
  ariaLabel?: string;
  value: string;
  placeholder: string;
  disabled?: boolean;
  options: MathSelectOption[];
  onChange: (value: string) => void;
  className?: string;
}

export const MathSelect: React.FC<MathSelectProps> = ({
  id,
  testId,
  ariaLabel,
  value,
  placeholder,
  disabled = false,
  options,
  onChange,
  className = '',
}) => {
  const [open, setOpen] = useState(false);
  const containerRef = useRef<HTMLDivElement>(null);

  const selected = options.find((opt) => opt.value === value);

  useEffect(() => {
    if (!open) return;

    const handlePointerDown = (e: MouseEvent) => {
      if (containerRef.current && !containerRef.current.contains(e.target as Node)) {
        setOpen(false);
      }
    };

    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        setOpen(false);
      }
    };

    document.addEventListener('mousedown', handlePointerDown);
    document.addEventListener('keydown', handleKeyDown);
    return () => {
      document.removeEventListener('mousedown', handlePointerDown);
      document.removeEventListener('keydown', handleKeyDown);
    };
  }, [open]);

  const handleSelect = (nextValue: string) => {
    setOpen(false);
    onChange(nextValue);
  };

  return (
    <div
      ref={containerRef}
      className={`relative ${className}`}
      onClick={(e) => e.stopPropagation()}
    >
      <button
        id={id}
        type="button"
        data-testid={testId}
        aria-label={ariaLabel}
        aria-haspopup="listbox"
        aria-expanded={open}
        disabled={disabled}
        onClick={() => !disabled && setOpen((prev) => !prev)}
        className="w-full flex items-center justify-between gap-2 text-left text-xs sm:text-sm px-2.5 py-1.5 rounded border border-slate-300 bg-white text-slate-800 outline-none focus:border-ka-blue focus:ring-2 focus:ring-blue-100 disabled:bg-slate-50 disabled:text-slate-500 disabled:cursor-not-allowed cursor-pointer"
      >
        <span className="min-w-0 flex-1 flex items-baseline gap-1.5 leading-snug">
          {selected ? (
            <>
              {selected.prefix && (
                <span className="font-bold text-slate-700 shrink-0">{selected.prefix}</span>
              )}
              <span className="min-w-0 flex-1">
                <MathText text={selected.label} inline />
              </span>
            </>
          ) : (
            <span className="text-slate-500 truncate">{placeholder}</span>
          )}
        </span>
        <ChevronDown
          className={`w-4 h-4 text-slate-500 shrink-0 transition-transform ${
            open ? 'rotate-180' : ''
          }`}
          aria-hidden="true"
        />
      </button>

      {open && !disabled && (
        <div
          role="listbox"
          aria-label={ariaLabel || placeholder}
          className="absolute left-0 right-0 z-30 mt-1 max-h-64 overflow-y-auto rounded-lg border border-slate-200 bg-white shadow-lg py-1"
        >
          <button
            type="button"
            role="option"
            aria-selected={value === ''}
            onClick={() => handleSelect('')}
            className={`w-full text-left px-3 py-2 text-xs sm:text-sm flex items-center gap-2 transition-colors cursor-pointer ${
              value === ''
                ? 'bg-blue-50 text-ka-blue font-semibold'
                : 'text-slate-500 hover:bg-slate-50'
            }`}
          >
            <span className="w-4 shrink-0 flex items-center justify-center">
              {value === '' && <Check className="w-3.5 h-3.5" aria-hidden="true" />}
            </span>
            <span>{placeholder}</span>
          </button>

          {options.map((opt) => {
            const isSelected = opt.value === value;
            return (
              <button
                key={opt.value}
                type="button"
                role="option"
                aria-selected={isSelected}
                onClick={() => handleSelect(opt.value)}
                className={`w-full text-left px-3 py-2 text-xs sm:text-sm flex items-start gap-2 transition-colors cursor-pointer ${
                  isSelected
                    ? 'bg-blue-50 text-ka-blue font-medium'
                    : 'text-slate-800 hover:bg-slate-50'
                }`}
              >
                <span className="w-4 shrink-0 flex items-center justify-center mt-0.5">
                  {isSelected && <Check className="w-3.5 h-3.5" aria-hidden="true" />}
                </span>
                <span className="min-w-0 flex-1 flex items-baseline gap-1.5 leading-snug">
                  {opt.prefix && (
                    <span className="font-bold shrink-0">{opt.prefix}</span>
                  )}
                  <span className="min-w-0 flex-1">
                    <MathText text={opt.label} inline />
                  </span>
                </span>
              </button>
            );
          })}
        </div>
      )}
    </div>
  );
};
