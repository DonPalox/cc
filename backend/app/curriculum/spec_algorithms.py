"""Specialization 1: Quantum Algorithms & Complexity."""

from app.curriculum.schema import (
    BiText,
    LabMission,
    LabPreset,
    Lesson,
    LessonSection,
    QuizQuestion,
    Reference,
    Track,
)

SPEC_ALGORITHMS_TRACK = Track(
    id="spec-algorithms",
    category="specialization",
    phase_order=3,
    title=BiText(
        es="1 · Algoritmos y Complejidad Cuántica",
        en="1 · Quantum Algorithms & Complexity",
    ),
    subtitle=BiText(
        es="Oráculos DJ/BV/Simon, QFT, QPE, Shor, Grover y la unificación moderna QSP / QSVT",
        en="DJ/BV/Simon oracles, QFT, QPE, Shor, Grover & modern QSP / QSVT unification",
    ),
    description=BiText(
        es="Domina cómo diseñar ventaja cuántica mediante oráculos de fase, interferencia (Deutsch–Jozsa, Bernstein–Vazirani, Simon), QFT/Shor, amplificación de amplitud y QSVT.",
        en="Master quantum algorithmic design via phase oracles, multi-qubit interference (Deutsch–Jozsa, Bernstein–Vazirani, Simon), QFT/Shor, amplitude amplification, and QSVT.",
    ),
    badge="ALGORITHMS",
    color_token="cyan",
    prerequisites=["core-programming"],
    lessons=[
        Lesson(
            id="algo-oracles-dj-bv-simon",
            track_id="spec-algorithms",
            order=1,
            title=BiText(
                es="Oráculos de Fase y Primeras Separaciones: Deutsch–Jozsa, Bernstein–Vazirani y Simon",
                en="Phase Oracles & Early Speedups: Deutsch–Jozsa, Bernstein–Vazirani & Simon",
            ),
            summary=BiText(
                es="Cómo convertir funciones booleanas f(x) en oráculos de fase (−1)^{f(x)}, recuperar cadenas ocultas s en 1 consulta y descubrir períodos XOR exponencialmente rápido.",
                en="How to convert boolean functions f(x) into (−1)^{f(x)} phase oracles, recover hidden strings s in 1 query, and uncover XOR periods exponentially fast.",
            ),
            difficulty="intermediate",
            estimated_minutes=50,
            prerequisites=["prog-qiskit2-primitives"],
            learning_objectives=[
                BiText(
                    es="Transformar cualquier oráculo reversible U_f en un oráculo de fase mediante Phase Kickback en |−⟩.",
                    en="Convert any reversible oracle U_f into a (−1)^{f(x)} phase oracle via Phase Kickback on |−⟩.",
                ),
                BiText(
                    es="Derivar paso a paso la identidad de Walsh–Hadamard H^{⊗n} para Deutsch–Jozsa y Bernstein–Vazirani (s en 1 consulta).",
                    en="Derive the Walsh–Hadamard H^{⊗n} identity step by step for Deutsch–Jozsa and Bernstein–Vazirani (s in 1 query).",
                ),
                BiText(
                    es="Explicar cómo el algoritmo de Simon obtiene ecuaciones lineales y·s ≡ 0 (mod 2) superando la barrera clásica Ω(2^{n/2}).",
                    en="Explain how Simon's algorithm extracts linear constraints y·s ≡ 0 (mod 2) to beat the Ω(2^{n/2}) classical bound.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. De Oráculo Booleano U_f a Oráculo de Fase Z_f y Transformada de Walsh–Hadamard",
                        en="1. Boolean Oracles U_f vs. Phase Oracles Z_f & the Walsh–Hadamard Identity",
                    ),
                    body=BiText(
                        es="Todo algoritmo oracular comienza con una caja negra reversible $U_f |x\\rangle |y\\rangle = |x\\rangle |y \\oplus f(x)\\rangle$ que calcula $f: \\{0,1\\}^n \\to \\{0,1\\}$. Al inicializar la ancilla $y$ en $|-\\rangle = (|0\\rangle - |1\\rangle)/\\sqrt{2}$, ocurre el **Phase Kickback** que estudiaste en Fase 1: $U_f(|x\\rangle|-\\rangle) = (-1)^{f(x)}|x\\rangle|-\\rangle$. Sin alterar ninguna ancilla visible al usuario, el valor clásico $f(x)$ queda codificado en la **fase relativa** de cada término $|x\\rangle$. Para leer patrones globales de estas fases aplicamos $H^{\\otimes n}$ al final, explotando la expansión de **Walsh–Hadamard** $H^{\\otimes n}|x\\rangle = \\frac{1}{\\sqrt{2^n}} \\sum_{z\\in\\{0,1\\}^n} (-1)^{x\\cdot z} |z\\rangle$.",
                        en="Every oracle algorithm starts with a reversible black-box gate $U_f |x\\rangle |y\\rangle = |x\\rangle |y \\oplus f(x)\\rangle$ evaluating $f: \\{0,1\\}^n \\to \\{0,1\\}$. Initializing the target ancilla $y$ in $|-\\rangle = (|0\\rangle - |1\\rangle)/\\sqrt{2}$ triggers **Phase Kickback** from Phase 1: $U_f(|x\\rangle|-\\rangle) = (-1)^{f(x)}|x\\rangle|-\\rangle$. Now boolean evaluation lives cleanly inside the **relative phase** of every basis term $|x\\rangle$. We decode global correlations across those signs via a second layer of $H^{\\otimes n}$ using the **Walsh–Hadamard** transform $H^{\\otimes n}|x\\rangle = \\frac{1}{\\sqrt{2^n}} \\sum_{z\\in\\{0,1\\}^n} (-1)^{x\\cdot z} |z\\rangle$.",
                    ),
                    equations=[
                        r"H^{\otimes n}|x\rangle = \frac{1}{\sqrt{2^n}} \sum_{z \in \{0,1\}^n} (-1)^{x \cdot z} |z\rangle, \quad x \cdot z = \sum_{i=0}^{n-1} x_i z_i \bmod 2",
                        r"|0^n\rangle|-\rangle \xrightarrow{H^{\otimes n}\otimes I} \frac{1}{\sqrt{2^n}}\sum_x |x\rangle|-\rangle \xrightarrow{U_f} \frac{1}{\sqrt{2^n}}\sum_x (-1)^{f(x)}|x\rangle|-\rangle \xrightarrow{H^{\otimes n}} \sum_z \left[\frac{1}{2^n}\sum_x (-1)^{f(x) \oplus x\cdot z}\right]|z\rangle|-\rangle",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-oracle-phase-type",
                        prompt=BiText(
                            es="Para transformar un oráculo XOR U_f|x⟩|y⟩ = |x⟩|y ⊕ f(x)⟩ en un oráculo de fase (−1)^{f(x)}|x⟩, ¿en qué estado debes preparar el qubit auxiliar |y⟩ antes de llamar a U_f?",
                            en="To turn an XOR oracle U_f|x⟩|y⟩ = |x⟩|y ⊕ f(x)⟩ into a phase oracle (−1)^{f(x)}|x⟩, how must you initialize ancilla |y⟩ before calling U_f?",
                        ),
                        options=[
                            BiText(es="En |0⟩ puro para leer directamente el bit clásico f(x) al medir y", en="In pure |0⟩ to read out the classical bit f(x) directly on ancilla y"),
                            BiText(es="En |+⟩ para que toda fase relativa afecte por igual a 0 y 1", en="In |+⟩ so every bit outcome adds identical phase to 0 and 1"),
                            BiText(es="En |−⟩ = (|0⟩−|1⟩)/√2 para activar Phase Kickback hacia |x⟩", en="In |−⟩ = (|0⟩−|1⟩)/√2 so Phase Kickback pushes (−1)^{f(x)} onto |x⟩"),
                            BiText(es="En |+i⟩ para rotar f(x) alrededor del eje Y antes de Hadamard", en="In |+i⟩ to rotate f(x) around the Y axis before applying Hadamard"),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="Solo |−⟩ cumple X|−⟩ = −|−⟩, convirtiendo la suma módulo 2 y⊕1 en una fase (−1)^{f(x)} factorizada fuera de la ancilla.",
                            en="Only |−⟩ satisfies X|−⟩ = −|−⟩, converting conditional bit-flip y⊕1 into an overall factored phase (−1)^{f(x)}.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Deutsch–Jozsa y Bernstein–Vazirani: Rompiendo la Barrera Lineal",
                        en="2. Deutsch–Jozsa & Bernstein–Vazirani: Beating Linear Query Bounds",
                    ),
                    body=BiText(
                        es="En **Deutsch–Jozsa**, garantizamos que $f$ es *constante* (siempre 0 o siempre 1) o *balanceada* (exactamente mitad 0 y mitad 1). Calculando la amplitud del estado $|0^n\\rangle$ obtenemos $c_{0^n} = \\frac{1}{2^n}\\sum_x (-1)^{f(x)}$: si $f$ es constante vale $\\pm 1$ (probabilidad $100\\%$ de medir $0^n$); si es balanceada suma exactamente $0$ (¡imposible medir $0^n$!). Un computador clásico determinista necesita hasta $2^{n-1}+1$ consultas en el peor caso, frente a **1 sola consulta** cuántica. En **Bernstein–Vazirani (BV)**, $f_s(x) = s\\cdot x \\bmod 2$ oculta una clave secreta $s \\in \\{0,1\\}^n$. Sustituyendo $f(x) = s\\cdot x$, la amplitud de $|z\\rangle$ es $\\frac{1}{2^n}\\sum_x (-1)^{(s\\oplus z)\\cdot x} = \\delta_{z, s}$: una única evaluación revela el vector completo $s$ con $100\\%$ de certeza (frente a $n$ consultas clásicas).",
                        en="In **Deutsch–Jozsa**, $f$ is promised either *constant* (always 0 or always 1) or *balanced* (0 on half the inputs, 1 on half). Evaluating the final amplitude of $|0^n\\rangle$ yields $c_{0^n} = \\frac{1}{2^n}\\sum_x (-1)^{f(x)}$: equal to $\\pm 1$ (100% chance of measuring $0^n$) if constant, or identically $0$ if balanced! Classical deterministic evaluation requires up to $2^{n-1}+1$ queries worst-case vs. just **1 quantum query**. In **Bernstein–Vazirani (BV)**, $f_s(x) = s\\cdot x \\bmod 2$ hides a secret bitstring $s \\in \\{0,1\\}^n$. Plugging $f(x) = s\\cdot x$ into the Walsh–Hadamard sum gives amplitude $\\frac{1}{2^n}\\sum_x (-1)^{(s\\oplus z)\\cdot x} = \\delta_{z, s}$, recovering all $n$ bits of $s$ in **1 single query** vs. $n$ classical queries.",
                    ),
                    equations=[
                        r"P(0^n)_{\text{DJ}} = \left|\frac{1}{2^n}\sum_{x\in\{0,1\}^n} (-1)^{f(x)}\right|^2 = \begin{cases} 1 & f \text{ constante} \\ 0 & f \text{ balanceada} \end{cases}",
                        r"H^{\otimes n}\left(\frac{1}{\sqrt{2^n}}\sum_{x} (-1)^{s\cdot x}|x\rangle\right) = |s\rangle \quad \text{(Bernstein–Vazirani: 1 consulta)}",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="3. Implementación en Qiskit 2.x: Bernstein–Vazirani para s = '101'",
                        en="3. Qiskit 2.x Implementation: Bernstein–Vazirani for Secret s = '101'",
                    ),
                    body=BiText(
                        es="Para codificar el oráculo $f_s(x) = s \\cdot x \\bmod 2$ en Qiskit con ancilla en $q_n$ (`|−⟩`), aplicamos una puerta `qc.cx(i, n)` por cada bit `s_i == 1` (recordando el orden **little-endian**: en la cadena `'101'`, `q0` recibe el bit derecho `'1'`, `q1` recibe `'0'` y `q2` recibe el bit izquierdo `'1'`).\n1) Preparamos $q_0, q_1, q_2$ con $H$, y la ancilla $q_3$ con `X; H` ($|-\\rangle$).\n2) Aplicamos `cx(0, 3)` y `cx(2, 3)`.\n3) Deshacemos con $H$ en $q_0, q_1, q_2$ y medimos: con probabilidad $100\\%$ leemos `'101'` en un solo disparo!",
                        en="To implement the BV oracle $f_s(x) = s \\cdot x \\bmod 2$ with ancilla at $q_n$ (`|−⟩`), apply `qc.cx(i, n)` for each `1` bit of secret string `s` (mind Qiskit **little-endian** indexing: in string `'101'`, `q0` corresponds to rightmost `'1'`, `q1` to `'0'`, and `q2` to leftmost `'1'`).\n1) Place data qubits `q0..q2` into `|+⟩` via `H`, and ancilla `q3` into `|−⟩` via `X; H`.\n2) Apply `cx(0, 3)` and `cx(2, 3)`.\n3) Apply `H` back on `q0..q2` and sample: 100% of shots read `'101'` in a single oracle call!",
                    ),
                    code_example=(
                        "from qiskit import QuantumCircuit\n"
                        "from qiskit.quantum_info import Statevector\n\n"
                        "secret = '101'  # q2=1, q1=0, q0=1 (little-endian)\n"
                        "n = len(secret)\n"
                        "qc = QuantumCircuit(n + 1, n)\n"
                        "qc.x(n); qc.h(n)          # Ancilla in |->\n"
                        "qc.h(range(n))            # Uniform superposition on data register\n"
                        "for i, bit in enumerate(reversed(secret)):\n"
                        "    if bit == '1':\n"
                        "        qc.cx(i, n)\n"
                        "qc.h(range(n))            # Decode hidden string s by interference\n"
                        "probs = Statevector.from_instruction(qc).probabilities_dict(qargs=range(n))\n"
                        "print('Recovered bitstring distribution:', {k: round(float(v), 4) for k, v in probs.items()})\n"
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-bv-one-shot",
                        prompt=BiText(
                            es="En el circuito de Bernstein–Vazirani sobre n=10 qubits con secreto s='1011001010', ¿cuántas llamadas al oráculo U_f hacen falta para recuperar s sin ruido en hardware ideal?",
                            en="In Bernstein–Vazirani on n=10 qubits with secret s='1011001010', how many calls to oracle U_f are required on noiseless ideal hardware?",
                        ),
                        options=[
                            BiText(es="10 llamadas secuenciales (una por cada bit de s)", en="10 sequential queries (one per bit position in s)"),
                            BiText(es="1024 llamadas para muestrear todo el espacio binario", en="1024 queries to cover the entire 10-bit search domain"),
                            BiText(es="32 llamadas proporcionales a √2^10 como en Grover", en="32 queries scaling as √2^10 like Grover search"),
                            BiText(es="1 sola llamada al oráculo flanqueada por Hadamards", en="Strictly 1 single oracle call flanked by Hadamards"),
                        ],
                        correct_index=3,
                        explanation=BiText(
                            es="Independientemente de n (10 o 1000 bits), BV prepara la superposición completa y extrae s mediante un único uso del oráculo + H^{⊗n}.",
                            en="Regardless of n (10 or 1000 bits), BV evaluates in superposition and isolates exact |s⟩ after just 1 oracle query + H^{⊗n}.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. El Algoritmo de Simon: Salto Exponencial y Puente Directo hacia Shor",
                        en="4. Simon's Algorithm: First Exponential Gap & Direct Bridge to Shor",
                    ),
                    body=BiText(
                        es="Aunque Deutsch–Jozsa (contra determinismo) y BV (separación lineal 1 vs $n$) fueron pasos conceptuales, **el algoritmo de Simon (1994)** logró la primera separación exponencial frente a algoritmos clásicos *probabilísticos* (BPP). La promesa es: existe un período oculto $s \\neq 0^n$ tal que $f(x) = f(y) \\iff y \\in \\{x, x \\oplus s\\}$. Tras consultar $U_f$ sin borrado completo, medir el segundo registro proyecta el primero a $\\frac{1}{\\sqrt{2}}(|x_0\\rangle + |x_0 \\oplus s\\rangle)$. Al aplicar $H^{\\otimes n}$ e interferir, cualquier resultado $y$ cuya paridad sea $y\\cdot s \\equiv 1 \\pmod 2$ sufre interferencia destructiva exacta (amplitud $1 + (-1)^1 = 0$), por lo que solo aparecen vectores ortogonales **$y \\cdot s \\equiv 0 \\pmod 2$**. Repitiendo $O(n)$ veces y resolviendo por eliminación gaussiana en $\\mathbb{F}_2$ hallamos $s$, mientras clásicamente buscar colisiones cuesta $\\Omega(2^{n/2})$ por paradoja del cumpleaños. Shor tomó exactamente esta idea y sustituyó el grupo binario $(\\mathbb{Z}_2^n, \\oplus)$ y $H^{\\otimes n}$ por el grupo cíclico $(\\mathbb{Z}_{2^n}, +)$ y la **Transformada Cuántica de Fourier (QFT)**.",
                        en="While Deutsch–Jozsa (vs. deterministic P) and BV (1 vs. $n$) marked milestones, **Simon's algorithm (1994)** established the first provable exponential speedup over *randomized* classical computers (BPP). Promise: a secret string $s \\neq 0^n$ satisfies $f(x) = f(y) \\iff y \\in \\{x, x \\oplus s\\}$. After querying $U_f$ and measuring the output register, the input register collapses onto $\\frac{1}{\\sqrt{2}}(|x_0\\rangle + |x_0 \\oplus s\\rangle)$. Applying $H^{\\otimes n}$ cancels every bitstring $y$ with $y\\cdot s \\equiv 1 \\pmod 2$ (amplitude $1 + (-1)^1 = 0$), leaving strictly vectors obeying **$y \\cdot s \\equiv 0 \\pmod 2$**. Repeating $O(n)$ shots and running classical Gaussian elimination over $\\mathbb{F}_2$ reveals $s$, beating the $\\Omega(2^{n/2})$ classical birthday-paradox collision bound. Peter Shor directly generalized this insight by replacing $(\\mathbb{Z}_2^n, \\oplus)$ and $H^{\\otimes n}$ with cyclic addition $(\\mathbb{Z}_{2^n}, +)$ and the **Quantum Fourier Transform (QFT)**!",
                    ),
                    equations=[
                        r"H^{\otimes n}\!\left(\frac{|x_0\rangle + |x_0 \oplus s\rangle}{\sqrt{2}}\right) = \frac{1}{\sqrt{2^{n-1}}}\sum_{y : y \cdot s = 0} (-1)^{x_0 \cdot y}|y\rangle",
                    ],
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="bernstein_vazirani",
                title=BiText(
                    es="Explorar Oráculo Bernstein–Vazirani s='101' en Circuit Studio",
                    en="Explore Bernstein–Vazirani Oracle s='101' in Circuit Studio",
                ),
                instructions=BiText(
                    es="Carga el circuito `bernstein_vazirani` (3 qubits de datos q0–q2 más ancilla q3 en |−⟩) y usa el Stepper para ver cómo CNOT empuja la fase sobre q0 y q2 antes del H final.",
                    en="Run `bernstein_vazirani` (3 data qubits q0–q2 plus ancilla q3 in |−⟩) and use the step-through scrubber to see CNOT kick back phase onto q0 and q2 before the final H layer.",
                ),
                default_result_tab="counts",
                missions=[
                    LabMission(
                        id="mission-bv-secret",
                        title=BiText(
                            es="Misión POE: Descifra la cadena secreta en 1 ejecución",
                            en="POE Mission: Extract the Hidden Bitstring in 1 Shot",
                        ),
                        poe_predict_prompt=BiText(
                            es="El preset `bernstein_vazirani` aplica CNOT(q0→q3) y CNOT(q2→q3) con ancilla q3=|−⟩, luego H en q0..q2 y mide todos los 4 qubits (|q3 q2 q1 q0⟩). ¿Qué verás?",
                            en="Preset `bernstein_vazirani` applies CNOT(q0→q3) and CNOT(q2→q3) with ancilla q3=|−⟩, then H on q0..q2 and measures all 4 qubits (|q3 q2 q1 q0⟩). What appears?",
                        ),
                        poe_predict_options=[
                            BiText(es="Distribución uniforme entre las 16 cadenas binarias posibles", en="Uniform 1/16 distribution across all 16 four-bit bitstrings"),
                            BiText(es="Solo '0000' y '1000' por cancelación completa de los Hadamards", en="Only '0000' and '1000' from total Hadamard cancellation"),
                            BiText(es="Exclusivamente '0101' y '1101' (los 3 bits bajos q2 q1 q0 fijados en '101')", en="Exclusively '0101' and '1101' (rightmost data bits q2 q1 q0 pinned at '101')"),
                            BiText(es="Únicamente '0110' y '1110' tras invertir el orden en big-endian", en="Exclusively '0110' and '1110' after reversing into big-endian order"),
                        ],
                        poe_predict_correct=2,
                        goal=BiText(
                            es="Simula `bernstein_vazirani` y comprueba que ≥ 95% de los conteos caen exclusivamente en '0101' y '1101' (código oculto q2q1q0 = '101').",
                            en="Simulate `bernstein_vazirani` and verify ≥ 95% of counts land exclusively on '0101' and '1101' (hidden secret q2q1q0 = '101').",
                        ),
                        verify_kind="circuit_state",
                        verify_params={"expected_outcomes": ["0101", "1101"], "min_combined_prob": 0.95},
                        explain_prompt=BiText(
                            es="¿Por qué q3 oscila 50/50 entre '0' y '1' al final? Porque la ancilla fue preparada en |−⟩ y nunca volvió a pasar por H antes de la medición en base Z.",
                            en="Why does ancilla q3 flip 50/50 between '0' and '1'? Because q3 stayed in |−⟩ and did not undergo a final H before Z readout—never disturbing data bits '101'.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-oracle-kickback",
                    prompt=BiText(
                        es="¿Por qué el oráculo de Deutsch–Jozsa y BV prepara la ancilla en |−⟩ = (|0⟩−|1⟩)/√2 antes de llamar a U_f?",
                        en="Why do Deutsch–Jozsa and BV prepare the ancilla in |−⟩ = (|0⟩−|1⟩)/√2 prior to calling U_f?",
                    ),
                    options=[
                        BiText(es="Para amplificar en √N la señal del estado objetivo tras N/2 pasos", en="To boost target amplitude by √N after running N/2 reflection steps"),
                        BiText(es="Para transformar y⊕f(x) en una fase (−1)^{f(x)} sobre el registro |x⟩", en="To turn bit-XOR y⊕f(x) into a relative phase (−1)^{f(x)} on |x⟩"),
                        BiText(es="Para prevenir decoherencia térmica T1/T2 dentro de circuitos dinámicos", en="To suppress physical T1/T2 relaxation inside dynamic loops"),
                        BiText(es="Para forzar el ordenamiento big-endian al exportar las cuentas finales", en="To force big-endian register ordering when printing histograms"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Dado que X|−⟩ = −|−⟩, aplicar U_f sobre |x⟩|−⟩ produce (−1)^{f(x)}|x⟩|−⟩ (oráculo de fase sin entrelazar la ancilla).",
                        en="Since X|−⟩ = −|−⟩, U_f|x⟩|−⟩ = (−1)^{f(x)}|x⟩|−⟩, implementing a clean phase oracle.",
                    ),
                ),
                QuizQuestion(
                    id="q2-dj-queries",
                    prompt=BiText(
                        es="Para distinguir si una función booleana de n = 20 bits es constante o balanceada sin error (determinista), ¿cuántas consultas necesita el peor caso clásico vs. Deutsch–Jozsa?",
                        en="To distinguish a constant from a balanced Boolean function on n = 20 bits with 100% certainty, how many queries are required classically worst-case vs. Deutsch–Jozsa?",
                    ),
                    options=[
                        BiText(es="20 consultas clásicas frente a 20 consultas en circuito cuántico", en="20 classical queries vs. 20 quantum circuit queries"),
                        BiText(es="2^10 = 1024 consultas clásicas frente a √2^20 = 1024 cuánticas", en="2^10 = 1024 classical queries vs. √2^20 = 1024 quantum queries"),
                        BiText(es="2^19 + 1 = 524,289 consultas clásicas frente a 1 consulta cuántica", en="2^19 + 1 = 524,289 classical queries vs. 1 single quantum query"),
                        BiText(es="1 consulta clásica por paridad aleatoria frente a log₂(20) cuánticas", en="1 classical parity query vs. log₂(20) quantum oracle queries"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Clásicamente podrías ver 2^{n-1} ceros seguidos antes de asegurarte que no es balanceada (2^{n-1}+1); cuánticamente basta 1 consulta al oráculo.",
                        en="Classically you might draw 2^{n-1} identical outputs before ruling out balanced functions (requiring 2^{n-1}+1); DJ decides in 1 query.",
                    ),
                ),
                QuizQuestion(
                    id="q3-bv-little-endian",
                    prompt=BiText(
                        es="En Bernstein–Vazirani con 4 qubits de datos (q3..q0), implementas únicamente `qc.cx(1, 4)` y `qc.cx(3, 4)` sobre ancilla q4=|−⟩. ¿Cuál es la cadena secreta s en orden Qiskit |q3 q2 q1 q0⟩?",
                        en="In Bernstein–Vazirani with 4 data qubits (q3..q0), you place only `qc.cx(1, 4)` and `qc.cx(3, 4)` targeting ancilla q4=|−⟩. What secret string s emerges in Qiskit |q3 q2 q1 q0⟩?",
                    ),
                    options=[
                        BiText(es="'1010', ya que s₃ = 1 (izquierda) y s₁ = 1 mientras s₂ = s₀ = 0", en="'1010', since s₃ = 1 (left) and s₁ = 1 while s₂ = s₀ = 0"),
                        BiText(es="'0101', ya que q0 siempre ocupa la posición izquierda del vector", en="'0101', because q0 always occupies the leftmost position"),
                        BiText(es="'1100', al desplazarse los CNOTs hacia los bits más altos", en="'1100', as active CNOT wires shift toward upper register bits"),
                        BiText(es="'0011', ya que se agrupan las puertas contiguas al final", en="'0011', as sequential CNOTs pack toward lower indices"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Activar q3 y q1 pone 1 en las posiciones 3 y 1 de |q3 q2 q1 q0⟩, resultando '1010'.",
                        en="Coupling q3 and q1 sets indices 3 and 1 of |q3 q2 q1 q0⟩ to 1, giving '1010'.",
                    ),
                ),
                QuizQuestion(
                    id="q4-simon-condition",
                    prompt=BiText(
                        es="En cada ejecución del circuito de Simon con período XOR oculto s, ¿qué propiedad matemática cumplen todos los bitstrings y medidos al final?",
                        en="In every shot of Simon's circuit with hidden XOR period s, what algebraic condition must every measured bitstring y obey?",
                    ),
                    options=[
                        BiText(es="y · s ≡ 1 (mod 2) con interferencia destructiva en el origen", en="y · s ≡ 1 (mod 2) with destructive interference at origin"),
                        BiText(es="y = x₀ ⊕ s exactamente tras una sola ronda sin postproceso", en="y = x₀ ⊕ s directly after a single shot without linear solving"),
                        BiText(es="y es siempre un múltiplo entero de 2^n / s módulo 2^n", en="y is always an integer multiple of 2^n / s modulo 2^n"),
                        BiText(es="y · s ≡ 0 (mod 2), permitiendo resolver s con O(n) muestras", en="y · s ≡ 0 (mod 2), letting Gaussian elimination recover s in O(n)"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Los términos y con y·s = 1 se cancelan por suma (1 + (−1) = 0); solo sobreviven vectores en el subespacio ortogonal y·s ≡ 0 (mod 2).",
                        en="Outcomes with y·s = 1 cancel destructively (1 − 1 = 0), confining samples strictly to the subspace y·s ≡ 0 (mod 2).",
                    ),
                ),
                QuizQuestion(
                    id="q5-simon-to-shor",
                    prompt=BiText(
                        es="¿Qué papel histórico desempeñó el algoritmo de Simon en el descubrimiento del algoritmo de factorización de Shor?",
                        en="What historical role did Simon's algorithm play in the discovery of Shor's factoring algorithm?",
                    ),
                    options=[
                        BiText(es="Demostró que todo problema NP se reduce a búsqueda de Grover", en="Proved that every NP problem reduces cleanly to Grover search"),
                        BiText(es="Sustituyó la aritmética modular por circuitos variacionales QAOA", en="Replaced modular arithmetic with variational QAOA ansatze"),
                        BiText(es="Inspiró cambiar el período XOR (ℤ₂^n) por período aditivo vía QFT", en="Inspired replacing XOR period (ℤ₂^n) with modular period via QFT"),
                        BiText(es="Eliminó por completo la necesidad de interferencia entre amplitudes", en="Eliminated quantum interference entirely in favor of classical sorting"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Shor generalizó el muestreo de Fourier de Simon del grupo binario (ℤ₂^n, ⊕) al grupo cíclico aritmético (ℤ_N, +) usando QFT.",
                        en="Shor generalized Simon's Fourier period sampling from bitwise XOR (ℤ₂^n) to integer modular periods using QFT.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="Quantum Complexity Theory (Bernstein–Vazirani Algorithm)",
                    authors_or_org="E. Bernstein & U. Vazirani (SIAM J. Comput.)",
                    year=1997,
                    url="https://epubs.siam.org/doi/10.1137/S0097539796300921",
                ),
                Reference(
                    title="On the Power of Quantum Computation (Simon's Algorithm)",
                    authors_or_org="Daniel R. Simon (SIAM J. Comput.)",
                    year=1997,
                    url="https://epubs.siam.org/doi/10.1137/S0097539796298637",
                ),
            ],
            tags=["deutsch-jozsa", "bernstein-vazirani", "simon", "oracles", "kickback"],
        ),
        Lesson(
            id="algo-oracles-qft-shor",
            track_id="spec-algorithms",
            order=2,
            title=BiText(
                es="Transformada Cuántica de Fourier (QFT), QPE y Factorización de Shor",
                en="Quantum Fourier Transform (QFT), QPE & Shor's Factoring",
            ),
            summary=BiText(
                es="Cómo la QFT generaliza Hadamard a ℤ_{2^n} en O(n²) puertas para impulsar la Estimación de Fase Cuántica (QPE) y la factorización de enteros de Shor.",
                en="How QFT generalizes Hadamard to ℤ_{2^n} in O(n²) gates to power Quantum Phase Estimation (QPE) and Shor's polynomial-time factoring.",
            ),
            difficulty="intermediate",
            estimated_minutes=55,
            prerequisites=["algo-oracles-dj-bv-simon"],
            learning_objectives=[
                BiText(
                    es="Descomponer la QFT en puertas Hadamard, fases controladas CR_k y SWAPs analizando su complejidad O(n²).",
                    en="Decompose QFT into Hadamards, controlled phases CR_k, and SWAPs, verifying its O(n²) gate scaling.",
                ),
                BiText(
                    es="Explicar cómo QPE + QFT⁻¹ + fracciones continuas extraen el período r de aˣ mod N para factorizar enteros.",
                    en="Explain how QPE + inverse QFT + continued fractions extract the modular order r of aˣ mod N to factor integers.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. La Transformada Cuántica de Fourier (QFT) sobre ℤ_{2^n}",
                        en="1. The Quantum Fourier Transform (QFT) on ℤ_{2^n}",
                    ),
                    body=BiText(
                        es="Así como $H^{\\otimes n}$ descubre periodicidades XOR en Simon, la **QFT** generaliza Hadamard al grupo aditivo $\\mathbb{Z}_{2^n}$, mapeando periodicidades numéricas en picos de frecuencia mediante $n(n+1)/2 = O(n^2)$ puertas elementales (frente a $O(n 2^n)$ de la FFT clásica sobre el vector completo de amplitudes). Factorizando el resultado en tensor producto qubit a qubit, el circuito alterna puertas Hadamard y rotaciones de fase controlada $R_k = \\operatorname{diag}(1, e^{2\\pi i / 2^k})$.",
                        en="Just as $H^{\\otimes n}$ reveals bitwise XOR periods in Simon, the **QFT** generalizes Hadamard to modular addition on $\\mathbb{Z}_{2^n}$, mapping arithmetic periods to sharp frequency peaks using only $n(n+1)/2 = O(n^2)$ gates (vs. $O(n 2^n)$ for classical FFT over the full state vector). Writing the output as a separable qubit product turns QFT into a clean ladder of Hadamards and controlled phase gates $R_k = \\operatorname{diag}(1, e^{2\\pi i / 2^k})$.",
                    ),
                    equations=[
                        r"\text{QFT}|x\rangle = \frac{1}{\sqrt{2^n}} \sum_{k=0}^{2^n-1} e^{2\pi i x k / 2^n} |k\rangle",
                        r"U_{\text{mod}}|y\rangle = |ay \bmod N\rangle \implies \varphi_s \approx \frac{s}{r} \xrightarrow{\text{Fracciones Continuas}} r",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Estimación de Fase (QPE) y Reducción de Factorización de Shor",
                        en="2. Quantum Phase Estimation (QPE) & Shor's Factoring Reduction",
                    ),
                    body=BiText(
                        es="La teoría elemental de números reduce factorizar un compuesto impar $N$ a hallar el orden multiplicativo $r$ tal que $a^r \\equiv 1 \\pmod N$ usando el algoritmo clásico de Euclides sobre $\\gcd(a^{r/2}\\pm 1, N)$. En el lado cuántico, aunque $|1\\rangle$ no es autoestado aislado, forma una superposición uniforme de los $r$ autoestados $|u_s\\rangle$ de la multiplicación modular $U_a|y\\rangle = |ay \\bmod N\\rangle$. Aplicando potencias controladas $U_a^{2^k}$ seguidas de $\\text{QFT}^\\dagger$, **QPE** proyecta un múltiplo entero $s/r$ con $O(\\log N)$ bits de precisión, permitiendo recuperar $r$ en $O((\\log N)^3)$ puertas totales mediante fracciones continuas.",
                        en="Elementary number theory reduces factoring an odd composite $N$ to finding the multiplicative order $r$ satisfying $a^r \\equiv 1 \\pmod N$, then taking $\\gcd(a^{r/2}\\pm 1, N)$ via Euclid's algorithm. Quantumly, although $|1\\rangle$ is not a single eigenstate, it forms an equal superposition over all $r$ eigenstates $|u_s\\rangle$ of modular multiplication $U_a|y\\rangle = |ay \\bmod N\\rangle$. Applying controlled powers $U_a^{2^k}$ followed by inverse $\\text{QFT}^\\dagger$, **QPE** outputs rational approximants $s/r$ to $O(\\log N)$ bits, letting continued fractions extract $r$ in $O((\\log N)^3)$ total gates.",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="qft_3q",
                title=BiText(
                    es="Explorar la QFT de 3 Qubits en Circuit Studio",
                    en="Explore the 3-Qubit QFT in Circuit Studio",
                ),
                instructions=BiText(
                    es="Carga el preset `qft_3q` (sobre |101⟩ = 5) e inspecciona Círculos/Statevector: todas las probabilidades valen 1/8 = 12.5%, pero la información vive íntegramente en las rotaciones de fase.",
                    en="Run preset `qft_3q` (applied to |101⟩ = 5) and open the Circles/Statevector tabs: every basis state has uniform 12.5% probability, encoding the integer 5 purely inside winding relative phases.",
                ),
                default_result_tab="circles",
                missions=[
                    LabMission(
                        id="mission-qft-winding",
                        title=BiText(
                            es="Misión POE: Observa el enrollamiento de fase de QFT|5⟩",
                            en="POE Mission: Observe Phase Winding in QFT|5⟩",
                        ),
                        poe_predict_prompt=BiText(
                            es="Si aplicas la QFT exacta de 3 qubits al estado base computacional |101⟩ (valor 5), ¿cómo lucirán las probabilidades de medición P(k) en base Z?",
                            en="If you apply exact 3-qubit QFT to computational basis state |101⟩ (value 5), what do the Z-basis probabilities P(k) look like?",
                        ),
                        poe_predict_options=[
                            BiText(es="Un único pico 100% concentrado en |101⟩ = 5 igual que antes", en="A single 100% probability spike centered on |101⟩ = 5"),
                            BiText(es="P(k) = 1/8 = 12.5% uniforme en los 8 estados, variando solo la fase", en="Uniform P(k) = 1/8 = 12.5% across all 8 states; only phase varies"),
                            BiText(es="Solo estados pares ('000', '010', '100', '110') reciben amplitud", en="Only even bitstrings ('000', '010', '100', '110') hold amplitude"),
                            BiText(es="Probabilidad nula en |000⟩ y 100% en el estado reflejado |010⟩", en="Zero probability on |000⟩ and 100% reflected onto |010⟩"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Simula `qft_3q` y cambia a la pestaña Círculos/Statevector para observar cómo cada índice k gira un múltiplo constante 5·(2π/8) rad.",
                            en="Simulate `qft_3q` and switch to the Circles/Statevector view to trace how phases rotate by constant steps 5·(2π/8) across k = 0..7.",
                        ),
                        verify_kind="manual_poe",
                        verify_params={"preset": "qft_3q"},
                        explain_prompt=BiText(
                            es="Conecta QFT con la DFT clásica: un pico aislado en el tiempo (|5⟩) se convierte en magnitud uniforme en frecuencia con una pendiente lineal de fase.",
                            en="Connect QFT to classical DFT: an impulse in computational time (|5⟩) transforms into flat frequency magnitudes with a clean phase winding rate proportional to 5.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-qft-complexity",
                    prompt=BiText(
                        es="¿Cuántas puertas elementales requiere la Transformada Cuántica de Fourier exacta sobre n qubits?",
                        en="How many elementary gates does the exact Quantum Fourier Transform require on n qubits?",
                    ),
                    options=[
                        BiText(es="O(n) puertas lineales al usar solamente Hadamard locales", en="O(n) linear scaling using single-qubit Hadamards alone"),
                        BiText(es="O(n · 2ⁿ) puertas al igual que la transformada FFT clásica", en="O(n · 2ⁿ) gates matching classical Fast Fourier Transform cost"),
                        BiText(es="O(n²) puertas entre Hadamards y rotaciones controladas", en="O(n²) gates combining Hadamards and controlled phase gates"),
                        BiText(es="O(2ⁿ) puertas para recorrer todas las frecuencias discretas", en="O(2ⁿ) gates to enumerate every discrete Fourier frequency"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Cada qubit necesita 1 Hadamard y hasta n−1 rotaciones de fase controlada, sumando n(n+1)/2 = O(n²) puertas (e incluso O(n log n) aproximada).",
                        en="Each qubit takes 1 Hadamard plus controlled phase rotations totaling n(n+1)/2 = O(n²) gates (O(n log n) approximate).",
                    ),
                ),
                QuizQuestion(
                    id="q2-shor-core",
                    prompt=BiText(
                        es="¿Qué subrutina cuántica dentro del algoritmo de Shor aporta la ventaja exponencial frente al mejor algoritmo clásico conocido?",
                        en="Which quantum subroutine inside Shor's algorithm provides the exponential speedup?",
                    ),
                    options=[
                        BiText(es="Encontrar el período r de f(x) = aˣ mod N mediante QPE y QFT⁻¹", en="Finding the order/period r of f(x) = aˣ mod N via QPE and QFT⁻¹"),
                        BiText(es="Probar simultáneamente todos los divisores candidatos con Hadamard", en="Evaluating every candidate divisor in parallel and reading them out"),
                        BiText(es="Aplicar búsqueda no estructurada de Grover sobre los √N divisores", en="Running unstructured Grover search over all √N trial divisors"),
                        BiText(es="Optimizar el máximo común divisor con capas variacionales QAOA", en="Optimizing greatest common divisor steps via variational QAOA"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Shor reduce la factorización a hallar el orden r de a mod N; la interferencia de QFT concentra la probabilidad en múltiplos de 2ⁿ/r.",
                        en="Shor reduces factoring to order-finding mod N; QFT interference concentrates amplitude at integer multiples of 2ⁿ/r.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer",
                    authors_or_org="Peter W. Shor (SIAM J. Comput.)",
                    year=1997,
                    url="https://epubs.siam.org/doi/10.1137/S0097539795293172",
                ),
                Reference(
                    title="IBM Quantum Learning — Phase Estimation & Shor's Algorithm",
                    authors_or_org="John Watrous / IBM Quantum",
                    year=2025,
                    url="https://learning.quantum.ibm.com/course/fundamentals-of-quantum-algorithms/phase-estimation-and-factoring",
                ),
            ],
            tags=["qft", "qpe", "shor", "continued-fractions"],
        ),
        Lesson(
            id="algo-grover-amplitude",
            track_id="spec-algorithms",
            order=3,
            title=BiText(
                es="Búsqueda de Grover, Amplificación de Amplitud y Límite Óptimo Ω(√N)",
                en="Grover Search, Amplitude Amplification & the Optimal Ω(√N) Bound",
            ),
            summary=BiText(
                es="Interpretación geométrica como rotación en un subespacio 2D, cuántas iteraciones aplicar sin sobre-rotar y prueba BBBV de optimalidad.",
                en="Geometric 2D subspace rotation, optimal iteration count (avoiding over-rotation), and BBBV query optimality proof.",
            ),
            difficulty="intermediate",
            estimated_minutes=45,
            prerequisites=["algo-oracles-qft-shor"],
            learning_objectives=[
                BiText(
                    es="Visualizar el operador de Grover G = D·O como dos reflexiones cuyo producto es una rotación de 2θ.",
                    en="Visualize Grover operator G = D·O as two reflections forming a 2θ rotation in a 2D plane.",
                ),
                BiText(
                    es="Calcular el número óptimo de iteraciones R ≈ (π/4)√(N/M) y generalizar a Quantum Amplitude Estimation.",
                    en="Compute optimal iterations R ≈ (π/4)√(N/M) and generalize to Quantum Amplitude Estimation.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Geometría de Dos Reflexiones",
                        en="1. Geometry of Two Reflections",
                    ),
                    body=BiText(
                        es="En un espacio de $N=2^n$ elementos con $M$ soluciones válidas, dividimos el estado uniforme $|s\\rangle$ en dos componentes ortogonales: la superposición de no-soluciones $|w_\\perp\\rangle$ y de soluciones $|w\\rangle$. El oráculo invierte la fase de $|w\\rangle$ ($O = I - 2|w\\rangle\\langle w|$) y el difusor refleja respecto a $|s\\rangle$ ($D = 2|s\\rangle\\langle s| - I$). Dos reflexiones en un plano producen una rotación de ángulo $2\\theta$ hacia $|w\\rangle$, alcanzando probabilidad $\\approx 1$ en $\\lfloor \\frac{\\pi}{4}\\sqrt{N/M}\\rfloor$ pasos.",
                        en="Across $N=2^n$ items with $M$ solutions, split uniform $|s\\rangle$ into orthogonal non-solutions $|w_\\perp\\rangle$ and marked solutions $|w\\rangle$. The oracle reflects across $|w_\\perp\\rangle$ ($O = I - 2|w\\rangle\\langle w|$) while the diffuser reflects across $|s\\rangle$ ($D = 2|s\\rangle\\langle s| - I$). Two reflections in a 2D plane produce a clean rotation by $2\\theta$ toward $|w\\rangle$, peaking near $1$ at $\\lfloor \\frac{\\pi}{4}\\sqrt{N/M}\\rfloor$ queries.",
                    ),
                    equations=[
                        r"G^k |s\rangle = \cos\!\big((2k+1)\theta\big)|w_\perp\rangle + \sin\!\big((2k+1)\theta\big)|w\rangle, \quad \sin\theta = \sqrt{\frac{M}{N}}",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Amplificación General, Estimación de Amplitud y Límite BBBV",
                        en="2. Generalized Amplitude Amplification, Estimation & BBBV Optimality",
                    ),
                    body=BiText(
                        es="El esquema de Grover se generaliza a cualquier subrutina cuántica $\\mathcal{A}$ (**Amplitude Amplification**): si $\\mathcal{A}|0\\rangle$ acierta con probabilidad $p$, $O(1/\\sqrt{p})$ aplicaciones bastan para elevar el éxito a $\\approx 1$ (frente a $O(1/p)$ clásico), impulsando aceleraciones cuadráticas en Monte Carlo financiero (**Amplitude Estimation**). Por otro lado, el teorema BBBV prueba que ningún algoritmo cuántico de oráculo puede superar $\\Omega(\\sqrt{N})$ en búsqueda no estructurada.",
                        en="Grover generalizes seamlessly to any quantum subroutine $\\mathcal{A}$ (**Amplitude Amplification**): boosting initial success probability $p \\to \\approx 1$ takes $O(1/\\sqrt{p})$ calls instead of classical $O(1/p)$, powering quadratic speedups in financial Monte Carlo (**Amplitude Estimation**). Conversely, the BBBV theorem proves $\\Omega(\\sqrt{N})$ is information-theoretically optimal for unstructured search.",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="grover_2q",
                title=BiText(
                    es="Grover Exacto en 2 Qubits (100% en 1 Paso)",
                    en="Exact 2-Qubit Grover (100% in 1 Step)",
                ),
                instructions=BiText(
                    es="Con N=4, sin(θ)=1/2 ⇒ θ=π/6, por lo que una sola iteración da sin(3·π/6)=1 exacto. Observa en el Stepper cómo el oráculo CZ invierte el signo de |11⟩ y el difusor lo lleva a 100%.",
                    en="For N=4, sin(θ)=1/2 ⇒ θ=π/6, so 1 step gives sin(3·π/6)=1 exactly. Watch in the step-through scrubber how CZ marks |11⟩ with minus sign before the diffuser lifts it to 100%.",
                ),
                default_result_tab="circles",
                missions=[
                    LabMission(
                        id="mission-grover-marked",
                        title=BiText(
                            es="Misión POE: Verifica 100% de probabilidad en el estado marcado |11⟩",
                            en="POE Mission: Confirm 100% Probability on Marked State |11⟩",
                        ),
                        poe_predict_prompt=BiText(
                            es="Sobre |++⟩ = ½(|00⟩+|01⟩+|10⟩+|11⟩), CZ invierte el signo de |11⟩. Antes de ejecutar, ¿qué amplitud tiene la media tras CZ y qué ocurre con |11⟩ tras reflejar?",
                            en="On |++⟩ = ½(|00⟩+|01⟩+|10⟩+|11⟩), CZ negates |11⟩'s phase. Before simulating, what is the mean amplitude and what happens to |11⟩ upon inversion about the mean?",
                        ),
                        poe_predict_options=[
                            BiText(es="La media vale 0 y todos los estados regresan a 25% uniforme", en="The mean equals 0 and all four states remain flat at 25%"),
                            BiText(es="La media vale +1/4; al invertir sobre 1/4, |11⟩ salta exactamente a +1.0 (100%)", en="The mean is +1/4; reflecting about 1/4 lifts |11⟩ exactly to +1.0 (100%)"),
                            BiText(es="La media vale +1/2 y solo se amplifica el par correlacionado |00⟩+|11⟩", en="The mean is +1/2 and only |00⟩+|11⟩ survive together at 50/50"),
                            BiText(es="CZ borra |11⟩ dejando 33.3% en los otros tres estados no marcados", en="CZ cancels |11⟩ leaving 33.3% on the three unmarked bitstrings"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Simula `grover_2q` y verifica que |11⟩ alcance ≥ 95% (ideal 100%) en los resultados finales.",
                            en="Simulate `grover_2q` and verify marked state |11⟩ reaches ≥ 95% (ideal 100%) in the final distribution.",
                        ),
                        verify_kind="circuit_state",
                        verify_params={"expected_outcomes": ["11"], "min_combined_prob": 0.95},
                        explain_prompt=BiText(
                            es="Visualiza `2μ − a_k`: con μ = (0.5+0.5+0.5−0.5)/4 = +0.25, los no marcados 2(0.25)−0.5 = 0 se anulan exactamente y |11⟩ pasa a 2(0.25)−(−0.5) = +1.0.",
                            en="Trace `2μ − a_k` in the Circles tab: with μ = +0.25, unmarked items map to 2(0.25)−0.5 = 0 while |11⟩ jumps to 2(0.25)−(−0.5) = +1.0.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-grover-overrotate",
                    prompt=BiText(
                        es="¿Qué ocurre si ejecutas el doble de iteraciones óptimas de Grover en un circuito sin ruido?",
                        en="What happens if you run twice the optimal number of Grover iterations on a noiseless circuit?",
                    ),
                    options=[
                        BiText(es="La probabilidad de éxito queda saturada al 100% por el resto del ciclo", en="Success probability stays clamped at 100% throughout extra iterations"),
                        BiText(es="El número efectivo de qubits requeridos cae a la mitad tras π/2", en="The active register size halves automatically once passing π/2"),
                        BiText(es="El algoritmo converge determinísticamente hacia el primer estado erróneo", en="The algorithm locks deterministically onto the lowest unmarked index"),
                        BiText(es="El vector sobre-rota pasando |w⟩ y la probabilidad cae cerca de 0", en="The state over-rotates past |w⟩ and success probability drops near 0"),
                    ],
                    correct_index=3,
                    misconception_tag="grover-overrotation",
                    explanation=BiText(
                        es="Al ser una rotación periódica en el plano {|w⊥⟩, |w⟩}, pasarse de π/2 hace que sin((2k+1)θ) vuelva a disminuir.",
                        en="Because Grover is a periodic planar rotation, iterating past π/2 rotates the amplitude back away from |w⟩.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Por qué Grover NO se comporta como una convergencia monótona tipo descenso de gradiente donde más iteraciones siempre ayudan?",
                        en="Tier 2 (Reasoning): Why does Grover NOT act like monotonic gradient descent where running extra iterations is always harmless?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Toda puerta de Grover es unitaria (sin disipación): al ser producto de dos reflexiones, gira rígidamente en un círculo 2D y rebota más allá del objetivo tras θ = π/2.",
                            en="Every Grover step is reversible and unitary: composing two reflections rigidly rotates on a 2D circle, swinging straight past |w⟩ after reaching angle π/2.",
                        ),
                        BiText(
                            es="Porque el difusor de Grover apaga progresivamente las puertas Hadamard tras llegar al máximo de amplitud, volviendo al ruido térmico T2.",
                            en="Because the diffuser gradually turns off Hadamards past peak probability, letting thermal T2 relaxation randomize amplitudes.",
                        ),
                        BiText(
                            es="Porque después de √N pasos el oráculo invierte automáticamente los signos de los estados no marcados en lugar de los marcados.",
                            en="Because after √N iterations the phase oracle automatically flips non-solution bitstrings instead of true solutions.",
                        ),
                        BiText(
                            es="Porque los simuladores clásicos truncan las fases complejas mayores a π radianes al evaluar más de √N iteraciones.",
                            en="Because unitarity breaks down past π/2 radians unless ancilla qubits continually reset the global phase register.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="La unitariedad conserva la norma y prohíbe un punto atractor estable: G^k |s⟩ oscila sinusoidalmente sin detenerse.",
                        en="Unitarity preserves norm and forbids fixed-point attractors: G^k |s⟩ oscillates sinusoidally around the 2D subspace.",
                    ),
                ),
                QuizQuestion(
                    id="q2-grover-bound",
                    prompt=BiText(
                        es="Para búsqueda no estructurada con N = 2⁶⁴ claves y una única solución, la complejidad cuántica óptima de Grover es del orden de:",
                        en="For unstructured search over N = 2⁶⁴ keys with one marked solution, Grover's optimal quantum query complexity scales as:",
                    ),
                    options=[
                        BiText(es="O(2³²) consultas al oráculo (aceleración cuadrática óptima)", en="O(2³²) oracle queries (proven optimal quadratic speedup)"),
                        BiText(es="O(64) consultas logarítmicas (aceleración exponencial total)", en="O(64) logarithmic queries (full exponential speedup)"),
                        BiText(es="O(2⁶⁴) consultas lineales idénticas a fuerza bruta clásica", en="O(2⁶⁴) linear queries matching classical brute-force cost"),
                        BiText(es="O(log 64) consultas constantes independientes del tamaño N", en="O(log 64) queries scaling double-logarithmically with keyspace"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Grover ofrece aceleración cuadrática √(2⁶⁴) = 2³², demostrado óptimo (Ω(√N)) por Bennett–Bernstein–Brassard–Vazirani.",
                        en="Grover achieves quadratic speedup √(2⁶⁴) = 2³², proven query-optimal (Ω(√N)) by BBBV.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="A Fast Quantum Mechanical Algorithm for Database Search",
                    authors_or_org="Lov K. Grover (STOC)",
                    year=1996,
                    url="https://dl.acm.org/doi/10.1145/237814.237866",
                ),
                Reference(
                    title="Strengths and Weaknesses of Quantum Computing (BBBV Optimality Bound)",
                    authors_or_org="C. H. Bennett, E. Bernstein, G. Brassard, U. Vazirani (SIAM J. Comput.)",
                    year=1997,
                    url="https://epubs.siam.org/doi/10.1137/S0097539796300933",
                ),
            ],
            tags=["grover", "amplitude-amplification", "bbbv"],
        ),
        Lesson(
            id="algo-qsvt-frontier",
            track_id="spec-algorithms",
            order=4,
            title=BiText(
                es="Frontera Moderna: Block-Encoding, QSP, QSVT y Complejidad QMA",
                en="Modern Frontier: Block-Encoding, QSP, QSVT & QMA Complexity",
            ),
            summary=BiText(
                es="La gran teoría unificadora de los algoritmos cuánticos modernos: cómo QSVT unifica Shor, Grover, HHL y simulación Hamiltoniana en un marco polinomial.",
                en="The grand unified theory of modern quantum algorithms: how QSVT unifies Grover, QPE, HHL, and Hamiltonian simulation via polynomial matrix transforms.",
            ),
            difficulty="frontier",
            estimated_minutes=55,
            prerequisites=["algo-grover-amplitude"],
            learning_objectives=[
                BiText(
                    es="Comprender cómo se incrusta una matriz no unitaria A en una unitaria mayor mediante block-encoding.",
                    en="Understand how non-unitary matrices A are embedded into larger unitaries via block-encoding.",
                ),
                BiText(
                    es="Explicar cómo QSVT aplica polinomios P(A) sobre valores singulares usando 1 solo qubit auxiliar y ángulos de fase.",
                    en="Explain how QSVT applies degree-d polynomials P(A) to singular values with just 1 ancilla qubit.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. La Gran Unificación: Quantum Singular Value Transformation (QSVT)",
                        en="1. The Grand Unification: Quantum Singular Value Transformation (QSVT)",
                    ),
                    body=BiText(
                        es="Durante décadas, Grover, QPE, HHL (sistemas lineales) y la simulación Hamiltoniana parecían trucos aislados. Hoy sabemos que casi todos son casos particulares de **QSVT** (Gilyén et al., 2019). Primero se codifica una matriz arbitraria $A$ (escalada con $\\|A\\|\\le 1$) en la esquina superior izquierda de un operador unitario $U_A$ (**block-encoding**). Luego, intercalando $U_A$ con rotaciones de fase programables $e^{i\\phi_k Z}$ sobre un único qubit auxiliar (**Quantum Signal Processing**), transformamos los valores singulares $\\sigma_i$ de $A$ en cualquier polinomio par/impar $P(\\sigma_i)$ con grado óptimo y mínima memoria auxiliar.",
                        en="For decades Grover, QPE, HHL linear solvers, and Hamiltonian simulation looked like separate tricks. **QSVT** (Gilyén et al., 2019) unifies them: first embed matrix $A$ ($\\|A\\|\\le 1$) in the top-left block of a unitary $U_A$ (**block-encoding**), then interleave $U_A$ with single-ancilla phase rotations $e^{i\\phi_k Z}$ (**Quantum Signal Processing**) to apply arbitrary bounded polynomials $P(\\sigma_i)$ directly to the singular values of $A$ with optimal query degree and minimal ancillas.",
                    ),
                    equations=[
                        r"U_A = \begin{pmatrix} A / \alpha & * \\ * & * \end{pmatrix} \xrightarrow{\text{QSVT}(\vec{\phi})} \begin{pmatrix} P^{(SV)}(A / \alpha) & * \\ * & * \end{pmatrix}",
                        r"P(x) \approx \begin{cases} e^{-i t x} & \text{Simulación Hamiltoniana} \\ 1/x & \text{Inversión de matrices (HHL mejorado)} \\ \operatorname{sign}(x) & \text{Amplificación de amplitud / proyectores} \end{cases}",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Complejidad QMA y Límites de los Problemas Locales",
                        en="2. QMA Complexity & Local Hamiltonian Hardness",
                    ),
                    body=BiText(
                        es="Así como NP-completo delimita lo difícil para verificadores clásicos, **QMA** (*Quantum Merlin–Arthur*) agrupa problemas donde un verificador BQP comprueba una prueba *cuántica*. El teorema de Kitaev demostró que estimar la energía del estado fundamental de un Hamiltoniano $k$-local es QMA-completo: incluso un computador cuántico universal no puede resolver estados base arbitrarios sin estructura física favorable.",
                        en="Just as NP captures classical verification, **QMA** (*Quantum Merlin–Arthur*) comprises problems verifiable by a BQP circuit given a quantum witness state. Kitaev proved the $k$-Local Hamiltonian problem is QMA-complete—meaning even fault-tolerant quantum computers cannot solve arbitrary unstructured ground states in polynomial time.",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="sandbox",
                preset_id="qsvt_1q_qsp",
                title=BiText(
                    es="Sandbox QSP/QSVT: Transformación Polinomial con 1 Qubit de Señal",
                    en="QSP/QSVT Sandbox: Polynomial Signal Processing on 1 Qubit",
                ),
                instructions=BiText(
                    es="Ejecuta el template `qsvt_1q_qsp` en el Sandbox: observa cómo una secuencia de ángulos φ_k intercalados con W(a) = Rx(-2 arccos a) transforma amplitudes lineales a en polinomios de Chebyshev |P(a)|².",
                    en="Run the `qsvt_1q_qsp` template in the Sandbox: observe how a sequence of phase angles φ_k interleaved with signal unitary W(a) shapes amplitude a into target Chebyshev polynomials |P(a)|².",
                ),
                missions=[
                    LabMission(
                        id="mission-qsvt-poly",
                        title=BiText(
                            es="Misión POE: Verifica el polinomio Chebyshev T_d(a) vía ángulos QSP",
                            en="POE Mission: Verify Chebyshev Polynomial T_d(a) via QSP Phases",
                        ),
                        poe_predict_prompt=BiText(
                            es="En QSP de 1 qubit con operador señal R_x(-2·arccos a) y todas las fases φ_k = 0 en d pasos, ¿qué amplitud exacta aparece en la esquina superior izquierda ⟨0|U_QSP|0⟩?",
                            en="In 1-qubit QSP using signal rotation R_x(-2·arccos a) with all phases φ_k = 0 across d steps, what matrix entry appears in ⟨0|U_QSP|0⟩?",
                        ),
                        poe_predict_options=[
                            BiText(es="Decae exponencialmente como a^d hacia el estado |1⟩", en="Decays exponentially as a^d down toward |1⟩"),
                            BiText(es="Es el polinomio de Chebyshev de grado d: T_d(a) = cos(d·arccos a)", en="The degree-d Chebyshev polynomial T_d(a) = cos(d·arccos a)"),
                            BiText(es="Es exactamente una constante fija 1/√2 independiente de a", en="A constant 1/√2 value completely independent of input a"),
                            BiText(es="Requiere d qubits auxiliares adicionales para evaluar potencias a^d", en="Requires d extra ancilla qubits to store intermediate powers a^d"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Ejecuta `qsvt_1q_qsp` en el Sandbox y confirma en la tabla impresa que la respuesta cuántica simulada coincide con el polinomio analítico |P(a)|².",
                            en="Execute `qsvt_1q_qsp` in the Sandbox and verify in printed stdout that the simulated QSP sweep matches target polynomial values |P(a)|².",
                        ),
                        verify_kind="manual_poe",
                        verify_params={"template": "qsvt_1q_qsp"},
                        explain_prompt=BiText(
                            es="Observa el poder arquitectónico de QSVT: variando únicamente las fases clásicas φ_k (un vector de d números reales), la misma subrutina hardware implementa inversión lineal HHL, simulación térmica o amplificación.",
                            en="Appreciate QSVT's elegance: merely swapping classical phase angles φ_k turns the identical block-encoding circuit into linear solvers, time evolution, or amplitude filtering.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-qsvt-block",
                    prompt=BiText(
                        es="¿Qué técnica permite manipular una matriz NO unitaria A dentro de un circuito cuántico unitario para QSVT?",
                        en="Which technique embeds a NON-unitary matrix A inside a unitary circuit for QSVT?",
                    ),
                    options=[
                        BiText(es="Clonación aproximada multi-copia del vector de amplitudes", en="Approximate multi-copy cloning of the amplitude state vector"),
                        BiText(es="Block-encoding: incrustar A/α como sub-bloque de una unitaria U_A", en="Block-encoding: embedding A/α as top-left block of a larger U_A"),
                        BiText(es="Eliminar la condición unitaria normalizando solo al terminar", en="Dropping unitarity mid-circuit and re-normalizing only at readout"),
                        BiText(es="Reemplazar puertas Hadamard por compuertas lógicas clásicas NAND", en="Replacing Hadamard interferometers with irreversible NAND logic"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="El block-encoding coloca A/α en el bloque superior izquierdo proyectado por |0⟩⟨0| de ancillas en una matriz unitaria completa U_A.",
                        en="Block-encoding places A/α into the ancilla |0⟩⟨0| top-left block of a larger unitary matrix U_A.",
                    ),
                ),
                QuizQuestion(
                    id="q2-qma",
                    prompt=BiText(
                        es="¿Qué clase de complejidad representa el análogo cuántico de NP (verificador BQP recibe un estado testigo cuántico)?",
                        en="Which complexity class is the quantum analogue of NP (a BQP verifier receiving a quantum witness state)?",
                    ),
                    options=[
                        BiText(es="BPP (tiempo polinomial probabilista clásico con moneda justa)", en="BPP (classical probabilistic polynomial time with random coin)"),
                        BiText(es="NC (circuitos booleanos paralelos clásicos de profundidad logarítmica)", en="NC (classical parallel Boolean circuits of polylog depth)"),
                        BiText(es="QMA (Quantum Merlin–Arthur, verificación con prueba cuántica)", en="QMA (Quantum Merlin–Arthur, BQP verification with quantum witness)"),
                        BiText(es="NL (espacio logarítmico no determinista en máquinas clásicas)", en="NL (classical non-deterministic logarithmic memory complexity)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="QMA es la clase de problemas verificables eficientemente por un computador cuántico; el problema k-local Hamiltonian es QMA-completo.",
                        en="QMA captures quantumly verifiable problems; finding ground-state energy of k-local Hamiltonians is QMA-complete.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="Quantum Singular Value Transformation and Beyond: Exponential Improvements for Quantum Matrix Arithmetics",
                    authors_or_org="A. Gilyén, Y. Su, G. H. Low, N. Wiebe (STOC)",
                    year=2019,
                    url="https://dl.acm.org/doi/10.1145/3313276.3316366",
                ),
                Reference(
                    title="Grand Unification of Quantum Algorithms",
                    authors_or_org="J. M. Martyn, Z. M. Rossi, A. K. Tan, I. L. Chuang (PRX Quantum)",
                    year=2021,
                    url="https://journals.aps.org/prxquantum/abstract/10.1103/PRXQuantum.2.040203",
                ),
            ],
            tags=["qsvt", "qsp", "block-encoding", "qma"],
        ),
    ],
)
