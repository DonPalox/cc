import { useCallback, useEffect, useState } from 'react';
import { api } from '../api/client';
import type {
  BiText,
  ChallengeProgressItem,
  CodingChallenge,
  LessonDetail,
  ProgressRecord,
} from '../types';

export type LearnerProfileId =
  | 'beginner'
  | 'software-engineer'
  | 'physicist-math'
  | 'security-crypto';

export type MasteryLevel = 0 | 1 | 2 | 3;

export interface OnboardingState {
  completedAt: string;
  profileId: LearnerProfileId;
  score: number;
  totalQuestions: number;
  recommendedLessonId: string;
  recommendedTracks: string[];
}

export interface CheckpointRecord {
  selectedOrigIdx: number;
  correct: boolean;
  answeredAt: string;
}

export interface MissionRecord {
  predictSelectedIdx?: number;
  predictCorrect?: boolean;
  verified?: boolean;
  explainText?: string;
  explainAck?: boolean;
  completedAt?: string;
}

export interface ChallengeMetaRecord {
  attempts: number;
  hintsRevealed: number;
  viewedSolution: boolean;
  autonomousPass: boolean;
}

export interface ParsonsRecord {
  completed: boolean;
  attempts: number;
  completedAt: string;
}

export interface MisconceptionRecord {
  tag: string;
  count: number;
  lastSeenAt: string;
  lessonId: string;
  resolved: boolean;
}

export interface NumericProgressRecord {
  solved: boolean;
  attempts: number;
  lastValue?: number;
  solvedAt: string;
}

export interface ExamResultRecord {
  passed: boolean;
  bestScore: number;
  attempts: number;
  passedAt?: string;
  updatedAt: string;
}

export interface PedagogyState {
  onboarding?: OnboardingState;
  checkpoints: Record<string, CheckpointRecord>;
  missions: Record<string, MissionRecord>;
  challengeMeta: Record<string, ChallengeMetaRecord>;
  parsonsProgress: Record<string, ParsonsRecord>;
  misconceptions: Record<string, MisconceptionRecord>;
  numericProgress?: Record<string, NumericProgressRecord>;
  examResults?: Record<string, ExamResultRecord>;
}

const EMPTY_STATE: PedagogyState = {
  checkpoints: {},
  missions: {},
  challengeMeta: {},
  parsonsProgress: {},
  misconceptions: {},
  numericProgress: {},
  examResults: {},
};

export const MISCONCEPTION_CATALOG: Record<
  string,
  { title: BiText; summary: BiText; lessonId: string }
