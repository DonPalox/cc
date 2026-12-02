import React, { useEffect, useState } from 'react';
import { CheckCircle2, Compass, Eye, Sparkles } from 'lucide-react';
import { useLanguage } from '../../i18n/LanguageContext';
import type { GateSpec, LabMission, NoiseConfig, SimulationResponse } from '../../types';
import { deterministicShuffle, usePedagogyState } from '../../utils/pedagogyStore';
import { RichText } from '../Math/MathBlock';

export interface LiveLabState {
  circuit?: {
    gates: GateSpec[];
    simResult: SimulationResponse | null;
    noise: NoiseConfig;
  };
  bloch?: {
    x: number;
    y: number;
    z: number;
    purity: number;
    history: string[];
  };
  bb84?: {
    eveEnabled: boolean;
    qberPct: number;
    siftedCount: number;
  };
  surface?: {
    hasErrors: boolean;
    showRecovery: boolean;
    stimSuccess: boolean;
  };
  vqe?: {
    mode: 'vqe_h2' | 'qaoa_k3';
    ready?: boolean;
    errorMha: number | null;
    withinChemicalAccuracy: boolean;
    qaoaCutProb: number;
  };
  linalg?: {
    result: Record<string, any> | null;
    presetId: string | null;
  };
  sandbox?: {
    success: boolean;
    stdout: string;
    hasChart: boolean;
    numQubits: number | null;
    depth: number | null;
    runCount: number;
  };
  hardware?: {
    selectedId: string;
    visitedIds: string[];
  };
}

interface LabMissionsPanelProps {
  lessonId: string;
  missions: LabMission[];
  liveState: LiveLabState;
  userId?: number | string;
}

