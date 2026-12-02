import React, { useEffect, useMemo, useRef, useState } from 'react';
import { RotateCcw } from 'lucide-react';
import { useLanguage } from '../../i18n/LanguageContext';

type Complex = [number, number]; // [re, im]
type Matrix2x2 = [[Complex, Complex], [Complex, Complex]];

const cAdd = (a: Complex, b: Complex): Complex => [a[0] + b[0], a[1] + b[1]];
const cMul = (a: Complex, b: Complex): Complex => [
  a[0] * b[0] - a[1] * b[1],
  a[0] * b[1] + a[1] * b[0],
];

const INV_SQRT2 = Math.SQRT1_2;

const GATES: Record<string, Matrix2x2> = {
  X: [
    [[0, 0], [1, 0]],
    [[1, 0], [0, 0]],
  ],
  Y: [
    [[0, 0], [0, -1]],
    [[0, 1], [0, 0]],
  ],
  Z: [
    [[1, 0], [0, 0]],
    [[0, 0], [-1, 0]],
  ],
  H: [
    [[INV_SQRT2, 0], [INV_SQRT2, 0]],
    [[INV_SQRT2, 0], [-INV_SQRT2, 0]],
  ],
  S: [
    [[1, 0], [0, 0]],
    [[0, 0], [0, 1]],
  ],
  'S†': [
    [[1, 0], [0, 0]],
    [[0, 0], [0, -1]],
  ],
  T: [
    [[1, 0], [0, 0]],
    [[0, 0], [INV_SQRT2, INV_SQRT2]],
  ],
  'T†': [
    [[1, 0], [0, 0]],
    [[0, 0], [INV_SQRT2, -INV_SQRT2]],
  ],
  'Rx(π/4)': (() => {
    const a = Math.PI / 8;
    return [
      [[Math.cos(a), 0], [0, -Math.sin(a)]],
      [[0, -Math.sin(a)], [Math.cos(a), 0]],
    ];
  })(),
  'Ry(π/4)': (() => {
    const a = Math.PI / 8;
    return [
      [[Math.cos(a), 0], [-Math.sin(a), 0]],
      [[Math.sin(a), 0], [Math.cos(a), 0]],
    ];
  })(),
  'Rz(π/4)': (() => {
    const a = Math.PI / 8;
    return [
      [[Math.cos(a), -Math.sin(a)], [0, 0]],
      [[0, 0], [Math.cos(a), Math.sin(a)]],
    ];
  })(),
};

const GATE_AXES: Record<string, [number, number, number]> = {
  X: [1, 0, 0],
  'Rx(π/4)': [1, 0, 0],
  Y: [0, 1, 0],
  'Ry(π/4)': [0, 1, 0],
  Z: [0, 0, 1],
  S: [0, 0, 1],
  'S†': [0, 0, 1],
  T: [0, 0, 1],
  'T†': [0, 0, 1],
  'Rz(π/4)': [0, 0, 1],
  H: [INV_SQRT2, 0, INV_SQRT2],
};

const GATE_ROTATIONS: Record<string, { axis: [number, number, number]; angle: number }> = {
  X: { axis: [1, 0, 0], angle: Math.PI },
  Y: { axis: [0, 1, 0], angle: Math.PI },
  Z: { axis: [0, 0, 1], angle: Math.PI },
  H: { axis: [INV_SQRT2, 0, INV_SQRT2], angle: Math.PI },
  S: { axis: [0, 0, 1], angle: Math.PI / 2 },
  'S†': { axis: [0, 0, 1], angle: -Math.PI / 2 },
  T: { axis: [0, 0, 1], angle: Math.PI / 4 },
  'T†': { axis: [0, 0, 1], angle: -Math.PI / 4 },
  'Rx(π/4)': { axis: [1, 0, 0], angle: Math.PI / 4 },
  'Ry(π/4)': { axis: [0, 1, 0], angle: Math.PI / 4 },
  'Rz(π/4)': { axis: [0, 0, 1], angle: Math.PI / 4 },
};