> = {
  'complex-modulus-square': {
    title: {
      es: 'Confundir el cuadrado complejo z² con el módulo al cuadrado |z|² = z*·z',
      en: 'Confusing Complex Square z² with Squared Modulus |z|² = z*·z',
    },
    summary: {
      es: 'El cuadrado ordinario (a + bi)² = (a² − b²) + 2abi puede ser negativo o complejo. La regla de Born usa |z|² = z*·z = a² + b², siempre real no negativo.',
      en: 'Ordinary squaring (a + bi)² = (a² − b²) + 2abi can turn negative or complex. Born probability always takes |z|² = z*·z = a² + b² ≥ 0.',
    },
    lessonId: 'pre0-complex-argand',
  },
  'matrix-elementwise-vs-matmul': {
    title: {
      es: 'Confundir producto elemento a elemento (A * B) con multiplicación matricial (A @ B)',
      en: 'Confusing Elementwise Product (A * B) with Matrix Multiplication (A @ B)',
    },
    summary: {
      es: 'En NumPy, A * B multiplica entrada por entrada; aplicar una puerta cuántica U a |ψ⟩ requiere U @ psi, mientras combinar registros requiere np.kron(A, B).',
      en: 'In NumPy, A * B multiplies entrywise; applying gate U to |ψ⟩ requires U @ psi, while composite registers require np.kron(A, B).',
    },
    lessonId: 'pre0-python-numpy-lab',
  },
  'parallelism-myth': {
    title: {
      es: 'Mito del paralelismo cuántico gratuito ("probar todas las respuestas a la vez")',
      en: 'Free Quantum Parallelism Myth ("reading all answers at once")',
    },
    summary: {
      es: 'Una medición en superposición devuelve 1 muestra aleatoria (regla de Born). La ventaja cuántica exige interferencia constructiva en la solución y destructiva en el resto antes de medir.',
      en: 'Measuring a superposition returns 1 random sample (Born rule). Quantum speedup requires constructive interference on target states and destructive interference on wrong branches prior to measurement.',
    },
    lessonId: 'math-visual-intuition',
  },
  'classical-hidden-variable': {
    title: {
      es: 'Confundir superposición coherente con moneda clásica / mezcla estadística',
      en: 'Confusing Coherent Superposition with Classical Coin / Statistical Mixture',
    },
    summary: {
      es: 'En una mezcla clásica las probabilidades positivas nunca se cancelan a cero. Solo las amplitudes complejas con fase coherente pueden anularse en H·H|0⟩ = |0⟩.',
      en: 'In a classical statistical mixture non-negative probabilities never cancel to zero. Only complex amplitudes with coherent phase cancel in H·H|0⟩ = |0⟩.',
    },
    lessonId: 'math-visual-intuition',
  },
  'bra-conjugation': {
    title: {
      es: 'Omitir la conjugación compleja al pasar de ket |ψ⟩ a bra ⟨ψ|',
      en: 'Forgetting Complex Conjugation When Forming Bra ⟨ψ| = (|ψ⟩)†',
    },
    summary: {
      es: 'El adjunto hermítico transpoma y conjuga cada amplitud (i → −i), garantizando que ⟨ψ|ψ⟩ = ∑|c_k|² sea real y no negativo.',
      en: 'The Hermitian adjoint transposes and conjugates every amplitude (i → −i), ensuring ⟨ψ|ψ⟩ = ∑|c_k|² is real and non-negative.',
    },
    lessonId: 'math-complex-braket',
  },
  'unitary-vs-hermitian': {
    title: {
      es: 'Confundir operadores unitarios (compuertas) con hermíticos (observables)',
      en: 'Confusing Unitary Operators (Gates) with Hermitian Operators (Observables)',
    },
    summary: {
      es: 'Las compuertas reversibles son unitarias (U†U = I, autovalores |λ|=1 en el círculo unitario). Los observables son hermíticos (M† = M, autovalores reales). Puertas como S y T son unitarias pero no hermíticas.',
      en: 'Reversible gates are unitary (U†U = I, eigenvalues |λ|=1 on the unit circle). Observables are Hermitian (M† = M, real eigenvalues). Gates like S and T are unitary but not Hermitian.',
    },
    lessonId: 'math-operators-eigen',
  },
  'tensor-dimension-2n': {
    title: {
      es: 'Escalamiento lineal (2n) vs. exponencial (2ⁿ) del producto tensorial',
      en: 'Linear (2n) vs. Exponential (2ⁿ) Tensor Product Dimension Scaling',
    },
    summary: {
      es: 'El espacio de Hilbert de n qubits tiene dimensión 2ⁿ, no 2n. Un estado general no es separable como producto de n vectores de 1 qubit cuando existe entrelazamiento.',
      en: 'The Hilbert space of n qubits has dimension 2ⁿ, not 2n. A general state is not factorizable into n single-qubit vectors once entangled.',
    },
    lessonId: 'math-tensor-products',
  },
  'global-vs-relative-phase': {
    title: {
      es: 'Confundir fase global inobservable con fase relativa física',
      en: 'Confusing Unobservable Global Phase with Physical Relative Phase',
    },
    summary: {
      es: 'Multiplicar todo el estado por e^{iγ} no altera ninguna estadística de medición. En cambio, la fase relativa entre |0⟩ y |1⟩ distingue |+⟩ de |−⟩ al medir en la base X.',
      en: 'Multiplying the entire state by e^{iγ} leaves all measurement outcomes invariant. Relative phase between |0⟩ and |1⟩ distinguishes |+⟩ from |−⟩ under an X-basis measurement.',
    },
    lessonId: 'qm-postulates-bloch',
  },
  'entanglement-ftl': {
    title: {
      es: 'Creer que el entrelazamiento transmite mensajes más rápido que la luz',
      en: 'Believing Entanglement Transmits Faster-Than-Light Messages',
    },
    summary: {
      es: 'Por el teorema de no-comunicación, la matriz de densidad reducida de Bob es I/2 sin importar qué mida Alice. La teletransportación y superdense coding requieren enviar bits o qubits a velocidad ≤ c.',
      en: 'By the no-communication theorem, Bob’s reduced density matrix remains I/2 regardless of Alice’s local measurement. Teleportation and superdense coding require classical or quantum channels bounded by c.',
    },
    lessonId: 'qm-entanglement-teleport',
  },
  'kickback-direction': {
    title: {
      es: 'Creer que en CNOT el qubit objetivo nunca altera al qubit de control',
      en: 'Assuming the CNOT Target Qubit Never Affects the Control Qubit',
    },
    summary: {
      es: 'Cuando el objetivo está en un autoestado |−⟩ de X (autovalor −1), la fase retrocede al qubit de control (Phase Kickback): CNOT(|+⟩|−⟩) = |−⟩|−⟩.',
      en: 'When the target sits in an X eigenstate |−⟩ (eigenvalue −1), the eigenvalue kicks back onto the control qubit (Phase Kickback): CNOT(|+⟩|−⟩) = |−⟩|−⟩.',
    },
    lessonId: 'qm-two-qubit-kickback',
  },
  'measurement-reversible': {
    title: {
      es: 'Tratar la medición proyectiva como una operación unitaria reversible',
      en: 'Treating Projective Measurement as a Reversible Unitary Gate',
    },
    summary: {
      es: 'Un proyector P = |0⟩⟨0| tiene determinante 0 (no invertible). La medición colapsa irreversiblemente las coherencias fuera de la diagonal.',
      en: 'A projector P = |0⟩⟨0| has determinant 0 (non-invertible). Measurement irreversibly collapses off-diagonal coherences.',
    },
    lessonId: 'qm-postulates-bloch',
  },
  'purity-vs-trace': {
    title: {
      es: 'Confundir la traza Tr(ρ)=1 con la pureza Tr(ρ²) de una matriz de densidad',
      en: 'Confusing Trace Tr(ρ)=1 with Purity Tr(ρ²) of a Density Matrix',
    },
    summary: {
      es: 'Todo estado físico válido (puro o mixto) cumple Tr(ρ) = 1. La decoherencia reduce las coherencias fuera de la diagonal y baja la pureza Tr(ρ²) desde 1 hasta 1/d.',
      en: 'Every valid quantum state (pure or mixed) satisfies Tr(ρ) = 1. Decoherence damps off-diagonal coherences and lowers purity Tr(ρ²) from 1 toward 1/d.',
    },
    lessonId: 'qm-density-noise',
  },
  'grover-overrotation': {
    title: {
      es: 'Creer que más iteraciones de Grover siempre mejoran la probabilidad de éxito',
      en: 'Assuming More Grover Iterations Always Increase Success Probability',
    },
    summary: {
      es: 'Grover es una rotación plana de ángulo 2θ en el subespacio {|w⟩, |s′⟩}. Pasar de k_opt ≈ (π/4)√N sobre-rota el vector y hace caer la probabilidad de acierto.',
      en: 'Grover is a planar rotation by angle 2θ in the {|w⟩, |s′⟩} subspace. Exceeding k_opt ≈ (π/4)√N over-rotates the state and decreases success probability.',
    },
    lessonId: 'algo-grover-amplitude',
  },
  'qec-singleton-distance': {
    title: {
      es: 'Confundir el código de repetición de 3 qubits [[3,1,1]] con un código cuántico de distancia 3',
      en: 'Confusing the 3-Qubit Repetition Code [[3,1,1]] with a Distance-3 Quantum Code',
    },
    summary: {
      es: 'El código de 3 qubits corrige bit-flips X pero no phase-flips Z (d_Z = 1). Por la cota cuántica de Singleton n − k ≥ 2(d − 1), el código cuántico más pequeño con d = 3 requiere n = 5 qubits ([[5,1,3]]).',
      en: 'The 3-qubit repetition code corrects X bit-flips but not Z phase-flips (d_Z = 1). By the Quantum Singleton Bound n − k ≥ 2(d − 1), the smallest distance-3 quantum code requires n = 5 qubits ([[5,1,3]]).',
    },
    lessonId: 'qec-stabilizers-basics',
  },
  'pqc-vs-qkd': {
    title: {
      es: 'Confundir Criptografía Post-Cuántica (PQC) con Distribución Cuántica de Claves (QKD)',
      en: 'Confusing Post-Quantum Cryptography (PQC) with Quantum Key Distribution (QKD)',
    },
    summary: {
      es: 'PQC (ML-KEM / ML-DSA) son algoritmos matemáticos clásicos ejecutados en CPUs estándar sobre Internet actual. QKD (BB84) requiere transmitir fotones por canales ópticos cuánticos.',
      en: 'PQC (ML-KEM / ML-DSA) consists of classical mathematical algorithms running on standard CPUs over today’s Internet. QKD (BB84) requires transmitting quantum states over optical channels.',
    },
    lessonId: 'crypto-nist-pqc-networks',
  },
  'barren-plateau': {
    title: {
      es: 'Ignorar el desvanecimiento exponencial de gradientes (Barren Plateaus) en circuitos variacionales profundos',
      en: 'Overlooking Exponential Gradient Vanishing (Barren Plateaus) in Deep Variational Ansätze',
    },
    summary: {
      es: 'En circuitos parametrizados profundos y globales, Var(∂⟨H⟩/∂θ) decae como O(2^{-n}), exigiendo un número exponencial de shots para distinguir el gradiente del ruido estadístico.',
      en: 'In deep, globally expressive parameterized circuits, Var(∂⟨H⟩/∂θ) decays as O(2^{-n}), requiring exponentially many measurement shots to resolve gradients above shot noise.',
    },
    lessonId: 'qml-barren-qaoa',
  },
  'bloch-multi-qubit': {
    title: {
      es: 'Intentar representar estados entrelazados en la superficie de esferas de Bloch individuales',
      en: 'Trying to Represent Entangled States on the Surface of Single-Qubit Bloch Spheres',
    },
    summary: {
      es: 'Un estado entrelazado como |Φ+⟩ no factoriza en kets individuales. Cada qubit reducido ρ_A = Tr_B(ρ) es un estado máximamente mixto I/2 ubicado en el centro (r = 0) con pureza Tr(ρ_A²) = 0.5.',
      en: 'An entangled state like |Φ+⟩ does not factorize into single-qubit kets. Each reduced qubit ρ_A = Tr_B(ρ) is maximally mixed I/2 sitting at the origin (r = 0) with purity Tr(ρ_A²) = 0.5.',
    },
    lessonId: 'qm-density-noise',
  },
  'little-endian': {
    title: {
      es: 'Invertir la convención little-endian |qₙ₋₁…q₁q₀⟩ de Qiskit al leer bitstrings',
      en: 'Reversing Qiskit Little-Endian Bitstring Ordering |qₙ₋₁…q₁q₀⟩',
    },
    summary: {
      es: 'En Qiskit, el qubit q0 aparece en el bit más a la derecha y qₙ₋₁ en el bit más a la izquierda. Así |q₁=0, q₀=1⟩ se escribe "01", no "10".',
      en: 'In Qiskit, qubit q0 is the rightmost bit and qₙ₋₁ is the leftmost bit. Therefore |q₁=0, q₀=1⟩ is formatted as "01", not "10".',
    },
    lessonId: 'qm-two-qubit-kickback',
  },
  'phase-kickback': {
    title: {
      es: 'Omitir el retroceso de fase (Phase Kickback) hacia el registro de control',
      en: 'Overlooking Phase Kickback Onto the Control Register',
    },
    summary: {
      es: 'Si el registro objetivo está en un autoestado de U con autovalor e^{iφ} (como |−⟩ para X), la puerta controlada transfiere e^{iφ} como fase relativa al qubit de control.',
      en: 'When the target register is in an eigenstate of U with eigenvalue e^{iφ} (such as |−⟩ for X), the controlled gate kicks e^{iφ} back as a relative phase onto the control qubit.',
    },
    lessonId: 'qm-two-qubit-kickback',
  },
  'shot-noise': {
    title: {
      es: 'Confundir ruido estadístico de muestreo (shot noise) con decoherencia física',
      en: 'Confusing Finite-Sample Shot Noise with Physical Decoherence',
    },
    summary: {
      es: 'Incluso un simulador ideal sin ruido físico presenta fluctuaciones estadísticas de varianza p(1−p)/N_shots (escala 1/√N) al estimar probabilidades con muestras finitas.',
      en: 'Even an ideal noiseless simulator exhibits statistical sampling variance p(1−p)/N_shots (scaling as 1/√N) when estimating probabilities from finite shots.',
    },
    lessonId: 'math-prob-complexity',
  },
  't1-t2-decoherence': {
    title: {
      es: 'Violar la relación física de relajación y desfasamiento T₂ ≤ 2T₁',
      en: 'Violating the Physical Relaxation-Dephasing Bound T₂ ≤ 2T₁',
    },
    summary: {
      es: 'La tasa de desfasamiento transversal cumple 1/T₂ = 1/(2T₁) + 1/T_φ. Incluso sin desfasamiento puro (T_φ → ∞), la relajación de amplitud T₁ limita T₂ a un máximo de 2T₁.',
      en: 'The transverse dephasing rate satisfies 1/T₂ = 1/(2T₁) + 1/T_φ. Even with zero pure dephasing (T_φ → ∞), amplitude damping T₁ bounds T₂ to at most 2T₁.',
    },
    lessonId: 'qm-density-noise',
  },
};

