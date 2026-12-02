"""Wave C extended projects (capstones) covering Core 0-2 and frontier specializations."""

from __future__ import annotations

from app.curriculum.schema import BiText
from app.practice.schema import CodingChallenge

EXTENDED_CAPSTONES: list[CodingChallenge] = [
    CodingChallenge(
        id="cap-core-numpy-sim",
        kind="capstone",
        track_id="core-math",
        lesson_id="math-tensor-products",
        difficulty="intermediate",
        estimated_minutes=45,
        title=BiText(
            es="Proyecto Core 0: Simulador Cuántico de 2 Qubits en NumPy Puro",
            en="Core 0 Project: Pure-NumPy 2-Qubit Quantum Simulator",
        ),
        prompt=BiText(
            es=(
                "Construye un simulador cuántico desde cero sin Qiskit, usando exclusivamente producto de Kronecker y álgebra matricial en `numpy` "
                "(convención big-endian $|q_0 q_1\\rangle$ donde `index = 2*q0 + q1`). Implementa cinco funciones: "
                "`zero_state_2q()` -> vector $|00\\rangle$ de tamaño 4; "
                "`apply_1q(state, gate, qubit)` aplicando `kron(gate, I)` si `qubit == 0` o `kron(I, gate)` si `qubit == 1`; "
                "`apply_cnot(state, control, target)` aplicando CNOT entre `(0, 1)` o `(1, 0)`; "
                "`measure_probs(state)` devolviendo las 4 probabilidades $|c_i|^2$; y "
                "`reduced_dm_q0(state)` devolviendo la matriz densidad reducida $2\\times 2$ $\\rho_0 = \\operatorname{Tr}_1(|\\psi\\rangle\\langle\\psi|)$."
            ),
            en=(
                "Build a quantum simulator from scratch without Qiskit, using pure `numpy` Kronecker products and matrix algebra "
                "(big-endian convention $|q_0 q_1\\rangle$ with `index = 2*q0 + q1`). Implement five functions: "
                "`zero_state_2q()` -> length-4 $|00\\rangle$ vector; "
                "`apply_1q(state, gate, qubit)` applying `kron(gate, I)` if `qubit == 0` or `kron(I, gate)` if `qubit == 1`; "
                "`apply_cnot(state, control, target)` applying CNOT for `(0, 1)` or `(1, 0)`; "
                "`measure_probs(state)` returning the 4 probabilities $|c_i|^2$; and "
                "`reduced_dm_q0(state)` returning the $2\\times 2$ reduced density matrix $\\rho_0 = \\operatorname{Tr}_1(|\\psi\\rangle\\langle\\psi|)$."
            ),
        ),
        milestones=[
            BiText(
                es="Embedding tensorial de compuertas de 1 qubit (U ⊗ I vs I ⊗ U) con norma unitaria preservada.",
                en="Tensor embedding of 1-qubit gates (U ⊗ I vs I ⊗ U) preserving unit norm.",
            ),
            BiText(
                es="Simulación exacta de CNOT en ambas direcciones ((0,1) y (1,0)) generando estados de Bell.",
                en="Exact CNOT simulation in both directions ((0,1) and (1,0)) creating Bell states.",
            ),
            BiText(
                es="Traza parcial correcta diferenciando estado producto puro (Tr(ρ0²)=1) de Bell máximamente enredado (Tr(ρ0²)=0.5).",
                en="Correct partial trace distinguishing a pure product state (Tr(ρ0²)=1) from a maximally entangled Bell state (Tr(ρ0²)=0.5).",
            ),
        ],
        hints=[
            BiText(
                es="En orden |q0 q1⟩, reshapea el vector a matriz M de (2, 2); entonces ρ0 = M @ M.conj().T equivale exactamente a Tr_1(|ψ⟩⟨ψ|).",
                en="In |q0 q1⟩ order, reshape the vector to a (2, 2) matrix M; then ρ0 = M @ M.conj().T equals Tr_1(|ψ⟩⟨ψ|) identically.",
            ),
            BiText(
                es="Para CNOT(0, 1) se intercambian índices 2 (|10⟩) y 3 (|11⟩); para CNOT(1, 0) se intercambian índices 1 (|01⟩) y 3 (|11⟩).",
                en="For CNOT(0, 1) swap indices 2 (|10⟩) and 3 (|11⟩); for CNOT(1, 0) swap indices 1 (|01⟩) and 3 (|11⟩).",
            ),
        ],
        starter_code=(
            "import numpy as np\n\n"
            "def zero_state_2q() -> np.ndarray:\n"
            "    return np.zeros(4, dtype=complex)\n\n"
            "def apply_1q(state: np.ndarray, gate: np.ndarray, qubit: int) -> np.ndarray:\n"
            "    # TODO: use np.kron to embed 2x2 gate on qubit 0 or 1\n"
            "    return state.copy()\n\n"
            "def apply_cnot(state: np.ndarray, control: int, target: int) -> np.ndarray:\n"
            "    # TODO: support (control, target) == (0, 1) and (1, 0)\n"
            "    return state.copy()\n\n"
            "def measure_probs(state: np.ndarray) -> np.ndarray:\n"
            "    return np.zeros(4, dtype=float)\n\n"
            "def reduced_dm_q0(state: np.ndarray) -> np.ndarray:\n"
            "    return np.zeros((2, 2), dtype=complex)\n"
        ),
        reference_solution=(
            "import numpy as np\n\n"
            "def zero_state_2q() -> np.ndarray:\n"
            "    v = np.zeros(4, dtype=complex)\n"
            "    v[0] = 1.0\n"
            "    return v\n\n"
            "def apply_1q(state: np.ndarray, gate: np.ndarray, qubit: int) -> np.ndarray:\n"
            "    eye = np.eye(2, dtype=complex)\n"
            "    op = np.kron(gate, eye) if qubit == 0 else np.kron(eye, gate)\n"
            "    return op @ state\n\n"
            "def apply_cnot(state: np.ndarray, control: int, target: int) -> np.ndarray:\n"
            "    out = np.array(state, dtype=complex, copy=True)\n"
            "    if control == 0 and target == 1:\n"
            "        out[2], out[3] = state[3], state[2]\n"
            "    elif control == 1 and target == 0:\n"
            "        out[1], out[3] = state[3], state[1]\n"
            "    else:\n"
            "        raise ValueError('Unsupported control/target pair')\n"
            "    return out\n\n"
            "def measure_probs(state: np.ndarray) -> np.ndarray:\n"
            "    return np.real(np.abs(state) ** 2)\n\n"
            "def reduced_dm_q0(state: np.ndarray) -> np.ndarray:\n"
            "    psi_mat = np.asarray(state, dtype=complex).reshape(2, 2)\n"
            "    return psi_mat @ psi_mat.conj().T\n"
        ),
        grader_script=(
            "import math, numpy as np\n"
            "H = np.array([[1, 1], [1, -1]], dtype=complex) / math.sqrt(2)\n"
            "def _check_zero():\n"
            "    z = ns['zero_state_2q']()\n"
            "    return z.shape == (4,) and bool(np.allclose(z, [1, 0, 0, 0]))\n"
            "def _check_bell_01():\n"
            "    s = ns['apply_1q'](ns['zero_state_2q'](), H, 0)\n"
            "    bell = ns['apply_cnot'](s, 0, 1)\n"
            "    probs = ns['measure_probs'](bell)\n"
            "    rho0 = ns['reduced_dm_q0'](bell)\n"
            "    purity = float(np.real(np.trace(rho0 @ rho0)))\n"
            "    return bool(np.allclose(probs, [0.5, 0, 0, 0.5]) and np.allclose(rho0, 0.5 * np.eye(2)) and abs(purity - 0.5) < 1e-8)\n"
            "def _check_bell_10_and_sep():\n"
            "    s1 = ns['apply_1q'](ns['zero_state_2q'](), H, 1)\n"
            "    bell10 = ns['apply_cnot'](s1, 1, 0)\n"
            "    sep = ns['apply_1q'](ns['zero_state_2q'](), H, 0)\n"
            "    rho_sep = ns['reduced_dm_q0'](sep)\n"
            "    pur_sep = float(np.real(np.trace(rho_sep @ rho_sep)))\n"
            "    return bool(np.allclose(ns['measure_probs'](bell10), [0.5, 0, 0, 0.5]) and abs(pur_sep - 1.0) < 1e-8)\n"
            "check('Estado inicial |00>', 'Initial |00> state', _check_zero)\n"
            "check('Bell |Φ+⟩ vía CNOT(0,1) y pureza 0.5', 'Bell |Φ+⟩ via CNOT(0,1) and purity 0.5', _check_bell_01)\n"
            "check('CNOT(1,0) y estado separable con pureza 1.0', 'CNOT(1,0) and separable state purity 1.0', _check_bell_10_and_sep)\n"
        ),
    ),
    CodingChallenge(
        id="cap-core-chsh-bell",
        kind="capstone",
        track_id="core-qm",
        lesson_id="qm-entanglement-teleport",
        difficulty="intermediate",
        estimated_minutes=40,
        title=BiText(
            es="Proyecto Core 1: Desigualdad de Bell CHSH Ideal vs. Ruidosa",
            en="Core 1 Project: Ideal vs. Noisy Bell CHSH Inequality",
        ),
        prompt=BiText(
            es=(
                "Evalúa el testigo de no-localidad CHSH $S = \\langle Z \\otimes W \\rangle + \\langle Z \\otimes V \\rangle + "
                "\\langle X \\otimes W \\rangle - \\langle X \\otimes V \\rangle$ sobre el estado de Bell $|\\Phi^+\\rangle$, "
                "con $W = (Z+X)/\\sqrt{2}$ y $V = (Z-X)/\\sqrt{2}$. Implementa:\n"
                "1) `ideal_chsh() -> float` (debe alcanzar el límite de Tsirelson $2\\sqrt{2} \\approx 2.8284$).\n"
                "2) `noisy_chsh(depol_p: float) -> float` usando `AerSimulator(method='density_matrix')` y un `NoiseModel` con "
                "`depolarizing_error(depol_p, 2)` en la compuerta `cx`. Comprueba dónde el ruido destruye la violación clásica $S > 2$."
            ),
            en=(
                "Evaluate the CHSH nonlocality witness $S = \\langle Z \\otimes W \\rangle + \\langle Z \\otimes V \\rangle + "
                "\\langle X \\otimes W \\rangle - \\langle X \\otimes V \\rangle$ on the Bell state $|\\Phi^+\\rangle$, "
                "with $W = (Z+X)/\\sqrt{2}$ and $V = (Z-X)/\\sqrt{2}$. Implement:\n"
                "1) `ideal_chsh() -> float` (reaches Tsirelson's bound $2\\sqrt{2} \\approx 2.8284$).\n"
                "2) `noisy_chsh(depol_p: float) -> float` using `AerSimulator(method='density_matrix')` and a `NoiseModel` with "
                "`depolarizing_error(depol_p, 2)` on `cx`. Observe where noise destroys the classical violation $S > 2$."
            ),
        ),
        milestones=[
            BiText(
                es="Alcanzar S ≈ 2√2 ≈ 2.8284 en circuito ideal de Bell.",
                en="Reach S ≈ 2√2 ≈ 2.8284 on ideal Bell circuit.",
            ),
            BiText(
                es="Modelar ruido despolarizante de 2 qubits en Aer density_matrix (p=0.05 sigue > 2.0, p=0.35 cae < 2.0).",
                en="Model 2-qubit depolarizing noise in Aer density_matrix (p=0.05 stays > 2.0, p=0.35 drops < 2.0).",
            ),
        ],
        hints=[
            BiText(
                es="Guarda la matriz densidad con `qc.save_density_matrix()`, simúlala con `AerSimulator(method='density_matrix', noise_model=nm)` y toma `np.real(dm.expectation_value(op))`.",
                en="Use `qc.save_density_matrix()`, run `AerSimulator(method='density_matrix', noise_model=nm)`, and take `np.real(dm.expectation_value(op))`.",
            ),
            BiText(
                es="El operador producto tensorial de Pauli en Qiskit se forma fácilmente con `Z ^ W` (o combinando `SparsePauliOp`).",
                en="Pauli tensor products in Qiskit can be built with `Z ^ W` (or combining `SparsePauliOp`).",
            ),
        ],
        starter_code=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import SparsePauliOp\n"
            "from qiskit_aer import AerSimulator\n"
            "from qiskit_aer.noise import NoiseModel, depolarizing_error\n\n"
            "def ideal_chsh() -> float:\n"
            "    return 0.0\n\n"
            "def noisy_chsh(depol_p: float) -> float:\n"
            "    return 0.0\n"
        ),
        reference_solution=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import SparsePauliOp\n"
            "from qiskit_aer import AerSimulator\n"
            "from qiskit_aer.noise import NoiseModel, depolarizing_error\n\n"
            "def _eval_chsh(depol_p: float) -> float:\n"
            "    qc = QuantumCircuit(2)\n"
            "    qc.h(0)\n"
            "    qc.cx(0, 1)\n"
            "    qc.save_density_matrix()\n"
            "    nm = None\n"
            "    if depol_p > 0:\n"
            "        nm = NoiseModel()\n"
            "        nm.add_all_qubit_quantum_error(depolarizing_error(depol_p, 2), ['cx'])\n"
            "    sim = AerSimulator(method='density_matrix', noise_model=nm)\n"
            "    dm = sim.run(qc, shots=1).result().data(0)['density_matrix']\n"
            "    W = (SparsePauliOp('Z') + SparsePauliOp('X')) / math.sqrt(2)\n"
            "    V = (SparsePauliOp('Z') - SparsePauliOp('X')) / math.sqrt(2)\n"
            "    Z = SparsePauliOp('Z')\n"
            "    X = SparsePauliOp('X')\n"
            "    terms = [(Z ^ W, 1.0), (Z ^ V, 1.0), (X ^ W, 1.0), (X ^ V, -1.0)]\n"
            "    return float(sum(sign * np.real(dm.expectation_value(op)) for op, sign in terms))\n\n"
            "def ideal_chsh() -> float:\n"
            "    return _eval_chsh(0.0)\n\n"
            "def noisy_chsh(depol_p: float) -> float:\n"
            "    return _eval_chsh(depol_p)\n"
        ),
        grader_script=(
            "import math\n"
            "def _chk_ideal():\n"
            "    s = ns['ideal_chsh']()\n"
            "    return abs(s - 2 * math.sqrt(2)) < 0.05\n"
            "def _chk_noisy():\n"
            "    s0 = ns['ideal_chsh']()\n"
            "    s_low = ns['noisy_chsh'](0.05)\n"
            "    s_high = ns['noisy_chsh'](0.35)\n"
            "    return (2.0 < s_low < s0) and (s_high < 2.0) and (s_high < s_low)\n"
            "check('Violación ideal de Tsirelson (S ≈ 2√2)', 'Ideal Tsirelson violation (S ≈ 2√2)', _chk_ideal)\n"
            "check('Transición cuántica -> clásica bajo ruido despolarizante', 'Quantum-to-classical transition under depolarizing noise', _chk_noisy)\n"
        ),
    ),
    CodingChallenge(
        id="cap-core-teleport-fidelity",
        kind="capstone",
        track_id="core-programming",
        lesson_id="prog-dynamic-aer",
        difficulty="intermediate",
        estimated_minutes=45,
        title=BiText(
            es="Proyecto Core 2: Fidelidad de Teleportación de Estado Arbitrario",
            en="Core 2 Project: Arbitrary-State Teleportation Fidelity",
        ),
        prompt=BiText(
            es=(
                "Implementa `teleport_fidelity(theta: float, phi: float) -> float` que prepare un estado arbitrario "
                "$|\\psi(\\theta,\\phi)\\rangle = R_z(\\phi) R_y(\\theta)|0\\rangle$ en `q0`, cree un par de Bell entre `q1` y `q2`, "
                "mida en base de Bell `(q0, q1)`, aplique correcciones dinámicas `if_test` en `q2` y devuelva la fidelidad "
                "`state_fidelity(target, rho_q2)` usando `AerSimulator(method='density_matrix')` y `partial_trace` sobre `[0, 1]`."
            ),
            en=(
                "Implement `teleport_fidelity(theta: float, phi: float) -> float` preparing an arbitrary state "
                "$|\\psi(\\theta,\\phi)\\rangle = R_z(\\phi) R_y(\\theta)|0\\rangle$ on `q0`, creating a Bell pair on `(q1, q2)`, "
                "measuring `(q0, q1)` in the Bell basis, applying dynamic `if_test` corrections on `q2`, and returning "
                "`state_fidelity(target, rho_q2)` using `AerSimulator(method='density_matrix')` and `partial_trace(..., [0, 1])`."
            ),
        ),
        milestones=[
            BiText(
                es="Uso de feed-forward clásico dinámico Qiskit 2 (`qc.if_test(...)`) sobre registros de medida.",
                en="Dynamic classical feed-forward in Qiskit 2 (`qc.if_test(...)`) conditioned on measurement bits.",
            ),
            BiText(
                es="Extracción de matriz densidad de Bob mediante `partial_trace(dm, [0, 1])` y fidelidad > 0.9999 en múltiples ángulos.",
                en="Bob's density matrix extraction via `partial_trace(dm, [0, 1])` achieving > 0.9999 fidelity across angles.",
            ),
        ],
        hints=[
            BiText(
                es="Recuerda el orden de corrección tras medir `q0->c0` y `q1->c1`: aplica X en q2 si `c1==1` y Z en q2 si `c0==1`.",
                en="Order after measuring `q0->c0`, `q1->c1`: apply X on q2 when `c1==1` and Z on q2 when `c0==1`.",
            ),
            BiText(
                es="Llama a `qc.save_density_matrix()` al final y ejecuta `sim.run(qc, shots=32, seed_simulator=42)`.",
                en="Call `qc.save_density_matrix()` at the end and execute `sim.run(qc, shots=32, seed_simulator=42)`.",
            ),
        ],
        starter_code=(
            "import math\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector, partial_trace, state_fidelity\n"
            "from qiskit_aer import AerSimulator\n\n"
            "def teleport_fidelity(theta: float, phi: float) -> float:\n"
            "    # TODO: teleport Ry(theta)+Rz(phi)|0> from q0 to q2 using dynamic if_test\n"
            "    return 0.0\n"
        ),
        reference_solution=(
            "import math\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector, partial_trace, state_fidelity\n"
            "from qiskit_aer import AerSimulator\n\n"
            "def teleport_fidelity(theta: float, phi: float) -> float:\n"
            "    qc = QuantumCircuit(3, 2)\n"
            "    qc.ry(theta, 0)\n"
            "    qc.rz(phi, 0)\n"
            "    qc.h(1)\n"
            "    qc.cx(1, 2)\n"
            "    qc.cx(0, 1)\n"
            "    qc.h(0)\n"
            "    qc.measure(0, 0)\n"
            "    qc.measure(1, 1)\n"
            "    with qc.if_test((qc.clbits[1], 1)):\n"
            "        qc.x(2)\n"
            "    with qc.if_test((qc.clbits[0], 1)):\n"
            "        qc.z(2)\n"
            "    qc.save_density_matrix()\n"
            "    sim = AerSimulator(method='density_matrix')\n"
            "    dm = sim.run(qc, shots=32, seed_simulator=42).result().data(0)['density_matrix']\n"
            "    rho_bob = partial_trace(dm, [0, 1])\n"
            "    ref = QuantumCircuit(1)\n"
            "    ref.ry(theta, 0)\n"
            "    ref.rz(phi, 0)\n"
            "    return float(state_fidelity(Statevector.from_instruction(ref), rho_bob))\n"
        ),
        grader_script=(
            "import math\n"
            "angles = [(0.7, 1.1), (2.1, 0.4), (math.pi / 2, math.pi)]\n"
            "def _chk_fids():\n"
            "    return all(ns['teleport_fidelity'](th, ph) > 0.9999 for th, ph in angles)\n"
            "check('Fidelidad > 0.9999 en 3 estados arbitrarios de Bloch', 'Fidelity > 0.9999 across 3 arbitrary Bloch states', _chk_fids)\n"
        ),
    ),
    CodingChallenge(
        id="cap-chem-h2-dissociation",
        kind="capstone",
        track_id="spec-chemistry",
        lesson_id="chem-vqe-sqd",
        difficulty="advanced",
        estimated_minutes=50,
        title=BiText(
            es="Proyecto Química: Curva de Disociación de H₂ por VQE (Precisión Química)",
            en="Chemistry Project: H₂ Dissociation Curve via VQE (Chemical Accuracy)",
        ),
        prompt=BiText(
            es=(
                "Calcula la energía fundamental de $H_2$ en tres distancias de enlace $R \\in \\{0.50, 0.735, 1.50\\}\\text{ \\AA}$ usando "
                "el Hamiltoniano de 2 qubits reducido por paridad Bravyi–Kitaev (`II, ZI, IZ, ZZ, XX`): "
                "`H2_TABLE = {0.50: (0.0358, 0.5441, -0.5441, -0.0112, 0.1753), "
                "0.735: (-0.3325, 0.3979, -0.3979, -0.0113, 0.1809), "
                "1.50: (-0.5810, 0.1809, -0.1809, -0.0113, 0.2295)}` (incluye repulsión nuclear, energías en Hartree).\n"
                "Implementa `h2_bond_hamiltonian(R) -> SparsePauliOp` y `solve_h2_vqe(R) -> tuple[float, float]` devolviendo "
                "`(vqe_energy, exact_energy)` usando el ansatz de excitación doble en 1 parámetro `x(0) -> ry(theta, 1) -> cx(1, 0)` y búsqueda numérica en NumPy."
            ),
            en=(
                "Compute the $H_2$ ground-state energy at three bond lengths $R \\in \\{0.50, 0.735, 1.50\\}\\text{ \\AA}$ using "
                "the parity-tapered 2-qubit Bravyi-Kitaev Hamiltonian (`II, ZI, IZ, ZZ, XX`): "
                "`H2_TABLE = {0.50: (0.0358, 0.5441, -0.5441, -0.0112, 0.1753), "
                "0.735: (-0.3325, 0.3979, -0.3979, -0.0113, 0.1809), "
                "1.50: (-0.5810, 0.1809, -0.1809, -0.0113, 0.2295)}` (including nuclear repulsion, in Hartree).\n"
                "Implement `h2_bond_hamiltonian(R) -> SparsePauliOp` and `solve_h2_vqe(R) -> tuple[float, float]` returning "
                "`(vqe_energy, exact_energy)` with the 1-parameter double-excitation ansatz `x(0) -> ry(theta, 1) -> cx(1, 0)` and a pure-NumPy optimizer."
            ),
        ),
        milestones=[
            BiText(
                es="Construir SparsePauliOp exacto para cada distancia R y extraer energía exacta vía diagonalización.",
                en="Build exact SparsePauliOp per bond length R and compute exact energy via diagonalization.",
            ),
            BiText(
                es="Optimizar el ansatz UCCSD mínimo por debajo de precisión química (< 0.0016 Ha) en las 3 geometrías.",
                en="Optimize the minimal UCCSD ansatz within chemical accuracy (< 0.0016 Ha) at all 3 geometries.",
            ),
            BiText(
                es="Confirmar el mínimo de equilibrio físico en R = 0.735 Å (E(0.735) < E(0.50), E(1.50)).",
                en="Confirm the physical equilibrium minimum at R = 0.735 Å (E(0.735) < E(0.50), E(1.50)).",
            ),
        ],
        hints=[
            BiText(
                es="Un barrido grueso de 41 puntos en [-π, π] seguido de refinamiento de sección áurea o parabólico converge a < 1e-6 Ha sin SciPy.",
                en="A coarse 41-point sweep over [-π, π] followed by golden-section/local refinement converges to < 1e-6 Ha without SciPy.",
            ),
            BiText(
                es="Recuerda que en `H2_TABLE`, el estado Hartree-Fock en este orden de Pauli es |01⟩ (`qc.x(0)`).",
                en="Remember in `H2_TABLE`, the Hartree-Fock state in this Pauli ordering is |01⟩ (`qc.x(0)`).",
            ),
        ],
        starter_code=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
            "H2_TABLE = {\n"
            "    0.50: (0.0358, 0.5441, -0.5441, -0.0112, 0.1753),\n"
            "    0.735: (-0.3325, 0.3979, -0.3979, -0.0113, 0.1809),\n"
            "    1.50: (-0.5810, 0.1809, -0.1809, -0.0113, 0.2295),\n"
            "}\n\n"
            "def h2_bond_hamiltonian(bond_length: float) -> SparsePauliOp:\n"
            "    raise NotImplementedError\n\n"
            "def solve_h2_vqe(bond_length: float) -> tuple[float, float]:\n"
            "    return 0.0, -1.0\n"
        ),
        reference_solution=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
            "H2_TABLE = {\n"
            "    0.50: (0.0358, 0.5441, -0.5441, -0.0112, 0.1753),\n"
            "    0.735: (-0.3325, 0.3979, -0.3979, -0.0113, 0.1809),\n"
            "    1.50: (-0.5810, 0.1809, -0.1809, -0.0113, 0.2295),\n"
            "}\n\n"
            "def h2_bond_hamiltonian(bond_length: float) -> SparsePauliOp:\n"
            "    c0, c1, c2, c3, c4 = H2_TABLE[bond_length]\n"
            "    return SparsePauliOp.from_list([('II', c0), ('ZI', c1), ('IZ', c2), ('ZZ', c3), ('XX', c4)])\n\n"
            "def _vqe_eval(H: SparsePauliOp, theta: float) -> float:\n"
            "    qc = QuantumCircuit(2)\n"
            "    qc.x(0)\n"
            "    qc.ry(float(theta), 1)\n"
            "    qc.cx(1, 0)\n"
            "    return float(np.real(Statevector.from_instruction(qc).expectation_value(H)))\n\n"
            "def solve_h2_vqe(bond_length: float) -> tuple[float, float]:\n"
            "    H = h2_bond_hamiltonian(bond_length)\n"
            "    exact = float(np.linalg.eigvalsh(H.to_matrix())[0])\n"
            "    grid = np.linspace(-math.pi, math.pi, 41)\n"
            "    vals = [_vqe_eval(H, th) for th in grid]\n"
            "    best_idx = int(np.argmin(vals))\n"
            "    step = grid[1] - grid[0]\n"
            "    a, b = grid[best_idx] - step, grid[best_idx] + step\n"
            "    phi = (math.sqrt(5) - 1) / 2\n"
            "    for _ in range(30):\n"
            "        x1 = b - phi * (b - a)\n"
            "        x2 = a + phi * (b - a)\n"
            "        if _vqe_eval(H, x1) < _vqe_eval(H, x2):\n"
            "            b = x2\n"
            "        else:\n"
            "            a = x1\n"
            "    vqe_e = _vqe_eval(H, 0.5 * (a + b))\n"
            "    return vqe_e, exact\n"
        ),
        grader_script=(
            "def _chk_curve():\n"
            "    res = {r: ns['solve_h2_vqe'](r) for r in (0.50, 0.735, 1.50)}\n"
            "    acc = all(abs(vqe - ex) < 0.0016 for vqe, ex in res.values())\n"
            "    eq = res[0.735][0] < res[0.50][0] and res[0.735][0] < res[1.50][0]\n"
            "    return acc and eq\n"
            "check('Precisión química (< 1.6 mHa) y mínimo de equilibrio en R=0.735 Å', 'Chemical accuracy (< 1.6 mHa) and equilibrium minimum at R=0.735 Å', _chk_curve)\n"
        ),
    ),
    CodingChallenge(
        id="cap-qml-barren-plateaus",
        kind="capstone",
        track_id="spec-qml",
        lesson_id="qml-barren-qaoa",
        difficulty="advanced",
        estimated_minutes=45,
        title=BiText(
            es="Proyecto QML: Experimento de Escalado de Barren Plateaus",
            en="QML Project: Barren Plateaus Scaling Experiment",
        ),
        prompt=BiText(
            es=(
                "Demuestra numéricamente el colapso exponencial de la varianza del gradiente en un circuito variacional profundo "
                "con observable global $O = Z^{\\otimes n}$. Implementa:\n"
                "`gradient_variance(num_qubits: int, depth: int = 8, samples: int = 24, seed: int = 7) -> float`, "
                "usando un ansatz brickwork con `ry` y `rz` parametrizados en cada qubit seguidos de anillo `cz`, calculando "
                "$\\partial\\langle Z^{\\otimes n}\\rangle / \\partial\\theta_0$ mediante la regla de parameter-shift exacta "
                "sobre muestras aleatorias en $[-\\pi, \\pi]$ y devolviendo `float(np.var(grads))`."
            ),
            en=(
                "Numerically demonstrate exponential gradient variance collapse on a deep variational ansatz with global observable "
                "$O = Z^{\\otimes n}$. Implement:\n"
                "`gradient_variance(num_qubits: int, depth: int = 8, samples: int = 24, seed: int = 7) -> float`, "
                "using a brickwork ansatz with parameterized `ry` and `rz` per qubit followed by a `cz` ring, evaluating "
                "$\\partial\\langle Z^{\\otimes n}\\rangle / \\partial\\theta_0$ via the exact parameter-shift rule across random samples "
                "in $[-\\pi, \\pi]$ and returning `float(np.var(grads))`."
            ),
        ),
        milestones=[
            BiText(
                es="Implementar parameter-shift rule exacta para θ0 con shift ±π/2 y factor 0.5.",
                en="Implement exact parameter-shift rule on θ0 with ±π/2 shift and 0.5 factor.",
            ),
            BiText(
                es="Confirmar colapso fuerte: var(n=5) < var(n=2) * 0.25 a profundidad depth=8.",
                en="Confirm sharp collapse: var(n=5) < var(n=2) * 0.25 at depth=8.",
            ),
        ],
        hints=[
            BiText(
                es="Usa `np.random.default_rng(seed)` (NO importes `random`, está bloqueado en el sandbox AST).",
                en="Use `np.random.default_rng(seed)` (do NOT import `random`; it is blocked by the AST sandbox).",
            ),
            BiText(
                es="Incluye `rz` después de `ry` en cada capa y `cz(n-1, 0)` para cerrar el anillo cuando `n > 2` y alcanzar buena mezclabilidad de 2-diseño.",
                en="Include `rz` after `ry` per layer plus `cz(n-1, 0)` to close the ring when `n > 2` for 2-design scrambling.",
            ),
        ],
        starter_code=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
            "def gradient_variance(num_qubits: int, depth: int = 8, samples: int = 24, seed: int = 7) -> float:\n"
            "    return 0.0\n"
        ),
        reference_solution=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
            "def gradient_variance(num_qubits: int, depth: int = 8, samples: int = 24, seed: int = 7) -> float:\n"
            "    rng = np.random.default_rng(seed)\n"
            "    obs = SparsePauliOp('Z' * num_qubits)\n"
            "    def _expval(th: np.ndarray) -> float:\n"
            "        qc = QuantumCircuit(num_qubits)\n"
            "        idx = 0\n"
            "        for _ in range(depth):\n"
            "            for q in range(num_qubits):\n"
            "                qc.ry(float(th[idx]), q); idx += 1\n"
            "                qc.rz(float(th[idx]), q); idx += 1\n"
            "            for q in range(num_qubits - 1):\n"
            "                qc.cz(q, q + 1)\n"
            "            if num_qubits > 2:\n"
            "                qc.cz(num_qubits - 1, 0)\n"
            "        return float(np.real(Statevector.from_instruction(qc).expectation_value(obs)))\n"
            "    grads = []\n"
            "    for _ in range(samples):\n"
            "        th = rng.uniform(-math.pi, math.pi, size=2 * depth * num_qubits)\n"
            "        th_p = th.copy(); th_p[0] += math.pi / 2\n"
            "        th_m = th.copy(); th_m[0] -= math.pi / 2\n"
            "        grads.append(0.5 * (_expval(th_p) - _expval(th_m)))\n"
            "    return float(np.var(grads))\n"
        ),
        grader_script=(
            "def _chk_bp():\n"
            "    v2 = ns['gradient_variance'](2, 8, 24, 7)\n"
            "    v5 = ns['gradient_variance'](5, 8, 24, 7)\n"
            "    return v2 > 0.02 and v5 > 0.0 and v5 < v2 * 0.25\n"
            "check('Colapso exponencial de varianza n=5 vs n=2 (< 0.25x)', 'Exponential variance collapse n=5 vs n=2 (< 0.25x)', _chk_bp)\n"
        ),
    ),
    CodingChallenge(
        id="cap-qec-steane-713",
        kind="capstone",
        track_id="spec-qec",
        lesson_id="qec-stabilizers-basics",
        difficulty="advanced",
        estimated_minutes=50,
        title=BiText(
            es="Proyecto QEC: Código CSS de Steane [[7,1,3]] y Decodificador de Síndrome",
            en="QEC Project: Steane [[7,1,3]] CSS Code & Syndrome Decoder",
        ),
        prompt=BiText(
            es=(
                "Construye el código de Steane $[[7,1,3]]$ a partir del código clásico auto-dual de Hamming $[7,4,3]$. Implementa:\n"
                "1) `steane_parity_matrix() -> np.ndarray` devolviendo la matriz $H$ binaria `(3, 7)` cuyas columnas `j=0..6` son la representación "
                "binaria de `j+1` en orden MSB->LSB (es decir, fila 0 peso 4 `[0,0,0,1,1,1,1]`, fila 1 `[0,1,1,0,0,1,1]`, fila 2 `[1,0,1,0,1,0,1]`).\n"
                "2) `steane_logical_zero() -> np.ndarray` devolviendo el statevector $|0_L\\rangle$ de dimensión $2^7 = 128$ (superposición uniforme de "
                "las 8 palabras en el espacio fila de $H$, todas de peso par).\n"
                "3) `decode_single_x_error(syndrome) -> int` que convierta un síndrome de 3 bits `H @ err % 2` al índice de qubit `0..6` (o `-1` si `syndrome` es cero)."
            ),
            en=(
                "Construct the $[[7,1,3]]$ Steane CSS code from the classical self-dual $[7,4,3]$ Hamming code. Implement:\n"
                "1) `steane_parity_matrix() -> np.ndarray` returning the `(3, 7)` binary matrix $H$ whose columns `j=0..6` are the binary "
                "representation of `j+1` (row 0 `[0,0,0,1,1,1,1]`, row 1 `[0,1,1,0,0,1,1]`, row 2 `[1,0,1,0,1,0,1]`).\n"
                "2) `steane_logical_zero() -> np.ndarray` returning the 128-element statevector $|0_L\\rangle$ (uniform superposition of the "
                "8 even-weight words in the row space of $H$).\n"
                "3) `decode_single_x_error(syndrome) -> int` mapping a 3-bit Z-syndrome `H @ err % 2` to error qubit index `0..6` (or `-1` if all zero)."
            ),
        ),
        milestones=[
            BiText(
                es="Verificar ortogonalidad auto-dual CSS (H @ H.T mod 2 == 0) y rango 3.",
                en="Verify CSS self-dual orthogonality (H @ H.T mod 2 == 0) and rank 3.",
            ),
            BiText(
                es="Generar |0_L⟩ con 8 amplitudes iguales a 1/√8 en el código dual de Hamming.",
                en="Generate |0_L⟩ with 8 equal 1/√8 amplitudes in the Hamming dual code.",
            ),
            BiText(
                es="Decodificar sin ambigüedad cualquiera de los 7 errores X simples + ausencia de error.",
                en="Unambiguously decode all 7 single-qubit X errors plus the zero-syndrome case.",
            ),
        ],
        hints=[
            BiText(
                es="Cada combinación binaria `(a, b, c) ∈ {0,1}³` produce una palabra `w = (a*H[0] + b*H[1] + c*H[2]) % 2` cuyo índice computacional es `sum(w[k] << (6-k))`.",
                en="Each binary combination `(a, b, c) ∈ {0,1}³` yields codeword `w = (a*H[0] + b*H[1] + c*H[2]) % 2` at computational index `sum(w[k] << (6-k))`.",
            ),
            BiText(
                es="Como la columna `j` codifica `j+1` en binario `[s0, s1, s2]`, el índice de error es simplemente `4*s[0] + 2*s[1] + s[2] - 1`.",
                en="Because column `j` encodes `j+1` in binary `[s0, s1, s2]`, the error qubit index is simply `4*s[0] + 2*s[1] + s[2] - 1`.",
            ),
        ],
        starter_code=(
            "import math, numpy as np\n\n"
            "def steane_parity_matrix() -> np.ndarray:\n"
            "    return np.zeros((3, 7), dtype=int)\n\n"
            "def steane_logical_zero() -> np.ndarray:\n"
            "    return np.zeros(128, dtype=complex)\n\n"
            "def decode_single_x_error(syndrome) -> int:\n"
            "    return -1\n"
        ),
        reference_solution=(
            "import math, numpy as np\n\n"
            "def steane_parity_matrix() -> np.ndarray:\n"
            "    return np.array([\n"
            "        [0, 0, 0, 1, 1, 1, 1],\n"
            "        [0, 1, 1, 0, 0, 1, 1],\n"
            "        [1, 0, 1, 0, 1, 0, 1],\n"
            "    ], dtype=int)\n\n"
            "def steane_logical_zero() -> np.ndarray:\n"
            "    H = steane_parity_matrix()\n"
            "    sv = np.zeros(128, dtype=complex)\n"
            "    amp = 1.0 / math.sqrt(8)\n"
            "    for mask in range(8):\n"
            "        coeffs = np.array([(mask >> 2) & 1, (mask >> 1) & 1, mask & 1], dtype=int)\n"
            "        word = (coeffs @ H) % 2\n"
            "        idx = 0\n"
            "        for bit in word:\n"
            "            idx = (idx << 1) | int(bit)\n"
            "        sv[idx] = amp\n"
            "    return sv\n\n"
            "def decode_single_x_error(syndrome) -> int:\n"
            "    s = [int(x) & 1 for x in syndrome]\n"
            "    val = 4 * s[0] + 2 * s[1] + s[2]\n"
            "    return val - 1 if val > 0 else -1\n"
        ),
        grader_script=(
            "import math, numpy as np\n"
            "def _chk_H():\n"
            "    H = ns['steane_parity_matrix']()\n"
            "    return H.shape == (3, 7) and bool(np.all((H @ H.T) % 2 == 0)) and bool(np.all(H.sum(axis=1) == 4))\n"
            "def _chk_zeroL():\n"
            "    H = ns['steane_parity_matrix']()\n"
            "    sv = ns['steane_logical_zero']()\n"
            "    if sv.shape != (128,) or abs(np.linalg.norm(sv) - 1.0) > 1e-8:\n"
            "        return False\n"
            "    nz = np.where(np.abs(sv) > 1e-6)[0]\n"
            "    if len(nz) != 8:\n"
            "        return False\n"
            "    for idx in nz:\n"
            "        bits = np.array([(idx >> (6 - k)) & 1 for k in range(7)], dtype=int)\n"
            "        if int(bits.sum()) % 2 != 0 or not np.all((H @ bits) % 2 == 0):\n"
            "            return False\n"
            "    return True\n"
            "def _chk_dec():\n"
            "    H = ns['steane_parity_matrix']()\n"
            "    if ns['decode_single_x_error']([0, 0, 0]) != -1:\n"
            "        return False\n"
            "    for q in range(7):\n"
            "        err = np.zeros(7, dtype=int); err[q] = 1\n"
            "        syn = (H @ err) % 2\n"
            "        if ns['decode_single_x_error'](syn) != q:\n"
            "            return False\n"
            "    return True\n"
            "check('Matriz paridad auto-dual CSS H@H.T ≡ 0 (mod 2)', 'Self-dual CSS parity matrix H@H.T ≡ 0 (mod 2)', _chk_H)\n"
            "check('Estado lógico |0_L⟩ (8 palabras en código dual, peso par)', 'Logical |0_L⟩ state (8 even-weight dual codewords)', _chk_zeroL)\n"
            "check('Decodificación sin error en los 7 qubits individuales', 'Exact single-qubit X decoding across all 7 qubits', _chk_dec)\n"
        ),
    ),
    CodingChallenge(
        id="cap-crypto-lwe-e91",
        kind="capstone",
        track_id="spec-crypto",
        lesson_id="crypto-nist-pqc-networks",
        difficulty="advanced",
        estimated_minutes=45,
        title=BiText(
            es="Proyecto Cripto: Esquema Post-Cuántico LWE + Testigo E91",
            en="Crypto Project: Post-Quantum LWE Cryptosystem + E91 Witness",
        ),
        prompt=BiText(
            es=(
                "Combina criptografía post-cuántica basada en retículos con distribución cuántica de claves por entrelazamiento:\n"
                "1) `lwe_roundtrip(bit: int, seed: int = 11) -> int`: implementa cifrado de clave pública tipo Regev sobre $\\mathbb{Z}_{q}$ (`q = 97`, "
                "dimensión secreta `n = 4`, `m = 12` muestras) generando `A`, secreto `s` y error pequeño `e ∈ {-1, 0, 1}` con `np.random.default_rng(seed)`, "
                "cifrando `bit ∈ {0, 1}` mediante un vector binario disperso `r` (`≤ 4` unos para que el ruido `|r·e| ≤ 4 < q/4`), y descifrando correctamente.\n"
                "2) `e91_singlet_chsh() -> float`: prepara el singlete $|\\Psi^-\\rangle = (|01\\rangle - |10\\rangle)/\\sqrt{2}$ en Qiskit y devuelve $|S|$ "
                "en los ángulos óptimos de Ekert91 (`a0=0, a1=π/2` en el plano XZ y `b0=π/4, b1=-π/4` para Bob -> $|S| \\approx 2\\sqrt{2}$)."
            ),
            en=(
                "Combine lattice-based post-quantum cryptography with entanglement-based quantum key distribution:\n"
                "1) `lwe_roundtrip(bit: int, seed: int = 11) -> int`: implement Regev public-key encryption over $\\mathbb{Z}_{q}$ (`q = 97`, "
                "`n = 4`, `m = 12` samples) generating `A`, secret `s`, and small bounded error `e ∈ {-1, 0, 1}` via `np.random.default_rng(seed)`, "
                "encrypting `bit ∈ {0, 1}` with a sparse binary `r` (`≤ 4` ones so `|r·e| ≤ 4 < q/4`), and decrypting faithfully.\n"
                "2) `e91_singlet_chsh() -> float`: prepare the singlet $|\\Psi^-\\rangle = (|01\\rangle - |10\\rangle)/\\sqrt{2}$ in Qiskit and return $|S|$ "
                "at Ekert91 optimal angles (`a0=0, a1=π/2` vs `b0=π/4, b1=-π/4` -> $|S| \\approx 2\\sqrt{2}$)."
            ),
        ),
        milestones=[
            BiText(
                es="Generación de clave LWE (A, b = As + e mod q), cifrado (u, v) con margen de ruido < q/4 y descifrado sin fallos.",
                en="LWE keygen (A, b = As + e mod q), encryption (u, v) with noise margin < q/4, and lossless decryption.",
            ),
            BiText(
                es="Estado singlete |Ψ⁻⟩ alcanzando testigo E91 |S| ≈ 2√2.",
                en="Singlet state |Ψ⁻⟩ reaching E91 CHSH witness |S| ≈ 2√2.",
            ),
        ],
        hints=[
            BiText(
                es="Para descifrar `m = (v - u @ s) % q`, mide la distancia modular al cero: `d = min(m, q - m)`; devuelve `1` si `d > q // 4` si no `0`.",
                en="To decrypt `m = (v - u @ s) % q`, compute distance to 0 mod q: `d = min(m, q - m)`; return `1` if `d > q // 4` else `0`.",
            ),
            BiText(
                es="Para preparar |Ψ⁻⟩ en Qiskit: aplica `x(0), x(1), h(0), cx(0, 1)` (el Z+X inicial da (|01⟩ - |10⟩)/√2).",
                en="To prepare |Ψ⁻⟩ in Qiskit: apply `x(0), x(1), h(0), cx(0, 1)`.",
            ),
        ],
        starter_code=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
            "def lwe_roundtrip(bit: int, seed: int = 11) -> int:\n"
            "    return -1\n\n"
            "def e91_singlet_chsh() -> float:\n"
            "    return 0.0\n"
        ),
        reference_solution=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
            "def lwe_roundtrip(bit: int, seed: int = 11) -> int:\n"
            "    q, n, m = 97, 4, 12\n"
            "    rng = np.random.default_rng(seed)\n"
            "    A = rng.integers(0, q, size=(m, n))\n"
            "    s = rng.integers(0, q, size=n)\n"
            "    e = rng.integers(-1, 2, size=m)\n"
            "    b = (A @ s + e) % q\n"
            "    r = np.zeros(m, dtype=int)\n"
            "    r[rng.choice(m, size=3, replace=False)] = 1\n"
            "    u = (r @ A) % q\n"
            "    v = int((r @ b + int(bit) * (q // 2)) % q)\n"
            "    diff = int((v - u @ s) % q)\n"
            "    dist = min(diff, q - diff)\n"
            "    return 1 if dist > q // 4 else 0\n\n"
            "def e91_singlet_chsh() -> float:\n"
            "    qc = QuantumCircuit(2)\n"
            "    qc.x(0); qc.x(1)\n"
            "    qc.h(0); qc.cx(0, 1)\n"
            "    sv = Statevector.from_instruction(qc)\n"
            "    Z, X = SparsePauliOp('Z'), SparsePauliOp('X')\n"
            "    W = (Z + X) / math.sqrt(2)\n"
            "    V = (Z - X) / math.sqrt(2)\n"
            "    val = (sv.expectation_value(Z ^ W) + sv.expectation_value(Z ^ V) +\n"
            "           sv.expectation_value(X ^ W) - sv.expectation_value(X ^ V))\n"
            "    return float(abs(np.real(val)))\n"
        ),
        grader_script=(
            "import math\n"
            "def _chk_lwe():\n"
            "    return all(ns['lwe_roundtrip'](b, s) == b for b in (0, 1) for s in (11, 23, 47))\n"
            "def _chk_e91():\n"
            "    return abs(ns['e91_singlet_chsh']() - 2 * math.sqrt(2)) < 0.05\n"
            "check('Cifrado y descifrado exacto LWE mod 97 para bits 0 y 1', 'Lossless LWE mod 97 roundtrip for bits 0 and 1', _chk_lwe)\n"
            "check('Violación E91 sobre singlete |Ψ⁻⟩ (|S| ≈ 2√2)', 'E91 CHSH violation on singlet |Ψ⁻⟩ (|S| ≈ 2√2)', _chk_e91)\n"
        ),
    ),
    CodingChallenge(
        id="cap-chem-trotter-scaling",
        kind="capstone",
        track_id="spec-chemistry",
        lesson_id="chem-trotter-qubitization",
        difficulty="advanced",
        estimated_minutes=45,
        title=BiText(
            es="Proyecto Química: Orden de Trotter-Suzuki 1° vs. 2° (Strang)",
            en="Chemistry Project: 1st- vs. 2nd-Order Strang Trotter Error Scaling",
        ),
        prompt=BiText(
            es=(
                "Para el Hamiltoniano de 2 qubits no conmutativo $H = H_A + H_B$ con $H_A = Z_1 Z_0 + 0.5\\, I Z_0 + 0.4\\, Z_1 I$ y "
                "$H_B = X_1 X_0 + 0.3\\, I X_0$, compara el operador exacto $U_{\\text{exact}} = e^{-iHt}$ (diagonalizando $H$ con "
                "`np.linalg.eigh`) frente a fórmulas producto de orden 1 y orden 2 (Strang):\n"
                "- 1er orden: $(e^{-iH_A\\Delta t} e^{-iH_B\\Delta t})^r$\n"
                "- 2do orden: $(e^{-iH_A\\Delta t/2} e^{-iH_B\\Delta t} e^{-iH_A\\Delta t/2})^r$\n"
                "Implementa `first_order_trotter_error(t: float, steps: int) -> float` y "
                "`second_order_trotter_error(t: float, steps: int) -> float` devolviendo el error en norma espectral $\\|U_{\\text{approx}} - U_{\\text{exact}}\\|_2$."
            ),
            en=(
                "For the non-commuting 2-qubit Hamiltonian $H = H_A + H_B$ with $H_A = Z_1 Z_0 + 0.5\\, I Z_0 + 0.4\\, Z_1 I$ and "
                "$H_B = X_1 X_0 + 0.3\\, I X_0$, compare the exact evolution $U_{\\text{exact}} = e^{-iHt}$ (diagonalizing $H$ via "
                "`np.linalg.eigh`) against 1st-order Lie and 2nd-order Strang product formulas:\n"
                "- 1st order: $(e^{-iH_A\\Delta t} e^{-iH_B\\Delta t})^r$\n"
                "- 2nd order: $(e^{-iH_A\\Delta t/2} e^{-iH_B\\Delta t} e^{-iH_A\\Delta t/2})^r$\n"
                "Implement `first_order_trotter_error(t: float, steps: int) -> float` and "
                "`second_order_trotter_error(t: float, steps: int) -> float` returning the spectral-norm error $\\|U_{\\text{approx}} - U_{\\text{exact}}\\|_2$."
            ),
        ),
        milestones=[
            BiText(
                es="Exponencial matricial exacta de operadores hermíticos en NumPy puro mediante eigh.",
                en="Exact Hermitian matrix exponential in pure NumPy via eigh.",
            ),
            BiText(
                es="Verificar supremacía de Strang (error 2do orden < 0.5x error 1er orden a t=0.8, steps=2) y escalado ~O(1/steps²).",
                en="Verify Strang supremacy (2nd-order error < 0.5x 1st-order at t=0.8, steps=2) and ~O(1/steps²) scaling.",
            ),
        ],
        hints=[
            BiText(
                es="Si `w, V = np.linalg.eigh(M)`, entonces `exp(-i * M * dt) = V @ np.diag(np.exp(-1j * w * dt)) @ V.conj().T`.",
                en="Given `w, V = np.linalg.eigh(M)`, `exp(-i * M * dt) = V @ np.diag(np.exp(-1j * w * dt)) @ V.conj().T`.",
            ),
            BiText(
                es="Usa `float(np.linalg.norm(U_approx - U_exact, ord=2))` y `np.linalg.matrix_power(step_op, steps)`.",
                en="Use `float(np.linalg.norm(U_approx - U_exact, ord=2))` and `np.linalg.matrix_power(step_op, steps)`.",
            ),
        ],
        starter_code=(
            "import numpy as np\n"
            "from qiskit.quantum_info import SparsePauliOp\n\n"
            "def first_order_trotter_error(t: float, steps: int) -> float:\n"
            "    return 1.0\n\n"
            "def second_order_trotter_error(t: float, steps: int) -> float:\n"
            "    return 1.0\n"
        ),
        reference_solution=(
            "import numpy as np\n"
            "from qiskit.quantum_info import SparsePauliOp\n\n"
            "def _matrices():\n"
            "    HA = SparsePauliOp.from_list([('ZZ', 1.0), ('IZ', 0.5), ('ZI', 0.4)]).to_matrix()\n"
            "    HB = SparsePauliOp.from_list([('XX', 1.0), ('IX', 0.3)]).to_matrix()\n"
            "    return HA, HB\n\n"
            "def _expm_h(M: np.ndarray, dt: float) -> np.ndarray:\n"
            "    w, V = np.linalg.eigh(M)\n"
            "    return (V * np.exp(-1j * w * dt)) @ V.conj().T\n\n"
            "def first_order_trotter_error(t: float, steps: int) -> float:\n"
            "    HA, HB = _matrices()\n"
            "    dt = t / steps\n"
            "    U_step = _expm_h(HA, dt) @ _expm_h(HB, dt)\n"
            "    U_approx = np.linalg.matrix_power(U_step, steps)\n"
            "    U_exact = _expm_h(HA + HB, t)\n"
            "    return float(np.linalg.norm(U_approx - U_exact, ord=2))\n\n"
            "def second_order_trotter_error(t: float, steps: int) -> float:\n"
            "    HA, HB = _matrices()\n"
            "    dt = t / steps\n"
            "    UA2 = _expm_h(HA, dt / 2.0)\n"
            "    U_step = UA2 @ _expm_h(HB, dt) @ UA2\n"
            "    U_approx = np.linalg.matrix_power(U_step, steps)\n"
            "    U_exact = _expm_h(HA + HB, t)\n"
            "    return float(np.linalg.norm(U_approx - U_exact, ord=2))\n"
        ),
        grader_script=(
            "def _chk_trotter():\n"
            "    e1_2 = ns['first_order_trotter_error'](0.8, 2)\n"
            "    e2_2 = ns['second_order_trotter_error'](0.8, 2)\n"
            "    e1_4 = ns['first_order_trotter_error'](0.8, 4)\n"
            "    e2_4 = ns['second_order_trotter_error'](0.8, 4)\n"
            "    return (e2_2 < e1_2 * 0.5) and (e1_4 < e1_2 * 0.6) and (e2_4 < e2_2 * 0.3)\n"
            "check('Supremacía Strang y escalado O(1/steps^2)', 'Strang supremacy and O(1/steps^2) scaling', _chk_trotter)\n"
        ),
    ),
    CodingChallenge(
        id="cap-qec-stim-threshold",
        kind="capstone",
        track_id="spec-qec",
        lesson_id="qec-qldpc-frontier",
        difficulty="frontier",
        estimated_minutes=55,
        title=BiText(
            es="Proyecto QEC Frontera: Cruce de Umbral d=3 vs. d=5 con Stim + PyMatching",
            en="Frontier QEC Project: d=3 vs. d=5 Threshold Crossing via Stim + PyMatching",
        ),
        prompt=BiText(
            es=(
                "Demuestra cuantitativamente el Teorema del Umbral en ruido completo de circuito usando **Stim** y **PyMatching**. "
                "Implementa `stim_threshold_experiment(noise_low: float = 0.003, noise_high: float = 0.015, shots: int = 2000, seed: int = 7) -> dict` "
                "evaluando `d=3` y `d=5` (`surface_code:rotated_memory_z`, `rounds=d`) en ambos regímenes de ruido físico y devolviendo "
                "`{'below': {'d3': ..., 'd5': ...}, 'above': {'d3': ..., 'd5': ...}}`."
            ),
            en=(
                "Quantitatively demonstrate the QEC Threshold Theorem under full circuit-level noise using **Stim** and **PyMatching**. "
                "Implement `stim_threshold_experiment(noise_low: float = 0.003, noise_high: float = 0.015, shots: int = 2000, seed: int = 7) -> dict` "
                "evaluating `d=3` and `d=5` (`surface_code:rotated_memory_z`, `rounds=d`) across both physical noise regimes and returning "
                "`{'below': {'d3': ..., 'd5': ...}, 'above': {'d3': ..., 'd5': ...}}`."
            ),
        ),
        milestones=[
            BiText(
                es="Por debajo del umbral (p=0.003), escalar d=3 → d=5 suprime drásticamente el error lógico (P_L(5) < P_L(3)).",
                en="Below threshold (p=0.003), scaling d=3 → d=5 suppresses logical errors (P_L(5) < P_L(3)).",
            ),
            BiText(
                es="Por encima del umbral (p=0.015), añadir qubits empeora el rendimiento (P_L(5) > P_L(3) > 10%).",
                en="Above threshold (p=0.015), scaling code size degrades performance (P_L(5) > P_L(3) and P_L(5) > 10%).",
            ),
        ],
        hints=[
            BiText(
                es="Define una función auxiliar `_eval_logical_rate(distance, p, shots, seed)` con los cuatro parámetros de ruido iguales a `p` en `stim.Circuit.generated`.",
                en="Write a helper `_eval_logical_rate(distance, p, shots, seed)` setting all four circuit-level noise parameters to `p` in `stim.Circuit.generated`.",
            ),
            BiText(
                es="Usa `matcher = pymatching.Matching.from_detector_error_model(c.detector_error_model(decompose_errors=True))` y compara `matcher.decode_batch(dets)` contra `obs`.",
                en="Create `matcher = pymatching.Matching.from_detector_error_model(c.detector_error_model(decompose_errors=True))` and compare `matcher.decode_batch(dets)` against `obs`.",
            ),
        ],
        starter_code=(
            "import numpy as np\n"
            "import stim\n"
            "import pymatching\n\n"
            "def stim_threshold_experiment(noise_low: float = 0.003, noise_high: float = 0.015, shots: int = 2000, seed: int = 7) -> dict:\n"
            "    return {'below': {'d3': 1.0, 'd5': 1.0}, 'above': {'d3': 0.0, 'd5': 0.0}}\n"
        ),
        reference_solution=(
            "import numpy as np\n"
            "import stim\n"
            "import pymatching\n\n"
            "def _eval_logical_rate(distance: int, p: float, shots: int, seed: int) -> float:\n"
            "    c = stim.Circuit.generated(\n"
            "        'surface_code:rotated_memory_z',\n"
            "        rounds=distance,\n"
            "        distance=distance,\n"
            "        after_clifford_depolarization=p,\n"
            "        after_reset_flip_probability=p,\n"
            "        before_measure_flip_probability=p,\n"
            "        before_round_data_depolarization=p,\n"
            "    )\n"
            "    dem = c.detector_error_model(decompose_errors=True)\n"
            "    matcher = pymatching.Matching.from_detector_error_model(dem)\n"
            "    dets, obs = c.compile_detector_sampler(seed=seed).sample(shots=shots, separate_observables=True)\n"
            "    preds = matcher.decode_batch(dets)\n"
            "    return float(np.mean(np.any(preds != obs, axis=1)))\n\n"
            "def stim_threshold_experiment(noise_low: float = 0.003, noise_high: float = 0.015, shots: int = 2000, seed: int = 7) -> dict:\n"
            "    return {\n"
            "        'below': {\n"
            "            'd3': _eval_logical_rate(3, noise_low, shots, seed),\n"
            "            'd5': _eval_logical_rate(5, noise_low, shots, seed),\n"
            "        },\n"
            "        'above': {\n"
            "            'd3': _eval_logical_rate(3, noise_high, shots, seed),\n"
            "            'd5': _eval_logical_rate(5, noise_high, shots, seed),\n"
            "        },\n"
            "    }\n"
        ),
        grader_script=(
            "res = ns['stim_threshold_experiment'](0.003, 0.015, 2000, 7)\n"
            "below, above = res['below'], res['above']\n"
            "check('Supresión exponencial bajo umbral (d5 < d3 a p=0.003)', 'Below-threshold exponential suppression (d5 < d3 at p=0.003)', lambda: below['d3'] > 0.002 and below['d5'] < below['d3'])\n"
            "check('Degradación sobre umbral (d5 > d3 > 10% a p=0.015)', 'Above-threshold degradation (d5 > d3 and d5 > 10% at p=0.015)', lambda: above['d5'] > above['d3'] and above['d5'] > 0.10)\n"
        ),
    ),
]
