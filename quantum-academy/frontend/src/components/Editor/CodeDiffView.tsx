import React, { useMemo } from 'react';
import { useLanguage } from '../../i18n/LanguageContext';

interface CodeDiffViewProps {
  currentCode: string;
  referenceCode: string;
  headerLabel?: string;
}

interface DiffLine {
  kind: 'ctx' | 'add' | 'del';
  oldLine: number | null;
  newLine: number | null;
  text: string;
}

function computeLineDiff(leftText: string, rightText: string): DiffLine[] {
  const a = leftText.replace(/\r\n/g, '\n').split('\n');
  const b = rightText.replace(/\r\n/g, '\n').split('\n');
  const m = a.length;
  const n = b.length;

  // Standard DP LCS table (bounded cleanly to typical script sizes)
  const dp: number[][] = Array.from({ length: m + 1 }, () => Array<number>(n + 1).fill(0));
  for (let i = m - 1; i >= 0; i--) {
    for (let j = n - 1; j >= 0; j--) {
      dp[i][j] = a[i] === b[j] ? dp[i + 1][j + 1] + 1 : Math.max(dp[i + 1][j], dp[i][j + 1]);
    }
  }

  const out: DiffLine[] = [];
  let i = 0;
  let j = 0;
  while (i < m && j < n) {
    if (a[i] === b[j]) {
      out.push({ kind: 'ctx', oldLine: i + 1, newLine: j + 1, text: a[i] });
      i++;
      j++;
    } else if (dp[i + 1][j] >= dp[i][j + 1]) {
      out.push({ kind: 'del', oldLine: i + 1, newLine: null, text: a[i] });
      i++;
    } else {
      out.push({ kind: 'add', oldLine: null, newLine: j + 1, text: b[j] });
      j++;
    }
  }
  while (i < m) {
    out.push({ kind: 'del', oldLine: i + 1, newLine: null, text: a[i] });
    i++;
  }
  while (j < n) {
    out.push({ kind: 'add', oldLine: null, newLine: j + 1, text: b[j] });
    j++;
  }
  return out;
}

export const CodeDiffView: React.FC<CodeDiffViewProps> = ({
  currentCode,
  referenceCode,
  headerLabel,
}) => {
  const { lang } = useLanguage();
  const lines = useMemo(
    () => computeLineDiff(currentCode, referenceCode),
    [currentCode, referenceCode],
  );

  const addedCount = lines.filter((l) => l.kind === 'add').length;
  const removedCount = lines.filter((l) => l.kind === 'del').length;

  return (
    <div className="diff-container">
      <div className="diff-header">
        <span style={{ fontWeight: 700, fontSize: '0.82rem' }}>
          {headerLabel ||
            (lang === 'es' ? 'Tu código (−) vs. Referencia (+)' : 'Your code (−) vs. Reference (+)')}
        </span>
        <div style={{ display: 'flex', gap: '0.4rem' }}>
          <span className="mini-tag" style={{ color: 'var(--emerald)', borderColor: 'var(--emerald)' }}>
            +{addedCount}
          </span>
          <span className="mini-tag" style={{ color: 'var(--rose)', borderColor: 'var(--rose)' }}>
            -{removedCount}
          </span>
        </div>
      </div>
      <div className="diff-scroll" role="region" aria-label={lang === 'es' ? 'Comparación de código' : 'Code diff view'}>
        {lines.map((row, idx) => {
          const marker = row.kind === 'add' ? '+' : row.kind === 'del' ? '-' : ' ';
          const rowClass =
            row.kind === 'add'
              ? 'diff-line diff-line-add'
              : row.kind === 'del'
                ? 'diff-line diff-line-del'
                : 'diff-line';
          return (
            <div key={idx} className={rowClass}>
              <span className="diff-gutter">{row.oldLine ?? ''}</span>
              <span className="diff-gutter">{row.newLine ?? ''}</span>
              <span className="diff-marker" aria-hidden="true">{marker}</span>
              <span className="diff-text">
                {row.kind !== 'ctx' && <span className="visually-hidden">{row.kind === 'add' ? 'Added: ' : 'Removed: '}</span>}
                {row.text || ' '}
              </span>
            </div>
          );
        })}
      </div>
    </div>
  );
};