function su2Rotation([nx, ny, nz]: [number, number, number], angle: number): Matrix2x2 {
  const c = Math.cos(angle / 2);
  const s = Math.sin(angle / 2);
  return [
    [
      [c, -nz * s],
      [-ny * s, -nx * s],
    ],
    [
      [ny * s, -nx * s],
      [c, nz * s],
    ],
  ];
}

function stateToBloch(alpha: Complex, beta: Complex) {
  const aConj: Complex = [alpha[0], -alpha[1]];
  const prod = cMul(aConj, beta);
  const x = 2 * prod[0];
  const y = 2 * prod[1];
  const p0 = alpha[0] ** 2 + alpha[1] ** 2;
  const p1 = beta[0] ** 2 + beta[1] ** 2;
  const z = p0 - p1;
  const theta = Math.acos(Math.max(-1, Math.min(1, z)));
  let phi = Math.atan2(y, x);
  if (phi < 0) phi += 2 * Math.PI;
  return { x, y, z, p0, p1, theta, phi };
}

export interface BlochSphere3DProps {
  initialPresetId?: string | null;
  onStateChange?: (payload: {
    x: number;
    y: number;
    z: number;
    purity: number;
    history: string[];
  }) => void;
}

export const BlochSphere3D: React.FC<BlochSphere3DProps> = React.memo(({
  initialPresetId,
  onStateChange,
}) => {
  const { lang, t } = useLanguage();
  const [alpha, setAlpha] = useState<Complex>([1, 0]);
  const [beta, setBeta] = useState<Complex>([0, 0]);
  const [history, setHistory] = useState<string[]>([]);
  const [lastGateAxis, setLastGateAxis] = useState<[number, number, number] | null>(null);
  const [trail, setTrail] = useState<Array<[number, number, number]>>([]);
  const [globalPhase, setGlobalPhase] = useState<number>(0);
  const [purityRadius, setPurityRadius] = useState<number>(1.0);
  const [yaw, setYaw] = useState<number>(0.65);
  const [pitch, setPitch] = useState<number>(0.35);
  const [settleTick, setSettleTick] = useState<number>(0);
  const dragRef = useRef<{ x: number; y: number } | null>(null);
  const animRef = useRef<number | null>(null);

  const bloch = useMemo(() => stateToBloch(alpha, beta), [alpha, beta]);
  const purity = useMemo(() => 0.5 * (1 + purityRadius * purityRadius), [purityRadius]);

  useEffect(() => {
    if (animRef.current !== null) return;
    onStateChange?.({
      x: bloch.x * purityRadius,
      y: bloch.y * purityRadius,
      z: bloch.z * purityRadius,
      purity,
      history,
    });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [bloch.x, bloch.y, bloch.z, purityRadius, purity, history, settleTick]);

  useEffect(() => {
    if (initialPresetId === 'plus' || initialPresetId === 'hadamard') {
      setAlpha([INV_SQRT2, 0]);
      setBeta([INV_SQRT2, 0]);
      setHistory(['H']);
    }
    return () => {
      if (animRef.current !== null) {
        cancelAnimationFrame(animRef.current);
        animRef.current = null;
      }
    };
  }, [initialPresetId]);

  const applyGate = (gateName: string) => {
    const m = GATES[gateName];
    if (!m) return;
    if (animRef.current !== null) {
      cancelAnimationFrame(animRef.current);
      animRef.current = null;
    }

    const startA: Complex = [...alpha];
    const startB: Complex = [...beta];
    const rawNextA = cAdd(cMul(m[0][0], startA), cMul(m[0][1], startB));
    const rawNextB = cAdd(cMul(m[1][0], startA), cMul(m[1][1], startB));
    const norm = Math.hypot(rawNextA[0], rawNextA[1], rawNextB[0], rawNextB[1]) || 1;
    const targetA: Complex = [rawNextA[0] / norm, rawNextA[1] / norm];
    const targetB: Complex = [rawNextB[0] / norm, rawNextB[1] / norm];

    const rot = GATE_ROTATIONS[gateName];
    setLastGateAxis(GATE_AXES[gateName] ?? null);
    setHistory((prev) => [...prev.slice(-11), gateName]);

    const evalAt = (ease: number): [Complex, Complex] => {
      if (!rot) return [targetA, targetB];
      const u = su2Rotation(rot.axis, rot.angle * ease);
      const rA = cAdd(cMul(u[0][0], startA), cMul(u[0][1], startB));
      const rB = cAdd(cMul(u[1][0], startA), cMul(u[1][1], startB));
      const cNorm = Math.hypot(rA[0], rA[1], rB[0], rB[1]) || 1;
      return [
        [rA[0] / cNorm, rA[1] / cNorm],
        [rB[0] / cNorm, rB[1] / cNorm],
      ];
    };

    const reducedMotion =
      typeof window !== 'undefined' &&
      window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;

    if (reducedMotion || !rot) {
      const staticTrail: Array<[number, number, number]> = [];
      if (rot) {
        for (let k = 0; k <= 12; k++) {
          const [nA, nB] = evalAt(k / 12);
          const b = stateToBloch(nA, nB);
          staticTrail.push([b.x, b.y, b.z]);
        }
      }
      setTrail(staticTrail);
      setAlpha(targetA);
      setBeta(targetB);
      setSettleTick((c) => c + 1);
      return;
    }

    const duration = 360;
    const t0 = performance.now();
    const newTrailPoints: Array<[number, number, number]> = [];

    const step = (now: number) => {
      const t = Math.min(1, (now - t0) / duration);
      const ease = 0.5 - 0.5 * Math.cos(Math.PI * t);
      const [nA, nB] = evalAt(ease);
      const b = stateToBloch(nA, nB);
      newTrailPoints.push([b.x, b.y, b.z]);
      setTrail([...newTrailPoints]);
      setAlpha(nA);
      setBeta(nB);
      if (t < 1) {
        animRef.current = requestAnimationFrame(step);
      } else {
        animRef.current = null;
        setAlpha(targetA);
        setBeta(targetB);
        setSettleTick((c) => c + 1);
      }
    };
    animRef.current = requestAnimationFrame(step);
  };

  const setFromAngles = (theta: number, phi: number) => {
    if (animRef.current !== null) {
      cancelAnimationFrame(animRef.current);
      animRef.current = null;
    }
    setAlpha([Math.cos(theta / 2), 0]);
    setBeta([Math.sin(theta / 2) * Math.cos(phi), Math.sin(theta / 2) * Math.sin(phi)]);
    setTrail([]);
    setSettleTick((c) => c + 1);
  };

  const reset = () => {
    if (animRef.current !== null) {
      cancelAnimationFrame(animRef.current);
      animRef.current = null;
    }
    setAlpha([1, 0]);
    setBeta([0, 0]);
    setHistory([]);
    setTrail([]);
    setLastGateAxis(null);
    setGlobalPhase(0);
    setPurityRadius(1.0);
    setSettleTick((c) => c + 1);
  };

  // Global-phase rotated amplitudes e^{i*gamma} * alpha, e^{i*gamma} * beta
  const phaseFactor: Complex = [Math.cos(globalPhase), Math.sin(globalPhase)];
  const alphaPhased = cMul(alpha, phaseFactor);
  const betaPhased = cMul(beta, phaseFactor);

  // Orthographic 3D projection: Bloch (x, y, z) -> screen (sx, sy)
  const R = 115;
  const cx = 160;
  const cy = 160;
  const project = (bx: number, by: number, bz: number) => {
    const x1 = bx * Math.cos(yaw) - by * Math.sin(yaw);
    const y1 = bx * Math.sin(yaw) + by * Math.cos(yaw);
    const z1 = bz;
    const y2 = y1 * Math.cos(pitch) - z1 * Math.sin(pitch);
    const z2 = y1 * Math.sin(pitch) + z1 * Math.cos(pitch);
    return { sx: cx + x1 * R, sy: cy - z2 * R, depth: y2 };
  };

  const axes = [
    { label: '|+⟩ (+X)', pos: project(1.18, 0, 0), end: project(1, 0, 0), neg: project(-1, 0, 0) },
    { label: '|+i⟩ (+Y)', pos: project(0, 1.18, 0), end: project(0, 1, 0), neg: project(0, -1, 0) },
    { label: '|0⟩ (+Z)', pos: project(0, 0, 1.18), end: project(0, 0, 1), neg: project(0, 0, -1) },
  ];
  const southLabel = project(0, 0, -1.2);
  const tip = project(bloch.x * purityRadius, bloch.y * purityRadius, bloch.z * purityRadius);

  const equatorPoints = useMemo(() => {
    const pts: string[] = [];
    for (let i = 0; i <= 48; i++) {
      const a = (i / 48) * Math.PI * 2;
      const p = project(Math.cos(a), Math.sin(a), 0);
      pts.push(`${p.sx.toFixed(1)},${p.sy.toFixed(1)}`);
    }
    return pts.join(' ');
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [yaw, pitch]);

  const meridianPoints = useMemo(() => {
    const pts: string[] = [];
    for (let i = 0; i <= 48; i++) {
      const a = (i / 48) * Math.PI * 2;
      const p = project(Math.sin(a), 0, Math.cos(a));
      pts.push(`${p.sx.toFixed(1)},${p.sy.toFixed(1)}`);
    }
    return pts.join(' ');
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [yaw, pitch]);

  const trailPointsSvg = useMemo(() => {
    if (trail.length < 2) return '';
    return trail
      .map(([tx, ty, tz]) => {
        const p = project(tx * purityRadius, ty * purityRadius, tz * purityRadius);
        return `${p.sx.toFixed(1)},${p.sy.toFixed(1)}`;
      })
      .join(' ');
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [trail, yaw, pitch, purityRadius]);

  const axisLine = useMemo(() => {
    if (!lastGateAxis) return null;
    const [ax, ay, az] = lastGateAxis;
    return {
      p1: project(-ax * 1.05, -ay * 1.05, -az * 1.05),
      p2: project(ax * 1.05, ay * 1.05, az * 1.05),
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [lastGateAxis, yaw, pitch]);

  const renderPhaseClock = (c: Complex, label: string) => {
    const mag = Math.min(1, Math.hypot(c[0], c[1]));
    const phase = Math.atan2(c[1], c[0]);
    const rMax = 20;
    const rFill = mag * rMax;
    const hx = 24 + rMax * Math.sin(phase);
    const hy = 24 - rMax * Math.cos(phase);
    return (
      <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
        <svg width={48} height={48} viewBox="0 0 48 48">
          <circle cx={24} cy={24} r={rMax} fill="none" stroke="var(--border-strong)" strokeWidth="1.4" />
          {rFill > 0.5 && (
            <circle cx={24} cy={24} r={rFill} fill="var(--accent)" fillOpacity={0.32} />
          )}
          {mag > 1e-3 && (
            <line x1={24} y1={24} x2={hx} y2={hy} stroke="var(--accent)" strokeWidth="2.2" strokeLinecap="round" />
          )}
        </svg>
        <div style={{ fontSize: '0.76rem', fontFamily: 'var(--font-mono)' }}>
          <strong>{label}</strong>
          <div>
            |c|² = {(mag * mag * 100).toFixed(1)}% · ∠ = {Math.round((phase * 180) / Math.PI)}°
          </div>
        </div>
      </div>
    );
  };

  return (
    <div className="lab-grid-2">
      <div className="card-panel">
        <div
          className="bloch-canvas-wrap"
          role="application"
          tabIndex={0}
          aria-label={t('blochCanvasAria')}
          aria-describedby="bloch-kbd-hint"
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
            } else if (e.key === 'Home' || e.key === '0' || e.key === 'r' || e.key === 'R') {
              e.preventDefault();
              setYaw(0.65);
              setPitch(0.35);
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
            width="320"
            height="320"
            viewBox="0 0 320 320"
            role="img"
            aria-label={t('blochCanvasAria')}
          >
            <circle cx={cx} cy={cy} r={R} fill="none" stroke="currentColor" strokeOpacity="0.22" strokeWidth="1.5" />
            <polyline points={equatorPoints} fill="none" stroke="var(--accent)" strokeOpacity="0.35" strokeDasharray="4 4" />
            <polyline points={meridianPoints} fill="none" stroke="var(--violet)" strokeOpacity="0.28" strokeDasharray="3 4" />

            {axes.map((ax) => (
              <g key={ax.label}>
                <line
                  x1={ax.neg.sx}
                  y1={ax.neg.sy}
                  x2={ax.end.sx}
                  y2={ax.end.sy}
                  stroke="currentColor"
                  strokeOpacity="0.28"
                  strokeWidth="1.2"
                />
                <text
                  x={ax.pos.sx}
                  y={ax.pos.sy}
                  textAnchor="middle"
                  dominantBaseline="middle"
                  fill="currentColor"
                  fontSize="11"
                  fontFamily="var(--font-mono)"
                >
                  {ax.label}
                </text>
              </g>
            ))}
            <text
              x={southLabel.sx}
              y={southLabel.sy}
              textAnchor="middle"
              dominantBaseline="middle"
              fill="currentColor"
              fontSize="11"
              fontFamily="var(--font-mono)"
            >
              |1⟩ (-Z)
            </text>

            {/* Rotation Axis of Last Gate */}
            {axisLine && (
              <line
                x1={axisLine.p1.sx}
                y1={axisLine.p1.sy}
                x2={axisLine.p2.sx}
                y2={axisLine.p2.sy}
                stroke="var(--amber)"
                strokeWidth="1.8"
                strokeDasharray="5 3"
                strokeOpacity="0.85"
              />
            )}

            {/* Geodesic Trajectory Trail */}
            {trailPointsSvg && (
              <polyline
                points={trailPointsSvg}
                fill="none"
                stroke="var(--rose)"
                strokeWidth="2.2"
                strokeOpacity="0.7"
              />
            )}

            {/* State Vector Arrow */}
            <line
              x1={cx}
              y1={cy}
              x2={tip.sx}
              y2={tip.sy}
              stroke="var(--accent)"
              strokeWidth="3.5"
              strokeLinecap="round"
            />
            <circle cx={cx} cy={cy} r="4" fill="var(--text-muted)" />
            <circle cx={tip.sx} cy={tip.sy} r="7" fill="var(--rose)" stroke="var(--surface)" strokeWidth="1.5" />
          </svg>
        </div>
        <p id="bloch-kbd-hint" style={{ fontSize: '0.8rem', color: 'var(--text-muted)', textAlign: 'center', marginTop: '0.5rem' }}>
          {t('blochKeyboardHint')}
        </p>
      </div>

      <div className="card-panel" style={{ display: 'flex', flexDirection: 'column', gap: '0.9rem' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <h3 style={{ margin: 0, fontSize: '1.05rem' }}>
            {lang === 'es' ? 'Compuertas Unitarias de 1 Qubit' : 'Single-Qubit Unitary Gates'}
          </h3>
          <button type="button" className="icon-btn" onClick={reset}>
            <RotateCcw size={14} aria-hidden="true" />
            |0⟩
          </button>
        </div>

        <div className="gate-palette">
          {Object.keys(GATES).map((g) => (
            <button key={g} type="button" className="gate-btn" onClick={() => applyGate(g)}>
              {g}
            </button>
          ))}
        </div>

        {history.length > 0 && (
          <div style={{ fontSize: '0.82rem', fontFamily: 'var(--font-mono)', color: 'var(--text-muted)' }}>
            {lang === 'es' ? 'Secuencia:' : 'Sequence:'} |0⟩ → {history.join(' → ')}
          </div>
        )}

        <div style={{ display: 'grid', gap: '0.55rem' }}>
          <div style={{ display: 'grid', gap: '0.2rem', fontSize: '0.85rem' }}>
            <label htmlFor="bloch-theta">
              θ (polar) = {(bloch.theta / Math.PI).toFixed(2)}π ({Math.round((bloch.theta * 180) / Math.PI)}°)
            </label>
            <input
              id="bloch-theta"
              type="range"
              min="0"
              max={Math.PI}
              step="0.02"
              value={bloch.theta}
              onChange={(e) => setFromAngles(Number(e.target.value), bloch.phi)}
            />
          </div>
          <div style={{ display: 'grid', gap: '0.2rem', fontSize: '0.85rem' }}>
            <label htmlFor="bloch-phi">
              φ (fase relativa) = {(bloch.phi / Math.PI).toFixed(2)}π ({Math.round((bloch.phi * 180) / Math.PI)}°)
            </label>
            <input
              id="bloch-phi"
              type="range"
              min="0"
              max={Math.PI * 2}
              step="0.02"
              value={bloch.phi}
              onChange={(e) => setFromAngles(bloch.theta, Number(e.target.value))}
            />
          </div>
          <div style={{ display: 'grid', gap: '0.2rem', fontSize: '0.85rem', color: 'var(--accent)' }}>
            <label htmlFor="bloch-global-phase">
              {lang === 'es' ? 'Fase Global γ (inobservable en Bloch):' : 'Global Phase γ (Bloch-invariant):'}{' '}
              {(globalPhase / Math.PI).toFixed(2)}π ({Math.round((globalPhase * 180) / Math.PI)}°)
            </label>
            <input
              id="bloch-global-phase"
              type="range"
              min="0"
              max={Math.PI * 2}
              step="0.05"
              value={globalPhase}
              onChange={(e) => setGlobalPhase(Number(e.target.value))}
            />
          </div>
          <div style={{ display: 'grid', gap: '0.2rem', fontSize: '0.85rem', color: 'var(--violet)' }}>
            <label htmlFor="bloch-purity">
              {lang === 'es' ? 'Radio de Pureza r (Decoherencia → interior):' : 'Purity Radius r (Decoherence → interior):'}{' '}
              r = {purityRadius.toFixed(2)} · Tr(ρ²) = {purity.toFixed(3)}
            </label>
            <input
              id="bloch-purity"
              type="range"
              min="0"
              max="1"
              step="0.02"
              value={purityRadius}
              onChange={(e) => setPurityRadius(Number(e.target.value))}
            />
          </div>
        </div>

        {/* Live Phase Clocks for alpha and beta */}
        <div
          style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(auto-fit, minmax(175px, 1fr))',
            gap: '0.6rem',
            padding: '0.65rem',
            borderRadius: 'var(--radius-sm)',
            border: '1px solid var(--border)',
            background: 'var(--surface-alt)',
          }}
        >
          {renderPhaseClock(alphaPhased, 'e^{iγ}α · |0⟩')}
          {renderPhaseClock(betaPhased, 'e^{iγ}β · |1⟩')}
        </div>

        <div
          style={{
            padding: '0.85rem',
            borderRadius: 'var(--radius-sm)',
            background: 'var(--surface-alt)',
            fontFamily: 'var(--font-mono)',
            fontSize: '0.83rem',
            display: 'grid',
            gap: '0.4rem',
          }}
        >
          <div>
            |ψ⟩ = ({alphaPhased[0].toFixed(3)} {alphaPhased[1] >= 0 ? '+' : '−'}{' '}
            {Math.abs(alphaPhased[1]).toFixed(3)}i)|0⟩ + ({betaPhased[0].toFixed(3)}{' '}
            {betaPhased[1] >= 0 ? '+' : '−'} {Math.abs(betaPhased[1]).toFixed(3)}i)|1⟩
          </div>
          <div>
            (x, y, z) = ({(bloch.x * purityRadius).toFixed(3)}, {(bloch.y * purityRadius).toFixed(3)},{' '}
            {(bloch.z * purityRadius).toFixed(3)}) · Tr(ρ²) = {purity.toFixed(3)}
          </div>
          <div>
            P(|0⟩) = {(((1 + bloch.z * purityRadius) / 2) * 100).toFixed(1)}% · P(|1⟩) ={' '}
            {(((1 - bloch.z * purityRadius) / 2) * 100).toFixed(1)}%
          </div>
        </div>
      </div>
    </div>
  );
});
