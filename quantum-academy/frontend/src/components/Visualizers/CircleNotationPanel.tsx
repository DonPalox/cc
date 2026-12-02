import React from 'react';
import { useLanguage } from '../../i18n/LanguageContext';
import type { StateAmplitude } from '../../types';

interface CircleNotationPanelProps {
  statevector: StateAmplitude[];
  stepLabel?: string;
}

function phaseToHue(rad: number): number {
  const deg = (rad * 180) / Math.PI;
  return ((deg % 360) + 360) % 360;
}

function formatPhaseLabel(rad: number, prob: number): string {
  if (prob < 1e-5) return '-';
  const deg = Math.round((rad * 180) / Math.PI);
  if (Math.abs(deg) <= 2) return '0° (+1)';
  if (Math.abs(Math.abs(deg) - 180) <= 2) return '180° (−1)';
  if (Math.abs(deg - 90) <= 2) return '+90° (+i)';
  if (Math.abs(deg + 90) <= 2) return '−90° (−i)';
  return `${deg > 0 ? '+' : ''}${deg}°`;
}

export const CircleNotationPanel: React.FC<CircleNotationPanelProps> = React.memo(({
  statevector,
  stepLabel,
}) => {
  const { lang } = useLanguage();

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '0.65rem' }}>
      <div
        style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          flexWrap: 'wrap',
          gap: '0.5rem',
          fontSize: '0.8rem',
          color: 'var(--text-muted)',
        }}
      >
        <span>
          {lang === 'es'
            ? 'Notación de Círculos (Johnston / Qiskit): el área rellena es la probabilidad |cₓ|² y la aguja del reloj indica la fase compleja φ.'
            : 'Circle Notation (Johnston / Qiskit): filled disk area shows probability |cₓ|² and the clock hand points along complex phase φ.'}
        </span>
        {stepLabel && (
          <span className="badge-chip" style={{ fontFamily: 'var(--font-mono)' }}>
            {stepLabel}
          </span>
        )}
      </div>

      {/* Phase Legend */}
      <div
        style={{
          display: 'flex',
          flexWrap: 'wrap',
          gap: '0.75rem',
          fontSize: '0.75rem',
          fontFamily: 'var(--font-mono)',
          color: 'var(--text-muted)',
        }}
      >
        <span>↑ 0° (+1)</span>
        <span>→ +90° (+i)</span>
        <span>↓ 180° (−1)</span>
        <span>← −90° (−i)</span>
      </div>

      <div className="circle-notation-grid">
        {statevector.map((amp) => {
          const rMax = 24;
          const mag = Math.sqrt(Math.max(0, Math.min(1, amp.prob)));
          const rFill = mag * rMax;
          const hue = phaseToHue(amp.phase_rad);
          const color = `hsl(${hue.toFixed(0)}, 82%, 56%)`;
          // 12 o'clock = 0 rad, clockwise for +phase
          const handX = 30 + rMax * Math.sin(amp.phase_rad);
          const handY = 30 - rMax * Math.cos(amp.phase_rad);

          return (
            <div key={amp.bitstring} className="circle-ket-card">
              <div style={{ fontFamily: 'var(--font-mono)', fontWeight: 700, fontSize: '0.84rem' }}>
                |{amp.bitstring}⟩
              </div>
              <svg width={60} height={60} viewBox="0 0 60 60" aria-label={`|${amp.bitstring}⟩`}>
                <circle
                  cx={30}
                  cy={30}
                  r={rMax}
                  fill="none"
                  stroke="var(--border-strong)"
                  strokeWidth="1.5"
                />
                {rFill > 0.4 && (
                  <circle
                    cx={30}
                    cy={30}
                    r={rFill}
                    fill={color}
                    fillOpacity={0.38}
                    stroke={color}
                    strokeWidth="1.5"
                  />
                )}
                {amp.prob > 1e-5 && (
                  <>
                    <line
                      x1={30}
                      y1={30}
                      x2={handX}
                      y2={handY}
                      stroke={color}
                      strokeWidth="2.4"
                      strokeLinecap="round"
                    />
                    <circle cx={handX} cy={handY} r={2.6} fill={color} />
                  </>
                )}
              </svg>
              <div style={{ fontFamily: 'var(--font-mono)', fontSize: '0.78rem', fontWeight: 600 }}>
                {(amp.prob * 100).toFixed(1)}%
              </div>
              <div
                style={{
                  fontFamily: 'var(--font-mono)',
                  fontSize: '0.72rem',
                  color: 'var(--text-muted)',
                }}
              >
                {formatPhaseLabel(amp.phase_rad, amp.prob)}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
});
