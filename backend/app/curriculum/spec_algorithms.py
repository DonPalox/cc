"""Specialization 1: Quantum Algorithms & Complexity."""

from app.curriculum.schema import (
    BiText,
    DerivationStep,
    FormalDerivation,
    LabMission,
    LabPreset,
    Lesson,
    LessonSection,
    NumericQuestion,
    NumericVariant,
    QuizQuestion,
    Reference,
    Track,
    WorkedExample,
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
                        es=(
                            "Todo algoritmo cuántico de consulta (*query model*) parte de una caja negra reversible $U_f$ que implementa una función booleana $f: \\{0,1\\}^n \\to \\{0,1\\}$ sin destruir la unitariedad. Como una compuerta clásica arbitraria $x \\mapsto f(x)$ no es inyectiva, resulta imposible representarla directamente como operador unitario sobre $n$ qubits. La solución estándar de computación reversible (Bennett) introduce un qubit auxiliar $y \\in \\{0,1\\}$ y define el **oráculo estándar (XOR)**: $U_f |x\\rangle |y\\rangle = |x\\rangle |y \\oplus f(x)\\rangle$, que satisface $U_f^2 = I$ y $U_f^\\dagger = U_f$. Cuando el circuito interno de $f$ requiere bits de trabajo intermedios $|0^w\\rangle$, estos deben descomputarse (*uncomputation*) antes de continuar: de lo contrario, el registro de entrada quedaría entrelazado con basura cuántica (*garbage*), reduciendo el estado efectivo a una mezcla incoherente e impidiendo cualquier interferencia constructiva posterior.\n\n"
                            "Si preparamos únicamente $|x\\rangle|0\\rangle$ y aplicamos $H^{\\otimes n}$ seguido de $U_f$, obtenemos la superposición $\\frac{1}{\\sqrt{2^n}}\\sum_x |x\\rangle|f(x)\\rangle$. Un mito extendido del llamado *paralelismo cuántico* afirma que esta única llamada permite leer simultáneamente las $2^n$ evaluaciones de $f$. En realidad, medir ambos registros proyecta aleatoriamente el sistema sobre un único par clásico $(x_0, f(x_0))$, aportando exactamente la misma información que una evaluación aleatoria clásica. Para extraer propiedades **globales** de $f$ debemos convertir los valores booleanos en amplitudes interferentes sin revelar ningún $x$ individual.\n\n"
                            "Esto se logra preparando la ancilla en el autoestado $|\\text{--}\\rangle \\equiv |-\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle - |1\\rangle)$ del operador $X$. Como $X|0\\rangle = |1\\rangle$ y $X|1\\rangle = |0\\rangle$, se cumple $X|-\\rangle = -|-\\rangle$, y en general $X^{f(x)}|-\\rangle = (-1)^{f(x)}|-\\rangle$. Por linealidad, al actuar $U_f$ sobre cualquier superposición obtenemos el **Phase Kickback** exacto:\n"
                            "$$U_f\\left(\\sum_{x \\in \\{0,1\\}^n} \\alpha_x |x\\rangle \\otimes |-\\rangle\\right) = \\left(\\sum_{x \\in \\{0,1\\}^n} (-1)^{f(x)} \\alpha_x |x\\rangle\\right) \\otimes |-\\rangle.$$\n"
                            "Observa dos consecuencias fundamentales: primero, la ancilla factoriza intacta como producto tensorial $|-\\rangle$ sin entrelazarse con el registro de consulta; segundo, el oráculo $U_f$ actúa sobre $|x\\rangle$ de manera idéntica al **oráculo de fase** diagonal $Z_f|x\\rangle = (-1)^{f(x)}|x\\rangle$.\n\n"
                            "Finalmente, para traducir este patrón global de signos en una distribución medible en la base computacional $Z$, aplicamos la transformada de **Walsh–Hadamard** $H^{\\otimes n}$. Partiendo de $H|b\\rangle = \\frac{1}{\\sqrt{2}}\\sum_{z\\in\\{0,1\\}} (-1)^{b\\cdot z}|z\\rangle$ y tomando el producto tensorial sobre $n$ qubits obtenemos:\n"
                            "$$H^{\\otimes n}|x\\rangle = \\frac{1}{\\sqrt{2^n}} \\sum_{z \\in \\{0,1\\}^n} (-1)^{x \\cdot z}|z\\rangle, \\qquad x \\cdot z = \\bigoplus_{i=0}^{n-1} x_i z_i = \\sum_{i=0}^{n-1} x_i z_i \\bmod 2.$$\n"
                            "Desde la perspectiva del análisis armónico discreto, $H^{\\otimes n}$ es exactamente la **transformada de Fourier sobre el grupo abeliano binario** $(\\mathbb{Z}_2^n, \\oplus)$, cuyos caracteres irreducibles son $\\chi_z(x) = (-1)^{x\\cdot z}$. La identidad de ortogonalidad $\\frac{1}{2^n}\\sum_{x \\in \\{0,1\\}^n} (-1)^{x\\cdot (y \\oplus z)} = \\delta_{y,z}$ constituye el motor matemático común de Deutsch–Jozsa, Bernstein–Vazirani y Simon."
                        ),
                        en=(
                            "Every query-model quantum algorithm begins with a reversible black-box unitary $U_f$ evaluating a boolean function $f: \\{0,1\\}^n \\to \\{0,1\\}$ without violating unitarity. Because an arbitrary classical map $x \\mapsto f(x)$ is generally non-injective, it cannot act directly as a unitary operator on $n$ qubits. Bennett's standard reversible construction introduces a target ancilla qubit $y \\in \\{0,1\\}$ and defines the **standard XOR oracle** $U_f |x\\rangle |y\\rangle = |x\\rangle |y \\oplus f(x)\\rangle$, which satisfies $U_f^2 = I$ and $U_f^\\dagger = U_f$. Whenever implementing $f$ internally requires temporary scratch ancillas $|0^w\\rangle$, those workspace qubits must be uncomputed back to $|0^w\\rangle$ before returning control; leaving garbage qubits entangled with the query register collapses the reduced density matrix into an incoherent mixture and destroys any downstream quantum interference.\n\n"
                            "If we prepare only $|x\\rangle|0\\rangle$, apply $H^{\\otimes n}$, and query $U_f$, we obtain the entangled superposition $\\frac{1}{\\sqrt{2^n}}\\sum_x |x\\rangle|f(x)\\rangle$. A widespread misconception known as the *quantum parallelism myth* claims this single call lets us read all $2^n$ values simultaneously. In reality, measuring both registers in the computational basis projects the state randomly onto one single classical pair $(x_0, f(x_0))$, delivering no more information than evaluating $f$ on one random classical input. Extracting **global** properties of $f$ requires converting boolean outputs into interfering relative phases without revealing any individual $x$.\n\n"
                            "We accomplish this by initializing the target ancilla in the $(-1)$-eigenstate of $X$, namely $|-\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle - |1\\rangle)$. Because $X|0\\rangle = |1\\rangle$ and $X|1\\rangle = |0\\rangle$, we have $X|-\\rangle = -|-\\rangle$, and hence $X^{f(x)}|-\\rangle = (-1)^{f(x)}|-\\rangle$. By linearity, acting with $U_f$ on any superposition turns into exact **Phase Kickback**:\n"
                            "$$U_f\\left(\\sum_{x \\in \\{0,1\\}^n} \\alpha_x |x\\rangle \\otimes |-\\rangle\\right) = \\left(\\sum_{x \\in \\{0,1\\}^n} (-1)^{f(x)} \\alpha_x |x\\rangle\\right) \\otimes |-\\rangle.$$\n"
                            "Two fundamental structural properties emerge: first, the ancilla factors out cleanly as a pure tensor product $|-\\rangle$ with zero entanglement to the query register; second, $U_f$ acts on $|x\\rangle$ identically to the diagonal **phase oracle** $Z_f|x\\rangle = (-1)^{f(x)}|x\\rangle$.\n\n"
                            "Finally, to translate this global sign pattern into a measurable probability distribution in the computational $Z$ basis, we apply the **Walsh–Hadamard transform** $H^{\\otimes n}$. Expanding $H|b\\rangle = \\frac{1}{\\sqrt{2}}\\sum_{z\\in\\{0,1\\}}(-1)^{b\\cdot z}|z\\rangle$ across $n$ tensor factors yields:\n"
                            "$$H^{\\otimes n}|x\\rangle = \\frac{1}{\\sqrt{2^n}} \\sum_{z \\in \\{0,1\\}^n} (-1)^{x \\cdot z}|z\\rangle, \\qquad x \\cdot z = \\bigoplus_{i=0}^{n-1} x_i z_i = \\sum_{i=0}^{n-1} x_i z_i \\bmod 2.$$\n"
                            "From discrete harmonic analysis, $H^{\\otimes n}$ is precisely the **Fourier transform over the binary abelian group** $(\\mathbb{Z}_2^n, \\oplus)$ with irreducible group characters $\\chi_z(x) = (-1)^{x\\cdot z}$. Its orthogonality relation $\\frac{1}{2^n}\\sum_{x \\in \\{0,1\\}^n} (-1)^{x\\cdot(y\\oplus z)} = \\delta_{y,z}$ forms the shared mathematical engine behind Deutsch–Jozsa, Bernstein–Vazirani, and Simon alike."
                        ),
                    ),
                    equations=[
                        r"H^{\otimes n}|x\rangle = \frac{1}{\sqrt{2^n}} \sum_{z \in \{0,1\}^n} (-1)^{x \cdot z} |z\rangle, \quad x \cdot z = \sum_{i=0}^{n-1} x_i z_i \bmod 2",
                        r"|0^n\rangle|-\rangle \xrightarrow{H^{\otimes n}\otimes I} \frac{1}{\sqrt{2^n}}\sum_x |x\rangle|-\rangle \xrightarrow{U_f} \frac{1}{\sqrt{2^n}}\sum_x (-1)^{f(x)}|x\rangle|-\rangle \xrightarrow{H^{\otimes n}} \sum_z \left[\frac{1}{2^n}\sum_x (-1)^{f(x) \oplus x\cdot z}\right]|z\rangle|-\rangle",
                    ],
                    callout=BiText(
                        es="Matiz de complejidad: construir Z_f con Phase Kickback exige que cualquier qubit temporal interno del circuito de f sea descomputado; si queda basura entrelazada, la suma de interferencia falla.",
                        en="Complexity subtlety: realizing Z_f via Phase Kickback requires uncomputing every scratch ancilla inside f; residual entanglement destroys destructive interference.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-oracle-phase-type",
                        prompt=BiText(
                            es="Para transformar un oráculo XOR U_f|x⟩|y⟩ = |x⟩|y ⊕ f(x)⟩ en un oráculo de fase (−1)^{f(x)}|x⟩, ¿en qué estado debes preparar el qubit auxiliar |y⟩ antes de llamar a U_f?",
                            en="To turn an XOR oracle U_f|x⟩|y⟩ = |x⟩|y ⊕ f(x)⟩ into a phase oracle (−1)^{f(x)}|x⟩, how must you initialize ancilla |y⟩ before calling U_f?",
                        ),
                        options=[
                            BiText(es="En |−⟩ = (|0⟩−|1⟩)/√2 para activar Phase Kickback hacia |x⟩", en="In |−⟩ = (|0⟩−|1⟩)/√2 so Phase Kickback pushes (−1)^{f(x)} onto |x⟩"),
                            BiText(es="En |0⟩ puro para leer directamente el bit clásico f(x) al medir y en base Z", en="In pure |0⟩ to read out the classical bit f(x) directly on ancilla y in Z basis"),
                            BiText(es="En |+⟩ para que toda fase relativa afecte por igual a 0 y 1", en="In |+⟩ so every bit outcome adds identical phase to 0 and 1"),
                            BiText(es="En |+i⟩ para rotar f(x) alrededor del eje Y antes de Hadamard", en="In |+i⟩ to rotate f(x) around the Y axis before applying Hadamard"),
                        ],
                        correct_index=0,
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
                        es=(
                            "En el **problema de Deutsch–Jozsa (DJ)** recibimos acceso a $f: \\{0,1\\}^n \\to \\{0,1\\}$ con la promesa estricta de que $f$ es *constante* (todas sus salidas valen 0 o todas valen 1) o *balanceada* (exactamente $2^{n-1}$ entradas devuelven 0 y $2^{n-1}$ devuelven 1). Tras preparar $|0^n\\rangle|-\\rangle$, aplicar $H^{\\otimes n} \\otimes I$, consultar $U_f$ una sola vez y aplicar $H^{\\otimes n}$ de nuevo, la amplitud proyectada sobre $|z = 0^n\\rangle$ es:\n"
                            "$$c_{0^n} = \\frac{1}{2^n} \\sum_{x \\in \\{0,1\\}^n} (-1)^{f(x) \\oplus (x \\cdot 0^n)} = \\frac{1}{2^n} \\sum_{x \\in \\{0,1\\}^n} (-1)^{f(x)}.$$\n"
                            "Si $f$ es constante, todos los sumandos valen $+1$ o todos valen $-1$, por lo que $c_{0^n} = \\pm 1$ y medir en base $Z$ arroja `0...0` con probabilidad $P(0^n) = |c_{0^n}|^2 = 1$. Si $f$ es balanceada, exactamente la mitad de los términos aportan $+1$ y la otra mitad $-1$, cancelándose a $c_{0^n} = 0$ y garantizando que **nunca** mediremos `0...0`. Un algoritmo clásico determinista (sin error) puede recibir $2^{n-1}$ respuestas idénticas en las primeras consultas sin poder descartar que el resto sean opuestas, por lo que requiere $2^{n-1}+1$ consultas en el peor caso frente a **1 sola consulta cuántica**. Conviene precisar un matiz teórico: un algoritmo clásico *probabilista* (BPP) decide DJ con error $\\le \\delta$ en $O(\\log(1/\\delta))$ muestras aleatorias, de modo que DJ separa **EQP** (cuántico exacto) de **P** determinista, pero aún no separa **BQP** de **BPP**.\n\n"
                            "El **algoritmo de Bernstein–Vazirani (BV)** da el siguiente paso al considerar una función lineal oculta $f_s(x) = s \\cdot x \\bmod 2$, parametrizada por un vector secreto $s \\in \\{0,1\\}^n$. Sustituyendo $f(x) = s\\cdot x$ en la expansión de Walsh–Hadamard tras una única llamada a $U_f$, la amplitud de cualquier estado base $|z\\rangle$ se simplifica mediante la propiedad distributiva módulo 2 $(s \\cdot x) \\oplus (z \\cdot x) = (s \\oplus z) \\cdot x$:\n"
                            "$$c_z = \\frac{1}{2^n} \\sum_{x \\in \\{0,1\\}^n} (-1)^{(s \\oplus z) \\cdot x} = \\delta_{z, s}.$$\n"
                            "Por ortogonalidad de caracteres sobre $\\mathbb{F}_2^n$, la suma completa colapsa a $1$ cuando $z = s$ y a $0$ para todo $z \\neq s$. Así, el circuito emite exactamente el estado determinista $|s\\rangle$ con **1 única consulta**, mientras que cualquier algoritmo clásico (incluso probabilista, por un argumento básico de teoría de la información donde cada respuesta booleana entrega a lo sumo 1 bit sobre los $n$ bits independientes de $s$) necesita $\\Omega(n)$ consultas. Aún más notable: Bernstein y Vazirani generalizaron este problema de forma recursiva para construir la primera separación oracular superpolinomial $n^{O(\\log n)}$ entre **BQP** y **BPP**."
                        ),
                        en=(
                            "In the **Deutsch–Jozsa (DJ) problem**, we are given oracle access to $f: \\{0,1\\}^n \\to \\{0,1\\}$ promised to be either *constant* (identical output on all $2^n$ inputs, either all $0$ or all $1$) or *balanced* (equal numbers of $0$ and $1$ outputs, exactly $2^{n-1}$ of each). Initializing $|0^n\\rangle|-\\rangle$, applying $H^{\\otimes n} \\otimes I$, querying $U_f$ once, and applying a final $H^{\\otimes n}$ layer yields the exact amplitude projected onto the all-zero state $|0^n\\rangle$:\n"
                            "$$c_{0^n} = \\frac{1}{2^n} \\sum_{x \\in \\{0,1\\}^n} (-1)^{f(x) \\oplus (x \\cdot 0^n)} = \\frac{1}{2^n} \\sum_{x \\in \\{0,1\\}^n} (-1)^{f(x)}.$$\n"
                            "If $f$ is constant, every summand equals $+1$ or every summand equals $-1$, giving $c_{0^n} = \\pm 1$ and computational Z-basis readout probability $P(0^n) = |c_{0^n}|^2 = 1$ (measuring `0...0` deterministically). If $f$ is balanced, exactly half of the $2^n$ terms contribute $+1$ and the other half contribute $-1$, canceling pairwise to $c_{0^n} = 0$ and guaranteeing a non-zero bitstring on readout. Any deterministic classical algorithm (zero error) requires $2^{n-1} + 1$ queries in the worst case because an adversary can return $2^{n-1}$ identical outputs before exposing balancedness, compared to **1 single quantum query**. Note an important complexity-theoretic nuance: a *randomized* classical algorithm (BPP) decides DJ with bounded error $\\le \\delta$ in $O(\\log(1/\\delta))$ random queries, so DJ separates **EQP** (exact quantum polynomial time) from deterministic **P** rather than **BQP** from **BPP**.\n\n"
                            "The **Bernstein–Vazirani (BV) algorithm** takes the next step by targeting a hidden linear function $f_s(x) = s \\cdot x \\bmod 2$ parameterized by a secret string $s \\in \\{0,1\\}^n$. Substituting $f(x) = s \\cdot x$ into the Walsh–Hadamard expansion after a single $U_f$ query and factoring by mod-2 distributivity $(s \\cdot x) \\oplus (z \\cdot x) = (s \\oplus z) \\cdot x$ yields the exact amplitude of every computational basis state $|z\\rangle$:\n"
                            "$$c_z = \\frac{1}{2^n} \\sum_{x \\in \\{0,1\\}^n} (-1)^{(s \\oplus z) \\cdot x} = \\delta_{z, s}.$$\n"
                            "By character orthogonality over $\\mathbb{F}_2^n$, constructive interference isolates $|s\\rangle$ with unit probability using **1 query**, whereas every classical algorithm (deterministic or randomized) requires $\\Omega(n)$ queries because each binary query returns at most 1 bit of Shannon information about the $n$ independent bits of $s$. Even more remarkably, Bernstein and Vazirani recursively composed this parity structure to construct the first superpolynomial $n^{O(\\log n)}$ oracle separation between **BQP** and **BPP**."
                        ),
                    ),
                    equations=[
                        r"P(0^n)_{\text{DJ}} = \left|\frac{1}{2^n}\sum_{x\in\{0,1\}^n} (-1)^{f(x)}\right|^2 = \begin{cases} 1 & f \text{ constante} \\ 0 & f \text{ balanceada} \end{cases}",
                        r"H^{\otimes n}\left(\frac{1}{\sqrt{2^n}}\sum_{x} (-1)^{s\cdot x}|x\rangle\right) = |s\rangle \quad \text{(Bernstein–Vazirani: 1 consulta)}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Ortogonalidad de Walsh–Hadamard, BV y Colapso de Simon",
                            en="Formal Derivation · Walsh–Hadamard Orthogonality, BV & Simon Subspace Collapse",
                        ),
                        summary=BiText(
                            es="Prueba algebraica unificada sobre 𝔽₂ⁿ que conecta el oráculo de fase con Bernstein–Vazirani y la proyección ortogonal y·s ≡ 0 (mod 2) de Simon.",
                            en="Unified algebraic proof over 𝔽₂ⁿ connecting phase kickback to Bernstein–Vazirani and Simon's orthogonal subspace projection y·s ≡ 0 (mod 2).",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Identidad de ortogonalidad sobre 𝔽₂ⁿ", en="Step 1 · Character orthogonality identity over 𝔽₂ⁿ"),
                                explanation=BiText(
                                    es="Para cualquier vector no nulo w ∈ 𝔽₂ⁿ (con algún bit w_j = 1), emparejar x con x ⊕ e_j invierte el signo de (−1)^{w·x}, anulando la suma; si w = 0ⁿ todos los 2ⁿ términos valen +1.",
                                    en="For any nonzero vector w ∈ 𝔽₂ⁿ (having w_j = 1), pairing x with x ⊕ e_j flips the sign of (−1)^{w·x}, canceling the sum; for w = 0ⁿ all 2ⁿ terms equal +1.",
                                ),
                                equation=r"\frac{1}{2^n}\sum_{x\in\{0,1\}^n} (-1)^{w\cdot x} = \prod_{i=0}^{n-1}\frac{1 + (-1)^{w_i}}{2} = \delta_{w, 0^n}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Proyección determinista en Bernstein–Vazirani", en="Step 2 · Deterministic projection in Bernstein–Vazirani"),
                                explanation=BiText(
                                    es="Al aplicar H^{⊗n} tras Z_{f_s} con f_s(x) = s·x, el exponente resulta (s ⊕ z)·x; aplicando el Paso 1 con w = s ⊕ z sobrevive únicamente |z⟩ = |s⟩.",
                                    en="Applying H^{⊗n} after Z_{f_s} with f_s(x) = s·x yields exponent (s ⊕ z)·x; invoking Step 1 with w = s ⊕ z isolates strictly |z⟩ = |s⟩.",
                                ),
                                equation=r"H^{\otimes n} Z_{f_s} H^{\otimes n}|0^n\rangle = \sum_{z}\left[\frac{1}{2^n}\sum_{x}(-1)^{(s\oplus z)\cdot x}\right]|z\rangle = \sum_z \delta_{s\oplus z,0^n}|z\rangle = |s\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Medición del registro de salida en Simon", en="Step 3 · Output-register measurement in Simon's algorithm"),
                                explanation=BiText(
                                    es="Con f(x)=f(y) ⇔ y ∈ {x, x⊕s} (s ≠ 0ⁿ), medir el registro |f(x)⟩ proyecta la entrada exactamente a la superposición de la única preimagen binaria {x₀, x₀ ⊕ s}.",
                                    en="With f(x)=f(y) ⇔ y ∈ {x, x⊕s} (s ≠ 0ⁿ), measuring output register |f(x)⟩ collapses the input strictly onto the preimage pair {x₀, x₀ ⊕ s}.",
                                ),
                                equation=r"U_f\left(\frac{1}{\sqrt{2^n}}\sum_x |x\rangle|0^n\rangle\right) \xrightarrow{\text{medir } f(x_0)} \frac{|x_0\rangle + |x_0 \oplus s\rangle}{\sqrt{2}}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Interferencia destructiva fuera de s⊥", en="Step 4 · Destructive interference outside s⊥"),
                                explanation=BiText(
                                    es="Al aplicar H^{⊗n}, la amplitud de |y⟩ es [(-1)^{x₀·y} + (-1)^{(x₀⊕s)·y}]/√2^{n+1} = (-1)^{x₀·y}[1 + (-1)^{s·y}]/√2^{n+1}, anulándose si s·y ≡ 1 y duplicándose si s·y ≡ 0.",
                                    en="Applying H^{⊗n} gives amplitude (-1)^{x₀·y}[1 + (-1)^{s·y}]/√2^{n+1} for |y⟩, vanishing identically when s·y ≡ 1 and doubling constructively when s·y ≡ 0.",
                                ),
                                equation=r"H^{\otimes n}\!\left(\frac{|x_0\rangle + |x_0 \oplus s\rangle}{\sqrt{2}}\right) = \frac{1}{\sqrt{2^{n-1}}}\sum_{y \in s^\perp} (-1)^{x_0\cdot y}|y\rangle",
                            ),
                        ],
                        takeaway=BiText(
                            es="La misma interferencia de Walsh–Hadamard pasa de distinguir constante/balanceada (DJ) a extraer un vector s (BV) y muestrear uniformemente el hiperplano ortogonal s⊥ (Simon).",
                            en="The exact same Walsh–Hadamard interference scales from constant/balanced testing (DJ) to single-shot vector recovery (BV) and uniform hyperplane sampling s⊥ (Simon).",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Implementación en Qiskit 2.x: Bernstein–Vazirani para s = '101'",
                        en="3. Qiskit 2.x Implementation: Bernstein–Vazirani for Secret s = '101'",
                    ),
                    body=BiText(
                        es=(
                            "Traducir el algoritmo de Bernstein–Vazirani a Qiskit 2.x exige respetar la convención **little-endian** de indexación de bits: en una cadena binaria `'101'`, el índice `q0` representa el bit menos significativo (extremo derecho `'1'`), `q1` el bit central (`'0'`) y `q2` el bit más significativo (extremo izquierdo `'1'`). Para implementar $U_{f_s}|x\\rangle|y\\rangle = |x\\rangle|y \\oplus (s\\cdot x)\\rangle$, recorremos `reversed(secret)` y colocamos una compuerta controlada `qc.cx(i, n)` hacia la ancilla $q_n$ por cada bit `s_i == '1'`. Así, para $s = \\text{'101'}$, únicamente $q_0$ y $q_2$ controlan la ancilla $q_3$.\n\n"
                            "Sigamos la evolución exacta del vector de estado paso a paso:\n"
                            "1. **Inicialización**: $|000\\rangle|0\\rangle \\xrightarrow{X_3; H^{\\otimes 4}} \\frac{1}{\\sqrt{8}}\\sum_{x\\in\\{0,1\\}^3} |x_2 x_1 x_0\\rangle |-\\rangle$.\n"
                            "2. **Oráculo $U_f$**: `cx(0, 3)` aporta fase $(-1)^{x_0}$ y `cx(2, 3)` aporta fase $(-1)^{x_2}$, dejando el estado $\\frac{1}{\\sqrt{8}}\\sum_{x} (-1)^{x_2 \\oplus x_0}|x_2 x_1 x_0\\rangle |-\\rangle$.\n"
                            "3. **Decodificación con $H^{\\otimes 3}$**: puesto que $H$ actúa independientemente por tensor producto sobre cada qubit de datos, $q_0$ transforma $\\frac{|0\\rangle - |1\\rangle}{\\sqrt{2}} \\mapsto |1\\rangle$, $q_1$ transforma $\\frac{|0\\rangle + |1\\rangle}{\\sqrt{2}} \\mapsto |0\\rangle$ y $q_2$ transforma $\\frac{|0\\rangle - |1\\rangle}{\\sqrt{2}} \\mapsto |1\\rangle$. El registro completo alcanza el producto exacto $|101\\rangle \\otimes |-\\rangle$.\n\n"
                            "Un detalle práctico clave en `Statevector` vs. `SamplerV2`: si calculamos `probabilities_dict(qargs=range(n))` trazando fuera $q_3$, obtenemos `{'101': 1.0}`. En cambio, si medimos los 4 qubits en la base $Z$ (como hace el preset del laboratorio `bernstein_vazirani`), la ancilla $q_3$ permanece en $|-\\rangle$ y colapsa 50/50 entre `'0'` y `'1'`, produciendo las cadenas de 4 bits `'0101'` y `'1101'` con probabilidad $0.5$ cada una, pero manteniendo los tres bits de datos $q_2 q_1 q_0$ fijados al 100% en `'101'`. De igual forma, para construir un oráculo de Simon de $n=3$ con período $s = \\text{'110'}$ ($q_2=1, q_1=1, q_0=0$), copiamos los datos al registro de salida y cancelamos la paridad mediante `cx(1, out_1)` y `cx(1, out_2)` (condicionado en el primer bit activo de $s$), garantizando $f(x) = f(x \\oplus \\text{'110'})$ y restringiendo todas las mediciones de entrada al subespacio ortogonal $\\{000, 001, 110, 111\\}$."
                        ),
                        en=(
                            "Translating Bernstein–Vazirani into Qiskit 2.x requires strict attention to Qiskit's **little-endian** bit ordering: in bitstring `'101'`, wire `q0` holds the least significant rightmost bit (`'1'`), `q1` holds the middle bit (`'0'`), and `q2` holds the most significant leftmost bit (`'1'`). To implement $U_{f_s}|x\\rangle|y\\rangle = |x\\rangle|y \\oplus (s\\cdot x)\\rangle$, we iterate over `reversed(secret)` and place a controlled-NOT gate `qc.cx(i, n)` targeting ancilla $q_n$ wherever `s_i == '1'`. Consequently, for $s = \\text{'101'}$, only qubits `q0` and `q2` couple to ancilla `q3`.\n\n"
                            "Let us trace the exact statevector evolution step by step:\n"
                            "1. **Preparation**: $|000\\rangle|0\\rangle \\xrightarrow{X_3; H^{\\otimes 4}} \\frac{1}{\\sqrt{8}}\\sum_{x\\in\\{0,1\\}^3} |x_2 x_1 x_0\\rangle |-\\rangle$.\n"
                            "2. **Oracle $U_f$**: `cx(0, 3)` kicks back relative phase $(-1)^{x_0}$ and `cx(2, 3)` kicks back $(-1)^{x_2}$, yielding $\\frac{1}{\\sqrt{8}}\\sum_x (-1)^{x_2 \\oplus x_0}|x_2 x_1 x_0\\rangle |-\\rangle$.\n"
                            "3. **Decoding via $H^{\\otimes 3}$**: because Hadamard acts independently as a tensor product on each data qubit, `q0` maps $\\frac{|0\\rangle - |1\\rangle}{\\sqrt{2}} \\mapsto |1\\rangle$, `q1` maps $\\frac{|0\\rangle + |1\\rangle}{\\sqrt{2}} \\mapsto |0\\rangle$, and `q2` maps $\\frac{|0\\rangle - |1\\rangle}{\\sqrt{2}} \\mapsto |1\\rangle$, collapsing the full register cleanly to $|101\\rangle \\otimes |-\\rangle$.\n\n"
                            "Notice an important practical distinction between `Statevector` and `SamplerV2`: calling `probabilities_dict(qargs=range(n))` traces out ancilla $q_3$ and returns `{'101': 1.0}`. By contrast, measuring all 4 qubits in the computational Z basis (as performed in the lab preset `bernstein_vazirani`) projects ancilla $q_3$ from $|-\\rangle$ equally onto `'0'` and `'1'`, yielding 4-bit strings `'0101'` and `'1101'` at $50\\%$ probability each while keeping data qubits $q_2 q_1 q_0$ pinned deterministically to `'101'`. Similarly, constructing a 3-qubit Simon oracle for $s = \\text{'110'}$ ($q_2=1, q_1=1, q_0=0$) copies the data register into the output register via `cx(i, n + i)` and conditionally flips the output bits along `s` via `cx(1, out_1)` and `cx(1, out_2)` using pivot qubit `q1` (the first active bit of `s`), enforcing $f(x) = f(x \\oplus \\text{'110'})$ and confining all input measurements strictly to the orthogonal subspace $\\{000, 001, 110, 111\\}$."
                        ),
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
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Verificación BV (s='101') y Subespacio Ortogonal de Simon (s='110')",
                            en="Worked Example · Verification of BV (s='101') & Simon Orthogonal Subspace (s='110')",
                        ),
                        problem=BiText(
                            es="Construye y verifica explícitamente en Qiskit: (a) que el circuito BV para $s = \\text{'101'}$ recupera $P(\\text{'101'}) = 1.0$, y (b) que el circuito de Simon de $n=3$ qubits para $s = \\text{'110'}$ produce exclusivamente bitstrings $y$ ortogonales ($y \\cdot s \\equiv 0 \\pmod 2$) de tamaño $2^{n-1} = 4$.",
                            en="Build and verify explicitly in Qiskit: (a) that the BV circuit for $s = \\text{'101'}$ recovers $P(\\text{'101'}) = 1.0$, and (b) that a 3-qubit Simon circuit for $s = \\text{'110'}$ yields exclusively orthogonal bitstrings $y$ ($y \\cdot s \\equiv 0 \\pmod 2$) of cardinality $2^{n-1} = 4$.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Factorización por qubit en BV (s='101')", en="Step 1 · Per-qubit factorization in BV (s='101')"),
                                explanation=BiText(
                                    es="En orden little-endian |q2 q1 q0⟩, `cx(0,3)` y `cx(2,3)` aplican fase Z sobre q0 y q2 dejando q1 en |+⟩; la capa final de H produce H|-⟩⊗H|+⟩⊗H|-⟩ = |1⟩⊗|0⟩⊗|1⟩ = |101⟩.",
                                    en="In little-endian |q2 q1 q0⟩ order, `cx(0,3)` and `cx(2,3)` kick Z phase onto q0 and q2 while leaving q1 in |+⟩; the final H layer gives |1⟩⊗|0⟩⊗|1⟩ = |101⟩.",
                                ),
                                equation=r"H^{\otimes 3}\big(|-\rangle_{q_2} \otimes |+\rangle_{q_1} \otimes |-\rangle_{q_0}\big) = |101\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Oráculo 2-a-1 de Simon para s='110' sobre 6 qubits", en="Step 2 · 6-qubit 2-to-1 Simon oracle for s='110'"),
                                explanation=BiText(
                                    es="Copiamos x (q0..q2) sobre el registro de salida (q3..q5) con CNOT(i, 3+i). Escogiendo el pivote q1 (donde s_1=1), aplicamos CNOT(1, 4) y CNOT(1, 5) para mapear f(x)=x si x_1=0 y f(x)=x⊕110 si x_1=1.",
                                    en="Copy input x (q0..q2) to output (q3..q5) via CNOT(i, 3+i). Using pivot q1 (where s_1=1), apply CNOT(1, 4) and CNOT(1, 5) so f(x)=x for x_1=0 and f(x)=x⊕110 for x_1=1.",
                                ),
                                equation=r"f(x) = f(x \oplus 110) \implies \rho_{\text{in}} \text{ proyectado a } \frac{|x_0\rangle + |x_0 \oplus 110\rangle}{\sqrt{2}}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Verificación de ortogonalidad y rango sobre 𝔽₂", en="Step 3 · Orthogonality and 𝔽₂ rank verification"),
                                explanation=BiText(
                                    es="Tras aplicar H^{⊗3} al registro de entrada, solo los 4 vectores {000, 001, 110, 111} tienen probabilidad 0.25 cada uno; todos cumplen y_2 ⊕ y_1 = 0 y forman una matriz de rango n-1 = 2 cuyo núcleo único es s='110'.",
                                    en="After H^{⊗3} on the input register, only the 4 bitstrings {000, 001, 110, 111} carry probability 0.25 each; every outcome satisfies y_2 ⊕ y_1 = 0 and spans rank n-1 = 2 with unique kernel s='110'.",
                                ),
                                equation=r"y \cdot 110 \equiv y_2 \oplus y_1 \equiv 0 \pmod 2 \implies |s^\perp| = 2^{3-1} = 4",
                            ),
                        ],
                        result=BiText(
                            es="BV recupera '101' con probabilidad 1.0000 en 1 consulta, y Simon s='110' concentra el 100% de la probabilidad equitativamente (0.25) en los 4 vectores ortogonales de s⊥.",
                            en="BV recovers '101' with probability 1.0000 in 1 query, and Simon s='110' concentrates 100% of probability equally (0.25 each) on the 4 orthogonal vectors in s⊥.",
                        ),
                        verification_code=(
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import Statevector\n\n"
                            "# 1) Verify Bernstein-Vazirani for s = '101'\n"
                            "secret_bv = '101'\n"
                            "n_bv = len(secret_bv)\n"
                            "qc_bv = QuantumCircuit(n_bv + 1)\n"
                            "qc_bv.x(n_bv); qc_bv.h(n_bv)\n"
                            "qc_bv.h(range(n_bv))\n"
                            "for i, b in enumerate(reversed(secret_bv)):\n"
                            "    if b == '1':\n"
                            "        qc_bv.cx(i, n_bv)\n"
                            "qc_bv.h(range(n_bv))\n"
                            "bv_probs = Statevector.from_instruction(qc_bv).probabilities_dict(qargs=range(n_bv))\n"
                            "assert abs(bv_probs.get('101', 0.0) - 1.0) < 1e-10\n"
                            "print(f'BV P(101) = {bv_probs[\"101\"]:.6f}')\n\n"
                            "# 2) Verify Simon 3-qubit circuit for s = '110' (little-endian: q2=1, q1=1, q0=0)\n"
                            "s_simon = '110'\n"
                            "n_s = 3\n"
                            "qc_s = QuantumCircuit(2 * n_s)\n"
                            "qc_s.h(range(n_s))\n"
                            "for i in range(n_s):\n"
                            "    qc_s.cx(i, n_s + i)\n"
                            "# Pivot on q1 (s_1 == 1) to make f(x) = f(x ^ s)\n"
                            "for i, b in enumerate(reversed(s_simon)):\n"
                            "    if b == '1':\n"
                            "        qc_s.cx(1, n_s + i)\n"
                            "qc_s.h(range(n_s))\n"
                            "s_probs = Statevector.from_instruction(qc_s).probabilities_dict(qargs=range(n_s))\n"
                            "support = [k for k, v in sorted(s_probs.items()) if v > 1e-9]\n"
                            "assert len(support) == 2 ** (n_s - 1)\n"
                            "for y in support:\n"
                            "    dot = sum(int(a) * int(b) for a, b in zip(y, s_simon)) % 2\n"
                            "    assert dot == 0, f'Non-orthogonal outcome {y}'\n"
                            "    assert abs(s_probs[y] - 0.25) < 1e-10\n"
                            "print(f'Simon s={s_simon} orthogonal support ({len(support)} states): {support}')\n"
                        ),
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
                        es=(
                            "Mientras Deutsch–Jozsa separó EQP de P y Bernstein–Vazirani logró una separación de $1$ frente a $n$ consultas (o $n^{O(\\log n)}$ en su versión recursiva), el **algoritmo de Simon (1994)** estableció la primera separación **exponencial** rigurosa entre la computación cuántica acotada (**BQP**) y la computación clásica probabilista (**BPP**) respecto a un oráculo. La promesa del problema garantiza que $f: \\{0,1\\}^n \\to \\{0,1\\}^n$ es 1-a-1 (caso $s = 0^n$) o bien exactamente 2-a-1 con un período XOR secreto $s \\neq 0^n$ tal que $f(x) = f(y) \\iff y \\in \\{x, x \\oplus s\\}$.\n\n"
                            "En el algoritmo de Simon no utilizamos Phase Kickback en un bit ancilla, sino que preparamos $H^{\\otimes n}|0^n\\rangle|0^n\\rangle$, consultamos $U_f$ una vez para generar $\\frac{1}{\\sqrt{2^n}}\\sum_x |x\\rangle|f(x)\\rangle$ y aplicamos $H^{\\otimes n}$ al primer registro. Sea $f(x_0)$ el valor proyectado si midiéramos el segundo registro (incluso si no se mide explícitamente, por el principio de medición diferida la estadística del primer registro es idéntica). El primer registro queda en la superposición par de dos elementos $\\frac{1}{\\sqrt{2}}(|x_0\\rangle + |x_0 \\oplus s\\rangle)$. Al aplicar $H^{\\otimes n}$, cualquier vector $y$ con $y \\cdot s \\equiv 1 \\pmod 2$ cancela su amplitud exactamente ($1 + (-1)^1 = 0$), por lo que el circuito muestrea de forma **uniforme** el subespacio ortogonal $s^\\perp = \\{y \\in \\mathbb{F}_2^n : y \\cdot s \\equiv 0 \\pmod 2\\}$, que contiene exactamente $2^{n-1}$ vectores.\n\n"
                            "¿Cuántas ejecuciones cuánticas hacen falta para reconstruir $s$? Cada disparo entrega una ecuación lineal $y^{(k)} \\cdot s = 0$ sobre $\\mathbb{F}_2$. Si ejecutamos $n-1$ rondas independientes, la probabilidad de que $y^{(1)}, \\dots, y^{(n-1)}$ sean linealmente independientes en el subespacio $(n-1)$-dimensional $s^\\perp$ es el producto exacto de que cada nueva muestra caiga fuera del subespacio generado por las anteriores:\n"
                            "$$\\Pr[\\operatorname{rank} = n-1] = \\prod_{k=1}^{n-1} \\left(1 - \\frac{2^{k-1}}{2^{n-1}}\\right) = \\prod_{j=1}^{n-1} \\left(1 - 2^{-j}\\right) > \\prod_{j=1}^{\\infty} (1 - 2^{-j}) \\approx 0.2888 > \\frac{1}{4}.$$\n"
                            "Repitiendo $n + c$ rondas, la probabilidad de fallo decae exponencialmente como $O(2^{-c})$ (con $c \\approx 20$, el fallo es $< 10^{-6}$). Luego, **eliminación gaussiana clásica** sobre $\\mathbb{F}_2$ en tiempo $O(n^3)$ determina el vector único no nulo $s$ del núcleo (y una última evaluación clásica comprueba $f(0^n) = f(s)$ para descartar el caso $s = 0^n$). En contraste, cualquier algoritmo clásico probabilista solo puede identificar $s$ hallando una colisión $f(x_i) = f(x_j)$ ($x_i \\neq x_j$); por la **paradoja del cumpleaños**, tras $q$ consultas aleatorias la probabilidad de colisión en $\\binom{q}{2}$ pares está acotada por $\\binom{q}{2} / 2^{n-1}$, imponiendo la cota inferior estricta $\\Omega(2^{n/2})$.\n\n"
                            "Históricamente, este resultado fue el catalizador directo del algoritmo de Shor: Peter Shor comprendió que Simon resolvía el **Problema del Subgrupo Oculto (HSP)** sobre $(\\mathbb{Z}_2^n, \\oplus)$ usando $H^{\\otimes n}$, y lo trasladó al grupo cíclico aritmético $(\\mathbb{Z}_{2^n}, +)$ sustituyendo $H^{\\otimes n}$ por la **Transformada Cuántica de Fourier (QFT)**."
                        ),
                        en=(
                            "While Deutsch–Jozsa separated EQP from P and Bernstein–Vazirani achieved a $1$-vs-$n$ query separation (and $n^{O(\\log n)}$ recursively), **Simon's algorithm (1994)** established the first provable **exponential** separation between bounded-error quantum (**BQP**) and randomized classical (**BPP**) computation relative to an oracle. The promise states that $f: \\{0,1\\}^n \\to \\{0,1\\}^n$ is either 1-to-1 ($s = 0^n$) or 2-to-1 with a secret XOR period $s \\neq 0^n$ satisfying $f(x) = f(y) \\iff y \\in \\{x, x \\oplus s\\}$.\n\n"
                            "Unlike DJ and BV, Simon's algorithm does not use Phase Kickback on a single ancilla. Instead, we prepare $H^{\\otimes n}|0^n\\rangle|0^n\\rangle$, query $U_f$ once to create $\\frac{1}{\\sqrt{2^n}}\\sum_x |x\\rangle|f(x)\\rangle$, and apply $H^{\\otimes n}$ to the first register. By the principle of deferred measurement, the input register collapses to an equal two-term superposition $\\frac{1}{\\sqrt{2}}(|x_0\\rangle + |x_0 \\oplus s\\rangle)$ for some image $f(x_0)$. Applying $H^{\\otimes n}$ destructively cancels every bitstring $y$ with $y \\cdot s \\equiv 1 \\pmod 2$ (amplitude $1 + (-1)^1 = 0$), sampling **uniformly** from the $(n-1)$-dimensional orthogonal subspace $s^\\perp = \\{y \\in \\mathbb{F}_2^n : y \\cdot s \\equiv 0 \\pmod 2\\}$ of size $2^{n-1}$.\n\n"
                            "How many quantum shots are needed to recover $s$? Each shot delivers a linear equation $y^{(k)} \\cdot s = 0$ over $\\mathbb{F}_2$. Across $n-1$ independent draws inside $s^\\perp$, the probability that $y^{(1)}, \\dots, y^{(n-1)}$ are linearly independent equals the probability that each draw lands outside the span of prior draws:\n"
                            "$$\\Pr[\\operatorname{rank} = n-1] = \\prod_{k=1}^{n-1} \\left(1 - \\frac{2^{k-1}}{2^{n-1}}\\right) = \\prod_{j=1}^{n-1} \\left(1 - 2^{-j}\\right) > \\prod_{j=1}^{\\infty} (1 - 2^{-j}) \\approx 0.2888 > \\frac{1}{4}.$$\n"
                            "Taking $n + c$ shots drives failure probability down as $O(2^{-c})$ ($< 10^{-6}$ for $c = 20$), after which **classical Gaussian elimination** over $\\mathbb{F}_2$ in $O(n^3)$ time extracts the unique nonzero kernel vector $s$ (followed by one classical check $f(0^n) = f(s)$ to distinguish $s=0^n$). By contrast, any randomized classical algorithm can only learn $s$ by finding a collision $f(x_i) = f(x_j)$ with $x_i \\neq x_j$; by the **birthday paradox**, after $q$ queries the collision probability across $\\binom{q}{2}$ pairs is bounded by $\\binom{q}{2} / 2^{n-1}$, proving a strict $\\Omega(2^{n/2})$ classical lower bound.\n\n"
                            "Historically, Simon's breakthrough directly sparked Shor's factoring algorithm: Peter Shor recognized Simon as solving the **Hidden Subgroup Problem (HSP)** over $(\\mathbb{Z}_2^n, \\oplus)$ via $H^{\\otimes n}$, and lifted it to the cyclic arithmetic group $(\\mathbb{Z}_{2^n}, +)$ by replacing $H^{\\otimes n}$ with the **Quantum Fourier Transform (QFT)**."
                        ),
                    ),
                    equations=[
                        r"H^{\otimes n}\!\left(\frac{|x_0\rangle + |x_0 \oplus s\rangle}{\sqrt{2}}\right) = \frac{1}{\sqrt{2^{n-1}}}\sum_{y : y \cdot s = 0} (-1)^{x_0 \cdot y}|y\rangle",
                        r"\Pr[\text{rango}(Y_{n-1}) = n-1] = \prod_{j=1}^{n-1}(1 - 2^{-j}) > \frac{1}{4} \quad \text{vs.} \quad Q_{\text{clás}} = \Omega(2^{n/2})",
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
                            en="Why does ancilla q3 flip 50/50 between '0' and '1'? Because q3 stayed in |−⟩ and did not undergo a final H before Z readout, never disturbing data bits '101'.",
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
                        BiText(es="Para amplificar en √N la señal del estado objetivo tras N/2 pasos de reflexión", en="To boost target amplitude by √N after running N/2 reflection steps"),
                        BiText(es="Para transformar y⊕f(x) en una fase (−1)^{f(x)} sobre |x⟩", en="To turn bit-XOR y⊕f(x) into a relative phase (−1)^{f(x)} on |x⟩"),
                        BiText(es="Para prevenir decoherencia térmica T1/T2 dentro de circuitos dinámicos", en="To suppress physical T1/T2 relaxation inside dynamic loops"),
                        BiText(es="Para forzar el ordenamiento big-endian al exportar las cuentas finales", en="To force big-endian register ordering when printing histograms"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Dado que X|−⟩ = −|−⟩, aplicar U_f sobre |x⟩|−⟩ produce (−1)^{f(x)}|x⟩|−⟩ (oráculo de fase sin entrelazar la ancilla).",
                        en="Since X|−⟩ = −|−⟩, U_f|x⟩|−⟩ = (−1)^{f(x)}|x⟩|−⟩, implementing a clean phase oracle.",
                    ),
                    misconception_tag="phase-kickback",
                    tier2_prompt=BiText(
                        es="Explica algebraicamente qué sucede al aplicar U_f(|x⟩ ⊗ |−⟩):",
                        en="Algebraically explain what happens when applying U_f(|x⟩ ⊗ |−⟩):",
                    ),
                    tier2_options=[
                        BiText(
                            es="El objetivo |−⟩ permanece inalterado mientras la amplitud de |x⟩ adquiere factor (-1)^{f(x)} por ser autoestado de X",
                            en="Target |−⟩ stays intact while |x⟩ acquires relative phase factor (-1)^{f(x)} since |−⟩ is the (-1) eigenstate of X",
                        ),
                        BiText(
                            es="El qubit objetivo colapsa inmediatamente a |0⟩ o |1⟩ antes de medir el registro de entrada",
                            en="The target ancilla collapses to |0⟩ or |1⟩ before Hadamards act on the query register",
                        ),
                        BiText(
                            es="La puerta U_f copia f(x) al entorno en modo clásico anulando la interferencia de Hadamard",
                            en="The oracle copies f(x) irreversibly into environment ancillas preventing Hadamard interference",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Como X|−⟩ = -|−⟩, aplicar X^{f(x)} al ancilla inyecta el signo (-1)^{f(x)} directamente en el ket |x⟩ sin entrelazar los registros.",
                        en="Because X|−⟩ = -|−⟩, conditional X^{f(x)} factors out as phase (-1)^{f(x)}|x⟩ ⊗ |−⟩ cleanly.",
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
                    misconception_tag="parallelism-myth",
                    explanation=BiText(
                        es="Clásicamente podrías ver 2^{n-1} ceros seguidos antes de asegurarte que no es balanceada (2^{n-1}+1); cuánticamente basta 1 consulta al oráculo por interferencia global, sin leer 2^n salidas.",
                        en="Classically you might draw 2^{n-1} identical outputs before ruling out balanced functions (requiring 2^{n-1}+1); DJ decides in 1 query via interference without reading 2^n outputs.",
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
                        BiText(es="'1100', al desplazarse los CNOTs hacia los bits más altos del registro", en="'1100', as active CNOT wires shift toward upper register bits"),
                        BiText(es="'0011', ya que se agrupan las puertas contiguas al final del circuito", en="'0011', as sequential CNOTs pack toward lower indices"),
                    ],
                    correct_index=0,
                    misconception_tag="little-endian",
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
                        BiText(es="y = x₀ ⊕ s exactamente tras una sola ronda sin postproceso clásico", en="y = x₀ ⊕ s directly after a single shot without linear solving"),
                        BiText(es="y es siempre un múltiplo entero de 2^n / s módulo 2^n en Z_{2^n}", en="y is always an integer multiple of 2^n / s modulo 2^n in Z_{2^n}"),
                        BiText(es="y · s ≡ 0 (mod 2), permitiendo resolver s con O(n) muestras", en="y · s ≡ 0 (mod 2), letting Gaussian elimination recover s in O(n)"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Los términos y con y·s = 1 se cancelan por suma (1 + (−1) = 0); solo sobreviven vectores en el subespacio ortogonal y·s ≡ 0 (mod 2).",
                        en="Outcomes with y·s = 1 cancel destructively (1 − 1 = 0), confining samples strictly to the subspace y·s ≡ 0 (mod 2).",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Por qué tras recolectar y⁽¹⁾, ..., y⁽ⁿ⁻¹⁾ linealmente independientes basta resolver un sistema en 𝔽₂, y cuántas rondas adicionales hacen falta típicamente?",
                        en="Tier 2 (Reasoning): Why does Gaussian elimination over 𝔽₂ after collecting n-1 linearly independent samples y⁽¹⁾, ..., y⁽ⁿ⁻¹⁾ isolate s, and how many total shots suffice?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque s⊥ tiene dimensión n−1 sobre 𝔽₂, luego n−1 vectores independientes determinan un único núcleo {0ⁿ, s}; bastan n + O(1) disparos (probabilidad > 1/4 en n−1 rondas)",
                            en="Because s⊥ has dimension n−1 over 𝔽₂, so n−1 independent vectors fix the unique 1D kernel {0ⁿ, s}; n + O(1) shots suffice (> 1/4 success in n−1 shots)",
                        ),
                        BiText(
                            es="Porque cada disparo elimina la mitad de las posibles cadenas por bisección directa de bits, requiriendo exactamente log₂(n) ejecuciones sin álgebra lineal",
                            en="Because each shot bisects candidate strings directly by bit position, requiring strictly log₂(n) shots with no linear algebra",
                        ),
                        BiText(
                            es="Porque el registro de salida f(x) revela explícitamente s tras aplicar fracciones continuas de Legendre sobre cada muestra individual y⁽ᵏ⁾",
                            en="Because the output register f(x) explicitly exposes s upon running Legendre continued fractions on each single shot y⁽ᵏ⁾",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Como dim(s⊥) = n − 1, cualquier matriz Y de n − 1 filas independientes en s⊥ tiene núcleo unidimensional generado por s; con n + c disparos el rango falla con probabilidad ≤ 2^{−c}.",
                        en="Since dim(s⊥) = n − 1, any (n−1) independent rows in s⊥ span s⊥ and leave a 1D kernel {0ⁿ, s}; n + c shots drive rank failure below 2^{−c}.",
                    ),
                ),
                QuizQuestion(
                    id="q5-simon-to-shor",
                    prompt=BiText(
                        es="¿Qué papel histórico desempeñó el algoritmo de Simon en el descubrimiento del algoritmo de factorización de Shor?",
                        en="What historical role did Simon's algorithm play in the discovery of Shor's factoring algorithm?",
                    ),
                    options=[
                        BiText(es="Demostró que todo problema NP se reduce limpiamente a búsqueda de Grover", en="Proved that every NP problem reduces cleanly to Grover search"),
                        BiText(es="Inspiró cambiar el período XOR (ℤ₂^n) por período aditivo vía QFT", en="Inspired replacing XOR period (ℤ₂^n) with modular period via QFT"),
                        BiText(es="Sustituyó la aritmética modular clásica por circuitos variacionales QAOA", en="Replaced modular arithmetic with variational QAOA ansatze"),
                        BiText(es="Eliminó por completo la necesidad de interferencia entre amplitudes cuánticas", en="Eliminated quantum interference entirely in favor of classical sorting"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Shor generalizó el muestreo de Fourier de Simon del grupo binario (ℤ₂^n, ⊕) al grupo cíclico aritmético (ℤ_N, +) usando QFT.",
                        en="Shor generalized Simon's Fourier period sampling from bitwise XOR (ℤ₂^n) to integer modular periods using QFT.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-algo-dj-worst-case",
                    prompt=BiText(
                        es="Tienes una función booleana de $n = {n}$ bits prometida como constante o balanceada. ¿Cuántas consultas requiere en el peor caso un algoritmo clásico determinista ($2^{{{n}-1}} + 1$) para decidirlo con 100% de certeza (frente a 1 consulta en Deutsch–Jozsa)?",
                        en="You are given a boolean function on $n = {n}$ bits promised to be constant or balanced. How many queries does a deterministic classical algorithm require in the worst case ($2^{{{n}-1}} + 1$) for 100% certainty (vs. 1 Deutsch–Jozsa query)?",
                    ),
                    unit="queries",
                    numeric_answer=33.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$Q_{{\\text{{det}}}} = 2^{{n-1}} + 1$",
                        en="$Q_{{\\text{{det}}}} = 2^{{n-1}} + 1$",
                    ),
                    explanation=BiText(
                        es="En el peor caso clásico se pueden observar hasta $2^{{{n}-1}}$ salidas idénticas antes de descartar una función balanceada, necesitando $2^{{{n}-1}} + 1$ consultas frente a $1$ consulta cuántica.",
                        en="In the classical worst case an adversary can return $2^{{{n}-1}}$ identical outputs before exposing balancedness, requiring $2^{{{n}-1}} + 1$ queries vs. $1$ quantum query.",
                    ),
                    variants=[
                        NumericVariant(params={"n": 6}, numeric_answer=33.0),
                        NumericVariant(params={"n": 8}, numeric_answer=129.0),
                        NumericVariant(params={"n": 10}, numeric_answer=513.0),
                    ],
                ),
                NumericQuestion(
                    id="num-algo-simon-subspace",
                    prompt=BiText(
                        es="En el algoritmo de Simon sobre $n = {n}$ qubits con período XOR secreto $s \\neq 0^{{{n}}}$, ¿cuántos bitstrings distintos $y \\in \\{{0,1\\}}^{{{n}}}$ pertenecen al subespacio ortogonal $s^\\perp = \\{{y : y \\cdot s \\equiv 0 \\pmod 2\\}}$ con probabilidad no nula?",
                        en="In Simon's algorithm on $n = {n}$ qubits with nonzero XOR period $s \\neq 0^{{{n}}}$, how many distinct bitstrings $y \\in \\{{0,1\\}}^{{{n}}}$ lie in the orthogonal subspace $s^\\perp = \\{{y : y \\cdot s \\equiv 0 \\pmod 2\\}}$ with nonzero probability?",
                    ),
                    unit="bitstrings",
                    numeric_answer=8.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$|s^\\perp| = 2^{{n-1}}$",
                        en="$|s^\\perp| = 2^{{n-1}}$",
                    ),
                    explanation=BiText(
                        es="Una restricción lineal homogénea no nula $y \\cdot s \\equiv 0 \\pmod 2$ en $\\mathbb{{F}}_2^{{{n}}}$ define un hiperplano de dimensión ${n}-1$ con exactamente $2^{{{n}-1}}$ elementos.",
                        en="A single nonzero homogeneous linear equation $y \\cdot s \\equiv 0 \\pmod 2$ over $\\mathbb{{F}}_2^{{{n}}}$ defines an $({n}-1)$-dimensional hyperplane with $2^{{{n}-1}}$ elements.",
                    ),
                    variants=[
                        NumericVariant(params={"n": 4}, numeric_answer=8.0),
                        NumericVariant(params={"n": 6}, numeric_answer=32.0),
                        NumericVariant(params={"n": 8}, numeric_answer=128.0),
                    ],
                ),
                NumericQuestion(
                    id="num-algo-simon-collision",
                    prompt=BiText(
                        es="Para un dominio de $n = {n}$ bits en el problema de Simon, ¿cuál es la escala característica de colisión clásica por la paradoja del cumpleaños $2^{{n/2}}$ (frente a $O({n})$ disparos cuánticos)?",
                        en="For an $n = {n}$-bit domain in Simon's problem, what is the characteristic classical birthday-paradox collision scale $2^{{n/2}}$ (compared to $O({n})$ quantum shots)?",
                    ),
                    unit="queries",
                    numeric_answer=16.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$Q_{{\\text{{cumpleaños}}}} = 2^{{n/2}}$",
                        en="$Q_{{\\text{{birthday}}}} = 2^{{n/2}}$",
                    ),
                    explanation=BiText(
                        es="La paradoja del cumpleaños requiere del orden de $\\sqrt{{2^{{{n}}}}} = 2^{{{n}/2}}$ evaluaciones clásicas para observar un par $f(x_i) = f(x_j)$ con $x_i \\neq x_j$.",
                        en="The birthday paradox requires on the order of $\\sqrt{{2^{{{n}}}}} = 2^{{{n}/2}}$ classical queries to witness a collision $f(x_i) = f(x_j)$ with $x_i \\neq x_j$.",
                    ),
                    variants=[
                        NumericVariant(params={"n": 8}, numeric_answer=16.0),
                        NumericVariant(params={"n": 10}, numeric_answer=32.0),
                        NumericVariant(params={"n": 12}, numeric_answer=64.0),
                    ],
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
                        es=(
                            "Mientras $H^{\\otimes n}$ actúa como la transformada de Fourier sobre el grupo binario $(\\mathbb{Z}_2^n, \\oplus)$ para revelar períodos XOR en el algoritmo de Simon, la **Transformada Cuántica de Fourier (QFT)** generaliza esa misma idea al grupo cíclico aditivo $\\mathbb{Z}_{2^n} = \\{0, 1, \\dots, 2^n - 1\\}$. Dada la base computacional $\\{|x\\rangle\\}_{x=0}^{2^n-1}$, la QFT se define como el operador lineal unitario cuya matriz $F_{2^n}$ tiene entradas $(F_{2^n})_{k,x} = \\frac{1}{\\sqrt{2^n}} \\omega_N^{x k}$, donde $\\omega_N = e^{2\\pi i / 2^n}$ es la raíz primitiva $2^n$-ésima de la unidad:\n"
                            "$$\\text{QFT}|x\\rangle = \\frac{1}{\\sqrt{2^n}} \\sum_{k=0}^{2^n-1} e^{2\\pi i x k / 2^n} |k\\rangle.$$\n"
                            "La unitariedad $F_{2^n}^\\dagger F_{2^n} = I$ se verifica directamente por la suma geométrica de caracteres cíclicos: el producto interno entre dos columnas distintas $x \\neq y$ vale $\\frac{1}{2^n}\\sum_{k=0}^{2^n-1} e^{2\\pi i (x-y)k/2^n} = \\frac{1}{2^n}\\frac{1 - e^{2\\pi i (x-y)}}{1 - e^{2\\pi i (x-y)/2^n}} = 0$, mientras que para $x = y$ suma $1$. En términos físicos, aplicar la QFT a un estado base $|x\\rangle$ dispersa la probabilidad de forma perfectamente uniforme ($P(k) = 1/2^n$ para todo $k$), pero codifica el entero $x$ en la **frecuencia angular de enrollamiento de fase** entre amplitudes adyacentes.\n\n"
                            "¿Por qué la QFT es exponencialmente más compacta en puertas que la Transformada Rápida de Fourier (FFT) clásica? Clásicamente, la FFT sobre un vector de dimensión $N = 2^n$ exige $\\Theta(N \\log N) = \\Theta(n 2^n)$ operaciones aritméticas porque debe actualizar explícitamente las $2^n$ componentes en memoria. En contraste, al expresar $k = \\sum_{\\ell=1}^n k_\\ell 2^{n-\\ell}$ en binario y expandir el exponente $x k / 2^n$, el estado $\\text{QFT}|x_1 x_2 \\dots x_n\\rangle$ **factoriza exactamente como un producto tensorial separable** de $n$ qubits individuales:\n"
                            "$$\\text{QFT}|x_1 \\dots x_n\\rangle = \\bigotimes_{j=1}^{n} \\frac{|0\\rangle + e^{2\\pi i (0.x_j x_{j+1}\\dots x_n)}|1\\rangle}{\\sqrt{2}},$$\n"
                            "donde $0.x_j \\dots x_n = \\sum_{m=0}^{n-j} x_{j+m} 2^{-m-1}$ denota una fracción binaria. Esta factorización permite sintetizar el circuito qubit por qubit usando únicamente puertas de Hadamard $H$ y rotaciones de fase controlada $CR_m = \\operatorname{diag}(1, 1, 1, e^{2\\pi i / 2^m})$ (con $m = 2, \\dots, n-j+1$), seguidas de $\\lfloor n/2 \\rfloor$ compuertas `SWAP` al final para restaurar el orden de bits. Contando operaciones sobre los $n$ cables obtenemos $\\sum_{j=1}^n j = \\frac{n(n+1)}{2} = O(n^2)$ puertas elementales.\n\n"
                            "Más aún, en hardware tolerante a fallos suele emplearse la **QFT Aproximada (AQFT)** de Coppersmith: como las rotaciones de fase con $m$ grande giran ángulos exponencialmente diminutos $2\\pi / 2^m$, truncar todas las puertas $CR_m$ con $m > m_{\\max} = \\lceil \\log_2(n/\\varepsilon) \\rceil + O(1)$ introduce un error en norma espectral acotado por $\\|\\text{QFT} - \\text{AQFT}\\|_2 \\le O(n 2^{-m_{\\max}}) \\le \\varepsilon$, reduciendo el conteo de puertas controladas de $O(n^2)$ a $O(n \\log(n/\\varepsilon))$ y mejorando incluso la robustez frente a errores de síntesis $T$."
                        ),
                        en=(
                            "While $H^{\\otimes n}$ acts as the Fourier transform over the binary group $(\\mathbb{Z}_2^n, \\oplus)$ to expose XOR periods in Simon's algorithm, the **Quantum Fourier Transform (QFT)** generalizes that harmonic duality to the additive cyclic group $\\mathbb{Z}_{2^n} = \\{0, 1, \\dots, 2^n - 1\\}$. On computational basis vectors $\\{|x\\rangle\\}_{x=0}^{2^n-1}$, QFT is the linear unitary operator whose matrix $F_{2^n}$ has entries $(F_{2^n})_{k,x} = \\frac{1}{\\sqrt{2^n}} \\omega_N^{xk}$ with primitive $2^n$-th root of unity $\\omega_N = e^{2\\pi i / 2^n}$:\n"
                            "$$\\text{QFT}|x\\rangle = \\frac{1}{\\sqrt{2^n}} \\sum_{k=0}^{2^n-1} e^{2\\pi i x k / 2^n} |k\\rangle.$$\n"
                            "Unitarity $F_{2^n}^\\dagger F_{2^n} = I$ follows directly from the geometric sum of cyclic characters: for distinct columns $x \\neq y$, the inner product equals $\\frac{1}{2^n}\\sum_{k=0}^{2^n-1} e^{2\\pi i (x-y)k/2^n} = \\frac{1}{2^n}\\frac{1 - e^{2\\pi i (x-y)}}{1 - e^{2\\pi i (x-y)/2^n}} = 0$, whereas $x = y$ sums to $1$. Physically, applying QFT to a single computational basis state $|x\\rangle$ produces uniform Z-basis probabilities ($P(k) = 1/2^n$ for every $k$), encoding the integer $x$ entirely inside the **phase winding frequency** across neighboring amplitudes.\n\n"
                            "Why is QFT exponentially smaller in gate count than the classical Fast Fourier Transform (FFT)? Classically, an FFT on an $N = 2^n$-dimensional vector requires $\\Theta(N \\log N) = \\Theta(n 2^n)$ arithmetic operations because every entry of the explicit amplitude array must be updated in memory. By contrast, expanding $k = \\sum_{\\ell=1}^n k_\\ell 2^{n-\\ell}$ in binary splits the exponent $xk / 2^n$ across individual bits, factoring $\\text{QFT}|x_1 x_2 \\dots x_n\\rangle$ into an **exact separable tensor product** of $n$ single-qubit states:\n"
                            "$$\\text{QFT}|x_1 \\dots x_n\\rangle = \\bigotimes_{j=1}^{n} \\frac{|0\\rangle + e^{2\\pi i (0.x_j x_{j+1}\\dots x_n)}|1\\rangle}{\\sqrt{2}},$$\n"
                            "where $0.x_j \\dots x_n = \\sum_{m=0}^{n-j} x_{j+m} 2^{-m-1}$ denotes a binary fraction. This product decomposition synthesizes QFT qubit by qubit using only Hadamards $H$ and controlled phase rotations $CR_m = \\operatorname{diag}(1, 1, 1, e^{2\\pi i / 2^m})$ ($m = 2, \\dots, n-j+1$), followed by $\\lfloor n/2 \\rfloor$ bit-reversal `SWAP` gates. Summing across all $n$ wires yields $\\sum_{j=1}^n j = \\frac{n(n+1)}{2} = O(n^2)$ elementary gates.\n\n"
                            "Furthermore, fault-tolerant architectures routinely deploy Coppersmith's **Approximate QFT (AQFT)**: because controlled rotations with large $m$ impart exponentially tiny angles $2\\pi / 2^m$, truncating gates with $m > m_{\\max} = \\lceil \\log_2(n/\\varepsilon) \\rceil + O(1)$ keeps spectral error bounded by $\\|\\text{QFT} - \\text{AQFT}\\|_2 \\le O(n 2^{-m_{\\max}}) \\le \\varepsilon$, cutting gate complexity from $O(n^2)$ down to $O(n \\log(n/\\varepsilon))$ while also reducing $T$-gate synthesis overhead."
                        ),
                    ),
                    equations=[
                        r"\text{QFT}|x\rangle = \frac{1}{\sqrt{2^n}} \sum_{k=0}^{2^n-1} e^{2\pi i x k / 2^n} |k\rangle = \bigotimes_{j=1}^{n} \frac{|0\rangle + e^{2\pi i (0.x_j \dots x_n)}|1\rangle}{\sqrt{2}}",
                        r"U_{\text{mod}}|y\rangle = |ay \bmod N\rangle \implies \varphi_s = \frac{s}{r} \xrightarrow{\text{Fracciones Continuas}} r",
                    ],
                    callout=BiText(
                        es="Matiz clave: la QFT no acelera calcular todas las amplitudes de Fourier para leerlas clásicamente (leer n qubits entrega un único índice k), sino detectar periodicidades ocultas vía interferencia antes de medir.",
                        en="Crucial nuance: QFT does not speed up reading out a full classical Fourier spectrum (measuring n qubits yields one sample k); its power lies in interfering periodic states before readout.",
                    ),
                    checkpoint=QuizQuestion(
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
                ),
                LessonSection(
                    title=BiText(
                        es="2. Estimación de Fase (QPE) y Reducción de Factorización de Shor",
                        en="2. Quantum Phase Estimation (QPE) & Shor's Factoring Reduction",
                    ),
                    body=BiText(
                        es=(
                            "La **Estimación de Fase Cuántica (QPE)** de Kitaev, Cleve, Ekert, Macchiavello y Mosca utiliza la QFT inversa como motor para medir el autovalor $e^{2\\pi i \\varphi}$ ($\varphi \\in [0, 1)$) de cualquier operador unitario $U$ dado un autoestado $|u\\rangle$ tal que $U|u\\rangle = e^{2\\pi i \\varphi}|u\\rangle$. El circuito emplea $t$ qubits de conteo inicializados en $|0^t\\rangle$ y un registro objetivo en $|u\\rangle$. Tras aplicar $H^{\\otimes t}$ al registro de conteo, cada qubit de conteo $q_j$ ($j = 0, \\dots, t-1$) controla la potencia exponencial $U^{2^j}$ sobre $|u\\rangle$. Por **Phase Kickback**, $U^{2^j}|u\\rangle = e^{2\\pi i (2^j \\varphi)}|u\\rangle$ retrocede la fase al bit $q_j$, ensamblando exactamente el estado de Fourier del número $2^t \\varphi$:\n"
                            "$$\\frac{1}{\\sqrt{2^t}} \\sum_{k=0}^{2^t-1} e^{2\\pi i \\varphi k} |k\\rangle \\otimes |u\\rangle.$$\n"
                            "Al aplicar $\\text{QFT}^\\dagger$ sobre el registro de conteo, si $\\varphi = m / 2^t$ es una fracción diádica exacta, el circuito colapsa a $|m\\rangle$ con probabilidad $1$. Cuando $\\varphi$ es irracional o no diádica, la probabilidad de medir un entero $y \\in \\{0, \\dots, 2^t-1\\}$ obedece el núcleo espectral de Dirichlet:\n"
                            "$$P(y) = \\frac{1}{2^{2t}} \\left|\\sum_{k=0}^{2^t-1} e^{2\\pi i k (\\varphi - y/2^t)}\\right|^2 = \\frac{1}{2^{2t}} \\frac{\\sin^2(\\pi (2^t\\varphi - y))}{\\sin^2(\\pi (\\varphi - y/2^t))}.$$\n"
                            "Integrando las colas de este núcleo se demuestra que para estimar $\\varphi$ con precisión de $n$ bits ($|y/2^t - \\varphi| \\le 2^{-n-1}$) y probabilidad de éxito $\\ge 1 - \\varepsilon$, basta escoger $t = n + \\lceil \\log_2(2 + \\frac{1}{2\\varepsilon}) \\rceil$ qubits de conteo.\n\n"
                            "El **algoritmo de factorización de Shor (1994)** conecta la teoría elemental de números con QPE. Dado un entero compuesto impar $N$ (que no sea potencia de primo), elegimos uniformemente al azar $1 < a < N$. Si $\\gcd(a, N) > 1$ ya hallamos un factor por Euclides; si $\\gcd(a, N) = 1$, definimos el **orden multiplicativo** $r = \\operatorname{ord}_N(a)$ como el menor entero positivo tal que $a^r \\equiv 1 \\pmod N$. Cuando $r$ es par y $a^{r/2} \\not\\equiv -1 \\pmod N$, se cumple $(a^{r/2} - 1)(a^{r/2} + 1) = a^r - 1 \\equiv 0 \\pmod N$ sin que ninguno de los dos factores sea múltiplo de $N$, por lo que $\\gcd(a^{r/2} \\pm 1, N)$ entrega factores no triviales de $N$. Por el Teorema Chino del Resto, para cualquier $N$ con $k \\ge 2$ factores primos impares distintos, la probabilidad de que un $a$ aleatorio satisfaga ambas condiciones es $\\ge 1 - 2^{1-k} \\ge 1/2$.\n\n"
                            "Para hallar $r$ cuánticamente, implementamos la multiplicación modular unitaria $U_a|y\\rangle = |ay \\bmod N\\rangle$. Sus autoestados son $|u_s\\rangle = \\frac{1}{\\sqrt{r}}\\sum_{j=0}^{r-1} e^{-2\\pi i s j / r} |a^j \\bmod N\\rangle$ con eigenfases $\\varphi_s = s/r$ ($s = 0, \\dots, r-1$). Aunque no conocemos $|u_s\\rangle$ de antemano, el estado fácil de preparar $|1\\rangle$ es su **superposición uniforme exacta** $|1\\rangle = \\frac{1}{\\sqrt{r}}\\sum_{s=0}^{r-1}|u_s\\rangle$. Al correr QPE con $t = 2L + 1 + \\lceil\\log_2(2 + 1/(2\\varepsilon))\\rceil$ qubits ($L = \\lceil\\log_2 N\\rceil$), medimos un entero $k$ tal que $|k/2^t - s/r| \\le \\frac{1}{2^{t+1}} < \\frac{1}{2r^2}$ para algún $s$ aleatorio. Por el **teorema de Legendre sobre fracciones continuas**, cualquier fracción racional $s/r$ con $|\\alpha - s/r| < \\frac{1}{2r^2}$ aparece necesariamente como convergente de la expansión en fracción continua de $\\alpha = k/2^t$, permitiendo recuperar $r$ en $O(L^3)$ tiempo clásico tras $O(L^3)$ puertas cuánticas."
                        ),
                        en=(
                            "**Quantum Phase Estimation (QPE)** (Kitaev, Cleve, Ekert, Macchiavello, and Mosca) employs inverse QFT to estimate the eigenphase $\\varphi \\in [0, 1)$ of a unitary $U$ given an eigenstate $|u\\rangle$ satisfying $U|u\\rangle = e^{2\\pi i \\varphi}|u\\rangle$. The circuit uses $t$ counting qubits initialized in $|0^t\\rangle$ alongside a target register in $|u\\rangle$. After applying $H^{\\otimes t}$ to the counting register, each counting wire $q_j$ ($j = 0, \\dots, t-1$) controls the exponential power $U^{2^j}$ on $|u\\rangle$. By **Phase Kickback**, $U^{2^j}|u\\rangle = e^{2\\pi i (2^j \\varphi)}|u\\rangle$ writes the phase multiple back onto $q_j$, assembling the exact Fourier state of $2^t \\varphi$:\n"
                            "$$\\frac{1}{\\sqrt{2^t}} \\sum_{k=0}^{2^t-1} e^{2\\pi i \\varphi k} |k\\rangle \\otimes |u\\rangle.$$\n"
                            "Applying $\\text{QFT}^\\dagger$ to the counting register collapses deterministically to $|m\\rangle$ whenever $\\varphi = m / 2^t$ is an exact dyadic fraction. For non-dyadic $\\varphi$, the probability of observing integer $y \\in \\{0, \\dots, 2^t-1\\}$ follows the Dirichlet spectral kernel:\n"
                            "$$P(y) = \\frac{1}{2^{2t}} \\left|\\sum_{k=0}^{2^t-1} e^{2\\pi i k (\\varphi - y/2^t)}\\right|^2 = \\frac{1}{2^{2t}} \\frac{\\sin^2(\\pi (2^t\\varphi - y))}{\\sin^2(\\pi (\\varphi - y/2^t))}.$$\n"
                            "Integrating the tail weights of this kernel shows that estimating $\\varphi$ to $n$ bits of precision ($|y/2^t - \\varphi| \\le 2^{-n-1}$) with success probability $\\ge 1 - \\varepsilon$ requires only $t = n + \\lceil \\log_2(2 + \\frac{1}{2\\varepsilon}) \\rceil$ counting qubits.\n\n"
                            "**Shor's factoring algorithm (1994)** bridges elementary number theory with QPE. Given an odd composite integer $N$ (not a prime power), sample $1 < a < N$ uniformly at random. If $\\gcd(a, N) > 1$ we already hold a nontrivial factor; otherwise $\\gcd(a, N) = 1$, and we seek the **multiplicative order** $r = \\operatorname{ord}_N(a)$, the smallest positive integer with $a^r \\equiv 1 \\pmod N$. Whenever $r$ is even and $a^{r/2} \\not\\equiv -1 \\pmod N$, we have $(a^{r/2} - 1)(a^{r/2} + 1) \\equiv 0 \\pmod N$ with neither factor divisible by $N$, so $\\gcd(a^{r/2} \\pm 1, N)$ yields nontrivial factors of $N$. By the Chinese Remainder Theorem, for any odd composite $N$ having $k \\ge 2$ distinct prime factors, a random coprime $a$ satisfies both conditions with probability $\\ge 1 - 2^{1-k} \\ge 1/2$.\n\n"
                            "To find $r$ quantumly, implement reversible modular multiplication $U_a|y\\rangle = |ay \\bmod N\\rangle$. Its eigenstates are $|u_s\\rangle = \\frac{1}{\\sqrt{r}}\\sum_{j=0}^{r-1} e^{-2\\pi i s j / r} |a^j \\bmod N\\rangle$ with eigenphases $\\varphi_s = s/r$ ($s = 0, \\dots, r-1$). Even though $|u_s\\rangle$ cannot be prepared directly without knowing $r$, the trivial state $|1\\rangle$ is their **exact uniform superposition** $|1\\rangle = \\frac{1}{\\sqrt{r}}\\sum_{s=0}^{r-1}|u_s\\rangle$. Running QPE with $t = 2L + 1 + \\lceil\\log_2(2 + 1/(2\\varepsilon))\\rceil$ counting qubits ($L = \\lceil\\log_2 N\\rceil$) returns an integer $k$ satisfying $|k/2^t - s/r| \\le \\frac{1}{2^{t+1}} < \\frac{1}{2r^2}$ for a random $s$. By **Legendre's continued-fractions theorem**, any rational $s/r$ within $\\frac{1}{2r^2}$ of $\\alpha = k/2^t$ is guaranteed to appear as a convergent of $\\alpha$, recovering $r$ classically in $O(L^3)$ time after $O(L^3)$ quantum gates."
                        ),
                    ),
                    equations=[
                        r"P_{\text{QPE}}(y) = \frac{1}{2^{2t}} \frac{\sin^2\!\big(\pi(2^t \varphi - y)\big)}{\sin^2\!\big(\pi(\varphi - y/2^t)\big)}, \qquad t = n + \left\lceil \log_2\!\left(2 + \frac{1}{2\varepsilon}\right) \right\rceil",
                        r"|1\rangle = \frac{1}{\sqrt{r}} \sum_{s=0}^{r-1} |u_s\rangle, \qquad U_a |u_s\rangle = e^{2\pi i s / r}|u_s\rangle",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Factorización Tensorial de la QFT, Conteo O(n²) y Reducción de Shor",
                            en="Formal Derivation · QFT Tensor Factorization, O(n²) Gate Count & Shor Reduction",
                        ),
                        summary=BiText(
                            es="Demostración de cómo la QFT factoriza en n qubits independientes con n(n+1)/2 puertas y cómo |1⟩ proyecta QPE sobre s/r para hallar el orden modular r.",
                            en="Proof showing how QFT factors into n unentangled single-qubit states using n(n+1)/2 gates and how |1⟩ decomposes into eigenphases s/r for Shor's order-finding.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Expansión binaria y factorización tensorial de QFT|x⟩", en="Step 1 · Binary expansion and tensor factorization of QFT|x⟩"),
                                explanation=BiText(
                                    es="Escribiendo k/2ⁿ = ∑_{j=1}^n k_j 2^{-j} en base 2, la exponencial e^{2πi x k / 2ⁿ} se separa en producto sobre los bits k_j; solo la parte fraccionaria de x·2^{-j} sobrevive módulo 1, produciendo fracciones binarias 0.x_{n-j+1}...x_n.",
                                    en="Writing k/2ⁿ = ∑_{j=1}^n k_j 2^{-j} in binary splits e^{2πi x k / 2ⁿ} into a product over bits k_j; keeping only fractional parts mod 1 yields binary fractions 0.x_{n-j+1}...x_n.",
                                ),
                                equation=r"\text{QFT}|x\rangle = \frac{1}{\sqrt{2^n}}\sum_{k_1,\dots,k_n\in\{0,1\}} \prod_{j=1}^n e^{2\pi i x k_j 2^{-j}}|k_j\rangle = \bigotimes_{j=1}^n \frac{|0\rangle + e^{2\pi i (0.x_{n-j+1}\dots x_n)}|1\rangle}{\sqrt{2}}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Conteo exacto de compuertas Hadamard y CR_m", en="Step 2 · Exact gate count of Hadamards and controlled-R_m rotations"),
                                explanation=BiText(
                                    es="Sobre el qubit j (de j=1 hasta n), aplicamos 1 puerta Hadamard seguida de (n - j) rotaciones de fase controlada CR_2, ..., CR_{n-j+1}. Sumando la progresión aritmética obtenemos n(n+1)/2 puertas elementales (más ⌊n/2⌋ SWAPs finales).",
                                    en="On wire j (from j=1 to n), we apply 1 Hadamard followed by (n - j) controlled phase rotations CR_2, ..., CR_{n-j+1}. Summing the arithmetic series yields n(n+1)/2 elementary gates (plus ⌊n/2⌋ final SWAPs).",
                                ),
                                equation=r"\sum_{j=1}^{n} \big(1 + (n - j)\big) = \sum_{k=1}^{n} k = \frac{n(n+1)}{2} \in O(n^2)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Descomposición espectral de |1⟩ bajo U_a", en="Step 3 · Spectral decomposition of |1⟩ under U_a"),
                                explanation=BiText(
                                    es="Definiendo los r autoestados |u_s⟩ = r^{-1/2} ∑_{j=0}^{r-1} e^{-2πi s j / r} |a^j mod N⟩, se verifica U_a|u_s⟩ = e^{2πi s / r}|u_s⟩. Sumando sobre s=0..r-1, las raíces de la unidad cancelan todo j ≠ 0 y dejan exactamente |a^0 mod N⟩ = |1⟩.",
                                    en="Defining the r eigenstates |u_s⟩ = r^{-1/2} ∑_{j=0}^{r-1} e^{-2πi s j / r} |a^j mod N⟩ gives U_a|u_s⟩ = e^{2πi s / r}|u_s⟩. Summing over s=0..r-1 cancels all j ≠ 0 by roots-of-unity orthogonality, leaving strictly |1⟩.",
                                ),
                                equation=r"\frac{1}{\sqrt{r}}\sum_{s=0}^{r-1}|u_s\rangle = \frac{1}{r}\sum_{j=0}^{r-1}\left(\sum_{s=0}^{r-1} e^{-2\pi i s j / r}\right)|a^j \bmod N\rangle = |1\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Convergente de Legendre y extracción de factores de N", en="Step 4 · Legendre convergent and algebraic factoring of N"),
                                explanation=BiText(
                                    es="QPE muestrea un entero k cercano a 2ᵗ(s/r) con error < 1/(2r²). Fracciones continuas recupera s/r en forma reducida; si r es par y a^{r/2} ≢ -1 (mod N), gcd(a^{r/2} ± 1, N) produce factores propios de N.",
                                    en="QPE samples an integer k near 2ᵗ(s/r) within 1/(2r²). Continued fractions extract reduced s/r; when r is even and a^{r/2} ≢ -1 (mod N), gcd(a^{r/2} ± 1, N) yields proper divisors of N.",
                                ),
                                equation=r"\left|\frac{k}{2^t} - \frac{s}{r}\right| \le \frac{1}{2^{t+1}} < \frac{1}{2r^2} \implies \gcd(a^{r/2}-1, N) \in (1, N)",
                            ),
                        ],
                        takeaway=BiText(
                            es="La factorización exponencial de la QFT habilita QPE en tiempo polinomial, y QPE sobre el estado trivial |1⟩ muestrea directamente los cocientes s/r cuyo denominador revela el período modular.",
                            en="QFT's exponential tensor factorization enables polynomial-time QPE, and running QPE on trivial state |1⟩ samples rational peaks s/r whose denominator reveals the modular period.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Numérico Paso a Paso: QFT de 2 Qubits y QPE de Compuerta S",
                        en="3. Worked Numerical Example: 2-Qubit QFT & QPE of the S Gate",
                    ),
                    body=BiText(
                        es=(
                            "Sigamos con detalle analítico completo cómo la **Estimación de Fase Cuántica (QPE)** extrae la eigenfase $\\varphi = 1/4$ del autoestado $S|1\\rangle = i|1\\rangle = e^{2\\pi i (1/4)}|1\\rangle$ utilizando $t = 2$ qubits de conteo ($q_0$ bit menos significativo, $q_1$ bit más significativo) y $1$ qubit objetivo ($q_2 = |1\\rangle$):\n"
                            "1. **Inicialización y superposición**: aplicamos $X$ en $q_2$ y $H^{\\otimes 2}$ en $(q_1, q_0)$, obteniendo $\\frac{1}{2}(|0\\rangle + |1\\rangle)_{q_1} \\otimes (|0\\rangle + |1\\rangle)_{q_0} \\otimes |1\\rangle_{q_2}$.\n"
                            "2. **Potencias controladas $c\\text{-}S^{2^j}$**: aplicamos $c\\text{-}S^1$ controlado por $q_0$ (`cp(pi/2, 0, 2)`) y $c\\text{-}S^2 = c\\text{-}Z$ controlado por $q_1$ (`cp(pi, 1, 2)`). Como $q_2 = |1\\rangle$ es autoestado con fase $e^{i\\pi/2}$, la fase retrocede separablemente a los controles: $q_1$ recibe $e^{i\\pi} = -1$ (quedando en $|-\\rangle$) y $q_0$ recibe $e^{i\\pi/2} = i$ (quedando en $|+i\\rangle = \\frac{|0\\rangle + i|1\\rangle}{\\sqrt{2}}$). Expandiendo el producto tensorial $\\frac{1}{2}(|0\\rangle - |1\\rangle)_{q_1}\\otimes(|0\\rangle + i|1\\rangle)_{q_0} = \\frac{1}{2}(|00\\rangle + i|01\\rangle - |10\\rangle - i|11\\rangle) = \\frac{1}{2}\\sum_{k=0}^3 e^{2\\pi i (1/4) k}|k\\rangle$ coincide exactamente con $\\text{QFT}_2|01\\rangle$.\n"
                            "3. **QFT inversa de 2 qubits**: la $\\text{QFT}_2$ directa sobre $|q_1 q_0\\rangle$ ejecuta `h(1); cp(pi/2, 0, 1); h(0); swap(0, 1)`, por lo que su operador adjunto exacto $\\text{QFT}_2^\\dagger$ invierte el orden ejecutando `swap(0, 1)` seguido de `h(0)`, `cp(-pi/2, 0, 1)` y `h(1)`. Al ejecutarse sobre el estado retrocedido, `h(0)` proyecta $q_0$ a $|1\\rangle$, `cp(-pi/2, 0, 1)` cancela el factor $i$ de $q_1$ y `h(1)` colapsa $q_1$ a $|0\\rangle$, produciendo el estado global $|q_2 q_1 q_0\\rangle = |101\\rangle$ con probabilidad `1.0000` y recuperando exactamente $\\hat{\\varphi} = 1 / 2^2 = 0.25$.\n\n"
                            "En el código y el ejemplo resuelto de esta sección validamos simultáneamente en `Qiskit` y `NumPy`: (a) este circuito QPE de 2 qubits sobre $S|1\\rangle$, (b) la equivalencia numérica exacta de $\\text{QFT}_3|101\\rangle$ frente a las amplitudes analíticas $\\frac{1}{\\sqrt{8}} e^{2\\pi i \\cdot 5 k / 8}$ y `np.fft.ifft`, y (c) el posprocesamiento clásico de Shor para $N = 15, a = 7, r = 4$."
                        ),
                        en=(
                            "Let us trace analytically with full statevector precision how **Quantum Phase Estimation (QPE)** extracts eigenphase $\\varphi = 1/4$ from $S|1\\rangle = i|1\\rangle = e^{2\\pi i (1/4)}|1\\rangle$ using $t = 2$ counting qubits ($q_0$ as LSB, $q_1$ as MSB) and $1$ target qubit ($q_2 = |1\\rangle$):\n"
                            "1. **Initialization & superposition**: applying $X$ on $q_2$ and $H^{\\otimes 2}$ on $(q_1, q_0)$ yields $\\frac{1}{2}(|0\\rangle + |1\\rangle)_{q_1} \\otimes (|0\\rangle + |1\\rangle)_{q_0} \\otimes |1\\rangle_{q_2}$.\n"
                            "2. **Controlled powers $c\\text{-}S^{2^j}$**: we apply $c\\text{-}S^1$ controlled by $q_0$ (`cp(pi/2, 0, 2)`) and $c\\text{-}S^2 = c\\text{-}Z$ controlled by $q_1$ (`cp(pi, 1, 2)`). Since $q_2 = |1\\rangle$ is an eigenstate with phase $e^{i\\pi/2}$, phase kickback writes $e^{i\\pi} = -1$ onto $q_1$ (leaving $|-\\rangle$) and $e^{i\\pi/2} = i$ onto $q_0$ (leaving $|+i\\rangle = \\frac{|0\\rangle + i|1\\rangle}{\\sqrt{2}}$). Expanding the tensor product $\\frac{1}{2}(|0\\rangle - |1\\rangle)_{q_1}\\otimes(|0\\rangle + i|1\\rangle)_{q_0} = \\frac{1}{2}(|00\\rangle + i|01\\rangle - |10\\rangle - i|11\\rangle) = \\frac{1}{2}\\sum_{k=0}^3 e^{2\\pi i (1/4)k}|k\\rangle$ matches $\\text{QFT}_2|01\\rangle$ identically.\n"
                            "3. **2-qubit inverse QFT**: forward $\\text{QFT}_2$ on $|q_1 q_0\\rangle$ runs `h(1); cp(pi/2, 0, 1); h(0); swap(0, 1)`, so its exact unitary adjoint $\\text{QFT}_2^\\dagger$ reverses the gate order by running `swap(0, 1)` followed by `h(0)`, `cp(-pi/2, 0, 1)`, and `h(1)`. After swapping, `h(0)` maps $q_0$ to $|1\\rangle$, `cp(-pi/2, 0, 1)` cancels the $i$ phase on $q_1$, and `h(1)` collapses $q_1$ to $|0\\rangle$, yielding the full 3-qubit state `|q2 q1 q0⟩ = |101⟩` with probability `1.0000` and recovering $\\hat{\\varphi} = 1 / 2^2 = 0.25$ cleanly.\n\n"
                            "In the code and worked verification below, we simultaneously validate in `Qiskit` and `NumPy`: (a) this 2-qubit QPE circuit on $S|1\\rangle$, (b) that the 3-qubit QFT circuit acting on $|101\\rangle = |5\\rangle$ matches the analytical Fourier amplitudes $\\frac{1}{\\sqrt{8}} e^{2\\pi i \\cdot 5k/8}$ and scaled `np.fft.ifft` to machine precision, and (c) Shor's classical post-processing for $N=15, a=7, r=4$ via $\\gcd(7^{4/2} \\pm 1, 15)$."
                        ),
                    ),
                    equations=[
                        r"S|1\rangle = e^{2\pi i (1/4)}|1\rangle \xrightarrow{\text{QPE (2 bits)}} |q_1 q_0\rangle = |01\rangle \implies \hat{\varphi} = \frac{1}{2^2} = 0.25",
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
                        "qc.h(0); qc.cp(-math.pi / 2, 0, 1); qc.h(1)\n"
                        "probs = Statevector.from_instruction(qc).probabilities_dict()\n"
                        "print('Exact QPE probabilities (|q2 q1 q0>):', {k: round(float(v), 4) for k, v in probs.items() if v > 1e-6})\n"
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · QPE sobre S|1⟩, QFT₃|101⟩ vs. FFT y Postproceso de Shor (N=15)",
                            en="Worked Example · QPE on S|1⟩, QFT₃|101⟩ vs. FFT & Shor Post-Processing (N=15)",
                        ),
                        problem=BiText(
                            es="Verifica numéricamente: (a) que QPE de 2 bits sobre $S|1\\rangle$ produce `|q2 q1 q0⟩ = |101⟩` ($\\hat{\\varphi}=0.25$), (b) que el circuito `QFT₃` sobre $|101\\rangle = |5\\rangle$ coincide con la DFT inversa unitaria de `NumPy`, y (c) que $N=15, a=7, r=4$ factoriza $15 = 3 \\times 5$.",
                            en="Verify numerically: (a) 2-bit QPE on $S|1\\rangle$ yields `|q2 q1 q0⟩ = |101⟩` ($\\hat{\\varphi}=0.25$), (b) the `QFT₃` circuit on $|101\\rangle = |5\\rangle$ matches `NumPy`'s unitary inverse DFT, and (c) $N=15, a=7, r=4$ factors $15 = 3 \\times 5$.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Retroceso de fase en QPE de 2 bits sobre S|1⟩", en="Step 1 · Phase kickback in 2-bit QPE on S|1⟩"),
                                explanation=BiText(
                                    es="Con $q_2=|1\\rangle$, las potencias $c\\text{-}S$ ($q_0$) y $c\\text{-}S^2$ ($q_1$) preparan $\\frac{1}{2}\\sum_{k=0}^3 e^{2\\pi i k/4}|k\\rangle$. Al aplicar $\\text{QFT}_2^\\dagger$, `q1q0` colapsa al 100% en `'01'` ($k=1 \\implies \\hat{\\varphi}=1/4$).",
                                    en="With $q_2=|1\\rangle$, controlled $S$ ($q_0$) and $S^2$ ($q_1$) prepare $\\frac{1}{2}\\sum_{k=0}^3 e^{2\\pi i k/4}|k\\rangle$. Applying $\\text{QFT}_2^\\dagger$ collapses `q1q0` to `'01'` at probability 1.0 ($\\hat{\\varphi}=1/4$).",
                                ),
                                equation=r"\text{QFT}_2^\dagger\!\left(\frac{1}{2}\sum_{k=0}^{3} e^{2\pi i k/4}|k\rangle\right) = |01\rangle_{q_1 q_0}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Equivalencia exacta entre circuito QFT₃|101⟩ y FFT unitaria", en="Step 2 · Exact equivalence between QFT₃|101⟩ circuit and unitary FFT"),
                                explanation=BiText(
                                    es="Construyendo la QFT de 3 qubits con Hadamards desde $q_2$ hacia $q_0$, fases controladas $CR_2, CR_3$ y `swap(0, 2)`, el vector de estado sobre $|101\\rangle$ ($x=5$) iguala $\\frac{1}{\\sqrt{8}} e^{2\\pi i \\cdot 5 k / 8} = \\sqrt{8}\\cdot\\operatorname{ifft}(\\vec{e}_5)_k$.",
                                    en="Building the 3-qubit QFT from $q_2$ down to $q_0$ with $CR_2, CR_3$ and `swap(0, 2)`, the statevector on $|101\\rangle$ ($x=5$) equals $\\frac{1}{\\sqrt{8}} e^{2\\pi i \\cdot 5 k / 8} = \\sqrt{8}\\cdot\\operatorname{ifft}(\\vec{e}_5)_k$ identically.",
                                ),
                                equation=r"(\text{QFT}_3 |5\rangle)_k = \frac{1}{\sqrt{8}} e^{2\pi i \cdot 5 k / 8}, \qquad |(\text{QFT}_3 |5\rangle)_k|^2 = \frac{1}{8}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Extracción clásica de factores para N=15, a=7, r=4", en="Step 3 · Classical factor extraction for N=15, a=7, r=4"),
                                explanation=BiText(
                                    es="Para $a=7, N=15$, la órbita modular es $7^1\\equiv 7, 7^2\\equiv 4, 7^3\\equiv 13, 7^4\\equiv 1 \\pmod{15}$, dando orden par $r=4$ con $7^2 \\equiv 4 \\not\\equiv -1$. Calculando $\\gcd(49-1, 15)=3$ y $\\gcd(49+1, 15)=5$ factorizamos $15$.",
                                    en="For $a=7, N=15$, the modular orbit is $7^1\\equiv 7, 7^2\\equiv 4, 7^3\\equiv 13, 7^4\\equiv 1 \\pmod{15}$, giving even order $r=4$ with $7^2 \\equiv 4 \\not\\equiv -1$. Computing $\\gcd(48, 15)=3$ and $\\gcd(50, 15)=5$ factors $15$.",
                                ),
                                equation=r"\gcd(7^{4/2} - 1, 15) = \gcd(48, 15) = 3, \qquad \gcd(7^{4/2} + 1, 15) = \gcd(50, 15) = 5",
                            ),
                        ],
                        result=BiText(
                            es="QPE recupera exactamente φ=0.25 (P(|101⟩)=1.0000), QFT₃|101⟩ coincide con la DFT inversa unitaria dentro de 1e-12, y Shor con r=4 entrega los factores 3 y 5 de N=15.",
                            en="QPE recovers exact φ=0.25 (P(|101⟩)=1.0000), QFT₃|101⟩ matches the unitary inverse DFT within 1e-12, and Shor with r=4 yields factors 3 and 5 of N=15.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import Statevector\n\n"
                            "# 1) Verify 2-qubit QPE on S|1> = exp(2*pi*i/4)|1>\n"
                            "qc_qpe = QuantumCircuit(3)\n"
                            "qc_qpe.x(2)\n"
                            "qc_qpe.h([0, 1])\n"
                            "qc_qpe.cp(math.pi / 2, 0, 2)\n"
                            "qc_qpe.cp(math.pi, 1, 2)\n"
                            "qc_qpe.swap(0, 1)\n"
                            "qc_qpe.h(0); qc_qpe.cp(-math.pi / 2, 0, 1); qc_qpe.h(1)\n"
                            "probs_qpe = Statevector.from_instruction(qc_qpe).probabilities_dict()\n"
                            "assert abs(probs_qpe.get('101', 0.0) - 1.0) < 1e-10\n"
                            "print(f'QPE P(|101>) = {probs_qpe[\"101\"]:.6f}, phi_hat = {1/4:.4f}')\n\n"
                            "# 2) Verify 3-qubit QFT on |101> (x=5) vs analytical & numpy.fft.ifft\n"
                            "qc_qft = QuantumCircuit(3)\n"
                            "qc_qft.x(0); qc_qft.x(2)  # |q2 q1 q0> = |101> = 5\n"
                            "qc_qft.h(2); qc_qft.cp(math.pi / 2, 1, 2); qc_qft.cp(math.pi / 4, 0, 2)\n"
                            "qc_qft.h(1); qc_qft.cp(math.pi / 2, 0, 1)\n"
                            "qc_qft.h(0)\n"
                            "qc_qft.swap(0, 2)\n"
                            "sv_qft = Statevector.from_instruction(qc_qft).data\n"
                            "basis_vec = np.zeros(8, dtype=complex); basis_vec[5] = 1.0\n"
                            "expected_ifft = np.sqrt(8) * np.fft.ifft(basis_vec)\n"
                            "assert np.allclose(sv_qft, expected_ifft, atol=1e-10)\n"
                            "print(f'QFT_3|101> matches unitary ifft within {np.max(np.abs(sv_qft - expected_ifft)):.2e}')\n\n"
                            "# 3) Verify Shor post-processing for N=15, a=7, r=4\n"
                            "N, a, r = 15, 7, 4\n"
                            "assert pow(a, r, N) == 1\n"
                            "p, q = math.gcd(a ** (r // 2) - 1, N), math.gcd(a ** (r // 2) + 1, N)\n"
                            "assert p * q == N and 1 < p < N and 1 < q < N\n"
                            "print(f'Shor N={N}, a={a}, r={r} -> factors {p} x {q}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Trampas Frecuentes en QFT, QPE y Coste Real de Shor",
                        en="4. Common QFT/QPE Pitfalls & Real Resource Cost of Shor's Algorithm",
                    ),
                    body=BiText(
                        es=(
                            "Llevar la QFT, QPE y el algoritmo de Shor de la pizarra a simuladores reales y hardware tolerante a fallos exige evitar cuatro trampas críticas:\n\n"
                            "* **Olvidar el SWAP de inversión de bits (trampa little-endian)**: la escalera de compuertas Hadamard y $CR_m$ emite el bit más significativo en el extremo opuesto del registro respecto a la entrada. Si omites la capa final de $\\lfloor n/2 \\rfloor$ compuertas `SWAP` (y tampoco permutas el orden de bits al leer el diccionario clásico), los índices medidos aparecen **bit-reversed** (por ejemplo `'110'` en lugar de `'011'`). En compilación práctica suele evitarse el coste de compuertas `SWAP` físicas reetiquetando simplemente los cables en software clásico antes de ejecutar las fracciones continuas.\n"
                            "* **Fuga espectral en QPE para fases no diádicas**: cuando la eigenfase verdadera $\\varphi$ no es un múltiplo exacto $m / 2^t$, el pico de probabilidad se reparte sobre varios enteros cercanos a $2^t \\varphi$ con colas tipo $\\operatorname{sinc}^2$. Un error común es usar únicamente $t = n$ qubits de conteo para esperar $n$ bits de precisión; por la cota del núcleo de Dirichlet, sin los $p = \\lceil \\log_2(2 + 1/(2\\varepsilon)) \\rceil$ qubits auxiliares extra la probabilidad de fallo supera el $50\\%$ en el peor caso (cuando $\\varphi$ cae justo a mitad de camino entre dos enteros).\n"
                            "* **Aritmética modular como cuello de botella dominante**: aunque la QFT cuesta solo $O(n^2)$ puertas (o $O(n\\log n)$ en AQFT), en el algoritmo de Shor el $99\\%$ de las compuertas y de la profundidad pertenece al oráculo aritmético $U_a|y\\rangle = |ay \\bmod N\\rangle$, que requiere sumadores cuánticos reversibles (Cuccaro o Draper en dominio Fourier) y multiplicadores modulares controlados con coste total $O(n^3)$ compuertas Toffoli / $T$ (o $O(n^2 \\log n)$ con aritmética rápida).\n"
                            "* **Presupuesto físico realista para RSA-2048**: frente al algoritmo clásico subexponencial más rápido (**GNFS**, *General Number Field Sieve*, con coste $L_N[1/3, (64/9)^{1/3}] \\approx 2^{112}$ operaciones para $2048$ bits), Shor logra tiempo polinomial $O((\\log N)^3)$. Sin embargo, factorizar RSA-2048 requiere miles de **qubits lógicos** (~2048–4099 qubits lógicos con acumuladores en ventana y QFT aproximada). En el estudio actualizado de Craig Gidney (2025) con código de superficie (*Surface Code*, tasa de error físico $10^{-3}$ y tiempo de ciclo $1\\,\\mu\\text{s}$), el requisito físico asciende a **del orden de un millón ($\\sim 10^6$) de qubits físicos ruidosos** operando durante varias horas mediante destilación de estados mágicos, demostrando por qué RSA sigue seguro frente a procesadores NISQ actuales pero exige migración a criptografía post-cuántica antes de la madurez fault-tolerant."
                        ),
                        en=(
                            "Moving QFT, QPE, and Shor's algorithm from blackboard derivations to real simulators and fault-tolerant architectures requires avoiding four classic engineering pitfalls:\n\n"
                            "* **Forgetting the terminal bit-reversal SWAPs (`little-endian` trap)**: the standard cascade of Hadamards and controlled rotations $CR_m$ emits Fourier bits in reversed significance order compared to the input register. Omitting the final $\\lfloor n/2 \\rfloor$ `SWAP` gates without classically reversing bit labels scrambles measured integers (for instance reading `'110'` instead of `'011'`). In real QPU compilation, practitioners routinely omit physical `SWAP` gates altogether and simply reverse the wire-to-bit permutation in classical post-processing before running continued fractions.\n"
                            "* **Spectral leakage in QPE for non-dyadic phases**: whenever the true eigenphase $\\varphi$ is not an exact binary fraction $m / 2^t$, probability spreads across adjacent integers near $2^t \\varphi$ with $\\operatorname{sinc}^2$ sidelobes. A common mistake is allocating only $t = n$ counting qubits while expecting $n$-bit accuracy; by the Dirichlet kernel bound, without $p = \\lceil \\log_2(2 + 1/(2\\varepsilon)) \\rceil$ extra precision ancillas, worst-case failure exceeds $50\\%$ when $\\varphi$ lands halfway between two grid points.\n"
                            "* **Modular arithmetic dominates gate depth**: although QFT itself needs only $O(n^2)$ gates (or $O(n\\log n)$ via AQFT), over $99\\%$ of Shor's circuit gate count and depth comes from implementing controlled modular multiplication $U_a|y\\rangle = |ay \\bmod N\\rangle$ via reversible Cuccaro ripple-carry or Draper Fourier adders, requiring $O(n^3)$ Toffoli / $T$ gates (or $O(n^2 \\log n)$ with fast multiplication).\n"
                            "* **Realistic fault-tolerant budget for RSA-2048**: whereas the fastest known classical algorithm (**GNFS**, General Number Field Sieve) scales subexponentially as $L_N[1/3, (64/9)^{1/3}] \\approx 2^{112}$ operations at 2048 bits, Shor achieves polynomial $O((\\log N)^3)$ scaling. Nevertheless, factoring RSA-2048 requires roughly $2048$–$4099$ error-corrected **logical** qubits using windowed modular arithmetic and approximate QFT. Under Craig Gidney's updated 2025 Surface Code resource estimates ($10^{-3}$ physical gate error, $1\\,\\mu\\text{s}$ code cycle), this translates to roughly **one million ($\\sim 10^6$) noisy physical qubits** operating for hours with magic-state distillation, confirming why NISQ hardware cannot break RSA today while motivating timely migration to post-quantum cryptography."
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-qpe-precision",
                        prompt=BiText(
                            es="Si ejecutas QPE con t = 4 qubits de conteo y obtienes el entero k = 6 tras invertir los bits correctamente, ¿qué fase φ ∈ [0, 1) estimaste?",
                            en="If you run QPE with t = 4 counting qubits and measure integer k = 6 after proper bit order, what eigenphase φ ∈ [0, 1) is estimated?",
                        ),
                        options=[
                            BiText(es="φ = 6 / 4 = 1.50 usando la razón directa entre k y el total t de qubits", en="φ = 6 / 4 = 1.50 taking the direct ratio k / t of register size"),
                            BiText(es="φ = 4 / 6 = 0.667 al normalizar t respecto al valor binario medido", en="φ = 4 / 6 = 0.667 normalizing t by the measured binary integer"),
                            BiText(es="φ = 6 / 16 = 0.375 dividiendo k entre 2^t", en="φ = 6 / 16 = 0.375 dividing k by dimension 2^t"),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="La estimación siempre divide el entero medido k entre 2^t = 2⁴ = 16: 6/16 = 0.375.",
                            en="QPE estimates φ = k / 2^t = 6 / 16 = 0.375.",
                        ),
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
                        verify_kind="circuit_state",
                        verify_params={
                            "expected_outcomes": ["000", "001", "010", "011", "100", "101", "110", "111"],
                            "min_combined_prob": 0.99,
                            "min_nonzero_states": 8,
                        },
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
                    tier2_prompt=BiText(
                        es="Justifica de dónde sale la suma exacta n(n+1)/2 ∈ O(n²) en la QFT exacta de n qubits:",
                        en="Justify where the exact n(n+1)/2 ∈ O(n²) gate count comes from in exact n-qubit QFT:",
                    ),
                    tier2_options=[
                        BiText(
                            es="Cada etapa j ejecuta n puertas Hadamard en paralelo multiplicadas por log₂(n) swaps locales",
                            en="Each stage applies n parallel Hadamards multiplied by log₂(n) local SWAP gates",
                        ),
                        BiText(
                            es="La QFT aplica 1 Hadamard + (n - j - 1) rotaciones controladas sobre el qubit j, sumando ∑_{k=1}^n k = n(n+1)/2",
                            en="Stage j runs 1 Hadamard plus (n - j - 1) controlled phases on qubit j, summing ∑_{k=1}^n k = n(n+1)/2",
                        ),
                        BiText(
                            es="El coste es lineal n porque las rotaciones pequeñas se pueden omitir en la definición exacta",
                            en="Gate count is strictly linear O(n) because small controlled rotations are absent in exact QFT",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Al descender de q_{n-1} a q_0, el número de rotaciones controladas decae aritméticamente n-1, n-2, ..., 0, dando O(n²) (o O(n log n) al truncar fases < 2π/2^m).",
                        en="From q_{n-1} down to q_0, controlled-phase counts descend arithmetically (n-1, n-2, ..., 0), totaling O(n²).",
                    ),
                ),
                QuizQuestion(
                    id="q2-shor-core",
                    prompt=BiText(
                        es="¿Qué subrutina cuántica dentro del algoritmo de Shor aporta la ventaja exponencial frente al mejor algoritmo clásico conocido?",
                        en="Which quantum subroutine inside Shor's algorithm provides the exponential speedup?",
                    ),
                    options=[
                        BiText(es="Probar simultáneamente todos los divisores candidatos con Hadamard", en="Evaluating every candidate divisor in parallel and reading them out"),
                        BiText(es="Aplicar búsqueda no estructurada de Grover sobre los √N divisores", en="Running unstructured Grover search over all √N trial divisors"),
                        BiText(es="Optimizar el máximo común divisor con capas variacionales QAOA", en="Optimizing greatest common divisor steps via variational QAOA"),
                        BiText(es="Encontrar el período r de f(x) = aˣ mod N mediante QPE y QFT⁻¹", en="Finding the order/period r of f(x) = aˣ mod N via QPE and QFT⁻¹"),
                    ],
                    correct_index=3,
                    misconception_tag="parallelism-myth",
                    explanation=BiText(
                        es="Shor reduce la factorización a hallar el orden r de a mod N; la interferencia de QFT concentra la probabilidad en múltiplos de 2ⁿ/r.",
                        en="Shor reduces factoring to order-finding mod N; QFT interference concentrates amplitude at integer multiples of 2ⁿ/r.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): Aunque no conocemos de antemano ningún autoestado |u_s⟩ de la multiplicación modular U_a|y⟩ = |ay mod N⟩, ¿por qué QPE logra extraer s/r?",
                        en="Tier 2 (Reasoning): Even though we cannot prepare a single eigenstate |u_s⟩ of modular multiplication U_a|y⟩ = |ay mod N⟩ in advance, why does QPE still recover s/r?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque el estado trivial |1⟩ coincide exactamente con una superposición uniforme de los r autoestados |u_s⟩, entregando cada s/r al azar con igual probabilidad 1/r",
                            en="Because the trivial state |1⟩ equals an exact uniform superposition of all r eigenstates |u_s⟩, projecting QPE onto a random s/r with equal probability 1/r",
                        ),
                        BiText(
                            es="Porque QFT aplica un filtro clásico sobre el módulo N que fuerza a todos los enteros coprimos a compartir un único autovalor fijo e^{2πi/N}",
                            en="Because QFT applies a classical modular filter forcing every coprime integer to share a single fixed eigenvalue e^{2πi/N}",
                        ),
                        BiText(
                            es="Porque el registro de conteo mide directamente los r factores primos de N en una única iteración antes de ejecutar la QFT inversa",
                            en="Because the counting register directly reads out all r prime divisors of N in one shot prior to executing inverse QFT",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Al verificar ∑_{s=0}^{r-1} |u_s⟩ / √r = |1⟩ por ortogonalidad de raíces de la unidad, QPE sobre |1⟩ muestrea s/r uniformemente y fracciones continuas recupera r.",
                        en="Because ∑_{s=0}^{r-1} |u_s⟩ / √r = |1⟩ by roots-of-unity orthogonality, running QPE on |1⟩ samples s/r uniformly and continued fractions recovers r.",
                    ),
                ),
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
                    misconception_tag="little-endian",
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
                        BiText(es="Eliminamos la QFT inversa para evitar dispersión espectral alrededor del pico k", en="Drop inverse QFT entirely to avoid spectral sidelobes around peak k"),
                        BiText(es="Reemplazamos todas las potencias exponenciales U^{2^k} por una única U controlada", en="Replace all exponential powers U^{2^k} with one single controlled U gate"),
                        BiText(es="Añadimos p = ⌈log₂(2 + 1/(2ε))⌉ qubits extra de conteo", en="Append p = ⌈log₂(2 + 1/(2ε))⌉ extra counting qubits"),
                        BiText(es="Medimos el registro propio |u⟩ en base X antes de completar las rotaciones", en="Measure eigenstate register |u⟩ in X basis prior to completing rotations"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Cada qubit auxiliar adicional duplica la resolución angular y acota exponencialmente las colas espectrales de la QFT⁻¹ lejos del entero más cercano a 2^t φ.",
                        en="Extra counting qubits shrink spectral leakage quadratically toward the nearest integer approximant of 2^t φ.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-algo-qft-gate-count",
                    prompt=BiText(
                        es="Para construir la Transformada Cuántica de Fourier exacta sobre $n = {n}$ qubits (sin contar la capa final de $\\lfloor n/2 \\rfloor$ compuertas SWAP), ¿cuántas compuertas elementales totales (Hadamard y rotaciones de fase controlada $CR_m$) requiere la fórmula $n(n+1)/2$?",
                        en="To synthesize the exact Quantum Fourier Transform on $n = {n}$ qubits (excluding the final $\\lfloor n/2 \\rfloor$ SWAP gates), how many elementary gates total (Hadamards plus controlled phase rotations $CR_m$) are required by $n(n+1)/2$?",
                    ),
                    unit="gates",
                    numeric_answer=10.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$G_{{\\text{{QFT}}}} = \\frac{{n(n+1)}}{{2}}$",
                        en="$G_{{\\text{{QFT}}}} = \\frac{{n(n+1)}}{{2}}$",
                    ),
                    explanation=BiText(
                        es="Cada qubit $j$ recibe $1$ Hadamard y $n-j$ rotaciones controladas, sumando $\\frac{{{n}({n}+1)}}{{2}}$ compuertas en total.",
                        en="Each wire $j$ receives $1$ Hadamard and $n-j$ controlled rotations, summing to $\\frac{{{n}({n}+1)}}{{2}}$ elementary gates.",
                    ),
                    variants=[
                        NumericVariant(params={"n": 4}, numeric_answer=10.0),
                        NumericVariant(params={"n": 8}, numeric_answer=36.0),
                        NumericVariant(params={"n": 12}, numeric_answer=78.0),
                    ],
                ),
                NumericQuestion(
                    id="num-algo-qpe-dyadic",
                    prompt=BiText(
                        es="Ejecutas Estimación de Fase Cuántica (QPE) con $t = {t}$ qubits de conteo y, tras ordenar los bits correctamente, lees el entero $k = {k}$. ¿Cuál es la eigenfase estimada $\\hat{{\\varphi}} = k / 2^{{t}}$?",
                        en="You run Quantum Phase Estimation (QPE) with $t = {t}$ counting qubits and, after proper bit ordering, measure integer $k = {k}$. What is the estimated eigenphase $\\hat{{\\varphi}} = k / 2^{{t}}$?",
                    ),
                    unit="cycles",
                    numeric_answer=0.375,
                    tolerance=0.001,
                    formula_hint=BiText(
                        es="$\\hat{{\\varphi}} = \\frac{{k}}{{2^{{t}}}}$",
                        en="$\\hat{{\\varphi}} = \\frac{{k}}{{2^{{t}}}}$",
                    ),
                    explanation=BiText(
                        es="Con $t = {t}$ qubits de resolución, el espacio de conteo tiene $2^{{{t}}}$ niveles discretos, por lo que $k = {k}$ corresponde a $\\hat{{\\varphi}} = {k} / 2^{{{t}}}$.",
                        en="With $t = {t}$ counting qubits, the phase grid has $2^{{{t}}}$ discrete levels, so $k = {k}$ maps to $\\hat{{\\varphi}} = {k} / 2^{{{t}}}$.",
                    ),
                    variants=[
                        NumericVariant(params={"t": 4, "k": 6}, numeric_answer=0.375),
                        NumericVariant(params={"t": 5, "k": 10}, numeric_answer=0.3125),
                        NumericVariant(params={"t": 3, "k": 5}, numeric_answer=0.625),
                    ],
                ),
                NumericQuestion(
                    id="num-algo-shor-order",
                    prompt=BiText(
                        es="En el algoritmo de Shor factorizamos $N = {N}$ usando la semilla coprima $a = {a}$, cuyo orden multiplicativo cuántico resulta ser par e igual a $r = {r}$. Calcula el factor no trivial obtenido mediante $\\gcd(a^{{r/2}} - 1, N)$.",
                        en="In Shor's algorithm we factor $N = {N}$ using coprime seed $a = {a}$, whose quantumly recovered multiplicative order is even and equal to $r = {r}$. Compute the nontrivial factor given by $\\gcd(a^{{r/2}} - 1, N)$.",
                    ),
                    unit="factor",
                    numeric_answer=3.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$p = \\gcd(a^{{r/2}} - 1,\\; N)$",
                        en="$p = \\gcd(a^{{r/2}} - 1,\\; N)$",
                    ),
                    explanation=BiText(
                        es="Como $a^{{{r}}} \\equiv 1 \\pmod{{{N}}}$ y ${r}$ es par, $a^{{{r}/2}} - 1$ comparte un divisor propio con $N = {N}$ que se extrae por el algoritmo de Euclides $\\gcd({a}^{{{r}/2}} - 1, {N})$.",
                        en="Since $a^{{{r}}} \\equiv 1 \\pmod{{{N}}}$ and ${r}$ is even, $a^{{{r}/2}} - 1$ shares a proper divisor with $N = {N}$ extracted by Euclid's $\\gcd({a}^{{{r}/2}} - 1, {N})$.",
                    ),
                    variants=[
                        NumericVariant(params={"N": 15, "a": 7, "r": 4}, numeric_answer=3.0),
                        NumericVariant(params={"N": 21, "a": 2, "r": 6}, numeric_answer=7.0),
                        NumericVariant(params={"N": 35, "a": 2, "r": 12}, numeric_answer=7.0),
                    ],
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
                    title="IBM Quantum Learning: Phase Estimation & Shor's Algorithm",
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
                        es=(
                            "En el algoritmo de búsqueda no estructurada de Grover consideramos un espacio de búsqueda de $N = 2^n$ elementos $\\{0, \\dots, N-1\\}$ con un subconjunto desconocido $W$ de $M = |W|$ soluciones marcadas ($1 \\le M < N$). Aunque el espacio de Hilbert completo $\\mathcal{H} = (\\mathbb{C}^2)^{\\otimes n}$ tiene dimensión exponencial $2^n$, la dinámica entera del operador de Grover permanece confinada dentro de un **subespacio bidimensional invariante** $\\mathcal{V}_2 = \\operatorname{span}\\{|w_\\perp\\rangle, |w\\rangle\\}$, definido por las dos superposiciones normalizadas y ortogonales:\n"
                            "$$|w\\rangle = \\frac{1}{\\sqrt{M}}\\sum_{x \\in W} |x\\rangle, \\qquad |w_\\perp\\rangle = \\frac{1}{\\sqrt{N-M}}\\sum_{x \\notin W} |x\\rangle.$$\n"
                            "El estado uniforme inicial $|s\\rangle = H^{\\otimes n}|0^n\\rangle = \\frac{1}{\\sqrt{N}}\\sum_{x=0}^{N-1}|x\\rangle$ se descompone exactamente en esta base ortonormal mediante el ángulo $\\theta \\in (0, \\pi/2)$ definido por $\\sin\\theta = \\sqrt{M/N}$ y $\\cos\\theta = \\sqrt{(N-M)/N}$:\n"
                            "$$|s\\rangle = \\cos\\theta\\,|w_\\perp\\rangle + \\sin\\theta\\,|w\\rangle.$$\n"
                            "Cada iteración de Grover $G = D \\cdot O$ compone exactamente **dos reflexiones unitarias** dentro de $\\mathcal{V}_2$. Primero, el **oráculo de fase** $O = I - 2\\sum_{x\\in W}|x\\rangle\\langle x|$ actúa sobre $\\mathcal{V}_2$ como $O|w_\\perp\\rangle = |w_\\perp\\rangle$ y $O|w\\rangle = -|w\\rangle$: geométricamente es la reflexión especular respecto al eje $|w_\\perp\\rangle$. Segundo, el **operador difusor** $D = 2|s\\rangle\\langle s| - I = H^{\\otimes n}(2|0^n\\rangle\\langle 0^n| - I)H^{\\otimes n}$ fija $|s\\rangle$ e invierte la dirección ortogonal $|s_\\perp\\rangle$: es la reflexión respecto al eje $|s\\rangle$. En términos de amplitudes individuales $a_x$, $D(\\sum_x a_x|x\\rangle) = \\sum_x (2\\mu - a_x)|x\\rangle$ donde $\\mu = \\frac{1}{N}\\sum_x a_x$, recibiendo por ello el nombre intuitivo de **inversión respecto a la media**.\n\n"
                            "Por geometría euclidiana elemental en el plano real $\\mathbb{R}^2$, el producto de dos reflexiones cuyos ejes forman un ángulo $\\theta$ produce una **rotación pura de ángulo $2\\theta$** hacia el segundo eje. Así, $G|s\\rangle = \\cos(3\\theta)|w_\\perp\\rangle + \\sin(3\\theta)|w\\rangle$, y tras $k$ iteraciones consecutivas el vector de estado es $G^k|s\\rangle = \\cos((2k+1)\\theta)|w_\\perp\\rangle + \\sin((2k+1)\\theta)|w\\rangle$. ¿Por qué la dinámica nunca escapa al complemento ortogonal $\\mathcal{V}_2^\\perp$ de dimensión $N-2$? Todo vector $|\\phi\\rangle \\in \\mathcal{V}_2^\\perp$ cumple $\\langle x | \\phi \\rangle = 0$ en promedio sobre $W$ y $W^c$ por separado y $\\langle s | \\phi \\rangle = 0$, de modo que $O|\\phi\\rangle = |\\phi\\rangle$ (cuando $|\\phi\\rangle$ tiene soporte equilibrado dentro de cada bloque ortogonal) y $D|\\phi\\rangle = -|\\phi\\rangle$: tanto $O$ como $D$ preservan $\\mathcal{V}_2$ y $\\mathcal{V}_2^\\perp$ de forma estrictamente invariante ($O^2 = D^2 = I$). La probabilidad de medir una solución marcada es $P_k = \\sin^2((2k+1)\\theta)$, que alcanza su máximo cerca de $1$ cuando $(2k+1)\\theta \\approx \\pi/2$, es decir, en $R = \\lfloor \\frac{\\pi}{4\\theta} \\rfloor \\approx \\lfloor \\frac{\\pi}{4}\\sqrt{N/M} \\rfloor$ consultas cuando $M \\ll N$."
                        ),
                        en=(
                            "In Grover's unstructured search algorithm, we consider a search domain of $N = 2^n$ items $\\{0, \\dots, N-1\\}$ containing an unknown subset $W$ of $M = |W|$ marked solutions ($1 \\le M < N$). Although the full Hilbert space $\\mathcal{H} = (\\mathbb{C}^2)^{\\otimes n}$ has exponential dimension $2^n$, the entire action of Grover's iterate remains strictly confined inside a **two-dimensional invariant subspace** $\\mathcal{V}_2 = \\operatorname{span}\\{|w_\\perp\\rangle, |w\\rangle\\}$, spanned by two normalized orthogonal superpositions:\n"
                            "$$|w\\rangle = \\frac{1}{\\sqrt{M}}\\sum_{x \\in W} |x\\rangle, \\qquad |w_\\perp\\rangle = \\frac{1}{\\sqrt{N-M}}\\sum_{x \\notin W} |x\\rangle.$$\n"
                            "The initial uniform superposition $|s\\rangle = H^{\\otimes n}|0^n\\rangle = \\frac{1}{\\sqrt{N}}\\sum_{x=0}^{N-1}|x\\rangle$ expands cleanly in this orthonormal basis via angle $\\theta \\in (0, \\pi/2)$ defined by $\\sin\\theta = \\sqrt{M/N}$ and $\\cos\\theta = \\sqrt{(N-M)/N}$:\n"
                            "$$|s\\rangle = \\cos\\theta\\,|w_\\perp\\rangle + \\sin\\theta\\,|w\\rangle.$$\n"
                            "Each Grover iterate $G = D \\cdot O$ composes **two unitary reflections** within $\\mathcal{V}_2$. First, the **phase oracle** $O = I - 2\\sum_{x\\in W}|x\\rangle\\langle x|$ acts on $\\mathcal{V}_2$ as $O|w_\\perp\\rangle = |w_\\perp\\rangle$ and $O|w\\rangle = -|w\\rangle$, reflecting across the $|w_\\perp\\rangle$ axis. Second, the **diffuser** $D = 2|s\\rangle\\langle s| - I = H^{\\otimes n}(2|0^n\\rangle\\langle 0^n| - I)H^{\\otimes n}$ leaves $|s\\rangle$ invariant while negating $|s_\\perp\\rangle$, reflecting across the $|s\\rangle$ axis. In the computational basis, $D(\\sum_x a_x|x\\rangle) = \\sum_x (2\\mu - a_x)|x\\rangle$ with mean $\\mu = \\frac{1}{N}\\sum_x a_x$, giving the well-known **inversion about the mean** interpretation.\n\n"
                            "By elementary planar Euclidean geometry, composing two reflections whose axes meet at angle $\\theta$ yields a **pure counter-clockwise rotation by $2\\theta$** toward $|w\\rangle$. Why does probability amplitude never leak out into the remaining $(N-2)$-dimensional orthogonal complement $\\mathcal{V}_2^\\perp$? Because both $O$ and $D$ satisfy $O^2 = D^2 = I$ and map $\\mathcal{V}_2$ onto itself (since $|s\\rangle \\in \\mathcal{V}_2$ and both $|w\\rangle, |w_\\perp\\rangle$ are eigenvectors of $O$ up to reflection inside $\\mathcal{V}_2$), unitarity enforces that $\\mathcal{V}_2^\\perp$ is simultaneously preserved as an invariant subspace whose amplitudes start at zero in $|s\\rangle$. Consequently, $G|s\\rangle = \\cos(3\\theta)|w_\\perp\\rangle + \\sin(3\\theta)|w\\rangle$, and after $k$ iterates $G^k|s\\rangle = \\cos((2k+1)\\theta)|w_\\perp\\rangle + \\sin((2k+1)\\theta)|w\\rangle$. Success probability $P_k = \\sin^2((2k+1)\\theta)$ peaks near $1$ when $(2k+1)\\theta \\approx \\pi/2$, yielding optimal iteration count $R = \\lfloor \\frac{\\pi}{4\\theta} \\rfloor \\approx \\lfloor \\frac{\\pi}{4}\\sqrt{N/M} \\rfloor$ for $M \\ll N$."
                        ),
                    ),
                    equations=[
                        r"G^k |s\rangle = \cos\!\big((2k+1)\theta\big)|w_\perp\rangle + \sin\!\big((2k+1)\theta\big)|w\rangle, \qquad \sin\theta = \sqrt{\frac{M}{N}}",
                        r"D(\vec{a})_x = 2\mu - a_x, \qquad \mu = \frac{1}{N}\sum_{y=0}^{N-1} a_y",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Subespacio Invariante 2D y Rotación Exacta G = D·O",
                            en="Formal Derivation · 2D Invariant Subspace & Exact Rotation Matrix G = D·O",
                        ),
                        summary=BiText(
                            es="Demostración matricial en la base {|w⊥⟩, |w⟩} de que el operador de Grover es una rotación plana de ángulo 2θ con autovalores e^{±2iθ}.",
                            en="Matrix proof in the {|w⊥⟩, |w⟩} basis showing that Grover's operator is a 2D planar rotation by angle 2θ with eigenvalues e^{±2iθ}.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Representación matricial del oráculo O en {|w⊥⟩, |w⟩}", en="Step 1 · Matrix representation of oracle O in {|w⊥⟩, |w⟩}"),
                                explanation=BiText(
                                    es="Como O invierte únicamente las amplitudes de los estados en W y fija los demás, O|w⊥⟩ = +|w⊥⟩ y O|w⟩ = -|w⟩; la restricción a V₂ es la matriz de Pauli Z.",
                                    en="Because O negates only marked basis states in W and fixes unmarked states, O|w⊥⟩ = +|w⊥⟩ and O|w⟩ = -|w⟩, so O|_{V₂} equals Pauli Z.",
                                ),
                                equation=r"O|_{V_2} = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Representación matricial del difusor D = 2|s⟩⟨s| - I", en="Step 2 · Matrix representation of diffuser D = 2|s⟩⟨s| - I"),
                                explanation=BiText(
                                    es="Sustituyendo |s⟩ = (cos θ, sin θ)^T en 2|s⟩⟨s| - I obtenemos la matriz simétrica de reflexión usando cos(2θ) = 2cos²θ - 1 y sin(2θ) = 2sinθ cosθ.",
                                    en="Substituting |s⟩ = (cos θ, sin θ)^T into 2|s⟩⟨s| - I yields the symmetric reflection matrix via cos(2θ) = 2cos²θ - 1 and sin(2θ) = 2sinθ cosθ.",
                                ),
                                equation=r"D|_{V_2} = 2\begin{pmatrix} \cos^2\theta & \sin\theta\cos\theta \\ \sin\theta\cos\theta & \sin^2\theta \end{pmatrix} - I = \begin{pmatrix} \cos(2\theta) & \sin(2\theta) \\ \sin(2\theta) & -\cos(2\theta) \end{pmatrix}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Producto G = D·O como rotación ortogonal R(2θ) y autovalores", en="Step 3 · Product G = D·O as orthogonal rotation R(2θ) and eigenvalues"),
                                explanation=BiText(
                                    es="Multiplicando D·O cambia el signo de la segunda columna de D, entregando la matriz de rotación estándar SO(2) de ángulo 2θ cuyos autovalores complejos son e^{±2iθ}.",
                                    en="Multiplying D·O flips the sign of D's second column, yielding the standard SO(2) rotation matrix by angle 2θ with complex eigenvalues e^{±2iθ}.",
                                ),
                                equation=r"G|_{V_2} = D|_{V_2} O|_{V_2} = \begin{pmatrix} \cos(2\theta) & -\sin(2\theta) \\ \sin(2\theta) & \cos(2\theta) \end{pmatrix}, \qquad \lambda_\pm = e^{\pm 2i\theta}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Iteración k-ésima y condición óptima de parada", en="Step 4 · k-th iterate and optimal stopping condition"),
                                explanation=BiText(
                                    es="Como R(2θ)^k = R(2kθ), aplicar G^k a |s⟩ suma 2kθ al ángulo inicial θ, dando sin²((2k+1)θ) = 1 cuando (2k+1)θ = π/2.",
                                    en="Since R(2θ)^k = R(2kθ), applying G^k to |s⟩ adds 2kθ to initial angle θ, maximizing sin²((2k+1)θ) = 1 when (2k+1)θ = π/2.",
                                ),
                                equation=r"G^k |s\rangle = \cos\!\big((2k+1)\theta\big)|w_\perp\rangle + \sin\!\big((2k+1)\theta\big)|w\rangle \implies k_{\text{opt}} \approx \left\lfloor \frac{\pi}{4\theta} - \frac{1}{2} \right\rceil \approx \left\lfloor \frac{\pi}{4}\sqrt{\frac{N}{M}} \right\rfloor",
                            ),
                        ],
                        takeaway=BiText(
                            es="La conservación unitaria de la norma obliga a G^k|s⟩ a oscilar periódicamente sobre el círculo unitario de V₂; detenerse en k_opt es esencial para no sobre-rotar pasado |w⟩.",
                            en="Unitary norm preservation forces G^k|s⟩ to oscillate periodically around the unit circle of V₂; stopping at k_opt prevents over-rotating past |w⟩.",
                        ),
                    ),
                    checkpoint=QuizQuestion(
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
                ),
                LessonSection(
                    title=BiText(
                        es="2. Amplificación General, Estimación de Amplitud y Límite BBBV",
                        en="2. Generalized Amplitude Amplification, Estimation & BBBV Optimality",
                    ),
                    body=BiText(
                        es=(
                            "La geometría de dos reflexiones se extiende mucho más allá de una superposición uniforme $H^{\\otimes n}|0^n\\rangle$. El teorema de **Amplificación de Amplitud (AA)** de Brassard, Høyer, Mosca y Tapp (BHMT, 2002) parte de *cualquier* subrutina cuántica unitaria $\\mathcal{A}$ (sin mediciones intermedias) que genere desde $|0^n\\rangle$ una superposición $\\mathcal{A}|0^n\\rangle = \\sqrt{1-p}|\\psi_{\\text{bad}}\\rangle + \\sqrt{p}|\\psi_{\\text{good}}\\rangle$ con probabilidad de éxito $p = \\sin^2\\theta_a > 0$. Sustituyendo $H^{\\otimes n}$ por $\\mathcal{A}$ en el difusor obtenemos el operador generalizado de Grover:\n"
                            "$$Q = -\\mathcal{A}\\, S_0\\, \\mathcal{A}^\\dagger\\, S_\\chi,$$\n"
                            "donde $S_\\chi$ invierte la fase del subespacio bueno $|\\psi_{\\text{good}}\\rangle$ y $S_0 = I - 2|0^n\\rangle\\langle 0^n|$ refleja respecto al origen. Exactamente bajo la misma demostración en el plano $\\operatorname{span}\\{|\\psi_{\\text{bad}}\\rangle, |\\psi_{\\text{good}}\\rangle\\}$, $Q$ rota por $2\\theta_a$, por lo que $k = \\lfloor \\pi/(4\\theta_a) \\rfloor = O(1/\\sqrt{p})$ llamadas a $\\mathcal{A}$ y $\\mathcal{A}^\\dagger$ amplifican el éxito de $p$ a $\\Omega(1)$, logrando una **aceleración cuadrática universal** frente a las $\\Theta(1/p)$ repeticiones requeridas por muestreo clásico de Bernoulli.\n\n"
                            "Aún más potente es la **Estimación de Amplitud Cuántica (QAE)**, que combina $Q$ con QPE: dado que en la subbase $\\{|\\psi_{\\text{bad}}\\rangle, |\\psi_{\\text{good}}\\rangle\\}$ los autovalores de $Q$ son $e^{\\pm 2i\\theta_a}$ y $\\mathcal{A}|0^n\\rangle = \\frac{-i}{\\sqrt{2}}(e^{i\\theta_a}|\\psi_+\\rangle - e^{-i\\theta_a}|\\psi_-\\rangle)$, ejecutar QPE con $t$ qubits de conteo usando potencias controladas $Q^{2^j}$ entrega una estimación $\\hat{\\theta}_a$ tal que $\\hat{p} = \\sin^2(\\hat{\\theta}_a)$ aproxima $p$ con error $|\\hat{p} - p| \\le \\frac{2\\pi\\sqrt{p(1-p)}}{2^t} + \\frac{\\pi^2}{2^{2t}}$. Fijando $2^t = \\Theta(1/\\varepsilon)$ se logra precisión $\\varepsilon$ en $O(1/\\varepsilon)$ consultas a $\\mathcal{A}$, superando cuadráticamente el límite $O(1/\\varepsilon^2)$ de Monte Carlo clásico (y variantes modernas como *Iterative QAE* o estimación por máxima verosimilitud eliminan la QFT inversa reduciendo drásticamente el número de qubits auxiliares). Como caso particular inmediato, eligiendo $\\mathcal{A} = H^{\\otimes n}$ se obtiene **Quantum Counting**, capaz de estimar el número de soluciones $M$ en $O(\\sqrt{N})$ pasos.\n\n"
                            "¿Es posible lograr una ventaja exponencial en búsqueda no estructurada? El **teorema BBBV** (Bennett, Bernstein, Brassard y Vazirani, 1997) prueba mediante un **argumento híbrido** que $\\Omega(\\sqrt{N})$ es una cota inferior insuperable. Sea $|\\psi_T\\rangle$ el estado tras $T$ consultas al oráculo vacío $O_\\emptyset = I$, y $|\\psi_T^{(y)}\\rangle$ el estado con el oráculo $O_y$ que marca únicamente $y$. La distancia euclidiana inducida por cambiar el oráculo solo durante el paso $t$ queda acotada por $2\\|P_y|\\psi_t\\rangle\\|_2$ (donde $P_y = |y\\rangle\\langle y|$ es la proyección sobre el peso de consulta en $y$ en el instante $t$). Por desigualdad triangular y Cauchy–Schwarz promediado sobre los $N$ objetivos posibles:\n"
                            "$$\\sum_{y=0}^{N-1} \\|\\psi_T - \\psi_T^{(y)}\\|_2^2 \\le 4\\sum_{y=0}^{N-1}\\left(\\sum_{t=0}^{T-1}\\|P_y|\\psi_t\\rangle\\|_2\\right)^2 \\le 4T \\sum_{t=0}^{T-1}\\sum_{y=0}^{N-1} \\|P_y|\\psi_t\\rangle\\|_2^2 = 4T^2.$$\n"
                            "Distinguir un objetivo típico con probabilidad $\\ge 2/3$ requiere $\\|\\psi_T - \\psi_T^{(y)}\\|_2 \\ge \\Omega(1)$ en al menos $\\Omega(N)$ índices $y$, forzando $4T^2 \\ge \\Omega(N) \\implies T = \\Omega(\\sqrt{N})$."
                        ),
                        en=(
                            "The two-reflection geometry generalizes far beyond a uniform superposition $H^{\\otimes n}|0^n\\rangle$. The **Amplitude Amplification (AA)** theorem of Brassard, Høyer, Mosca, and Tapp (BHMT, 2002) starts from *any* unitary quantum subroutine $\\mathcal{A}$ (with no mid-circuit measurements) producing $\\mathcal{A}|0^n\\rangle = \\sqrt{1-p}|\\psi_{\\text{bad}}\\rangle + \\sqrt{p}|\\psi_{\\text{good}}\\rangle$ with initial success probability $p = \\sin^2\\theta_a > 0$. Replacing $H^{\\otimes n}$ by $\\mathcal{A}$ inside the diffuser yields the generalized Grover iterate:\n"
                            "$$Q = -\\mathcal{A}\\, S_0\\, \\mathcal{A}^\\dagger\\, S_\\chi,$$\n"
                            "where $S_\\chi$ negates the phase of the good subspace $|\\psi_{\\text{good}}\\rangle$ and $S_0 = I - 2|0^n\\rangle\\langle 0^n|$ reflects across the origin. By the exact same 2D proof on $\\operatorname{span}\\{|\\psi_{\\text{bad}}\\rangle, |\\psi_{\\text{good}}\\rangle\\}$, $Q$ rotates by $2\\theta_a$, so $k = \\lfloor \\pi/(4\\theta_a) \\rfloor = O(1/\\sqrt{p})$ calls to $\\mathcal{A}$ and $\\mathcal{A}^\\dagger$ boost success probability from $p$ to $\\Omega(1)$, giving a **universal quadratic speedup** over the $\\Theta(1/p)$ repetitions required by classical Bernoulli sampling.\n\n"
                            "Combining $Q$ with QPE yields **Quantum Amplitude Estimation (QAE)**: because $Q$ has eigenvalues $e^{\\pm 2i\\theta_a}$ inside $\\operatorname{span}\\{|\\psi_{\\text{bad}}\\rangle, |\\psi_{\\text{good}}\\rangle\\}$ and $\\mathcal{A}|0^n\\rangle = \\frac{-i}{\\sqrt{2}}(e^{i\\theta_a}|\\psi_+\\rangle - e^{-i\\theta_a}|\\psi_-\\rangle)$, running $t$-bit QPE with controlled powers $Q^{2^j}$ produces an estimate $\\hat{p} = \\sin^2(\\hat{\\theta}_a)$ satisfying $|\\hat{p} - p| \\le \\frac{2\\pi\\sqrt{p(1-p)}}{2^t} + \\frac{\\pi^2}{2^{2t}}$. Setting $2^t = \\Theta(1/\\varepsilon)$ achieves additive precision $\\varepsilon$ in $O(1/\\varepsilon)$ queries to $\\mathcal{A}$, beating classical Monte Carlo's $O(1/\\varepsilon^2)$ central-limit scaling quadratically (while modern *Iterative QAE* and maximum-likelihood variants remove the inverse QFT register to save ancillas). Choosing $\\mathcal{A} = H^{\\otimes n}$ yields **Quantum Counting**, estimating unknown solution count $M$ in $O(\\sqrt{N})$ queries.\n\n"
                            "Can any quantum algorithm achieve an exponential speedup for unstructured search? The **BBBV theorem** (Bennett, Bernstein, Brassard, and Vazirani, 1997) proves via an adversarial **hybrid argument** that $\\Omega(\\sqrt{N})$ queries is strictly optimal. Let $|\\psi_T\\rangle$ be the state after $T$ queries to the empty oracle $O_\\emptyset = I$, and $|\\psi_T^{(y)}\\rangle$ the state under oracle $O_y$ marking only $y$. Swapping $O_\\emptyset$ for $O_y$ solely at query $t$ shifts the final state norm by at most $2\\|P_y|\\psi_t\\rangle\\|_2$, where $P_y = |y\\rangle\\langle y|$ measures query weight on $y$ at step $t$. By the triangle inequality and Cauchy–Schwarz summed over all $N$ possible targets:\n"
                            "$$\\sum_{y=0}^{N-1} \\|\\psi_T - \\psi_T^{(y)}\\|_2^2 \\le 4\\sum_{y=0}^{N-1}\\left(\\sum_{t=0}^{T-1}\\|P_y|\\psi_t\\rangle\\|_2\\right)^2 \\le 4T \\sum_{t=0}^{T-1}\\sum_{y=0}^{N-1} \\|P_y|\\psi_t\\rangle\\|_2^2 = 4T^2.$$\n"
                            "Distinguishing a marked target with constant probability $\\ge 2/3$ requires $\\|\\psi_T - \\psi_T^{(y)}\\|_2 \\ge \\Omega(1)$ across $\\Omega(N)$ indices $y$, forcing $4T^2 \\ge \\Omega(N) \\implies T = \\Omega(\\sqrt{N})$."
                        ),
                    ),
                    equations=[
                        r"Q = -\mathcal{A}\, S_0\, \mathcal{A}^\dagger\, S_\chi, \qquad |\hat{p} - p| \le \frac{2\pi\sqrt{p(1-p)}}{M_{\text{QPE}}} + \frac{\pi^2}{M_{\text{QPE}}^2} \in O(1/M_{\text{QPE}})",
                        r"\sum_{y=0}^{N-1} \|\psi_T - \psi_T^{(y)}\|_2^2 \le 4 T^2 \implies T_{\text{BBBV}} = \Omega(\sqrt{N})",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Numérico y Código 3-Qubit Grover (Oráculo |101⟩)",
                        en="3. Worked Numerical Trace & 3-Qubit Grover Code (Target |101⟩)",
                    ),
                    body=BiText(
                        es=(
                            "Realicemos la traza exacta paso a paso para $N = 8$ ($3$ qubits) con un único estado marcado $|w\\rangle = |101\\rangle$ ($M = 1$) en ordenamiento little-endian de Qiskit $|q_2 q_1 q_0\\rangle$ ($q_2=1, q_1=0, q_0=1$):\n"
                            "1. **Ángulo inicial**: $\\sin\\theta = \\sqrt{1/8} = \\frac{1}{2\\sqrt{2}} \\approx 0.35355$, lo que corresponde a $\\theta = \\arcsin(1/\\sqrt{8}) \\approx 0.36137\\text{ rad}$ ($20.705^\\circ$) y $\\cos\\theta = \\sqrt{7/8}$.\n"
                            "2. **Paso $k = 0$ (solo $|s\\rangle = H^{\\otimes 3}|000\\rangle$)**: cada uno de los ocho estados base tiene amplitud idéntica $1/\\sqrt{8}$, por lo que $P_0(101) = \\sin^2(\\theta) = 1/8 = 0.1250$ ($12.5\\%$).\n"
                            "3. **Paso $k = 1$ ($3\\theta \\approx 62.11^\\circ$)**: usando la identidad trigonométrica exacta $\\sin(3\\theta) = 3\\sin\\theta - 4\\sin^3\\theta = \\frac{1}{\\sqrt{8}}(3 - \\frac{4}{8}) = \\frac{5}{2\\sqrt{8}}$, obtenemos $P_1(101) = \\sin^2(3\\theta) = \\frac{25}{32} = 0.78125$ ($78.125\\%$). También puede verse por inversión respecto a la media: tras el oráculo de fase, $|101\\rangle$ vale $-1/\\sqrt{8}$ y los $7$ restantes $+1/\\sqrt{8}$; la media es $\\mu = \\frac{7 - 1}{8\\sqrt{8}} = \\frac{3}{4\\sqrt{8}}$, luego $|101\\rangle$ salta a $2\\mu - (-1/\\sqrt{8}) = \\frac{5}{2\\sqrt{8}}$ y cada no-marcado cae a $2\\mu - 1/\\sqrt{8} = \\frac{1}{2\\sqrt{8}}$ (verificándose normalización $\\frac{25}{32} + 7\\cdot\\frac{1}{32} = 1$).\n"
                            "4. **Paso $k = 2$ ($5\\theta \\approx 103.52^\\circ$)**: aplicando la recursión $\\sin(5\\theta) = 16\\sin^5\\theta - 20\\sin^3\\theta + 5\\sin\\theta = \\frac{11}{4\\sqrt{8}}$, la probabilidad alcanza su pico máximo $P_2(101) = \\sin^2(5\\theta) = \\frac{121}{128} = 0.9453125$ ($94.53\\%$). Fíjate que $\\lfloor \\frac{\\pi}{4}\\sqrt{8} \\rfloor = \\lfloor 2.221 \\rfloor = 2$, confirmando que $k=2$ es óptimo.\n"
                            "5. **Paso $k = 3$ (sobre-rotación, $7\\theta \\approx 144.93^\\circ$)**: si aplicamos una tercera iteración innecesaria, el ángulo cruza $\\pi/2$ y la amplitud retrocede a $\\sin(7\\theta) = \\frac{13}{8\\sqrt{8}}$, desplomando el éxito a $P_3(101) = \\frac{169}{512} \\approx 0.33008$ ($33.01\\%$).\n\n"
                            "A nivel de circuito en Qiskit, el oráculo de fase para $|101\\rangle$ conjuga la condición $q_1 = 0$ con `x(1)` alrededor de una puerta `CCZ` (`h(2); ccx(0, 1, 2); h(2)`), invirtiendo el signo exclusivamente de $|101\\rangle$. El difusor $D = H^{\\otimes 3}(2|000\\rangle\\langle 000| - I)H^{\\otimes 3}$ reemplaza la reflexión sobre $|000\\rangle$ por `x([0,1,2]); CCZ; x([0,1,2])` (equivalente hasta una fase global de $-1$). En el caso límite de $2$ qubits ($N=4, M=1$), $\\sin\\theta = 1/2 \\implies \\theta = \\pi/6$, logrando $P_1(|11\\rangle) = \\sin^2(3\\theta) = 1.0000$ exacto en $1$ solo paso."
                        ),
                        en=(
                            "Let us trace the exact analytical amplitudes step by step for $N = 8$ ($3$ qubits) with single target $|w\\rangle = |101\\rangle$ ($M = 1$) in Qiskit little-endian order $|q_2 q_1 q_0\\rangle$ ($q_2=1, q_1=0, q_0=1$):\n"
                            "1. **Initial angle**: $\\sin\\theta = \\sqrt{1/8} = \\frac{1}{2\\sqrt{2}} \\approx 0.35355$, giving $\\theta = \\arcsin(1/\\sqrt{8}) \\approx 0.36137\\text{ rad}$ ($20.705^\\circ$) and $\\cos\\theta = \\sqrt{7/8}$.\n"
                            "2. **Step $k = 0$ ($|s\\rangle = H^{\\otimes 3}|000\\rangle$)**: all eight computational basis states carry uniform amplitude $1/\\sqrt{8}$, so $P_0(101) = \\sin^2(\\theta) = 1/8 = 0.1250$ ($12.5\\%$).\n"
                            "3. **Step $k = 1$ ($3\\theta \\approx 62.11^\\circ$)**: using $\\sin(3\\theta) = 3\\sin\\theta - 4\\sin^3\\theta = \\frac{1}{\\sqrt{8}}(3 - \\frac{4}{8}) = \\frac{5}{2\\sqrt{8}}$, we obtain $P_1(101) = \\sin^2(3\\theta) = \\frac{25}{32} = 0.78125$ ($78.125\\%$). Equivalently via inversion about the mean: after the phase oracle, $|101\\rangle$ has amplitude $-1/\\sqrt{8}$ and the $7$ unmarked states have $+1/\\sqrt{8}$; the mean is $\\mu = \\frac{7 - 1}{8\\sqrt{8}} = \\frac{3}{4\\sqrt{8}}$, lifting $|101\\rangle$ to $2\\mu - (-1/\\sqrt{8}) = \\frac{5}{2\\sqrt{8}}$ while damping each unmarked state to $2\\mu - 1/\\sqrt{8} = \\frac{1}{2\\sqrt{8}}$ (preserving $\\frac{25}{32} + 7\\cdot\\frac{1}{32} = 1$).\n"
                            "4. **Step $k = 2$ ($5\\theta \\approx 103.52^\\circ$)**: from $\\sin(5\\theta) = 16\\sin^5\\theta - 20\\sin^3\\theta + 5\\sin\\theta = \\frac{11}{4\\sqrt{8}}$, success peaks at $P_2(101) = \\sin^2(5\\theta) = \\frac{121}{128} = 0.9453125$ ($94.53\\%$), confirming $R = \\lfloor \\frac{\\pi}{4}\\sqrt{8} \\rfloor = 2$.\n"
                            "5. **Step $k = 3$ (over-rotation, $7\\theta \\approx 144.93^\\circ$)**: executing an extra iterate swings past $\\pi/2$ to $\\sin(7\\theta) = \\frac{13}{8\\sqrt{8}}$, collapsing probability down to $P_3(101) = \\frac{169}{512} \\approx 0.33008$ ($33.01\\%$).\n\n"
                            "At the circuit level in Qiskit, the phase oracle for $|101\\rangle$ flips `q1` with `x(1)` around a multi-controlled `CCZ` (`h(2); ccx(0, 1, 2); h(2)`), negating strictly $|101\\rangle$. The diffuser $D = H^{\\otimes 3}(2|000\\rangle\\langle 000| - I)H^{\\otimes 3}$ applies `x([0,1,2]); CCZ; x([0,1,2])` (differing from $2|s\\rangle\\langle s| - I$ only by an unobservable global phase $-1$). In the $2$-qubit boundary case ($N=4, M=1$), $\\sin\\theta = 1/2 \\implies \\theta = \\pi/6$, yielding exact $P_1(|11\\rangle) = \\sin^2(3\\theta) = 1.0000$ in $1$ step."
                        ),
                    ),
                    equations=[
                        r"P_0 = \frac{1}{8} = 12.5\% \;\to\; P_1 = \frac{25}{32} = 78.125\% \;\to\; P_2 = \frac{121}{128} = 94.531\% \;\to\; P_3 = \frac{169}{512} \approx 33.008\% \text{ (sobre-rotación)}",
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
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Traza Analítica vs. Statevector de Grover (3 Qubits |101⟩ y 2 Qubits |11⟩)",
                            en="Worked Example · Analytical Trace vs. Grover Statevector (3-Qubit |101⟩ & 2-Qubit |11⟩)",
                        ),
                        problem=BiText(
                            es="Comprueba en Qiskit y NumPy que: (a) las probabilidades simuladas $P_k(|101\\rangle)$ para $k=0,1,2,3$ igualan exactamente $\\sin^2((2k+1)\\arcsin(1/\\sqrt{8}))$ ($1/8, 25/32, 121/128, 169/512$), y (b) el circuito de 2 qubits para $|11\\rangle$ alcanza $P_1(|11\\rangle) = 1.0000$.",
                            en="Verify in Qiskit and NumPy that: (a) simulated probabilities $P_k(|101\\rangle)$ for $k=0,1,2,3$ match exact $\\sin^2((2k+1)\\arcsin(1/\\sqrt{8}))$ ($1/8, 25/32, 121/128, 169/512$), and (b) 2-qubit Grover on $|11\\rangle$ reaches exact $P_1(|11\\rangle) = 1.0000$.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Construcción del oráculo |101⟩ y del difusor en Qiskit", en="Step 1 · Building the |101⟩ phase oracle and diffuser in Qiskit"),
                                explanation=BiText(
                                    es="En orden little-endian |q₂ q₁ q₀⟩, |101⟩ tiene q₁ = 0; conjugamos CCZ(0,1,2) con X(1) para invertir exclusivamente |101⟩, y aplicamos H^{⊗3} X^{⊗3} CCZ X^{⊗3} H^{⊗3} como difusor.",
                                    en="In little-endian |q₂ q₁ q₀⟩, |101⟩ has q₁ = 0; conjugating CCZ(0,1,2) with X(1) negates strictly |101⟩, followed by diffuser H^{⊗3} X^{⊗3} CCZ X^{⊗3} H^{⊗3}.",
                                ),
                                equation=r"O_{101} = X_1 (\text{CCZ}_{0,1,2}) X_1 = I - 2|101\rangle\langle 101|",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Comparación de k=0..3 frente a la fórmula cerrada sin²((2k+1)θ)", en="Step 2 · Comparing k=0..3 against closed-form sin²((2k+1)θ)"),
                                explanation=BiText(
                                    es="Evaluando Statevector tras cada paso k ∈ {0,1,2,3}, las probabilidades coinciden a precisión de máquina con 0.125, 0.78125, 0.9453125 y la caída por sobre-rotación 0.330078125.",
                                    en="Evaluating Statevector after each step k ∈ {0,1,2,3}, simulated probabilities match 0.125, 0.78125, 0.9453125, and the over-rotation drop 0.330078125 to machine precision.",
                                ),
                                equation=r"P_k(|101\rangle) = \sin^2\!\big((2k+1)\arcsin(1/\sqrt{8})\big) \implies \max_k P_k = P_2 = \frac{121}{128}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Verificación del caso exacto N=4, M=1 en 2 qubits", en="Step 3 · Verifying the exact N=4, M=1 two-qubit case"),
                                explanation=BiText(
                                    es="Para N=4, sin(θ)=1/2 ⇒ θ=π/6, por lo que una sola aplicación de CZ(0,1) seguida del difusor H^{⊗2} Z^{⊗2} CZ H^{⊗2} ubica 3θ = π/2 exacto, dando P(|11⟩) = 1.0.",
                                    en="For N=4, sin(θ)=1/2 ⇒ θ=π/6, so one application of CZ(0,1) plus diffuser H^{⊗2} Z^{⊗2} CZ H^{⊗2} hits 3θ = π/2 exactly, giving P(|11⟩) = 1.0.",
                                ),
                                equation=r"P_1(|11\rangle) = \sin^2\!\left(3 \cdot \frac{\pi}{6}\right) = 1.0000",
                            ),
                        ],
                        result=BiText(
                            es="La simulación de Qiskit coincide dentro de 1e-12 con las fracciones exactas 1/8, 25/32, 121/128, 169/512 en 3 qubits y 1.0000 en 2 qubits.",
                            en="Qiskit Statevector matches exact fractions 1/8, 25/32, 121/128, 169/512 in 3-qubit Grover and 1.0000 in 2-qubit Grover within 1e-12.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import Statevector\n\n"
                            "def grover_3q_step(qc):\n"
                            "    qc.x(1); qc.h(2); qc.ccx(0, 1, 2); qc.h(2); qc.x(1)\n"
                            "    qc.h([0, 1, 2]); qc.x([0, 1, 2])\n"
                            "    qc.h(2); qc.ccx(0, 1, 2); qc.h(2)\n"
                            "    qc.x([0, 1, 2]); qc.h([0, 1, 2])\n\n"
                            "theta = math.asin(1.0 / math.sqrt(8.0))\n"
                            "qc = QuantumCircuit(3)\n"
                            "qc.h([0, 1, 2])\n"
                            "sim_probs = []\n"
                            "ana_probs = []\n"
                            "for k in range(4):\n"
                            "    if k > 0:\n"
                            "        grover_3q_step(qc)\n"
                            "    p_sim = float(Statevector.from_instruction(qc).probabilities_dict().get('101', 0.0))\n"
                            "    p_ana = math.sin((2 * k + 1) * theta) ** 2\n"
                            "    sim_probs.append(p_sim)\n"
                            "    ana_probs.append(p_ana)\n"
                            "    print(f'k={k}: sim={p_sim:.6f}, exact={p_ana:.6f}')\n\n"
                            "assert np.allclose(sim_probs, ana_probs, atol=1e-12)\n"
                            "assert abs(sim_probs[2] - 121.0 / 128.0) < 1e-12\n\n"
                            "# Verify exact 2-qubit Grover on |11>\n"
                            "qc2 = QuantumCircuit(2)\n"
                            "qc2.h([0, 1]); qc2.cz(0, 1)\n"
                            "qc2.h([0, 1]); qc2.z([0, 1]); qc2.cz(0, 1); qc2.h([0, 1])\n"
                            "p2 = float(Statevector.from_instruction(qc2).probabilities_dict().get('11', 0.0))\n"
                            "assert abs(p2 - 1.0) < 1e-12\n"
                            "print(f'2-qubit exact Grover P(|11>) = {p2:.6f}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Trampas Prácticas de Grover: Profundidad NISQ y Costo del Oráculo",
                        en="4. Practical Grover Pitfalls: NISQ Depth & Oracle Reality Check",
                    ),
                    body=BiText(
                        es=(
                            "Aunque la aceleración cuadrática de Grover es universal y demostrablemente óptima en consultas, desplegarlo en problemas reales de criptoanálisis o optimización combinatoria enfrenta cuatro cuellos de botella de ingeniería muy severos:\n\n"
                            "* **El costo oculto del circuito oráculo $U_f$**: contar consultas asume que $U_f$ cuesta $O(1)$, pero en aplicaciones reales (como buscar una clave AES-128 o resolver una fórmula 3-SAT) implementar el predicado booleano reversible con descomputación de ancillas requiere miles de compuertas `Toffoli` / $T$ secuenciales y decenas de qubits auxiliares. Esto significa que la profundidad real de puertas $T$ no es $\\sqrt{N}$, sino $D_T(\\text{oracle}) \\cdot \\frac{\\pi}{4}\\sqrt{N}$, imponiendo relojes lógicos largos donde la ventaja cuadrática sufre muchísimo frente a clústeres clásicos ASIC/GPU paralelos (en estimaciones de Grassl et al., romper AES-128 exige del orden de $2^{86}$ puertas $T$ en profundidad secuencial elevada).\n"
                            "* **La paradoja de la paralelización (teorema de Zalka)**: si dividimos el espacio clásico de tamaño $N$ entre $K$ procesadores clásicos independientes, el tiempo de ejecución cae linealmente por un factor $K$ ($N/K$). En cambio, si repartimos $N$ estados entre $K$ computadores cuánticos independientes ejecutando Grover en subespacios de tamaño $N/K$, el tiempo cuántico por máquina escala como $\\sqrt{N/K}$: ¡la ganancia por paralelizar en $K$ máquinas independientes es apenas $\\sqrt{K}$, no $K$!\n"
                            "* **Número desconocido de soluciones $M$ y sobre-rotación**: en la práctica casi nunca conocemos $M$ de antemano, y pasarse de $R$ hace oscilar la probabilidad de vuelta hacia $0$. Existen dos soluciones rigurosas: (1) el **esquema exponencial aleatorizado** de Boyer–Brassard–Høyer–Tapp (BBHT), que muestrea iteraciones aleatorias $k \\in [0, m)$ expandiendo geométricamente $m \\leftarrow \\lambda m$ (con $\\lambda = 6/5$) hasta hallar una solución en tiempo esperado $\\Theta(\\sqrt{N/M})$; y (2) la **búsqueda de punto fijo** (*Fixed-Point Grover* de Yoder–Low–Chuang / polinomio $\\operatorname{sign}$ en QSVT), que sustituye las reflexiones $\\pi$ por fases moduladas para garantizar $P \\ge 1 - \\delta^2$ de forma monótona para todo $k \\ge \\frac{\\log(2/\\delta)}{2\\sqrt{M/N}}$ sin sobre-rotar jamás.\n"
                            "* **La barrera de decoherencia NISQ y el punto de equilibrio tolerante a fallos**: ejecutar $\\Omega(\\sqrt{N})$ pasos coherentes en serie implica una profundidad de circuito exponencial en $n/2$. Cualquier tasa de ruido físico $p > 0$ sin corrección cuántica de errores (QEC) atenúa la visibilidad de interferencia como $(1-p)^{\\text{profundidad}}$, borrando la ventaja cuadrática mucho antes de alcanzar tamaños útiles. Incluso con QEC tolerante a fallos, la ventaja cuadrática exige presupuestos muy estrictos: si una puerta lógica $T$ tarda $t_{\\text{magic}} \\sim 10\\text{–}100\\,\\mu\\text{s}$ en destilación de estados mágicos mientras un ASIC clásico evalúa $10^{12}$ candidatos por segundo en paralelo, el punto de equilibrio práctico contra búsqueda clásica solo se alcanza cuando $N$ supera umbrales astronómicos o cuando el oráculo clásico domina igualmente en profundidad y memoria."
                        ),
                        en=(
                            "Although Grover's quadratic speedup is universal and provably query-optimal, deploying it on real cryptanalysis or combinatorial optimization hits four severe engineering bottlenecks:\n\n"
                            "* **Hidden gate cost of the oracle circuit $U_f$**: query complexity treats $U_f$ as unit-cost, yet real reversible predicates (such as an AES-128 key check or 3-SAT verifier with scratch uncomputation) compile into thousands of sequential `Toffoli` / $T$ gates across dozens of ancillas. True fault-tolerant $T$-depth scales as $D_T(\\text{oracle}) \\cdot \\frac{\\pi}{4}\\sqrt{N}$ (for instance, Grassl et al. estimate roughly $2^{86}$ $T$-gates for AES-128), making serial logical clock time highly sensitive to magic-state distillation latency compared to massively parallel classical ASIC/GPU clusters.\n"
                            "* **Limited parallelization scaling (Zalka's theorem)**: splitting a classical search space of size $N$ across $K$ independent classical processors cuts runtime linearly by $K$ ($N/K$). Partitioning the domain across $K$ independent QPUs running Grover on $N/K$-sized shards reduces each QPU's runtime only to $\\sqrt{N/K}$: quantum parallelization across $K$ independent devices buys merely a $\\sqrt{K}$ factor rather than $K$!\n"
                            "* **Unknown solution count $M$ and over-rotation**: in real searches $M$ is typically unknown, and running past $R$ swings probability back toward zero. Two rigorous workarounds avoid over-rotation: (1) the **randomized schedule** of Boyer–Brassard–Høyer–Tapp (BBHT), drawing random $k \\in [0, m)$ while geometrically expanding $m \\leftarrow \\lambda m$ (with $\\lambda = 6/5$) to locate a solution in expected $\\Theta(\\sqrt{N/M})$ queries; and (2) **Fixed-Point Amplitude Amplification** (Yoder–Low–Chuang / QSVT $\\operatorname{sign}$ polynomials), replacing $\\pi$ reflections with tuned phase schedules to lock $P \\ge 1 - \\delta^2$ monotonically for every $k \\ge \\frac{\\log(2/\\delta)}{2\\sqrt{M/N}}$.\n"
                            "* **The NISQ decoherence wall and fault-tolerant break-even**: executing $\\Omega(\\sqrt{N})$ serial iterations produces depth exponential in $n/2$. Any physical error rate $p > 0$ without fault-tolerant QEC attenuates interference visibility as $(1-p)^{\\text{depth}}$, extinguishing quadratic speedups long before reaching practically interesting search sizes. Even under full fault-tolerant QEC, quadratic speedups impose demanding wall-clock budgets: if a logical $T$-gate takes $t_{\\text{magic}} \\sim 10\\text{–}100\\,\\mu\\text{s}$ via magic-state distillation while a classical ASIC cluster tests $10^{12}$ candidates per second in parallel, practical runtime break-even requires either extremely large problem sizes $N$ or applications where classical memory bandwidth itself limits brute-force throughput."
                        ),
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
                        BiText(es="O(1/ε) consultas cuánticas frente a O(1/ε²) clásicas", en="O(1/ε) quantum queries vs. O(1/ε²) classical Monte Carlo"),
                        BiText(es="O(log(1/ε)) consultas exponenciales frente al muestreo clásico", en="O(log(1/ε)) exponential query reduction over Monte Carlo"),
                        BiText(es="O(1/ε²) idéntico a clásico por el teorema central del límite", en="O(1/ε²) matching classical sampling by central limit variance"),
                    ],
                    correct_index=0,
                    misconception_tag="shot-noise",
                    explanation=BiText(
                        es="Estimar la eigenfase θ de Q con error ε usando QPE cuesta O(1/ε) iteraciones frente a O(1/ε²) del teorema central del límite clásico.",
                        en="Estimating Grover angle θ via QPE cuts sampling cost from O(1/ε²) classical variance down to O(1/ε).",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Por qué QAE logra escalar como O(1/ε) en lugar del límite clásico O(1/ε²) de shot noise?",
                        en="Tier 2 (Reasoning): Why does QAE achieve O(1/ε) scaling instead of the classical O(1/ε²) shot-noise bound?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque mide directamente un muestreo clásico repetido de |ψ⟩ reduciendo la varianza por el teorema central del límite sin superposición coherente",
                            en="Because it repeats classical projective shots on |ψ⟩ directly, shrinking variance by the central limit theorem without coherent amplification",
                        ),
                        BiText(
                            es="Porque QPE estima la eigenfase θ_a de Q = -A S_0 A† S_χ (donde p = sin² θ_a) en O(1/ε) aplicaciones coherentes de Q, superando el muestreo independiente",
                            en="Because QPE extracts the eigenphase θ_a of Q = -A S_0 A† S_χ (where p = sin² θ_a) using O(1/ε) coherent applications of Q rather than independent shots",
                        ),
                        BiText(
                            es="Porque el operador difusor elimina por completo toda varianza binomial al proyectar siempre en un único estado base computacional determinista",
                            en="Because the diffuser eliminates binomial sampling noise altogether by projecting onto a single deterministic computational basis state",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="En muestreo clásico independiente la desviación estándar cae como 1/√N, exigiendo N = O(1/ε²); QPE coherentemente resuelve la fase θ_a con precisión ε usando 2^t = O(1/ε) llamadas a Q.",
                        en="Independent classical sampling error shrinks as 1/√N requiring N = O(1/ε²); coherent QPE resolves angle θ_a to error ε using 2^t = O(1/ε) calls to Q.",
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
            problem_set=[
                NumericQuestion(
                    id="num-algo-grover-prob",
                    prompt=BiText(
                        es="En un espacio de búsqueda de $N = {N}$ elementos con $M = 1$ solución marcada ($\\sin\\theta = 1/\\sqrt{{{N}}}$), ejecutas exactamente $k = {k}$ iteraciones de Grover sin ruido. Calcula la probabilidad de éxito $P_k = \\sin^2((2k+1)\\theta)$.",
                        en="In a search space of $N = {N}$ items with $M = 1$ marked target ($\\sin\\theta = 1/\\sqrt{{{N}}}$), you run $k = {k}$ noiseless Grover iterations. Compute the success probability $P_k = \\sin^2((2k+1)\\theta)$.",
                    ),
                    unit="probability",
                    numeric_answer=1.0,
                    tolerance=0.002,
                    formula_hint=BiText(
                        es="$P_k = \\sin^2\\!\\big((2k+1)\\arcsin(1/\\sqrt{{N}})\\big)$",
                        en="$P_k = \\sin^2\\!\\big((2k+1)\\arcsin(1/\\sqrt{{N}})\\big)$",
                    ),
                    explanation=BiText(
                        es="Con $\\theta = \\arcsin(1/\\sqrt{{{N}}})$, tras $k = {k}$ rotaciones de ángulo $2\\theta$ el vector alcanza ángulo $(2\\cdot {k}+1)\\theta$, resultando $\\sin^2((2\\cdot {k}+1)\\theta)$.",
                        en="With $\\theta = \\arcsin(1/\\sqrt{{{N}}})$, $k = {k}$ rotations of $2\\theta$ place the state at angle $(2\\cdot {k}+1)\\theta$, giving $\\sin^2((2\\cdot {k}+1)\\theta)$.",
                    ),
                    misconception_tag="grover-overrotation",
                    variants=[
                        NumericVariant(params={"N": 4, "k": 1}, numeric_answer=1.0),
                        NumericVariant(params={"N": 8, "k": 2}, numeric_answer=0.9453),
                        NumericVariant(params={"N": 16, "k": 3}, numeric_answer=0.9613),
                    ],
                ),
                NumericQuestion(
                    id="num-algo-grover-multi-k",
                    prompt=BiText(
                        es="Una base de datos desestructurada de tamaño $N = {N}$ contiene $M = {M}$ soluciones válidas ($M \\ll N$). ¿Cuál es el número entero óptimo de iteraciones de Grover $R = \\lfloor \\frac{{\\pi}}{{4}}\\sqrt{{N/M}} \\rfloor$?",
                        en="An unstructured database of size $N = {N}$ contains $M = {M}$ marked solutions ($M \\ll N$). What is the optimal integer number of Grover iterations $R = \\lfloor \\frac{{\\pi}}{{4}}\\sqrt{{N/M}} \\rfloor$?",
                    ),
                    unit="iterations",
                    numeric_answer=3.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$R = \\left\\lfloor \\frac{{\\pi}}{{4}}\\sqrt{{\\frac{{N}}{{M}}}} \\right\\rfloor$",
                        en="$R = \\left\\lfloor \\frac{{\\pi}}{{4}}\\sqrt{{\\frac{{N}}{{M}}}} \\right\\rfloor$",
                    ),
                    explanation=BiText(
                        es="El ángulo inicial satisface $\\theta \\approx \\sqrt{{{M}/{N}}}$; multiplicando $\\frac{{\\pi}}{{4}}$ por $\\sqrt{{{N}/{M}}}$ y tomando la parte entera obtenemos el entero $R$.",
                        en="The initial angle satisfies $\\theta \\approx \\sqrt{{{M}/{N}}}$; multiplying $\\frac{{\\pi}}{{4}}$ by $\\sqrt{{{N}/{M}}}$ and flooring yields optimal integer $R$.",
                    ),
                    variants=[
                        NumericVariant(params={"N": 64, "M": 4}, numeric_answer=3.0),
                        NumericVariant(params={"N": 256, "M": 4}, numeric_answer=6.0),
                        NumericVariant(params={"N": 1024, "M": 4}, numeric_answer=12.0),
                    ],
                ),
                NumericQuestion(
                    id="num-algo-qae-queries",
                    prompt=BiText(
                        es="Deseas estimar un valor esperado normalizado mediante Quantum Amplitude Estimation (QAE) con tolerancia aditiva $\\varepsilon = {eps}$. Mientras Monte Carlo clásico escala como $1/\\varepsilon^2$, ¿cuál es la escala característica de llamadas coherentes en QAE $Q = 1/\\varepsilon$?",
                        en="You want to estimate a normalized expectation value via Quantum Amplitude Estimation (QAE) to additive precision $\\varepsilon = {eps}$. While classical Monte Carlo scales as $1/\\varepsilon^2$, what is the characteristic QAE coherent query scale $Q = 1/\\varepsilon$?",
                    ),
                    unit="queries",
                    numeric_answer=100.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$Q_{{\\text{{QAE}}}} = \\frac{{1}}{{\\varepsilon}}$",
                        en="$Q_{{\\text{{QAE}}}} = \\frac{{1}}{{\\varepsilon}}$",
                    ),
                    explanation=BiText(
                        es="Gracias a la estimación de fase sobre el operador de Grover $Q$, el error decrece como $O(1/M_{{\\text{{QPE}}}})$, por lo que $\\varepsilon = {eps}$ corresponde a $1/{eps}$ consultas coherentes.",
                        en="Via phase estimation on Grover iterate $Q$, estimation error decays as $O(1/M_{{\\text{{QPE}}}})$, so $\\varepsilon = {eps}$ corresponds to $1/{eps}$ coherent calls.",
                    ),
                    variants=[
                        NumericVariant(params={"eps": 0.01}, numeric_answer=100.0),
                        NumericVariant(params={"eps": 0.005}, numeric_answer=200.0),
                        NumericVariant(params={"eps": 0.02}, numeric_answer=50.0),
                    ],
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
                        es=(
                            "Durante más de dos décadas, los algoritmos cuánticos estrella parecían técnicas inconexas: Grover usaba reflexiones geométricas, QPE y Shor dependían de la QFT, HHL combinaba QPE con rotaciones condicionadas para invertir matrices $Ax = b$, y la simulación Hamiltoniana recurría a fórmulas producto de Trotter–Suzuki. La **Transformación Cuántica de Valores Singulares (QSVT)**, formulada por Gilyén, Su, Low y Wiebe (2019), unificó prácticamente toda la algorítmica cuántica en un único marco algebraico basado en **block-encoding** y **Quantum Signal Processing (QSP)**.\n\n"
                            "El primer pilar es el **($\\alpha, a, \\epsilon$)-block-encoding**: dada una matriz arbitraria (no necesariamente unitaria ni cuadrada) $A \\in \\mathbb{C}^{2^n \\times 2^n}$, decimos que un operador unitario $U_A$ sobre $n + a$ qubits es un block-encoding de $A$ si la proyección en el subespacio $|0^a\\rangle$ de los $a$ qubits ancilla recupera $A/\\alpha$:\n"
                            "$$\\left\\| A - \\alpha (\\langle 0^a| \\otimes I_n) U_A (|0^a\\rangle \\otimes I_n) \\right\\|_2 \\le \\epsilon.$$\n"
                            "Como toda submatriz de una matriz unitaria tiene norma espectral $\\le 1$, el factor de subnormalización debe cumplir $\\alpha \\ge \\|A\\|_2$. Si $\\|A\\|_2 \\le 1$, la **dilatación unitaria de Halmos** construye siempre una unitaria exacta con $1$ ancilla ($a=1$) mediante $U_A = \\begin{pmatrix} A & \\sqrt{I - A A^\\dagger} \\\\ \\sqrt{I - A^\\dagger A} & -A^\\dagger \\end{pmatrix}$. En algoritmos prácticos de química y PDE, $U_A$ se construye mediante oráculos dispersos o **LCU (*Linear Combination of Unitaries*)** combinando `PREPARE` y `SELECT`.\n\n"
                            "El segundo pilar descompone $U_A$ mediante el **lema de Jordan** respecto a los proyectores $\\Pi = |0^a\\rangle\\langle 0^a| \\otimes I_n$ y $\\tilde{\\Pi}$ sobre los vectores singulares derechos e izquierdos $A = \\sum_i \\sigma_i |w_i\\rangle\\langle v_i|$ ($\\sigma_i \\in [0, \\alpha]$). En cada par invariante bidimensional asociado a $\\sigma_i / \\alpha$, $U_A$ actúa exactamente como una rotación QSP elemental de ángulo $\\arccos(\\sigma_i/\\alpha)$. Intercalando $d$ llamadas alternadas a $U_A$ y $U_A^\\dagger$ con rotaciones de fase proyectadas $e^{i\\phi_k (2\\Pi - I)}$ implementadas con **un solo qubit auxiliar adicional** (total $a+1$ ancillas), QSVT aplica simultáneamente cualquier polinomio acotado $P \\in \\mathbb{C}[x]$ de paridad definida ($d \\bmod 2$) y $|P(x)| \\le 1$ en $[-1, 1]$ a **todos** los valores singulares:\n"
                            "$$P^{(SV)}(A/\\alpha) = \\sum_i P(\\sigma_i / \\alpha)\\,|w_i\\rangle\\langle v_i| \\quad (d \\text{ impar}), \\qquad P^{(SV)}(A/\\alpha) = \\sum_i P(\\sigma_i / \\alpha)\\,|v_i\\rangle\\langle v_i| \\quad (d \\text{ par}).$$\n"
                            "Eligiendo simplemente la secuencia clásica de ángulos $\\vec{\\phi} \\in \\mathbb{R}^{d+1}$ sobre el mismo circuito hardware: $P(x) \\approx e^{-itx}$ (expansión de Jacobi–Anger) logra simulación Hamiltoniana óptima $O(\\alpha |t| + \\log(1/\\varepsilon))$; un polinomio impar $P(x) \\approx \\gamma / x$ invierte matrices en $O(\\alpha \\kappa \\log(\\kappa/\\varepsilon))$ superando exponencialmente en $\\varepsilon$ al HHL clásico $O(\\kappa^2/\\varepsilon)$; y $P(x) \\approx \\operatorname{sign}(x)$ implementa amplificación de amplitud de punto fijo y filtrado espectral de proyectores."
                        ),
                        en=(
                            "For over two decades, flagship quantum algorithms looked like unrelated tricks: Grover relied on geometric reflections, QPE and Shor used the QFT, HHL combined QPE with controlled rotations to solve $Ax = b$, and Hamiltonian simulation depended on Trotter–Suzuki product formulas. **Quantum Singular Value Transformation (QSVT)**, introduced by Gilyén, Su, Low, and Wiebe (2019), unified nearly all known quantum speedups into a single algebraic framework powered by **block-encoding** and **Quantum Signal Processing (QSP)**.\n\n"
                            "The first pillar is an **($\\alpha, a, \\epsilon$)-block-encoding**: given an arbitrary (possibly non-unitary or rectangular) matrix $A \\in \\mathbb{C}^{2^n \\times 2^n}$, a unitary operator $U_A$ on $n + a$ qubits block-encodes $A$ whenever projecting the $a$ ancillas onto $|0^a\\rangle$ recovers $A/\\alpha$:\n"
                            "$$\\left\\| A - \\alpha (\\langle 0^a| \\otimes I_n) U_A (|0^a\\rangle \\otimes I_n) \\right\\|_2 \\le \\epsilon.$$\n"
                            "Because every subblock of a unitary matrix has spectral norm $\\le 1$, the subnormalization factor must obey $\\alpha \\ge \\|A\\|_2$. Whenever $\\|A\\|_2 \\le 1$, **Halmos's unitary dilation** constructs an exact 1-ancilla ($a=1$) unitary $U_A = \\begin{pmatrix} A & \\sqrt{I - A A^\\dagger} \\\\ \\sqrt{I - A^\\dagger A} & -A^\\dagger \\end{pmatrix}$. In quantum chemistry and PDE solvers, $U_A$ is built efficiently from sparse-access oracles or **LCU (*Linear Combination of Unitaries*)** via `PREPARE` and `SELECT`.\n\n"
                            "The second pillar decomposes $U_A$ using **Jordan's Lemma** with respect to the ancilla projectors $\\Pi = |0^a\\rangle\\langle 0^a| \\otimes I_n$ and $\\tilde{\\Pi}$ along the singular value decomposition $A = \\sum_i \\sigma_i |w_i\\rangle\\langle v_i|$ ($\\sigma_i \\in [0, \\alpha]$). Within each invariant 2D subspace indexed by $\\sigma_i / \\alpha$, $U_A$ acts identically to an elementary QSP signal rotation of angle $\\arccos(\\sigma_i / \\alpha)$. Interleaving $d$ alternating calls to $U_A$ and $U_A^\\dagger$ with projector-controlled phase rotations $e^{i\\phi_k (2\\Pi - I)}$ using **just one extra signal qubit** ($a+1$ ancillas total), QSVT applies any bounded polynomial $P \\in \\mathbb{C}[x]$ of definite parity ($d \\bmod 2$) and $|P(x)| \\le 1$ on $[-1, 1]$ simultaneously to **all** singular values:\n"
                            "$$P^{(SV)}(A/\\alpha) = \\sum_i P(\\sigma_i / \\alpha)\\,|w_i\\rangle\\langle v_i| \\quad (d \\text{ odd}), \\qquad P^{(SV)}(A/\\alpha) = \\sum_i P(\\sigma_i / \\alpha)\\,|v_i\\rangle\\langle v_i| \\quad (d \\text{ even}).$$\n"
                            "Merely reprogramming the classical phase angles $\\vec{\\phi} \\in \\mathbb{R}^{d+1}$ on the exact same circuit transforms the algorithm: $P(x) \\approx e^{-itx}$ (Jacobi–Anger) achieves optimal Hamiltonian simulation in $O(\\alpha |t| + \\log(1/\\varepsilon))$; an odd approximation $P(x) \\approx \\gamma / x$ inverts linear systems in $O(\\alpha \\kappa \\log(\\kappa/\\varepsilon))$ (an exponential precision improvement over HHL's $O(\\kappa^2/\\varepsilon)$); and $P(x) \\approx \\operatorname{sign}(x)$ delivers fixed-point amplitude amplification and spectral gap projectors."
                        ),
                    ),
                    equations=[
                        r"U_A = \begin{pmatrix} A / \alpha & * \\ * & * \end{pmatrix} \xrightarrow{\text{QSVT}(\vec{\phi})} \begin{pmatrix} P^{(SV)}(A / \alpha) & * \\ * & * \end{pmatrix}",
                        r"P(x) \approx \begin{cases} e^{-i t x} & \text{Simulación Hamiltoniana } O(\alpha|t| + \log(1/\varepsilon)) \\ \gamma / x & \text{Inversión de matrices } O(\alpha\kappa \log(\kappa/\varepsilon)) \\ \operatorname{sign}(x) & \text{Amplificación de punto fijo / proyectores} \end{cases}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Dilatación Unitaria, Inducción QSP en SU(2) y Levantamiento a QSVT",
                            en="Formal Derivation · Unitary Dilation, SU(2) QSP Induction & Lifting to QSVT",
                        ),
                        summary=BiText(
                            es="Cómo se incrusta A/α en una unitaria, se generan polinomios de Chebyshev T_d(x) en SU(2) y el lema de Jordan extiende QSP a valores singulares matriciales.",
                            en="How A/α embeds into a unitary dilation, SU(2) QSP generates Chebyshev polynomials T_d(x), and Jordan's Lemma lifts scalar QSP to matrix singular values.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Dilatación unitaria y cota de subnormalización α ≥ ||A||₂", en="Step 1 · Unitary dilation and subnormalization bound α ≥ ||A||₂"),
                                explanation=BiText(
                                    es="Si Ã = A/α cumple ||Ã||₂ ≤ 1, entonces I - Ã†Ã y I - ÃÃ† son semidefinidas positivas; sus raíces cuadradas forman una matriz unitaria exacta U_A con 1 qubit ancilla.",
                                    en="If Ã = A/α satisfies ||Ã||₂ ≤ 1, then I - Ã†Ã and I - ÃÃ† are positive semidefinite; their square roots assemble an exact 1-ancilla unitary U_A.",
                                ),
                                equation=r"U_A = \begin{pmatrix} \tilde{A} & \sqrt{I - \tilde{A}\tilde{A}^\dagger} \\ \sqrt{I - \tilde{A}^\dagger \tilde{A}} & -\tilde{A}^\dagger \end{pmatrix}, \qquad U_A^\dagger U_A = I",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Descomposición de Jordan en subespacios 2D por valor singular", en="Step 2 · Jordan's 2D subspace decomposition by singular value"),
                                explanation=BiText(
                                    es="Si Ã = ∑_i s_i |w_i⟩⟨v_i| (s_i = σ_i/α ∈ [0,1]), U_A acopla cada |0^a⟩|v_i⟩ exclusivamente con el par {|0^a⟩|w_i⟩, |w_i^⊥⟩}, actuando como matriz de rotación 2×2 parametrizada por s_i.",
                                    en="For Ã = ∑_i s_i |w_i⟩⟨v_i| (s_i = σ_i/α ∈ [0,1]), U_A maps each |0^a⟩|v_i⟩ strictly inside the 2D subspace {|0^a⟩|w_i⟩, |w_i^⊥⟩}, acting as a 2×2 block rotation parameterized by s_i.",
                                ),
                                equation=r"U_A|_{S_i} = \begin{pmatrix} s_i & \sqrt{1 - s_i^2} \\ \sqrt{1 - s_i^2} & -s_i \end{pmatrix}, \qquad s_i = \frac{\sigma_i}{\alpha} \in [0, 1]",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Inducción de Chebyshev en SU(2) mediante W(x)", en="Step 3 · Chebyshev induction in SU(2) via signal operator W(x)"),
                                explanation=BiText(
                                    es="Definiendo W(x) = R_x(-2 arccos x) = xI + i√(1-x²)X = e^{i θ X} (cos θ = x), elevar W(x)^d = e^{i d θ X} produce cos(dθ) = T_d(x) en la diagonal y sin(dθ) = √(1-x²)U_{d-1}(x) fuera de ella.",
                                    en="With W(x) = R_x(-2 arccos x) = xI + i√(1-x²)X = e^{i θ X} (cos θ = x), taking W(x)^d = e^{i d θ X} yields cos(dθ) = T_d(x) on the diagonal and √(1-x²)U_{d-1}(x) off-diagonal.",
                                ),
                                equation=r"W(x)^d = \begin{pmatrix} T_d(x) & i\sqrt{1-x^2}\,U_{d-1}(x) \\ i\sqrt{1-x^2}\,U_{d-1}(x) & T_d(x) \end{pmatrix}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Fases programables e_{iφ_k(2Π-I)} y teorema general QSVT", en="Step 4 · Programmable phases e^{iφ_k(2Π-I)} and general QSVT theorem"),
                                explanation=BiText(
                                    es="Intercalando rotaciones Z_φ entre llamadas alternadas a U_A y U_A† (o reflexión Z_a⊗I cuando U_A es hermítica), el teorema QSP/QSVT sintetiza cualquier P(x) real con paridad d mod 2 y |P(x)| ≤ 1.",
                                    en="Interleaving Z_φ rotations between alternating U_A and U_A† calls (or Z_a⊗I reflections when U_A is Hermitian) synthesizes any real P(x) of parity d mod 2 and |P(x)| ≤ 1.",
                                ),
                                equation=r"(\langle 0^a| \otimes I_n)\left[\prod_{k=1}^{d/2}\big(e^{i\phi_{2k-1}(2\Pi-I)} U_A^\dagger e^{i\phi_{2k}(2\Pi-I)} U_A\big)\right](|0^a\rangle \otimes I_n) = P^{(SV)}(A/\alpha)",
                            ),
                        ],
                        takeaway=BiText(
                            es="QSVT reduce cualquier algoritmo lineal algebraico cuántico a dos pasos: construir un block-encoding U_A eficiente y optimizar un vector clásico de d+1 ángulos QSP para el polinomio P(x) deseado.",
                            en="QSVT reduces quantum linear algebra to two clean tasks: building an efficient block-encoding U_A and computing d+1 classical QSP phase angles for the target polynomial P(x).",
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-block-encoding-alpha",
                        prompt=BiText(
                            es="Comprueba antes de seguir: queremos incrustar una matriz hermítica H con ||H||_2 = 12.0 en la esquina superior izquierda de un operador unitario U_H. ¿Qué debemos hacer primero?",
                            en="Quick Check: we want to block-encode a Hermitian matrix H with spectral norm ||H||_2 = 12.0 inside unitary U_H. What must happen first?",
                        ),
                        options=[
                            BiText(es="Sumar 12·I a la matriz H para garantizar autovalores estrictamente positivos", en="Shift H by +12·I so every eigenvalue turns strictly non-negative"),
                            BiText(es="Reescalar por α ≥ ||H|| para dejar valores singulares en [0, 1]", en="Rescale by α ≥ ||H|| so singular values of H/α lie inside [0, 1]"),
                            BiText(es="Multiplicar H por 12 para elevar la señal muy por encima del ruido T2", en="Scale H up by 12 to lift amplitudes well above T2 thermal decay"),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="Toda submatriz de una unitaria tiene norma espectral ≤ 1. Por eso el parámetro α de subnormalización dicta la complejidad temporal O(α·t).",
                            en="Every block of a unitary has operator norm ≤ 1, making subnormalization α a direct factor in runtime O(α·t).",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Complejidad QMA y Límites de los Problemas Locales",
                        en="2. QMA Complexity & Local Hamiltonian Hardness",
                    ),
                    body=BiText(
                        es=(
                            "Si BQP formaliza lo que un computador cuántico puede resolver eficientemente por sí solo, ¿cuál es el análogo cuántico de **NP**? En complejidad clásica, **NP** agrupa problemas cuyas soluciones *sí* poseen un certificado binario $w$ verificable determinísticamente en tiempo polinomial; su versión probabilista se llama **MA** (*Merlin–Arthur*). En el régimen cuántico, **QMA** (*Quantum Merlin–Arthur*) define la clase de problemas de promesa $L = (L_{\\text{yes}}, L_{\\text{no}})$ para los cuales existe un circuito verificador cuántico polinomial $V_x$ (en BQP) que recibe un **estado testigo cuántico** $|\\psi\\rangle$ de $m = \\operatorname{poly}(|x|)$ qubits enviado por el probador ilimitado Merlin:\n"
                            "* **Completitud ($x \\in L_{\\text{yes}}$)**: existe al menos un estado testigo $|\\psi\\rangle$ tal que $\\Pr[V_x(|\\psi\\rangle) = 1] \\ge c = 2/3$.\n"
                            "* **Solidez ($x \\in L_{\\text{no}}$)**: para **todo** estado cuántico arbitrario $|\\psi\\rangle \\in (\\mathbb{C}^2)^{\\otimes m}$ (incluso entrelazado con un registro auxiliar), $\\Pr[V_x(|\\psi\\rangle) = 1] \\le s = 1/3$.\n\n"
                            "Un resultado notable de Marriott y Watrous (2005) demuestra que la brecha $(c, s) = (2/3, 1/3)$ puede amplificarse exponencialmente a $(1 - 2^{-p(n)}, 2^{-p(n)})$ **sin aumentar el tamaño del testigo $|\\psi\\rangle$** (a diferencia de la amplificación ingenua con copias paralelas), midiendo alternadamente proyectores del circuito verificador. En la jerarquía estándar de complejidad se cumple $\\mathbf{P} \\subseteq \\mathbf{BPP} \\subseteq \\mathbf{BQP} \\subseteq \\mathbf{QMA} \\subseteq \\mathbf{PP} \\subseteq \\mathbf{PSPACE}$, mientras que la relación exacta entre **NP** y **BQP** sigue abierta (aunque se cree $\\mathbf{NP} \\not\\subseteq \\mathbf{BQP}$).\n\n"
                            "El teorema fundamental de esta clase es el **teorema cuántico de Cook–Levin de Kitaev (1999)**: el problema del **Hamiltoniano $k$-local** ($k \\ge 2$ tras las reducciones de Kempe, Kitaev y Regev) es **QMA-completo**. Dado un Hamiltoniano $H = \\sum_{j=1}^M H_j$ donde cada término $H_j$ actúa no trivialmente sobre a lo sumo $k$ qubits con $\\|H_j\\|_2 \\le 1$, y dos umbrales $a < b$ separados por un gap inversamente polinomial $b - a \\ge 1/\\operatorname{poly}(n)$, decidir si la energía del estado fundamental $\\lambda_{\\min}(H) \\le a$ o $\\lambda_{\\min}(H) \\ge b$ es tan difícil como cualquier problema en QMA. Para probar la contención en QMA, Merlin entrega el estado base $|E_0\\rangle$ y Arthur estima $\\langle E_0 | H | E_0 \\rangle$ mediante QPE o muestreo de Pauli. Para probar la QMA-dureza, Kitaev codifica la historia temporal completa de cualquier verificador $V = U_T \\cdots U_1$ en el estado historia:\n"
                            "$$|\\psi_{\\text{hist}}\\rangle = \\frac{1}{\\sqrt{T+1}} \\sum_{t=0}^{T} |t\\rangle_{\\text{reloj}} \\otimes U_t \\cdots U_1 |\\psi\\rangle |0^w\\rangle,$$\n"
                            "construyendo un Hamiltoniano local $H = H_{\\text{in}} + H_{\\text{prop}} + H_{\\text{out}} + H_{\\text{reloj}}$ cuyo estado fundamental tiene energía cercana a $0$ si y solo si Merlin logra que $V$ acepte con alta probabilidad. Por consiguiente, ni siquiera un computador cuántico universal tolerante a fallos podrá encontrar en tiempo polinomial el estado base de Hamiltonianos locales arbitrarios sin estructura física favorable (suponiendo $\\mathbf{BQP} \\neq \\mathbf{QMA}$)."
                        ),
                        en=(
                            "If BQP formalizes problems a quantum computer can solve efficiently on its own, what is the quantum analogue of **NP**? Classically, **NP** captures yes-instances with a polynomial-length bitstring witness verifiable deterministically in polynomial time, while its randomized counterpart is **MA** (*Merlin–Arthur*). Quantumly, **QMA** (*Quantum Merlin–Arthur*) comprises promise problems $L = (L_{\\text{yes}}, L_{\\text{no}})$ equipped with a polynomial-time quantum verifier circuit $V_x$ (in BQP) that inspects an $m = \\operatorname{poly}(|x|)$-qubit **quantum witness state** $|\\psi\\rangle$ supplied by all-powerful prover Merlin:\n"
                            "* **Completeness ($x \\in L_{\\text{yes}}$)**: there exists at least one witness state $|\\psi\\rangle$ such that $\\Pr[V_x(|\\psi\\rangle) = 1] \\ge c = 2/3$.\n"
                            "* **Soundness ($x \\in L_{\\text{no}}$)**: for **every** arbitrary quantum state $|\\psi\\rangle \\in (\\mathbb{C}^2)^{\\otimes m}$, $\\Pr[V_x(|\\psi\\rangle) = 1] \\le s = 1/3$.\n\n"
                            "A celebrated theorem by Marriott and Watrous (2005) proves that the gap $(c, s) = (2/3, 1/3)$ can be amplified exponentially to $(1 - 2^{-p(n)}, 2^{-p(n)})$ **without enlarging the witness $|\\psi\\rangle$** (avoiding multi-copy cheating attacks) by alternating measurements of two projectors derived from $V_x$. Within standard complexity inclusions, $\\mathbf{P} \\subseteq \\mathbf{BPP} \\subseteq \\mathbf{BQP} \\subseteq \\mathbf{QMA} \\subseteq \\mathbf{PP} \\subseteq \\mathbf{PSPACE}$, whereas the relation between **NP** and **BQP** remains open (widely conjectured $\\mathbf{NP} \\not\\subseteq \\mathbf{BQP}$).\n\n"
                            "The cornerstone theorem of QMA is **Kitaev's Quantum Cook–Levin Theorem (1999)**: the **$k$-Local Hamiltonian problem** (for $k \\ge 2$ via Kempe–Kitaev–Regev) is **QMA-complete**. Given $H = \\sum_{j=1}^M H_j$ where each term acts nontrivially on at most $k$ qubits with $\\|H_j\\|_2 \\le 1$ and promise thresholds $b - a \\ge 1/\\operatorname{poly}(n)$, deciding whether the ground-state energy obeys $\\lambda_{\\min}(H) \\le a$ or $\\lambda_{\\min}(H) \\ge b$ is as hard as any problem in QMA. Containment in QMA is immediate: Merlin sends $|E_0\\rangle$ and Arthur estimates $\\langle E_0 | H | E_0 \\rangle$. To prove QMA-hardness, Kitaev embeds the entire computation of any verifier $V = U_T \\cdots U_1$ into a Feynman–Kitaev **history state**:\n"
                            "$$|\\psi_{\\text{hist}}\\rangle = \\frac{1}{\\sqrt{T+1}} \\sum_{t=0}^{T} |t\\rangle_{\\text{clock}} \\otimes U_t \\cdots U_1 |\\psi\\rangle |0^w\\rangle,$$\n"
                            "engineering local penalty terms $H = H_{\\text{in}} + H_{\\text{prop}} + H_{\\text{out}} + H_{\\text{clock}}$ whose minimum eigenvalue approaches $0$ if and only if Merlin possesses an accepted witness. Thus even fault-tolerant universal quantum computers cannot find ground states of arbitrary worst-case local Hamiltonians in polynomial time (assuming $\\mathbf{BQP} \\neq \\mathbf{QMA}$)."
                        ),
                    ),
                    equations=[
                        r"\mathbf{P} \subseteq \mathbf{BPP} \subseteq \mathbf{BQP} \subseteq \mathbf{QMA} \subseteq \mathbf{PP} \subseteq \mathbf{PSPACE}",
                        r"|\psi_{\text{hist}}\rangle = \frac{1}{\sqrt{T+1}} \sum_{t=0}^{T} |t\rangle_{\text{clock}} \otimes U_t \cdots U_1 |\psi\rangle |0^w\rangle",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Numérico y Código: Quantum Signal Processing (QSP) sobre un Qubit",
                        en="3. Worked Numerical Example & Code: Single-Qubit Quantum Signal Processing",
                    ),
                    body=BiText(
                        es=(
                            "Para ver la maquinaria algebraica de **QSP** y **QSVT** sin cajas negras, construyamos primero el caso escalar en 1 qubit y luego un block-encoding completo de 2 qubits sobre una matriz hermítica $2 \\times 2$. En QSP de 1 qubit tomamos el operador señal $W(x) = R_x(-2\\arccos x) = e^{i\\arccos(x) X}$ para $x \\in [-1, 1]$:\n"
                            "$$W(x) = \\begin{pmatrix} x & i\\sqrt{1 - x^2} \\\\ i\\sqrt{1 - x^2} & x \\end{pmatrix}.$$\n"
                            "Al aplicar $W(x)$ una vez ($d=1$, todas las fases $\\phi_k = 0$), la entrada `(0,0)` vale exactamente $T_1(x) = x$. Al aplicarlo dos veces ($d=2$), la multiplicación matricial directa entrega:\n"
                            "$$W(x)^2 = \\begin{pmatrix} x^2 - (1-x^2) & 2ix\\sqrt{1-x^2} \\\\ 2ix\\sqrt{1-x^2} & x^2 - (1-x^2) \\end{pmatrix} = \\begin{pmatrix} 2x^2 - 1 & i\\sqrt{1-x^2}\\,U_1(x) \\\\ i\\sqrt{1-x^2}\\,U_1(x) & 2x^2 - 1 \\end{pmatrix},$$\n"
                            "donde reconocemos exactamente el **polinomio de Chebyshev** de grado 2, $T_2(x) = 2x^2 - 1$, y verificamos la identidad unitaria de columna $|T_2(x)|^2 + (1-x^2)|2x|^2 = (2x^2-1)^2 + 4x^2(1-x^2) = 1$. Análogamente, para $d=3$ resulta $W(x)^3_{0,0} = 4x^3 - 3x = T_3(x)$.\n\n"
                            "¿Cómo se levanta esta misma identidad a una **matriz hermítica** $A \\in \\mathbb{C}^{2\\times 2}$ con $\\|A\\|_2 < 1$ (por ejemplo $A = 0.5 Z + 0.3 X$, cuyos autovalores son $\\pm\\sqrt{0.25+0.09} \\approx \\pm 0.5831$)? Definimos $B = \\sqrt{I_2 - A^2}$ y formamos la dilatación unitaria hermítica de 2 qubits ($4\\times 4$):\n"
                            "$$U_A = \\begin{pmatrix} A & B \\\\ B & -A \\end{pmatrix}.$$\n"
                            "Al ser $U_A$ hermítica y cumplir $U_A^2 = I_4$, intercalar la reflexión sobre la ancilla $Z_a \\otimes I = \\operatorname{diag}(I_2, -I_2)$ calcula exactamente:\n"
                            "$$\\langle 0|_a\\big(U_A (Z_a \\otimes I) U_A\\big)|0\\rangle_a = A^2 - B^2 = A^2 - (I_2 - A^2) = 2A^2 - I_2 = T_2(A),$$\n"
                            "y tras un paso adicional obtenemos $\\langle 0|_a\\big(U_A (Z_a \\otimes I) U_A (Z_a \\otimes I) U_A\\big)|0\\rangle_a = 4A^3 - 3A = T_3(A)$! En el `WorkedExample` verificaremos estas identidades matriciales hasta precisión $10^{-12}$ en Qiskit y NumPy."
                        ),
                        en=(
                            "To expose the exact algebraic machinery of **QSP** and **QSVT** with zero black boxes, let us build the 1-qubit scalar case first and then lift it to a full 2-qubit block-encoding of a $2 \\times 2$ Hermitian matrix. In single-qubit QSP, take the signal rotation $W(x) = R_x(-2\\arccos x) = e^{i\\arccos(x) X}$ for $x \\in [-1, 1]$:\n"
                            "$$W(x) = \\begin{pmatrix} x & i\\sqrt{1 - x^2} \\\\ i\\sqrt{1 - x^2} & x \\end{pmatrix}.$$\n"
                            "Applying $W(x)$ once ($d=1$, all phases $\\phi_k = 0$) gives matrix entry `(0,0)` equal to $T_1(x) = x$. Applying it twice ($d=2$) via direct $2\\times 2$ matrix multiplication yields:\n"
                            "$$W(x)^2 = \\begin{pmatrix} x^2 - (1-x^2) & 2ix\\sqrt{1-x^2} \\\\ 2ix\\sqrt{1-x^2} & x^2 - (1-x^2) \\end{pmatrix} = \\begin{pmatrix} 2x^2 - 1 & i\\sqrt{1-x^2}\\,U_1(x) \\\\ i\\sqrt{1-x^2}\\,U_1(x) & 2x^2 - 1 \\end{pmatrix},$$\n"
                            "which equals the degree-2 **Chebyshev polynomial** $T_2(x) = 2x^2 - 1$ identically, satisfying column unitarity $|T_2(x)|^2 + (1-x^2)|2x|^2 = (2x^2-1)^2 + 4x^2(1-x^2) = 1$. Likewise, $d=3$ gives $W(x)^3_{0,0} = 4x^3 - 3x = T_3(x)$.\n\n"
                            "How does this scalar identity lift to a **Hermitian matrix** $A \\in \\mathbb{C}^{2\\times 2}$ with $\\|A\\|_2 < 1$ (say $A = 0.5 Z + 0.3 X$, eigenvalues $\\pm\\sqrt{0.34} \\approx \\pm 0.5831$)? Set $B = \\sqrt{I_2 - A^2}$ and assemble the 2-qubit ($4\\times 4$) Hermitian unitary dilation:\n"
                            "$$U_A = \\begin{pmatrix} A & B \\\\ B & -A \\end{pmatrix}.$$\n"
                            "Because $U_A$ is Hermitian and $U_A^2 = I_4$, interleaving the ancilla reflection $Z_a \\otimes I = \\operatorname{diag}(I_2, -I_2)$ evaluates cleanly to:\n"
                            "$$\\langle 0|_a\\big(U_A (Z_a \\otimes I) U_A\\big)|0\\rangle_a = A^2 - B^2 = A^2 - (I_2 - A^2) = 2A^2 - I_2 = T_2(A),$$\n"
                            "and one further reflection yields $\\langle 0|_a\\big(U_A (Z_a \\otimes I) U_A (Z_a \\otimes I) U_A\\big)|0\\rangle_a = 4A^3 - 3A = T_3(A)$! In the worked example code below, we verify both the 1-qubit QSP sweep and the full $4\\times 4$ matrix block-encoding transformation to $10^{-12}$ precision."
                        ),
                    ),
                    equations=[
                        r"U_{\vec{\phi}}(x) = e^{i\phi_0 Z}\prod_{k=1}^{d} \left[W(x)\,e^{i\phi_k Z}\right] = \begin{pmatrix} P(x) & i Q(x)\sqrt{1-x^2} \\ * & * \end{pmatrix}",
                        r"\langle 0|_a \big(U_A (Z_a \otimes I) U_A\big)|0\rangle_a = 2A^2 - I = T_2(A)",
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
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · QSP Chebyshev (d=2,3) y Transformación Matricial QSVT en Dilatación 4×4",
                            en="Worked Example · Chebyshev QSP (d=2,3) & Matrix QSVT on a 4×4 Unitary Dilation",
                        ),
                        problem=BiText(
                            es="Verifica numéricamente: (a) que $W(x)^d$ en 1 qubit produce $T_2(x) = 2x^2 - 1$ y $T_3(x) = 4x^3 - 3x$ con $|P|^2 + (1-x^2)|Q|^2 = 1$, y (b) que la dilatación unitaria $U_A$ de $A = 0.5 Z + 0.3 X$ cumple $U_A^\\dagger U_A = I_4$ y genera $T_2(A)$ y $T_3(A)$ exactos en el bloque superior izquierdo.",
                            en="Verify numerically: (a) 1-qubit $W(x)^d$ produces $T_2(x) = 2x^2 - 1$ and $T_3(x) = 4x^3 - 3x$ obeying $|P|^2 + (1-x^2)|Q|^2 = 1$, and (b) the $4\\times 4$ unitary dilation $U_A$ of $A = 0.5 Z + 0.3 X$ satisfies $U_A^\\dagger U_A = I_4$ and yields exact $T_2(A)$ and $T_3(A)$ in its top-left block.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Validación 1-qubit QSP para T₂(x) y T₃(x)", en="Step 1 · 1-qubit QSP validation for T₂(x) and T₃(x)"),
                                explanation=BiText(
                                    es="Evaluando Operator(qc) con d ∈ {2, 3} rotaciones Rx(-2 arccos x) sobre x ∈ [-0.8, 0.8], la entrada (0,0) coincide con cos(d arccos x) y las columnas mantienen norma exacta 1.",
                                    en="Evaluating Operator(qc) with d ∈ {2, 3} Rx(-2 arccos x) rotations across x ∈ [-0.8, 0.8], entry (0,0) equals cos(d arccos x) and unitarity holds to machine precision.",
                                ),
                                equation=r"W(x)^2_{0,0} = 2x^2 - 1 = T_2(x), \qquad W(x)^3_{0,0} = 4x^3 - 3x = T_3(x)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Construcción de dilatación unitaria U_A de A = 0.5 Z + 0.3 X", en="Step 2 · Constructing unitary dilation U_A for A = 0.5 Z + 0.3 X"),
                                explanation=BiText(
                                    es="Como ||A||₂ = √0.34 < 1, diagonalizamos I - A² para obtener B = √(I - A²) y ensamblamos U_A = [[A, B], [B, -A]], verificando U_A† U_A = I₄.",
                                    en="Because ||A||₂ = √0.34 < 1, we compute B = √(I - A²) via eigendecomposition and form U_A = [[A, B], [B, -A]], checking U_A† U_A = I₄.",
                                ),
                                equation=r"\|A\|_2 = \sqrt{0.34} \approx 0.5831 < 1 \implies B = \sqrt{I_2 - A^2}, \quad U_A^\dagger U_A = I_4",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Secuencia alternada de QSVT para T₂(A) y T₃(A)", en="Step 3 · Alternating QSVT sequence yielding T₂(A) and T₃(A)"),
                                explanation=BiText(
                                    es="Intercalando la reflexión de ancilla Π_ref = Z ⊗ I₂ entre llamadas a U_A, el bloque superior izquierdo [0:2, 0:2] de U_A Π_ref U_A iguala 2A² - I₂ y el de U_A Π_ref U_A Π_ref U_A iguala 4A³ - 3A.",
                                    en="Interleaving ancilla reflection Π_ref = Z ⊗ I₂ between calls to U_A, the top-left [0:2, 0:2] block of U_A Π_ref U_A equals 2A² - I₂ and U_A Π_ref U_A Π_ref U_A equals 4A³ - 3A.",
                                ),
                                equation=r"\langle 0|_a (U_A \Pi_{\text{ref}} U_A) |0\rangle_a = 2A^2 - I_2, \qquad \langle 0|_a (U_A \Pi_{\text{ref}} U_A \Pi_{\text{ref}} U_A) |0\rangle_a = 4A^3 - 3A",
                            ),
                        ],
                        result=BiText(
                            es="QSP de 1 qubit reproduce T₂(x) y T₃(x), y la dilatación unitaria 4×4 ejecuta T₂(A) y T₃(A) exactos sobre A = 0.5Z + 0.3X dentro de 1e-12.",
                            en="1-qubit QSP matches T₂(x) and T₃(x), and the 4×4 unitary dilation computes exact T₂(A) and T₃(A) on A = 0.5Z + 0.3X within 1e-12.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import Operator\n\n"
                            "# 1) Verify 1-qubit QSP Chebyshev T_2(x) and T_3(x)\n"
                            "for x in [-0.8, -0.5, 0.0, 0.5, 0.8]:\n"
                            "    theta = -2.0 * math.acos(x)\n"
                            "    qc2 = QuantumCircuit(1); qc2.rx(theta, 0); qc2.rx(theta, 0)\n"
                            "    qc3 = QuantumCircuit(1); qc3.rx(theta, 0); qc3.rx(theta, 0); qc3.rx(theta, 0)\n"
                            "    p2 = complex(Operator(qc2).data[0, 0]).real\n"
                            "    p3 = complex(Operator(qc3).data[0, 0]).real\n"
                            "    assert abs(p2 - (2 * x * x - 1)) < 1e-12\n"
                            "    assert abs(p3 - (4 * x ** 3 - 3 * x)) < 1e-12\n"
                            "print('1-qubit QSP T_2(x) and T_3(x) verified to 1e-12')\n\n"
                            "# 2) Verify 4x4 block-encoding dilation & matrix QSVT T_2(A), T_3(A)\n"
                            "Z = np.array([[1.0, 0.0], [0.0, -1.0]])\n"
                            "X = np.array([[0.0, 1.0], [1.0, 0.0]])\n"
                            "A = 0.5 * Z + 0.3 * X\n"
                            "evals, evecs = np.linalg.eigh(np.eye(2) - A @ A)\n"
                            "assert np.all(evals > 0.0)\n"
                            "B = evecs @ np.diag(np.sqrt(evals)) @ evecs.T\n"
                            "U_A = np.block([[A, B], [B, -A]])\n"
                            "assert np.allclose(U_A.conj().T @ U_A, np.eye(4), atol=1e-12)\n"
                            "Pi_ref = np.kron(Z, np.eye(2))\n"
                            "M2 = U_A @ Pi_ref @ U_A\n"
                            "M3 = U_A @ Pi_ref @ U_A @ Pi_ref @ U_A\n"
                            "T2_A = 2.0 * (A @ A) - np.eye(2)\n"
                            "T3_A = 4.0 * (A @ A @ A) - 3.0 * A\n"
                            "assert np.allclose(M2[:2, :2], T2_A, atol=1e-12)\n"
                            "assert np.allclose(M3[:2, :2], T3_A, atol=1e-12)\n"
                            "print(f'4x4 QSVT T_2(A) & T_3(A) max error: {np.max(np.abs(M3[:2, :2] - T3_A)):.2e}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Cuellos de Botella Reales en QSVT y Por Qué Importa QMA",
                        en="4. Real QSVT Bottlenecks & What QMA Hardness Teaches Us",
                    ),
                    body=BiText(
                        es=(
                            "Aunque QSVT alcanza cotas óptimas de grado polinomial en el modelo de consulta al block-encoding $U_A$, trasladar su ventaja asintótica a problemas reales exige vigilar cuatro cuellos de botella críticos:\n\n"
                            "* **El problema de carga de datos (*input loading*) y QRAM**: QSVT asume que ya disponemos de un circuito eficiente $U_A$ para $A/\\alpha$. Si $A \\in \\mathbb{C}^{N\\times N}$ proviene de una tabla clásica densa sin simetría ni fórmula analítica, construir $U_A$ cuesta $\\Omega(\\operatorname{nnz}(A))$ compuertas, anulando toda aceleración exponencial (a menos que exista hardware QRAM fault-tolerant o estructura compacta como cadenas de Pauli LCU, operadores diferenciales de mallas o grafos generables por circuito).\n"
                            "* **Penalización por subnormalización $\\alpha$**: el número real de llamadas a $U_A$ no escala con $\\|A\\|_2$, sino con $\\alpha \\ge \\|A\\|_2$, y además la amplitud de salida proyectada en $|0^a\\rangle$ puede requerir **amplificación de amplitud** adicional si $\\|P^{(SV)}(A/\\alpha)|\\psi\\rangle\\| \\ll 1$. Por ejemplo, en LCU para un Hamiltoniano químico $H = \\sum_j c_j P_j$, la subnormalización vale la norma $L_1$ $\\alpha = \\sum_j |c_j|$, que puede ser órdenes de magnitud mayor que la brecha espectral física, inflando el coste $O(\\alpha |t|)$.\n"
                            "* **Escala de grado polinomial y condicionamiento $\\kappa$**: en la inversión de matrices $Ax = b$, aproximar $1/x$ fuera de $(-1/\\kappa, 1/\\kappa)$ exige grado $d = O(\\alpha \\kappa \\log(\\kappa/\\varepsilon))$; si la matriz está mal condicionada ($\\kappa \\sim \\operatorname{poly}(N)$), la ventaja desaparece. De forma similar, el proyector espectral $\\operatorname{sign}(x)$ alrededor de una brecha $\\Delta$ cuesta $O(\\frac{\\alpha}{\\Delta}\\log(1/\\varepsilon))$.\n"
                            "* **Por qué la química real escapa del peor caso QMA**: que el problema del Hamiltoniano $k$-local sea QMA-completo significa que ningún algoritmo cuántico eficiente prepara estados base arbitrarios *sin pista inicial*. Sin embargo, las moléculas de química cuántica física no son instancias adversariales: un determinante de Hartree–Fock o una subespacio clásico (SQD / DMRG) suele aportar un estado de prueba $|\\phi_0\\rangle$ con solapamiento no exponencialmente pequeño $|\\langle \\phi_0 | E_0 \\rangle| = \\gamma \\ge 1/\\operatorname{poly}(n)$. Usando QSVT con filtro de paso bajo $\\operatorname{sign}(\\mu - H/\\alpha)$ o QPE, proyectar $|\\phi_0\\rangle$ sobre $|E_0\\rangle$ cuesta solo $O(1/\\gamma)$ amplificaciones, permitiendo ventaja cuántica genuina sin violar $\\mathbf{BQP} \\neq \\mathbf{QMA}$.\n"
                            "* **Simetría de proyectores en matrices rectangulares no hermíticas**: en el caso general $A = W \\Sigma V^\\dagger$ con proyectores izquierdo $\\tilde{\\Pi}$ y derecho $\\Pi$, las transformaciones impares aplican $P^{(SV)}(A) = \\sum_k P(\\sigma_k) |w_k\\rangle\\langle v_k|$ alternando $U_A$ y $U_A^\\dagger$, mientras que las transformaciones pares regresan siempre al espacio derecho $\\sum_k P(\\sigma_k)|v_k\\rangle\\langle v_k|$; confundir proyectores o romper la paridad invalida el teorema de descomposición en valores singulares cuántica."
                        ),
                        en=(
                            "While QSVT achieves provably optimal polynomial query complexity given oracle access to $U_A$, translating those asymptotic bounds into practical quantum advantage requires navigating four critical bottlenecks:\n\n"
                            "* **The input-loading / QRAM bottleneck**: QSVT presupposes an efficient circuit $U_A$ block-encoding $A/\\alpha$. If $A \\in \\mathbb{C}^{N\\times N}$ is an unstructured dense classical matrix without symmetry or succinct functional description, constructing $U_A$ costs $\\Omega(\\operatorname{nnz}(A))$ gates and erases any exponential speedup unless succinct sparse-access structure, Pauli LCU sums, or structured PDE stencils apply.\n"
                            "* **Subnormalization penalty $\\alpha$ and post-selection**: actual calls to $U_A$ scale with $\\alpha$ rather than $\\|A\\|_2$, and recovering the normalized output state from $|0^a\\rangle$ requires extra amplitude amplification whenever $\\|P^{(SV)}(A/\\alpha)|\\psi\\rangle\\| \\ll 1$. In LCU for molecular Hamiltonians $H = \\sum_j c_j P_j$, subnormalization equals the $L_1$ norm $\\alpha = \\sum_j |c_j|$, which can substantially exceed the spectral width and directly inflates $O(\\alpha |t|)$ runtime.\n"
                            "* **Polynomial degree and condition-number scaling $\\kappa$**: for linear systems $Ax = b$, approximating $1/x$ outside $(-1/\\kappa, 1/\\kappa)$ requires degree $d = O(\\alpha \\kappa \\log(\\kappa/\\varepsilon))$; ill-conditioned matrices with $\\kappa \\sim \\operatorname{poly}(N)$ forfeit exponential speedups. Likewise, spectral gap filtering via $\\operatorname{sign}(x)$ across gap $\\Delta$ costs degree $O(\\frac{\\alpha}{\\Delta}\\log(1/\\varepsilon))$.\n"
                            "* **Why physical chemistry escapes worst-case QMA hardness**: QMA-completeness of the $k$-Local Hamiltonian problem implies no polynomial-time quantum algorithm can prepare ground states of *adversarial* instances from scratch. Real chemical molecules, however, exhibit physical locality and weak-to-moderate correlation where classical Hartree–Fock or selected-CI (SQD / DMRG) yields a trial state $|\\phi_0\\rangle$ with inverse-polynomial ground-state overlap $|\\langle \\phi_0 | E_0 \\rangle| = \\gamma \\ge 1/\\operatorname{poly}(n)$. Pairing QSVT spectral filters $\\operatorname{sign}(\\mu - H/\\alpha)$ with amplitude amplification projects $|\\phi_0\\rangle$ onto $|E_0\\rangle$ in $O(1/\\gamma)$ steps without contradicting $\\mathbf{BQP} \\neq \\mathbf{QMA}$.\n"
                            "* **Projector parity in rectangular non-Hermitian SVD**: for general $A = W \\Sigma V^\\dagger$ with distinct left and right projectors $\\tilde{\\Pi}$ and $\\Pi$, odd polynomials map right singular vectors to left ones via $P^{(SV)}(A) = \\sum_k P(\\sigma_k)|w_k\\rangle\\langle v_k|$ by alternating $U_A$ and $U_A^\\dagger$, whereas even polynomials always return to the right singular space $\\sum_k P(\\sigma_k)|v_k\\rangle\\langle v_k|$; mixing projector sides or violating parity breaks the singular value decomposition guarantee."
                        ),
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
                            BiText(es="Porque P(x) ocupa la entrada (0,0) de una unitaria 2×2", en="Because P(x) sits in entry (0,0) of a 2×2 unitary"),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="Las columnas de toda unitaria tienen norma 1: |P(x)|² + (1−x²)|Q(x)|² = 1 ⇒ |P(x)| ≤ 1 automáticamente.",
                            en="Unit columns obey |P(x)|² + (1−x²)|Q(x)|² = 1, bounding |P(x)| ≤ 1 across [-1, 1].",
                        ),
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
                        verify_kind="sandbox_run",
                        verify_params={"stdout_contains": "T_3(a)", "require_chart": True},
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
                        BiText(es="Clonación aproximada multi-copia de cada vector de amplitudes", en="Approximate multi-copy cloning of the amplitude state vector"),
                        BiText(es="Block-encoding: incrustar A/α en el bloque (0,0) de una U_A", en="Block-encoding: embedding A/α as top-left block of a larger U_A"),
                        BiText(es="Eliminar la condición unitaria normalizando solo al final del circuito", en="Dropping unitarity mid-circuit and re-normalizing only at readout"),
                        BiText(es="Reemplazar puertas Hadamard por compuertas lógicas clásicas NAND", en="Replacing Hadamard interferometers with irreversible NAND logic"),
                    ],
                    correct_index=1,
                    misconception_tag="unitary-vs-hermitian",
                    explanation=BiText(
                        es="El block-encoding coloca A/α en el bloque superior izquierdo proyectado por |0⟩⟨0| de ancillas en una matriz unitaria completa U_A.",
                        en="Block-encoding places A/α into the ancilla |0⟩⟨0| top-left block of a larger unitary matrix U_A.",
                    ),
                    tier2_prompt=BiText(
                        es="¿Qué exige necesariamente el factor de subnormalización α ≥ ||A|| en la block-encoding U_A = [[A/α, *], [*, *]]?",
                        en="Why is subnormalization α ≥ ||A|| strictly required in the unitary block-encoding U_A = [[A/α, *], [*, *]]?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Para convertir una matriz rectangular en Clifford sin introducir qubits ancilla adicionales",
                            en="To convert an arbitrary non-square matrix into a pure Clifford gate without extra ancilla qubits",
                        ),
                        BiText(
                            es="Porque QSVT solo soporta matrices diagonales reales con determinante exactamente igual a 1",
                            en="Because QSVT operates exclusively on real diagonal matrices whose determinant equals 1",
                        ),
                        BiText(
                            es="Porque cualquier subbloque de una matriz unitaria U_A tiene norma espectral ≤ 1, exigiendo ||A/α|| ≤ 1",
                            en="Because every subblock of a unitary matrix U_A must have operator norm ≤ 1, requiring ||A/α|| ≤ 1",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="La unitariedad U_A† U_A = I implica ||U_A v|| = ||v||; por tanto la esquina superior izquierda A/α no puede amplificar vectores por encima de 1.",
                        en="Unitarity bounds every submatrix norm by 1, so re-scaling A by α ≥ ||A|| is mandatory before dilation.",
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
                        BiText(es="NL (espacio logarítmico no determinista en máquinas clásicas)", en="NL (classical non-deterministic logarithmic memory complexity)"),
                        BiText(es="QMA (Quantum Merlin–Arthur, verificación con prueba cuántica)", en="QMA (Quantum Merlin–Arthur, BQP verification with quantum witness)"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="QMA es la clase de problemas verificables eficientemente por un computador cuántico; el problema k-local Hamiltonian es QMA-completo.",
                        en="QMA captures quantumly verifiable problems; finding ground-state energy of k-local Hamiltonians is QMA-complete.",
                    ),
                ),
                QuizQuestion(
                    id="q3-qsvt-unification",
                    prompt=BiText(
                        es="¿Qué familia de polinomios elegimos en QSVT para resolver sistemas lineales Ax = b (invirtiendo los valores singulares de A en el algoritmo HHL mejorado)?",
                        en="Which polynomial choice in QSVT implements matrix inversion (solving Ax = b / improved HHL on singular values)?",
                    ),
                    options=[
                        BiText(es="Un polinomio constante P(x) = 5 independiente de la entrada x", en="A constant polynomial P(x) = 5 completely independent of x"),
                        BiText(es="Un polinomio impar aproximando γ/x fuera de una banda en 0", en="An odd polynomial approximating γ/x outside a gap around 0"),
                        BiText(es="El polinomio nulo P(x) = 0 aplicado únicamente a términos pares", en="The zero polynomial P(x) = 0 applied across even singular modes"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Aplicar P(σ_i) ≈ γ/σ_i sobre los valores singulares invierte A con complejidad mejorada O(κ log(1/ε)) frente al O(κ²/ε) original de HHL.",
                        en="Applying an odd polynomial ≈ γ/x to singular values inverts matrices in O(κ log(1/ε)) time, an exponential precision upgrade over original HHL.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Por qué el polinomio de inversión P(x) ≈ γ/x debe tener paridad impar y reescalarse por γ ∝ 1/κ fuera de [-1/κ, 1/κ]?",
                        en="Tier 2 (Reasoning): Why must the matrix-inversion polynomial P(x) ≈ γ/x have odd parity and be scaled by γ ∝ 1/κ outside [-1/κ, 1/κ]?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque f(x) = 1/x es impar y diverge en x → 0: reescalar por γ = O(1/κ) garantiza |P(x)| ≤ 1 en [-1, 1] y la paridad impar coincide con la simetría de 1/x",
                            en="Because 1/x is odd and diverges as x → 0: scaling by γ = O(1/κ) keeps |P(x)| ≤ 1 across [-1, 1] while odd parity matches 1/x symmetry",
                        ),
                        BiText(
                            es="Porque QSVT prohíbe polinomios con coeficientes racionales no enteros sobre los valores singulares positivos de cualquier operador",
                            en="Because QSVT forbids non-integer rational coefficients on positive singular values of any bounded operator",
                        ),
                        BiText(
                            es="Porque los ángulos de fase de QSP siempre obligan a que P(0) = 1 en cualquier polinomio invertible utilizado en sistemas lineales",
                            en="Because QSP phase sequences strictly enforce P(0) = 1 for every matrix-inversion polynomial",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Toda transformada QSVT requiere paridad definida y |P(x)| ≤ 1 en [-1, 1]; acotar |x| ≥ 1/κ permite grado O(κ log(κ/ε)) para aproximar 1/(κ x).",
                        en="Every QSVT transform requires definite parity and |P(x)| ≤ 1 on [-1, 1]; restricting |x| ≥ 1/κ yields degree O(κ log(κ/ε)) to approximate 1/(κ x).",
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
            problem_set=[
                NumericQuestion(
                    id="num-algo-block-alpha",
                    prompt=BiText(
                        es="Deseas construir un block-encoding LCU de un Hamiltoniano molecular $H = {c1}\\,Z_0 + {c2}\\,X_0 X_1 + {c3}\\,Z_1$. ¿Cuál es el factor exacto de subnormalización $\\alpha = |c_1| + |c_2| + |c_3|$?",
                        en="You want to construct an LCU block-encoding of molecular Hamiltonian $H = {c1}\\,Z_0 + {c2}\\,X_0 X_1 + {c3}\\,Z_1$. What is the exact subnormalization factor $\\alpha = |c_1| + |c_2| + |c_3|$?",
                    ),
                    unit="norm",
                    numeric_answer=1.0,
                    tolerance=0.001,
                    formula_hint=BiText(
                        es="$\\alpha = \\sum_j |c_j|$",
                        en="$\\alpha = \\sum_j |c_j|$",
                    ),
                    explanation=BiText(
                        es="En la construcción `PREPARE` / `SELECT` de LCU, los pesos de probabilidad son $|c_j|/\\alpha$, exigiendo sumar valores absolutos: $|{c1}| + |{c2}| + |{c3}|$.",
                        en="In LCU `PREPARE` / `SELECT`, ancilla weights equal $|c_j|/\\alpha$, requiring the $L_1$ sum $|{c1}| + |{c2}| + |{c3}|$.",
                    ),
                    variants=[
                        NumericVariant(params={"c1": 0.5, "c2": -0.3, "c3": 0.2}, numeric_answer=1.0),
                        NumericVariant(params={"c1": 1.2, "c2": 0.8, "c3": -0.5}, numeric_answer=2.5),
                        NumericVariant(params={"c1": -2.0, "c2": 1.5, "c3": 0.5}, numeric_answer=4.0),
                    ],
                ),
                NumericQuestion(
                    id="num-algo-qsp-cheb",
                    prompt=BiText(
                        es="En QSP de 1 qubit con $d = 2$ pasos y fases $\\phi_k = 0$, la amplitud `(0,0)` evalúa el polinomio de Chebyshev $T_2(x) = 2x^2 - 1$. Calcula $T_2({x})$ para un valor singular normalizado $x = {x}$.",
                        en="In 1-qubit QSP with $d = 2$ steps and phases $\\phi_k = 0$, entry `(0,0)` evaluates the Chebyshev polynomial $T_2(x) = 2x^2 - 1$. Compute $T_2({x})$ at normalized singular value $x = {x}$.",
                    ),
                    unit="amplitude",
                    numeric_answer=-0.5,
                    tolerance=0.001,
                    formula_hint=BiText(
                        es="$T_2(x) = 2x^2 - 1$",
                        en="$T_2(x) = 2x^2 - 1$",
                    ),
                    explanation=BiText(
                        es="Sustituyendo $x = {x}$ en $T_2(x) = 2x^2 - 1$ obtenemos $2({x})^2 - 1$, cumpliendo $|T_2(x)| \\le 1$.",
                        en="Substituting $x = {x}$ into $T_2(x) = 2x^2 - 1$ gives $2({x})^2 - 1$, satisfying $|T_2(x)| \\le 1$.",
                    ),
                    variants=[
                        NumericVariant(params={"x": 0.5}, numeric_answer=-0.5),
                        NumericVariant(params={"x": 0.8}, numeric_answer=0.28),
                        NumericVariant(params={"x": 0.0}, numeric_answer=-1.0),
                    ],
                ),
                NumericQuestion(
                    id="num-algo-qsvt-inv-cost",
                    prompt=BiText(
                        es="En inversión de matrices $Ax=b$ vía QSVT con factor de subnormalización $\\alpha = {alpha}$, número de condición $\\kappa = {kappa}$ y tolerancia $\\varepsilon = {eps}$, estima el factor de escala logarítmica de consultas $Q = \\alpha \\cdot \\kappa \\cdot \\log_2(1/\\varepsilon)$.",
                        en="In QSVT matrix inversion $Ax=b$ with subnormalization $\\alpha = {alpha}$, condition number $\\kappa = {kappa}$, and precision $\\varepsilon = {eps}$, compute the logarithmic query scale factor $Q = \\alpha \\cdot \\kappa \\cdot \\log_2(1/\\varepsilon)$.",
                    ),
                    unit="queries",
                    numeric_answer=30.0,
                    tolerance=0.1,
                    formula_hint=BiText(
                        es="$Q = \\alpha \\cdot \\kappa \\cdot \\log_2(1/\\varepsilon)$",
                        en="$Q = \\alpha \\cdot \\kappa \\cdot \\log_2(1/\\varepsilon)$",
                    ),
                    explanation=BiText(
                        es="Multiplicando $\\alpha = {alpha}$ por $\\kappa = {kappa}$ y $\\log_2(1/{eps})$ se obtiene la escala de llamadas al block-encoding $U_A$.",
                        en="Multiplying $\\alpha = {alpha}$ by $\\kappa = {kappa}$ and $\\log_2(1/{eps})$ gives the characteristic block-encoding query scale.",
                    ),
                    variants=[
                        NumericVariant(params={"alpha": 2, "kappa": 5, "eps": 0.125}, numeric_answer=30.0),
                        NumericVariant(params={"alpha": 1, "kappa": 8, "eps": 0.0625}, numeric_answer=32.0),
                        NumericVariant(params={"alpha": 2, "kappa": 4, "eps": 0.25}, numeric_answer=16.0),
                    ],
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
