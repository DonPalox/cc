import React, { useEffect, useRef, useState } from 'react';
import { Pause, Play, Plus, RotateCcw, Save, SkipBack, SkipForward } from 'lucide-react';
import { api } from '../../api/client';
import { useLanguage } from '../../i18n/LanguageContext';
import type {
  CircuitPreset,
  GateSpec,
  NoiseConfig,
  SavedCircuitRecord,
  SimulationResponse,
} from '../../types';
import { CircleNotationPanel } from './CircleNotationPanel';
import { CircuitCanvasSVG } from './CircuitCanvasSVG';
import { DensityMatrixHeatmap } from './DensityMatrixHeatmap';
import { QSphere3D } from './QSphere3D';

export type CircuitResultTab =
  | 'histogram'
  | 'circles'
  | 'density'
  | 'qsphere'
  | 'statevector'
  | 'bloch'
  | 'qasm';

interface CircuitStudioProps {
  initialPresetId?: string | null;
  initialNoiseEnabled?: boolean;
  initialResultTab?: string | null;
  compact?: boolean;
  savedCircuits?: SavedCircuitRecord[];
  onSavedCircuitsChanged?: () => void;
  onStateChange?: (payload: {
    gates: GateSpec[];
    simResult: SimulationResponse | null;
    noise: NoiseConfig;
  }) => void;
}

const DEFAULT_NOISE: NoiseConfig = {
  enabled: false,
  depolarizing_1q: 0.002,
  depolarizing_2q: 0.015,
  readout_error: 0.02,
  t1_us: 120,
  t2_us: 90,
};

function normalizeTab(tab?: string | null): CircuitResultTab {
  if (tab === 'circles') return 'circles';
  if (tab === 'density') return 'density';
  if (tab === 'qsphere') return 'qsphere';
  if (tab === 'statevector') return 'statevector';
  if (tab === 'bloch') return 'bloch';
  if (tab === 'qasm') return 'qasm';
  return 'histogram';
}

