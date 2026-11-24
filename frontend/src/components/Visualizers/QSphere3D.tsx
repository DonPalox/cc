import React, { useMemo, useRef, useState } from 'react';
import { useLanguage } from '../../i18n/LanguageContext';
import type { StateAmplitude } from '../../types';

interface QSphere3DProps {
  amplitudes: StateAmplitude[];
  numQubits: number;
}

function hammingWeight(bitstring: string): number {
  let w = 0;
  for (let i = 0; i < bitstring.length; i++) {
    if (bitstring[i] === '1') w++;
  }
  return w;
}

function phaseHue(phaseRad: number): string {
  const deg = (((phaseRad / (2 * Math.PI)) * 360) % 360 + 360) % 360;
  return `hsl(${deg.toFixed(0)}, 84%, 56%)`;
}

export const QSphere3D: React.FC<QSphere3DProps> = React.memo(({ amplitudes, numQubits }) => {
  const { lang, t } = useLanguage();
  const [yaw, setYaw] = useState<number>(0.55);
  const [pitch, setPitch] = useState<number>(0.36);
  const [hoveredBitstring, setHoveredBitstring] = useState<string | null>(null);
  const dragRef = useRef<{ x: number; y: number } | null>(null);

  const R = 112;
  const cx = 165;
  const cy = 160;

  const project = (bx: number, by: number, bz: number) => {
    const x1 = bx * Math.cos(yaw) - by * Math.sin(yaw);
    const y1 = bx * Math.sin(yaw) + by * Math.cos(yaw);
    const z1 = bz;
    const y2 = y1 * Math.cos(pitch) - z1 * Math.sin(pitch);
    const z2 = y1 * Math.sin(pitch) + z1 * Math.cos(pitch);
    return { sx: cx + x1 * R, sy: cy - z2 * R, depth: y2 };
  };

  // Group all basis states by Hamming weight w = 0..n
  const latitudeNodes = useMemo(() => {
    const groups = new Map<number, StateAmplitude[]>();
    for (let w = 0; w <= numQubits; w++) {
      groups.set(w, []);
    }
    for (const amp of amplitudes) {
      const w = hammingWeight(amp.bitstring);
      groups.get(w)?.push(amp);
    }

    const nodes: {
      amp: StateAmplitude;
      w: number;
      sx: number;
      sy: number;
      depth: number;
      color: string;
      radius: number;
    }[] = [];

    for (let w = 0; w <= numQubits; w++) {
      const list = groups.get(w) || [];
      const theta = numQubits > 0 ? (w / numQubits) * Math.PI : 0;
      const z = Math.cos(theta);
      const rLat = Math.sin(theta);

      list.forEach((amp, i) => {
        if (amp.prob <= 1e-4) return;
        const phi = list.length <= 1 ? 0 : (2 * Math.PI * i) / list.length + w * 0.42;
        const x = rLat * Math.cos(phi);
        const y = rLat * Math.sin(phi);
        const pt = project(x, y, z);
        nodes.push({
          amp,
          w,
          sx: pt.sx,
          sy: pt.sy,
          depth: pt.depth,
          color: phaseHue(amp.phase_rad),
          radius: 4.5 + 13.5 * Math.sqrt(amp.prob),
        });
      });
    }

    return nodes.sort((a, b) => a.depth - b.depth);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [amplitudes, numQubits, yaw, pitch]);

  const latitudeRings = useMemo(() => {
    const rings: { w: number; points: string }[] = [];
    for (let w = 1; w < numQubits; w++) {
      const theta = (w / numQubits) * Math.PI;
      const z = Math.cos(theta);
      const rLat = Math.sin(theta);
      const pts: string[] = [];
      for (let i = 0; i <= 40; i++) {
        const phi = (i / 40) * Math.PI * 2;
        const p = project(rLat * Math.cos(phi), rLat * Math.sin(phi), z);
        pts.push(`${p.sx.toFixed(1)},${p.sy.toFixed(1)}`);
      }
      rings.push({ w, points: pts.join(' ') });
    }
    return rings;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [numQubits, yaw, pitch]);

  const activeNode =
    latitudeNodes.find((n) => n.amp.bitstring === hoveredBitstring) ||
    [...latitudeNodes].sort((a, b) => b.amp.prob - a.amp.prob)[0] ||
    null;

  const northPole = project(0, 0, 1.15);
  const southPole = project(0, 0, -1.15);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
      <div className="lab-grid-2">
        <div
          className="bloch-canvas-wrap"
          role="application"
          tabIndex={0}
          aria-label={t('qsphereCanvasAria')}
          aria-describedby="qsphere-kbd-hint"
          style={{ cursor: 'grab', userSelect: 'none', touchAction: 'none' }}
          onKeyDown={(e) => {
            if (e.key === 'ArrowLeft') {
              e.preventDefault();
              setYaw((y) => y - 0.15);
            } else if (e.key === 'ArrowRight') {
              e.preventDefault();
              setYaw((y) => y + 0.15);
            } else if (e.key === 'ArrowUp') {
              e.preventDefault();
              setPitch((p) => Math.max(-1.2, Math.min(1.2, p + 0.15)));
            } else if (e.key === 'ArrowDown') {
              e.preventDefault();
              setPitch((p) => Math.max(-1.2, Math.min(1.2, p - 0.15)));
            } else if (e.key === 'Home' || e.key === '0') {
              e.preventDefault();
              setYaw(0.55);
              setPitch(0.36);
            } else if ((e.key === '[' || e.key === ']') && latitudeNodes.length > 0) {
              e.preventDefault();
              const curIdx = latitudeNodes.findIndex(
                (n) => n.amp.bitstring === activeNode?.amp.bitstring,
              );
              const delta = e.key === ']' ? 1 : -1;
              const nextIdx =
                ((curIdx === -1 ? 0 : curIdx) + delta + latitudeNodes.length) %
                latitudeNodes.length;
              setHoveredBitstring(latitudeNodes[nextIdx].amp.bitstring);
            }
          }}
          onPointerDown={(e) => {
            dragRef.current = { x: e.clientX, y: e.clientY };
            (e.currentTarget as HTMLElement).setPointerCapture(e.pointerId);
          }}
          onPointerMove={(e) => {
            if (!dragRef.current) return;
            const dx = e.clientX - dragRef.current.x;
            const dy = e.clientY - dragRef.current.y;
            dragRef.current = { x: e.clientX, y: e.clientY };
            setYaw((y) => y + dx * 0.012);
            setPitch((p) => Math.max(-1.2, Math.min(1.2, p + dy * 0.012)));
          }}
          onPointerUp={() => {
            dragRef.current = null;
          }}
          onPointerCancel={() => {
            dragRef.current = null;
          }}
          onLostPointerCapture={() => {
            dragRef.current = null;
          }}
        >
          <svg
            width="330"
            height="320"
            viewBox="0 0 330 320"
            role="img"
            aria-label={t('qsphereCanvasAria')}
          >
            <circle cx={cx} cy={cy} r={R} fill="none" stroke="currentColor" strokeOpacity="0.22" strokeWidth="1.4" />
            {latitudeRings.map((ring) => (
              <polyline
                key={`lat-${ring.w}`}
                points={ring.points}
                fill="none"
                stroke="currentColor"
                strokeOpacity="0.2"
                strokeDasharray="3 4"
              />
            ))}

            <text
              x={northPole.sx}
              y={northPole.sy}
              textAnchor="middle"
              dominantBaseline="middle"
              fontSize="10.5"
              fill="var(--text-muted)"
              fontFamily="var(--font-mono)"
            >
              |{'0'.repeat(numQubits)}⟩ (w=0)
            </text>
            <text
              x={southPole.sx}
              y={southPole.sy}
              textAnchor="middle"
              dominantBaseline="middle"
              fontSize="10.5"
              fill="var(--text-muted)"
              fontFamily="var(--font-mono)"
            >
              |{'1'.repeat(numQubits)}⟩ (w={numQubits})
            </text>

            <circle cx={cx} cy={cy} r="3.5" fill="var(--text-muted)" />

            {latitudeNodes.map((n) => {
              const isSelected = activeNode?.amp.bitstring === n.amp.bitstring;
              return (
                <g
                  key={n.amp.bitstring}
                  style={{ cursor: 'pointer' }}
                  onMouseEnter={() => setHoveredBitstring(n.amp.bitstring)}
                  onClick={() => setHoveredBitstring(n.amp.bitstring)}
                >
                  <line
                    x1={cx}
                    y1={cy}
                    x2={n.sx}
                    y2={n.sy}
                    stroke={n.color}
                    strokeWidth={isSelected ? 3.2 : 2.2}
                    strokeOpacity={0.85}
                  />
                  <circle
                    cx={n.sx}
                    cy={n.sy}
                    r={n.radius}
                    fill={n.color}
                    stroke={isSelected ? 'var(--text)' : 'var(--surface)'}
                    strokeWidth={isSelected ? 2.4 : 1.4}
                  />
                  {(n.amp.prob >= 0.04 || isSelected) && (
                    <text
                      x={n.sx}
                      y={n.sy - n.radius - 6}
                      textAnchor="middle"
                      fill="var(--text)"
                      fontSize="10"
                      fontWeight="700"
                      fontFamily="var(--font-mono)"
                    >
                      |{n.amp.bitstring}⟩
                    </text>
                  )}
                </g>
              );
            })}
          </svg>
        </div>

        {/* Phase Legend & Selected Basis Telemetry */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
          <div
            style={{
              padding: '0.85rem',
              borderRadius: 'var(--radius-sm)',
              background: 'var(--surface-alt)',
              border: '1px solid var(--border)',
              fontSize: '0.85rem',
            }}
          >
            <strong style={{ display: 'block', marginBottom: '0.4rem' }}>
              {lang === 'es' ? 'Lectura Q-Sphere Multi-Qubit' : 'Multi-Qubit Q-Sphere Guide'}
            </strong>
            <p id="qsphere-kbd-hint" style={{ margin: '0 0 0.5rem', color: 'var(--text-muted)', fontSize: '0.82rem' }}>
              {t('qsphereKeyboardHint')}
            </p>
            {/* Phase color wheel bar */}
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', fontSize: '0.76rem', fontFamily: 'var(--font-mono)' }}>
              <span>0</span>
              <div
                style={{
                  flex: 1,
                  height: '10px',
                  borderRadius: '999px',
                  background:
                    'linear-gradient(90deg, hsl(0,84%,56%), hsl(90,84%,56%), hsl(180,84%,56%), hsl(270,84%,56%), hsl(360,84%,56%))',
                }}
              />
              <span>2π</span>
            </div>
          </div>

          {latitudeNodes.length > 0 && (
            <div
              role="group"
              aria-label={lang === 'es' ? 'Estados base visibles' : 'Visible basis states'}
              style={{ display: 'flex', flexWrap: 'wrap', gap: '0.35rem' }}
            >
              {latitudeNodes.map((n) => {
                const selected = activeNode?.amp.bitstring === n.amp.bitstring;
                return (
                  <button
                    key={`btn-${n.amp.bitstring}`}
                    type="button"
                    className={selected ? 'badge-chip' : 'mini-tag'}
                    aria-pressed={selected}
                    style={{
                      fontFamily: 'var(--font-mono)',
                      borderColor: selected ? 'var(--accent)' : undefined,
                      color: selected ? 'var(--accent)' : undefined,
                    }}
                    onClick={() => setHoveredBitstring(n.amp.bitstring)}
                  >
                    |{n.amp.bitstring}⟩
                  </button>
                );
              })}
            </div>
          )}

          {activeNode && (
            <div
              style={{
                padding: '0.85rem',
                borderRadius: 'var(--radius-sm)',
                background: 'var(--surface-alt)',
                border: '1px solid var(--border-strong)',
                fontFamily: 'var(--font-mono)',
                fontSize: '0.83rem',
                display: 'grid',
                gap: '0.3rem',
              }}
            >
              <div>
                <strong>|{activeNode.amp.bitstring}⟩</strong> · w = {activeNode.w}
              </div>
              <div>P = {(activeNode.amp.prob * 100).toFixed(2)}%</div>
              <div>
                α = {activeNode.amp.re.toFixed(4)} {activeNode.amp.im >= 0 ? '+' : '−'}{' '}
                {Math.abs(activeNode.amp.im).toFixed(4)}i
              </div>
              <div>
                φ = {activeNode.amp.phase_rad.toFixed(3)} rad ({Math.round((activeNode.amp.phase_rad * 180) / Math.PI)}°)
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
});
