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
    id: 'primm-pre0-euler-phase',
    lessonId: 'pre0-complex-argand',
    trackId: 'core-pre0',
    kind: 'predict',
    title: {
      es: 'Predict · Cuadrado complejo z² vs. Probabilidad |z|²',
      en: 'Predict · Complex Square z² vs. Born Probability |z|²',
    },
    prompt: {
      es: 'Si un qubit tiene amplitud z = i/√2 en el estado |1⟩, ¿por qué `(1j / np.sqrt(2)) ** 2` NO entrega la probabilidad correcta de medir |1⟩?',
      en: 'If a qubit has amplitude z = i/√2 on |1⟩, why does `(1j / np.sqrt(2)) ** 2` NOT return the valid probability of measuring |1⟩?',
    },
    codeSnippet: `amp = 1j / np.sqrt(2)
wrong_p = amp ** 2        # -0.5 + 0j !!
right_p = abs(amp) ** 2   # +0.5`,
    options: [
      {
        es: 'Porque amp ** 2 calcula (i/√2)(i/√2) = −0.5, mientras la regla de Born conjuga primero: z*·z = |z|² = +0.5',
        en: 'Because amp ** 2 yields (i/√2)(i/√2) = −0.5, whereas Born’s rule conjugates first: z*·z = |z|² = +0.5',
      },
      {
        es: 'Porque Python redondea 1/√2 a cero cuando se eleva al cuadrado con números imaginarios',
        en: 'Because Python rounds 1/√2 down to zero whenever complex numbers are squared',
      },
      {
        es: 'Porque una amplitud imaginaria pura representa un estado prohibido con probabilidad nula',
        en: 'Because a pure imaginary amplitude always denotes a zero-probability forbidden state',
      },
    ],
    correctOptionIndex: 0,
    explanation: {
      es: 'Elevar al cuadrado un complejo sin conjugar deja i² = −1. Usar siempre `abs(z)**2` o `(z.conjugate() * z).real`.',
      en: 'Squaring without conjugation leaves i² = −1. Always use `abs(z)**2` or `(z.conjugate() * z).real`.',
    },
  },
  {
    id: 'primm-pre0-matrix-order',
    lessonId: 'pre0-vectors-matrices',
    trackId: 'core-pre0',
    kind: 'parsons',
    title: {
      es: 'Parsons · Orden Correcto de Composición Matricial X seguido de H sobre |0⟩',
      en: 'Parsons · Correct Matrix Composition Order: X Then H on |0⟩',
    },
    prompt: {
      es: 'Ordena los pasos en NumPy para construir el estado |−⟩ aplicando primero X y luego H sobre |0⟩, recordando que las matrices actúan de derecha a izquierda.',
      en: 'Order the NumPy lines to form |−⟩ by applying X first and then H onto |0⟩, remembering matrices act right-to-left.',
    },
    correctLines: [
      'ket0 = np.array([1.0, 0.0], dtype=complex)',
      'after_x = X @ ket0        # |0> -> |1>',
      'final_state = H @ after_x # |1> -> |->',
    ],
    distractorLines: ['wrong_order = X @ H @ ket0  # Aplica H primero y luego X'],
    explanation: {
      es: 'En notación matricial `M2 @ M1 @ v`, primero actúa `M1` sobre `v` y luego `M2`. Aplicar X y luego H produce H|1⟩ = |−⟩, mientras X H|0⟩ produce X|+⟩ = |+⟩.',
      en: 'In `M2 @ M1 @ v`, `M1` acts first on `v` followed by `M2`. Applying X then H gives H|1⟩ = |−⟩, whereas X(H|0⟩) leaves |+⟩ unchanged.',
    },
  },
  {
    id: 'primm-pre0-matmul-vs-mul',
    lessonId: 'pre0-python-numpy-lab',
    trackId: 'core-pre0',
    kind: 'debug',
    title: {
      es: 'Debug · Bug de Operador * vs. @ en Álgebra Cuántica con NumPy',
      en: 'Debug · Elementwise * vs. Matrix Multiply @ Bug in NumPy',
    },
    prompt: {
      es: '¿Por qué `X * ket0` devuelve `[0, 0]` / una matriz 2×2 con columna invertida en vez de devolver `[0, 1]` al aplicar X a |0⟩?',
      en: 'Why does `X * ket0` produce a 2×2 broadcast matrix instead of the flipped 2D vector `[0, 1]` when applying X to |0⟩?',
    },
    codeSnippet: `X = np.array([[0, 1], [1, 0]], dtype=complex)
ket0 = np.array([1, 0], dtype=complex)
broken = X * ket0   # [[0, 0], [1, 0]] (broadcasting!)
fixed = X @ ket0    # [0, 1]`,
    options: [
      {
        es: 'Porque en NumPy `*` es multiplicación elemento a elemento con broadcasting, mientras `@` ejecuta el producto matriz-vector real',
        en: 'Because in NumPy `*` performs elementwise multiplication with broadcasting, whereas `@` performs matrix-vector multiplication',
      },
      {
        es: 'Porque `ket0` requiere ser declarado con `dtype=float32` antes de multiplicarlo',
        en: 'Because `ket0` must be declared as `dtype=float32` prior to any multiplication',
      },
      {
        es: 'Porque Pauli-X es una matriz hermítica que solo admite producto con `np.kron`',
        en: 'Because Pauli-X is Hermitian and only supports composition via `np.kron`',
      },
    ],
    correctOptionIndex: 0,
    explanation: {
      es: 'Nunca uses `*` para aplicar puertas cuánticas en NumPy: usa siempre `U @ psi` para producto matricial y `np.kron(A, B)` para producto tensorial.',
      en: 'Never use `*` to apply quantum gates in NumPy: always use `U @ psi` for matrix multiplication and `np.kron(A, B)` for tensor products.',
    },
  },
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
  {
    id: 'primm-hw-anharmonicity',
    lessonId: 'hw-superconducting',
    trackId: 'spec-hardware',
    kind: 'predict',
    title: {
      es: 'Predict · Anarmonicidad Josephson en un Qubit Transmon',
      en: 'Predict · Josephson Anharmonicity in a Transmon Qubit',
    },
    prompt: {
      es: 'Si un transmon tiene f01 = 5.10 GHz y anarmonicidad alpha = -0.32 GHz, ¿cuál es la frecuencia de transición f12 = |1⟩ -> |2⟩ y qué pasa si aplicas un pulso cuadrado muy corto (~2 ns)?',
      en: 'If a transmon has f01 = 5.10 GHz and anharmonicity alpha = -0.32 GHz, what is the |1⟩ -> |2⟩ frequency f12 and what happens with an ultra-short (~2 ns) square pulse?',
    },
    codeSnippet: `f01 = 5.10e9   # Hz
alpha = -0.32e9
f12 = f01 + alpha  # 4.78 GHz
bw_2ns = 0.44 / 2e-9  # ~0.22 GHz spectral width (tails hit f12!)`,
    options: [
      {
        es: 'f12 = 5.42 GHz hacia arriba; pulsos cortos reducen fugas al estrechar el espectro',
        en: 'f12 = 5.42 GHz upward; shorter pulses reduce leakage by narrowing Fourier bandwidth',
      },
      {
        es: 'f12 = 4.78 GHz hacia abajo; el ensanche espectral (~1/tau) excita |1⟩ -> |2⟩ (fuga)',
        en: 'f12 = 4.78 GHz downward; broad Fourier tails (~1/tau) leak population into |2⟩',
      },
      {
        es: 'f12 = 5.10 GHz idéntica; el transmon actúa como oscilador armónico perfecto',
        en: 'f12 = 5.10 GHz unchanged; the transmon behaves as a pure linear harmonic oscillator',
      },
    ],
    correctOptionIndex: 1,
    explanation: {
      es: 'La unión Josephson introduce anarmonicidad negativa (~ -300 MHz); pulsos muy breves ensanchan su espectro y requieren envolventes DRAG para suprimir la transición |1⟩ -> |2⟩.',
      en: 'The Josephson nonlinearity shifts f12 downward by alpha ~ -320 MHz; ultra-short pulses broaden spectrally and require DRAG shaping to suppress |1⟩ -> |2⟩ leakage.',
    },
  },
  {
    id: 'primm-hw-shuttling-order',
    lessonId: 'hw-ions-atoms-frontier',
    trackId: 'spec-hardware',
    kind: 'debug',
    title: {
      es: 'Debug · Zona de Enfriamiento vs. Interacción en Pinzas Ópticas',
      en: 'Debug · Rydberg Interaction Radius vs. Shuttling Fidelity',
    },
    prompt: {
      es: 'Un estudiante intenta ejecutar 50 compuertas CZ en paralelo moviendo pares de átomos neutros a distancia d = 25 um con radio de bloqueo Rydberg R_b = 7 um. ¿Por qué la compuerta CZ NO entrelaza?',
      en: 'A student moves neutral-atom pairs to separation d = 25 um where the Rydberg blockade radius is R_b = 7 um. Why does the CZ pulse fail to entangle?',
    },
    codeSnippet: `R_blockade_um = 7.0
pair_distance_um = 25.0  # > R_blockade!
# V_vdW ~ C6 / r^6 decays rapidly outside R_b`,
    options: [
      {
        es: 'Porque d = 25 um > R_b: la interacción de van der Waals C6/r^6 cae 10^3 veces y desaparece el bloqueo Rydberg',
        en: 'Because d = 25 um > R_b: van der Waals shift C6/r^6 drops drastically so Rydberg blockade turns off',
      },
      {
        es: 'Porque las pinzas ópticas destruyen la fase cuántica cada vez que los átomos se detienen bajo 100 um',
        en: 'Because optical tweezers project qubits into |0⟩ whenever separated below 100 um',
      },
      {
        es: 'Porque la compuerta CZ requiere átomos de especies distintas para intercambiar momento térmico',
        en: 'Because CZ gates strictly forbid identical rubidium isotopes inside the interaction zone',
      },
    ],
    correctOptionIndex: 0,
    explanation: {
      es: 'Para que la doble excitación |rr⟩ quede bloqueada con energía V >> Omega, los átomos deben transportarse dentro de la zona de interacción a distancia d < R_b (~3-5 um).',
      en: 'Rydberg blockade requires inter-atomic spacing d < R_b (~3-5 um) so V_vdW >> Rabi frequency Omega blocks doubly excited |rr⟩.',
    },
  },
  {
    id: 'primm-sw-sabre-transpile',
    lessonId: 'sw-compilation-routing',
    trackId: 'spec-software',
    kind: 'parsons',
    title: {
      es: 'Parsons · Transpilación ISA con SABRE y Medida de Profundidad 2Q',
      en: 'Parsons · ISA Transpilation with SABRE Routing & 2Q Gate Count',
    },
    prompt: {
      es: 'Ordena los pasos en Qiskit 2.x para generar un perfil Heavy-Hex, generar el gestor ISA con optimización SABRE nivel 3 y contar puertas 2Q nativas.',
      en: 'Order the Qiskit 2.x steps to load a Heavy-Hex coupling map, compile with level-3 SABRE routing, and inspect routed 2Q depth.',
    },
    correctLines: [
      'from qiskit import generate_preset_pass_manager',
      'pm = generate_preset_pass_manager(optimization_level=3, coupling_map=cm, basis_gates=["rz", "sx", "x", "cz"])',
      'isa_qc = pm.run(qc)',
      'cz_count = isa_qc.count_ops().get("cz", 0)',
    ],
    distractorLines: ['isa_qc = qc.execute(backend=cm, swaps=0)'],
    explanation: {
      es: 'En Qiskit 2.x `generate_preset_pass_manager` crea el pipeline completo (Layout SABRE + Routing + BasisTranslator + optimización 1Q/2Q) que devuelve `isa_qc` válido para hardware.',
      en: 'Qiskit 2.x uses `generate_preset_pass_manager` to synthesize SABRE layout, routing, basis translation, and 1Q/2Q optimization into an ISA circuit.',
    },
  },
  {
    id: 'primm-sw-zne-overhead',
    lessonId: 'sw-mitigation-hpc',
    trackId: 'spec-software',
    kind: 'debug',
    title: {
      es: 'Debug · Sesgo vs. Varianza en Zero-Noise Extrapolation (ZNE)',
      en: 'Debug · Linear Overshoot & Shot Variance Pitfall in ZNE',
    },
    prompt: {
      es: 'En un circuito ruidoso obtienes E(lambda=1)=0.32 y E(lambda=3)=0.08. Una recta lineal extrapola E(0) = 0.44, pero el observador sabe que en otro intento cercano con ruido alto la recta dio E(0) = 1.18 para un observable de Pauli. ¿Qué falla?',
      en: 'On a noisy Pauli expectation E(lambda=1)=0.32 and E(lambda=3)=0.08, linear ZNE once extrapolated to E(0) = 1.18 (> 1.0). What is the mathematical flaw?',
    },
    codeSnippet: `lambdas = [1.0, 3.0]
evs_noisy = [0.20, -0.29]
# Linear fit overshoot -> 1.18 outside physical [-1, +1]!`,
    options: [
      {
        es: 'La extrapolación lineal ignora el decaimiento exponencial A·exp(-c·lambda) y desborda [-1, +1] además de inflar la varianza por gamma^2',
        en: 'Linear extrapolation mismatches exponential noise decay A·exp(-c·lambda), can overshoot [-1, +1], and amplifies variance by gamma^2',
      },
      {
        es: 'ZNE siempre debe plegar solo puertas Hadamard porque CNOT no introduce error depolarizante',
        en: 'ZNE must fold single-qubit Hadamard gates rather than 2Q entangling layers',
      },
      {
        es: 'Un observable de Pauli Z siempre puede superar +1 tras mitigar la matriz de lectura M3',
        en: 'Mitigated Pauli Z expectations legally range up to +2 after M3 readout inversion',
      },
    ],
    correctOptionIndex: 0,
    explanation: {
      es: 'Bajo canales depolarizantes el valor esperado decae exponencialmente; usar extrapolación exponencial y respetar barras de error gamma^2 evita predicciones no físicas.',
      en: 'Expectation values decay exponentially under noise volume; exponential extrapolation and tracking gamma^2 variance prevent unphysical overshoots.',
    },
  },
  {
    id: 'primm-crypto-bb84-sift',
    lessonId: 'crypto-threat-qkd',
    trackId: 'spec-crypto',
    kind: 'parsons',
    title: {
      es: 'Parsons · Reconciliación de Bases (Sifting) y Cálculo de QBER en BB84',
      en: 'Parsons · Basis Sifting & QBER Estimation Step in BB84',
    },
    prompt: {
      es: 'Ordena el protocolo clásico post-transmisión cuántica de BB84 para filtrar las bases coincidentes entre Alice y Bob y estimar la tasa QBER.',
      en: 'Order the classical post-quantum-transmission BB84 steps to sift matching Z/X bases and estimate QBER.',
    },
    correctLines: [
      'sifted_idx = [i for i in range(n) if alice_bases[i] == bob_bases[i]]',
      'sample_idx = sifted_idx[:sample_size]',
      'qber = sum(alice_bits[i] != bob_bits[i] for i in sample_idx) / len(sample_idx)',
      'shared_key = [bob_bits[i] for i in sifted_idx[sample_size:]]',
    ],
    distractorLines: ['shared_key = [bob_bits[i] for i in range(n) if alice_bases[i] != bob_bases[i]]'],
    explanation: {
      es: 'Primero se conservan solo índices con la misma base (~50%), se sacrifica un subconjunto público para medir QBER (umbral <= ~11%), y los bits restantes pasan a privacy amplification.',
      en: 'First keep indices where bases matched (~50%), reveal a test sample to verify QBER (<= ~11% threshold), and forward remaining bits to error correction and privacy amplification.',
    },
  },
  {
    id: 'primm-crypto-pqc-vs-qkd',
    lessonId: 'crypto-nist-pqc-networks',
    trackId: 'spec-crypto',
    kind: 'predict',
    title: {
      es: 'Predict · Estrategia de Despliegue: ML-KEM (FIPS 203) vs. Enlace QKD',
      en: 'Predict · Deployment Architecture: NIST ML-KEM vs. Optical QKD',
    },
    prompt: {
      es: 'Una aplicación bancaria web móvil debe proteger millones de conexiones TLS contra ataques "Harvest Now, Decrypt Later". ¿Qué tecnología NIST estandarizada en 2024 resuelve el intercambio de claves sobre la red actual?',
      en: 'A mobile banking app must protect millions of TLS sessions against Harvest-Now-Decrypt-Later attacks over standard Internet links. Which 2024 NIST standard solves key encapsulation?',
    },
    codeSnippet: `# Classical CPU TLS 1.3 handshake upgrade
hybrid_kem = "X25519MLKEM768"  # FIPS 203 lattice KEM + classical ECDH`,
    options: [
      {
        es: 'Distribución cuántica BB84 directamente sobre el chip Wi-Fi del teléfono inteligente',
        en: 'Running BB84 single-photon QKD directly across smartphone Wi-Fi antennas',
      },
      {
        es: 'ML-KEM (FIPS 203, basado en retículas Module-LWE), combinado en modo híbrido con X25519 en TLS clásico',
        en: 'ML-KEM (FIPS 203, Module-LWE lattice KEM), often deployed in hybrid X25519+ML-KEM TLS handshakes',
      },
      {
        es: 'Aumentar RSA-2048 a RSA-3072 porque Shor escala exponencialmente desde 3072 bits',
        en: 'Upgrading RSA-2048 to RSA-3072 because Shor requires exponential queries past 3072 bits',
      },
    ],
    correctOptionIndex: 1,
    explanation: {
      es: 'PQC (ML-KEM / ML-DSA / SLH-DSA) corre enteramente en software/CPU clásico sobre cualquier red IP sin fibra oscura ni repetidores cuánticos.',
      en: 'PQC algorithms like ML-KEM run purely in classical software over existing IP networks without dedicated optical quantum channels.',
    },
  },
  {
    id: 'primm-qml-param-shift',
    lessonId: 'qml-pqc-kernels-shift',
    trackId: 'spec-qml',
    kind: 'parsons',
    title: {
      es: 'Parsons · Gradiente Analítico Parameter-Shift con EstimatorV2',
      en: 'Parsons · Analytical Parameter-Shift Gradient via EstimatorV2',
    },
    prompt: {
      es: 'Ordena el cálculo sin sesgo de d⟨H⟩/dθ para una rotación Ry(θ) usando dos desplazamientos simétricos +-pi/2.',
      en: 'Order the unbiased computation of d⟨H⟩/dtheta for an Ry(theta) circuit via symmetric +-pi/2 shifts.',
    },
    correctLines: [
      'shift = math.pi / 2.0',
      'job = estimator.run([(qc, obs, [theta + shift]), (qc, obs, [theta - shift])])',
      'res = job.result()',
      'grad = 0.5 * (float(res[0].data.evs) - float(res[1].data.evs))',
    ],
    distractorLines: ['grad = (float(res[0].data.evs) - float(res[1].data.evs)) / (1e-6)'],
    explanation: {
      es: 'Los desplazamientos grandes +-pi/2 hacen que la razón 1/2 multiplique la diferencia de energías con máxima robustez al ruido de shots.',
      en: 'Wide +-pi/2 shifts yield exact derivative factor 0.5 without amplifying shot noise by 1/h.',
    },
  },
  {
    id: 'primm-qml-barren-cost',
    lessonId: 'qml-barren-qaoa',
    trackId: 'spec-qml',
    kind: 'debug',
    title: {
      es: 'Debug · Causa de Desvanecimiento de Gradiente (Barren Plateau)',
      en: 'Debug · Diagnosing Global Observable Barren Plateau',
    },
    prompt: {
      es: 'En n = 20 qubits entrenas un ansatz Hardware-Efficient aleatorio de profundidad L = 40 midiendo el proyector global |00...0⟩⟨00...0|. Todos los pasos del optimizador oscilan sin descender. ¿Por qué?',
      en: 'On n = 20 qubits you optimize a random L = 40 Hardware-Efficient ansatz using global projector cost |00...0⟩⟨00...0|, and gradients stay near zero. Why?',
    },
    codeSnippet: `n_qubits = 20
depth = 40  # approaches Haar 2-design!
cost_op = SparsePauliOp.from_operator(proj_zero_all)  # global projector`,
    options: [
      {
        es: 'La combinación de 2-diseño profundo y observable global hace caer Var(grad) ~ O(2^-n) (< 10^-6), ahogando la señal bajo ruido de shots',
        en: 'Deep 2-design scrambling plus a global cost collapses Var(grad) ~ O(2^-n), burying signal beneath finite-shot noise',
      },
      {
        es: 'Porque SparsePauliOp falla cuando n > 16 qubits a menos que se transpilen puertas Toffoli',
        en: 'Because SparsePauliOp resets expectation values past 16 qubits without Toffoli decompositions',
      },
      {
        es: 'Porque en n = 20 qubits el optimizador ADAM necesita tasa de aprendizaje lr = 100.0',
        en: 'Because gradient descent needs learning rate lr = 100.0 once n reaches 20 qubits',
      },
    ],
    correctOptionIndex: 0,
    explanation: {
      es: 'Usar Hamiltonianos de costo locales (como suma de términos Z_i locales en 1-2 qubits), inicialización cercana a identidad o ansätze con simetrías físicas mitiga Barren Plateaus.',
      en: 'Switching to local cost functions, structured symmetry-preserving ansätze, and warm-start/identity initialization restores polynomial gradient variance.',
    },
  },
  {
    id: 'primm-qcvv-drag-quadrature',
    lessonId: 'qcvv-pulses-drag',
    trackId: 'spec-qcvv',
    kind: 'predict',
    title: {
      es: 'Predict · Función del Término en Cuadratura Q(t) en Pulsos DRAG',
      en: 'Predict · Role of the Out-of-Phase Quadrature Q(t) in DRAG Pulses',
    },
    prompt: {
      es: 'En un pulso DRAG G_DRAG(t) = I(t) + i * (lambda/alpha) * dI(t)/dt, ¿qué logra añadir la derivada temporal en el canal en cuadratura i·dI/dt?',
      en: 'In a DRAG pulse G_DRAG(t) = I(t) + i * (lambda/alpha) * dI(t)/dt, what physical effect does the out-of-phase derivative channel i·dI/dt cancel?',
    },
    codeSnippet: `I_t = amplitude * gaussian_envelope(t)
dI_dt = np.gradient(I_t, dt)
Q_t = (lam / anharmonicity_rad) * dI_dt  # 90 deg out-of-phase`,
    options: [
      {
        es: 'Elimina los fotones dispersivos del resonador de lectura sin tocar |2⟩',
        en: 'It clears readout resonator photons without modifying qubit excitation spectra',
      },
      {
        es: 'Introduce un cero espectral exactamente en la frecuencia f12 para suprimir fugas al nivel |2⟩ y corregir desplazamientos AC-Stark de fase',
        en: 'It carves a spectral notch right at f12 to cancel |1⟩ -> |2⟩ leakage and counterbalance AC-Stark phase errors',
      },
      {
        es: 'Convierte una puerta de 2 qubits CZ en una puerta nativa iSWAP automática',
        en: 'It transforms a two-qubit CZ interaction into a native iSWAP gate automatically',
      },
    ],
    correctOptionIndex: 1,
    explanation: {
      es: 'La transformada de Fourier de dI/dt añade factor i*omega proporcional a la desintonía Delta = omega - omega01, anulando el espectro en omega01 + alpha = omega12 cuando lambda está calibrado.',
      en: 'In frequency space, the derivative term contributes i*delta*I(delta) whose interference cancels amplitude right at detuning delta = alpha (the f12 leakage line).',
    },
  },
  {
    id: 'primm-qcvv-rb-fit',
    lessonId: 'qcvv-rb-xeb-benchmarks',
    trackId: 'spec-qcvv',
    kind: 'parsons',
    title: {
      es: 'Parsons · Conversión de Parámetro RB p a Error Medio por Compuerta (EPC)',
      en: 'Parsons · Converting RB Decay Parameter p into Average Gate Error (EPC)',
    },
    prompt: {
      es: 'Ordena las líneas de NumPy/SciPy para extraer la tasa de depolarización `p` ajustando P(m) = A*p^m + B y obtener el Error Per Clifford `r` en n=1 qubit (d=2).',
      en: 'Order the Python steps to fit RB survival P(m) = A*p^m + B and derive Error Per Clifford `r` for 1 qubit (d=2).',
    },
    correctLines: [
      'model = lambda m, A, p, B: A * (p ** m) + B',
      'popt, _ = curve_fit(model, depths, survival_probs, p0=[0.5, 0.99, 0.5])',
      'p_depol = float(popt[1])',
      'epc = (1.0 - p_depol) * (2 - 1) / 2.0  # r = (1 - p)(d - 1)/d',
    ],
    distractorLines: ['epc = 1.0 - popt[0]  # Confunde el prefactor SPAM A con la tasa p'],
    explanation: {
      es: 'Los parámetros A y B absorben SPAM, mientras `p` entrega el EPC = (1 - p)(d - 1)/d independientemente del error de inicialización o lectura.',
      en: 'Prefactors A and B isolate SPAM errors, whereas the exponential base p extracts true per-Clifford infidelity via (1 - p)(d - 1)/d.',
    },
  },
  {
    id: 'primm-qit-entropy-subadd',
    lessonId: 'qit-entropies-capacities',
    trackId: 'spec-qit-tn',
    kind: 'debug',
    title: {
      es: 'Debug · Firma Cuántica de Entropía Condicional Negativa S(A|B)',
      en: 'Debug · Understanding Negative Conditional Entropy S(A|B) < 0',
    },
    prompt: {
      es: 'Un alumno calcula S(A|B) = S(AB) - S(B) en un par de Bell puro y obtiene -1.0 bits. Cree que su función de entropía de von Neumann tiene un bug porque una entropía clásica jamás es negativa. ¿Tiene razón?',
      en: 'A student computes S(A|B) = S(AB) - S(B) for a pure Bell pair and gets -1.0 bits, assuming their code is buggy because classical Shannon conditional entropy H(X|Y) >= 0. Are they right?',
    },
    codeSnippet: `S_AB = 0.0   # pure Bell state |Phi+> has entropy 0!
S_B  = 1.0   # reduced state rho_B = I/2 has entropy 1 bit
S_A_given_B = S_AB - S_B  # -1.0 bits`,
    options: [
      {
        es: 'No: en información cuántica S(A|B) puede ser negativa hasta -log2(d); S(A|B) < 0 certifica entrelazamiento no clásico',
        en: 'No bug: quantum conditional entropy ranges down to -log2(d), and S(A|B) < 0 strictly witnesses genuine quantum entanglement',
      },
      {
        es: 'Sí: olvidó dividir el resultado por 2 porque cada par de Bell contiene 2 qubits',
        en: 'Yes: the formula forgot dividing S(AB) by qubit count n = 2',
      },
      {
        es: 'Sí: la entropía de von Neumann siempre debe calcularse con logaritmo natural ln y signo positivo',
        en: 'Yes: von Neumann entropy must take absolute value |S(AB) - S(B)|',
      },
    ],
    correctOptionIndex: 0,
    explanation: {
      es: 'Un todo puro puede estar más ordenado que sus partes: S(AB)=0 mientras S(B)=1 bit hace que S(A|B) = -1 bit sea perfectamente válido e imposible en probabilidad clásica.',
      en: 'A pure composite state has zero joint entropy even when its subsystems are maximally mixed (1 bit), yielding valid negative S(A|B) = -1 bit.',
    },
  },
  {
    id: 'primm-qit-shadow-snapshot',
    lessonId: 'qit-classical-shadows',
    trackId: 'spec-qit-tn',
    kind: 'parsons',
    title: {
      es: 'Parsons · Inversión Lineal del Snapshot en Classical Shadows de Pauli',
      en: 'Parsons · Inverting a Local Pauli Snapshot into a Classical Shadow',
    },
    prompt: {
      es: 'Ordena el cálculo de un snapshot individual rho_hat = M^-1(U†|b⟩⟨b|U) de 1 qubit para reconstruir observables sin guardar el circuito completo.',
      en: 'Order the construction of a single-qubit inverted Pauli classical shadow rho_hat = 3 U†|b⟩⟨b|U - I.',
    },
    correctLines: [
      'post_state = U.conj().T @ basis_vec  # U_j^dagger |b_j>',
      'proj = np.outer(post_state, post_state.conj())',
      'rho_hat_qubit = 3.0 * proj - np.eye(2, dtype=complex)',
      'shadow_state = np.kron(rho_hat_q0, rho_hat_q1)  # tensor snapshot',
    ],
    distractorLines: ['rho_hat_qubit = proj - np.eye(2, dtype=complex)  # Sin factor de escala 3 del canal Pauli'],
    explanation: {
      es: 'Cada qubit se rota de vuelta desde la base medida (X, Y o Z), se invierte el canal depolarizante p=1/3 mediante 3*proj - I, y las sombras factoriales se multiplican por producto tensorial.',
      en: 'Rotate back from the measured Pauli basis, apply the inverse channel 3*|b⟩⟨b| - I to unbias estimates, and take tensor products across qubits.',
    },
  },
  {
    id: 'primm-ftqc-distance-budget',
    lessonId: 'ftqc-qre-resource-estimation',
    trackId: 'spec-ftqc-eng',
    kind: 'predict',
    title: {
      es: 'Predict · Presupuesto de Distancia d en Surface Code al Escalar Gates T',
      en: 'Predict · Surface Code Distance Budget Scaling Under Logical T-Count',
    },
    prompt: {
      es: 'Con tasa de supresión física Lambda = 10 por cada salto Delta d = +2, si un algoritmo crece de 10^8 a 10^10 operaciones lógicas manteniendo el mismo riesgo total <= 1%, ¿cuánto aumenta típicamente la distancia mínima d?',
      en: 'With physical error suppression Lambda = 10 per Delta d = +2 step, if a workload grows 100x from 10^8 to 10^10 logical spacetime operations at fixed 1% failure budget, by how much does code distance d grow?',
    },
    codeSnippet: `# Required p_logical <= budget / (N_ops)
# Decreasing p_logical by 100x = factor 10^2 = Lambda^2 -> two steps of Delta_d = +2`,
    options: [
      {
        es: 'La distancia d debe multiplicarse por 100x igual que el volumen lógico',
        en: 'Distance d must grow 100x proportionally to logical gate volume',
      },
      {
        es: 'Solo +4 en distancia (dos saltos Delta d = +2), gracias a la supresión exponencial Lambda^((d+1)/2)',
        en: 'Only +4 in distance (two Delta d = +2 steps), thanks to exponential suppression Lambda^((d+1)/2)',
      },
      {
        es: 'No necesita cambiar d porque las factorías 15-to-1 eliminan errores de Clifford sin coste de distancia',
        en: 'Distance d stays fixed because 15-to-1 factories suppress Clifford noise without increasing code distance',
      },
    ],
    correctOptionIndex: 1,
    explanation: {
      es: 'Al escalar errores lógicos exponencialmente en d, tolerar 100x más volumen (10^2) solo exige log_Lambda(100) * 2 = 2 * 2 = +4 en distancia d.',
      en: 'Exponential logical suppression means absorbing a 100x spacetime volume increase costs only +4 distance (+2 cycles per factor of Lambda = 10).',
    },
  },
  {
    id: 'primm-ftqc-qir-adaptive',
    lessonId: 'ftqc-cudaq-qir-hpc',
    trackId: 'spec-ftqc-eng',
    kind: 'parsons',
    title: {
      es: 'Parsons · Flujo Híbrido Dinámico QIR / OpenQASM 3 (Reset & Branch)',
      en: 'Parsons · Adaptive Dynamic Circuit Pattern (Mid-Circuit Readout + Feedforward)',
    },
    prompt: {
      es: 'Ordena los pasos de un ciclo Repeat-Until-Success / Teleportación adaptativa compatible con el perfil QIR Adaptive (y `if_test` de Qiskit 2.x).',
      en: 'Order the dynamic adaptive circuit sequence compatible with QIR Adaptive Profile and Qiskit 2.x `if_test`.',
    },
    correctLines: [
      'qc.h(0); qc.cx(0, 1)',
      'qc.measure(0, 0)',
      'with qc.if_test((qc.clbits[0], 1)):',
      '    qc.z(1)  # Feed-forward en tiempo real dentro de T2',
    ],
    distractorLines: ['qc.save_statevector(); if qc.clbits[0] == 1: qc.z(1)'],
    explanation: {
      es: 'A diferencia del perfil Base (medida solo al final), el perfil Adaptive usa bloques de control clásico estructurados sobre el resultado `cbit` en latencia menor a T2.',
      en: 'Unlike QIR Base Profile (terminal measurements only), Adaptive Profile executes structured classical branching during coherence time.',
    },
  },
];