function checkAutoVerified(mission: LabMission, liveState: LiveLabState): boolean {
  const params = { ...(mission.verify_target ?? {}), ...(mission.verify_params ?? {}) };
  switch (mission.verify_kind) {
    case 'circuit_state': {
      const sim = liveState.circuit?.simResult;
      const gates = liveState.circuit?.gates ?? [];
      if (!sim) return false;
      const forbid = (params.forbid_gates as string[] | undefined) ?? [];
      if (forbid.some((fg) => gates.some((g) => g.name.toLowerCase() === fg.toLowerCase()))) {
        return false;
      }
      const expectedOutcomes = Array.isArray(params.expected_outcomes)
        ? (params.expected_outcomes as string[])
        : null;
      const targetBs = params.target_bitstring as string | undefined;
      const targetBs2 = params.target_bitstring_2 as string | undefined;

      if (expectedOutcomes && expectedOutcomes.length > 0) {
        const minCombined = Number(params.min_combined_prob ?? 0.9);
        const combined = sim.statevector
          .filter((a) => expectedOutcomes.includes(a.bitstring))
          .reduce((acc, a) => acc + a.prob, 0);
        if (combined < minCombined) return false;
        if (params.min_nonzero_states !== undefined) {
          const nonzeroCount = sim.statevector.filter((a) => a.prob > 0.05).length;
          if (nonzeroCount < Number(params.min_nonzero_states)) return false;
        }
        return true;
      }

      if (!targetBs && !targetBs2) {
        return false;
      }

      const minProb = Number(params.min_prob ?? 0.45);
      if (targetBs) {
        const amp = sim.statevector.find((a) => a.bitstring === targetBs);
        if (!amp || amp.prob < minProb) return false;
      }
      if (targetBs2) {
        const amp2 = sim.statevector.find((a) => a.bitstring === targetBs2);
        if (!amp2 || amp2.prob < minProb) return false;
      }
      return true;
    }
    case 'circuit_entangled': {
      const sim = liveState.circuit?.simResult;
      if (!sim) return false;
      if (params.bloch_qubit !== undefined && Array.isArray(params.target) && params.target.length === 3) {
        const b = sim.bloch_vectors.find((v) => v.qubit === Number(params.bloch_qubit));
        if (!b) return false;
        const [tx, ty, tz] = params.target.map(Number);
        const tol = Number(params.tolerance ?? 0.25);
        return Math.hypot(b.x - tx, b.y - ty, b.z - tz) <= tol;
      }
      return sim.bloch_vectors.some((v) => v.entanglement_entropy_bits >= 0.5);
    }
    case 'circuit_noisy': {
      if (!liveState.circuit?.noise.enabled || !liveState.circuit?.simResult?.noisy_counts) {
        return false;
      }
      if (params.max_fidelity !== undefined) {
        const nm = liveState.circuit.simResult.noise_metrics;
        const fid = nm?.quantum_state_fidelity ?? nm?.classical_fidelity;
        if (fid === undefined || fid === null || fid > Number(params.max_fidelity)) {
          return false;
        }
      }
      return true;
    }
    case 'bloch_target': {
      const b = liveState.bloch;
      if (!b) return false;
      if (Array.isArray(params.target) && params.target.length === 3) {
        const [tx, ty, tz] = params.target.map(Number);
        const tol = Number(params.tolerance ?? 0.2);
        return Math.hypot(b.x - tx, b.y - ty, b.z - tz) <= tol;
      }
      if (typeof params.axis === 'string') {
        const axis = params.axis.toLowerCase();
        const sign = Number(params.sign ?? 1);
        if (axis === 'x') return sign * b.x > 0.85 || Math.abs(b.z) < 0.25;
        if (axis === 'y') return sign * b.y > 0.85 || Math.abs(b.z) < 0.25;
        if (axis === 'z') return sign * b.z > 0.85;
      }
      return b.history.length >= 2;
    }
    case 'bloch_mixed': {
      const b = liveState.bloch;
      if (!b) return false;
      const r = Math.hypot(b.x, b.y, b.z);
      return r <= Number(params.max_r ?? 0.75);
    }
    case 'bb84_eve': {
      const rawMin = Number(params.min_qber_eve ?? 11);
      const minPct = rawMin <= 1 ? rawMin * 100 : rawMin;
      return Boolean(
        liveState.bb84?.eveEnabled &&
          (liveState.bb84?.siftedCount ?? 0) > 0 &&
          (liveState.bb84?.qberPct ?? 0) >= minPct,
      );
    }
    case 'surface_decode': {
      return Boolean(
        (liveState.surface?.hasErrors && liveState.surface?.showRecovery) ||
          liveState.surface?.stimSuccess,
      );
    }
    case 'vqe_accurate': {
      const v = liveState.vqe;
      if (!v || v.ready === false) return false;
      const preset = params.preset as string | undefined;
      if (preset === 'qaoa_k3') {
        return v.mode === 'qaoa_k3' && v.qaoaCutProb >= Number(params.min_cut_prob ?? 0.7);
      }
      const maxMha = params.max_error_ha !== undefined ? Number(params.max_error_ha) * 1000 : 1.6;
      return v.mode === 'vqe_h2' && v.errorMha !== null && v.errorMha <= maxMha;
    }
    case 'linalg_check': {
      const res = liveState.linalg?.result;
      if (!res) return false;
      const ma = res.matrix_analysis as { is_unitary?: boolean; is_hermitian?: boolean } | undefined;
      if (params.require_unitary && !ma?.is_unitary) return false;
      if (params.require_non_unitary && ma?.is_unitary) return false;
      if (params.require_hermitian && !ma?.is_hermitian) return false;
      if (params.require_non_hermitian && ma?.is_hermitian) return false;
      if (params.require_orthogonal) {
        if (res.is_orthogonal === false) return false;
        const overlap = Number(res.overlap_probability ?? 1);
        if (overlap > Number(params.max_overlap ?? 1e-4)) return false;
      }
      return true;
    }
    case 'sandbox_run': {
      const sb = liveState.sandbox;
      if (!sb || !sb.success || sb.runCount < 1) return false;
      if (params.require_chart && !sb.hasChart) return false;
      if (params.min_qubits !== undefined && (sb.numQubits ?? 0) < Number(params.min_qubits)) {
        return false;
      }
      if (params.stdout_contains && !sb.stdout.includes(String(params.stdout_contains))) {
        return false;
      }
      return true;
    }
    case 'hardware_explore': {
      const hw = liveState.hardware;
      if (!hw) return false;
      const minVisited = Number(params.min_visited ?? 2);
      if (params.required_id && !hw.visitedIds.includes(String(params.required_id))) {
        return false;
      }
      return hw.visitedIds.length >= minVisited;
    }
    default:
      return false;
  }
}