function storageKey(userId?: number | string): string {
  return `quanta-atlas:pedagogy:v1:${userId ?? 'default'}`;
}

export function normalizePedagogyState(raw?: Partial<PedagogyState> | null): PedagogyState {
  if (!raw || typeof raw !== 'object') {
    return {
      checkpoints: {},
      missions: {},
      challengeMeta: {},
      parsonsProgress: {},
      misconceptions: {},
      numericProgress: {},
      examResults: {},
    };
  }
  return {
    ...(raw.onboarding ? { onboarding: raw.onboarding } : {}),
    checkpoints: raw.checkpoints ?? {},
    missions: raw.missions ?? {},
    challengeMeta: raw.challengeMeta ?? {},
    parsonsProgress: raw.parsonsProgress ?? {},
    misconceptions: raw.misconceptions ?? {},
    numericProgress: raw.numericProgress ?? {},
    examResults: raw.examResults ?? {},
  };
}

export function mergePedagogyStates(
  base?: Partial<PedagogyState> | null,
  incoming?: Partial<PedagogyState> | null,
): PedagogyState {
  const a = normalizePedagogyState(base);
  const b = normalizePedagogyState(incoming);
  const merged = normalizePedagogyState();

  if (a.onboarding && b.onboarding) {
    merged.onboarding =
      (b.onboarding.completedAt || '') >= (a.onboarding.completedAt || '')
        ? b.onboarding
        : a.onboarding;
  } else {
    merged.onboarding = b.onboarding ?? a.onboarding;
  }

  for (const key of new Set([...Object.keys(a.checkpoints), ...Object.keys(b.checkpoints)])) {
    const ca = a.checkpoints[key];
    const cb = b.checkpoints[key];
    if (ca && cb) {
      if (Boolean(ca.correct) !== Boolean(cb.correct)) {
        merged.checkpoints[key] = { ...(ca.correct ? ca : cb) };
      } else {
        merged.checkpoints[key] =
          (cb.answeredAt || '') >= (ca.answeredAt || '') ? { ...cb } : { ...ca };
      }
    } else {
      merged.checkpoints[key] = { ...(cb ?? ca) };
    }
  }

  for (const key of new Set([...Object.keys(a.missions), ...Object.keys(b.missions)])) {
    const ma = a.missions[key];
    const mb = b.missions[key];
    if (ma && mb) {
      const rec: MissionRecord = {};
      if (Boolean(ma.predictCorrect) !== Boolean(mb.predictCorrect)) {
        const winner = ma.predictCorrect ? ma : mb;
        if (winner.predictSelectedIdx !== undefined) rec.predictSelectedIdx = winner.predictSelectedIdx;
        rec.predictCorrect = Boolean(winner.predictCorrect);
      } else {
        const selected = mb.predictSelectedIdx ?? ma.predictSelectedIdx;
        if (selected !== undefined) rec.predictSelectedIdx = selected;
        if (mb.predictCorrect !== undefined || ma.predictCorrect !== undefined) {
          rec.predictCorrect = Boolean(mb.predictCorrect || ma.predictCorrect);
        }
      }
      if (ma.verified || mb.verified) {
        rec.verified = true;
      } else if (mb.verified !== undefined || ma.verified !== undefined) {
        rec.verified = Boolean(mb.verified ?? ma.verified);
      }
      const explainText = mb.explainText || ma.explainText;
      if (explainText !== undefined) rec.explainText = explainText;
      if (ma.explainAck || mb.explainAck) {
        rec.explainAck = true;
      } else if (mb.explainAck !== undefined || ma.explainAck !== undefined) {
        rec.explainAck = Boolean(mb.explainAck ?? ma.explainAck);
      }
      const completedAt = [ma.completedAt || '', mb.completedAt || ''].sort().pop();
      if (completedAt) rec.completedAt = completedAt;
      merged.missions[key] = rec;
    } else {
      merged.missions[key] = { ...(mb ?? ma) };
    }
  }

  for (const key of new Set([...Object.keys(a.challengeMeta), ...Object.keys(b.challengeMeta)])) {
    const ca = a.challengeMeta[key];
    const cb = b.challengeMeta[key];
    merged.challengeMeta[key] = {
      attempts: Math.max(ca?.attempts ?? 0, cb?.attempts ?? 0),
      hintsRevealed: Math.max(ca?.hintsRevealed ?? 0, cb?.hintsRevealed ?? 0),
      viewedSolution: Boolean(ca?.viewedSolution || cb?.viewedSolution),
      autonomousPass: Boolean(ca?.autonomousPass || cb?.autonomousPass),
    };
  }

  for (const key of new Set([...Object.keys(a.parsonsProgress), ...Object.keys(b.parsonsProgress)])) {
    const pa = a.parsonsProgress[key];
    const pb = b.parsonsProgress[key];
    const completed = Boolean(pa?.completed || pb?.completed);
    merged.parsonsProgress[key] = {
      completed,
      attempts: Math.max(pa?.attempts ?? 0, pb?.attempts ?? 0),
      completedAt: completed
        ? (pb?.completed ? pb.completedAt : '') || (pa?.completed ? pa.completedAt : '')
        : '',
    };
  }

  for (const key of new Set([...Object.keys(a.misconceptions), ...Object.keys(b.misconceptions)])) {
    const ma = a.misconceptions[key];
    const mb = b.misconceptions[key];
    if (ma && mb) {
      const tsA = ma.lastSeenAt || '';
      const tsB = mb.lastSeenAt || '';
      const resolved =
        tsB > tsA ? mb.resolved : tsA > tsB ? ma.resolved : Boolean(ma.resolved || mb.resolved);
      merged.misconceptions[key] = {
        tag: mb.tag || ma.tag || key,
        count: Math.max(ma.count ?? 0, mb.count ?? 0),
        lastSeenAt: tsB > tsA ? tsB : tsA,
        lessonId: mb.lessonId || ma.lessonId || '',
        resolved,
      };
    } else {
      merged.misconceptions[key] = { ...(mb ?? ma) };
    }
  }

  const aNum = a.numericProgress ?? {};
  const bNum = b.numericProgress ?? {};
  merged.numericProgress = {};
  for (const key of new Set([...Object.keys(aNum), ...Object.keys(bNum)])) {
    const na = aNum[key];
    const nb = bNum[key];
    const solved = Boolean(na?.solved || nb?.solved);
    const solvedAt = solved
      ? (nb?.solved ? nb.solvedAt : '') || (na?.solved ? na.solvedAt : '')
      : '';
    const lastValue = nb?.lastValue !== undefined ? nb.lastValue : na?.lastValue;
    merged.numericProgress[key] = {
      solved,
      attempts: Math.max(na?.attempts ?? 0, nb?.attempts ?? 0),
      solvedAt,
      ...(lastValue !== undefined ? { lastValue } : {}),
    };
  }

  const aExam = a.examResults ?? {};
  const bExam = b.examResults ?? {};
  merged.examResults = {};
  for (const key of new Set([...Object.keys(aExam), ...Object.keys(bExam)])) {
    const ea = aExam[key];
    const eb = bExam[key];
    const passed = Boolean(ea?.passed || eb?.passed);
    const passedAt = passed
      ? [ea?.passed ? ea.passedAt || '' : '', eb?.passed ? eb.passedAt || '' : '']
          .sort()
          .pop() || ''
      : '';
    merged.examResults[key] = {
      passed,
      bestScore: Math.max(ea?.bestScore ?? 0, eb?.bestScore ?? 0),
      attempts: Math.max(ea?.attempts ?? 0, eb?.attempts ?? 0),
      passedAt,
      updatedAt: [ea?.updatedAt || '', eb?.updatedAt || ''].sort().pop() || '',
    };
  }

  return merged;
}

