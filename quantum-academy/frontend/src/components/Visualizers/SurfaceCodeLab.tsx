import React, { useEffect, useMemo, useRef, useState } from 'react';
import { Activity, CheckCircle2, Cpu, Play, RotateCcw, ShieldAlert, Zap } from 'lucide-react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type { StimSampleResponse, StimThresholdResponse } from '../../types';
import {
  buildSurfaceGeometry,
  runSurfaceThresholdBenchmarkAsync,
  type StabilizerDef,
  type SurfaceBenchmarkResult,
} from '../../utils/surfaceCodeMath';

interface SurfaceCodeLabProps {
  initialDistance?: 3 | 5;
  onStateChange?: (payload: {
    hasErrors: boolean;
    showRecovery: boolean;
    stimSuccess: boolean;
  }) => void;
}

type PauliBrush = 'X' | 'Z' | 'Y';

export const SurfaceCodeLab: React.FC<SurfaceCodeLabProps> = React.memo(({
  initialDistance = 3,
  onStateChange,
}) => {
  const { lang, t } = useLanguage();
  const [activeMode, setActiveMode] = useState<'interactive' | 'stim'>('interactive');
  const [distance, setDistance] = useState<3 | 5>(initialDistance);
  const [brush, setBrush] = useState<PauliBrush>('X');
  const [physErrorRate, setPhysErrorRate] = useState<number>(0.05);
  const [xErrors, setXErrors] = useState<boolean[]>(() => Array(initialDistance * initialDistance).fill(false));
  const [zErrors, setZErrors] = useState<boolean[]>(() => Array(initialDistance * initialDistance).fill(false));
  const [showRecovery, setShowRecovery] = useState<boolean>(false);
  const [benchResult, setBenchResult] = useState<SurfaceBenchmarkResult | null>(null);
  const [benchRunning, setBenchRunning] = useState<boolean>(false);
  const workerRef = useRef<Worker | null>(null);
  const workerReqIdRef = useRef<number>(0);
  const benchAbortRef = useRef<AbortController | null>(null);
  const stimAbortRef = useRef<AbortController | null>(null);

  // Real Stim + PyMatching Engine state
  const [stimShots, setStimShots] = useState<number>(1500);
  const [stimRunningSweep, setStimRunningSweep] = useState<boolean>(false);
  const [stimThresholdData, setStimThresholdData] = useState<StimThresholdResponse | null>(null);
  const [stimSampleDist, setStimSampleDist] = useState<3 | 5 | 7>(5);
  const [stimSampleRounds, setStimSampleRounds] = useState<number>(3);
  const [stimSampleNoise, setStimSampleNoise] = useState<number>(0.005);
  const [stimRunningSample, setStimRunningSample] = useState<boolean>(false);
  const [stimSampleData, setStimSampleData] = useState<StimSampleResponse | null>(null);
  const [stimError, setStimError] = useState<string>('');

  useEffect(() => {
    return () => {
      workerRef.current?.terminate();
      workerRef.current = null;
      benchAbortRef.current?.abort();
      stimAbortRef.current?.abort();
    };
  }, []);

  useEffect(() => {
    setDistance(initialDistance);
    setXErrors(Array(initialDistance * initialDistance).fill(false));
    setZErrors(Array(initialDistance * initialDistance).fill(false));
    setShowRecovery(false);
  }, [initialDistance]);

  useEffect(() => {
    const hasErrors = xErrors.some(Boolean) || zErrors.some(Boolean);
    const stimSuccess = Boolean(stimThresholdData || stimSampleData || benchResult);
    onStateChange?.({ hasErrors, showRecovery, stimSuccess });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [xErrors, zErrors, showRecovery, stimThresholdData, stimSampleData, benchResult]);

  const geom = useMemo(() => buildSurfaceGeometry(distance), [distance]);

  const switchDistance = (d: 3 | 5) => {
    setDistance(d);
    setXErrors(Array(d * d).fill(false));
    setZErrors(Array(d * d).fill(false));
    setShowRecovery(false);
  };

  const resetLattice = () => {
    setXErrors(Array(geom.n).fill(false));
    setZErrors(Array(geom.n).fill(false));
    setShowRecovery(false);
  };

  const injectRandomNoise = () => {
    const nextX = Array<boolean>(geom.n).fill(false);
    const nextZ = Array<boolean>(geom.n).fill(false);
    for (let q = 0; q < geom.n; q++) {
      if (Math.random() < physErrorRate) nextX[q] = true;
      if (Math.random() < physErrorRate) nextZ[q] = true;
    }
    setXErrors(nextX);
    setZErrors(nextZ);
    setShowRecovery(false);
  };

  const toggleQubitFault = (idx: number) => {
    setShowRecovery(false);
    if (brush === 'X') {
      setXErrors((prev) => prev.map((v, i) => (i === idx ? !v : v)));
    } else if (brush === 'Z') {
      setZErrors((prev) => prev.map((v, i) => (i === idx ? !v : v)));
    } else {
      const active = !(xErrors[idx] && zErrors[idx]);
      setXErrors((prev) => prev.map((v, i) => (i === idx ? active : v)));
      setZErrors((prev) => prev.map((v, i) => (i === idx ? active : v)));
    }
  };

  // Compute stabilizer syndromes
  const zDefects = useMemo(
    () =>
      geom.zStabs
        .filter((s) => s.qubits.reduce((acc, q) => acc ^ (xErrors[q] ? 1 : 0), 0) === 1)
        .map((s) => s.index),
    [geom, xErrors],
  );

  const xDefects = useMemo(
    () =>
      geom.xStabs
        .filter((s) => s.qubits.reduce((acc, q) => acc ^ (zErrors[q] ? 1 : 0), 0) === 1)
        .map((s) => s.index),
    [geom, zErrors],
  );

  // Exact MWPM recovery
  const zRecovery = useMemo(() => geom.decodeZDefects(zDefects), [geom, zDefects]);
  const xRecovery = useMemo(() => geom.decodeXDefects(xDefects), [geom, xDefects]);

  const logicalXFail = useMemo(() => {
    let parity = 0;
    for (const q of geom.zLogical) {
      parity ^= (xErrors[q] ? 1 : 0) ^ zRecovery.corr[q];
    }
    return parity === 1;
  }, [geom, xErrors, zRecovery]);

  const logicalZFail = useMemo(() => {
    let parity = 0;
    for (const q of geom.xLogical) {
      parity ^= (zErrors[q] ? 1 : 0) ^ xRecovery.corr[q];
    }
    return parity === 1;
  }, [geom, zErrors, xRecovery]);

  const hasPhysicalError = xErrors.some(Boolean) || zErrors.some(Boolean);
  const logicalFail = logicalXFail || logicalZFail;

  const applyCorrection = () => {
    setXErrors((prev) => prev.map((v, q) => Boolean((v ? 1 : 0) ^ zRecovery.corr[q])));
    setZErrors((prev) => prev.map((v, q) => Boolean((v ? 1 : 0) ^ xRecovery.corr[q])));
    setShowRecovery(false);
  };

  const runThresholdBenchmark = async () => {
    if (benchRunning) return;
    setBenchRunning(true);
    const trials = 250;

    if (typeof Worker !== 'undefined') {
      try {
        const reqId = ++workerReqIdRef.current;
        if (!workerRef.current) {
          workerRef.current = new Worker(
            new URL('../../workers/surfaceCodeBenchmark.worker.ts', import.meta.url),
            { type: 'module' },
          );
        }
        const worker = workerRef.current;
        const result = await new Promise<SurfaceBenchmarkResult>((resolve, reject) => {
          const onMsg = (e: MessageEvent<{ id: number; result: SurfaceBenchmarkResult }>) => {
            if (e.data?.id !== reqId) return;
            cleanup();
            resolve(e.data.result);
          };
          const onErr = (err: ErrorEvent) => {
            cleanup();
            reject(err);
          };
          const cleanup = () => {
            worker.removeEventListener('message', onMsg);
            worker.removeEventListener('error', onErr);
          };
          worker.addEventListener('message', onMsg);
          worker.addEventListener('error', onErr);
          worker.postMessage({ id: reqId, physErrorRate, trials });
        });
        if (workerReqIdRef.current === reqId) {
          setBenchResult(result);
          setBenchRunning(false);
        }
        return;
      } catch {
        workerRef.current?.terminate();
        workerRef.current = null;
      }
    }

    benchAbortRef.current?.abort();
    const controller = new AbortController();
    benchAbortRef.current = controller;
    try {
      const result = await runSurfaceThresholdBenchmarkAsync(
        physErrorRate,
        trials,
        controller.signal,
      );
      if (!controller.signal.aborted) {
        setBenchResult(result);
      }
    } catch (err) {
      if ((err as { name?: string })?.name !== 'AbortError') {
        setStimError(String(err));
      }
    } finally {
      if (!controller.signal.aborted) {
        setBenchRunning(false);
      }
    }
  };

  // SVG Layout geometry
  const STEP = distance === 3 ? 86 : 64;
  const PAD = 74;
  const svgSize = PAD * 2 + (distance - 1) * STEP;
  const sx = (c: number) => PAD + c * STEP;
  const sy = (r: number) => PAD + r * STEP;

  const plaquettePath = (s: StabilizerDef): string => {
    const x0 = sx(s.anchorC);
    const y0 = sy(s.anchorR);
    if (s.shape === 'square') {
      return `M ${x0} ${y0} L ${x0 + STEP} ${y0} L ${x0 + STEP} ${y0 + STEP} L ${x0} ${y0 + STEP} Z`;
    }
    const r = STEP / 2;
    if (s.shape === 'top') {
      return `M ${x0} ${y0} A ${r} ${r} 0 0 1 ${x0 + STEP} ${y0} Z`;
    }
    if (s.shape === 'bottom') {
      return `M ${x0 + STEP} ${y0} A ${r} ${r} 0 0 1 ${x0} ${y0} Z`;
    }
    if (s.shape === 'left') {
      return `M ${x0} ${y0 + STEP} A ${r} ${r} 0 0 1 ${x0} ${y0} Z`;
    }
    return `M ${x0} ${y0} A ${r} ${r} 0 0 1 ${x0} ${y0 + STEP} Z`;
  };

  const zDefectSet = new Set(zDefects);
  const xDefectSet = new Set(xDefects);

  const handleRunStimSweep = async () => {
    stimAbortRef.current?.abort();
    const controller = new AbortController();
    stimAbortRef.current = controller;
    setStimRunningSweep(true);
    setStimError('');
    try {
      const res = await api.runStimThreshold({ shots: stimShots }, controller.signal);
      if (!controller.signal.aborted) {
        setStimThresholdData(res);
      }
    } catch (err) {
      if (controller.signal.aborted || (err as { name?: string })?.name === 'AbortError') return;
      setStimError(String(err));
    } finally {
      if (!controller.signal.aborted) {
        setStimRunningSweep(false);
      }
    }
  };

  const handleRunStimSample = async () => {
    stimAbortRef.current?.abort();
    const controller = new AbortController();
    stimAbortRef.current = controller;
    setStimRunningSample(true);
    setStimError('');
    try {
      const res = await api.runStimSample(
        {
          distance: stimSampleDist,
          rounds: stimSampleRounds,
          noise_rate: stimSampleNoise,
          shots: 512,
        },
        controller.signal,
      );
      if (!controller.signal.aborted) {
        setStimSampleData(res);
      }
    } catch (err) {
      if (controller.signal.aborted || (err as { name?: string })?.name === 'AbortError') return;
      setStimError(String(err));
    } finally {
      if (!controller.signal.aborted) {
        setStimRunningSample(false);
      }
    }
  };

  const modeOrder: ('interactive' | 'stim')[] = ['interactive', 'stim'];
  const handleModeKeyDown = (e: React.KeyboardEvent, idx: number) => {
    let next: number;
    if (e.key === 'ArrowRight') next = (idx + 1) % modeOrder.length;
    else if (e.key === 'ArrowLeft') next = (idx - 1 + modeOrder.length) % modeOrder.length;
    else if (e.key === 'Home') next = 0;
    else if (e.key === 'End') next = modeOrder.length - 1;
    else return;
    e.preventDefault();
    const target = modeOrder[next];
    setActiveMode(target);
    document.getElementById(`surface-tab-${target}`)?.focus();
  };

  return (
    <div className="tabs-container" style={{ marginTop: 0 }}>
      <div
        role="tablist"
        aria-label={lang === 'es' ? 'Modos del Laboratorio Surface Code' : 'Surface Code Lab Modes'}
      >
        <button
          id="surface-tab-interactive"
          type="button"
          role="tab"
          aria-selected={activeMode === 'interactive'}
          tabIndex={activeMode === 'interactive' ? 0 : -1}
          onClick={() => setActiveMode('interactive')}
          onKeyDown={(e) => handleModeKeyDown(e, 0)}
        >
          {t('stimTabInteractive')}
        </button>
        <button
          id="surface-tab-stim"
          type="button"
          role="tab"
          aria-selected={activeMode === 'stim'}
          tabIndex={activeMode === 'stim' ? 0 : -1}
          onClick={() => setActiveMode('stim')}
          onKeyDown={(e) => handleModeKeyDown(e, 1)}
        >
          {t('stimTabEngine')}
        </button>
      </div>

      <div
        role="tabpanel"
        aria-labelledby="surface-tab-interactive"
        hidden={activeMode !== 'interactive'}
        tabIndex={activeMode === 'interactive' ? 0 : undefined}
      >
        <div className="tab-panel-body">
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1.15rem' }}>
      {/* Top Controls Bar */}
      <div className="card-panel" style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.75rem', alignItems: 'center' }}>
          <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap' }}>
            <button
              type="button"
              className="gate-btn"
              aria-pressed={distance === 3}
              onClick={() => switchDistance(3)}
            >
              d = 3 · [[9, 1, 3]]
            </button>
            <button
              type="button"
              className="gate-btn"
              aria-pressed={distance === 5}
              onClick={() => switchDistance(5)}
            >
              d = 5 · [[25, 1, 5]]
            </button>
          </div>

          <div style={{ display: 'flex', gap: '0.4rem', flexWrap: 'wrap', alignItems: 'center' }}>
            <span style={{ fontSize: '0.82rem', color: 'var(--text-muted)' }}>
              {lang === 'es' ? 'Pincel de falla:' : 'Fault brush:'}
            </span>
            {(['X', 'Z', 'Y'] as PauliBrush[]).map((b) => (
              <button
                key={b}
                type="button"
                className="gate-btn"
                aria-pressed={brush === b}
                onClick={() => setBrush(b)}
              >
                {b}
              </button>
            ))}
          </div>
        </div>

        <div style={{ display: 'flex', gap: '0.65rem', flexWrap: 'wrap', alignItems: 'center' }}>
          <label style={{ fontSize: '0.84rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <span>
              p = {(physErrorRate * 100).toFixed(1)}%
            </span>
            <input
              type="range"
              min="0.01"
              max="0.18"
              step="0.01"
              value={physErrorRate}
              onChange={(e) => setPhysErrorRate(Number(e.target.value))}
            />
          </label>

          <button type="button" className="btn-secondary" onClick={injectRandomNoise}>
            <Zap size={15} />
            {lang === 'es' ? 'Inyectar Ruido Aleatorio' : 'Inject Random Noise'}
          </button>

          <button type="button" className="btn-primary" onClick={() => setShowRecovery(true)}>
            <Play size={15} />
            {lang === 'es' ? 'Decodificar (MWPM)' : 'Decode (MWPM)'}
          </button>

          {showRecovery && (
            <button type="button" className="btn-secondary" onClick={applyCorrection}>
              {lang === 'es' ? 'Aplicar Corrección' : 'Apply Recovery'}
            </button>
          )}

          <button type="button" className="icon-btn" onClick={resetLattice}>
            <RotateCcw size={14} />
            {lang === 'es' ? 'Limpiar' : 'Reset'}
          </button>
        </div>
      </div>

      {/* Main Lattice + Diagnostics */}
      <div className="lab-grid-2">
        <div className="card-panel">
          <div className="qec-svg-wrap" style={{ display: 'flex', justifyContent: 'center' }}>
            <svg
              width={svgSize}
              height={svgSize}
              viewBox={`0 0 ${svgSize} ${svgSize}`}
              role="img"
              aria-label={`Rotated Surface Code d=${distance}`}
            >
              {/* Z-plaquettes (detect X errors) */}
              {geom.zStabs.map((s) => {
                const lit = zDefectSet.has(s.index);
                return (
                  <g key={s.id}>
                    <path
                      d={plaquettePath(s)}
                      fill={lit ? 'var(--rose)' : 'var(--accent)'}
                      fillOpacity={lit ? 0.42 : 0.14}
                      stroke={lit ? 'var(--rose)' : 'var(--accent)'}
                      strokeWidth={lit ? 2.4 : 1}
                    />
                    <text
                      x={sx(s.vc)}
                      y={sy(s.vr)}
                      textAnchor="middle"
                      dominantBaseline="middle"
                      fontSize="10"
                      fontWeight="700"
                      fontFamily="var(--font-mono)"
                      fill={lit ? 'var(--rose)' : 'var(--accent)'}
                    >
                      {lit ? 'Z!' : 'Z'}
                    </text>
                  </g>
                );
              })}

              {/* X-plaquettes (detect Z errors) */}
              {geom.xStabs.map((s) => {
                const lit = xDefectSet.has(s.index);
                return (
                  <g key={s.id}>
                    <path
                      d={plaquettePath(s)}
                      fill={lit ? 'var(--amber)' : 'var(--violet)'}
                      fillOpacity={lit ? 0.42 : 0.14}
                      stroke={lit ? 'var(--amber)' : 'var(--violet)'}
                      strokeWidth={lit ? 2.4 : 1}
                    />
                    <text
                      x={sx(s.vc)}
                      y={sy(s.vr)}
                      textAnchor="middle"
                      dominantBaseline="middle"
                      fontSize="10"
                      fontWeight="700"
                      fontFamily="var(--font-mono)"
                      fill={lit ? 'var(--amber)' : 'var(--violet)'}
                    >
                      {lit ? 'X!' : 'X'}
                    </text>
                  </g>
                );
              })}

              {/* MWPM Recovery Chains Overlay */}
              {showRecovery && (
                <>
                  {zRecovery.chains.map((ch, idx) => (
                    <polyline
                      key={`zrec-${idx}`}
                      points={ch.points.map(([r, c]) => `${sx(c)},${sy(r)}`).join(' ')}
                      fill="none"
                      stroke="var(--rose)"
                      strokeWidth="3.2"
                      strokeDasharray="6 4"
                    />
                  ))}
                  {xRecovery.chains.map((ch, idx) => (
                    <polyline
                      key={`xrec-${idx}`}
                      points={ch.points.map(([r, c]) => `${sx(c)},${sy(r)}`).join(' ')}
                      fill="none"
                      stroke="var(--amber)"
                      strokeWidth="3.2"
                      strokeDasharray="6 4"
                    />
                  ))}
                </>
              )}

              {/* Clickable Data Qubits */}
              {Array.from({ length: geom.n }, (_, idx) => {
                const r = Math.floor(idx / distance);
                const c = idx % distance;
                const hasX = xErrors[idx];
                const hasZ = zErrors[idx];
                const label = hasX && hasZ ? 'Y' : hasX ? 'X' : hasZ ? 'Z' : `q${idx}`;
                const fill =
                  hasX && hasZ
                    ? 'var(--emerald)'
                    : hasX
                      ? 'var(--rose)'
                      : hasZ
                        ? 'var(--amber)'
                        : 'var(--surface)';

                return (
                  <g
                    key={`dq-${idx}`}
                    style={{ cursor: 'pointer' }}
                    role="button"
                    tabIndex={0}
                    aria-label={`Data qubit q${idx} (${r},${c}) fault ${label}`}
                    onClick={() => toggleQubitFault(idx)}
                    onKeyDown={(e) => {
                      if (e.key === 'Enter') {
                        e.preventDefault();
                        toggleQubitFault(idx);
                      } else if (e.key === ' ') {
                        e.preventDefault();
                      }
                    }}
                    onKeyUp={(e) => {
                      if (e.key === ' ') {
                        toggleQubitFault(idx);
                      }
                    }}
                  >
                    <circle
                      cx={sx(c)}
                      cy={sy(r)}
                      r={distance === 3 ? 16 : 12.5}
                      fill={fill}
                      stroke={hasX || hasZ ? 'var(--on-accent)' : 'var(--border-strong)'}
                      strokeWidth={hasX || hasZ ? 2 : 1.5}
                    />
                    <text
                      x={sx(c)}
                      y={sy(r) + 0.5}
                      textAnchor="middle"
                      dominantBaseline="middle"
                      fontSize={distance === 3 ? '11' : '9.5'}
                      fontWeight="700"
                      fontFamily="var(--font-mono)"
                      fill={hasX || hasZ ? 'var(--on-accent)' : 'var(--text)'}
                    >
                      {label}
                    </text>
                  </g>
                );
              })}
            </svg>
          </div>
          <p style={{ margin: '0.6rem 0 0', fontSize: '0.8rem', color: 'var(--text-muted)', textAlign: 'center' }}>
            {lang === 'es'
              ? `Haz clic sobre cualquier qubit de datos q0..q${geom.n - 1} para alternar errores X, Z o Y. Tolerancia garantizada: hasta t = ${(distance - 1) / 2} error(es).`
              : `Click any data qubit q0..q${geom.n - 1} to toggle X, Z, or Y faults. Deterministic capacity: t = ${(distance - 1) / 2} arbitrary Pauli error(s).`}
          </p>
        </div>

        {/* Syndrome Telemetry & Threshold Benchmark */}
        <div className="card-panel" style={{ display: 'flex', flexDirection: 'column', gap: '0.9rem' }}>
          <h3 style={{ margin: 0, fontSize: '1.05rem' }}>
            {lang === 'es' ? 'Diagnóstico de Síndromes y Decodificación MWPM' : 'Syndrome Diagnostics & Exact MWPM Decoder'}
          </h3>

          <div style={{ display: 'grid', gap: '0.5rem', fontSize: '0.86rem', fontFamily: 'var(--font-mono)' }}>
            <div style={{ padding: '0.65rem', borderRadius: 'var(--radius-sm)', background: 'var(--surface-alt)' }}>
              <strong>{lang === 'es' ? 'Síndromes Z (detectan X):' : 'Z-Syndromes (catch X):'}</strong>{' '}
              {zDefects.length > 0 ? zDefects.map((i) => geom.zStabs[i].id).join(', ') : '0'}
            </div>
            <div style={{ padding: '0.65rem', borderRadius: 'var(--radius-sm)', background: 'var(--surface-alt)' }}>
              <strong>{lang === 'es' ? 'Síndromes X (detectan Z):' : 'X-Syndromes (catch Z):'}</strong>{' '}
              {xDefects.length > 0 ? xDefects.map((i) => geom.xStabs[i].id).join(', ') : '0'}
            </div>
          </div>

          {showRecovery || hasPhysicalError ? (
            <div
              className="callout-box"
              style={{
                margin: 0,
                borderColor: logicalFail ? 'var(--rose)' : 'var(--emerald)',
                background: logicalFail
                  ? 'color-mix(in srgb, var(--rose) 11%, var(--surface))'
                  : 'color-mix(in srgb, var(--emerald) 11%, var(--surface))',
              }}
            >
              <strong style={{ display: 'flex', alignItems: 'center', gap: '0.45rem', color: logicalFail ? 'var(--rose)' : 'var(--emerald)' }}>
                {logicalFail ? <ShieldAlert size={17} /> : <CheckCircle2 size={17} />}
                {logicalFail
                  ? lang === 'es'
                    ? '¡Falla Lógica Detectada tras MWPM! (Cadena ≥ d)'
                    : 'Logical Failure After MWPM! (Chain crossed patch)'
                  : lang === 'es'
                    ? 'Información Lógica Intacta (Corrección Exitosa ✓)'
                    : 'Logical State Protected (Recovery Succeeds ✓)'}
              </strong>
              <p style={{ margin: '0.35rem 0 0', fontSize: '0.84rem' }}>
                {lang === 'es'
                  ? `Fallas activas: ${xErrors.filter(Boolean).length} X, ${zErrors.filter(Boolean).length} Z. Paridad residual: X_L=${logicalXFail ? 'FAIL' : 'OK'}, Z_L=${logicalZFail ? 'FAIL' : 'OK'}.`
                  : `Active faults: ${xErrors.filter(Boolean).length} X, ${zErrors.filter(Boolean).length} Z. Post-MWPM logical check: X_L=${logicalXFail ? 'FAIL' : 'OK'}, Z_L=${logicalZFail ? 'FAIL' : 'OK'}.`}
              </p>
            </div>
          ) : (
            <div className="callout-box" style={{ margin: 0 }}>
              <span style={{ fontSize: '0.86rem' }}>
                {lang === 'es'
                  ? 'Sin errores activos. Haz clic en un qubit o presiona "Inyectar Ruido Aleatorio".'
                  : 'No active faults. Click any qubit or press "Inject Random Noise".'}
              </span>
            </div>
          )}

          {/* Threshold Benchmark Card */}
          <div
            style={{
              padding: '0.9rem',
              borderRadius: 'var(--radius-sm)',
              background: 'var(--surface-alt)',
              border: '1px solid var(--border)',
              display: 'flex',
              flexDirection: 'column',
              gap: '0.6rem',
            }}
          >
            <strong style={{ display: 'flex', alignItems: 'center', gap: '0.4rem', fontSize: '0.92rem' }}>
              <Activity size={16} color="var(--accent)" />
              {lang === 'es'
                ? 'Demo del Teorema del Umbral (d=3 vs d=5)'
                : 'Threshold Theorem Benchmark (d=3 vs d=5)'}
            </strong>
            <p style={{ margin: 0, fontSize: '0.82rem', color: 'var(--text-muted)' }}>
              {lang === 'es'
                ? 'Ejecuta 250 ensayos Monte Carlo con ruido físico p usando el decodificador MWPM exacto para verificar cuándo escalar d=3 → d=5 reduce errores lógicos (Λ > 1).'
                : 'Runs 250 Monte Carlo shots at current physical rate p with exact MWPM to observe when scaling d=3 → d=5 suppresses logical error (Λ > 1).'}
            </p>
            <button
              type="button"
              className="btn-secondary"
              disabled={benchRunning}
              onClick={() => void runThresholdBenchmark()}
            >
              {benchRunning
                ? t('benchRunningBtn')
                : lang === 'es'
                  ? `Comparar d=3 vs d=5 a p=${(physErrorRate * 100).toFixed(0)}% (250 ensayos)`
                  : `Benchmark d=3 vs d=5 at p=${(physErrorRate * 100).toFixed(0)}% (250 shots)`}
            </button>

            {benchResult && (
              <div style={{ fontFamily: 'var(--font-mono)', fontSize: '0.82rem', display: 'grid', gap: '0.3rem' }}>
                <div>P_L(d=3) = {(benchResult.rateD3 * 100).toFixed(2)}%</div>
                <div>P_L(d=5) = {(benchResult.rateD5 * 100).toFixed(2)}%</div>
                <div>
                  Λ = P_L(3)/P_L(5) ={' '}
                  <strong>
                    {benchResult.lambda === null
                      ? 'N/A (0 fails)'
                      : benchResult.lambda === Infinity
                        ? '∞ (0 d=5 fails!)'
                        : benchResult.lambda.toFixed(2)}
                  </strong>{' '}
                  ·{' '}
                  {benchResult.rateD5 <= benchResult.rateD3
                    ? lang === 'es'
                      ? 'POR DEBAJO del umbral ✓'
                      : 'BELOW threshold ✓'
                    : lang === 'es'
                      ? 'POR ENCIMA del umbral ✗'
                      : 'ABOVE threshold ✗'}
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
          </div>
        </div>
      </div>

      <div
        role="tabpanel"
        aria-labelledby="surface-tab-stim"
        hidden={activeMode !== 'stim'}
        tabIndex={activeMode === 'stim' ? 0 : undefined}
      >
        <div className="tab-panel-body">
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
            {stimError && (
              <div role="alert" className="callout-box" style={{ margin: 0, borderColor: 'var(--rose)', color: 'var(--rose)' }}>
                {stimError}
              </div>
            )}

            {/* Section 1: Real Stim + PyMatching Threshold Sweep */}
            <div className="card-panel" style={{ display: 'flex', flexDirection: 'column', gap: '0.9rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.75rem' }}>
                <div>
                  <h3 style={{ margin: 0, fontSize: '1.08rem', display: 'flex', alignItems: 'center', gap: '0.45rem' }}>
                    <Activity size={17} color="var(--accent)" />
                    {lang === 'es'
                      ? 'Barrido Real de Umbral con Stim + PyMatching (d = 3, 5, 7)'
                      : 'Real Circuit-Level Threshold Sweep via Stim + PyMatching (d = 3, 5, 7)'}
                  </h3>
                  <p style={{ margin: '0.25rem 0 0', fontSize: '0.84rem', color: 'var(--text-muted)' }}>
                    {lang === 'es'
                      ? 'Genera circuitos surface_code:rotated_memory_z con ruido Clifford + Reset + Medición y decodifica millones de eventos con PyMatching DEM.'
                      : 'Simulates circuit-level noise on rotated_memory_z Stim circuits and batch-decodes detector error models via PyMatching MWPM.'}
                  </p>
                </div>

                <div style={{ display: 'flex', alignItems: 'center', gap: '0.55rem', flexWrap: 'wrap' }}>
                  <label htmlFor="stim-shots-select" style={{ fontSize: '0.84rem', fontWeight: 600 }}>
                    Shots/pt:
                  </label>
                  <select
                    id="stim-shots-select"
                    value={stimShots}
                    onChange={(e) => setStimShots(Number(e.target.value))}
                    style={{
                      padding: '0.4rem 0.6rem',
                      borderRadius: 'var(--radius-sm)',
                      border: '1px solid var(--border-strong)',
                      background: 'var(--surface-alt)',
                    }}
                  >
                    <option value={500}>500</option>
                    <option value={1500}>1,500</option>
                    <option value={3000}>3,000</option>
                  </select>
                  <button
                    type="button"
                    className="btn-primary"
                    disabled={stimRunningSweep}
                    onClick={handleRunStimSweep}
                  >
                    <Play size={15} />
                    {stimRunningSweep
                      ? lang === 'es'
                        ? 'Simulando Stim...'
                        : 'Running Stim...'
                      : lang === 'es'
                        ? 'Ejecutar Barrido d=3,5,7'
                        : 'Run d=3,5,7 Sweep'}
                  </button>
                </div>
              </div>

              {stimThresholdData && (
                <>
                  <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                    <span className="badge-chip">Stim v{stimThresholdData.stim_version}</span>
                    <span className="badge-chip">PyMatching v{stimThresholdData.pymatching_version}</span>
                    <span className="mini-tag">{stimThresholdData.execution_ms} ms</span>
                    {stimThresholdData.estimated_threshold !== null && (
                      <span className="impact-pill">
                        p_th ≈ {(stimThresholdData.estimated_threshold * 100).toFixed(2)}%
                      </span>
                    )}
                    {stimThresholdData.suppression_lambda !== null && (
                      <span className="impact-pill">
                        Λ (Δd=2) = {stimThresholdData.suppression_lambda.toFixed(2)}×
                      </span>
                    )}
                  </div>

                  {(() => {
                    const W = 680;
                    const H = 260;
                    const PL = 62;
                    const PR = 24;
                    const PT = 22;
                    const PB = 42;
                    const pMin = stimThresholdData.noise_rates[0];
                    const pMax = stimThresholdData.noise_rates[stimThresholdData.noise_rates.length - 1];
                    const logMin = -4;
                    const logMax = 0;
                    const mapX = (p: number) =>
                      PL + ((p - pMin) / Math.max(1e-6, pMax - pMin)) * (W - PL - PR);
                    const mapY = (rate: number) => {
                      const clamped = Math.max(1e-4, Math.min(1.0, rate));
                      const l = Math.log10(clamped);
                      return PT + ((logMax - l) / (logMax - logMin)) * (H - PT - PB);
                    };
                    const styles: Record<number, { color: string; dash: string }> = {
                      3: { color: 'var(--accent)', dash: '' },
                      5: { color: 'var(--emerald)', dash: '7 4' },
                      7: { color: 'var(--violet)', dash: '2 3' },
                    };

                    return (
                      <figure style={{ margin: 0 }}>
                        <div className="qec-svg-wrap">
                          <svg
                            viewBox={`0 0 ${W} ${H}`}
                            style={{ width: '100%', maxWidth: `${W}px`, height: 'auto', display: 'block', margin: '0 auto' }}
                            role="img"
                            aria-label={
                              lang === 'es'
                                ? 'Gráfico logarítmico de tasa de error lógico frente a error físico p para distancias 3, 5 y 7'
                                : 'Log-scale plot of logical error rate versus physical error rate p for distances 3, 5, and 7'
                            }
                          >
                            {[-4, -3, -2, -1, 0].map((lv) => {
                              const y = PT + ((logMax - lv) / (logMax - logMin)) * (H - PT - PB);
                              return (
                                <g key={lv}>
                                  <line x1={PL} y1={y} x2={W - PR} y2={y} stroke="var(--border)" strokeWidth="1" />
                                  <text x={PL - 8} y={y + 4} textAnchor="end" fontSize="10" fontFamily="var(--font-mono)" fill="var(--text-muted)">
                                    1e{lv}
                                  </text>
                                </g>
                              );
                            })}
                            {stimThresholdData.noise_rates.map((p) => {
                              const x = mapX(p);
                              return (
                                <g key={p}>
                                  <line x1={x} y1={PT} x2={x} y2={H - PB} stroke="var(--border)" strokeDasharray="3 3" />
                                  <text x={x} y={H - PB + 16} textAnchor="middle" fontSize="10" fontFamily="var(--font-mono)" fill="var(--text-muted)">
                                    {(p * 100).toFixed(1)}%
                                  </text>
                                </g>
                              );
                            })}
                            {stimThresholdData.estimated_threshold !== null && (
                              <line
                                x1={mapX(stimThresholdData.estimated_threshold)}
                                y1={PT}
                                x2={mapX(stimThresholdData.estimated_threshold)}
                                y2={H - PB}
                                stroke="var(--amber)"
                                strokeWidth="1.8"
                                strokeDasharray="4 3"
                              />
                            )}
                            {stimThresholdData.curves.map((curve) => {
                              const st = styles[curve.distance] || { color: 'var(--sky)', dash: '' };
                              const ptsStr = curve.points.map((pt) => `${mapX(pt.p)},${mapY(pt.logical_error_rate)}`).join(' ');
                              return (
                                <g key={curve.distance}>
                                  <polyline
                                    fill="none"
                                    stroke={st.color}
                                    strokeWidth="2.4"
                                    strokeDasharray={st.dash}
                                    points={ptsStr}
                                  />
                                  {curve.points.map((pt) => {
                                    const cx = mapX(pt.p);
                                    const cy = mapY(pt.logical_error_rate);
                                    if (curve.distance === 5) {
                                      return <rect key={pt.p} x={cx - 4} y={cy - 4} width="8" height="8" fill={st.color} />;
                                    }
                                    if (curve.distance === 7) {
                                      return (
                                        <polygon
                                          key={pt.p}
                                          points={`${cx},${cy - 5} ${cx + 5},${cy} ${cx},${cy + 5} ${cx - 5},${cy}`}
                                          fill={st.color}
                                        />
                                      );
                                    }
                                    return <circle key={pt.p} cx={cx} cy={cy} r="4.2" fill={st.color} />;
                                  })}
                                </g>
                              );
                            })}
                            <text x={(PL + W - PR) / 2} y={H - 6} textAnchor="middle" fontSize="11" fill="var(--text-muted)">
                              {lang === 'es' ? 'Tasa de ruido físico de circuito p' : 'Circuit-level physical error rate p'}
                            </text>
                          </svg>
                        </div>
                        <figcaption style={{ fontSize: '0.8rem', color: 'var(--text-muted)', marginTop: '0.45rem' }}>
                          {lang === 'es'
                            ? 'Leyenda: d=3 línea sólida (●), d=5 discontinua (■), d=7 punteada (◆). Valores 0 mostrados en el piso 1e-4.'
                            : 'Legend: d=3 solid line (●), d=5 dashed (■), d=7 dotted (◆). Zero-error runs floored at 1e-4 on log scale.'}
                        </figcaption>
                      </figure>
                    );
                  })()}

                  <div className="table-wrapper" style={{ maxBlockSize: '320px' }}>
                    <table
                      className="hw-table"
                      style={
                        Object.fromEntries(
                          stimThresholdData.curves.map((c, idx) => [
                            `--label-${idx + 2}`,
                            `"d = ${c.distance}"`,
                          ]),
                        ) as React.CSSProperties
                      }
                    >
                      <caption>
                        {lang === 'es'
                          ? 'Tabla de tasas de error lógico P_L(d, p) · Stim + PyMatching'
                          : 'Logical Error Rates Table P_L(d, p) · Stim + PyMatching'}
                      </caption>
                      <thead>
                        <tr>
                          <th scope="col">p (%)</th>
                          {stimThresholdData.curves.map((c) => (
                            <th key={c.distance} scope="col">
                              d = {c.distance}
                            </th>
                          ))}
                        </tr>
                      </thead>
                      <tbody>
                        {stimThresholdData.noise_rates.map((p, rIdx) => (
                          <tr key={p}>
                            <th scope="row">{(p * 100).toFixed(2)}%</th>
                            {stimThresholdData.curves.map((c) => {
                              const pt = c.points[rIdx];
                              return (
                                <td key={c.distance} style={{ fontFamily: 'var(--font-mono)' }}>
                                  {(pt.logical_error_rate * 100).toFixed(2)}% ({pt.logical_errors}/{stimThresholdData.shots})
                                </td>
                              );
                            })}
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </>
              )}
            </div>

            {/* Section 2: Live Single-Distance MWPM Decoding Traces */}
            <div className="card-panel" style={{ display: 'flex', flexDirection: 'column', gap: '0.9rem' }}>
              <h3 style={{ margin: 0, fontSize: '1.08rem', display: 'flex', alignItems: 'center', gap: '0.45rem' }}>
                <Cpu size={17} color="var(--violet)" />
                {lang === 'es'
                  ? 'Trazas Reales de Detección y Decodificación MWPM (PyMatching DEM)'
                  : 'Live Detector Event & PyMatching MWPM Decoding Traces'}
              </h3>

              <div style={{ display: 'flex', gap: '0.75rem', flexWrap: 'wrap', alignItems: 'center' }}>
                <label htmlFor="stim-sample-d" style={{ fontSize: '0.84rem', fontWeight: 600 }}>d:</label>
                <select
                  id="stim-sample-d"
                  value={stimSampleDist}
                  onChange={(e) => setStimSampleDist(Number(e.target.value) as 3 | 5 | 7)}
                  style={{ padding: '0.38rem 0.6rem', borderRadius: 'var(--radius-sm)', border: '1px solid var(--border-strong)', background: 'var(--surface-alt)' }}
                >
                  <option value={3}>3</option>
                  <option value={5}>5</option>
                  <option value={7}>7</option>
                </select>

                <label htmlFor="stim-sample-rounds" style={{ fontSize: '0.84rem', fontWeight: 600 }}>
                  {lang === 'es' ? 'Rondas:' : 'Rounds:'}
                </label>
                <select
                  id="stim-sample-rounds"
                  value={stimSampleRounds}
                  onChange={(e) => setStimSampleRounds(Number(e.target.value))}
                  style={{ padding: '0.38rem 0.6rem', borderRadius: 'var(--radius-sm)', border: '1px solid var(--border-strong)', background: 'var(--surface-alt)' }}
                >
                  <option value={2}>2</option>
                  <option value={3}>3</option>
                  <option value={5}>5</option>
                </select>

                <label htmlFor="stim-sample-noise" style={{ fontSize: '0.84rem', display: 'flex', alignItems: 'center', gap: '0.45rem' }}>
                  <span>p = {(stimSampleNoise * 100).toFixed(1)}%</span>
                  <input
                    id="stim-sample-noise"
                    type="range"
                    min="0.001"
                    max="0.020"
                    step="0.001"
                    value={stimSampleNoise}
                    onChange={(e) => setStimSampleNoise(Number(e.target.value))}
                  />
                </label>

                <button
                  type="button"
                  className="btn-secondary"
                  disabled={stimRunningSample}
                  onClick={handleRunStimSample}
                >
                  <Zap size={15} />
                  {stimRunningSample
                    ? '...'
                    : lang === 'es'
                      ? 'Muestrear y Decodificar 512 Shots'
                      : 'Sample & Decode 512 Shots'}
                </button>
              </div>

              {stimSampleData && (
                <>
                  <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                    <span className="badge-chip">{stimSampleData.num_qubits} qubits</span>
                    <span className="badge-chip">{stimSampleData.num_detectors} detectors</span>
                    <span className="badge-chip">{stimSampleData.num_dem_errors} DEM faults</span>
                    <span className="impact-pill">
                      P_L = {(stimSampleData.logical_error_rate * 100).toFixed(2)}% ({stimSampleData.logical_errors}/{stimSampleData.shots})
                    </span>
                    <span className="mini-tag">
                      Avg fired: {stimSampleData.avg_fired_detectors} · {stimSampleData.execution_ms} ms
                    </span>
                  </div>

                  <div className="stim-traces-grid">
                    {stimSampleData.sample_traces.map((tr) => (
                      <div key={tr.shot_index} className="stim-trace-row">
                        <span>
                          <strong>Shot #{tr.shot_index}</strong> · fired={tr.fired_count}{' '}
                          {tr.fired_detectors.length > 0
                            ? `[${tr.fired_detectors.slice(0, 6).join(', ')}${tr.fired_detectors.length > 6 ? '…' : ''}]`
                            : '[clean]'}
                        </span>
                        <span>
                          actual={tr.actual_flip ? 1 : 0} / pred={tr.predicted_flip ? 1 : 0}{' '}
                          <strong style={{ color: tr.decoded_ok ? 'var(--emerald)' : 'var(--rose)' }}>
                            {tr.decoded_ok ? 'OK ✓' : 'FAIL ✗'}
                          </strong>
                        </span>
                      </div>
                    ))}
                  </div>

                  <details>
                    <summary style={{ cursor: 'pointer', fontSize: '0.84rem', fontWeight: 600 }}>
                      {lang === 'es' ? 'Ver circuito Stim generado (preview)' : 'Inspect Generated Stim Circuit (preview)'}
                    </summary>
                    <pre className="code-block">{stimSampleData.stim_circuit_preview}</pre>
                  </details>
                </>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
});
