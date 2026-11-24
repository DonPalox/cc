import React, { useMemo, useState } from 'react';
import { useLanguage } from '../../i18n/LanguageContext';
import type { DensityMatrixData, SimulationResponse } from '../../types';

interface DensityMatrixHeatmapProps {
  ideal: DensityMatrixData | null;
  noisy: DensityMatrixData | null;
  noiseMetrics: SimulationResponse['noise_metrics'];
  numQubits: number;
}

type MatrixComponent = 'abs' | 're' | 'im';

function maxOffDiagonalAbs(dm: DensityMatrixData | null): number {
  if (!dm) return 0;
  let best = 0;
  for (let r = 0; r < dm.dim; r++) {
    for (let c = 0; c < dm.dim; c++) {
      if (r !== c) {
        best = Math.max(best, dm.abs[r][c]);
      }
    }
  }
  return best;
}

function cellBackground(val: number, mode: MatrixComponent): string {
  const clamp = Math.min(1, Math.abs(val) * 1.45);
  const pct = Math.round(clamp * 72);
  if (mode === 'abs') {
    return `color-mix(in srgb, var(--accent) ${pct}%, var(--surface))`;
  }
  if (val >= 0) {
    return `color-mix(in srgb, var(--accent) ${pct}%, var(--surface))`;
  }
  return `color-mix(in srgb, var(--rose) ${pct}%, var(--surface))`;
}