const syncTimers = new Map<string, number>();

function hasExplicitUserId(userId?: number | string): userId is number | string {
  return userId !== undefined && userId !== null && String(userId).trim() !== '';
}

export function cancelPendingPedagogySync(): void {
  if (typeof window === 'undefined') return;
  for (const timer of syncTimers.values()) {
    window.clearTimeout(timer);
  }
  syncTimers.clear();
}

export function loadPedagogyState(userId?: number | string): PedagogyState {
  if (typeof window === 'undefined') return EMPTY_STATE;
  try {
    const raw = window.localStorage.getItem(storageKey(userId));
    if (!raw) return EMPTY_STATE;
    const parsed = JSON.parse(raw) as Partial<PedagogyState>;
    return normalizePedagogyState(parsed);
  } catch {
    return EMPTY_STATE;
  }
}

export function savePedagogyState(
  userId: number | string | undefined,
  next: PedagogyState,
  options?: { skipRemote?: boolean },
): void {
  if (typeof window === 'undefined') return;
  const normalized = normalizePedagogyState(next);
  try {
    window.localStorage.setItem(storageKey(userId), JSON.stringify(normalized));
    window.dispatchEvent(new CustomEvent('quanta-pedagogy-updated', { detail: { userId } }));
  } catch {
    // ignore storage quota errors
  }

  if (options?.skipRemote || !hasExplicitUserId(userId)) return;
  const key = String(userId);
  const existingTimer = syncTimers.get(key);
  if (existingTimer !== undefined) {
    window.clearTimeout(existingTimer);
  }
  const timer = window.setTimeout(() => {
    syncTimers.delete(key);
    const latest = loadPedagogyState(userId);
    api
      .savePedagogyState(latest, 'merge')
      .then((res) => {
        const merged = mergePedagogyStates(res.state, loadPedagogyState(userId));
        const localStr = JSON.stringify(loadPedagogyState(userId));
        if (JSON.stringify(merged) !== localStr) {
          savePedagogyState(userId, merged, { skipRemote: true });
        }
      })
      .catch(() => {
        // Keep localStorage intact when offline; HTTP 401 is handled globally by client.ts.
      });
  }, 500);
  syncTimers.set(key, timer);
}

