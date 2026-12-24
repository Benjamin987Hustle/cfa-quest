'use client';

import React, { useMemo } from 'react';
import katex from 'katex';

interface MathFormulaProps {
  latex: string;
  label?: string;
  displayMode?: boolean;
}

export const MathFormula: React.FC<MathFormulaProps> = ({
  latex,
  label,
  displayMode = true,
}) => {
  const html = useMemo(() => {
    try {
      return katex.renderToString(latex, {
        displayMode,
        throwOnError: false,
        strict: false,
      });
    } catch {
      return latex;
    }
  }, [latex, displayMode]);

  return (
    <div className="rounded-xl border border-finance-border bg-finance-bg/80 px-4 py-3">
      {label ? (
        <div className="mb-1.5 text-xs font-medium uppercase tracking-wider text-finance-muted">
          {label}
        </div>
      ) : null}
      <div
        className="overflow-x-auto text-center"
        dangerouslySetInnerHTML={{ __html: html }}
      />
    </div>
  );
};
