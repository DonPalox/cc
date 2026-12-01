"""17 additional autograded coding exercises covering 100% of curriculum lessons (29 total exercises)."""

from __future__ import annotations

from app.curriculum.schema import BiText
from app.practice.schema import CodingChallenge

EXTENDED_EXERCISES: list[CodingChallenge] = [
    # -------------------------------------------------------------------------
    # 9 EXERCISES CLOSING ALL REMAINING CURRICULUM LESSON GAPS (28/28 COVERED)
    # -------------------------------------------------------------------------
    CodingChallenge(
        id="ex-phase0-tensor-separability",
        kind="exercise",
        track_id="core-math",
        lesson_id="math-tensor-products",
        difficulty="beginner",
        estimated_minutes=12,
        title=BiText(
            es="Ejercicio 13 · Producto Tensorial |+⟩⊗|1⟩ y Test de Separabilidad",
            en="Exercise 13 · Tensor Product |+⟩⊗|1⟩ & Separability Test",
        ),
        prompt=BiText(
            es="Implementa: (1) `plus_tensor_one()` devolviendo el vector normalizado $|+\\rangle \\otimes |1\\rangle \\in \\mathbb{C}^4$; y (2) `is_separable(psi)` que reciba un estado normalizado de 2 qubits `psi = [c00, c01, c10, c11]` y devuelva `True` si $|c_{00}c_{11} - c_{01}c_{10}| < 10^{-6}$ (separable) o `False` (entrelazado).",
            en="Implement: (1) `plus_tensor_one()` returning $|+\\rangle \\otimes |1\\rangle \\in \\mathbb{C}^4$; and (2) `is_separable(psi)` returning Python `bool` checking $|c_{00}c_{11} - c_{01}c_{10}| < 10^{-6}$ on a normalized 2-qubit statevector.",
        ),
        milestones=[
            BiText(es="Calcular |+⟩⊗|1⟩ usando np.kron", en="Compute |+⟩⊗|1⟩ via np.kron"),
            BiText(es="Detectar exactamente estados separables vs. entrelazados vía c00*c11 − c01*c10", en="Distinguish separable vs. entangled states via c00*c11 − c01*c10"),
        ],
        hints=[
            BiText(es="Para `|+⟩ = [1, 1]/sqrt(2)` y `|1⟩ = [0, 1]`, `np.kron` devuelve `[0, 1/sqrt(2), 0, 1/sqrt(2)]`.", en="With `|+⟩ = [1, 1]/sqrt(2)` and `|1⟩ = [0, 1]`, `np.kron` gives `[0, 1/sqrt(2), 0, 1/sqrt(2)]`."),
            BiText(es="Usa `bool(abs(c[0]*c[3] - c[1]*c[2]) < 1e-6)`.", en="Return `bool(abs(c[0]*c[3] - c[1]*c[2]) < 1e-6)`."),
        ],
        starter_code=(
            "import numpy as np\n\n"
            "def plus_tensor_one():\n"
            "    # TODO: return |+> kron |1>\n"
            "    return np.zeros(4, dtype=complex)\n\n"
            "def is_separable(psi) -> bool:\n"
            "    # TODO: return True iff c00*c11 == c01*c10\n"
            "    return False\n"
        ),
        reference_solution=(
            "import numpy as np\n\n"
            "def plus_tensor_one():\n"
            "    plus = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)\n"
            "    one = np.array([0.0, 1.0], dtype=complex)\n"
            "    return np.kron(plus, one)\n\n"
            "def is_separable(psi) -> bool:\n"
            "    c = np.asarray(psi, dtype=complex)\n"
            "    return bool(abs(c[0] * c[3] - c[1] * c[2]) < 1e-6)\n"
        ),
        grader_script=(
            "import numpy as np\n"
            "fn_t = ns.get('plus_tensor_one'); fn_s = ns.get('is_separable')\n"
            "exp = np.array([0, 1, 0, 1], dtype=complex) / np.sqrt(2)\n"
            "check('|+⟩⊗|1⟩ exacto', '|+⟩⊗|1⟩ exact vector', lambda: np.allclose(fn_t(), exp, atol=1e-6))\n"
            "bell = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)\n"
            "plus_plus = np.ones(4, dtype=complex) / 2.0\n"
            "check('Detecta |++⟩ separable y Bell entrelazado', 'Identifies |++⟩ separable and Bell entangled', lambda: fn_s(exp) is True and fn_s(plus_plus) is True and fn_s(bell) is False)\n"
        ),
    ),
    CodingChallenge(
        id="ex-phase0-toffoli-born",
        kind="exercise",
        track_id="core-math",
        lesson_id="math-prob-complexity",
        difficulty="beginner",
        estimated_minutes=12,
        title=BiText(
            es="Ejercicio 14 · Compuerta Reversible AND con Toffoli y Regla de Born",
            en="Exercise 14 · Reversible Toffoli AND Gate & Born Rule Probabilities",
        ),
        prompt=BiText(
            es="Implementa: (1) `reversible_and_truth_table()` creando un circuito Qiskit `ccx(0, 1, 2)` sobre las 4 entradas $(a, b) \\in \\{0, 1\\}^2$ (ancilla `q2=0`) y devolviendo un dict `{(a, b): int(bit_q2)}`; y (2) `born_probs(state_vec)` normalizando cualquier vector complejo 1D y devolviendo el array de probabilidades de Born $|\\alpha_k|^2$.",
            en="Implement: (1) `reversible_and_truth_table()` applying Qiskit `ccx(0, 1, 2)` across all 4 inputs $(a, b) \\in \\{0,1\\}^2$ with ancilla `q2=0` and returning dict `{(a, b): int(bit_q2)}`; and (2) `born_probs(state_vec)` returning normalized Born probabilities $|\\alpha_k|^2$.",
        ),
        milestones=[
            BiText(es="Implementar AND clásico reversible mediante Toffoli (ccx)", en="Realize reversible classical AND via Toffoli (ccx)"),
            BiText(es="Normalizar vector arbitrario y evaluar probabilidades de Born", en="Normalize arbitrary complex vector and return Born probabilities"),
        ],
        hints=[
            BiText(es="En bitstrings de Qiskit (`q2 q1 q0`), `q2` está en el índice `0` (`int(bitstring[0])`).", en="In Qiskit 3-qubit bitstrings (`q2 q1 q0`), `q2` is `bitstring[0]` (`int(bs[0])`)."),
            BiText(es="Para `born_probs`, normaliza `v = v / np.linalg.norm(v)` y devuelve `np.abs(v) ** 2`.", en="Normalize `v = v / np.linalg.norm(v)` then compute `np.abs(v) ** 2`."),
        ],
        starter_code=(
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "def reversible_and_truth_table() -> dict:\n"
            "    # TODO: evaluate ccx(0, 1, 2) over all (a, b) in [(0,0), (0,1), (1,0), (1,1)]\n"
            "    return {}\n\n"
            "def born_probs(state_vec):\n"
            "    # TODO: normalize and return |psi_k|^2\n"
            "    return np.zeros_like(state_vec, dtype=float)\n"
        ),
        reference_solution=(
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "def reversible_and_truth_table() -> dict:\n"
            "    table = {}\n"
            "    for a in (0, 1):\n"
            "        for b in (0, 1):\n"
            "            qc = QuantumCircuit(3)\n"
            "            if a: qc.x(0)\n"
            "            if b: qc.x(1)\n"
            "            qc.ccx(0, 1, 2)\n"
            "            probs = Statevector.from_instruction(qc).probabilities_dict()\n"
            "            top_bs = max(probs.items(), key=lambda kv: kv[1])[0]\n"
            "            table[(a, b)] = int(top_bs[0])\n"
            "    return table\n\n"
            "def born_probs(state_vec):\n"
            "    v = np.asarray(state_vec, dtype=complex)\n"
            "    v = v / np.linalg.norm(v)\n"
            "    return np.abs(v) ** 2\n"
        ),
        grader_script=(
            "import numpy as np\n"
            "t_fn = ns.get('reversible_and_truth_table'); b_fn = ns.get('born_probs')\n"
            "check('Tabla de verdad AND con Toffoli', 'Toffoli AND truth table exact', lambda: t_fn() == {(0,0):0,(0,1):0,(1,0):0,(1,1):1})\n"
            "check('Probabilidades Born sobre (3, 4i)', 'Born probabilities on (3, 4i)', lambda: np.allclose(b_fn([3, 4j]), [0.36, 0.64], atol=1e-6))\n"
        ),
    ),
    CodingChallenge(
        id="ex-phase1-bloch-coords",
        kind="exercise",
        track_id="core-qm",
        lesson_id="qm-postulates-bloch",
        difficulty="beginner",
        estimated_minutes=12,
        title=BiText(
            es="Ejercicio 15 · Coordenadas 3D en la Esfera de Bloch vía Qiskit Pauli",
            en="Exercise 15 · 3D Bloch Sphere Coordinates via Qiskit Pauli Expectations",
        ),
        prompt=BiText(
            es="Implementa `bloch_coords(theta, phi)` construyendo un `QuantumCircuit(1)` que prepare $|\\psi\\rangle = \\cos(\\theta/2)|0\\rangle + e^{i\\phi}\\sin(\\theta/2)|1\\rangle$ (`ry(theta, 0); rz(phi, 0)`) y devolviendo `(x, y, z)` calculados con valores esperados de `Pauli('X')`, `Pauli('Y')`, `Pauli('Z')` sobre `Statevector`.",
            en="Implement `bloch_coords(theta, phi)` building `QuantumCircuit(1)` (`ry(theta, 0); rz(phi, 0)`) and returning `(x, y, z)` computed as expectation values of `Pauli('X')`, `Pauli('Y')`, `Pauli('Z')` on `Statevector`.",
        ),
        milestones=[
            BiText(es="Preparar |ψ(θ, φ)⟩ unitariamente con ry y rz", en="Prepare |ψ(θ, φ)⟩ via ry and rz"),
            BiText(es="Extraer (⟨X⟩, ⟨Y⟩, ⟨Z⟩) reales de Statevector", en="Compute real (⟨X⟩, ⟨Y⟩, ⟨Z⟩) from Statevector"),
        ],
        hints=[
            BiText(es="Comienza aplicando `qc.ry(theta, 0)` seguido de `qc.rz(phi, 0)` sobre `QuantumCircuit(1)` y obtén `Statevector.from_instruction(qc)`.", en="Start by applying `qc.ry(theta, 0)` then `qc.rz(phi, 0)` on `QuantumCircuit(1)` and take `Statevector.from_instruction(qc)`."),
            BiText(es="`float(np.real(sv.expectation_value(Pauli('X'))))` devuelve x; repite para `Pauli('Y')` y `Pauli('Z')`.", en="`float(np.real(sv.expectation_value(Pauli('X'))))` yields x; repeat for `Pauli('Y')` and `Pauli('Z')`."),
        ],
        starter_code=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Pauli, Statevector\n\n"
            "def bloch_coords(theta: float, phi: float):\n"
            "    # TODO: build ry(theta); rz(phi) circuit and return (x, y, z)\n"
            "    return (0.0, 0.0, 0.0)\n"
        ),
        reference_solution=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Pauli, Statevector\n\n"
            "def bloch_coords(theta: float, phi: float):\n"
            "    qc = QuantumCircuit(1)\n"
            "    qc.ry(theta, 0)\n"
            "    qc.rz(phi, 0)\n"
            "    sv = Statevector.from_instruction(qc)\n"
            "    return tuple(float(np.real(sv.expectation_value(Pauli(p)))) for p in ('X', 'Y', 'Z'))\n"
        ),
        grader_script=(
            "import math, numpy as np\n"
            "fn = ns.get('bloch_coords')\n"
            "check('|+i⟩ en θ=π/2, φ=π/2 da (0, 1, 0)', '|+i⟩ at θ=π/2, φ=π/2 gives (0, 1, 0)', lambda: np.allclose(fn(math.pi/2, math.pi/2), (0, 1, 0), atol=1e-5))\n"
            "th, ph = 1.1, 2.3\n"
            "exp = (math.sin(th)*math.cos(ph), math.sin(th)*math.sin(ph), math.cos(th))\n"
            "check('Coordenadas generales (θ, φ) exactas', 'Arbitrary (θ, φ) matches analytic Bloch sphere', lambda: np.allclose(fn(th, ph), exp, atol=1e-5))\n"
        ),
    ),
    CodingChallenge(
        id="ex-phase1-density-partial-trace",
        kind="exercise",
        track_id="core-qm",
        lesson_id="qm-density-noise",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 16 · Matriz de Densidad Reducida, Pureza y Entropía de Bell",
            en="Exercise 16 · Reduced Density Matrix, Purity & Entropy of a Bell Pair",
        ),
        prompt=BiText(
            es="Implementa `bell_subsystem_stats(theta=math.pi/2)` construyendo `qc = QuantumCircuit(2); qc.ry(theta, 0); qc.cx(0, 1)`, trazando el qubit `1` mediante `partial_trace(sv, [1])` y devolviendo `(rho0_array, purity, entropy_bits)` de `q0`.",
            en="Implement `bell_subsystem_stats(theta=math.pi/2)` building `qc = QuantumCircuit(2); qc.ry(theta, 0); qc.cx(0, 1)`, tracing out qubit `1` via `partial_trace(sv, [1])`, and returning `(rho0_array, purity, entropy_bits)` for `q0`.",
        ),
        milestones=[
            BiText(es="Obtener ρ₀ = Tr₁(|ψ⟩⟨ψ|) mediante partial_trace", en="Obtain reduced ρ₀ = Tr₁(|ψ⟩⟨ψ|) using partial_trace"),
            BiText(es="Calcular pureza Tr(ρ₀²) = 0.5 y entropía S(ρ₀) = 1.0 bit para θ=π/2", en="Verify purity 0.5 and von Neumann entropy 1.0 bit at θ=π/2"),
        ],
        hints=[
            BiText(es="Importa `partial_trace, entropy` desde `qiskit.quantum_info` y usa `entropy(rho0, base=2)`.", en="Import `partial_trace, entropy` from `qiskit.quantum_info` and call `entropy(rho0, base=2)`."),
            BiText(es="`purity = float(np.real(np.trace(rho0.data @ rho0.data)))`.", en="`purity = float(np.real(np.trace(rho0.data @ rho0.data)))`."),
        ],
        starter_code=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector, partial_trace, entropy\n\n"
            "def bell_subsystem_stats(theta: float = math.pi / 2):\n"
            "    # TODO: return (rho0.data, purity, entropy_bits)\n"
            "    return (np.zeros((2, 2), dtype=complex), 0.0, 0.0)\n"
        ),
        reference_solution=(
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector, partial_trace, entropy\n\n"
            "def bell_subsystem_stats(theta: float = math.pi / 2):\n"
            "    qc = QuantumCircuit(2)\n"
            "    qc.ry(theta, 0)\n"
            "    qc.cx(0, 1)\n"
            "    sv = Statevector.from_instruction(qc)\n"
            "    rho0 = partial_trace(sv, [1])\n"
            "    purity = float(np.real(np.trace(rho0.data @ rho0.data)))\n"
            "    ent = float(entropy(rho0, base=2))\n"
            "    return (rho0.data, purity, ent)\n"
        ),
        grader_script=(
            "import math, numpy as np\n"
            "fn = ns.get('bell_subsystem_stats')\n"
            "rho, pur, ent = fn(math.pi / 2)\n"
            "check('Bell θ=π/2 da mezcla máxima I/2, pureza 0.5 y S=1 bit', 'Bell gives I/2, purity 0.5, S=1 bit', lambda: np.allclose(rho, 0.5*np.eye(2), atol=1e-5) and abs(pur - 0.5) < 1e-5 and abs(ent - 1.0) < 1e-5)\n"
            "rho0, pur0, ent0 = fn(0.0)\n"
            "check('Estado producto θ=0 da pureza 1.0 y entropía 0.0', 'Product state θ=0 gives purity 1.0 & zero entropy', lambda: abs(pur0 - 1.0) < 1e-5 and abs(ent0) < 1e-5)\n"
        ),
    ),
    CodingChallenge(
        id="ex-phase2-transpile-estimator",
        kind="exercise",
        track_id="core-programming",
        lesson_id="prog-qiskit2-primitives",
        difficulty="beginner",
        estimated_minutes=12,
        title=BiText(
            es="Ejercicio 17 · Transpilación ISA en Base CZ y Estabilizadores de Bell",
            en="Exercise 17 · Hardware-ISA Transpilation (CZ Basis) & Bell Stabilizer Expectation",
        ),
        prompt=BiText(
            es="Implementa `transpile_and_measure_stabilizers()` creando un circuito Bell `(|00⟩+|11⟩)/√2`, transpilándolo explícitamente a puertas nativas `basis_gates=['rz', 'sx', 'x', 'cz']` (sin `'cx'` ni `'h'`) y devolviendo `(isa_qc, exp_zz, exp_xx)` usando `SparsePauliOp` y `Statevector`.",
            en="Implement `transpile_and_measure_stabilizers()` building a Bell circuit, transpiling it strictly to `basis_gates=['rz', 'sx', 'x', 'cz']` (no `'cx'` or `'h'`), and returning `(isa_qc, exp_zz, exp_xx)`.",
        ),
        milestones=[
            BiText(es="Transpilar circuito a ISA nativo {rz, sx, x, cz}", en="Transpile circuit onto native ISA {rz, sx, x, cz}"),
            BiText(es="Verificar ⟨ZZ⟩ = +1.0 y ⟨XX⟩ = +1.0 tras transpilar", en="Verify ⟨ZZ⟩ = +1.0 and ⟨XX⟩ = +1.0 after transpilation"),
        ],
        hints=[
            BiText(es="Prepara el par de Bell con `qc.h(0); qc.cx(0, 1)` y transpílalo con `transpile(qc, basis_gates=['rz', 'sx', 'x', 'cz'], optimization_level=2)`.", en="Prepare Bell pair via `qc.h(0); qc.cx(0, 1)` and run `transpile(qc, basis_gates=['rz', 'sx', 'x', 'cz'], optimization_level=2)`."),
            BiText(es="Evalúa `Statevector.from_instruction(isa_qc).expectation_value(SparsePauliOp('ZZ')).real` y análogo para `'XX'`.", en="Evaluate `Statevector.from_instruction(isa_qc).expectation_value(SparsePauliOp('ZZ')).real` and similarly for `'XX'`."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit, transpile\n"
            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
            "def transpile_and_measure_stabilizers():\n"
            "    # TODO: return (isa_qc, float(exp_zz), float(exp_xx))\n"
            "    return (QuantumCircuit(2), 0.0, 0.0)\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit, transpile\n"
            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
            "def transpile_and_measure_stabilizers():\n"
            "    qc = QuantumCircuit(2)\n"
            "    qc.h(0)\n"
            "    qc.cx(0, 1)\n"
            "    isa_qc = transpile(qc, basis_gates=['rz', 'sx', 'x', 'cz'], optimization_level=2)\n"
            "    sv = Statevector.from_instruction(isa_qc)\n"
            "    exp_zz = float(sv.expectation_value(SparsePauliOp('ZZ')).real)\n"
            "    exp_xx = float(sv.expectation_value(SparsePauliOp('XX')).real)\n"
            "    return (isa_qc, exp_zz, exp_xx)\n"
        ),
        grader_script=(
            "fn = ns.get('transpile_and_measure_stabilizers')\n"
            "isa, ezz, exx = fn()\n"
            "ops = set(isa.count_ops().keys())\n"
            "check('Solo puertas nativas ISA {rz, sx, x, cz}', 'Uses only native ISA {rz, sx, x, cz} gates', lambda: ops.issubset({'rz', 'sx', 'x', 'cz'}) and 'cz' in ops)\n"
            "check('⟨ZZ⟩ = +1 y ⟨XX⟩ = +1 exactos', '⟨ZZ⟩ = +1 and ⟨XX⟩ = +1 exact', lambda: abs(ezz - 1.0) < 1e-5 and abs(exx - 1.0) < 1e-5)\n"
        ),
    ),
    CodingChallenge(
        id="ex-qec-surface-syndrome",
        kind="exercise",
        track_id="spec-qec",
        lesson_id="qec-surface-threshold",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 18 · Matriz de Síndromes Z del Surface Code Rotado d=3",
            en="Exercise 18 · Rotated d=3 Surface Code Z-Syndrome Parity Matrix",
        ),
        prompt=BiText(
            es="Sobre una rejilla de 9 qubits de datos `q0..q8` (`[[9,1,3]]`), los 4 estabilizadores Z que detectan errores Pauli-X son:\n`S0 = {q0,q1,q3,q4}`, `S1 = {q4,q5,q7,q8}`, `S2 = {q3,q6}`, `S3 = {q2,q5}`.\nImplementa `surface_d3_syndrome(x_faults)` recibiendo una lista de índices con error X (ej. `[4]`) y devolviendo la lista de 4 bits `[s0, s1, s2, s3]` (módulo 2).",
            en="On the rotated d=3 data grid `q0..q8` (`[[9,1,3]]`), the 4 Z-stabilizers catching X-errors are:\n`S0 = {0,1,3,4}`, `S1 = {4,5,7,8}`, `S2 = {3,6}`, `S3 = {2,5}`.\nImplement `surface_d3_syndrome(x_faults)` taking a list of faulted qubit indices (e.g. `[4]`) and returning the 4-bit syndrome list `[s0, s1, s2, s3]` mod 2.",
        ),
        milestones=[
            BiText(es="Construir los 4 chequeos Z rotados exactos sobre 9 datos", en="Construct exact 4 rotated Z-checks across 9 data qubits"),
            BiText(es="Detectar síndrome único para cada qubit individual q0..q8", en="Return distinct syndrome signature matching X faults"),
        ],
        hints=[
            BiText(es="Crea un vector binario `e = np.zeros(9, dtype=int)` poniendo `e[q] ^= 1` (XOR por si un mismo qubit falla dos veces).", en="Create binary array `e = np.zeros(9, dtype=int)` setting `e[q] ^= 1` (XOR in case two faults cancel on the same qubit)."),
            BiText(es="Para cada estabilizador `stab` en `Z_STABS`, calcula el bit de síndrome `int(sum(e[q] for q in stab) % 2)`.", en="For each stabilizer `stab` in `Z_STABS`, return syndrome bit `int(sum(e[q] for q in stab) % 2)`."),
        ],
        starter_code=(
            "import numpy as np\n\n"
            "Z_STABS = [\n"
            "    [0, 1, 3, 4],\n"
            "    [4, 5, 7, 8],\n"
            "    [3, 6],\n"
            "    [2, 5],\n"
            "]\n\n"
            "def surface_d3_syndrome(x_faults: list[int]) -> list[int]:\n"
            "    # TODO: return 4-element mod-2 parity syndrome list\n"
            "    return [0, 0, 0, 0]\n"
        ),
        reference_solution=(
            "import numpy as np\n\n"
            "Z_STABS = [\n"
            "    [0, 1, 3, 4],\n"
            "    [4, 5, 7, 8],\n"
            "    [3, 6],\n"
            "    [2, 5],\n"
            "]\n\n"
            "def surface_d3_syndrome(x_faults: list[int]) -> list[int]:\n"
            "    err = np.zeros(9, dtype=int)\n"
            "    for q in x_faults:\n"
            "        err[q] ^= 1\n"
            "    return [int(sum(err[idx] for idx in stab) % 2) for stab in Z_STABS]\n"
        ),
        grader_script=(
            "fn = ns.get('surface_d3_syndrome')\n"
            "check('Fallo central q4 enciende S0 y S1 ([1,1,0,0])', 'Center fault q4 triggers S0 & S1 ([1,1,0,0])', lambda: fn([4]) == [1, 1, 0, 0])\n"
            "check('Cadena lógica X_L = [0, 3, 6] tiene síndrome nulo [0,0,0,0]', 'Logical X_L=[0,3,6] triggers zero syndrome [0,0,0,0]', lambda: fn([0, 3, 6]) == [0, 0, 0, 0])\n"
            "check('Fallo en borde derecho [2] da [0,0,0,1]', 'Right boundary [2] gives [0,0,0,1]', lambda: fn([2]) == [0, 0, 0, 1])\n"
        ),
    ),
    CodingChallenge(
        id="ex-chem-trotter-step",
        kind="exercise",
        track_id="spec-chemistry",
        lesson_id="chem-trotter-qubitization",
        difficulty="intermediate",
        estimated_minutes=16,
        title=BiText(
            es="Ejercicio 19 · Simulación Hamiltoniana Trotter vs. Evolución Exacta e^{-iHt}",
            en="Exercise 19 · Trotter–Suzuki Evolution vs. Exact e^{-iHt} State Error",
        ),
        prompt=BiText(
            es="Para el Hamiltoniano no conmutante $H = X_1 X_0 + Z_1 Z_0 + 0.5\\,I_1 Z_0$ evoluciona el estado inicial $|01\\rangle$ (`qc.x(0)`) hasta $t = 0.8$. Implementa `trotter_l2_error(steps)` construyendo pasos de 1er orden `[rxx(2*dt,0,1), rzz(2*dt,0,1), rz(dt,0)]` y devolviendo la distancia euclidiana $\\||\\psi_{\\text{trotter}}\\rangle - e^{-iHt}|01\\rangle\\|$ frente a la evolución matricial exacta.",
            en="For non-commuting $H = XX + ZZ + 0.5\\,IZ$ evolve initial state $|01\\rangle$ (`qc.x(0)`) to $t = 0.8$. Implement `trotter_l2_error(steps)` using `steps` first-order slices `[rxx(2*dt,0,1), rzz(2*dt,0,1), rz(dt,0)]` and returning the L2 state distance against exact $e^{-iHt}|01\\rangle$.",
        ),
        milestones=[
            BiText(es="Diagonalizar H exactamente vía np.linalg.eigh para obtener e^{-iHt}|01⟩", en="Diagonalize H via np.linalg.eigh to evaluate exact e^{-iHt}|01⟩"),
            BiText(es="Construir evolución Trotter 1er orden en Qiskit y verificar convergencia de steps=1 → steps=8", en="Build 1st-order Qiskit Trotter circuit and verify error decay from steps=1 to 8"),
        ],
        hints=[
            BiText(es="Diagonaliza `H_OP.to_matrix()` con `np.linalg.eigh` para obtener `U_exact = evecs @ np.diag(np.exp(-1j * evals * t)) @ vecs.conj().T` aplicado sobre `|01⟩ = [0, 1, 0, 0]`.", en="Diagonalize `H_OP.to_matrix()` with `np.linalg.eigh` to apply exact `exp(-i * H * t)` to `|01⟩ = [0, 1, 0, 0]`."),
            BiText(es="Recuerda `rxx(theta)` implementa exp(-i theta/2 XX), por lo que para coeff=1 en `dt` el ángulo es `2*dt`. Para `0.5*IZ` usa `rz(dt, 0)` (ya que rz(a) = exp(-i a/2 Z)).", en="Remember `rxx(theta)` implements exp(-i theta/2 XX), so use angle `2*dt`, and `rz(dt, 0)` implements exp(-i 0.5*dt Z)."),
        ],
        starter_code=(
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
            "H_OP = SparsePauliOp.from_list([('XX', 1.0), ('ZZ', 1.0), ('IZ', 0.5)])\n\n"
            "def trotter_l2_error(steps: int, t: float = 0.8) -> float:\n"
            "    # TODO: return ||psi_trotter - psi_exact||_2\n"
            "    return 1.0\n"
        ),
        reference_solution=(
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
            "H_OP = SparsePauliOp.from_list([('XX', 1.0), ('ZZ', 1.0), ('IZ', 0.5)])\n\n"
            "def trotter_l2_error(steps: int, t: float = 0.8) -> float:\n"
            "    evals, evecs = np.linalg.eigh(H_OP.to_matrix())\n"
            "    U_exact = evecs @ np.diag(np.exp(-1j * evals * t)) @ evecs.conj().T\n"
            "    psi0 = np.array([0.0, 1.0, 0.0, 0.0], dtype=complex)\n"
            "    exact_sv = U_exact @ psi0\n\n"
            "    dt = t / steps\n"
            "    qc = QuantumCircuit(2)\n"
            "    qc.x(0)\n"
            "    for _ in range(steps):\n"
            "        qc.rxx(2.0 * dt, 0, 1)\n"
            "        qc.rzz(2.0 * dt, 0, 1)\n"
            "        qc.rz(dt, 0)\n"
            "    trot_sv = Statevector.from_instruction(qc).data\n"
            "    return float(np.linalg.norm(trot_sv - exact_sv))\n"
        ),
        grader_script=(
            "fn = ns.get('trotter_l2_error')\n"
            "e1 = fn(1); e8 = fn(8)\n"
            "check('steps=1 tiene error > 0.05 y steps=8 baja < 0.04', 'steps=1 error > 0.05 shrinks below 0.04 at steps=8', lambda: e1 > 0.05 and e8 < 0.04 and e8 < e1 / 5.0)\n"
        ),
    ),
    CodingChallenge(
        id="ex-crypto-entanglement-swap",
        kind="exercise",
        track_id="spec-crypto",
        lesson_id="crypto-nist-pqc-networks",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 20 · Repetidor Cuántico: Entanglement Swapping en 4 Qubits",
            en="Exercise 20 · Quantum Repeater Core: 4-Qubit Entanglement Swapping",
        ),
        prompt=BiText(
            es="Construye `build_entanglement_swap()` devolviendo un `QuantumCircuit(4)` sin mediciones que: (1) cree un par de Bell en `(q0, q1)` y otro independiente en `(q2, q3)`; (2) ejecute una medición coherente de Bell en el repetidor `(q1, q2)` (`cx(1, 2); h(1)`); y (3) aplique la corrección feed-forward unitaria hacia Bob (`cx(2, 3); cz(1, 3)`). El estado reducido en `(q0, q3)` deberá ser $|\\Phi^+\\rangle$ puro!",
            en="Build `build_entanglement_swap()` returning a 4-qubit unitarily feed-forwarded `QuantumCircuit(4)` (no measurements) that creates Bell pairs on `(0, 1)` and `(2, 3)`, performs Bell transformation `cx(1, 2); h(1)` on repeater `(1, 2)`, and corrects `(2 -> 3)` with `cx(2, 3); cz(1, 3)` so reduced `(0, 3)` becomes pure $|\\Phi^+\\rangle$.",
        ),
        milestones=[
            BiText(es="Crear dos pares de Bell aislados (0,1) y (2,3)", en="Prepare independent Bell pairs on (0,1) and (2,3)"),
            BiText(es="Ejecutar Bell measurement unitaria + feed-forward CX/CZ al nodo q3", en="Apply coherent Bell basis transform and CX/CZ feed-forward to q3"),
        ],
        hints=[
            BiText(es="Prepara `(q0, q1)` y `(q2, q3)` en |Φ+⟩ mediante H + CX, luego aplica `qc.cx(1, 2); qc.h(1)` en el repetidor central.", en="Prepare `(q0, q1)` and `(q2, q3)` in |Φ+⟩ via H + CX, then apply `qc.cx(1, 2); qc.h(1)` on the central repeater."),
            BiText(es="No añadas `qc.measure`; mantén el feedback unitario con `cx(2, 3)` y `cz(1, 3)` para poder verificar `partial_trace(sv, [1, 2])` directamente.", en="Do not call `qc.measure`; keep feed-forward unitary via `cx(2, 3)` and `cz(1, 3)` so `partial_trace(sv, [1, 2])` yields |Φ+⟩⟨Φ+|."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "def build_entanglement_swap() -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(4)\n"
            "    # TODO: prepare (0,1) and (2,3) Bell pairs, swap across (1,2), feed-forward to 3\n"
            "    return qc\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "def build_entanglement_swap() -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(4)\n"
            "    qc.h(0); qc.cx(0, 1)\n"
            "    qc.h(2); qc.cx(2, 3)\n"
            "    qc.cx(1, 2); qc.h(1)\n"
            "    qc.cx(2, 3); qc.cz(1, 3)\n"
            "    return qc\n"
        ),
        grader_script=(
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import DensityMatrix, Statevector, partial_trace, state_fidelity\n"
            "fn = ns.get('build_entanglement_swap')\n"
            "qc = fn()\n"
            "bell_ref = QuantumCircuit(2); bell_ref.h(0); bell_ref.cx(0, 1)\n"
            "rho_target = DensityMatrix.from_instruction(bell_ref)\n"
            "rho_03 = partial_trace(Statevector.from_instruction(qc), [1, 2])\n"
            "check('Fidelidad entre extremos (q0, q3) == 1.0 con |Φ+⟩', 'End-to-end (q0, q3) matches |Φ+⟩ with fidelity 1.0', lambda: abs(float(state_fidelity(rho_03, rho_target)) - 1.0) < 1e-6)\n"
        ),
    ),
    CodingChallenge(
        id="ex-qml-qubo-ising",
        kind="exercise",
        track_id="spec-qml",
        lesson_id="qml-annealing-adiabatic",
        difficulty="intermediate",
        estimated_minutes=14,
        title=BiText(
            es="Ejercicio 21 · Mapeo QUBO → Hamiltoniano de Ising para MaxCut K₃",
            en="Exercise 21 · QUBO → Ising Hamiltonian Conversion for Triangle K₃ MaxCut",
        ),
        prompt=BiText(
            es="Para MaxCut en el triángulo $K_3$ queremos MINIMIZAR $-\\sum_{(i,j)\\in E} \\frac{1 - Z_i Z_j}{2}$. Implementa `k3_ising_hamiltonian()` devolviendo ese `SparsePauliOp` de 3 qubits (`H = -1.5 III + 0.5 IZZ + 0.5 ZIZ + 0.5 ZZI`), y `ground_energy_and_states()` devolviendo `(min_energy, optimal_bitstrings_set)` usando su diagonal.",
            en="To minimize $-\\sum_{(i,j)\\in E} \\frac{1 - Z_i Z_j}{2}$ on triangle $K_3$, implement `k3_ising_hamiltonian()` returning that 3-qubit `SparsePauliOp`, and `ground_energy_and_states()` returning `(min_energy, optimal_bitstrings_set)` from its diagonal.",
        ),
        milestones=[
            BiText(es="Construir el operador SparsePauliOp de Ising exacto", en="Build exact Ising SparsePauliOp Hamiltonian"),
            BiText(es="Extraer energía óptima (-2.0) y los 6 bitstrings MaxCut", en="Extract ground energy (-2.0) and all 6 optimal cut bitstrings"),
        ],
        hints=[
            BiText(es="`H_OP = SparsePauliOp.from_list([('III', -1.5), ('IZZ', 0.5), ('ZIZ', 0.5), ('ZZI', 0.5)])`.", en="`H_OP = SparsePauliOp.from_list([('III', -1.5), ('IZZ', 0.5), ('ZIZ', 0.5), ('ZZI', 0.5)])`."),
            BiText(es="La diagonal de una suma puramente Z en `H.to_matrix().diagonal().real` da las energías de `'000'`..`'111'`.", en="`diag = np.real(np.diag(H.to_matrix()))` holds energies ordered `'000'`..`'111'`."),
        ],
        starter_code=(
            "import numpy as np\n"
            "from qiskit.quantum_info import SparsePauliOp\n\n"
            "def k3_ising_hamiltonian() -> SparsePauliOp:\n"
            "    # TODO: return -sum (I - ZiZj)/2 for edges (0,1), (1,2), (0,2)\n"
            "    return SparsePauliOp('III')\n\n"
            "def ground_energy_and_states():\n"
            "    # TODO: return (float(min_energy), set_of_optimal_bitstrings)\n"
            "    return (0.0, set())\n"
        ),
        reference_solution=(
            "import numpy as np\n"
            "from qiskit.quantum_info import SparsePauliOp\n\n"
            "def k3_ising_hamiltonian() -> SparsePauliOp:\n"
            "    return SparsePauliOp.from_list([('III', -1.5), ('IZZ', 0.5), ('ZIZ', 0.5), ('ZZI', 0.5)])\n\n"
            "def ground_energy_and_states():\n"
            "    H = k3_ising_hamiltonian()\n"
            "    diag = np.real(np.diag(H.to_matrix()))\n"
            "    min_e = float(np.min(diag))\n"
            "    opts = {format(i, '03b') for i, val in enumerate(diag) if np.isclose(val, min_e)}\n"
            "    return (min_e, opts)\n"
        ),
        grader_script=(
            "fn_h = ns.get('k3_ising_hamiltonian'); fn_g = ns.get('ground_energy_and_states')\n"
            "min_e, opts = fn_g()\n"
            "check('Energía mínima -2.0 (2 aristas cortadas) y 6 cortes óptimos', 'Min energy -2.0 across all 6 cut states', lambda: abs(min_e - (-2.0)) < 1e-6 and opts == {'001','010','011','100','101','110'})\n"
        ),
    ),

    # -------------------------------------------------------------------------
    # 8 ADDITIONAL INTERMEDIATE MASTERY DRILLS ACROSS TRACKS
    # -------------------------------------------------------------------------
    CodingChallenge(
        id="ex-math-spectral-decomp",
        kind="exercise",
        track_id="core-math",
        lesson_id="math-operators-eigen",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 22 · Exponencial Unitaria e^{-iHt} vía Descomposición Espectral",
            en="Exercise 22 · Unitary Exponential e^{-iHt} via Spectral Decomposition",
        ),
        prompt=BiText(
            es="Sin importar `scipy`, implementa `matrix_exp_unitary(H, t)` usando `np.linalg.eigh(H)` para construir la evolución unitaria $U(t) = V \\operatorname{diag}(e^{-i \\lambda_k t}) V^\\dagger$ de cualquier matriz hermítica `H`.",
            en="Without `scipy`, implement `matrix_exp_unitary(H, t)` using `np.linalg.eigh(H)` to construct exact unitary evolution $U(t) = V \\operatorname{diag}(e^{-i \\lambda_k t}) V^\\dagger$ for any Hermitian matrix `H`.",
        ),
        milestones=[
            BiText(es="Diagonalizar H con np.linalg.eigh", en="Diagonalize H using np.linalg.eigh"),
            BiText(es="Verificar unitariedad U†U = I y coincidencia con exp(-i·t·X)", en="Verify U†U = I and exact agreement with exp(-i·t·X)"),
        ],
        hints=[
            BiText(es="Convierte `H` a complejo con `np.asarray(H, dtype=complex)` y extrae autovalores reales `evals` y base unitaria `vecs` con `np.linalg.eigh`.", en="Cast `H` to complex via `np.asarray(H, dtype=complex)` and extract real eigenvalues and orthonormal eigenvectors with `np.linalg.eigh`."),
            BiText(es="Multiplica `vecs @ np.diag(np.exp(-1j * evals * t)) @ vecs.conj().T` (espectralmente exacto para toda matriz hermítica).", en="Multiply `vecs @ np.diag(np.exp(-1j * evals * t)) @ vecs.conj().T`."),
        ],
        starter_code=(
            "import numpy as np\n\n"
            "def matrix_exp_unitary(H, t: float):\n"
            "    # TODO: return exp(-i * H * t) using spectral decomposition\n"
            "    return np.eye(len(H), dtype=complex)\n"
        ),
        reference_solution=(
            "import numpy as np\n\n"
            "def matrix_exp_unitary(H, t: float):\n"
            "    mat = np.asarray(H, dtype=complex)\n"
            "    evals, vecs = np.linalg.eigh(mat)\n"
            "    return vecs @ np.diag(np.exp(-1j * evals * t)) @ vecs.conj().T\n"
        ),
        grader_script=(
            "import math, numpy as np\n"
            "fn = ns.get('matrix_exp_unitary')\n"
            "X = np.array([[0, 1], [1, 0]], dtype=complex)\n"
            "U = fn(X, math.pi / 4)\n"
            "exp_X = np.cos(math.pi/4)*np.eye(2) - 1j*np.sin(math.pi/4)*X\n"
            "check('e^{-iπ/4 X} exacto y unitario', 'Exact unitary exp(-i π/4 X)', lambda: np.allclose(U, exp_X, atol=1e-6) and np.allclose(U.conj().T @ U, np.eye(2)))\n"
        ),
    ),
    CodingChallenge(
        id="ex-qm-phase-interference",
        kind="exercise",
        track_id="core-qm",
        lesson_id="qm-single-qubit-gates",
        difficulty="beginner",
        estimated_minutes=12,
        title=BiText(
            es="Ejercicio 23 · Interferómetro de Ramsey H → Rz(φ) → H",
            en="Exercise 23 · Ramsey Phase Interferometer H → Rz(φ) → H",
        ),
        prompt=BiText(
            es="Implementa `ramsey_prob_zero(phi)` construyendo `QuantumCircuit(1)` con `h(0); rz(phi, 0); h(0)` y devolviendo la probabilidad de medir `|0⟩` (que analíticamente cumple $\\cos^2(\\phi/2)$).",
            en="Implement `ramsey_prob_zero(phi)` building `QuantumCircuit(1)` with `h(0); rz(phi, 0); h(0)` and returning the measurement probability of `|0⟩` ($\\cos^2(\\phi/2)$).",
        ),
        milestones=[
            BiText(es="Construir secuencia Ramsey H-Rz(φ)-H en Qiskit 2.x", en="Construct Ramsey H-Rz(φ)-H sequence in Qiskit 2.x"),
            BiText(es="Verificar oscilaciones completas de interferencia φ=0, π/2, π", en="Verify full interference fringe at φ=0, π/2, π"),
        ],
        hints=[
            BiText(es="Aplica `qc = QuantumCircuit(1); qc.h(0); qc.rz(phi, 0); qc.h(0)` para convertir la fase relativa Z en rotación de amplitud.", en="Apply `qc = QuantumCircuit(1); qc.h(0); qc.rz(phi, 0); qc.h(0)` to convert the relative phase shift into amplitude interference."),
            BiText(es="Evalúa `float(Statevector.from_instruction(qc).probabilities()[0])`.", en="Return `float(Statevector.from_instruction(qc).probabilities()[0])`."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "def ramsey_prob_zero(phi: float) -> float:\n"
            "    # TODO: build H -> Rz(phi) -> H and return P(|0>)\n"
            "    return 0.0\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "def ramsey_prob_zero(phi: float) -> float:\n"
            "    qc = QuantumCircuit(1)\n"
            "    qc.h(0)\n"
            "    qc.rz(phi, 0)\n"
            "    qc.h(0)\n"
            "    return float(Statevector.from_instruction(qc).probabilities()[0])\n"
        ),
        grader_script=(
            "import math\n"
            "fn = ns.get('ramsey_prob_zero')\n"
            "check('Franjas exactas cos²(φ/2) en 0, π/2, π', 'Exact cos²(φ/2) fringes at 0, π/2, π', lambda: abs(fn(0.0)-1.0)<1e-6 and abs(fn(math.pi/2)-0.5)<1e-6 and abs(fn(math.pi))<1e-6)\n"
        ),
    ),
    CodingChallenge(
        id="ex-qm-superdense-coding",
        kind="exercise",
        track_id="core-qm",
        lesson_id="qm-entanglement-teleport",
        difficulty="intermediate",
        estimated_minutes=14,
        title=BiText(
            es="Ejercicio 24 · Protocolo de Codificación Superdensa (2 Bits en 1 Qubit)",
            en="Exercise 24 · Superdense Coding Protocol (2 Classical Bits per Qubit)",
        ),
        prompt=BiText(
            es="Implementa `superdense_circuit(b0, b1)` (`b0, b1 ∈ {0, 1}`): prepara par de Bell `(q0, q1)`, Alice codifica en `q0` (`x(0)` si `b0==1`, `z(0)` si `b1==1` para codificar los 4 estados en orden Qiskit `|q1 q0⟩`), y Bob decodifica con `cx(0, 1); h(0)`. El estado final debe ser exactamente el bitstring `f'{b0}{b1}'` con probabilidad `1.0`.",
            en="Implement `superdense_circuit(b0, b1)` (`b0, b1 ∈ {0,1}`): create Bell pair on `(q0, q1)`, Alice encodes on `q0` (`x(0)` when `b0==1`, `z(0)` when `b1==1` matching Qiskit `|q1 q0⟩` bitstring order), and Bob decodes with `cx(0, 1); h(0)` recovering `f'{b0}{b1}'` with probability `1.0`.",
        ),
        milestones=[
            BiText(es="Aplicar codificación local {I, X, Z, XZ} únicamente sobre q0", en="Encode locally using {I, X, Z, XZ} solely on Alice's q0"),
            BiText(es="Recuperar determinísticamente los 4 mensajes 00, 01, 10, 11", en="Deterministically decode all four messages 00, 01, 10, 11"),
        ],
        hints=[
            BiText(es="En el circuito de Bob (`cx(0, 1); h(0)`), la operación `X(0)` aplicada por Alice alterna el bit izquierdo (`q1`, `b0`) y `Z(0)` alterna el bit derecho (`q0`, `b1`) en el orden `|q1 q0⟩` de Qiskit.", en="Under Bob's decoder (`cx(0, 1); h(0)`), Alice's `X(0)` flips the leftmost bit (`q1`, `b0`) and `Z(0)` flips the rightmost bit (`q0`, `b1`) in Qiskit's `|q1 q0⟩` order."),
            BiText(es="Aplica `if b0 == 1: qc.x(0)` y `if b1 == 1: qc.z(0)` antes de `qc.cx(0, 1); qc.h(0)` para que el estado final coincida exactamente con `f'{b0}{b1}'`.", en="Apply `if b0 == 1: qc.x(0)` and `if b1 == 1: qc.z(0)` before `qc.cx(0, 1); qc.h(0)` so the final bitstring probability hits 1.0 on `f'{b0}{b1}'`."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "def superdense_circuit(b0: int, b1: int) -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(2)\n"
            "    qc.h(0); qc.cx(0, 1)\n"
            "    # TODO: Alice encodes on q0, Bob decodes to recover bitstring f'{b0}{b1}'\n"
            "    return qc\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "def superdense_circuit(b0: int, b1: int) -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(2)\n"
            "    qc.h(0)\n"
            "    qc.cx(0, 1)\n"
            "    if b0 == 1:\n"
            "        qc.x(0)\n"
            "    if b1 == 1:\n"
            "        qc.z(0)\n"
            "    qc.cx(0, 1)\n"
            "    qc.h(0)\n"
            "    return qc\n"
        ),
        grader_script=(
            "from qiskit.quantum_info import Statevector\n"
            "fn = ns.get('superdense_circuit')\n"
            "ok_all = True\n"
            "for b0 in (0, 1):\n"
            "    for b1 in (0, 1):\n"
            "        probs = Statevector.from_instruction(fn(b0, b1)).probabilities_dict()\n"
            "        if probs.get(f'{b0}{b1}', 0.0) < 0.9999:\n"
            "            ok_all = False\n"
            "check('Los 4 mensajes 00,01,10,11 decodificados al 100%', 'All four messages 00,01,10,11 decoded at 100%', lambda: ok_all)\n"
        ),
    ),
    CodingChallenge(
        id="ex-algo-bernstein-vazirani",
        kind="exercise",
        track_id="spec-algorithms",
        lesson_id="algo-oracles-qft-shor",
        difficulty="intermediate",
        estimated_minutes=14,
        title=BiText(
            es="Ejercicio 25 · Oráculo Bernstein–Vazirani en 1 Consulta Cuántica",
            en="Exercise 25 · Single-Query Bernstein–Vazirani Oracle Circuit",
        ),
        prompt=BiText(
            es="Implementa `build_bv_circuit(secret='1011')`: dado un secreto binario `s` de `n` bits (con `s[-1]` correspondiente a `q0`, convención little-endian), construye un circuito de `n+1` qubits preparando la ancilla `q_n` en `|−⟩`, aplicando CNOTs del oráculo `f(x)=s·x mod 2` y Hadamards finales para recuperar `secret` en los primeros `n` qubits.",
            en="Implement `build_bv_circuit(secret='1011')`: given bitstring `secret` of length `n` (rightmost bit on `q0`), construct an `(n+1)`-qubit circuit initializing ancilla `q_n` in `|−⟩`, applying oracle CNOTs for `f(x)=s·x mod 2`, and final Hadamards recovering `secret` on the data register with probability `1.0`.",
        ),
        milestones=[
            BiText(es="Preparar ancilla en |−⟩ (x luego h) para phase kickback", en="Prepare phase-kickback ancilla in |−⟩"),
            BiText(es="Recuperar secreto arbitrario (ej. '1011') en 1 consulta con P=1.0", en="Recover arbitrary secret (e.g. '1011') in 1 query at P=1.0"),
        ],
        hints=[
            BiText(es="Inicializa los `n` qubits de datos con `qc.h(range(n))` y la ancilla `n` en `|−⟩` mediante `qc.x(n); qc.h(n)`.", en="Initialize the `n` data qubits via `qc.h(range(n))` and ancilla `n` into `|−⟩` via `qc.x(n); qc.h(n)`."),
            BiText(es="Recorre `for i, bit in enumerate(reversed(secret)): if bit == '1': qc.cx(i, n)` y cierra con `qc.h(range(n))`.", en="Iterate `for i, bit in enumerate(reversed(secret)): if bit == '1': qc.cx(i, n)` and finish with `qc.h(range(n))`."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "def build_bv_circuit(secret: str = '1011') -> QuantumCircuit:\n"
            "    n = len(secret)\n"
            "    qc = QuantumCircuit(n + 1)\n"
            "    # TODO: prepare |+...>|->, apply BV oracle for secret, then final Hadamards\n"
            "    return qc\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "def build_bv_circuit(secret: str = '1011') -> QuantumCircuit:\n"
            "    n = len(secret)\n"
            "    qc = QuantumCircuit(n + 1)\n"
            "    qc.h(range(n))\n"
            "    qc.x(n)\n"
            "    qc.h(n)\n"
            "    for i, bit in enumerate(reversed(secret)):\n"
            "        if bit == '1':\n"
            "            qc.cx(i, n)\n"
            "    qc.h(range(n))\n"
            "    return qc\n"
        ),
        grader_script=(
            "from qiskit.quantum_info import Statevector, partial_trace\n"
            "fn = ns.get('build_bv_circuit')\n"
            "for sec in ('1011', '01101'):\n"
            "    qc = fn(sec)\n"
            "    rho = partial_trace(Statevector.from_instruction(qc), [len(sec)])\n"
            "    p = rho.probabilities_dict().get(sec, 0.0)\n"
            "    check(f'Recupera secreto {sec} con P=1.0', f'Recovers {sec} with P=1.0', lambda prob=p: prob > 0.9999)\n"
        ),
    ),
    CodingChallenge(
        id="ex-algo-grover-3q",
        kind="exercise",
        track_id="spec-algorithms",
        lesson_id="algo-grover-amplitude",
        difficulty="intermediate",
        estimated_minutes=16,
        title=BiText(
            es="Ejercicio 26 · Búsqueda de Grover en 3 Qubits (Objetivo |101⟩, k=2 Iteraciones)",
            en="Exercise 26 · 3-Qubit Grover Search (Target |101⟩, 2 Optimal Iterations)",
        ),
        prompt=BiText(
            es="Implementa `build_grover_101()` devolviendo un `QuantumCircuit(3)` (sin mediciones) con 2 iteraciones de Grover amplificando el estado `|101⟩` ($q_2=1, q_1=0, q_0=1$) hasta superar el `94%` de probabilidad ($\\sin^2(5\\theta) \\approx 0.945$).",
            en="Implement `build_grover_101()` returning a 3-qubit `QuantumCircuit(3)` (no measurements) executing 2 Grover iterations targeting `|101⟩` ($q_2=1, q_1=0, q_0=1$) above `94%` probability ($\\sin^2(5\\theta) \\approx 0.945$).",
        ),
        milestones=[
            BiText(es="Marcar fase −1 únicamente en |101⟩ con oráculo Toffoli", en="Flip phase strictly on |101⟩ via controlled-Z / H-CCX-H oracle"),
            BiText(es="Ejecutar exactamente 2 iteraciones logrando P(|101⟩) > 0.94", en="Run 2 Grover iterations achieving P(|101⟩) > 0.94"),
        ],
        hints=[
            BiText(es="Para convertir CCZ (que marca `|111⟩`) en oráculo de `|101⟩`, rodea `q1` con `qc.x(1)` antes y después de `qc.h(2); qc.ccx(0,1,2); qc.h(2)`.", en="Wrap `q1` with `qc.x(1)` around `qc.h(2); qc.ccx(0,1,2); qc.h(2)` to turn CCZ into a `|101⟩` phase oracle."),
            BiText(es="El difusor sobre 3 qubits es `qc.h([0,1,2]); qc.x([0,1,2]); qc.h(2); qc.ccx(0,1,2); qc.h(2); qc.x([0,1,2]); qc.h([0,1,2])` repetido 2 veces.", en="The 3-qubit diffuser is `h -> x -> CCZ -> x -> h` applied after the oracle for 2 full iterations."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "def build_grover_101() -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(3)\n"
            "    qc.h([0, 1, 2])\n"
            "    # TODO: 2 Grover iterations amplifying |101>\n"
            "    return qc\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "def build_grover_101() -> QuantumCircuit:\n"
            "    qc = QuantumCircuit(3)\n"
            "    qc.h([0, 1, 2])\n"
            "    for _ in range(2):\n"
            "        qc.x(1)\n"
            "        qc.h(2); qc.ccx(0, 1, 2); qc.h(2)\n"
            "        qc.x(1)\n"
            "        qc.h([0, 1, 2]); qc.x([0, 1, 2])\n"
            "        qc.h(2); qc.ccx(0, 1, 2); qc.h(2)\n"
            "        qc.x([0, 1, 2]); qc.h([0, 1, 2])\n"
            "    return qc\n"
        ),
        grader_script=(
            "from qiskit.quantum_info import Statevector\n"
            "fn = ns.get('build_grover_101')\n"
            "probs = Statevector.from_instruction(fn()).probabilities_dict()\n"
            "check('P(|101⟩) > 0.94 en 2 iteraciones (~0.9453)', 'P(|101⟩) > 0.94 in 2 iterations (~0.9453)', lambda: probs.get('101', 0.0) > 0.94)\n"
        ),
    ),
    CodingChallenge(
        id="ex-hw-dispersive-t2",
        kind="exercise",
        track_id="spec-hardware",
        lesson_id="hw-superconducting",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 27 · Cálculo de Desfase Puro T_φ y Decaimiento de Coherencia Ramsey",
            en="Exercise 27 · Pure Dephasing T_φ & Ramsey Off-Diagonal Coherence Decay",
        ),
        prompt=BiText(
            es="Implementa: (1) `pure_dephasing_tphi(t1_us, t2_us)` resolviendo $\\frac{1}{T_2} = \\frac{1}{2T_1} + \\frac{1}{T_\\phi}$ (devolviendo `float('inf')` si $T_2 \\ge 2T_1$); y (2) `ramsey_coherence_abs(t1_us, t2_us, wait_us)` ejecutando una puerta `id` ruidosa sobre `|+⟩` con `thermal_relaxation_error` durante `wait_us` en `AerSimulator(method='density_matrix')` y devolviendo `float(abs(rho[0, 1]))`.",
            en="Implement: (1) `pure_dephasing_tphi(t1_us, t2_us)` solving $1/T_2 = 1/(2T_1) + 1/T_\\phi$ (returning `float('inf')` when $T_2 \\ge 2T_1$); and (2) `ramsey_coherence_abs(t1_us, t2_us, wait_us)` simulating `|+⟩` through a noisy `id` gate using `thermal_relaxation_error` in `AerSimulator(method='density_matrix')` and returning `float(abs(rho[0, 1]))`.",
        ),
        milestones=[
            BiText(es="Extraer T_φ desde T1 y T2 manejando el límite T2 = 2·T1", en="Solve T_φ from T1 & T2 respecting T2 = 2·T1 boundary"),
            BiText(es="Simular decaimiento |ρ₀₁| ≈ 0.5·exp(-t/T2) en Aer density_matrix", en="Simulate |ρ₀₁| ≈ 0.5·exp(-t/T2) decay in Aer density_matrix"),
        ],
        hints=[
            BiText(es="`rate_phi = (1.0 / t2_us) - (1.0 / (2.0 * t1_us))`; si `rate_phi <= 1e-12`, retorna `float('inf')`.", en="`rate_phi = (1.0 / t2_us) - (1.0 / (2.0 * t1_us))`; return `float('inf')` if `<= 1e-12`."),
            BiText(es="Recuerda pasar tiempos en nanosegundos (`* 1000.0`) a `thermal_relaxation_error(t1_ns, t2_ns, wait_ns)`.", en="Pass nanosecond units (`* 1000.0`) into `thermal_relaxation_error(t1_ns, t2_ns, wait_ns)`."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n"
            "from qiskit_aer import AerSimulator\n"
            "from qiskit_aer.noise import NoiseModel, thermal_relaxation_error\n"
            "from qiskit.quantum_info import DensityMatrix\n\n"
            "def pure_dephasing_tphi(t1_us: float, t2_us: float) -> float:\n"
            "    # TODO: solve 1/T2 = 1/(2*T1) + 1/T_phi\n"
            "    return 0.0\n\n"
            "def ramsey_coherence_abs(t1_us: float, t2_us: float, wait_us: float) -> float:\n"
            "    # TODO: simulate |+> under thermal_relaxation_error on 'id' and return |rho[0,1]|\n"
            "    return 0.0\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n"
            "from qiskit_aer import AerSimulator\n"
            "from qiskit_aer.noise import NoiseModel, thermal_relaxation_error\n"
            "from qiskit.quantum_info import DensityMatrix\n\n"
            "def pure_dephasing_tphi(t1_us: float, t2_us: float) -> float:\n"
            "    eff_t2 = min(t2_us, 2.0 * t1_us)\n"
            "    rate_phi = (1.0 / eff_t2) - (1.0 / (2.0 * t1_us))\n"
            "    if rate_phi <= 1e-12:\n"
            "        return float('inf')\n"
            "    return float(1.0 / rate_phi)\n\n"
            "def ramsey_coherence_abs(t1_us: float, t2_us: float, wait_us: float) -> float:\n"
            "    eff_t2 = min(t2_us, 2.0 * t1_us)\n"
            "    nm = NoiseModel()\n"
            "    nm.add_all_qubit_quantum_error(\n"
            "        thermal_relaxation_error(t1_us * 1000.0, eff_t2 * 1000.0, wait_us * 1000.0), ['id']\n"
            "    )\n"
            "    qc = QuantumCircuit(1); qc.h(0); qc.id(0)\n"
            "    qc.save_density_matrix()\n"
            "    res = AerSimulator(method='density_matrix', noise_model=nm).run(qc).result()\n"
            "    rho = DensityMatrix(res.data(0)['density_matrix']).data\n"
            "    return float(abs(rho[0, 1]))\n"
        ),
        grader_script=(
            "import math\n"
            "f_t = ns.get('pure_dephasing_tphi'); f_c = ns.get('ramsey_coherence_abs')\n"
            "check('T_phi exacto (T1=100, T2=100 -> 200)', 'Exact T_phi (T1=100, T2=100 -> 200)', lambda: abs(f_t(100.0, 100.0) - 200.0) < 1e-5)\n"
            "coh = f_c(100.0, 80.0, 40.0)\n"
            "check('Coherencia |ρ₀₁| ≈ 0.5*exp(-40/80)', 'Off-diagonal coherence |ρ₀₁| ≈ 0.5*exp(-0.5)', lambda: abs(coh - 0.5 * math.exp(-0.5)) < 1e-3)\n"
        ),
    ),
    CodingChallenge(
        id="ex-sw-pauli-twirling",
        kind="exercise",
        track_id="spec-software",
        lesson_id="sw-mitigation-hpc",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 28 · Pauli Twirling sobre Compuerta CNOT",
            en="Exercise 28 · Constructing Equivalent Pauli-Twirled CNOT Circuits",
        ),
        prompt=BiText(
            es="El **Pauli Twirling** inserta Paulis aleatorias antes y después de `CX` cuyo producto ideal deja la `CX` inalterada (salvo fase global). Implementa `twirl_cx_variants()` devolviendo una lista de **4 circuitos distintos** de 2 qubits (con distinta firma de compuertas), todos equivalentes a `CX(0, 1)` bajo `Operator.equiv`.",
            en="**Pauli Twirling** wraps a noisy `CX(0, 1)` with before/after single-qubit Paulis preserving ideal `CX` logic up to global phase. Implement `twirl_cx_variants()` returning **4 distinct** 2-qubit `QuantumCircuit` objects whose gate counts/names differ yet every single one equals `CX(0, 1)` via `Operator.equiv`.",
        ),
        milestones=[
            BiText(es="Construir 4 identidades de conjugación Pauli alrededor de CX(0,1)", en="Construct 4 distinct Pauli conjugation identities around CX(0,1)"),
            BiText(es="Verificar equivalencia unitaria exacta con Operator(cx).equiv", en="Verify unitary equivalence via Operator(cx).equiv"),
        ],
        hints=[
            BiText(es="Recuerda identidades de conjugación CNOT (q0=control, q1=target): `X₀ CX = CX (X₀ X₁)`, `Z₁ CX = CX (Z₀ Z₁)`, `Z₀ CX = CX Z₀`, `X₁ CX = CX X₁`.", en="Useful CNOT Pauli identities: `(X₀) CX (X₀ X₁) ≡ CX`, `(Z₁) CX (Z₀ Z₁) ≡ CX`, `(Z₀) CX (Z₀) ≡ CX`, `(X₁) CX (X₁) ≡ CX`."),
            BiText(es="Devuelve 4 `QuantumCircuit(2)` distintos con esas puertas pre/post alrededor de `qc.cx(0, 1)`; `Operator(qc).equiv(Operator(cx))` ignorará fases globales.", en="Return 4 distinct `QuantumCircuit(2)` objects with those pre/post single-qubit gates wrapping `qc.cx(0, 1)`."),
        ],
        starter_code=(
            "from qiskit import QuantumCircuit\n\n"
            "def twirl_cx_variants() -> list[QuantumCircuit]:\n"
            "    # TODO: return 4 distinct Pauli-twirled QuantumCircuit(2) equivalent to CX(0,1)\n"
            "    return []\n"
        ),
        reference_solution=(
            "from qiskit import QuantumCircuit\n\n"
            "def twirl_cx_variants() -> list[QuantumCircuit]:\n"
            "    specs = [\n"
            "        (['x0'], ['x0', 'x1']),\n"
            "        (['z1'], ['z0', 'z1']),\n"
            "        (['z0'], ['z0']),\n"
            "        (['x1'], ['x1']),\n"
            "    ]\n"
            "    out = []\n"
            "    for pre, post in specs:\n"
            "        qc = QuantumCircuit(2)\n"
            "        for op in pre:\n"
            "            if op[0] == 'x': qc.x(int(op[1]))\n"
            "            else: qc.z(int(op[1]))\n"
            "        qc.cx(0, 1)\n"
            "        for op in post:\n"
            "            if op[0] == 'x': qc.x(int(op[1]))\n"
            "            else: qc.z(int(op[1]))\n"
            "        out.append(qc)\n"
            "    return out\n"
        ),
        grader_script=(
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Operator\n"
            "fn = ns.get('twirl_cx_variants')\n"
            "circs = fn()\n"
            "ref = QuantumCircuit(2); ref.cx(0, 1); op_ref = Operator(ref)\n"
            "check('Exactamente 4 circuitos distintos equivalentes a CX(0,1)', '4 distinct circuits equivalent to CX(0,1)', lambda: len(circs) == 4 and len({tuple((i.operation.name, tuple(c.find_bit(q).index for q in i.qubits)) for i in c.data) for c in circs}) == 4 and all(Operator(c).equiv(op_ref) for c in circs))\n"
        ),
    ),
    CodingChallenge(
        id="ex-qml-data-reuploading",
        kind="exercise",
        track_id="spec-qml",
        lesson_id="qml-pqc-kernels-shift",
        difficulty="intermediate",
        estimated_minutes=15,
        title=BiText(
            es="Ejercicio 29 · Matriz de Gram del Kernel Cuántico con Data Re-Uploading",
            en="Exercise 29 · Data Re-Uploading Quantum Kernel Gram Matrix",
        ),
        prompt=BiText(
            es="Implementa `quantum_kernel_matrix(xs)` dado el feature map de 2 capas `for _ in range(2): ry(x, 0); ry(2*x, 1); cx(0, 1)` sobre `QuantumCircuit(2)`. Devuelve la matriz de Gram simétrica $K_{ij} = |\\langle\\Phi(x_i)|\\Phi(x_j)\\rangle|^2$.",
            en="Implement `quantum_kernel_matrix(xs)` for the 2-layer data re-uploading map `for _ in range(2): ry(x, 0); ry(2*x, 1); cx(0, 1)` on `QuantumCircuit(2)`. Return the symmetric Gram matrix $K_{ij} = |\\langle\\Phi(x_i)|\\Phi(x_j)\\rangle|^2$.",
        ),
        milestones=[
            BiText(es="Codificar datos clásicos con capas de Data Re-Uploading", en="Encode classical inputs via 2-layer Data Re-Uploading"),
            BiText(es="Calcular matriz PSD con diagonal unitaria K_ii == 1.0", en="Compute symmetric kernel matrix with unit diagonal K_ii == 1.0"),
        ],
        hints=[
            BiText(es="Crea una función auxiliar `fmap(x)` con dos iteraciones de `ry(x, 0); ry(2*x, 1); cx(0, 1)`.", en="Define helper `fmap(x)` applying two layers of `ry(x, 0); ry(2*x, 1); cx(0, 1)`."),
            BiText(es="Usa `svs = [Statevector.from_instruction(fmap(x)).data for x in xs]` y `abs(np.vdot(svs[i], svs[j])) ** 2`.", en="Evaluate `svs = [Statevector.from_instruction(fmap(x)).data for x in xs]` and compute `abs(np.vdot(svs[i], svs[j])) ** 2`."),
        ],
        starter_code=(
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "def quantum_kernel_matrix(xs):\n"
            "    # TODO: return symmetric Gram matrix K_ij = |<Phi(xi)|Phi(xj)>|^2\n"
            "    return np.zeros((len(xs), len(xs)), dtype=float)\n"
        ),
        reference_solution=(
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "def quantum_kernel_matrix(xs):\n"
            "    svs = []\n"
            "    for x in xs:\n"
            "        qc = QuantumCircuit(2)\n"
            "        for _ in range(2):\n"
            "            qc.ry(float(x), 0)\n"
            "            qc.ry(2.0 * float(x), 1)\n"
            "            qc.cx(0, 1)\n"
            "        svs.append(Statevector.from_instruction(qc).data)\n"
            "    n = len(xs)\n"
            "    K = np.zeros((n, n), dtype=float)\n"
            "    for i in range(n):\n"
            "        for j in range(n):\n"
            "            K[i, j] = float(abs(np.vdot(svs[i], svs[j])) ** 2)\n"
            "    return K\n"
        ),
        grader_script=(
            "import numpy as np\n"
            "fn = ns.get('quantum_kernel_matrix')\n"
            "K = fn([0.0, 0.7, 1.5])\n"
            "check('Matriz simétrica con diagonal 1.0 y 0 < K_01 < 1', 'Symmetric matrix with 1.0 diagonal and 0 < K_01 < 1', lambda: K.shape == (3, 3) and np.allclose(np.diag(K), 1.0) and np.allclose(K, K.T) and 0.0 < K[0, 1] < 0.99)\n"
        ),
    ),
    CodingChallenge(
        id="ex-qec-stim-memory",
        kind="exercise",
        track_id="spec-qec",
        lesson_id="qec-surface-threshold",
        difficulty="intermediate",
        estimated_minutes=20,
        title=BiText(
            es="Ejercicio 30 · Memoria Surface Code con Stim + PyMatching MWPM",
            en="Exercise 30 · Rotated Surface Code Memory via Stim + PyMatching MWPM",
        ),
        prompt=BiText(
            es=(
                "Usa el simulador Clifford rápido **Stim** y el decodificador MWPM **PyMatching** para evaluar un experimento real de "
                "memoria en Surface Code rotado (`surface_code:rotated_memory_z`). Implementa "
                "`stim_surface_logical_rate(distance: int, noise: float, shots: int = 1000, seed: int = 42) -> float` usando `rounds=distance`, "
                "ruido de circuito `noise` (`after_clifford_depolarization`, `after_reset_flip_probability`, `before_measure_flip_probability`, "
                "`before_round_data_depolarization`), extrayendo el `detector_error_model(decompose_errors=True)` y devolviendo la tasa de error lógico."
            ),
            en=(
                "Use Google's fast stabilizer simulator **Stim** and **PyMatching** MWPM decoder to benchmark a circuit-level rotated Surface Code memory (`surface_code:rotated_memory_z`). "
                "Implement `stim_surface_logical_rate(distance: int, noise: float, shots: int = 1000, seed: int = 42) -> float` with `rounds=distance`, "
                "noise parameter `noise` on gates/resets/measurements/rounds, `detector_error_model(decompose_errors=True)`, and return the decoded logical error rate."
            ),
        ),
        milestones=[
            BiText(
                es="Generar circuito de memoria Stim rotado con DEM descompuesto para PyMatching.",
                en="Generate rotated Stim memory circuit with decomposed DEM for PyMatching.",
            ),
            BiText(
                es="Muestrear síndromes + observables y verificar tasa baja (< 2.5%) a p=0.002 vs alta a p=0.02.",
                en="Sample detectors + observables and confirm low rate (< 2.5%) at p=0.002 vs degraded rate at p=0.02.",
            ),
        ],
        hints=[
            BiText(
                es="Construye `dem = circuit.detector_error_model(decompose_errors=True)` y `matcher = pymatching.Matching.from_detector_error_model(dem)`.",
                en="Build `dem = circuit.detector_error_model(decompose_errors=True)` and `matcher = pymatching.Matching.from_detector_error_model(dem)`.",
            ),
            BiText(
                es="Muestrea con `dets, obs = circuit.compile_detector_sampler(seed=seed).sample(shots=shots, separate_observables=True)` y calcula `float(np.mean(np.any(matcher.decode_batch(dets) != obs, axis=1)))`.",
                en="Sample via `dets, obs = circuit.compile_detector_sampler(seed=seed).sample(shots=shots, separate_observables=True)` and return `float(np.mean(np.any(matcher.decode_batch(dets) != obs, axis=1)))`.",
            ),
        ],
        starter_code=(
            "import numpy as np\n"
            "import stim\n"
            "import pymatching\n\n"
            "def stim_surface_logical_rate(distance: int, noise: float, shots: int = 1000, seed: int = 42) -> float:\n"
            "    # TODO: build rotated_memory_z Stim circuit, decode DEM with PyMatching, return logical error rate\n"
            "    return 1.0\n"
        ),
        reference_solution=(
            "import numpy as np\n"
            "import stim\n"
            "import pymatching\n\n"
            "def stim_surface_logical_rate(distance: int, noise: float, shots: int = 1000, seed: int = 42) -> float:\n"
            "    circuit = stim.Circuit.generated(\n"
            "        'surface_code:rotated_memory_z',\n"
            "        rounds=distance,\n"
            "        distance=distance,\n"
            "        after_clifford_depolarization=noise,\n"
            "        after_reset_flip_probability=noise,\n"
            "        before_measure_flip_probability=noise,\n"
            "        before_round_data_depolarization=noise,\n"
            "    )\n"
            "    dem = circuit.detector_error_model(decompose_errors=True)\n"
            "    matcher = pymatching.Matching.from_detector_error_model(dem)\n"
            "    sampler = circuit.compile_detector_sampler(seed=seed)\n"
            "    dets, obs = sampler.sample(shots=shots, separate_observables=True)\n"
            "    preds = matcher.decode_batch(dets)\n"
            "    return float(np.mean(np.any(preds != obs, axis=1)))\n"
        ),
        grader_script=(
            "fn = ns.get('stim_surface_logical_rate')\n"
            "r_low = fn(3, 0.002, 1000, 42)\n"
            "r_high = fn(3, 0.02, 1000, 42)\n"
            "check('Tasa lógica < 2.5% a p=0.002', 'Logical rate < 2.5% at p=0.002', lambda: 0.0 <= r_low < 0.025)\n"
            "check('Incremento significativo de errores lógicos a p=0.02', 'Significant logical error rise at p=0.02', lambda: r_high > r_low + 0.05)\n"
        ),
    ),
    CodingChallenge(
        id="ex-pre0-complex-euler",
        kind="exercise",
        track_id="core-pre0",
        lesson_id="pre0-complex-argand",
        difficulty="beginner",
        estimated_minutes=10,
        title=BiText(
            es="Ejercicio Pre-0.1 · Fasores de Euler e Interferencia Compleja",
            en="Exercise Pre-0.1 · Euler Phasors & Complex Interference",
        ),
        prompt=BiText(
            es=(
                "Implementa dos funciones fundamentales de amplitudes complejas: "
                "(1) `euler_phasor(theta: float) -> complex` devolviendo $e^{i\\theta} = \\cos\\theta + i\\sin\\theta$; y "
                "(2) `interference_prob(z1: complex, z2: complex) -> float` devolviendo el módulo al cuadrado $|z_1 + z_2|^2$ "
                "(asegúrate de usar el módulo conjugado real, nunca la parte real de $(z_1+z_2)^2$)."
            ),
            en=(
                "Implement two core complex-amplitude helpers: "
                "(1) `euler_phasor(theta: float) -> complex` returning $e^{i\\theta} = \\cos\\theta + i\\sin\\theta$; and "
                "(2) `interference_prob(z1: complex, z2: complex) -> float` returning the squared modulus $|z_1 + z_2|^2$ "
                "(ensure you compute conjugated modulus squared, never the real part of $(z_1+z_2)^2$)."
            ),
        ),
        milestones=[
            BiText(es="Calcular e^{i theta} usando trigonometría o cmath.exp.", en="Compute e^{i theta} via trigonometry or cmath.exp."),
            BiText(es="Sumar amplitudes complejas antes de elevar |z1 + z2| al cuadrado.", en="Sum complex amplitudes first before squaring |z1 + z2|."),
        ],
        hints=[
            BiText(es="Usa `complex(math.cos(theta), math.sin(theta))` o `cmath.exp(1j * theta)`.", en="Use `complex(math.cos(theta), math.sin(theta))` or `cmath.exp(1j * theta)`."),
            BiText(es="Calcula `float(abs(complex(z1) + complex(z2)) ** 2)`.", en="Return `float(abs(complex(z1) + complex(z2)) ** 2)`."),
        ],
        starter_code=(
            "import cmath\n"
            "import math\n\n"
            "def euler_phasor(theta: float) -> complex:\n"
            "    # TODO: return e^(i * theta)\n"
            "    return 0j\n\n"
            "def interference_prob(z1: complex, z2: complex) -> float:\n"
            "    # TODO: return |z1 + z2|^2\n"
            "    return -1.0\n"
        ),
        reference_solution=(
            "import cmath\n"
            "import math\n\n"
            "def euler_phasor(theta: float) -> complex:\n"
            "    return complex(math.cos(theta), math.sin(theta))\n\n"
            "def interference_prob(z1: complex, z2: complex) -> float:\n"
            "    total = complex(z1) + complex(z2)\n"
            "    return float(abs(total) ** 2)\n"
        ),
        grader_script=(
            "import math\n"
            "ep = ns.get('euler_phasor'); ip = ns.get('interference_prob')\n"
            "check('euler_phasor(pi) == -1', 'euler_phasor(pi) == -1', lambda: abs(ep(math.pi) - (-1.0 + 0j)) < 1e-6)\n"
            "check('euler_phasor(pi/2) == i', 'euler_phasor(pi/2) == i', lambda: abs(ep(math.pi / 2.0) - 1j) < 1e-6)\n"
            "check('Interferencia destructiva a 180 deg', 'Destructive interference at 180 deg', lambda: abs(ip(0.5 + 0.5j, -0.5 - 0.5j)) < 1e-9)\n"
            "check('Módulo al cuadrado sobre imaginario puro |i/sqrt(2)|^2 = 0.5', 'Squared modulus on pure imaginary |i/sqrt(2)|^2 = 0.5', lambda: abs(ip(1j / math.sqrt(2.0), 0.0) - 0.5) < 1e-6)\n"
        ),
    ),
    CodingChallenge(
        id="ex-pre0-matrix-columns",
        kind="exercise",
        track_id="core-pre0",
        lesson_id="pre0-vectors-matrices",
        difficulty="beginner",
        estimated_minutes=12,
        title=BiText(
            es="Ejercicio Pre-0.2 · Construcción de Operadores por Columnas y Cambio de Base X",
            en="Exercise Pre-0.2 · Column-Wise Operator Assembly & X-Basis Change",
        ),
        prompt=BiText(
            es=(
                "Toda matriz 2×2 queda definida por las imágenes de $|0\\rangle$ (columna 0) y $|1\\rangle$ (columna 1). "
                "Implementa: (1) `operator_from_basis_images(col0, col1)` devolviendo la matriz `np.ndarray` de forma `(2, 2)` cuyas columnas son `col0` y `col1`; y "
                "(2) `change_to_x_basis(v)` aplicando la compuerta Hadamard $H$ sobre el vector 2D `v` para expresar sus amplitudes en la base $\\{|+\\rangle, |-\\rangle\\}$."
            ),
            en=(
                "Any 2×2 operator is uniquely determined by the images of $|0\\rangle$ (column 0) and $|1\\rangle$ (column 1). "
                "Implement: (1) `operator_from_basis_images(col0, col1)` returning the `(2, 2)` complex `np.ndarray` with columns `col0` and `col1`; and "
                "(2) `change_to_x_basis(v)` applying the Hadamard gate $H$ to 2D vector `v` to express its coordinates in the $\\{|+\\rangle, |-\\rangle\\}$ basis."
            ),
        ),
        milestones=[
            BiText(es="Ensamblar matriz 2x2 colocando col0 y col1 como vectores columna.", en="Stack col0 and col1 vertically as columns of a (2, 2) matrix."),
            BiText(es="Transformar coordenadas de base Z a base X mediante H @ v.", en="Transform Z-basis coordinates to X-basis coordinates via H @ v."),
        ],
        hints=[
            BiText(es="Usa `np.column_stack([np.asarray(col0, dtype=complex), np.asarray(col1, dtype=complex)])`.", en="Use `np.column_stack([np.asarray(col0, dtype=complex), np.asarray(col1, dtype=complex)])`."),
            BiText(es="La matriz Hadamard es `H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2.0)` y multiplicas con `H @ v`.", en="Hadamard is `H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2.0)` and you return `H @ np.asarray(v, dtype=complex)`."),
        ],
        starter_code=(
            "import numpy as np\n\n"
            "def operator_from_basis_images(col0, col1) -> np.ndarray:\n"
            "    # TODO: assemble (2, 2) complex matrix with columns col0, col1\n"
            "    return np.zeros((2, 2), dtype=complex)\n\n"
            "def change_to_x_basis(v) -> np.ndarray:\n"
            "    # TODO: return coordinates H @ v in {|+>, |->}\n"
            "    return np.zeros(2, dtype=complex)\n"
        ),
        reference_solution=(
            "import math\n"
            "import numpy as np\n\n"
            "def operator_from_basis_images(col0, col1) -> np.ndarray:\n"
            "    c0 = np.asarray(col0, dtype=complex).reshape(2)\n"
            "    c1 = np.asarray(col1, dtype=complex).reshape(2)\n"
            "    return np.column_stack([c0, c1])\n\n"
            "def change_to_x_basis(v) -> np.ndarray:\n"
            "    H = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / math.sqrt(2.0)\n"
            "    vec = np.asarray(v, dtype=complex).reshape(2)\n"
            "    return H @ vec\n"
        ),
        grader_script=(
            "import math, numpy as np\n"
            "fn_op = ns.get('operator_from_basis_images')\n"
            "fn_xb = ns.get('change_to_x_basis')\n"
            "X_mat = fn_op([0, 1], [1, 0])\n"
            "check('Columnas [0,1] y [1,0] producen matriz Pauli-X', 'Columns [0,1] & [1,0] produce Pauli-X', lambda: X_mat.shape == (2, 2) and np.allclose(X_mat @ [1, 0], [0, 1]) and np.allclose(X_mat @ [0, 1], [1, 0]))\n"
            "plus = np.array([1.0, 1.0]) / math.sqrt(2.0)\n"
            "minus = np.array([1.0, -1.0]) / math.sqrt(2.0)\n"
            "check('|+> en base X es [1, 0]', '|+> in X-basis maps to [1, 0]', lambda: np.allclose(fn_xb(plus), [1.0, 0.0]))\n"
            "check('|-> en base X es [0, 1]', '|-> in X-basis maps to [0, 1]', lambda: np.allclose(fn_xb(minus), [0.0, 1.0]))\n"
        ),
    ),
    CodingChallenge(
        id="ex-pre0-numpy-toolkit",
        kind="exercise",
        track_id="core-pre0",
        lesson_id="pre0-python-numpy-lab",
        difficulty="beginner",
        estimated_minutes=12,
        title=BiText(
            es="Ejercicio Pre-0.3 · Producto Interno Conjugado y Producto Tensorial en NumPy",
            en="Exercise Pre-0.3 · Conjugated Inner Product & Tensor Product in NumPy",
        ),
        prompt=BiText(
            es=(
                "Construye tus dos utilidades cuánticas en NumPy puro: "
                "(1) `dirac_inner(phi, psi) -> complex` calculando $\\langle\\phi|\\psi\\rangle$ con conjugación compleja correcta del bra izquierdo; y "
                "(2) `two_qubit_product(a, b) -> np.ndarray` normalizando cada vector de 1 qubit y devolviendo el estado compuesto $|a\\rangle \\otimes |b\\rangle$ de dimensión 4."
            ),
            en=(
                "Build two foundational quantum NumPy helpers: "
                "(1) `dirac_inner(phi, psi) -> complex` computing $\\langle\\phi|\\psi\\rangle$ with proper complex conjugation on the left bra; and "
                "(2) `two_qubit_product(a, b) -> np.ndarray` normalizing each 1-qubit vector and returning the normalized 4D composite vector $|a\\rangle \\otimes |b\\rangle$."
            ),
        ),
        milestones=[
            BiText(es="Usar np.vdot (no np.dot) para conjugar <phi| correctamente.", en="Use np.vdot (never np.dot) to conjugate <phi| properly."),
            BiText(es="Normalizar a y b antes de aplicar np.kron para devolver un estado de 4 amplitudes.", en="Normalize a and b before np.kron to output a unit 4-amplitude ket."),
        ],
        hints=[
            BiText(es="`complex(np.vdot(np.asarray(phi, dtype=complex), np.asarray(psi, dtype=complex)))`.", en="`complex(np.vdot(np.asarray(phi, dtype=complex), np.asarray(psi, dtype=complex)))`."),
            BiText(es="Divide cada vector por `np.linalg.norm(...)` y luego retorna `np.kron(a_norm, b_norm)`.", en="Divide each vector by `np.linalg.norm(...)` then return `np.kron(a_norm, b_norm)`."),
        ],
        starter_code=(
            "import numpy as np\n\n"
            "def dirac_inner(phi, psi) -> complex:\n"
            "    # TODO: return <phi|psi> conjugating phi\n"
            "    return 0j\n\n"
            "def two_qubit_product(a, b) -> np.ndarray:\n"
            "    # TODO: normalize a and b, return np.kron(a_norm, b_norm)\n"
            "    return np.zeros(4, dtype=complex)\n"
        ),
        reference_solution=(
            "import numpy as np\n\n"
            "def dirac_inner(phi, psi) -> complex:\n"
            "    v_phi = np.asarray(phi, dtype=complex).reshape(-1)\n"
            "    v_psi = np.asarray(psi, dtype=complex).reshape(-1)\n"
            "    return complex(np.vdot(v_phi, v_psi))\n\n"
            "def two_qubit_product(a, b) -> np.ndarray:\n"
            "    va = np.asarray(a, dtype=complex).reshape(2)\n"
            "    vb = np.asarray(b, dtype=complex).reshape(2)\n"
            "    va = va / np.linalg.norm(va)\n"
            "    vb = vb / np.linalg.norm(vb)\n"
            "    return np.kron(va, vb)\n"
        ),
        grader_script=(
            "import math, numpy as np\n"
            "fn_in = ns.get('dirac_inner'); fn_pr = ns.get('two_qubit_product')\n"
            "plus_i = np.array([1.0, 1j]) / math.sqrt(2.0)\n"
            "minus_i = np.array([1.0, -1j]) / math.sqrt(2.0)\n"
            "check('|<+i|+i>| == 1 (conjuga bra)', '<+i|+i> == 1 (bra conjugated)', lambda: abs(fn_in(plus_i, plus_i) - 1.0) < 1e-6)\n"
            "check('<+i|-i> == 0 (ortogonales)', '<+i|-i> == 0 (orthogonal)', lambda: abs(fn_in(plus_i, minus_i)) < 1e-6)\n"
            "st = fn_pr([1, 1], [0, 1j])\n"
            "expected = np.array([0.0, 1j, 0.0, 1j]) / math.sqrt(2.0)\n"
            "check('Producto tensorial normalizado de 4 amplitudes', 'Normalized 4D Kronecker product', lambda: st.shape == (4,) and np.allclose(st, expected))\n"
        ),
    ),
]