export async function hydratePedagogyFromServer(
  userId: number | string,
  mode: 'merge' | 'replace' = 'merge',
): Promise<PedagogyState> {
  if (!hasExplicitUserId(userId)) {
    return EMPTY_STATE;
  }
  const local = loadPedagogyState(userId);
  try {
    const { state: serverRaw } = await api.getPedagogyState();
    const serverNorm = normalizePedagogyState(serverRaw);
    const next =
      mode === 'replace' ? serverNorm : mergePedagogyStates(local, serverNorm);
    savePedagogyState(userId, next, { skipRemote: true });
    if (mode === 'merge' && JSON.stringify(next) !== JSON.stringify(serverNorm)) {
      api.savePedagogyState(next, 'merge').catch(() => {
        // Ignore transient offline errors on background reconciliation
      });
    }
    return next;
  } catch {
    return local;
  }
}

/**
 * Deterministic Fisher-Yates shuffle seeded by string key so options do not
 * depend on author order, while staying stable across re-renders.
 */
export function deterministicShuffle<T>(
  items: readonly T[],
  seedKey: string,
): Array<{ item: T; origIdx: number }> {
  const arr = items.map((item, origIdx) => ({ item, origIdx }));
  let h = 2166136261 >>> 0;
  for (let i = 0; i < seedKey.length; i++) {
    h ^= seedKey.charCodeAt(i);
    h = Math.imul(h, 16777619) >>> 0;
  }
  for (let i = arr.length - 1; i > 0; i--) {
    h ^= h << 13;
    h ^= h >>> 17;
    h ^= h << 5;
    const j = (h >>> 0) % (i + 1);
    const tmp = arr[i];
    arr[i] = arr[j];
    arr[j] = tmp;
  }
  return arr;
}