export const LabMissionsPanel: React.FC<LabMissionsPanelProps> = ({
  lessonId,
  missions,
  liveState,
  userId,
}) => {
  const { lang, pick } = useLanguage();
  const {
    state: pedagogy,
    recordMissionPredict,
    recordMissionVerify,
    recordMissionExplain,
  } = usePedagogyState(userId);
  const [notes, setNotes] = useState<Record<string, string>>({});

  useEffect(() => {
    for (const m of missions) {
      const key = `${lessonId}:${m.id}`;
      const rec = pedagogy.missions[key];
      if (rec?.predictSelectedIdx !== undefined && !rec?.verified) {
        if (checkAutoVerified(m, liveState)) {
          recordMissionVerify(lessonId, m.id, true);
        }
      }
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [liveState, lessonId, missions]);

  if (!missions || missions.length === 0) return null;

  return (
    <div style={{ display: 'grid', gap: '0.9rem', marginBottom: '1rem' }}>
      {missions.map((m) => {
        const key = `${lessonId}:${m.id}`;
        const rec = pedagogy.missions[key] ?? {};
        const hasPredicted = rec.predictSelectedIdx !== undefined;
        const isVerified = Boolean(rec.verified);
        const shuffledOptions = deterministicShuffle(
          m.poe_predict_options,
          `poe:${lessonId}:${m.id}`,
        );

        return (
          <div key={m.id} className="poe-mission-box">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem', marginBottom: '0.6rem' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.45rem' }}>
                <Compass size={17} style={{ color: 'var(--violet)' }} />
                <strong style={{ fontSize: '0.95rem' }}>{pick(m.title)}</strong>
              </div>
              <span
                className="badge-chip"
                style={{
                  color: isVerified ? 'var(--emerald)' : hasPredicted ? 'var(--accent)' : 'var(--text-muted)',
                }}
              >
                {isVerified
                  ? lang === 'es'
                    ? '✓ Misión POE Verificada'
                    : '✓ POE Mission Verified'
                  : hasPredicted
                    ? lang === 'es'
                      ? '2/3 · Experimenta en el Lab'
                      : '2/3 · Experiment in Lab'
                    : lang === 'es'
                      ? '1/3 · Predice primero'
                      : '1/3 · Predict first'}
              </span>
            </div>

            {/* Step 1: Predict */}
            {m.poe_predict_prompt && (
            <div style={{ fontSize: '0.88rem', marginBottom: '0.65rem' }}>
              <div style={{ fontWeight: 600, marginBottom: '0.4rem' }}>
                <span style={{ color: 'var(--violet)' }}>
                  {lang === 'es' ? '1. Predecir (Predict): ' : '1. Predict: '}
                </span>
                <RichText text={pick(m.poe_predict_prompt)} inline />
              </div>
              <div style={{ display: 'grid', gap: '0.35rem' }}>
                {shuffledOptions.map(({ item: opt, origIdx }) => {
                  const isSelected = rec.predictSelectedIdx === origIdx;
                  const isCorrect = origIdx === m.poe_predict_correct;
                  return (
                    <button
                      key={origIdx}
                      type="button"
                      className="btn-secondary"
                      style={{
                        justifyContent: 'flex-start',
                        textAlign: 'left',
                        padding: '0.45rem 0.75rem',
                        fontSize: '0.83rem',
                        borderColor:
                          hasPredicted && isCorrect
                            ? 'var(--emerald)'
                            : isSelected
                              ? 'var(--rose)'
                              : undefined,
                        background:
                          hasPredicted && isCorrect
                            ? 'color-mix(in srgb, var(--emerald) 12%, var(--surface))'
                            : isSelected
                              ? 'color-mix(in srgb, var(--rose) 12%, var(--surface))'
                              : undefined,
                      }}
                      onClick={() =>
                        recordMissionPredict(
                          lessonId,
                          m.id,
                          origIdx,
                          origIdx === m.poe_predict_correct,
                        )
                      }
                    >
                      <RichText text={pick(opt)} inline />
                    </button>
                  );
                })}
              </div>
            </div>
            )}

            {/* Step 2: Observe & Verify */}
            {(hasPredicted || m.poe_predict_options.length === 0) && (
              <div
                style={{
                  padding: '0.7rem 0.85rem',
                  borderRadius: 'var(--radius-sm)',
                  background: 'var(--surface-alt)',
                  border: '1px solid var(--border)',
                  fontSize: '0.85rem',
                  display: 'grid',
                  gap: '0.5rem',
                }}
              >
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.5rem' }}>
                  <div>
                    <strong style={{ color: 'var(--accent)' }}>
                      <Eye size={14} style={{ verticalAlign: 'text-bottom', marginRight: '0.3rem' }} />
                      {lang === 'es' ? '2. Observar en el Laboratorio: ' : '2. Observe in Lab: '}
                    </strong>
                    <RichText text={pick(m.goal)} inline />
                  </div>
                  {!isVerified && m.verify_kind === 'manual_poe' && (
                    <button
                      type="button"
                      className="btn-primary"
                      style={{ padding: '0.35rem 0.75rem', fontSize: '0.8rem' }}
                      onClick={() => recordMissionVerify(lessonId, m.id, true)}
                    >
                      <CheckCircle2 size={14} />
                      {lang === 'es' ? 'Confirmar observación' : 'Confirm observation'}
                    </button>
                  )}
                  {!isVerified && m.verify_kind !== 'manual_poe' && (
                    <span className="mini-tag" style={{ color: 'var(--accent)', borderColor: 'var(--accent)' }}>
                      {lang === 'es'
                        ? 'Verificación automática activa en el simulador'
                        : 'Auto-verification listening to simulator'}
                    </span>
                  )}
                </div>

                {/* Step 3: Explain */}
                {isVerified && (
                  <div
                    style={{
                      borderTop: '1px solid var(--border)',
                      paddingTop: '0.55rem',
                      display: 'grid',
                      gap: '0.45rem',
                    }}
                  >
                    <div>
                      <strong style={{ color: 'var(--emerald)' }}>
                        <Sparkles size={14} style={{ verticalAlign: 'text-bottom', marginRight: '0.3rem' }} />
                        {lang === 'es' ? '3. Explicar (Síntesis Física): ' : '3. Explain (Physical Synthesis): '}
                      </strong>
                      {m.explain_prompt && <RichText text={pick(m.explain_prompt)} inline />}
                    </div>
                    <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                      <input
                        type="text"
                        className="input-field"
                        style={{ flex: 1, fontSize: '0.8rem', padding: '0.35rem 0.6rem' }}
                        placeholder={
                          lang === 'es'
                            ? 'Opcional: resume con tus palabras por qué ocurrió este resultado...'
                            : 'Optional: summarize in your own words why this outcome occurred...'
                        }
                        value={notes[m.id] ?? rec.explainText ?? ''}
                        onChange={(e) => setNotes({ ...notes, [m.id]: e.target.value })}
                      />
                      <button
                        type="button"
                        className="btn-secondary"
                        style={{ padding: '0.35rem 0.7rem', fontSize: '0.78rem' }}
                        onClick={() =>
                          recordMissionExplain(lessonId, m.id, notes[m.id] ?? rec.explainText ?? 'OK')
                        }
                      >
                        {rec.explainAck
                          ? lang === 'es'
                            ? 'Guardado ✓'
                            : 'Saved ✓'
                          : lang === 'es'
                            ? 'Guardar síntesis'
                            : 'Save synthesis'}
                      </button>
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>
        );
      })}
    </div>
  );
};
