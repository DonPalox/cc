"""12 autograded coding exercises (Core + 7 Specializations) and 7 Specialization Capstones."""

from __future__ import annotations

from app.curriculum.schema import BiText
from app.practice.schema import CodingChallenge

CHALLENGES: list[CodingChallenge] = [
    # -------------------------------------------------------------------------
    # AUTOGRADED CODING EXERCISES
    # -------------------------------------------------------------------------
    CodingChallenge(
        id="ex-phase0-visual-interference",
        kind="exercise",
        track_id="core-math",
        lesson_id="math-visual-intuition",
        difficulty="beginner",
        estimated_minutes=10,
        title=BiText(
            es="Ejercicio 0 · Interferencia Cuántica Constructiva y Destructiva",
            en="Exercise 0 · Constructive & Destructive Quantum Interference",
        ),
        prompt=BiText(
            es="Implementa dos piezas: (1) construye un `QuantumCircuit(1)` llamado `qc` que partiendo de $|0\\rangle$ aplique $H \\to Z \\to H$ para invertir a $|1\\rangle$ con 100% de probabilidad mediante interferencia; y (2) implementa `two_path_prob(a1, a2)` devolviendo `(quantum_prob, classical_sum_prob)` donde `quantum_prob = abs(a1 + a2)**2` y `classical_sum_prob = abs(a1)**2 + abs(a2)**2`.",
            en="Implement two parts: (1) build a `QuantumCircuit(1)` named `qc` starting at $|0\\rangle$ and applying $H \\to Z \\to H$ to flip to $|1\\rangle$ with 100% probability via interference; and (2) implement `two_path_prob(a1, a2)` returning `(quantum_prob, classical_sum_prob)` where `quantum_prob = abs(a1 + a2)**2` and `classical_sum_prob = abs(a1)**2 + abs(a2)**2`.",
        ),
        milestones=[
            BiText(es="Construir secuencia H → Z → H en qc obteniendo |1⟩ exacto", en="Build H → Z → H sequence in qc yielding exact |1⟩"),
            BiText(es="Sumar amplitudes complejas antes de elevar al cuadrado en two_path_prob", en="Sum complex amplitudes before squaring in two_path_prob"),
        ],
        hints=[
            BiText(es="En Qiskit: `qc.h(0); qc.z(0); qc.h(0)`. Sin la puerta `z(0)`, `H → H` cancelaría hacia `|0⟩`.", en="In Qiskit: `qc.h(0); qc.z(0); qc.h(0)`. Without `z(0)`, `H → H` interferes back to `|0⟩`."),
            BiText(es="Usa `float(abs(a1 + a2) ** 2)` y `float(abs(a1) ** 2 + abs(a2) ** 2)`.", en="Return `(float(abs(a1 + a2) ** 2), float(abs(a1) ** 2 + abs(a2) ** 2))`."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(1)\n"
            "# TODO: apply H -> Z -> H so qc maps |0> to |1>\n\n"
            "def two_path_prob(a1: complex, a2: complex):\n"
            "    # TODO: return (quantum_prob, classical_sum_prob)\n"
            "    return (0.0, 0.0)\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(1)\n"
            "qc.h(0)\n"
            "qc.z(0)\n"
            "qc.h(0)\n\n"
            "def two_path_prob(a1: complex, a2: complex):\n"
            "    return (float(abs(a1 + a2) ** 2), float(abs(a1) ** 2 + abs(a2) ** 2))\n"
        ),
        grader_script=(
            "from qiskit.quantum_info import Statevector\n"
            "qc = ns.get('qc')\n"
            "fn = ns.get('two_path_prob')\n"
            "def t_qc():\n"
            "    if qc is None or qc.num_qubits != 1:\n"
            "        return (False, 'Se esperaba QuantumCircuit(1) llamado qc / Expected 1-qubit qc')\n"
            "    if 'z' not in qc.count_ops():\n"
            "        return (False, 'Falta la puerta Z entre los Hadamards (H->H vuelve a |0>) / Missing Z gate between Hadamards')\n"
            "    probs = Statevector.from_instruction(qc).probabilities_dict()\n"
            "    p1 = float(probs.get('1', 0.0))\n"
            "    return (p1 > 0.999, f'P(|1>)={p1:.3f} (esperado 1.0)')\n"
            "check('Interferencia H→Z→H produce |1⟩ con 100%', 'H→Z→H interference yields |1⟩ with 100%', t_qc)\n"
            "def t_amp():\n"
            "    q_dest, c_dest = fn(0.5**0.5, -(0.5**0.5))\n"
            "    q_cons, c_cons = fn(0.5, 0.5)\n"
            "    ok = abs(q_dest) < 1e-6 and abs(c_dest - 1.0) < 1e-6 and abs(q_cons - 1.0) < 1e-6 and abs(c_cons - 0.5) < 1e-6\n"
            "    return (ok, f'got destructive=({q_dest:.3f},{c_dest:.3f}), constructive=({q_cons:.3f},{c_cons:.3f})')\n"
            "check('Interferencia destructiva (0.0) y constructiva (1.0 vs 0.5)', 'Destructive (0.0) & constructive (1.0 vs 0.5) interference', t_amp)\n"
        ),
    ),
    CodingChallenge(
        id="ex-phase0-inner-tensor",
        kind="exercise",
        track_id="core-math",
        lesson_id="math-complex-braket",
        difficulty="beginner",
        estimated_minutes=12,
        title=BiText(
            es="Ejercicio 1 · Producto Interno de Dirac y Producto Tensorial en NumPy",
            en="Exercise 1 · Dirac Inner Product & Tensor Product in NumPy",
        ),
        prompt=BiText(
            es="Implementa `inner_and_tensor(v1, v2)` que reciba dos listas o arrays complejos 1D (`v1`, `v2`), los normalice a norma 1 y devuelva una tupla `(overlap, tensor_vec)` donde `overlap = complex(np.vdot(u1, u2))` (producto interno ⟨u1|u2⟩ conjugando `u1`) y `tensor_vec = np.kron(u1, u2)`.",
            en="Implement `inner_and_tensor(v1, v2)` taking two 1D complex vectors (`v1`, `v2`), normalizing each to unit norm, and returning `(overlap, tensor_vec)` where `overlap = complex(np.vdot(u1, u2))` (⟨u1|u2⟩ with left conjugation) and `tensor_vec = np.kron(u1, u2)`.",
        ),
        milestones=[
            BiText(es="Normalizar ambos vectores |u1⟩ y |u2⟩ a norma euclidiana 1", en="Normalize both vectors |u1⟩ and |u2⟩ to unit norm"),
            BiText(es="Calcular ⟨u1|u2⟩ conjugando el bra izquierdo (np.vdot)", en="Compute ⟨u1|u2⟩ conjugating the left bra (np.vdot)"),
            BiText(es="Construir el producto tensorial |u1⟩ ⊗ |u2⟩ vía np.kron", en="Construct tensor product |u1⟩ ⊗ |u2⟩ via np.kron"),
        ],
        hints=[
            BiText(es="Usa `np.asarray(v1, dtype=complex)` y divide por `np.linalg.norm(...)`.", en="Use `np.asarray(v1, dtype=complex)` and divide by `np.linalg.norm(...)`."),
            BiText(es="¡Cuidado! `np.dot` NO conjuga el primer argumento complejo; usa `np.vdot(u1, u2)`.", en="Careful! `np.dot` does NOT conjugate its first complex argument; use `np.vdot(u1, u2)`."),
        ],
        starter_code=(
            "import numpy as np\n\n"
            "def inner_and_tensor(v1, v2):\n"
            "    # TODO: normalize v1, v2 and return (complex_inner_product, tensor_product)\n"
            "    return (0j, np.zeros(4, dtype=complex))\n"
        ),
        reference_solution=(
            "import numpy as np\n\n"
            "def inner_and_tensor(v1, v2):\n"
            "    u1 = np.asarray(v1, dtype=complex)\n"
            "    u2 = np.asarray(v2, dtype=complex)\n"
            "    u1 = u1 / np.linalg.norm(u1)\n"
            "    u2 = u2 / np.linalg.norm(u2)\n"
            "    overlap = complex(np.vdot(u1, u2))\n"
            "    tensor_vec = np.kron(u1, u2)\n"
            "    return (overlap, tensor_vec)\n"
        ),
        grader_script=(
            "import numpy as np\n"
            "fn = ns.get('inner_and_tensor')\n"
            "check('Función inner_and_tensor definida', 'inner_and_tensor callable defined', lambda: callable(fn))\n"
            "def t_orth():\n"
            "    ov, tp = fn([1, 1j], [1, -1j])\n"
            "    if abs(ov - 1.0) < 1e-3:\n"
            "        return (False, 'Hint: usaste np.dot sin conjugar el bra izquierdo; usa np.vdot(u1, u2) / Left bra was not conjugated (use np.vdot, not np.dot)')\n"
            "    if not np.isclose(np.linalg.norm(tp), 1.0, atol=1e-4):\n"
            "        return (False, f'Norma del producto tensorial={np.linalg.norm(tp):.3f} ≠ 1.0 (falta normalizar v1, v2) / Vectors were not normalized')\n"
            "    return (abs(ov) < 1e-6 and tp.shape == (4,) and np.isclose(np.linalg.norm(tp), 1.0), f'got ov={ov}')\n"
            "check('Ortogonalidad ⟨+i|-i⟩ = 0 con conjugación compleja', 'Orthogonality ⟨+i|-i⟩ = 0 with complex conjugation', t_orth)\n"
            "def t_kron():\n"
            "    ov, tp = fn([2, 0], [0, 3j])\n"
            "    expected = np.array([0, 1j, 0, 0], dtype=complex)\n"
            "    return (abs(ov) < 1e-6 and np.allclose(tp, expected), f'got tp={tp}')\n"
            "check('Normalización y |0⟩⊗(i|1⟩)', 'Normalization and |0⟩⊗(i|1⟩)', t_kron)\n"
        ),
    ),
    CodingChallenge(
        id="ex-phase0-unitary-check",
        kind="exercise",
        track_id="core-math",
        lesson_id="math-operators-eigen",
        difficulty="beginner",
        estimated_minutes=12,
        title=BiText(
            es="Ejercicio 2 · Verificador de Operadores Unitarios y Hermíticos",
            en="Exercise 2 · Unitary & Hermitian Operator Verifier",
        ),
        prompt=BiText(
            es="Implementa `classify_matrix(M)` que reciba una matriz cuadrada `M` y devuelva la tupla `(is_unitary, is_hermitian)` de booleanos Python (`bool`), comprobando $M^\\dagger M = I$ y $M^\\dagger = M$ con tolerancia `1e-6`.",
            en="Implement `classify_matrix(M)` accepting a square matrix `M` and returning `(is_unitary, is_hermitian)` as Python booleans (`bool`), checking $M^\\dagger M = I$ and $M^\\dagger = M$ within `1e-6` tolerance.",
        ),
        milestones=[
            BiText(es="Calcular la adjunta M† = M.conj().T", en="Compute adjoint M† = M.conj().T"),
            BiText(es="Comprobar M† M ≈ I y M† ≈ M con np.allclose", en="Check M† M ≈ I and M† ≈ M with np.allclose"),
        ],
        hints=[
            BiText(es="Convierte con `mat = np.asarray(M, dtype=complex)` y compara contra `np.eye(mat.shape[0])`.", en="Convert with `mat = np.asarray(M, dtype=complex)` and compare against `np.eye(mat.shape[0])`."),
            BiText(es="Envuelve el resultado de `np.allclose(...)` en `bool(...)` porque NumPy retorna `np.bool_`.", en="Wrap `np.allclose(...)` in `bool(...)` since NumPy returns `np.bool_`."),
        ],
        starter_code=(
            "import numpy as np\n\n"
            "def classify_matrix(M):\n"
            "    # TODO: return (bool(is_unitary), bool(is_hermitian))\n"
            "    return (False, False)\n"
        ),
        reference_solution=(
            "import numpy as np\n\n"
            "def classify_matrix(M):\n"
            "    mat = np.asarray(M, dtype=complex)\n"
            "    adj = mat.conj().T\n"
            "    is_unitary = bool(np.allclose(adj @ mat, np.eye(mat.shape[0]), atol=1e-6))\n"
            "    is_hermitian = bool(np.allclose(adj, mat, atol=1e-6))\n"
            "    return (is_unitary, is_hermitian)\n"
        ),
        grader_script=(
            "import numpy as np\n"
            "fn = ns.get('classify_matrix')\n"
            "H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)\n"
            "S = np.array([[1, 0], [0, 1j]], dtype=complex)\n"
            "P0 = np.array([[1, 0], [0, 0]], dtype=complex)\n"
            "check('Hadamard es unitaria y hermítica', 'Hadamard is unitary & Hermitian', lambda: fn(H) == (True, True))\n"
            "check('Puerta S es unitaria pero no hermítica', 'S gate is unitary but not Hermitian', lambda: fn(S) == (True, False))\n"
            "check('Proyector |0⟩⟨0| es hermítico pero no unitario', 'Projector |0⟩⟨0| is Hermitian but not unitary', lambda: fn(P0) == (False, True))\n"
        ),
    ),
    CodingChallenge(
        id="ex-phase1-minus-i",
        kind="exercise",
        track_id="core-qm",
        lesson_id="qm-single-qubit-gates",
        difficulty="beginner",
        estimated_minutes=10,
        title=BiText(
            es="Ejercicio 3 · Preparar el Estado |−i⟩ en la Esfera de Bloch",
            en="Exercise 3 · Prepare the |−i⟩ State on the Bloch Sphere",
        ),
        prompt=BiText(
            es="Construye un `QuantumCircuit(1)` llamado `qc` (partiendo de $|0\\rangle$) que prepare el estado $|{-i}\\rangle = \\frac{|0\\rangle - i|1\\rangle}{\\sqrt{2}}$ usando compuertas estándar de Qiskit 2.x (sin mediciones ni `initialize`).",
            en="Build a `QuantumCircuit(1)` named `qc` (starting from $|0\\rangle$) preparing $|{-i}\\rangle = \\frac{|0\\rangle - i|1\\rangle}{\\sqrt{2}}$ using standard Qiskit 2.x gates (no measurements or `initialize`).",
        ),
        milestones=[
            BiText(es="Crear superposición equilibrada con Hadamard", en="Create equal superposition using Hadamard"),
            BiText(es="Rotar la fase relativa a −i (ej. sdg o rz(-π/2))", en="Rotate relative phase to −i (e.g., sdg or rz(-π/2))"),
        ],
        hints=[
            BiText(es="Aplica `qc.h(0)` para ir a |+⟩ y luego `qc.sdg(0)` (o `qc.p(-math.pi/2, 0)`).", en="Apply `qc.h(0)` to reach |+⟩, then `qc.sdg(0)` (or `qc.p(-math.pi/2, 0)`)."),
            BiText(es="Recuerda que `sdg` multiplica |1⟩ por e^{-iπ/2} = -i.", en="Remember `sdg` multiplies |1⟩ by e^{-iπ/2} = -i."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(1)\n"
            "# TODO: prepare (|0> - i|1>) / sqrt(2)\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(1)\n"
            "qc.h(0)\n"
            "qc.sdg(0)\n"
        ),
        grader_script=(
            "import numpy as np\n"
            "from qiskit.quantum_info import Statevector\n"
            "qc = ns.get('qc')\n"
            "target = Statevector(np.array([1, -1j], dtype=complex) / np.sqrt(2))\n"
            "plus_i = Statevector(np.array([1, 1j], dtype=complex) / np.sqrt(2))\n"
            "minus = Statevector(np.array([1, -1], dtype=complex) / np.sqrt(2))\n"
            "check('qc es QuantumCircuit de 1 qubit', 'qc is 1-qubit QuantumCircuit', lambda: qc is not None and qc.num_qubits == 1)\n"
            "def t_sv():\n"
            "    if qc.num_clbits > 0 or 'measure' in qc.count_ops():\n"
            "        return (False, 'Quita las mediciones: Statevector requiere circuito unitario / Remove measurements for unitary check')\n"
            "    sv = Statevector.from_instruction(qc)\n"
            "    if sv.equiv(target):\n"
            "        return (True, 'Exacto: (|0⟩ - i|1⟩)/√2')\n"
            "    if sv.equiv(plus_i):\n"
            "        return (False, 'Preparaste |+i⟩ (+i en |1⟩). Usa sdg o rz(-π/2) en vez de s / Got |+i⟩ instead of |-i⟩; use sdg')\n"
            "    if sv.equiv(minus):\n"
            "        return (False, 'Preparaste |−⟩ (fase −1 en eje −X); necesitas fase −i en eje −Y / Got |-⟩ on -X instead of |-i⟩ on -Y')\n"
            "    return (False, f'Probs={sv.probabilities_dict()}')\n"
            "check('Statevector equivale a (|0⟩ - i|1⟩)/√2', 'Statevector matches (|0⟩ - i|1⟩)/√2', t_sv)\n"
        ),
    ),
    CodingChallenge(
        id="ex-phase1-phase-kickback",
        kind="exercise",
        track_id="core-qm",
        lesson_id="qm-two-qubit-kickback",
        difficulty="beginner",
        estimated_minutes=12,
        title=BiText(
            es="Ejercicio 3B · Retroceso de Fase (Phase Kickback) con CNOT",
            en="Exercise 3B · Phase Kickback with CNOT on |+⟩⊗|−⟩",
        ),
        prompt=BiText(
            es="Construye un `QuantumCircuit(2)` llamado `qc` (sin mediciones) que: (1) prepare el control `q0` en $|+\\rangle$ y el target `q1` en $|{-}\\rangle$; y (2) aplique `qc.cx(0, 1)` para demostrar *phase kickback* dejando el estado final $|{-}\\rangle_{q_0} \\otimes |{-}\\rangle_{q_1}$ (nota: en Qiskit *little-endian* $|q_1 q_0\\rangle = |{-}{-}\\rangle$).",
            en="Build a unitary `QuantumCircuit(2)` named `qc` (no measurements) that: (1) prepares control `q0` in $|+\\rangle$ and target `q1` in $|{-}\\rangle$; and (2) applies `qc.cx(0, 1)` to produce *phase kickback* $|{-}\\rangle_{q_0} \\otimes |{-}\\rangle_{q_1}$.",
        ),
        milestones=[
            BiText(es="Preparar q0=|+⟩ (h(0)) y q1=|−⟩ (x(1); h(1))", en="Prepare q0=|+⟩ (h(0)) and q1=|−⟩ (x(1); h(1))"),
            BiText(es="Aplicar cx(0, 1) transfiriendo el signo −1 al control q0", en="Apply cx(0, 1) kicking the −1 phase back onto control q0"),
        ],
        hints=[
            BiText(es="Usa `qc.h(0)`, `qc.x(1); qc.h(1)`, y finalmente `qc.cx(0, 1)`.", en="Apply `qc.h(0)`, `qc.x(1); qc.h(1)`, and then `qc.cx(0, 1)`."),
            BiText(es="Si aplicas `cx(1, 0)` con la dirección al revés, no habrá retroceso hacia q0.", en="Applying `cx(1, 0)` in reverse flips the target instead of kicking phase onto q0."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(2)\n"
            "# TODO: prepare q0=|+>, q1=|-> and apply cx(0, 1)\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(2)\n"
            "qc.h(0)\n"
            "qc.x(1)\n"
            "qc.h(1)\n"
            "qc.cx(0, 1)\n"
        ),
        grader_script=(
            "import numpy as np\n"
            "from qiskit.quantum_info import Statevector\n"
            "qc = ns.get('qc')\n"
            "minus = np.array([1, -1], dtype=complex) / np.sqrt(2)\n"
            "target = Statevector(np.kron(minus, minus))\n"
            "check('2 qubits con al menos 1 cx y sin mediciones', '2 qubits with cx and no measurements', lambda: qc is not None and qc.num_qubits == 2 and qc.count_ops().get('cx', 0) >= 1 and 'measure' not in qc.count_ops())\n"
            "def t_pk():\n"
            "    sv = Statevector.from_instruction(qc)\n"
            "    if sv.equiv(target):\n"
            "        return (True, 'Estado final |−−⟩: el control q0 absorbió la fase −1')\n"
            "    return (False, f'Statevector inesperado; recuerda preparar q1=|−⟩ antes de cx(0,1) / Check q1=|−⟩ before cx(0,1)')\n"
            "check('Statevector final equivale a |−⟩⊗|−⟩', 'Final Statevector equals |−⟩⊗|−⟩', t_pk)\n"
        ),
    ),
    CodingChallenge(
        id="ex-phase1-ghz3",
        kind="exercise",
        track_id="core-qm",
        lesson_id="qm-entanglement-teleport",
        difficulty="beginner",
        estimated_minutes=12,
        title=BiText(
            es="Ejercicio 4 · Estado GHZ de 3 Qubits Entrelazados",
            en="Exercise 4 · 3-Qubit Entangled GHZ State",
        ),
        prompt=BiText(
            es="Construye un `QuantumCircuit(3)` llamado `qc` que prepare el estado $\\frac{|000\\rangle + |111\\rangle}{\\sqrt{2}}$ usando compuertas `h` y `cx` (sin mediciones ni `initialize`).",
            en="Build a `QuantumCircuit(3)` named `qc` preparing $\\frac{|000\\rangle + |111\\rangle}{\\sqrt{2}}$ using `h` and `cx` gates (no measurements or `initialize`).",
        ),
        milestones=[
            BiText(es="Poner q0 en superposición con H", en="Put q0 into superposition with H"),
            BiText(es="Propagar el entrelazamiento hacia q1 y q2 con CNOT", en="Spread entanglement to q1 and q2 via CNOTs"),
        ],
        hints=[
            BiText(es="Empieza con `qc.h(0)` seguido de `qc.cx(0, 1)` y `qc.cx(0, 2)`.", en="Start with `qc.h(0)` followed by `qc.cx(0, 1)` and `qc.cx(0, 2)`."),
            BiText(es="No añadas `qc.measure_all()`, ya que el grader evalúa el `Statevector` unitario exacto.", en="Do not call `qc.measure_all()` because the grader checks the exact unitary `Statevector`."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(3)\n"
            "# TODO: prepare GHZ state (|000> + |111>)/sqrt(2)\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(3)\n"
            "qc.h(0)\n"
            "qc.cx(0, 1)\n"
            "qc.cx(0, 2)\n"
        ),
        grader_script=(
            "import numpy as np\n"
            "from qiskit.quantum_info import Statevector, partial_trace, entropy\n"
            "qc = ns.get('qc')\n"
            "target = Statevector(np.array([1,0,0,0,0,0,0,1], dtype=complex) / np.sqrt(2))\n"
            "check('3 qubits y sin initialize', '3 qubits without initialize', lambda: qc.num_qubits == 3 and 'initialize' not in qc.count_ops() and 'measure' not in qc.count_ops())\n"
            "def t_ghz():\n"
            "    if 'measure' in qc.count_ops():\n"
            "        return (False, 'No añadas measure(): Statevector requiere evolución unitaria / Remove measure() for unitary check')\n"
            "    sv = Statevector.from_instruction(qc)\n"
            "    return (sv.equiv(target), f'Probs={sv.probabilities_dict()}')\n"
            "check('Statevector coincide con GHZ', 'Statevector matches GHZ', t_ghz)\n"
            "def t_ent():\n"
            "    sv = Statevector.from_instruction(qc)\n"
            "    s0 = float(entropy(partial_trace(sv, [1, 2]), base=2))\n"
            "    if abs(s0) < 1e-4:\n"
            "        return (False, 'S(ρ0)=0 bits: estado separable sin entrelazamiento CNOT / Separable state (missing CNOT entanglement)')\n"
            "    return (abs(s0 - 1.0) < 1e-4, f'S(ρ0)={s0:.4f} bits')\n"
            "check('Entropía de entrelazamiento S(ρ0) = 1 bit', 'Entanglement entropy S(ρ0) = 1 bit', t_ent)\n"
        ),
    ),
    CodingChallenge(
        id="ex-phase2-dynamic-if",
        kind="exercise",
        track_id="core-programming",
        lesson_id="prog-dynamic-aer",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 5 · Circuito Dinámico con if_test en Qiskit 2.x",
            en="Exercise 5 · Dynamic Circuit with if_test in Qiskit 2.x",
        ),
        prompt=BiText(
            es="Crea `qc = QuantumCircuit(2, 2)`: aplica `h(0)`, mide `q0` en el bit clásico `0`, y usa el gestor moderno `with qc.if_test((0, 1)):` para aplicar `qc.x(1)` condicionalmente, midiendo luego `q1` en el bit clásico `1`.",
            en="Create `qc = QuantumCircuit(2, 2)`: apply `h(0)`, measure `q0` into clbit `0`, and use modern `with qc.if_test((0, 1)):` to conditionally apply `qc.x(1)` before measuring `q1` into clbit `1`.",
        ),
        milestones=[
            BiText(es="Usar `with qc.if_test((0, 1)):` (API moderna Qiskit 2.x)", en="Use `with qc.if_test((0, 1)):` (modern Qiskit 2.x API)"),
            BiText(es="Simular en Aer generando exclusivamente bitstrings `00` y `11`", en="Simulate on Aer yielding strictly `00` and `11` outcomes"),
        ],
        hints=[
            BiText(es="Recuerda medir primero `qc.measure(0, 0)`, abrir `with qc.if_test((0, 1)): qc.x(1)` y cerrar con `qc.measure(1, 1)`.", en="Measure `qc.measure(0, 0)` first, then `with qc.if_test((0, 1)): qc.x(1)`, then `qc.measure(1, 1)`."),
            BiText(es="En Qiskit 2.x, `.c_if(...)` fue eliminado; debes usar el gestor `with qc.if_test(...)`.", en="In Qiskit 2.x `.c_if(...)` was removed; use the `with qc.if_test(...)` context manager."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(2, 2)\n"
            "# TODO: build dynamic circuit using with qc.if_test((0, 1)):\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(2, 2)\n"
            "qc.h(0)\n"
            "qc.measure(0, 0)\n"
            "with qc.if_test((0, 1)):\n"
            "    qc.x(1)\n"
            "qc.measure(1, 1)\n"
        ),
        grader_script=(
            "from qiskit import transpile\n"
            "from qiskit_aer import AerSimulator\n"
            "qc = ns.get('qc')\n"
            "def chk_dyn_op():\n"
            "    ops = qc.count_ops()\n"
            "    if 'if_else' not in ops:\n"
            "        return (False, 'No se detectó bloque dinámico: usa `with qc.if_test((0, 1)):` en Qiskit 2.x / Missing `with qc.if_test((0, 1)):` block')\n"
            "    if ops.get('measure', 0) < 2:\n"
            "        return (False, 'Debes medir q0 en clbit 0 antes del if_test y q1 en clbit 1 después / Measure q0 before if_test and q1 after')\n"
            "    return (True, 'if_else dinámico presente')\n"
            "check('Contiene instrucción dinámica if_else', 'Uses dynamic if_else control flow', chk_dyn_op)\n"
            "def run_dyn():\n"
            "    sim = AerSimulator()\n"
            "    counts = sim.run(transpile(qc, sim), shots=500, seed_simulator=11).result().get_counts()\n"
            "    return (set(counts.keys()) == {'00', '11'}, f'counts={counts}')\n"
            "check('Resultados correlacionados estrictamente en 00 y 11', 'Outcomes strictly correlated into 00 and 11', run_dyn)\n"
        ),
    ),
    CodingChallenge(
        id="ex-algo-dj-bv-oracle",
        kind="exercise",
        track_id="spec-algorithms",
        lesson_id="algo-oracles-dj-bv-simon",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 5B · Algoritmo de Bernstein–Vazirani (Secreto s en 1 Consulta)",
            en="Exercise 5B · Bernstein–Vazirani Algorithm (Recover Secret s in 1 Query)",
        ),
        prompt=BiText(
            es="Implementa `build_bv_circuit(secret: str) -> QuantumCircuit` que reciba un bitstring secreto `secret` (por ejemplo `'101'` en orden estándar de Qiskit `q_{n-1}...q_0`, donde el índice `i` de `reversed(secret)` corresponde al qubit `q_i`) y construya el circuito completo (con `n + 1` qubits y `n` bits clásicos) que recupere `secret` con 100% de probabilidad tras medir los `n` qubits de entrada.",
            en="Implement `build_bv_circuit(secret: str) -> QuantumCircuit` taking a secret bitstring `secret` (e.g. `'101'` in standard Qiskit `q_{n-1}...q_0` order, where `reversed(secret)` index `i` maps to qubit `q_i`) and building the full `(n + 1)`-qubit, `n`-clbit circuit recovering `secret` with 100% probability in 1 oracle query.",
        ),
        milestones=[
            BiText(es="Preparar ancilla q_n en |−⟩ (x + h) y entrada q_0..q_{n-1} en superposición H", en="Prepare ancilla q_n in |−⟩ (x + h) and input register in Hadamard superposition"),
            BiText(es="Aplicar oráculo cx(i, n) donde bit i de reversed(secret) es '1'", en="Apply oracle cx(i, n) wherever bit i of reversed(secret) equals '1'"),
            BiText(es="Aplicar Hadamard final y medir q_0..q_{n-1} recuperando secret al 100%", en="Apply final Hadamards and measure q_0..q_{n-1} recovering secret at 100%"),
        ],
        hints=[
            BiText(es="Recuerda Qiskit little-endian: recorre `for i, bit in enumerate(reversed(secret)): if bit == '1': qc.cx(i, n)`.", en="Respect Qiskit little-endian order: loop `for i, bit in enumerate(reversed(secret)): if bit == '1': qc.cx(i, n)`."),
            BiText(es="No olvides `qc.h(range(n))` antes de `qc.measure(range(n), range(n))`.", en="Do not forget final `qc.h(range(n))` before `qc.measure(range(n), range(n))`."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "def build_bv_circuit(secret: str) -> QuantumCircuit:\n"
            "    n = len(secret)\n"
            "    qc = QuantumCircuit(n + 1, n)\n"
            "    # TODO: prepare ancilla |->, H on inputs, oracle cx, H on inputs, measure\n"
            "    return qc\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "def build_bv_circuit(secret: str) -> QuantumCircuit:\n"
            "    n = len(secret)\n"
            "    qc = QuantumCircuit(n + 1, n)\n"
            "    qc.x(n)\n"
            "    qc.h(range(n + 1))\n"
            "    for i, bit in enumerate(reversed(secret)):\n"
            "        if bit == '1':\n"
            "            qc.cx(i, n)\n"
            "    qc.h(range(n))\n"
            "    qc.measure(range(n), range(n))\n"
            "    return qc\n"
        ),
        grader_script=(
            "from qiskit import transpile\n"
            "from qiskit_aer import AerSimulator\n"
            "fn = ns.get('build_bv_circuit')\n"
            "sim = AerSimulator()\n"
            "for sec in ('101', '10110'):\n"
            "    def chk_sec(s=sec):\n"
            "        qc = fn(s)\n"
            "        counts = sim.run(transpile(qc, sim), shots=128, seed_simulator=42).result().get_counts()\n"
            "        if counts.get(s, 0) == 128:\n"
            "            return (True, f'secret={s}, counts={counts}')\n"
            "        if s[::-1] != s and counts.get(s[::-1], 0) == 128:\n"
            "            return (False, f'Invertiste el orden little-endian: obtuviste {s[::-1]} en vez de {s}. Recorre reversed(secret) / Bit-order reversed (little-endian)')\n"
            "        return (False, f'secret={s}, counts={counts}')\n"
            "    check(f'Recupera secreto {sec} en 1 consulta', f'Recovers secret {sec} in 1 query', chk_sec)\n"
        ),
    ),
    CodingChallenge(
        id="ex-algo-grover-10",
        kind="exercise",
        track_id="spec-algorithms",
        lesson_id="algo-grover-amplitude",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 6 · Oráculo y Difusor de Grover para el Estado |10⟩",
            en="Exercise 6 · Grover Oracle & Diffuser for Target |10⟩",
        ),
        prompt=BiText(
            es="Construye un `QuantumCircuit(2)` llamado `qc` que encuentre el estado objetivo $|10\\rangle$ (en orden little-endian de Qiskit: `q1=1, q0=0`) mediante superposición uniforme + oráculo de fase para $|10\\rangle$ + difusor de Grover en 1 iteración (probabilidad > 99%).",
            en="Build a 2-qubit `QuantumCircuit(2)` named `qc` amplifying target $|10\\rangle$ (Qiskit little-endian: `q1=1, q0=0`) using uniform superposition + phase oracle for $|10\\rangle$ + 1 Grover diffuser step (> 99% probability).",
        ),
        milestones=[
            BiText(es="Invertir la fase únicamente de |10⟩ (q1=1, q0=0)", en="Flip phase exclusively on |10⟩ (q1=1, q0=0)"),
            BiText(es="Aplicar el difusor de Grover alcanzando P(|10⟩) > 0.99", en="Apply Grover diffuser reaching P(|10⟩) > 0.99"),
        ],
        hints=[
            BiText(es="Para marcar |10⟩ con `cz(0, 1)`, envuelve `q0` entre puertas `x(0)` antes y después del `cz`.", en="To mark |10⟩ using `cz(0, 1)`, sandwich qubit `0` with `x(0)` before and after `cz`."),
            BiText(es="El difusor de 2 qubits es siempre `h([0,1]); z([0,1]); cz(0,1); h([0,1])`.", en="The 2-qubit Grover diffuser is `h([0,1]); z([0,1]); cz(0,1); h([0,1])`."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(2)\n"
            "qc.h([0, 1])\n"
            "# TODO: Oracle for |10> (q1=1, q0=0) + Diffuser\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(2)\n"
            "qc.h([0, 1])\n"
            "qc.x(0)\n"
            "qc.cz(0, 1)\n"
            "qc.x(0)\n"
            "qc.h([0, 1])\n"
            "qc.z([0, 1])\n"
            "qc.cz(0, 1)\n"
            "qc.h([0, 1])\n"
        ),
        grader_script=(
            "from qiskit.quantum_info import Statevector\n"
            "qc = ns.get('qc')\n"
            "check('Circuito unitario sin initialize', 'Unitary circuit without initialize', lambda: qc.num_qubits == 2 and 'initialize' not in qc.count_ops())\n"
            "def check_prob():\n"
            "    probs = Statevector.from_instruction(qc).probabilities_dict()\n"
            "    p10 = float(probs.get('10', 0.0))\n"
            "    p01 = float(probs.get('01', 0.0))\n"
            "    if p01 > 0.90:\n"
            "        return (False, 'Amplificaste |01⟩ en vez de |10⟩ (little-endian: |q1 q0⟩ -> x(0) marca q0=0, q1=1) / Amplified |01⟩ instead of |10⟩ (little-endian)')\n"
            "    return (p10 > 0.99, f'P(10)={p10:.4f}')\n"
            "check('Probabilidad de |10⟩ > 99%', 'Probability of |10⟩ > 99%', check_prob)\n"
        ),
    ),
    CodingChallenge(
        id="ex-algo-qft-2q",
        kind="exercise",
        track_id="spec-algorithms",
        lesson_id="algo-oracles-qft-shor",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 7 · Construir la Transformada Cuántica de Fourier (QFT) de 2 Qubits",
            en="Exercise 7 · Build the Exact 2-Qubit Quantum Fourier Transform (QFT)",
        ),
        prompt=BiText(
            es="Construye un `QuantumCircuit(2)` llamado `qc` que implemente el operador unitario exacto de la QFT de 2 qubits usando `h`, `cp` y `swap` (sin usar `QFTGate` ni `qiskit.circuit.library.QFT`).",
            en="Build a `QuantumCircuit(2)` named `qc` implementing the exact 2-qubit QFT unitary using `h`, `cp`, and `swap` (without importing `QFT` / `QFTGate`).",
        ),
        milestones=[
            BiText(es="Aplicar H en el qubit más significativo q1 y fase controlada CP(π/2)", en="Apply H on MSB q1 and controlled phase CP(π/2)"),
            BiText(es="Aplicar H en q0 y SWAP(0, 1) para ordenar bits de salida", en="Apply H on q0 and SWAP(0, 1) for bit-reversal"),
        ],
        hints=[
            BiText(es="En orden Qiskit: `qc.h(1); qc.cp(math.pi/2, 0, 1); qc.h(0); qc.swap(0, 1)`.", en="In Qiskit bit ordering: `qc.h(1); qc.cp(math.pi/2, 0, 1); qc.h(0); qc.swap(0, 1)`."),
            BiText(es="La puerta `swap(0, 1)` al final corrige el orden invertido de los bits de frecuencia.", en="The final `swap(0, 1)` restores standard bit order for frequency qubits."),
        ],
        starter_code=(
            "import math\n"
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(2)\n"
            "# TODO: implement 2-qubit QFT using h, cp, swap\n"
        ),
        reference_solution=(
            "import math\n"
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(2)\n"
            "qc.h(1)\n"
            "qc.cp(math.pi / 2, 0, 1)\n"
            "qc.h(0)\n"
            "qc.swap(0, 1)\n"
        ),
        grader_script=(
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Operator\n"
            "qc = ns.get('qc')\n"
            "dft4 = 0.5 * np.array([[1,1,1,1],[1,1j,-1,-1j],[1,-1,1,-1],[1,-1j,-1,1j]], dtype=complex)\n"
            "check('Usa puertas elementales (sin bloque QFT preconstruido)', 'Uses elementary gates (no built-in QFT block)', lambda: 'QFT' not in qc.count_ops() and 'qft' not in qc.count_ops())\n"
            "def chk_dft():\n"
            "    if Operator(qc).equiv(Operator(dft4)):\n"
            "        return (True, 'Unitaria DFT₄ exacta')\n"
            "    if 'swap' not in qc.count_ops():\n"
            "        return (False, 'Falta `qc.swap(0, 1)` al final: los qubits de salida de QFT quedan en orden bit-reversed / Missing final `qc.swap(0, 1)` for bit-reversal')\n"
            "    qc_rev = QuantumCircuit(2); qc_rev.h(0); qc_rev.cp(np.pi/2, 0, 1); qc_rev.h(1); qc_rev.swap(0, 1)\n"
            "    if Operator(qc).equiv(Operator(qc_rev)):\n"
            "        return (False, 'Orden little-endian invertido: aplica primero H en el qubit más significativo q1 / Qubit order reversed: start with H on MSB q1')\n"
            "    return (False, 'Operador unitario no coincide con DFT₄')\n"
            "check('Matriz unitaria equivale exactamente a DFT₄', 'Unitary operator matches exact DFT₄', chk_dft)\n"
        ),
    ),
    CodingChallenge(
        id="ex-hw-noise-model",
        kind="exercise",
        track_id="spec-hardware",
        lesson_id="hw-superconducting",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 8 · Modelar Decoherencia de un Transmon Real en Qiskit Aer",
            en="Exercise 8 · Model Real Transmon Decoherence in Qiskit Aer",
        ),
        prompt=BiText(
            es="Implementa `build_transmon_noise()` que devuelva un `NoiseModel` con: error de depolarización 1Q (`0.002` en `'h','x'`), depolarización 2Q (`0.02` en `'cx'`) y relajación térmica `thermal_relaxation_error(t1=100_000, t2=80_000, time=300)` (en ns) sobre `'cx'` tensorizado.",
            en="Implement `build_transmon_noise()` returning a `NoiseModel` with 1Q depolarizing (`0.002` on `'h','x'`), 2Q depolarizing (`0.02` on `'cx'`), and `thermal_relaxation_error(t1=100_000, t2=80_000, time=300)` (ns) composed/tensored on `'cx'`.",
        ),
        milestones=[
            BiText(es="Construir NoiseModel de qiskit_aer.noise", en="Construct a qiskit_aer.noise.NoiseModel"),
            BiText(es="Combinar depolarización y relajación térmica T1/T2 en puertas cx", en="Combine depolarizing + T1/T2 thermal relaxation on cx gates"),
        ],
        hints=[
            BiText(es="Compón el error 2Q con `.compose(err_therm.tensor(err_therm))`.", en="Compose 2Q error with `.compose(err_therm.tensor(err_therm))`."),
            BiText(es="Asegúrate de registrar `err1` en `['h', 'x']` y `err2` en `['cx']` con `add_all_qubit_quantum_error`.", en="Register `err1` on `['h', 'x']` and `err2` on `['cx']` via `add_all_qubit_quantum_error`."),
        ],
        starter_code=(
            "from qiskit_aer.noise import NoiseModel, depolarizing_error, thermal_relaxation_error\n\n"
            "def build_transmon_noise():\n"
            "    noise = NoiseModel()\n"
            "    # TODO: add 1Q depolarizing and 2Q depolarizing + thermal relaxation\n"
            "    return noise\n"
        ),
        reference_solution=(
            "from qiskit_aer.noise import NoiseModel, depolarizing_error, thermal_relaxation_error\n\n"
            "def build_transmon_noise():\n"
            "    noise = NoiseModel()\n"
            "    err1 = depolarizing_error(0.002, 1)\n"
            "    therm2 = thermal_relaxation_error(100_000, 80_000, 300).tensor(\n"
            "        thermal_relaxation_error(100_000, 80_000, 300)\n"
            "    )\n"
            "    err2 = depolarizing_error(0.02, 2).compose(therm2)\n"
            "    noise.add_all_qubit_quantum_error(err1, ['h', 'x'])\n"
            "    noise.add_all_qubit_quantum_error(err2, ['cx'])\n"
            "    return noise\n"
        ),
        grader_script=(
            "from qiskit import QuantumCircuit, transpile\n"
            "from qiskit_aer import AerSimulator\n"
            "from qiskit_aer.noise import NoiseModel\n"
            "fn = ns.get('build_transmon_noise')\n"
            "nm = fn()\n"
            "check('Retorna instancia válida de NoiseModel', 'Returns valid NoiseModel', lambda: isinstance(nm, NoiseModel) and len(nm.noise_instructions) >= 2)\n"
            "def sim_bell():\n"
            "    qc = QuantumCircuit(2, 2); qc.h(0); qc.cx(0, 1); qc.measure([0,1],[0,1])\n"
            "    sim = AerSimulator(noise_model=nm)\n"
            "    counts = sim.run(transpile(qc, sim), shots=2000, seed_simulator=7).result().get_counts()\n"
            "    p_good = (counts.get('00', 0) + counts.get('11', 0)) / 2000\n"
            "    return (0.75 < p_good < 0.996, f'P(00+11)={p_good:.4f}')\n"
            "check('Degradación física realista en par de Bell', 'Realistic physical degradation on Bell pair', sim_bell)\n"
        ),
    ),
    CodingChallenge(
        id="ex-qec-bitflip-encode",
        kind="exercise",
        track_id="spec-qec",
        lesson_id="qec-stabilizers-basics",
        difficulty="intermediate",
        estimated_minutes=12,
        title=BiText(
            es="Ejercicio 9 · Codificador del Código Bit-Flip [[3,1,1]] (d_X=3)",
            en="Exercise 9 · [[3,1,1]] Bit-Flip QEC Encoder (d_X=3)",
        ),
        prompt=BiText(
            es="Implementa `encode_bitflip(qc)` que tome un `QuantumCircuit` de al menos 3 qubits y añada las puertas necesarias para codificar el estado de `q0` en el subespacio lógico $\\alpha|000\\rangle + \\beta|111\\rangle$.",
            en="Implement `encode_bitflip(qc)` accepting a `QuantumCircuit` with at least 3 qubits and appending gates to encode `q0` into $\\alpha|000\\rangle + \\beta|111\\rangle$.",
        ),
        milestones=[
            BiText(es="Copiar lógicamente |0⟩ → |000⟩ y |1⟩ → |111⟩", en="Map |0⟩ → |000⟩ and |1⟩ → |111⟩"),
            BiText(es="Preservar superposiciones arbitrarias |+⟩ → (|000⟩+|111⟩)/√2", en="Preserve superpositions |+⟩ → (|000⟩+|111⟩)/√2 without cloning violation"),
        ],
        hints=[
            BiText(es="Aplica `qc.cx(0, 1)` y `qc.cx(0, 2)` y devuelve `qc`.", en="Apply `qc.cx(0, 1)` and `qc.cx(0, 2)` and return `qc`."),
            BiText(es="Esto no viola la no-clonación porque entrelaza el estado lógico α|000⟩ + β|111⟩ en lugar de crear copias separables.", en="This obeys no-cloning because it forms an entangled state α|000⟩ + β|111⟩ rather than separable copies."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "def encode_bitflip(qc: QuantumCircuit) -> QuantumCircuit:\n"
            "    # TODO: encode q0 across q0, q1, q2\n"
            "    return qc\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "def encode_bitflip(qc: QuantumCircuit) -> QuantumCircuit:\n"
            "    qc.cx(0, 1)\n"
            "    qc.cx(0, 2)\n"
            "    return qc\n"
        ),
        grader_script=(
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n"
            "fn = ns.get('encode_bitflip')\n"
            "def chk_one():\n"
            "    q = QuantumCircuit(3); q.x(0); fn(q)\n"
            "    return Statevector.from_instruction(q).equiv(Statevector.from_label('111'))\n"
            "def chk_plus():\n"
            "    q = QuantumCircuit(3); q.h(0); fn(q)\n"
            "    target = Statevector(np.array([1,0,0,0,0,0,0,1], dtype=complex)/np.sqrt(2))\n"
            "    return Statevector.from_instruction(q).equiv(target)\n"
            "check('Codifica |100⟩ → |111⟩', 'Encodes |1⟩ → |111⟩', chk_one)\n"
            "check('Codifica |+⟩ → (|000⟩+|111⟩)/√2', 'Encodes |+⟩ → (|000⟩+|111⟩)/√2', chk_plus)\n"
        ),
    ),
    CodingChallenge(
        id="ex-sw-swap-cnots",
        kind="exercise",
        track_id="spec-software",
        lesson_id="sw-compilation-routing",
        difficulty="intermediate",
        estimated_minutes=10,
        title=BiText(
            es="Ejercicio 10 · Descomposición de SWAP en 3 CNOTs Nativas",
            en="Exercise 10 · Decompose SWAP into 3 Native CNOTs",
        ),
        prompt=BiText(
            es="Construye un `QuantumCircuit(2)` llamado `qc` equivalente a `SWAP(0, 1)` usando **exclusivamente** 3 puertas `cx` (sin usar `qc.swap`).",
            en="Build a `QuantumCircuit(2)` named `qc` unitarily equivalent to `SWAP(0, 1)` using **only** 3 `cx` gates (without `qc.swap`).",
        ),
        milestones=[
            BiText(es="Usar exactamente 3 puertas cx y 0 swap", en="Use exactly 3 cx gates and 0 swap gates"),
            BiText(es="Equivalencia unitaria exacta con SWAP", en="Exact unitary equivalence with SWAP"),
        ],
        hints=[
            BiText(es="Alterna control y objetivo: `cx(0,1); cx(1,0); cx(0,1)`.", en="Alternate control and target: `cx(0,1); cx(1,0); cx(0,1)`."),
            BiText(es="Verifica en la tabla de verdad: |01⟩ → |11⟩ → |10⟩ → |10⟩.", en="Check the basis truth table: |01⟩ → |11⟩ → |10⟩ → |10⟩."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(2)\n"
            "# TODO: implement SWAP using 3 cx gates only\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "qc = QuantumCircuit(2)\n"
            "qc.cx(0, 1)\n"
            "qc.cx(1, 0)\n"
            "qc.cx(0, 1)\n"
        ),
        grader_script=(
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Operator\n"
            "qc = ns.get('qc')\n"
            "ref = QuantumCircuit(2); ref.swap(0, 1)\n"
            "check('Exactamente 3 puertas cx y 0 swap', 'Exactly 3 cx gates and 0 swap', lambda: qc.count_ops().get('cx') == 3 and 'swap' not in qc.count_ops())\n"
            "check('Operador unitario coincide con SWAP', 'Unitary operator equals SWAP', lambda: Operator(qc).equiv(Operator(ref)))\n"
        ),
    ),
    CodingChallenge(
        id="ex-chem-h2-ansatz",
        kind="exercise",
        track_id="spec-chemistry",
        lesson_id="chem-fermion-mappings",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 11 · Ansatz de Doble Excitación para Química Cuántica (H₂)",
            en="Exercise 11 · Double-Excitation Ansatz for Quantum Chemistry (H₂)",
        ),
        prompt=BiText(
            es="Implementa `h2_ansatz(theta)` que devuelva un `QuantumCircuit(2)` preparando el estado parametrizado $\\cos(\\theta/2)|01\\rangle + \\sin(\\theta/2)|10\\rangle$ (en orden little-endian de Qiskit $|q_1 q_0\\rangle$).",
            en="Implement `h2_ansatz(theta)` returning a `QuantumCircuit(2)` that prepares $\\cos(\\theta/2)|01\\rangle + \\sin(\\theta/2)|10\\rangle$ (in Qiskit little-endian $|q_1 q_0\\rangle$).",
        ),
        milestones=[
            BiText(es="En θ=0 devuelve exactamente |01⟩ (referencia Hartree–Fock)", en="At θ=0 prepares exact |01⟩ (Hartree–Fock reference)"),
            BiText(es="En θ=π/2 prepara (|01⟩ + |10⟩)/√2 conservando simetría de partículas", en="At θ=π/2 prepares (|01⟩ + |10⟩)/√2 conserving particle number"),
        ],
        hints=[
            BiText(es="Prepara |01⟩ con `qc.x(0)`, rota `q1` con `qc.ry(theta, 1)` y aplica `qc.cx(1, 0)`.", en="Prepare |01⟩ via `qc.x(0)`, rotate `q1` with `qc.ry(theta, 1)`, then `qc.cx(1, 0)`."),
            BiText(es="Recuerda que en Qiskit `|q1 q0>` pone a `q0` a la derecha: `x(0)` genera `|01>`.", en="Remember Qiskit orders bits as `|q1 q0>`, so `x(0)` prepares `|01>`."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "def h2_ansatz(theta: float) -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(2)\n"
            "    # TODO: prepare cos(theta/2)|01> + sin(theta/2)|10>\n"
            "    return qc\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "def h2_ansatz(theta: float) -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(2)\n"
            "    qc.x(0)\n"
            "    qc.ry(theta, 1)\n"
            "    qc.cx(1, 0)\n"
            "    return qc\n"
        ),
        grader_script=(
            "import math, numpy as np\n"
            "from qiskit.quantum_info import Statevector\n"
            "fn = ns.get('h2_ansatz')\n"
            "check('θ=0 da |01⟩', 'θ=0 produces |01⟩', lambda: Statevector.from_instruction(fn(0.0)).equiv(Statevector.from_label('01')))\n"
            "def chk_theta():\n"
            "    t = 0.7\n"
            "    exp = Statevector(np.array([0, math.cos(t/2), math.sin(t/2), 0], dtype=complex))\n"
            "    return Statevector.from_instruction(fn(t)).equiv(exp)\n"
            "check('Superposición exacta cos(θ/2)|01⟩ + sin(θ/2)|10⟩', 'Exact superposition cos(θ/2)|01⟩ + sin(θ/2)|10⟩', chk_theta)\n"
        ),
    ),
    CodingChallenge(
        id="ex-qml-param-shift",
        kind="exercise",
        track_id="spec-qml",
        lesson_id="qml-pqc-kernels-shift",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 12 · Gradiente Analítico por Regla Parameter-Shift",
            en="Exercise 12 · Analytical Gradient via the Parameter-Shift Rule",
        ),
        prompt=BiText(
            es="Implementa `param_shift_grad(theta)` para el circuito de 1 qubit `ry(theta, 0)` midiendo el observable `Z`: calcula el valor esperado $f(\\theta) = \\langle Z \\rangle$ en $\\theta + \\pi/2$ y $\\theta - \\pi/2$ usando Qiskit `Statevector` y devuelve el gradiente exacto `0.5 * (f(theta + pi/2) - f(theta - pi/2))`.",
            en="Implement `param_shift_grad(theta)` for the 1-qubit circuit `ry(theta, 0)` with observable `Z`: evaluate $f(\\theta) = \\langle Z \\rangle$ at $\\theta + \\pi/2$ and $\\theta - \\pi/2$ via Qiskit `Statevector` and return `0.5 * (f(theta + pi/2) - f(theta - pi/2))`.",
        ),
        milestones=[
            BiText(es="Evaluar ⟨Z⟩ mediante Statevector.expectation_value(Pauli('Z'))", en="Evaluate ⟨Z⟩ via Statevector.expectation_value(Pauli('Z'))"),
            BiText(es="Aplicar desplazamiento ±π/2 verificando coincidencia exacta con -sin(θ)", en="Apply ±π/2 shift matching exact derivative -sin(θ)"),
        ],
        hints=[
            BiText(es="Usa `float(np.real(Statevector.from_instruction(qc).expectation_value(Pauli('Z'))))`.", en="Use `float(np.real(Statevector.from_instruction(qc).expectation_value(Pauli('Z'))))`."),
            BiText(es="Como Ry(θ)|0⟩ = cos(θ/2)|0⟩ + sin(θ/2)|1⟩, ⟨Z⟩ vale cos(θ) y su derivada exacta es −sin(θ).", en="Since Ry(θ)|0⟩ = cos(θ/2)|0⟩ + sin(θ/2)|1⟩, ⟨Z⟩ = cos(θ) whose exact derivative is −sin(θ)."),
        ],
        starter_code=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Pauli, Statevector\n\n"
            "def param_shift_grad(theta: float) -> float:\n"
            "    # TODO: compute exact d<Z>/dtheta via +/- pi/2 parameter-shift\n"
            "    return 0.0\n"
        ),
        reference_solution=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Pauli, Statevector\n\n"
            "def _expect_z(angle: float) -> float:\n"
            "    qc = QuantumCircuit(1)\n"
            "    qc.ry(angle, 0)\n"
            "    sv = Statevector.from_instruction(qc)\n"
            "    return float(np.real(sv.expectation_value(Pauli('Z'))))\n\n"
            "def param_shift_grad(theta: float) -> float:\n"
            "    return 0.5 * (_expect_z(theta + math.pi / 2) - _expect_z(theta - math.pi / 2))\n"
        ),
        grader_script=(
            "import math\n"
            "fn = ns.get('param_shift_grad')\n"
            "for th in [0.0, 0.7, 1.9]:\n"
            "    check(f'Gradiente exacto en θ={th}', f'Exact gradient at θ={th}', lambda a=th: abs(fn(a) - (-math.sin(a))) < 1e-6)\n"
        ),
    ),

    # -------------------------------------------------------------------------
    # 7 SPECIALIZATION CAPSTONE PROJECTS
    # -------------------------------------------------------------------------
    CodingChallenge(
        id="cap-algorithms",
        kind="capstone",
        track_id="spec-algorithms",
        lesson_id="algo-qsvt-frontier",
        difficulty="advanced",
        estimated_minutes=35,
        title=BiText(
            es="Capstone 1 (Algoritmos) · Mini-QPE de Compuerta S + Búsqueda de Grover",
            en="Capstone 1 (Algorithms) · Mini-QPE on S-Gate + Grover Search",
        ),
        prompt=BiText(
            es="Construye dos subrutinas algorítmicas fundamentales: (1) `build_qpe_s_gate()` devolviendo un `QuantumCircuit(3, 2)` donde `q0, q1` son los 2 qubits de conteo y `q2` se prepara en `|1⟩` (autoestado de $S$ con fase $\\varphi=1/4$), aplicando Hadamard, potencias controladas `cs` / `cz` y QFT⁻¹ de 2 qubits para medir el bitstring `'01'`; y (2) `build_grover_11()` devolviendo un `QuantumCircuit(2)` unitario que amplifique `|11⟩` al 100%.",
            en="Implement two core algorithmic primitives: (1) `build_qpe_s_gate()` returning a `QuantumCircuit(3, 2)` where `q0, q1` are 2 counting qubits and `q2` starts in `|1⟩` (eigenstate of $S$ with phase $\\varphi=1/4$), applying Hadamards, controlled-$S^{2^k}$, and 2-qubit inverse QFT to sample `'01'`; and (2) `build_grover_11()` returning a unitary `QuantumCircuit(2)` amplifying `|11⟩` to 100%.",
        ),
        milestones=[
            BiText(es="Implementar QPE de 2 bits de precisión sobre S|1⟩ = e^{2πi/4}|1⟩", en="Implement 2-bit QPE extracting phase 1/4 of S|1⟩"),
            BiText(es="Extraer bitstring determinista '01' en AerSimulator", en="Sample deterministic bitstring '01' on AerSimulator"),
            BiText(es="Amplificar |11⟩ al 100% con Grover en 1 iteración", en="Amplify |11⟩ to 100% with 1 Grover iteration"),
        ],
        hints=[
            BiText(es="En `build_qpe_s_gate()`: `q2` en `|1⟩`; `h([0,1])`; `cp(pi/2, 0, 2)` (S^1); `cp(pi, 1, 2)` (S^2); QFT⁻¹ (`swap(0,1); h(0); cp(-pi/2, 0, 1); h(1)`); mide `[0,1]` en `[0,1]`.", en="In `build_qpe_s_gate()`: `x(2)`, `h([0,1])`, `cp(pi/2, 0, 2)` for $S^1$, `cp(pi, 1, 2)` for $S^2$, inverse QFT (`swap(0,1); h(0); cp(-pi/2, 0, 1); h(1)`), then `measure([0,1], [0,1])`."),
            BiText(es="Para `build_grover_11()`: `h([0,1]); cz(0,1); h([0,1]); z([0,1]); cz(0,1); h([0,1])`.", en="For `build_grover_11()`: `h([0,1]); cz(0,1); h([0,1]); z([0,1]); cz(0,1); h([0,1])`."),
        ],
        starter_code=(
            "import math\n"
            "from qiskit import QuantumCircuit\n\n"
            "def build_qpe_s_gate() -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(3, 2)\n"
            "    # TODO: 2-bit QPE for eigenstate |1> of S gate (phase 1/4 -> '01')\n"
            "    return qc\n\n"
            "def build_grover_11() -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(2)\n"
            "    # TODO: 1-step Grover search for |11>\n"
            "    return qc\n"
        ),
        reference_solution=(
            "import math\n"
            "from qiskit import QuantumCircuit\n\n"
            "def build_qpe_s_gate() -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(3, 2)\n"
            "    qc.x(2)\n"
            "    qc.h([0, 1])\n"
            "    qc.cp(math.pi / 2, 0, 2)\n"
            "    qc.cp(math.pi, 1, 2)\n"
            "    qc.swap(0, 1)\n"
            "    qc.h(0)\n"
            "    qc.cp(-math.pi / 2, 0, 1)\n"
            "    qc.h(1)\n"
            "    qc.measure([0, 1], [0, 1])\n"
            "    return qc\n\n"
            "def build_grover_11() -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(2)\n"
            "    qc.h([0, 1])\n"
            "    qc.cz(0, 1)\n"
            "    qc.h([0, 1])\n"
            "    qc.z([0, 1])\n"
            "    qc.cz(0, 1)\n"
            "    qc.h([0, 1])\n"
            "    return qc\n"
        ),
        grader_script=(
            "from qiskit import transpile\n"
            "from qiskit.quantum_info import Statevector\n"
            "from qiskit_aer import AerSimulator\n"
            "qpe_fn = ns.get('build_qpe_s_gate')\n"
            "grov_fn = ns.get('build_grover_11')\n"
            "def chk_qpe():\n"
            "    qc = qpe_fn()\n"
            "    sim = AerSimulator()\n"
            "    counts = sim.run(transpile(qc, sim), shots=256, seed_simulator=42).result().get_counts()\n"
            "    return (counts.get('01', 0) == 256, f'counts={counts}')\n"
            "check('QPE extrae fase 1/4 (01) con 100% precisión', 'QPE extracts phase 1/4 (01) deterministically', chk_qpe)\n"
            "check('Grover amplifica |11⟩ al 100%', 'Grover amplifies |11⟩ to 100%', lambda: Statevector.from_instruction(grov_fn()).probabilities_dict().get('11', 0.0) > 0.99)\n"
        ),
    ),
    CodingChallenge(
        id="cap-hardware",
        kind="capstone",
        track_id="spec-hardware",
        lesson_id="hw-ions-atoms-frontier",
        difficulty="advanced",
        estimated_minutes=30,
        title=BiText(
            es="Capstone 2 (Hardware) · Benchmark Comparativo de Ruido: Superconductor vs. Ion Atrapado",
            en="Capstone 2 (Hardware) · Hardware Noise Benchmark: Superconductor vs. Trapped-Ion",
        ),
        prompt=BiText(
            es="Implementa `compare_hardware_fidelity()` simulando un circuito GHZ de 3 qubits (`shots=2048`, `seed_simulator=42`) bajo dos perfiles en `AerSimulator`: `superconducting` (`depolarizing_error(0.04, 2)` en `'cx'` + `ReadoutError` `0.03`) y `trapped_ion` (`depolarizing_error(0.002, 2)` en `'cx'` + `ReadoutError` `0.003`). Devuelve `{'sc_fidelity': float, 'ion_fidelity': float}` donde la fidelidad clásica es `(counts['000'] + counts['111']) / 2048`.",
            en="Implement `compare_hardware_fidelity()` simulating a 3-qubit GHZ circuit (`shots=2048`, `seed_simulator=42`) on `AerSimulator` under two hardware profiles: `superconducting` (`depolarizing_error(0.04, 2)` on `'cx'` + `0.03` readout error) and `trapped_ion` (`depolarizing_error(0.002, 2)` on `'cx'` + `0.003` readout error). Return `{'sc_fidelity': float, 'ion_fidelity': float}` computed as `(counts['000'] + counts['111']) / 2048`.",
        ),
        milestones=[
            BiText(es="Construir modelos de ruido físicos diferenciados en Qiskit Aer", en="Build distinct physical NoiseModels in Qiskit Aer"),
            BiText(es="Medir fidelidad de estado GHZ de 3 qubits en ambos backends", en="Measure 3-qubit GHZ state fidelity across both hardware profiles"),
            BiText(es="Verificar ion_fidelity > sc_fidelity y degradación realista (< 1.0)", en="Verify ion_fidelity > sc_fidelity with realistic noise (< 1.0)"),
        ],
        hints=[
            BiText(es="Usa `ReadoutError([[1-p, p], [p, 1-p]])` con `add_all_qubit_readout_error`.", en="Use `ReadoutError([[1-p, p], [p, 1-p]])` with `add_all_qubit_readout_error`."),
            BiText(es="Transpila el circuito GHZ antes de correr `sim.run(tqc, shots=2048, seed_simulator=42)`.", en="Transpile the GHZ circuit before calling `sim.run(tqc, shots=2048, seed_simulator=42)`."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit, transpile\n"
            "from qiskit_aer import AerSimulator\n"
            "from qiskit_aer.noise import NoiseModel, ReadoutError, depolarizing_error\n\n"
            "def compare_hardware_fidelity():\n"
            "    # TODO: simulate 3-qubit GHZ under superconducting & trapped-ion noise\n"
            "    return {'sc_fidelity': 0.0, 'ion_fidelity': 0.0}\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit, transpile\n"
            "from qiskit_aer import AerSimulator\n"
            "from qiskit_aer.noise import NoiseModel, ReadoutError, depolarizing_error\n\n"
            "def _run_ghz(p2q: float, p_ro: float) -> float:\n"
            "    qc = QuantumCircuit(3, 3)\n"
            "    qc.h(0)\n"
            "    qc.cx(0, 1)\n"
            "    qc.cx(0, 2)\n"
            "    qc.measure([0, 1, 2], [0, 1, 2])\n"
            "    nm = NoiseModel()\n"
            "    nm.add_all_qubit_quantum_error(depolarizing_error(p2q, 2), ['cx'])\n"
            "    nm.add_all_qubit_readout_error(ReadoutError([[1 - p_ro, p_ro], [p_ro, 1 - p_ro]]))\n"
            "    sim = AerSimulator(noise_model=nm)\n"
            "    counts = sim.run(transpile(qc, sim), shots=2048, seed_simulator=42).result().get_counts()\n"
            "    return (counts.get('000', 0) + counts.get('111', 0)) / 2048.0\n\n"
            "def compare_hardware_fidelity():\n"
            "    return {\n"
            "        'sc_fidelity': _run_ghz(0.04, 0.03),\n"
            "        'ion_fidelity': _run_ghz(0.002, 0.003),\n"
            "    }\n"
        ),
        grader_script=(
            "fn = ns.get('compare_hardware_fidelity')\n"
            "out = fn()\n"
            "check('Devuelve sc_fidelity e ion_fidelity válidos', 'Returns valid sc_fidelity and ion_fidelity', lambda: isinstance(out, dict) and 0.65 < out['sc_fidelity'] < 0.95 and 0.95 < out['ion_fidelity'] < 1.0)\n"
            "check('Ion atrapado supera en fidelidad 2Q al perfil ruidoso', 'Trapped-ion beats higher-noise superconducting profile', lambda: out['ion_fidelity'] > out['sc_fidelity'])\n"
        ),
    ),
    CodingChallenge(
        id="cap-qec",
        kind="capstone",
        track_id="spec-qec",
        lesson_id="qec-qldpc-frontier",
        difficulty="advanced",
        estimated_minutes=40,
        title=BiText(
            es="Capstone 3 (QEC) · Ciclo Completo de Corrección Bit-Flip con Síndromes y Recuperación",
            en="Capstone 3 (QEC) · End-to-End Bit-Flip Syndrome Extraction & Recovery Cycle",
        ),
        prompt=BiText(
            es="Implementa `run_qec_cycle(error_qubit)` devolviendo un `QuantumCircuit(5)` unitario (datos `q0,q1,q2`, ancillas `q3,q4`) que: (1) prepare `|+⟩` en `q0`; (2) codifique en `q0..q2`; (3) inyecte un error `qc.x(error_qubit)` si `error_qubit in (0, 1, 2)`; (4) extraiga los síndromes $Z_0 Z_1$ en `q3` y $Z_1 Z_2$ en `q4`; (5) corrija automáticamente usando `ccx`/`x`; y (6) decodifique (`cx(0,2); cx(0,1)`) de modo que el estado reducido en `q0` sea exactamente `|+⟩` para `error_qubit = 0, 1, 2`.",
            en="Implement `run_qec_cycle(error_qubit)` returning a unitary `QuantumCircuit(5)` (data `q0..q2`, ancillas `q3,q4`) that: (1) prepares `|+⟩` on `q0`; (2) encodes across `q0..q2`; (3) injects `qc.x(error_qubit)` for `error_qubit in (0, 1, 2)`; (4) extracts $Z_0 Z_1$ onto `q3` and $Z_1 Z_2$ onto `q4`; (5) applies coherent recovery (`ccx`/`x`); and (6) un-encodes so `q0`'s reduced state is exact `|+⟩` for every `error_qubit ∈ {0, 1, 2}`.",
        ),
        milestones=[
            BiText(es="Extraer paridad Z0Z1 → q3 y Z1Z2 → q4 sin colapsar |+⟩", en="Extract parities Z0Z1 → q3 and Z1Z2 → q4 coherently"),
            BiText(es="Decodificar el síndrome (10→q0, 11→q1, 01→q2) y corregir el error", en="Decode syndromes (10→q0, 11→q1, 01→q2) and heal fault"),
            BiText(es="Recuperar |+⟩ con pureza 1.0 en q0 para los 3 posibles errores", en="Recover |+⟩ with purity 1.0 on q0 across all 3 error sites"),
        ],
        hints=[
            BiText(es="Síndrome `(q3, q4)`: `(1,0)` corrige `q0` (`x(4); ccx(3,4,0); x(4)`), `(1,1)` corrige `q1` (`ccx(3,4,1)`), `(0,1)` corrige `q2` (`x(3); ccx(3,4,2); x(3)`).", en="Syndrome `(q3, q4)`: `(1,0)` fixes `q0` (`x(4); ccx(3,4,0); x(4)`), `(1,1)` fixes `q1` (`ccx(3,4,1)`), `(0,1)` fixes `q2` (`x(3); ccx(3,4,2); x(3)`)."),
            BiText(es="No olvides decodificar al final (`cx(0,2); cx(0,1)`) para desenredar q0 de los demás qubits de datos.", en="Remember to un-encode (`cx(0,2); cx(0,1)`) at the end so q0 disentangles cleanly back into |+⟩."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "def run_qec_cycle(error_qubit: int) -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(5)\n"
            "    qc.h(0)\n"
            "    # TODO: encode -> inject error -> syndrome -> correct -> decode\n"
            "    return qc\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "def run_qec_cycle(error_qubit: int) -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(5)\n"
            "    qc.h(0)\n"
            "    qc.cx(0, 1)\n"
            "    qc.cx(0, 2)\n"
            "    if error_qubit in (0, 1, 2):\n"
            "        qc.x(error_qubit)\n"
            "    qc.cx(0, 3)\n"
            "    qc.cx(1, 3)\n"
            "    qc.cx(1, 4)\n"
            "    qc.cx(2, 4)\n"
            "    # Syndrome (q3=1, q4=0) -> fix q0\n"
            "    qc.x(4)\n"
            "    qc.ccx(3, 4, 0)\n"
            "    qc.x(4)\n"
            "    # Syndrome (q3=1, q4=1) -> fix q1\n"
            "    qc.ccx(3, 4, 1)\n"
            "    # Syndrome (q3=0, q4=1) -> fix q2\n"
            "    qc.x(3)\n"
            "    qc.ccx(3, 4, 2)\n"
            "    qc.x(3)\n"
            "    # Un-encode\n"
            "    qc.cx(0, 2)\n"
            "    qc.cx(0, 1)\n"
            "    return qc\n"
        ),
        grader_script=(
            "import numpy as np\n"
            "from qiskit.quantum_info import DensityMatrix, Statevector, partial_trace\n"
            "fn = ns.get('run_qec_cycle')\n"
            "plus_dm = DensityMatrix(Statevector(np.array([1, 1], dtype=complex) / np.sqrt(2)))\n"
            "expected_syndromes = {0: '01', 1: '11', 2: '10'}  # |q4 q3>\n"
            "for err_q in [0, 1, 2]:\n"
            "    def chk_cycle(q=err_q):\n"
            "        sv = Statevector.from_instruction(fn(q))\n"
            "        q0_ok = bool(np.allclose(partial_trace(sv, [1, 2, 3, 4]).data, plus_dm.data, atol=1e-6))\n"
            "        anc_dm = partial_trace(sv, [0, 1, 2])\n"
            "        syn_ok = anc_dm.probabilities_dict().get(expected_syndromes[q], 0.0) > 0.99\n"
            "        return (q0_ok and syn_ok, f'q0_ok={q0_ok}, syn_ok={syn_ok}')\n"
            "    check(f'Síndrome + recuperación |+⟩ tras error X en q{err_q}', f'Syndrome + |+⟩ recovery after X fault on q{err_q}', chk_cycle)\n"
        ),
    ),
    CodingChallenge(
        id="cap-software",
        kind="capstone",
        track_id="spec-software",
        lesson_id="sw-mitigation-hpc",
        difficulty="advanced",
        estimated_minutes=35,
        title=BiText(
            es="Capstone 4 (Software) · Pipeline de Mitigación Zero-Noise Extrapolation (ZNE)",
            en="Capstone 4 (Software) · Zero-Noise Extrapolation (ZNE) Error Mitigation Pipeline",
        ),
        prompt=BiText(
            es="Implementa `run_zne_bell(p2q=0.06)` que ejecute un par de Bell en `AerSimulator` (`shots=4096`, `seed_simulator=42`, `optimization_level=0` al transpilar para no borrar puertas plegadas) con error depolarizante `p2q` en `'cx'`: (1) mide $\\langle Z_0 Z_1 \\rangle$ a escala de ruido $\\lambda=1$ (1 `cx`), (2) mide $\\langle Z_0 Z_1 \\rangle$ plegando el `cx` a $\\lambda=3$ (`cx; cx; cx`), y (3) extrapola linealmente a ruido cero: `e_zne = 1.5 * e_1 - 0.5 * e_3`. Devuelve `{'e_1': e_1, 'e_3': e_3, 'e_zne': e_zne}`.",
            en="Implement `run_zne_bell(p2q=0.06)` running a Bell pair on `AerSimulator` (`shots=4096`, `seed_simulator=42`, `optimization_level=0` when transpiling to preserve folded gates) with 2Q depolarizing error `p2q` on `'cx'`: (1) estimate $\\langle Z_0 Z_1 \\rangle$ at noise scale $\\lambda=1$ (1 `cx`), (2) fold `cx` to $\\lambda=3$ (`cx; cx; cx`) to measure `e_3`, and (3) compute linear ZNE `e_zne = 1.5 * e_1 - 0.5 * e_3`. Return `{'e_1': e_1, 'e_3': e_3, 'e_zne': e_zne}`.",
        ),
        milestones=[
            BiText(es="Plegar puertas 2Q (G -> G G† G) preservando optimización=0", en="Fold 2Q gates (G -> G G† G) with optimization_level=0"),
            BiText(es="Estimar ⟨ZZ⟩ = (c00 + c11 - c01 - c10) / shots en λ=1 y λ=3", en="Estimate ⟨ZZ⟩ = (c00 + c11 - c01 - c10) / shots at λ=1 and λ=3"),
            BiText(es="Aplicar extrapolación de Richardson y reducir error frente a valor ideal 1.0", en="Apply Richardson extrapolation reducing error vs. ideal 1.0"),
        ],
        hints=[
            BiText(es="Asegúrate de pasar `optimization_level=0` a `transpile(qc, sim, optimization_level=0)` para que Qiskit no simplifique los tres `cx` consecutivos.", en="Pass `optimization_level=0` to `transpile(qc, sim, optimization_level=0)` so the compiler doesn't cancel the folded `cx` trio."),
            BiText(es="Para un par ideal |Φ+⟩, `⟨Z0 Z1⟩ = +1`; cualquier error 2Q traslada probabilidad a `01` y `10` bajando ⟨ZZ⟩.", en="For ideal |Φ+⟩, `⟨Z0 Z1⟩ = +1`; 2Q depolarizing noise shifts counts into `01`/`10`, lowering ⟨ZZ⟩."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit, transpile\n"
            "from qiskit_aer import AerSimulator\n"
            "from qiskit_aer.noise import NoiseModel, depolarizing_error\n\n"
            "def run_zne_bell(p2q: float = 0.06):\n"
            "    # TODO: measure <ZZ> at fold=1 and fold=3, then compute linear ZNE\n"
            "    return {'e_1': 0.0, 'e_3': 0.0, 'e_zne': 0.0}\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit, transpile\n"
            "from qiskit_aer import AerSimulator\n"
            "from qiskit_aer.noise import NoiseModel, depolarizing_error\n\n"
            "def _bell_zz(fold: int, p2q: float) -> float:\n"
            "    qc = QuantumCircuit(2, 2)\n"
            "    qc.h(0)\n"
            "    for _ in range(fold):\n"
            "        qc.cx(0, 1)\n"
            "    qc.measure([0, 1], [0, 1])\n"
            "    nm = NoiseModel()\n"
            "    nm.add_all_qubit_quantum_error(depolarizing_error(p2q, 2), ['cx'])\n"
            "    sim = AerSimulator(noise_model=nm)\n"
            "    tqc = transpile(qc, sim, optimization_level=0)\n"
            "    counts = sim.run(tqc, shots=4096, seed_simulator=42).result().get_counts()\n"
            "    good = counts.get('00', 0) + counts.get('11', 0)\n"
            "    bad = counts.get('01', 0) + counts.get('10', 0)\n"
            "    return (good - bad) / 4096.0\n\n"
            "def run_zne_bell(p2q: float = 0.06):\n"
            "    e_1 = _bell_zz(1, p2q)\n"
            "    e_3 = _bell_zz(3, p2q)\n"
            "    e_zne = 1.5 * e_1 - 0.5 * e_3\n"
            "    return {'e_1': e_1, 'e_3': e_3, 'e_zne': e_zne}\n"
        ),
        grader_script=(
            "fn = ns.get('run_zne_bell')\n"
            "res = fn(0.06)\n"
            "check('λ=3 tiene mayor caída de ⟨ZZ⟩ que λ=1', 'λ=3 shows stronger ⟨ZZ⟩ decay than λ=1', lambda: 0.7 < res['e_3'] < res['e_1'] < 0.98)\n"
            "check('ZNE mejora el estimador acercándolo al ideal 1.0', 'ZNE brings ⟨ZZ⟩ closer to ideal 1.0', lambda: abs(1.0 - res['e_zne']) < abs(1.0 - res['e_1']))\n"
        ),
    ),
    CodingChallenge(
        id="cap-chemistry",
        kind="capstone",
        track_id="spec-chemistry",
        lesson_id="chem-vqe-sqd",
        difficulty="advanced",
        estimated_minutes=40,
        title=BiText(
            es="Capstone 5 (Química) · Solver VQE de Precisión Química para la Molécula H₂",
            en="Capstone 5 (Chemistry) · Chemical-Accuracy VQE Ground-State Solver for H₂",
        ),
        prompt=BiText(
            es="Dado el Hamiltoniano electrónico de H₂ (2 qubits): $H = -0.4804\\,II + 0.3435\\,IZ - 0.4347\\,ZI + 0.5716\\,ZZ + 0.0910\\,XX$, implementa: (1) `h2_vqe_energy(theta)` preparando el ansatz `x(0); ry(theta, 1); cx(1, 0)` y devolviendo $\\langle \\psi(\\theta)|H|\\psi(\\theta)\\rangle$; y (2) `find_ground_state()` devolviendo `(best_theta, min_energy)` dentro de la precisión química (< 0.0016 Ha) respecto al autovalor exacto.",
            en="Given the 2-qubit H₂ Hamiltonian $H = -0.4804\\,II + 0.3435\\,IZ - 0.4347\\,ZI + 0.5716\\,ZZ + 0.0910\\,XX$, implement: (1) `h2_vqe_energy(theta)` preparing ansatz `x(0); ry(theta, 1); cx(1, 0)` and returning $\\langle \\psi(\\theta)|H|\\psi(\\theta)\\rangle$; and (2) `find_ground_state()` returning `(best_theta, min_energy)` within chemical accuracy (< 0.0016 Ha) of the exact ground state.",
        ),
        milestones=[
            BiText(es="Representar H molecular mediante SparsePauliOp", en="Represent molecular H via SparsePauliOp"),
            BiText(es="Evaluar ⟨ψ(θ)|H|ψ(θ)⟩ sobre ansatz electrónico", en="Evaluate ⟨ψ(θ)|H|ψ(θ)⟩ on electronic ansatz"),
            BiText(es="Optimizar θ alcanzando error < 1.6 mHa (precisión química)", en="Optimize θ within 1.6 mHa (chemical accuracy)"),
        ],
        hints=[
            BiText(es="Puedes barrer una grilla fina con `np.linspace(-math.pi, math.pi, 180)` o usar `scipy.optimize.minimize_scalar`? Ojo: `scipy` no está en imports permitidos — usa búsqueda de grilla + refinamiento local en NumPy.", en="Sweep a fine NumPy grid `np.linspace(-math.pi, math.pi, 180)` + local zoom (pure NumPy + Qiskit, no extra imports needed)."),
            BiText(es="Usa `float(np.real(Statevector.from_instruction(qc).expectation_value(H2_OP)))` para evaluar la energía.", en="Evaluate energy with `float(np.real(Statevector.from_instruction(qc).expectation_value(H2_OP)))`."),
        ],
        starter_code=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
            "H2_OP = SparsePauliOp.from_list([\n"
            "    ('II', -0.4804), ('IZ', 0.3435), ('ZI', -0.4347),\n"
            "    ('ZZ', 0.5716), ('XX', 0.0910),\n"
            "])\n\n"
            "def h2_vqe_energy(theta: float) -> float:\n"
            "    # TODO: prepare ansatz and return <psi(theta)|H2_OP|psi(theta)>\n"
            "    return 0.0\n\n"
            "def find_ground_state():\n"
            "    # TODO: return (best_theta, min_energy)\n"
            "    return (0.0, 0.0)\n"
        ),
        reference_solution=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
            "H2_OP = SparsePauliOp.from_list([\n"
            "    ('II', -0.4804), ('IZ', 0.3435), ('ZI', -0.4347),\n"
            "    ('ZZ', 0.5716), ('XX', 0.0910),\n"
            "])\n\n"
            "def h2_vqe_energy(theta: float) -> float:\n"
            "    qc = QuantumCircuit(2)\n"
            "    qc.x(0)\n"
            "    qc.ry(theta, 1)\n"
            "    qc.cx(1, 0)\n"
            "    sv = Statevector.from_instruction(qc)\n"
            "    return float(np.real(sv.expectation_value(H2_OP)))\n\n"
            "def find_ground_state():\n"
            "    thetas = np.linspace(-math.pi, math.pi, 240)\n"
            "    energies = [h2_vqe_energy(float(t)) for t in thetas]\n"
            "    idx = int(np.argmin(energies))\n"
            "    return (float(thetas[idx]), float(energies[idx]))\n"
        ),
        grader_script=(
            "import numpy as np\n"
            "from qiskit.quantum_info import SparsePauliOp\n"
            "H_ref = SparsePauliOp.from_list([('II', -0.4804), ('IZ', 0.3435), ('ZI', -0.4347), ('ZZ', 0.5716), ('XX', 0.0910)])\n"
            "exact_e0 = float(np.linalg.eigvalsh(H_ref.to_matrix())[0])\n"
            "e_fn = ns.get('h2_vqe_energy')\n"
            "gs_fn = ns.get('find_ground_state')\n"
            "check('Energía Hartree-Fock en θ=0 coincide', 'Hartree-Fock energy at θ=0 matches', lambda: abs(e_fn(0.0) - (-1.8302)) < 1e-3)\n"
            "best_t, best_e = gs_fn()\n"
            "check('Estado fundamental VQE dentro de precisión química (< 1.6 mHa)', 'VQE ground state within chemical accuracy (< 1.6 mHa)', lambda: abs(best_e - exact_e0) < 0.0016)\n"
        ),
    ),
    CodingChallenge(
        id="cap-crypto",
        kind="capstone",
        track_id="spec-crypto",
        lesson_id="crypto-threat-qkd",
        difficulty="advanced",
        estimated_minutes=35,
        title=BiText(
            es="Capstone 6 (Criptografía) · Simulador BB84 QKD y Detector de Espías (QBER)",
            en="Capstone 6 (Crypto) · BB84 QKD Channel Simulator & Eve QBER Detector",
        ),
        prompt=BiText(
            es="Implementa `simulate_bb84_qber(num_bits=120, eve=False, seed=42)` usando `QuantumCircuit(1)` y `Statevector`: Alice elige bits aleatorios y bases aleatorias (`0`=Z, `1`=X), prepara el estado cuántico (`x` si bit=1, `h` si base=X); si `eve=True`, Eve mide en una base aleatoria Z/X (colapsando y reenviando el estado medido); luego Bob mide en su base aleatoria Z/X y comparan únicamente las posiciones donde la base de Alice == base de Bob. Devuelve el `QBER` (fracción de errores sobre bits tamizados).",
            en="Implement `simulate_bb84_qber(num_bits=120, eve=False, seed=42)` using `QuantumCircuit(1)` and `Statevector`: Alice generates random bits and bases (`0`=Z, `1`=X) and prepares each qubit (`x` for bit=1, `h` for X-basis); when `eve=True`, Eve intercepts-and-resends in a random Z/X basis; Bob measures in his random Z/X basis and keeps matching bases. Return the `QBER` error rate on sifted bits.",
        ),
        milestones=[
            BiText(es="Codificar estados en bases conjugadas Z ({|0⟩,|1⟩}) y X ({|+⟩,|−⟩})", en="Encode bits in conjugate bases Z ({|0⟩,|1⟩}) and X ({|+⟩,|−⟩})"),
            BiText(es="Simular intercepción física de Eve (colapso de estado por medición)", en="Simulate physical Eve interception (measurement collapse + resend)"),
            BiText(es="Verificar QBER = 0% sin Eve y ~25% con Eve", en="Verify 0% QBER without Eve and ~25% QBER with Eve"),
        ],
        hints=[
            BiText(es="Para medir un `QuantumCircuit` en base X usando `Statevector`, aplica `qc.h(0)` antes de evaluar `.probabilities()`.", en="To measure a `Statevector` in the X basis, append `qc.h(0)` before sampling `.probabilities()`."),
            BiText(es="Si `eve=True`, tras medir en `e_bases[i]` obtienes `e_bit` y debes reconstruir un nuevo circuito en `(e_bit, e_bases[i])` para Bob.", en="When `eve=True`, after Eve measures in `e_bases[i]` she must re-prepare `(e_bit, e_bases[i])` before sending to Bob."),
        ],
        starter_code=(
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "def simulate_bb84_qber(num_bits: int = 120, eve: bool = False, seed: int = 42) -> float:\n"
            "    # TODO: simulate Alice -> (optional Eve) -> Bob BB84 sifted QBER\n"
            "    return 1.0\n"
        ),
        reference_solution=(
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "def _prep_qubit(bit: int, basis: int) -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(1)\n"
            "    if bit == 1:\n"
            "        qc.x(0)\n"
            "    if basis == 1:\n"
            "        qc.h(0)\n"
            "    return qc\n\n"
            "def _measure_in_basis(qc: QuantumCircuit, basis: int, rng) -> int:\n"
            "    probe = qc.copy()\n"
            "    if basis == 1:\n"
            "        probe.h(0)\n"
            "    probs = Statevector.from_instruction(probe).probabilities()\n"
            "    return int(rng.choice([0, 1], p=probs))\n\n"
            "def simulate_bb84_qber(num_bits: int = 120, eve: bool = False, seed: int = 42) -> float:\n"
            "    rng = np.random.default_rng(seed)\n"
            "    a_bits = rng.integers(0, 2, size=num_bits)\n"
            "    a_bases = rng.integers(0, 2, size=num_bits)\n"
            "    b_bases = rng.integers(0, 2, size=num_bits)\n"
            "    e_bases = rng.integers(0, 2, size=num_bits)\n"
            "    sifted_total = 0\n"
            "    errors = 0\n"
            "    for i in range(num_bits):\n"
            "        qc = _prep_qubit(int(a_bits[i]), int(a_bases[i]))\n"
            "        if eve:\n"
            "            e_bit = _measure_in_basis(qc, int(e_bases[i]), rng)\n"
            "            qc = _prep_qubit(e_bit, int(e_bases[i]))\n"
            "        b_bit = _measure_in_basis(qc, int(b_bases[i]), rng)\n"
            "        if a_bases[i] == b_bases[i]:\n"
            "            sifted_total += 1\n"
            "            if b_bit != int(a_bits[i]):\n"
            "                errors += 1\n"
            "    return errors / max(1, sifted_total)\n"
        ),
        grader_script=(
            "fn = ns.get('simulate_bb84_qber')\n"
            "q_clean = fn(160, False, 42)\n"
            "q_eve = fn(160, True, 42)\n"
            "check('Canal limpio (sin Eve) da QBER = 0.0', 'Clean channel (no Eve) yields QBER = 0.0', lambda: q_clean == 0.0)\n"
            "check('Intercepción de Eve introduce ~25% de QBER (0.12–0.40)', 'Eve interception causes ~25% QBER (0.12–0.40)', lambda: 0.12 <= q_eve <= 0.40)\n"
        ),
    ),
    CodingChallenge(
        id="cap-qml",
        kind="capstone",
        track_id="spec-qml",
        lesson_id="qml-barren-qaoa",
        difficulty="advanced",
        estimated_minutes=40,
        title=BiText(
            es="Capstone 7 (QML) · Optimizador QAOA p=1 para MaxCut en Grafo Triángulo",
            en="Capstone 7 (QML) · QAOA p=1 MaxCut Optimizer on Triangle Graph",
        ),
        prompt=BiText(
            es="Implementa: (1) `qaoa_maxcut_prob(gamma, beta)` construyendo un circuito QAOA `p=1` sobre 3 qubits para las aristas `[(0,1), (1,2), (0,2)]` (`h` inicial, `rzz(2*gamma, u, v)` por arista y mezclador `rx(2*beta)` en todos los qubits) y devolviendo la suma de probabilidades de todos los cortes válidos (todos los bitstrings excepto `'000'` y `'111'`); y (2) `optimize_qaoa()` devolviendo `(best_gamma, best_beta, best_prob)` que supere `0.90`.",
            en="Implement: (1) `qaoa_maxcut_prob(gamma, beta)` building a 3-qubit `p=1` QAOA circuit over edges `[(0,1), (1,2), (0,2)]` (`h` layer, `rzz(2*gamma, u, v)` per edge, `rx(2*beta)` mixer) and returning total probability over all cut bitstrings (excluding `'000'` and `'111'`); and (2) `optimize_qaoa()` returning `(best_gamma, best_beta, best_prob)` achieving `best_prob > 0.90`.",
        ),
        milestones=[
            BiText(es="Codificar operador de costo ZZ en el triángulo K₃ y mezclador X", en="Encode K₃ triangle ZZ cost operator and X mixer"),
            BiText(es="Comprobar línea base aleatoria 0.75 en (γ=0, β=0)", en="Verify baseline uniform cut probability 0.75 at (γ=0, β=0)"),
            BiText(es="Optimizar (γ, β) superando 90% de probabilidad en cortes óptimos", en="Optimize (γ, β) exceeding 90% probability on optimal cuts"),
        ],
        hints=[
            BiText(es="Usa `qc.rzz(2 * gamma, u, v)` (o `cx-rz-cx`) y explora `gamma` en `[0, pi]` y `beta` en `[0, pi/2]`.", en="Use `qc.rzz(2 * gamma, u, v)` and sweep `gamma` over `[0, pi]` and `beta` over `[0, pi/2]`."),
            BiText(es="Excluye únicamente los bitstrings `'000'` y `'111'` al sumar `Statevector.from_instruction(qc).probabilities_dict()`.", en="Exclude only `'000'` and `'111'` when summing `Statevector.from_instruction(qc).probabilities_dict()`."),
        ],
        starter_code=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "EDGES = [(0, 1), (1, 2), (0, 2)]\n\n"
            "def qaoa_maxcut_prob(gamma: float, beta: float) -> float:\n"
            "    # TODO: return probability of valid cuts (all except 000, 111)\n"
            "    return 0.0\n\n"
            "def optimize_qaoa():\n"
            "    # TODO: return (best_gamma, best_beta, best_prob)\n"
            "    return (0.0, 0.0, 0.0)\n"
        ),
        reference_solution=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "EDGES = [(0, 1), (1, 2), (0, 2)]\n\n"
            "def qaoa_maxcut_prob(gamma: float, beta: float) -> float:\n"
            "    qc = QuantumCircuit(3)\n"
            "    qc.h([0, 1, 2])\n"
            "    for u, v in EDGES:\n"
            "        qc.rzz(2.0 * gamma, u, v)\n"
            "    qc.rx(2.0 * beta, [0, 1, 2])\n"
            "    probs = Statevector.from_instruction(qc).probabilities_dict()\n"
            "    return float(sum(p for k, p in probs.items() if k not in ('000', '111')))\n\n"
            "def optimize_qaoa():\n"
            "    best_g, best_b, best_p = 0.0, 0.0, 0.0\n"
            "    for g in np.linspace(0, math.pi, 32):\n"
            "        for b in np.linspace(0, math.pi / 2, 24):\n"
            "            p = qaoa_maxcut_prob(float(g), float(b))\n"
            "            if p > best_p:\n"
            "                best_g, best_b, best_p = float(g), float(b), p\n"
            "    return (best_g, best_b, best_p)\n"
        ),
        grader_script=(
            "p_fn = ns.get('qaoa_maxcut_prob')\n"
            "opt_fn = ns.get('optimize_qaoa')\n"
            "check('En (γ=0, β=0) la probabilidad base es 0.75', 'At (γ=0, β=0) baseline probability is 0.75', lambda: abs(p_fn(0.0, 0.0) - 0.75) < 1e-4)\n"
            "bg, bb, bp = opt_fn()\n"
            "check('QAOA optimizado alcanza > 90% de cortes óptimos', 'Optimized QAOA reaches > 90% optimal cuts', lambda: bp > 0.90 and abs(p_fn(bg, bb) - bp) < 1e-4)\n"
        ),
    ),
]

from app.practice.capstones_extended import EXTENDED_CAPSTONES  # noqa: E402
from app.practice.challenges_extended import EXTENDED_EXERCISES  # noqa: E402

CHALLENGES.extend(EXTENDED_EXERCISES)
CHALLENGES.extend(EXTENDED_CAPSTONES)
