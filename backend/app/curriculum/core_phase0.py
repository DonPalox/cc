"""Core Phase 0: Linear Algebra, Probability, and Computational Complexity."""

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

CORE_PHASE0_TRACK = Track(
    id="core-math",
    category="core",
    phase_order=0,
    title=BiText(
        es="Fase 0 · Intuición Cuántica, Matemáticas y Complejidad",
        en="Phase 0 · Quantum Intuition, Math Foundations & Complexity",
    ),
    subtitle=BiText(
        es="Interferencia visual, álgebra lineal en C^n, notación Dirac, producto tensorial, estadística de shots y P/NP/BQP",
        en="Visual interference, linear algebra in C^n, Dirac notation, tensor products, shot statistics & P/NP/BQP",
    ),
    description=BiText(
        es="Comienza construyendo intuición física de amplitudes e interferencia antes de dominar las herramientas matemáticas exactas (ℂⁿ, operadores unitarios/hermíticos, producto tensorial y clases de complejidad).",
        en="Start with physical intuition for amplitudes and interference before mastering the exact mathematical toolkit (ℂⁿ, unitary/Hermitian operators, tensor products, and complexity classes).",
    ),
    badge="PHASE 0",
    color_token="cyan",
    prerequisites=["core-pre0"],
    lessons=[
        Lesson(
            id="math-visual-intuition",
            track_id="core-math",
            order=1,
            title=BiText(
                es="Puerta Visual: Superposición, Interferencia y Medición (Sin Muro Matemático)",
                en="Visual Gateway: Superposition, Interference & Measurement (Intuition First)",
            ),
            summary=BiText(
                es="Por qué un qubit NO es una moneda estocástica de Markov: relojes de fase, sumas de caminos con signo, interferómetro de Mach-Zehnder, colapso por medición intermedia y trampas iniciales.",
                en="Why a qubit is NOT a stochastic Markov coin: amplitude phase clocks, signed path sums, Mach-Zehnder interferometry, mid-circuit measurement collapse, and beginner traps.",
            ),
            difficulty="beginner",
            estimated_minutes=35,
            prerequisites=["pre0-python-numpy-lab"],
            learning_objectives=[
                BiText(
                    es="Demostrar algebraicamente por qué ninguna matriz estocástica de Markov con entradas no negativas puede reproducir H -> H = I partiendo de una superposición 50/50.",
                    en="Prove algebraically why no non-negative stochastic Markov matrix can reproduce H -> H = I while creating a 50/50 split from |0⟩.",
                ),
                BiText(
                    es="Calcular probabilidades de salida mediante relojes de fase, sumas de caminos con signo y el interferómetro de Mach-Zehnder P(0)=cos²(φ/2), P(1)=sin²(φ/2).",
                    en="Compute output probabilities using amplitude phase clocks, signed path sums, and the Mach-Zehnder interferometer P(0)=cos²(φ/2), P(1)=sin²(φ/2).",
                ),
                BiText(
                    es="Explicar por qué la medición intermedia destruye las franjas de interferencia y desmontar el mito del paralelismo exponencial y las variables ocultas clásicas.",
                    en="Explain why mid-circuit measurement destroys interference fringes and refute the exponential parallelism and classical hidden-variable myths.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Qubits vs. Monedas Estocásticas de Markov: Por Qué las Probabilidades No Se Cancelan",
                        en="1. Qubits vs. Stochastic Markov Coins: Why Classical Probabilities Never Cancel",
                    ),
                    body=BiText(
                        es=(
                            "Un error conceptual casi universal al acercarse por primera vez a la computación cuántica consiste en imaginar que poner un qubit en superposición significa *\"el bit ya vale 0 o 1 en secreto, pero todavía no hemos abierto la caja\"*. "
                            "Bajo esa hipótesis de ignorancia clásica (un bit probabilístico o **estado estocástico de Markov**), un sistema de 1 bit se representa mediante un vector columna de probabilidades $p = (p_0, p_1)^T$ restringido por dos reglas férreas: todas sus entradas son reales no negativas ($p_0, p_1 \\ge 0$) y su suma en norma $L^1$ vale la unidad ($p_0 + p_1 = 1$).\n\n"
                            "En el mundo clásico de Markov, cualquier operación que baraje el estado debe ser una **matriz estocástica** $M$ cuyas columnas también sumen $1$ y cumplan $M_{jk} \\ge 0$. "
                            "Considera el lanzador de moneda justa $M_{\\text{coin}}$, que convierte tanto al estado determinista $|0\\rangle = (1, 0)^T$ como al estado $|1\\rangle = (0, 1)^T$ en la distribución uniforme $(0.5, 0.5)^T$. "
                            "¿Qué ocurre si aplicas $M_{\\text{coin}}$ **dos veces seguidas** sin mirar en medio? El resultado sigue siendo $(0.5, 0.5)^T$ porque $M_{\\text{coin}}^2 = M_{\\text{coin}}$. De hecho, puedes demostrar en dos líneas que **ninguna** matriz estocástica no negativa $M$ puede crear una distribución $50/50$ desde $(1,0)^T$ y al mismo tiempo revertirla mediante $M^2 = I$: la condición $(M^2)_{00} = M_{00}^2 + M_{01}M_{10} = 1$ con entradas en $[0,1]$ y suma de columna $1$ fuerza $M$ a ser únicamente la identidad $I$ o la permutación $X$, nunca un mezclador $50/50$. "
                            "Más aún, el espectro de toda matriz estocástica $2\\times 2$ con columnas $(p, 1-p)^T$ y $(1-q, q)^T$ tiene autovalor $\\lambda_1 = 1$ y un segundo autovalor $\\lambda_2 = p + q - 1 \\in [-1, 1]$ que mide cuánto se amortigua el contraste tras cada paso: si la primera aplicación produce $(0.5, 0.5)^T$, entonces $p = 0.5$, y la segunda aplicación contrae cualquier mezcla hacia el equilibrio en lugar de restaurar la certeza.\n\n"
                            "Con un qubit coherente ocurre algo radicalmente distinto. Su estado $|\\psi\\rangle = (\\alpha, \\beta)^T \\in \\mathbb{C}^2$ obedece la normalización en **norma $L^2$** ($|\\alpha|^2 + |\\beta|^2 = 1$), lo que libera a las **amplitudes** $\\alpha$ y $\\beta$ para portar signos negativos y fases complejas dentro de la esfera unitaria. "
                            "La compuerta **Hadamard ($H$)** envía $|0\\rangle$ a $|+\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + |1\\rangle)$: si mides ahí, ves $50\\%$ $|0\\rangle$ y $50\\%$ $|1\\rangle$, idéntico en apariencia a una moneda justa. "
                            "Pero si aplicas una **segunda $H$ sin medir en medio** ($H \\to H$), la entrada negativa $-1/\\sqrt{2}$ en la esquina inferior derecha de $H$ hace que las rutas hacia $|1\\rangle$ sumen $+1/2 - 1/2 = 0$, regresando a $|0\\rangle$ el **$100\\%$ de las veces** ($H^2 = I$). "
                            "Eso demuestra experimentalmente que antes de medir no existía una moneda clásica oculta: existían **dos ramas coherentes cuyas amplitudes interfirieron**."
                        ),
                        en=(
                            "An almost universal first-week misconception in quantum computing is thinking superposition means *\"the bit is already secretly 0 or 1; we just have not peeked yet\"*. "
                            "Under that classical ignorance hypothesis (a **stochastic Markov bit**), a 1-bit system is described by a probability vector $p = (p_0, p_1)^T$ constrained by two rigid rules: every entry is real and non-negative ($p_0, p_1 \\ge 0$), and the entries sum to unity in the $L^1$ norm ($p_0 + p_1 = 1$).\n\n"
                            "In classical Markov dynamics, every valid transition map must be a **stochastic matrix** $M$ whose columns sum to $1$ with non-negative weights $M_{jk} \\ge 0$. "
                            "Consider the fair coin-flip operator $M_{\\text{coin}}$, which maps both deterministic states $(1,0)^T$ and $(0,1)^T$ to the uniform distribution $(0.5, 0.5)^T$. "
                            "What happens if you apply $M_{\\text{coin}}$ **twice in a row** without looking in between? You still obtain $(0.5, 0.5)^T$ because $M_{\\text{coin}}^2 = M_{\\text{coin}}$. In fact, you can prove in two lines that **no** non-negative stochastic matrix $M$ can map $(1,0)^T$ to $(0.5, 0.5)^T$ while satisfying $M^2 = I$: requiring $(M^2)_{00} = M_{00}^2 + M_{01}M_{10} = 1$ with entries in $[0,1]$ and unit column sums restricts $M$ exclusively to the identity $I$ or the bit-flip $X$, never a $50/50$ mixer. "
                            "Even more generally, any $2\\times 2$ stochastic matrix with columns $(p, 1-p)^T$ and $(1-q, q)^T$ has eigenvalues $\\lambda_1 = 1$ and $\\lambda_2 = p + q - 1 \\in [-1, 1]$: once a first step produces $(0.5, 0.5)^T$ from $(1,0)^T$, $p = 0.5$ forces contractions toward equilibrium rather than reversible recovery of certainty.\n\n"
                            "A coherent qubit obeys completely different geometry. Its state $|\\psi\\rangle = (\\alpha, \\beta)^T \\in \\mathbb{C}^2$ satisfies **$L^2$ normalization** ($|\\alpha|^2 + |\\beta|^2 = 1$), allowing **amplitudes** $\\alpha$ and $\\beta$ to carry minus signs and complex phases on the unit sphere. "
                            "Applying one **Hadamard gate ($H$)** maps $|0\\rangle$ to $|+\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + |1\\rangle)$, which yields $50\\%$ $|0\\rangle$ and $50\\%$ $|1\\rangle$ if measured immediately, mimicking a fair coin. "
                            "Yet applying a **second $H$ without measuring in between** ($H \\to H$) exploits the minus sign in the bottom-right entry of $H$: paths toward $|1\\rangle$ carry $+1/2$ and $-1/2$, canceling to zero and returning $|0\\rangle$ **$100\\%$ of the time** ($H^2 = I$). "
                            "This single experiment proves no hidden classical coin existed before measurement: **two coherent amplitude branches interfered**."
                        ),
                    ),
                    equations=[
                        r"M_{\text{coin}} = \begin{pmatrix} 1/2 & 1/2 \\ 1/2 & 1/2 \end{pmatrix} \implies M_{\text{coin}}^2 = M_{\text{coin}} \neq I",
                        r"H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \implies H|0\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}}, \quad H^2 = I",
                    ],
                    callout=BiText(
                        es="Contraste $L^1$ vs. $L^2$: las probabilidades estocásticas siempre son reales $\\ge 0$ y solo pueden acumularse; las amplitudes cuánticas viven en $\\mathbb{C}$ y pueden reforzarse o aniquilarse antes de elevar su módulo al cuadrado.",
                        en="$L^1$ vs. $L^2$ contrast: classical probabilities are always real $\\ge 0$ and can only accumulate; quantum amplitudes live in $\\mathbb{C}$ and can reinforce or annihilate before squaring.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-visual-hh",
                        prompt=BiText(
                            es="Partes de |0⟩, aplicas Hadamard H, NO mides, y aplicas otra H antes de medir en base Z. ¿Qué resultado observas?",
                            en="You start in |0⟩, apply Hadamard H, do NOT measure, and apply a second H before Z-measurement. What do you observe?",
                        ),
                        options=[
                            BiText(
                                es="50% |0⟩ y 50% |1⟩ porque una puerta que aleatoriza el estado en el primer paso siempre destruye la memoria inicial del bit",
                                en="50% |0⟩ and 50% |1⟩ because a randomizing first-step gate permanently erases the initial classical bit memory",
                            ),
                            BiText(
                                es="100% |1⟩ porque aplicar dos Hadamards consecutivos equivale exactamente a una compuerta NOT clásica",
                                en="100% |1⟩ because two consecutive Hadamards act identically to a classical bit-inverting NOT gate",
                            ),
                            BiText(
                                es="100% |0⟩ por interferencia constructiva en |0⟩ y destructiva en |1⟩",
                                en="100% |0⟩ via constructive interference on |0⟩ and destructive on |1⟩",
                            ),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="Al pasar por |+⟩ sin medir, las dos rutas hacia |1⟩ llevan signos opuestos (+1/2 y −1/2) y se cancelan a 0, mientras las de |0⟩ suman 1/2 + 1/2 = 1.",
                            en="Passing through |+⟩ without measuring gives |1⟩ paths with opposite signs (+1/2 and −1/2) that cancel to 0, while |0⟩ paths add to 1.",
                        ),
                        misconception_tag="classical-hidden-variable",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Relojes de Fase, Sumas de Caminos con Signo e Interferómetro de Mach-Zehnder",
                        en="2. Amplitude Phase Clocks, Signed Path Sums & the Mach-Zehnder Interferometer",
                    ),
                    body=BiText(
                        es=(
                            "Antes de entrar en el formalismo matricial completo de $\\mathbb{C}^N$, puedes calcular exactamente la evolución de cualquier circuito visualizando cada amplitud compleja $z = r e^{i\\theta}$ como una **manecilla de reloj (flecha en el plano 2D)**:\n"
                            "* La **longitud** $r$ de la manecilla determina la probabilidad al cuadrado ($P = r^2 = |z|^2$).\n"
                            "* El **ángulo** $\\theta$ al que apunta la manecilla representa su **fase**.\n\n"
                            "En la formulación de **sumas de caminos de Feynman (*sum-over-paths*)**, cada secuencia de pasos computacionales $|x_0\\rangle \\to |x_1\\rangle \\to |x_2\\rangle$ acumula una amplitud dada por el producto de los pesos de transición a lo largo de su ruta. "
                            "Cuando dos o más caminos aterrizan en el mismo estado final $|k\\rangle$, la mecánica cuántica nos ordena **sumar primero las flechas vectorialmente** y solo elevar al cuadrado al final: $P(k) = |\\sum_{\\gamma \\to k} \\mathcal{A}(\\gamma)|^2$. "
                            "Si dos flechas de longitud $1/2$ apuntan a las 12 en punto ($0^\\circ$, signo $+$), se suman para dar longitud $1$ ($P = 1$); si una apunta a las 12 ($0^\\circ$, $+$) y otra a las 6 ($180^\\circ$, $-$), **se aniquilan hasta dar exactamente cero**. "
                            "En nuestro circuito $H \\cdot P(\\phi) \\cdot H |0\\rangle$ existen exactamente cuatro trayectorias de dos pasos: dos rutas convergen en $|0\\rangle$ ($|0\\rangle \\to |0\\rangle \\to |0\\rangle$ con amplitud $+1/2$ y $|0\\rangle \\to |1\\rangle \\to |0\\rangle$ con amplitud $+\\frac{1}{2}e^{i\\phi}$), mientras otras dos convergen en $|1\\rangle$ ($|0\\rangle \\to |0\\rangle \\to |1\\rangle$ con $+1/2$ y $|0\\rangle \\to |1\\rangle \\to |1\\rangle$ con $-\\frac{1}{2}e^{i\\phi}$, donde el signo negativo proviene de $H_{11} = -1/\\sqrt{2}$).\n\n"
                            "El laboratorio óptico por excelencia de este fenómeno es el **interferómetro de Mach-Zehnder**. Un fotón entra por el puerto superior ($|0\\rangle$) y atraviesa un primer divisor de haz $50:50$ (modelado por la compuerta $U_{\\text{BS}} = H$), dividiéndose en dos brazos igualmente probables. "
                            "En el brazo inferior ($|1\\rangle$) insertamos un desplazador de fase $P(\\phi) = \\operatorname{diag}(1, e^{i\\phi})$ (físicamente una lámina de vidrio de espesor $\\Delta L$ que introduce un desfase óptico $\\phi = 2\\pi n \\Delta L / \\lambda$) que gira la manecilla de $|1\\rangle$ un ángulo $\\phi$ sin alterar su longitud. "
                            "Finalmente, un segundo divisor de haz $H$ recombina ambos brazos. Sumando las cuatro trayectorias posibles de $H \\cdot P(\\phi) \\cdot H |0\\rangle$ obtenemos las franjas sinusoidales exactas de interferencia, conservando siempre la energía total $P(0) + P(1) = \\cos^2(\\phi/2) + \\sin^2(\\phi/2) = 1$:\n"
                            "1) Para $\\phi = 0$ ($H \\to H$), ambos brazos llegan en fase a $|0\\rangle$ ($P(0) = \\cos^2(0) = 1$) y el detector en $|1\\rangle$ queda completamente oscuro ($P(1) = 0$).\n"
                            "2) Para $\\phi = \\pi/2$ ($H \\to S \\to H$), las flechas forman un ángulo recto de $90^\\circ$, dando salida equilibrada $P(0) = P(1) = 0.50$.\n"
                            "3) Para $\\phi = \\pi$ ($H \\to Z \\to H$), la compuerta $Z$ invierte $180^\\circ$ la manecilla de $|1\\rangle$, volteando la interferencia constructiva al puerto $|1\\rangle$ ($P(1) = \\sin^2(\\pi/2) = 1$)."
                        ),
                        en=(
                            "Even before mastering full $\\mathbb{C}^N$ matrix algebra, you can track quantum circuits with exact precision by picturing each complex amplitude $z = r e^{i\\theta}$ as a **clock hand (2D arrow)**:\n"
                            "* The **length** $r$ of the arrow determines probability via its square ($P = r^2 = |z|^2$).\n"
                            "* The **angle** $\\theta$ where the hand points encodes its **phase**.\n\n"
                            "In Feynman's **sum-over-paths** picture, every computational path $|x_0\\rangle \\to |x_1\\rangle \\to |x_2\\rangle$ accumulates an amplitude equal to the product of gate entries along its edges. "
                            "Whenever multiple paths converge on the same final basis state $|k\\rangle$, nature instructs us to **add the clock hands vectorially first** and square only at readout: $P(k) = |\\sum_{\\gamma \\to k} \\mathcal{A}(\\gamma)|^2$. "
                            "Two length-$1/2$ arrows pointing at 12 o'clock ($0^\\circ$, $+$) reinforce into length $1$ ($P = 1$); one at 12 o'clock ($+$) and one at 6 o'clock ($180^\\circ$, $-$) **cancel identically to zero**. "
                            "In $H \\cdot P(\\phi) \\cdot H |0\\rangle$, exactly four two-step trajectories exist: two converge on $|0\\rangle$ ($|0\\rangle \\to |0\\rangle \\to |0\\rangle$ with amplitude $+1/2$ and $|0\\rangle \\to |1\\rangle \\to |0\\rangle$ with amplitude $+\\frac{1}{2}e^{i\\phi}$), while two converge on $|1\\rangle$ ($|0\\rangle \\to |0\\rangle \\to |1\\rangle$ with $+1/2$ and $|0\\rangle \\to |1\\rangle \\to |1\\rangle$ with $-\\frac{1}{2}e^{i\\phi}$, where the minus sign comes from $H_{11} = -1/\\sqrt{2}$).\n\n"
                            "The canonical physical realization of this mechanism is the **Mach-Zehnder interferometer**. A single photon enters the upper port ($|0\\rangle$) and hits a first $50:50$ beam splitter (modeled by $U_{\\text{BS}} = H$), splitting coherently across upper ($|0\\rangle$) and lower ($|1\\rangle$) paths. "
                            "Inside the lower arm we place a phase shifter $P(\\phi) = \\operatorname{diag}(1, e^{i\\phi})$ (physically a dielectric plate adding optical path delay $\\phi = 2\\pi n \\Delta L / \\lambda$) that rotates only the $|1\\rangle$ clock hand by angle $\\phi$ while preserving its length. "
                            "A second beam splitter $H$ then recombines both branches. Summing all four paths of $H \\cdot P(\\phi) \\cdot H |0\\rangle$ yields exact interference fringes while strictly conserving total photon probability $P(0) + P(1) = \\cos^2(\\phi/2) + \\sin^2(\\phi/2) = 1$:\n"
                            "1) At $\\phi = 0$ ($H \\to H$), both paths arrive in phase at $|0\\rangle$ ($P(0) = \\cos^2(0) = 1$) while port $|1\\rangle$ goes completely dark ($P(1) = 0$).\n"
                            "2) At $\\phi = \\pi/2$ ($H \\to S \\to H$), the two arrows meet at $90^\\circ$, splitting probabilities equally at $P(0) = P(1) = 0.50$.\n"
                            "3) At $\\phi = \\pi$ ($H \\to Z \\to H$), the $Z$ gate rotates the $|1\\rangle$ arrow by $180^\\circ$, redirecting $100\\%$ of constructive interference to $|1\\rangle$ ($P(1) = \\sin^2(\\pi/2) = 1$)."
                        ),
                    ),
                    equations=[
                        r"P(k) = \left|\sum_{\gamma \to k} \mathcal{A}(\gamma)\right|^2, \qquad U_{\text{MZ}}(\phi) = H \cdot \operatorname{diag}(1, e^{i\phi}) \cdot H",
                        r"P(0) = \cos^2\!\left(\frac{\phi}{2}\right), \qquad P(1) = \sin^2\!\left(\frac{\phi}{2}\right)",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Franjas de Interferencia Mach-Zehnder en H·P(φ)·H|0⟩",
                            en="Formal Derivation · Mach-Zehnder Interference Fringes from H·P(φ)·H|0⟩",
                        ),
                        summary=BiText(
                            es="Cálculo exacto en 4 pasos de las amplitudes finales y probabilidades P(0) = cos²(φ/2), P(1) = sin²(φ/2).",
                            en="4-step exact derivation of final amplitudes and Born probabilities P(0) = cos²(φ/2), P(1) = sin²(φ/2).",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Primer divisor de haz H|0⟩", en="Step 1 · First beam splitter H|0⟩"),
                                explanation=BiText(
                                    es="La primera compuerta Hadamard reparte la amplitud por igual entre ambas ramas con fase inicial idéntica.",
                                    en="The first Hadamard splits amplitude evenly across both arms with identical initial phase.",
                                ),
                                equation=r"|\psi_1\rangle = H|0\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Desplazamiento de fase P(φ) = diag(1, e^{iφ})", en="Step 2 · Phase shift P(φ) = diag(1, e^{iφ})"),
                                explanation=BiText(
                                    es="El desfasador actúa solo sobre el brazo inferior |1⟩, girando su manecilla un ángulo φ sin cambiar su módulo.",
                                    en="The phase plate acts solely on the lower |1⟩ arm, rotating its clock hand by angle φ while keeping unit magnitude.",
                                ),
                                equation=r"|\psi_2\rangle = P(\phi)|\psi_1\rangle = \frac{1}{\sqrt{2}}\left(|0\rangle + e^{i\phi}|1\rangle\right)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Recombinación en el segundo Hadamard H", en="Step 3 · Recombination at the second Hadamard H"),
                                explanation=BiText(
                                    es="Sustituimos H|0⟩ y H|1⟩ y agrupamos las dos trayectorias que llegan a |0⟩ y las dos que llegan a |1⟩.",
                                    en="Expand H|0⟩ and H|1⟩ and collect the two coherent paths landing on |0⟩ and on |1⟩.",
                                ),
                                equation=r"|\psi_3\rangle = H|\psi_2\rangle = \frac{1 + e^{i\phi}}{2}|0\rangle + \frac{1 - e^{i\phi}}{2}|1\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Factorización de semiángulo y regla de Born", en="Step 4 · Half-angle factorization & Born rule"),
                                explanation=BiText(
                                    es="Factorizando e^{iφ/2} emergen cos(φ/2) e i·sin(φ/2). Al tomar módulos al cuadrado, la fase global e^{iφ/2} desaparece.",
                                    en="Factoring out e^{iφ/2} exposes cos(φ/2) and i·sin(φ/2); squaring moduli eliminates the global phase e^{iφ/2}.",
                                ),
                                equation=r"|\psi_3\rangle = e^{i\phi/2}\left[\cos\!\left(\frac{\phi}{2}\right)|0\rangle - i\sin\!\left(\frac{\phi}{2}\right)|1\rangle\right] \implies P(0)=\cos^2\!\left(\frac{\phi}{2}\right),\; P(1)=\sin^2\!\left(\frac{\phi}{2}\right)",
                            ),
                        ],
                        takeaway=BiText(
                            es="La probabilidad de salida oscila suavemente entre 0 y 1 en función de la fase relativa φ, un fenómeno imposible en mezclas estocásticas sin términos cruzados.",
                            en="Output probabilities oscillate smoothly between 0 and 1 as a function of relative phase φ, impossible in non-interfering stochastic mixtures.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Verificación Computacional de Mach-Zehnder y Colapso por Medición Intermedia",
                        en="3. Mach-Zehnder Code Verification & Destructive Mid-Circuit Measurement",
                    ),
                    body=BiText(
                        es=(
                            "¿Por qué la fase relativa $\\phi$ es completamente invisible si mides justo después de $P(\\phi)$, y qué ocurre cuando un detector de camino (*which-path detector*) espía en medio del interferómetro?\n\n"
                            "Observa dos experimentos fundamentales:\n"
                            "1) **Medición inmediata tras $P(\\phi)$**: en el estado $|\\psi_2\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + e^{i\\phi}|1\\rangle)$, la probabilidad de observar $|1\\rangle$ en base $Z$ vale $|\\frac{e^{i\\phi}}{\\sqrt{2}}|^2 = \\frac{1}{2}$ para **cualquier** ángulo $\\phi$. Una medición directa en la base computacional es ciega a la fase relativa entre $|0\\rangle$ y $|1\\rangle$; necesitamos una compuerta de interferencia como $H$ (o una medición en la base rotada $X$/$Y$) para convertir esa diferencia angular en un contraste medible de conteos.\n"
                            "2) **Medición destructiva intermedia (`H -> [Measure Z] -> P(φ) -> H`)**: supón que colocamos un detector en base $Z$ entre el primer Hadamard y el desplazador de fase. Con probabilidad $1/2$, el estado colapsa proyectivamente a $|0\\rangle$; luego $P(\\phi)|0\\rangle = |0\\rangle$ y el segundo $H$ produce $|+\\rangle$ ($50\\%$ $|0\\rangle$, $50\\%$ $|1\\rangle$). Con el otro $1/2$ de probabilidad, colapsa a $|1\\rangle$; entonces $P(\\phi)|1\\rangle = e^{i\\phi}|1\\rangle$ añade solo una **fase global** multiplicativa sobre un único estado sin otra rama con la cual interferir, y el segundo $H$ produce $e^{i\\phi}|-\\rangle$ ($50\\%$ $|0\\rangle$, $50\\%$ $|1\\rangle$).\n\n"
                            "Al promediar ambas ramas clásicas desaparece toda dependencia de $\\phi$: sin importar si $\\phi = 0, \\pi/2$ o $\\pi$, el detector final registra invariablemente $50\\%$ $|0\\rangle$ y $50\\%$ $|1\\rangle$. "
                            "En física cuántica esto se cuantifica mediante la **visibilidad de franjas** $\\mathcal{V} = (P_{\\max} - P_{\\min}) / (P_{\\max} + P_{\\min})$ y el principio de **complementariedad**: obtener información de *qué camino* tomó la partícula destruye automáticamente el patrón de interferencia ($\\mathcal{V} \\to 0$), porque los elementos fuera de la diagonal $\\rho_{01} = \\rho_{10}^*$ de la matriz de densidad se anulan. Incluso si el detector es débil y solo aprende el camino parcialmente (dejando un solapamiento residual $\\langle e_0 | e_1 \\rangle = \\gamma$ entre sus estados puntero), el contraste cae proporcionalmente a $|\\gamma|$, trazando una transición continua entre coherencia pura ($|\\gamma|=1$, $\\mathcal{V}=1$) y mezcla estocástica ($\\gamma=0$, $\\mathcal{V}=0$)."
                        ),
                        en=(
                            "Why is relative phase $\\phi$ completely invisible under immediate $Z$-readout, and what happens when a which-path detector peeks inside the interferometer?\n\n"
                            "Compare two decisive behaviors:\n"
                            "1) **Immediate $Z$-measurement after $P(\\phi)$**: in $|\\psi_2\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + e^{i\\phi}|1\\rangle)$, the probability of observing $|1\\rangle$ in $Z$ equals $|\\frac{e^{i\\phi}}{\\sqrt{2}}|^2 = \\frac{1}{2}$ for **every** $\\phi$. Direct computational-basis readout cannot see relative phase; an interferometric rotation such as $H$ (or a rotated $X$/$Y$ basis readout) is mandatory to map angular phase into probability contrast.\n"
                            "2) **Destructive mid-circuit measurement (`H -> [Measure Z] -> P(φ) -> H`)**: place a $Z$-detector between the first Hadamard and the phase shifter. Half the time the state collapses projectively to $|0\\rangle$, so $P(\\phi)|0\\rangle = |0\\rangle$ and the second $H$ gives $|+\\rangle$ ($50\\%$ $|0\\rangle$, $50\\%$ $|1\\rangle$). The other half of the time it collapses to $|1\\rangle$, so $P(\\phi)|1\\rangle = e^{i\\phi}|1\\rangle$ applies only an unobservable **global phase** with no partner branch left to interfere against, and the second $H$ yields $e^{i\\phi}|-\\rangle$ ($50\\%$ $|0\\rangle$, $50\\%$ $|1\\rangle$).\n\n"
                            "Averaging both collapsed branches erases every trace of $\\phi$: regardless of whether $\\phi = 0, \\pi/2$, or $\\pi$, the final output locks onto $50\\%$ $|0\\rangle$ and $50\\%$ $|1\\rangle$. "
                            "In quantum physics this trade-off is quantified by **fringe visibility** $\\mathcal{V} = (P_{\\max} - P_{\\min}) / (P_{\\max} + P_{\\min})$ and **wave-particle complementarity**: acquiring which-path knowledge wipes out interference fringes ($\\mathcal{V} \\to 0$) by zeroing off-diagonal coherences $\\rho_{01} = \\rho_{10}^*$ in the density matrix. Even a weak probe leaving partial overlap $\\langle e_0 | e_1 \\rangle = \\gamma$ between pointer states attenuates fringe visibility proportionally to $|\\gamma|$, interpolating smoothly between full coherence ($|\\gamma|=1$, $\\mathcal{V}=1$) and classical randomness ($\\gamma=0$, $\\mathcal{V}=0$). Notice that this exact mechanism explains why unintended environmental coupling (decoherence) turns a sharp interferometer into a flat $50/50$ coin toss whenever stray photons or phonons record which arm the qubit traversed."
                        ),
                    ),
                    code_example=(
                        "import math\n"
                        "from qiskit import QuantumCircuit\n"
                        "from qiskit.quantum_info import Statevector\n\n"
                        "for phi, name in [(0.0, 'phi=0 (H->H)'), (math.pi / 2, 'phi=pi/2 (H->S->H)'), (math.pi, 'phi=pi (H->Z->H)')]:\n"
                        "    qc = QuantumCircuit(1)\n"
                        "    qc.h(0)\n"
                        "    qc.p(phi, 0)\n"
                        "    qc.h(0)\n"
                        "    sv = Statevector.from_instruction(qc)\n"
                        "    probs = {k: round(float(v), 4) for k, v in sv.probabilities_dict().items()}\n"
                        "    print(f'{name}: {probs}')\n"
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Interferómetro Mach-Zehnder en φ = 0, π/2, π vs. Medición Intermedia",
                            en="Worked Example · Mach-Zehnder Interferometer at φ = 0, π/2, π vs. Mid-Circuit Measurement",
                        ),
                        problem=BiText(
                            es="Partiendo de $|0\\rangle$, calcula el estado de salida y las probabilidades $(P(0), P(1))$ de $H \\cdot P(\\phi) \\cdot H |0\\rangle$ para $\\phi = 0, \\pi/2, \\pi$, y verifica qué cambia cuando se inserta una medición proyectiva en $Z$ tras el primer $H$.",
                            en="Starting from $|0\\rangle$, compute the output state and probabilities $(P(0), P(1))$ of $H \\cdot P(\\phi) \\cdot H |0\\rangle$ for $\\phi = 0, \\pi/2, \\pi$, and verify what changes when a projective $Z$-measurement is inserted after the first $H$.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Caso φ = 0 (Identidad coherente H² = I)", en="Step 1 · Case φ = 0 (Coherent identity H² = I)"),
                                explanation=BiText(
                                    es="Con P(0) = I, las amplitudes de |0⟩ suman 1/2 + 1/2 = 1 y las de |1⟩ se cancelan (+1/2 − 1/2 = 0).",
                                    en="With P(0) = I, amplitudes on |0⟩ add to 1/2 + 1/2 = 1 while amplitudes on |1⟩ cancel (+1/2 − 1/2 = 0).",
                                ),
                                equation=r"\phi = 0 \implies |\psi_3\rangle = |0\rangle,\quad P(0) = \cos^2(0) = 1.0,\; P(1) = 0.0",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Caso φ = π/2 (Puerta S entre Hadamards)", en="Step 2 · Case φ = π/2 (S gate between Hadamards)"),
                                explanation=BiText(
                                    es="La puerta S asigna fase +i a |1⟩; el segundo H combina 1+i y 1−i produciendo amplitudes de módulo 1/√2 en ambos estados.",
                                    en="The S gate assigns phase +i to |1⟩; the second H combines 1+i and 1−i into equal-magnitude 1/√2 amplitudes.",
                                ),
                                equation=r"\phi = \frac{\pi}{2} \implies |\psi_3\rangle = \frac{1+i}{2}|0\rangle + \frac{1-i}{2}|1\rangle,\quad P(0) = P(1) = \frac{2}{4} = 0.50",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Caso φ = π (Inversión total H·Z·H = X)", en="Step 3 · Case φ = π (Complete inversion H·Z·H = X)"),
                                explanation=BiText(
                                    es="Como e^{iπ} = −1, P(π) = Z transforma |+⟩ en |−⟩ y el segundo Hadamard enfoca el 100% de probabilidad en |1⟩.",
                                    en="Since e^{iπ} = −1, P(π) = Z maps |+⟩ to |−⟩ and the second Hadamard steers 100% of probability onto |1⟩.",
                                ),
                                equation=r"\phi = \pi \implies |\psi_3\rangle = |1\rangle,\quad P(0) = 0.0,\; P(1) = \sin^2(\pi/2) = 1.0",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Colapso por medición intermedia en Z", en="Step 4 · Mid-circuit Z-measurement collapse"),
                                explanation=BiText(
                                    es="Al proyectar ρ₁ = |+⟩⟨+| con P₀ρ₁P₀ + P₁ρ₁P₁ desaparecen las coherencias fuera de la diagonal, dejando ρ_meas = I/2 y P(0)=P(1)=0.50 para todo φ.",
                                    en="Projecting ρ₁ = |+⟩⟨+| via P₀ρ₁P₀ + P₁ρ₁P₁ kills off-diagonal coherences, yielding ρ_meas = I/2 and P(0)=P(1)=0.50 for every φ.",
                                ),
                                equation=r"\rho_{\text{meas}} = \frac{1}{2}|0\rangle\langle 0| + \frac{1}{2}|1\rangle\langle 1| = \frac{I}{2} \implies H P(\phi) \frac{I}{2} P(\phi)^\dagger H = \frac{I}{2}",
                            ),
                        ],
                        result=BiText(
                            es="La evolución coherente modula $(P(0), P(1))$ de $(1,0)$ a $(0.5,0.5)$ y $(0,1)$ al variar $\\phi$, mientras cualquier medición intermedia borra las franjas fijando $(0.5, 0.5)$ constante.",
                            en="Coherent interference steers $(P(0), P(1))$ from $(1,0)$ through $(0.5,0.5)$ to $(0,1)$ as $\\phi$ varies, whereas mid-circuit measurement erases all fringes at $(0.5, 0.5)$.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import DensityMatrix, Statevector\n\n"
                            "for phi, label in [(0.0, '0'), (math.pi / 2.0, 'pi/2'), (math.pi, 'pi')]:\n"
                            "    qc = QuantumCircuit(1)\n"
                            "    qc.h(0)\n"
                            "    qc.p(phi, 0)\n"
                            "    qc.h(0)\n"
                            "    sv = Statevector.from_instruction(qc)\n"
                            "    probs = sv.probabilities()\n"
                            "    p0_theory = math.cos(phi / 2.0) ** 2\n"
                            "    p1_theory = math.sin(phi / 2.0) ** 2\n"
                            "    assert np.isclose(probs[0], p0_theory) and np.isclose(probs[1], p1_theory)\n"
                            "    print(f'Coherent phi={label}: P(0)={probs[0]:.4f}, P(1)={probs[1]:.4f}')\n\n"
                            "    H = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / math.sqrt(2.0)\n"
                            "    P_gate = np.diag([1.0, np.exp(1j * phi)])\n"
                            "    rho = DensityMatrix.from_label('0').data\n"
                            "    rho_after_h1 = H @ rho @ H.conj().T\n"
                            "    P0 = np.array([[1.0, 0.0], [0.0, 0.0]], dtype=complex)\n"
                            "    P1 = np.array([[0.0, 0.0], [0.0, 1.0]], dtype=complex)\n"
                            "    rho_measured = P0 @ rho_after_h1 @ P0 + P1 @ rho_after_h1 @ P1\n"
                            "    rho_final = H @ P_gate @ rho_measured @ P_gate.conj().T @ H.conj().T\n"
                            "    p0_meas = float(np.real(rho_final[0, 0]))\n"
                            "    p1_meas = float(np.real(rho_final[1, 1]))\n"
                            "    assert np.isclose(p0_meas, 0.5) and np.isclose(p1_meas, 0.5)\n"
                            "    print(f'Measured mid-circuit phi={label}: P(0)={p0_meas:.4f}, P(1)={p1_meas:.4f}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Trampas Iniciales: Paralelismo Exponencial y Variables Ocultas Clásicas",
                        en="4. Beginner Traps: The Exponential Parallelism Myth & Classical Hidden Variables",
                    ),
                    body=BiText(
                        es=(
                            "Antes de pasar en la Lección 2 al álgebra lineal formal en $\\mathbb{C}^N$, fija estas dos verdades críticas para no caer en mitos de divulgación:\n\n"
                            "* **Trampa 1 (`parallelism-myth`): \"Un computador cuántico prueba los $2^n$ caminos y te lee todas las respuestas a la vez\"**. "
                            "Es cierto que aplicar $H^{\\otimes n}$ seguido de un oráculo $U_f$ prepara la superposición $\\frac{1}{\\sqrt{2^n}} \\sum_{x=0}^{2^n-1} |x\\rangle |f(x)\\rangle$. "
                            "Sin embargo, el **teorema de Holevo** y la regla de Born garantizan que una medición proyectiva de $n$ qubits entrega como máximo $n$ bits clásicos de información accesible: **una única muestra aleatoria $(x_0, f(x_0))$**, idéntica en contenido informativo a elegir un $x_0$ al azar en una computadora portátil. "
                            "Tampoco puedes clonar el estado para leer múltiples ramas, porque el **teorema de no clonación** prohíbe copiar un estado cuántico desconocido. "
                            "La ventaja cuántica real nace exclusivamente cuando un algoritmo (como la Transformada Cuántica de Fourier en Shor o la reflexión de difusión en Grover) orquesta **interferencia destructiva** sobre todas las ramas incorrectas y **constructiva** sobre una propiedad global o período oculto antes de medir.\n\n"
                            "* **Trampa 2 (`classical-hidden-variable`): \"Superposición y entrelazamiento son solo ignorancia clásica o comunicación instantánea\"**. "
                            "Como vimos con $H^2 = I$ y el interferómetro de Mach-Zehnder, ningún modelo de probabilidad clásica no negativa ni variable oculta local ingenua puede reproducir la cancelación destructiva exacta ni alcanzar la violación cuántica $S = 2\\sqrt{2} > 2$ en la desigualdad CHSH de Bell. "
                            "Y aunque dos qubits entrelazados exhiben correlaciones conjuntas más fuertes que cualquier par de monedas clásicas, el **teorema de no-comunicación** impide usar el colapso para enviar mensajes más rápido que la luz: la estadística marginal local de un observador remoto permanece invariante en $50/50$ (estado reducido $I/2$) hasta que recibe bits clásicos por un canal convencional.\n\n"
                            "* **Por qué viene ahora Bra-Ket $\\mathbb{C}^N$**: con 1 qubit bastan 2 manecillas de reloj; con 3 qubits ya interactúan 8 manecillas, y con 50 qubits conviven $2^{50}$ amplitudes complejas. Necesitamos notación Dirac, producto interno y matrices unitarias para manipular exactamente esos relojes."
                        ),
                        en=(
                            "Before entering formal $\\mathbb{C}^N$ linear algebra in Lesson 2, lock in these two non-negotiable guardrails against popular misconceptions:\n\n"
                            "* **Trap 1 (`parallelism-myth`): \"A quantum computer evaluates all $2^n$ inputs and prints every answer at once\"**. "
                            "While applying $H^{\\otimes n}$ followed by an oracle $U_f$ indeed forms $\\frac{1}{\\sqrt{2^n}} \\sum_{x=0}^{2^n-1} |x\\rangle |f(x)\\rangle$, **Holevo's bound** and Born's rule guarantee that reading an $n$-qubit register returns at most $n$ classical bits of accessible information: **one single random sample $(x_0, f(x_0))$**, no more informative than picking $x_0$ randomly on a laptop. "
                            "Nor can you duplicate the register to inspect more branches, because the **no-cloning theorem** forbids copying an arbitrary unknown quantum state. "
                            "Genuine quantum speedups only emerge when an algorithm (such as the Quantum Fourier Transform in Shor or diffusion reflection in Grover) steers **destructive interference** onto wrong answers and **constructive interference** onto a global structure or hidden period prior to readout. In every successful quantum algorithm, amplitude cancellation across exponential paths is the engine of speedup, never passive parallel evaluation.\n\n"
                            "* **Trap 2 (`classical-hidden-variable`): \"Superposition and entanglement are mere classical ignorance or faster-than-light signaling\"**. "
                            "As $H^2 = I$ and Mach-Zehnder fringes proved, no non-negative stochastic model or naive local hidden-variable coin can reproduce exact destructive cancellation or reach the Tsirelson quantum value $S = 2\\sqrt{2} > 2$ in Bell's CHSH inequality. "
                            "Furthermore, while entangled qubits display stronger joint correlations than classical coins, the **no-communication theorem** forbids superluminal signaling: a distant partner's local marginal outcome statistics stay locked at $50/50$ (reduced state $I/2$) until classical bits arrive over a standard channel.\n\n"
                            "* **Why Dirac $\\mathbb{C}^N$ comes next**: 1 qubit has 2 clock hands, 3 qubits juggle 8 hands, and 50 qubits carry $2^{50}$ complex amplitudes. Formal Bra-Ket vectors, inner products, and unitary matrices give us exact mastery over those amplitudes."
                        ),
                    ),
                    equations=[
                        r"\frac{1}{\sqrt{2^n}}\sum_{x=0}^{2^n-1}|x\rangle|f(x)\rangle \xrightarrow{\text{Medir ahora}} |x_0\rangle|f(x_0)\rangle \quad (\text{1 sola muestra aleatoria})",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-visual-parallel-myth",
                        prompt=BiText(
                            es="Un circuito de 20 qubits prepara la superposición uniforme de todos los estados |x⟩|f(x)⟩ y mide inmediatamente en base Z. ¿Cuántos valores de f(x) logra leer en una ejecución?",
                            en="A 20-qubit circuit prepares the uniform superposition over all |x⟩|f(x)⟩ and measures immediately in Z. How many values of f(x) can you read in one shot?",
                        ),
                        options=[
                            BiText(
                                es="Todos los 2²⁰ ≈ 1 millón de pares (x, f(x)) simultáneamente gracias al paralelismo lineal de la mecánica cuántica",
                                en="All 2²⁰ ≈ 1 million (x, f(x)) pairs simultaneously thanks to linear quantum parallelism",
                            ),
                            BiText(
                                es="Solo 1 par aleatorio (x, f(x)) porque la medición proyecta a un único estado base",
                                en="Only 1 random pair (x, f(x)) because measurement collapses to one basis state",
                            ),
                            BiText(
                                es="Los 20 bits exactos correspondientes al mínimo global de f(x) sin interferencia",
                                en="The exact 20 bits encoding the global minimum of f(x) without interference",
                            ),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="La medición colapsa la superposición a una única muestra aleatoria; sin interferencia previa no hay ventaja sobre muestrear f(x) al azar clásicamente.",
                            en="Measurement collapses the state onto a single random basis outcome; without prior interference, it equals classical random sampling.",
                        ),
                        misconception_tag="parallelism-myth",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="visual_interference",
                default_result_tab="circles",
                title=BiText(
                    es="Lab de Interferencia y Discos de Fase (Step-by-Step)",
                    en="Step-by-Step Interference & Phase Clocks Lab",
                ),
                instructions=BiText(
                    es="Usa la barra Paso a Paso en Circuit Studio y la pestaña 'Discos de Fase' para observar H -> H (100% |0⟩), luego inserta una puerta Z en medio para ver cómo gira la aguja 180° y convierte el resultado en 100% |1⟩.",
                    en="Use the Step-Through scrubber and 'Phase Clocks' tab in Circuit Studio to watch H -> H (100% |0⟩), then insert a Z gate in the middle to flip the phase hand by 180° and reach 100% |1⟩.",
                ),
                missions=[
                    LabMission(
                        id="mis-visual-hzh",
                        title=BiText(
                            es="Misión 1 · Invertir el resultado de interferencia con Z",
                            en="Mission 1 · Flip Interference Outcome Using Z",
                        ),
                        poe_predict_prompt=BiText(
                            es="Predice ANTES de editar el circuito: en `H -> H` obtienes 100% |0⟩. Si colocas una puerta Z entre ambos Hadamards (`H -> Z -> H`), ¿qué verás al simular?",
                            en="Predict BEFORE editing the circuit: `H -> H` yields 100% |0⟩. If you place a Z gate between both Hadamards (`H -> Z -> H`), what happens?",
                        ),
                        poe_predict_options=[
                            BiText(es="Seguirá dando 100% |0⟩ porque Z no cambia probabilidades en |+⟩", en="Still 100% |0⟩ because Z does not alter |+⟩ probabilities"),
                            BiText(es="Dará 50% |0⟩ y 50% |1⟩ porque Z rompe la coherencia", en="50% |0⟩ and 50% |1⟩ because Z breaks coherence"),
                            BiText(es="Cambiará a 100% |1⟩ porque Z invierte el signo de |1⟩ antes del segundo H", en="Flips to 100% |1⟩ because Z inverts the |1⟩ sign before the second H"),
                        ],
                        poe_predict_correct=2,
                        goal=BiText(
                            es="Modifica el circuito en el lienzo para que prepare el estado |1⟩ con >99% de probabilidad usando solo puertas H y Z (sin usar X).",
                            en="Edit the circuit canvas to prepare |1⟩ with >99% probability using only H and Z gates (without X).",
                        ),
                        verify_kind="circuit_state",
                        verify_params={"target_bitstring": "1", "min_prob": 0.98, "forbid_gates": ["x", "rx", "ry"]},
                        explain_prompt=BiText(
                            es="¡Exacto! H|0⟩ = (|0⟩+|1⟩)/√2; Z invierte el reloj de |1⟩ a −|1⟩ dando |−⟩; el segundo H hace interferir |0⟩ a cero y refuerza |1⟩ al 100%.",
                            en="Spot on! H|0⟩ = (|0⟩+|1⟩)/√2; Z flips the |1⟩ clock hand to −|1⟩ forming |−⟩; the second H cancels |0⟩ and boosts |1⟩ to 100%.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-visual-coin-vs-qubit",
                    prompt=BiText(
                        es="Tienes una caja negra con 1 bit/qubit en |0⟩ y aplicas una puerta H. Luego aplicas una segunda puerta H y mides en base Z, obteniendo |0⟩ en 1000 de 1000 disparos. ¿Qué había dentro de la caja?",
                        en="You start a black-box bit/qubit in |0⟩, apply H, then apply a second H and measure in Z, getting |0⟩ in 1000/1000 shots. What was inside the box?",
                    ),
                    options=[
                        BiText(es="Un qubit cuántico coherente cuyo estado intermedio |+⟩ interfirió constructivamente hacia |0⟩", en="A coherent qubit whose intermediate |+⟩ state constructively interfered back to |0⟩"),
                        BiText(es="Una moneda clásica justa de Markov lanzada dos veces seguidas de forma estadísticamente independiente sin memoria de fase", en="A fair classical Markov coin flipped twice in a row with full statistical independence and no phase memory"),
                        BiText(es="Un generador pseudoaleatorio clásico con semilla fija en cada compuerta", en="A classical PRNG with a fixed seed inside each gate"),
                        BiText(es="Un estado mixto clásico 50% |0⟩ + 50% |1⟩ tras la primera puerta", en="A classical 50/50 statistical mixture after the first gate"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Una moneda de Markov o mezcla 50/50 aplicada dos veces daría 50/50 al final porque las entradas no negativas no pueden cancelarse. Solo amplitudes coherentes cumplen H² = I.",
                        en="A Markov coin or 50/50 mixture applied twice yields 50/50 at the end since non-negative weights never cancel. Only coherent amplitudes obey H² = I.",
                    ),
                    misconception_tag="classical-hidden-variable",
                    tier2_prompt=BiText(
                        es="Nivel 2 · ¿Por qué falla cualquier matriz estocástica de Markov para explicar H → H = I tras una primera etapa 50/50?",
                        en="Tier 2 · Why does any classical Markov stochastic matrix fail to explain H → H = I after a 50/50 first stage?",
                    ),
                    tier2_options=[
                        BiText(es="Porque las matrices de Markov no pueden actuar sobre el vector base (1, 0)ᵀ de dimensión 2", en="Because Markov matrices cannot act on the 2D computational basis vector (1, 0)ᵀ"),
                        BiText(es="Porque sus entradas son reales ≥ 0 y nunca pueden cancelarse a 0 en (M²)₁₀", en="Because its entries are real ≥ 0 and can never cancel to 0 inside (M²)₁₀"),
                        BiText(es="Porque toda matriz estocástica de Markov introduce necesariamente una fase imaginaria +i", en="Because every Markov stochastic matrix necessarily injects an imaginary +i phase"),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Con entradas M_{jk} ≥ 0 y suma de columnas igual a 1, ninguna suma de productos positivos puede cancelarse para producir (0.5, 0.5) → (1, 0).",
                        en="With entries M_{jk} ≥ 0 and unit column sums, sums of non-negative products cannot cancel to map (0.5, 0.5) back to (1, 0).",
                    ),
                ),
                QuizQuestion(
                    id="q2-visual-clock-cancel",
                    prompt=BiText(
                        es="Dos caminos cuánticos llegan al estado |01⟩ con relojes de fase de igual longitud (1/√2 cada uno), pero uno apunta a las 12 (0°) y el otro a las 6 (180°). ¿Qué probabilidad tiene |01⟩?",
                        en="Two quantum paths reach |01⟩ with equal-length phase clocks (1/√2 each), one pointing at 12 o'clock (0°) and the other at 6 o'clock (180°). What is P(|01⟩)?",
                    ),
                    options=[
                        BiText(es="1.0 (la longitud total de las amplitudes se suma aritméticamente sin importar el ángulo de fase relativa)", en="1.0 (the total amplitude lengths add arithmetically regardless of their relative phase angle)"),
                        BiText(es="0.5 (se promedian las probabilidades individuales 1/2 y 1/2)", en="0.5 (the individual probabilities 1/2 and 1/2 average out)"),
                        BiText(es="0.25 (se multiplican ambas magnitudes antes de medir)", en="0.25 (both magnitudes multiply prior to readout)"),
                        BiText(es="0.0 (las flechas opuestas suman vector nulo antes de elevar al cuadrado)", en="0.0 (opposite arrows sum to zero before squaring)"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Sumamos las flechas como vectores: (+1/√2) + (−1/√2) = 0, y 0² = 0 (interferencia destructiva total).",
                        en="Adding amplitudes as vectors gives (+1/√2) + (−1/√2) = 0, so P = 0² = 0 (complete destructive interference).",
                    ),
                ),
                QuizQuestion(
                    id="q3-visual-z-effect",
                    prompt=BiText(
                        es="Comparas dos estados de 1 qubit: |+⟩ = (|0⟩ + |1⟩)/√2 y |−⟩ = (|0⟩ − |1⟩)/√2. Si mides inmediatamente en base Z = {|0⟩, |1⟩}, ¿qué cambia entre ambos?",
                        en="You compare |+⟩ = (|0⟩ + |1⟩)/√2 and |−⟩ = (|0⟩ − |1⟩)/√2. If you measure immediately in the Z = {|0⟩, |1⟩} basis, what differs?",
                    ),
                    options=[
                        BiText(es="Nada en Z (ambos dan 50% |0⟩ y 50% |1⟩); la diferencia de signo solo se revela al interferir con H", en="Nothing in Z (both give 50% |0⟩ and 50% |1⟩); the sign difference only appears after interfering via H"),
                        BiText(es="|+⟩ mide 100% |0⟩ mientras que |−⟩ mide 100% |1⟩ directamente en la base computacional Z sin rotar", en="|+⟩ yields 100% |0⟩ whereas |−⟩ yields 100% |1⟩ directly in the Z computational basis without rotating"),
                        BiText(es="|−⟩ da probabilidad negativa −50% al medir |1⟩", en="|−⟩ yields negative −50% probability when measuring |1⟩"),
                        BiText(es="|+⟩ es puro mientras |−⟩ es un estado mixto con entropía 1", en="|+⟩ is pure whereas |−⟩ is a mixed state of entropy 1"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Como |+1/√2|² = |−1/√2|² = 0.5, la medición directa en Z no ve la fase relativa. Para distinguirlos aplicas H antes de medir.",
                        en="Since |+1/√2|² = |−1/√2|² = 0.5, direct Z readout hides relative phase; applying H converts the phase flip into a distinguishable bit flip.",
                    ),
                    misconception_tag="global-vs-relative-phase",
                ),
                QuizQuestion(
                    id="q4-visual-midmeasure",
                    prompt=BiText(
                        es="En el circuito Mach-Zehnder H → [Medir Z] → P(π) → H partiendo de |0⟩, ¿cuál es la distribución estadística final tras el segundo H?",
                        en="In the circuit H → [Measure Z] → P(π) → H starting from |0⟩, what is the final output distribution after the second H?",
                    ),
                    options=[
                        BiText(es="100% |1⟩ porque la compuerta P(π) = Z siempre invierte el resultado de interferencia entre dos Hadamards sin importar mediciones intermedias", en="100% |1⟩ because P(π) = Z always flips interference between two Hadamards regardless of mid-circuit measurements"),
                        BiText(es="50% |0⟩ y 50% |1⟩ porque la medición intermedia colapsó a |0⟩ o |1⟩ destruyendo la coherencia", en="50% |0⟩ and 50% |1⟩ because mid-circuit readout collapsed to |0⟩ or |1⟩, breaking coherence"),
                        BiText(es="100% |0⟩ porque medir neutraliza el efecto de la fase π", en="100% |0⟩ because measurement cancels out the π phase gate"),
                        BiText(es="75% |1⟩ y 25% |0⟩ por interferencia parcial", en="75% |1⟩ and 25% |0⟩ due to partial interference"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Tras medir en Z, el estado es definitivamente |0⟩ (50%) o |1⟩ (50%); P(π) solo aporta fase global e^{iπ} en |1⟩ y el segundo H entrega 50/50.",
                        en="Mid-circuit Z readout collapses the state to |0⟩ or |1⟩; P(π) becomes a mere global phase on |1⟩ and the second H yields 50/50.",
                    ),
                    misconception_tag="measurement-reversible",
                ),
                QuizQuestion(
                    id="q5-visual-parallel-qpu",
                    prompt=BiText(
                        es="Un compañero afirma: 'Como 3 qubits están en superposición de 8 estados, al medir una vez el circuito leemos los 8 valores a la vez'. ¿Qué es correcto?",
                        en="A colleague claims: 'Since 3 qubits hold a superposition of 8 states, measuring once reads all 8 answers at once.' Which statement is accurate?",
                    ),
                    options=[
                        BiText(es="Sí, pero solo si los qubits están entrelazados en un estado GHZ", en="Yes, provided the 3 qubits are entangled in a GHZ state"),
                        BiText(es="Sí, la regla de Born devuelve simultáneamente el vector completo de 8 amplitudes complejas en cada disparo individual del hardware", en="Yes, Born's rule simultaneously outputs the complete 8-amplitude complex statevector on every single hardware shot"),
                        BiText(es="No: cada medición devuelve un único bitstring de 3 bits; la ventaja exige interferencia previa", en="No: every shot returns a single 3-bit string; speedup requires prior interference"),
                        BiText(es="No, porque en 3 qubits solo caben 3 amplitudes distintas", en="No, because 3 qubits only store 3 distinct amplitudes"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Cada shot de un computador cuántico devuelve una sola muestra de n bits. El arte de los algoritmos cuánticos consiste en concentrar amplitud en la respuesta correcta antes de medir.",
                        en="Each QPU shot outputs one n-bit sample. Quantum algorithm design is the art of concentrating amplitude on the right answer prior to measurement.",
                    ),
                    misconception_tag="parallelism-myth",
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si solo leemos un resultado por ejecución, ¿de dónde sale la ventaja cuántica en algoritmos como Grover o Shor?",
                        en="Tier 2 · If readout returns only one sample per run, where does quantum speedup in Grover or Shor come from?",
                    ),
                    tier2_options=[
                        BiText(es="De interferir amplitudes constructivamente hacia la solución correcta y destructivamente en las erróneas", en="From interfering amplitudes constructively on correct solutions and destructively on wrong ones"),
                        BiText(es="De ejecutar las puertas físicas a velocidades superiores a la de la luz dentro del refrigerador de dilución criogénico", en="From running physical gates faster than light inside the cryogenic dilution refrigerator"),
                        BiText(es="De clonar exactamente el estado antes de medir para conservar todas las ramas computacionales intactas en otro registro", en="From cloning the quantum state exactly prior to readout to preserve every computational branch in another register"),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="La interferencia dirigida (QFT en Shor, difusión en Grover) concentra la probabilidad sobre las respuestas buscadas antes de colapsar.",
                        en="Engineered interference (QFT in Shor, diffusion in Grover) focuses probability onto target outcomes before collapse.",
                    ),
                ),
                QuizQuestion(
                    id="q6-visual-mz-phi",
                    prompt=BiText(
                        es="En un interferómetro Mach-Zehnder H · P(φ) · H |0⟩ con desfase φ = π/2 (puerta S en medio), ¿qué probabilidad P(1) = sin²(φ/2) se mide en el puerto |1⟩?",
                        en="In a Mach-Zehnder interferometer H · P(φ) · H |0⟩ with phase shift φ = π/2 (an S gate in between), what probability P(1) = sin²(φ/2) is measured at port |1⟩?",
                    ),
                    options=[
                        BiText(es="1.00 (todo desfase distinto de cero invierte por completo la población hacia el puerto |1⟩)", en="1.00 (any nonzero phase shift completely inverts population into port |1⟩)"),
                        BiText(es="0.00 (la fase imaginaria +i de S es global y no altera las franjas de Hadamard)", en="0.00 (the imaginary +i phase from S is global and leaves Hadamard fringes untouched)"),
                        BiText(es="0.25 (correspondiente al cuadrado de la mitad del ángulo π/4)", en="0.25 (corresponding to the square of half the π/4 angle)"),
                        BiText(es="0.50 (las flechas a 90° dividen el flujo 50/50 entre |0⟩ y |1⟩)", en="0.50 (90° orthogonal phase arrows split output 50/50 between |0⟩ and |1⟩)"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Para φ = π/2, sin²(φ/2) = sin²(π/4) = (1/√2)² = 0.50, exactamente a mitad de camino entre H·H (0) y H·Z·H (1).",
                        en="At φ = π/2, sin²(φ/2) = sin²(π/4) = (1/√2)² = 0.50, halfway between H·H (0) and H·Z·H (1).",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-visual-mz-prob",
                    prompt=BiText(
                        es="Un interferómetro de Mach-Zehnder $U_{{\\text{{MZ}}}}(\\phi) = H \\cdot \\operatorname{{diag}}(1, e^{{i\\phi}}) \\cdot H$ actúa sobre $|0\\rangle$ con ángulo de fase $\\phi = {deg}^\\circ$. Calcula la probabilidad exacta $P(|1\\rangle) = \\sin^2(\\phi / 2)$ en el puerto $|1\\rangle$.",
                        en="A Mach-Zehnder interferometer $U_{{\\text{{MZ}}}}(\\phi) = H \\cdot \\operatorname{{diag}}(1, e^{{i\\phi}}) \\cdot H$ acts on $|0\\rangle$ with phase angle $\\phi = {deg}^\\circ$. Compute the exact output probability $P(|1\\rangle) = \\sin^2(\\phi / 2)$ at port $|1\\rangle$.",
                    ),
                    unit="",
                    numeric_answer=0.25,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$P(|1\\rangle) = \\sin^2({deg}^\\circ / 2)$",
                        en="$P(|1\\rangle) = \\sin^2({deg}^\\circ / 2)$",
                    ),
                    explanation=BiText(
                        es="Por la fórmula de Mach-Zehnder, $H \\cdot P(\\phi) \\cdot H |0\\rangle$ produce $P(|1\\rangle) = \\sin^2(\\phi / 2)$ para $\\phi = {deg}^\\circ$.",
                        en="By the Mach-Zehnder formula, $H \\cdot P(\\phi) \\cdot H |0\\rangle$ yields $P(|1\\rangle) = \\sin^2(\\phi / 2)$ for $\\phi = {deg}^\\circ$.",
                    ),
                    variants=[
                        NumericVariant(params={"deg": 60}, numeric_answer=0.25),
                        NumericVariant(params={"deg": 90}, numeric_answer=0.50),
                        NumericVariant(params={"deg": 120}, numeric_answer=0.75),
                    ],
                ),
                NumericQuestion(
                    id="num-visual-path-interference",
                    prompt=BiText(
                        es="Dos trayectorias computacionales coherentes convergen al estado base $|1\\rangle$ con amplitudes reales $c_1 = {c1}$ y $c_2 = {c2}$ (con signo opuesto). Calcula la probabilidad resultante $P(|1\\rangle) = |c_1 + c_2|^2$ tras interferir.",
                        en="Two coherent computational paths converge on basis state $|1\\rangle$ with real amplitudes $c_1 = {c1}$ and $c_2 = {c2}$ (opposite sign). Compute the resulting probability $P(|1\\rangle) = |c_1 + c_2|^2$ after interference.",
                    ),
                    unit="",
                    numeric_answer=0.16,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$P(|1\\rangle) = ({c1} + ({c2}))^2$",
                        en="$P(|1\\rangle) = ({c1} + ({c2}))^2$",
                    ),
                    explanation=BiText(
                        es="Sumamos primero las amplitudes con su signo ($c_1 + c_2$) y luego tomamos el cuadrado $|c_1 + c_2|^2$.",
                        en="First add the signed amplitudes ($c_1 + c_2$), then square the net amplitude $|c_1 + c_2|^2$.",
                    ),
                    misconception_tag="classical-hidden-variable",
                    variants=[
                        NumericVariant(params={"c1": 0.6, "c2": -0.2}, numeric_answer=0.16),
                        NumericVariant(params={"c1": 0.7, "c2": -0.2}, numeric_answer=0.25),
                        NumericVariant(params={"c1": 0.8, "c2": -0.2}, numeric_answer=0.36),
                    ],
                ),
                NumericQuestion(
                    id="num-visual-normalize-prob",
                    prompt=BiText(
                        es="Preparas el estado sin normalizar $|\\tilde{{\\psi}}\\rangle = {a}|0\\rangle - {b}|1\\rangle$. Tras normalizar para que las probabilidades sumen $1$, ¿cuál es la probabilidad exacta $P(|0\\rangle)$ de medir $|0\\rangle$?",
                        en="You prepare the unnormalized state $|\\tilde{{\\psi}}\\rangle = {a}|0\\rangle - {b}|1\\rangle$. After normalizing so total probability equals $1$, what is the exact probability $P(|0\\rangle)$?",
                    ),
                    unit="",
                    numeric_answer=0.36,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$P(|0\\rangle) = {a}^2 / ({a}^2 + (-{b})^2)$",
                        en="$P(|0\\rangle) = {a}^2 / ({a}^2 + (-{b})^2)$",
                    ),
                    explanation=BiText(
                        es="La norma al cuadrado es $a^2 + b^2$, de modo que $P(|0\\rangle) = a^2 / (a^2 + b^2)$ independientemente del signo negativo en $|1\\rangle$.",
                        en="The squared norm is $a^2 + b^2$, giving $P(|0\\rangle) = a^2 / (a^2 + b^2)$ regardless of the minus sign on $|1\\rangle$.",
                    ),
                    variants=[
                        NumericVariant(params={"a": 3, "b": 4}, numeric_answer=0.36),
                        NumericVariant(params={"a": 4, "b": 3}, numeric_answer=0.64),
                        NumericVariant(params={"a": 1, "b": 2}, numeric_answer=0.20),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Quantum Country: Quantum Computing for the Very Curious",
                    authors_or_org="Andy Matuschak & Michael A. Nielsen",
                    year=2019,
                    url="https://quantum.country/qcvc",
                ),
                Reference(
                    title="IBM Quantum Learning: Basics of Quantum Information (Single Systems)",
                    authors_or_org="John Watrous / IBM Quantum",
                    year=2025,
                    url="https://learning.quantum.ibm.com/course/basics-of-quantum-information/single-systems",
                ),
            ],
            tags=["intuition", "superposition", "interference", "mach-zehnder", "measurement"],
        ),
        Lesson(
            id="math-complex-braket",
            track_id="core-math",
            order=2,
            title=BiText(
                es="Números Complejos, Espacios de Hilbert C^n y Notación Bra-Ket",
                en="Complex Numbers, C^n Hilbert Spaces & Dirac Bra-Ket Notation",
            ),
            summary=BiText(
                es="Axiomas del producto interno complejo en ℂⁿ, sesquilinealidad, kets/bras, productos externos, resolución de la identidad, Cauchy-Schwarz, Gram-Schmidt y errores típicos en NumPy.",
                en="Complex inner product axioms on ℂⁿ, sesquilinearity, kets/bras, outer products, resolution of the identity, Cauchy-Schwarz, Gram-Schmidt, and NumPy pitfalls.",
            ),
            difficulty="beginner",
            estimated_minutes=45,
            prerequisites=["math-visual-intuition"],
            learning_objectives=[
                BiText(
                    es="Formular espacios de Hilbert complejos ℂⁿ usando los axiomas del producto interno euclídeo (simetría hermítica, positividad y sesquilinealidad ⟨αφ|βψ⟩ = α*β⟨φ|ψ⟩).",
                    en="Formulate complex Hilbert spaces ℂⁿ via Euclidean inner product axioms (Hermitian symmetry, positivity, and sesquilinearity ⟨αφ|βψ⟩ = α*β⟨φ|ψ⟩).",
                ),
                BiText(
                    es="Distinguir productos internos ⟨ψ|φ⟩ (escalares) de productos externos |ψ⟩⟨φ| (proyectores de rango 1) y aplicar la resolución de la identidad ∑|e_k⟩⟨e_k| = I junto con Cauchy-Schwarz.",
                    en="Distinguish scalar inner products ⟨ψ|φ⟩ from rank-1 outer products |ψ⟩⟨φ|, and apply resolution of the identity ∑|e_k⟩⟨e_k| = I and Cauchy-Schwarz.",
                ),
                BiText(
                    es="Ejecutar ortonormalización de Gram-Schmidt y calcular probabilidades de Born en bases ortonormales arbitrarias evitando errores de conjugación y np.dot vs. np.vdot.",
                    en="Carry out Gram-Schmidt orthonormalization and compute Born probabilities in arbitrary orthonormal bases while avoiding bra-conjugation and np.dot vs. np.vdot traps.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. El Plano Complejo, Espacios de Hilbert C^n y Axiomas del Producto Interno",
                        en="1. Complex Geometry, C^n Hilbert Spaces & Inner Product Axioms",
                    ),
                    body=BiText(
                        es=(
                            "A diferencia de la probabilidad clásica, que restringe sus pesos a números reales no negativos en $[0,1]$, la mecánica cuántica asigna **amplitudes complejas** $z = a + bi = r e^{i\\theta}$ a cada estado de la base. "
                            "En el plano de Argand $\\mathbb{C}$, el complejo conjugado $z^* = a - bi = r e^{-i\\theta}$ refleja el número respecto al eje real y garantiza que el módulo al cuadrado $|z|^2 = z^* z = a^2 + b^2$ sea siempre real y no negativo.\n\n"
                            "Para escalar de $1$ qubit a registros de $N = 2^n$ configuraciones, los estados viven en un **espacio de Hilbert complejo de dimensión finita** $\\mathcal{H} = \\mathbb{C}^N$: un espacio vectorial sobre $\\mathbb{C}$ dotado de un **producto interno euclídeo complejo** $\\langle \\phi | \\psi \\rangle = \\sum_{k=0}^{N-1} \\phi_k^* \\psi_k$. "
                            "Todo producto interno válido sobre $\\mathbb{C}^N$ obedece exactamente tres axiomas estructurales:\n"
                            "1. **Simetría hermítica (conjugada)**: $\\langle \\phi | \\psi \\rangle = \\langle \\psi | \\phi \\rangle^*$. Intercambiar el bra y el ket conjuga el resultado, por lo que $\\langle \\psi | \\psi \\rangle$ es obligatoriamente real.\n"
                            "2. **Sesquilinealidad**: el producto es **lineal** en el segundo argumento (el ket) y **antilineal / conjugado-lineal** en el primer argumento (el bra): $\\langle \\alpha \\phi_1 + \\gamma \\phi_2 | \\beta \\psi \\rangle = \\alpha^* \\beta \\langle \\phi_1 | \\psi \\rangle + \\gamma^* \\beta \\langle \\phi_2 | \\psi \\rangle$. Esta es la convención física estándar de Dirac (en algunos textos de matemática pura ocurre al revés).\n"
                            "3. **Definición positiva**: $\\langle \\psi | \\psi \\rangle \\ge 0$ para todo vector $|\\psi\\rangle$, y $\\langle \\psi | \\psi \\rangle = 0$ **si y solo si** $|\\psi\\rangle$ es el vector nulo $0$.\n\n"
                            "A partir de este producto definimos la **norma inducida** $\\|\\psi\\| = \\sqrt{\\langle\\psi|\\psi\\rangle}$ y la distancia geométrica $d(|\\phi\\rangle, |\\psi\\rangle) = \\||\\phi\\rangle - |\\psi\\rangle\\|$, que mide qué tan distinguibles son dos vectores en el espacio de Hilbert. "
                            "Asimismo, la **identidad de polarización compleja** permite reconstruir cualquier producto interno únicamente a partir de normas: $4\\langle\\phi|\\psi\\rangle = \\|\\phi+\\psi\\|^2 - \\|\\phi-\\psi\\|^2 - i\\|\\phi+i\\psi\\|^2 + i\\|\\phi-i\\psi\\|^2$, demostrando que toda transformación que conserve normas conserva automáticamente todos los ángulos y solapamientos complejos. "
                            "Un estado físico puro exige $\\||\\psi\\rangle\\| = 1$, quedando definido salvo una **fase global** inobservable $e^{i\\gamma}$ ($\\gamma \\in \\mathbb{R}$), porque $|\\langle \\phi | (e^{i\\gamma} |\\psi\\rangle) |^2 = |e^{i\\gamma}|^2 |\\langle \\phi | \\psi \\rangle|^2 = |\\langle \\phi | \\psi \\rangle|^2$. "
                            "Geométricamente, los estados físicos no son vectores individuales sino **rayos** en el espacio proyectivo complejo $\\mathbb{CP}^{N-1}$: tras imponer la normalización real y descontar la fase global, un estado puro de $n$ qubits posee exactamente $2(2^n) - 2$ parámetros reales independientes (para $n=1$, $2$ ángulos reales: exactamente la superficie 2D de la esfera de Bloch)."
                        ),
                        en=(
                            "Unlike classical probability, which restricts weights to non-negative real numbers in $[0,1]$, quantum mechanics assigns **complex amplitudes** $z = a + bi = r e^{i\\theta}$ to each basis state. "
                            "In the complex Argand plane $\\mathbb{C}$, complex conjugation $z^* = a - bi = r e^{-i\\theta}$ reflects across the real axis and ensures the squared modulus $|z|^2 = z^* z = a^2 + b^2$ is always real and non-negative.\n\n"
                            "Scaling from $1$ qubit to $N = 2^n$ configurations places states in a **finite-dimensional complex Hilbert space** $\\mathcal{H} = \\mathbb{C}^N$: a complex vector space equipped with the **Euclidean inner product** $\\langle \\phi | \\psi \\rangle = \\sum_{k=0}^{N-1} \\phi_k^* \\psi_k$. "
                            "Every valid complex inner product satisfies three structural axioms:\n"
                            "1. **Hermitian (conjugate) symmetry**: $\\langle \\phi | \\psi \\rangle = \\langle \\psi | \\phi \\rangle^*$. Swapping bra and ket conjugates the overlap, guaranteeing $\\langle \\psi | \\psi \\rangle \\in \\mathbb{R}$.\n"
                            "2. **Sesquilinearity**: the inner product is **linear** in the right ket and **conjugate-linear (antilinear)** in the left bra: $\\langle \\alpha \\phi_1 + \\gamma \\phi_2 | \\beta \\psi \\rangle = \\alpha^* \\beta \\langle \\phi_1 | \\psi \\rangle + \\gamma^* \\beta \\langle \\phi_2 | \\psi \\rangle$. This is the standard physics Dirac convention (pure math texts often reverse the slots).\n"
                            "3. **Positive-definiteness**: $\\langle \\psi | \\psi \\rangle \\ge 0$ for every $|\\psi\\rangle$, with $\\langle \\psi | \\psi \\rangle = 0$ **if and only if** $|\\psi\\rangle = 0$.\n\n"
                            "From this product we induce the **Hilbert norm** $\\|\\psi\\| = \\sqrt{\\langle\\psi|\\psi\\rangle}$ and Euclidean metric $d(|\\phi\\rangle, |\\psi\\rangle) = \\||\\phi\\rangle - |\\psi\\rangle\\|$, quantifying how close two vectors lie in Hilbert space. "
                            "Furthermore, the **complex polarization identity** reconstructs any inner product purely from norms: $4\\langle\\phi|\\psi\\rangle = \\|\\phi+\\psi\\|^2 - \\|\\phi-\\psi\\|^2 - i\\|\\phi+i\\psi\\|^2 + i\\|\\phi-i\\psi\\|^2$, proving that any norm-preserving linear map automatically preserves all complex overlaps. "
                            "Valid pure quantum states satisfy $\\||\\psi\\rangle\\| = 1$ and represent physical rays up to an unobservable **global phase** $e^{i\\gamma}$ ($\\gamma \\in \\mathbb{R}$), since $|\\langle \\phi | (e^{i\\gamma} |\\psi\\rangle) |^2 = |e^{i\\gamma}|^2 |\\langle \\phi | \\psi \\rangle|^2 = |\\langle \\phi | \\psi \\rangle|^2$. "
                            "Geometrically, physical states are rays in complex projective space $\\mathbb{CP}^{N-1}$: enforcing unit norm and quotienting out global phase leaves $2(2^n) - 2$ real degrees of freedom (for $n=1$, exactly the $2$ real angles of the Bloch sphere)."
                        ),
                    ),
                    equations=[
                        r"z = a + bi = r e^{i\theta}, \quad z^* = a - bi, \quad |z|^2 = z^* z = a^2 + b^2",
                        r"\langle \alpha \phi_1 + \gamma \phi_2 | \beta \psi \rangle = \alpha^* \beta \langle \phi_1 | \psi \rangle + \gamma^* \beta \langle \phi_2 | \psi \rangle, \quad \langle \psi | \phi \rangle = \langle \phi | \psi \rangle^*",
                    ],
                    callout=BiText(
                        es="Regla de oro: durante la evolución coherente sumas amplitudes complejas; solo al final tomas el módulo al cuadrado $|\\langle \\phi | \\psi \\rangle|^2$ para obtener probabilidades de Born.",
                        en="Golden rule: add complex amplitudes during coherent evolution; only at readout take the squared modulus $|\\langle \\phi | \\psi \\rangle|^2$ to obtain Born probabilities.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-complex-cancel",
                        prompt=BiText(
                            es="Comprueba antes de seguir: si dos caminos cuánticos llegan al estado |1⟩ con amplitudes +1/√2 y −1/√2, ¿cuál es la probabilidad total de observar |1⟩?",
                            en="Quick Check: if two quantum paths reach |1⟩ with amplitudes +1/√2 and −1/√2, what is the total probability of observing |1⟩?",
                        ),
                        options=[
                            BiText(
                                es="0.0, por interferencia destructiva de amplitudes antes de medir",
                                en="0.0, due to destructive amplitude interference before squaring",
                            ),
                            BiText(
                                es="1.0, porque se suman directamente las probabilidades clásicas |+1/√2|² + |−1/√2|² asociadas a cada trayectoria independiente",
                                en="1.0, by directly summing the classical squared weights |+1/√2|² + |−1/√2|² of each independent trajectory",
                            ),
                            BiText(
                                es="0.5, igual al promedio aritmético de los dos módulos al cuadrado sin considerar la fase relativa",
                                en="0.5, taking the arithmetic average of both squared magnitudes while ignoring relative phase",
                            ),
                        ],
                        correct_index=0,
                        explanation=BiText(
                            es="Primero sumas amplitudes complejas: (+1/√2) + (−1/√2) = 0, luego |0|² = 0. Así cancelan caminos erróneos los algoritmos cuánticos.",
                            en="First sum complex amplitudes: (+1/√2) + (−1/√2) = 0, then |0|² = 0. Quantum algorithms exploit this cancellation.",
                        ),
                        misconception_tag="classical-hidden-variable",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Kets, Bras, Productos Externos y Resolución de la Identidad",
                        en="2. Dirac Kets, Bras, Outer Products & Resolution of the Identity",
                    ),
                    body=BiText(
                        es=(
                            "En notación de Dirac, un **ket** $|\\psi\\rangle \\in \\mathbb{C}^N$ es un vector columna $N \\times 1$, mientras su **bra** dual $\\langle\\psi| = (|\\psi\\rangle)^\\dagger$ es el vector fila $1 \\times N$ obtenido tras transponer y conjugar cada componente ($\\psi_k \\mapsto \\psi_k^*$). "
                            "Esta simple distinción de dimensiones convierte el álgebra lineal cuántica en una sintaxis asociativa casi automática:\n"
                            "* **Producto interno $\\langle \\phi | \\psi \\rangle$ (bra primero, ket después)**: multiplica $(1 \\times N)(N \\times 1)$ dando un **escalar complejo** en $\\mathbb{C}$ que mide el solapamiento entre estados. Dos estados son **ortogonales** cuando $\\langle \\phi | \\psi \\rangle = 0$.\n"
                            "* **Producto externo $|\\psi\\rangle\\langle\\phi|$ (ket primero, bra después)**: multiplica $(N \\times 1)(1 \\times N)$ generando una **matriz $N \\times N$** de rango $1$ con entradas $(|\\psi\\rangle\\langle\\phi|)_{jk} = \\psi_j \\phi_k^*$. Además, la traza de un producto externo invierte el orden hacia un producto interno: $\\operatorname{Tr}(|\\psi\\rangle\\langle\\phi|) = \\sum_k \\psi_k \\phi_k^* = \\langle\\phi|\\psi\\rangle$, identidad clave para calcular valores esperados como $\\operatorname{Tr}(A|\\psi\\rangle\\langle\\psi|) = \\langle\\psi|A|\\psi\\rangle$.\n\n"
                            "Cuando $|\\psi\\rangle$ está normalizado ($\\langle\\psi|\\psi\\rangle = 1$), el operador $P_\\psi = |\\psi\\rangle\\langle\\psi|$ es un **proyector ortogonal de rango $1$**: es hermítico ($P_\\psi^\\dagger = P_\\psi$) e idempotente ($P_\\psi^2 = |\\psi\\rangle\\langle\\psi|\\psi\\rangle\\langle\\psi| = |\\psi\\rangle(1)\\langle\\psi| = P_\\psi$). "
                            "Aplicado sobre cualquier vector $|\\chi\\rangle$, la asociatividad de Dirac revela de inmediato su acción geométrica: $P_\\psi|\\chi\\rangle = |\\psi\\rangle(\\langle\\psi|\\chi\\rangle)$.\n\n"
                            "El teorema operativo más útil de esta notación es la **resolución de la identidad (relación de completitud)**: para **cualquier** base ortonormal $\\{|e_k\\rangle\\}_{k=0}^{N-1}$ de $\\mathbb{C}^N$ ($\\langle e_j | e_k \\rangle = \\delta_{jk}$), los proyectores de rango $1$ suman exactamente la matriz identidad:\n\n"
                            "$$\\sum_{k=0}^{N-1} |e_k\\rangle\\langle e_k| = I_N$$\n\n"
                            "Insertando $I_N$ en medio de cualquier expresión puedes expandir un estado arbitrario en la nueva base ($|\\psi\\rangle = I|\\psi\\rangle = \\sum_k \\langle e_k|\\psi\\rangle |e_k\\rangle$), reconstruir los elementos matriciales de cualquier operador ($A_{jk} = \\langle e_j | A | e_k \\rangle$), cambiar de base sistemáticamente mediante la matriz unitaria $U = \\sum_k |e_k\\rangle\\langle k|$ (donde $A_{\\text{nueva}} = U^\\dagger A U$), y garantizar que las probabilidades de Born en cualquier base ortonormal suman siempre exactamente $1$. "
                            "Incluso las relaciones de cierre entre bases mutuamente no sesgadas (*mutually unbiased bases*) como la base $Z$ $\\{|0\\rangle, |1\\rangle\\}$, la base $X$ $\\{|+\\rangle, |-\\rangle\\}$ y la base $Y$ $\\{|+i\\rangle, |-i\\rangle\\}$ se manipulan en dos líneas insertando $\\sum_k |e_k\\rangle\\langle e_k| = I$: si conoces las amplitudes en una base, multiplicas simplemente por la matriz unitaria de transición $U_{jk} = \\langle e_j | f_k \\rangle$ para obtener las amplitudes exactas en la otra."
                        ),
                        en=(
                            "In Dirac notation, a **ket** $|\\psi\\rangle \\in \\mathbb{C}^N$ is an $N \\times 1$ column vector, while its dual **bra** $\\langle\\psi| = (|\\psi\\rangle)^\\dagger$ is the $1 \\times N$ row vector formed by transposing and conjugating every entry ($\\psi_k \\mapsto \\psi_k^*$). "
                            "Keeping track of matrix shapes makes Dirac calculus nearly automatic:\n"
                            "* **Inner product $\\langle \\phi | \\psi \\rangle$ (bra first, ket second)**: multiplies $(1 \\times N)(N \\times 1)$ to produce a **complex scalar** in $\\mathbb{C}$ measuring overlap. Two states are **orthogonal** whenever $\\langle \\phi | \\psi \\rangle = 0$.\n"
                            "* **Outer product $|\\psi\\rangle\\langle\\phi|$ (ket first, bra second)**: multiplies $(N \\times 1)(1 \\times N)$ to produce a rank-$1$ **$N \\times N$ matrix** with entries $(|\\psi\\rangle\\langle\\phi|)_{jk} = \\psi_j \\phi_k^*$. Moreover, taking the trace flips an outer product back into an inner product: $\\operatorname{Tr}(|\\psi\\rangle\\langle\\phi|) = \\sum_k \\psi_k \\phi_k^* = \\langle\\phi|\\psi\\rangle$, the exact identity connecting expectation values to $\\operatorname{Tr}(A|\\psi\\rangle\\langle\\psi|) = \\langle\\psi|A|\\psi\\rangle$.\n\n"
                            "Whenever $|\\psi\\rangle$ is normalized ($\\langle\\psi|\\psi\\rangle = 1$), $P_\\psi = |\\psi\\rangle\\langle\\psi|$ is a **rank-1 orthogonal projector**: it is both Hermitian ($P_\\psi^\\dagger = P_\\psi$) and idempotent ($P_\\psi^2 = |\\psi\\rangle\\langle\\psi|\\psi\\rangle\\langle\\psi| = P_\\psi$). "
                            "Acting on any ket $|\\chi\\rangle$, Dirac associativity immediately exposes its projection onto $|\\psi\\rangle$: $P_\\psi|\\chi\\rangle = |\\psi\\rangle(\\langle\\psi|\\chi\\rangle)$.\n\n"
                            "The central operational identity of Dirac calculus is the **resolution of the identity (completeness relation)**: for **any** orthonormal basis $\\{|e_k\\rangle\\}_{k=0}^{N-1}$ of $\\mathbb{C}^N$ ($\\langle e_j | e_k \\rangle = \\delta_{jk}$), the rank-1 projectors sum exactly to the identity matrix:\n\n"
                            "$$\\sum_{k=0}^{N-1} |e_k\\rangle\\langle e_k| = I_N$$\n\n"
                            "Inserting $I_N$ anywhere expands any ket in that basis ($|\\psi\\rangle = \\sum_k \\langle e_k|\\psi\\rangle |e_k\\rangle$), gives matrix representations of operators ($A_{jk} = \\langle e_j | A | e_k \\rangle$), enables clean basis changes via the unitary $U = \\sum_k |e_k\\rangle\\langle k|$ ($A_{\\text{new}} = U^\\dagger A U$), and proves that Born probabilities in every orthonormal basis always sum cleanly to $1$. "
                            "Even transformations between mutually unbiased bases such as $Z$ ($\\{|0\\rangle, |1\\rangle\\}$), $X$ ($\\{|+\\rangle, |-\\rangle\\}$), and $Y$ ($\\{|+i\\rangle, |-i\\rangle\\}$) reduce to two lines of Dirac insertion via $\\sum_k |e_k\\rangle\\langle e_k| = I$: given coordinates in one basis, multiplying by the unitary overlap matrix $U_{jk} = \\langle e_j | f_k \\rangle$ yields the exact coordinates in the target basis."
                        ),
                    ),
                    equations=[
                        r"\langle \psi | \phi \rangle = \sum_{k=0}^{N-1} \psi_k^* \phi_k \in \mathbb{C}, \qquad |\psi\rangle\langle\phi| \in \mathbb{C}^{N \times N}",
                        r"\sum_{k=0}^{N-1} |e_k\rangle\langle e_k| = I_N \implies |\psi\rangle = \sum_{k=0}^{N-1} \langle e_k | \psi \rangle |e_k\rangle",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Desigualdad de Cauchy-Schwarz y Completitud de Parseval",
                            en="Formal Proof · Cauchy-Schwarz Inequality & Parseval Completeness",
                        ),
                        summary=BiText(
                            es="Prueba en 4 pasos de por qué las probabilidades de Born |⟨φ|ψ⟩|² nunca superan 1 y suman exactamente 1 en toda base ortonormal.",
                            en="4-step proof showing why Born probabilities |⟨φ|ψ⟩|² never exceed 1 and sum to 1 across every orthonormal basis.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Vector residual ortogonal |w⟩", en="Step 1 · Orthogonal residual vector |w⟩"),
                                explanation=BiText(
                                    es="Sean |ψ⟩ y |φ⟩ ≠ 0 en ℂⁿ. Definimos el residuo al restar la proyección de |ψ⟩ sobre |φ⟩.",
                                    en="Let |ψ⟩ and |φ⟩ ≠ 0 lie in ℂⁿ. Subtract the projection of |ψ⟩ onto |φ⟩ to form the residual |w⟩.",
                                ),
                                equation=r"|w\rangle = |\psi\rangle - \lambda |\phi\rangle, \qquad \lambda = \frac{\langle \phi | \psi \rangle}{\langle \phi | \phi \rangle}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Positividad de ⟨w|w⟩ ≥ 0", en="Step 2 · Positivity of ⟨w|w⟩ ≥ 0"),
                                explanation=BiText(
                                    es="Por el axioma de definición positiva del producto interno, la norma al cuadrado de |w⟩ nunca puede ser negativa.",
                                    en="By positive-definiteness of the inner product, the squared norm of |w⟩ cannot be negative.",
                                ),
                                equation=r"\langle w | w \rangle = \langle \psi | \psi \rangle - \lambda \langle \psi | \phi \rangle - \lambda^* \langle \phi | \psi \rangle + |\lambda|^2 \langle \phi | \phi \rangle \ge 0",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Cota de Cauchy-Schwarz y P ≤ 1", en="Step 3 · Cauchy-Schwarz bound & P ≤ 1"),
                                explanation=BiText(
                                    es="Sustituyendo λ se simplifican dos términos y obtenemos la desigualdad de Cauchy-Schwarz; si ambos estados están normalizados, |⟨φ|ψ⟩|² ≤ 1.",
                                    en="Substituting λ collapses two terms into the Cauchy-Schwarz inequality; for unit vectors, P = |⟨φ|ψ⟩|² ≤ 1 always holds.",
                                ),
                                equation=r"\langle \psi | \psi \rangle - \frac{|\langle \phi | \psi \rangle|^2}{\langle \phi | \phi \rangle} \ge 0 \implies |\langle \phi | \psi \rangle|^2 \le \langle \phi | \phi \rangle \langle \psi | \psi \rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Identidad de Parseval vía resolución de la identidad", en="Step 4 · Parseval identity via completeness"),
                                explanation=BiText(
                                    es="Insertando ∑ |e_k⟩⟨e_k| = I en ⟨ψ|I|ψ⟩ = 1 confirmamos que las probabilidades de Born en cualquier base ortonormal suman exactamente 1.",
                                    en="Inserting ∑ |e_k⟩⟨e_k| = I inside ⟨ψ|I|ψ⟩ = 1 confirms Born probabilities across any orthonormal basis sum identically to 1.",
                                ),
                                equation=r"1 = \langle \psi | \left(\sum_{k=0}^{N-1} |e_k\rangle\langle e_k|\right) | \psi \rangle = \sum_{k=0}^{N-1} |\langle e_k | \psi \rangle|^2",
                            ),
                        ],
                        takeaway=BiText(
                            es="La consistencia matemática de la regla de Born (probabilidades entre 0 y 1 cuya suma vale 1 en cualquier base medida) es consecuencia directa de Cauchy-Schwarz y la completitud ortonormal.",
                            en="The mathematical consistency of Born's rule (probabilities in [0, 1] summing to 1 in every measurement basis) follows directly from Cauchy-Schwarz and completeness.",
                        ),
                    ),
                    code_example=(
                        "import numpy as np\n\n"
                        "ket_plus = np.array([1, 1], dtype=complex) / np.sqrt(2)\n"
                        "ket_minus = np.array([1, -1], dtype=complex) / np.sqrt(2)\n"
                        "ket_i = np.array([1, 1j], dtype=complex) / np.sqrt(2)\n"
                        "P_plus = np.outer(ket_plus, ket_plus.conj())\n"
                        "P_minus = np.outer(ket_minus, ket_minus.conj())\n"
                        "print('Resolution of identity X-basis == I?:', np.allclose(P_plus + P_minus, np.eye(2)))\n"
                        "print('|<+|+i>|^2 =', round(float(abs(np.vdot(ket_plus, ket_i))**2), 4))\n"
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ortonormalización de Gram-Schmidt y Probabilidades de Born en Bases Arbitrarias",
                        en="3. Gram-Schmidt Orthonormalization & Born Probabilities in Arbitrary Bases",
                    ),
                    body=BiText(
                        es=(
                            "En algoritmos y física experimental rara vez medimos únicamente en la base estándar $\\{|0\\rangle, |1\\rangle\\}$. "
                            "Frecuentemente recibimos un conjunto de vectores complejos linealmente independientes $\\{|w_0\\rangle, |w_1\\rangle, \\dots, |w_{m-1}\\rangle\\}$ que necesitamos convertir primero en una base ortonormal $\\{|e_k\\rangle\\}$ para luego calcular las probabilidades de Born $P(e_k) = |\\langle e_k | \\psi \\rangle|^2$.\n\n"
                            "El algoritmo constructivo que fabrica esa base es la **ortonormalización de Gram-Schmidt**:\n"
                            "1. **Primer vector unitario**: normalizamos $|w_0\\rangle$ dividiendo por su norma: $|e_0\\rangle = |w_0\\rangle / \\|w_0\\|$.\n"
                            "2. **Sustracción de proyecciones**: para el paso $k$, restamos a $|w_k\\rangle$ todas sus componentes paralelas a los vectores ya construidos usando los proyectores $|e_j\\rangle\\langle e_j|$:\n"
                            "$$|u_k\\rangle = |w_k\\rangle - \\sum_{j=0}^{k-1} |e_j\\rangle\\langle e_j | w_k \\rangle = \\left(I - \\sum_{j=0}^{k-1} |e_j\\rangle\\langle e_j|\\right)|w_k\\rangle$$\n"
                            "Observa cómo la notación de Dirac hace transparente por qué $|u_k\\rangle$ es ortogonal a cada $|e_m\\rangle$ ($m < k$): $\\langle e_m | u_k \\rangle = \\langle e_m | w_k \\rangle - \\langle e_m | e_m \\rangle\\langle e_m | w_k \\rangle = 0$.\n"
                            "3. **Normalización del residuo**: si $|w_k\\rangle$ es linealmente independiente, entonces $|u_k\\rangle \\neq 0$ y fijamos $|e_k\\rangle = |u_k\\rangle / \\|u_k\\|$.\n\n"
                            "En álgebra lineal numérica, agrupar $|w_k\\rangle$ como columnas de una matriz $W$ equivale exactamente a la **factorización $W = Q R$**, donde $Q = [|e_0\\rangle \\dots |e_{m-1}\\rangle]$ es unitaria/isométrica ($Q^\\dagger Q = I$) y $R_{jk} = \\langle e_j | w_k \\rangle$ es triangular superior con diagonal positiva. "
                            "Nota práctica importante: en aritmética de punto flotante con vectores casi colineales, el **Gram-Schmidt clásico** pierde ortogonalidad por errores de redondeo; en simuladores de precisión se prefiere **Gram-Schmidt modificado** (reemplazando $|w_k\\rangle$ secuencialmente tras proyectar cada $e_j$) o reflexiones de Householder (`np.linalg.qr`).\n\n"
                            "Una vez que contamos con $\\{|e_k\\rangle\\}$ ortonormal (ya sea $\\{|+\\rangle, |-\\rangle\\}$, $\\{|+i\\rangle, |-i\\rangle\\}$ o cualquier base rotada), calcular la distribución de medición para un estado $|\\tilde{\\psi}\\rangle$ sin normalizar sigue dos pasos fijos: primero divides $|\\tilde{\\psi}\\rangle$ entre $\\|\\tilde{\\psi}\\| = \\sqrt{\\langle\\tilde{\\psi}|\\tilde{\\psi}\\rangle}$ para obtener $|\\psi\\rangle$, y luego evalúas $P(e_k) = |\\langle e_k | \\psi \\rangle|^2$ usando el bra conjugado $\\langle e_k|$. "
                            "Si además solo deseas preguntar si el sistema pertenece a un subespacio $S = \\operatorname{span}\\{|e_k\\rangle : k \\in J\\}$, construyes el proyector $P_S = \\sum_{k \\in J} |e_k\\rangle\\langle e_k|$: la probabilidad de éxito vale $\\langle\\psi|P_S|\\psi\\rangle = \\|P_S|\\psi\\rangle\\|^2$, y el estado post-medición normalizado resulta $P_S|\\psi\\rangle / \\sqrt{\\langle\\psi|P_S|\\psi\\rangle}$. "
                            "Observa que el teorema de Pitágoras en espacios de Hilbert garantiza además que $\\|w_k\\|^2 = \\|u_k\\|^2 + \\sum_{j=0}^{k-1} |\\langle e_j | w_k \\rangle|^2$: la parte restante $|u_k\\rangle$ es estrictamente menor o igual en norma que el vector original, y se anula si y solo si $|w_k\\rangle$ ya pertenecía al subespacio generado por los vectores anteriores (dependencia lineal exacta). Este mismo principio de proyección ortogonal fundamenta el ajuste de mínimos cuadrados cuánticos, el algoritmo variacional de subespacios (QSE) y la definición de los proyectores de síndrome en corrección de errores."
                        ),
                        en=(
                            "In quantum algorithms and experiments, we rarely measure solely in the computational basis $\\{|0\\rangle, |1\\rangle\\}$. "
                            "Often we start with linearly independent complex vectors $\\{|w_0\\rangle, |w_1\\rangle, \\dots, |w_{m-1}\\rangle\\}$ and must turn them into an orthonormal basis $\\{|e_k\\rangle\\}$ before evaluating Born probabilities $P(e_k) = |\\langle e_k | \\psi \\rangle|^2$.\n\n"
                            "The constructive algorithm for building this basis is **Gram-Schmidt orthonormalization**:\n"
                            "1. **First unit vector**: normalize $|w_0\\rangle$ by its norm: $|e_0\\rangle = |w_0\\rangle / \\|w_0\\|$.\n"
                            "2. **Subtract projections**: at step $k$, subtract all components of $|w_k\\rangle$ parallel to previously built unit vectors via the projectors $|e_j\\rangle\\langle e_j|$:\n"
                            "$$|u_k\\rangle = |w_k\\rangle - \\sum_{j=0}^{k-1} |e_j\\rangle\\langle e_j | w_k \\rangle = \\left(I - \\sum_{j=0}^{k-1} |e_j\\rangle\\langle e_j|\\right)|w_k\\rangle$$\n"
                            "Dirac notation makes orthogonality immediate: for every $m < k$, $\\langle e_m | u_k \\rangle = \\langle e_m | w_k \\rangle - \\langle e_m | e_m \\rangle\\langle e_m | w_k \\rangle = 0$.\n"
                            "3. **Normalize the residual**: linear independence guarantees $|u_k\\rangle \\neq 0$, so we set $|e_k\\rangle = |u_k\\rangle / \\|u_k\\|$.\n\n"
                            "In numerical linear algebra, stacking $|w_k\\rangle$ as columns of $W$ shows that Gram-Schmidt performs the **factorization $W = Q R$**, where $Q = [|e_0\\rangle \\dots |e_{m-1}\\rangle]$ has orthonormal columns ($Q^\\dagger Q = I$) and $R_{jk} = \\langle e_j | w_k \\rangle$ is upper triangular with positive diagonal. "
                            "A key numerical caveat: in finite-precision floating point with nearly collinear inputs, **Classical Gram-Schmidt** loses orthogonality due to rounding; production code uses **Modified Gram-Schmidt** (updating the working vector after each $e_j$ subtraction) or Householder QR (`np.linalg.qr`).\n\n"
                            "Once equipped with an orthonormal basis $\\{|e_k\\rangle\\}$ (such as $\\{|+\\rangle, |-\\rangle\\}$, $\\{|+i\\rangle, |-i\\rangle\\}$, or any rotated measurement basis), computing measurement statistics of an unnormalized ket $|\\tilde{\\psi}\\rangle$ takes two disciplined steps: first normalize $|\\psi\\rangle = |\\tilde{\\psi}\\rangle / \\sqrt{\\langle\\tilde{\\psi}|\\tilde{\\psi}\\rangle}$, then evaluate $P(e_k) = |\\langle e_k | \\psi \\rangle|^2$ using the conjugated bra $\\langle e_k|$. "
                            "More generally, projecting onto a subspace $S = \\operatorname{span}\\{|e_k\\rangle : k \\in J\\}$ via $P_S = \\sum_{k \\in J} |e_k\\rangle\\langle e_k|$ yields outcome probability $\\langle\\psi|P_S|\\psi\\rangle = \\|P_S|\\psi\\rangle\\|^2$ and normalized post-measurement state $P_S|\\psi\\rangle / \\sqrt{\\langle\\psi|P_S|\\psi\\rangle}$. "
                            "Notice also that the Hilbert-space Pythagorean theorem guarantees $\\|w_k\\|^2 = \\|u_k\\|^2 + \\sum_{j=0}^{k-1} |\\langle e_j | w_k \\rangle|^2$: the orthogonal residual $|u_k\\rangle$ has strictly smaller or equal norm than the original vector and vanishes if and only if $|w_k\\rangle$ already lay inside the span of earlier basis vectors. This exact orthogonal-projection geometry underpins quantum subspace expansion (QSE), least-squares state fitting, and stabilizer syndrome projectors in quantum error correction."
                        ),
                    ),
                    equations=[
                        r"|e_0\rangle = \frac{|w_0\rangle}{\|w_0\|}, \qquad |u_k\rangle = |w_k\rangle - \sum_{j=0}^{k-1} \langle e_j | w_k \rangle |e_j\rangle, \qquad |e_k\rangle = \frac{|u_k\rangle}{\|u_k\|}",
                    ],
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Gram-Schmidt Complejo y Regla de Born en la Base {|+i⟩, |−i⟩}",
                            en="Worked Example · Complex Gram-Schmidt & Born Rule in the {|+i⟩, |−i⟩} Basis",
                        ),
                        problem=BiText(
                            es="Dados $|w_0\\rangle = (1, i)^T$ y $|w_1\\rangle = (2, 0)^T$, aplica Gram-Schmidt para construir la base ortonormal $\\{|e_0\\rangle, |e_1\\rangle\\}$, verifica $P_0 + P_1 = I$, y calcula las probabilidades de Born del vector sin normalizar $|v\\rangle = (3, 4i)^T$ en dicha base.",
                            en="Given $|w_0\\rangle = (1, i)^T$ and $|w_1\\rangle = (2, 0)^T$, run Gram-Schmidt to build an orthonormal basis $\\{|e_0\\rangle, |e_1\\rangle\\}$, verify $P_0 + P_1 = I$, and compute the Born probabilities of unnormalized $|v\\rangle = (3, 4i)^T$ in that basis.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Normalización de |w₀⟩ hacia |e₀⟩", en="Step 1 · Normalizing |w₀⟩ to |e₀⟩"),
                                explanation=BiText(
                                    es="Calculamos ||w₀|| = √(|1|² + |i|²) = √2 y normalizamos para obtener |e₀⟩ = |+i⟩.",
                                    en="Compute ||w₀|| = √(|1|² + |i|²) = √2 and normalize to obtain |e₀⟩ = |+i⟩.",
                                ),
                                equation=r"|e_0\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix}1 \\ i\end{pmatrix} = |+i\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Proyección ortogonal de |w₁⟩", en="Step 2 · Orthogonal projection of |w₁⟩"),
                                explanation=BiText(
                                    es="Evaluamos ⟨e₀|w₁⟩ = (1/√2)(1·2 + (−i)·0) = √2 y restamos √2|e₀⟩ = (1, i)^T a |w₁⟩ = (2, 0)^T.",
                                    en="Evaluate ⟨e₀|w₁⟩ = (1/√2)(1·2 + (−i)·0) = √2 and subtract √2|e₀⟩ = (1, i)^T from |w₁⟩ = (2, 0)^T.",
                                ),
                                equation=r"|u_1\rangle = \begin{pmatrix}2 \\ 0\end{pmatrix} - \sqrt{2}\frac{1}{\sqrt{2}}\begin{pmatrix}1 \\ i\end{pmatrix} = \begin{pmatrix}1 \\ -i\end{pmatrix}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Normalización de |u₁⟩ y completitud", en="Step 3 · Normalizing |u₁⟩ & completeness check"),
                                explanation=BiText(
                                    es="Como ||u₁|| = √2, resulta |e₁⟩ = |−i⟩, ortogonal a |e₀⟩ con ⟨e₀|e₁⟩ = (1 + (−i)(−i))/2 = 0 y P₀ + P₁ = I.",
                                    en="Since ||u₁|| = √2, we obtain |e₁⟩ = |−i⟩, orthogonal to |e₀⟩ with ⟨e₀|e₁⟩ = (1 + (−i)(−i))/2 = 0 and P₀ + P₁ = I.",
                                ),
                                equation=r"|e_1\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix}1 \\ -i\end{pmatrix} = |-i\rangle, \qquad |e_0\rangle\langle e_0| + |e_1\rangle\langle e_1| = I_2",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Normalización de |v⟩ = (3, 4i)ᵀ y regla de Born", en="Step 4 · Normalizing |v⟩ = (3, 4i)ᵀ & Born rule"),
                                explanation=BiText(
                                    es="La norma de |v⟩ es √(3² + 4²) = 5, así |ψ⟩ = (0.6, 0.8i)ᵀ. Conjugando los bras ⟨e₀| y ⟨e₁| calculamos las probabilidades.",
                                    en="The norm of |v⟩ is √(3² + 4²) = 5, giving |ψ⟩ = (0.6, 0.8i)ᵀ. Conjugating bras ⟨e₀| and ⟨e₁| yields the Born probabilities.",
                                ),
                                equation=r"\langle e_0|\psi\rangle = \frac{3 + (-i)(4i)}{5\sqrt{2}} = \frac{7}{5\sqrt{2}} \implies P(e_0)=\frac{49}{50}=0.98,\quad P(e_1)=\frac{1}{50}=0.02",
                            ),
                        ],
                        result=BiText(
                            es="La base generada por Gram-Schmidt es $\\{|+i\\rangle, |-i\\rangle\\}$ y el estado $|\\psi\\rangle = \\frac{1}{5}(3, 4i)^T$ arroja $P(+i) = 0.98$ y $P(-i) = 0.02$ (suma $1.00$).",
                            en="Gram-Schmidt yields $\\{|+i\\rangle, |-i\\rangle\\}$, and $|\\psi\\rangle = \\frac{1}{5}(3, 4i)^T$ yields $P(+i) = 0.98$ and $P(-i) = 0.02$ (summing to $1.00$).",
                        ),
                        verification_code=(
                            "import numpy as np\n\n"
                            "w0 = np.array([1.0, 1j], dtype=complex)\n"
                            "w1 = np.array([2.0, 0.0], dtype=complex)\n"
                            "e0 = w0 / np.linalg.norm(w0)\n"
                            "u1 = w1 - np.vdot(e0, w1) * e0\n"
                            "e1 = u1 / np.linalg.norm(u1)\n\n"
                            "assert np.isclose(np.vdot(e0, e1), 0.0)\n"
                            "I_reconstructed = np.outer(e0, e0.conj()) + np.outer(e1, e1.conj())\n"
                            "assert np.allclose(I_reconstructed, np.eye(2))\n\n"
                            "v = np.array([3.0, 4j], dtype=complex)\n"
                            "psi = v / np.linalg.norm(v)\n"
                            "p0 = float(abs(np.vdot(e0, psi)) ** 2)\n"
                            "p1 = float(abs(np.vdot(e1, psi)) ** 2)\n"
                            "assert np.isclose(p0 + p1, 1.0)\n"
                            "print(f'Orthonormal basis completeness verified: {np.allclose(I_reconstructed, np.eye(2))}')\n"
                            "print(f'Born probabilities in {{e0, e1}}: p0={p0:.4f}, p1={p1:.4f}, sum={p0 + p1:.4f}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Trampas Frecuentes en Notación de Dirac y en NumPy (np.vdot vs. np.dot)",
                        en="4. Dirac Notation & NumPy Pitfalls (Bra Conjugation & np.vdot vs. np.dot)",
                    ),
                    body=BiText(
                        es=(
                            "Al pasar de papel a simulación numérica surgen cinco errores sistemáticos que debes aprender a detectar al instante:\n\n"
                            "1. **Omitir la conjugación compleja al formar el bra (`bra-conjugation`)**: si $|\\psi\\rangle = (1, i)^T / \\sqrt{2}$, su bra dual es $\\langle\\psi| = (1, -i)/\\sqrt{2}$, **jamás** $(1, i)/\\sqrt{2}$. "
                            "Sin conjugar, el cálculo ingenuo daría $(1\\cdot 1 + i\\cdot i)/2 = (1 - 1)/2 = 0$ para la norma al cuadrado de un vector unitario, violando la positividad del espacio de Hilbert.\n\n"
                            "2. **Usar `np.dot` o `@` sin `.conj()` en NumPy**: en Python científico, `np.dot(psi, phi)` y `psi @ phi` para vectores 1D calculan $\\sum_k \\psi_k \\phi_k$ **sin conjugar el primer argumento**. "
                            "Para un producto interno de Dirac $\\langle \\psi | \\phi \\rangle$ debes usar siempre `np.vdot(psi, phi)` (que conjuga automáticamente el primer vector) o escribir explícitamente `psi.conj() @ phi`. Nota también que para matrices debes usar `A.conj().T @ B`, porque `np.vdot` aplana arrays multidimensionales y suma todas sus entradas como si fueran un solo vector largo.\n\n"
                            "3. **Olvidar conjugar el bra en productos externos (`np.outer`)**: `np.outer(a, b)` calcula $a b^T$ **sin conjugar `b`**. Para construir el operador $|a\\rangle\\langle b|$ o la matriz densidad $|\\psi\\rangle\\langle\\psi|$ correctamente en NumPy, escribe siempre `np.outer(a, b.conj())`; si omites `.conj()`, la matriz resultante ni siquiera será hermítica cuando $a=b$ tenga componentes imaginarias.\n\n"
                            "4. **Confundir $|z|^2$ con $z^2$ (`complex-modulus-square`)**: el cuadrado complejo ordinario $z^2 = (a + bi)^2 = (a^2 - b^2) + 2abi$ puede dar números negativos o imaginarios, como $i^2 = -1$. La regla de Born siempre utiliza $|z|^2 = z^* z = a^2 + b^2 \\ge 0$ (`abs(z)**2` o `np.abs(psi)**2`, nunca `psi**2`).\n\n"
                            "5. **Confundir fidelidad $|\\langle\\psi|\\phi\\rangle|^2$ con la parte real $\\operatorname{Re}\\langle\\psi|\\phi\\rangle$**: una fase global $e^{i\\gamma}$ rota $\\operatorname{Re}(e^{i\\gamma}\\langle\\psi|\\phi\\rangle)$ sin cambiar el estado físico, mientras que la fidelidad pura $F = |\\langle\\psi|\\phi\\rangle|^2$ es estrictamente invariante bajo cualquier fase global."
                        ),
                        en=(
                            "Moving from pen-and-paper Dirac notation to Python code exposes five classic traps to catch immediately:\n\n"
                            "1. **Forgetting complex conjugation when forming a bra (`bra-conjugation`)**: if $|\\psi\\rangle = (1, i)^T / \\sqrt{2}$, then $\\langle\\psi| = (1, -i)/\\sqrt{2}$, **never** $(1, i)/\\sqrt{2}$. "
                            "Omitting conjugation turns $\\langle\\psi|\\psi\\rangle$ into $(1\\cdot 1 + i\\cdot i)/2 = (1 - 1)/2 = 0$, absurdly assigning zero norm to a unit vector.\n\n"
                            "2. **Calling `np.dot` or `@` without `.conj()` in NumPy**: for 1D arrays, `np.dot(psi, phi)` and `psi @ phi` compute $\\sum_k \\psi_k \\phi_k$ **without conjugating the left vector**. "
                            "Always call `np.vdot(psi, phi)` (which conjugates its first argument) or write `psi.conj() @ phi` for Dirac inner products $\\langle \\psi | \\phi \\rangle$. Also remember that for 2D matrices you need `A.conj().T @ B` because `np.vdot` flattens multi-dimensional arrays into a single long vector.\n\n"
                            "3. **Omitting conjugation inside outer products (`np.outer`)**: `np.outer(a, b)` returns $a b^T$ **without conjugating `b`**. To construct $|a\\rangle\\langle b|$ or density matrix $|\\psi\\rangle\\langle\\psi|$ accurately, always write `np.outer(a, b.conj())`; forgetting `.conj()` produces a non-Hermitian matrix whenever $a=b$ has complex entries.\n\n"
                            "4. **Confusing $|z|^2$ with $z^2$ (`complex-modulus-square`)**: ordinary squaring $z^2 = (a + bi)^2 = (a^2 - b^2) + 2abi$ can turn negative or complex (e.g., $i^2 = -1$). Born's rule always uses $|z|^2 = z^* z = a^2 + b^2 \\ge 0$ (`abs(z)**2` or `np.abs(psi)**2`, never `psi**2`).\n\n"
                            "5. **Confusing pure-state fidelity $|\\langle\\psi|\\phi\\rangle|^2$ with $\\operatorname{Re}\\langle\\psi|\\phi\\rangle$**: an unphysical global phase $e^{i\\gamma}$ rotates $\\operatorname{Re}(e^{i\\gamma}\\langle\\psi|\\phi\\rangle)$ even though the physical ray is unchanged, whereas fidelity $F = |\\langle\\psi|\\phi\\rangle|^2$ is strictly phase-invariant. Whenever you compare simulated output states against an analytical target vector in NumPy or Qiskit, always compare `abs(np.vdot(psi, phi)) ** 2` rather than raw elementwise subtraction `np.allclose(psi, phi)`, because global phases routinely differ across gate decompositions."
                        ),
                    ),
                    equations=[
                        r"\langle a | b \rangle \in \mathbb{C} \text{ (`np.vdot(a, b)`)} \quad \text{vs.} \quad |a\rangle\langle b| \in \mathbb{C}^{N \times N} \text{ (`np.outer(a, b.conj())`)}",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-complex-outer",
                        prompt=BiText(
                            es="¿Qué tipo de objeto matemático representa |+⟩⟨+| en ℂ²?",
                            en="What kind of mathematical object is |+⟩⟨+| in ℂ²?",
                        ),
                        options=[
                            BiText(
                                es="Un escalar complejo real igual a 1.0 por la condición de normalización en cualquier espacio de Hilbert",
                                en="A normalized real scalar strictly equal to 1.0 everywhere across any finite-dimensional Hilbert space",
                            ),
                            BiText(
                                es="Un vector columna de 4 dimensiones que combina dos qubits en el espacio compuesto",
                                en="A 4-dimensional column vector combining two qubits inside composite Hilbert space",
                            ),
                            BiText(
                                es="Una matriz 2×2 hermítica (proyector ortogonal de rango 1 sobre |+⟩)",
                                en="A Hermitian 2×2 matrix (rank-1 orthogonal projector onto |+⟩)",
                            ),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="|ψ⟩ (2×1) multiplicado por ⟨ψ| (1×2) genera una matriz 2×2 hermítica e idempotente de rango 1.",
                            en="Column |ψ⟩ (2×1) times row ⟨ψ| (1×2) yields a rank-1 Hermitian idempotent 2×2 projector matrix.",
                        ),
                        misconception_tag="bra-conjugation",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="linear_algebra",
                preset_id="pauli_y_complex",
                title=BiText(
                    es="Lab de Vectores Complejos y Bra-Ket",
                    en="Complex Vectors & Bra-Ket Lab",
                ),
                instructions=BiText(
                    es="Prueba cambiar las partes real e imaginaria de |v1⟩ y |v2⟩ en el laboratorio para ver cuándo son ortogonales (solapamiento 0) y cómo cambia su norma.",
                    en="Adjust real and imaginary components of |v1⟩ and |v2⟩ in the lab to inspect normalization, inner product, and orthogonality.",
                ),
                missions=[
                    LabMission(
                        id="mis-braket-orth",
                        title=BiText(
                            es="Misión · Verifica ortogonalidad compleja ⟨+i|−i⟩ = 0",
                            en="Mission · Verify Complex Orthogonality ⟨+i|−i⟩ = 0",
                        ),
                        poe_predict_prompt=BiText(
                            es="Si tienes |v1⟩ = (1, i) y |v2⟩ = (1, −i) sin normalizar, ¿cuánto dará ⟨v1|v2⟩ al conjugar el bra izquierdo?",
                            en="With unnormalized |v1⟩ = (1, i) and |v2⟩ = (1, −i), what does ⟨v1|v2⟩ give after conjugating the left bra?",
                        ),
                        poe_predict_options=[
                            BiText(es="2 (si olvidaras conjugar daría 1 + 1 = 2)", en="2 (if you forgot to conjugate it would give 1 + 1 = 2)"),
                            BiText(es="0 (porque (+i)* · (−i) = (−i)(−i) = −1, cancelando 1·1 = +1)", en="0 (because (+i)* · (−i) = (−i)(−i) = −1, canceling 1·1 = +1)"),
                            BiText(es="2i (el producto interno siempre es imaginario puro)", en="2i (the inner product is always pure imaginary)"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Carga el preset 'Pauli-Y y Estados Complejos' en el laboratorio, analiza el producto interno y confirma empíricamente que el solapamiento ⟨v1|v2⟩ = 0 (ortogonales).",
                            en="Load the 'Pauli-Y & Complex |+i⟩, |−i⟩' preset in the lab, run the analysis, and empirically confirm ⟨v1|v2⟩ = 0 (orthogonal).",
                        ),
                        verify_kind="linalg_check",
                        verify_params={"require_orthogonal": True},
                        explain_prompt=BiText(
                            es="La conjugación del bra invierte +i a −i; por eso ⟨+i|−i⟩ = 0 y ambos forman una base ortonormal en Y.",
                            en="Bra conjugation flips +i to −i, so ⟨+i|−i⟩ = 0 and both states form an orthonormal Y-eigenbasis.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-braket-norm",
                    prompt=BiText(
                        es="Si |ψ⟩ = (1/√3)|0⟩ + c|1⟩ es un estado válido y normalizado, ¿cuál de los siguientes valores puede tomar c?",
                        en="If |ψ⟩ = (1/√3)|0⟩ + c|1⟩ is a valid normalized state, which of the following values can c take?",
                    ),
                    options=[
                        BiText(es="c = 2/3 (complemento aritmético real hasta completar la unidad L¹)", en="c = 2/3 (real arithmetic complement to unit L¹ weight)"),
                        BiText(es="c = 1/√3 (pesos simétricos para obtener 50% y 50%)", en="c = 1/√3 (symmetric weights giving 50/50 probabilities)"),
                        BiText(es="c = i·√(2/3) (cumple |c|² = 2/3)", en="c = i·√(2/3) (satisfies |c|² = 2/3)"),
                        BiText(es="c = √3 (inverso multiplicativo directo de 1/√3)", en="c = √3 (direct multiplicative reciprocal of 1/√3)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="|1/√3|² + |c|² = 1/3 + |c|² = 1 => |c|² = 2/3. Tanto √(2/3) como i·√(2/3) cumplen |c|² = 2/3.",
                        en="|1/√3|² + |c|² = 1/3 + |c|² = 1 => |c|² = 2/3, which holds for c = i·√(2/3).",
                    ),
                    misconception_tag="complex-modulus-square",
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si un estudiante propone c = i·√(2/3) frente a un colega que afirma 'eso daría norma 1/3 − 2/3 < 0 porque i² = −1', ¿quién tiene razón?",
                        en="Tier 2 · If a student proposes c = i·√(2/3) and a peer objects 'that gives norm 1/3 − 2/3 < 0 because i² = −1', who is right?",
                    ),
                    tier2_options=[
                        BiText(es="El estudiante: la norma usa |c|² = c*·c = (+2/3) ≥ 0, no el cuadrado ordinario c²", en="The student: norm uses |c|² = c*·c = (+2/3) ≥ 0, not ordinary squaring c²"),
                        BiText(es="El colega: los estados físicos nunca admiten coeficientes puramente imaginarios en la base Z", en="The peer: physical quantum states never permit purely imaginary coefficients in the Z basis"),
                        BiText(es="Ninguno: cualquier estado con entradas imaginarias requiere multiplicar por √2 adicional", en="Neither: any state with imaginary entries requires an extra √2 rescaling factor"),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="En el producto interno se conjuga el bra: (i√(2/3))*·(i√(2/3)) = (−i)(+i)(2/3) = +2/3.",
                        en="Inner products conjugate the bra: (i√(2/3))*·(i√(2/3)) = (−i)(+i)(2/3) = +2/3.",
                    ),
                ),
                QuizQuestion(
                    id="q2-braket-orth",
                    prompt=BiText(
                        es="¿Cuál es el producto interno ⟨+i|−i⟩ donde |±i⟩ = (|0⟩ ± i|1⟩)/√2?",
                        en="What is the inner product ⟨+i|−i⟩ where |±i⟩ = (|0⟩ ± i|1⟩)/√2?",
                    ),
                    options=[
                        BiText(es="0 (estados ortogonales)", en="0 (orthogonal states)"),
                        BiText(es="1 (si olvidaras conjugar el bra izquierdo, obtendrías (1 + 1)/2 = 1)", en="1 (if you forgot to conjugate the left bra, you would get (1 + 1)/2 = 1)"),
                        BiText(es="i (fase imaginaria neta al cruzar signos)", en="i (net imaginary overlap from crossing signs)"),
                        BiText(es="1/2 (solapamiento parcial en la mitad del círculo)", en="1/2 (partial overlap halfway around the circle)"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="⟨+i| = (1/√2)[1, −i] (al conjugar +i se vuelve −i). Luego ⟨+i|−i⟩ = (1/2)(1·1 + (−i)(−i)) = (1/2)(1 − 1) = 0.",
                        en="⟨+i| = (1/√2)[1, −i] (complex conjugation flips +i to −i). Thus ⟨+i|−i⟩ = (1/2)(1 − 1) = 0.",
                    ),
                    misconception_tag="bra-conjugation",
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si aplicamos la identidad de sesquilinealidad ⟨α|+i⟩ | β|−i⟩⟩ con α = i y β = −1, ¿a qué equivale el resultado?",
                        en="Tier 2 · Applying sesquilinearity to ⟨α|+i⟩ | β|−i⟩⟩ with α = i and β = −1 yields what value?",
                    ),
                    tier2_options=[
                        BiText(es="Exactamente i·(−1)·1 = −i porque se preserva la linealidad izquierda", en="Exactly i·(−1)·1 = −i by left-hand linearity"),
                        BiText(es="Exactamente (−i)·(−1)·1 = +i tras conjugar el escalar izquierdo", en="Exactly (−i)·(−1)·1 = +i after conjugating the left scalar"),
                        BiText(es="Exactamente 0 porque α*·β·⟨+i|−i⟩ = 0 al ser ortogonales", en="Exactly 0 because α*·β·⟨+i|−i⟩ = 0 by orthogonality"),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="Por sesquilinealidad sale α*β multiplicando a ⟨+i|−i⟩ = 0, dando 0 en cualquier caso.",
                        en="Sesquilinearity pulls out α*β multiplying ⟨+i|−i⟩ = 0, giving 0.",
                    ),
                ),
                QuizQuestion(
                    id="q3-braket-polar",
                    prompt=BiText(
                        es="Si z = 1 + i, ¿cuál es su forma polar r·e^{iθ}?",
                        en="If z = 1 + i, what is its polar form r·e^{iθ}?",
                    ),
                    options=[
                        BiText(es="2 · e^{iπ/2} (usando el módulo al cuadrado r² en lugar de r y duplicando el ángulo)", en="2 · e^{iπ/2} (using squared modulus r² instead of r and doubling the angle)"),
                        BiText(es="√2 · e^{iπ/2}", en="√2 · e^{iπ/2}"),
                        BiText(es="1 · e^{iπ/4}", en="1 · e^{iπ/4}"),
                        BiText(es="√2 · e^{iπ/4}", en="√2 · e^{iπ/4}"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="r = √(1² + 1²) = √2 y θ = atan2(1, 1) = π/4.",
                        en="Magnitude r = √(1² + 1²) = √2 and phase θ = atan2(1, 1) = π/4.",
                    ),
                ),
                QuizQuestion(
                    id="q4-braket-norm-34",
                    prompt=BiText(
                        es="Al normalizar |v⟩ = 3|0⟩ − 4i|1⟩, ¿qué probabilidad de medir |1⟩ tiene el estado resultante?",
                        en="After normalizing |v⟩ = 3|0⟩ − 4i|1⟩, what is the probability of measuring |1⟩?",
                    ),
                    options=[
                        BiText(es="0.36 (correspondiente al peso normalizado sobre el estado |0⟩)", en="0.36 (corresponding to the normalized weight on state |0⟩)"),
                        BiText(es="0.64", en="0.64"),
                        BiText(es="0.50", en="0.50"),
                        BiText(es="0.80", en="0.80"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="La norma es √(3² + 4²) = 5, luego la amplitud de |1⟩ es −4i/5 y |−4i/5|² = 16/25 = 0.64.",
                        en="The norm is 5, giving amplitude −4i/5 on |1⟩, so P(1) = |−4i/5|² = 16/25 = 0.64.",
                    ),
                ),
                QuizQuestion(
                    id="q5-braket-conj",
                    prompt=BiText(
                        es="¿Por qué ⟨ψ|φ⟩* es igual a ⟨φ|ψ⟩ en lugar de ser siempre igual a ⟨ψ|φ⟩?",
                        en="Why does ⟨ψ|φ⟩* equal ⟨φ|ψ⟩ rather than always equaling ⟨ψ|φ⟩?",
                    ),
                    options=[
                        BiText(es="Porque todas las matrices físicas observables son exclusivamente reales y simétricas", en="Because all physical observable matrices are exclusively real and symmetric"),
                        BiText(es="Porque |0⟩ y |1⟩ pierden su ortogonalidad mutua bajo fases relativas complejas", en="Because |0⟩ and |1⟩ lose mutual orthogonality under complex relative phases"),
                        BiText(es="Porque la regla de Born invierte siempre el signo de la parte real del ket", en="Because Born's rule always flips the sign of the ket's real part"),
                        BiText(es="Porque el producto interno en ℂⁿ conjuga el vector izquierdo (bra)", en="Because the inner product on ℂⁿ conjugates the left vector (bra)"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="(∑ ψ_k* φ_k)* = ∑ φ_k* ψ_k = ⟨φ|ψ⟩: el producto interno complejo es hermítico/sesquilineal.",
                        en="Complex conjugation swaps which vector is conjugated: (∑ ψ_k* φ_k)* = ∑ φ_k* ψ_k = ⟨φ|ψ⟩.",
                    ),
                    misconception_tag="bra-conjugation",
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si calculas en NumPy `np.dot(psi, phi)` en lugar de `np.vdot(psi, phi)` para ⟨+i|+i⟩ donde |+i⟩ = (1, i)/√2, ¿qué valor erróneo obtienes?",
                        en="Tier 2 · If you call NumPy `np.dot(psi, phi)` instead of `np.vdot(psi, phi)` for ⟨+i|+i⟩ where |+i⟩ = (1, i)/√2, what wrong result do you get?",
                    ),
                    tier2_options=[
                        BiText(es="Obtienes 1.0 igual porque ambos vectores tienen norma unidad en NumPy", en="You still get 1.0 because both vectors have unit norm in NumPy"),
                        BiText(es="Obtienes 0.0 porque (1 + i²)/2 = (1 − 1)/2 sin conjugar", en="You get 0.0 because (1 + i²)/2 = (1 − 1)/2 without conjugation"),
                        BiText(es="Obtienes −1.0 porque NumPy niega todas las entradas complejas al transponer", en="You get −1.0 because NumPy negates all complex entries on transposition"),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="`np.dot` no conjuga el primer argumento: calcula (1·1 + i·i)/2 = 0 en vez de (1·1 + (−i)·i)/2 = 1.",
                        en="`np.dot` omits left conjugation: it computes (1·1 + i·i)/2 = 0 instead of (1·1 + (−i)·i)/2 = 1.",
                    ),
                ),
                QuizQuestion(
                    id="q6-braket-completeness",
                    prompt=BiText(
                        es="Si {|e₀⟩, |e₁⟩} es cualquier base ortonormal de ℂ², ¿a qué matriz equivale exactamente la suma de proyectores |e₀⟩⟨e₀| + |e₁⟩⟨e₁|?",
                        en="If {|e₀⟩, |e₁⟩} is any orthonormal basis of ℂ², what matrix does the projector sum |e₀⟩⟨e₀| + |e₁⟩⟨e₁| equal?",
                    ),
                    options=[
                        BiText(es="A la compuerta Pauli-X que intercambia ambos estados de la nueva base", en="The Pauli-X gate swapping both vectors of the new basis"),
                        BiText(es="A la matriz identidad I₂ (resolución de la identidad)", en="The identity matrix I₂ (resolution of the identity)"),
                        BiText(es="A la matriz nula 0 porque los proyectores ortogonales se cancelan entre sí", en="The zero matrix 0 because orthogonal projectors cancel each other"),
                        BiText(es="Al doble de la matriz de densidad máximamente mixta 2·I₂", en="Twice the maximally mixed state 2·I₂"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Por la relación de completitud, los proyectores sobre una base ortonormal completa suman I₂, lo que garantiza ∑|⟨e_k|ψ⟩|² = ⟨ψ|I₂|ψ⟩ = 1.",
                        en="By the completeness relation, rank-1 projectors over a full orthonormal basis sum to I₂, ensuring ∑|⟨e_k|ψ⟩|² = ⟨ψ|I₂|ψ⟩ = 1.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-braket-born-plusi",
                    prompt=BiText(
                        es="Considera el estado normalizado $|\\psi\\rangle = \\frac{{{a}|0\\rangle + {b}i|1\\rangle}}{{\\sqrt{{{d}}}}}$ (con ${a}^2 + {b}^2 = {d}$). Calcula la probabilidad de Born $P(|+i\\rangle) = |\\langle +i | \\psi \\rangle|^2$ al medir en la base Y donde $|+i\\rangle = \\frac{{|0\\rangle + i|1\\rangle}}{{\\sqrt{{2}}}}$.",
                        en="Consider the normalized state $|\\psi\\rangle = \\frac{{{a}|0\\rangle + {b}i|1\\rangle}}{{\\sqrt{{{d}}}}}$ (with ${a}^2 + {b}^2 = {d}$). Compute the Born probability $P(|+i\\rangle) = |\\langle +i | \\psi \\rangle|^2$ when measuring in the Y-basis where $|+i\\rangle = \\frac{{|0\\rangle + i|1\\rangle}}{{\\sqrt{{2}}}}$.",
                    ),
                    unit="",
                    numeric_answer=0.80,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$\\langle +i | = \\frac{{1}}{{\\sqrt{{2}}}}(1, -i) \\implies P(+i) = \\frac{{({a} + {b})^2}}{{2 \\cdot {d}}}$",
                        en="$\\langle +i | = \\frac{{1}}{{\\sqrt{{2}}}}(1, -i) \\implies P(+i) = \\frac{{({a} + {b})^2}}{{2 \\cdot {d}}}$",
                    ),
                    explanation=BiText(
                        es="Al conjugar el bra $\\langle +i |$, el término $(-i)(+i)$ da $+1$, por lo que $\\langle +i | \\psi \\rangle = ({a} + {b}) / \\sqrt{{2 \\cdot {d}}}$ y su módulo al cuadrado es $({a} + {b})^2 / (2 \\cdot {d})$.",
                        en="Conjugating $\\langle +i |$ turns $(-i)(+i)$ into $+1$, yielding $\\langle +i | \\psi \\rangle = ({a} + {b}) / \\sqrt{{2 \\cdot {d}}}$ and squared modulus $({a} + {b})^2 / (2 \\cdot {d})$.",
                    ),
                    misconception_tag="bra-conjugation",
                    variants=[
                        NumericVariant(params={"a": 3, "b": 1, "d": 10}, numeric_answer=0.80),
                        NumericVariant(params={"a": 7, "b": 1, "d": 50}, numeric_answer=0.64),
                        NumericVariant(params={"a": 1, "b": 1, "d": 2}, numeric_answer=1.00),
                    ],
                ),
                NumericQuestion(
                    id="num-braket-norm-prob1",
                    prompt=BiText(
                        es="Dado el vector sin normalizar $|\\tilde{{\\psi}}\\rangle = {a}|0\\rangle + {b}i|1\\rangle$, normalízalo en $\\mathbb{{C}}^2$ y calcula la probabilidad exacta $P(|1\\rangle)$ de medir $|1\\rangle$.",
                        en="Given the unnormalized vector $|\\tilde{{\\psi}}\\rangle = {a}|0\\rangle + {b}i|1\\rangle$, normalize it in $\\mathbb{{C}}^2$ and compute the exact probability $P(|1\\rangle)$ of measuring $|1\\rangle$.",
                    ),
                    unit="",
                    numeric_answer=0.36,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$P(|1\\rangle) = |{b}i|^2 / (|{a}|^2 + |{b}i|^2)$",
                        en="$P(|1\\rangle) = |{b}i|^2 / (|{a}|^2 + |{b}i|^2)$",
                    ),
                    explanation=BiText(
                        es="La norma al cuadrado vale ${a}^2 + {b}^2$, y la regla de Born da $P(|1\\rangle) = {b}^2 / ({a}^2 + {b}^2)$.",
                        en="The squared norm equals ${a}^2 + {b}^2$, so Born's rule yields $P(|1\\rangle) = {b}^2 / ({a}^2 + {b}^2)$.",
                    ),
                    misconception_tag="complex-modulus-square",
                    variants=[
                        NumericVariant(params={"a": 4, "b": 3}, numeric_answer=0.36),
                        NumericVariant(params={"a": 1, "b": 3}, numeric_answer=0.90),
                        NumericVariant(params={"a": 1, "b": 2}, numeric_answer=0.80),
                    ],
                ),
                NumericQuestion(
                    id="num-braket-gram-schmidt",
                    prompt=BiText(
                        es="En un paso de Gram-Schmidt tienes el vector unitario $|e_0\\rangle = \\frac{{1}}{{\\sqrt{{2}}}}(|0\\rangle + i|1\\rangle)$ y el vector $|w\\rangle = {k}|0\\rangle$. Formas la componente ortogonal $|u_1\\rangle = |w\\rangle - |e_0\\rangle\\langle e_0 | w\\rangle$. ¿Cuánto vale la norma al cuadrado $\\|u_1\\|^2 = \\langle u_1 | u_1 \\rangle$?",
                        en="In a Gram-Schmidt step you have unit vector $|e_0\\rangle = \\frac{{1}}{{\\sqrt{{2}}}}(|0\\rangle + i|1\\rangle)$ and vector $|w\\rangle = {k}|0\\rangle$. You form the orthogonal residual $|u_1\\rangle = |w\\rangle - |e_0\\rangle\\langle e_0 | w\\rangle$. What is the squared norm $\\|u_1\\|^2 = \\langle u_1 | u_1 \\rangle$?",
                    ),
                    unit="",
                    numeric_answer=2.0,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$\\|u_1\\|^2 = \\|w\\|^2 - |\\langle e_0 | w \\rangle|^2 = {k}^2 - {k}^2 / 2$",
                        en="$\\|u_1\\|^2 = \\|w\\|^2 - |\\langle e_0 | w \\rangle|^2 = {k}^2 - {k}^2 / 2$",
                    ),
                    explanation=BiText(
                        es="El solapamiento es $\\langle e_0 | w \\rangle = {k}/\\sqrt{{2}}$, por lo que por Pitágoras en espacios de Hilbert resulta $\\|u_1\\|^2 = {k}^2 - {k}^2/2 = {k}^2/2$.",
                        en="The overlap equals $\\langle e_0 | w \\rangle = {k}/\\sqrt{{2}}$, so by the Hilbert-space Pythagorean theorem $\\|u_1\\|^2 = {k}^2 - {k}^2/2 = {k}^2/2$.",
                    ),
                    variants=[
                        NumericVariant(params={"k": 2}, numeric_answer=2.0),
                        NumericVariant(params={"k": 4}, numeric_answer=8.0),
                        NumericVariant(params={"k": 6}, numeric_answer=18.0),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Quantum Computation and Quantum Information (Ch. 2)",
                    authors_or_org="M. A. Nielsen & I. L. Chuang",
                    year=2010,
                    url="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE",
                ),
                Reference(
                    title="Linear Algebra for Quantum Computing (IBM Quantum Learning)",
                    authors_or_org="John Watrous / IBM Quantum",
                    year=2025,
                    url="https://learning.quantum.ibm.com/course/basics-of-quantum-information/single-systems",
                ),
            ],
            tags=["linear-algebra", "bra-ket", "complex-numbers", "gram-schmidt", "cauchy-schwarz"],
        ),
        Lesson(
            id="math-operators-eigen",
            track_id="core-math",
            order=3,
            title=BiText(
                es="Matrices Unitarias, Hermíticas, Autovalores y Descomposición Espectral",
                en="Unitary & Hermitian Matrices, Eigenvalues & Spectral Decomposition",
            ),
            summary=BiText(
                es="Capítulo completo de cátedra: por qué las compuertas cuánticas son unitarias (U†U = I), por qué los observables son hermíticos (A† = A), demostraciones espectrales y el puente dinámico U(t) = exp(-iHt).",
                en="Full university chapter: why quantum gates must be unitary (U†U = I), why observables must be Hermitian (A† = A), spectral proofs, and the dynamical bridge U(t) = exp(-iHt).",
            ),
            difficulty="beginner",
            estimated_minutes=55,
            prerequisites=["math-complex-braket"],
            learning_objectives=[
                BiText(
                    es="Demostrar que todo operador unitario U†U = I conserva productos internos, forma columnas ortonormales y tiene autovalores en el círculo unitario |λ| = 1.",
                    en="Prove that every unitary operator U†U = I preserves inner products, has orthonormal columns, and restricts eigenvalues to the unit circle |λ| = 1.",
                ),
                BiText(
                    es="Derivar la realidad de los autovalores y la ortogonalidad de autoestados en operadores hermíticos A = A†, conectándola con el Teorema Espectral.",
                    en="Derive real eigenvalues and eigenstate orthogonality for Hermitian operators A = A†, connecting them to the Spectral Theorem.",
                ),
                BiText(
                    es="Calcular exponenciales de matrices U(t) = exp(-iHt) mediante descomposición espectral y distinguir compuertas unitarias no hermíticas (S, T) de proyectores hermíticos no unitarios (|0⟩⟨0|).",
                    en="Compute matrix exponentials U(t) = exp(-iHt) via spectral decomposition and distinguish non-Hermitian unitaries (S, T) from non-unitary Hermitian projectors (|0⟩⟨0|).",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Geometría de la Reversibilidad: Isometrías y Operadores Unitarios",
                        en="1. Geometry of Reversibility: Isometries & Unitary Operators",
                    ),
                    body=BiText(
                        es=(
                            "En física clásica determinista, una puerta lógica como `AND` fusiona dos entradas distintas en una sola salida (`(0,1) -> 0` y `(1,0) -> 0`), perdiendo información de forma irreversible. En cambio, la evolución de un sistema cuántico cerrado entre dos instantes sin medición es estrictamente **lineal, determinista y reversible**. "
                            "¿Qué condición algebraica impone la física sobre una matriz $U \\in \\mathbb{C}^{N \\times N}$ para que pueda representar una compuerta cuántica válida?\n\n"
                            "La respuesta nace de la conservación de la probabilidad total. Si un estado normalizado $|\\psi\\rangle$ cumple $\\langle\\psi|\\psi\\rangle = 1$, entonces el estado transformado $|\\psi'\\rangle = U|\\psi\\rangle$ debe seguir cumpliendo $\\langle\\psi'|\\psi'\\rangle = 1$ para *todo* vector de entrada. "
                            "Al tomar el bra dual, $(U|\\psi\\rangle)^\\dagger = \\langle\\psi|U^\\dagger$, donde $U^\\dagger = (U^*)^T$ es el adjunto hermítico. Exigir $\\langle\\psi|U^\\dagger U|\\psi\\rangle = \\langle\\psi|\\psi\\rangle$ para cualquier $|\\psi\\rangle \\in \\mathbb{C}^N$ obliga a que:\n\n"
                            "$$U^\\dagger U = U U^\\dagger = I$$\n\n"
                            "En dimensiones finitas, la identidad $U^\\dagger U = I$ encierra cinco equivalencias fundamentales que usarás en toda tu carrera:\n"
                            "1. **Inversión gratuita**: en espacios vectoriales de dimensión finita, toda inversa por la izquierda es también inversa por la derecha ($U^\\dagger U = I \\implies U U^\\dagger = I$). Por tanto, la inversa exacta de cualquier compuerta cuántica es simplemente su adjunto ($U^{-1} = U^\\dagger$). Para descomputar (*uncompute*) un subcircuito auxiliar antes de medir, basta aplicar sus compuertas en orden inverso tomando sus adjuntos.\n"
                            "2. **Columnas y filas ortonormales**: el elemento $(j, k)$ de $U^\\dagger U$ es el producto interno entre la columna $j$ y la columna $k$ de $U$. Como $U^\\dagger U = I$, las columnas $\\{U|0\\rangle, U|1\\rangle, \\dots, U|N-1\\rangle\\}$ forman una nueva **base ortonormal** de $\\mathbb{C}^N$ (y sus filas también, ya que $U U^\\dagger = I$).\n"
                            "3. **Conservación de ángulos y solapamientos (isometría)**: para dos estados cualesquiera $|\\phi\\rangle$ y $|\\psi\\rangle$, $\\langle U\\phi | U\\psi \\rangle = \\langle\\phi|U^\\dagger U|\\psi\\rangle = \\langle\\phi|\\psi\\rangle$. Una compuerta unitaria es una rotación o reflexión rígida compleja en el espacio de Hilbert: nunca comprime distancias ni vuelve ortogonales dos estados que originalmente se solapaban (cota fundamental de discriminabilidad en información cuántica).\n"
                            "4. **Espectro sobre el círculo unitario**: todo autovalor $\\lambda$ de $U$ satisface $|\\lambda| = 1$, es decir $\\lambda = e^{i\\theta}$ con $\\theta \\in \\mathbb{R}$. Ninguna amplitud puede amplificarse exponencialmente ni extinguirse por completo bajo dinámica cerrada.\n"
                            "5. **Determinante de módulo unidad y grupos $U(N)$ vs. $SU(N)$**: como $\\det(U^\\dagger U) = |\\det(U)|^2 = 1$, todo operador unitario tiene determinante sobre el círculo unitario ($\\det(U) = e^{i\\gamma}$). Factorizando la fase global inobservable obtenemos una matriz en el grupo unitario especial $SU(N)$ con $\\det(U) = +1$, exactamente como sucede al parametrizar rotaciones de 1 qubit en la esfera de Bloch mediante $SU(2)$."
                        ),
                        en=(
                            "In classical logic, a gate like `AND` merges distinct inputs into a single output (`(0,1) -> 0` and `(1,0) -> 0`), discarding information irreversibly. By contrast, the closed-system evolution of a quantum register between measurements is strictly **linear, deterministic, and reversible**. "
                            "What algebraic condition must a matrix $U \\in \\mathbb{C}^{N \\times N}$ satisfy to serve as a valid quantum gate?\n\n"
                            "The constraint follows directly from conservation of total probability. If a normalized state $|\\psi\\rangle$ obeys $\\langle\\psi|\\psi\\rangle = 1$, the evolved state $|\\psi'\\rangle = U|\\psi\\rangle$ must still satisfy $\\langle\\psi'|\\psi'\\rangle = 1$ for *every* input vector. "
                            "Taking the dual bra gives $(U|\\psi\\rangle)^\\dagger = \\langle\\psi|U^\\dagger$, where $U^\\dagger = (U^*)^T$ is the Hermitian adjoint. Demanding $\\langle\\psi|U^\\dagger U|\\psi\\rangle = \\langle\\psi|\\psi\\rangle$ for all $|\\psi\\rangle \\in \\mathbb{C}^N$ forces:\n\n"
                            "$$U^\\dagger U = U U^\\dagger = I$$\n\n"
                            "In finite dimensions, $U^\\dagger U = I$ packs five core consequences you will rely on across quantum algorithms and hardware:\n"
                            "1. **Free inversion**: in finite-dimensional vector spaces, every left inverse is automatically a right inverse ($U^\\dagger U = I \\implies U U^\\dagger = I$). Hence the exact inverse of any quantum gate is simply its adjoint ($U^{-1} = U^\\dagger$). To uncompute scratch ancillas before measurement, reverse the gate sequence and apply each gate's adjoint.\n"
                            "2. **Orthonormal columns and rows**: the $(j, k)$ entry of $U^\\dagger U$ is the inner product of column $j$ with column $k$ of $U$. Hence the images $\\{U|0\\rangle, U|1\\rangle, \\dots, U|N-1\\rangle\\}$ form an **orthonormal basis** of $\\mathbb{C}^N$, and likewise its rows are orthonormal because $U U^\\dagger = I$.\n"
                            "3. **Overlap preservation (isometry)**: for any two states $|\\phi\\rangle$ and $|\\psi\\rangle$, $\\langle U\\phi | U\\psi \\rangle = \\langle\\phi|U^\\dagger U|\\psi\\rangle = \\langle\\phi|\\psi\\rangle$. A unitary acts as a rigid complex rotation/reflection in Hilbert space: it never collapses non-orthogonal states into orthogonal ones, setting hard limits on state discrimination.\n"
                            "4. **Unit-circle spectrum**: every eigenvalue $\\lambda$ of $U$ satisfies $|\\lambda| = 1$, meaning $\\lambda = e^{i\\theta}$ with $\\theta \\in \\mathbb{R}$. No global mode can blow up or decay under closed unitary dynamics.\n"
                            "5. **Unit-modulus determinant and $U(N)$ vs. $SU(N)$**: since $\\det(U^\\dagger U) = |\\det(U)|^2 = 1$, we always have $\\det(U) = e^{i\\gamma}$. Factoring out this unobservable global phase yields special unitary matrices in $SU(N)$ with $\\det(U) = +1$, matching single-qubit Bloch rotations in $SU(2)$."
                        ),
                    ),
                    equations=[
                        r"U^\dagger U = U U^\dagger = I \iff U^{-1} = U^\dagger \iff \langle U\phi | U\psi \rangle = \langle \phi | \psi \rangle",
                        r"H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}, \qquad S = \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}, \qquad T = \begin{pmatrix} 1 & 0 \\ 0 & e^{i\pi/4} \end{pmatrix}",
                    ],
                    callout=BiText(
                        es="Regla de bolsillo para verificar matrices 2x2 a ojo: comprueba primero que cada columna tenga norma al cuadrado igual a 1, y luego que el producto interno conjugado entre columna 0 y columna 1 valga exactamente 0.",
                        en="Quick mental check for 2x2 gates: first verify each column has squared norm equal to 1, then verify the conjugated inner product of column 0 with column 1 equals 0.",
                    ),
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Conservación de Norma y Autovalores en el Círculo Unitario",
                            en="Formal Proof · Norm Preservation & Unit-Circle Eigenvalues of Unitaries",
                        ),
                        summary=BiText(
                            es="Prueba en 3 pasos de por qué U†U = I restringe cada autovalor a |λ| = 1.",
                            en="3-step proof showing why U†U = I forces every eigenvalue to satisfy |λ| = 1.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Ecuación de autovalores", en="Step 1 · Eigenvalue equation"),
                                explanation=BiText(
                                    es="Sea |v⟩ ≠ 0 un autovector de U con autovalor complejo λ ∈ ℂ.",
                                    en="Let |v⟩ ≠ 0 be an eigenvector of U with complex eigenvalue λ ∈ ℂ.",
                                ),
                                equation=r"U|v\rangle = \lambda |v\rangle \implies \langle v|U^\dagger = \lambda^* \langle v|",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Producto interno de U|v⟩ consigo mismo", en="Step 2 · Inner product of U|v⟩ with itself"),
                                explanation=BiText(
                                    es="Calculamos ||U|v⟩||² usando la definición del bra dual por un lado y la unitariedad U†U = I por el otro.",
                                    en="Evaluate ||U|v⟩||² using the dual bra on one hand and unitarity U†U = I on the other.",
                                ),
                                equation=r"\langle v|U^\dagger U|v\rangle = (\lambda^* \langle v|)(\lambda |v\rangle) = |\lambda|^2 \langle v|v\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Cancelación de ⟨v|v⟩ > 0", en="Step 3 · Canceling ⟨v|v⟩ > 0"),
                                explanation=BiText(
                                    es="Como U†U = I, el lado izquierdo vale ⟨v|v⟩. Al dividir por ⟨v|v⟩ > 0 queda |λ|² = 1.",
                                    en="Since U†U = I, the left side equals ⟨v|v⟩. Dividing by ⟨v|v⟩ > 0 yields |λ|² = 1.",
                                ),
                                equation=r"|\lambda|^2 \langle v|v\rangle = \langle v|v\rangle \implies |\lambda| = 1 \implies \lambda = e^{i\theta}",
                            ),
                        ],
                        takeaway=BiText(
                            es="Incluso si U no es diagonalizable a primera vista, toda matriz unitaria es normal (UU† = U†U) y diagonaliza en una base ortonormal con fases puras en la diagonal.",
                            en="Every unitary matrix is normal (UU† = U†U), guaranteeing orthonormal diagonalization with pure unit-modulus phases on the diagonal.",
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-eigen-unitary-eval",
                        prompt=BiText(
                            es="Comprueba antes de seguir: si λ es autovalor de una matriz unitaria U, ¿qué debe cumplir necesariamente |λ|?",
                            en="Quick Check: if λ is an eigenvalue of a unitary matrix U, what must |λ| equal?",
                        ),
                        options=[
                            BiText(
                                es="λ debe ser estrictamente real positivo (λ > 0)",
                                en="λ must be strictly positive and real (λ > 0)",
                            ),
                            BiText(
                                es="|λ| = 0 siempre, por tratarse de matrices singulares",
                                en="|λ| = 0 identically for trace-conserving matrices",
                            ),
                            BiText(
                                es="|λ| = 1 (todo autovalor vive en el círculo unitario e^{iθ})",
                                en="|λ| = 1 (all eigenvalues sit on the unit circle e^{iθ})",
                            ),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="U|v⟩ = λ|v⟩ implica ⟨v|U†U|v⟩ = |λ|²⟨v|v⟩ ⇒ |λ|² = 1.",
                            en="Unitarity gives ⟨v|U†U|v⟩ = |λ|²⟨v|v⟩ = ⟨v|v⟩, forcing |λ| = 1.",
                        ),
                        misconception_tag="unitary-vs-hermitian",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Observables Físicos, Operadores Hermíticos y el Teorema Espectral",
                        en="2. Physical Observables, Hermitian Operators & the Spectral Theorem",
                    ),
                    body=BiText(
                        es=(
                            "Mientras las compuertas describen *transformaciones* del estado en el tiempo, los **observables** representan *cantidades medibles* en el laboratorio: energía (Hamiltoniano $H$), proyección de espín ($X, Y, Z$), polarización o paridad estabilizadora ($Z_0 Z_1$). "
                            "Cuando un detector arroja una lectura física en un experimento real, el valor registrado en pantalla es siempre un **número real**, jamás un número complejo con componente imaginaria. "
                            "Por ello, el formalismo de la mecánica cuántica exige que todo observable $A$ sea un **operador hermítico** (autoadjunto):\n\n"
                            "$$A = A^\\dagger \\iff A_{jk} = A_{kj}^*$$\n\n"
                            "La condición $A = A^\\dagger$ impone que los elementos de la diagonal principal sean reales ($A_{jj} = A_{jj}^*$) y que los elementos simétricos respecto a la diagonal sean conjugados complejos entre sí ($A_{01} = A_{10}^*$). "
                            "El resultado estructural más poderoso sobre operadores hermíticos es el **Teorema Espectral**: toda matriz hermítica $A$ de tamaño $N \\times N$ posee $N$ autovalores reales $\\lambda_k \\in \\mathbb{R}$ y una base completa de $N$ autovectores ortonormales $\\{|v_k\\rangle\\}$ que satisfacen:\n\n"
                            "$$A = \\sum_{k=0}^{N-1} \\lambda_k |v_k\\rangle\\langle v_k| = \\sum_{k} \\lambda_k P_k$$\n\n"
                            "Aquí $P_k = |v_k\\rangle\\langle v_k|$ es el **proyector ortogonal** sobre el autoestado $|v_k\\rangle$ (o sobre el subespacio degenerado correspondiente). Estos proyectores cumplen $P_k^\\dagger = P_k$, $P_j P_k = \\delta_{jk} P_k$ (idempotencia y ortogonalidad mutua) y la relación de completitud $\\sum_k P_k = I$.\n\n"
                            "¿Cómo se conecta el Teorema Espectral con una medición real? Cuando mides el observable $A$ sobre el estado $|\\psi\\rangle$:\n"
                            "* Los únicos resultados posibles que puede mostrar el instrumento son los **autovalores $\\lambda_k$**.\n"
                            "* La probabilidad de obtener $\\lambda_k$ es $p_k = \\langle\\psi|P_k|\\psi\\rangle = |\\langle v_k|\\psi\\rangle|^2$.\n"
                            "* **El valor esperado** (promedio sobre muchos *shots*) es $\\langle A \\rangle_\\psi = \\langle\\psi|A|\\psi\\rangle = \\sum_k \\lambda_k p_k$. Por ejemplo, medir en la base $X$ equivale al observable $X = (+1)|+\\rangle\\langle +| + (-1)|-\\rangle\\langle -|$, donde $+1$ corresponde al bit `0` y $-1$ al bit `1`.\n\n"
                            "**Subespacios degenerados (por qué medir paridad conserva el entrelazamiento):** en registros de varios qubits es habitual que distintos vectores compartan el mismo autovalor. Considera el operador de paridad $Z \\otimes Z = \\operatorname{diag}(+1, -1, -1, +1)$ sobre 2 qubits. Tiene solo dos autovalores distintos ($+1$ y $-1$), pero su descomposición espectral usa **proyectores de rango 2**: $P_{\\text{par}} = |00\\rangle\\langle 00| + |11\\rangle\\langle 11|$ y $P_{\\text{impar}} = |01\\rangle\\langle 01| + |10\\rangle\\langle 10|$. "
                            "Si aplicas $P_{\\text{par}}$ sobre una superposición $|\\psi\\rangle$, no colapsas $|\\psi\\rangle$ a un único estado base sino al subespacio $\\operatorname{span}\\{|00\\rangle, |11\\rangle\\}$, preservando intacta cualquier superposición lógica $\\alpha|00\\rangle + \\beta|11\\rangle$. ¡Este mecanismo de proyectores espectrales degenerados es exactamente lo que permite detectar síndromes en Corrección de Errores Cuánticos (QEC) sin destruir el qubit lógico!"
                        ),
                        en=(
                            "While gates describe *evolutions* of a quantum state through time, **observables** represent *measurable laboratory quantities*: energy (Hamiltonian $H$), spin projection ($X, Y, Z$), polarization, or stabilizer parity ($Z_0 Z_1$). "
                            "Whenever a physical detector records a measurement outcome, the meter reading is always a **real number**, never a non-real complex amplitude. "
                            "Accordingly, quantum mechanics requires every observable $A$ to be a **Hermitian (self-adjoint) operator**:\n\n"
                            "$$A = A^\\dagger \\iff A_{jk} = A_{kj}^*$$\n\n"
                            "Self-adjointness forces every diagonal entry to be real ($A_{jj} = A_{jj}^*$) and off-diagonal pairs to be complex conjugates ($A_{01} = A_{10}^*$). "
                            "The cornerstone theorem governing Hermitian operators is the **Spectral Theorem**: any $N \\times N$ Hermitian matrix $A$ admits $N$ real eigenvalues $\\lambda_k \\in \\mathbb{R}$ and a complete orthonormal eigenbasis $\\{|v_k\\rangle\\}$ such that:\n\n"
                            "$$A = \\sum_{k=0}^{N-1} \\lambda_k |v_k\\rangle\\langle v_k| = \\sum_k \\lambda_k P_k$$\n\n"
                            "Here $P_k = |v_k\\rangle\\langle v_k|$ is the **orthogonal projector** onto eigenstate $|v_k\\rangle$ (or onto the eigenspace when eigenvalues repeat). These projectors satisfy $P_k^\\dagger = P_k$, $P_j P_k = \\delta_{jk} P_k$, and completeness $\\sum_k P_k = I$.\n\n"
                            "This spectral resolution directly dictates laboratory statistics when measuring observable $A$ on state $|\\psi\\rangle$:\n"
                            "* The only possible meter outcomes are the **eigenvalues $\\lambda_k$**.\n"
                            "* Outcome $\\lambda_k$ occurs with Born probability $p_k = \\langle\\psi|P_k|\\psi\\rangle = |\\langle v_k|\\psi\\rangle|^2$.\n"
                            "* The **expectation value** averaged across many shots is $\\langle A \\rangle_\\psi = \\langle\\psi|A|\\psi\\rangle = \\sum_k \\lambda_k p_k$. Measuring in the $X$-basis corresponds to $X = (+1)|+\\rangle\\langle +| + (-1)|-\\rangle\\langle -|$, mapping eigenvalue $+1$ to classical bit `0` and $-1$ to bit `1`.\n\n"
                            "**Degenerate eigenspaces (why parity measurements preserve entanglement):** in multi-qubit systems, distinct basis states frequently share the same eigenvalue. Consider the 2-qubit parity observable $Z \\otimes Z = \\operatorname{diag}(+1, -1, -1, +1)$. It has only two distinct eigenvalues ($+1$ and $-1$), so its spectral resolution uses **rank-2 projectors**: $P_{\\text{even}} = |00\\rangle\\langle 00| + |11\\rangle\\langle 11|$ and $P_{\\text{odd}} = |01\\rangle\\langle 01| + |10\\rangle\\langle 10|$. "
                            "Projecting onto $P_{\\text{even}}$ confines the state to $\\operatorname{span}\\{|00\\rangle, |11\\rangle\\}$ without learning individual qubit bits, keeping any logical superposition $\\alpha|00\\rangle + \\beta|11\\rangle$ completely coherent. Degenerate spectral projection is the mathematical bedrock of stabilizer syndrome readout in Quantum Error Correction (QEC)."
                        ),
                    ),
                    equations=[
                        r"A = A^\dagger \implies A = \sum_{k=0}^{N-1} \lambda_k |v_k\rangle\langle v_k|, \quad \lambda_k \in \mathbb{R}, \quad \langle v_j | v_k \rangle = \delta_{jk}",
                        r"\langle A \rangle_\psi = \langle \psi | A | \psi \rangle = \sum_k \lambda_k |\langle v_k | \psi \rangle|^2 = \operatorname{Tr}(A|\psi\rangle\langle\psi|)",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Autovalores Reales y Ortogonalidad de Autoestados Hermíticos",
                            en="Formal Proof · Real Eigenvalues & Orthogonal Eigenvectors of Hermitian Operators",
                        ),
                        summary=BiText(
                            es="Prueba algebraica directa de las dos garantías físicas de A = A†.",
                            en="Direct algebraic proof of the two physical guarantees of A = A†.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Valor esperado sobre un autoestado", en="Step 1 · Expectation on an eigenstate"),
                                explanation=BiText(
                                    es="Sea A|v⟩ = λ|v⟩ con |v⟩ normalizado (⟨v|v⟩ = 1). Tomamos ⟨v|A|v⟩ directamente y luego su conjugado complejo usando A = A†.",
                                    en="Let A|v⟩ = λ|v⟩ with normalized |v⟩ (⟨v|v⟩ = 1). Compute ⟨v|A|v⟩ directly and take its complex conjugate using A = A†.",
                                ),
                                equation=r"\lambda = \langle v|A|v\rangle = \langle v|A^\dagger|v\rangle = (\langle v|A|v\rangle)^* = \lambda^* \implies \lambda \in \mathbb{R}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Producto cruzado de dos autoestados distintos", en="Step 2 · Cross-product of two distinct eigenstates"),
                                explanation=BiText(
                                    es="Sean A|v_1⟩ = λ_1|v_1⟩ y A|v_2⟩ = λ_2|v_2⟩ con λ_1 ≠ λ_2. Evaluamos ⟨v_1|A|v_2⟩ actuando A hacia la derecha y hacia la izquierda.",
                                    en="Take A|v_1⟩ = λ_1|v_1⟩ and A|v_2⟩ = λ_2|v_2⟩ with λ_1 ≠ λ_2. Evaluate ⟨v_1|A|v_2⟩ acting right and acting left.",
                                ),
                                equation=r"\langle v_1|A|v_2\rangle = \lambda_2 \langle v_1|v_2\rangle, \qquad \langle v_1|A|v_2\rangle = \langle v_1|A^\dagger|v_2\rangle = \lambda_1^* \langle v_1|v_2\rangle = \lambda_1 \langle v_1|v_2\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Ortogonalidad forzada", en="Step 3 · Forced orthogonality"),
                                explanation=BiText(
                                    es="Restando ambas expresiones obtenemos (λ_1 − λ_2)⟨v_1|v_2⟩ = 0. Como λ_1 ≠ λ_2, necesariamente ⟨v_1|v_2⟩ = 0.",
                                    en="Subtracting both expressions yields (λ_1 − λ_2)⟨v_1|v_2⟩ = 0. Since λ_1 ≠ λ_2, we must have ⟨v_1|v_2⟩ = 0.",
                                ),
                                equation=r"(\lambda_1 - \lambda_2)\langle v_1 | v_2 \rangle = 0 \implies \langle v_1 | v_2 \rangle = 0",
                            ),
                        ],
                        takeaway=BiText(
                            es="La ortogonalidad de autoestados distintos garantiza que resultados de medición distintos corresponden a eventos mutuamente excluyentes cuya suma de probabilidades vale 1.",
                            en="Orthogonality of distinct eigenstates guarantees mutually exclusive measurement outcomes whose Born probabilities sum to 1.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. El Puente Dinámico: Hamiltonianos Hermíticos Generan Puertas Unitarias",
                        en="3. The Dynamical Bridge: Hermitian Hamiltonians Generate Unitary Gates",
                    ),
                    body=BiText(
                        es=(
                            "¿Cómo se conectan las matrices hermíticas (generadores de energía) con las matrices unitarias (compuertas en un chip)? La ecuación de Schrödinger dependiente del tiempo, $i\\hbar \\frac{d}{dt}|\\psi(t)\\rangle = H|\\psi(t)\\rangle$, tiene solución exacta para cualquier Hamiltoniano independiente del tiempo $H = H^\\dagger$ mediante la **exponencial matricial**:\n\n"
                            "$$U(t) = \\exp\\!\\left(-\\frac{i H t}{\\hbar}\\right) = \\sum_{m=0}^{\\infty} \\frac{(-i H t / \\hbar)^m}{m!}$$\n\n"
                            "Si $H = H^\\dagger$, entonces $U^\\dagger(t) = \\exp(+i H^\\dagger t / \\hbar) = \\exp(+i H t / \\hbar)$, y como $H$ conmuta consigo mismo, $U^\\dagger(t) U(t) = \\exp(0) = I$. **Todo Hamiltoniano hermítico genera una evolución unitaria**, y recíprocamente toda compuerta unitaria $U$ puede escribirse como $e^{-iH}$ para algún operador hermítico $H$!\n\n"
                            "Además, el **cálculo funcional espectral** vuelve inmediata cualquier exponencial de un operador diagonalizado $H = \\sum_k \\lambda_k |v_k\\rangle\\langle v_k|$: como los proyectores $P_k = |v_k\\rangle\\langle v_k|$ cumplen $P_k^m = P_k$ y $P_j P_k = 0$ ($j \\neq k$), aplicar una función analítica $f$ a $H$ equivale a aplicarla únicamente a sus autovalores:\n\n"
                            "$$U(t) = e^{-iHt} = \\sum_k e^{-i\\lambda_k t} |v_k\\rangle\\langle v_k|$$\n\n"
                            "En el caso particular de un generador involutivo $G$ que cumple $G^2 = I$ (como las matrices de Pauli $X, Y, Z$ o productos tensoriales de Paulis $Z \\otimes Z$), todas las potencias pares valen $I$ y las impares valen $G$, produciendo la fórmula exacta de rotación en $\\text{SU}(2^n)$ usada en transpilación y simulación química (Trotter):\n\n"
                            "$$e^{-i\\theta G} = \\cos(\\theta) I - i\\sin(\\theta) G$$\n\n"
                            "Por eso $R_x(\\theta) = e^{-i(\\theta/2)X}$, $R_y(\\theta) = e^{-i(\\theta/2)Y}$ y $R_z(\\theta) = e^{-i(\\theta/2)Z}$ son las compuertas paramétricas fundamentales de la computación cuántica.\n\n"
                            "**Cuidado con la no conmutatividad ($[A, B] \\neq 0$):** en álgebra escalar siempre vale $e^{a+b} = e^a e^b$, pero para matrices esa igualdad es **falsa en general** cuando el conmutador $[A, B] = AB - BA$ no es nulo. Por ejemplo, como $XZ = -ZX$, tenemos $e^{-i(X+Z)t} \\neq e^{-iXt}e^{-iZt}$. La fórmula de Baker-Campbell-Hausdorff introduce términos correctivos proporcionales a $t^2 [X, Z] = -2it^2 Y$. Por esta razón, en simulación química y optimización (Trotter-Suzuki) debemos dividir el tiempo $t$ en $r$ pasos pequeños $dt = t/r$ para que el error acumulado de no conmutación caiga como $O(t^2/r)$. "
                            "Además, el mismo cálculo espectral permite definir raíces de compuertas como $\\sqrt{X} = \\exp\\!\\left(-i\\frac{\\pi}{4}(X - I)\\right)$ (la compuerta nativa `sx` de chips superconductores) y transformaciones polinomiales de valores singulares (QSVT)."
                        ),
                        en=(
                            "How do Hermitian matrices (energy generators) turn into unitary matrices (gates on a QPU)? The time-dependent Schrödinger equation $i\\hbar \\frac{d}{dt}|\\psi(t)\\rangle = H|\\psi(t)\\rangle$ integrates exactly for any time-independent Hamiltonian $H = H^\\dagger$ via the **matrix exponential**:\n\n"
                            "$$U(t) = \\exp\\!\\left(-\\frac{i H t}{\\hbar}\\right) = \\sum_{m=0}^{\\infty} \\frac{(-i H t / \\hbar)^m}{m!}$$\n\n"
                            "Because $H = H^\\dagger$, taking the adjoint gives $U^\\dagger(t) = \\exp(+i H t / \\hbar)$, and since $H$ commutes with itself, $U^\\dagger(t) U(t) = \\exp(0) = I$. **Every Hermitian Hamiltonian generates a unitary evolution**, and conversely every unitary gate can be written as $e^{-iH}$ for a Hermitian generator $H$.\n\n"
                            "Better yet, **spectral functional calculus** makes exponentiation effortless once $H = \\sum_k \\lambda_k |v_k\\rangle\\langle v_k|$ is diagonalized. Because orthogonal projectors satisfy $P_k^m = P_k$ and $P_j P_k = 0$ ($j \\neq k$), evaluating any analytic function $f(H)$ simply evaluates $f$ on each real eigenvalue:\n\n"
                            "$$U(t) = e^{-iHt} = \\sum_k e^{-i\\lambda_k t} |v_k\\rangle\\langle v_k|$$\n\n"
                            "For any involutory generator $G$ satisfying $G^2 = I$ (such as Pauli $X, Y, Z$ or multi-qubit Pauli strings like $Z \\otimes Z$), even powers collapse to $I$ and odd powers collapse to $G$, yielding the exact rotation identity behind Trotterization and pulse synthesis:\n\n"
                            "$$e^{-i\\theta G} = \\cos(\\theta) I - i\\sin(\\theta) G$$\n\n"
                            "This is precisely why $R_x(\\theta) = e^{-i(\\theta/2)X}$, $R_y(\\theta) = e^{-i(\\theta/2)Y}$, and $R_z(\\theta) = e^{-i(\\theta/2)Z}$ are the universal single-qubit parametric rotations.\n\n"
                            "**Beware non-commutativity ($[A, B] \\neq 0$):** for ordinary scalars $e^{a+b} = e^a e^b$ always holds, whereas for matrices this identity is **false in general** whenever the commutator $[A, B] = AB - BA$ is nonzero. Since $XZ = -ZX$, we have $e^{-i(X+Z)t} \\neq e^{-iXt}e^{-iZt}$: the Baker-Campbell-Hausdorff expansion adds commutators starting at $O(t^2[X, Z])$. That is exactly why quantum chemistry simulation uses Trotter-Suzuki slicing $dt = t/r$ to keep non-commuting error bounded by $O(t^2/r)$. "
                            "Likewise, spectral functional calculus yields gate roots such as $\\sqrt{X} = \\exp\\!\\left(-i\\frac{\\pi}{4}(X - I)\\right)$ (the native `sx` pulse on superconducting chips) and polynomial matrix functions in QSVT."
                        ),
                    ),
                    equations=[
                        r"U(t) = e^{-iHt} = \sum_k e^{-i\lambda_k t} |v_k\rangle\langle v_k| \qquad (\hbar = 1)",
                        r"G^2 = I \implies e^{-i\theta G} = \cos(\theta) I - i\sin(\theta) G",
                    ],
                    code_example=(
                        "import numpy as np\n"
                        "from scipy.linalg import expm\n\n"
                        "Y = np.array([[0, -1j], [1j, 0]], dtype=complex)\n"
                        "evals, evecs = np.linalg.eigh(Y)\n"
                        "print('Pauli-Y eigenvalues (real):', np.round(evals, 5))\n\n"
                        "theta = np.pi / 3\n"
                        "U_expm = expm(-1j * (theta / 2.0) * Y)\n"
                        "U_spec = sum(np.exp(-1j * (theta / 2.0) * evals[k]) * np.outer(evecs[:, k], evecs[:, k].conj()) for k in range(2))\n"
                        "U_euler = np.cos(theta / 2.0) * np.eye(2) - 1j * np.sin(theta / 2.0) * Y\n"
                        "print('Spectral == expm?:', np.allclose(U_spec, U_expm), '| Euler == expm?:', np.allclose(U_euler, U_expm))\n"
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto de Cátedra · Diagonalización de Pauli-Y y Síntesis Exacta de R_y(θ)",
                            en="Worked University Example · Diagonalizing Pauli-Y & Exact Synthesis of R_y(θ)",
                        ),
                        problem=BiText(
                            es="Sea $Y = \\begin{pmatrix} 0 & -i \\\\ i & 0 \\end{pmatrix}$. (a) Halla sus autovalores y autoestados ortonormales $|\\pm i\\rangle$; (b) verifica su reconstrucción espectral; y (c) deriva la matriz explícita de la compuerta $R_y(\\theta) = \\exp\\!\\left(-i\\frac{\\theta}{2}Y\\right)$.",
                            en="Let $Y = \\begin{pmatrix} 0 & -i \\\\ i & 0 \\end{pmatrix}$. (a) Find its eigenvalues and orthonormal eigenstates $|\\pm i\\rangle$; (b) verify its spectral reconstruction; and (c) derive the explicit matrix of $R_y(\\theta) = \\exp\\!\\left(-i\\frac{\\theta}{2}Y\\right)$.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Polinomio característico de Y", en="Step 1 · Characteristic polynomial of Y"),
                                explanation=BiText(
                                    es="Planteamos det(Y − λI) = 0 para obtener los autovalores reales garantizados por Y = Y†.",
                                    en="Solve det(Y − λI) = 0 to find the real eigenvalues guaranteed by Y = Y†.",
                                ),
                                equation=r"\det\begin{pmatrix}-\lambda & -i \\ i & -\lambda\end{pmatrix} = \lambda^2 - (-i)(i) = \lambda^2 - 1 = 0 \implies \lambda_+ = +1,\; \lambda_- = -1",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Autoestados ortonormales |+i⟩ y |−i⟩", en="Step 2 · Orthonormal eigenstates |+i⟩ and |−i⟩"),
                                explanation=BiText(
                                    es="Sustituimos λ = +1 en (Y − I)|v⟩ = 0: −α − iβ = 0 ⇒ β = iα. Normalizando con |α|² + |β|² = 1 obtenemos |+i⟩, y análogamente |−i⟩ para λ = −1.",
                                    en="Insert λ = +1 into (Y − I)|v⟩ = 0: −α − iβ = 0 ⇒ β = iα. Normalizing |α|² + |β|² = 1 gives |+i⟩, and similarly |−i⟩ for λ = −1.",
                                ),
                                equation=r"|+i\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ i \end{pmatrix}, \qquad |-i\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -i \end{pmatrix}, \qquad \langle +i | -i \rangle = \frac{1 + (-i)(-i)}{2} = 0",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Proyectores espectrales P_+ y P_-", en="Step 3 · Spectral projectors P_+ and P_-"),
                                explanation=BiText(
                                    es="Construimos P_+ = |+i⟩⟨+i| y P_- = |−i⟩⟨−i| y comprobamos que (+1)P_+ + (−1)P_- reconstruye exactamente Y.",
                                    en="Form P_+ = |+i⟩⟨+i| and P_- = |−i⟩⟨−i| and confirm (+1)P_+ + (−1)P_- reconstructs Y identically.",
                                ),
                                equation=r"P_+ = \frac{1}{2}\begin{pmatrix} 1 & -i \\ i & 1 \end{pmatrix}, \quad P_- = \frac{1}{2}\begin{pmatrix} 1 & i \\ -i & 1 \end{pmatrix} \implies P_+ - P_- = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} = Y",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Exponenciación espectral hacia R_y(θ)", en="Step 4 · Spectral exponentiation to R_y(θ)"),
                                explanation=BiText(
                                    es="Aplicamos exp(−i θ λ / 2) a cada proyector: e^{-iθ/2} P_+ + e^{+iθ/2} P_-. Agrupando partes reales e imaginarias surge R_y(θ) con entradas puramente reales.",
                                    en="Apply exp(−i θ λ / 2) to each projector: e^{-iθ/2} P_+ + e^{+iθ/2} P_-. Grouping cosine and sine terms produces purely real R_y(θ).",
                                ),
                                equation=r"R_y(\theta) = e^{-i\frac{\theta}{2}}P_+ + e^{+i\frac{\theta}{2}}P_- = \cos\!\left(\frac{\theta}{2}\right)I - i\sin\!\left(\frac{\theta}{2}\right)Y = \begin{pmatrix}\cos(\theta/2) & -\sin(\theta/2) \\ \sin(\theta/2) & \cos(\theta/2)\end{pmatrix}",
                            ),
                        ],
                        result=BiText(
                            es="La matriz exponencial $e^{-i(\\theta/2)Y}$ es puramente real porque el factor $-i$ se multiplica por las entradas imaginarias $\\mp i$ de Pauli-$Y$.",
                            en="The matrix exponential $e^{-i(\\theta/2)Y}$ is purely real because the prefactor $-i$ multiplies the imaginary entries $\\mp i$ of Pauli-$Y$.",
                        ),
                        verification_code=(
                            "import numpy as np\n"
                            "from scipy.linalg import expm\n\n"
                            "Y = np.array([[0.0, -1j], [1j, 0.0]], dtype=complex)\n"
                            "plus_i = np.array([1.0, 1j], dtype=complex) / np.sqrt(2.0)\n"
                            "minus_i = np.array([1.0, -1j], dtype=complex) / np.sqrt(2.0)\n"
                            "P_plus = np.outer(plus_i, plus_i.conj())\n"
                            "P_minus = np.outer(minus_i, minus_i.conj())\n"
                            "assert np.allclose(P_plus - P_minus, Y)\n\n"
                            "theta = 1.1\n"
                            "ry_spec = np.exp(-0.5j * theta) * P_plus + np.exp(0.5j * theta) * P_minus\n"
                            "ry_exact = expm(-0.5j * theta * Y)\n"
                            "ry_mat = np.array([[np.cos(theta / 2), -np.sin(theta / 2)], [np.sin(theta / 2), np.cos(theta / 2)]], dtype=complex)\n"
                            "print('All three representations agree:', np.allclose(ry_spec, ry_exact) and np.allclose(ry_exact, ry_mat))\n"
                            "print('Real Ry(1.1) matrix:\\n', np.round(ry_exact.real, 5))\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Taxonomía Crítica y Errores Clásicos: Unitarias vs. Hermíticas vs. Proyectores",
                        en="4. Critical Taxonomy & Common Pitfalls: Unitaries vs. Hermitians vs. Projectors",
                    ),
                    body=BiText(
                        es=(
                            "Una de las confusiones más frecuentes al pasar de física introductoria a algoritmos cuánticos consiste en asumir que \"matriz unitaria\" y \"matriz hermítica\" son sinónimos. En realidad forman **dos conjuntos distintos cuya intersección son las involuciones unitarias** ($M^2 = I$):\n\n"
                            "* **Ambas a la vez (Unitarias y Hermíticas)**: las compuertas $X, Y, Z, H$ y $\\text{CNOT}$ cumplen $M^\\dagger = M$ y $M^\\dagger M = I$, por lo que $M^2 = I$. Pueden actuar tanto como compuertas reversibles como observables físicos (por eso medimos directamente los operadores de Pauli en VQE).\n"
                            "* **Unitarias NO Hermíticas**: la gran mayoría de las compuertas cuánticas son unitarias pero *no* hermíticas. Por ejemplo, $S = \\operatorname{diag}(1, i)$, $T = \\operatorname{diag}(1, e^{i\\pi/4})$ y $R_z(\\pi/3)$ tienen autovalores complejos no reales ($S^\\dagger \\neq S$). Si intentaras definir \"$S$ como observable\", sus autovalores $\\{1, i\\}$ no corresponderían a lecturas reales de laboratorio. Además, su inversa es $S^\\dagger$, no $S$ ($S^2 = Z \\neq I$).\n"
                            "* **Hermíticas NO Unitarias**: los proyectores $P_0 = |0\\rangle\\langle 0|$, el operador número $\\hat{n} = \\operatorname{diag}(0, 1, 2)$ o casi cualquier Hamiltoniano molecular $H_{\\text{mol}}$ son hermíticos ($A^\\dagger = A$) pero **no unitarios**. Un proyector tiene $\\det(P_0) = 0$ y aniquila $|1\\rangle$: destruye información y no puede aplicarse como puerta reversible de un circuito.\n\n"
                            "Por último, recuerda cómo el Teorema Espectral simplifica el **cambio de base**: si $U$ mapea la base computacional $Z$ hacia la base propia de un observable $A$ (por ejemplo $H$ mapea $|0\\rangle \\to |+\\rangle$ y $|1\\rangle \\to |-\\rangle$), entonces $H Z H^\\dagger = X$. Medir un observable cualquiera $A$ en un chip que solo mide en base $Z$ se reduce siempre a aplicar la unitaria $U^\\dagger$ seguida de una medición estándar en $Z$.\n\n"
                            "**Diagonalización simultánea y Conmutatividad (`[A, B] = 0`):** dos operadores hermíticos $A$ y $B$ comparten una base completa de autovectores simultáneos **si y solo si conmutan** ($AB = BA$). En términos experimentales, esto significa que puedes medir $A$ y $B$ conjuntamente sin que la medición de $A$ perturbe el resultado de $B$ (como ocurre con todos los estabilizadores $S_i$ de un código cuántico, o con los términos de Pauli que conmutan qubit a qubit al agrupar mediciones en VQE para reducir drásticamente el número de *shots*). Por el contrario, como $[X, Z] = 2iY \\neq 0$, ningún estado cuántico puede ser simultáneamente autoestado definido de $X$ y de $Z$: si conoces con certeza el bit en $Z$, el resultado en $X$ es irreducibilmente aleatorio 50/50."
                        ),
                        en=(
                            "One of the most common pitfalls when moving from introductory quantum mechanics to quantum algorithms is treating \"unitary\" and \"Hermitian\" as synonyms. In reality they are **two distinct matrix classes whose intersection consists of unitary involutions** ($M^2 = I$):\n\n"
                            "* **Both Unitary and Hermitian**: $X, Y, Z, H$, and $\\text{CNOT}$ satisfy both $M^\\dagger = M$ and $M^\\dagger M = I$, so $M^2 = I$. They can serve both as self-inverse reversible gates and as physical observables (which is why VQE decomposes molecular Hamiltonians into Pauli strings).\n"
                            "* **Unitary, NOT Hermitian**: most quantum gates are unitary yet *not* Hermitian. For example, $S = \\operatorname{diag}(1, i)$, $T = \\operatorname{diag}(1, e^{i\\pi/4})$, and $R_z(\\pi/3)$ possess non-real complex eigenvalues ($S^\\dagger \\neq S$). You cannot measure $S$ directly as a real observable, and its inverse is $S^\\dagger$, not $S$ ($S^2 = Z \\neq I$).\n"
                            "* **Hermitian, NOT Unitary**: measurement projectors $P_0 = |0\\rangle\\langle 0|$, number operators, and almost all molecular Hamiltonians $H_{\\text{mol}}$ are Hermitian ($A^\\dagger = A$) yet **non-unitary**. Projectors satisfy $\\det(P_0) = 0$ and annihilate $|1\\rangle$, making them irreversible collapses rather than coherent gates.\n\n"
                            "Finally, note how the Spectral Theorem unifies **basis transformations**: if a unitary $U$ maps the computational $Z$-basis to the eigenbasis of observable $A$ (e.g., Hadamard maps $|0\\rangle \\to |+\\rangle$ and $|1\\rangle \\to |-\\rangle$), then $H Z H^\\dagger = X$. Measuring any rotated observable $A = U \\Lambda U^\\dagger$ on hardware that only natively reads out $Z$ simply requires applying $U^\\dagger$ right before standard $Z$-measurement.\n\n"
                            "**Simultaneous diagonalization and commutativity (`[A, B] = 0`):** two Hermitian operators $A$ and $B$ share a complete orthonormal eigenbasis **if and only if they commute** ($AB = BA$). Physically, commuting observables can be measured simultaneously without mutual disturbance, which allows VQE compilers to group commuting Pauli terms into fewer measurement circuits and allows QEC stabilizer checks to extract syndromes cleanly. Conversely, because $[X, Z] = 2iY \\neq 0$, no quantum state can hold sharp values for both $X$ and $Z$ at once: certainty in $Z$ enforces 50/50 randomness in $X$."
                        ),
                    ),
                    equations=[
                        r"S = \begin{pmatrix}1 & 0 \\ 0 & i\end{pmatrix} \implies S^\dagger S = I \text{ (Unitaria)}, \quad S^\dagger \neq S \text{ (No Hermítica)}",
                        r"P_0 = |0\rangle\langle 0| = \begin{pmatrix}1 & 0 \\ 0 & 0\end{pmatrix} \implies P_0^\dagger = P_0 \text{ (Hermítica)}, \quad \det(P_0) = 0 \text{ (No Unitaria)}",
                        r"H Z H^\dagger = X \implies \langle \psi | X | \psi \rangle = \langle H\psi | Z | H\psi \rangle",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-eigen-exp",
                        prompt=BiText(
                            es="Si H = ∑ λ_k |v_k⟩⟨v_k| es hermítico, ¿cuáles son los autovalores de U(t) = e^{-iHt}?",
                            en="If H = ∑ λ_k |v_k⟩⟨v_k| is Hermitian, what are the eigenvalues of U(t) = e^{-iHt}?",
                        ),
                        options=[
                            BiText(
                                es="e^{-i λ_k t} (fases unitarias puras en |z|=1)",
                                en="e^{-i λ_k t} (unit-modulus complex phases)",
                            ),
                            BiText(
                                es="−i λ_k t (imaginarios puros proporcionales al tiempo)",
                                en="−i λ_k t (purely imaginary linear time scalings)",
                            ),
                            BiText(
                                es="1 / (λ_k t) (inversos multiplicativos escalados en t)",
                                en="1 / (λ_k t) (time-rescaled reciprocal eigenvalues)",
                            ),
                        ],
                        correct_index=0,
                        explanation=BiText(
                            es="Toda función analítica f(H) actúa directamente sobre los autovalores manteniendo los mismos autovectores: U(t)|v_k⟩ = e^{-iλ_k t}|v_k⟩.",
                            en="Functional calculus applies e^{-i·t} directly to each real eigenvalue λ_k while preserving eigenstates |v_k⟩.",
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="linear_algebra",
                preset_id="hadamard_plus_one",
                title=BiText(
                    es="Laboratorio Empírico de Unitariedad, Hermiticidad y Espectro",
                    en="Empirical Unitary, Hermitian & Spectral Analyzer",
                ),
                instructions=BiText(
                    es="Edita la matriz 2×2 en el laboratorio para construir una puerta cuántica válida (Unitaria = Sí) que NO sea hermítica (Hermítica = No), como S = diag(1, i) o Rz(π/4).",
                    en="Edit the 2×2 matrix in the lab to construct a valid quantum gate (Unitary = Yes) that is NOT Hermitian (Hermitian = No), such as S = diag(1, i) or Rz(π/4).",
                ),
                missions=[
                    LabMission(
                        id="mis-op-unitary-non-herm",
                        title=BiText(
                            es="Misión · Construye una compuerta unitaria NO hermítica",
                            en="Mission · Construct a Non-Hermitian Unitary Gate",
                        ),
                        poe_predict_prompt=BiText(
                            es="Si configuras la matriz diagonal S = [[1, 0], [0, i]] en el laboratorio, ¿qué informará el analizador sobre `(is_unitary, is_hermitian)` y sus autovalores?",
                            en="If you enter the diagonal gate S = [[1, 0], [0, i]] into the lab, what will the analyzer report for `(is_unitary, is_hermitian)` and its eigenvalues?",
                        ),
                        poe_predict_options=[
                            BiText(es="(True, True) con autovalores reales +1 y −1", en="(True, True) with real eigenvalues +1 and −1"),
                            BiText(es="(True, False) con autovalores +1 e +i sobre el círculo unitario", en="(True, False) with eigenvalues +1 and +i on the unit circle"),
                            BiText(es="(False, True) porque las entradas imaginarias rompen la conservación de norma", en="(False, True) because imaginary entries break norm preservation"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Introduce S = [[1+0i, 0], [0, 0+1i]] (u otra matriz unitaria no hermítica) en la matriz del laboratorio y pulsa 'Analizar Vectores y Operador'. El verificador se completará automáticamente al detectar Unitaria=Sí y Hermítica=No.",
                            en="Enter S = [[1+0i, 0], [0, 0+1i]] (or another non-Hermitian unitary) in the matrix grid and click 'Analyze Vectors & Operator'. The mission auto-verifies when Unitary=Yes and Hermitian=No.",
                        ),
                        verify_kind="linalg_check",
                        verify_params={"require_unitary": True, "require_non_hermitian": True},
                        explain_prompt=BiText(
                            es="¡Comprobado empíricamente! Las compuertas cuánticas generales (S, T, Rz) cumplen U†U = I sin ser iguales a su adjunto U†, generando autovalores complejos e^{iθ} sobre el círculo unitario.",
                            en="Empirically verified! General quantum gates (S, T, Rz) obey U†U = I without equaling U†, placing eigenvalues e^{iθ} on the unit circle.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-unitary-preserve",
                    prompt=BiText(
                        es="¿Qué propiedad garantiza que una compuerta cuántica conserve el 100% de la probabilidad total?",
                        en="Which property guarantees that a quantum gate preserves 100% total probability?",
                    ),
                    options=[
                        BiText(es="Simetría real (Mᵀ = M)", en="Real symmetry (Mᵀ = M)"),
                        BiText(es="Traza nula (Tr(M) = 0)", en="Zero trace (Tr(M) = 0)"),
                        BiText(es="Unitariedad (U†U = I)", en="Unitarity (U†U = I)"),
                        BiText(es="Determinante cero (det = 0)", en="Zero determinant (det = 0)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Si U†U = I, entonces ||U|ψ⟩||² = ⟨ψ|U†U|ψ⟩ = ⟨ψ|ψ⟩ = 1 para todo estado |ψ⟩.",
                        en="When U†U = I, ||U|ψ⟩||² = ⟨ψ|U†U|ψ⟩ = ⟨ψ|ψ⟩ = 1 for every state |ψ⟩.",
                    ),
                ),
                QuizQuestion(
                    id="q2-hermitian-evals",
                    prompt=BiText(
                        es="Los autovalores de la matriz Pauli-Y = [[0, -i], [i, 0]] son:",
                        en="The eigenvalues of the Pauli-Y matrix [[0, -i], [i, 0]] are:",
                    ),
                    options=[
                        BiText(es="+1 y −1", en="+1 and −1"),
                        BiText(es="+i y −i", en="+i and −i"),
                        BiText(es="0 y +2", en="0 and +2"),
                        BiText(es="+1 y 0", en="+1 and 0"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Pauli-Y es tanto hermítica como unitaria; por ser hermítica sus autovalores deben ser reales, y λ² − 1 = 0 da ±1.",
                        en="Pauli-Y is both Hermitian and unitary; its characteristic polynomial λ² − 1 = 0 yields real eigenvalues ±1.",
                    ),
                ),
                QuizQuestion(
                    id="q3-s-not-herm",
                    prompt=BiText(
                        es="La puerta de fase S = diag(1, i) cumple S†S = I, pero ¿es hermítica?",
                        en="Phase gate S = diag(1, i) satisfies S†S = I, yet is it Hermitian?",
                    ),
                    options=[
                        BiText(es="Sí, porque toda compuerta unitaria es un observable físico", en="Yes, because every unitary gate is a physical observable"),
                        BiText(es="Sí, porque toda matriz diagonal coincide con su transpuesta", en="Yes, because every diagonal matrix equals its transpose"),
                        BiText(es="No, solo deja de serlo si se aplica sobre el estado |0⟩", en="No, it only fails Hermiticity when applied to state |0⟩"),
                        BiText(es="No, porque S† = diag(1, −i) ≠ S al tener autovalor complejo i", en="No, because S† = diag(1, −i) ≠ S with complex eigenvalue i"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Una matriz diagonal es hermítica solo si todos sus elementos diagonales son reales; i* = −i ≠ i.",
                        en="Diagonal matrices are Hermitian only when all diagonal entries are real; here i* = −i ≠ i.",
                    ),
                    misconception_tag="unitary-vs-hermitian",
                    tier2_prompt=BiText(
                        es="Nivel 2 · ¿Cuál es la diferencia operativa entre un operador unitario y un operador hermítico en computación cuántica?",
                        en="Tier 2 · What is the operational distinction between a unitary operator and a Hermitian operator in quantum computing?",
                    ),
                    tier2_options=[
                        BiText(es="Unitario describe evolución reversible (|λ|=1); hermítico describe observables medibles (λ ∈ ℝ)", en="Unitary describes reversible evolution (|λ|=1); Hermitian describes observables (λ ∈ ℝ)"),
                        BiText(es="Unitario solo sirve para 1 qubit; hermítico solo aparece en sistemas de 2 o más qubits", en="Unitary applies only to 1 qubit; Hermitian applies only to 2 or more qubits"),
                        BiText(es="Ambos términos son sinónimos exactos salvo por un factor global constante de √2", en="Both terms are exact synonyms differing only by an overall constant factor of √2"),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Puertas = unitarias (conservan norma); observables/Hamiltonianos = hermíticos (resultados de medición reales). Solo algunas matrices especiales como X, Y, Z, H son ambas.",
                        en="Gates = unitary (norm-preserving); observables/Hamiltonians = Hermitian (real measurement outcomes). Special involutions like X, Y, Z, H happen to be both.",
                    ),
                ),
                QuizQuestion(
                    id="q4-unitary-inverse",
                    prompt=BiText(
                        es="Si aplicamos una puerta unitaria U y queremos deshacer exactamente su efecto, ¿qué operador aplicamos?",
                        en="If we apply a unitary gate U and want to undo it exactly, which operator must we apply next?",
                    ),
                    options=[
                        BiText(es="−U (negativo de la matriz)", en="−U (negated matrix)"),
                        BiText(es="U† (su transpuesta conjugada)", en="U† (its conjugate transpose)"),
                        BiText(es="U² (elevar la puerta al cuadrado)", en="U² (squaring the gate)"),
                        BiText(es="Tr(U) · I (escalar por la traza)", en="Tr(U) · I (scaling by trace)"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Por definición de unitariedad, U†U = I, luego U⁻¹ = U†.",
                        en="By definition of unitarity, U†U = I, so U⁻¹ = U†.",
                    ),
                ),
                QuizQuestion(
                    id="q5-projector-nonunitary",
                    prompt=BiText(
                        es="El proyector P₀ = |0⟩⟨0| = [[1, 0], [0, 0]] es hermítico: ¿por qué NO puede ser una puerta unitaria?",
                        en="Projector P₀ = |0⟩⟨0| = [[1, 0], [0, 0]] is Hermitian: why can it NOT be a unitary gate?",
                    ),
                    options=[
                        BiText(es="Porque sus autovalores son imaginarios puros ±i fuera de la recta real", en="Because its eigenvalues are pure imaginary ±i off the real axis"),
                        BiText(es="Porque P₀† no coincide con P₀ al tomar su transpuesta conjugada", en="Because P₀† fails to match P₀ under conjugate transposition"),
                        BiText(es="Porque es singular (det=0) y aniquila |1⟩ sin conservar la norma", en="Because it is singular (det=0) and annihilates |1⟩ without preserving norm"),
                        BiText(es="Porque solo las matrices con traza cero pueden invertirse en ℂ²", en="Because only traceless operators are invertible over ℂ²"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Un proyector representa colapso irreversible de medición: P₀|1⟩ = 0 y P₀†P₀ = P₀ ≠ I.",
                        en="Projectors model irreversible measurement collapse: P₀|1⟩ = 0 and P₀†P₀ = P₀ ≠ I.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si aplicas P₀² sobre cualquier estado |ψ⟩, ¿qué obtienes en comparación con P₀|ψ⟩?",
                        en="Tier 2 · If you apply P₀² to any state |ψ⟩, how does it compare with P₀|ψ⟩?",
                    ),
                    tier2_options=[
                        BiText(es="Devuelve el estado original |ψ⟩ intacto porque todo proyector es su propia inversa", en="It returns |ψ⟩ intact because every projector is self-inverse"),
                        BiText(es="Devuelve exactamente P₀|ψ⟩ porque los proyectores son idempotentes (P₀² = P₀)", en="It yields P₀|ψ⟩ identically because projectors are idempotent (P₀² = P₀)"),
                        BiText(es="Aniquila todo el vector incluso si |ψ⟩ = |0⟩", en="It annihilates the entire vector even when |ψ⟩ = |0⟩"),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Un proyector ortogonal cumple P² = P (idempotente), a diferencia de una involución unitaria que cumple M² = I.",
                        en="An orthogonal projector satisfies P² = P (idempotent), unlike a unitary involution satisfying M² = I.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-op-prob-minus",
                    prompt=BiText(
                        es="Un observable hermítico $A$ tiene autoestados ortonormales $|v_+\\rangle, |v_-\\rangle$ con autovalores $+\\lambda$ y $-\\lambda$. Preparas el estado sin normalizar $|\\tilde{{\\psi}}\\rangle = {a}|v_+\\rangle + {b}i|v_-\\rangle$. Calcula la probabilidad exacta $P(-\\lambda)$ de medir el autovalor $-\\lambda$.",
                        en="A Hermitian observable $A$ has orthonormal eigenstates $|v_+\\rangle, |v_-\\rangle$ with eigenvalues $+\\lambda$ and $-\\lambda$. You prepare the unnormalized state $|\\tilde{{\\psi}}\\rangle = {a}|v_+\\rangle + {b}i|v_-\\rangle$. Compute the exact probability $P(-\\lambda)$ of measuring eigenvalue $-\\lambda$.",
                    ),
                    unit="",
                    numeric_answer=0.64,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$P(-\\lambda) = |{b}i|^2 / (|{a}|^2 + |{b}i|^2)$",
                        en="$P(-\\lambda) = |{b}i|^2 / (|{a}|^2 + |{b}i|^2)$",
                    ),
                    explanation=BiText(
                        es="Normalizando $|\\tilde{{\\psi}}\\rangle$ por $\\sqrt{{a^2 + b^2}}$, el coeficiente sobre $|v_-\\rangle$ tiene módulo cuadrado $b^2 / (a^2 + b^2)$.",
                        en="Normalizing $|\\tilde{{\\psi}}\\rangle$ by $\\sqrt{{a^2 + b^2}}$ yields $P(-\\lambda) = b^2 / (a^2 + b^2)$.",
                    ),
                    variants=[
                        NumericVariant(params={"a": 3, "b": 4}, numeric_answer=0.64),
                        NumericVariant(params={"a": 2, "b": 1}, numeric_answer=0.20),
                        NumericVariant(params={"a": 5, "b": 12}, numeric_answer=144.0 / 169.0),
                    ],
                ),
                NumericQuestion(
                    id="num-op-expectation",
                    prompt=BiText(
                        es="Un observable tiene descomposición espectral $A = {l0}|v_0\\rangle\\langle v_0| + ({l1})|v_1\\rangle\\langle v_1|$. Si el qubit se encuentra en $|\\psi\\rangle = \\sqrt{{{p0}}}|v_0\\rangle + e^{{i\\pi/3}}\\sqrt{{1 - {p0}}}|v_1\\rangle$, calcula el valor esperado $\\langle \\psi | A | \\psi \\rangle$.",
                        en="An observable has spectral decomposition $A = {l0}|v_0\\rangle\\langle v_0| + ({l1})|v_1\\rangle\\langle v_1|$. Given $|\\psi\\rangle = \\sqrt{{{p0}}}|v_0\\rangle + e^{{i\\pi/3}}\\sqrt{{1 - {p0}}}|v_1\\rangle$, compute the expectation value $\\langle \\psi | A | \\psi \\rangle$.",
                    ),
                    unit="",
                    numeric_answer=1.25,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$\\langle A \\rangle = \\lambda_0 p_0 + \\lambda_1 (1 - p_0)$ (la fase relativa $e^{{i\\pi/3}}$ no afecta $|c_1|^2$).",
                        en="$\\langle A \\rangle = \\lambda_0 p_0 + \\lambda_1 (1 - p_0)$ (the relative phase $e^{{i\\pi/3}}$ cancels in $|c_1|^2$).",
                    ),
                    explanation=BiText(
                        es="Por la regla de Born, $p_0 = |\\sqrt{{p_0}}|^2$ y $p_1 = 1 - p_0$, por lo que $\\langle A \\rangle = \\lambda_0 p_0 + \\lambda_1 (1 - p_0)$.",
                        en="By Born's rule, $p_0 = |\\sqrt{{p_0}}|^2$ and $p_1 = 1 - p_0$, yielding $\\langle A \\rangle = \\lambda_0 p_0 + \\lambda_1 (1 - p_0)$.",
                    ),
                    variants=[
                        NumericVariant(params={"l0": 2.0, "l1": -1.0, "p0": 0.75}, numeric_answer=1.25),
                        NumericVariant(params={"l0": 3.0, "l1": -3.0, "p0": 0.60}, numeric_answer=0.60),
                        NumericVariant(params={"l0": 5.0, "l1": 1.0, "p0": 0.25}, numeric_answer=2.00),
                    ],
                ),
                NumericQuestion(
                    id="num-op-phase-evolution",
                    prompt=BiText(
                        es="Un qubit evoluciona bajo $U(t) = \\exp(-i H t)$ con $H = \\frac{{\\omega}}{{2}}(I - Z) = \\operatorname{{diag}}(0, \\omega)$ partiendo de $|+\\rangle$. Cuando $\\omega t = \\pi / {k}$, ¿cuál es la probabilidad $P(|-\\rangle) = \\sin^2(\\omega t / 2)$ de medir el estado ortogonal $|-\\rangle$?",
                        en="A qubit starting in $|+\\rangle$ evolves under $U(t) = \\exp(-i H t)$ with $H = \\frac{{\\omega}}{{2}}(I - Z) = \\operatorname{{diag}}(0, \\omega)$. At $\\omega t = \\pi / {k}$, what is the probability $P(|-\\rangle) = \\sin^2(\\omega t / 2)$ of measuring the orthogonal state $|-\\rangle$?",
                    ),
                    unit="",
                    numeric_answer=0.25,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="Evalúa $\\sin^2(\\pi / (2 \\cdot {k}))$.",
                        en="Evaluate $\\sin^2(\\pi / (2 \\cdot {k}))$.",
                    ),
                    explanation=BiText(
                        es="$U(t)|+\\rangle = \\frac{{1}}{{\\sqrt{{2}}}}(|0\\rangle + e^{{-i\\omega t}}|1\\rangle)$ tiene solapamiento $|\\langle - | U(t) | + \\rangle|^2 = \\frac{{1}}{{4}}|1 - e^{{-i\\omega t}}|^2 = \\sin^2(\\omega t / 2)$.",
                        en="$U(t)|+\\rangle = \\frac{{1}}{{\\sqrt{{2}}}}(|0\\rangle + e^{{-i\\omega t}}|1\\rangle)$ gives $|\\langle - | U(t) | + \\rangle|^2 = \\sin^2(\\omega t / 2)$.",
                    ),
                    variants=[
                        NumericVariant(params={"k": 3}, numeric_answer=0.25),
                        NumericVariant(params={"k": 2}, numeric_answer=0.50),
                        NumericVariant(params={"k": 1}, numeric_answer=1.00),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Linear Algebra Done Right: Spectral Theorem",
                    authors_or_org="Sheldon Axler",
                    year=2024,
                    url="https://linear.axler.net/",
                ),
                Reference(
                    title="Quantum Computation and Quantum Information (Ch. 2.1: Linear Operators)",
                    authors_or_org="M. A. Nielsen & I. L. Chuang",
                    year=2010,
                    url="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE",
                ),
            ],
            tags=["unitary", "hermitian", "eigenvalues", "spectral-theorem"],
        ),
        Lesson(
            id="math-tensor-products",
            track_id="core-math",
            order=4,
            title=BiText(
                es="Producto Tensorial (⊗), Escalado 2^n, Separabilidad y Descomposición de Schmidt",
                en="Tensor Products (⊗), 2^n Scaling, Separability & Schmidt Decomposition",
            ),
            summary=BiText(
                es="Capítulo completo de cátedra: estructura tensorial (ℂ²)⊗ⁿ, indexación binaria y matrices bloque de Kronecker, ley del producto mixto, determinante de separabilidad y valores singulares SVD/Schmidt.",
                en="Full university chapter: (ℂ²)⊗ⁿ tensor structure, binary indexing and Kronecker block matrices, mixed-product law, separability determinant, and SVD/Schmidt decomposition.",
            ),
            difficulty="beginner",
            estimated_minutes=55,
            prerequisites=["math-operators-eigen"],
            learning_objectives=[
                BiText(
                    es="Construir espacios compuestos (ℂ²)⊗ⁿ mediante productos de Kronecker de vectores y operadores, aplicando la ley del producto mixto (A⊗B)(C⊗D) = (AC)⊗(BD), la traza y los autovalores.",
                    en="Construct composite spaces (ℂ²)⊗ⁿ via Kronecker products of states and operators, applying the mixed-product law (A⊗B)(C⊗D) = (AC)⊗(BD), trace, and eigenvalue scaling.",
                ),
                BiText(
                    es="Demostrar y aplicar el criterio algebraico de separabilidad c₀₀c₁₁ - c₀₁c₁₀ = 0 y la descomposición de Schmidt (SVD) para cuantificar el entrelazamiento bipartito.",
                    en="Prove and apply the algebraic separability criterion c₀₀c₁₁ - c₀₁c₁₀ = 0 and SVD/Schmidt decomposition to quantify bipartite entanglement.",
                ),
                BiText(
                    es="Evitar errores clásicos multiqubit: escalado aditivo frente a 2ⁿ, orden de bits little-endian vs. big-endian, esferas de Bloch independientes y mitos de comunicación instantánea.",
                    en="Avoid multi-qubit pitfalls: additive vs. 2ⁿ scaling, little-endian vs. big-endian bit ordering, independent Bloch spheres, and faster-than-light signaling myths.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Estructura Tensorial (ℂ²)⊗ⁿ, Indexación Binaria y Bloques de Kronecker",
                        en="1. Tensor Structure (ℂ²)⊗ⁿ, Binary Indexing & Kronecker Block Matrices",
                    ),
                    body=BiText(
                        es=(
                            "En computación clásica, unir $n$ bits requiere apenas $n$ variables binarias: cada bit vive en su propio registro y describir un estado determinista exige solo $n$ valores. "
                            "En mecánica cuántica, dos sistemas con espacios de Hilbert $\\mathcal{H}_A = \\mathbb{C}^{d_A}$ y $\\mathcal{H}_B = \\mathbb{C}^{d_B}$ se combinan mediante el **producto tensorial** $\\mathcal{H}_{AB} = \\mathcal{H}_A \\otimes \\mathcal{H}_B$, cuya dimensión es el **producto** $d_A \\cdot d_B$. "
                            "Si acoplamos $n$ qubits idénticos, el espacio resultante es $(\\mathbb{C}^2)^{\\otimes n} \\cong \\mathbb{C}^{2^n}$: cada qubit adicional **duplica** la dimensión del vector de estado.\n\n"
                            "La operación bilineal $|\\psi\\rangle \\otimes |\\phi\\rangle$ se calcula en coordenadas mediante el **producto de Kronecker**: cada entrada $\\psi_j$ del primer vector multiplica al vector columna $|\\phi\\rangle$ completo. "
                            "Así, para dos qubits con $|a\\rangle = (a_0, a_1)^T$ y $|b\\rangle = (b_0, b_1)^T$, el vector resultante en $\\mathbb{C}^4$ tiene componentes $(a_0 b_0, a_0 b_1, a_1 b_0, a_1 b_1)^T$, indexadas exactamente en orden lexicográfico binario $|00\\rangle, |01\\rangle, |10\\rangle, |11\\rangle$ (índices $0, 1, 2, 3$). "
                            "Observa que para un sistema general de $n$ qubits, el estado base $|b_{n-1} \\dots b_1 b_0\\rangle$ ocupa la posición entera $k = \\sum_{m=0}^{n-1} b_m 2^m$, donde la relación de linealidad en cada ranura permite distribuir superposiciones exactamente como un producto algebraico: $(\\alpha|0\\rangle + \\beta|1\\rangle) \\otimes (\\gamma|0\\rangle + \\delta|1\\rangle) = \\alpha\\gamma|00\\rangle + \\alpha\\delta|01\\rangle + \\beta\\gamma|10\\rangle + \\beta\\delta|11\\rangle$.\n\n"
                            "Esta estructura de bloques se extiende de inmediato a matrices. El producto de Kronecker $A \\otimes B$ de dos operadores $A \\in \\mathbb{C}^{d_A \\times d_A}$ y $B \\in \\mathbb{C}^{d_B \\times d_B}$ forma una matriz por bloques de tamaño $(d_A d_B) \\times (d_A d_B)$ cuyas entradas obedecen $(A \\otimes B)_{(i,j),(k,l)} = A_{ik} B_{jl}$: cada escalar $A_{ik}$ multiplica a una copia entera de la matriz $B$. "
                            "Además, el producto interno sobre $\\mathcal{H}_A \\otimes \\mathcal{H}_B$ hereda directamente el producto de los solapamientos individuales: $\\langle a_1 \\otimes b_1 | a_2 \\otimes b_2 \\rangle = \\langle a_1 | a_2 \\rangle \\langle b_1 | b_2 \\rangle$, lo que garantiza que si $\\{|i\\rangle_A\\}$ y $\\{|j\\rangle_B\\}$ son bases ortonormales de sus respectivos subsistemas, entonces $\\{|i\\rangle_A \\otimes |j\\rangle_B\\}$ forma automáticamente una base ortonormal completa del espacio compuesto. "
                            "Este crecimiento exponencial $2^n$ explica el muro de memoria de los simuladores clásicos de vector de estado: en precisión compleja doble (`complex128`, $16$ bytes por amplitud), $20$ qubits ocupan $16\\text{ MiB}$, $30$ qubits exigen $16\\text{ GiB}$, $40$ qubits superan $16\\text{ TiB}$ y $50$ qubits demandan $2^{50} \\times 16\\text{ B} = 16\\text{ PiB}$ de memoria RAM, superando la capacidad principal de la mayoría de supercomputadores. Por contraste, los circuitos de puerta única o los estados producto ocupan únicamente $2n$ amplitudes complejas ($n$ kets locales de tamaño $2$), de modo que la explosión exponencial emerge únicamente cuando la interferencia y el entrelazamiento pueblan todo el espacio tensorial."
                        ),
                        en=(
                            "In classical computing, joining $n$ bits requires just $n$ binary variables because each bit lives independently and describing a deterministic configuration takes $n$ values. "
                            "In quantum mechanics, two systems with Hilbert spaces $\\mathcal{H}_A = \\mathbb{C}^{d_A}$ and $\\mathcal{H}_B = \\mathbb{C}^{d_B}$ combine via the **tensor product** $\\mathcal{H}_{AB} = \\mathcal{H}_A \\otimes \\mathcal{H}_B$, whose dimension is the **product** $d_A \\cdot d_B$. "
                            "Coupling $n$ qubits builds $(\\mathbb{C}^2)^{\\otimes n} \\cong \\mathbb{C}^{2^n}$: every added qubit **doubles** the dimension of the statevector.\n\n"
                            "In coordinates, the bilinear tensor product $|\\psi\\rangle \\otimes |\\phi\\rangle$ is evaluated by the **Kronecker product**: each entry $\\psi_j$ of the left vector multiplies the entire right column $|\\phi\\rangle$. "
                            "Thus for two qubits $|a\\rangle = (a_0, a_1)^T$ and $|b\\rangle = (b_0, b_1)^T$, the composite vector in $\\mathbb{C}^4$ is $(a_0 b_0, a_0 b_1, a_1 b_0, a_1 b_1)^T$, ordered strictly in binary lexicographic order $|00\\rangle, |01\\rangle, |10\\rangle, |11\\rangle$ (indices $0, 1, 2, 3$). "
                            "More generally, an $n$-qubit computational basis vector $|b_{n-1} \\dots b_1 b_0\\rangle$ sits at integer index $k = \\sum_{m=0}^{n-1} b_m 2^m$, and bilinearity expands superpositions algebraically: $(\\alpha|0\\rangle + \\beta|1\\rangle) \\otimes (\\gamma|0\\rangle + \\delta|1\\rangle) = \\alpha\\gamma|00\\rangle + \\alpha\\delta|01\\rangle + \\beta\\gamma|10\\rangle + \\beta\\delta|11\\rangle$.\n\n"
                            "The exact same block construction governs operators. For $A \\in \\mathbb{C}^{d_A \\times d_A}$ and $B \\in \\mathbb{C}^{d_B \\times d_B}$, the Kronecker matrix $A \\otimes B$ has dimension $(d_A d_B) \\times (d_A d_B)$ with entries $(A \\otimes B)_{(i,j),(k,l)} = A_{ik} B_{jl}$: every scalar entry $A_{ik}$ scales a full copy of $B$. "
                            "Crucially, the inner product on $\\mathcal{H}_A \\otimes \\mathcal{H}_B$ factors multiplicatively as $\\langle a_1 \\otimes b_1 | a_2 \\otimes b_2 \\rangle = \\langle a_1 | a_2 \\rangle \\langle b_1 | b_2 \\rangle$, ensuring that whenever $\\{|i\\rangle_A\\}$ and $\\{|j\\rangle_B\\}$ are orthonormal subsystem bases, their tensor products $\\{|i\\rangle_A \\otimes |j\\rangle_B\\}$ automatically form a complete orthonormal basis for the composite space. "
                            "This $2^n$ scaling explains the classical statevector memory wall: in `complex128` double precision ($16$ bytes per amplitude), $20$ qubits occupy $16\\text{ MiB}$, $30$ qubits require $16\\text{ GiB}$, $40$ qubits exceed $16\\text{ TiB}$, and $50$ qubits demand $2^{50} \\times 16\\text{ B} = 16\\text{ PiB}$ of RAM, outstripping the main memory of nearly any supercomputer. By contrast, unentangled product states require storing only $n$ separate two-component vectors ($2n$ complex scalars in total), showing that exponential storage complexity arises specifically when multi-qubit interference and entanglement spread weight across the full tensor space. In practice, every extra qubit added to a general entangled register forces a strict doubling of classical memory bandwidth as well as RAM capacity."
                        ),
                    ),
                    equations=[
                        r"|a\rangle \otimes |b\rangle = \begin{pmatrix} a_0 b_0 \\ a_0 b_1 \\ a_1 b_0 \\ a_1 b_1 \end{pmatrix}, \qquad A \otimes B = \begin{pmatrix} A_{00} B & A_{01} B \\ A_{10} B & A_{11} B \end{pmatrix}",
                        r"\dim\left((\mathbb{C}^2)^{\otimes n}\right) = 2^n, \qquad \text{RAM}(n) = 16 \cdot 2^n\text{ bytes}",
                    ],
                    callout=BiText(
                        es="Regla de bloques: el producto tensorial $A \\otimes B$ NO es conmutativo ($X \\otimes Z \\neq Z \\otimes X$). El orden de los factores fija sobre qué qubit actúa cada matriz.",
                        en="Block rule: tensor products are NOT commutative ($X \\otimes Z \\neq Z \\otimes X$). Factor order determines which qubit each operator acts upon.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-tensor-dim-scaling",
                        prompt=BiText(
                            es="Pasas de simular un estado puro completo de 24 qubits a uno de 27 qubits en memoria RAM. ¿En qué factor crece el número de amplitudes complejas?",
                            en="You scale a full pure-state simulation from 24 qubits up to 27 qubits in RAM. By what factor does the complex amplitude count grow?",
                        ),
                        options=[
                            BiText(
                                es="Crece por un factor de 6× porque cada qubit adicional aporta dos nuevas dimensiones independientes",
                                en="It grows by 6× because each additional qubit contributes two independent linear dimensions",
                            ),
                            BiText(
                                es="Crece por un factor de 8× porque 3 qubits multiplican la dimensión por 2³",
                                en="It grows by 8× because 3 extra qubits multiply dimension by 2³",
                            ),
                            BiText(
                                es="Crece por un factor de 27/24 = 1.125× proporcional al número total de qubits",
                                en="It grows by 27/24 = 1.125× proportionally to the total qubit count",
                            ),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="La dimensión del espacio de Hilbert es 2ⁿ; añadir 3 qubits multiplica el tamaño del vector por 2²⁷ / 2²⁴ = 2³ = 8.",
                            en="Hilbert space dimension scales as 2ⁿ; adding 3 qubits multiplies statevector size by 2²⁷ / 2²⁴ = 2³ = 8.",
                        ),
                        misconception_tag="tensor-dimension-2n",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Ley del Producto Mixto, Traza, Autovalores y Compuertas Controladas",
                        en="2. Mixed-Product Law, Trace, Eigenvalues & Controlled Multi-Qubit Gates",
                    ),
                    body=BiText(
                        es=(
                            "Operar sobre registros compuestos sería intratable si hubiera que expandir matrices $2^n \\times 2^n$ en cada paso. "
                            "Afortunadamente, el producto tensorial obedece la **ley del producto mixto** (*mixed-product property*): siempre que las dimensiones matriciales sean compatibles para multiplicar $AC$ y $BD$, se cumple exactamente:\n\n"
                            "$$(A \\otimes B)(C \\otimes D) = (AC) \\otimes (BD)$$\n\n"
                            "En particular, sobre un estado producto se obtiene $(A \\otimes B)(|u\\rangle \\otimes |v\\rangle) = (A|u\\rangle) \\otimes (B|v\\rangle)$: cada puerta local actúa únicamente en su subsistema. "
                            "De aquí brotan de forma inmediata cuatro propiedades estructurales esenciales en circuitos y observables:\n"
                            "1. **Adjunto y unitariedad**: $(A \\otimes B)^\\dagger = A^\\dagger \\otimes B^\\dagger$. Por tanto, si $U$ y $V$ son unitarias, $(U \\otimes V)^\\dagger (U \\otimes V) = (U^\\dagger U) \\otimes (V^\\dagger V) = I \\otimes I = I$, garantizando que cualquier capa paralela de compuertas locales es unitaria.\n"
                            "2. **Multiplicatividad de la traza**: $\\operatorname{Tr}(A \\otimes B) = \\sum_{i,j} A_{ii} B_{jj} = \\operatorname{Tr}(A) \\operatorname{Tr}(B)$. Esto explica por qué cualquier cadena de Paulis $P_1 \\otimes P_2 \\otimes \\dots \\otimes P_n$ distinta de $I^{\\otimes n}$ tiene traza nula, propiedad central en tomografía y VQE.\n"
                            "3. **Espectro producto**: si $A|u_j\\rangle = \\lambda_j|u_j\\rangle$ y $B|v_k\\rangle = \\mu_k|v_k\\rangle$, entonces $(A \\otimes B)(|u_j\\rangle \\otimes |v_k\\rangle) = (\\lambda_j \\mu_k)(|u_j\\rangle \\otimes |v_k\\rangle)$. Por ejemplo, el operador de paridad $Z \\otimes Z$ posee autovalores $\\{(+1)(+1), (+1)(-1), (-1)(+1), (-1)(-1)\\} = \\{+1, -1, -1, +1\\}$, y su determinante obedece $\\det(A \\otimes B) = (\\det A)^{d_B}(\\det B)^{d_A}$.\n"
                            "4. **Suma de productos tensoriales para crear entrelazamiento**: ninguna compuerta de la forma $U_A \\otimes U_B$ puede generar entrelazamiento desde un estado producto. Para entrelazar dos qubits necesitamos operadores no factorizables formados como **combinación lineal** de productos tensoriales, como la compuerta $\\text{CNOT}_{0\\to 1} = |0\\rangle\\langle 0| \\otimes I + |1\\rangle\\langle 1| \\otimes X$ (que es a la vez unitaria y hermítica: $\\text{CNOT}^\\dagger = \\text{CNOT}$ y $\\text{CNOT}^2 = I$). Asimismo, aplicar una puerta $G$ exclusivamente al qubit $k$ dentro de un circuito de $n$ qubits significa multiplicar por el operador global $I^{\\otimes k} \\otimes G \\otimes I^{\\otimes (n-1-k)}$: en simuladores eficientes, esto jamás construye la matriz gigante $2^n \\times 2^n$, sino que recorre pares de índices $(b, b \\oplus 2^k)$ aplicando directamente la matriz $2 \\times 2$ de $G$ en memoria."
                        ),
                        en=(
                            "Operating on composite registers would be unmanageable if every step forced explicit $2^n \\times 2^n$ Kronecker expansion. "
                            "Fortunately, tensor products satisfy the **mixed-product property**: whenever matrix shapes match for $AC$ and $BD$, we have the exact identity:\n\n"
                            "$$(A \\otimes B)(C \\otimes D) = (AC) \\otimes (BD)$$\n\n"
                            "Applied to a product state, $(A \\otimes B)(|u\\rangle \\otimes |v\\rangle) = (A|u\\rangle) \\otimes (B|v\\rangle)$: local gates act independently within their own wires. "
                            "Four structural laws follow immediately for multi-qubit circuits and observables:\n"
                            "1. **Adjoint and unitarity**: $(A \\otimes B)^\\dagger = A^\\dagger \\otimes B^\\dagger$. Hence for unitaries $U, V$, $(U \\otimes V)^\\dagger (U \\otimes V) = (U^\\dagger U) \\otimes (V^\\dagger V) = I \\otimes I = I$, ensuring parallel single-qubit gate layers stay unitary.\n"
                            "2. **Trace multiplicativity**: $\\operatorname{Tr}(A \\otimes B) = \\sum_{i,j} A_{ii} B_{jj} = \\operatorname{Tr}(A) \\operatorname{Tr}(B)$. Thus any Pauli string $P_1 \\otimes \\dots \\otimes P_n$ other than $I^{\\otimes n}$ is traceless, a cornerstone of tomography and VQE.\n"
                            "3. **Product spectrum**: if $A|u_j\\rangle = \\lambda_j|u_j\\rangle$ and $B|v_k\\rangle = \\mu_k|v_k\\rangle$, then $(A \\otimes B)(|u_j\\rangle \\otimes |v_k\\rangle) = (\\lambda_j \\mu_k)(|u_j\\rangle \\otimes |v_k\\rangle)$. For instance, the parity observable $Z \\otimes Z$ has eigenvalues $\\{+1, -1, -1, +1\\}$, and determinants scale as $\\det(A \\otimes B) = (\\det A)^{d_B}(\\det B)^{d_A}$.\n"
                            "4. **Sums of tensor products create entanglement**: no separable gate $U_A \\otimes U_B$ can ever entangle a product state. Creating entanglement requires non-factorizable **linear combinations** of tensor operators, exemplified by $\\text{CNOT}_{0\\to 1} = |0\\rangle\\langle 0| \\otimes I + |1\\rangle\\langle 1| \\otimes X$ (which is simultaneously unitary and Hermitian: $\\text{CNOT}^\\dagger = \\text{CNOT}$ and $\\text{CNOT}^2 = I$). Similarly, applying a single-qubit gate $G$ to wire $k$ inside an $n$-qubit circuit represents the global operator $I^{\\otimes k} \\otimes G \\otimes I^{\\otimes (n-1-k)}$; high-performance simulators never materialize that $2^n \\times 2^n$ matrix, instead pairing indices $(b, b \\oplus 2^k)$ in-place using the $2 \\times 2$ entries of $G$."
                        ),
                    ),
                    equations=[
                        r"(A \otimes B)(C \otimes D) = (AC) \otimes (BD), \qquad \operatorname{Tr}(A \otimes B) = \operatorname{Tr}(A)\operatorname{Tr}(B)",
                        r"\text{CNOT}_{0\to 1} = |0\rangle\langle 0| \otimes I + |1\rangle\langle 1| \otimes X = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}",
                    ],
                    code_example=(
                        "import numpy as np\n\n"
                        "X = np.array([[0, 1], [1, 0]], dtype=complex)\n"
                        "Z = np.array([[1, 0], [0, -1]], dtype=complex)\n"
                        "H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)\n"
                        "I2 = np.eye(2, dtype=complex)\n\n"
                        "lhs = np.kron(X, Z) @ np.kron(H, X)\n"
                        "rhs = np.kron(X @ H, Z @ X)\n"
                        "print('Mixed-product identity holds:', np.allclose(lhs, rhs))\n\n"
                        "P0 = np.array([[1, 0], [0, 0]], dtype=complex)\n"
                        "P1 = np.array([[0, 0], [0, 1]], dtype=complex)\n"
                        "CNOT = np.kron(P0, I2) + np.kron(P1, X)\n"
                        "plus_zero = np.kron([1 / np.sqrt(2), 1 / np.sqrt(2)], [1, 0])\n"
                        "bell = CNOT @ plus_zero\n"
                        "print('CNOT(|+> x |0>) =', np.round(bell.real, 4))\n"
                        "print('CNOT unitary & Hermitian:', np.allclose(CNOT.conj().T @ CNOT, np.eye(4)), np.allclose(CNOT.conj().T, CNOT))\n"
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Criterio Algebraico de Separabilidad (det C = 0) y Descomposición de Schmidt (SVD)",
                        en="3. Algebraic Separability Criterion (det C = 0) & Schmidt Decomposition (SVD)",
                    ),
                    body=BiText(
                        es=(
                            "Dado un vector arbitrario $|\\Psi\\rangle_{AB} = \\sum_{i=0}^{d_A-1} \\sum_{j=0}^{d_B-1} C_{ij} |i\\rangle_A \\otimes |j\\rangle_B$ en $\\mathbb{C}^{d_A} \\otimes \\mathbb{C}^{d_B}$, ¿cómo decidimos con certeza matemática si puede factorizarse como un estado producto $|\\psi\\rangle_A \\otimes |\\phi\\rangle_B$ o si está genuinamente **entrelazado**?\n\n"
                            "El truco maestro consiste en reorganizar el vector columna de longitud $d_A d_B$ en una **matriz de coeficientes** $C \\in \\mathbb{C}^{d_A \\times d_B}$ con entradas $C_{ij}$. "
                            "Para $2$ qubits ($d_A = d_B = 2$), $C = \\begin{pmatrix} c_{00} & c_{01} \\\\ c_{10} & c_{11} \\end{pmatrix}$. Si el estado factoriza como $(\\alpha_0|0\\rangle + \\alpha_1|1\\rangle) \\otimes (\\beta_0|0\\rangle + \\beta_1|1\\rangle)$, entonces $C_{ij} = \\alpha_i \\beta_j$, lo que significa que $C$ es un producto externo $|\\alpha\\rangle\\langle\\beta^*|$ de **rango $1$**, y por tanto su determinante se anula exactamente: $\\det(C) = c_{00}c_{11} - c_{01}c_{10} = 0$. "
                            "Para los estados de Bell como $|\\Phi^+\\rangle = \\frac{1}{\\sqrt{2}}(|00\\rangle + |11\\rangle)$, tenemos $C = \\frac{1}{\\sqrt{2}} I_2$ con $\\det(C) = 1/2 \\neq 0$, demostrando la imposibilidad algebraica de factorizarlo.\n\n"
                            "Para dimensiones generales $d_A, d_B$ (y para *cuantificar* cuánto entrelazamiento hay, no solo si es cero o distinto de cero), aplicamos la **Descomposición en Valores Singulares (SVD)** a la matriz de coeficientes $C = U \\Sigma V^\\dagger$, donde $U \\in U(d_A)$, $V \\in U(d_B)$ y $\\Sigma$ contiene los valores singulares reales no negativos $\\sigma_1 \\ge \\sigma_2 \\ge \\dots \\ge 0$ con $\\sum_r \\sigma_r^2 = 1$. "
                            "Al reinterpretar las columnas $|u_r\\rangle_A$ de $U$ y $|v_r\\rangle_B = (V^\\dagger)_{r,:}^T$ obtenemos la **Descomposición de Schmidt**:\n\n"
                            "$$|\\Psi\\rangle_{AB} = \\sum_{r=1}^{\\chi} \\sigma_r |u_r\\rangle_A \\otimes |v_r\\rangle_B$$\n\n"
                            "Aquí $\\chi = \\operatorname{rank}(C)$ es el **rango de Schmidt**: $|\\Psi\\rangle_{AB}$ es separable si y solo si $\\chi = 1$ ($\\sigma_1 = 1, \\sigma_{r>1} = 0$), y está entrelazado cuando $\\chi \\ge 2$. "
                            "Una consecuencia fundamental es que los coeficientes $\\sigma_r$ son estrictamente **invariantes bajo unitarias locales** $U_A \\otimes U_B$: rotar localmente los qubits de Alice o de Bob cambia los vectores de Schmidt $|u_r\\rangle_A, |v_r\\rangle_B$, pero nunca crea ni destruye entrelazamiento. "
                            "Además, trazando el subsistema $B$ obtenemos la matriz de densidad reducida $\\rho_A = C C^\\dagger = \\sum_{r=1}^\\chi \\sigma_r^2 |u_r\\rangle\\langle u_r|$, cuya pureza vale $\\operatorname{Tr}(\\rho_A^2) = \\sum_r \\sigma_r^4$ y cuya **entropía de entrelazamiento** de von Neumann es $S(\\rho_A) = -\\sum_r \\sigma_r^2 \\log_2 \\sigma_r^2$ ($0$ bits para estados producto; $1$ ebit máximo para un estado de Bell con $\\sigma_1 = \\sigma_2 = 1/\\sqrt{2}$). "
                            "A escala de decenas de qubits, si el rango de Schmidt $\\chi$ a través de cualquier corte del sistema permanece acotado por una constante moderada (estados poco entrelazados en cadenas 1D), la factorización SVD reiterada permite comprimir las $2^n$ amplitudes en un **Estado Producto Matricial (MPS / red tensorial)** usando memoria polinomial $O(n \\chi^2)$ en vez de $O(2^n)$."
                        ),
                        en=(
                            "Given an arbitrary bipartite state $|\\Psi\\rangle_{AB} = \\sum_{i=0}^{d_A-1} \\sum_{j=0}^{d_B-1} C_{ij} |i\\rangle_A \\otimes |j\\rangle_B$ in $\\mathbb{C}^{d_A} \\otimes \\mathbb{C}^{d_B}$, how do we decide rigorously whether it factors as a product state $|\\psi\\rangle_A \\otimes |\\phi\\rangle_B$ or is genuinely **entangled**?\n\n"
                            "The key move is reshaping the length-$d_A d_B$ statevector into a **coefficient matrix** $C \\in \\mathbb{C}^{d_A \\times d_B}$ with entries $C_{ij}$. "
                            "For $2$ qubits ($d_A = d_B = 2$), $C = \\begin{pmatrix} c_{00} & c_{01} \\\\ c_{10} & c_{11} \\end{pmatrix}$. Whenever the state factors as $(\\alpha_0|0\\rangle + \\alpha_1|1\\rangle) \\otimes (\\beta_0|0\\rangle + \\beta_1|1\\rangle)$, its entries obey $C_{ij} = \\alpha_i \\beta_j$, making $C$ a **rank-1** outer product whose determinant vanishes identically: $\\det(C) = c_{00}c_{11} - c_{01}c_{10} = 0$. "
                            "For Bell states such as $|\\Phi^+\\rangle = \\frac{1}{\\sqrt{2}}(|00\\rangle + |11\\rangle)$, we get $C = \\frac{1}{\\sqrt{2}} I_2$ with $\\det(C) = 1/2 \\neq 0$, proving non-separability.\n\n"
                            "For arbitrary dimensions $d_A, d_B$ (and to *quantify* entanglement strength rather than only testing zero vs. nonzero), we apply the **Singular Value Decomposition (SVD)** to the reshaped matrix $C = U \\Sigma V^\\dagger$, where $U \\in U(d_A)$, $V \\in U(d_B)$, and $\\Sigma$ holds non-negative singular values $\\sigma_1 \\ge \\sigma_2 \\ge \\dots \\ge 0$ satisfying $\\sum_r \\sigma_r^2 = 1$. "
                            "Reading off columns $|u_r\\rangle_A$ of $U$ and rows $|v_r\\rangle_B$ from $V^\\dagger$ yields the **Schmidt Decomposition**:\n\n"
                            "$$|\\Psi\\rangle_{AB} = \\sum_{r=1}^{\\chi} \\sigma_r |u_r\\rangle_A \\otimes |v_r\\rangle_B$$\n\n"
                            "Here $\\chi = \\operatorname{rank}(C)$ is the **Schmidt rank**: $|\\Psi\\rangle_{AB}$ is separable if and only if $\\chi = 1$ ($\\sigma_1 = 1, \\sigma_{r>1} = 0$), and entangled whenever $\\chi \\ge 2$. "
                            "A cornerstone consequence is that Schmidt coefficients $\\sigma_r$ are strictly **invariant under local unitaries** $U_A \\otimes U_B$: rotating Alice's or Bob's qubits locally changes the Schmidt bases $|u_r\\rangle_A, |v_r\\rangle_B$ without ever creating or destroying entanglement. "
                            "Tracing out subsystem $B$ gives the reduced density matrix $\\rho_A = C C^\\dagger = \\sum_{r=1}^\\chi \\sigma_r^2 |u_r\\rangle\\langle u_r|$, with purity $\\operatorname{Tr}(\\rho_A^2) = \\sum_r \\sigma_r^4$ and **von Neumann entanglement entropy** $S(\\rho_A) = -\\sum_r \\sigma_r^2 \\log_2 \\sigma_r^2$ ($0$ bits for product states; $1$ maximal ebit for Bell pairs where $\\sigma_1 = \\sigma_2 = 1/\\sqrt{2}$). "
                            "At larger qubit counts, whenever the Schmidt rank $\\chi$ across every bipartition remains bounded (low-entanglement 1D circuits), repeated SVD compression represents the $2^n$-amplitude vector as a **Matrix Product State (MPS tensor network)** using only $O(n \\chi^2)$ memory instead of $O(2^n)$."
                        ),
                    ),
                    equations=[
                        r"\det(C) = c_{00}c_{11} - c_{01}c_{10} = 0 \iff |\Psi\rangle_{AB} = |\psi\rangle_A \otimes |\phi\rangle_B",
                        r"C = U\Sigma V^\dagger \implies |\Psi\rangle_{AB} = \sum_{r=1}^\chi \sigma_r |u_r\rangle_A \otimes |v_r\rangle_B, \qquad \sum_{r=1}^\chi \sigma_r^2 = 1",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Criterio de Separabilidad en 2 Qubits: det(C) = 0 ⇔ rank(C) = 1",
                            en="Formal Proof · 2-Qubit Separability Criterion: det(C) = 0 ⇔ rank(C) = 1",
                        ),
                        summary=BiText(
                            es="Prueba constructiva de doble implicación entre la factorización |ψ⟩⊗|φ⟩ y la anulación del determinante de la matriz 2×2 de amplitudes.",
                            en="Bidirectional constructive proof linking |ψ⟩⊗|φ⟩ factorization to vanishing determinant of the 2×2 amplitude matrix.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Dirección directa (Separable ⇒ det C = 0)", en="Step 1 · Forward direction (Separable ⇒ det C = 0)"),
                                explanation=BiText(
                                    es="Si |Ψ⟩ = (α₀|0⟩ + α₁|1⟩) ⊗ (β₀|0⟩ + β₁|1⟩), entonces c_{ij} = α_i β_j y ambas filas de C son múltiplos del mismo vector (β₀, β₁).",
                                    en="If |Ψ⟩ = (α₀|0⟩ + α₁|1⟩) ⊗ (β₀|0⟩ + β₁|1⟩), then c_{ij} = α_i β_j and both rows of C are scalar multiples of (β₀, β₁).",
                                ),
                                equation=r"\det(C) = (\alpha_0\beta_0)(\alpha_1\beta_1) - (\alpha_0\beta_1)(\alpha_1\beta_0) = 0",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Dirección recíproca cuando c₀₀ ≠ 0", en="Step 2 · Converse direction when c₀₀ ≠ 0"),
                                explanation=BiText(
                                    es="Supón det C = 0 para un estado normalizado (C ≠ 0). Si c₀₀ ≠ 0, podemos despejar c₁₁ = c₀₁c₁₀/c₀₀ y factorizar explícitamente las dos filas.",
                                    en="Assume det C = 0 for a normalized state (C ≠ 0). When c₀₀ ≠ 0, solving c₁₁ = c₀₁c₁₀/c₀₀ factors both rows explicitly.",
                                ),
                                equation=r"|\Psi\rangle = \frac{1}{c_{00}}\left(c_{00}|0\rangle + c_{10}|1\rangle\right) \otimes \left(c_{00}|0\rangle + c_{01}|1\rangle\right)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Caso de borde c₀₀ = 0 y conclusión de rango 1", en="Step 3 · Edge case c₀₀ = 0 & rank-1 conclusion"),
                                explanation=BiText(
                                    es="Si c₀₀ = 0 y det C = 0, entonces c₀₁c₁₀ = 0: o bien c₀₁ = 0 (factoriza con |1⟩ o un estado en A⊗|0⟩), o bien c₁₀ = 0 (factoriza en |0⟩⊗|φ⟩). Luego det C = 0 ⇔ rank(C) = 1 ⇔ separable.",
                                    en="If c₀₀ = 0 and det C = 0, then c₀₁c₁₀ = 0: either c₀₁ = 0 (factors onto A⊗|0⟩ or |1⟩⊗B) or c₁₀ = 0 (factors as |0⟩⊗|φ⟩). Thus det C = 0 ⇔ rank(C) = 1 ⇔ separable.",
                                ),
                                equation=r"c_{00}=0 \land c_{01}=0 \implies |\Psi\rangle = (c_{10}|0\rangle + c_{11}|1\rangle)\text{? No: } c_{10}|10\rangle+c_{11}|11\rangle = |1\rangle \otimes (c_{10}|0\rangle + c_{11}|1\rangle)",
                            ),
                        ],
                        takeaway=BiText(
                            es="Para 2 qubits, el determinante |2·det(C)| (llamado concurrencia) mide directamente el entrelazamiento: vale 0 en todo estado producto y alcanza 1 en los cuatro estados de Bell.",
                            en="For 2 qubits, |2·det(C)| (concurrence) directly measures entanglement: it is 0 for every product state and reaches 1 for all four Bell states.",
                        ),
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Valores Singulares de Schmidt (SVD) en Producto vs. Bell y Producto Mixto",
                            en="Worked Example · SVD Schmidt Values for Product vs. Bell States & Mixed-Product Check",
                        ),
                        problem=BiText(
                            es="Analiza los dos estados $|\\psi_{\\text{prod}}\\rangle = |+\\rangle \\otimes |1\\rangle$ y $|\\Phi^+\\rangle = \\frac{1}{\\sqrt{2}}(|00\\rangle + |11\\rangle)$: (a) aplica $(X \\otimes Z)|\\psi_{\\text{prod}}\\rangle$ por la ley del producto mixto; (b) construye la matriz $C$ de $2\\times 2$, calcula $\\det(C)$ y los valores singulares de Schmidt vía SVD.",
                            en="Analyze both $|\\psi_{\\text{prod}}\\rangle = |+\\rangle \\otimes |1\\rangle$ and $|\\Phi^+\\rangle = \\frac{1}{\\sqrt{2}}(|00\\rangle + |11\\rangle)$: (a) evaluate $(X \\otimes Z)|\\psi_{\\text{prod}}\\rangle$ via the mixed-product law; (b) build the $2\\times 2$ amplitude matrix $C$, check $\\det(C)$, and extract Schmidt singular values via SVD.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Acción local por producto mixto", en="Step 1 · Local action via mixed-product law"),
                                explanation=BiText(
                                    es="Como X|+⟩ = |+⟩ y Z|1⟩ = −|1⟩, no hace falta construir la matriz 4×4 de X⊗Z para evaluar el resultado exacto.",
                                    en="Since X|+⟩ = |+⟩ and Z|1⟩ = −|1⟩, we avoid building the full 4×4 matrix of X⊗Z to evaluate the output.",
                                ),
                                equation=r"(X \otimes Z)(|+\rangle \otimes |1\rangle) = (X|+\rangle)\otimes(Z|1\rangle) = -|+\rangle \otimes |1\rangle = -\frac{1}{\sqrt{2}}(0, 1, 0, 1)^T",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Matriz C y SVD del estado producto |+⟩⊗|1⟩", en="Step 2 · Matrix C & SVD of product state |+⟩⊗|1⟩"),
                                explanation=BiText(
                                    es="Reordenando (0, 1/√2, 0, 1/√2) en 2×2 obtenemos C_prod con det = 0 y valores singulares (1, 0): rango de Schmidt χ = 1.",
                                    en="Reshaping (0, 1/√2, 0, 1/√2) into 2×2 yields C_prod with det = 0 and singular values (1, 0): Schmidt rank χ = 1.",
                                ),
                                equation=r"C_{\text{prod}} = \frac{1}{\sqrt{2}}\begin{pmatrix} 0 & 1 \\ 0 & 1 \end{pmatrix} \implies \det(C_{\text{prod}}) = 0,\quad \sigma = (1.0,\, 0.0)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Matriz C y SVD del estado de Bell |Φ+⟩", en="Step 3 · Matrix C & SVD of Bell state |Φ+⟩"),
                                explanation=BiText(
                                    es="Para |Φ+⟩ = (1/√2, 0, 0, 1/√2)ᵀ, la matriz C_Bell = I₂/√2 tiene determinante 1/2 ≠ 0 y dos valores singulares iguales σ₁ = σ₂ = 1/√2 (χ = 2, entropía = 1 ebit).",
                                    en="For |Φ+⟩ = (1/√2, 0, 0, 1/√2)ᵀ, C_Bell = I₂/√2 has determinant 1/2 ≠ 0 and two equal singular values σ₁ = σ₂ = 1/√2 (χ = 2, entropy = 1 ebit).",
                                ),
                                equation=r"C_{\text{Bell}} = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} \implies \det(C_{\text{Bell}}) = \frac{1}{2},\quad \sigma = \left(\frac{1}{\sqrt{2}},\, \frac{1}{\sqrt{2}}\right)",
                            ),
                        ],
                        result=BiText(
                            es="El SVD distingue de forma exacta estados separables ($\\sigma = (1, 0)$, pureza $1.0$) de estados máximamente entrelazados ($\\sigma = (1/\\sqrt{2}, 1/\\sqrt{2})$, pureza $0.5$).",
                            en="SVD cleanly separates product states ($\\sigma = (1, 0)$, purity $1.0$) from maximally entangled Bell states ($\\sigma = (1/\\sqrt{2}, 1/\\sqrt{2})$, purity $0.5$).",
                        ),
                        verification_code=(
                            "import numpy as np\n\n"
                            "plus = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)\n"
                            "one = np.array([0.0, 1.0], dtype=complex)\n"
                            "psi_prod = np.kron(plus, one)\n\n"
                            "X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)\n"
                            "Z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)\n"
                            "assert np.allclose(np.kron(X, Z) @ psi_prod, np.kron(X @ plus, Z @ one))\n\n"
                            "C_prod = psi_prod.reshape(2, 2)\n"
                            "s_prod = np.linalg.svd(C_prod, compute_uv=False)\n"
                            "assert np.isclose(np.linalg.det(C_prod), 0.0) and np.allclose(s_prod, [1.0, 0.0])\n\n"
                            "bell = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / np.sqrt(2.0)\n"
                            "C_bell = bell.reshape(2, 2)\n"
                            "s_bell = np.linalg.svd(C_bell, compute_uv=False)\n"
                            "purity_bell = float(np.sum(s_bell ** 4))\n"
                            "assert np.isclose(abs(np.linalg.det(C_bell)), 0.5) and np.isclose(purity_bell, 0.5)\n"
                            "print(f'Product SVD: {np.round(s_prod, 4)}, det={abs(np.linalg.det(C_prod)):.4f}')\n"
                            "print(f'Bell SVD:    {np.round(s_bell, 4)}, purity={purity_bell:.4f}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Errores Clásicos Multiqubit: Escalado Aditivo, Orden Little-Endian y No-Comunicación",
                        en="4. Multi-Qubit Pitfalls: Additive Scaling, Little-Endian Ordering & No-Signaling",
                    ),
                    body=BiText(
                        es=(
                            "Al pasar de un qubit a múltiples qubits aparecen cuatro errores conceptuales frecuentes que conviene blindar desde el principio:\n\n"
                            "1. **Sumar dimensiones en lugar de multiplicarlas (`tensor-dimension-2n`)**: un par de qubits no vive en $\\mathbb{C}^2 \\oplus \\mathbb{C}^2 = \\mathbb{C}^4$ por suma directa (que para $10$ qubits tendría apenas $20$ componentes), sino en el producto tensorial $\\mathbb{C}^{2^n}$. De igual modo, dos esferas de Bloch separadas (`bloch-multi-qubit`) solo poseen $2+2 = 4$ ángulos reales, insuficientes para capturar los $2(2^2)-2 = 6$ parámetros reales de un estado puro de $2$ qubits entrelazados (en un par de Bell, cada qubit individual tiene vector de Bloch $\\vec{r} = (0,0,0)$ en el centro de la esfera, representando el estado máximamente mixto $I/2$).\n\n"
                            "2. **Confundir convenciones de orden de bits (`little-endian`)**: en libros de física suele escribirse $|q_0 q_1\\rangle$, donde el qubit $0$ es el bit más significativo a la izquierda (`np.kron(q0, q1)`). En cambio, Qiskit y gran parte del hardware usan orden **little-endian** $|q_{n-1} \\dots q_1 q_0\\rangle$: el qubit $0$ es el bit menos significativo a la derecha, por lo que preparar $|q_0=1, q_1=0\\rangle$ en Qiskit se imprime como `'01'` (índice $1$) y no `'10'` (índice $2$). Verificar siempre el orden de qubits evita interpretar al revés el operador $\\text{CNOT}_{0\\to 1}$.\n\n"
                            "3. **Confundir multiplicación matricial con producto elemento a elemento (`matrix-elementwise-vs-matmul`)**: en NumPy, `A * B` multiplica entrada por entrada (producto de Hadamard), jamás el producto matricial `A @ B` ni el producto tensorial `np.kron(A, B)`.\n\n"
                            "4. **Creer que el entrelazamiento permite enviar señales más rápido que la luz (`entanglement-ftl`)**: aunque Alice y Bob compartan $|\\Phi^+\\rangle = \\frac{1}{\\sqrt{2}}(|00\\rangle + |11\\rangle)$ a años luz de distancia, cualquier rotación unitaria local $U_A \\otimes I_B$ que aplique Alice deja la matriz de densidad reducida de Bob idéntica: $\\rho_B = \\operatorname{Tr}_A((U_A \\otimes I)\\rho_{AB}(U_A^\\dagger \\otimes I)) = I/2$. Si Alice mide en base $Z$ o en base $X$, cada resultado suyo ocurre con probabilidad $1/2$ y la distribución marginal de Bob sigue siendo exactamente $50\\%$ $|0\\rangle$ y $50\\%$ $|1\\rangle$. Las correlaciones solo aparecen al comparar ambos registros posteriormente mediante un canal clásico sublumínico. Recuerda también la **monogamia del entrelazamiento**: si Alice y Bob están máximamente entrelazados en $|\\Phi^+\\rangle_{AB}$, ningún tercer qubit $C$ puede estar entrelazado con $A$ ni con $B$ ($|\\Phi^+\\rangle_{AB} \\otimes |\\psi\\rangle_C$)."
                        ),
                        en=(
                            "Stepping from one qubit to multi-qubit systems triggers four recurring pitfalls worth locking down early:\n\n"
                            "1. **Adding dimensions instead of multiplying them (`tensor-dimension-2n`)**: $n$ qubits do not live in the direct sum $\\mathbb{C}^{2n}$ ($20$ parameters for $10$ qubits), but in the tensor product $\\mathbb{C}^{2^n}$. Likewise, $n$ separate Bloch spheres (`bloch-multi-qubit`) hold only $2n$ real angles ($4$ for $2$ qubits), which cannot represent the $2(2^2)-2 = 6$ real parameters of a general entangled $2$-qubit pure state (inside a Bell pair, each individual qubit sits at the Bloch origin $\\vec{r} = (0,0,0)$ as the maximally mixed state $I/2$).\n\n"
                            "2. **Mixing up bit-ordering conventions (`little-endian`)**: many physics textbooks write $|q_0 q_1\\rangle$ with qubit $0$ on the left (`np.kron(q0, q1)`). By contrast, Qiskit uses **little-endian** ordering $|q_{n-1} \\dots q_1 q_0\\rangle$, placing qubit $0$ on the right as the least-significant bit: preparing $q_0 = 1, q_1 = 0$ prints as bitstring `'01'` (index $1$) rather than `'10'` (index $2$). Always check qubit endianness before reading out controlled gates like $\\text{CNOT}_{0\\to 1}$.\n\n"
                            "3. **Confusing elementwise `*` with matrix `@` or `np.kron` (`matrix-elementwise-vs-matmul`)**: in NumPy, `A * B` performs entrywise Hadamard multiplication, never matrix composition `A @ B` or tensor Kronecker expansion `np.kron(A, B)`.\n\n"
                            "4. **Assuming entanglement enables faster-than-light signaling (`entanglement-ftl`)**: even if Alice and Bob share $|\\Phi^+\\rangle = \\frac{1}{\\sqrt{2}}(|00\\rangle + |11\\rangle)$ across light-years, any local unitary $U_A \\otimes I_B$ Alice applies leaves Bob's reduced state completely unchanged: $\\rho_B = \\operatorname{Tr}_A((U_A \\otimes I)\\rho_{AB}(U_A^\\dagger \\otimes I)) = I/2$. Whether Alice measures in $Z$ or $X$, each outcome occurs with probability $1/2$ and Bob's marginal readout remains invariant at $50\\%$ $|0\\rangle$ and $50\\%$ $|1\\rangle$. Joint correlations only become visible when both classical logs are brought together at subluminal speed. Finally, remember **monogamy of entanglement**: if Alice and Bob are maximally entangled in $|\\Phi^+\\rangle_{AB}$, no third qubit $C$ can share any entanglement with $A$ or $B$ ($|\\Phi^+\\rangle_{AB} \\otimes |\\psi\\rangle_C$)."
                        ),
                    ),
                    equations=[
                        r"\rho_B = \operatorname{Tr}_A\left(|\Phi^+\rangle\langle\Phi^+|\right) = \frac{1}{2}|0\rangle\langle 0| + \frac{1}{2}|1\rangle\langle 1| = \frac{I}{2}",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-tensor-entanglement-ftl",
                        prompt=BiText(
                            es="Alice y Bob comparten el par de Bell |Φ+⟩ = (|00⟩ + |11⟩)/√2 a 10 años luz. Alice aplica una puerta X en su qubit antes de medir. ¿Qué cambia en la distribución local de Bob?",
                            en="Alice and Bob share the Bell pair |Φ+⟩ = (|00⟩ + |11⟩)/√2 10 light-years apart. Alice applies an X gate to her qubit before measuring. What changes in Bob's local statistics?",
                        ),
                        options=[
                            BiText(
                                es="Bob pasa inmediatamente a medir 100% |1⟩ sin esperar comunicación clásica desde Alice",
                                en="Bob immediately measures 100% |1⟩ without waiting for any classical message from Alice",
                            ),
                            BiText(
                                es="El estado local de Bob se vuelve puro en |+⟩ debido al retroceso de fase instantáneo",
                                en="Bob's local state becomes pure |+⟩ due to instantaneous phase kickback",
                            ),
                            BiText(
                                es="Nada localmente: Bob sigue viendo 50% |0⟩ y 50% |1⟩ (ρ_B = I/2) hasta comparar bits clásicos",
                                en="Nothing locally: Bob still observes 50% |0⟩ and 50% |1⟩ (ρ_B = I/2) until classical bits are compared",
                            ),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="Por el teorema de no-comunicación, ninguna operación local de Alice modifica ρ_B = Tr_A(ρ_AB) = I/2; la correlación se observa solo al cruzar los resultados clásicos.",
                            en="By the no-communication theorem, no local operation by Alice changes ρ_B = Tr_A(ρ_AB) = I/2; correlations appear only when classical logs are compared.",
                        ),
                        misconception_tag="entanglement-ftl",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="linear_algebra",
                preset_id="cnot_4x4",
                title=BiText(
                    es="Lab de Producto Tensorial y CNOT 4×4",
                    en="Tensor Product & 4×4 CNOT Lab",
                ),
                instructions=BiText(
                    es="Carga el operador CNOT 4×4 sobre |+⟩⊗|0⟩ en el laboratorio para verificar que la matriz es a la vez unitaria y hermítica mientras genera el estado entrelazado de Bell.",
                    en="Load the 4×4 CNOT operator on |+⟩⊗|0⟩ in the lab to verify the matrix is both unitary and Hermitian while generating the entangled Bell state.",
                ),
                missions=[
                    LabMission(
                        id="mis-tensor-bell",
                        title=BiText(
                            es="Misión · Crea entrelazamiento y verifica CNOT 4×4 unitaria y hermítica",
                            en="Mission · Create Entanglement & Verify 4×4 CNOT Unitary + Hermitian",
                        ),
                        poe_predict_prompt=BiText(
                            es="Con `|v1⟩ = |+⟩` y `|v2⟩ = |0⟩`, su producto tensorial es `[1/√2, 0, 1/√2, 0]`. Al multiplicar por la matriz `CNOT(0, 1)` de 4×4, ¿en qué vector 4D se convierte?",
                            en="With `|v1⟩ = |+⟩` and `|v2⟩ = |0⟩`, their tensor product is `[1/√2, 0, 1/√2, 0]`. Multiplying by the 4×4 `CNOT(0, 1)` matrix produces which 4D vector?",
                        ),
                        poe_predict_options=[
                            BiText(es="[1/√2, 1/√2, 0, 0] (estado separable |0⟩⊗|+⟩)", en="[1/√2, 1/√2, 0, 0] (separable state |0⟩⊗|+⟩)"),
                            BiText(es="[1/√2, 0, 0, 1/√2] (estado entrelazado de Bell |Φ+⟩)", en="[1/√2, 0, 0, 1/√2] (entangled Bell state |Φ+⟩)"),
                            BiText(es="[0, 1/√2, 1/√2, 0] (estado triplete |Ψ+⟩)", en="[0, 1/√2, 1/√2, 0] (triplet |Ψ+⟩ state)"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Carga el preset 'Operador CNOT (4×4) en |+⟩⊗|0⟩', pulsa 'Analizar Vectores y Operador' y verifica automáticamente que la matriz CNOT 4×4 es tanto Unitaria como Hermítica mientras produce `[0.707, 0, 0, 0.707]`.",
                            en="Load 'CNOT (4×4) Operator on |+⟩⊗|0⟩', click 'Analyze Vectors & Operator', and auto-verify that the 4×4 CNOT matrix is both Unitary and Hermitian while outputting `[0.707, 0, 0, 0.707]`.",
                        ),
                        verify_kind="linalg_check",
                        verify_params={"require_unitary": True, "require_hermitian": True},
                        explain_prompt=BiText(
                            es="CNOT = |0⟩⟨0|⊗I + |1⟩⟨1|⊗X cumple CNOT† = CNOT y CNOT² = I, permutando |10⟩ ↔ |11⟩ para crear un estado no factorizable con det(C) = 1/2 ≠ 0.",
                            en="CNOT = |0⟩⟨0|⊗I + |1⟩⟨1|⊗X obeys CNOT† = CNOT and CNOT² = I, swapping |10⟩ ↔ |11⟩ to create a non-separable Bell state with det(C) = 1/2 ≠ 0.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-tensor-dim",
                    prompt=BiText(
                        es="¿Cuántas amplitudes complejas describen un estado puro general de 10 qubits?",
                        en="How many complex amplitudes describe a general pure state of 10 qubits?",
                    ),
                    options=[
                        BiText(es="20 amplitudes (escalado lineal aditivo de 2 dimensiones complejas por qubit)", en="20 amplitudes (additive linear scaling of 2 complex dimensions per qubit)"),
                        BiText(es="100 amplitudes (crecimiento cuadrático n² de correlaciones por pares)", en="100 amplitudes (quadratic n² scaling of pairwise qubit correlations)"),
                        BiText(es="1024 amplitudes (2¹⁰)", en="1024 amplitudes (2¹⁰)"),
                        BiText(es="2048 amplitudes (2¹¹)", en="2048 amplitudes (2¹¹)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="La dimensión del espacio es 2¹⁰ = 1024 amplitudes complejas.",
                        en="Hilbert space dimension scales as 2¹⁰ = 1024 complex amplitudes.",
                    ),
                    misconception_tag="tensor-dimension-2n",
                ),
                QuizQuestion(
                    id="q2-separable-test",
                    prompt=BiText(
                        es="¿Cuál de los siguientes estados de 2 qubits es SEPARABLE (rango de Schmidt χ = 1)?",
                        en="Which of the following 2-qubit states is SEPARABLE (Schmidt rank χ = 1)?",
                    ),
                    options=[
                        BiText(es="(|00⟩ + |11⟩)/√2 (determinante c₀₀c₁₁ − c₀₁c₁₀ = 1/2 ≠ 0)", en="(|00⟩ + |11⟩)/√2 (determinant c₀₀c₁₁ − c₀₁c₁₀ = 1/2 ≠ 0)"),
                        BiText(es="(|00⟩ + |01⟩ + |10⟩ + |11⟩)/2", en="(|00⟩ + |01⟩ + |10⟩ + |11⟩)/2"),
                        BiText(es="(|01⟩ − |10⟩)/√2 (singlete antisimétrico máximamente entrelazado)", en="(|01⟩ − |10⟩)/√2 (maximally entangled antisymmetric singlet)"),
                        BiText(es="(|00⟩ − |11⟩)/√2 (estado de Bell |Φ−⟩ con χ = 2)", en="(|00⟩ − |11⟩)/√2 (Bell state |Φ−⟩ with χ = 2)"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="(|00⟩+|01⟩+|10⟩+|11⟩)/2 = |+⟩ ⊗ |+⟩, y cumple c₀₀·c₁₁ = 1/4 = c₀₁·c₁₀ (det C = 0).",
                        en="(|00⟩+|01⟩+|10⟩+|11⟩)/2 factors cleanly as |+⟩ ⊗ |+⟩, satisfying c₀₀·c₁₁ = c₀₁·c₁₀ (det C = 0).",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Al calcular los valores singulares de Schmidt de la matriz C de (|00⟩+|01⟩+|10⟩+|11⟩)/2, ¿qué pareja (σ₁, σ₂) obtienes?",
                        en="Tier 2 · Computing the SVD Schmidt singular values of matrix C for (|00⟩+|01⟩+|10⟩+|11⟩)/2 yields which pair (σ₁, σ₂)?",
                    ),
                    tier2_options=[
                        BiText(es="(1/√2, 1/√2) porque aparecen los cuatro estados base con igual peso", en="(1/√2, 1/√2) because all four basis kets enter with equal weight"),
                        BiText(es="(1.0, 0.0) porque las dos filas de C son idénticas (rango 1)", en="(1.0, 0.0) because both rows of C are identical (rank 1)"),
                        BiText(es="(0.5, 0.5) porque cada amplitud individual vale 1/2", en="(0.5, 0.5) because each individual entry equals 1/2"),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Todo estado producto tiene exactamente un valor singular igual a 1 y el resto iguales a 0 (pureza Tr(ρ_A²) = 1).",
                        en="Every product state has exactly one singular value equal to 1 and all others equal to 0 (purity Tr(ρ_A²) = 1).",
                    ),
                ),
                QuizQuestion(
                    id="q3-kron-basis",
                    prompt=BiText(
                        es="En el orden binario estándar (|00⟩, |01⟩, |10⟩, |11⟩), ¿qué vector columna 4D representa |1⟩ ⊗ |0⟩ = |10⟩?",
                        en="In standard binary index order (|00⟩, |01⟩, |10⟩, |11⟩), which 4D column vector represents |1⟩ ⊗ |0⟩ = |10⟩?",
                    ),
                    options=[
                        BiText(es="[1, 0, 0, 0]ᵀ (primer vector base en el origen del registro)", en="[1, 0, 0, 0]ᵀ (first basis vector at register index zero)"),
                        BiText(es="[0, 1, 0, 0]ᵀ (posición del bitstring invertido |01⟩)", en="[0, 1, 0, 0]ᵀ (position of the reversed bitstring |01⟩)"),
                        BiText(es="[0, 0, 0, 1]ᵀ (último estado computacional |11⟩)", en="[0, 0, 0, 1]ᵀ (last computational basis state |11⟩)"),
                        BiText(es="[0, 0, 1, 0]ᵀ", en="[0, 0, 1, 0]ᵀ"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="En orden binario estándar (|00⟩, |01⟩, |10⟩, |11⟩), |10⟩ corresponde al índice 2 → [0, 0, 1, 0]ᵀ.",
                        en="In standard binary index order (|00⟩, |01⟩, |10⟩, |11⟩), |10⟩ sits at index 2 → [0, 0, 1, 0]ᵀ.",
                    ),
                    misconception_tag="little-endian",
                ),
                QuizQuestion(
                    id="q4-tensor-op",
                    prompt=BiText(
                        es="¿A qué equivale aplicar (A ⊗ B) sobre un estado producto (|u⟩ ⊗ |v⟩)?",
                        en="What does (A ⊗ B)(|u⟩ ⊗ |v⟩) simplify to?",
                    ),
                    options=[
                        BiText(es="(A|u⟩) ⊗ (B|v⟩)", en="(A|u⟩) ⊗ (B|v⟩)"),
                        BiText(es="(A + B)(|u⟩ ⊗ |v⟩) al sumar primero las matrices en bloque", en="(A + B)(|u⟩ ⊗ |v⟩) by summing the block operators first"),
                        BiText(es="(A|v⟩) ⊗ (B|u⟩) intercambiando el orden de los subsistemas", en="(A|v⟩) ⊗ (B|u⟩) after swapping subsystem ordering"),
                        BiText(es="(A * B)|u⟩ ⊗ |v⟩ usando el producto entrada por entrada", en="(A * B)|u⟩ ⊗ |v⟩ using elementwise multiplication"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Por la propiedad del producto mixto de Kronecker, los operadores locales actúan independientemente en cada subsistema.",
                        en="By the mixed-product property of Kronecker products, local operators act independently on their respective subsystems.",
                    ),
                    misconception_tag="matrix-elementwise-vs-matmul",
                ),
                QuizQuestion(
                    id="q5-bloch-multi",
                    prompt=BiText(
                        es="¿Por qué no es posible representar cualquier estado puro de 2 qubits simplemente dibujando dos flechas unitarias en dos esferas de Bloch separadas?",
                        en="Why can you NOT represent every 2-qubit pure state simply by drawing two unit arrows on two separate Bloch spheres?",
                    ),
                    options=[
                        BiText(es="Porque dos esferas solo tienen 4 ángulos reales y no capturan el entrelazamiento (6 parámetros reales)", en="Because two spheres hold only 4 real angles and miss entanglement (6 real parameters)"),
                        BiText(es="Porque la esfera de Bloch solo sirve para amplitudes reales sin parte imaginaria compleja", en="Because the Bloch sphere only works for real amplitudes with zero imaginary part"),
                        BiText(es="Porque cada qubit pierde su normalización unitaria en cuanto se añade un segundo registro al circuito", en="Because individual qubits lose unit normalization as soon as a second wire enters the circuit"),
                        BiText(es="Porque la regla de Born deja de aplicarse en dimensiones mayores que 2", en="Because Born's rule stops applying in Hilbert dimensions larger than 2"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Un estado puro en ℂ⁴ tiene 2(4)−2 = 6 grados de libertad reales, mientras que un producto de dos estados locales solo parametriza 2+2 = 4 ángulos.",
                        en="A pure state in ℂ⁴ has 2(4)−2 = 6 real degrees of freedom, whereas a product of two separate Bloch vectors only holds 2+2 = 4 angles.",
                    ),
                    misconception_tag="bloch-multi-qubit",
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si dibujamos el estado reducido de un solo qubit del par de Bell |Φ+⟩ = (|00⟩+|11⟩)/√2 dentro de su esfera de Bloch local, ¿dónde cae su vector?",
                        en="Tier 2 · If we plot the reduced single-qubit state of Bell pair |Φ+⟩ = (|00⟩+|11⟩)/√2 inside its local Bloch ball, where does its vector land?",
                    ),
                    tier2_options=[
                        BiText(es="En el polo norte |0⟩ con longitud unidad igual a 1", en="At the north pole |0⟩ with full unit Bloch length 1"),
                        BiText(es="En el ecuador |+⟩ apuntando a lo largo del eje +X", en="On the equator |+⟩ pointing along the +X axis"),
                        BiText(es="En el centro exacto (0, 0, 0), estado máximamente mixto I/2", en="At the exact origin (0, 0, 0), maximally mixed state I/2"),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="Al trazar un qubit del par de Bell, ρ_A = I/2 tiene vector de Bloch nulo r = (0,0,0) y pureza 1/2.",
                        en="Tracing out one qubit of a Bell pair leaves ρ_A = I/2, whose Bloch vector is (0,0,0) with purity 1/2.",
                    ),
                ),
                QuizQuestion(
                    id="q6-kron-trace",
                    prompt=BiText(
                        es="Dado el producto tensorial de dos matrices A = [[2, 0], [0, 1]] (Tr=3) y B = Z = [[1, 0], [0, -1]] (Tr=0), ¿cuánto vale Tr(A ⊗ B)?",
                        en="Given A = [[2, 0], [0, 1]] (Tr=3) and B = Z = [[1, 0], [0, -1]] (Tr=0), what is Tr(A ⊗ B)?",
                    ),
                    options=[
                        BiText(es="3, porque la traza de una matriz identidad o Z se suma a la traza de A", en="3, because the trace of A adds to the trace of B"),
                        BiText(es="−3, porque los autovalores positivos de A se multiplican por −1", en="−3, because positive eigenvalues of A multiply by −1"),
                        BiText(es="0, por multiplicatividad Tr(A ⊗ B) = Tr(A) · Tr(B) = 3 · 0", en="0, by multiplicativity Tr(A ⊗ B) = Tr(A) · Tr(B) = 3 · 0"),
                        BiText(es="6, equivalente al producto de dimensiones por la traza de A", en="6, equal to the subspace dimension times the trace of A"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="La traza del producto de Kronecker es el producto de las trazas: Tr(A⊗B) = Tr(A)·Tr(B) = 3·0 = 0.",
                        en="The trace of a Kronecker product equals the product of traces: Tr(A⊗B) = Tr(A)·Tr(B) = 3·0 = 0.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si calculas los cuatro autovalores de A ⊗ B (donde A tiene autovalores {2, 1} y Z tiene {+1, −1}), ¿cuál es su espectro completo?",
                        en="Tier 2 · What is the full 4-eigenvalue spectrum of A ⊗ B when A has eigenvalues {2, 1} and Z has {+1, −1}?",
                    ),
                    tier2_options=[
                        BiText(es="{+2, −2, +1, −1} (todos los productos posibles λ_j · μ_k)", en="{+2, −2, +1, −1} (all pairwise products λ_j · μ_k)"),
                        BiText(es="{3, 1, 2, 0} (sumando cada autovalor de A con los de Z)", en="{3, 1, 2, 0} (adding each eigenvalue of A to those of Z)"),
                        BiText(es="{2, 1, 0, 0} (conservando solo el espectro de A en la diagonal)", en="{2, 1, 0, 0} (retaining only A's spectrum on the diagonal)"),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Los autovalores de A⊗B son exactamente los productos λ_j μ_k, cuya suma vale (2−2+1−1) = 0.",
                        en="Eigenvalues of A⊗B are precisely all products λ_j μ_k, summing to (2−2+1−1) = 0.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-tensor-separable-c11",
                    prompt=BiText(
                        es="Considera un estado separable de 2 qubits sin normalizar con amplitudes $c_{{00}} = {c00}$, $c_{{01}} = {c01}$ y $c_{{10}} = {c10}$. Aplicando la condición de separabilidad $\\det(C) = c_{{00}} c_{{11}} - c_{{01}} c_{{10}} = 0$, ¿cuánto debe valer la cuarta amplitud $c_{{11}}$?",
                        en="Consider an unnormalized separable 2-qubit state with amplitudes $c_{{00}} = {c00}$, $c_{{01}} = {c01}$, and $c_{{10}} = {c10}$. Using the separability criterion $\\det(C) = c_{{00}} c_{{11}} - c_{{01}} c_{{10}} = 0$, what must the fourth amplitude $c_{{11}}$ equal?",
                    ),
                    unit="",
                    numeric_answer=0.30,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$c_{{11}} = ({c01} \\cdot {c10}) / {c00}$",
                        en="$c_{{11}} = ({c01} \\cdot {c10}) / {c00}$",
                    ),
                    explanation=BiText(
                        es="Para que la matriz $C$ tenga rango 1 ($\\det C = 0$), se requiere $c_{{11}} = c_{{01}} c_{{10}} / c_{{00}}$.",
                        en="For $C$ to have rank 1 ($\\det C = 0$), we need $c_{{11}} = c_{{01}} c_{{10}} / c_{{00}}$.",
                    ),
                    variants=[
                        NumericVariant(params={"c00": 0.5, "c01": 0.3, "c10": 0.5}, numeric_answer=0.30),
                        NumericVariant(params={"c00": 0.8, "c01": 0.4, "c10": 0.6}, numeric_answer=0.30),
                        NumericVariant(params={"c00": 0.4, "c01": 0.6, "c10": 0.2}, numeric_answer=0.30),
                    ],
                ),
                NumericQuestion(
                    id="num-tensor-schmidt-purity",
                    prompt=BiText(
                        es="Un estado bipartito normalizado ya viene dado en forma de Schmidt: $|\\Psi\\rangle_{{AB}} = \\sqrt{{{p}}}|00\\rangle + \\sqrt{{1 - {p}}}|11\\rangle$. Calcula la pureza $\\operatorname{{Tr}}(\\rho_A^2) = \\sigma_1^4 + \\sigma_2^4$ del subsistema $A$.",
                        en="A normalized bipartite state is given in Schmidt form: $|\\Psi\\rangle_{{AB}} = \\sqrt{{{p}}}|00\\rangle + \\sqrt{{1 - {p}}}|11\\rangle$. Compute the reduced-state purity $\\operatorname{{Tr}}(\\rho_A^2) = \\sigma_1^4 + \\sigma_2^4$ of subsystem $A$.",
                    ),
                    unit="",
                    numeric_answer=0.68,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$\\operatorname{{Tr}}(\\rho_A^2) = {p}^2 + (1 - {p})^2$",
                        en="$\\operatorname{{Tr}}(\\rho_A^2) = {p}^2 + (1 - {p})^2$",
                    ),
                    explanation=BiText(
                        es="Los autovalores de $\\rho_A = C C^\\dagger$ son $\\sigma_1^2 = {p}$ y $\\sigma_2^2 = 1 - {p}$, por lo que $\\operatorname{{Tr}}(\\rho_A^2) = {p}^2 + (1 - {p})^2$.",
                        en="The eigenvalues of $\\rho_A = C C^\\dagger$ are $\\sigma_1^2 = {p}$ and $\\sigma_2^2 = 1 - {p}$, yielding $\\operatorname{{Tr}}(\\rho_A^2) = {p}^2 + (1 - {p})^2$.",
                    ),
                    misconception_tag="purity-vs-trace",
                    variants=[
                        NumericVariant(params={"p": 0.8}, numeric_answer=0.68),
                        NumericVariant(params={"p": 0.5}, numeric_answer=0.50),
                        NumericVariant(params={"p": 0.9}, numeric_answer=0.82),
                    ],
                ),
                NumericQuestion(
                    id="num-tensor-ram-mib",
                    prompt=BiText(
                        es="Deseas almacenar en RAM el vector de estado puro completo de $n = {n}$ qubits usando precisión `complex128` ($16$ bytes por amplitud). ¿Cuántos MiB exactos ocupa ($2^{{{n}}} \\times 16 / 2^{{20}}$)?",
                        en="You want to store the full pure statevector of $n = {n}$ qubits in RAM using `complex128` ($16$ bytes per amplitude). How many exact MiB does it occupy ($2^{{{n}}} \\times 16 / 2^{{20}}$)?",
                    ),
                    unit="MiB",
                    numeric_answer=16.0,
                    tolerance=0.05,
                    formula_hint=BiText(
                        es="$2^{{{n} - 20}} \\times 16\\text{{ MiB}}$",
                        en="$2^{{{n} - 20}} \\times 16\\text{{ MiB}}$",
                    ),
                    explanation=BiText(
                        es="Como $1\\text{{ MiB}} = 2^{{20}}$ bytes y cada amplitud usa $16 = 2^4$ bytes, el consumo es $2^{{{n}+4-20}} = 2^{{{n}-16}}\\text{{ MiB}}$.",
                        en="Since $1\\text{{ MiB}} = 2^{{20}}$ bytes and each amplitude uses $16 = 2^4$ bytes, memory equals $2^{{{n}+4-20}} = 2^{{{n}-16}}\\text{{ MiB}}$.",
                    ),
                    misconception_tag="tensor-dimension-2n",
                    variants=[
                        NumericVariant(params={"n": 20}, numeric_answer=16.0),
                        NumericVariant(params={"n": 22}, numeric_answer=64.0),
                        NumericVariant(params={"n": 24}, numeric_answer=256.0),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Qiskit Textbook: Multiple Qubits and Entangled States",
                    authors_or_org="IBM Quantum Learning",
                    year=2025,
                    url="https://learning.quantum.ibm.com/course/basics-of-quantum-information/multiple-systems",
                ),
                Reference(
                    title="Quantum Computation and Quantum Information (Ch. 2.1.7: Tensor Products & Ch. 2.5: Schmidt Decomposition)",
                    authors_or_org="M. A. Nielsen & I. L. Chuang",
                    year=2010,
                    url="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE",
                ),
            ],
            tags=["tensor-product", "kronecker", "entanglement", "schmidt-svd", "separability"],
        ),
        Lesson(
            id="math-prob-complexity",
            track_id="core-math",
            order=5,
            title=BiText(
                es="Estadística de Shots, Lógica Reversible, Descomputación y Complejidad (P, NP, BPP, BQP)",
                en="Shot Statistics, Reversible Logic, Uncomputation & Complexity (P, NP, BPP, BQP)",
            ),
            summary=BiText(
                es="Capítulo completo de cátedra: varianza binomial y de observables de Pauli, cota de Hoeffding/Chernoff, principio de Landauer, compuertas reversibles Toffoli/Fredkin, truco compute-copy-uncompute de Bennett y jerarquía P ⊆ BPP ⊆ BQP ⊆ PP ⊆ PSPACE.",
                en="Full university chapter: binomial and Pauli observable variance, Hoeffding/Chernoff shot complexity, Landauer heat, reversible Toffoli/Fredkin logic, Bennett compute-copy-uncompute cleanup, and P ⊆ BPP ⊆ BQP ⊆ PP ⊆ PSPACE.",
            ),
            difficulty="intermediate",
            estimated_minutes=55,
            prerequisites=["math-tensor-products"],
            learning_objectives=[
                BiText(
                    es="Cuantificar la incertidumbre de muestreo σ = √(p(1-p)/N), varianza de Pauli y complejidad de shots por Hoeffding/Chernoff N ≥ (2/ε²)ln(2/δ).",
                    en="Quantify finite-shot sampling uncertainty σ = √(p(1-p)/N), Pauli observable variance, and Hoeffding/Chernoff shot complexity N ≥ (2/ε²)ln(2/δ).",
                ),
                BiText(
                    es="Explicar el límite termodinámico de Landauer, embeber circuitos clásicos mediante Toffoli/Fredkin y demostrar por qué la descomputación de Bennett preserva la interferencia.",
                    en="Explain Landauer's thermodynamic bound, embed classical logic using Toffoli/Fredkin gates, and prove why Bennett's uncomputation preserves quantum interference.",
                ),
                BiText(
                    es="Ubicar BQP respecto a P, BPP, NP, PP y PSPACE integrando el algoritmo de Shor, la cota inferior Ω(√N) de BBBV y la separación de oráculo Forrelation de Raz y Tal.",
                    en="Position BQP relative to P, BPP, NP, PP, and PSPACE using Shor's algorithm, the BBBV Ω(√N) lower bound, and the Raz-Tal Forrelation oracle separation.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Ruido de Shots, Varianza de Observables de Pauli y Cota de Hoeffding",
                        en="1. Shot Noise, Pauli Observable Variance & Hoeffding Sample Complexity",
                    ),
                    body=BiText(
                        es=(
                            "Incluso en un computador cuántico perfecto libre de ruido físico, la lectura proyectiva devuelve muestras aleatorias discretas (*shots*). "
                            "Si un circuito produce el bit `1` con probabilidad exacta $p$ y repetimos la ejecución $N$ veces independientes, el número de aciertos $K \\sim \\operatorname{Binomial}(N, p)$ entrega un estimador empírico $\\hat{p} = K/N$ con media $\\mathbb{E}[\\hat{p}] = p$, varianza $\\operatorname{Var}(\\hat{p}) = p(1-p)/N$ y desviación estándar $\\sigma_{\\hat{p}} = \\sqrt{p(1-p)/N}$. "
                            "Esta ley inversa cuadrática $1/\\sqrt{N}$ impone un costo severo en algoritmos variacionales (VQE, QAOA) y aprendizaje automático cuántico: reducir el error estadístico $10\\times$ exige multiplicar por **$100\\times$** el número de *shots*.\n\n"
                            "En la práctica experimental rara vez medimos un único bit aislado; estimamos el valor esperado $\\langle O \\rangle$ de un observable de Pauli $O \\in \\{X, Y, Z\\}^{\\otimes n}$ cuyos autovalores son $+1$ (bit `0`) y $-1$ (bit `1`). "
                            "Si la probabilidad de obtener $+1$ es $p$, entonces $\\langle O \\rangle = (+1)p + (-1)(1-p) = 2p - 1$, y su varianza por *shot* vale $\\operatorname{Var}(O) = \\langle O^2 \\rangle - \\langle O \\rangle^2 = 1 - \\langle O \\rangle^2$ (máxima en $\\langle O \\rangle = 0$ y nula en autoestados). "
                            "Al promediar $N$ *shots* independientes $O_1, \\dots, O_N \\in \\{-1, +1\\}$ mediante $\\hat{\\mu} = \\frac{1}{N}\\sum_{j=1}^N O_j$, ¿cuántos *shots* garantizan con probabilidad al menos $1 - \\delta$ que $|\\hat{\\mu} - \\langle O \\rangle| < \\varepsilon$ sin asumir gaussianidad?\n\n"
                            "La **desigualdad de Hoeffding** (forma acotada de la cota de Chernoff) para variables independientes en $[a, b] = [-1, +1]$ (rango $b - a = 2$) establece:\n\n"
                            "$$\\Pr\\left(|\\hat{\\mu} - \\langle O \\rangle| \\ge \\varepsilon\\right) \\le 2 \\exp\\!\\left(-\\frac{2 N \\varepsilon^2}{(b-a)^2}\\right) = 2 \\exp\\!\\left(-\\frac{N \\varepsilon^2}{2}\\right) \\le \\delta$$\n\n"
                            "Despejando $N$ obtenemos la fórmula maestra de presupuesto de *shots* en computación cuántica: $N \\ge \\frac{2}{\\varepsilon^2} \\ln(2/\\delta)$. "
                            "Mientras el error aditivo $\\varepsilon$ penaliza cuadráticamente ($1/\\varepsilon^2$), la confianza estadística $1 - \\delta$ solo cuesta un factor logarítmico $\\ln(2/\\delta)$: pasar de $95\\%$ a $99.9999\\%$ de certeza apenas multiplica los *shots* por un factor constante pequeño. "
                            "Asimismo, cuando un Hamiltoniano molecular $H = \\sum_{m=1}^M c_m P_m$ se descompone en $M$ cadenas de Pauli con pesos $c_m$, asignar óptimamente el número de *shots* $N_m \\propto |c_m| \\sqrt{\\operatorname{Var}(P_m)}$ minimiza la varianza total $\\sum_m c_m^2 \\operatorname{Var}(P_m)/N_m$, reduciendo en un orden de magnitud el costo de medición en VQE. "
                            "Finalmente, recuerda distinguir el **error estadístico por shots finitos** (que disminuye como $1/\\sqrt{N}$ al repetir la ejecución) del **sesgo sistemático por ruido físico** (decoherencia $T_1/T_2$ y errores de lectura), el cual no desaparece por más *shots* que recopiles a menos que apliques mitigación o corrección de errores."
                        ),
                        en=(
                            "Even on a faultless quantum processor free of physical decoherence, projective readout yields discrete random samples (*shots*). "
                            "If a circuit outputs bit `1` with exact probability $p$ and we repeat the run $N$ independent times, the count $K \\sim \\operatorname{Binomial}(N, p)$ produces an empirical estimator $\\hat{p} = K/N$ with mean $\\mathbb{E}[\\hat{p}] = p$, variance $\\operatorname{Var}(\\hat{p}) = p(1-p)/N$, and standard error $\\sigma_{\\hat{p}} = \\sqrt{p(1-p)/N}$. "
                            "This $1/\\sqrt{N}$ scaling creates a steep sampling bottleneck in variational algorithms (VQE, QAOA) and QML: shrinking statistical error by $10\\times$ demands **$100\\times$** as many shots.\n\n"
                            "In practice we typically estimate the expectation value $\\langle O \\rangle$ of a Pauli observable $O \\in \\{X, Y, Z\\}^{\\otimes n}$ with eigenvalues $+1$ and $-1$. "
                            "Writing $p$ for the $+1$ probability gives $\\langle O \\rangle = 2p - 1$, with single-shot variance $\\operatorname{Var}(O) = \\langle O^2 \\rangle - \\langle O \\rangle^2 = 1 - \\langle O \\rangle^2$ (peaking at $1$ when $\\langle O \\rangle = 0$ and vanishing on eigenstates). "
                            "When averaging $N$ independent outcomes $O_1, \\dots, O_N \\in \\{-1, +1\\}$ via $\\hat{\\mu} = \\frac{1}{N}\\sum_{j=1}^N O_j$, how many shots rigorously guarantee $|\\hat{\\mu} - \\langle O \\rangle| < \\varepsilon$ with failure probability at most $\\delta$?\n\n"
                            "**Hoeffding's inequality** (a bounded Chernoff tail bound) for independent random variables in $[a, b] = [-1, +1]$ (width $b - a = 2$) states:\n\n"
                            "$$\\Pr\\left(|\\hat{\\mu} - \\langle O \\rangle| \\ge \\varepsilon\\right) \\le 2 \\exp\\!\\left(-\\frac{2 N \\varepsilon^2}{(b-a)^2}\\right) = 2 \\exp\\!\\left(-\\frac{N \\varepsilon^2}{2}\\right) \\le \\delta$$\n\n"
                            "Solving for $N$ yields the universal quantum shot-budget rule: $N \\ge \\frac{2}{\\varepsilon^2} \\ln(2/\\delta)$. "
                            "Crucially, target precision $\\varepsilon$ enters quadratically as $1/\\varepsilon^2$, whereas confidence $1 - \\delta$ grows only logarithmically as $\\ln(2/\\delta)$: boosting confidence from $95\\%$ to $99.9999\\%$ costs only a modest constant multiplier. "
                            "In addition, when a molecular Hamiltonian $H = \\sum_{m=1}^M c_m P_m$ expands into $M$ Pauli terms, allocating shots optimally as $N_m \\propto |c_m| \\sqrt{\\operatorname{Var}(P_m)}$ minimizes total estimator variance $\\sum_m c_m^2 \\operatorname{Var}(P_m)/N_m$, cutting VQE measurement budgets dramatically. "
                            "Always distinguish **finite-shot statistical variance** (which shrinks cleanly as $1/\\sqrt{N}$ with more repetitions) from **hardware bias** caused by $T_1/T_2$ decoherence or readout asymmetry, which no amount of extra shots can cure without error mitigation or quantum error correction."
                        ),
                    ),
                    equations=[
                        r"\sigma_{\hat{p}} = \sqrt{\frac{p(1-p)}{N}}, \qquad \operatorname{Var}(\hat{O}) = \frac{1 - \langle O \rangle^2}{N}",
                        r"N_{\text{Hoeffding}} \ge \frac{2}{\varepsilon^2} \ln\!\left(\frac{2}{\delta}\right) \qquad (\text{para } O \in [-1, +1])",
                    ],
                    callout=BiText(
                        es="Para probabilidades Bernoulli en [0, 1] (rango b-a = 1), el factor 2 del numerador se convierte en 1/2: N ≥ (1/(2ε²))ln(2/δ). Para observables de Pauli en [-1, +1] (rango 2), aparece el 2 completo: N ≥ (2/ε²)ln(2/δ).",
                        en="For Bernoulli probabilities in [0, 1] (width b-a = 1), the prefactor is 1/(2ε²); for Pauli observables in [-1, +1] (width 2), the prefactor becomes 2/ε².",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-prob-hoeffding-shots",
                        prompt=BiText(
                            es="Por la cota de Hoeffding N ≥ (2/ε²)ln(2/δ) para un observable de Pauli en [−1, +1], ¿cuánto cambia el presupuesto mínimo de shots si reduces el error tolerado ε a la mitad (ε → ε/2)?",
                            en="Under Hoeffding's bound N ≥ (2/ε²)ln(2/δ) for a Pauli observable in [−1, +1], how does the required shot budget change if you halve the error tolerance ε (ε → ε/2)?",
                        ),
                        options=[
                            BiText(
                                es="Aumenta por un factor de 2× proporcionalmente al ancho del intervalo",
                                en="It increases by 2× proportionally to the interval width",
                            ),
                            BiText(
                                es="Aumenta por un factor de 4× porque N escala con 1/ε²",
                                en="It increases by 4× because N scales as 1/ε²",
                            ),
                            BiText(
                                es="Aumenta solo logarítmicamente en ln(2) ≈ 0.69× adicional",
                                en="It increases only logarithmically by an extra ln(2) ≈ 0.69×",
                            ),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="Al sustituir ε por ε/2 en 2/ε², obtenemos 2/(ε²/4) = 4 · (2/ε²): dividir el error por 2 cuadruplica los shots necesarios.",
                            en="Replacing ε with ε/2 in 2/ε² gives 2/(ε²/4) = 4 · (2/ε²): halving target error quadruples required shots.",
                        ),
                        misconception_tag="shot-noise",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Entropía de Shannon, Principio de Landauer y Lógica Reversible (Toffoli y Fredkin)",
                        en="2. Shannon Entropy, Landauer's Principle & Reversible Logic (Toffoli & Fredkin)",
                    ),
                    body=BiText(
                        es=(
                            "La incertidumbre de una distribución clásica discreta $\\{p_i\\}$ se cuantifica mediante la **entropía de Shannon** $H(X) = -\\sum_i p_i \\log_2 p_i$ (medida en bits). "
                            "Un resultado determinista ($p_0 = 1$) tiene $H = 0$ bits; una moneda justa ($p_0 = p_1 = 0.5$) posee $H = 1$ bit; y una distribución sesgada como $(0.8, 0.2)$ contiene menos sorpresa ($H \\approx 0.7219$ bits). "
                            "¿Qué ocurre físicamente cuando una puerta lógica clásica borra esa entropía?\n\n"
                            "Compuertas booleanas elementales como `AND(a, b)`, `OR(a, b)` o `NAND(a, b)` mapean $2$ bits de entrada hacia $1$ bit de salida: como existen $4$ entradas posibles y solo $2$ salidas, la función no es inyectiva y destruye información de manera irreversible (saber que `AND(a, b) = 0` no permite reconstruir cuál de las entradas `(0,0), (0,1), (1,0)` ocurrió). "
                            "En 1961, Rolf Landauer demostró mediante termodinámica estadística que borrar $1$ bit de información desconocida comprime el volumen del espacio de fases a la mitad y disipa inevitablemente al menos $Q \\ge k_B T \\ln 2$ julios de calor hacia el entorno (**Principio de Landauer**).\n\n"
                            "En computación cuántica, toda evolución unitaria $U^\\dagger U = I$ es estrictamente **biyectiva e invertible** ($U^{-1} = U^\\dagger$), por lo que resulta físicamente imposible implementar una puerta `AND` o `NAND` destructiva directamente. "
                            "La solución consiste en embeber cualquier función booleana $f(x)$ en una permutación reversible manteniendo intactas las entradas y sumando el resultado módulo $2$ sobre un cable auxiliar: $U_f: |x\\rangle|y\\rangle \\mapsto |x\\rangle|y \\oplus f(x)\\rangle$. "
                            "Dos compuertas clásicas reversibles de $3$ bits son universales para toda la computación booleana:\n"
                            "* **Compuerta de Toffoli (`CCX`)**: $|a, b, c\\rangle \\mapsto |a, b, c \\oplus (a \\land b)\\rangle$. Fijando $c = 0$ calcula `AND(a, b)` en el tercer cable; fijando $a = b = 1$ invierte $c$ (`NOT`); fijando $a = 1, c = 0$ copia $b$ en $c$ (`FANOUT` clásico); y fijando $c = 1$ ejecuta `NAND(a, b)`. Además es autoinversa: $\\text{CCX}^2 = I$.\n"
                            "* **Compuerta de Fredkin (`CSWAP`)**: $|a, b, c\\rangle \\mapsto$ intercambia $b \\leftrightarrow c$ si y solo si $a = 1$, conservando siempre el peso de Hamming (número de unos). Por ejemplo, fijando $b = 1, c = 0$ el cable central devuelve $a \\land 1 = a$ y el tercero copia cuando $a=1$, permitiendo construir multiplexores y sumadores completos conservativos sin disipación lógica interna; en física cuántica, Fredkin también implementa el **SWAP test** ($|\\langle\\psi|\\phi\\rangle|^2 = 2P(0)-1$) para medir solapamientos entre dos estados desconocidos."
                        ),
                        en=(
                            "The information uncertainty of a discrete classical distribution $\\{p_i\\}$ is measured by **Shannon entropy** $H(X) = -\\sum_i p_i \\log_2 p_i$ (in bits). "
                            "A deterministic outcome ($p_0 = 1$) has $H = 0$ bits; a fair coin ($p_0 = p_1 = 0.5$) carries $H = 1$ bit; and a skewed coin $(0.8, 0.2)$ holds less surprise ($H \\approx 0.7219$ bits). "
                            "What happens physically when a classical logic gate erases part of that entropy?\n\n"
                            "Standard Boolean gates such as `AND(a, b)`, `OR(a, b)`, and `NAND(a, b)` map $2$ input bits into $1$ output bit: because $4$ inputs collapse onto $2$ outputs, the map is many-to-one and destroys information irreversibly (observing `AND(a, b) = 0` cannot distinguish `(0,0)`, `(0,1)`, or `(1,0)`). "
                            "In 1961, Rolf Landauer proved from statistical mechanics that erasing $1$ bit of unknown information halves accessible phase-space volume and must dissipate at least $Q \\ge k_B T \\ln 2$ joules of heat (**Landauer's Principle**).\n\n"
                            "In quantum computing, every closed unitary gate $U^\\dagger U = I$ is strictly **bijective and invertible** ($U^{-1} = U^\\dagger$), so destructive `AND` or `NAND` gates cannot exist natively. "
                            "Instead, we embed any Boolean function $f(x)$ into a reversible permutation by keeping inputs intact and XORing the result onto a target wire: $U_f: |x\\rangle|y\\rangle \\mapsto |x\\rangle|y \\oplus f(x)\\rangle$. "
                            "Two 3-bit reversible primitives are universal for all classical computation:\n"
                            "* **Toffoli gate (`CCX`)**: $|a, b, c\\rangle \\mapsto |a, b, c \\oplus (a \\land b)\\rangle$. Setting $c = 0$ computes `AND(a, b)` on the third wire; setting $a = b = 1$ performs `NOT(c)`; setting $a = 1, c = 0$ performs classical `FANOUT` copying $b$ to $c$; and setting $c = 1$ yields `NAND(a, b)`. Crucially, Toffoli is self-inverse: $\\text{CCX}^2 = I$.\n"
                            "* **Fredkin gate (`CSWAP`)**: $|a, b, c\\rangle \\mapsto$ swaps $b \\leftrightarrow c$ if and only if $a = 1$, conserving Hamming weight (total count of `1`s) at every step. Using Fredkin gates, one can build conservative multiplexers and full adders with zero internal logical erasure; in quantum algorithms, controlled-SWAP is also the exact primitive behind the **SWAP test** ($|\\langle\\psi|\\phi\\rangle|^2 = 2P(0)-1$) for estimating overlaps between unknown quantum states."
                        ),
                    ),
                    equations=[
                        r"H(X) = -\sum_i p_i \log_2 p_i, \qquad Q_{\text{erase}} \ge k_B T \ln 2",
                        r"\text{CCX}|a, b, c\rangle = |a, b, c \oplus (a \cdot b)\rangle, \qquad \text{CCX}^2 = I",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="3. El Truco Compute-Copy-Uncompute de Bennett para Proteger la Interferencia",
                        en="3. Bennett's Compute-Copy-Uncompute Trick to Protect Quantum Interference",
                    ),
                    body=BiText(
                        es=(
                            "Embeber lógica clásica de forma reversible tiene una trampa cuántica sutil que arruina los algoritmos si no se limpia adecuadamente. "
                            "Un circuito clásico real de $f(x)$ utiliza decenas de bits auxiliares intermedios (*ancillas de trabajo*) que terminan almacenando resultados intermedios $g(x)$ dependientes de la entrada $x$ (llamados **basura computacional**, *garbage*). "
                            "Por tanto, una versión reversible ingenua produce el mapeo $V_f: |x\\rangle|0\\rangle_{\\text{ans}}|0\\rangle_{\\text{garb}} \\mapsto |x\\rangle|f(x)\\rangle_{\\text{ans}}|g(x)\\rangle_{\\text{garb}}$.\n\n"
                            "En una computadora clásica reversible puedes simplemente ignorar $|g(x)\\rangle$ al final. Pero en un computador cuántico sobre una superposición $\\sum_x \\alpha_x |x\\rangle$, dejar $|g(x)\\rangle$ entrelazado con $|x\\rangle$ **destruye por completo la interferencia**: si $g(x) \\neq g(x')$ para dos ramas distintas $x \\neq x'$, sus estados de basura son ortogonales ($\\langle g(x') | g(x) \\rangle = 0$), actuando igual que un detector de camino que impide que las amplitudes de $|x\\rangle$ y $|x'\\rangle$ se sumen o cancelen al aplicar $H^{\\otimes n}$ al final.\n\n"
                            "Charles Bennett descubrió en 1973 la solución elegante de tres etapas (**compute-copy-uncompute**), que consume apenas el doble de compuertas sin borrar ningún bit irreversiblemente:\n"
                            "1. **Compute ($V_f$)**: calculas $f(x)$ y la basura $g(x)$ en los registros auxiliares: $|x\\rangle|0\\rangle_{\\text{out}}|0\\rangle_{\\text{garb}} \\mapsto |x\\rangle|0\\rangle_{\\text{out}}|f(x), g(x)\\rangle$.\n"
                            "2. **Copy (`CNOT`)**: copias únicamente el bit de respuesta final $|f(x)\\rangle$ mediante una puerta `CNOT` hacia un qubit de salida limpio $|y\\rangle_{\\text{out}} \\mapsto |y \\oplus f(x)\\rangle_{\\text{out}}$.\n"
                            "3. **Uncompute ($V_f^\\dagger$)**: aplicas exactamente la secuencia inversa de $V_f$ en orden opuesto y con los adjuntos de sus compuertas. Como la `CNOT` hacia $|y\\rangle_{\\text{out}}$ no modificó los registros $|x\\rangle$ ni $|f(x), g(x)\\rangle$, $V_f^\\dagger$ deshace paso a paso toda la basura devolviendo los qubits auxiliares al estado factorizado $|0\\rangle_{\\text{garb}}$, dejando únicamente el oráculo limpio $|x\\rangle|y \\oplus f(x)\\rangle_{\\text{out}}|0\\rangle_{\\text{garb}}$. "
                            "Además, en el caso especial de evaluación de fase donde fijamos $|y\\rangle_{\\text{out}} = |-\\rangle$, este proceso limpio induce el famoso **retroceso de fase** (*phase kickback*) $U_{\\text{clean}}|x\\rangle|0\\rangle_{\\text{garb}}|-\\rangle = (-1)^{f(x)}|x\\rangle|0\\rangle_{\\text{garb}}|-\\rangle$, base directa de Deutsch-Jozsa, Bernstein-Vazirani, Simon y los oráculos de Grover. Si un compilador cuántico omite descomputar aunque sea un solo bit intermedio, ese qubit actúa como una traza de entorno que provoca decoherencia algorítmica instantánea sobre la superposición. "
                            "En algoritmos aritméticos grandes (como la exponenciación modular de Shor), existe además un equilibrio espacio-tiempo estudiado por Bennett mediante *juegos de guijarros* (*reversible pebbling*): es posible reducir drásticamente el número de qubits auxiliares reutilizando registros limpios mediante descomputaciones jerárquicas intermedias a cambio de un incremento polilogarítmico en la profundidad total de compuertas."
                        ),
                        en=(
                            "Reversibly embedding classical circuits hides a subtle quantum trap that breaks algorithms unless scratch wires are cleaned up. "
                            "A realistic circuit computing $f(x)$ allocates scratch bits (*work ancillas*) that end up holding intermediate values $g(x)$ correlated with input $x$ (called **computational garbage**). "
                            "A naive reversible implementation therefore performs $V_f: |x\\rangle|0\\rangle_{\\text{ans}}|0\\rangle_{\\text{garb}} \\mapsto |x\\rangle|f(x)\\rangle_{\\text{ans}}|g(x)\\rangle_{\\text{garb}}$.\n\n"
                            "On a classical reversible machine you could simply ignore $|g(x)\\rangle$ at the end. Inside a quantum superposition $\\sum_x \\alpha_x |x\\rangle$, leaving $|g(x)\\rangle$ entangled with $|x\\rangle$ **completely destroys interference**: whenever $g(x) \\neq g(x')$ for two distinct branches $x \\neq x'$, their garbage registers are orthogonal ($\\langle g(x') | g(x) \\rangle = 0$), acting exactly like a which-path detector that blocks amplitudes from adding or canceling under final $H^{\\otimes n}$ interference.\n\n"
                            "Charles Bennett solved this in 1973 with the three-stage **compute-copy-uncompute** pattern, costing only $2\\times$ gate depth with zero irreversible bit erasure:\n"
                            "1. **Compute ($V_f$)**: evaluate $f(x)$ and scratch data $g(x)$ into ancillas: $|x\\rangle|0\\rangle_{\\text{out}}|0\\rangle_{\\text{garb}} \\mapsto |x\\rangle|0\\rangle_{\\text{out}}|f(x), g(x)\\rangle$.\n"
                            "2. **Copy (`CNOT`)**: XOR only the final answer bit $|f(x)\\rangle$ via `CNOT` onto a clean output register $|y\\rangle_{\\text{out}} \\mapsto |y \\oplus f(x)\\rangle_{\\text{out}}$.\n"
                            "3. **Uncompute ($V_f^\\dagger$)**: run the reversed adjoint circuit $V_f^\\dagger$ on the input and scratch wires. Because the `CNOT` left $|x\\rangle$ and $|f(x), g(x)\\rangle$ intact, $V_f^\\dagger$ cleanly resets every scratch wire back to the factorized state $|0\\rangle_{\\text{garb}}$, producing the clean oracle $|x\\rangle|y \\oplus f(x)\\rangle_{\\text{out}}|0\\rangle_{\\text{garb}}$. "
                            "When $|y\\rangle_{\\text{out}}$ is initialized in $|-\\rangle$, this clean oracle produces exact **phase kickback** $U_{\\text{clean}}|x\\rangle|0\\rangle_{\\text{garb}}|-\\rangle = (-1)^{f(x)}|x\\rangle|0\\rangle_{\\text{garb}}|-\\rangle$, powering Deutsch-Jozsa, Bernstein-Vazirani, Simon, and Grover search. Omitting uncomputation on even one scratch qubit turns that wire into a which-path record that causes immediate algorithmic decoherence. "
                            "In large-scale quantum arithmetic (such as modular exponentiation inside Shor's algorithm), Bennett's **reversible pebbling** strategy trades gate depth against ancilla count, hierarchically uncomputing intermediate scratch registers early so clean qubits can be recycled across subroutines with only modest polylogarithmic circuit-depth overhead."
                        ),
                    ),
                    equations=[
                        r"U_{\text{clean}} = \left(V_f^\dagger \otimes I_{\text{out}}\right) \cdot \text{CNOT}_{\text{ans}\to\text{out}} \cdot \left(V_f \otimes I_{\text{out}}\right)",
                        r"U_{\text{clean}} |x\rangle|0\rangle_{\text{garb}}|y\rangle_{\text{out}} = |x\rangle|0\rangle_{\text{garb}}|y \oplus f(x)\rangle_{\text{out}}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Por Qué la Basura Cuántica |g(x)⟩ Destruye la Interferencia y Cómo Bennett la Restaura",
                            en="Formal Proof · Why Garbage Ancillas |g(x)⟩ Kill Interference and How Bennett Uncomputation Restores It",
                        ),
                        summary=BiText(
                            es="Comparación algebraica exacta de la probabilidad de observar |0⟩ tras Hadamard en un circuito estilo Deutsch con y sin descomputación.",
                            en="Exact algebraic comparison of P(|0⟩) after final Hadamard in a Deutsch-style interference test with and without uncomputation.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Retroceso de fase con basura |g(x)⟩ = |x⟩", en="Step 1 · Phase kickback with uncleaned garbage |g(x)⟩ = |x⟩"),
                                explanation=BiText(
                                    es="Considera f(x) = x sobre 1 qubit de entrada x ∈ {0, 1}, un qubit de fase en |−⟩ y un ancilla de basura que conserva |g(x)⟩ = |x⟩ sin descomputar.",
                                    en="Consider f(x) = x on 1 input qubit x ∈ {0, 1}, a phase target in |−⟩, and a garbage ancilla left uncleaned at |g(x)⟩ = |x⟩.",
                                ),
                                equation=r"|\Psi_{\text{dirty}}\rangle = \frac{1}{\sqrt{2}}\left(|0\rangle|g(0)\rangle - |1\rangle|g(1)\rangle\right)|-\rangle = \frac{|00\rangle - |11\rangle}{\sqrt{2}}|-\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Falla de interferencia al aplicar H al qubit de entrada", en="Step 2 · Interference failure when applying H to input qubit"),
                                explanation=BiText(
                                    es="Aplicamos H⊗I sobre el registro (entrada, basura). Como ⟨0|1⟩ = 0 en la basura, las amplitudes de |0⟩ y |1⟩ ya no se suman ni se cancelan: al medir el qubit 0 obtenemos 50/50 en vez de 100% |1⟩.",
                                    en="Apply H⊗I on (input, garbage). Since ⟨0|1⟩ = 0 on the garbage wire, input branches no longer interfere: measuring qubit 0 yields 50/50 instead of 100% |1⟩.",
                                ),
                                equation=r"(H \otimes I)\frac{|00\rangle - |11\rangle}{\sqrt{2}} = \frac{|00\rangle + |10\rangle - |01\rangle + |11\rangle}{2} \implies P_{\text{in}}(0) = \frac{1}{4}+\frac{1}{4} = 0.50",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Restauración total tras aplicar V_f† (Uncompute)", en="Step 3 · Full interference recovery after V_f† (Uncompute)"),
                                explanation=BiText(
                                    es="Al descomputar la basura hacia |0⟩ antes de H, el estado factoriza como |−⟩_in ⊗ |0⟩_garb; el Hadamard final enfoca el 100% en |1⟩_in.",
                                    en="Uncomputing the garbage wire back to |0⟩ prior to H factors the state into |−⟩_in ⊗ |0⟩_garb; the final Hadamard restores 100% probability on |1⟩_in.",
                                ),
                                equation=r"|\Psi_{\text{clean}}\rangle = \frac{|0\rangle - |1\rangle}{\sqrt{2}} \otimes |0\rangle_{\text{garb}}|-\rangle \xrightarrow{H_{\text{in}}} |1\rangle_{\text{in}}|0\rangle_{\text{garb}}|-\rangle \implies P_{\text{in}}(1) = 1.00",
                            ),
                        ],
                        takeaway=BiText(
                            es="La descomputación V_f† no es un detalle opcional de ahorro de qubits: es obligatoria para desentrelazar la basura y recuperar la coherencia de interferencia.",
                            en="Uncomputation V_f† is not merely qubit recycling: it is mandatory to disentangle scratch wires and enable interference.",
                        ),
                    ),
                    code_example=(
                        "import numpy as np\n"
                        "from qiskit import QuantumCircuit\n"
                        "from qiskit.quantum_info import Statevector\n\n"
                        "# Dirty Deutsch oracle (garbage qubit 1 not uncomputed)\n"
                        "qc_dirty = QuantumCircuit(3)\n"
                        "qc_dirty.x(2)\n"
                        "qc_dirty.h([0, 2])\n"
                        "qc_dirty.cx(0, 1)  # compute garbage g(x)=x\n"
                        "qc_dirty.cx(1, 2)  # phase kickback onto target |->\n"
                        "qc_dirty.h(0)\n"
                        "probs_dirty = Statevector.from_instruction(qc_dirty).probabilities([0])\n\n"
                        "# Clean Bennett oracle (uncompute qubit 1 via qc.cx(0, 1))\n"
                        "qc_clean = QuantumCircuit(3)\n"
                        "qc_clean.x(2)\n"
                        "qc_clean.h([0, 2])\n"
                        "qc_clean.cx(0, 1)\n"
                        "qc_clean.cx(1, 2)\n"
                        "qc_clean.cx(0, 1)  # uncompute garbage back to |0>\n"
                        "qc_clean.h(0)\n"
                        "probs_clean = Statevector.from_instruction(qc_clean).probabilities([0])\n"
                        "print('Dirty P(0), P(1):', np.round(probs_dirty, 4))\n"
                        "print('Clean P(0), P(1):', np.round(probs_clean, 4))\n"
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Interferencia con/sin Descomputación de Bennett y Convergencia de Hoeffding",
                            en="Worked Example · Interference With/Without Bennett Uncomputation & Hoeffding Shot Convergence",
                        ),
                        problem=BiText(
                            es="En el circuito de Deutsch para $f(x)=x$ usando un qubit de basura auxiliar `q1`, compara las probabilidades en `q0` sin descomputar vs. tras descomputar `q1`, y verifica numéricamente con un muestreador de *shots* cuántas muestras exige la cota de Hoeffding para $\\varepsilon = 0.05$, $\\delta = 0.02$.",
                            en="In a Deutsch circuit for $f(x)=x$ with scratch qubit `q1`, compare `q0` outcome probabilities without vs. with uncomputation of `q1`, and verify numerically how many shots Hoeffding's bound prescribes for $\\varepsilon = 0.05$, $\\delta = 0.02$.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Circuito sucio vs. circuito descomputado en Qiskit", en="Step 1 · Dirty vs. uncomputed circuit in Qiskit"),
                                explanation=BiText(
                                    es="Sin descomputar q1 tras CNOT(0→1) y CNOT(1→2), el estado es (|00⟩ − |11⟩)/√2 ⊗ |−⟩ y H(0) devuelve 50/50 en q0. Al añadir CNOT(0→1) antes de H(0), q1 vuelve a |0⟩ y q0 da 100% |1⟩.",
                                    en="Without uncomputing q1 after CNOT(0→1) and CNOT(1→2), the state is (|00⟩ − |11⟩)/√2 ⊗ |−⟩ and H(0) gives 50/50 on q0. Adding CNOT(0→1) before H(0) resets q1 to |0⟩ and yields 100% |1⟩ on q0.",
                                ),
                                equation=r"P_{\text{dirty}}(q_0=1) = 0.50 \quad \text{vs.} \quad P_{\text{clean}}(q_0=1) = 1.00",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Presupuesto de Hoeffding para ε = 0.05, δ = 0.02", en="Step 2 · Hoeffding shot budget for ε = 0.05, δ = 0.02"),
                                explanation=BiText(
                                    es="Sustituimos ε = 0.05 y δ = 0.02 en N ≥ (2/ε²)ln(2/δ): como 2/0.0025 = 800 y ln(100) ≈ 4.6052, hacen falta al menos 3685 shots.",
                                    en="Insert ε = 0.05 and δ = 0.02 into N ≥ (2/ε²)ln(2/δ): with 2/0.0025 = 800 and ln(100) ≈ 4.6052, at least 3685 shots suffice.",
                                ),
                                equation=r"N \ge \frac{2}{(0.05)^2} \ln\!\left(\frac{2}{0.02}\right) = 800 \ln(100) \approx 3684.14 \implies N = 3685",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Simulación empírica de varianza de Pauli", en="Step 3 · Empirical Pauli variance simulation"),
                                explanation=BiText(
                                    es="Para un observable con ⟨Z⟩ = 0.4, la varianza por shot es 1 − 0.4² = 0.84; con N = 3685 shots, σ = √(0.84/3685) ≈ 0.0151 < ε = 0.05, cumpliendo el margen de error con creces.",
                                    en="For a Pauli expectation ⟨Z⟩ = 0.4, single-shot variance is 1 − 0.4² = 0.84; at N = 3685 shots, σ = √(0.84/3685) ≈ 0.0151 ≪ ε = 0.05.",
                                ),
                                equation=r"\sigma_{\hat{Z}} = \sqrt{\frac{1 - 0.4^2}{3685}} \approx 0.0151",
                            ),
                        ],
                        result=BiText(
                            es="La descomputación restaura $P(q_0=1) = 1.00$ exacto frente al $0.50$ del circuito sucio, y $N = 3685$ *shots* garantiza $|\\hat{\\mu} - \\langle Z \\rangle| < 0.05$ con confianza $\\ge 98\\%$.",
                            en="Uncomputation restores exact $P(q_0=1) = 1.00$ vs. $0.50$ without cleanup, and $N = 3685$ shots guarantees $|\\hat{\\mu} - \\langle Z \\rangle| < 0.05$ at $\\ge 98\\%$ confidence.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import Statevector\n\n"
                            "qc_dirty = QuantumCircuit(3)\n"
                            "qc_dirty.x(2)\n"
                            "qc_dirty.h([0, 2])\n"
                            "qc_dirty.cx(0, 1)\n"
                            "qc_dirty.cx(1, 2)\n"
                            "qc_dirty.h(0)\n"
                            "p_dirty = Statevector.from_instruction(qc_dirty).probabilities([0])\n"
                            "assert np.allclose(p_dirty, [0.5, 0.5])\n\n"
                            "qc_clean = QuantumCircuit(3)\n"
                            "qc_clean.x(2)\n"
                            "qc_clean.h([0, 2])\n"
                            "qc_clean.cx(0, 1)\n"
                            "qc_clean.cx(1, 2)\n"
                            "qc_clean.cx(0, 1)\n"
                            "qc_clean.h(0)\n"
                            "p_clean = Statevector.from_instruction(qc_clean).probabilities([0])\n"
                            "assert np.allclose(p_clean, [0.0, 1.0])\n\n"
                            "eps, delta = 0.05, 0.02\n"
                            "n_hoeffding = math.ceil((2.0 / (eps ** 2)) * math.log(2.0 / delta))\n"
                            "assert n_hoeffding == 3685\n"
                            "rng = np.random.default_rng(42)\n"
                            "trials = 500\n"
                            "p_plus = 0.7\n"
                            "samples = rng.choice([1.0, -1.0], size=(trials, n_hoeffding), p=[p_plus, 1.0 - p_plus])\n"
                            "means = samples.mean(axis=1)\n"
                            "fail_rate = float(np.mean(np.abs(means - (2.0 * p_plus - 1.0)) >= eps))\n"
                            "assert fail_rate <= delta\n"
                            "print(f'Uncomputation verified: dirty={p_dirty[1]:.2f} vs clean={p_clean[1]:.2f}')\n"
                            "print(f'Hoeffding N={n_hoeffding}, empirical fail_rate={fail_rate:.4f} <= {delta}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Mapa de Complejidad: P, BPP, BQP, NP, PP, PSPACE y Separaciones de Oráculo",
                        en="4. Complexity Zoo: P, BPP, BQP, NP, PP, PSPACE & Oracle Separations",
                    ),
                    body=BiText(
                        es=(
                            "¿Qué problemas puede resolver eficientemente un computador cuántico universal libre de errores frente a las máquinas clásicas? La teoría de complejidad computacional organiza los problemas de decisión en clases rigurosas:\n"
                            "* **P** y **BPP**: problemas resolubles en tiempo polinomial $O(n^c)$ por una máquina determinista (**P**) o aleatorizada (**BPP**) con error acotado $< 1/3$ (amplificable a $2^{-k}$ mediante $O(k)$ repeticiones por cota de Chernoff).\n"
                            "* **BQP (*Bounded-Error Quantum Polynomial Time*)**: problemas resolubles mediante una familia uniforme de circuitos cuánticos de tamaño polinomial con error $< 1/3$. Claramente $\\text{P} \\subseteq \\text{BPP} \\subseteq \\text{BQP}$, ya que todo circuito clásico reversible se simula con compuertas de Toffoli y las monedas aleatorias se generan preparando $|+\\rangle$ y midiendo.\n"
                            "* **PP y PSPACE**: sabemos con certeza matemática que $\\text{BQP} \\subseteq \\text{PP} \\subseteq \\text{PSPACE}$. La inclusión $\\text{BQP} \\subseteq \\text{PSPACE}$ se demuestra sumando todas las trayectorias de Feynman $\\langle 0^n | U_T \\dots U_1 | 0^n \\rangle = \\sum_{x_1, \\dots, x_{T-1}} \\prod_t (U_t)_{x_t, x_{t-1}}$ recursivamente en memoria polinomial (¡aunque requiera tiempo exponencial, jamás necesita memoria exponencial!).\n\n"
                            "El algoritmo de **Shor** (factorización entera y logaritmo discreto) reside en **BQP** aprovechando la Transformada Cuántica de Fourier sobre grupos abelianos, mientras los mejores algoritmos clásicos conocidos exigen tiempo subexponencial. "
                            "Además, Ran Raz y Avishay Tal (STOC 2019 / Annals 2022) demostraron mediante el problema de **Forrelation** (decidir si un vector booleano está correlacionado con la transformada de Fourier de otro) que existe un oráculo relativo donde $\\text{BQP}^O \\not\\subseteq \\text{PH}^O$, separando lo cuántico de toda la jerarquía polinomial clásica.\n\n"
                            "Sin embargo, el consenso científico sostiene firmemente que $\\text{NP} \\not\\subseteq \\text{BQP}$: los computadores cuánticos **no** resuelven problemas NP-completos (como SAT o TSP) en tiempo polinomial. "
                            "El teorema **BBBV** (Bennett, Bernstein, Brassard y Vazirani, 1997) demostró que cualquier algoritmo cuántico de caja negra para búsqueda no estructurada sobre $N = 2^n$ elementos exige al menos $\\Omega(\\sqrt{N})$ consultas al oráculo (cota alcanzada exactamente por Grover, una aceleración cuadrática masiva pero todavía exponencial en $n$). "
                            "Por ello, la ventaja cuántica exponencial exige explotar **estructura matemática global** (periodicidad, simetría unitaria o dinámica hamiltoniana), nunca fuerza bruta paralela. "
                            "Incluso las demostraciones experimentales de supremacía cuántica (muestreo de circuitos aleatorios o *BosonSampling*) separan tareas de **muestreo** difíciles de simular clásicamente bajo conjeturas estándar de la jerarquía polinomial, complementando el mapa clásico-cuántico de decisiones en BQP. "
                            "Finalmente, conviene recordar que la definición formal de $\\text{BQP}$ exige uniformidad clásica del circuito (una máquina clásica polinomial debe poder generar la descripción de las puertas para tamaño $n$), evitando ocultar soluciones no computables en constantes del hardware."
                        ),
                        en=(
                            "Which problems can a fault-tolerant universal quantum computer solve efficiently compared to classical machines? Computational complexity theory orders decision problems into precise classes:\n"
                            "* **P** and **BPP**: problems solvable in polynomial time $O(n^c)$ on deterministic (**P**) or randomized (**BPP**) machines with error $< 1/3$ (boosted to $2^{-k}$ via $O(k)$ majority-vote repetitions under Chernoff's bound).\n"
                            "* **BQP (*Bounded-Error Quantum Polynomial Time*)**: problems decided by uniform polynomial-size quantum circuits with error $< 1/3$. Immediately $\\text{P} \\subseteq \\text{BPP} \\subseteq \\text{BQP}$, because Toffoli gates embed all classical logic reversibly and measuring $|+\\rangle$ supplies perfect coin flips.\n"
                            "* **PP and PSPACE**: it is rigorously proved that $\\text{BQP} \\subseteq \\text{PP} \\subseteq \\text{PSPACE}$. Specifically, $\\text{BQP} \\subseteq \\text{PSPACE}$ follows from evaluating Feynman's path integral $\\langle 0^n | U_T \\dots U_1 | 0^n \\rangle = \\sum_{x_1, \\dots, x_{T-1}} \\prod_t (U_t)_{x_t, x_{t-1}}$ depth-first using only polynomial scratch space (exponential time, never exponential memory).\n\n"
                            "**Shor's algorithm** places integer factoring and discrete logarithms inside **BQP** by extracting hidden subgroup periods via the Quantum Fourier Transform, whereas all known classical algorithms run in superpolynomial time. "
                            "Moreover, Ran Raz and Avishay Tal (STOC 2019 / Annals 2022) proved via the **Forrelation** problem (testing whether one Boolean function correlates with the Fourier transform of another) that there exists an oracle relative to which $\\text{BQP}^O \\not\\subseteq \\text{PH}^O$, separating BQP from the entire classical Polynomial Hierarchy.\n\n"
                            "Crucially, complexity theorists strongly conjecture $\\text{NP} \\not\\subseteq \\text{BQP}$: quantum computers do **not** solve NP-complete problems like SAT in polynomial time. "
                            "The **BBBV theorem** (Bennett, Bernstein, Brassard, Vazirani, 1997) proved that unstructured black-box search across $N = 2^n$ items requires at least $\\Omega(\\sqrt{N})$ quantum oracle queries (matched tightly by Grover's quadratic speedup, which remains exponential in $n$). "
                            "Exponential quantum speedups therefore demand **global algebraic or physical structure**, never brute-force parallelism. "
                            "Likewise, near-term quantum advantage experiments such as Random Circuit Sampling and BosonSampling separate **sampling** distributions from classical simulation under standard Polynomial Hierarchy assumptions, complementing decision-problem separations inside BQP. "
                            "Finally, remember that $\\text{BQP}$ requires *uniform* circuit families generated in polynomial classical time, ensuring that exponential advice or uncomputable answers are never smuggled into circuit descriptions. Together, these inclusions and oracle separations clarify why quantum computers are specialized interference engines rather than universal brute-force solvers: they excel on structured algebraic, Hamiltonian simulation, and sampling tasks while leaving unstructured NP-complete search exponential in problem size."
                        ),
                    ),
                    equations=[
                        r"\text{P} \subseteq \text{BPP} \subseteq \text{BQP} \subseteq \text{PP} \subseteq \text{PSPACE}, \qquad T_{\text{BBBV}}(N) = \Omega\!\left(\sqrt{N}\right)",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-prob-uncompute-myth",
                        prompt=BiText(
                            es="¿Por qué el teorema BBBV (cota inferior Ω(√N) en búsqueda no estructurada) refuta que BQP resuelva NP-completo por paralelismo cuántico?",
                            en="Why does the BBBV theorem (Ω(√N) lower bound on unstructured search) refute the claim that BQP solves NP-complete problems via quantum parallelism?",
                        ),
                        options=[
                            BiText(
                                es="Porque demuestra que probar N = 2ⁿ ramas sin estructura requiere al menos Ω(2ⁿ/²) consultas exponenciales",
                                en="Because it proves searching N = 2ⁿ unstructured branches still takes exponential Ω(2ⁿ/²) queries",
                            ),
                            BiText(
                                es="Porque demuestra que ninguna puerta cuántica puede evaluar funciones booleanas clásicas de manera reversible",
                                en="Because it proves no quantum gate can ever evaluate classical Boolean functions reversibly",
                            ),
                            BiText(
                                es="Porque sitúa la clase PSPACE estrictamente dentro de BPP y P para todo problema de búsqueda",
                                en="Because it collapses PSPACE strictly inside BPP and P for every search problem",
                            ),
                        ],
                        correct_index=0,
                        explanation=BiText(
                            es="Sin estructura algebraica adicional, la aceleración de √(2ⁿ) = 2ⁿ/² sigue siendo exponencial en n, impidiendo resolver búsqueda general NP-completa en tiempo polinomial.",
                            en="Without algebraic structure, √(2ⁿ) = 2ⁿ/² remains exponential in n, ruling out polynomial-time brute-force NP solving.",
                        ),
                        misconception_tag="parallelism-myth",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="deutsch_jozsa",
                title=BiText(
                    es="Experimento: Oráculo Reversible de Deutsch-Jozsa",
                    en="Experiment: Reversible Deutsch-Jozsa Oracle",
                ),
                instructions=BiText(
                    es="Ejecuta el circuito Deutsch-Jozsa en Circuit Studio y usa la barra Paso a Paso para observar cómo la interferencia destructiva elimina |00⟩ en una sola consulta.",
                    en="Run the Deutsch-Jozsa preset in Circuit Studio and step through gate by gate to see destructive interference suppress |00⟩ in one oracle query.",
                ),
                missions=[
                    LabMission(
                        id="mis-dj-shots",
                        title=BiText(
                            es="Misión · Verifica interferencia en oráculo reversible",
                            en="Mission · Verify Reversible Oracle Interference",
                        ),
                        poe_predict_prompt=BiText(
                            es="En el preset `deutsch_jozsa`, q2 es la ancilla preparada en |−⟩. Al medir los qubits de entrada q0 y q1 tras los Hadamards finales, ¿aparecerá el bitstring `00`?",
                            en="In `deutsch_jozsa`, q2 is the ancilla prepared in |−⟩. After the final Hadamards on q0 and q1, will bitstring `00` ever appear?",
                        ),
                        poe_predict_options=[
                            BiText(es="Sí, con 25% de probabilidad uniforme entre 00, 01, 10 y 11", en="Yes, with uniform 25% probability across 00, 01, 10, and 11"),
                            BiText(es="Sí, con 100% porque el circuito solo usa puertas Hadamard y CNOT", en="Yes, 100% because the circuit uses only Hadamard and CNOT gates"),
                            BiText(es="No (0%): el oráculo balanceado cancela por interferencia la amplitud de q0=0, q1=0", en="No (0%): the balanced oracle destructively cancels q0=0, q1=0 amplitude"),
                        ],
                        poe_predict_correct=2,
                        goal=BiText(
                            es="Carga `deutsch_jozsa`, simula con 1024 shots y confirma en el Histograma que nunca salen `000` ni `100` (q1q0 ≠ 00).",
                            en="Load `deutsch_jozsa`, simulate 1024 shots, and verify in the Histogram that neither `000` nor `100` (q1q0 = 00) appears.",
                        ),
                        verify_kind="circuit_state",
                        verify_params={"target_bitstring": "111", "min_prob": 0.45},
                        explain_prompt=BiText(
                            es="El retroceso de fase desde q2=|−⟩ dejó los estados de q0,q1 en |−⟩⊗|−⟩, haciendo imposible medir 00.",
                            en="Phase kickback from q2=|−⟩ rotated (q0,q1) into |−⟩⊗|−⟩, guaranteeing q1q0 ≠ 00.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-bqp-np",
                    prompt=BiText(
                        es="¿Cuál es el consenso actual de la teoría de complejidad respecto a BQP y NP?",
                        en="What is the current complexity theory consensus regarding BQP and NP?",
                    ),
                    options=[
                        BiText(es="BQP contiene por completo a toda la clase NP-completa gracias al paralelismo exponencial", en="BQP strictly contains the entire NP-complete class via exponential parallelism"),
                        BiText(es="BQP coincide exactamente con P en máquinas sin ruido físico ni decoherencia", en="BQP equals P when restricted to noiseless circuits without decoherence"),
                        BiText(es="P ⊆ BPP ⊆ BQP ⊆ PSPACE, pero NP y BQP se conjeturan incomparables", en="P ⊆ BPP ⊆ BQP ⊆ PSPACE, while NP and BQP are conjectured incomparable"),
                        BiText(es="BQP contiene por completo a toda la clase PSPACE mediante suma de caminos", en="BQP strictly contains the entire PSPACE complexity class via path summation"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Sabemos con certeza P ⊆ BPP ⊆ BQP ⊆ PP ⊆ PSPACE, y se conjetura que ni NP ⊆ BQP ni BQP ⊆ NP.",
                        en="It is proven that P ⊆ BPP ⊆ BQP ⊆ PP ⊆ PSPACE, while neither NP ⊆ BQP nor BQP ⊆ NP is believed to hold.",
                    ),
                    misconception_tag="parallelism-myth",
                    tier2_prompt=BiText(
                        es="Nivel 2 · ¿Cómo se demuestra que BQP ⊆ PSPACE sin usar memoria exponencial 2ⁿ?",
                        en="Tier 2 · How is BQP ⊆ PSPACE proved without allocating exponential 2ⁿ memory?",
                    ),
                    tier2_options=[
                        BiText(es="Sumando recursivamente cada trayectoria de Feynman en profundidad con espacio polinomial", en="Recursively summing each Feynman path depth-first using only polynomial space"),
                        BiText(es="Comprimiendo sin pérdida cualquier estado de n qubits en solo n amplitudes reales", en="Losslessly compressing any n-qubit state into just n real amplitudes"),
                        BiText(es="Reemplazando todas las compuertas unitarias por puertas de Hadamard diagonales", en="Replacing all unitary gates with diagonal Hadamard rotations"),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="La suma de caminos de Feynman evalúa una amplitud final acumulando productos de entradas en espacio polinomial (aunque en tiempo exponencial).",
                        en="Feynman path summation evaluates one output amplitude by accumulating path products in polynomial space (at exponential time cost).",
                    ),
                ),
                QuizQuestion(
                    id="q2-reversible-toffoli",
                    prompt=BiText(
                        es="¿Por qué la compuerta NAND clásica no puede usarse directamente como compuerta cuántica unitaria?",
                        en="Why can a classical NAND gate not serve directly as a unitary quantum gate?",
                    ),
                    options=[
                        BiText(es="Porque NAND no es universal en circuitos booleanos clásicos de múltiples entradas", en="Because NAND is not universal for multi-input classical Boolean circuits"),
                        BiText(es="Porque mapea 2 entradas a 1 salida (no es biyectiva ni invertible)", en="Because it maps 2 inputs to 1 output (non-bijective and non-invertible)"),
                        BiText(es="Porque requiere fases complejas imaginarias para distinguir sus dos salidas", en="Because it requires complex imaginary phases to separate its two output states"),
                        BiText(es="Porque viola el límite de Tsirelson en la desigualdad cuántica CHSH", en="Because it violates Tsirelson's bound in the quantum CHSH inequality"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Toda matriz unitaria es cuadrada e invertible (mismo número de cables de entrada que de salida y mapeo uno-a-uno).",
                        en="Every unitary operator must be square and bijective (preserving input-output dimension reversibly).",
                    ),
                    misconception_tag="unitary-vs-hermitian",
                ),
                QuizQuestion(
                    id="q3-landauer",
                    prompt=BiText(
                        es="Según el Principio de Landauer, ¿qué operación física disipa inevitablemente al menos k_B T ln(2) de calor?",
                        en="According to Landauer's Principle, which physical operation inevitably dissipates at least k_B T ln(2) of heat?",
                    ),
                    options=[
                        BiText(es="Aplicar cualquier compuerta unitaria reversible sobre un qubit aislado", en="Applying any reversible unitary gate to an isolated single qubit"),
                        BiText(es="Rotar continuamente la fase relativa mediante una puerta unitaria Rz(θ)", en="Continuously rotating relative phase with a unitary Rz(θ) gate"),
                        BiText(es="Aplicar una operación identidad sobre un estado puro |0⟩ conocido", en="Applying an identity operation on a known pure |0⟩ state"),
                        BiText(es="Borrar irreversiblemente 1 bit de información desconocida", en="Irreversibly erasing 1 bit of unknown classical information"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="El borrado lógico (ej. resetear un bit desconocido a 0 o colapsar 2 entradas a 1 salida) reduce el espacio de fases clásico y libera calor termodinámico.",
                        en="Irreversible bit erasure compresses phase-space entropy and must release at least k_B T ln(2) heat into the environment.",
                    ),
                ),
                QuizQuestion(
                    id="q4-shot-noise",
                    prompt=BiText(
                        es="Si mides una probabilidad p = 0.5 usando N = 100 shots y quieres reducir la desviación estándar estadística σ = √(p(1−p)/N) a la décima parte (10× menor), ¿cuántos shots necesitas?",
                        en="If you estimate p = 0.5 with N = 100 shots and want to shrink the sampling error σ = √(p(1−p)/N) by 10×, how many total shots are needed?",
                    ),
                    options=[
                        BiText(es="1.000 shots (10× más disparos)", en="1,000 shots (10× more shots)"),
                        BiText(es="10.000 shots (100× más disparos)", en="10,000 shots (100× more shots)"),
                        BiText(es="200 shots (2× más disparos)", en="200 shots (2× more shots)"),
                        BiText(es="100.000 shots (1000× más disparos)", en="100,000 shots (1000× more shots)"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Como σ escala con 1/√N, reducir el error por un factor 10 exige multiplicar N por 10² = 100 → 10.000 shots.",
                        en="Because shot noise scales as 1/√N, reducing standard error 10× requires 10² = 100× as many shots (10,000).",
                    ),
                    misconception_tag="shot-noise",
                    tier2_prompt=BiText(
                        es="Nivel 2 · En la cota de Hoeffding N ≥ (2/ε²)ln(2/δ), si mantienes fijo ε y refuerzas la confianza de δ = 0.02 a δ = 0.0002 (100× menos fallos), ¿cómo crece N?",
                        en="Tier 2 · In Hoeffding's bound N ≥ (2/ε²)ln(2/δ), if ε stays fixed while tightening confidence from δ = 0.02 to δ = 0.0002 (100× fewer failures), how does N grow?",
                    ),
                    tier2_options=[
                        BiText(es="Crece 100× linealmente con 1/δ como ocurre al reducir ε", en="It grows 100× linearly in 1/δ just like shrinking ε"),
                        BiText(es="Crece 10.000× cuadráticamente en (1/δ)²", en="It grows 10,000× quadratically in (1/δ)²"),
                        BiText(es="Apenas se duplica (de ln(100) ≈ 4.6 a ln(10000) ≈ 9.2)", en="It merely doubles (from ln(100) ≈ 4.6 to ln(10000) ≈ 9.2)"),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="La probabilidad de fallo δ aparece dentro del logaritmo natural ln(2/δ): pasar de 10⁻² a 10⁻⁴ solo duplica el logaritmo.",
                        en="Failure probability δ enters logarithmically via ln(2/δ): tightening from 10⁻² to 10⁻⁴ merely doubles the log factor.",
                    ),
                ),
                QuizQuestion(
                    id="q5-raz-tal",
                    prompt=BiText(
                        es="¿Qué separó el teorema de Raz y Tal mediante el problema de Forrelation?",
                        en="What separation did the Raz-Tal theorem establish via the Forrelation problem?",
                    ),
                    options=[
                        BiText(es="Demostró incondicionalmente que P = NP bajo un oráculo", en="Proved unconditionally that P = NP relative to an oracle"),
                        BiText(es="Probó que BQP contiene todos los problemas de PSPACE", en="Proved that BQP contains every problem in PSPACE"),
                        BiText(es="Mostró un oráculo donde BQP queda fuera de PH", en="Exhibited an oracle where BQP lies outside PH"),
                        BiText(es="Demostró que Shor no tiene ventaja sobre los métodos clásicos", en="Demonstrated that Shor gives no speedup over classical methods"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="El problema Forrelation separa BQP de toda la jerarquía polinomial clásica (PH) relativa a un oráculo.",
                        en="Forrelation separates BQP from the entire classical Polynomial Hierarchy (PH) relative to an oracle.",
                    ),
                ),
                QuizQuestion(
                    id="q6-bennett-uncompute",
                    prompt=BiText(
                        es="Al construir un oráculo cuántico V_f que produce basura auxiliar |g(x)⟩ distinta para cada rama |x⟩, ¿por qué debes aplicar V_f† (uncompute) tras copiar la respuesta?",
                        en="When building a quantum oracle V_f that leaves distinct scratch garbage |g(x)⟩ for each input branch |x⟩, why must you apply V_f† (uncompute) after copying the answer?",
                    ),
                    options=[
                        BiText(es="Porque si |g(x)⟩ queda entrelazado con |x⟩, ⟨g(x')|g(x)⟩ = 0 bloquea la interferencia", en="Because if |g(x)⟩ stays entangled with |x⟩, ⟨g(x')|g(x)⟩ = 0 blocks interference"),
                        BiText(es="Porque V_f no es unitaria hasta que se aplica V_f† exactamente dos veces sobre el registro de salida", en="Because V_f is non-unitary until V_f† runs twice over the output register"),
                        BiText(es="Porque la compuerta CNOT invierte la fase global e^{iπ} del registro completo salvo que se cancele", en="Because CNOT flips the global phase e^{iπ} of the entire register unless canceled"),
                        BiText(es="Porque el principio de Landauer prohíbe medir cualquier qubit auxiliar al finalizar el circuito", en="Because Landauer's principle forbids measuring any ancilla qubit at the end of a circuit"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Si las ramas |x⟩ y |x'⟩ quedan marcadas con basura ortogonal |g(x)⟩ ≠ |g(x')⟩, no pueden interferir bajo H⊗ⁿ. Descomputar con V_f† factoriza |0⟩_garb.",
                        en="If branches |x⟩ and |x'⟩ remain tagged with orthogonal garbage |g(x)⟩ ≠ |g(x')⟩, they cannot interfere under H⊗ⁿ. Uncomputing with V_f† restores factorized |0⟩_garb.",
                    ),
                    misconception_tag="phase-kickback",
                    tier2_prompt=BiText(
                        es="Nivel 2 · En el patrón compute-copy-uncompute de Bennett, ¿en qué orden exacto actúan las tres etapas?",
                        en="Tier 2 · In Bennett's compute-copy-uncompute pattern, in what exact order do the three stages execute?",
                    ),
                    tier2_options=[
                        BiText(es="Uncompute V_f† -> Copy CNOT -> Compute V_f sobre la entrada inicial", en="Uncompute V_f† -> Copy CNOT -> Compute V_f on the initial input"),
                        BiText(es="Compute V_f -> Uncompute V_f† -> Copy CNOT tras borrar las ancillas", en="Compute V_f -> Uncompute V_f† -> Copy CNOT after resetting ancillas"),
                        BiText(es="Compute V_f -> Copy CNOT hacia salida limpia -> Uncompute V_f†", en="Compute V_f -> Copy CNOT onto clean output -> Uncompute V_f†"),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="Primero calculas V_f, luego copias el bit de respuesta con CNOT a un registro limpio y finalmente aplicas V_f† para limpiar la basura manteniendo la respuesta intacta.",
                        en="First compute V_f, then copy the answer bit via CNOT onto a clean wire, and finally apply V_f† to clear scratch garbage while keeping the copied output.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-prob-shot-noise",
                    prompt=BiText(
                        es="Mides un qubit cuya probabilidad real de salir `1` vale $p = 0.50$. ¿Cuántos *shots* $N = p(1 - p) / \\sigma^2$ necesitas para alcanzar un error estándar binomial exacto $\\sigma = {sigma}$?",
                        en="You measure a qubit whose true `1` probability is $p = 0.50$. How many shots $N = p(1 - p) / \\sigma^2$ are needed to achieve an exact binomial standard error $\\sigma = {sigma}$?",
                    ),
                    unit="shots",
                    numeric_answer=100.0,
                    tolerance=1.0,
                    formula_hint=BiText(
                        es="$N = 0.25 / ({sigma})^2$",
                        en="$N = 0.25 / ({sigma})^2$",
                    ),
                    explanation=BiText(
                        es="Para $p = 0.5$, la varianza de un disparo vale $p(1-p) = 0.25$, por lo que $N = 0.25 / {sigma}^2$.",
                        en="At $p = 0.5$, single-shot variance equals $p(1-p) = 0.25$, giving $N = 0.25 / {sigma}^2$.",
                    ),
                    misconception_tag="shot-noise",
                    variants=[
                        NumericVariant(params={"sigma": 0.05}, numeric_answer=100.0),
                        NumericVariant(params={"sigma": 0.025}, numeric_answer=400.0),
                        NumericVariant(params={"sigma": 0.01}, numeric_answer=2500.0),
                    ],
                ),
                NumericQuestion(
                    id="num-prob-hoeffding-shots",
                    prompt=BiText(
                        es="Estimas el valor esperado $\\langle O \\rangle \\in [-1, +1]$ de un observable de Pauli. Según la cota de Hoeffding $N = \\frac{{2}}{{\\varepsilon^2}} \\ln\\!\\left(\\frac{{2}}{{\\delta}}\\right)$, calcula el número de *shots* (sin redondear o redondeado al entero) para tolerancia $\\varepsilon = {eps}$ y fallo $\\delta = {delta}$ (usa $\\ln(2/{delta}) = {lnval}$).",
                        en="You estimate a Pauli expectation $\\langle O \\rangle \\in [-1, +1]$. Using Hoeffding's bound $N = \\frac{{2}}{{\\varepsilon^2}} \\ln\\!\\left(\\frac{{2}}{{\\delta}}\\right)$, compute the shot count for tolerance $\\varepsilon = {eps}$ and failure probability $\\delta = {delta}$ (with $\\ln(2/{delta}) = {lnval}$).",
                    ),
                    unit="shots",
                    numeric_answer=3684.14,
                    tolerance=5.0,
                    formula_hint=BiText(
                        es="$N = (2 / {eps}^2) \\cdot {lnval}$",
                        en="$N = (2 / {eps}^2) \\cdot {lnval}$",
                    ),
                    explanation=BiText(
                        es="Sustituyendo en $\\frac{{2}}{{\\varepsilon^2}} \\ln(2/\\delta)$ obtenemos $(2 / {eps}^2) \\cdot {lnval}$.",
                        en="Plugging into $\\frac{{2}}{{\\varepsilon^2}} \\ln(2/\\delta)$ gives $(2 / {eps}^2) \\cdot {lnval}$.",
                    ),
                    misconception_tag="shot-noise",
                    variants=[
                        NumericVariant(params={"eps": 0.05, "delta": 0.02, "lnval": 4.6052}, numeric_answer=3684.16),
                        NumericVariant(params={"eps": 0.10, "delta": 0.20, "lnval": 2.3026}, numeric_answer=460.52),
                        NumericVariant(params={"eps": 0.05, "delta": 0.002, "lnval": 6.9078}, numeric_answer=5526.24),
                    ],
                ),
                NumericQuestion(
                    id="num-prob-shannon-entropy",
                    prompt=BiText(
                        es="Una fuente clásica binaria emite `0` con probabilidad $p = {p}$ y `1` con probabilidad $1 - p$. Calcula su entropía de Shannon $H(X) = -p \\log_2 p - (1-p) \\log_2(1-p)$ en bits.",
                        en="A binary classical source emits `0` with probability $p = {p}$ and `1` with probability $1 - p$. Compute its Shannon entropy $H(X) = -p \\log_2 p - (1-p) \\log_2(1-p)$ in bits.",
                    ),
                    unit="bits",
                    numeric_answer=1.0,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$H({p}) = -{p} \\log_2({p}) - (1-{p}) \\log_2(1-{p})$",
                        en="$H({p}) = -{p} \\log_2({p}) - (1-{p}) \\log_2(1-{p})$",
                    ),
                    explanation=BiText(
                        es="Evaluando $-p \\log_2 p - (1-p) \\log_2(1-p)$ para $p = {p}$ se obtiene la entropía en bits.",
                        en="Evaluating $-p \\log_2 p - (1-p) \\log_2(1-p)$ at $p = {p}$ gives the binary Shannon entropy in bits.",
                    ),
                    variants=[
                        NumericVariant(params={"p": 0.5}, numeric_answer=1.0),
                        NumericVariant(params={"p": 0.2}, numeric_answer=0.7219),
                        NumericVariant(params={"p": 0.1}, numeric_answer=0.4690),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Quantum Computing Since Democritus",
                    authors_or_org="Scott Aaronson",
                    year=2013,
                    url="https://www.scottaaronson.com/democritus/",
                ),
                Reference(
                    title="Oracle Separation of BQP and PH",
                    authors_or_org="Ran Raz & Avishay Tal (STOC / Annals of Math)",
                    year=2022,
                    url="https://epubs.siam.org/doi/10.1137/19M1261194",
                ),
            ],
            tags=["complexity", "bqp", "reversible-logic", "shot-noise", "uncomputation", "hoeffding"],
        ),
    ],
)