export const DensityMatrixHeatmap: React.FC<DensityMatrixHeatmapProps> = React.memo(({
  ideal,
  noisy,
  noiseMetrics,
  numQubits,
}) => {
  const { lang } = useLanguage();
  const [component, setComponent] = useState<MatrixComponent>('abs');
  const [selectedCell, setSelectedCell] = useState<{ r: number; c: number }>({ r: 0, c: 0 });

  const idealOff = useMemo(() => maxOffDiagonalAbs(ideal), [ideal]);
  const noisyOff = useMemo(() => maxOffDiagonalAbs(noisy), [noisy]);

  if (!ideal) {
    return (
      <div className="callout-box" style={{ marginTop: 0 }}>
        <strong>
          {lang === 'es'
            ? `Matriz de Densidad completa (2ⁿ × 2ⁿ) disponible para n ≤ 4 qubits`
            : `Full 2ⁿ × 2ⁿ Density Matrix available for n ≤ 4 qubits`}
        </strong>
        <p style={{ margin: '0.35rem 0 0', fontSize: '0.9rem' }}>
          {lang === 'es'
            ? `Este circuito tiene ${numQubits} qubits (${1 << numQubits}×${1 << numQubits} entradas). Reduce a ≤ 4 qubits (ej. Bell, GHZ, Grover, VQE o QAOA) para inspeccionar coherencias ρ_ij e interacción ideal vs. ruido Aer.`
            : `This circuit uses ${numQubits} qubits (${1 << numQubits}×${1 << numQubits} entries). Reduce to ≤ 4 qubits (e.g. Bell, GHZ, Grover, VQE, or QAOA) to visualize ρ_ij coherences and ideal vs. Aer noisy decay.`}
        </p>
      </div>
    );
  }

  const safeR = Math.min(selectedCell.r, ideal.dim - 1);
  const safeC = Math.min(selectedCell.c, ideal.dim - 1);
  const compact = ideal.dim > 4;

  const renderMatrix = (dm: DensityMatrixData, title: string, accentBorder?: string) => (
    <div
      className="dm-matrix-wrap"
      style={accentBorder ? { borderColor: accentBorder } : undefined}
    >
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.5rem', fontSize: '0.84rem' }}>
        <strong>{title}</strong>
        <span className="mini-tag" style={{ fontFamily: 'var(--font-mono)' }}>
          Tr(ρ²) = {dm.purity.toFixed(4)}
        </span>
      </div>

      <div
        style={{
          display: 'grid',
          gridTemplateColumns: `auto repeat(${dm.dim}, minmax(${compact ? '22px' : '48px'}, 1fr))`,
          gap: '2px',
          alignItems: 'center',
          fontFamily: 'var(--font-mono)',
          fontSize: compact ? '0.64rem' : '0.74rem',
        }}
      >
        <div />
        {dm.labels.map((lbl) => (
          <div
            key={`col-${lbl}`}
            style={{ textAlign: 'center', color: 'var(--text-muted)', padding: '2px 0' }}
          >
            |{lbl}⟩
          </div>
        ))}

        {dm.labels.map((rowLbl, r) => (
          <React.Fragment key={`row-${rowLbl}`}>
            <div style={{ color: 'var(--text-muted)', paddingRight: '4px', textAlign: 'right' }}>
              ⟨{rowLbl}|
            </div>
            {dm.labels.map((colLbl, c) => {
              const val = dm[component][r][c];
              const isSelected = safeR === r && safeC === c;
              const isOffDiag = r !== c && dm.abs[r][c] > 1e-3;
              return (
                <button
                  key={`${r}-${c}`}
                  type="button"
                  onMouseEnter={() => setSelectedCell({ r, c })}
                  onClick={() => setSelectedCell({ r, c })}
                  title={`⟨${rowLbl}|ρ|${colLbl}⟩ = ${dm.re[r][c].toFixed(3)} ${dm.im[r][c] >= 0 ? '+' : '−'} ${Math.abs(dm.im[r][c]).toFixed(3)}i`}
                  style={{
                    height: compact ? '24px' : '40px',
                    borderRadius: '4px',
                    border: isSelected
                      ? '2px solid var(--text)'
                      : isOffDiag
                        ? '1px dashed var(--accent)'
                        : '1px solid var(--border)',
                    background: cellBackground(val, component),
                    color: 'var(--text)',
                    fontSize: compact ? '0.6rem' : '0.72rem',
                    fontWeight: r === c || dm.abs[r][c] > 0.05 ? 700 : 400,
                    padding: 0,
                  }}
                >
                  {compact ? (dm.abs[r][c] > 0.08 ? val.toFixed(1) : '·') : val.toFixed(2)}
                </button>
              );
            })}
          </React.Fragment>
        ))}
      </div>
    </div>
  );

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
      {/* Metric Pills + Component Switcher */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem' }}>
        <div style={{ display: 'flex', gap: '0.4rem', flexWrap: 'wrap' }}>
          {(
            [
              { id: 'abs', label: '|ρ|' },
              { id: 're', label: 'Re(ρ)' },
              { id: 'im', label: 'Im(ρ)' },
            ] as const
          ).map((m) => (
            <button
              key={m.id}
              type="button"
              className="gate-btn"
              aria-pressed={component === m.id}
              onClick={() => setComponent(m.id)}
            >
              {m.label}
            </button>
          ))}
        </div>

        <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap', fontSize: '0.78rem' }}>
          <span className="badge-chip">
            {lang === 'es' ? 'Coherencia máx:' : 'Max coherence:'} {idealOff.toFixed(3)}
            {noisy ? ` → ${noisyOff.toFixed(3)}` : ''}
          </span>
          {noiseMetrics?.quantum_state_fidelity != null && (
            <span className="impact-pill">
              F(ρ_ideal, ρ_noisy) = {(noiseMetrics.quantum_state_fidelity * 100).toFixed(2)}%
            </span>
          )}
        </div>
      </div>

      {/* Heatmaps */}
      <div className="dm-compare-grid">
        {renderMatrix(ideal, lang === 'es' ? 'ρ Ideal (Estado Puro)' : 'Ideal ρ (Pure State)')}
        {noisy ? (
          renderMatrix(
            noisy,
            lang === 'es' ? 'ρ con Ruido Físico (Aer DensityMatrix)' : 'Noisy ρ (Aer DensityMatrix)',
            'color-mix(in srgb, var(--amber) 55%, var(--border))',
          )
        ) : (
          <div className="callout-box" style={{ margin: 0, alignSelf: 'stretch', display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
            <strong>
              {lang === 'es' ? 'Decoherencia en vivo desactivada' : 'Live Decoherence Comparison Off'}
            </strong>
            <p style={{ margin: '0.35rem 0 0', fontSize: '0.86rem' }}>
              {lang === 'es'
                ? 'Activa el modelo de ruido físico en el panel izquierdo y simula para comparar lado a lado cómo T₁/T₂ y la depolarización atenúan los elementos fuera de la diagonal |ρ_ij|.'
                : 'Enable the physical noise model on the left and simulate to compare side-by-side how T₁/T₂ relaxation and depolarizing gates damp off-diagonal coherences |ρ_ij|.'}
            </p>
          </div>
        )}
      </div>

      {/* Active Cell Readout */}
      <div
        style={{
          padding: '0.65rem 0.85rem',
          borderRadius: 'var(--radius-sm)',
          background: 'var(--surface-alt)',
          border: '1px solid var(--border)',
          fontFamily: 'var(--font-mono)',
          fontSize: '0.82rem',
          display: 'flex',
          flexWrap: 'wrap',
          justifyContent: 'space-between',
          gap: '0.5rem',
        }}
      >
        <span>
          <strong>
            ⟨{ideal.labels[safeR]}|ρ_ideal|{ideal.labels[safeC]}⟩ ={' '}
          </strong>
          {ideal.re[safeR][safeC].toFixed(4)} {ideal.im[safeR][safeC] >= 0 ? '+' : '−'}{' '}
          {Math.abs(ideal.im[safeR][safeC]).toFixed(4)}i (|·| = {ideal.abs[safeR][safeC].toFixed(4)})
        </span>
        {noisy && (
          <span style={{ color: 'var(--amber)' }}>
            <strong>Noisy: </strong>
            {noisy.re[safeR][safeC].toFixed(4)} {noisy.im[safeR][safeC] >= 0 ? '+' : '−'}{' '}
            {Math.abs(noisy.im[safeR][safeC]).toFixed(4)}i (|·| = {noisy.abs[safeR][safeC].toFixed(4)})
          </span>
        )}
      </div>
    </div>
  );
});