export const CircuitStudio: React.FC<CircuitStudioProps> = React.memo(({
  initialPresetId,
  initialNoiseEnabled = false,
  initialResultTab = null,
  compact = false,
  savedCircuits = [],
  onSavedCircuitsChanged,
  onStateChange,
}) => {
  const { lang, pick, t } = useLanguage();
  const [presets, setPresets] = useState<CircuitPreset[]>([]);
  const [numQubits, setNumQubits] = useState<number>(2);
  const [gates, setGates] = useState<GateSpec[]>([
    { name: 'h', targets: [0] },
    { name: 'cx', targets: [0, 1] },
  ]);
  const [shots, setShots] = useState<number>(1024);
  const [noise, setNoise] = useState<NoiseConfig>({
    ...DEFAULT_NOISE,
    enabled: Boolean(initialNoiseEnabled),
  });
  const [autoSim, setAutoSim] = useState<boolean>(true);

  const [simResult, setSimResult] = useState<SimulationResponse | null>(null);
  const [simError, setSimError] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(false);
  const [saveName, setSaveName] = useState<string>('');
  const [resultTab, setResultTab] = useState<CircuitResultTab>(() =>
    normalizeTab(initialResultTab),
  );

  // Step-through state: null means final state; 0..snapshots.length-1 means step index
  const [stepCursor, setStepCursor] = useState<number | null>(null);
  const [isPlayingSteps, setIsPlayingSteps] = useState<boolean>(false);
  const initialLoadedRef = useRef<boolean>(false);
  const simAbortRef = useRef<AbortController | null>(null);

  useEffect(() => {
    return () => {
      simAbortRef.current?.abort();
    };
  }, []);

  const runSimulation = async (
    nextQ = numQubits,
    nextGates = gates,
    nextShots = shots,
    nextNoise = noise,
  ) => {
    simAbortRef.current?.abort();
    const controller = new AbortController();
    simAbortRef.current = controller;
    setLoading(true);
    setSimError('');
    try {
      const res = await api.simulateCircuit(
        {
          num_qubits: nextQ,
          gates: nextGates,
          shots: nextShots,
          noise: nextNoise,
        },
        controller.signal,
      );
      if (controller.signal.aborted) return;
      setSimResult(res);
      setStepCursor(null);
      onStateChange?.({ gates: nextGates, simResult: res, noise: nextNoise });
    } catch (err) {
      if (controller.signal.aborted || (err as { name?: string })?.name === 'AbortError') return;
      setSimError(String(err));
    } finally {
      if (!controller.signal.aborted) {
        setLoading(false);
      }
    }
  };

  useEffect(() => {
    setResultTab(normalizeTab(initialResultTab));
  }, [initialResultTab]);

  useEffect(() => {
    const controller = new AbortController();
    const nextNoise = { ...noise, enabled: Boolean(initialNoiseEnabled) };
    setNoise(nextNoise);
    api
      .getPresets(controller.signal)
      .then((res) => {
        if (controller.signal.aborted) return;
        setPresets(res.circuits);
        const chosen =
          res.circuits.find((c) => c.id === initialPresetId) || res.circuits[0];
        if (chosen) {
          setNumQubits(chosen.num_qubits);
          setGates(chosen.gates);
          initialLoadedRef.current = true;
          runSimulation(chosen.num_qubits, chosen.gates, shots, nextNoise);
        }
      })
      .catch((err) => {
        if (controller.signal.aborted || (err as { name?: string })?.name === 'AbortError') return;
        setSimError(String(err));
      });
    return () => {
      controller.abort();
      simAbortRef.current?.abort();
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [initialPresetId, initialNoiseEnabled]);

  // Debounced auto-simulation when gates or noise parameters change
  useEffect(() => {
    if (!initialLoadedRef.current) return;
    if (!autoSim || numQubits > 5) return;
    const timer = window.setTimeout(() => {
      runSimulation(numQubits, gates, shots, noise);
    }, 240);
    return () => window.clearTimeout(timer);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [gates, numQubits, noise, autoSim]);

  const snapshots = simResult?.step_snapshots ?? [];
  const maxStep = Math.max(0, snapshots.length - 1);
  const effectiveStep = stepCursor !== null ? Math.min(stepCursor, maxStep) : maxStep;
  const activeSnapshot = snapshots[effectiveStep] ?? null;

  useEffect(() => {
    if (!isPlayingSteps) return;
    if (snapshots.length <= 1) {
      setIsPlayingSteps(false);
      return;
    }
    const timer = window.setInterval(() => {
      setStepCursor((prev) => {
        const cur = prev ?? 0;
        if (cur >= snapshots.length - 1) {
          setIsPlayingSteps(false);
          return null;
        }
        return cur + 1;
      });
    }, 750);
    return () => window.clearInterval(timer);
  }, [isPlayingSteps, snapshots.length]);

  const loadPreset = (preset: CircuitPreset) => {
    setNumQubits(preset.num_qubits);
    setGates(preset.gates);
    setStepCursor(null);
    runSimulation(preset.num_qubits, preset.gates, shots, noise);
  };

  const handleSaveCircuit = async () => {
    const trimmed = saveName.trim();
    if (!trimmed) return;
    await api.saveCircuit({
      name: trimmed,
      description: `${numQubits} qubits · ${gates.length} gates`,
      num_qubits: numQubits,
      gates,
      noise,
    });
    setSaveName('');
    onSavedCircuitsChanged?.();
  };

  const allBitstrings = simResult
    ? Array.from(
        new Set([
          ...Object.keys(simResult.ideal_counts),
          ...Object.keys(simResult.noisy_counts || {}),
        ]),
      ).sort()
    : [];

  const displayStatevector = activeSnapshot ? activeSnapshot.statevector : simResult?.statevector ?? [];
  const displayBlochVectors = activeSnapshot ? activeSnapshot.bloch_vectors : simResult?.bloch_vectors ?? [];
  const activeGateIndex =
    stepCursor !== null && activeSnapshot ? (activeSnapshot.gate_index ?? null) : null;
  const stepLabel = activeSnapshot
    ? `${lang === 'es' ? 'Paso' : 'Step'} ${activeSnapshot.step_index}/${maxStep}: ${activeSnapshot.gate_label}`
    : undefined;

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: compact ? '0.9rem' : '1.25rem' }}>
      {/* Algorithm Presets Bar */}
      {!compact && (
        <div className="card-panel">
          <strong style={{ display: 'block', marginBottom: '0.5rem' }}>
            {lang === 'es' ? 'Presets de Algoritmos y Protocolos' : 'Algorithm & Protocol Presets'}
          </strong>
          <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap' }}>
            {presets.map((p) => (
              <button
                key={p.id}
                type="button"
                className="gate-btn"
                title={pick(p.description)}
                onClick={() => loadPreset(p)}
              >
                {pick(p.title)}
              </button>
            ))}
          </div>
        </div>
      )}

      <div className="lab-grid-2">
        {/* Composer Controls */}
        <div className="card-panel" style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem' }}>
            <h3 style={{ margin: 0, fontSize: '1.05rem' }}>
              {lang === 'es' ? 'Constructor de Circuito' : 'Circuit Composer'} ({numQubits} qubits)
            </h3>
            <div style={{ display: 'flex', gap: '0.4rem', alignItems: 'center', flexWrap: 'wrap' }}>
              <label style={{ fontSize: '0.78rem', display: 'inline-flex', alignItems: 'center', gap: '0.3rem', color: 'var(--text-muted)' }}>
                <input
                  type="checkbox"
                  checked={autoSim}
                  onChange={(e) => setAutoSim(e.target.checked)}
                />
                Auto-Sim
              </label>
              <button
                type="button"
                className="icon-btn"
                onClick={() => {
                  if (numQubits > 1) {
                    const next = numQubits - 1;
                    setNumQubits(next);
                    setGates((prev) => prev.filter((g) => g.targets.every((q) => q < next)));
                  }
                }}
              >
                − Qubit
              </button>
              <button
                type="button"
                className="icon-btn"
                onClick={() => numQubits < 6 && setNumQubits(numQubits + 1)}
              >
                <Plus size={14} /> Qubit
              </button>
            </div>
          </div>

          <CircuitCanvasSVG
            numQubits={numQubits}
            gates={gates}
            activeGateIndex={activeGateIndex}
            onAddGate={(spec) => setGates((prev) => [...prev, spec])}
            onRemoveGate={(idx) => setGates((prev) => prev.filter((_, i) => i !== idx))}
            onClear={() => setGates([])}
          />

          {/* Step-Through Scrubber Bar */}
          {snapshots.length > 1 && (
            <div className="step-scrubber-bar">
              <strong style={{ fontSize: '0.8rem', fontFamily: 'var(--font-mono)' }}>
                {lang === 'es' ? 'Paso a Paso:' : 'Step-Through:'}
              </strong>
              <button
                type="button"
                className="icon-btn"
                title={lang === 'es' ? 'Estado inicial |0…0⟩' : 'Initial state |0…0⟩'}
                onClick={() => {
                  setIsPlayingSteps(false);
                  setStepCursor(0);
                  if (resultTab === 'histogram') setResultTab('circles');
                }}
              >
                <RotateCcw size={13} />
              </button>
              <button
                type="button"
                className="icon-btn"
                title={lang === 'es' ? 'Paso anterior' : 'Previous gate'}
                onClick={() => {
                  setIsPlayingSteps(false);
                  setStepCursor(Math.max(0, effectiveStep - 1));
                  if (resultTab === 'histogram') setResultTab('circles');
                }}
              >
                <SkipBack size={13} />
              </button>
              <button
                type="button"
                className="icon-btn"
                title={isPlayingSteps ? 'Pause' : 'Play'}
                onClick={() => {
                  if (!isPlayingSteps && effectiveStep >= maxStep) {
                    setStepCursor(0);
                  }
                  if (resultTab === 'histogram') setResultTab('circles');
                  setIsPlayingSteps((p) => !p);
                }}
              >
                {isPlayingSteps ? <Pause size={13} /> : <Play size={13} />}
              </button>
              <button
                type="button"
                className="icon-btn"
                title={lang === 'es' ? 'Siguiente compuerta' : 'Next gate'}
                onClick={() => {
                  setIsPlayingSteps(false);
                  const next = Math.min(maxStep, effectiveStep + 1);
                  setStepCursor(next === maxStep ? null : next);
                  if (resultTab === 'histogram') setResultTab('circles');
                }}
              >
                <SkipForward size={13} />
              </button>
              <input
                type="range"
                min={0}
                max={maxStep}
                step={1}
                value={effectiveStep}
                aria-label={lang === 'es' ? 'Cursor de paso del circuito' : 'Circuit step cursor'}
                style={{ flex: 1, minWidth: '90px' }}
                onChange={(e) => {
                  setIsPlayingSteps(false);
                  const val = Number(e.target.value);
                  setStepCursor(val === maxStep ? null : val);
                  if (resultTab === 'histogram') setResultTab('circles');
                }}
              />
              <span style={{ fontSize: '0.78rem', fontFamily: 'var(--font-mono)', fontWeight: 600 }}>
                {stepLabel}
              </span>
            </div>
          )}

          {/* Physical Noise Controls */}
          <div
            style={{
              padding: '0.85rem',
              borderRadius: 'var(--radius-sm)',
              background: 'var(--surface-alt)',
              border: '1px solid var(--border)',
              display: 'grid',
              gap: '0.55rem',
            }}
          >
            <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', fontWeight: 600 }}>
              <input
                type="checkbox"
                checked={noise.enabled}
                onChange={(e) => setNoise({ ...noise, enabled: e.target.checked })}
              />
              {t('noiseToggleLabel')}
            </label>
            {noise.enabled && (
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(140px, 1fr))', gap: '0.5rem', fontSize: '0.82rem' }}>
                <label>
                  2Q Depol ({(noise.depolarizing_2q * 100).toFixed(1)}%)
                  <input
                    type="range"
                    min="0"
                    max="0.15"
                    step="0.005"
                    value={noise.depolarizing_2q}
                    onChange={(e) => setNoise({ ...noise, depolarizing_2q: Number(e.target.value) })}
                  />
                </label>
                <label>
                  Readout ({(noise.readout_error * 100).toFixed(1)}%)
                  <input
                    type="range"
                    min="0"
                    max="0.15"
                    step="0.005"
                    value={noise.readout_error}
                    onChange={(e) => setNoise({ ...noise, readout_error: Number(e.target.value) })}
                  />
                </label>
                <label>
                  T1 ({noise.t1_us} µs)
                  <input
                    type="range"
                    min="10"
                    max="400"
                    step="10"
                    value={noise.t1_us}
                    onChange={(e) => setNoise({ ...noise, t1_us: Number(e.target.value) })}
                  />
                </label>
                <label>
                  T2 ({noise.t2_us} µs)
                  <input
                    type="range"
                    min="10"
                    max="400"
                    step="10"
                    value={noise.t2_us}
                    onChange={(e) => setNoise({ ...noise, t2_us: Number(e.target.value) })}
                  />
                </label>
              </div>
            )}
          </div>

          {/* Shots, Run & Save */}
          <div style={{ display: 'flex', gap: '0.6rem', flexWrap: 'wrap', alignItems: 'center' }}>
            <label style={{ fontSize: '0.86rem' }}>
              Shots:{' '}
              <select
                className="input-field"
                style={{ minWidth: '88px', padding: '0.35rem 0.5rem' }}
                value={shots}
                onChange={(e) => setShots(Number(e.target.value))}
              >
                {[256, 1024, 2048, 4096].map((s) => (
                  <option key={s} value={s}>
                    {s}
                  </option>
                ))}
              </select>
            </label>
            <button
              type="button"
              className="btn-primary"
              onClick={() => runSimulation()}
              disabled={loading}
            >
              <Play size={15} />
              {t('runSimBtn')}
            </button>
          </div>

          {!compact && (
            <>
              <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                <input
                  type="text"
                  className="input-field"
                  style={{ flex: 1, minWidth: '160px' }}
                  placeholder={t('circuitNamePlaceholder')}
                  value={saveName}
                  onChange={(e) => setSaveName(e.target.value)}
                />
                <button type="button" className="btn-secondary" onClick={handleSaveCircuit}>
                  <Save size={15} />
                  {t('saveCircuitBtn')}
                </button>
              </div>

              {savedCircuits.length > 0 && (
                <div style={{ fontSize: '0.84rem' }}>
                  <strong>{lang === 'es' ? 'Circuitos guardados (SQLite):' : 'Saved circuits (SQLite):'}</strong>
                  <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem', marginTop: '0.35rem' }}>
                    {savedCircuits.map((sc) => (
                      <span key={sc.id} className="mini-tag" style={{ display: 'inline-flex', alignItems: 'center', gap: '0.35rem' }}>
                        <button
                          type="button"
                          style={{ background: 'none', border: 'none', padding: 0, fontWeight: 600 }}
                          onClick={() => {
                            setNumQubits(sc.num_qubits);
                            setGates(sc.gates);
                            const mergedNoise = { ...DEFAULT_NOISE, ...sc.noise };
                            setNoise(mergedNoise);
                            runSimulation(sc.num_qubits, sc.gates, shots, mergedNoise);
                          }}
                        >
                          {sc.name}
                        </button>
                        <button
                          type="button"
                          aria-label={`Delete ${sc.name}`}
                          style={{ background: 'none', border: 'none', padding: 0, color: 'var(--rose)' }}
                          onClick={async () => {
                            await api.deleteCircuit(sc.id);
                            onSavedCircuitsChanged?.();
                          }}
                        >
                          ×
                        </button>
                      </span>
                    ))}
                  </div>
                </div>
              )}
            </>
          )}

          {simError && <p style={{ color: 'var(--rose)' }}>{simError}</p>}
        </div>

        {/* Simulation Results Panel */}
        <div className="card-panel">
          {simResult ? (
            <>
              <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem', marginBottom: '0.9rem' }}>
                <span className="badge-chip">Depth: {simResult.depth}</span>
                <span className="badge-chip">2Q Gates: {simResult.two_qubit_gates}</span>
                {stepCursor !== null && (
                  <span className="impact-pill">
                    {lang === 'es' ? 'Vista Paso a Paso Activa' : 'Step-Through Active'}: {stepLabel}
                  </span>
                )}
                {simResult.noise_metrics && (
                  <>
                    <span className="impact-pill">
                      Classical Fid: {(simResult.noise_metrics.classical_fidelity * 100).toFixed(1)}%
                    </span>
                    {simResult.noise_metrics.quantum_state_fidelity != null && (
                      <span className="badge-chip">
                        State F(ρ): {(simResult.noise_metrics.quantum_state_fidelity * 100).toFixed(1)}%
                      </span>
                    )}
                    <span className="mini-tag">
                      TVD: {simResult.noise_metrics.total_variation_distance}
                    </span>
                  </>
                )}
              </div>

              <div role="tablist" aria-label="Simulation outputs">
                {[
                  { id: 'histogram', label: lang === 'es' ? 'Histograma Aer' : 'Aer Histogram' },
                  { id: 'circles', label: lang === 'es' ? 'Discos de Fase' : 'Phase Clocks' },
                  { id: 'density', label: t('simTabDensity') },
                  { id: 'qsphere', label: t('simTabQSphere') },
                  { id: 'statevector', label: 'Statevector' },
                  { id: 'bloch', label: lang === 'es' ? 'Bloch y Entrelazamiento' : 'Bloch & Entanglement' },
                  { id: 'qasm', label: 'ASCII / OpenQASM 3' },
                ].map((tab, idx, arr) => (
                  <button
                    key={tab.id}
                    id={`sim-tab-${tab.id}`}
                    type="button"
                    role="tab"
                    aria-selected={resultTab === tab.id}
                    onClick={() => setResultTab(tab.id as CircuitResultTab)}
                    onKeyDown={(e) => {
                      let next: number;
                      if (e.key === 'ArrowRight') next = (idx + 1) % arr.length;
                      else if (e.key === 'ArrowLeft') next = (idx - 1 + arr.length) % arr.length;
                      else if (e.key === 'Home') next = 0;
                      else if (e.key === 'End') next = arr.length - 1;
                      else return;
                      e.preventDefault();
                      const nextId = arr[next].id as CircuitResultTab;
                      setResultTab(nextId);
                      document.getElementById(`sim-tab-${nextId}`)?.focus();
                    }}
                  >
                    {tab.label}
                  </button>
                ))}
              </div>

              <div role="tabpanel" aria-labelledby="sim-tab-histogram" hidden={resultTab !== 'histogram'}>
                <div className="tab-panel-body">
                  <div style={{ fontSize: '0.78rem', color: 'var(--text-muted)', marginBottom: '0.65rem' }}>
                    {lang === 'es'
                      ? 'Azul = Aer Ideal · Ámbar = Aer con Ruido Físico (orden bitstring Qiskit: q_{n-1}...q_0)'
                      : 'Blue = Ideal Aer · Amber = Noisy Physical Aer (Qiskit bitstring order: q_{n-1}...q_0)'}
                  </div>
                  {allBitstrings.map((bs) => {
                    const idealPct = ((simResult.ideal_counts[bs] || 0) / simResult.shots) * 100;
                    const noisyPct = simResult.noisy_counts
                      ? ((simResult.noisy_counts[bs] || 0) / simResult.shots) * 100
                      : null;
                    return (
                      <div key={bs} className="histogram-row">
                        <span>|{bs}⟩</span>
                        <div className="bar-track">
                          <div className="bar-ideal" style={{ width: `${idealPct}%` }} />
                          {noisyPct !== null && (
                            <div className="bar-noisy" style={{ width: `${noisyPct}%` }} />
                          )}
                        </div>
                        <span>
                          {idealPct.toFixed(1)}%
                          {noisyPct !== null ? ` / ${noisyPct.toFixed(1)}%` : ''}
                        </span>
                      </div>
                    );
                  })}
                </div>
              </div>

              <div role="tabpanel" aria-labelledby="sim-tab-circles" hidden={resultTab !== 'circles'}>
                <div className="tab-panel-body">
                  <CircleNotationPanel
                    statevector={displayStatevector}
                    stepLabel={stepLabel}
                  />
                </div>
              </div>

              <div role="tabpanel" aria-labelledby="sim-tab-density" hidden={resultTab !== 'density'}>
                <div className="tab-panel-body">
                  <DensityMatrixHeatmap
                    ideal={simResult.density_matrix_ideal}
                    noisy={simResult.density_matrix_noisy}
                    noiseMetrics={simResult.noise_metrics}
                    numQubits={simResult.num_qubits}
                  />
                </div>
              </div>

              <div role="tabpanel" aria-labelledby="sim-tab-qsphere" hidden={resultTab !== 'qsphere'}>
                <div className="tab-panel-body">
                  <QSphere3D
                    amplitudes={displayStatevector}
                    numQubits={simResult.num_qubits}
                  />
                </div>
              </div>

              <div role="tabpanel" aria-labelledby="sim-tab-statevector" hidden={resultTab !== 'statevector'}>
                <div className="tab-panel-body" style={{ maxHeight: '360px', overflowY: 'auto' }}>
                  {displayStatevector
                    .filter((a) => a.prob > 1e-5)
                    .map((a) => (
                      <div
                        key={a.bitstring}
                        style={{
                          display: 'flex',
                          justifyContent: 'space-between',
                          fontFamily: 'var(--font-mono)',
                          fontSize: '0.82rem',
                          padding: '0.35rem 0',
                          borderBottom: '1px solid var(--border)',
                        }}
                      >
                        <span>|{a.bitstring}⟩</span>
                        <span>
                          {a.re.toFixed(4)} {a.im >= 0 ? '+' : '−'} {Math.abs(a.im).toFixed(4)}i
                        </span>
                        <span>{(a.prob * 100).toFixed(2)}% (φ={a.phase_rad.toFixed(2)})</span>
                      </div>
                    ))}
                </div>
              </div>

              <div role="tabpanel" aria-labelledby="sim-tab-bloch" hidden={resultTab !== 'bloch'}>
                <div className="tab-panel-body" style={{ display: 'grid', gap: '0.65rem' }}>
                  {displayBlochVectors.map((b) => (
                    <div
                      key={b.qubit}
                      style={{
                        padding: '0.7rem',
                        borderRadius: 'var(--radius-sm)',
                        background: 'var(--surface-alt)',
                        fontFamily: 'var(--font-mono)',
                        fontSize: '0.83rem',
                      }}
                    >
                      <strong>Qubit q{b.qubit}:</strong> (x={b.x}, y={b.y}, z={b.z}) · Purity={b.purity} ·{' '}
                      <span style={{ color: 'var(--violet)' }}>
                        S(ρ)={b.entanglement_entropy_bits} bits
                      </span>
                    </div>
                  ))}
                </div>
              </div>

              <div role="tabpanel" aria-labelledby="sim-tab-qasm" hidden={resultTab !== 'qasm'}>
                <div className="tab-panel-body">
                  <pre className="code-block">{simResult.ascii_diagram}</pre>
                  <pre className="code-block">{simResult.openqasm3}</pre>
                </div>
              </div>
            </>
          ) : (
            <p style={{ color: 'var(--text-muted)' }}>
              {lang === 'es' ? 'Ejecutando simulación inicial en Qiskit Aer...' : 'Running initial Qiskit Aer simulation...'}
            </p>
          )}
        </div>
      </div>
    </div>
  );
});