export interface LessonMasteryBreakdown {
  level: MasteryLevel;
  labelEs: string;
  labelEn: string;
  checkpointsDone: number;
  checkpointsTotal: number;
  numericDone: number;
  numericTotal: number;
  quizScore: number | null;
  labMissionDone: boolean;
  challengePassed: boolean;
  challengeAutonomous: boolean;
}

export function computeLessonMastery(
  lessonId: string,
  progressEntry: ProgressRecord | undefined,
  challenges: Array<CodingChallenge | ChallengeProgressItem>,
  pedagogy: PedagogyState,
  lessonObj?: LessonDetail | null,
): LessonMasteryBreakdown {
  const quizScore =
    progressEntry && (progressEntry.attempts > 0 || progressEntry.best_quiz_score > 0)
      ? progressEntry.best_quiz_score
      : null;
  const completed = Boolean(progressEntry?.completed);

  const sectionCheckpoints = lessonObj
    ? lessonObj.sections.map((s) => s.checkpoint?.id).filter((id): id is string => Boolean(id))
    : Object.keys(pedagogy.checkpoints).filter((k) => k.startsWith(`${lessonId}:`));

  const checkpointsTotal = sectionCheckpoints.length;
  const checkpointsDone = lessonObj
    ? sectionCheckpoints.filter((cid) => pedagogy.checkpoints[`${lessonId}:${cid}`]?.correct).length
    : sectionCheckpoints.filter((k) => pedagogy.checkpoints[k]?.correct).length;

  const missionIds = lessonObj?.lab.missions?.map((m) => m.id) ?? [];
  const labMissionDone =
    missionIds.length > 0
      ? missionIds.some((mid) => {
          const rec = pedagogy.missions[`${lessonId}:${mid}`];
          return Boolean(rec?.verified && rec?.predictSelectedIdx !== undefined);
        })
      : Object.entries(pedagogy.missions).some(
          ([k, rec]) => k.startsWith(`${lessonId}:`) && Boolean(rec?.verified),
        );

  const lessonChallenges = challenges.filter((c) => c.lesson_id === lessonId);
  const getChallengeId = (c: CodingChallenge | ChallengeProgressItem): string =>
    'challenge_id' in c ? c.challenge_id : c.id;
  const isChallengePassed = (c: CodingChallenge | ChallengeProgressItem): boolean =>
    'challenge_id' in c ? Boolean(c.passed) : Boolean(c.submission?.passed);

  const challengePassed =
    lessonChallenges.length > 0
      ? lessonChallenges.some((c) => isChallengePassed(c))
      : labMissionDone;
  const challengeAutonomous =
    lessonChallenges.length > 0
      ? lessonChallenges.some((c) => {
          const cid = getChallengeId(c);
          const meta = pedagogy.challengeMeta[cid];
          return isChallengePassed(c) && (!meta || !meta.viewedSolution || meta.autonomousPass);
        })
      : labMissionDone;

  const numericIds = lessonObj?.problem_set?.map((p) => p.id) ?? [];
  const numericTotal = numericIds.length;
  const numMap = pedagogy.numericProgress ?? {};
  const numericDone =
    numericTotal > 0
      ? numericIds.filter((pid) => numMap[`${lessonId}:${pid}`]?.solved).length
      : 0;
  const numericSatisfied = numericTotal === 0 || numericDone > 0;

  let level: MasteryLevel = 0;
  if (
    quizScore !== null &&
    quizScore >= 80 &&
    (challengeAutonomous || labMissionDone) &&
    (completed || checkpointsDone > 0) &&
    numericSatisfied
  ) {
    level = 3;
  } else if (
    (quizScore !== null && quizScore >= 60) ||
    (completed && (labMissionDone || challengePassed || checkpointsDone > 0 || numericDone > 0))
  ) {
    level = 2;
  } else if (
    completed ||
    checkpointsDone > 0 ||
    numericDone > 0 ||
    labMissionDone ||
    challengePassed ||
    (quizScore !== null && quizScore > 0)
  ) {
    level = 1;
  }

  const labels: Record<MasteryLevel, { es: string; en: string }> = {
    0: { es: 'Nivel 0 · Pendiente', en: 'Level 0 · Pending' },
    1: { es: 'Nivel 1 · Explorado', en: 'Level 1 · Explored' },
    2: { es: 'Nivel 2 · Conceptual + Lab', en: 'Level 2 · Conceptual + Lab' },
    3: { es: 'Nivel 3 · Dominio Verificado ★', en: 'Level 3 · Verified Mastery ★' },
  };

  return {
    level,
    labelEs: labels[level].es,
    labelEn: labels[level].en,
    checkpointsDone,
    checkpointsTotal,
    numericDone,
    numericTotal,
    quizScore,
    labMissionDone,
    challengePassed,
    challengeAutonomous,
  };
}

