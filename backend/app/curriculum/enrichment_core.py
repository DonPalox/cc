"""Deep pedagogical enrichments (checkpoints, pitfalls, code, expanded quizzes) for Core Phases 0-2."""

from __future__ import annotations

from typing import Any

from app.curriculum.schema import BiText, LessonSection, QuizQuestion

CORE_ENRICHMENTS: dict[str, dict[str, Any]] = {
    # =========================================================================
    # PHASE 0 — MATHEMATICAL FOUNDATIONS
    # =========================================================================
    "math-complex-braket": {
        "section1_checkpoint": QuizQuestion(
            id="chk-complex-cancel",
            prompt=BiText(
                es="Comprueba antes de seguir: si dos caminos cuánticos llegan al estado |1⟩ con amplitudes +1/√2 y −1/√2, ¿cuál es la probabilidad total de observar |1⟩?",
                en="Quick Check: if two quantum paths reach |1⟩ with amplitudes +1/√2 and −1/√2, what is the total probability of observing |1⟩?",
            ),
            options=[
                BiText(
                    es="1.0, porque se suman las probabilidades clásicas |+1/√2|² + |−1/√2|²",
                    en="1.0, by adding classical squared weights |+1/√2|² + |−1/√2|²",
                ),
                BiText(
                    es="0.5, igual al promedio aritmético de los dos módulos al cuadrado",
                    en="0.5, taking the average magnitude squared of both paths",
                ),
                BiText(
                    es="0.0, por interferencia destructiva de amplitudes antes de medir",
                    en="0.0, due to destructive amplitude interference before squaring",
                ),
            ],
            correct_index=2,
            explanation=BiText(
                es="Primero sumas amplitudes complejas: (+1/√2) + (−1/√2) = 0, luego |0|² = 0. Así cancelan caminos erróneos los algoritmos cuánticos.",
                en="First sum complex amplitudes: (+1/√2) + (−1/√2) = 0, then |0|² = 0. Quantum algorithms exploit this cancellation.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="4. Trampas Frecuentes y Verificación Mental en Dirac",
                    en="4. Common Pitfalls & Dirac Mental Checks",
                ),
                body=BiText(
                    es="Al empezar desde cero hay tres errores clásicos en notación de Dirac:\n* **Olvidar conjugar al pasar de ket a bra**: para $|\\psi\\rangle = (1, i)^T/\\sqrt{2}$, $\\langle\\psi|$ es $(1, -i)/\\sqrt{2}$, **nunca** $(1, i)/\\sqrt{2}$. De otro modo $\\langle\\psi|\\psi\\rangle$ daría $(1 - 1)/2 = 0$ en lugar de $1$.\n* **Usar `np.dot` en lugar de `np.vdot`**: en NumPy `np.dot(a, b)` NO conjuga `a`; para $\\langle\\psi|\\phi\\rangle$ usa siempre `np.vdot(psi, phi)` (que sí conjuga el primer argumento).\n* **Confundir $|\\psi\\rangle\\langle\\phi|$ (outer product) con $\\langle\\psi|\\phi\\rangle$ (inner product)**: si el bra va primero (`<a|b>`), es un **escalar** complejo; si el ket va primero (`|a><b|`), es una **matriz** (como el proyector $|0\\rangle\\langle 0|$).",
                    en="Beginners commonly encounter three classic pitfalls in Dirac notation:\n* **Forgetting conjugation when switching from ket to bra**: if $|\\psi\\rangle = (1, i)^T/\\sqrt{2}$, then $\\langle\\psi| = (1, -i)/\\sqrt{2}$—otherwise $\\langle\\psi|\\psi\\rangle$ would mistakenly vanish to $0$ instead of equaling $1$.\n* **`np.dot` vs. `np.vdot`**: NumPy's `np.dot(a, b)` does NOT conjugate `a`; always call `np.vdot(psi, phi)` for the inner product $\\langle\\psi|\\phi\\rangle$.\n* **Inner vs. Outer products**: bra-first `⟨a|b⟩` evaluates to a complex **scalar** overlap, whereas ket-first `|a⟩⟨b|` forms an **operator matrix** (such as projector $|0\\rangle\\langle 0|$).",
                ),
                equations=[
                    r"\langle a | b \rangle \in \mathbb{C} \text{ (Escalar)} \quad \text{vs.} \quad |a\rangle\langle b| \in \mathbb{C}^{N \times N} \text{ (Operador)}",
                ],
                checkpoint=QuizQuestion(
                    id="chk-complex-outer",
                    prompt=BiText(
                        es="¿Qué tipo de objeto matemático representa |+⟩⟨+| en ℂ²?",
                        en="What kind of mathematical object is |+⟩⟨+| in ℂ²?",
                    ),
                    options=[
                        BiText(
                            es="Una matriz 2×2 hermítica (proyector ortogonal sobre |+⟩)",
                            en="A Hermitian 2×2 matrix (orthogonal projector onto |+⟩)",
                        ),
                        BiText(
                            es="Un escalar complejo real igual a 1.0 por normalización",
                            en="A normalized real scalar strictly equal to 1.0 everywhere",
                        ),
                        BiText(
                            es="Un vector columna de 4 dimensiones en el espacio compuesto",
                            en="A 4-dimensional column vector in composite Hilbert space",
                        ),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="|ψ⟩ (2×1) multiplicado por ⟨ψ| (1×2) genera una matriz 2×2 hermítica de rango 1.",
                        en="Column |ψ⟩ (2×1) times row ⟨ψ| (1×2) yields a rank-1 Hermitian 2×2 projector matrix.",
                    ),
                ),
            ),
        ],
    },
    "math-tensor-products": {
        "section1_checkpoint": QuizQuestion(
            id="chk-tensor-params",
            prompt=BiText(
                es="Comprueba antes de seguir: un estado SEPARABLE de n qubits se especifica con O(n) parámetros. ¿Por qué un estado cuántico GENERAL entrelazado requiere O(2^n)?",
                en="Quick Check: a SEPARABLE n-qubit state needs only O(n) parameters. Why does a GENERAL entangled n-qubit state require O(2^n)?",
            ),
            options=[
                BiText(
                    es="Porque cada qubit aislado exige al menos 2^n bits clásicos para medirse",
                    en="Because each isolated single qubit requires 2^n classical bits on readout",
                ),
                BiText(
                    es="Porque el producto tensorial ⊗ suma las dimensiones de entrada 2 + 2 + …",
                    en="Because tensor multiplication adds input Hilbert dimensions 2 + 2 + …",
                ),
                BiText(
                    es="Porque los estados generales en (ℂ²)^{⊗n} no factorizan y poseen 2^n−1 amplitudes independientes",
                    en="Because general states in (ℂ²)^{⊗n} do not factorize, needing 2^n−1 independent amplitudes",
                ),
            ],
            correct_index=2,
            explanation=BiText(
                es="La magia y dificultad del entrelazamiento nace de las correlaciones en el espacio exponencial de dimensión 2^n que ningún producto |ψ₁⟩⊗…⊗|ψₙ⟩ puede capturar.",
                en="Entanglement unlocks the full 2^n-dimensional Hilbert space, impossible to compress into factorized single-qubit states.",
            ),
        ),
        "section3_code": (
            "import numpy as np\n\n"
            "plus = np.array([1, 1], dtype=complex) / np.sqrt(2)\n"
            "one = np.array([0, 1], dtype=complex)\n"
            "prod = np.kron(plus, one)\n"
            "bell = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)\n"
            "print('Product det c00*c11 - c01*c10 =', abs(prod[0]*prod[3] - prod[1]*prod[2]))\n"
            "print('Bell    det c00*c11 - c01*c10 =', abs(bell[0]*bell[3] - bell[1]*bell[2]))\n"
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="4. Orden de Qubits (Big-Endian vs. Qiskit Little-Endian) y Trampas Clásicas",
                    en="4. Qubit Ordering (Physics Textbook vs. Qiskit Little-Endian) Pitfall",
                ),
                body=BiText(
                    es="Una fuente constante de bugs al pasar de papel a código es el **orden de los bits**:\n* Los libros de texto suelen escribir $|q_0 q_1\\rangle$ (`big-endian`), donde $q_0$ es el qubit más significativo (`np.kron(q0, q1)`).\n* **Qiskit 2.x** usa convención `little-endian`: el bitstring `'b_{n-1}...b_1 b_0'` coloca `q_0` **a la derecha** ($|q_{n-1}\\cdots q_0\\rangle$), coherente con pesos binarios $2^0$ para `q_0`, $2^1$ para `q_1`.\n* Regla práctica: en Qiskit `X(0)` sobre un circuito de 2 qubits produce el bitstring `'01'` (`|q1=0, q0=1⟩`), ¡no `'10'`! Verifica siempre qué qubit va en cada posición al interpretar histogramas y `Statevector`.",
                    en="A classic source of bugs when moving from textbook math to code is **qubit bit ordering**:\n* Many physics textbooks write $|q_0 q_1\\rangle$ (`big-endian`, `np.kron(q0, q1)`).\n* **Qiskit 2.x** uses **little-endian** ordering `|q_{n-1}...q_1 q_0⟩`, placing `q_0` at the **rightmost** bit (matching binary place weight $2^0$ for `q_0`, $2^1$ for `q_1`).\n* Practical check: `qc = QuantumCircuit(2); qc.x(0)` produces `'01'`, NOT `'10'`! Keep this convention top-of-mind when reading histograms and `Statevector` vectors.",
                ),
                equations=[
                    r"\text{Qiskit 2.x: } |b_{n-1}\dots b_1 b_0\rangle \longleftrightarrow q_0 = b_0,\; q_1 = b_1,\dots",
                ],
                checkpoint=QuizQuestion(
                    id="chk-qiskit-endian",
                    prompt=BiText(
                        es="En Qiskit 2.x creas `qc = QuantumCircuit(2); qc.x(0); qc.measure_all()`. ¿Qué bitstring medirá con 100% de probabilidad?",
                        en="In Qiskit 2.x you run `qc = QuantumCircuit(2); qc.x(0); qc.measure_all()`. Which bitstring occurs 100% of the time?",
                    ),
                    options=[
                        BiText(
                            es="'10', ya que el qubit q0 aparece siempre a la izquierda",
                            en="'10', since qubit q0 always appears leftmost",
                        ),
                        BiText(
                            es="'01', ya que q0 es el bit menos significativo (derecha)",
                            en="'01', since q0 sits at the rightmost LSB position",
                        ),
                        BiText(
                            es="'11', al propagarse X por ambos registros sin CNOT",
                            en="'11', as X spreads across both registers evenly",
                        ),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="En little-endian q0 es el bit de la derecha (`b0`), así que q1=0, q0=1 → `'01'`.",
                        en="Under little-endian ordering, q0 is the rightmost bit (`b0`), giving q1=0, q0=1 → `'01'`.",
                    ),
                ),
            ),
        ],
    },
    "math-prob-complexity": {
        "section1_checkpoint": QuizQuestion(
            id="chk-toffoli-revers",
            prompt=BiText(
                es="Comprueba antes de seguir: si aplicas la compuerta Toffoli CCX(0, 1, 2) sobre el estado |1, 0, 1⟩, ¿qué estado resultante obtienes?",
                en="Quick Check: applying Toffoli CCX(0, 1, 2) to |1, 0, 1⟩ produces which output state?",
            ),
            options=[
                BiText(
                    es="|1, 0, 1⟩, porque los controles (1, 0) no valen ambos 1",
                    en="|1, 0, 1⟩, since controls (1, 0) are not both 1",
                ),
                BiText(
                    es="|1, 0, 0⟩, al invertirse el objetivo por el control 1 activo",
                    en="|1, 0, 0⟩, flipping target from the active first control",
                ),
                BiText(
                    es="|0, 1, 1⟩, al intercambiarse los valores de control",
                    en="|0, 1, 1⟩, swapping the two control register values",
                ),
            ],
            correct_index=0,
            explanation=BiText(
                es="CCX invierte el target solo cuando a=1 AND b=1. Aquí 1 AND 0 = 0, así que el estado queda igual.",
                en="CCX flips the target iff both controls equal 1. Since 1 AND 0 = 0, the state stays unchanged.",
            ),
        ),
        "section3_code": (
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "for a in (0, 1):\n"
            "    for b in (0, 1):\n"
            "        qc = QuantumCircuit(3)\n"
            "        if a: qc.x(0)\n"
            "        if b: qc.x(1)\n"
            "        qc.ccx(0, 1, 2)  # Reversible AND in q2\n"
            "        bs = max(Statevector.from_instruction(qc).probabilities_dict().items(), key=lambda kv: kv[1])[0]\n"
            "        print(f'a={a}, b={b} -> |q2 q1 q0> = {bs}, q2 (AND) = {bs[0]}')\n"
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="4. El Mito del 'Paralelismo Exponencial' y Cómo Limpiar Ancillas (Uncomputing)",
                    en="4. The 'Exponential Parallelism' Myth & Ancilla Uncomputation",
                ),
                body=BiText(
                    es="Dos errores críticos al pensar algoritmos cuánticos:\n* **Mito**: *'Hadamard calcula f(x) para los $2^n$ valores a la vez y simplemente los lees todos'*. **Falso**: una medición solo te entrega **una única** muestra aleatoria $(x, f(x))$. Para ganar velocidad cuántica necesitas diseñar **interferencia** entre amplitudes (como en QFT o Grover) para amplificar una propiedad global antes de medir.\n* **Basura cuántica (*Entangled Junk*)**: al calcular subrutinas reversibles en ancillas, si dejas bits intermedios $|g(x)\\rangle$ entrelazados con el registro principal, arruinas la interferencia al deshacer los Hadamard. Todo algoritmo cuántico bien diseñado aplica al final **uncomputation**: invierte las operaciones temporales para devolver las ancillas a $|0\\rangle$ limpiamente.",
                    en="Two pivotal lessons before designing quantum algorithms:\n* **The exponential parallelism myth**: preparing $\\sum_x |x\\rangle|f(x)\\rangle$ and measuring yields just **one** single random pair $(x, f(x))$—equivalent to classical random sampling. Real quantum speedups arise exclusively from **interfering** amplitude paths before readout.\n* **Garbage qubits & Uncomputation**: leaving intermediate ancilla scratchpad values $|g(x)\\rangle$ entangled with $|x\\rangle$ prevents destructive interference across branches. Well-engineered quantum subroutines always **uncompute** scratchpads cleanly back to $|0\\rangle$!",
                ),
                equations=[
                    r"|x\rangle|0\rangle|0\rangle \xrightarrow{U_f} |x\rangle|f(x)\rangle|g(x)\rangle \xrightarrow{\text{XOR}} |x\rangle|f(x)\rangle|g(x)\rangle \xrightarrow{U_f^\dagger \text{ (uncompute)}} |x\rangle|f(x)\rangle|0\rangle",
                ],
                checkpoint=QuizQuestion(
                    id="chk-uncompute",
                    prompt=BiText(
                        es="¿Por qué un circuito oracular cuántico debe revertir (uncompute) sus qubits auxiliares temporales tras copiar el resultado?",
                        en="Why must a quantum subroutine uncompute temporary scratchpad ancillas after copying its answer?",
                    ),
                    options=[
                        BiText(
                            es="Para comprimir el archivo QASM resultante antes de compilar",
                            en="To compress the generated QASM file size before compilation",
                        ),
                        BiText(
                            es="Porque Qiskit prohíbe medir registros con más de dos ancillas",
                            en="Because Qiskit runtime prohibits circuits using >2 ancillas",
                        ),
                        BiText(
                            es="Porque si quedan entrelazados destruyen la interferencia entre ramas",
                            en="Because leftover entanglement destroys interference across branches",
                        ),
                    ],
                    correct_index=2,
                    misconception_tag="parallelism-myth",
                    explanation=BiText(
                        es="Si las ramas |x₁⟩|g(x₁)⟩ y |x₂⟩|g(x₂)⟩ tienen basura distinta, ya son ortogonales y no pueden interferir constructiva o destructivamente al medir.",
                        en="Distinct ancilla garbage states make superposition branches orthogonal, killing interference unless uncomputed cleanly back to |0⟩.",
                    ),
                ),
            ),
        ],
    },
    # =========================================================================
    # PHASE 1 — QUANTUM MECHANICS
    # =========================================================================
    "qm-postulates-bloch": {
        "section1_checkpoint": QuizQuestion(
            id="chk-bloch-angle",
            prompt=BiText(
                es="Comprueba antes de seguir: en la parametrización cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩, ¿qué ángulo θ corresponde al ecuador de la esfera (P(0) = P(1) = 0.5)?",
                en="Quick Check: in cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩, which polar angle θ sits on the equator (P(0) = P(1) = 0.5)?",
            ),
            options=[
                BiText(es="θ = π/4 (45° desde el polo norte)", en="θ = π/4 (45° from +Z pole)"),
                BiText(es="θ = π/2 (90° desde el polo norte)", en="θ = π/2 (90° from +Z pole)"),
                BiText(es="θ = π (180° hasta el polo sur)", en="θ = π (180° to the −Z pole)"),
            ],
            correct_index=1,
            explanation=BiText(
                es="Al dividir θ entre 2, cos(π/4) = sin(π/4) = 1/√2, dando igual probabilidad 1/2 en todo el ecuador.",
                en="Because θ is halved, cos(π/4) = sin(π/4) = 1/√2 everywhere along the θ = π/2 equator.",
            ),
        ),
        "section3_code": (
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Pauli, Statevector\n\n"
            "theta, phi = math.pi / 3, math.pi / 2\n"
            "qc = QuantumCircuit(1)\n"
            "qc.ry(theta, 0)\n"
            "qc.rz(phi, 0)\n"
            "sv = Statevector.from_instruction(qc)\n"
            "coords = [float(np.real(sv.expectation_value(Pauli(p)))) for p in ('X', 'Y', 'Z')]\n"
            "print('Bloch (x, y, z) =', [round(v, 4) for v in coords])\n"
            "print('Probs (|0>, |1>) =', [round(float(x), 4) for x in sv.probabilities()])\n"
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="4. Limitación Clave de Bloch y Trampas al Medir en Otras Bases",
                    en="4. Limits of the 1-Qubit Bloch Sphere & Multi-Basis Measurements",
                ),
                body=BiText(
                    es="* **¡No existe esfera de Bloch simple para 2 qubits entrelazados!**: Si un qubit forma parte de un par de Bell, su vector reducido cae en el **centro mismo** $(0, 0, 0)$ ($\\rho = I/2$). Toda la información vive en las *correlaciones conjuntas* (por eso en Circuit Studio usamos la **Q-Sphere** y la **Matriz de Densidad** para $n \\ge 2$).\n* **Medir en base $X$ o $Y$**: el hardware físico casi siempre mide en la base computacional $Z$. Para medir en base $X$ basta aplicar $H$ justo antes de `measure` (porque $H$ mapea $|+\\rangle\\to|0\\rangle$ y $|-\\rangle\\to|1\\rangle$); para medir en base $Y$ aplica $S^\\dagger$ seguido de $H$.",
                    en="* **No simple Bloch arrow captures 2-qubit entanglement**: inside a Bell pair, each individual qubit sits at the **very center** $(0,0,0)$ ($\\rho = I/2$), hiding correlations in joint degrees of freedom—hence why **Q-Sphere** and **Density Matrix** visualizers are vital for $n \\ge 2$.\n* **Measuring in X or Y bases**: hardware natively reads out Z. Append `qc.h(q)` before `measure` to sample in X, or apply `qc.sdg(q); qc.h(q)` to sample in the Y basis.",
                ),
                equations=[
                    r"\text{Base } X: \text{aplica } H \text{ y mide } Z, \qquad \text{Base } Y: \text{aplica } H S^\dagger \text{ y mide } Z",
                ],
                checkpoint=QuizQuestion(
                    id="chk-measure-x-gate",
                    prompt=BiText(
                        es="Para medir un qubit en la base X = {|+⟩, |−⟩} usando un detector estándar en base Z = {|0⟩, |1⟩}, ¿qué compuerta debes colocar justo antes de medir?",
                        en="To measure a qubit in the X = {|+⟩, |−⟩} basis using a native Z detector, which gate must precede measurement?",
                    ),
                    options=[
                        BiText(es="Puerta X (bit-flip en Z)", en="X gate (Z-axis bit-flip)"),
                        BiText(es="Puerta T (fase de π/4)", en="T gate (π/4 phase shift)"),
                        BiText(es="Puerta H (rota |±⟩ a |0⟩/|1⟩)", en="H gate (maps |±⟩ to |0⟩/|1⟩)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="H|±⟩ = |0⟩ / |1⟩, rotando los autoestados de X exactamente hacia los polos de lectura Z.",
                        en="Hadamard rotates |+⟩ → |0⟩ and |−⟩ → |1⟩ right before Z-axis readout.",
                    ),
                ),
            ),
        ],
    },
    "qm-single-qubit-gates": {
        "section1_checkpoint": QuizQuestion(
            id="chk-h-squares-i",
            prompt=BiText(
                es="Comprueba antes de seguir: si un circuito aplica dos compuertas Hadamard consecutivas (H seguido de H) sin nada entre medio sobre |ψ⟩, ¿qué sale?",
                en="Quick Check: if a circuit applies two consecutive Hadamard gates (H then H) back-to-back on any state |ψ⟩, what comes out?",
            ),
            options=[
                BiText(es="Un estado siempre ortogonal a |ψ⟩", en="A state always orthogonal to |ψ⟩"),
                BiText(es="El mismo estado |ψ⟩, pues H² = I", en="The exact same |ψ⟩, since H² = I"),
                BiText(es="Una mezcla 50/50 uniforme siempre", en="Always a uniform 50/50 coin state"),
            ],
            correct_index=1,
            explanation=BiText(
                es="H es hermítica y unitaria, luego H² = H†H = I.",
                en="Hadamard is both Hermitian and unitary, so H² = H†H = I.",
            ),
        ),
        "section3_code": (
            "import math\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector\n\n"
            "qc = QuantumCircuit(1)\n"
            "qc.h(0)\n"
            "qc.t(0)\n"
            "qc.h(0)\n"
            "probs = Statevector.from_instruction(qc).probabilities()\n"
            "print('P(0) simulated =', round(float(probs[0]), 4), 'Exact cos^2(pi/8) =', round(math.cos(math.pi/8)**2, 4))\n"
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="4. El Factor 1/2 en Rotaciones (SU(2) → SO(3)) e Interferómetro de Ramsey",
                    en="4. Why Rotations Use θ/2 (SU(2) Double Cover) & Ramsey Interferometry",
                ),
                body=BiText(
                    es="Una duda clásica: *¿por qué una rotación completa en la Esfera de Bloch $R_x(2\\pi)$ da $-I$ en vez de $+I$?* Porque los espinores de 1 qubit viven en $SU(2)$, un recubrimiento doble de las rotaciones 3D $SO(3)$: girar $360^\\circ$ ($2\\pi$) en la esfera física cambia un signo global $-1$ (irrelevante en un qubit aislado, ¡pero **sí medible** si aplicas $R_x(2\\pi)$ de forma **controlada** respecto a otro qubit en superposición!). Además, la secuencia $H \\to R_z(\\phi) \\to H$ es exactamente el **interferómetro de Ramsey** que usan relojes atómicos y qubits reales para calibrar frecuencia y coherencia $T_2$.",
                    en="A classic question: *why does $R_x(2\\pi) = -I$ instead of $+I$?* Because 1-qubit spinors transform under $SU(2)$, the double cover of 3D rotations $SO(3)$: a full $2\\pi$ turn flips the global sign to $-1$ (invisible alone, yet **detectable** via interference when controlled by an ancilla in superposition!). Moreover, $H \\to R_z(\\phi) \\to H$ IS the **Ramsey interferometer** used in atomic clocks and real hardware $T_2$ calibration.",
                ),
                equations=[
                    r"R_z(\phi) \text{ entre } H: \; H R_z(\phi) H |0\rangle = e^{-i\phi/2}\!\left[\cos\frac{\phi}{2}|0\rangle - i\sin\frac{\phi}{2}|1\rangle\right]",
                ],
                checkpoint=QuizQuestion(
                    id="chk-ramsey-zero",
                    prompt=BiText(
                        es="En un interferómetro de Ramsey H → Rz(φ) → H sobre |0⟩, ¿en qué ángulo φ ∈ (0, 2π] cambia el qubit completamente al estado |1⟩ con 100% de probabilidad?",
                        en="In a Ramsey interferometer H → Rz(φ) → H starting from |0⟩, at which angle φ ∈ (0, 2π] does the state flip completely to |1⟩ with 100% probability?",
                    ),
                    options=[
                        BiText(es="φ = π (Rz(π) ≡ Z, luego HZH = X)", en="φ = π (Rz(π) ≡ Z, so HZH = X)"),
                        BiText(es="φ = π/2 (lleva el estado hacia +Y)", en="φ = π/2 (rotates state to +Y)"),
                        BiText(es="φ = 2π (regresa a fase global −1)", en="φ = 2π (returns via phase −1)"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="En φ = π, P(1) = sin²(π/2) = 1.0: es el corazón de cómo una fase acumulada de π convierte |0⟩ en |1⟩.",
                        en="At φ = π, P(1) = sin²(π/2) = 1.0—a π relative phase flip turns |+⟩ into |−⟩, which Hadamard maps to |1⟩.",
                    ),
                ),
            ),
        ],
    },
    "qm-entanglement-teleport": {
        "section1_checkpoint": QuizQuestion(
            id="chk-bell-correlation",
            prompt=BiText(
                es="Comprueba antes de seguir: compartes un par |Φ+⟩ = (|00⟩+|11⟩)/√2 entre Buenos Aires y Tokio. Si en Buenos Aires mides |1⟩ en base Z, ¿qué obtendrá Tokio en base Z?",
                en="Quick Check: you share |Φ+⟩ = (|00⟩+|11⟩)/√2 between Buenos Aires and Tokyo. If Buenos Aires measures |1⟩ in Z, what does Tokyo get in Z?",
            ),
            options=[
                BiText(es="50% |0⟩ y 50% |1⟩ de forma independiente", en="50% |0⟩ and 50% |1⟩ independently"),
                BiText(es="100% |0⟩ por antisimetría del singlete", en="100% |0⟩ due to singlet anticorrelation"),
                BiText(es="100% |1⟩ por correlación perfecta en base Z", en="100% |1⟩ via perfect Z correlation"),
            ],
            correct_index=2,
            explanation=BiText(
                es="Aunque ambos lados ven una moneda aleatoria 50/50 localmente, los resultados siempre coinciden al comparar sus registros.",
                en="Each side alone sees a fair 50/50 coin, yet the joint measurement outcomes always match 100%.",
            ),
        ),
        "section3_code": (
            "import math, numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit.quantum_info import Statevector, partial_trace, state_fidelity\n\n"
            "theta, phi = 1.1, 0.7\n"
            "ref = QuantumCircuit(1)\n"
            "ref.ry(theta, 0); ref.rz(phi, 0)\n"
            "target_sv = Statevector.from_instruction(ref)\n\n"
            "qc = QuantumCircuit(3)\n"
            "qc.ry(theta, 0); qc.rz(phi, 0)  # state to teleport\n"
            "qc.h(1); qc.cx(1, 2)            # Bell pair between q1 and q2\n"
            "qc.cx(0, 1); qc.h(0)            # Alice Bell measurement\n"
            "qc.cx(1, 2); qc.cz(0, 2)        # Coherent feed-forward corrections\n"
            "rho_bob = partial_trace(Statevector.from_instruction(qc), [0, 1])\n"
            "print('Teleportation fidelity on q2 =', round(float(state_fidelity(target_sv, rho_bob)), 6))\n"
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="4. Entrelazamiento vs. Correlación Clásica y Principio de No-Comunicación",
                    en="4. Quantum Entanglement vs. Classical Correlation & No-Signaling",
                ),
                body=BiText(
                    es="Mucha divulgación confunde **correlación clásica** (*'poner el guante izquierdo en una caja y el derecho en otra'*) con **entrelazamiento**:\n* Con los guantes, las propiedades ya existían definidas en cada caja antes de abrirlas; ninguna base alternativa viola $|S_{\\text{CHSH}}| \\le 2$.\n* En $|\\Phi^+\\rangle$, los resultados siguen perfectamente correlacionados **incluso si ambos rotan su base al eje $X$** ($|\\Phi^+\\rangle = \\frac{|++\\rangle + |--\\rangle}{\\sqrt{2}}$), alcanzando $S = 2\\sqrt{2}$ (confirmado libre de *loopholes* desde 2015 y Premio Nobel de Física 2022).\n* **Teorema de No-Signaling**: haga lo que haga Alice unitariamente en su mitad ($U_A \\otimes I_B$), la matriz densidad reducida de Bob $\\rho_B = \\operatorname{Tr}_A(\\rho_{AB})$ permanece matemáticamente invariante —¡imposible mandar 1 solo bit sin canal clásico!",
                    en="Popular science often confuses **classical glove-box correlation** (*putting left and right gloves in sealed boxes*) with **quantum entanglement**:\n* With classical gloves, outcomes are pre-determined locally before opening and can never violate $|S_{\\text{CHSH}}| \\le 2$.\n* In $|\\Phi^+\\rangle$, correlations hold **simultaneously in BOTH Z and X bases** ($|\\Phi^+\\rangle = (|++\\rangle + |--\\rangle)/\\sqrt{2}$), saturating Tsirelson's bound $2\\sqrt{2}$ (verified loophole-free and awarded the 2022 Nobel Prize).\n* **No-Signaling Theorem**: whatever local unitary $U_A \\otimes I_B$ Alice performs, Bob's reduced matrix $\\rho_B = \\operatorname{Tr}_A(\\rho_{AB})$ stays algebraically invariant—preventing faster-than-light messaging!",
                ),
                equations=[
                    r"\operatorname{Tr}_A\!\left[(U_A \otimes I_B)\rho_{AB}(U_A^\dagger \otimes I_B)\right] = \operatorname{Tr}_A(\rho_{AB}) = \rho_B",
                ],
                checkpoint=QuizQuestion(
                    id="chk-entangle-bases",
                    prompt=BiText(
                        es="Si reescribimos |Φ+⟩ = (|00⟩+|11⟩)/√2 en la base X = {|+⟩, |−⟩}, ¿qué estado obtenemos?",
                        en="If we rewrite |Φ+⟩ = (|00⟩+|11⟩)/√2 in the X basis {|+⟩, |−⟩}, what does it become?",
                    ),
                    options=[
                        BiText(es="(|++⟩ + |−−⟩)/√2, idéntico patrón correlacionado", en="(|++⟩ + |−−⟩)/√2, identically correlated"),
                        BiText(es="(|+−⟩ + |−+⟩)/√2, con signos opuestos", en="(|+−⟩ + |−+⟩)/√2, opposite correlations"),
                        BiText(es="|+⟩ ⊗ |+⟩, como producto separable", en="|+⟩ ⊗ |+⟩, a separable product state"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Sustituyendo |0⟩=(|+⟩+|−⟩)/√2 y |1⟩=(|+⟩−|−⟩)/√2, los términos cruzados |+−⟩ y |−+⟩ se cancelan exactamente, dejando (|++⟩+|−−⟩)/√2.",
                        en="Cross terms |+−⟩ and |−+⟩ cancel out by interference, leaving (|++⟩+|−−⟩)/√2!",
                    ),
                ),
            ),
        ],
    },
    "qm-density-noise": {
        "section1_checkpoint": QuizQuestion(
            id="chk-mix-vs-super",
            prompt=BiText(
                es="Comprueba antes de seguir: ¿cuál es la diferencia física y matricial entre |+⟩ = (|0⟩+|1⟩)/√2 y la mezcla clásica 50% |0⟩ + 50% |1⟩?",
                en="Quick Check: what is the physical and matrix difference between |+⟩ = (|0⟩+|1⟩)/√2 and a classical 50/50 coin flip over {|0⟩, |1⟩}?",
            ),
            options=[
                BiText(
                    es="Ninguna diferencia observable, ambos producen exactamente P(0)=0.5 en toda base posible",
                    en="No observable difference at all; both produce P(0)=0.5 in every measurement basis",
                ),
                BiText(
                    es="La mezcla clásica posee entropía cero por carecer de amplitudes complejas negativas",
                    en="The classical mixture has zero entropy since it carries no negative complex phases",
                ),
                BiText(
                    es="|+⟩⟨+| posee coherencias +0.5 fuera de la diagonal (Tr=1); I/2 tiene ceros fuera de diagonal",
                    en="|+⟩⟨+| carries +0.5 off-diagonal coherences (Tr=1); I/2 has zeros off-diagonal",
                ),
            ],
            correct_index=2,
            explanation=BiText(
                es="Al aplicar Hadamard H, el estado puro |+⟩ vuelve 100% a |0⟩ por interferencia de las coherencias fuera de la diagonal, mientras H(I/2)H = I/2 sigue siendo puro ruido.",
                en="Applying H interferes |+⟩ back to 100% |0⟩ thanks to its off-diagonal coherences, whereas H(I/2)H remains uniform noise.",
            ),
        ),
        "section3_code": (
            "import numpy as np\n"
            "from qiskit import QuantumCircuit\n"
            "from qiskit_aer import AerSimulator\n"
            "from qiskit_aer.noise import NoiseModel, thermal_relaxation_error\n"
            "from qiskit.quantum_info import DensityMatrix, state_fidelity\n\n"
            "qc = QuantumCircuit(1); qc.h(0)  # prepare |+>\n"
            "ideal = DensityMatrix.from_instruction(qc)\n"
            "nm = NoiseModel()\n"
            "nm.add_all_qubit_quantum_error(thermal_relaxation_error(40e3, 30e3, 5000), ['id'])\n"
            "qc_wait = qc.copy()\n"
            "qc_wait.id(0); qc_wait.id(0)\n"
            "qc_wait.save_density_matrix()\n"
            "res = AerSimulator(method='density_matrix', noise_model=nm).run(qc_wait).result()\n"
            "noisy = DensityMatrix(res.data(0)['density_matrix'])\n"
            "print('Noisy purity Tr(rho^2) =', round(float(np.real(np.trace(noisy.data @ noisy.data))), 4))\n"
            "print('Off-diag |rho_01|:', round(float(abs(ideal.data[0, 1])), 4), '->', round(float(abs(noisy.data[0, 1])), 4))\n"
            "print('State fidelity =', round(float(state_fidelity(ideal, noisy)), 4))\n"
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="4. Desfase Puro vs. Relajación T₁ y Fidelidad de Uhlmann",
                    en="4. Pure Dephasing vs. T₁ Relaxation & Uhlmann State Fidelity",
                ),
                body=BiText(
                    es="* En el visualizador de **Matriz de Densidad ρ** de Circuit Studio ahora puedes observar ambos efectos directamente:\n  - **Desfase puro ($T_\\phi$ / canal Phase-Flip)** encoge únicamente los elementos **fuera de la diagonal** $\\rho_{ij}$ ($i \\neq j$) hacia $0$, manteniendo intactas las poblaciones diagonales.\n  - **Relajación $T_1$** además transfiere población de $|1\\rangle\\langle 1|$ hacia $|0\\rangle\\langle 0|$: incluso si $T_\\phi \\to \\infty$, decaer energía rompe la fase coherente a tasa $1/(2T_1)$, originando el límite universal $T_2 \\le 2 T_1$.\n* Para medir qué tan cerca quedó $\\rho_{\\text{ruidoso}}$ del estado ideal $|\\psi\\rangle$ usamos la **fidelidad de estado cuántico** $F = \\langle\\psi|\\rho|\\psi\\rangle \\in [0, 1]$ (caso particular de la fidelidad de Uhlmann), más estricta que la fidelidad clásica sobre histogramas porque también penaliza errores de fase.",
                    en="* Using **Density Matrix ρ** in Circuit Studio, compare both physical channels:\n  - **Pure dephasing ($T_\\phi$)** damps **off-diagonal coherences** $\\rho_{ij}$ ($i \\neq j$) toward $0$ while leaving diagonal populations untouched.\n  - **Energy relaxation ($T_1$)** drains excited $|1\\rangle$ population toward $|0\\rangle$ AND destroys coherence at half its rate, enforcing $T_2 \\le 2T_1$.\n* Quantify closeness via **quantum state fidelity** $F = \\langle\\psi|\\rho|\\psi\\rangle \\in [0, 1]$, which—unlike classical histogram fidelity—detects relative phase corruption immediately.",
                ),
                equations=[
                    r"F(|\psi\rangle\langle\psi|, \rho) = \langle\psi|\rho|\psi\rangle, \qquad \rho(t) = \begin{pmatrix} 1 - \rho_{11}(0)e^{-t/T_1} & \rho_{01}(0)e^{-t/T_2} \\ \rho_{10}(0)e^{-t/T_2} & \rho_{11}(0)e^{-t/T_1} \end{pmatrix}",
                ],
                checkpoint=QuizQuestion(
                    id="chk-classical-vs-quantum-fid",
                    prompt=BiText(
                        es="Un canal de desfase puro transforma |+⟩ en la mezcla clásica I/2. Si solo mides en base Z, obtienes 50% |0⟩ y 50% |1⟩ igual que con |+⟩. ¿Qué métrica SÍ detecta inmediatamente que la coherencia se perdió?",
                        en="A pure dephasing channel turns |+⟩ into I/2. Z-basis measurement still reads 50% |0⟩ / 50% |1⟩. Which metric immediately reveals the lost coherence?",
                    ),
                    options=[
                        BiText(es="Contar el número total de shots de muestreo ejecutados", en="Counting the total number of executed shots"),
                        BiText(es="Fidelidad de estado F(ρ), pureza Tr(ρ²) o medición base X", en="State fidelity F(ρ), purity Tr(ρ²), or X-basis readout"),
                        BiText(es="La profundidad nominal del circuito transpilado en puertas", en="The transpiled circuit depth counted in physical gates"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="|+⟩ tiene F=1 y P(+)=100% en base X; la mezcla I/2 cae a pureza 0.5, fidelidad 0.5 y P(+)=50% en base X.",
                        en="Pure |+⟩ gives purity 1.0 and 100% '+' in X-basis, whereas dephased I/2 drops to purity 0.5, state fidelity 0.5, and 50/50 X-outcomes.",
                    ),
                ),
            ),
        ],
    },
    # =========================================================================
    # PHASE 2 — QISKIT 2.x MODERN PROGRAMMING (EXPANDED 2->4 SECTIONS & 2->5 QUIZ)
    # =========================================================================
    "prog-qiskit2-primitives": {
        "section1_checkpoint": QuizQuestion(
            id="chk-qiskit2-workflow",
            prompt=BiText(
                es="Comprueba antes de seguir: en Qiskit 2.x, ¿qué pasa si intentas ejecutar directamente un circuito con puertas abstractas (ej. H, Toffoli CCX) sobre un backend real cuyas puertas nativas son solo {rz, sx, x, cz}?",
                en="Quick Check: in Qiskit 2.x, what happens if you submit an abstract circuit (e.g. H, Toffoli CCX) straight to a hardware backend whose native ISA is {rz, sx, x, cz}?",
            ),
            options=[
                BiText(es="Se ejecuta automáticamente sin traducción ni ruteo previo", en="It executes natively without decomposition or routing"),
                BiText(es="Qiskit compila los pulsos directamente sobre FPGA sin ISA", en="Qiskit bypasses the ISA directly on FPGA controllers"),
                BiText(es="Debe transpilarse a circuito ISA (descomponer y rutear) antes", en="It must first pass ISA transpilation (decompose and route)"),
            ],
            correct_index=2,
            explanation=BiText(
                es="En Qiskit 2.x las primitivas de hardware exigen circuitos ISA (Instruction Set Architecture) ya transpilados a las puertas y acoplamientos reales del chip.",
                en="Qiskit 2.x runtime primitives enforce ISA-compliant circuits transpiled to the backend's exact basis gates and coupling map.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Práctico Paso a Paso: Transpilación ISA + Valor Esperado con SparsePauliOp",
                    en="3. Worked Example: ISA Transpilation + Expectation Values with SparsePauliOp",
                ),
                body=BiText(
                    es="Veamos el flujo completo en código Qiskit 2.x sin APIs obsoletas:\n1) Construimos un circuito lógico de 2 qubits preparando $(|00\\rangle+|11\\rangle)/\\sqrt{2}$.\n2) Llamamos a `transpile(qc, basis_gates=['rz', 'sx', 'x', 'cz'], optimization_level=3)` simulando un chip moderno tipo IBM Heron / Google (`cz` nativo en vez de `cx`). Observa en la salida cómo `H` se reescribe en `rz-sx-rz` y `cx` en `h · cz · h`.\n3) Evaluamos el observable `H = SparsePauliOp.from_list([('ZZ', 1.0), ('XX', 1.0)])`: sobre $|\\Phi^+\\rangle$ ambos términos valen $+1$, dando $\\langle H\\rangle = +2.0$ exacto.",
                    en="Walk through a full modern Qiskit 2.x workflow step-by-step:\n1) Construct a logical 2-qubit Bell circuit preparing $(|00\\rangle+|11\\rangle)/\\sqrt{2}$.\n2) Call `transpile(qc, basis_gates=['rz', 'sx', 'x', 'cz'], optimization_level=3)` targeting a native-CZ chip (such as IBM Heron), decomposing `h` into `rz-sx-rz` and `cx` into `h · cz · h`.\n3) Evaluate `SparsePauliOp.from_list([('ZZ', 1.0), ('XX', 1.0)])` via `Statevector.expectation_value`: both stabilizers equal `+1.0`, yielding exact `⟨H⟩ = +2.0`.",
                ),
                equations=[
                    r"\text{CX}_{01} = (I \otimes H)\,\text{CZ}_{01}\,(I \otimes H), \qquad \langle \Phi^+|(ZZ + XX)|\Phi^+\rangle = 1 + 1 = 2",
                ],
                code_example=(
                    "from qiskit import QuantumCircuit, transpile\n"
                    "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
                    "qc = QuantumCircuit(2)\n"
                    "qc.h(0)\n"
                    "qc.cx(0, 1)\n"
                    "isa = transpile(qc, basis_gates=['rz', 'sx', 'x', 'cz'], optimization_level=3)\n"
                    "print('ISA gate counts:', dict(isa.count_ops()))\n\n"
                    "obs = SparsePauliOp.from_list([('ZZ', 1.0), ('XX', 1.0)])\n"
                    "exp_val = Statevector.from_instruction(isa).expectation_value(obs).real\n"
                    "print('<ZZ + XX> =', round(float(exp_val), 6))\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Errores Frecuentes al Migrar Tutoriales Antiguos (Qiskit < 1.0 → 2.x)",
                    en="4. Common Legacy-to-Modern Qiskit 2.x Migration Pitfalls",
                ),
                body=BiText(
                    es="Al leer papers o notebooks escritos antes de 2024 verás código roto en Qiskit 2.x. Evita estos cuatro errores típicos:\n* **Puertas eliminadas**: `qc.u1(lam, q)`, `qc.u2(...)`, `qc.cnot(0,1)` y `qc.toffoli(0,1,2)` ya no existen; usa `qc.p(lam, q)`, `qc.u(...)`, `qc.cx(0,1)` y `qc.ccx(0,1,2)`.\n* **Aer separado**: `from qiskit import Aer` falla; importa siempre `from qiskit_aer import AerSimulator`.\n* **Cuidado con `Sampler` vs `Estimator`**: `Sampler` devuelve distribuciones de **cuentas de bits** (ideal para Shor, Grover, QKD), mientras `Estimator` calcula **promedios hermíticos** $\\langle\\psi|H|\\psi\\rangle$ agrupando Paulis conmutativos (ideal para VQE, QAOA).\n* **Exportación OpenQASM 3**: `qc.qasm()` desapareció; usa `qasm3.dumps(qc)`.",
                    en="Pre-2024 notebooks routinely break in Qiskit 2.x due to four breaking modernizations:\n* **Removed legacy gate methods**: `u1`, `u2`, `cnot`, and `toffoli` were removed—always use `p`, `u`, `cx`, and `ccx`.\n* **Split Aer package**: replace `from qiskit import Aer` with `from qiskit_aer import AerSimulator`.\n* **`Sampler` vs `Estimator`**: `Sampler` returns sampled measurement **bitstrings** (ideal for Shor, Grover, QKD), whereas `Estimator` evaluates Pauli **expectation values** `⟨H⟩` (ideal for VQE, QAOA).\n* **OpenQASM 3 export**: `qc.qasm()` became `from qiskit import qasm3; qasm3.dumps(qc)`.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-qiskit2-cz-decomp",
                    prompt=BiText(
                        es="Si transpila una puerta `CX(0, 1)` a un hardware cuya puerta nativa de 2 qubits es únicamente `CZ` (como IBM Heron / superconductores sintonizables), ¿cuántas puertas `CZ` necesita?",
                        en="When transpiling one `CX(0, 1)` gate onto hardware whose sole 2Q native gate is `CZ`, how many `CZ` gates are needed?",
                    ),
                    options=[
                        BiText(es="3 CZ encadenadas como en la descomposición SWAP", en="3 chained CZ gates mimicking a SWAP breakdown"),
                        BiText(es="1 CZ flanqueada por rotaciones Hadamard 1Q en target", en="1 CZ flanked by 1Q Hadamard rotations on the target"),
                        BiText(es="2 CZ simétricas por paridad entre control y objetivo", en="2 symmetric CZ gates splitting parity evenly"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="H·Z·H = X, luego aplicar H antes y después del target convierte exactamente CZ en CNOT con solo 1 puerta de 2 qubits.",
                        en="Since H·Z·H = X, flanking CZ's target with 1Q Hadamards turns 1 CZ into 1 CNOT.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-qiskit2-sampler-vs-est",
                prompt=BiText(
                    es="¿Cuándo elegirías `Sampler` en lugar de `Estimator` en Qiskit 2.x?",
                    en="When should you choose `Sampler` instead of `Estimator` in Qiskit 2.x?",
                ),
                options=[
                    BiText(es="Para extraer la matriz unitaria densa sin disparos de medición", en="When inspecting exact unitary matrices without sampling shots"),
                    BiText(es="Para transpilar directamente hacia sintaxis heredada OpenQASM 2", en="When transpiling abstract gates down into legacy OpenQASM 2"),
                    BiText(es="Cuando necesitas cuentas/bitstrings individuales (ej. Grover, Shor)", en="When you need individual bitstring counts (e.g. Grover, Shor)"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="Sampler muestrea cadenas binarias de salida (`0101`, etc.); Estimator estima ⟨ψ|O|ψ⟩ directamente para observables `SparsePauliOp`.",
                    en="Sampler yields sampled computational bitstrings; Estimator returns expectation values ⟨ψ|O|ψ⟩.",
                ),
            ),
            QuizQuestion(
                id="q4-qiskit2-transpile-opt",
                prompt=BiText(
                    es="¿Qué hace el parámetro `optimization_level=3` en `qiskit.transpile()`?",
                    en="What does `optimization_level=3` in `qiskit.transpile()` perform?",
                ),
                options=[
                    BiText(es="Alarga físicamente T1 y T2 del procesador en nube seleccionado", en="Extends physical hardware T1 and T2 times on the backend"),
                    BiText(es="Realiza cancelación pesada, resíntesis KAK 2Q y routing SABRE", en="Runs heavy gate cancellation, 2Q KAK resynthesis, and SABRE routing"),
                    BiText(es="Suprime todas las mediciones finales convirtiendo el circuito en unitario", en="Strips terminal measurements to force purely unitary execution"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="Un mayor nivel de optimización dedica más tiempo clásico de compilación para reducir puertas CNOT/CZ y profundidad en la QPU.",
                    en="Higher optimization levels invest extra classical compile time to minimize noisy 2Q gate count and circuit depth.",
                ),
            ),
            QuizQuestion(
                id="q5-qiskit2-qasm3",
                prompt=BiText(
                    es="¿Qué ventaja clave ofrece OpenQASM 3 sobre OpenQASM 2?",
                    en="What key capability does OpenQASM 3 add over OpenQASM 2?",
                ),
                options=[
                    BiText(es="Control clásico en tiempo real (if/for), tipos clásicos y pulsos", en="Real-time classical control flow (if/loops), types, and pulse timing"),
                    BiText(es="Compilación restringida únicamente a procesadores superconductores", en="Compilation exclusively tailored for superconducting qubits"),
                    BiText(es="Sustitución completa del álgebra compleja por esquemas JSON", en="Replacing complex linear algebra entirely with raw JSON"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="OpenQASM 3 permite expresar mediciones intermedias con feedback clásico sub-microsegundo indispensable para QEC.",
                    en="OpenQASM 3 natively represents mid-circuit feedback and loops needed for dynamic circuits and QEC.",
                ),
            ),
        ],
    },
    "prog-dynamic-aer": {
        "section1_checkpoint": QuizQuestion(
            id="chk-iftest-syntax",
            prompt=BiText(
                es="Comprueba antes de seguir: ¿qué ventaja de recursos aporta un circuito dinámico usando `reset` + reuso de ancilla tras medir síndromes intermedios?",
                en="Quick Check: what resource advantage does mid-circuit `measure` + `reset` + reuse provide over deferring all measurements to the end?",
            ),
            options=[
                BiText(es="Aumenta artificialmente la tasa de error de lectura hasta el 100%", en="Artificially pushes readout confusion errors up toward 100%"),
                BiText(es="Recicla ancillas frescas sin añadir nuevos qubits físicos extra", en="Recycles fresh ancillas without allocating additional physical qubits"),
                BiText(es="Convierte puertas Clifford en puertas T no simulables clásicamente", en="Transforms Clifford primitives directly into non-Clifford T gates"),
            ],
            correct_index=1,
            explanation=BiText(
                es="Medir, actuar condicionalmente (`if_test`) y resetear (`qc.reset`) libera el ancilla para el siguiente ciclo QEC o etapa de algoritmo (como IPE, Estimación de Fase Iterativa).",
                en="Measuring, branching (`if_test`), and resetting recycles qubits across cycles—powering Iterative Phase Estimation (IPE) and repeated QEC rounds.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico y Simulación Completa: Circuito Dinámico + Aer Ruido Físico",
                    en="3. Worked Walkthrough: Dynamic Iterative Feedback + Aer Physical Noise",
                ),
                body=BiText(
                    es="Probemos dos experimentos juntos en el Sandbox:\n1) **Correlación dinámica real**: preparamos `|+⟩` en `q0`, medimos a mitad del circuito e inyectamos una corrección condicional `with qc.if_test((0, 1)): qc.x(1)`, verificando con `AerSimulator` que las salidas reproducen `00` y `11` en la ejecución ideal.\n2) **Comparación bajo ruido Aer**: agregamos `depolarizing_error(0.03, 2)`, `thermal_relaxation_error(T1=80µs, T2=60µs, 40ns)` y matriz asimétrica `ReadoutError`. La ejecución ruidosa muestra cómo emergen cuentas espurias `01` y `10` que reducen la fidelidad.",
                    en="Combine both techniques in one executable Aer script:\n1) **Dynamic correlation**: prepare `|+⟩` on `q0`, measure mid-circuit into classical bit `0`, trigger conditional feed-forward `with qc.if_test((0, 1)): qc.x(1)`, and verify ideal `AerSimulator` yields cleanly correlated `00` and `11` outcomes.\n2) **Realistic Aer noise comparison**: attach `depolarizing_error(0.03, 2)`, `thermal_relaxation_error(T1=80µs, T2=60µs, 40ns)`, and asymmetric `ReadoutError`, observing spurious `01` and `10` leakage reducing overall fidelity.",
                ),
                equations=[
                    r"\text{Fidelidad de estado bajo ruido: } F_{\text{circ}} \approx (1 - p_{1Q})^{N_{1Q}} (1 - p_{2Q})^{N_{2Q}} (1 - p_{\text{RO}})^{N_m}",
                ],
                code_example=(
                    "from qiskit import QuantumCircuit, transpile\n"
                    "from qiskit_aer import AerSimulator\n"
                    "from qiskit_aer.noise import NoiseModel, depolarizing_error, thermal_relaxation_error, ReadoutError\n\n"
                    "qc = QuantumCircuit(2, 2)\n"
                    "qc.h(0)\n"
                    "qc.measure(0, 0)\n"
                    "with qc.if_test((0, 1)):\n"
                    "    qc.x(1)\n"
                    "qc.measure(1, 1)\n\n"
                    "ideal_sim = AerSimulator()\n"
                    "print('Ideal dynamic counts:', ideal_sim.run(transpile(qc, ideal_sim), shots=1024, seed_simulator=42).result().get_counts())\n\n"
                    "nm = NoiseModel()\n"
                    "nm.add_all_qubit_quantum_error(thermal_relaxation_error(80e3, 60e3, 40), ['h', 'x'])\n"
                    "nm.add_all_qubit_quantum_error(depolarizing_error(0.03, 2), ['cx'])\n"
                    "nm.add_all_qubit_readout_error(ReadoutError([[0.96, 0.04], [0.04, 0.96]]))\n"
                    "noisy_sim = AerSimulator(noise_model=nm)\n"
                    "print('Noisy dynamic counts:', noisy_sim.run(transpile(qc, noisy_sim), shots=1024, seed_simulator=42).result().get_counts())\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Trampas en AerSimulator: Transpilación y Límite T2 ≤ 2·T1",
                    en="4. AerSimulator Pitfalls: Noise Transpilation & T2 ≤ 2·T1 Constraints",
                ),
                body=BiText(
                    es="* **Falta de errores en la simulación**: si agregas error solo a `['cx']` en `NoiseModel`, pero ejecutas sin transpilar un circuito que usa `swap` o `cz`, ¡Aer no aplica tu ruido a `swap`! Transpila siempre a `noisy_sim` con las puertas básicas correctas.\n* **Error físico `T2 > 2*T1`**: `thermal_relaxation_error(t1, t2, time)` lanza `NoiseError` si pasas `T2 = 200 µs` con `T1 = 80 µs`. Asegúrate siempre de usar `t2 = min(t2, 2 * t1)`.\n* **Orden de `seed_simulator`**: fija `seed_simulator=42` al hacer pruebas unitarias reproducibles sobre ruido.",
                    en="* **Missing transpilation against `NoiseModel`**: if you attach 2Q noise solely to `['cx']` while submitting untranspiled `cz` or `swap` gates, noise silently skips them—always run `transpile(qc, noisy_sim)`.\n* **`T2 > 2*T1` exception**: `thermal_relaxation_error` rejects unphysical $T_2 > 2T_1$ pairs with a `NoiseError`; always clamp `t2 = min(t2, 2 * t1)`.\n* **Reproducibility**: pass `seed_simulator=42` whenever benchmarking stochastic noisy trajectories.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-aer-t2-error",
                    prompt=BiText(
                        es="Si T1 = 50 µs en tu NoiseModel de Qiskit Aer, ¿cuál es el valor máximo físicamente válido que acepta `thermal_relaxation_error` para T2?",
                        en="If T1 = 50 µs in your Qiskit Aer NoiseModel, what is the maximum physically valid value `thermal_relaxation_error` accepts for T2?",
                    ),
                    options=[
                        BiText(es="25 µs (equivalente exactamente a T1 / 2)", en="25 µs (strictly capped at T1 / 2)"),
                        BiText(es="Infinito cuando no existe desfase térmico puro", en="Infinite whenever pure thermal dephasing vanishes"),
                        BiText(es="100 µs (el límite físico universal 2 · T1)", en="100 µs (the physical bound 2 · T1)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Por la relación 1/T₂ = 1/(2T₁) + 1/T_φ con T_φ ≥ 0, T₂ máximo ocurre cuando no hay desfase puro: T₂ = 2·T₁ = 100 µs.",
                        en="Because 1/T₂ = 1/(2T₁) + 1/T_φ, maximum coherence happens at zero pure dephasing: T₂ = 2·T₁ = 100 µs.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-aer-reset",
                prompt=BiText(
                    es="En un circuito dinámico de 1 solo ancilla que realiza 3 rondas seguidas de verificación de paridad, ¿qué instrucción debes aplicar al ancilla después de cada medición antes de reusarlo?",
                    en="In a dynamic circuit recycling 1 ancilla across 3 parity-check rounds, which instruction prepares the ancilla cleanly after measurement?",
                ),
                options=[
                    BiText(es="qc.barrier(ancilla) para separar los ciclos en QASM", en="qc.barrier(ancilla) to isolate rounds in OpenQASM"),
                    BiText(es="qc.reset(ancilla) para devolverlo determinísticamente a |0⟩", en="qc.reset(ancilla) to return it deterministically to |0⟩"),
                    BiText(es="qc.sdg(ancilla) para cancelar la fase relativa acumulada", en="qc.sdg(ancilla) to unwind accumulated relative phase"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="`reset` (o aplicar `if_test((cbit, 1)): x(ancilla)`) devuelve el qubit ancilla al estado fresco |0⟩.",
                    en="`reset` deterministically re-initializes the ancilla back to |0⟩ for the next round.",
                ),
            ),
            QuizQuestion(
                id="q4-aer-methods",
                prompt=BiText(
                    es="¿Qué método de `AerSimulator(method=...)` debes usar si quieres extraer directamente la matriz de densidad completa ρ tras ruido depolarizante y térmico?",
                    en="Which `AerSimulator(method=...)` option should you set to extract the full mixed density matrix ρ under depolarizing and thermal noise?",
                ),
                options=[
                    BiText(es="method='statevector' sobre trayectorias únicas puras", en="method='statevector' over single pure quantum vectors"),
                    BiText(es="method='stabilizer' incluyendo rotaciones no-Clifford T", en="method='stabilizer' including arbitrary non-Clifford T rotations"),
                    BiText(es="method='density_matrix' para evolucionar operadores mixtos ρ", en="method='density_matrix' to propagate exact mixed states ρ"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="Un `statevector` solo representa estados puros; `method='density_matrix'` evoluciona matrices ρ exactas (hasta ~12–14 qubits) con canales ruidosos de Kraus.",
                    en="`statevector` only tracks pure states; `method='density_matrix'` propagates noisy Kraus channels over exact mixed states.",
                ),
            ),
            QuizQuestion(
                id="q5-readout-confusion",
                prompt=BiText(
                    es="En Qiskit Aer, un `ReadoutError([[0.97, 0.03], [0.05, 0.95]])` significa que:",
                    en="In Qiskit Aer, `ReadoutError([[0.97, 0.03], [0.05, 0.95]])` specifies that:",
                ),
                options=[
                    BiText(
                        es="Las puertas de dos qubits CX fallan con un 3% o 5% según la dirección",
                        en="Two-qubit CX operations suffer asymmetric 3% or 5% gate infidelity",
                    ),
                    BiText(
                        es="|0⟩ se lee como '1' el 3% de veces, y |1⟩ se lee como '0' el 5% de veces",
                        en="|0⟩ misreads as '1' 3% of the time, while |1⟩ misreads as '0' 5% of the time",
                    ),
                    BiText(
                        es="Todos los estados preparados en base Z colapsan a |+⟩ justo antes de medir",
                        en="Every prepared Z-basis state drifts toward equatorial |+⟩ before readout",
                    ),
                ],
                correct_index=1,
                explanation=BiText(
                    es="La fila i de la matriz de confusión indica P(resultado j | estado verdadero i); la lectura real en superconductores suele ser asimétrica (|1⟩ → |0⟩ mayor por relajación T₁ durante el pulso de medición).",
                    en="Row i gives P(measured j | true i); real hardware readout is often asymmetric because T₁ relaxation during measurement flips |1⟩ → |0⟩.",
                ),
            ),
        ],
    },
}
