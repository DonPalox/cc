import React, { useEffect, useRef, useState } from 'react';
import { Compass, Sparkles, X } from 'lucide-react';
import { useLanguage } from '../../i18n/LanguageContext';
import type { BiText } from '../../types';
import {
  type LearnerProfileId,
  MISCONCEPTION_CATALOG,
  type OnboardingState,
  deterministicShuffle,
} from '../../utils/pedagogyStore';
import { RichText } from '../Math/MathBlock';

interface DiagnosticItem {
  id: string;
  prompt: BiText;
  options: BiText[];
  correctIndex: number;
  misconceptionTag: string;
}

const DIAGNOSTIC_ITEMS: DiagnosticItem[] = [
  {
    id: 'diag-1-interference',
    prompt: {
      es: '1. Aplicas dos puertas Hadamard consecutivas (H → H) sobre |0⟩ y mides en Z. ¿Qué obtienes?',
      en: '1. You apply two consecutive Hadamard gates (H → H) to |0⟩ and measure in Z. What do you observe?',
    },
    options: [
      { es: '100% |0⟩ por interferencia destructiva en |1⟩ y constructiva en |0⟩', en: '100% |0⟩ due to destructive interference on |1⟩ and constructive on |0⟩' },
      { es: '50% |0⟩ y 50% |1⟩ como lanzar dos monedas justas seguidas', en: '50% |0⟩ and 50% |1⟩ like flipping two fair coins in a row' },
      { es: '100% |1⟩ porque dos Hadamards equivalen a una puerta X', en: '100% |1⟩ because two Hadamards equal an X gate' },
    ],
    correctIndex: 0,
    misconceptionTag: 'classical-hidden-variable',
  },
  {
    id: 'diag-2-bra',
    prompt: {
      es: '2. Dado el ket |ψ⟩ = (|0⟩ + i|1⟩)/√2, ¿cuál es su vector fila dual (bra) ⟨ψ|?',
      en: '2. Given ket |ψ⟩ = (|0⟩ + i|1⟩)/√2, what is its dual row vector (bra) ⟨ψ|?',
    },
    options: [
      { es: '(1/√2) [1, −i] (transpuesta y conjugada compleja)', en: '(1/√2) [1, −i] (complex-conjugated transpose)' },
      { es: '(1/√2) [1, +i] (únicamente transpuesta sin conjugar)', en: '(1/√2) [1, +i] (plain transpose without conjugation)' },
      { es: '(1/2) [1, −1] (módulos al cuadrado)', en: '(1/2) [1, −1] (squared magnitudes)' },
    ],
    correctIndex: 0,
    misconceptionTag: 'bra-conjugation',
  },
  {
    id: 'diag-3-unitary',
    prompt: {
      es: '3. ¿Qué diferencia hay entre una compuerta cuántica reversible U y un observable físico M?',
      en: '3. What distinguishes a reversible quantum gate U from a physical observable M?',
    },
    options: [
      { es: 'U es unitaria (U†U = I, conserva norma) mientras M es hermítica (M† = M, autovalores reales)', en: 'U is unitary (U†U = I, norm-preserving) whereas M is Hermitian (M† = M, real eigenvalues)' },
      { es: 'Toda matriz unitaria es automáticamente hermítica y viceversa', en: 'Every unitary matrix is automatically Hermitian and vice versa' },
      { es: 'Las compuertas tienen determinante 0 y los observables determinante 1', en: 'Quantum gates have determinant 0 and observables have determinant 1' },
    ],
    correctIndex: 0,
    misconceptionTag: 'unitary-vs-hermitian',
  },
  {
    id: 'diag-4-tensor',
    prompt: {
      es: '4. ¿Cuál es la dimensión compleja del vector de estado puro de un registro de n = 10 qubits?',
      en: '4. What is the complex dimension of the pure statevector of an n = 10 qubit register?',
    },
    options: [
      { es: '2¹⁰ = 1024 amplitudes complejas', en: '2¹⁰ = 1024 complex amplitudes' },
      { es: '2 × 10 = 20 amplitudes complejas', en: '2 × 10 = 20 complex amplitudes' },
      { es: '10² = 100 amplitudes complejas', en: '10² = 100 complex amplitudes' },
    ],
    correctIndex: 0,
    misconceptionTag: 'tensor-dimension-2n',
  },
  {
    id: 'diag-5-phase',
    prompt: {
      es: '5. ¿Cómo distingues experimentalmente |+⟩ = (|0⟩+|1⟩)/√2 de |−⟩ = (|0⟩−|1⟩)/√2?',
      en: '5. How do you experimentally distinguish |+⟩ = (|0⟩+|1⟩)/√2 from |−⟩ = (|0⟩−|1⟩)/√2?',
    },
    options: [
      { es: 'Aplicando H antes de medir en Z (medición en base X): |+⟩ da |0⟩ y |−⟩ da |1⟩', en: 'By applying H before Z readout (X-basis measurement): |+⟩ yields |0⟩ and |−⟩ yields |1⟩' },
      { es: 'Midiendo directamente en base Z sin puertas previas: |+⟩ da |0⟩ y |−⟩ da |1⟩', en: 'By measuring directly in Z with no prior gates: |+⟩ yields |0⟩ and |−⟩ yields |1⟩' },
      { es: 'No se pueden distinguir porque un signo menos es siempre una fase global inobservable', en: 'They are indistinguishable because a minus sign is always an unobservable global phase' },
    ],
    correctIndex: 0,
    misconceptionTag: 'global-vs-relative-phase',
  },
  {
    id: 'diag-6-kickback',
    prompt: {
      es: '6. Si el control está en |+⟩ y el objetivo en |−⟩, ¿qué produce CNOT(control → objetivo)?',
      en: '6. If control is in |+⟩ and target is in |−⟩, what does CNOT(control → target) produce?',
    },
    options: [
      { es: '|−⟩ ⊗ |−⟩ (el autovalor −1 retrocede al qubit de control por Phase Kickback)', en: '|−⟩ ⊗ |−⟩ (the −1 eigenvalue kicks back onto the control qubit via Phase Kickback)' },
      { es: '|+⟩ ⊗ |+⟩ (el control nunca se ve afectado por una compuerta controlada)', en: '|+⟩ ⊗ |+⟩ (the control qubit is never altered by a controlled gate)' },
      { es: '|00⟩ + |11⟩ (siempre crea un par de Bell máximamente entrelazado)', en: '|00⟩ + |11⟩ (it always creates a maximally entangled Bell pair)' },
    ],
    correctIndex: 0,
    misconceptionTag: 'kickback-direction',
  },
  {
    id: 'diag-7-density',
    prompt: {
      es: '7. Cuando un qubit sufre decoherencia y pasa de estado puro a mixto ρ, ¿qué ocurre con Tr(ρ) y Tr(ρ²)?',
      en: '7. When a qubit decoheres from a pure state into a mixed state ρ, what happens to Tr(ρ) and Tr(ρ²)?',
    },
    options: [
      { es: 'Tr(ρ) permanece igual a 1, mientras que la pureza Tr(ρ²) disminuye a < 1', en: 'Tr(ρ) stays equal to 1, whereas purity Tr(ρ²) drops below 1' },
      { es: 'Tr(ρ) cae a 0.5 mientras Tr(ρ²) permanece constante en 1.0', en: 'Tr(ρ) drops to 0.5 while Tr(ρ²) remains constant at 1.0' },
      { es: 'Ambas trazas crecen hasta 2.0 por aumento de entropía térmica', en: 'Both traces grow to 2.0 due to thermal entropy increase' },
    ],
    correctIndex: 0,
    misconceptionTag: 'purity-vs-trace',
  },
  {
    id: 'diag-8-qiskit2',
    prompt: {
      es: '8. En Qiskit 2.x, ¿qué primitiva V2 evalúa el valor esperado ⟨ψ(θ)|H|ψ(θ)⟩ de un observable SparsePauliOp?',
      en: '8. In Qiskit 2.x, which V2 primitive evaluates the expectation value ⟨ψ(θ)|H|ψ(θ)⟩ of a SparsePauliOp?',
    },
    options: [
      { es: 'StatevectorEstimator / EstimatorV2 ejecutando un PUB (circuit, observable, params)', en: 'StatevectorEstimator / EstimatorV2 running a PUB (circuit, observable, params)' },
      { es: 'qiskit.execute(qc, BasicAer.get_backend("qasm_simulator"))', en: 'qiskit.execute(qc, BasicAer.get_backend("qasm_simulator"))' },
      { es: 'SamplerV2 sin observable y promediando las fases complejas directamente', en: 'SamplerV2 without an observable by averaging raw complex phases' },
    ],
    correctIndex: 0,
    misconceptionTag: 'parallelism-myth',
  },
];