export function usePedagogyState(userId?: number | string) {
  const [state, setState] = useState<PedagogyState>(() => loadPedagogyState(userId));

  useEffect(() => {
    setState(loadPedagogyState(userId));
    const onUpdate = () => setState(loadPedagogyState(userId));
    window.addEventListener('quanta-pedagogy-updated', onUpdate);
    window.addEventListener('storage', onUpdate);
    return () => {
      window.removeEventListener('quanta-pedagogy-updated', onUpdate);
      window.removeEventListener('storage', onUpdate);
    };
  }, [userId]);

  const update = useCallback(
    (mutator: (prev: PedagogyState) => PedagogyState) => {
      const current = loadPedagogyState(userId);
      const next = mutator(current);
      savePedagogyState(userId, next);
      setState(next);
    },
    [userId],
  );

  const recordCheckpoint = useCallback(
    (lessonId: string, checkpointId: string, selectedOrigIdx: number, correct: boolean) => {
      update((prev) => ({
        ...prev,
        checkpoints: {
          ...prev.checkpoints,
          [`${lessonId}:${checkpointId}`]: {
            selectedOrigIdx,
            correct,
            answeredAt: new Date().toISOString(),
          },
        },
      }));
    },
    [update],
  );

  const recordMissionPredict = useCallback(
    (lessonId: string, missionId: string, predictSelectedIdx: number, predictCorrect: boolean) => {
      const key = `${lessonId}:${missionId}`;
      update((prev) => ({
        ...prev,
        missions: {
          ...prev.missions,
          [key]: {
            ...(prev.missions[key] ?? {}),
            predictSelectedIdx,
            predictCorrect,
          },
        },
      }));
    },
    [update],
  );

  const recordMissionVerify = useCallback(
    (lessonId: string, missionId: string, verified: boolean) => {
      const key = `${lessonId}:${missionId}`;
      update((prev) => ({
        ...prev,
        missions: {
          ...prev.missions,
          [key]: {
            ...(prev.missions[key] ?? {}),
            verified,
            completedAt: verified ? new Date().toISOString() : prev.missions[key]?.completedAt,
          },
        },
      }));
    },
    [update],
  );

  const recordMissionExplain = useCallback(
    (lessonId: string, missionId: string, explainText: string) => {
      const key = `${lessonId}:${missionId}`;
      update((prev) => ({
        ...prev,
        missions: {
          ...prev.missions,
          [key]: {
            ...(prev.missions[key] ?? {}),
            explainText,
            explainAck: true,
            completedAt: new Date().toISOString(),
          },
        },
      }));
    },
    [update],
  );

  const recordChallengeAttempt = useCallback(
    (challengeId: string, passed: boolean) => {
      update((prev) => {
        const cur = prev.challengeMeta[challengeId] ?? {
          attempts: 0,
          hintsRevealed: 0,
          viewedSolution: false,
          autonomousPass: false,
        };
        return {
          ...prev,
          challengeMeta: {
            ...prev.challengeMeta,
            [challengeId]: {
              ...cur,
              attempts: cur.attempts + 1,
              autonomousPass: cur.autonomousPass || (passed && !cur.viewedSolution),
            },
          },
        };
      });
    },
    [update],
  );

  const recordChallengeHint = useCallback(
    (challengeId: string, hintsRevealed: number) => {
      update((prev) => {
        const cur = prev.challengeMeta[challengeId] ?? {
          attempts: 0,
          hintsRevealed: 0,
          viewedSolution: false,
          autonomousPass: false,
        };
        return {
          ...prev,
          challengeMeta: {
            ...prev.challengeMeta,
            [challengeId]: {
              ...cur,
              hintsRevealed: Math.max(cur.hintsRevealed, hintsRevealed),
            },
          },
        };
      });
    },
    [update],
  );

  const recordChallengeViewSolution = useCallback(
    (challengeId: string) => {
      update((prev) => {
        const cur = prev.challengeMeta[challengeId] ?? {
          attempts: 0,
          hintsRevealed: 0,
          viewedSolution: false,
          autonomousPass: false,
        };
        return {
          ...prev,
          challengeMeta: {
            ...prev.challengeMeta,
            [challengeId]: {
              ...cur,
              viewedSolution: true,
            },
          },
        };
      });
    },
    [update],
  );

  const recordParsonsComplete = useCallback(
    (activityId: string, attempts: number) => {
      update((prev) => ({
        ...prev,
        parsonsProgress: {
          ...prev.parsonsProgress,
          [activityId]: {
            completed: true,
            attempts,
            completedAt: new Date().toISOString(),
          },
        },
      }));
    },
    [update],
  );

  const recordMisconception = useCallback(
    (tag: string, lessonId: string, resolved: boolean) => {
      if (!tag) return;
      update((prev) => {
        const cur = prev.misconceptions[tag];
        return {
          ...prev,
          misconceptions: {
            ...prev.misconceptions,
            [tag]: {
              tag,
              lessonId,
              count: resolved ? (cur?.count ?? 0) : (cur?.count ?? 0) + 1,
              lastSeenAt: new Date().toISOString(),
              resolved,
            },
          },
        };
      });
    },
    [update],
  );

  const saveOnboarding = useCallback(
    (onboarding: OnboardingState) => {
      update((prev) => ({
        ...prev,
        onboarding,
      }));
    },
    [update],
  );

  const recordNumericAttempt = useCallback(
    (lessonId: string, questionId: string, solved: boolean, value?: number) => {
      const key = `${lessonId}:${questionId}`;
      update((prev) => {
        const curMap = prev.numericProgress ?? {};
        const cur = curMap[key];
        const nextSolved = Boolean(cur?.solved || solved);
        const now = new Date().toISOString();
        return {
          ...prev,
          numericProgress: {
            ...curMap,
            [key]: {
              solved: nextSolved,
              attempts: (cur?.attempts ?? 0) + 1,
              lastValue: value !== undefined ? value : cur?.lastValue,
              solvedAt: nextSolved ? cur?.solvedAt || now : '',
            },
          },
        };
      });
    },
    [update],
  );

  const recordExamResult = useCallback(
    (trackId: string, score: number, passed: boolean) => {
      update((prev) => {
        const curMap = prev.examResults ?? {};
        const cur = curMap[trackId];
        const nextPassed = Boolean(cur?.passed || passed);
        const now = new Date().toISOString();
        return {
          ...prev,
          examResults: {
            ...curMap,
            [trackId]: {
              passed: nextPassed,
              bestScore: Math.max(cur?.bestScore ?? 0, Math.round(score)),
              attempts: (cur?.attempts ?? 0) + 1,
              passedAt: nextPassed ? cur?.passedAt || now : '',
              updatedAt: now,
            },
          },
        };
      });
    },
    [update],
  );

  return {
    state,
    recordCheckpoint,
    recordMissionPredict,
    recordMissionVerify,
    recordMissionExplain,
    recordChallengeAttempt,
    recordChallengeHint,
    recordChallengeViewSolution,
    recordParsonsComplete,
    recordMisconception,
    saveOnboarding,
    recordNumericAttempt,
    recordExamResult,
  };
}
