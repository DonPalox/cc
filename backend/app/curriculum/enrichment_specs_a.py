"""Deep pedagogical enrichments for Specializations 1-4 (Algorithms, Hardware, QEC, Software)."""

from __future__ import annotations

from typing import Any

from app.curriculum.schema import BiText, LessonSection, QuizQuestion

SPECS_A_ENRICHMENTS: dict[str, dict[str, Any]] = {
    # =========================================================================
    # SPEC 1 — ALGORITHMS & COMPLEXITY
    # =========================================================================
    "algo-oracles-qft-shor": {
        "section1_checkpoint": QuizQuestion(
            id="chk-qft-uniform-phases",
            prompt=BiText(
                es="Comprueba antes de seguir: si aplicas la QFT de 3 qubits a dos estados base distintos |001⟩ y |101⟩, en ambos casos medir en base Z da probabilidad uniforme 1/8 en todos los bitstrings. ¿Dónde vive entonces la diferencia que permite a QFT⁻¹ distinguirlos?",
                en="Quick Check: applying a 3-qubit QFT to computational inputs |001⟩ vs. |101⟩ yields identical uniform 1/8 probabilities in Z readout. Where does the distinguishing information live?",
            ),
            options=[
                BiText(
                    es="En las probabilidades diagonales, que oscilan ligeramente por error numérico",
                    en="Inside diagonal magnitudes, which drift slightly via floating-point bias",
                ),
                BiText(
                    es="En las frecuencias de enrollamiento de fase e^{2πi x k / 8} sobre cada |k⟩",
                    en="Inside the relative phase winding frequencies e^{2πi x k / 8} across |k⟩",
                ),
                BiText(
                    es="En el bit auxiliar de acarreo que permanece oculto tras medir en Z",
                    en="Inside an auxiliary carry bit hidden from computational Z-basis readout",
                ),
            ],
            correct_index=1,
            explanation=BiText(
                es="La QFT transforma amplitudes temporales en ondas planas uniformes cuya velocidad de giro de fase ω = x distingue unívocamente cada entrada x al invertir por interferencia.",
                en="QFT maps distinct inputs x onto uniform-magnitude plane waves with unique phase frequencies ω = x decoded unambiguously by interference.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico Paso a Paso: QFT de 2 Qubits y QPE de Compuerta S",
                    en="3. Worked Numerical Example: 2-Qubit QFT & QPE of the S Gate",
                ),
                body=BiText(
                    es="Veamos cómo la **Estimación de Fase Cuántica (QPE)** extrae la fase $\\varphi$ de $S|1\\rangle = i|1\\rangle = e^{2\\pi i (1/4)}|1\\rangle$ usando $t=2$ qubits de conteo ($q_0, q_1$) y 1 qubit propio ($q_2 = |1\\rangle$):\n1) Superposición: $(H\\otimes H)|00\\rangle = \\frac{1}{2}(|00\\rangle+|01\\rangle+|10\\rangle+|11\\rangle)$.\n2) Aplicamos $c\\text{-}S$ desde $q_0$ ($2^0=1$ vez) y $c\\text{-}S^2 = c\\text{-}Z$ desde $q_1$ ($2^1=2$ veces): el registro de conteo queda en $\\frac{1}{2}(|0\\rangle + e^{2\\pi i \\cdot 2/4}|1\\rangle)\\otimes(|0\\rangle + e^{2\\pi i \\cdot 1/4}|1\\rangle)$.\n3) Al aplicar $\\text{QFT}^\\dagger$ de 2 qubits, la interferencia colapsa **exactamente al 100%** en el entero binario `01` ($k=1$), recuperando $\\varphi = k / 2^2 = 1/4$ ✓.",
                    en="Trace how **Quantum Phase Estimation (QPE)** extracts the exact eigenphase $\\varphi = 1/4$ of $S|1\\rangle = i|1\\rangle = e^{2\\pi i (1/4)}|1\\rangle$ using 2 counting qubits:\n1) Apply $H^{\\otimes 2}$ to the counting register and $X$ to eigenstate $q_2 = |1\\rangle$.\n2) Apply controlled-$S^1$ from LSB $q_0$ and controlled-$S^2 = c\\text{-}Z$ from $q_1$.\n3) Run 2-qubit inverse $\\text{QFT}^\\dagger$: constructive interference yields `01` ($k=1$) with probability `1.0`, giving $\\varphi = 1/4$ exactly!",
                ),
                equations=[
                    r"S|1\rangle = e^{2\pi i (1/4)}|1\rangle \xrightarrow{\text{QPE (2 bits)}} |01\rangle \implies \hat{\varphi} = \frac{1}{2^2} = 0.25",
                ],
                code_example=(
                    "import math\n"
                    "from qiskit import QuantumCircuit\n"
                    "from qiskit.quantum_info import Statevector\n\n"
                    "qc = QuantumCircuit(3)\n"
                    "qc.x(2)              # |1> eigenstate of S\n"
                    "qc.h(0); qc.h(1)     # uniform counting superposition\n"
                    "qc.cp(math.pi / 2, 0, 2)  # S^1 controlled on q0 (2^0)\n"
                    "qc.cp(math.pi, 1, 2)      # S^2 controlled on q1 (2^1)\n"
                    "qc.swap(0, 1)             # 2-qubit inverse QFT\n"
                    "qc.h(1); qc.cp(-math.pi / 2, 0, 1); qc.h(0)\n"
                    "probs = Statevector.from_instruction(qc).probabilities_dict()\n"
                    "print('Exact QPE probabilities (|q2 q1 q0>):', {k: round(float(v), 4) for k, v in probs.items() if v > 1e-6})\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Trampas Frecuentes en QFT, QPE y Coste Real de Shor",
                    en="4. Common QFT/QPE Pitfalls & Real Resource Cost of Shor's Algorithm",
                ),
                body=BiText(
                    es="* **Olvidar el SWAP al final de la QFT**: las rotaciones en cascada dejan los bits de salida **invertidos** en orden de importancia; omitir la capa de `swap` (o reordenar cables clásicamente) devuelve frecuencias permutadas.\n* **Precisión vs. Qubits en QPE**: cuando $\\varphi$ no es una fracción exacta $k/2^t$, se necesita añadir $p$ qubits extra ($t = n + \\lceil\\log_2(2 + 1/(2\\epsilon))\\rceil$) para garantizar éxito $\\ge 1-\\epsilon$.\n* **Costo real de factorizar RSA-2048**: aunque asintóticamente es $O((\\log N)^3)$ frente al sub-exponencial clásico GNFS, los multiplicadores modulares coherentes necesitan $\\sim 2048$–$4099$ **qubits lógicos** tolerantes a fallos (Gidney 2025 estima $\\sim 10^6$ qubits físicos ruidosos usando Surface Code + acumuladores modulares).",
                    en="* **Forgetting the final bit-reversal SWAP in QFT**: textbook QFT reverses output qubit significance unless SWAPs (or classical wire relabeling) are applied.\n* **Non-dyadic phases in QPE**: when $\\varphi \\neq k/2^t$, add extra precision ancillas ($t = n + \\lceil\\log_2(2 + 1/(2\\epsilon))\\rceil$) so spectral leakage stays bounded.\n* **Real RSA-2048 resources**: factoring 2048-bit RSA requires thousands of fault-tolerant **logical** qubits (~1M noisy physical qubits in 2025 Gidney resource estimates), not merely 2048 raw noisy qubits.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-qpe-precision",
                    prompt=BiText(
                        es="Si ejecutas QPE con t = 4 qubits de conteo y obtienes el entero k = 6 tras invertir los bits correctamente, ¿qué fase φ ∈ [0, 1) estimaste?",
                        en="If you run QPE with t = 4 counting qubits and measure integer k = 6 after proper bit order, what eigenphase φ ∈ [0, 1) is estimated?",
                    ),
                    options=[
                        BiText(es="φ = 6 / 4 = 1.50 usando la razón directa entre k y t", en="φ = 6 / 4 = 1.50 taking the direct ratio k / t"),
                        BiText(es="φ = 4 / 6 = 0.667 al normalizar el registro de conteo", en="φ = 4 / 6 = 0.667 scaling by counting length"),
                        BiText(es="φ = 6 / 16 = 0.375 dividiendo k entre la dimensión 2^t", en="φ = 6 / 16 = 0.375 dividing k by dimension 2^t"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="La estimación siempre divide el entero medido k entre 2^t = 2⁴ = 16: 6/16 = 0.375.",
                        en="QPE estimates φ = k / 2^t = 6 / 16 = 0.375.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-qft-swap",
                prompt=BiText(
                    es="¿Para qué sirve la capa final de compuertas SWAP en el circuito estándar de la QFT de n qubits?",
                    en="Why does the standard n-qubit QFT circuit include a final layer of SWAP gates?",
                ),
                options=[
                    BiText(es="Para invertir el orden de bits dejado por la cascada de rotaciones", en="To reverse the output bit order from sequential rotations"),
                    BiText(es="Para corregir errores térmicos T1 ocurridos entre fases controladas", en="To cancel T1 relaxation errors across controlled rotations"),
                    BiText(es="Para convertir automáticamente las mediciones Z hacia la base X", en="To convert terminal Z readout into X-basis sampling"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Sin los SWAPs (o reindexación clásica), la QFT produce los coeficientes Fourier en orden bit-reversed.",
                    en="Without bit-reversal SWAPs (or classical wire permutation), the QFT outputs frequency bits in reversed order.",
                ),
            ),
            QuizQuestion(
                id="q4-shor-period",
                prompt=BiText(
                    es="Queremos factorizar N = 15 eligiendo a = 7 en el algoritmo de Shor. El período r de 7ˣ mod 15 (7, 4, 13, 1...) es r = 4. Con gcd(7^{r/2} ± 1, 15) obtenemos:",
                    en="We factor N = 15 picking a = 7 in Shor's algorithm. The period of 7ˣ mod 15 is r = 4. Evaluating gcd(7^{r/2} ± 1, 15) gives:",
                ),
                options=[
                    BiText(es="1 y 15 exclusivamente (obligando a escoger otra semilla coprima a)", en="1 and 15 solely (forcing retry with a fresh coprime seed a)"),
                    BiText(es="gcd(48, 15)=3 y gcd(50, 15)=5 → los factores reales 3 × 5", en="gcd(48, 15)=3 and gcd(50, 15)=5 → exact factors 3 × 5"),
                    BiText(es="2 y 7 tras aplicar fracciones continuas sobre r² módulo 15", en="2 and 7 via continued-fraction expansion of r² modulo 15"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="7² − 1 = 48 (gcd con 15 es 3) y 7² + 1 = 50 (gcd con 15 es 5). Así el período cuántico entrega factores no triviales en O((log N)³).",
                    en="7² − 1 = 48 (gcd with 15 is 3) and 7² + 1 = 50 (gcd with 15 is 5).",
                ),
            ),
            QuizQuestion(
                id="q5-qpe-precision-bits",
                prompt=BiText(
                    es="En QPE, cuando la eigenfase verdadera φ no es una fracción exacta k/2^t, ¿qué hacemos para garantizar la precisión a n bits con probabilidad de éxito ≥ 1 − ε?",
                    en="In QPE, when the true eigenphase φ is not an exact binary fraction k/2^t, how do we ensure n-bit accuracy with success probability ≥ 1 − ε?",
                ),
                options=[
                    BiText(es="Eliminamos la QFT inversa para evitar dispersión espectral en k", en="Drop inverse QFT entirely to avoid spectral sidelobes around k"),
                    BiText(es="Reemplazamos todas las potencias U^{2^k} por una única U controlada", en="Replace exponential powers U^{2^k} with one controlled U gate"),
                    BiText(es="Añadimos p = ⌈log₂(2 + 1/(2ε))⌉ qubits extra de conteo tras los n bits", en="Append p = ⌈log₂(2 + 1/(2ε))⌉ extra counting qubits past n bits"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="Cada qubit auxiliar adicional duplica la resolución angular y acota exponencialmente las colas espectrales de la QFT⁻¹ lejos del entero más cercano a 2^t φ.",
                    en="Extra counting qubits shrink spectral leakage quadratically toward the nearest integer approximant of 2^t φ.",
                ),
            ),
        ],
    },
    "algo-grover-amplitude": {
        "section1_checkpoint": QuizQuestion(
            id="chk-grover-theta",
            prompt=BiText(
                es="Comprueba antes de seguir: en una base de datos de N = 64 elementos con M = 1 solución, ¿aproximadamente cuántas iteraciones óptimas R ≈ (π/4)√(N/M) realiza Grover?",
                en="Quick Check: in an N = 64 search space with M = 1 target, roughly how many optimal iterations R ≈ (π/4)√(N/M) does Grover perform?",
            ),
            options=[
                BiText(es="32 iteraciones (mitad del espacio clásico promedio N/2)", en="32 iterations (half of average classical brute-force N/2)"),
                BiText(es="6 iteraciones óptimas (π/4 × √64 ≈ 6.28 consultas)", en="6 optimal iterations (π/4 × √64 ≈ 6.28 queries)"),
                BiText(es="64 iteraciones completas recorriendo el espacio linealmente", en="64 full iterations scanning the database linearly"),
            ],
            correct_index=1,
            explanation=BiText(
                es="√(64/1) = 8; multiplicado por π/4 ≈ 0.785 da ≈ 6 iteraciones frente a 32 clásicas en promedio.",
                en="√64 = 8 and (π/4)×8 ≈ 6.28, giving near-unit success after 6 calls vs. ~32 classical checks.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico y Código 3-Qubit Grover (Oráculo |101⟩)",
                    en="3. Worked Numerical Trace & 3-Qubit Grover Code (Target |101⟩)",
                ),
                body=BiText(
                    es="Calculemos para $N=8$ ($3$ qubits) y $M=1$ objetivo (`|101⟩`):\n1) $\\sin(\\theta) = \\sqrt{1/8} \\approx 0.3536 \\implies \\theta \\approx 0.3614\\text{ rad}$ ($20.7^\\circ$).\n2) En $k=0$ (solo $|s\\rangle$): $P(101) = \\sin^2(\\theta) = 1/8 = 12.5\\%$.\n3) Tras $k=1$ iteración ($3\\theta = 62.1^\\circ$): $P = \\sin^2(3\\theta) = 78.1\\%$.\n4) Tras $k=2$ iteraciones ($5\\theta = 103.5^\\circ$): $P = \\sin^2(5\\theta) = 94.5\\%$ ✓ (mientras $k=3$ ya pasaría de $90^\\circ$ y caeríamos a $33\\%$!).",
                    en="Trace exact probabilities for $N=8$ (3 qubits) with target `|101⟩`:\n1) $\\sin(\\theta) = 1/\\sqrt{8} \\implies \\theta \\approx 20.70^\\circ$.\n2) At $k=0$: $P(101) = 12.5\\%$.\n3) At $k=1$ ($3\\theta = 62.1^\\circ$): $P = 78.1\\%$.\n4) At $k=2$ ($5\\theta = 103.5^\\circ$): **$P = 94.5\\%$** (stopping before $k=3$ over-rotates down to 33%!).",
                ),
                equations=[
                    r"P_0 = \frac{1}{8} = 12.5\% \;\to\; P_1 = 78.125\% \;\to\; P_2 = 94.53\% \;\to\; P_3 = 33.0\% \text{ (sobre-rotación)}",
                ],
                code_example=(
                    "from qiskit import QuantumCircuit\n"
                    "from qiskit.quantum_info import Statevector\n\n"
                    "def grover_step(qc):\n"
                    "    # Phase oracle for |q2 q1 q0> = |101> (q1 == 0)\n"
                    "    qc.x(1); qc.h(2); qc.ccx(0, 1, 2); qc.h(2); qc.x(1)\n"
                    "    # Diffuser about uniform |s>\n"
                    "    qc.h([0, 1, 2]); qc.x([0, 1, 2])\n"
                    "    qc.h(2); qc.ccx(0, 1, 2); qc.h(2)\n"
                    "    qc.x([0, 1, 2]); qc.h([0, 1, 2])\n\n"
                    "qc = QuantumCircuit(3)\n"
                    "qc.h([0, 1, 2])\n"
                    "for k in range(1, 4):\n"
                    "    grover_step(qc)\n"
                    "    p = Statevector.from_instruction(qc).probabilities_dict().get('101', 0.0)\n"
                    "    print(f'Iteracion k={k}: P(|101>) = {p:.4f}')\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Trampas Prácticas de Grover: Profundidad NISQ y Costo del Oráculo",
                    en="4. Practical Grover Pitfalls: NISQ Depth & Oracle Reality Check",
                ),
                body=BiText(
                    es="* **El costo del oráculo importa**: Grover acelera en consultas al oráculo $O(\\sqrt{N})$, pero el oráculo real para problemas complejos (ej. romper AES) requiere circuitos profundos de miles de compuertas `Toffoli/T` secuenciales.\n* **Ruido sin QEC mata la ventaja cuadrática**: como $\\sqrt{N}$ pasos secuenciales implican profundidad $\\Omega(\\sqrt{N})$, cualquier tasa física $p > 0$ sin corrección de errores destruye la coherencia exponencialmente antes de completar la rotación, razón por la cual Grover práctico en escala industrial requiere arquitectura fault-tolerant (y aún así es más vulnerable a costos de *clock speed* que algoritmos con ventaja exponencial).",
                    en="* **Oracle circuit cost**: $O(\\sqrt{N})$ queries still pay the full gate cost of implementing $U_f$ reversibly (thousands of sequential Toffolis for AES or SAT checks).\n* **Hardware noise bounds**: depth $\\Omega(\\sqrt{N})$ cannot survive noisy NISQ hardware at scale—industrial Grover needs fault-tolerant logical qubits and careful $T$-depth budgeting.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-grover-multi-solutions",
                    prompt=BiText(
                        es="Si en un espacio de N=1024 estados existen M=4 soluciones válidas en vez de M=1, ¿cómo cambia el número de iteraciones óptimas de Grover?",
                        en="If an N=1024 space contains M=4 solutions instead of M=1, how does Grover's optimal iteration count change?",
                    ),
                    options=[
                        BiText(es="Aumenta 4 veces al tener que visitar cada solución por separado", en="Increases 4× since each target state requires separate passes"),
                        BiText(es="No depende en absoluto de M, solo de la dimensión total N", en="Depends strictly on total N, staying fixed independent of M"),
                        BiText(es="Se reduce a la mitad (√(N/M) se divide por factor √4 = 2)", en="Halves cleanly (√(N/M) divides by factor √4 = 2)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="R ≈ (π/4)√(N/M). Al cuadruplicar M, la raíz cuadrada disminuye a la mitad (16 vs. 8 iteraciones; y si M desconocida, Quantum Counting la estima primero).",
                        en="Optimal steps scale as (π/4)√(N/M), so quadrupling M cuts runtime in half!",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-grover-reflection",
                prompt=BiText(
                    es="¿Qué hace exactamente el operador difusor D = 2|s⟩⟨s| − I durante cada paso de Grover?",
                    en="What geometric action does the diffuser operator D = 2|s⟩⟨s| − I perform in each Grover step?",
                ),
                options=[
                    BiText(es="Mide todos los qubits en base Z colapsando soluciones intermedias", en="Measures all qubits in computational Z to sample candidates early"),
                    BiText(es="Inversión respecto a la media de amplitudes (reflexión en |s⟩)", en="Inversion about the average amplitude (reflection across |s⟩)"),
                    BiText(es="Aplica un canal depolarizante uniforme para estabilizar fases", en="Injects symmetric depolarizing phase noise across non-targets"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="Al haber invertido el signo del objetivo con el oráculo, reflejar respecto a la media amplifica |w⟩ y encoge los demás elementos.",
                    en="After the oracle negates the target's sign, inversion about the mean pushes the target higher while damping non-targets.",
                ),
            ),
            QuizQuestion(
                id="q4-amplitude-estimation",
                prompt=BiText(
                    es="¿Qué aceleración ofrece Quantum Amplitude Estimation (combinar QPE + operador de Grover Q) para estimar una probabilidad p (ej. Monte Carlo financiero) con error ε?",
                    en="What speedup does Quantum Amplitude Estimation (combining QPE + Grover iterate) achieve when estimating a probability p to precision ε?",
                ),
                options=[
                    BiText(es="O(1/ε) consultas cuánticas frente a O(1/ε²) en Monte Carlo clásico", en="O(1/ε) quantum queries vs. O(1/ε²) in classical Monte Carlo"),
                    BiText(es="O(log(1/ε)) consultas exponenciales frente al muestreo estándar", en="O(log(1/ε)) exponential query reduction over Monte Carlo"),
                    BiText(es="O(1/ε²) idéntico a clásico por el teorema central del límite", en="O(1/ε²) matching classical sampling by central limit variance"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Estimar la eigenfase θ de Q con error ε usando QPE cuesta O(1/ε) iteraciones frente a O(1/ε²) del teorema central del límite clásico.",
                    en="Estimating Grover angle θ via QPE cuts sampling cost from O(1/ε²) classical variance down to O(1/ε).",
                ),
            ),
            QuizQuestion(
                id="q5-grover-m-half",
                prompt=BiText(
                    es="Caso límite exacto: si M = N/4 (una cuarta parte de todos los estados son solución), ¿cuántas iteraciones de Grover bastan para alcanzar el 100.0% de probabilidad?",
                    en="Exact edge case: if M = N/4 (one quarter of all bitstrings are marked solutions), how many Grover steps hit 100.0% probability?",
                ),
                options=[
                    BiText(es="Requiere al menos √N = 2^{n/2} pasos por el límite óptimo BBBV", en="Still requires √N = 2^{n/2} full passes under BBBV lower bounds"),
                    BiText(es="Grover diverge cuando hay múltiples soluciones y vuelve a 25%", en="Grover fails whenever M > 1 and stays capped near 25%"),
                    BiText(es="k = 1 sola iteración: sin(θ)=1/2 ⇒ θ=π/6 ⇒ sin²(3·π/6) = 1.0", en="Just k = 1 step: sin(θ)=1/2 ⇒ θ=π/6 ⇒ sin²(3·π/6) = 1.0"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="Con M/N = 1/4 (exactamente como N=4, M=1), 3θ = 3(π/6) = π/2 ⇒ sin²(π/2) = 1.0 sin error.",
                    en="Whenever M/N = 1/4, 3θ = 3(π/6) = π/2 gives exact 100% probability in 1 step!",
                ),
            ),
        ],
    },
    "algo-qsvt-frontier": {
        "section1_checkpoint": QuizQuestion(
            id="chk-block-encoding-alpha",
            prompt=BiText(
                es="Comprueba antes de seguir: queremos incrustar una matriz hermítica H con ||H||_2 = 12.0 en la esquina superior izquierda de un operador unitario U_H. ¿Qué debemos hacer primero?",
                en="Quick Check: we want to block-encode a Hermitian matrix H with spectral norm ||H||_2 = 12.0 inside unitary U_H. What must happen first?",
            ),
            options=[
                BiText(es="Sumar 12·I a la matriz H para hacer sus autovalores positivos", en="Shift H by +12·I so every eigenvalue turns non-negative"),
                BiText(es="Reescalar por α ≥ ||H|| para dejar valores singulares en [0, 1]", en="Rescale by α ≥ ||H|| so singular values of H/α lie inside [0, 1]"),
                BiText(es="Multiplicar H por 12 para elevar la señal arriba del ruido T2", en="Scale H up by 12 to lift amplitudes above T2 thermal decay"),
            ],
            correct_index=1,
            explanation=BiText(
                es="Toda submatriz de una unitaria tiene norma espectral ≤ 1. Por eso el parámetro α de subnormalización dicta la complejidad temporal O(α·t).",
                en="Every block of a unitary has operator norm ≤ 1, making subnormalization α a direct factor in runtime O(α·t).",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico y Código: Quantum Signal Processing (QSP) sobre un Qubit",
                    en="3. Worked Numerical Example & Code: Single-Qubit Quantum Signal Processing",
                ),
                body=BiText(
                    es="La clave interna de **QSVT** es su versión escalar en 1 qubit (**QSP**): alternando una rotación señal $W(x) = e^{i\\arccos(x)\\sigma_x}$ ($x \\in [-1, 1]$) con fases programables $e^{i\\phi_k Z}$ obtenemos un polinomio $P(x)$ en la entrada `(0,0)`:\n* Con secuencia de fases `[0, 0]` ($W(x)$ puro 1 vez): entrada `(0,0)` = $x$ (grado 1).\n* Con `[π/2, −π/2, 0]` o iteraciones simétricas obtenemos $T_2(x) = 2x^2 - 1$ (polinomios de Chebyshev de grado $d$!). Combinando ángulos óptimos creamos filtros paso-banda o $1/x$ para resolver ecuaciones lineales.",
                    en="At QSVT's core lies **Quantum Signal Processing (QSP)** on a single ancilla: alternating signal rotation $W(x) = R_x(-2\\arccos x)$ ($x\\in[-1,1]$) with phase kicks $e^{i\\phi_k Z}$ produces bounded Chebyshev polynomials $P(x)$ in matrix element `(0, 0)`! Run the script to inspect exact degree-2 Chebyshev polynomial response $2x^2 - 1$.",
                ),
                equations=[
                    r"U_{\vec{\phi}}(x) = e^{i\phi_0 Z}\prod_{k=1}^{d} \left[W(x)\,e^{i\phi_k Z}\right] = \begin{pmatrix} P(x) & i Q(x)\sqrt{1-x^2} \\ * & * \end{pmatrix}",
                ],
                code_example=(
                    "import math, numpy as np\n"
                    "from qiskit import QuantumCircuit\n"
                    "from qiskit.quantum_info import Operator\n\n"
                    "def qsp_degree2(x):\n"
                    "    # R_x(-2*acos(x)) = [[x, i*sqrt(1-x^2)], [i*sqrt(1-x^2), x]]\n"
                    "    qc = QuantumCircuit(1)\n"
                    "    theta = -2.0 * math.acos(x)\n"
                    "    qc.rx(theta, 0); qc.rx(theta, 0)  # U_00 = T_2(x) = 2x^2 - 1\n"
                    "    return complex(Operator(qc).data[0, 0]).real\n\n"
                    "for x in [-0.8, -0.5, 0.0, 0.5, 0.8]:\n"
                    "    print(f'x={x:5.2f} -> QSP Re(P(x))={qsp_degree2(x):7.4f}, exact 2x^2-1={2*x*x-1:7.4f}')\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Cuellos de Botella Reales en QSVT y Por Qué Importa QMA",
                    en="4. Real QSVT Bottlenecks & What QMA Hardness Teaches Us",
                ),
                body=BiText(
                    es="* **El costo escondido de crear $U_A$ (Oracle / Block-Encoding)**: QSVT convierte con eficiencia óptima el block-encoding en $P(A)$, pero si cargar una matriz clásica densa $A \\in \\mathbb{C}^{N\\times N}$ requiere $O(N^2)$ puertas sin estructura dispersa (*sparse access* / Pauli LCU), se pierde la ventaja exponencial (*problema de input/loading*).\n* **QMA vs. Esperanza Química**: Aunque hallar el estado base de *cualquier* Hamiltoniano local sea QMA-completo en el peor caso, las moléculas reales de química suelen tener buenos estados de prueba iniciales (Hartree–Fock / CCSD con solapamiento no exponencialmente pequeño), permitiendo a QPE/QSVT funcionar en química física sin contradecir QMA.",
                    en="* **Data-loading caveat**: QSVT processes an existing block-encoding $U_A$ optimally, yet encoding unstructured classical data still costs $O(\\text{nnz})$ gates unless $A$ is compactly described (e.g. chemistry Pauli sums or PDE stencils).\n* **Why chemistry escapes QMA worst-case**: real molecules often admit good initial guesses (Hartree–Fock / SQD subspaces) with inverse-polynomial ground-state overlap, unlike adversarial QMA instances.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-qsp-parity",
                    prompt=BiText(
                        es="En Quantum Signal Processing (QSP) con d pasos sobre una ancilla, un polinomio P(x) realizable debe cumplir |P(x)| ≤ 1 en [-1, 1] y tener paridad definida (par o impar igual a d mod 2). ¿Por qué debe cumplir |P(x)| ≤ 1?",
                        en="In d-step QSP, any realizable polynomial P(x) must satisfy |P(x)| ≤ 1 for x ∈ [-1, 1] and parity d mod 2. Why is |P(x)| ≤ 1 mandatory?",
                    ),
                    options=[
                        BiText(es="Por una convención numérica arbitraria usada dentro de SciPy y Qiskit", en="Due to an arbitrary numerical normalization rule in Python libs"),
                        BiText(es="Para transformar la evolución del circuito en operaciones no lineales", en="To make the gate circuit behave like a nonlinear activation step"),
                        BiText(es="Porque P(x) es la entrada (0,0) de una unitaria 2×2 cuya norma nunca pasa de 1", en="Because P(x) sits in entry (0,0) of a 2×2 unitary whose entries obey |u|≤1"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Las columnas de toda unitaria tienen norma 1: |P(x)|² + (1−x²)|Q(x)|² = 1 ⇒ |P(x)| ≤ 1 automáticamente.",
                        en="Unit columns obey |P(x)|² + (1−x²)|Q(x)|² = 1, bounding |P(x)| ≤ 1 across [-1, 1].",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-qsvt-unification",
                prompt=BiText(
                    es="¿Qué familia de polinomios elegimos en QSVT para resolver sistemas lineales Ax = b (invirtiendo los valores singulares de A en el algoritmo HHL mejorado)?",
                    en="Which polynomial choice in QSVT implements matrix inversion (solving Ax = b / improved HHL on singular values)?",
                ),
                options=[
                    BiText(es="Un polinomio constante P(x) = 5 independiente de la entrada x", en="A constant polynomial P(x) = 5 completely independent of x"),
                    BiText(es="Un polinomio impar aproximando κ_min / x fuera de una banda en 0", en="An odd polynomial approximating κ_min / x outside a gap around 0"),
                    BiText(es="El polinomio nulo P(x) = 0 aplicado únicamente a términos pares", en="The zero polynomial P(x) = 0 applied across even singular modes"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="Aplicar P(σ_i) ≈ γ/σ_i sobre los valores singulares invierte A con complejidad mejorada O(κ log(1/ε)) frente al O(κ²/ε) original de HHL.",
                    en="Applying an odd polynomial ≈ γ/x to singular values inverts matrices in O(κ log(1/ε)) time—an exponential precision upgrade over original HHL.",
                ),
            ),
            QuizQuestion(
                id="q4-qma-witness",
                prompt=BiText(
                    es="En el protocolo interactivo que define a QMA (Quantum Merlin–Arthur), ¿qué le entrega el probador todopoderoso (Merlin) al verificador polinomial cuántico (Arthur)?",
                    en="In the protocol defining QMA (Quantum Merlin–Arthur), what does all-powerful prover Merlin send to BQP verifier Arthur?",
                ),
                options=[
                    BiText(es="Únicamente cadenas binarias clásicas verificables con puertas lógicas", en="Only classical binary certificates checked by boolean logic"),
                    BiText(es="Un procesador físico superconductor completo con ruido calibrado", en="An entire physical superconducting processor pre-calibrated"),
                    BiText(es="Un estado cuántico testigo polinomial |ψ⟩ de n qubits para verificar", en="A polynomial-sized quantum witness state |ψ⟩ of n qubits to verify"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="Mientras NP recibe un certificado clásico de bits, QMA permite recibir un estado cuántico en superposición/entrelazamiento (como el estado fundamental de un Hamiltoniano).",
                    en="Unlike NP's classical witness string, QMA accepts a genuine quantum witness state such as a ground state.",
                ),
            ),
            QuizQuestion(
                id="q5-lcu-block",
                prompt=BiText(
                    es="Una forma muy directa de construir un block-encoding de H = ∑ α_j P_j (combinación de Paulis en química) es combinar dos subrutinas llamadas:",
                    en="A standard way to block-encode H = ∑ α_j P_j (such as chemical Pauli sums) pairs two oracles called:",
                ),
                options=[
                    BiText(es="PREPARE y SELECT (método LCU: Linear Combination of Unitaries)", en="PREPARE and SELECT (Linear Combination of Unitaries / LCU)"),
                    BiText(es="QFT y Toffoli modulares concatenadas sobre un único bit ancilla", en="QFT and modular Toffoli concatenated on a single bit"),
                    BiText(es="ZNE y PEC aplicados iterativamente sobre circuitos sin superposición", en="ZNE and PEC iterated on unentangled measurement states"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="PREPARE carga amplitudes √(α_j/λ) en ancillas y SELECT aplica P_j condicionado en el índice j: ⟨0|PREPARE† SELECT PREPARE|0⟩ = H/λ.",
                    en="PREPARE loads weights √(α_j/λ) onto index ancillas and SELECT multiplexes P_j, block-encoding H/λ into the ancilla |0⟩ subspace.",
                ),
            ),
        ],
    },
    # =========================================================================
    # SPEC 2 — QUANTUM HARDWARE
    # =========================================================================
    "hw-superconducting": {
        "section1_checkpoint": QuizQuestion(
            id="chk-sc-temp",
            prompt=BiText(
                es="Comprueba antes de seguir: un qubit transmon opera a ω₀₁/2π ≈ 5 GHz (h·f / k_B ≈ 0.24 K). ¿Por qué debe enfriarse hasta ~15 mK (0.015 K) y no basta con nitrógeno líquido a 77 K?",
                en="Quick Check: a superconducting transmon runs at ~5 GHz (hf/k_B ≈ 0.24 K). Why must it cool to ~15 mK rather than 77 K liquid nitrogen?",
            ),
            options=[
                BiText(
                    es="Porque los cables coaxiales de niobio pierden toda rigidez mecánica debajo de 77 K",
                    en="Because niobium coaxial resonators fracture mechanically at 77 K liquid nitrogen",
                ),
                BiText(
                    es="A 77 K k_B T supera 300× la brecha mezclando |0⟩/|1⟩; a 15 mK cae a ~10⁻⁷",
                    en="At 77 K k_B T > 300× hf saturates |0⟩/|1⟩; at 15 mK thermal noise is ~10⁻⁷",
                ),
                BiText(
                    es="Para acelerar los electrones dentro de la unión por encima de c",
                    en="To accelerate Cooper pairs inside the tunnel junction past light speed",
                ),
            ],
            correct_index=1,
            explanation=BiText(
                es="Por la estadística de Boltzmann exp(-ℏω/k_BT), necesitas k_B T ≪ ℏω₀₁ para inicializar el qubit en |0⟩ con alta pureza térmica.",
                en="By Boltzmann factor exp(-ℏω/k_BT), k_B T ≪ ℏω₀₁ is required for clean thermal initialization in |0⟩.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico Paso a Paso: Presupuesto Temporal Superconductor vs. Frecuencia de Pulso",
                    en="3. Worked Numerical Example: Gate Count Within T₂ Budget & Dispersive Shift",
                ),
                body=BiText(
                    es="Calculemos cuántas capas secuenciales caben en un chip superconductor típico de 2025–2026 antes de perder la mitad de coherencia:\n1) Tiempo de puerta 1Q ≈ $30\\text{ ns}$; tiempo de puerta 2Q (`CZ`/`ECR`) ≈ $80\\text{ ns}$; lectura ≈ $800\\text{ ns}$.\n2) Coherencia típica $T_1 \\approx 250\\,\\mu\\text{s} = 250\\,000\\text{ ns}$, $T_2 \\approx 180\\,\\mu\\text{s} = 180\\,000\\text{ ns}$.\n3) Número bruto de capas de puerta 2Q que caben en un tiempo $T_2$: $180\\,000\\text{ ns} / 80\\text{ ns} = 2\\,250$ puertas 2Q secuenciales! Sin embargo, si el error de puerta 2Q es $p_{2Q} = 0.002$ ($99.8\\%$), la fidelidad tras solo $D = 300$ capas cae como $(0.998)^{300} \\approx 55\\%$ —demostrando que **la tasa de error de compuerta** hoy limita antes que la relación $T_2 / t_{\\text{gate}}$ (hasta que entra QEC).",
                    en="Calculate the coherence budget of a 2025–2026 superconducting processor:\n1) Typical gate speeds: 1Q = $30\\text{ ns}$, 2Q (`CZ`) = $80\\text{ ns}$, readout = $800\\text{ ns}$.\n2) Coherence: $T_2 \\approx 180\\,\\mu\\text{s} = 180\\,000\\text{ ns}$ → ratio $T_2 / t_{2Q} = 2\\,250$ sequential 2Q operations!\n3) Yet at $p_{2Q} = 0.2\\%$, after $300$ unmitigated 2Q gates circuit survival is already $0.998^{300} \\approx 0.55$, proving why **2Q gate fidelity** (control errors, TLS defects, leakage) dominates.",
                ),
                equations=[
                    r"\frac{T_2}{t_{2Q}} = \frac{180\,\mu\text{s}}{0.08\,\mu\text{s}} = 2\,250, \qquad \chi \approx -\frac{g^2 \alpha}{\Delta(\Delta + \alpha)} \text{ (Desplazamiento dispersivo)}",
                ],
                code_example=(
                    "import math, numpy as np\n\n"
                    "# Compare sequential 2Q budget & fidelity vs error rate on Superconducting hardware\n"
                    "t_gate_us = 0.08  # 80 ns tunable CZ gate\n"
                    "t2_us = 180.0\n"
                    "print('Max coherent 2Q depth before t=T2:', int(t2_us / t_gate_us))\n"
                    "for p2q, depth in [(0.005, 100), (0.002, 300), (0.001, 500)]:\n"
                    "    surv = (1.0 - p2q) ** depth * math.exp(-depth * t_gate_us / t2_us)\n"
                    "    print(f'p2q={p2q:.3f}, depth={depth:3d} -> estimated circuit fidelity ~ {surv:.4f}')\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Fugas a |2⟩ (Leakage), Defectos TLS y Por Qué Importan los Acopladores Sintonizables",
                    en="4. Leakage to |2⟩, TLS Defects & Why Tunable Couplers Changed Chips",
                ),
                body=BiText(
                    es="* **Fuga fuera del espacio computacional (*Leakage*)**: un transmon tiene anarmonicidad negativa relativamente débil (~ −200 MHz). Pulsos demasiado cortos tienen espectro ancho que excita $|1\\rangle \\to |2\\rangle$ (técnica DRAG atenúa ese espectro; si ocurre en QEC, ¡los estabilizadores normales no lo corrigen sin *reset/LRU*!).\n* **Defectos TLS (*Two-Level Systems*)**: impurezas microscópicas en el óxido de la unión o sustrato oscilan en frecuencias GHz y drenan $T_1$ bruscamente cuando un qubit cae cerca en frecuencia.\n* **Acopladores sintonizables + heavy-hex**: chips antiguos tenían cables microondas fijos entre vecinos, generando *frequency crowding* y *ZZ crosstalk* constante incluso en qubits ociosos.",
                    en="* **Leakage to |2⟩**: transmons only isolate |0⟩/|1⟩ by ~200 MHz anharmonicity; overly fast microwave pulses leak population into |2⟩ (suppressed via DRAG pulse shaping and leakage-reduction units in QEC).\n* **TLS defects**: microscopic amorphous substrate impurities couple strongly at specific frequencies, causing fluctuating $T_1$ dips.\n* **Tunable couplers**: dynamically null residual $ZZ$ crosstalk when neighbors sit idle.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-sc-leakage",
                    prompt=BiText(
                        es="En un qubit transmon, si aplicamos un pulso de microondas extremadamente corto y potente para hacer X más rápido, ¿qué riesgo físico aumenta?",
                        en="On a superconducting transmon, if you drive an ultra-short, high-power microwave X pulse to run faster, what physical error spikes?",
                    ),
                    options=[
                        BiText(es="El chip entra en régimen fotónico lineal perdiendo su lectura cQED", en="The circuit shifts into linear photonic behavior breaking cQED readout"),
                        BiText(es="Aumenta el entrelazamiento parásito beneficioso con todos los qubits", en="Beneficial passive multi-qubit entanglement grows across the chip"),
                        BiText(es="El espectro ancho excita |1⟩ → |2⟩ (Leakage fuera del qubit)", en="Broad spectrum excites |1⟩ → |2⟩ (leakage outside the qubit)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Por transformada de Fourier, pulsos más cortos en el tiempo tienen frecuencia más ancha y solapan con ω₁₂ (anarmonicidad ~200 MHz); la conformación de pulsos DRAG mitiga esto.",
                        en="By time-frequency duality, ultra-short pulses broaden spectrally and excite |1⟩ → |2⟩; DRAG pulse shaping cancels this leakage component.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-cqed-readout",
                prompt=BiText(
                    es="¿Cómo distingue la lectura dispersiva (cQED) entre |0⟩ y |1⟩ en un qubit superconductor sin absorber directamente el fotón del qubit?",
                    en="How does dispersive cQED readout distinguish |0⟩ vs. |1⟩ on a superconducting chip?",
                ),
                options=[
                    BiText(es="Midendo el desplazamiento ±χ de frecuencia en un resonador acoplado", en="Measuring the ±χ frequency/phase shift of a coupled resonator"),
                    BiText(es="Mediante microscopía óptica visible directa sobre cada unión túnel Josephson", en="Scanning each Josephson tunnel junction with a visible-light optical probe"),
                    BiText(es="Midiendo la resistencia óhmica en corriente continua del circuito", en="Sampling raw DC superconducting resistance across the Josephson loop"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="El desplazamiento dispersivo χ cambia la fase/amplitud de un pulso sonda enviado al resonador acoplado según el estado del qubit (lectura QND rápida).",
                    en="State-dependent shift ±χ alters the reflected microwave probe phase, giving fast QND readout.",
                ),
            ),
            QuizQuestion(
                id="q4-fluxonium",
                prompt=BiText(
                    es="¿Por qué ha ganado fuerza la arquitectura Fluxonium como sucesora/complemento del Transmon clásico en 2025–2026?",
                    en="Why is Fluxonium emerging as a high-coherence alternative/complement to Transmon in 2025–2026?",
                ),
                options=[
                    BiText(es="Porque opera sin superconductividad a temperatura ambiente 300 K sin dilución", en="Because Fluxonium runs non-superconducting cleanly at 300 K room temperature"),
                    BiText(es="Por su alta anarmonicidad y coherencia T₁/T₂ > 1 ms en el punto dulce", en="For large anharmonicity and >1 ms T₁/T₂ lifetimes at its sweet spot"),
                    BiText(es="Porque prescinde de uniones Josephson evitando el efecto túnel", en="Because it eliminates all Josephson tunnel junctions from the chip"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="Una cadena superinductora de uniones da al Fluxonium alta anarmonicidad (>3 GHz vs. ~0.2 GHz en transmon) y protección contra carga/relajación.",
                    en="Superinductance gives Fluxonium strong anharmonicity and >1 ms lifetimes, trading lower qubit frequency (~0.5–1 GHz) for far cleaner coherence.",
                ),
            ),
            QuizQuestion(
                id="q5-divincenzo-all",
                prompt=BiText(
                    es="¿Cuál de los 5+2 Criterios de DiVincenzo exige específicamente que el tiempo de coherencia T₂ sea mucho mayor que el tiempo de compuerta?",
                    en="Which DiVincenzo criterion specifically requires coherence time T₂ ≫ gate execution time?",
                ),
                options=[
                    BiText(es="Conversión fiel exclusiva hacia fotones voladores por fibra óptica monomodo", en="Strict conversion of stationary qubits exclusively into flying fiber photons"),
                    BiText(es="Construcción uniforme sobre sustratos semiconductores de silicio puro", en="Uniform wafer lithography strictly on crystalline silicon substrates"),
                    BiText(es="Tiempos de decoherencia largos respecto a la duración de las puertas", en="Long decoherence times compared against elementary gate duration"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="DiVincenzo listó: (1) qubits caracterizados escalables, (2) inicialización a |0⟩, (3) coherencia larga vs tiempo de puerta, (4) puertas universales, (5) lectura específica —más (6,7) interfaces de comunicación cuántica.",
                    en="Criterion 3 requires long decoherence times compared to gate duration so thousands of operations/QEC cycles fit safely.",
                ),
            ),
        ],
    },
    "hw-ions-atoms-frontier": {
        "section1_checkpoint": QuizQuestion(
            id="chk-ion-vs-sc-speed",
            prompt=BiText(
                es="Comprueba antes de seguir: los iones atrapados tienen fidelidad 2Q excelente (>99.9%) y conectividad total por QCCD, pero ¿por qué suele ser un reto correr algoritmos con miles de millones de puertas de Shor a corto plazo?",
                en="Quick Check: trapped ions boast >99.9% 2Q fidelity and all-to-all QCCD connectivity, yet what bottleneck constrains billion-gate algorithms?",
            ),
            options=[
                BiText(es="Su reloj de puerta y transporte QCCD (µs–ms) es ~1000× más lento que ns", en="Much slower gate/shuttling clock rates (µs–ms vs. ~50 ns in superconductors)"),
                BiText(es="Los isótopos atómicos cambian espontáneamente su número másico cada semana", en="Individual atomic ions drift in nucleon mass randomly from week to week"),
                BiText(es="No admiten rotaciones universales arbitrarias de 1 solo qubit en vacío", en="Ion traps lack single-qubit rotations inside ultra-high vacuum chambers"),
            ],
            correct_index=0,
            explanation=BiText(
                es="Aunque T2 es altísimo (segundos/minutos), los ciclos de puerta + enfriamiento simpático + transporte QCCD toman cientos de microsegundos/milisegundos, haciendo largo el tiempo pared.",
                en="Coherence is seconds-long, yet µs–ms gate & shuttling cycles make total wall-clock runtime a central engineering target.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Cuantitativo y Código: Relación Velocidad vs. Presupuesto de Operaciones en 6 Plataformas",
                    en="3. Worked Comparison & Script: Clock Cycles Inside T₂ Across Modalities",
                ),
                body=BiText(
                    es="Compare el número máximo teórico de operaciones 2Q coherentes ($T_2 / t_{2Q}$) que caben en una vida de coherencia:\n* **Superconductor típico** ($T_2=180\\,\\mu\\text{s}, t_{2Q}=0.08\\,\\mu\\text{s}$): $2\\,250$ ciclos.\n* **Ión Atrapado típico** ($T_2=2\\text{ s}, t_{2Q}=150\\,\\mu\\text{s}$): $13\\,333$ ciclos, ¡y con pares idénticos y cero *crosstalk* entre qubits distantes!\n* **Átomo Neutro típico** ($T_2=1\\text{ s}, t_{2Q}=0.5\\,\\mu\\text{s}$ + movimiento zonal): aunque mover pinzas toma $\\sim 200\\,\\mu\\text{s}$, logra **paralelismo masivo transverso** moviendo cientos de qubits lógicos simultáneamente con un solo modulador espacial de luz (AOD/SLM).",
                    en="Compare raw coherent 2Q cycle capacity $T_2 / t_{2Q}$ across hardware families:\n* **Superconductor** ($180\\,\\mu\\text{s} / 0.08\\,\\mu\\text{s}$): ~2,250 cycles.\n* **Trapped Ion** ($2\\text{ s} / 150\\,\\mu\\text{s}$): ~13,300 cycles with all-to-all connectivity.\n* **Neutral Atom** ($1\\text{ s}$, 500 ns Rydberg pulse + ~200 µs parallel array shuttling): lower per-shot clock rate compensated by **massive parallel transversal gates** across blocks.",
                ),
                equations=[
                    r"\text{Fidelidad de bloque QEC} \propto \text{Conectividad} \times \text{Paralelismo} \times \frac{1}{p_{\text{físico}}}",
                ],
                code_example=(
                    "platforms = [\n"
                    "    ('Superconducting', 180.0, 0.08, 0.996),\n"
                    "    ('Trapped Ion QCCD', 2_000_000.0, 150.0, 0.999),\n"
                    "    ('Neutral Atom Rydberg', 1_000_000.0, 1.0, 0.995),\n"
                    "    ('Silicon Spin', 500.0, 0.1, 0.994),\n"
                    "]\n"
                    "for name, t2_us, t2q_us, f2q in platforms:\n"
                    "    cycles = t2_us / t2q_us\n"
                    "    print(f'{name:22s} | T2/t2Q = {cycles:9.1f} cycles | 2Q error = {(1-f2q)*100:.2f}%')\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Retos de Escalamiento Real: Pérdida de Átomos, Detección Fotónica y Topología",
                    en="4. Real Scaling Challenges: Atom Loss, Photon Loss & Silicon Variability",
                ),
                body=BiText(
                    es="* **Átomos Neutros (Atom Loss)**: el vacío y las colisiones con láser hacen que ~0.1–1% de los átomos escapen de las pinzas durante el circuito; por eso QuEra/Harvard añaden recarga continua y detectores de pérdida (*erasure conversion*) que facilitan muchísimo la decodificación QEC (¡saber *dónde* falta un átomo duplica el umbral!).\n* **Fotónica**: los fotones no interactúan entre sí ni se quedan quietos esperando; el reto central es minimizar **pérdida óptica en guías de onda** (< 5–10% por ciclo completo para umbral FBQC).\n* **Espines en Silicio**: aunque caben millones en mm², fabricar puntos cuánticos idénticos sin desorden de carga en la interfaz Si/SiO₂ y cablear electrodos nanométricos es su frontera actual.",
                    en="* **Neutral-Atom Loss & Erasure Conversion**: escaping atoms leave empty traps; converting leaks into located **erasures** boosts QEC thresholds dramatically because decoders know *where* the fault happened.\n* **Photonics**: zero crosstalk and room-temp silicon chips, yet waveguide photon loss must stay below strict fault-tolerant budgets (~few % end-to-end).\n* **Silicon Spins**: extreme CMOS density battles nanoscale charge disorder and dense fan-out wiring.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-erasure-qec",
                    prompt=BiText(
                        es="¿Por qué detectar exactamente qué átomo cayó en una fuga o pérdida (Erasure Error) hace muchísimo más eficiente a QEC que un error de Pauli silencioso?",
                        en="Why does flagging an exact qubit loss/leakage site (Erasure Error) dramatically boost QEC performance over silent Pauli errors?",
                    ),
                    options=[
                        BiText(es="Porque las fugas localizadas nunca alteran los chequeos estabilizadores", en="Because localized qubit erasures never alter parity stabilizer values"),
                        BiText(es="Porque el decodificador conoce dónde falló, corrigiendo hasta d−1 erasures", en="Because decoders know fault locations, tolerating up to d−1 erasures"),
                        BiText(es="Porque la pérdida física reemplaza la destilación de puertas T", en="Because physical loss flags replace non-Clifford T state distillation"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="En teoría de códigos clásica y cuántica, conocer la posición del error reduce la incógnita a solo el valor/fase, elevando el umbral de ~1% hasta ~4–5% en erasures.",
                        en="Knowing fault locations cuts decoder uncertainty in half—boosting erasure thresholds above 4% (driving erasure qubits in Yb neutral atoms and dual-rail cavities).",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-ion-qccd",
                prompt=BiText(
                    es="¿Qué resuelve la arquitectura modular QCCD (Quantum Charge-Coupled Device) frente a meter 200 iones en una sola cadena lineal rígida?",
                    en="What bottleneck does modular QCCD shuttling solve compared to trapping 200 ions in a single long chain?",
                ),
                options=[
                    BiText(es="Elimina por completo las bombas de vacío operando a presión ambiente", en="Eliminates ultra-high vacuum pumping at atmospheric room pressure"),
                    BiText(es="Convierte físicamente los iones cargados en átomos neutros sin carga", en="Neutralizes charged ions dynamically into neutral optical arrays"),
                    BiText(es="Evita congestión de modos fonónicos moviendo grupos a zonas de puerta", en="Avoids collective vibrational crowding by shuttling small ion crystals"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="En cadenas de >20–30 iones los modos fonónicos usados para entrelazar se apilan espectralmente; QCCD transporta grupos de 2–4 iones a zonas de interacción limpias.",
                    en="Long ion strings suffer spectral mode crowding; QCCD shuttles small ion pairs/groups into clean isolated interaction zones.",
                ),
            ),
            QuizQuestion(
                id="q4-photonics-fbqc",
                prompt=BiText(
                    es="¿En qué modelo se basan empresas fotónicas como PsiQuantum o Xanadu ya que los fotones no interactúan directamente entre sí?",
                    en="Which computational model do photonic builders (PsiQuantum, Xanadu) use since photons do not directly collide?",
                ),
                options=[
                    BiText(es="MBQC / FBQC: fusionando estados recurso ópticos con divisores + SNSPDs", en="MBQC / FBQC: fusing multiplexed resource states via interferometers + SNSPDs"),
                    BiText(es="Resonadores Josephson criogénicos integrados sobre obleas a 15 mK", en="15 mK superconducting Josephson resonators fabricated on silicon wafers"),
                    BiText(es="Bloqueo dipolar de Rydberg disparado con haces en pinzas ópticas", en="Dipole-dipole Rydberg blockade induced by tweezer optical arrays"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Se generan pequeños estados grafo entrelazados (resource states) y toda la computación avanza ejecutando mediciones de Bell (fusión lineal) sobre ellos.",
                    en="Small entangled resource states are fused sequentially via linear-optical Bell measurements and photon counting.",
                ),
            ),
            QuizQuestion(
                id="q5-rydberg-blockade",
                prompt=BiText(
                    es="¿Qué fenómeno físico implementa puertas nativas CZ de 2 qubits en arreglos de átomos neutros?",
                    en="Which physical mechanism implements native 2-qubit CZ gates in neutral-atom arrays?",
                ),
                options=[
                    BiText(es="Efecto túnel cuántico de pares de Cooper sobre barreras de óxido", en="Coherent Cooper-pair tunneling across oxidized junction barriers"),
                    BiText(es="Bloqueo de Rydberg: interacción dipolo impide doble excitación vecina", en="Rydberg blockade: dipole shift blocks neighboring double excitation"),
                    BiText(es="Fusión probabilística de pares de fotones en divisores lineales 50/50", en="Probabilistic fusion of single-photon pairs on 50/50 beam splitters"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="El bloqueo de Rydberg aplica naturalmente una puerta controlada CZ (y hasta CCZ multi-control) con solo pulsos láser globales o locales.",
                    en="Rydberg dipole-dipole shift suppresses |rr⟩ population, yielding fast native CZ (and even native CCZ) gates.",
                ),
            ),
        ],
    },
    # =========================================================================
    # SPEC 3 — QEC & FAULT TOLERANCE
    # =========================================================================
    "qec-stabilizers-basics": {
        "section1_checkpoint": QuizQuestion(
            id="chk-stab-commute",
            prompt=BiText(
                es="Comprueba antes de seguir: dos operadores de Pauli de n qubits S₁ y S₂ solo pueden medirse simultáneamente sin perturbarse si conmutan ([S₁, S₂]=0), es decir si anticonmutan en un número PAR de posiciones. ¿Conmutan X⊗X⊗I y Z⊗Z⊗I?",
                en="Quick Check: two n-qubit Pauli stabilizers S₁, S₂ commute iff they differ (anticommute) on an EVEN number of qubits. Do X⊗X⊗I and Z⊗Z⊗I commute?",
            ),
            options=[
                BiText(es="No, porque X y Z nunca conmutan entre sí sobre un solo qubit físico", en="No, because X and Z fail to commute individually on single qubits"),
                BiText(es="Solo al preparar inicialmente ambos registros en el estado |000⟩", en="Only whenever the input register begins in pure separable |000⟩"),
                BiText(es="Sí: anticonmutan en 2 qubits (q₀ y q₁, par), por lo que conmutan (+1)", en="Yes: they anticommute on 2 qubits (even: q₀, q₁), so overall they commute"),
            ],
            correct_index=2,
            explanation=BiText(
                es="(X⊗X)(Z⊗Z) = (XZ)⊗(XZ) = (−ZX)⊗(−ZX) = (+1)(Z⊗Z)(X⊗X). ¡Por eso las plaquetas del Surface Code y Steane comparten siempre 0, 2 o 4 qubits!",
                en="Two minus signs cancel: (−1)² = +1! That is why valid CSS X and Z stabilizers must always overlap on an EVEN number of qubits.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico y Código: Síndromes Bit-Flip [[3,1,1]] (d_X=3) y Steane [[7,1,3]]",
                    en="3. Worked Numerical Example: Syndrome Decoding on [[3,1,1]] (d_X=3) & Steane Check Matrix",
                ),
                body=BiText(
                    es="Veamos la tabla exacta de síndromes del código Bit-Flip `[3,1,3]` clásico / **`[[3,1,1]]`** cuántico ($d_X=3, d_Z=1$; recuerda que el código cuántico mínimo con $d=3$ para $X$ y $Z$ es `[[5,1,3]]` por la cota Singleton) con estabilizadores $S_1 = Z_0 Z_1$ y $S_2 = Z_1 Z_2$:\n* Sin error ($III$): síndrome $(+1, +1) \\to$ bits `(0, 0)` $\\implies$ hacer nada.\n* Error $X_0$ en $q_0$: $X_0$ anticonmuta solo con $Z_0 Z_1$ $\\implies$ síndrome `(1, 0)` $\\implies$ corregir $q_0$.\n* Error $X_1$ en $q_1$: $X_1$ anticonmuta con **ambos** $Z_0 Z_1$ y $Z_1 Z_2$ $\\implies$ síndrome `(1, 1)` $\\implies$ corregir $q_1$.\n* Error $X_2$ en $q_2$: $X_2$ anticonmuta solo con $Z_1 Z_2$ $\\implies$ síndrome `(0, 1)` $\\implies$ corregir $q_2$.\nEn el código **Steane `[[7,1,3]]`**, las 3 filas de paridad binarias de Hamming $[7,4,3]$ producen $2^3 - 1 = 7$ síndromes no nulos: ¡uno único para cada uno de los 7 qubits tanto para errores $X$ como para $Z$!",
                    en="Look up the exact syndrome table for the 3-qubit bit-flip repetition code (classical `[3,1,3]` / quantum **`[[3,1,1]]`** with $d_X=3, d_Z=1$; remember full distance-3 quantum codes require at least `[[5,1,3]]` by Singleton!) using stabilizers $S_1 = Z_0 Z_1$, $S_2 = Z_1 Z_2$:\n* No error → syndrome `(0, 0)`.\n* Fault $X_0$ → `(1, 0)` → apply $X_0$.\n* Fault $X_1$ → `(1, 1)` → apply $X_1$.\n* Fault $X_2$ → `(0, 1)` → apply $X_2$.\nIn **Steane `[[7,1,3]]`**, Hamming's `[7,4,3]` parity matrix $H$ yields $2^3 - 1 = 7$ distinct non-zero 3-bit syndromes—uniquely pinning single $X$ and $Z$ errors across all 7 physical qubits.",
                ),
                equations=[
                    r"H_{\text{Steane}} = \begin{pmatrix} 1 & 0 & 1 & 0 & 1 & 0 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 & 1 & 1 & 1 \end{pmatrix}, \quad H_{\text{Steane}} H_{\text{Steane}}^T \equiv 0 \pmod 2",
                ],
                code_example=(
                    "import numpy as np\n\n"
                    "# Steane [[7, 1, 3]] CSS parity check matrix H (cols 1..7 in binary)\n"
                    "H = np.array([\n"
                    "    [1, 0, 1, 0, 1, 0, 1],\n"
                    "    [0, 1, 1, 0, 0, 1, 1],\n"
                    "    [0, 0, 0, 1, 1, 1, 1],\n"
                    "], dtype=int)\n"
                    "print('CSS orthogonality H @ H.T mod 2 == 0?:', np.all((H @ H.T) % 2 == 0))\n"
                    "for q in range(7):\n"
                    "    err = np.zeros(7, dtype=int); err[q] = 1\n"
                    "    syn = (H @ err) % 2\n"
                    "    print(f'Fault on q{q} -> 3-bit syndrome = {syn.tolist()} (binary val {syn[0] + 2*syn[1] + 4*syn[2]})')\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Trampas en QEC Básico: Peso del Error vs. Fallos de Peso 2 y Propagación CNOT",
                    en="4. Classic QEC Pitfalls: Two-Error Ambiguity & CNOT Hook Errors",
                ),
                body=BiText(
                    es="* **¡El decodificador puede empeorar las cosas si ocurren 2 errores en un código d_X=3!**: en el código de repetición de 3 qubits (`[3,1,3]` / `[[3,1,1]]`), si ocurren **dos** errores $X_0 X_2$, ambos estabilizadores dan `(1, 1)` —idéntico al de un error en $q_1$! El decodificador aplica $X_1$, convirtiendo $X_0 X_2$ en $X_0 X_1 X_2 = X_L$: ¡un **error lógico**!\n* **Orden de CNOTs y Hook Errors**: al medir un estabilizador de peso 4 (ej. $Z_0 Z_1 Z_2 Z_3$) con un solo ancilla, un error $X$ en el ancilla a mitad del circuito puede propagarse hacia 2 qubits de datos vía los CNOTs restantes (**hook error**), reduciendo a la mitad la distancia efectiva si el orden de los CNOTs no se escoge cuidadosamente (en Zig-Zag en Surface Code, o usando *flag qubits*).",
                    en="* **Weight-2 confusion on distance-3 checks**: in the 3-qubit bit-flip code (`[3,1,3]` / `[[3,1,1]]`), two bit-flips $X_0 X_2$ produce syndrome `(1, 1)`—matching single error $X_1$! Applying recovery $X_1$ completes $X_0 X_1 X_2 = X_L$, causing a **logical flip**.\n* **Hook errors from ancilla faults**: a fault mid-way through an ancilla parity extraction can propagate via remaining CNOTs onto two data qubits unless CNOT scheduling or **flag qubits** guard against correlated weight-2 faults.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-weight2-3qec",
                    prompt=BiText(
                        es="En el código bit-flip de 3 qubits ([3,1,3] / [[3,1,1]] con d_X=3), si ocurren fallos X en q0 y q2 simultáneamente (tasa p²), ¿qué síndrome leen Z₀Z₁ y Z₁Z₂?",
                        en="In the 3-qubit bit-flip code ([3,1,3] / [[3,1,1]] with d_X=3), if bit-flips strike BOTH q0 and q2 simultaneously, what syndrome do Z₀Z₁ and Z₁Z₂ report?",
                    ),
                    options=[
                        BiText(es="Síndrome (0, 0) engañando como ausencia de todo fallo físico", en="Syndrome (0, 0) falsely mimicking zero physical faults on chip"),
                        BiText(es="Síndrome (1, 1), idéntico al de X₁ (causando un error lógico X_L)", en="Syndrome (1, 1), matching single X₁ (causing a logical error X_L)"),
                        BiText(es="Síndrome único (2, 2) alertando al instante de dos errores", en="Unique syndrome (2, 2) flagging a double weight-2 event cleanly"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Un código d_X=3 solo corrige ⌊(3−1)/2⌋ = 1 error X; 2 errores se confunden con el complemento de peso 1 y producen error lógico (~3p²).",
                        en="A d_X=3 check only guarantees weight-1 X recovery; weight-2 faults flip into the wrong logical sector at rate O(p²).",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-css-cond",
                prompt=BiText(
                    es="Para construir un código CSS válido a partir de matrices de chequeo binarias H_X y H_Z, ¿qué identidad matricial módulo 2 deben satisfacer?",
                    en="To form a valid CSS stabilizer code from binary parity-check matrices H_X and H_Z, which mod-2 identity must hold?",
                ),
                options=[
                    BiText(es="H_X + H_Z = I asegurándose que ningún qubit quede sin verificar", en="H_X + H_Z = I guaranteeing full register coverage on chips"),
                    BiText(es="det(H_X) = −1 para garantizar paridad impar en los síndromes", en="det(H_X) = −1 guaranteeing odd parity eigenvalues globally"),
                    BiText(es="H_X · H_Zᵀ ≡ 0 (mod 2) para que todo estabilizador conmute", en="H_X · H_Zᵀ ≡ 0 (mod 2) so all X and Z stabilizers commute"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="H_X H_Zᵀ = 0 (mod 2) garantiza que todo chequeo X comparte un número par de qubits con todo chequeo Z, haciendo que todos los estabilizadores conmuten.",
                    en="H_X H_Zᵀ ≡ 0 (mod 2) ensures every X-check overlaps every Z-check on an even number of qubits so all stabilizers commute.",
                ),
            ),
            QuizQuestion(
                id="q4-transversal-steane",
                prompt=BiText(
                    es="¿Qué propiedad práctica tan especial hace atractivo al código Steane [[7,1,3]] (además de sus 7 qubits)?",
                    en="What special fault-tolerant property makes the Steane [[7,1,3]] code attractive?",
                ),
                options=[
                    BiText(es="Toda puerta Clifford (H, S, CNOT) es transversal sin propagación", en="Every logical Clifford (H, S, CNOT) is transversal across blocks"),
                    BiText(es="Alcanza distancia lógica d=7 protegiendo hasta 3 fallos simultáneos", en="Reaches full code distance d=7 correcting up to 3 faults safely"),
                    BiText(es="Hace transversales también las puertas no-Clifford T sin magia", en="Makes non-Clifford T gates transversal bypassing magic states"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Las puertas transversales son naturalmente tolerantes a fallos porque un defecto en un qubit físico solo infecta como máximo 1 qubit por bloque lógico.",
                    en="Transversal gates confine any physical fault to at most 1 qubit per logical block, naturally respecting code distance.",
                ),
            ),
            QuizQuestion(
                id="q5-discretization-magic",
                prompt=BiText(
                    es="Un error físico real aplica exp(-i·0.05·X) = cos(0.05)I − i·sin(0.05)X sobre el qubit q0 de un bloque codificado. ¿Qué ocurre exactamente al medir los estabilizadores?",
                    en="A tiny coherent fault exp(-i·0.05·X) strikes qubit q0 of an encoded block. What happens upon measuring the stabilizer syndromes?",
                ),
                options=[
                    BiText(es="El ángulo continuo 0.05 queda atascado sin posibilidad de corrección", en="The continuous 0.05 drift angle locks permanently unrecoverable"),
                    BiText(es="Colapsa en I puro (~99.75%) o error discreto X₀ (~0.25%) corregible", en="Projects onto discrete I (~99.75%) or fixable Pauli X₀ (~0.25%)"),
                    BiText(es="La medición de paridad revela α y β destruyendo toda la superposición", en="Parity readout reveals α and β collapsing logical information"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="Es el principio fundamental de QEC: medir proyectores estabilizadores discretiza cualquier perturbación analógica en Paulis puros sin alterar la información lógica.",
                    en="Syndrome projection discretizes arbitrary continuous rotations into discrete Pauli sectors without revealing logical amplitudes.",
                ),
            ),
        ],
    },
    "qec-surface-threshold": {
        "section1_checkpoint": QuizQuestion(
            id="chk-surface-params",
            prompt=BiText(
                es="Comprueba antes de seguir: un parche rotado de Surface Code de distancia d = 5 tiene parámetros [[n, k, d]] = [[25, 1, 5]] (25 qubits de datos + 24 ancillas = 49 físicos totales). ¿Cuántos errores de datos arbitrarios puede corregir de forma determinista y cuánto aumenta si pasamos a d = 7?",
                en="Quick Check: a rotated d = 5 Surface Code patch has [[25, 1, 5]] (25 data + 24 ancillas = 49 total qubits). How many arbitrary data errors does it guarantee correcting?",
            ),
            options=[
                BiText(es="1 error en d=5 (2 en d=7) según escala lineal por borde de parche", en="1 error at d=5 (2 at d=7) following boundary edge scaling"),
                BiText(es="5 errores en d=5 (7 en d=7) cubriendo la columna entera de datos", en="5 errors at d=5 (7 at d=7) spanning a full column of data"),
                BiText(es="2 errores en d=5 (⌊(5−1)/2⌋ = 2) y 3 en d=7 (sobre 49 datos + 48 anc)", en="2 errors at d=5 (⌊(5−1)/2⌋ = 2) and 3 at d=7 (49 data + 48 anc)"),
            ],
            correct_index=2,
            explanation=BiText(
                es="La distancia siempre define t = ⌊(d−1)/2⌋ errores garantizados corregibles; en rejilla rotada n = d² datos y d² − 1 ancillas estabilizadoras.",
                en="Distance d guarantees t = ⌊(d−1)/2⌋ errors; rotated patches use d² data + (d² − 1) ancillas.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Práctico: Geometría de Rejilla Rotada d=3, Operadores Lógicos y Código",
                    en="3. Worked Example: Rotated d=3 Surface Geometry, Logical Strings & Code",
                ),
                body=BiText(
                    es="En nuestro laboratorio **Surface Code 2D** ves cómo funciona cada pieza en $d=3$ (9 datos `q0..q8`):\n* **4 Estabilizadores Z** (detectan errores $X$): dos cuadrados interiores `(q0,q1,q3,q4)` y `(q4,q5,q7,q8)` + dos semicírculos laterales `(q3,q6)` y `(q2,q5)`.\n* **4 Estabilizadores X** (detectan errores $Z$): dos cuadrados interiores `(q1,q2,q4,q5)` y `(q3,q4,q6,q7)` + dos semicírculos superior/inferior `(q0,q1)` y `(q7,q8)`.\n* **Operadores Lógicos $X_L, Z_L$**: $X_L = X_0 X_3 X_6$ (cruza de arriba a abajo conmutando con todas las plaquetas $Z$, pero anticonmuta en 1 punto con $Z_L = Z_0 Z_1 Z_2$ de izquierda a derecha!).\n* Ejecuta el script para verificar que **todos** los estabilizadores $X$ y $Z$ conmutan entre sí y que $X_L, Z_L$ conmutan con el estabilizador pero anticonmutan entre sí.",
                    en="Inspect the exact algebra of rotated $d=3$ (`q0..q8`):\n* **4 Z-checks** (catch $X$): interior `(0,1,3,4)`, `(4,5,7,8)` + boundaries `(3,6)`, `(2,5)`.\n* **4 X-checks** (catch $Z$): interior `(1,2,4,5)`, `(3,4,6,7)` + boundaries `(0,1)`, `(7,8)`.\n* **Logical strings**: vertical $X_L = X_0 X_3 X_6$ commutes with all $Z$-checks, horizontal $Z_L = Z_0 Z_1 Z_2$ commutes with all $X$-checks, and $(X_L \\cdot Z_L) = - (Z_L \\cdot X_L)$ at `q0`!",
                ),
                equations=[
                    r"X_L = X_0 X_3 X_6, \quad Z_L = Z_0 Z_1 Z_2, \quad \{X_L, Z_L\} = 0, \quad H_X H_Z^T \equiv 0 \pmod 2",
                ],
                code_example=(
                    "import numpy as np\n\n"
                    "z_stabs = [[0,1,3,4], [4,5,7,8], [3,6], [2,5]]\n"
                    "x_stabs = [[1,2,4,5], [3,4,6,7], [0,1], [7,8]]\n"
                    "Hz = np.zeros((4, 9), dtype=int); Hx = np.zeros((4, 9), dtype=int)\n"
                    "for i, qs in enumerate(z_stabs): Hz[i, qs] = 1\n"
                    "for i, qs in enumerate(x_stabs): Hx[i, qs] = 1\n"
                    "xl = np.array([1,0,0, 1,0,0, 1,0,0]); zl = np.array([1,1,1, 0,0,0, 0,0,0])\n"
                    "print('Hx @ Hz.T mod 2 all zero?:', np.all((Hx @ Hz.T) % 2 == 0))\n"
                    "print('X_L in kernel(Hz)?:', np.all((Hz @ xl) % 2 == 0), 'Z_L in kernel(Hx)?:', np.all((Hx @ zl) % 2 == 0))\n"
                    "print('{X_L, Z_L} anticommute (dot=1 mod 2)?:', int((xl @ zl) % 2))\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Errores Temporales (Rondas Ruidosas 3D) y Trampas del Umbral",
                    en="4. Measurement Errors (3D Space-Time Graphs) & Threshold Pitfalls",
                ),
                body=BiText(
                    es="* **¡El mundo real tiene ruido 3D (Espacio + Tiempo)!**: en el simulador 2D de laboratorio los síndromes son perfectos; en un chip real **la propia medición ancilla puede mentir** (`ReadoutError` ~1%)! Si un defecto se enciende en una sola ronda y se apaga en la siguiente, ¡fue un error de lectura, no un error de datos! Por eso MWPM real empareja defectos en un grafo **espacio-temporal 3D** tras repetir $O(d)$ rondas de síndrome.\n* **¿Cuánto cuesta un qubit lógico real?**: si $p = 0.001$ ($10\\times$ debajo del umbral $\\approx 0.01$), para llegar a $\\varepsilon_L \\sim 10^{-10}$ (algoritmo profundo) con $\\Lambda \\approx 3$ necesitas distancia $d \\approx 21$–$25$, es decir $\\sim 1000$ qubits físicos por qubit lógico (la principal razón del salto hacia **qLDPC**!).",
                    en="* **Real decoding is 3D Space-Time**: readout faults falsely flip stabilizer outcomes for 1 round! Practical decoders repeat $d$ rounds of syndrome extraction and run MWPM over 3D space-time difference syndromes.\n* **Physical overhead**: at $p = 10^{-3}$ with suppression $\\Lambda \\approx 3$, reaching $\\varepsilon_L \\sim 10^{-10}$ requires $d \\approx 21$–$25$ (~1,000 physical qubits per logical qubit—motivating qLDPC!).",
                ),
                checkpoint=QuizQuestion(
                    id="chk-surface-spacetime",
                    prompt=BiText(
                        es="En un experimento real de Surface Code en hardware ruidoso, ¿por qué se repiten d rondas de extracción de síndrome antes de concluir una operación lógica en vez de medir una sola vez?",
                        en="In real Surface Code hardware experiments, why must stabilizer syndromes be extracted across ~d repeated rounds instead of just 1 round?",
                    ),
                    options=[
                        BiText(es="Para separar fallos persistentes de datos frente a errores de lectura 3D", en="To separate persistent data errors from readout flips on 3D graphs"),
                        BiText(es="Para esperar a que T1 suba asintóticamente durante la calibración RF", en="To let physical T1 lifetimes grow passively across RF calibration"),
                        BiText(es="Porque las puertas físicas CNOT solo se activan tras completar d ciclos", en="Because superconducting CNOT pulses only engage after d cycles"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Los cambios entre ronda t y ronda t+1 (detection events) emparejan errores de datos en el espacio y errores de medición a lo largo del eje temporal.",
                        en="Space-time detection events (differences between round t and t+1) pair data errors spatially and measurement flips along time.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-surface-rotated-count",
                prompt=BiText(
                    es="¿Por qué se prefiere el Surface Code 'rotado' [[d², 1, d]] frente al Surface Code plano sin rotar [[2d² − 2d + 1, 1, d]]?",
                    en="Why is the rotated Surface Code [[d², 1, d]] preferred over the unrotated planar [[2d² − 2d + 1, 1, d]] layout?",
                ),
                options=[
                    BiText(es="Porque la versión rotada soporta puertas no-Clifford T transversales", en="Because the rotated layout directly supports transversal T gates"),
                    BiText(es="Logra la misma distancia d con casi la mitad de qubits (~d² vs ~2d²)", en="Hits identical distance d with nearly half the qubits (~d² vs ~2d²)"),
                    BiText(es="Porque exige conectividad global todo-con-todo reduciendo SWAPs", en="Because rotated patches use all-to-all long-range qubit links"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="Rotar la red 45° recorta casi un factor 2 de qubits físicos para idéntica distancia lógica d (ej. 9 datos vs. 13 para d=3).",
                    en="Rotating the lattice by 45° cuts physical qubit requirements roughly in half for the exact same code distance d.",
                ),
            ),
            QuizQuestion(
                id="q4-surface-boundary",
                prompt=BiText(
                    es="En el Surface Code rotado, ¿por qué los bordes tienen pares opuestos de 'fronteras rugosas/lisas' (dos horizontales para cadenas X y dos verticales para cadenas Z)?",
                    en="Why do Surface Code patches pair opposite boundaries (rough vs. smooth edges) along top/bottom vs. left/right?",
                ),
                options=[
                    BiText(es="Para separar X_L vertical de Z_L horizontal garantizando {X_L, Z_L}=0", en="So vertical X_L meets horizontal Z_L at an odd crossing ({X_L, Z_L}=0)"),
                    BiText(es="Únicamente para colorear plaquetas alternadas simétricas en esquemas", en="Purely for visual alternating checkerboard contrast in diagrams"),
                    BiText(es="Para apagar todos los estabilizadores interiores durante lattice surgery", en="To disable interior bulk parity checks during lattice surgery"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Un operador topológico que une un borde consigo mismo se contrae como producto de estabilizadores (identidad lógica); solo los caminos que unen bordes opuestos codifican X_L y Z_L.",
                    en="Boundary conditions ensure loops/self-edge chains reduce to stabilizer products while opposite-edge paths realize non-commuting X_L and Z_L.",
                ),
            ),
            QuizQuestion(
                id="q5-below-threshold-slope",
                prompt=BiText(
                    es="Si el error físico p está POR ENCIMA del umbral (p > p_th), ¿qué le ocurre al error lógico ε_L cuando aumentamos la distancia de código d=3 → 5 → 7?",
                    en="When physical noise p sits ABOVE threshold (p > p_th), what happens to logical error ε_L as code distance scales d=3 → 5 → 7?",
                ),
                options=[
                    BiText(es="Sigue decayendo exponencialmente por mera redundancia de área 2D", en="Continues dropping exponentially simply via larger 2D patch area"),
                    BiText(es="Se vuelve exactamente 0.0 al compensarse errores X y Z entre sí", en="Cancels smoothly down to 0.0 once X and Z errors balance out"),
                    BiText(es="Empeora exponencialmente (Λ < 1): entra más ruido del que se corrige", en="Worsens exponentially (Λ < 1): extra noise outpaces syndrome decoding"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="¡Pruébalo en el benchmark de Surface Code 2D a p=16%! Encima del umbral, d=5 tiene PEOR tasa de fallo lógico que d=3.",
                    en="Verify this right in the 2D Surface Code benchmark at p=16%: above threshold, d=5 suffers HIGHER logical error than d=3!",
                ),
            ),
        ],
    },
    "qec-qldpc-frontier": {
        "section1_checkpoint": QuizQuestion(
            id="chk-qldpc-rate",
            prompt=BiText(
                es="Comprueba antes de seguir: para proteger k = 12 qubits lógicos a distancia d = 12 usando 12 parches independientes de Surface Code rotado (cada uno [[144, 1, 12]] + 143 ancillas = 287 físicos), ¿cuántos qubits físicos totales harían falta vs. los 288 totales del Gross Code Bivariate Bicycle?",
                en="Quick Check: protecting k = 12 logical qubits at distance d = 12 via 12 rotated Surface Code patches ([[144,1,12]] + 143 ancillas each) takes how many physical qubits vs. 288 total in IBM's Gross Code?",
            ),
            options=[
                BiText(es="288 qubits físicos totales en ambos códigos por igual distancia d=12", en="288 total physical qubits in both families for matched distance d=12"),
                BiText(es="~3,444 físicos en Surface Code vs. 288 totales en Gross Code (~12×)", en="~3,444 physical qubits in Surface Code vs. 288 in Gross Code (~12×)"),
                BiText(es="144 físicos únicamente en Surface Code al compartir fronteras ancillas", en="144 physical qubits in Surface Code by sharing boundary ancillas"),
            ],
            correct_index=1,
            explanation=BiText(
                es="Surface Code solo guarda k=1 lógico por parche de ~287 qubits físicos (12 × 287 = 3,444), mientras Bivariate Bicycle [[144,12,12]] empaqueta k=12 lógicos en un solo bloque de 288 qubits.",
                en="Surface Code stores only 1 logical qubit per ~287-qubit patch (12 × 287 = 3,444), whereas Gross Code packs all 12 logicals into 288 qubits!",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico y Código: Construcción Algebraica de Códigos Bicíclicos (qLDPC) y Simulación de Eficiencia",
                    en="3. Worked Numerical Example: Bivariate Bicycle Parity Checks & Bosonic Noise Bias",
                ),
                body=BiText(
                    es="¿Cómo logra el **Gross Code `[[144, 12, 12]]`** construir chequeos de peso constante ($w=6$, bajo-density) que conmuten entre sí automáticamente?\n1) Define dos polinomios de permutación circulante $A$ y $B$ en álgebra abeliana $\\mathbb{F}_2[x, y]/(x^\\ell - 1, y^m - 1)$ (para Gross Code, $\\ell=12, m=6$, luego $\\ell m = 72$ y $n = 2\\ell m = 144$).\n2) Toma matrices $H_X = [A \\mid B]$ y $H_Z = [B^T \\mid A^T]$. Como $A$ y $B$ conmutan entre sí por ser polinomios en $(x, y)$, **¡siempre se cumple $H_X H_Z^T = A B + B A = 2AB \\equiv 0 \\pmod 2$!**.\n3) Gracias a su conectividad torcida (dos aristas no locales además de rejilla 2D), logra $k=12, d=12$ con peso de chequeo 6!",
                    en="How do **Bivariate Bicycle qLDPC** codes guarantee $H_X H_Z^T \\equiv 0 \\pmod 2$ automatically with sparse weight-6 checks?\n1) Define commuting circulant polynomial matrices $A, B$ over $\\mathbb{F}_2[x, y]/(x^\\ell-1, y^m-1)$ ($n = 2\\ell m$; $\\ell=12, m=6 \\implies n=144$).\n2) Set $H_X = [A \\mid B]$ and $H_Z = [B^T \\mid A^T]$.\n3) Because polynomials commute ($AB = BA$), $H_X H_Z^T = AB + BA \\equiv 0 \\pmod 2$ holds identically!",
                ),
                equations=[
                    r"H_X = \begin{bmatrix} A & B \end{bmatrix},\; H_Z = \begin{bmatrix} B^T & A^T \end{bmatrix} \implies H_X H_Z^T = A B + B A \equiv 0 \pmod 2",
                ],
                code_example=(
                    "import numpy as np\n\n"
                    "# Demonstrate tiny Commuting Circulant CSS Construction (like Bivariate Bicycle qLDPC)\n"
                    "m = 7\n"
                    "S = np.roll(np.eye(m, dtype=int), 1, axis=1)  # cyclic shift matrix\n"
                    "A = (np.eye(m, dtype=int) + S + np.linalg.matrix_power(S, 3)) % 2\n"
                    "B = (np.eye(m, dtype=int) + np.linalg.matrix_power(S, 2) + np.linalg.matrix_power(S, 4)) % 2\n"
                    "Hx = np.hstack([A, B])\n"
                    "Hz = np.hstack([B.T, A.T])\n"
                    "print('Shape:', Hx.shape, 'Check weights:', Hx.sum(axis=1).tolist())\n"
                    "print('CSS Hx @ Hz.T mod 2 == 0?:', np.all((Hx @ Hz.T) % 2 == 0))\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Trade-offs de Frontera: Conectividad No Local en qLDPC y Sesgo Bosónico",
                    en="4. Frontier Engineering Trade-offs: Non-Local Routing, BP+OSD & Bosonic Bias",
                ),
                body=BiText(
                    es="* **El precio de qLDPC**: mientras el Surface Code vive cómodo en un plano 2D de vecinos cercanos, el Gross Code exige grado 6 con dos puentes largos (*biplanar / coupler bridges* en chips superconductores Nighthawk/Kookaburra, o pinzas móviles en átomos neutros). Además los síndromes no siempre forman pares simples para MWPM: requieren **BP+OSD** (*Belief Propagation + Ordered Statistics Decoding*) o decodificadores neuronales.\n* **Códigos Bosónicos + QEC Exterior**: un qubit *Cat* (AWS Ocelot, Alice & Bob) puede suprimir errores bit-flip ($p_X \\ll 10^{-5}$) exponencialmente con el número medio de fotones $|\\alpha|^2$, dejando únicamente errores phase-flip ($Z$) —lo que permite reemplazar un parche 2D de Surface Code por un **código de repetición 1D** barato para corregir solo $Z$!",
                    en="* **qLDPC physical cost**: non-local degree-6 parity checks require multi-layer superconducting couplers or neutral-atom shuttling, and decoding shifts from MWPM to **BP+OSD** or neural networks (AlphaQubit).\n* **Biased-noise Cat Qubits**: stabilizing coherent $|+\\alpha\\rangle / |-\\alpha\\rangle$ cat states exponentially suppresses $X$ flips with mean photon number $|\\alpha|^2$, leaving mostly $Z$ errors fixable by a tiny **1D repetition code**!",
                ),
                checkpoint=QuizQuestion(
                    id="chk-cat-bias",
                    prompt=BiText(
                        es="Si un qubit bosónico Cat reduce sus bit-flips (X) en 10,000× frente a sus phase-flips (Z) (ruido altamente sesgado), ¿qué simplificación arquitectónica permite?",
                        en="When a bosonic Cat qubit suppresses bit-flips (X) 10,000× below phase-flips (Z) (strongly biased noise), what outer code simplification becomes possible?",
                    ),
                    options=[
                        BiText(es="Prescinde de medir síndromes o ejecutar decodificadores reales", en="Skips parity syndrome measurements and decoders entirely"),
                        BiText(es="Convierte automáticamente el oscilador en una puerta óptica lineal", en="Converts the microwave cavity into linear room-temp optics"),
                        BiText(es="Basta un código de repetición 1D para Z en lugar de rejilla 2D", en="A light 1D Z-repetition code suffices instead of full 2D grids"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Es la apuesta exacta de AWS Ocelot y Alice & Bob: corregir hardware-nativo los errores X por disipación bosónica y usar solo repetición 1D contra fase Z.",
                        en="AWS Ocelot and Alice & Bob exploit this noise bias: cat stabilization kills X errors in hardware while a compact 1D code handles Z phase-flips.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-qldpc-decoder",
                prompt=BiText(
                    es="¿Por qué el decodificador MWPM estándar no funciona directamente sobre códigos qLDPC generales (como Bivariate Bicycle [[144,12,12]])?",
                    en="Why cannot standard graph-matching MWPM directly decode general qLDPC codes like [[144,12,12]]?",
                ),
                options=[
                    BiText(es="Porque un fallo dispara >2 síndromes (hipergrafo), necesitando BP+OSD", en="Because faults light >2 checks (hypergraph), needing BP+OSD"),
                    BiText(es="Porque los códigos qLDPC omiten por completo extraer síndromes Z", en="Because qLDPC constructions omit measuring Z parity checks"),
                    BiText(es="Porque BP+OSD únicamente decodifica bloques de distancia máxima 1", en="Because BP+OSD algorithms operate solely on distance-1 blocks"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="En Surface Code cada qubit de datos interior toca exactamente 2 plaquetas Z y 2 plaquetas X (grafo simple). En qLDPC generales cada columna toca w≥3 chequeos (hipergrafo).",
                    en="In Surface Code each data qubit triggers ≤2 checks per type (matching graph). General qLDPC codes trigger ≥3 checks per qubit (requiring BP+OSD).",
                ),
            ),
            QuizQuestion(
                id="q4-magic-cultivation",
                prompt=BiText(
                    es="¿Qué impacto concreto tuvo la técnica 'Magic State Cultivation' frente a las fábricas tradicionales 15-a-1 de destilación de estados |T⟩?",
                    en="What concrete engineering breakthrough did 'Magic State Cultivation' achieve compared to legacy 15-to-1 |T⟩ factories?",
                ),
                options=[
                    BiText(es="Refuta el Teorema Eastin–Knill haciendo T transversal sin estados |T⟩", en="Refutes Eastin–Knill, running transversal T gates without |T⟩ states"),
                    BiText(es="Cultiva |T⟩ a ~10⁻⁹ con un orden de magnitud menos qubits/ciclos", en="Grows |T⟩ at ~10⁻⁹ error with ~10× smaller spacetime footprint"),
                    BiText(es="Elimina todas las compuertas Clifford usando mediciones de base Y", en="Removes Clifford gates completely via continuous Y-basis projections"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="Gidney et al. (2024/2025) combinaron inyección en código color pequeño, post-selección temprana y crecimiento gradual, reduciendo drásticamente el footprint de puertas no-Clifford.",
                    en="Growing a small post-selected color-code patch carefully cuts the massive spatial footprint of non-Clifford factories by ~10×.",
                ),
            ),
            QuizQuestion(
                id="q5-alphaqubit",
                prompt=BiText(
                    es="¿Qué ventaja persiguen los decodificadores basados en transformadores/redes neuronales (como AlphaQubit) frente a MWPM analítico en chips físicos reales?",
                    en="What advantage do neural/transformer syndrome decoders (like AlphaQubit) target over analytical MWPM on real hardware?",
                ),
                options=[
                    BiText(es="Permiten apagar la refrigeración criogénica por debajo de 10 Kelvin", en="Allow disabling dilution cryogenics above 10 Kelvin safely"),
                    BiText(es="Duplican la distancia geométrica d sin agregar qubits físicos", en="Double geometric code distance d without adding physical qubits"),
                    BiText(es="Aprenden correlaciones complejas (leakage, crosstalk, soft readout)", en="Learn correlated device noise (leakage, crosstalk, soft readout)"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="Pueden ingerir incluso señales analógicas I/Q de lectura antes de binarizar (soft readout) y adaptar pesos de error a los defectos particulares del procesador.",
                    en="They ingest analog soft-readout features and correlate Y/crosstalk/leakage patterns better than simplified independent-noise graphs.",
                ),
            ),
        ],
    },
    # =========================================================================
    # SPEC 4 — QUANTUM SOFTWARE, COMPILATION & MITIGATION
    # =========================================================================
    "sw-compilation-routing": {
        "section1_checkpoint": QuizQuestion(
            id="chk-sw-heavyhex",
            prompt=BiText(
                es="Comprueba antes de seguir: una cadena de 4 qubits lineales q0—q1—q2—q3 necesita aplicar CX(q0, q3). ¿Cuántas puertas SWAP como mínimo necesita insertar el compilador para acercar q0 a q3?",
                en="Quick Check: on a 4-qubit line q0—q1—q2—q3, we want CX(q0, q3). How many SWAP gates minimum must the router insert to make q0 and q3 adjacent?",
            ),
            options=[
                BiText(es="0 SWAPs porque CX actúa a distancia automáticamente", en="0 SWAPs since CX couples non-adjacent nodes natively"),
                BiText(es="2 SWAPs mínimo (= 6 CNOTs extra para acercarlos)", en="2 SWAPs minimum (= 6 extra CNOTs to bring adjacent)"),
                BiText(es="10 SWAPs obligatorios para estabilizar fases locales", en="10 SWAPs needed to preserve relative frame phases"),
            ],
            correct_index=1,
            explanation=BiText(
                es="La distancia de grafo entre q0 y q3 es 3 aristas, así que hacen falta d−1 = 2 SWAPs para poner un extremo junto al otro. Cada SWAP cuesta 3 CNOTs.",
                en="Graph distance is 3 hops, requiring 3−1 = 2 SWAPs (3 CNOTs each) to bring operands onto an adjacent edge.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Práctico: Optimización de Circuitos y Routing en Topología Lineal vía Transpiler Qiskit 2.x",
                    en="3. Worked Walkthrough: Layout Selection & SABRE SWAP Cost on a 5-Qubit Line",
                ),
                body=BiText(
                    es="Comprobemos directamente en Qiskit 2.x cuánta diferencia produce elegir un buen *Layout* (mapeo lógico→físico) + *Routing* en un chip lineal `0-1-2-3-4` (`CouplingMap.from_line(5)`):\n* Preparamos una estrella `CX(0,1); CX(0,2); CX(0,3); CX(0,4)`.\n* Con `optimization_level=0` (mapeo ingenuo `q0` en un extremo `0`), ¡el compilador inserta SWAPs costosos!\n* Con `optimization_level=3` (**SABRE** inteligente), coloca el nodo central `q0` en la mitad de la línea (`físico 2`), recortando drásticamente el número de `cx` y la profundidad.",
                    en="Verify in Qiskit 2.x how initial layout + SABRE routing impact a 5-qubit linear chip `0-1-2-3-4` (`CouplingMap.from_line(5)`):\n* Prepare a star circuit `CX(0,1); CX(0,2); CX(0,3); CX(0,4)`.\n* At `optimization_level=0` (trivial endpoint layout), extra SWAPs inflate CNOT count!\n* At `optimization_level=3` (SABRE bidirectional routing), `q0` shifts inward toward the center, minimizing CNOTs and depth.",
                ),
                equations=[
                    r"\text{CX}_{\text{físicos}} = \text{CX}_{\text{lógicos}} + 3 \cdot N_{\text{SWAP}} - \text{cancelaciones}",
                ],
                code_example=(
                    "from qiskit import QuantumCircuit, transpile\n"
                    "from qiskit.transpiler import CouplingMap\n\n"
                    "cmap = CouplingMap.from_line(5)\n"
                    "qc = QuantumCircuit(5)\n"
                    "qc.h(0)\n"
                    "for t in [1, 2, 3, 4]:\n"
                    "    qc.cx(0, t)\n\n"
                    "t0 = transpile(qc, coupling_map=cmap, basis_gates=['rz', 'sx', 'x', 'cx'], optimization_level=0, seed_transpiler=42)\n"
                    "t3 = transpile(qc, coupling_map=cmap, basis_gates=['rz', 'sx', 'x', 'cx'], optimization_level=3, seed_transpiler=42)\n"
                    "print('Level 0 cx count:', t0.count_ops().get('cx', 0), 'depth:', t0.depth())\n"
                    "print('Level 3 cx count:', t3.count_ops().get('cx', 0), 'depth:', t3.depth())\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Descomposición de Cartan (KAK), Optimización de Puertas T y Trampas de Compilador",
                    en="4. KAK Cartan Synthesis, T-Count Compilers & Common Transpiler Traps",
                ),
                body=BiText(
                    es="* **¡No uses siempre el número mínimo de CNOTs si las puertas de 1Q se disparan, o viceversa!**: por el teorema **KAK (Cartan decomposition)**, cualquier puerta unitaria arbitraria de 2 qubits en $SU(4)$ se descompone con **a lo sumo 3 CNOTs** y rotaciones locales (y un `Controlled-Ry` requiere solo 2 CNOTs).\n* **Errores de compilación sin determinismo**: SABRE usa heurísticas aleatorias para romper empates; si comparas experimentos científicos o tests unitarios, pasa siempre `seed_transpiler=42`!\n* **Compilación por dirección**: en algunos chips antiguos `CX(a,b)` solo es nativo en una dirección; para invertirlo el compilador envuelve los dos qubits con 4 `H` (`(H⊗H) CX(b,a) (H⊗H) = CX(a,b)`).",
                    en="* **KAK 2-qubit universality**: by Cartan's KAK decomposition, ANY arbitrary $4\\times 4$ 2-qubit unitary in $SU(4)$ needs **at most 3 CNOTs** plus single-qubit rotations!\n* **Non-deterministic SABRE routing**: SABRE breaks ties pseudo-randomly; always fix `seed_transpiler=...` in reproducible benchmarks.\n* **Directional CNOT flip**: `(H⊗H)·CX(b, a)·(H⊗H) = CX(a, b)` reverses control and target purely with 1Q Hadamards.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-kak-3cnots",
                    prompt=BiText(
                        es="Por la descomposición Cartan/KAK en SU(4), ¿cuántas puertas CNOT como MÁXIMO bastan para sintetizar CUALQUIER compuerta unitaria arbitraria de 2 qubits?",
                        en="By Cartan's KAK theorem on SU(4), at most how many CNOT gates are required to synthesize ANY arbitrary 2-qubit unitary gate?",
                    ),
                    options=[
                        BiText(es="1 CNOT basta en todo elemento continuo de SU(4)", en="1 CNOT suffices for every arbitrary element in SU(4)"),
                        BiText(es="16 CNOTs proporcionales a la dimensión matricial 4×4", en="16 CNOTs matching the 4×4 complex matrix dimensions"),
                        BiText(es="3 CNOTs más rotaciones locales arbitrarias de 1 qubit", en="3 CNOTs alongside arbitrary local 1-qubit rotations"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Cualquier elemento de SU(4) requiere ≤ 3 CNOTs (precisamente la puerta SWAP satura esa cota máxima de 3 CNOTs).",
                        en="Every 2-qubit unitary takes ≤ 3 CNOTs plus local 1Q rotations (SWAP itself saturates the 3-CNOT bound).",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-solovay-kitaev",
                prompt=BiText(
                    es="¿Qué afirma el Teorema de Solovay–Kitaev sobre un conjunto universal finito de puertas como {H, S, T, CNOT}?",
                    en="What does the Solovay–Kitaev Theorem guarantee for a finite universal gate set like {H, S, T, CNOT}?",
                ),
                options=[
                    BiText(es="Aproxima cualquier unitaria a error ε en longitud polilogarítmica O(logᶜ(1/ε))", en="Approximates any continuous unitary within ε in polylog length O(logᶜ(1/ε))"),
                    BiText(es="Funciona únicamente para ángulos exactos múltiplos de π/2 dentro del grupo Clifford", en="Applies strictly to orthogonal rotation angles calibrated to multiples of π/2"),
                    BiText(es="Exige secuencias exponenciales de longitud O(2^{1/ε}) puertas discretas", en="Requires exponentially scaling circuit depths of length O(2^{1/ε}) elementary gates"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Solovay–Kitaev garantiza O(logᶜ(1/ε)) para SU(d) general, mientras algoritmos exactos en rotaciones Z de 1 qubit como Ross–Selinger (Gridsynth) alcanzan el óptimo O(log(1/ε)) en T-count.",
                    en="Solovay–Kitaev gives O(logᶜ(1/ε)) for general SU(d), while Ross–Selinger's Gridsynth achieves information-theoretically optimal O(log(1/ε)) T-count for single-qubit Z rotations.",
                ),
            ),
            QuizQuestion(
                id="q4-reverse-cx",
                prompt=BiText(
                    es="¿Qué identidad de puertas invierte exactamente el qubit de control y el qubit objetivo de una CNOT: CX(a, b) = ...?",
                    en="Which identity swaps the control and target roles of a CNOT gate: CX(a, b) = ...?",
                ),
                options=[
                    BiText(es="(X ⊗ X) · CX(b, a) invirtiendo ambos estados computacionales en Z", en="(X ⊗ X) · CX(b, a) flipping computational basis states directly"),
                    BiText(es="(H ⊗ H) · CX(b, a) · (H ⊗ H) conjugando en base X", en="(H ⊗ H) · CX(b, a) · (H ⊗ H) via X-basis conjugation"),
                    BiText(es="(S ⊗ I) · CX(b, a) · (S† ⊗ I) rotando fases Y", en="(S ⊗ I) · CX(b, a) · (S† ⊗ I) rotating Y phase"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="Como HXH=Z y HZH=X, encerrar CX(b,a) entre 4 Hadamards transforma la propagación del bit de control/objetivo exactamente en CX(a,b).",
                    en="Sandwiching CX(b, a) with 4 Hadamards converts Z-phase kickback on b into an X flip on a—identical to CX(a, b).",
                ),
            ),
            QuizQuestion(
                id="q5-qir-purpose",
                prompt=BiText(
                    es="¿Cuál es el propósito de QIR (Quantum Intermediate Representation, basado en LLVM) en la arquitectura de software cuántico moderno?",
                    en="What is the role of QIR (Quantum Intermediate Representation, built on LLVM) in modern software stacks?",
                ),
                options=[
                    BiText(es="Reemplazar la visualización Bloch por registros textuales planos en formato JSON", en="Replace 3D Bloch spheres entirely with plain JSON state dumps"),
                    BiText(es="Calcular autovalores químicos exactamente sin matrices Hamiltonianas", en="Diagonalize molecular Hamiltonians bypassing matrix algebra natively"),
                    BiText(es="Unificar IR híbrido clásico/cuántico sobre LLVM entre frontends y QPUs", en="Unify classical/quantum IR over LLVM across frontends and QPU targets"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="QIR hereda optimizaciones clásicas maduras de LLVM (eliminación de código muerto, desenrollado de bucles) para circuitos híbridos con feedback clásico.",
                    en="Built on LLVM, QIR unifies classical real-time control flow and quantum operations across compilers and vendors.",
                ),
            ),
        ],
    },
    "sw-mitigation-hpc": {
        "section1_checkpoint": QuizQuestion(
            id="chk-zne-lambda",
            prompt=BiText(
                es="Comprueba antes de seguir: en ZNE por plegado unitario local (gate folding), si sustituyes cada CNOT por CNOT · CNOT† · CNOT (= CNOT · CNOT · CNOT), ¿qué factor de escala de ruido aproximado λ estás induciendo y cuál es el circuito lógico ideal?",
                en="Quick Check: in ZNE local gate folding, replacing each CNOT with CNOT · CNOT† · CNOT (= 3 CNOTs) produces what effective noise scale λ and what ideal unitary?",
            ),
            options=[
                BiText(es="Factor λ = 1/3 reduciendo proporcionalmente las puertas físicas reales del chip", en="Noise scale λ = 1/3 cutting physical error rate across qubits"),
                BiText(es="Factor de ruido λ = 3 manteniendo exactamente el mismo circuito ideal", en="Noise factor λ = 3 while keeping the exact same ideal unitary"),
                BiText(es="Cambia el estado lógico final hacia |00⟩ por triple reflexión X", en="Steers the logical output state onto |00⟩ by triple reflection"),
            ],
            correct_index=1,
            explanation=BiText(
                es="Al añadir pares G†·G = I (para CNOT, G† = G), la matemática ideal no cambia, pero el ruido 2Q se multiplica ~3×; midiendo en λ=1, 3, 5 extrapolamos a λ=0.",
                en="Inserting cancelling G†G pairs leaves ideal logic intact while tripling 2Q noise, giving points λ=1, 3, 5 to extrapolate back to λ=0.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico y Código: ZNE Real con Plegado λ=1, 3 y Extrapolación de Richardson en Aer",
                    en="3. Worked Numerical Example: Real Gate-Folded ZNE (λ=1, 3) on Qiskit Aer",
                ),
                body=BiText(
                    es="Ejecutemos ZNE real midiendo $\\langle Z_0 Z_1 \\rangle$ sobre un par de Bell bajo ruido depolarizante:\n1) Idealmente $\\langle Z_0 Z_1 \\rangle_{\\text{exact}} = +1.0$.\n2) A factor de ruido normal $\\lambda = 1$ (1 `cx` ruidosa): medimos por ejemplo $E(1) \\approx 0.94$.\n3) Al plegar `cx -> cx; cx; cx` ($\\lambda = 3$): el ruido casi se triplica, cayendo a $E(3) \\approx 0.83$.\n4) **Extrapolación lineal de Richardson** al límite cero ruido: $E_{\\text{ZNE}}(0) = \\frac{3 E(1) - 1 E(3)}{3 - 1} = \\frac{3(0.94) - 0.83}{2} = 0.995 \\approx 1.00$ ✓!",
                    en="Run real gate-folded ZNE estimating $\\langle Z_0 Z_1 \\rangle$ on a noisy Bell circuit:\n1) Exact value: $+1.0$.\n2) At noise factor $\\lambda=1$: $E(1) \\approx 0.94$.\n3) At folded $\\lambda=3$ (`cx; cx; cx`): $E(3) \\approx 0.83$.\n4) **Linear Richardson extrapolation** to zero noise: $E_{\\text{ZNE}}(0) = \\frac{3 E(1) - E(3)}{2} \\approx 0.995$!",
                ),
                equations=[
                    r"E_{\text{Richardson}}(\lambda=0) = \frac{\lambda_2 E(\lambda_1) - \lambda_1 E(\lambda_2)}{\lambda_2 - \lambda_1} = \frac{3 E(1) - E(3)}{2}",
                ],
                code_example=(
                    "from qiskit import QuantumCircuit, transpile\n"
                    "from qiskit_aer import AerSimulator\n"
                    "from qiskit_aer.noise import NoiseModel, depolarizing_error\n"
                    "from qiskit.quantum_info import DensityMatrix, SparsePauliOp\n\n"
                    "nm = NoiseModel()\n"
                    "nm.add_all_qubit_quantum_error(depolarizing_error(0.06, 2), ['cx'])\n"
                    "sim = AerSimulator(method='density_matrix', noise_model=nm)\n"
                    "obs = SparsePauliOp('ZZ')\n\n"
                    "def run_folded(lam):\n"
                    "    qc = QuantumCircuit(2); qc.h(0)\n"
                    "    for _ in range(lam):\n"
                    "        qc.cx(0, 1)\n"
                    "    qc.save_density_matrix()\n"
                    "    dm = DensityMatrix(sim.run(qc).result().data(0)['density_matrix'])\n"
                    "    return float(dm.expectation_value(obs).real)\n\n"
                    "e1, e3 = run_folded(1), run_folded(3)\n"
                    "e_zne = (3.0 * e1 - e3) / 2.0\n"
                    "print(f'Raw (lam=1)={e1:.4f}, Folded (lam=3)={e3:.4f}, ZNE(lam=0)={e_zne:.4f} (ideal=1.0)')\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Trampas en Mitigación: Por Qué ZNE Falla con Extrapolación Lineal Profunda y el Sesgo vs. Varianza",
                    en="4. Mitigation Pitfalls: Exponential Decay Curves & the Bias–Variance Trade-off",
                ),
                body=BiText(
                    es="* **La extrapolación lineal subestima cuando el ruido ya saturó**: en realidad $\\langle O(\\lambda)\\rangle$ decae aproximadamente como una **exponencial** $A e^{-c\\lambda}$ hacia 0 (no en línea recta). Si $E(1) = 0.2$ (ruido alto), una recta $E(\\lambda)$ puede extrapolar incluso a valores absurdos $> 1.0$ fuera del rango físico; por eso se usa **ajuste exponencial** cuando $\\lambda$ es grande.\n* **Mitigación aumenta las barras de error (varianza)**: multiplicar por $3/2$ en ZNE (o muestrear coeficientes negativos $\\eta_i$ en PEC con $\\gamma > 1$) **reduce el sesgo sistemático pero multiplica la varianza** por $\\gamma^2$. Necesitas invertir $\\gamma^2$ veces más *shots* en la QPU!\n* **ZNE estima promedios, NO corrige bitstrings individuales**: sirve para $\\langle H\\rangle$, no para factorizar un entero con Shor.",
                    en="* **Linear extrapolation breaks at high noise**: observables typically decay exponentially $A e^{-c\\lambda}$ toward zero; linear fits can overshoot `[-1, +1]` bounds when raw expectations are heavily damped.\n* **Mitigation amplifies shot variance**: PEC quasi-probability sampling pays variance factor $\\gamma^2 = (\\sum |\\eta_i|)^2$, requiring $\\gamma^2\\times$ more shots.\n* **Expectation values only**: QEM recovers $\\langle O\\rangle$, it does NOT yield clean fault-free bitstrings for Shor.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-mitigation-shots",
                    prompt=BiText(
                        es="Aumentas la profundidad de un circuito para PEC y su factor de sobrecarga sube a γ = 4.0. ¿Aproximadamente cuántas veces MÁS shots necesita el procesador para mantener la misma precisión estadística?",
                        en="Doubling circuit size pushes your PEC overhead factor to γ = 4.0. Roughly how many MORE measurement shots are required to retain the same statistical precision?",
                    ),
                    options=[
                        BiText(es="4× más shots escalando linealmente con el factor γ", en="4× more shots scaling linearly with the gamma factor"),
                        BiText(es="Los mismos shots porque el estimador PEC no tiene sesgo", en="The same shot count because PEC estimators are unbiased"),
                        BiText(es="16× más shots porque la varianza escala como γ² = 16", en="16× more shots because estimator variance grows as γ² = 16"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="La varianza de Monte Carlo crece con la norma L1 al cuadrado γ² = (∑|η_i|)² = 16, obligando a tomar ~γ² veces más muestras.",
                        en="Quasi-probability estimator variance inflates by γ² = 16, requiring 16× more shots for the same error bar.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-m3-readout",
                prompt=BiText(
                    es="¿Qué problema específico resuelve el algoritmo M3 (Matrix-free Measurement Mitigation) en comparación con invertir la matriz completa de confusión 2ⁿ × 2ⁿ?",
                    en="What scaling obstacle does M3 (Matrix-free Measurement Mitigation) solve compared to inverting a full 2ⁿ × 2ⁿ readout confusion matrix?",
                ),
                options=[
                    BiText(es="Resuelve únicamente en el subespacio de bitstrings observados", en="Operates strictly on the subspace of observed shot bitstrings"),
                    BiText(es="Corrige automáticamente relajación física T2 durante puertas 2Q", en="Automatically cancels physical T2 dephasing across 2Q gates"),
                    BiText(es="Reemplaza todas las puertas CNOT por SWAP reduciendo errores", en="Replaces CNOT couplings with SWAPs minimizing circuit noise"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="A partir de ~20 qubits una matriz 2ⁿ×2ⁿ ya no cabe en memoria; M3 restringe el sistema lineal al subespacio observado en los shots.",
                    en="Past ~20 qubits a 2ⁿ×2ⁿ calibration matrix explodes; M3 solves the readout system cleanly inside the sampled bitstring subspace.",
                ),
            ),
            QuizQuestion(
                id="q4-dynamical-decoupling",
                prompt=BiText(
                    es="¿Qué técnica simple inserta secuencias simétricas de pulsos X/Y (ej. XY4) durante los tiempos muertos (idle) de qubits que esperan que otros terminen su puerta?",
                    en="Which low-overhead error suppression technique inserts symmetric X/Y pulse sequences (e.g., XY4) onto idle qubits waiting during parallel layers?",
                ),
                options=[
                    BiText(es="Codificación Superdensa de 2 bits clásicos por pulso de control", en="Superdense Coding packing 2 classical control bits per pulse"),
                    BiText(es="Dynamical Decoupling (DD) cancelando deriva Z/ZZ sin shots extra", en="Dynamical Decoupling (DD) refocussing Z/ZZ drift at zero extra shots"),
                    BiText(es="Transformada Cuántica de Fourier inversa tras cada compuerta Z", en="Inverse Quantum Fourier Transform inserted between slow Z gates"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="DD aplica inversiones rápidas tipo eco de espín (X–I–X o XY4) en tiempos inactivos para promediar a cero las interacciones Z parásitas con vecinos/entorno.",
                    en="Dynamical Decoupling inserts balanced spin-echo X/Y pulses during idle gaps to refocus low-frequency Z/ZZ crosstalk with zero extra sampling overhead.",
                ),
            ),
            QuizQuestion(
                id="q5-hpc-quantum",
                prompt=BiText(
                    es="En un flujo moderno HPC-Quantum ('Quantum-Centric Supercomputing'), ¿qué tarea pesada ejecutan idealmente las GPUs clásicas conectadas por baja latencia a la QPU?",
                    en="In a modern HPC-Quantum supercomputing loop, which critical workloads run on tightly coupled GPUs alongside the QPU?",
                ),
                options=[
                    BiText(es="Decodificación QEC, recuperación de simetrías SQD y mitigación", en="Real-time QEC decoding, SQD symmetry recovery & noise mitigation"),
                    BiText(es="Sustituir haces láser por cables USB síncronos en vacío", en="Replacing stabilized laser beams with synchronous USB cables"),
                    BiText(es="Dibujar esferas de Bloch manuales para circuitos de >100 qubits", en="Manually plotting Bloch arrows on >100-qubit circuits"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Las QPUs aportan muestreo de estados cuánticos fuertemente correlacionados mientras los supercomputadores GPU limpian ruido, decodifican síndromes y resuelven subespacios exactos.",
                    en="QPUs sample classically hard distributions while coupled GPUs decode syndromes, recover symmetries, and diagonalize subspaces (SQD).",
                ),
            ),
        ],
    },
}
