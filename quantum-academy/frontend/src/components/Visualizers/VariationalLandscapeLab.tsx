import React, { useEffect, useRef, useState } from 'react';
import { Play, RotateCcw, Sparkles } from 'lucide-react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type {
  QaoaLandscapeResponse,
  QaoaPointResponse,
  VqeLandscapeResponse,
  VqeStepResponse,
} from '../../types';

interface VariationalLandscapeLabProps {
  initialMode?: 'vqe_h2' | 'qaoa_k3';
  onStateChange?: (payload: {
    mode: 'vqe_h2' | 'qaoa_k3';
    ready: boolean;
    errorMha: number | null;
    withinChemicalAccuracy: boolean;
    qaoaCutProb: number;
  }) => void;
}

function heatColor(prob: number): string {
  // 0.0 -> slate/indigo, 0.75 -> teal, 1.0 -> bright emerald/gold
  const t = Math.max(0, Math.min(1, (prob - 0.35) / 0.65));
  const hue = Math.round(220 - t * 75); // 220 (blue) -> 145 (emerald)
  const light = Math.round(28 + t * 30);
  return `hsl(${hue}, 78%, ${light}%)`;
}

export const VariationalLandscapeLab: React.FC<VariationalLandscapeLabProps> = React.memo(({
  initialMode = 'vqe_h2',
  onStateChange,
}) => {
  const { lang, t } = useLanguage();
  const [mode, setMode] = useState<'vqe_h2' | 'qaoa_k3'>(initialMode);

  // Mode 1: VQE H2
  const [vqeData, setVqeData] = useState<VqeLandscapeResponse | null>(null);
  const [theta, setTheta] = useState<number>(1.6);
  const [lr, setLr] = useState<number>(0.6);
  const [lastStep, setLastStep] = useState<VqeStepResponse | null>(null);
  const [trajectory, setTrajectory] = useState<{ theta: number; energy: number }[]>([]);
  const [autoRunning, setAutoRunning] = useState<boolean>(false);

  // Mode 2: QAOA K3
  const [qaoaData, setQaoaData] = useState<QaoaLandscapeResponse | null>(null);
  const [selectedGamma, setSelectedGamma] = useState<number>(0);
  const [selectedBeta, setSelectedBeta] = useState<number>(0);
  const [qaoaPoint, setQaoaPoint] = useState<QaoaPointResponse | null>(null);
  const [loadError, setLoadError] = useState<string | null>(null);
  const mountedRef = useRef<boolean>(true);
  const autoCancelRef = useRef<boolean>(false);
  const vqeStepAbortRef = useRef<AbortController | null>(null);
  const qaoaAbortRef = useRef<AbortController | null>(null);

  useEffect(() => {
    mountedRef.current = true;
    return () => {
      mountedRef.current = false;
      autoCancelRef.current = true;
      vqeStepAbortRef.current?.abort();
      qaoaAbortRef.current?.abort();
    };
  }, []);

  useEffect(() => {
    setMode(initialMode);
  }, [initialMode]);

  useEffect(() => {
    const controller = new AbortController();
    setLoadError(null);
    api
      .getVqeH2Landscape(controller.signal)
      .then((res) => {
        if (!controller.signal.aborted && mountedRef.current) {
          setVqeData(res);
        }
      })
      .catch((err) => {
        if ((err as { name?: string })?.name === 'AbortError' || controller.signal.aborted) return;
        if (mountedRef.current) {
          setLoadError(err instanceof Error ? err.message : String(err));
        }
      });
    api
      .getQaoaK3Landscape(controller.signal)
      .then((res) => {
        if (controller.signal.aborted || !mountedRef.current) return;
        setQaoaData(res);
        setSelectedGamma(res.best_gamma);
        setSelectedBeta(res.best_beta);
        api
          .evalQaoaK3Point(res.best_gamma, res.best_beta, controller.signal)
          .then((pt) => {
            if (!controller.signal.aborted && mountedRef.current) {
              setQaoaPoint(pt);
            }
          })
          .catch((err) => {
            if ((err as { name?: string })?.name === 'AbortError' || controller.signal.aborted) return;
            if (mountedRef.current) {
              setLoadError(err instanceof Error ? err.message : String(err));
            }
          });
      })
      .catch((err) => {
        if ((err as { name?: string })?.name === 'AbortError' || controller.signal.aborted) return;
        if (mountedRef.current) {
          setLoadError(err instanceof Error ? err.message : String(err));
        }
      });
    return () => {
      controller.abort();
    };
  }, []);

  useEffect(() => {
    if (!vqeData) return;
    const controller = new AbortController();
    api
      .stepVqeH2(1.6, lr, controller.signal)
      .then((res) => {
        if (!controller.signal.aborted && mountedRef.current) {
          setTrajectory([{ theta: res.theta, energy: res.energy }]);
        }
      })
      .catch(() => {});
    return () => {
      controller.abort();
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [vqeData]);

  const selectVqeTheta = (nextTheta: number) => {
    if (!vqeData) return;
    setTheta(nextTheta);
    vqeStepAbortRef.current?.abort();
    const controller = new AbortController();
    vqeStepAbortRef.current = controller;
    api
      .stepVqeH2(nextTheta, lr, controller.signal)
      .then((res) => {
        if (controller.signal.aborted || !mountedRef.current) return;
        const errHa = Math.abs(res.energy - vqeData.exact_e0);
        setLastStep({
          ...res,
          next_theta: nextTheta,
          next_energy: res.energy,
          error_mha: Number((errHa * 1000).toFixed(4)),
          within_chemical_accuracy: errHa <= vqeData.chemical_accuracy_ha,
        });
      })
      .catch((err) => {
        if ((err as { name?: string })?.name === 'AbortError' || controller.signal.aborted) return;
        if (mountedRef.current) {
          setLoadError(err instanceof Error ? err.message : String(err));
        }
      });
  };

  const handleGradientStep = async () => {
    vqeStepAbortRef.current?.abort();
    const controller = new AbortController();
    vqeStepAbortRef.current = controller;
    try {
      setLoadError(null);
      const res = await api.stepVqeH2(theta, lr, controller.signal);
      if (controller.signal.aborted || !mountedRef.current) return;
      setLastStep(res);
      setTheta(res.next_theta);
      setTrajectory((prev) => [...prev.slice(-14), { theta: res.next_theta, energy: res.next_energy }]);
    } catch (err) {
      if ((err as { name?: string })?.name === 'AbortError' || controller.signal.aborted) return;
      if (mountedRef.current) {
        setLoadError(err instanceof Error ? err.message : String(err));
      }
    }
  };

  const handleAutoOptimize = async () => {
    if (autoRunning) return;
    autoCancelRef.current = false;
    vqeStepAbortRef.current?.abort();
    const controller = new AbortController();
    vqeStepAbortRef.current = controller;
    setAutoRunning(true);
    setLoadError(null);
    let cur = theta;
    try {
      for (let i = 0; i < 10; i++) {
        if (autoCancelRef.current || controller.signal.aborted || !mountedRef.current) break;
        const res = await api.stepVqeH2(cur, lr, controller.signal);
        if (autoCancelRef.current || controller.signal.aborted || !mountedRef.current) break;
        cur = res.next_theta;
        setTheta(cur);
        setLastStep(res);
        setTrajectory((prev) => [
          ...prev.slice(-14),
          { theta: res.next_theta, energy: res.next_energy },
        ]);
        if (res.within_chemical_accuracy) break;
      }
    } catch (err) {
      if ((err as { name?: string })?.name === 'AbortError' || controller.signal.aborted) return;
      if (mountedRef.current) {
        setLoadError(err instanceof Error ? err.message : String(err));
      }
    } finally {
      if (mountedRef.current) {
        setAutoRunning(false);
      }
    }
  };

  const selectQaoaAngles = async (gamma: number, beta: number) => {
    setSelectedGamma(gamma);
    setSelectedBeta(beta);
    qaoaAbortRef.current?.abort();
    const controller = new AbortController();
    qaoaAbortRef.current = controller;
    try {
      setLoadError(null);
      const pt = await api.evalQaoaK3Point(gamma, beta, controller.signal);
      if (!controller.signal.aborted && mountedRef.current) {
        setQaoaPoint(pt);
      }
    } catch (err) {
      if ((err as { name?: string })?.name === 'AbortError' || controller.signal.aborted) return;
      if (mountedRef.current) {
        setLoadError(err instanceof Error ? err.message : String(err));
      }
    }
  };

  // VQE 1D SVG Plot geometry
  const vqeW = 540;
  const vqeH = 260;
  const padL = 58;
  const padR = 20;
  const padT = 22;
  const padB = 34;

  const vqeBounds = vqeData
    ? (() => {
        const es = vqeData.points.map((p) => p.energy);
        return { minE: Math.min(...es, vqeData.exact_e0) - 0.06, maxE: Math.max(...es) + 0.06 };
      })()
    : { minE: -1.9, maxE: -0.2 };

  const xOfTheta = (t: number) =>
    padL + ((t + Math.PI) / (2 * Math.PI)) * (vqeW - padL - padR);
  const yOfEnergy = (e: number) =>
    vqeH -
    padB -
    ((e - vqeBounds.minE) / (vqeBounds.maxE - vqeBounds.minE)) * (vqeH - padT - padB);

  const currentApproxEnergy = vqeData
    ? vqeData.points.reduce((best, pt) =>
        Math.abs(pt.theta - theta) < Math.abs(best.theta - theta) ? pt : best,
      ).energy
    : -1.8;

  const currentErrorMha: number | null =
    lastStep && Math.abs(lastStep.next_theta - theta) < 1e-4
      ? lastStep.error_mha
      : vqeData
        ? Math.abs(currentApproxEnergy - vqeData.exact_e0) * 1000
        : null;

  useEffect(() => {
    const ready = mode === 'vqe_h2' ? vqeData !== null : qaoaPoint !== null;
    onStateChange?.({
      mode,
      ready,
      errorMha: currentErrorMha,
      withinChemicalAccuracy: currentErrorMha !== null && currentErrorMha <= 1.6,
      qaoaCutProb: qaoaPoint?.cut_probability ?? 0,
    });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [mode, vqeData, currentErrorMha, qaoaPoint]);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.15rem' }}>
      {/* Mode Switcher */}
      <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
        <button
          type="button"
          className="gate-btn"
          aria-pressed={mode === 'vqe_h2'}
          onClick={() => setMode('vqe_h2')}
        >
          {lang === 'es' ? '1D VQE: Molécula H₂ (Parameter-Shift)' : '1D VQE: H₂ Molecule (Parameter-Shift)'}
        </button>
        <button
          type="button"
          className="gate-btn"
          aria-pressed={mode === 'qaoa_k3'}
          onClick={() => setMode('qaoa_k3')}
        >
          {lang === 'es' ? '2D QAOA: MaxCut en Grafo K₃' : '2D QAOA: MaxCut on K₃ Graph'}
        </button>
      </div>

      {loadError && (
        <div className="card-panel" role="alert" style={{ color: 'var(--rose)' }}>
          {loadError}
        </div>
      )}

      {((mode === 'vqe_h2' && !vqeData) || (mode === 'qaoa_k3' && !qaoaData)) && !loadError && (
        <div className="card-panel">
          <p style={{ color: 'var(--text-muted)', margin: 0 }}>
            {lang === 'es' ? 'Calculando paisaje variacional...' : 'Computing variational landscape...'}
          </p>
        </div>
      )}

      {/* Mode 1: H2 VQE */}
      {mode === 'vqe_h2' && vqeData && (
        <div className="lab-grid-2">
          <div className="card-panel">
            <h3 style={{ margin: '0 0 0.65rem', fontSize: '1.02rem' }}>
              {lang === 'es' ? 'Curva de Energía Variacional E(θ): H₂ STO-3G' : 'Variational Energy Curve E(θ): H₂ STO-3G'}
            </h3>
            <div
              className="landscape-svg-wrap"
              role="application"
              tabIndex={0}
              aria-label={t('vqeCurveAria')}
              onKeyDown={(e) => {
                if (!vqeData || vqeData.points.length === 0) return;
                if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
                  e.preventDefault();
                  let bestIdx = 0;
                  let bestDiff = Infinity;
                  vqeData.points.forEach((pt, idx) => {
                    const diff = Math.abs(pt.theta - theta);
                    if (diff < bestDiff) {
                      bestDiff = diff;
                      bestIdx = idx;
                    }
                  });
                  const nextIdx =
                    e.key === 'ArrowRight'
                      ? Math.min(vqeData.points.length - 1, bestIdx + 1)
                      : Math.max(0, bestIdx - 1);
                  selectVqeTheta(vqeData.points[nextIdx].theta);
                } else if (e.key === 'Home') {
                  e.preventDefault();
                  selectVqeTheta(0);
                } else if (e.key === 'End') {
                  e.preventDefault();
                  selectVqeTheta(vqeData.optimal_theta);
                }
              }}
            >
              <svg width={vqeW} height={vqeH} viewBox={`0 0 ${vqeW} ${vqeH}`} role="img" aria-label={t('vqeCurveAria')}>
                {/* Chemical Accuracy green band around exact_e0 (1.6 mHa physical threshold, min 2px hairline for visibility) */}
                <rect
                  x={padL}
                  y={yOfEnergy(vqeData.exact_e0 + vqeData.chemical_accuracy_ha)}
                  width={vqeW - padL - padR}
                  height={Math.max(
                    2,
                    yOfEnergy(vqeData.exact_e0) - yOfEnergy(vqeData.exact_e0 + vqeData.chemical_accuracy_ha),
                  )}
                  fill="var(--emerald)"
                  fillOpacity="0.28"
                />
                {/* Exact E0 reference line */}
                <line
                  x1={padL}
                  y1={yOfEnergy(vqeData.exact_e0)}
                  x2={vqeW - padR}
                  y2={yOfEnergy(vqeData.exact_e0)}
                  stroke="var(--emerald)"
                  strokeDasharray="5 4"
                  strokeWidth="1.5"
                />
                <text
                  x={padL + 6}
                  y={yOfEnergy(vqeData.exact_e0) - 6}
                  fontSize="10"
                  fill="var(--emerald)"
                  fontFamily="var(--font-mono)"
                >
                  Exact E₀ = {vqeData.exact_e0.toFixed(4)} Ha
                </text>

                {/* Axes */}
                <line x1={padL} y1={padT} x2={padL} y2={vqeH - padB} stroke="var(--border-strong)" />
                <line x1={padL} y1={vqeH - padB} x2={vqeW - padR} y2={vqeH - padB} stroke="var(--border-strong)" />

                <text x={xOfTheta(-Math.PI)} y={vqeH - 12} textAnchor="middle" fontSize="10" fill="var(--text-muted)" fontFamily="var(--font-mono)">
                  −π
                </text>
                <text x={xOfTheta(0)} y={vqeH - 12} textAnchor="middle" fontSize="10" fill="var(--text-muted)" fontFamily="var(--font-mono)">
                  0 (HF)
                </text>
                <text x={xOfTheta(Math.PI)} y={vqeH - 12} textAnchor="middle" fontSize="10" fill="var(--text-muted)" fontFamily="var(--font-mono)">
                  +π
                </text>

                {/* VQE Curve Polyline */}
                <polyline
                  points={vqeData.points.map((pt) => `${xOfTheta(pt.theta).toFixed(1)},${yOfEnergy(pt.energy).toFixed(1)}`).join(' ')}
                  fill="none"
                  stroke="var(--accent)"
                  strokeWidth="2.8"
                />

                {/* Clickable curve targets */}
                {vqeData.points.map((pt) => (
                  <circle
                    key={pt.theta}
                    cx={xOfTheta(pt.theta)}
                    cy={yOfEnergy(pt.energy)}
                    r="5.5"
                    fill="transparent"
                    style={{ cursor: 'pointer' }}
                    onClick={() => selectVqeTheta(pt.theta)}
                  />
                ))}

                {/* Trajectory dots */}
                {trajectory.map((pt, i) => (
                  <circle
                    key={`tr-${i}`}
                    cx={xOfTheta(pt.theta)}
                    cy={yOfEnergy(pt.energy)}
                    r="3.5"
                    fill="var(--violet)"
                    fillOpacity="0.8"
                  />
                ))}

                {/* Current theta marker */}
                <circle
                  cx={xOfTheta(theta)}
                  cy={yOfEnergy(
                    lastStep && Math.abs(lastStep.next_theta - theta) < 1e-3
                      ? lastStep.next_energy
                      : currentApproxEnergy,
                  )}
                  r="7"
                  fill="var(--rose)"
                  stroke="var(--surface)"
                  strokeWidth="2"
                />
              </svg>
            </div>
            <p id="qaoa-kbd-hint" className="field-hint" style={{ marginTop: '0.45rem' }}>
              {t('qaoaKeyboardHint')}
            </p>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 170px), 1fr))', gap: '0.65rem', marginTop: '0.55rem' }}>
              <div style={{ display: 'grid', gap: '0.2rem', fontSize: '0.82rem' }}>
                <label htmlFor="qaoa-gamma">γ = {selectedGamma.toFixed(2)} rad</label>
                <input
                  id="qaoa-gamma"
                  type="range"
                  min={0}
                  max={Math.PI}
                  step="0.05"
                  value={selectedGamma}
                  onChange={(e) => void selectQaoaAngles(Number(e.target.value), selectedBeta)}
                />
              </div>
              <div style={{ display: 'grid', gap: '0.2rem', fontSize: '0.82rem' }}>
                <label htmlFor="qaoa-beta">β = {selectedBeta.toFixed(2)} rad</label>
                <input
                  id="qaoa-beta"
                  type="range"
                  min={0}
                  max={Math.PI / 2}
                  step="0.05"
                  value={selectedBeta}
                  onChange={(e) => void selectQaoaAngles(selectedGamma, Number(e.target.value))}
                />
              </div>
            </div>
          </div>

          <div className="card-panel" style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
            <h3 style={{ margin: 0, fontSize: '1.02rem' }}>
              {lang === 'es' ? 'Optimizador Híbrido Parameter-Shift' : 'Parameter-Shift Gradient Optimizer'}
            </h3>

            <div style={{ display: 'grid', gap: '0.25rem', fontSize: '0.86rem' }}>
              <label htmlFor="vqe-theta">θ = {theta.toFixed(4)} rad</label>
              <input
                id="vqe-theta"
                type="range"
                min={-Math.PI}
                max={Math.PI}
                step="0.02"
                value={theta}
                onChange={(e) => setTheta(Number(e.target.value))}
              />
            </div>

            <div style={{ display: 'grid', gap: '0.25rem', fontSize: '0.86rem' }}>
              <label htmlFor="vqe-lr">Learning Rate (η) = {lr.toFixed(2)}</label>
              <input
                id="vqe-lr"
                type="range"
                min="0.2"
                max="1.2"
                step="0.1"
                value={lr}
                onChange={(e) => setLr(Number(e.target.value))}
              />
            </div>

            <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
              <button type="button" className="btn-primary" onClick={handleGradientStep} disabled={autoRunning}>
                <Play size={14} />
                {lang === 'es' ? 'Paso Parameter-Shift' : 'Parameter-Shift Step'}
              </button>
              <button type="button" className="btn-secondary" onClick={handleAutoOptimize} disabled={autoRunning}>
                <Sparkles size={14} />
                {autoRunning
                  ? lang === 'es'
                    ? 'Optimizando...'
                    : 'Optimizing...'
                  : lang === 'es'
                    ? 'Auto-optimizar'
                    : 'Auto-optimize'}
              </button>
              <button
                type="button"
                className="icon-btn"
                onClick={() => {
                  autoCancelRef.current = true;
                  setTheta(1.6);
                  setLastStep(null);
                  setTrajectory([]);
                }}
              >
                <RotateCcw size={13} />
                θ = 1.6
              </button>
            </div>

            <div
              style={{
                padding: '0.85rem',
                borderRadius: 'var(--radius-sm)',
                background: 'var(--surface-alt)',
                fontFamily: 'var(--font-mono)',
                fontSize: '0.82rem',
                display: 'grid',
                gap: '0.35rem',
              }}
            >
              <div>
                <strong>Exact E₀:</strong> {vqeData.exact_e0.toFixed(6)} Ha (opt θ = {vqeData.optimal_theta.toFixed(3)})
              </div>
              <div>
                <strong>Hartree–Fock (θ=0):</strong> {vqeData.hf_energy.toFixed(6)} Ha
              </div>
              {lastStep && (
                <>
                  <div>
                    <strong>∂E/∂θ (Shift ±π/2):</strong> {lastStep.gradient.toFixed(5)}
                  </div>
                  <div>
                    <strong>E(θ_next):</strong> {lastStep.next_energy.toFixed(6)} Ha (Δ = {lastStep.error_mha.toFixed(2)} mHa)
                  </div>
                </>
              )}
              <div style={{ color: currentErrorMha !== null && currentErrorMha <= 1.6 ? 'var(--emerald)' : 'var(--amber)', fontWeight: 700 }}>
                {currentErrorMha !== null && currentErrorMha <= 1.6
                  ? lang === 'es'
                    ? '¡Dentro de Precisión Química (≤ 1.6 mHa) ✓!'
                    : 'Within Chemical Accuracy (≤ 1.6 mHa) ✓!'
                  : lang === 'es'
                    ? 'Fuera de precisión química (> 1.6 mHa), ejecuta pasos de gradiente'
                    : 'Above chemical accuracy (> 1.6 mHa), take gradient steps'}
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Mode 2: QAOA K3 MaxCut */}
      {mode === 'qaoa_k3' && qaoaData && (
        <div className="lab-grid-2">
          <div className="card-panel">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem', marginBottom: '0.65rem' }}>
              <h3 style={{ margin: 0, fontSize: '1.02rem' }}>
                {lang === 'es' ? 'Mapa de Calor 2D P_cut(γ, β): QAOA p=1 (K₃)' : '2D Heatmap P_cut(γ, β): QAOA p=1 (K₃)'}
              </h3>
              <div style={{ display: 'flex', gap: '0.4rem' }}>
                <button
                  type="button"
                  className="icon-btn"
                  onClick={() => selectQaoaAngles(0, 0)}
                >
                  {lang === 'es' ? 'Uniforme (0, 0)' : 'Uniform (0, 0)'}
                </button>
                <button
                  type="button"
                  className="icon-btn"
                  onClick={() => selectQaoaAngles(qaoaData.best_gamma, qaoaData.best_beta)}
                >
                  {lang === 'es' ? 'Óptimo' : 'Optimal'} ({(qaoaData.best_cut_prob * 100).toFixed(1)}%)
                </button>
              </div>
            </div>

            <div
              className="landscape-svg-wrap"
              role="application"
              tabIndex={0}
              aria-label={t('qaoaHeatmapAria')}
              aria-describedby="qaoa-kbd-hint"
              onKeyDown={(e) => {
                if (!qaoaData || qaoaData.gammas.length === 0 || qaoaData.betas.length === 0) return;
                const nearestIdx = (arr: number[], val: number) => {
                  let best = 0;
                  let dist = Infinity;
                  arr.forEach((v, i) => {
                    const d = Math.abs(v - val);
                    if (d < dist) {
                      dist = d;
                      best = i;
                    }
                  });
                  return best;
                };
                const gi = nearestIdx(qaoaData.gammas, selectedGamma);
                const bi = nearestIdx(qaoaData.betas, selectedBeta);
                if (e.key === 'ArrowRight') {
                  e.preventDefault();
                  void selectQaoaAngles(
                    qaoaData.gammas[Math.min(qaoaData.gammas.length - 1, gi + 1)],
                    qaoaData.betas[bi],
                  );
                } else if (e.key === 'ArrowLeft') {
                  e.preventDefault();
                  void selectQaoaAngles(qaoaData.gammas[Math.max(0, gi - 1)], qaoaData.betas[bi]);
                } else if (e.key === 'ArrowUp') {
                  e.preventDefault();
                  void selectQaoaAngles(
                    qaoaData.gammas[gi],
                    qaoaData.betas[Math.min(qaoaData.betas.length - 1, bi + 1)],
                  );
                } else if (e.key === 'ArrowDown') {
                  e.preventDefault();
                  void selectQaoaAngles(qaoaData.gammas[gi], qaoaData.betas[Math.max(0, bi - 1)]);
                } else if (e.key === 'Home') {
                  e.preventDefault();
                  void selectQaoaAngles(0, 0);
                } else if (e.key === 'End') {
                  e.preventDefault();
                  void selectQaoaAngles(qaoaData.best_gamma, qaoaData.best_beta);
                }
              }}
            >
              <svg width="460" height="320" viewBox="0 0 460 320" role="img" aria-label={t('qaoaHeatmapAria')}>
                {(() => {
                  const nG = qaoaData.gammas.length;
                  const nB = qaoaData.betas.length;
                  const marginL = 46;
                  const plotW = 396;
                  const plotH = 264;
                  const cw = plotW / nG;
                  const ch = plotH / nB;

                  return (
                    <>
                      {qaoaData.betas.map((bVal, bi) =>
                        qaoaData.gammas.map((gVal, gi) => {
                          const p = qaoaData.grid[bi][gi];
                          const x = marginL + gi * cw;
                          const y = 14 + (nB - 1 - bi) * ch;
                          const isSel =
                            Math.abs(gVal - selectedGamma) < 0.08 &&
                            Math.abs(bVal - selectedBeta) < 0.06;
                          return (
                            <rect
                              key={`${bi}-${gi}`}
                              x={x}
                              y={y}
                              width={cw + 0.5}
                              height={ch + 0.5}
                              fill={heatColor(p)}
                              stroke={isSel ? 'var(--surface)' : undefined}
                              strokeWidth={isSel ? 2 : 0}
                              style={{ cursor: 'pointer' }}
                              onClick={() => selectQaoaAngles(gVal, bVal)}
                            >
                              <title>
                                γ={gVal.toFixed(2)}, β={bVal.toFixed(2)} → P_cut={(p * 100).toFixed(1)}%
                              </title>
                            </rect>
                          );
                        }),
                      )}

                      <text x={marginL + plotW / 2} y={306} textAnchor="middle" fontSize="11" fill="var(--text-muted)" fontFamily="var(--font-mono)">
                        γ ∈ [0, π]
                      </text>
                      <text
                        x={16}
                        y={14 + plotH / 2}
                        textAnchor="middle"
                        fontSize="11"
                        fill="var(--text-muted)"
                        fontFamily="var(--font-mono)"
                        transform={`rotate(-90 16 ${14 + plotH / 2})`}
                      >
                        β ∈ [0, π/2]
                      </text>
                    </>
                  );
                })()}
              </svg>
            </div>
            <p id="qaoa-kbd-hint" className="field-hint" style={{ marginTop: '0.45rem' }}>
              {t('qaoaKeyboardHint')}
            </p>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 170px), 1fr))', gap: '0.65rem', marginTop: '0.55rem' }}>
              <div style={{ display: 'grid', gap: '0.2rem', fontSize: '0.82rem' }}>
                <label htmlFor="qaoa-gamma">γ = {selectedGamma.toFixed(2)} rad</label>
                <input
                  id="qaoa-gamma"
                  type="range"
                  min={0}
                  max={Math.PI}
                  step="0.05"
                  value={selectedGamma}
                  onChange={(e) => void selectQaoaAngles(Number(e.target.value), selectedBeta)}
                />
              </div>
              <div style={{ display: 'grid', gap: '0.2rem', fontSize: '0.82rem' }}>
                <label htmlFor="qaoa-beta">β = {selectedBeta.toFixed(2)} rad</label>
                <input
                  id="qaoa-beta"
                  type="range"
                  min={0}
                  max={Math.PI / 2}
                  step="0.05"
                  value={selectedBeta}
                  onChange={(e) => void selectQaoaAngles(selectedGamma, Number(e.target.value))}
                />
              </div>
            </div>
          </div>

          <div className="card-panel" style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
            <h3 style={{ margin: 0, fontSize: '1.02rem' }}>
              {lang === 'es' ? 'Distribución de Cortes MaxCut en K₃' : 'K₃ MaxCut Bitstring Distribution'}
            </h3>

            {qaoaPoint && (
              <>
                <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                  <span className="impact-pill">
                    P(MaxCut) = {(qaoaPoint.cut_probability * 100).toFixed(2)}%
                  </span>
                  <span className="badge-chip">
                    ⟨C⟩ = {qaoaPoint.expected_cut_edges.toFixed(3)} / 2.00{' '}
                    {lang === 'es' ? 'aristas' : 'edges'}
                  </span>
                  <span className="mini-tag">
                    γ={qaoaPoint.gamma.toFixed(2)}, β={qaoaPoint.beta.toFixed(2)}
                  </span>
                </div>

                <div>
                  {qaoaPoint.probabilities.map((entry) => (
                    <div key={entry.bitstring} className="histogram-row">
                      <span>
                        |{entry.bitstring}⟩ {entry.is_max_cut ? '✓' : ''}
                      </span>
                      <div className="bar-track">
                        <div
                          className="bar-ideal"
                          style={{
                            width: `${entry.prob * 100}%`,
                            background: entry.is_max_cut ? 'var(--emerald)' : 'var(--rose)',
                          }}
                        />
                      </div>
                      <span>
                        {(entry.prob * 100).toFixed(1)}% ({entry.cut_edges}e)
                      </span>
                    </div>
                  ))}
                </div>
              </>
            )}

            <p style={{ margin: 0, fontSize: '0.82rem', color: 'var(--text-muted)' }}>
              {lang === 'es'
                ? 'En el triángulo K₃ cualquier corte máximo separa 1 vértice de los otros 2 (estados verdes con 2 aristas cortadas). Los estados 000 y 111 cortan 0 aristas.'
                : 'On triangle graph K₃ every optimal cut splits 1 vertex from 2 (green states = 2 cut edges). States 000 and 111 cut 0 edges.'}
            </p>
          </div>
        </div>
      )}
    </div>
  );
});
