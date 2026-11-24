import type { BiText } from '../types';

export interface ParsonsActivity {
  id: string;
  lessonId: string;
  trackId: string;
  kind: 'parsons' | 'debug' | 'predict';
  title: BiText;
  prompt: BiText;
  /** For 'parsons': correct ordered lines; distractors are in distractorLines */
  correctLines?: string[];
  distractorLines?: string[];
  /** For 'debug' / 'predict': code snippet shown to inspect */
  codeSnippet?: string;
  options?: BiText[];
  correctOptionIndex?: number;
  explanation: BiText;
}

export const PARSONS_ACTIVITIES: ParsonsActivity[] = [
  {
    id: 'primm-visual-hzh',
    lessonId: 'math-visual-intuition',
    trackId: 'core-math',
    kind: 'parsons',
    title: {
      es: 'Parsons · Interferencia H → Z → H sin usar puerta X',
      en: 'Parsons · H → Z → H Interference Without an X Gate',
    },
    prompt: {
      es: 'Ordena las instrucciones de Qiskit 2.x para transformar |0⟩ en −|1⟩ usando únicamente interferencia de fase (H, Z, H) y descartando los distractores.',
      en: 'Order the Qiskit 2.x lines to transform |0⟩ into −|1⟩ using only phase interference (H, Z, H) while excluding distractors.',
    },
    correctLines: [
      'qc = QuantumCircuit(1)',
      'qc.h(0)  # |0> -> |+>',
      'qc.z(0)  # |+> -> |->',
      'qc.h(0)  # |-> -> |1>',
    ],
    distractorLines: ['qc.x(0)  # Prohibido en este ejercicio', 'qc.measure_all()  # Destruye coherencia antes del segundo H'],
    explanation: {
      es: 'La primera H crea |+⟩; Z invierte la fase de |1⟩ produciendo |−⟩; la segunda H interfiere constructivamente hacia |1⟩.',
      en: 'The first H creates |+⟩; Z flips the phase on |1⟩ yielding |−⟩; the second H constructively interferes into |1⟩.',
    },
  },
  {
    id: 'primm-braket-adjoint',
    lessonId: 'math-complex-braket',
    trackId: 'core-math',
    kind: 'debug',
    title: {
      es: 'Debug · Bug de conjugación en producto interno ⟨φ|ψ⟩',
      en: 'Debug · Missing Complex Conjugation in Inner Product ⟨φ|ψ⟩',
    },
    prompt: {
      es: '¿Por qué la siguiente función devuelve ⟨ψ|ψ⟩ = 0 para el estado válido |ψ⟩ = (|0⟩ + i|1⟩)/√2?',
      en: 'Why does the following function return ⟨ψ|ψ⟩ = 0 for the valid normalized state |ψ⟩ = (|0⟩ + i|1⟩)/√2?',
    },
    codeSnippet: `def broken_inner_product(phi: np.ndarray, psi: np.ndarray) -> complex:
    # Bug: uses transpose instead of conjugate transpose!
    return complex(np.dot(phi, psi))`,
    options: [
      {
        es: 'Porque np.dot(phi, psi) no conjuga phi: calcula 1² + i² = 1 − 1 = 0 en vez de np.vdot(phi, psi) = ⟨φ|ψ⟩',
        en: 'Because np.dot(phi, psi) fails to conjugate phi: it computes 1² + i² = 1 − 1 = 0 instead of np.vdot(phi, psi) = ⟨φ|ψ⟩',
      },
      {
        es: 'Porque NumPy no soporta números complejos con parte imaginaria unitaria',
        en: 'Because NumPy does not support complex numbers with unit imaginary part',
      },
      {
        es: 'Porque el estado (|0⟩ + i|1⟩)/√2 tiene norma nula en el espacio de Hilbert C²',
        en: 'Because the state (|0⟩ + i|1⟩)/√2 has zero norm in the C² Hilbert space',
      },
    ],
    correctOptionIndex: 0,
    explanation: {
      es: 'El bra ⟨φ| requiere transponer y conjugar: `np.vdot(phi, psi)` o `np.conj(phi) @ psi`.',
      en: 'Forming the bra ⟨φ| requires complex conjugation: use `np.vdot(phi, psi)` or `np.conj(phi) @ psi`.',
    },
  },
  {
    id: 'primm-eigen-unitary',
    lessonId: 'math-operators-eigen',
    trackId: 'core-math',
    kind: 'parsons',
    title: {
      es: 'Parsons · Verificación de Unitariedad y Hermiticidad en NumPy',
      en: 'Parsons · Verifying Unitarity and Hermiticity in NumPy',
    },
    prompt: {
      es: 'Ordena los bloques para calcular el adjunto hermítico M† y comprobar si M es unitaria (M†M = I) y hermítica (M† = M).',
      en: 'Order the blocks to compute the Hermitian adjoint M† and test whether M is unitary (M†M = I) and Hermitian (M† = M).',
    },
    correctLines: [
      'dag = mat.conj().T',
      'identity = np.eye(mat.shape[0], dtype=complex)',
      'is_unitary = bool(np.allclose(dag @ mat, identity))',
      'is_hermitian = bool(np.allclose(dag, mat))',
    ],
    distractorLines: ['dag = mat.T  # Olvida conjugar entradas complejas'],
    explanation: {
      es: 'El adjunto hermítico es `mat.conj().T`; `np.allclose(dag @ mat, I)` verifica unitariedad y `np.allclose(dag, mat)` verifica hermiticidad.',
      en: 'The Hermitian adjoint is `mat.conj().T`; `np.allclose(dag @ mat, I)` checks unitarity and `np.allclose(dag, mat)` checks Hermiticity.',
    },
  },
  {
    id: 'primm-tensor-endian',
    lessonId: 'math-tensor-products',
    trackId: 'core-math',
    kind: 'predict',
    title: {
      es: 'Predict · Convención Little-Endian de Qiskit en 2 Qubits',
      en: 'Predict · Qiskit Little-Endian Convention on 2 Qubits',
    },
    prompt: {
      es: 'Predice qué bitstring tiene probabilidad 1.0 tras ejecutar este circuito en Qiskit 2.x:',
      en: 'Predict which bitstring has probability 1.0 after running this Qiskit 2.x circuit:',
    },
    codeSnippet: `qc = QuantumCircuit(2)
qc.x(0)  # Aplica X únicamente sobre el qubit q0
sv = Statevector.from_instruction(qc)
print(sv.probabilities_dict())`,
    options: [
      {
        es: "{'10': 1.0} porque q0 siempre se escribe a la izquierda del string",
        en: "{'10': 1.0} because q0 is always written at the left end of the string",
      },
      {
        es: "{'01': 1.0} porque Qiskit ordena los estados como |q₁ q₀⟩ (q0 es el bit menos significativo a la derecha)",
        en: "{'01': 1.0} because Qiskit orders basis states as |q₁ q₀⟩ (q0 is the rightmost least-significant bit)",
      },
      {
        es: "{'11': 1.0} porque la puerta X se propaga automáticamente por producto tensorial",
        en: "{'11': 1.0} because the X gate automatically spreads across tensor factors",
      },
    ],
    correctOptionIndex: 1,
    explanation: {
      es: 'En Qiskit, el estado de n qubits se indexa como |q_{n-1}...q_1 q_0⟩, por lo que activar q0 produce |01⟩.',
      en: 'In Qiskit, an n-qubit ket is indexed |q_{n-1}...q_1 q_0⟩, so flipping q0 yields |01⟩.',
    },
  },
  {
    id: 'primm-bloch-relative-phase',
    lessonId: 'qm-postulates-bloch',
    trackId: 'core-qm',
    kind: 'debug',
    title: {
      es: 'Debug · ¿Por qué medir en Z no distingue |+⟩ de |−⟩?',
      en: 'Debug · Why Direct Z Readout Cannot Distinguish |+⟩ from |−⟩',
    },
    prompt: {
      es: 'Un estudiante quiere distinguir |−⟩ de |+⟩ con certeza, pero su circuito da 50% |0⟩ y 50% |1⟩ en ambos casos. ¿Qué línea falta antes de medir?',
      en: 'A learner wants to deterministically distinguish |−⟩ from |+⟩, but their circuit yields 50% |0⟩ and 50% |1⟩ for both. Which line is missing before measurement?',
    },
    codeSnippet: `qc = QuantumCircuit(1, 1)
# El estado de entrada ya es |+> o |->
# TODO: rotar de la base X a la base Z antes de medir
qc.measure(0, 0)`,
    options: [
      {
        es: 'Insertar qc.z(0) antes de qc.measure(0, 0)',
        en: 'Insert qc.z(0) prior to qc.measure(0, 0)',
      },
      {
        es: 'Insertar qc.h(0) antes de qc.measure(0, 0) para mapear |+⟩ → |0⟩ y |−⟩ → |1⟩',
        en: 'Insert qc.h(0) prior to qc.measure(0, 0) to map |+⟩ → |0⟩ and |−⟩ → |1⟩',
      },
      {
        es: 'Reemplazar qc.measure(0, 0) por qc.reset(0)',
        en: 'Replace qc.measure(0, 0) with qc.reset(0)',
      },
    ],
    correctOptionIndex: 1,
    explanation: {
      es: 'Medir en la base X equivale a aplicar H (cambio de base X → Z) seguido de medición estándar en Z.',
      en: 'Measuring in the X basis is implemented by applying H (X → Z basis change) followed by standard Z readout.',
    },
  },
  {
    id: 'primm-teleport-order',
    lessonId: 'qm-entanglement-teleport',
    trackId: 'core-qm',
    kind: 'parsons',
    title: {
      es: 'Parsons · Protocolo de Teletransportación Cuántica',
      en: 'Parsons · Quantum Teleportation Circuit Skeleton',
    },
    prompt: {
      es: 'Ordena las etapas del protocolo de teletransportación para transferir el estado de q0 a q2 usando el par de Bell compartido en (q1, q2).',
      en: 'Order the stages of quantum teleportation to transfer the state on q0 onto q2 using the shared Bell pair on (q1, q2).',
    },
    correctLines: [
      'qc.h(1); qc.cx(1, 2)  # 1. Crear par de Bell entre Alice (q1) y Bob (q2)',
      'qc.cx(0, 1); qc.h(0)  # 2. Cambio a base de Bell en Alice (q0, q1)',
      'qc.cz(0, 2)           # 3. Corrección de fase Z condicionada a q0',
      'qc.cx(1, 2)           # 4. Corrección de bit X condicionada a q1',
    ],
    distractorLines: ['qc.swap(0, 2)  # Envío físico directo (prohibido en teletransportación)'],
    explanation: {
      es: 'Primero se comparte el par EPR (q1,q2), luego Alice entrelaza su mensaje q0 con q1 y rota con H, y finalmente Bob aplica las correcciones X y Z.',
      en: 'First share the EPR pair (q1,q2), then Alice entangles q0 with q1 and applies H, and finally Bob applies conditional X and Z corrections.',
    },
  },
  {
    id: 'primm-kickback-order',
    lessonId: 'qm-two-qubit-kickback',
    trackId: 'core-qm',
    kind: 'parsons',
    title: {
      es: 'Parsons · Construcción del Retroceso de Fase (Phase Kickback)',
      en: 'Parsons · Constructing Phase Kickback on the Control Qubit',
    },
    prompt: {
      es: 'Ordena los pasos para preparar el objetivo q1 en el autoestado |−⟩, el control q0 en |+⟩, ejecutar CNOT(q0 → q1) y convertir el retroceso de fase en |1⟩ sobre q0.',
      en: 'Order the steps to prepare target q1 in eigenstate |−⟩, control q0 in |+⟩, apply CNOT(q0 → q1), and convert the phase kickback into |1⟩ on q0.',
    },
    correctLines: [
      'qc.x(1); qc.h(1)  # Preparar objetivo q1 en |->',
      'qc.h(0)           # Preparar control q0 en |+>',
      'qc.cx(0, 1)       # Phase kickback: |+>|-> se convierte en |->|->',
      'qc.h(0)           # Interferencia en control q0: |-> se convierte en |1>',
    ],
    distractorLines: ['qc.cx(1, 0)  # Dirección invertida'],
    explanation: {
      es: 'Como |−⟩ es autoestado de X con autovalor −1, CNOT(q0,q1) transfiere ese signo al control q0 sin alterar q1.',
      en: 'Because |−⟩ is an X eigenstate with eigenvalue −1, CNOT(q0,q1) kicks the −1 phase onto control q0 while leaving q1 invariant.',
    },
  },
  {
    id: 'primm-density-purity',
    lessonId: 'qm-density-noise',
    trackId: 'core-qm',
    kind: 'predict',
    title: {
      es: 'Predict · Traza vs. Pureza del Estado Mixto Maximizado',
      en: 'Predict · Trace vs. Purity of a Maximally Mixed State',
    },
    prompt: {
      es: 'En un sistema de 1 qubit bajo desfase total, la matriz de densidad es ρ = 0.5|0⟩⟨0| + 0.5|1⟩⟨1| = I/2. ¿Qué imprime el código?',
      en: 'For a 1-qubit system after complete dephasing, ρ = 0.5|0⟩⟨0| + 0.5|1⟩⟨1| = I/2. What does this snippet print?',
    },
    codeSnippet: `rho = np.array([[0.5, 0.0], [0.0, 0.5]])
print(round(np.trace(rho), 2), round(np.trace(rho @ rho), 2))`,
    options: [
      {
        es: '0.5 0.5 (ambas caen a la mitad por pérdida de probabilidad)',
        en: '0.5 0.5 (both drop in half due to probability loss)',
      },
      {
        es: '1.0 0.5 (Tr(ρ) = 1 conserva la probabilidad total, mientras que la pureza Tr(ρ²) cae a 0.5)',
        en: '1.0 0.5 (Tr(ρ) = 1 preserves total probability, whereas purity Tr(ρ²) drops to 0.5)',
      },
      {
        es: '1.0 1.0 (toda matriz diagonal con entradas positivas es un estado puro)',
        en: '1.0 1.0 (every diagonal matrix with positive entries is a pure state)',
      },
    ],
    correctOptionIndex: 1,
    explanation: {
      es: 'La traza Tr(ρ) siempre vale 1.0; la pureza Tr(ρ²) mide cuán puro es el estado (1.0 puro, 1/d totalmente mixto).',
      en: 'Trace Tr(ρ) is always 1.0; purity Tr(ρ²) distinguishes pure states (1.0) from mixed states (down to 1/d).',
    },
  },
  {
    id: 'primm-qiskit2-v2-api',
    lessonId: 'prog-qiskit2-primitives',
    trackId: 'core-programming',
    kind: 'debug',
    title: {
      es: 'Debug · Migración de Qiskit 0.x Legacy a Primitivas Qiskit 2.x V2',
      en: 'Debug · Migrating Legacy Qiskit 0.x to Qiskit 2.x V2 Primitives',
    },
    prompt: {
      es: 'Este script escrito para Qiskit 0.x falla con ImportError/AttributeError en Qiskit 2.x. ¿Cuál es el reemplazo correcto?',
      en: 'This legacy Qiskit 0.x snippet fails with ImportError/AttributeError in Qiskit 2.x. Which replacement is valid?',
    },
    codeSnippet: `# Código roto de Qiskit 0.x:
from qiskit import Aer, execute
qc.cnot(0, 1)
job = execute(qc, Aer.get_backend('qasm_simulator'), shots=1024)`,
    options: [
      {
        es: 'Usar qc.cx(0, 1) y StatevectorSampler().run([qc], shots=1024) (o AerSimulator().run(qc, shots=1024))',
        en: 'Use qc.cx(0, 1) and StatevectorSampler().run([qc], shots=1024) (or AerSimulator().run(qc, shots=1024))',
      },
      {
        es: 'Mantener qiskit.execute() pero cambiar cnot por u3(pi, 0, pi)',
        en: 'Keep qiskit.execute() and replace cnot with u3(pi, 0, pi)',
      },
      {
        es: 'Importar BasicAer desde qiskit.providers.basicaer',
        en: 'Import BasicAer from qiskit.providers.basicaer',
      },
    ],
    correctOptionIndex: 0,
    explanation: {
      es: 'En Qiskit 2.x `execute`, `Aer` en raíz y `.cnot()` fueron eliminados; se usa `qc.cx(0, 1)` y las primitivas V2 (`StatevectorSampler` / `AerSimulator`).',
      en: 'In Qiskit 2.x `execute`, root `Aer`, and `.cnot()` were removed in favor of `qc.cx(0, 1)` and V2 primitives (`StatevectorSampler` / `AerSimulator`).',
    },
  },
  {
    id: 'primm-dynamic-if-test',
    lessonId: 'prog-dynamic-aer',
    trackId: 'core-programming',
    kind: 'parsons',
    title: {
      es: 'Parsons · Feed-Forward Clásico con qc.if_test en Qiskit 2.x',
      en: 'Parsons · Classical Feed-Forward with qc.if_test in Qiskit 2.x',
    },
    prompt: {
      es: 'Ordena las líneas para medir q0 en c[0], resetear q0 y aplicar X sobre q1 si c[0] == 1 usando la sintaxis de Qiskit 2.x.',
      en: 'Order the lines to measure q0 into c[0], reset q0, and apply X on q1 if c[0] == 1 using Qiskit 2.x syntax.',
    },
    correctLines: [
      'qc = QuantumCircuit(2, 1)',
      'qc.h(0); qc.measure(0, 0)',
      'qc.reset(0)',
      'with qc.if_test((qc.clbits[0], 1)):',
      '    qc.x(1)',
    ],
    distractorLines: ['qc.x(1).c_if(0, 1)  # API eliminada en Qiskit 2.x'],
    explanation: {
      es: 'En Qiskit 2.x el flujo de control dinámico compatible con OpenQASM 3 se escribe con el gestor de contexto `with qc.if_test((clbit, val)):`.',
      en: 'In Qiskit 2.x OpenQASM 3 dynamic control flow uses the context manager `with qc.if_test((clbit, val)):`.',
    },
  },
  {
    id: 'primm-bv-oracle',
    lessonId: 'algo-oracles-dj-bv-simon',
    trackId: 'spec-algorithms',
    kind: 'parsons',
    title: {
      es: 'Parsons · Algoritmo de Bernstein–Vazirani en 1 Consulta',
      en: 'Parsons · Single-Query Bernstein–Vazirani Algorithm',
    },
    prompt: {
      es: 'Ordena las etapas del circuito de Bernstein–Vazirani para extraer el secreto s = "101" en una sola llamada al oráculo.',
      en: 'Order the stages of the Bernstein–Vazirani circuit to extract secret string s = "101" in a single oracle call.',
    },
    correctLines: [
      'qc.x(3); qc.h(3)          # 1. Ancilla q3 en autoestado |->',
      'qc.h([0, 1, 2])           # 2. Registro de entrada en superposición uniforme',
      'qc.cx(0, 3); qc.cx(2, 3)  # 3. Oráculo f(x) = s·x mod 2 para s = 101',
      'qc.h([0, 1, 2])           # 4. Segunda capa Hadamard que revela |s>',
    ],
    distractorLines: ['qc.h(3)  # No necesario sobre la ancilla al final para leer el registro de datos'],
    explanation: {
      es: 'Cada CNOT desde los bits con s_i = 1 hacia la ancilla en |−⟩ induce un phase kickback (−1)^{s·x}, que la capa H final transforma directamente en |s⟩.',
      en: 'Each CNOT from bits where s_i = 1 into the |−⟩ ancilla kicks back (−1)^{s·x}, which the final H layer maps directly to |s⟩.',
    },
  },
  {
    id: 'primm-qft-shor',
    lessonId: 'algo-oracles-qft-shor',
    trackId: 'spec-algorithms',
    kind: 'parsons',
    title: {
      es: 'Parsons · QFT de 2 Qubits con SWAP Final',
      en: 'Parsons · 2-Qubit Quantum Fourier Transform with Final SWAP',
    },
    prompt: {
      es: 'Ordena las compuertas para implementar exactamente la QFT de 2 qubits siguiendo la convención de orden de bits de Qiskit.',
      en: 'Order the gates to implement the exact 2-qubit QFT matching Qiskit bit ordering.',
    },
    correctLines: [
      'qc.h(1)',
      'qc.cp(np.pi / 2, 0, 1)',
      'qc.h(0)',
      'qc.swap(0, 1)',
    ],
    distractorLines: ['qc.cx(0, 1)  # Reemplazaría la rotación controlada de fase π/2 por un NOT'],
    explanation: {
      es: 'La QFT aplica H al bit más significativo, rotaciones de fase controladas decrecientes, H al siguiente bit y finalmente invierte el orden con SWAP.',
      en: 'QFT applies H to the most significant qubit, decreasing controlled-phase rotations, H to the next qubit, and finally reverses bit order via SWAP.',
    },
  },
  {
    id: 'primm-grover-diffuser',
    lessonId: 'algo-grover-amplitude',
    trackId: 'spec-algorithms',
    kind: 'debug',
    title: {
      es: 'Debug · Sobre-rotación en Búsqueda de Grover (N = 4)',
      en: 'Debug · Over-Rotation Bug in 2-Qubit Grover Search (N = 4)',
    },
    prompt: {
      es: 'Para N = 4 estados (2 qubits) y M = 1 solución marcada, este bucle ejecuta 2 iteraciones de Grover y obtiene solo 25% de éxito. ¿Por qué?',
      en: 'For N = 4 states (2 qubits) and M = 1 marked item, this loop runs 2 Grover iterations and gets only 25% success. Why?',
    },
    codeSnippet: `qc = QuantumCircuit(2)
qc.h([0, 1])
for _ in range(2):  # <-- 2 iteraciones para N=4, M=1
    apply_oracle(qc)
    apply_diffuser(qc)`,
    options: [
      {
        es: 'Para N=4 y M=1 el ángulo inicial es θ = arcsin(1/2) = 30°; en k=1 iteración alcanza sin²(3·30°) = 100%, y en k=2 sobre-rota a sin²(150°) = 25%',
        en: 'For N=4, M=1 the initial angle is θ = arcsin(1/2) = 30°; k=1 iteration hits sin²(3·30°) = 100%, whereas k=2 over-rotates to sin²(150°) = 25%',
      },
      {
        es: 'Porque Grover requiere al menos k = 16 iteraciones para converger en 2 qubits',
        en: 'Because Grover requires at least k = 16 iterations to converge on 2 qubits',
      },
      {
        es: 'Porque el difusor de Grover solo funciona cuando el número de qubits es impar',
        en: 'Because the Grover diffuser only works when the number of qubits is odd',
      },
    ],
    correctOptionIndex: 0,
    explanation: {
      es: 'Grover es una rotación en el plano {|w⟩, |s′⟩}: con N=4, 1 sola iteración alcanza el 100% exacto.',
      en: 'Grover rotates in the {|w⟩, |s′⟩} plane: for N=4, a single iteration reaches 100% success.',
    },
  },
  {
    id: 'primm-qec-syndrome',
    lessonId: 'qec-stabilizers-basics',
    trackId: 'spec-qec',
    kind: 'parsons',
    title: {
      es: 'Parsons · Extracción No-Destructiva de Síndromes Z₀Z₁ y Z₁Z₂',
      en: 'Parsons · Non-Destructive Syndrome Extraction for Z₀Z₁ and Z₁Z₂',
    },
    prompt: {
      es: 'Ordena las operaciones para extraer los síndromes de paridad en las ancillas q3 y q4 sin medir ni colapsar los qubits de datos q0, q1, q2.',
      en: 'Order the operations to extract parity syndromes into ancillas q3 and q4 without measuring or collapsing data qubits q0, q1, q2.',
    },
    correctLines: [
      'qc.cx(0, 1); qc.cx(0, 2)  # Codificar |psi> en repetición de 3 qubits',
      'qc.cx(0, 3); qc.cx(1, 3)  # Ancilla q3 mide paridad Z0*Z1',
      'qc.cx(1, 4); qc.cx(2, 4)  # Ancilla q4 mide paridad Z1*Z2',
      'qc.measure([3, 4], [0, 1])  # Medir SOLO las ancillas de síndrome',
    ],
    distractorLines: ['qc.measure([0, 1, 2], [0, 1, 2])  # Destruye la superposición lógica'],
    explanation: {
      es: 'En QEC jamás medimos directamente los qubits de datos durante el ciclo; transferimos la paridad a qubits ancilla y medimos solo las ancillas.',
      en: 'In QEC we never measure data qubits directly mid-cycle; we entangle parity into ancillas and measure only the ancillas.',
    },
  },
  {
    id: 'primm-vqe-estimator',
    lessonId: 'chem-vqe-sqd',
    trackId: 'spec-chemistry',
    kind: 'parsons',
    title: {
      es: 'Parsons · Evaluación de Energía Molecular ⟨H⟩ con StatevectorEstimator',
      en: 'Parsons · Molecular Energy ⟨H⟩ Evaluation with StatevectorEstimator',
    },
    prompt: {
      es: 'Ordena los pasos para evaluar el valor esperado ⟨ψ(θ)|H|ψ(θ)⟩ usando la API V2 de Qiskit 2.x.',
      en: 'Order the steps to evaluate the expectation value ⟨ψ(θ)|H|ψ(θ)⟩ using Qiskit 2.x V2 primitives.',
    },
    correctLines: [
      'hamiltonian = SparsePauliOp.from_list([("ZZ", -0.5), ("XX", 0.2)])',
      'estimator = StatevectorEstimator()',
      'pub = (ansatz_circuit, hamiltonian, [theta_val])',
      'energy = float(estimator.run([pub]).result()[0].data.evs)',
    ],
    distractorLines: ['counts = StatevectorSampler().run([ansatz_circuit]).result()[0].data.meas.get_counts()'],
    explanation: {
      es: 'En Qiskit 2.x `StatevectorEstimator` recibe una lista de PUBs `(circuit, observable, parameter_values)` y devuelve el valor esperado en `.data.evs`.',
      en: 'In Qiskit 2.x `StatevectorEstimator` accepts a list of PUBs `(circuit, observable, parameter_values)` and returns expectation values in `.data.evs`.',
    },
  },
];