const PROFILES: Array<{
  id: LearnerProfileId;
  title: BiText;
  desc: BiText;
  tracks: string[];
}> = [
  {
    id: 'beginner',
    title: { es: 'Explorador desde Cero (Visual → Formal)', en: 'First-Principles Explorer (Visual → Formal)' },
    desc: {
      es: 'Empieza por intuición visual de interferencia y relojes de fase antes de pasar a matrices y Qiskit.',
      en: 'Start with visual interference intuition and phase clocks before diving into matrices and Qiskit.',
    },
    tracks: ['core-pre0', 'core-math', 'core-qm', 'core-programming'],
  },
  {
    id: 'software-engineer',
    title: { es: 'Ingeniero de Software / Algoritmos y Compilación', en: 'Software Engineer / Algorithms & Compilation' },
    desc: {
      es: 'Foco en Qiskit 2.x, oráculos, QSVT, transpilación SABRE, CUDA-Q/QIR y estimación de recursos FTQC.',
      en: 'Focus on Qiskit 2.x, oracles, QSVT, SABRE transpilation, CUDA-Q/QIR, and FTQC resource estimation.',
    },
    tracks: ['core-programming', 'spec-algorithms', 'spec-software', 'spec-ftqc-eng'],
  },
  {
    id: 'physicist-math',
    title: { es: 'Físico / Hardware, QEC y Química Cuántica', en: 'Physicist / Hardware, QEC & Quantum Chemistry' },
    desc: {
      es: 'Foco en modalidades físicas, pulsos DRAG/QCVV, códigos estabilizadores/qLDPC, VQE y redes tensoriales.',
      en: 'Focus on physical modalities, DRAG/QCVV pulses, stabilizer/qLDPC codes, VQE, and tensor networks.',
    },
    tracks: ['spec-hardware', 'spec-qec', 'spec-chemistry', 'spec-qcvv', 'spec-qit-tn'],
  },
  {
    id: 'security-crypto',
    title: { es: 'Ciberseguridad / Criptografía Post-Cuántica (PQC & QKD)', en: 'Cybersecurity / Post-Quantum Cryptography (PQC & QKD)' },
    desc: {
      es: 'Foco en el impacto de Shor/Grover, estándares NIST FIPS 203/204/205 (ML-KEM, ML-DSA) y BB84 QKD.',
      en: 'Focus on Shor/Grover threat models, NIST FIPS 203/204/205 (ML-KEM, ML-DSA), and BB84 QKD.',
    },
    tracks: ['core-math', 'core-qm', 'spec-crypto', 'spec-algorithms'],
  },
];

interface OnboardingDiagnosticModalProps {
  open: boolean;
  onClose: () => void;
  onSaveOnboarding: (state: OnboardingState) => void;
  onRecordMisconception: (tag: string, lessonId: string, resolved: boolean) => void;
  onStartLesson: (lessonId: string) => void;
}

export const OnboardingDiagnosticModal: React.FC<OnboardingDiagnosticModalProps> = ({
  open,
  onClose,
  onSaveOnboarding,
  onRecordMisconception,
  onStartLesson,
}) => {
  const { lang, pick, t } = useLanguage();
  const dialogRef = useRef<HTMLDialogElement | null>(null);
  const [profileId, setProfileId] = useState<LearnerProfileId>('software-engineer');
  const [answers, setAnswers] = useState<Record<string, number>>({});
  const [result, setResult] = useState<OnboardingState | null>(null);

  useEffect(() => {
    const el = dialogRef.current;
    if (!el) return;
    if (open && !el.open) {
      el.showModal();
    } else if (!open && el.open) {
      el.close();
    }
  }, [open]);

  const handleDialogClose = () => {
    const el = dialogRef.current;
    if (el) {
      el.returnValue = '';
    }
    onClose();
  };

  const handleEvaluate = () => {
    let score = 0;
    for (const item of DIAGNOSTIC_ITEMS) {
      const ok = answers[item.id] === item.correctIndex;
      if (ok) score += 1;
      const targetLesson =
        MISCONCEPTION_CATALOG[item.misconceptionTag]?.lessonId ?? 'math-visual-intuition';
      onRecordMisconception(item.misconceptionTag, targetLesson, ok);
    }

    let recommendedLessonId = 'pre0-complex-argand';
    if (score >= 7) {
      recommendedLessonId =
        profileId === 'security-crypto'
          ? 'crypto-threat-qkd'
          : profileId === 'physicist-math'
            ? 'hw-superconducting'
            : 'prog-qiskit2-primitives';
    } else if (score >= 4) {
      recommendedLessonId =
        answers['diag-6-kickback'] === 0 ? 'qm-entanglement-teleport' : 'qm-postulates-bloch';
    } else if (score >= 2) {
      recommendedLessonId =
        answers['diag-1-interference'] === 0 ? 'math-complex-braket' : 'math-visual-intuition';
    } else if (answers['diag-2-bra'] === 0) {
      recommendedLessonId = 'pre0-vectors-matrices';
    }

    const prof = PROFILES.find((p) => p.id === profileId) ?? PROFILES[0];
    const nextState: OnboardingState = {
      completedAt: new Date().toISOString(),
      profileId,
      score,
      totalQuestions: DIAGNOSTIC_ITEMS.length,
      recommendedLessonId,
      recommendedTracks: prof.tracks,
    };
    onSaveOnboarding(nextState);
    setResult(nextState);
  };

  return (
    <dialog
      ref={dialogRef}
      className="app-dialog app-dialog-wide"
      aria-labelledby="onboarding-dialog-title"
      onClose={handleDialogClose}
    >
      {open && (
        <>
          <div className="dialog-header">
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
              <Compass size={20} color="var(--accent)" />
              <h2 id="onboarding-dialog-title" style={{ margin: 0, fontSize: '1.18rem' }}>
                {lang === 'es'
                  ? 'Diagnóstico Inicial y Ruta Personalizada'
                  : 'Initial Placement Diagnostic & Personalized Path'}
              </h2>
            </div>
            <button
              type="button"
              className="icon-btn"
              onClick={() => dialogRef.current?.close('close')}
              aria-label={t('closeBtn')}
            >
              <X size={16} />
            </button>
          </div>

          <div className="dialog-body">
            {/* Step 1: Learner Profile */}
            <section>
              <strong style={{ display: 'block', marginBottom: '0.5rem', fontSize: '0.92rem' }}>
                {lang === 'es'
                  ? '1. Elige tu perfil y objetivo principal:'
                  : '1. Choose your background profile and primary goal:'}
              </strong>
              <div
                style={{
                  display: 'grid',
                  gridTemplateColumns: 'repeat(auto-fit, minmax(230px, 1fr))',
                  gap: '0.6rem',
                }}
              >
                {PROFILES.map((p) => {
                  const active = profileId === p.id;
                  return (
                    <button
                      key={p.id}
                      type="button"
                      className="lesson-link-btn"
                      style={{
                        flexDirection: 'column',
                        alignItems: 'flex-start',
                        textAlign: 'left',
                        borderColor: active ? 'var(--accent)' : undefined,
                        background: active ? 'var(--accent-soft)' : undefined,
                      }}
                      onClick={() => setProfileId(p.id)}
                    >
                      <strong style={{ fontSize: '0.88rem' }}>{pick(p.title)}</strong>
                      <span style={{ fontSize: '0.78rem', color: 'var(--text-muted)' }}>
                        {pick(p.desc)}
                      </span>
                    </button>
                  );
                })}
              </div>
            </section>

            {/* Step 2: 8 Diagnostic Questions */}
            <section style={{ display: 'grid', gap: '0.95rem' }}>
              <strong style={{ fontSize: '0.92rem' }}>
                {lang === 'es'
                  ? '2. Test rápido de nivelación (8 preguntas conceptuales):'
                  : '2. Quick placement check (8 conceptual items):'}
              </strong>
              {DIAGNOSTIC_ITEMS.map((item) => {
                const shuffled = deterministicShuffle(item.options, `diag:${item.id}`);
                return (
                  <div
                    key={item.id}
                    style={{
                      padding: '0.8rem',
                      borderRadius: 'var(--radius-sm)',
                      background: 'var(--surface-alt)',
                      border: '1px solid var(--border)',
                    }}
                  >
                    <div style={{ fontWeight: 600, fontSize: '0.88rem', marginBottom: '0.45rem' }}>
                      <RichText text={pick(item.prompt)} inline />
                    </div>
                    {shuffled.map(({ item: opt, origIdx }) => (
                      <label
                        key={origIdx}
                        className="quiz-option"
                        style={{ fontSize: '0.84rem', padding: '0.4rem 0.65rem' }}
                      >
                        <input
                          type="radio"
                          name={item.id}
                          checked={answers[item.id] === origIdx}
                          onChange={() => setAnswers((prev) => ({ ...prev, [item.id]: origIdx }))}
                        />
                        <span>
                          <RichText text={pick(opt)} inline />
                        </span>
                      </label>
                    ))}
                  </div>
                );
              })}
            </section>

            {result && (
              <div
                className="poe-mission-box"
                style={{
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                  flexWrap: 'wrap',
                  gap: '0.75rem',
                  marginBottom: 0,
                }}
              >
                <div>
                  <strong style={{ fontSize: '1rem', color: 'var(--emerald)' }}>
                    {lang === 'es'
                      ? `Diagnóstico completado: ${result.score}/${result.totalQuestions} aciertos`
                      : `Diagnostic complete: ${result.score}/${result.totalQuestions} correct`}
                  </strong>
                  <div style={{ fontSize: '0.85rem', color: 'var(--text-muted)', marginTop: '0.2rem' }}>
                    {lang === 'es'
                      ? `Punto de partida recomendado: ${result.recommendedLessonId}`
                      : `Recommended starting lesson: ${result.recommendedLessonId}`}
                  </div>
                </div>
                <div style={{ display: 'flex', gap: '0.5rem' }}>
                  <button
                    type="button"
                    className="btn-primary"
                    onClick={() => {
                      dialogRef.current?.close('navigate');
                      onStartLesson(result.recommendedLessonId);
                    }}
                  >
                    <Sparkles size={15} />
                    {lang === 'es' ? 'Ir a mi lección recomendada' : 'Open Recommended Lesson'}
                  </button>
                  <button
                    type="button"
                    className="btn-secondary"
                    onClick={() => dialogRef.current?.close('close')}
                  >
                    {lang === 'es' ? 'Ver Mapa' : 'View Map'}
                  </button>
                </div>
              </div>
            )}
          </div>

          {!result && (
            <div className="dialog-footer">
              <button
                type="button"
                className="btn-secondary"
                onClick={() => dialogRef.current?.close('skip')}
              >
                {lang === 'es' ? 'Omitir por ahora' : 'Skip for now'}
              </button>
              <button type="button" className="btn-primary" onClick={handleEvaluate}>
                <Sparkles size={15} />
                {lang === 'es' ? 'Calcular mi Ruta Recomendada' : 'Compute My Recommended Path'}
              </button>
            </div>
          )}
        </>
      )}
    </dialog>
  );
};
