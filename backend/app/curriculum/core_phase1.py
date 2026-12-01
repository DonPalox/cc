"""Core Phase 1: Quantum Mechanics Foundations, Entanglement, and Open Quantum Systems."""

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

CORE_PHASE1_TRACK = Track(
    id="core-qm",
    category="core",
    phase_order=1,
    title=BiText(
        es="Fase 1 · Mecánica Cuántica y Circuito Base",
        en="Phase 1 · Quantum Mechanics & Core Circuits",
    ),
    subtitle=BiText(
        es="Los 4 postulados, Esfera de Bloch, phase kickback, entrelazamiento, teletransportación y ruido T1/T2",
        en="The 4 postulates, Bloch sphere, phase kickback, entanglement, teleportation, and T1/T2 noise",
    ),
    description=BiText(
        es="Domina las leyes físicas que rigen un qubit aislado y múltiples qubits acoplados al entorno: desde los postulados de Dirac-von Neumann y el retroceso de fase hasta Bell, GHZ/W y matrices de densidad.",
        en="Master the physical laws governing single qubits, phase kickback, entangled registers (Bell, GHZ/W), teleportation, and open quantum systems with density matrices.",
    ),
    badge="PHASE 1",
    color_token="violet",
    prerequisites=["core-math"],
    lessons=[
        Lesson(
            id="qm-postulates-bloch",
            track_id="core-qm",
            order=1,
            title=BiText(
                es="Los 4 Postulados, Qubits y la Esfera de Bloch",
                en="The 4 Postulates, Qubits & the Bloch Sphere",
            ),
            summary=BiText(
                es="Capítulo completo de cátedra: axiomas de Dirac-von Neumann, espacio proyectivo CP¹, derivación de ρ = (I + r·σ)/2, geometría de ángulos mitad θ/2, solapamiento y estados mixtos r < 1.",
                en="Full university chapter: Dirac-von Neumann postulates, projective Hilbert space CP¹, derivation of ρ = (I + r·σ)/2, half-angle θ/2 geometry, state overlap, and mixed interior states r < 1.",
            ),
            difficulty="beginner",
            estimated_minutes=55,
            prerequisites=["math-prob-complexity"],
            learning_objectives=[
                BiText(
                    es="Formular los 4 postulados de Dirac-von Neumann y derivar el colapso proyectivo de Lüders en cualquier base ortonormal.",
                    en="Formulate the 4 Dirac-von Neumann postulates and apply projective Lüders measurement collapse across orthonormal bases.",
                ),
                BiText(
                    es="Derivar la correspondencia exacta entre cualquier estado de 1 qubit y su vector 3D r = (x, y, z) dentro o sobre la Esfera de Bloch.",
                    en="Derive the exact correspondence between any 1-qubit state and its 3D Bloch vector r = (x, y, z) on or inside the unit ball.",
                ),
                BiText(
                    es="Calcular probabilidades de transición entre dos estados puros mediante la fórmula geométrica (1 + r1·r2)/2.",
                    en="Compute transition probabilities between arbitrary pure states via the geometric overlap identity (1 + r1·r2)/2.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Los 4 Postulados Operativos de Dirac-von Neumann y Clases Proyectivas",
                        en="1. The 4 Operational Postulates of Dirac-von Neumann & Projective Rays",
                    ),
                    body=BiText(
                        es=(
                            "Toda la computación cuántica se apoya en cuatro axiomas experimentales que reemplazan las reglas de la física clásica cuando trabajamos con sistemas coherentes aislados y sus detectores:\n\n"
                            "**Postulado 1 (Espacio de Estados y Rayos Proyectivos):** Todo sistema físico aislado está completamente descrito por un vector unitario $|\\psi\\rangle$ (ket) en un espacio complejo de Hilbert $\\mathcal{H}$ equipado con producto interno $\\langle\\cdot|\\cdot\\rangle$. Para un único qubit, $\\mathcal{H} = \\mathbb{C}^2$ con base computacional ortonormal $\\{|0\\rangle, |1\\rangle\\}$. Un punto fundamental es que el estado físico real no distingue entre $|\\psi\\rangle$ y $e^{i\\gamma}|\\psi\\rangle$ para cualquier fase global $\\gamma \\in \\mathbb{R}$: ambos vectores generan idénticas estadísticas para todo observable concebible. Matemáticamente, el espacio de estados puros de 1 qubit no es todo $\\mathbb{C}^2$, sino el **espacio proyectivo complejo $\\mathbb{C}P^1$**, isomorfo geométricamente a la superficie de la esfera $S^2$.\n\n"
                            "**Postulado 2 (Evolución Unitaria en Sistemas Cerrados):** Entre instantes sin medición ni interacción disipativa con el entorno, la dinámica en tiempo discreto transforma el estado mediante un operador unitario $U$ ($U^\\dagger U = I$): $|\\psi'\\rangle = U|\\psi\\rangle$. En tiempo continuo bajo un Hamiltoniano hermítico $H(t)$, esta unitaria emerge integrando la ecuación de Schrödinger $i\\hbar \\frac{d}{dt}|\\psi(t)\\rangle = H(t)|\\psi(t)\\rangle$. Al ser unitaria, la evolución preserva la norma unidad, conserva productos internos y es siempre estrictamente reversible ($U^{-1} = U^\\dagger$).\n\n"
                            "**Postulado 3 (Medición Proyectiva y Regla de Born):** Una medición física viene caracterizada por un conjunto completo de proyectores ortogonales $\\{P_m\\}$ que satisfacen $P_m^\\dagger = P_m$, $P_m P_{m'} = \\delta_{mm'} P_m$ y completitud $\\sum_m P_m = I$. Al medir un estado normalizado $|\\psi\\rangle$, el resultado $m$ ocurre con probabilidad $p(m) = \\langle\\psi|P_m|\\psi\\rangle = \\|P_m|\\psi\\rangle\\|^2$. Condicionado a observar el resultado $m$, el estado post-medición actualiza instantáneamente mediante la **regla proyectiva de Lüders**:\n\n"
                            "$$|\\psi_{\\text{post}}\\rangle = \\frac{P_m |\\psi\\rangle}{\\sqrt{\\langle\\psi|P_m|\\psi\\rangle}}$$\n\n"
                            "En el caso particular de rango 1 ($P_m = |m\\rangle\\langle m|$), obtenemos $p(m) = |\\langle m|\\psi\\rangle|^2$ y el estado colapsa a $|m\\rangle$ (salvo fase global). Por ello, repetir inmediatamente una segunda medición en la misma base entrega el resultado $m$ con **100% de certeza**: el primer detector preparó activamente el autoestado $|m\\rangle$.\n\n"
                            "**Postulado 4 (Sistemas Compuestos):** El espacio de estados de múltiples subsistemas independientes $A$ y $B$ es el producto tensorial $\\mathcal{H}_{AB} = \\mathcal{H}_A \\otimes \\mathcal{H}_B$. Si $|\\psi\\rangle$ se escribe $\\cos(\\theta/2)|0\\rangle + e^{i\\phi}\\sin(\\theta/2)|1\\rangle$, ya hemos fijado la fase global eligiendo el coeficiente de $|0\\rangle$ real no negativo.\n\n"
                            "**Estructura geométrica de $\\mathbb{C}P^1$ y teorema de Stone:** al cocientar la esfera unitaria $S^3 \\subset \\mathbb{C}^2$ por el grupo de fases globales $U(1) = \\{e^{i\\gamma}\\}$, obtenemos la fibración de Hopf $S^1 \\hookrightarrow S^3 \\to S^2$, explicando por qué los rayos físicos forman una esfera bidimensional sin singularidades reales (los polos $\\theta=0$ y $\\theta=\\pi$ solo exhiben singularidad de coordenadas esféricas, jamás física). En paralelo, el Teorema de Stone establece una biyección entre Hamiltonianos hermíticos autoadjuntos $H$ y grupos unitarios continuos $U(t) = \\exp(-i H t / \\hbar)$: cada pulso de microondas o láser en un QPU implementa un Hamiltoniano dependiente del tiempo cuya integral temporal define la compuerta lógica.\n\n"
                            "**Generalización POVM e irreversibilidad de la lectura:** los proyectores ortogonales $\\{P_m\\}$ cubren mediciones proyectivas ideales de von Neumann; cuando el detector sufre ruido clásico o acoplamos qubits auxiliares, se generalizan a medidas positivas operatoriales (**POVM**) $\\{E_m = M_m^\\dagger M_m\\}$ con $\\sum_m E_m = I$ y actualización de Kraus condicional. A diferencia de la evolución unitaria reversible, cualquier medición informativa acopla el sistema al entorno macroscópico y obedece el principio de no-información sin perturbación: distinguir dos estados no ortogonales exige alterar necesariamente sus coherencias relativas."
                        ),
                        en=(
                            "All of quantum computation rests on four operational axioms replacing classical mechanics whenever we engineer coherent systems and read out detectors:\n\n"
                            "**Postulate 1 (State Space & Projective Rays):** Any isolated physical quantum system is completely specified by a unit vector $|\\psi\\rangle$ in a complex Hilbert space $\\mathcal{H}$ equipped with inner product $\\langle\\cdot|\\cdot\\rangle$. For a single qubit, $\\mathcal{H} = \\mathbb{C}^2$ spanned by the orthonormal computational basis $\\{|0\\rangle, |1\\rangle\\}$. Crucially, physical predictions cannot distinguish $|\\psi\\rangle$ from $e^{i\\gamma}|\\psi\\rangle$ for any global phase $\\gamma \\in \\mathbb{R}$, because every Born probability cancels $|e^{i\\gamma}|^2 = 1$. Therefore the space of pure 1-qubit states is not raw $\\mathbb{C}^2$ but **complex projective space $\\mathbb{C}P^1$**, geometrically identical to the 2-sphere $S^2$.\n\n"
                            "**Postulate 2 (Closed-System Unitary Evolution):** Between measurements or environmental coupling, closed dynamics evolves states via a unitary operator $U$ ($U^\\dagger U = I$): $|\\psi'\\rangle = U|\\psi\\rangle$. In continuous time under a Hermitian Hamiltonian $H(t)$, $U$ integrates the Schrödinger equation $i\\hbar \\frac{d}{dt}|\\psi(t)\\rangle = H(t)|\\psi(t)\\rangle$. Unitarity guarantees norm conservation, inner-product preservation, and exact invertibility ($U^{-1} = U^\\dagger$).\n\n"
                            "**Postulate 3 (Projective Measurement & Born Rule):** A projective measurement consists of orthogonal projectors $\\{P_m\\}$ obeying $P_m^\\dagger = P_m$, $P_m P_{m'} = \\delta_{mm'} P_m$, and completeness $\\sum_m P_m = I$. Outcome $m$ occurs with probability $p(m) = \\langle\\psi|P_m|\\psi\\rangle = \\|P_m|\\psi\\rangle\\|^2$, and conditioned on outcome $m$, the state updates via the **Lüders projection rule**:\n\n"
                            "$$|\\psi_{\\text{post}}\\rangle = \\frac{P_m |\\psi\\rangle}{\\sqrt{\\langle\\psi|P_m|\\psi\\rangle}}$$\n\n"
                            "For rank-1 projectors $P_m = |m\\rangle\\langle m|$, $p(m) = |\\langle m|\\psi\\rangle|^2$ and the state collapses onto $|m\\rangle$. Consequently, immediately repeating the same measurement returns $m$ with **100% probability**, because the first measurement actively projected out all orthogonal components.\n\n"
                            "**Postulate 4 (Composite Systems):** The joint state space of physical subsystems $A$ and $B$ is the tensor product $\\mathcal{H}_{AB} = \\mathcal{H}_A \\otimes \\mathcal{H}_B$. By choosing the coefficient of $|0\\rangle$ real and non-negative, every pure 1-qubit ray takes canonical form $\\cos(\\theta/2)|0\\rangle + e^{i\\phi}\\sin(\\theta/2)|1\\rangle$.\n\n"
                            "**Projective structure of $\\mathbb{C}P^1$ and Stone's theorem:** quotienting the unit 3-sphere $S^3 \\subset \\mathbb{C}^2$ by global $U(1)$ phases $e^{i\\gamma}$ produces the Hopf fibration $S^1 \\hookrightarrow S^3 \\to S^2$. Pure single-qubit states therefore reside smoothly on $S^2$ with zero physical singularities (coordinate ambiguity in $\\phi$ at $\\theta=0$ or $\\theta=\\pi$ carries no physical meaning). Simultaneously, Stone's theorem builds a canonical correspondence between self-adjoint Hamiltonians $H$ and strongly continuous one-parameter unitary groups $U(t) = \\exp(-i H t / \\hbar)$: every shaped microwave pulse or optical Raman sequence integrates a hardware control Hamiltonian $H(t)$ directly into a logical circuit operation.\n\n"
                            "**Generalized POVMs and information-disturbance tradeoff:** projective measurements $\\{P_m\\}$ generalize seamlessly to **Positive Operator-Valued Measures (POVMs)** $\\{E_m = M_m^\\dagger M_m\\}$ obeying $\\sum_m E_m = I$ whenever readout passes through noisy amplifiers or ancilla couplings (via Naimark dilation). Unlike closed unitary gates, informative measurement exchanges entropy with a macroscopic detector and obeys no-information-without-disturbance: attempting to extract partial knowledge about non-orthogonal states $|\\psi_1\\rangle, |\\psi_2\\rangle$ inevitably perturbs relative phase coherence."
                        ),
                    ),
                    equations=[
                        r"|\psi\rangle = \cos\left(\frac{\theta}{2}\right)|0\rangle + e^{i\phi}\sin\left(\frac{\theta}{2}\right)|1\rangle, \qquad \theta \in [0, \pi],\; \phi \in [0, 2\pi)",
                        r"\vec{r} = (x, y, z) = (\sin\theta\cos\phi,\; \sin\theta\sin\phi,\; \cos\theta)",
                    ],
                    callout=BiText(
                        es="¿Por qué θ/2 en vez de θ? En la Esfera de Bloch, dos estados ortogonales como |0⟩ (polo +Z, θ=0) y |1⟩ (polo -Z, θ=π) están separados por 180°, aunque en ℂ² formen 90°. Al girar π rad en el circuito físico, la esfera completa da media vuelta.",
                        en="Why θ/2 instead of θ? On the Bloch sphere, orthogonal states such as |0⟩ (+Z pole, θ=0) and |1⟩ (-Z pole, θ=π) sit 180° apart even though they sit at 90° in ℂ². That half-angle is the geometric signature of SU(2) spinors.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-bloch-halfangle",
                        prompt=BiText(
                            es="Dos estados puros de 1 qubit |ψ₁⟩ y |ψ₂⟩ son ortogonales (⟨ψ₁|ψ₂⟩ = 0). ¿Qué ángulo forman sus respectivos vectores r₁ y r₂ en la Esfera de Bloch 3D?",
                            en="Two pure 1-qubit states |ψ₁⟩ and |ψ₂⟩ are orthogonal (⟨ψ₁|ψ₂⟩ = 0). What angle separates their Bloch vectors r₁ and r₂ in 3D space?",
                        ),
                        options=[
                            BiText(es="90° (perpendiculares en ℝ³, tal como en un plano cartesiano convencional)", en="90° (perpendicular in ℝ³, matching standard Cartesian geometry)"),
                            BiText(es="180° (antípodas opuestas: r₂ = −r₁ sobre la esfera unitaria)", en="180° (antipodal points: r₂ = −r₁ on the unit sphere)"),
                            BiText(es="45° alrededor del plano ecuatorial XY debido al factor de fase relativa", en="45° within the equatorial XY plane due to relative phase wrapping"),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="Por la fórmula |⟨ψ₁|ψ₂⟩|² = (1 + r₁·r₂)/2, que sea 0 exige r₁·r₂ = −1, es decir vectores opuestos (180°): |0⟩ vs |1⟩, |+⟩ vs |−⟩, y |+i⟩ vs |−i⟩.",
                            en="By |⟨ψ₁|ψ₂⟩|² = (1 + r₁·r₂)/2, orthogonality forces r₁·r₂ = −1, meaning opposite poles (180° apart): |0⟩ vs |1⟩, |+⟩ vs |−⟩, and |+i⟩ vs |−i⟩.",
                        ),
                        misconception_tag="measurement-reversible",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Geometría de Pauli de la Esfera de Bloch y Bola Sólida Mixta",
                        en="2. Pauli Geometry of the Bloch Sphere & Mixed-State Interior Ball",
                    ),
                    body=BiText(
                        es=(
                            "La representación estándar de ket $|\\psi(\\theta, \\phi)\\rangle$ solo describe **estados puros** ($\\|\\vec{r}\\| = 1$, superficie de la esfera). Sin embargo, en un procesador cuántico real un qubit casi siempre pierde coherencia parcial por ruido térmico o por estar entrelazado con otro qubit que ignoramos. Para abarcar simultáneamente estados puros y mixtos debemos pasar al operador proyector / matriz densidad $\\rho = |\\psi\\rangle\\langle\\psi|$ y expandirlo en la base ortogonal de las cuatro matrices $2\\times 2$ $\\{I, X, Y, Z\\}$:\n\n"
                            "$$\\rho = \\frac{I + x X + y Y + z Z}{2} = \\frac{1}{2}\\begin{pmatrix} 1 + z & x - i y \\\\ x + i y & 1 - z \\end{pmatrix}$$\n\n"
                            "Observa la lectura física inmediata de cada componente del vector de Bloch $\\vec{r} = (x, y, z)$:\n"
                            "* **Las coordenadas son valores esperados de Pauli**: como $\\operatorname{Tr}(X\\rho) = x$, $\\operatorname{Tr}(Y\\rho) = y$ y $\\operatorname{Tr}(Z\\rho) = z$, la reconstrucción experimental de un estado desconocido (**tomografía de estado de 1 qubit**) consiste simplemente en medir múltiples *shots* en las bases $X$, $Y$ y $Z$ para estimar $(x, y, z)$ directamente.\n"
                            "* **Los 6 polos cardinales**: $+Z = |0\\rangle$, $-Z = |1\\rangle$, $+X = |+\\rangle$, $-X = |-\\rangle$, $+Y = |+i\\rangle$, $-Y = |-i\\rangle$.\n"
                            "* **El interior de la bola ($\\|\\vec{r}\\| < 1$)**: al calcular $\\operatorname{Tr}(\\rho^2) = \\frac{1}{2}(1 + x^2 + y^2 + z^2)$, exigiendo autovalores no negativos ($\\det \\rho \\ge 0 \\iff x^2 + y^2 + z^2 \\le 1$), vemos que todo estado mixto vive en el **interior estricto** de la esfera hasta llegar al origen $\\vec{r} = (0,0,0)$, donde $\\rho = I/2$ representa máxima incertidumbre con pureza mínima $0.5$.\n\n"
                            "**Geometría convexa, descomposición espectral y cota de Helstrom:** el espacio de matrices densidad de 1 qubit constituye una bola euclidiana convexa cerrada de radio unidad en $\\mathbb{R}^3$: los **estados puros** ($\\|\\vec{r}\\| = 1$) coinciden exactamente con los puntos extremos incapaces de expresarse como mezcla convexa no trivial $p \\rho_1 + (1-p)\\rho_2$. Diagonalizando cualquier punto interior $\\vec{r}$, los autovalores de $\\rho$ valen $\\lambda_{\\pm} = \\frac{1 \\pm \\|\\vec{r}\\|}{2}$ paralelos a la dirección $\\hat{r} = \\vec{r}/\\|\\vec{r}\\|$, su entropía lineal vale $1 - \\operatorname{Tr}(\\rho^2) = \\frac{1 - \\|\\vec{r}\\|^2}{2}$ y la distancia traza entre dos estados mide exactamente $D(\\rho_1, \\rho_2) = \\frac{1}{2}\\|\\vec{r}_1 - \\vec{r}_2\\|_2$. Por el Teorema de Helstrom, dicha distancia geométrica acota de forma exacta la máxima probabilidad de distinguir en un único experimento ambos estados: $p_{\\text{acierto}} = \\frac{1}{2} + \\frac{1}{4}\\|\\vec{r}_1 - \\vec{r}_2\\|_2$. En tomografía de laboratorio, estimar cada eje $(x, y, z)$ arrastra varianza binomial $\\sigma^2 \\le 1/N$, exigiendo alrededor de $3 \\times 10^4$ disparos totales para alcanzar resolución de $1\\%$ por coordenada.\n\n"
                            "**Conexión entre distancia traza, fidelidad de Uhlmann y ruido depolarizante:** en canales simétricos, reducir el vector de Bloch $\\vec{r} \\mapsto (1-p)\\vec{r}$ conserva invariante la dirección espectral pero contrae linealmente tanto la pureza como la distinguibilidad máxima de Helstrom. Comprender cómo cada coordenada de Pauli decae con distinta rapidez en el interior de la bola permite diagnosticar si un qubit sufre relajación longitudinal ($z$) o pérdida de fase transversal ($x, y$)."
                        ),
                        en=(
                            "The ket parameterization $|\\psi(\\theta, \\phi)\\rangle$ covers strictly **pure states** ($\\|\\vec{r}\\| = 1$, the outer sphere shell). In real quantum processors, however, a qubit frequently sits in a mixed state due to thermal decoherence or entanglement with an untraced partner. To handle both pure and mixed regimes cleanly, write the density operator $\\rho$ in the complete $2\\times 2$ Pauli operator basis $\\{I, X, Y, Z\\}$:\n\n"
                            "$$\\rho = \\frac{I + x X + y Y + z Z}{2} = \\frac{1}{2}\\begin{pmatrix} 1 + z & x - i y \\\\ x + i y & 1 - z \\end{pmatrix}$$\n\n"
                            "Notice the direct experimental meaning of $\\vec{r} = (x, y, z)$:\n"
                            "* **Coordinates equal Pauli expectations**: since $\\operatorname{Tr}(X\\rho) = x$, $\\operatorname{Tr}(Y\\rho) = y$, and $\\operatorname{Tr}(Z\\rho) = z$, full **1-qubit quantum state tomography** simply measures shot averages in the $X$, $Y$, and $Z$ bases to locate $(x, y, z)$ inside the ball.\n"
                            "* **The six cardinal poles**: $+Z = |0\\rangle$, $-Z = |1\\rangle$, $+X = |+\\rangle$, $-X = |-\\rangle$, $+Y = |+i\\rangle$, $-Y = |-i\\rangle$.\n"
                            "* **Interior mixed states ($\\|\\vec{r}\\| < 1$)**: positivity $\\det \\rho \\ge 0$ enforces $x^2 + y^2 + z^2 \\le 1$, matching purity $\\operatorname{Tr}(\\rho^2) = \\frac{1}{2}(1 + \\|\\vec{r}\\|^2)$. Decoherence shrinks $\\vec{r}$ toward the maximally mixed center $(0, 0, 0)$ where $\\rho = I/2$ and purity hits $0.5$.\n\n"
                            "**Convex geometry, spectral decomposition & Helstrom distinguishability:** the space of single-qubit density matrices forms a closed convex unit ball in $\\mathbb{R}^3$ whose extreme points are precisely the pure spherical boundary ($\\|\\vec{r}\\| = 1$), because pure projectors cannot decompose as convex mixtures $p\\rho_1 + (1-p)\\rho_2$. Diagonalizing any interior point yields eigenvalues $\\lambda_\\pm = (1 \\pm \\|\\vec{r}\\|)/2$ aligned along unit axis $\\hat{r} = \\vec{r}/\\|\\vec{r}\\|$, linear entropy $1 - \\operatorname{Tr}(\\rho^2) = (1 - \\|\\vec{r}\\|^2)/2$, and exact trace distance $D(\\rho_1, \\rho_2) = \\frac{1}{2}\\|\\vec{r}_1 - \\vec{r}_2\\|_2$. Remarkably, Helstrom's theorem links Euclidean distance inside the ball straight to physical quantum state discrimination: the optimal single-shot probability of identifying two equally likely states equals $\\frac{1}{2}(1 + D) = \\frac{1}{2} + \\frac{1}{4}\\|\\vec{r}_1 - \\vec{r}_2\\|_2$. In experimental state tomography, independent shot budgets along $X, Y, Z$ incur standard error $\\le 1/\\sqrt{N}$, requiring $\\sim 3 \\times 10^4$ calibrated shots for $1\\%$ vector precision.\n\n"
                            "**Linking trace distance, Uhlmann fidelity & depolarizing noise budgets:** for two pure or mixed states inside the Bloch ball, trace distance measures exact statistical distinguishability across all possible POVMs, whereas Uhlmann fidelity $F(\\rho_1, \\rho_2) = (\\operatorname{Tr}\\sqrt{\\sqrt{\\rho_1}\\rho_2\\sqrt{\\rho_1}})^2$ simplifies smoothly when one input is pure: $F(|\\psi\\rangle, \\rho) = \\frac{1}{2}(1 + \\vec{r}_\\psi \\cdot \\vec{r}_\\rho)$. Consequently, estimating circuit infidelity from Pauli tomography avoids full process matrix inversion whenever target states stay near the outer unit shell. Watching whether $\\vec{r}$ shrinks uniformly toward the center (depolarizing noise), slides asymmetrically toward $+Z$ ($T_1$ amplitude relaxation), or collapses onto the $Z$ axis ($T_2^*$ dephasing) provides an immediate physical fingerprint of dominant hardware decoherence mechanisms during QPU calibration."
                        ),
                    ),
                    equations=[
                        r"\rho = \frac{I + x X + y Y + z Z}{2}, \qquad (x, y, z) = (\langle X \rangle, \langle Y \rangle, \langle Z \rangle), \qquad \operatorname{Tr}(\rho^2) = \frac{1 + \|\vec{r}\|^2}{2}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Proyector Bloch |ψ⟩⟨ψ| y Fórmula de Solapamiento (1 + r₁·r₂)/2",
                            en="Formal Proof · Bloch Projector |ψ⟩⟨ψ| & Overlap Identity (1 + r₁·r₂)/2",
                        ),
                        summary=BiText(
                            es="Cómo nacen trigonométricamente (x, y, z) al construir |ψ⟩⟨ψ| y por qué la probabilidad entre dos estados puros depende solo del producto punto 3D de sus vectores Bloch.",
                            en="How (x, y, z) emerge trigonometrically from |ψ⟩⟨ψ| and why transition probability equals (1 + r₁·r₂)/2.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Producto externo |ψ⟩⟨ψ| en ángulos mitad", en="Step 1 · Half-angle outer product |ψ⟩⟨ψ|"),
                                explanation=BiText(
                                    es="Calculamos |ψ⟩⟨ψ| para |ψ⟩ = cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩ aplicando identidades del ángulo doble: cos²(θ/2) = (1 + cos θ)/2, sin²(θ/2) = (1 − cos θ)/2 y 2 cos(θ/2)sin(θ/2) = sin θ.",
                                    en="Expand |ψ⟩⟨ψ| for |ψ⟩ = cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩ using double-angle formulas: cos²(θ/2) = (1 + cos θ)/2, sin²(θ/2) = (1 − cos θ)/2, and 2 cos(θ/2)sin(θ/2) = sin θ.",
                                ),
                                equation=r"|\psi\rangle\langle\psi| = \frac{1}{2}\begin{pmatrix} 1 + \cos\theta & e^{-i\phi}\sin\theta \\ e^{i\phi}\sin\theta & 1 - \cos\theta \end{pmatrix}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Identificación en la base de Pauli {I, X, Y, Z}", en="Step 2 · Matching entries to Pauli basis {I, X, Y, Z}"),
                                explanation=BiText(
                                    es="Sustituimos e^{±iφ} = cos φ ± i sin φ y comparamos con ½(I + xX + yY + zZ) = ½[[1+z, x−iy], [x+iy, 1−z]], recuperando x = sinθ cosφ, y = sinθ sinφ, z = cosθ.",
                                    en="Expand e^{±iφ} = cos φ ± i sin φ and compare against ½[[1+z, x−iy], [x+iy, 1−z]], recovering x = sinθ cosφ, y = sinθ sinφ, z = cosθ identically.",
                                ),
                                equation=r"\rho = \frac{1}{2}\big(I + (\sin\theta\cos\phi)X + (\sin\theta\sin\phi)Y + (\cos\theta)Z\big)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Producto interno |⟨ψ₁|ψ₂⟩|² = Tr(ρ₁ ρ₂)", en="Step 3 · Inner product |⟨ψ₁|ψ₂⟩|² = Tr(ρ₁ ρ₂)"),
                                explanation=BiText(
                                    es="Usando Tr(σ_j σ_k) = 2 δ_{jk} y Tr(σ_j) = 0 para Pauli X, Y, Z, calculamos la traza del producto de dos matrices densidad puras.",
                                    en="Using Tr(σ_j σ_k) = 2 δ_{jk} and Tr(σ_j) = 0 for Paulis X, Y, Z, take the trace of two pure density operators.",
                                ),
                                equation=r"|\langle\psi_1|\psi_2\rangle|^2 = \operatorname{Tr}(\rho_1 \rho_2) = \frac{1}{4}\operatorname{Tr}(I + (\vec{r}_1\cdot\vec{r}_2)I) = \frac{1 + \vec{r}_1\cdot\vec{r}_2}{2}",
                            ),
                        ],
                        takeaway=BiText(
                            es="La geometría 3D en la Esfera de Bloch es exacta: si mides un estado r₁ en una base orientada según r₂, la probabilidad de éxito depende únicamente del coseno del ángulo γ entre ambos vectores: P = cos²(γ/2) = (1 + cos γ)/2.",
                            en="3D Bloch geometry is exact: measuring state r₁ along basis axis r₂ succeeds with probability cos²(γ/2) = (1 + cos γ)/2, explaining why γ=90° gives 50% and γ=180° gives 0%.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Resuelto: De Ángulos Bloch a Tomografía Pauli y Solapamiento",
                        en="3. Worked Example: From Bloch Angles to Pauli Tomography & State Overlap",
                    ),
                    body=BiText(
                        es=(
                            "Pongamos en práctica ambas herramientas sobre un estado concreto fuera de los ejes cardinales: toma $\\theta = \\frac{\\pi}{3}$ ($60^\\circ$) y $\\phi = \\frac{\\pi}{2}$ ($90^\\circ$).\n"
                            "1. **Vector de amplitudes**: $\\alpha = \\cos(\\frac{\\pi}{6}) = \\frac{\\sqrt{3}}{2} \\approx 0.8660$, $\\beta = e^{i\\pi/2}\\sin(\\frac{\\pi}{6}) = \\frac{i}{2} = 0.5i$. Verificamos normalización: $\\frac{3}{4} + \\frac{1}{4} = 1$.\n"
                            "2. **Coordenadas Bloch 3D**: $x = \\sin(\\frac{\\pi}{3})\\cos(\\frac{\\pi}{2}) = 0$, $y = \\frac{\\sqrt{3}}{2}\\cdot 1 \\approx 0.8660$, $z = \\cos(\\frac{\\pi}{3}) = 0.50$.\n"
                            "3. **Predicción de mediciones en $Z$ e $Y$**: en $Z$ esperamos $P(0) = \\frac{1 + z}{2} = 0.75$ y $P(1) = \\frac{1 - z}{2} = 0.25$. En cambio, al proyectar sobre $|+i\\rangle$ (vector $\\vec{r}_2 = (0, 1, 0)$), la fórmula geométrica predice instantáneamente:\n"
                            "$$P(+i) = \\frac{1 + \\vec{r}\\cdot\\vec{r}_2}{2} = \\frac{1 + 0.8660}{2} \\approx 0.9330$$\n\n"
                            "4. **Verificación cruzada triple (amplitudes, proyector de traza y rotación activa):** podemos contrastar directamente este resultado proyectando el ket sobre $|+i\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + i|1\\rangle)$: $\\langle +i | \\psi \\rangle = \\frac{1}{\\sqrt{2}}(\\frac{\\sqrt{3}}{2} - i\\frac{i}{2}) = \\frac{\\sqrt{3}+1}{2\\sqrt{2}}$, cuyo cuadrado vale $\\frac{4 + 2\\sqrt{3}}{8} = \\frac{2+\\sqrt{3}}{4} \\approx 0.933013$. De manera equivalente mediante traza matricial con el proyector $P_{+i} = \\frac{1}{2}(I + Y)$ y $\\rho = \\frac{1}{2}(I + \\frac{\\sqrt{3}}{2}Y + \\frac{1}{2}Z)$, la ortogonalidad de Pauli cancela $Y\\cdot I$ y $Y\\cdot Z$ dejando $\\operatorname{Tr}(P_{+i}\\rho) = \\frac{1}{2}(1 + \\frac{\\sqrt{3}}{2}) \\approx 0.933013$. En un procesador real que únicamente mide en el eje computacional $Z$, implementar esta lectura exige anteponer las rotaciones `qc.sdg(0); qc.h(0)` para mapear el eje $+Y$ sobre $+Z$ antes del detector dispersivo."
                        ),
                        en=(
                            "Let us work through a concrete off-axis example at $\\theta = \\frac{\\pi}{3}$ ($60^\\circ$) and $\\phi = \\frac{\\pi}{2}$ ($90^\\circ$).\n"
                            "1. **Ket amplitudes**: $\\alpha = \\cos(\\frac{\\pi}{6}) = \\frac{\\sqrt{3}}{2} \\approx 0.8660$, $\\beta = e^{i\\pi/2}\\sin(\\frac{\\pi}{6}) = 0.5i$. Normalization holds: $0.75 + 0.25 = 1$.\n"
                            "2. **3D Bloch coordinates**: $x = \\sin(\\frac{\\pi}{3})\\cos(\\frac{\\pi}{2}) = 0$, $y = \\frac{\\sqrt{3}}{2} \\approx 0.8660$, $z = 0.50$.\n"
                            "3. **Measurements along $Z$ vs. $Y$**: Z readout yields $P(0) = \\frac{1+z}{2} = 0.75$ and $P(1) = 0.25$, while projecting onto $|+i\\rangle$ ($\\vec{r}_2 = (0, 1, 0)$) instantaneously gives $P(+i) = \\frac{1 + \\vec{r}\\cdot\\vec{r}_2}{2} = \\frac{1 + \\sqrt{3}/2}{2} \\approx 0.9330$.\n\n"
                            "4. **Triple cross-check (ket projection, density trace & active basis rotation):** we verify the exact same probability by evaluating the ket bracket with $|+i\\rangle = (|0\\rangle + i|1\\rangle)/\\sqrt{2}$: $\\langle +i | \\psi \\rangle = \\frac{1}{\\sqrt{2}}(\\frac{\\sqrt{3}}{2} - i\\frac{i}{2}) = \\frac{\\sqrt{3}+1}{2\\sqrt{2}}$, whose squared norm equals $\\frac{4 + 2\\sqrt{3}}{8} = \\frac{2+\\sqrt{3}}{4} \\approx 0.933013$. Using operators directly, $\\operatorname{Tr}(P_{+i}\\rho) = \\frac{1}{4}\\operatorname{Tr}((I+Y)(I + \\frac{\\sqrt{3}}{2}Y + \\frac{1}{2}Z)) = \\frac{1}{2}(1 + \\frac{\\sqrt{3}}{2})$ because $\\operatorname{Tr}(Y)=\\operatorname{Tr}(Z)=\\operatorname{Tr}(YZ)=0$. Notice also how physical QPU hardware, which measures strictly along the computational $Z$ axis, executes $Y$-basis tomography by prepending `qc.sdg(0); qc.h(0)` to rotate $|+i\\rangle \\mapsto |0\\rangle$ right before dispersive readout."
                        ),
                    ),
                    equations=[
                        r"|\psi\rangle = \frac{\sqrt{3}}{2}|0\rangle + \frac{i}{2}|1\rangle \implies \vec{r} = \left(0,\; \frac{\sqrt{3}}{2},\; \frac{1}{2}\right),\qquad P(+i) = \frac{1 + \sqrt{3}/2}{2} \approx 0.9330",
                    ],
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Verificación Bloch-Tomografía y Solapamiento en Qiskit / NumPy",
                            en="Worked Example · Bloch Tomography & Geometric Overlap in Qiskit / NumPy",
                        ),
                        problem=BiText(
                            es="Prepara $|\\psi(\\pi/3, \\pi/2)\\rangle = R_z(\\pi/2)R_y(\\pi/3)|0\\rangle$ en Qiskit, reconstruye $(x, y, z) = (\\langle X\\rangle, \\langle Y\\rangle, \\langle Z\\rangle)$ y verifica que tanto $|\\langle +i|\\psi\\rangle|^2$ como $(1 + \\vec{r}\\cdot\\vec{r}_{+i})/2$ coincidan en $\\approx 0.9330$.",
                            en="Prepare $|\\psi(\\pi/3, \\pi/2)\\rangle = R_z(\\pi/2)R_y(\\pi/3)|0\\rangle$ in Qiskit, extract $(x, y, z) = (\\langle X\\rangle, \\langle Y\\rangle, \\langle Z\\rangle)$, and verify that $|\\langle +i|\\psi\\rangle|^2$ equals $(1 + \\vec{r}\\cdot\\vec{r}_{+i})/2 \\approx 0.9330$.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Preparación con Ry(θ) y Rz(φ)", en="Step 1 · State preparation with Ry(θ) and Rz(φ)"),
                                explanation=BiText(
                                    es="Ry(pi/3) sobre |0⟩ produce cos(pi/6)|0⟩ + sin(pi/6)|1⟩; luego Rz(pi/2) introduce fase relativa e^{i pi/2} = +i (salvo fase global e^{-i pi/4}).",
                                    en="Ry(pi/3)|0⟩ yields cos(pi/6)|0⟩ + sin(pi/6)|1⟩; Rz(pi/2) attaches relative phase e^{i pi/2} = +i (up to global e^{-i pi/4}).",
                                ),
                                equation=r"R_z(\pi/2) R_y(\pi/3)|0\rangle \equiv \frac{\sqrt{3}}{2}|0\rangle + \frac{i}{2}|1\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Tomografía Pauli vía Statevector.expectation_value", en="Step 2 · Pauli tomography via Statevector.expectation_value"),
                                explanation=BiText(
                                    es="Evaluamos ⟨X⟩, ⟨Y⟩ y ⟨Z⟩ en Qiskit comprobando x=0, y=sqrt(3)/2≈0.866025 y z=0.5.",
                                    en="Evaluate ⟨X⟩, ⟨Y⟩, ⟨Z⟩ in Qiskit confirming x=0, y=sqrt(3)/2≈0.866025, and z=0.5.",
                                ),
                                equation=r"(\langle X\rangle, \langle Y\rangle, \langle Z\rangle) = (0,\; 0.866025,\; 0.5)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Verificación cruzada Born vs. Producto punto 3D", en="Step 3 · Cross-check Born overlap vs. 3D Bloch dot product"),
                                explanation=BiText(
                                    es="Comparamos |⟨+i|ψ⟩|² con (1 + y)/2: ambos valen (2 + √3)/4 ≈ 0.933013.",
                                    en="Compare |⟨+i|ψ⟩|² directly against (1 + y)/2: both equal (2 + √3)/4 ≈ 0.933013.",
                                ),
                                equation=r"\left|\langle +i | \psi \rangle\right|^2 = \frac{1 + \vec{r}_\psi \cdot \vec{r}_{+i}}{2} \approx 0.933013",
                            ),
                        ],
                        result=BiText(
                            es="La reconstrucción tomográfica por valores esperados de Pauli recupera exactamente la geometría trigonométrica de la esfera Bloch.",
                            en="Pauli expectation tomography recovers the exact trigonometric Bloch-sphere geometry with machine precision.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import Pauli, Statevector\n\n"
                            "theta, phi = math.pi / 3.0, math.pi / 2.0\n"
                            "qc = QuantumCircuit(1)\n"
                            "qc.ry(theta, 0)\n"
                            "qc.rz(phi, 0)\n"
                            "sv = Statevector.from_instruction(qc)\n"
                            "bloch_vec = np.array([\n"
                            "    float(np.real(sv.expectation_value(Pauli('X')))),\n"
                            "    float(np.real(sv.expectation_value(Pauli('Y')))),\n"
                            "    float(np.real(sv.expectation_value(Pauli('Z')))),\n"
                            "])\n"
                            "theory_vec = np.array([math.sin(theta) * math.cos(phi), math.sin(theta) * math.sin(phi), math.cos(theta)])\n"
                            "plus_i = np.array([1.0, 1j], dtype=complex) / math.sqrt(2.0)\n"
                            "p_born = float(abs(np.vdot(plus_i, sv.data)) ** 2)\n"
                            "p_geo = float(0.5 * (1.0 + np.dot(bloch_vec, np.array([0.0, 1.0, 0.0]))))\n"
                            "print('Bloch vec:', np.round(bloch_vec, 6), 'Matches theory?:', np.allclose(bloch_vec, theory_vec))\n"
                            "print(f'P(+i): Born={p_born:.6f} vs BlochDot={p_geo:.6f} (agree: {abs(p_born - p_geo) < 1e-9})')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Trampas Clásicas sobre la Esfera de Bloch y Colapso Proyectivo",
                        en="4. Classic Misconceptions About the Bloch Sphere & Projective Collapse",
                    ),
                    body=BiText(
                        es=(
                            "Al trabajar con los 4 postulados y la Esfera de Bloch conviene evitar tres errores conceptuales muy comunes:\n"
                            "* **Confundir grados con superposiciones ortogonales**: en la esfera física los polos norte $|0\\rangle$ y sur $|1\\rangle$ distan $180^\\circ$, mientras que $|0\\rangle$ y $|+\\rangle$ están a $90^\\circ$ (solapamiento $50\\%$). Dos estados a $90^\\circ$ sobre la Esfera de Bloch **no** son ortogonales.\n"
                            "* **Tratar la medición como una lectura pasiva sin perturbar el estado**: si mides un estado en una base incompatible (por ejemplo $|+\\rangle$ en la base $Z$), no lees un valor preexistente oculto, sino que fuerzas un colapso irreversible hacia $|0\\rangle$ o $|1\\rangle$ destruyendo toda la fase previa relativa entre ramas.\n"
                            "* **Intentar colocar 2 qubits entrelazados en la cáscara de la esfera**: como veremos en las lecciones 4 y 5, cuando un qubit está máximamente entrelazado con otro, su estado reducido cae exactamente al centro $(0, 0, 0)$ de la esfera ($\\|\\vec{r}\\| = 0$), nunca a la superficie pura.\n"
                            "* **Confundir trayectoria unitaria cerrada con disipación en experimentos de Ramsey:** en la esfera de Bloch, una compuerta coherente conserva siempre constante la norma $\\|\\vec{r}\\|$. Cuando medimos experimentalmente un experimento de interferometría de Ramsey con desajuste frecuencial, el vector ecuatorial no solo precesa azimutalmente en torno al eje $Z$, sino que pierde amplitud radial ($\\|\\vec{r}_{xy}\\| \\propto e^{-t/T_2^*}$) debido a ruido estocástico de fase. Confundir esa contracción disipativa hacia el interior de la bola con una rotación unitaria lleva a estimar erróneamente ángulos de pulso y ocultar errores de lectura dispersiva (como asignaciones asimétricas $P(0|1) > P(1|0)$ causadas por decaimiento $T_1$ durante la ventana de medición)."
                        ),
                        en=(
                            "Keep three common pitfalls clear when reasoning with the 4 postulates and Bloch geometry:\n"
                            "* **Confusing 90° Bloch separation with orthogonality**: on the Bloch sphere $|0\\rangle$ and $|1\\rangle$ sit 180° apart, while $|0\\rangle$ and $|+\\rangle$ sit at 90° (yielding 50% overlap). Vectors at 90° on the Bloch sphere are **never** orthogonal.\n"
                            "* **Assuming measurement passively reads a hidden pre-existing value**: measuring $|+\\rangle$ in the Z basis actively projects the qubit to $|0\\rangle$ or $|1\\rangle$, erasing relative phase information.\n"
                            "* **Forcing entangled qubits onto the pure unit shell**: as entanglement grows, each reduced subsystem shrinks inward toward $(0, 0, 0)$ inside the mixed ball ($\\|\\vec{r}\\| < 1$).\n"
                            "* **Confusing closed unitary precession with dissipative shrinkage:** ideal closed rotations never alter vector radius $\\|\\vec{r}\\|$. In laboratory Ramsey interferometry under detuning and $1/f$ flux jitter, however, equatorial coherence vectors spiral inward ($\\|\\vec{r}_{xy}\\| \\propto e^{-t/T_2^*}$) rather than staying on the sphere surface. Likewise, do not interpret asymmetric computational readout errors $P(0|1) > P(1|0)$ as unitary rotation bias: finite $T_1$ energy decay occurring during the $500\\text{ ns}$ dispersive resonator integration window relaxes $|1\\rangle \\to |0\\rangle$ mid-readout, shrinking $z$ artificially toward the north pole and requiring readout calibration matrices to invert."
                        ),
                    ),
                    code_example=(
                        "import math\n"
                        "import numpy as np\n\n"
                        "# Pure vs maximally mixed vs depolarized Bloch radii\n"
                        "r_vecs = {'pure |+>': (1.0, 0.0, 0.0), 'mixed p=0.4': (0.4, 0.0, 0.0), 'max mixed I/2': (0.0, 0.0, 0.0)}\n"
                        "for label, (x, y, z) in r_vecs.items():\n"
                        "    purity = 0.5 * (1.0 + x * x + y * y + z * z)\n"
                        "    print(f'{label:14s} -> ||r||={math.sqrt(x*x+y*y+z*z):.2f}, Tr(rho^2)={purity:.4f}')\n"
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-bloch-mixed-r",
                        prompt=BiText(
                            es="La tomografía experimental de un qubit entrega (⟨X⟩, ⟨Y⟩, ⟨Z⟩) = (0.6, 0.0, 0.0). ¿Qué conclusión física es correcta?",
                            en="Experimental tomography of a qubit returns (⟨X⟩, ⟨Y⟩, ⟨Z⟩) = (0.6, 0.0, 0.0). Which physical conclusion is accurate?",
                        ),
                        options=[
                            BiText(es="El vector aún es un estado puro normalizado porque apunta exactamente sobre el eje +X", en="The state is still a normalized pure state because it points strictly along the +X axis"),
                            BiText(es="Es un estado mixto interior con radio r = 0.6 y pureza Tr(ρ²) = (1 + 0.36)/2 = 0.68", en="It is an interior mixed state of radius r = 0.6 and purity Tr(ρ²) = (1 + 0.36)/2 = 0.68"),
                            BiText(es="El qubit violó la normalización unitaria porque la suma de cuadrados da 0.36 en vez de 1.0", en="The qubit violated trace normalization because its squared coordinates sum to 0.36 instead of 1.0"),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="La traza siempre vale Tr(ρ) = 1; que ||r|| = 0.6 < 1 indica pérdida de coherencia/pureza: Tr(ρ²) = (1 + 0.6²)/2 = 0.68.",
                            en="Trace stays Tr(ρ) = 1 while radius ||r|| = 0.6 < 1 reveals partial decoherence or entanglement with purity Tr(ρ²) = 0.68.",
                        ),
                        misconception_tag="purity-vs-trace",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="bloch",
                preset_id="bloch-explore",
                title=BiText(
                    es="Esfera de Bloch 3D Interactiva",
                    en="Interactive 3D Bloch Sphere",
                ),
                instructions=BiText(
                    es="Completa las misiones POE en la Esfera 3D: primero prepara el estado cardinal |+i⟩ y luego simula decoherencia para observar un vector mixto ||r|| < 1.",
                    en="Complete the POE missions on the 3D Bloch Sphere: first prepare the cardinal |+i⟩ state, then tune decoherence to observe a mixed vector ||r|| < 1.",
                ),
                missions=[
                    LabMission(
                        id="mission-bloch-plus-i",
                        title=BiText(
                            es="Misión POE 1: Prepara |+i⟩ en el eje +Y",
                            en="POE Mission 1: Prepare |+i⟩ on the +Y Axis",
                        ),
                        poe_predict_prompt=BiText(
                            es="Antes de mover los sliders: si buscas 50% en |0⟩, 50% en |1⟩ y fase relativa +i en |1⟩, ¿qué valores de (θ, φ) esperan ubicarte en +Y?",
                            en="Before moving sliders: if you need 50% |0⟩, 50% |1⟩, and relative phase +i on |1⟩, which (θ, φ) values point to +Y?",
                        ),
                        poe_predict_options=[
                            BiText(es="θ = π/4 y φ = 0 en el plano XZ", en="θ = π/4 and φ = 0 on the XZ plane"),
                            BiText(es="θ = π/2 y φ = π/2 sobre el ecuador +Y", en="θ = π/2 and φ = π/2 along equatorial +Y"),
                            BiText(es="θ = π y φ = π/2 en el polo sur −Z", en="θ = π and φ = π/2 at the south pole −Z"),
                            BiText(es="θ = π/2 y φ = π en el eje −X", en="θ = π/2 and φ = π along −X"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Ajusta los ángulos (θ, φ) hasta posicionar el vector rojo en (x≈0, y≈1, z≈0).",
                            en="Adjust angles (θ, φ) until the Bloch vector reaches (x≈0, y≈1, z≈0).",
                        ),
                        verify_kind="bloch_target",
                        verify_params={"target": [0.0, 1.0, 0.0], "tolerance": 0.18, "label": "|+i⟩"},
                        explain_prompt=BiText(
                            es="Explica por qué θ=π/2 fija P(0)=P(1)=0.5 y solo cambiar φ desplaza la fase relativa entre +X, +Y, −X y −Y.",
                            en="Explain why θ=π/2 locks P(0)=P(1)=0.5 while changing φ only rotates relative phase around +X, +Y, −X, and −Y.",
                        ),
                    ),
                    LabMission(
                        id="mission-bloch-mixed",
                        title=BiText(
                            es="Misión POE 2: Encoge la pureza al interior (||r|| < 0.75)",
                            en="POE Mission 2: Shrink Purity Strictly Inside (||r|| < 0.75)",
                        ),
                        poe_predict_prompt=BiText(
                            es="Al aumentar el ruido de desfase/depolarización sobre |+⟩, ¿qué pasa con la longitud ||r|| y con P(0)/P(1)?",
                            en="When increasing dephasing/depolarizing noise on |+⟩, what happens to Bloch radius ||r|| and probabilities P(0)/P(1)?",
                        ),
                        poe_predict_options=[
                            BiText(es="||r|| encoge hacia 0 (interior mixto) manteniendo P(0)=P(1)=0.5", en="||r|| shrinks toward 0 (mixed interior) while P(0)=P(1)=0.5 holds"),
                            BiText(es="El vector rota hacia el polo norte |0⟩ con ||r|| = 1 constante", en="The vector rotates smoothly to |0⟩ keeping ||r|| = 1 constant"),
                            BiText(es="||r|| crece por encima de 1 al sumarse probabilidades ambientales", en="||r|| grows above 1 as environmental noise adds energy"),
                            BiText(es="Solo cambia la fase global sin mover el vector en 3D", en="Only global phase shifts without moving the 3D vector"),
                        ],
                        poe_predict_correct=0,
                        goal=BiText(
                            es="Activa el slider de Decoherencia hasta reducir el radio de pureza a ||r|| ≤ 0.75.",
                            en="Raise the Decoherence slider until the purity radius drops to ||r|| ≤ 0.75.",
                        ),
                        verify_kind="bloch_mixed",
                        verify_params={"max_r": 0.75},
                        explain_prompt=BiText(
                            es="Observa Tr(ρ²) al bajar ||r||: la esfera no solo aloja qubits puros en la cáscara sino toda mezcla estadística en la bola sólida.",
                            en="Observe Tr(ρ²) dropping with ||r||: the Bloch ball encodes both pure surface states and mixed interior ensembles.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-bloch-poles",
                    prompt=BiText(
                        es="¿Dónde se ubica el estado |−⟩ = (|0⟩ − |1⟩)/√2 en la Esfera de Bloch?",
                        en="Where does the state |−⟩ = (|0⟩ − |1⟩)/√2 sit on the Bloch Sphere?",
                    ),
                    options=[
                        BiText(es="Sobre el ecuador +X (θ=π/2, φ=0, con fase relativa positiva +1)", en="Along the +X equator (θ=π/2, φ=0, with positive relative phase +1)"),
                        BiText(es="Sobre el ecuador +Y (θ=π/2, φ=π/2, con fase relativa imaginaria +i)", en="Along the +Y equator (θ=π/2, φ=π/2, with imaginary relative phase +i)"),
                        BiText(es="Eje −X (θ=π/2, φ=π, fase −1)", en="−X axis (θ=π/2, φ=π, phase −1)"),
                        BiText(es="Polo −Z (θ=π, φ=0, estado computacional clásico |1⟩ puro)", en="−Z pole (θ=π, φ=0, pure classical computational basis state |1⟩)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="cos(π/4)=sin(π/4)=1/√2 y e^{iπ} = −1, dando (|0⟩ − |1⟩)/√2 en (x, y, z) = (−1, 0, 0).",
                        en="At θ=π/2, φ=π, cos(π/4)=1/√2 and e^{iπ}=−1, placing |−⟩ at (−1, 0, 0).",
                    ),
                ),
                QuizQuestion(
                    id="q2-born-rule",
                    prompt=BiText(
                        es="Si θ = 2π/3 en la Esfera de Bloch, ¿cuál es la probabilidad de medir |0⟩ en la base computacional Z?",
                        en="If θ = 2π/3 on the Bloch Sphere, what is the probability of measuring |0⟩ in the computational Z basis?",
                    ),
                    options=[
                        BiText(es="0.25, pues cos²(π/3) = (1/2)²", en="0.25, since cos²(π/3) = (1/2)²"),
                        BiText(es="0.75, correspondiente al valor trigonométrico directo cos²(θ/4) sin factor mitad", en="0.75, corresponding directly to cos²(θ/4) without applying the half-angle formula"),
                        BiText(es="0.50, por hallarse en las proximidades del plano ecuatorial simétrico", en="0.50, because the state lies near the symmetric equatorial plane"),
                        BiText(es="0.125, ya que cos³(π/3) = 1/8 al proyectar sobre la base computacional", en="0.125, since cos³(π/3) = 1/8 upon projecting onto the Z basis"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="P(0) = cos²(θ/2) = cos²(π/3) = (1/2)² = 0.25, y P(1) = sin²(π/3) = 0.75.",
                        en="P(0) = cos²(θ/2) = cos²(π/3) = (1/2)² = 0.25, leaving P(1) = 0.75.",
                    ),
                ),
                QuizQuestion(
                    id="q3-bloch-y-axis",
                    prompt=BiText(
                        es="¿Qué ángulos (θ, φ) de la Esfera de Bloch corresponden al estado |+i⟩ = (|0⟩ + i|1⟩)/√2?",
                        en="Which Bloch angles (θ, φ) correspond to |+i⟩ = (|0⟩ + i|1⟩)/√2?",
                    ),
                    options=[
                        BiText(es="θ = π, φ = 0 en el polo sur −Z de la esfera unitaria", en="θ = π, φ = 0 at the south −Z pole of the unit sphere"),
                        BiText(es="θ = π/2, φ = π sobre el ecuador −X de fase opuesta", en="θ = π/2, φ = π along the opposite-phase −X equator"),
                        BiText(es="θ = 0, φ = π/2 en el polo norte +Z de referencia fija", en="θ = 0, φ = π/2 at the fixed north +Z pole"),
                        BiText(es="θ = π/2, φ = π/2 en el eje +Y", en="θ = π/2, φ = π/2 on the +Y axis"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="En θ=π/2 tenemos cos(π/4)=sin(π/4)=1/√2, y en φ=π/2 resulta e^{iπ/2} = +i en (0, +1, 0).",
                        en="θ=π/2 yields equal 1/√2 weights while φ=π/2 sets relative phase e^{iπ/2} = +i at (0, 1, 0).",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si calculas la probabilidad de medir |+i⟩ cuando el qubit se preparó en |+⟩ (eje +X), ¿cuánto da (1 + r_{+X} · r_{+Y})/2?",
                        en="Tier 2 · If you measure |+i⟩ on a qubit prepared in |+⟩ (+X axis), what does (1 + r_{+X} · r_{+Y})/2 evaluate to?",
                    ),
                    tier2_options=[
                        BiText(es="0.0 porque las bases X y Y son ortogonales mutuamente en la esfera", en="0.0 because X and Y axes are mutually orthogonal on the Bloch sphere"),
                        BiText(es="0.5 porque r_{+X}·r_{+Y} = 0 dejando P = (1 + 0)/2 = 0.5", en="0.5 because r_{+X}·r_{+Y} = 0 yielding P = (1 + 0)/2 = 0.5"),
                        BiText(es="1.0 porque ambos estados comparten exactamente iguales pesos 1/√2", en="1.0 because both states carry identical equal 1/√2 magnitudes"),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Ejes a 90° en Bloch significan producto punto cero y probabilidad de transición 50% (bases mutuamente insesgadas).",
                        en="90° separation on Bloch implies zero dot product and 50% transition probability (mutually unbiased bases).",
                    ),
                ),
                QuizQuestion(
                    id="q4-collapse-repeat",
                    prompt=BiText(
                        es="Si mides |+⟩ en la base Z={|0⟩,|1⟩}, obtienes |1⟩, y acto seguido vuelves a medir inmediatamente en base Z sin aplicar puertas entre medio, ¿qué obtendrás?",
                        en="If you measure |+⟩ in the Z basis, obtain |1⟩, and immediately re-measure in the Z basis without intermediate gates, what happens?",
                    ),
                    options=[
                        BiText(es="50% |0⟩ y 50% |1⟩ como antes porque el estado recuerda en secreto su preparación inicial |+⟩", en="50% |0⟩ and 50% |1⟩ again because the qubit secretly remembers its initial |+⟩"),
                        BiText(es="100% |1⟩ por colapso proyectivo al autoestado |1⟩", en="100% |1⟩ by projective collapse to |1⟩"),
                        BiText(es="100% |0⟩ siempre porque todo qubit excitado relaja instantáneamente al medirse", en="100% |0⟩ because every detector relaxes any excited qubit back to |0⟩"),
                        BiText(es="Un estado mixto uniforme que alterna |0⟩ y |1⟩ en cada lectura sucesiva del detector", en="A uniform mixed state alternating deterministically between |0⟩ and |1⟩ on every readout"),
                    ],
                    correct_index=1,
                    misconception_tag="classical-hidden-variable",
                    explanation=BiText(
                        es="Por el Postulado 3, la primera medición proyectó el qubit al estado propio |1⟩; mediciones repetidas en la misma base dan |1⟩ con 100% de probabilidad.",
                        en="By Postulate 3, the first measurement projected the qubit onto eigenstate |1⟩; immediate Z re-measurements return |1⟩ with 100% probability.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Por qué la medición repetida en base Z NO sigue dando 50/50 como si estuviéramos sorteando una moneda justa?",
                        en="Tier 2 (Reasoning): Why does an immediate Z re-measurement NOT keep yielding 50/50 like repeated fair coin flips?",
                    ),
                    tier2_options=[
                        BiText(
                            es="La medición no es una lectura pasiva: proyecta el vector al subespacio propio |1⟩, borrando la coherencia previa respecto a |0⟩.",
                            en="Measurement is an active projection onto eigenstate |1⟩, erasing the prior superposition coherence with |0⟩.",
                        ),
                        BiText(
                            es="La moneda física pierde entropía en la primera lectura pero mantiene una variable oculta local que fuerza |0⟩ en la tercera ronda.",
                            en="The first readout updates a classical local hidden variable while keeping the coherent superposition intact underneath.",
                        ),
                        BiText(
                            es="El aparato de medición gira el eje Bloch en π/4 y por eso fija solo temporalmente el signo del estado |1⟩.",
                            en="The detector physically rotates the Bloch axis by π/4 so the phase relative to |0⟩ alternates every measurement.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Una medición cuántica proyectiva altera el estado al autovector observado; si luego aplicaras H volverías a obtener 50/50 en Z.",
                        en="Projective measurement updates the state vector to the observed eigenstate; only rotating again (e.g. via H) restores 50/50 in Z.",
                    ),
                ),
                QuizQuestion(
                    id="q5-bloch-radius",
                    prompt=BiText(
                        es="En la representación ρ = (I + xX + yY + zZ)/2, ¿qué significa geométricamente ||r|| < 1 (punto interior a la esfera)?",
                        en="In ρ = (I + xX + yY + zZ)/2, what does ||r|| < 1 (strictly inside the sphere) physically indicate?",
                    ),
                    options=[
                        BiText(es="Un estado puro aislado con fase global e^{iπ} no trivial delante del ket completo", en="An isolated pure state carrying a nontrivial e^{iπ} global phase in front of the ket"),
                        BiText(es="Una rotación incompleta antes de normalizar numéricamente las amplitudes del vector", en="An unnormalized state vector stopped mid-gate prior to amplitude rescaling"),
                        BiText(es="Un estado mixto con pérdida de pureza por ruido o entrelazamiento", en="A mixed state with reduced purity from noise or entanglement"),
                        BiText(es="Un qubit en una frecuencia de microondas por debajo de la frecuencia de resonancia", en="A qubit idling at a microwave frequency detuned below its nominal transition"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="La pureza es Tr(ρ²) = (1 + ||r||²)/2; estados puros están en la superficie (||r||=1) y el estado totalmente mixto I/2 en el origen (0,0,0).",
                        en="Purity equals (1 + ||r||²)/2; pure states sit on the unit shell while mixed states lie inside down to I/2 at the origin.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-bloch-prob0",
                    prompt=BiText(
                        es="Un qubit puro tiene ángulo polar de Bloch $\\theta = {deg}^\\circ$ ($\\theta = {rad_str}$). Calcula la probabilidad exacta $P(0) = \\cos^2(\\theta/2)$ de medir $|0\\rangle$ en base computacional.",
                        en="A pure qubit sits at Bloch polar angle $\\theta = {deg}^\\circ$ ($\\theta = {rad_str}$). Compute the exact probability $P(0) = \\cos^2(\\theta/2)$ of measuring $|0\\rangle$ in the Z basis.",
                    ),
                    unit="",
                    numeric_answer=0.75,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$P(0) = \\cos^2(\\theta / 2) = (1 + \\cos\\theta)/2$",
                        en="$P(0) = \\cos^2(\\theta / 2) = (1 + \\cos\\theta)/2$",
                    ),
                    explanation=BiText(
                        es="Usando el ángulo mitad $\\cos^2(\\theta/2) = (1 + \\cos\\theta)/2$.",
                        en="Using the half-angle identity $\\cos^2(\\theta/2) = (1 + \\cos\\theta)/2$.",
                    ),
                    variants=[
                        NumericVariant(params={"deg": 60, "rad_str": "pi/3"}, numeric_answer=0.75),
                        NumericVariant(params={"deg": 90, "rad_str": "pi/2"}, numeric_answer=0.50),
                        NumericVariant(params={"deg": 120, "rad_str": "2pi/3"}, numeric_answer=0.25),
                    ],
                ),
                NumericQuestion(
                    id="num-bloch-purity-xyz",
                    prompt=BiText(
                        es="Por tomografía cuántica mides los valores esperados de Pauli $(x, y, z) = ({x}, {y}, {z})$ para un qubit sujeto a ruido. Calcula su pureza $\\operatorname{{Tr}}(\\rho^2) = \\frac{{1 + x^2 + y^2 + z^2}}{{2}}$.",
                        en="Quantum state tomography measures Pauli expectations $(x, y, z) = ({x}, {y}, {z})$ on a noisy qubit. Compute its purity $\\operatorname{{Tr}}(\\rho^2) = \\frac{{1 + x^2 + y^2 + z^2}}{{2}}$.",
                    ),
                    unit="",
                    numeric_answer=0.68,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$\\operatorname{{Tr}}(\\rho^2) = (1 + x^2 + y^2 + z^2)/2$",
                        en="$\\operatorname{{Tr}}(\\rho^2) = (1 + x^2 + y^2 + z^2)/2$",
                    ),
                    explanation=BiText(
                        es="El radio al cuadrado del vector Bloch determina directamente la pureza de la matriz de densidad.",
                        en="The squared Bloch radius directly determines density-matrix purity.",
                    ),
                    misconception_tag="purity-vs-trace",
                    variants=[
                        NumericVariant(params={"x": 0.6, "y": 0.0, "z": 0.0}, numeric_answer=0.68),
                        NumericVariant(params={"x": 0.0, "y": 0.6, "z": 0.8}, numeric_answer=1.00),
                        NumericVariant(params={"x": 0.3, "y": 0.4, "z": 0.0}, numeric_answer=0.625),
                    ],
                ),
                NumericQuestion(
                    id="num-bloch-dot-overlap",
                    prompt=BiText(
                        es="Dos estados puros tienen vectores de Bloch $\\vec{{r}}_1 = (0, 0, 1)$ ($|0\\rangle$) y $\\vec{{r}}_2 = ({x2}, 0, {z2})$. Calcula la probabilidad de transición $|\\langle\\psi_1|\\psi_2\\rangle|^2 = \\frac{{1 + \\vec{{r}}_1\\cdot\\vec{{r}}_2}}{{2}}$.",
                        en="Two pure states have Bloch vectors $\\vec{{r}}_1 = (0, 0, 1)$ ($|0\\rangle$) and $\\vec{{r}}_2 = ({x2}, 0, {z2})$. Compute the transition probability $|\\langle\\psi_1|\\psi_2\\rangle|^2 = \\frac{{1 + \\vec{{r}}_1\\cdot\\vec{{r}}_2}}{{2}}$.",
                    ),
                    unit="",
                    numeric_answer=0.80,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$|\\langle\\psi_1|\\psi_2\\rangle|^2 = (1 + z_2) / 2$",
                        en="$|\\langle\\psi_1|\\psi_2\\rangle|^2 = (1 + z_2) / 2$",
                    ),
                    explanation=BiText(
                        es="Como $\\vec{{r}}_1 = (0, 0, 1)$, el producto punto vale $z_2$, por lo que $P = (1 + z_2)/2$.",
                        en="Since $\\vec{{r}}_1 = (0, 0, 1)$, the dot product equals $z_2$, giving $P = (1 + z_2)/2$.",
                    ),
                    variants=[
                        NumericVariant(params={"x2": 0.8, "z2": 0.6}, numeric_answer=0.80),
                        NumericVariant(params={"x2": 0.6, "z2": -0.8}, numeric_answer=0.10),
                        NumericVariant(params={"x2": 1.0, "z2": 0.0}, numeric_answer=0.50),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="IBM Quantum Learning: Basics of Quantum Information",
                    authors_or_org="John Watrous / IBM Quantum",
                    year=2025,
                    url="https://learning.quantum.ibm.com/course/basics-of-quantum-information",
                ),
                Reference(
                    title="Quantum Computation and Quantum Information (Ch. 1 & 2: The Postulates)",
                    authors_or_org="M. A. Nielsen & I. L. Chuang",
                    year=2010,
                    url="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE",
                ),
            ],
            tags=["postulates", "bloch-sphere", "born-rule", "tomography"],
        ),
        Lesson(
            id="qm-single-qubit-gates",
            track_id="core-qm",
            order=2,
            title=BiText(
                es="Puertas de 1 Qubit, Álgebra de Pauli, Descomposición ZYZ y Conjunto Clifford+T",
                en="Single-Qubit Gates, Pauli Algebra, ZYZ Decomposition & Clifford+T",
            ),
            summary=BiText(
                es="Capítulo completo de cátedra: conmutadores de Pauli, rotaciones Rn(θ) en SU(2), cobertura doble de SO(3), descomposición universal ZYZ y virtual-Rz + √X en hardware IBM, y universalidad discreta Clifford+T.",
                en="Full university chapter: Pauli Lie algebra, SU(2) axis rotations Rn(θ), double cover of SO(3), universal ZYZ Euler & native virtual-Rz + √X hardware synthesis, and Clifford+T universality.",
            ),
            difficulty="beginner",
            estimated_minutes=55,
            prerequisites=["qm-postulates-bloch"],
            learning_objectives=[
                BiText(
                    es="Derivar R_n(θ) = cos(θ/2)I − i sin(θ/2)(n·σ) desde el álgebra de conmutación y anticonmutación de Pauli.",
                    en="Derive R_n(θ) = cos(θ/2)I − i sin(θ/2)(n·σ) using the Pauli commutation and anticommutation relations.",
                ),
                BiText(
                    es="Descomponer cualquier unitaria arbitraria U ∈ SU(2) en rotaciones de Euler ZYZ o en puertas nativas de microondas virtual-Rz + sx.",
                    en="Decompose any single-qubit unitary U ∈ SU(2) into ZYZ Euler rotations or hardware-native virtual-Rz + sx pulses.",
                ),
                BiText(
                    es="Explicar la diferencia entre fase global e^{iγ} vs. fase relativa y por qué agregar T al grupo de Clifford {H, S} logra universalidad.",
                    en="Explain global e^{iγ} vs. relative phase and why adding T to the Clifford group {H, S} achieves universality.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Álgebra de Pauli, Rotaciones en SU(2) y el Giro Espinorial 4π",
                        en="1. Pauli Algebra, SU(2) Rotations & the 4π Spinor Rotation",
                    ),
                    body=BiText(
                        es=(
                            "Toda puerta de 1 qubit es una rotación (más una fase global irrelevante) sobre la Esfera de Bloch. Sus generadores fundamentales son las tres **matrices de Pauli** $\\sigma_1 = X$, $\\sigma_2 = Y$, $\\sigma_3 = Z$. Estas matrices forman simultáneamente un conjunto hermítico, unitario y de traza nula, regido por dos relaciones algebraicas exactas:\n"
                            "* **Conmutación** (álgebra de Lie $\\mathfrak{su}(2)$): $[\\sigma_j, \\sigma_k] = \\sigma_j\\sigma_k - \\sigma_k\\sigma_j = 2 i \\sum_l \\varepsilon_{jkl} \\sigma_l$ (por ejemplo $XY - YX = 2iZ$).\n"
                            "* **Anticonmutación** (álgebra de Clifford): $\\{\\sigma_j, \\sigma_k\\} = \\sigma_j\\sigma_k + \\sigma_k\\sigma_j = 2 \\delta_{jk} I$, lo que implica $\\sigma_j^2 = I$ y que dos Paulis distintas anticonmutan ($XZ = -ZX$).\n\n"
                            "Combinando ambas identidades, cualquier vector unitario real $\\hat{n} = (n_x, n_y, n_z)$ define el generador hermítico $\\hat{n}\\cdot\\vec{\\sigma} = n_x X + n_y Y + n_z Z$ cuyo cuadrado es exactamente la identidad: $(\\hat{n}\\cdot\\vec{\\sigma})^2 = I$. Exponenciar $-i(\\theta/2)(\\hat{n}\\cdot\\vec{\\sigma})$ genera una rotación de ángulo $\\theta$ alrededor del eje $\\hat{n}$ en la Esfera de Bloch:\n\n"
                            "$$R_{\\hat{n}}(\\theta) = \\exp\\!\\left(-i\\frac{\\theta}{2}\\hat{n}\\cdot\\vec{\\sigma}\\right) = \\cos\\!\\left(\\frac{\\theta}{2}\\right)I - i\\sin\\!\\left(\\frac{\\theta}{2}\\right)(\\hat{n}\\cdot\\vec{\\sigma})$$\n\n"
                            "**Por qué $SU(2)$ es una doble cobertura de $SO(3)$:** sustituye $\\theta = 2\\pi$ (una vuelta completa de $360^\\circ$ en la Esfera de Bloch): obtenemos $R_{\\hat{n}}(2\\pi) = \\cos(\\pi)I - i\\sin(\\pi)(\\hat{n}\\cdot\\vec{\\sigma}) = -I \\neq +I$. Se requiere una rotación de **$\\theta = 4\\pi$ ($720^\\circ$)** para volver exactamente a $+I$. Para un qubit aislado $-1$ es fase global invisible, pero cuando esa rotación $2\\pi$ está **controlada** por un segundo qubit (es decir, $\\text{Ctrl-}R_{\\hat{n}}(2\\pi)$), ese signo $-1$ se vuelve una **fase relativa observable** que rota $|+\\rangle_{\\text{ctrl}}$ a $|-\\rangle_{\\text{ctrl}}$!\n\n"
                            "**Acción adjunta sobre el vector de Bloch y proyectores espectrales:** mediante la relación de conjugación $R_{\\hat{n}}(\\theta)(\\vec{r}\\cdot\\vec{\\sigma})R_{\\hat{n}}^\\dagger(\\theta) = (\\mathbf{O}\\vec{r})\\cdot\\vec{\\sigma}$, toda matriz $U \\in SU(2)$ induce exactamente una rotación tridimensional propia $\\mathbf{O} \\in SO(3)$ con determinante $+1$, enviando tanto $+U$ como $-U$ hacia la misma rotación física $\\mathbf{O}$ (homomorfismo $2 \\to 1$ con núcleo $\\{\\pm I\\}$). De manera espectral, todo generador $\\hat{n}\\cdot\\vec{\\sigma}$ se descompone en proyectores ortogonales $P_{\\pm} = \\frac{1}{2}(I \\pm \\hat{n}\\cdot\\vec{\\sigma})$, produciendo $R_{\\hat{n}}(\\theta) = e^{-i\\theta/2}P_+ + e^{+i\\theta/2}P_-$: los autoestados paralelos a $\\pm\\hat{n}$ solo adquieren fases opuestas mientras cualquier vector en el plano perpendicular precesa en torno al eje $\\hat{n}$ exactamente con velocidad angular $\\Omega = \\dot{\\theta}$.\n\n"
                            "**Conjugación de Hadamard y dualidad de bases:** observa cómo la puerta $H = \\frac{X+Z}{\\sqrt{2}}$ gira $\\pi$ radianes alrededor del eje diagonal $(X+Z)/\\sqrt{2}$ intercambiando $H Z H = X$, $H X H = Z$ y $H Y H = -Y$. Gracias a esa propiedad involutiva ($H^2 = I$), envolver una puerta diagonal $R_z(\\phi)$ entre dos Hadamards la transforma instantáneamente en una rotación en el eje $X$: $H R_z(\\phi) H = R_x(\\phi)$, principio que explotan tanto la lectura en base $X$ como los interferómetros cuánticos.\n\n"
                            "**Rotaciones genéricas $R_{\\hat{n}}(\\theta)$ y ejes oblicuos en algoritmos variacionales:** aunque `rx`, `ry` y `rz` rotan sobre los tres ejes cartesianos principales, numerosos ansätze cuánticos (como QAOA o hardware con acopladores paramétricos) generan rotaciones alrededor de ejes inclinados en el plano ecuatorial como $(\\cos\\varphi\\,X + \\sin\\varphi\\,Y)$. Gracias al álgebra $\\mathfrak{su}(2)$, dicha compuerta se sintetiza de inmediato conjugando una rotación $R_x(\\theta)$ con rotaciones virtuales de marco $R_z(\\pm\\varphi)$ sin añadir pulsos físicos adicionales."
                        ),
                        en=(
                            "Every single-qubit gate corresponds to a rotation (up to irrelevant global phase) on the Bloch sphere, generated by the three **Pauli matrices** $\\sigma_1 = X$, $\\sigma_2 = Y$, $\\sigma_3 = Z$. Simultaneously Hermitian, unitary, and traceless, they obey two fundamental relations:\n"
                            "* **Commutation** ($\\mathfrak{su}(2)$ Lie algebra): $[\\sigma_j, \\sigma_k] = 2 i \\sum_l \\varepsilon_{jkl} \\sigma_l$ (for instance $XY - YX = 2iZ$).\n"
                            "* **Anticommutation** (Clifford algebra): $\\{\\sigma_j, \\sigma_k\\} = 2 \\delta_{jk} I$, forcing $\\sigma_j^2 = I$ and anti-commutativity between distinct Paulis ($XZ = -ZX$).\n\n"
                            "Consequently, any real unit axis $\\hat{n} = (n_x, n_y, n_z)$ builds a generator $\\hat{n}\\cdot\\vec{\\sigma}$ satisfying $(\\hat{n}\\cdot\\vec{\\sigma})^2 = I$. Exponentiating $-i(\\theta/2)(\\hat{n}\\cdot\\vec{\\sigma})$ produces an exact Bloch rotation by angle $\\theta$ around $\\hat{n}$:\n\n"
                            "$$R_{\\hat{n}}(\\theta) = \\exp\\!\\left(-i\\frac{\\theta}{2}\\hat{n}\\cdot\\vec{\\sigma}\\right) = \\cos\\!\\left(\\frac{\\theta}{2}\\right)I - i\\sin\\!\\left(\\frac{\\theta}{2}\\right)(\\hat{n}\\cdot\\vec{\\sigma})$$\n\n"
                            "**Why $SU(2)$ double-covers $SO(3)$:** evaluating $\\theta = 2\\pi$ (a full $360^\\circ$ turn on the Bloch sphere) yields $R_{\\hat{n}}(2\\pi) = -I \\neq +I$; a full **$4\\pi$ ($720^\\circ$)** turn is required to recover $+I$. While $-1$ is an unobservable global phase on an isolated qubit, placing a $2\\pi$ rotation inside a **controlled gate** turns $-I$ into an observable $-1$ relative phase kickback on the control qubit!\n\n"
                            "**Adjoint $SO(3)$ Bloch action & spectral projector expansion:** under operator conjugation $R_{\\hat{n}}(\\theta)(\\vec{r}\\cdot\\vec{\\sigma})R_{\\hat{n}}^\\dagger(\\theta) = (\\mathbf{O}\\vec{r})\\cdot\\vec{\\sigma}$, every unitary $U \\in SU(2)$ executes a rigid proper rotation $\\mathbf{O} \\in SO(3)$ with $\\det(\\mathbf{O}) = +1$. Both $+U$ and $-U$ map identically onto the same 3D rotation matrix $\\mathbf{O}$, forming a canonical $2$-to-$1$ Lie-group homomorphism whose discrete kernel is $\\{\\pm I\\}$. Equivalently, expanding $\\hat{n}\\cdot\\vec{\\sigma} = P_+ - P_-$ into spectral rank-1 projectors $P_{\\pm} = \\frac{1}{2}(I \\pm \\hat{n}\\cdot\\vec{\\sigma})$ converts the matrix exponential into $R_{\\hat{n}}(\\theta) = e^{-i\\theta/2}P_+ + e^{+i\\theta/2}P_-$: components parallel to $\\pm \\hat{n}$ only gain opposite phase factors while the perpendicular equatorial plane rotates by angle $\\theta$.\n\n"
                            "**Hadamard conjugation & dual-axis switching:** note that the involutory Hadamard gate $H = (X+Z)/\\sqrt{2}$ executes a $\\pi$ rotation about the diagonal $(1,0,1)/\\sqrt{2}$ axis, flipping $H Z H = X$, $H X H = Z$, and $H Y H = -Y$. Consequently, sandwiching any azimuthal phase gate inside Hadamards immediately rotates axes: $H R_z(\\phi) H = R_x(\\phi)$, turning $Z$-frame phase controls into amplitude-mixing $X$ rotations across quantum interferometers.\n\n"
                            "**Arbitrary equatorial rotations $R_{\\varphi}(\\theta)$ via Virtual-Rz frame conjugation:** in laboratory microwave drives, generating a rotation about an arbitrary azimuthal axis $\\hat{n}(\\varphi) = (\\cos\\varphi, \\sin\\varphi, 0)$ does not require recalibrating a separate physical waveform generator. Instead, conjugating a standard calibrated $X$ drive by phase updates gives $R_z(\\varphi) R_x(\\theta) R_z(-\\varphi) = \\exp(-i\\frac{\\theta}{2}(\\cos\\varphi\\,X + \\sin\\varphi\\,Y))$! That single identity underpins both analog quantum control (such as alternating XY4 and CPMG dynamical decoupling axes that cancel low-frequency noise along both $X$ and $Y$) and Qiskit compiler optimization passes that fold sequential azimuthal $R_z$ angles cleanly into digital FPGA registers at zero pulse duration and zero coherent error."
                        ),
                    ),
                    equations=[
                        r"X = \begin{pmatrix}0 & 1\\ 1 & 0\end{pmatrix},\; Y = \begin{pmatrix}0 & -i\\ i & 0\end{pmatrix},\; Z = \begin{pmatrix}1 & 0\\ 0 & -1\end{pmatrix},\; H = \frac{X + Z}{\sqrt{2}}",
                        r"H Z H = X, \qquad H X H = Z, \qquad H Y H = -Y",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Fórmula de Rodrigues en SU(2) desde Series de Potencias",
                            en="Formal Proof · Rodrigues Matrix Formula in SU(2) via Power Series",
                        ),
                        summary=BiText(
                            es="Prueba exacta de por qué exp(-i(θ/2) n·σ) se reduce siempre a cos(θ/2)I − i sin(θ/2)(n·σ).",
                            en="Exact derivation reducing exp(-i(θ/2) n·σ) to cos(θ/2)I − i sin(θ/2)(n·σ).",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Identidad involutiva (n·σ)² = I", en="Step 1 · Involutory identity (n·σ)² = I"),
                                explanation=BiText(
                                    es="Usando anticonmutación σ_j σ_k + σ_k σ_j = 2δ_{jk} I, elevamos al cuadrado el generador hermítico G = n_x X + n_y Y + n_z Z para un vector unitario ||n|| = 1.",
                                    en="Using σ_j σ_k + σ_k σ_j = 2δ_{jk} I, square the Hermitian generator G = n_x X + n_y Y + n_z Z for unit axis ||n|| = 1.",
                                ),
                                equation=r"G^2 = \sum_{j,k} n_j n_k \sigma_j \sigma_k = \frac{1}{2}\sum_{j,k} n_j n_k \{\sigma_j, \sigma_k\} = (n_x^2 + n_y^2 + n_z^2)I = I",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Partición par e impar de la serie de Taylor", en="Step 2 · Even and odd split of the Taylor expansion"),
                                explanation=BiText(
                                    es="Toda potencia par G^{2m} colapsa a I y toda potencia impar G^{2m+1} colapsa a G. Separamos la serie exponencial de exp(−i(θ/2)G).",
                                    en="Every even power G^{2m} collapses to I and every odd power G^{2m+1} collapses to G inside the exponential Taylor series.",
                                ),
                                equation=r"e^{-i(\theta/2)G} = I\sum_{m=0}^{\infty}\frac{(-1)^m (\theta/2)^{2m}}{(2m)!} - i G\sum_{m=0}^{\infty}\frac{(-1)^m (\theta/2)^{2m+1}}{(2m+1)!}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Suma cerrada trigonométrica", en="Step 3 · Closed-form trigonometric series"),
                                explanation=BiText(
                                    es="Reconocemos directamente las series de Maclaurin de cos(θ/2) y sin(θ/2).",
                                    en="Identify both scalar series directly as the Maclaurin expansions of cos(θ/2) and sin(θ/2).",
                                ),
                                equation=r"R_{\hat{n}}(\theta) = \cos\!\left(\frac{\theta}{2}\right)I - i\sin\!\left(\frac{\theta}{2}\right)(\hat{n}\cdot\vec{\sigma})",
                            ),
                        ],
                        takeaway=BiText(
                            es="La fórmula vale para cualquier operador G con G² = I (incluso operadores multiqubit como Z⊗Z para Rzz o X⊗X para Rxx en QAOA).",
                            en="The exact same closed formula holds for any involutory generator G² = I, including multi-qubit Pauli strings like Z⊗Z (Rzz) and X⊗X (Rxx).",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Descomposición Universal ZYZ, Virtual-Rz en Hardware y Conjunto Clifford+T",
                        en="2. Universal ZYZ Euler Synthesis, Virtual-Rz Hardware & Clifford+T",
                    ),
                    body=BiText(
                        es=(
                            "Todo operador unitario arbitrario de 1 qubit $U \\in U(2)$ admite la **descomposición de Euler ZYZ**: existen cuatro ángulos reales $\\alpha, \\beta, \\gamma, \\delta$ tales que $U = e^{i\\alpha} R_z(\\beta) R_y(\\gamma) R_z(\\delta)$. En Qiskit 2.x la puerta `qc.u(theta, phi, lam, q)` parametriza exactamente esta familia con tres ángulos (fijando la fase global $\\alpha = (\\phi + \\lambda)/2$ para obtener $U(0) = \\operatorname{diag}(1, \\dots)$).\n\n"
                            "**Cómo compilan los chips reales (`virtual-Rz` + $\\sqrt{X}$):** aunque `ZYZ` usa una rotación continua $R_y(\\gamma)$ que en teoría requeriría calibrar pulsos de microondas de amplitud continua distinta para cada ángulo $\\gamma$, los procesadores superconductores reales solo calibran **un único pulso $\\pi/2$ de microondas**: la puerta $\\sqrt{X}$ (`sx`, donde $R_x(\\pi/2) = e^{-i\\pi/4}\\sqrt{X}$). Usando la identidad:\n\n"
                            "$$R_y(\\theta) = S\\, R_x(\\theta)\\, S^\\dagger, \\qquad R_x(\\theta) \\equiv R_z(-\\pi/2)\\, \\sqrt{X}\\, R_z(\\theta+\\pi)\\, \\sqrt{X}\\, R_z(-\\pi/2)$$\n\n"
                            "el compilador descompone **cualquier compuerta $U$ arbitraria** usando exactamente **dos pulsos físicos `sx` y tres rotaciones `rz`** ($R_z(\\phi+\\pi)\\,\\sqrt{X}\\,R_z(\\theta+\\pi)\\,\\sqrt{X}\\,R_z(\\lambda)$)! Más sorprendente aún: las rotaciones $R_z(\\alpha)$ no consumen tiempo físico ni sufren error de pulso: se implementan como **compuertas virtuales `Virtual-Rz` (*frame changes*)** simplemente desplazando la fase del oscilador numérico en la FPGA de control en **0 nanosegundos y con 100.00% de fidelidad**.\n\n"
                            "**Clifford vs. Universalidad discreta (`Clifford + T`):** de cara a la Corrección de Errores Cuánticos (QEC) tolerante a fallos no podemos implementar rotaciones continuas directamente. Limitarnos al **grupo de Clifford** generado por $\\{H, S, \\text{CNOT}\\}$ solo alcanza un subconjunto finito de simetrías y es eficientemente simulable en una computadora clásica (Teorema de Gottesman-Knill). Al añadir una sola compuerta de fase no-Clifford de ángulo $\\pi/4$, la puerta **$T = \\operatorname{diag}(1, e^{i\\pi/4})$**, el conjunto discreto **`{H, S, T, CNOT}` es universal**: el Teorema de **Solovay-Kitaev** (y algoritmos modernos óptimos como Ross-Selinger / Gridsynth) garantizan que cualquier rotación $R_z(\\theta)$ se aproxima con error $\\varepsilon$ usando únicamente $O(\\log^c(1/\\varepsilon))$ (y $O(\\log(1/\\varepsilon))$ óptimo) puertas $T$.\n\n"
                            "**Extracción analítica de Euler, pulsos DRAG sin fugas y normalizador Clifford:** dada cualquier matriz $U \\in U(2)$, los ángulos ZYZ se calculan directamente despejando $\\gamma = 2\\arccos|U_{00}|$ junto con los argumentos complejos de $U_{00}$ y $U_{10}$. En transmons físicos con anarmonicidad finita ($\\alpha \\approx -300\\text{ MHz}$), un pulso gaussiano ingenuo de $\\sim 20\\text{ ns}$ para `sx` excitaría inadvertidamente el segundo nivel $|2\\rangle$ (*leakage*); por ello, los generadores de onda arbitrales añaden una componente derivativa en cuadratura (**DRAG**) que anula espectralmente la transición $|1\\rangle \\to |2\\rangle$ manteniendo intacta la fidelidad por encima del $99.95\\%$. En paralelo, el grupo de Clifford actúa como el normalizador del grupo de Pauli ($C P C^\\dagger \\in \\pm \\mathcal{P}_n$), visitando únicamente las $24$ simetrías octaédricas de 1 qubit; romper esa geometría cúbica con rotaciones $T$ de $\\pi/4$ vuelve denso al conjunto en todo $SU(2)$ y separa los regímenes simulables clásicamente de la ventaja cuántica tolerante a fallos.\n\n"
                            "**Presupuesto de puertas $T$ y destilación de estados mágicos:** en un computador tolerante a fallos basado en códigos de superficie, las puertas Clifford como `H`, `S` y `CNOT` se ejecutan con sobrecarga moderada mediante *lattice surgery*, mientras cada compuerta no-Clifford `T` consume una fábrica dedicada de destilación de estados mágicos $|A\\rangle = (|0\\rangle + e^{i\\pi/4}|1\\rangle)/\\sqrt{2}$. Reducir la profundidad de puertas $T$ (**T-count** y **T-depth**) constituye la métrica primordial en síntesis discreta moderna antes de ejecutar química o factorización a escala."
                        ),
                        en=(
                            "Any arbitrary single-qubit unitary $U \\in U(2)$ admits an exact **ZYZ Euler decomposition**: $U = e^{i\\alpha} R_z(\\beta) R_y(\\gamma) R_z(\\delta)$. In Qiskit 2.x, `qc.u(theta, phi, lam, q)` encodes this three-parameter manifold cleanly.\n\n"
                            "**How real superconducting chips synthesize arbitrary U (`Virtual-Rz` + $\\sqrt{X}$):** instead of calibrating analog microwave pulse amplitudes for every continuous $R_y(\\theta)$ angle, IBM Heron/Eagle hardware calibrates strictly **one physical $\\pi/2$ microwave pulse**: the `sx` gate ($\\sqrt{X}$). Because:\n\n"
                            "$$R_z(\\phi + \\pi)\\,\\sqrt{X}\\,R_z(\\theta + \\pi)\\,\\sqrt{X}\\,R_z(\\lambda) \\equiv U(\\theta, \\phi, \\lambda)$$\n\n"
                            "every continuous single-qubit gate compiles down to **two fixed `sx` pulses interleaved with `rz` phase updates**. Better still, $R_z(\\alpha)$ executes as a **Virtual-Rz (phase-frame shift)** inside the control FPGA's local oscillator phase register, costing **0 nanoseconds** and **0% gate error**!\n\n"
                            "**Clifford Group vs. Discrete `Clifford + T` Universality:** fault-tolerant QEC cannot execute arbitrary continuous angles natively. Restricting to the **Clifford group** $\\{H, S, \\text{CNOT}\\}$ creates an efficiently simulable classical stabilizer fragment (Gottesman-Knill). Adding one non-Clifford eighth-turn gate **$T = \\operatorname{diag}(1, e^{i\\pi/4})$** unlocks universal quantum computation: by **Solovay-Kitaev** (and optimal Ross-Selinger / Gridsynth synthesis), any target $R_z(\\theta)$ approximates within precision $\\varepsilon$ using $O(\\log(1/\\varepsilon))$ $T$ gates.\n\n"
                            "**Analytical Euler extraction, DRAG leakage suppression & Clifford normalizer geometry:** given any arbitrary $U \\in SU(2)$, closed-form ZYZ Euler parameters follow immediately from $\\gamma = 2\\arccos|U_{00}|$ alongside phase arguments $\\arg(U_{10}) \\pm \\arg(U_{00})$. On weakly anharmonic transmon qubits ($\\alpha/2\\pi \\approx -300\\text{ MHz}$), short $\\sim 20\\text{ ns}$ microwave drives risk exciting $|1\\rangle \\to |2\\rangle$ leakage transitions out of the computational subspace; hardware controllers suppress this error channel via **DRAG** (*Derivative Removal by Adiabatic Gate*) quadrature envelopes, routinely lifting physical `sx` gate fidelity past $99.95\\%$ while digital `Virtual-Rz` frame shifts remain completely error-free. Structurally, Clifford operations form the discrete normalizer of Pauli strings ($C P C^\\dagger \\in \\pm \\mathcal{P}_n$), forming only $24$ projective octahedral symmetries on the single-qubit Bloch sphere. Introducing non-Clifford eighth-turn $T = R_z(\\pi/4)$ escapes this finite symmetry lattice via irrational-ratio axis rotations, generating a subgroup dense across all of $SU(2)$ and separating classically tractable stabilizer simulation from fault-tolerant universal quantum power.\n\n"
                            "**T-count budgets and magic-state distillation overhead in FTQC:** inside surface-code fault-tolerant architectures, Clifford gates execute cheaply via transversal patches or lattice surgery, whereas each non-Clifford $T$ gate cannot be implemented transversally in 2D local codes (Eastin-Knill theorem) and must instead consume an offline-distilled magic state $|A\\rangle = (|0\\rangle + e^{i\\pi/4}|1\\rangle)/\\sqrt{2}$ injected via state-injection teleportation and reactive $S$ correction. Optimizing logical circuits carefully to minimize total **T-count** and sequential **T-depth** via ZX-calculus identities, phase-polynomial folding, or Ross-Selinger gridsynth synthesis directly shrinks physical qubit footprints by orders of magnitude across quantum chemistry, lattice simulation, and Shor-class number-theoretic workloads."
                        ),
                    ),
                    equations=[
                        r"U = e^{i\alpha} R_z(\beta) R_y(\gamma) R_z(\delta) \equiv R_z(\phi+\pi)\,\sqrt{X}\,R_z(\theta+\pi)\,\sqrt{X}\,R_z(\lambda)",
                        r"S = \begin{pmatrix}1 & 0\\ 0 & i\end{pmatrix},\quad T = \begin{pmatrix}1 & 0\\ 0 & e^{i\pi/4}\end{pmatrix},\quad T^2 = S,\quad S^2 = Z,\quad \text{Clifford}+T \text{ universal}",
                    ],
                    callout=BiText(
                        es="Por qué los ingenieros minimizan puertas T en FTQC: en Hardware NISQ las rotaciones Z son gratuitas (`Virtual-Rz`), pero en un computador cuántico tolerante a fallos las puertas Clifford son transversales o baratas mientras cada puerta T requiere destilación costosa de estados mágicos.",
                        en="Why engineers minimize T-count in FTQC: on NISQ chips continuous Rz gates are free (`Virtual-Rz`), yet on fault-tolerant codes Clifford gates are native while every non-Clifford T gate consumes costly magic-state distillation factories.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-virtual-rz-hw",
                        prompt=BiText(
                            es="En hardware superconductor moderno de IBM (`basis_gates=['rz', 'sx', 'x', 'cz']`), ¿cuántos pulsos físicos de microondas se necesitan para ejecutar una compuerta arbitraria `U(theta, phi, lam)`?",
                            en="On modern superconducting QPU hardware (`basis_gates=['rz', 'sx', 'x', 'cz']`), how many physical microwave pulses are required to synthesize an arbitrary `U(theta, phi, lam)`?",
                        ),
                        options=[
                            BiText(es="Exactamente tres pulsos analógicos calibrados independientemente para cada terna continua (θ, φ, λ)", en="Three distinct analog microwave pulses calibrated continuously for each triple (θ, φ, λ)"),
                            BiText(es="Dos pulsos físicos `sx` combinados con tres rotaciones `rz` virtuales de costo temporal nulo", en="Two fixed physical `sx` pulses interleaved with three zero-duration `Virtual-Rz` frame shifts"),
                            BiText(es="Al menos dieciséis puertas `T` encadenadas con aproximación discreta de Solovay-Kitaev", en="At least sixteen chained `T` gates synthesized via Solovay-Kitaev approximation"),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="Con `sx` y `Virtual-Rz`, toda unitaria U(θ,φ,λ) se implementa con exactamente 2 pulsos √X y actualizaciones instantáneas de fase digital en Z.",
                            en="Using `sx` and `Virtual-Rz`, any arbitrary SU(2) gate executes with strictly 2 calibrated √X pulses plus zero-duration digital phase shifts.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Resuelto: Secuencia H → T → H y Descomposición Nativa Virtual-Rz + √X",
                        en="3. Worked Example: H → T → H Interference & Native Virtual-Rz + √X Synthesis",
                    ),
                    body=BiText(
                        es=(
                            "Analicemos simultáneamente la acción interferométrica de $T$ y su compilación al conjunto nativo del hardware.\n\n"
                            "1. **Cálculo analítico de $H\\,T\\,H|0\\rangle$**: partiendo de $|0\\rangle$, $H$ prepara $|+\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + |1\\rangle)$. Aplicar $T$ introduce fase relativa $\\pi/4$ únicamente en $|1\\rangle$: $T|+\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + e^{i\\pi/4}|1\\rangle)$. La segunda $H$ recombina ambas rutas dando:\n"
                            "$$H T H |0\\rangle = \\frac{1 + e^{i\\pi/4}}{2}|0\\rangle + \\frac{1 - e^{i\\pi/4}}{2}|1\\rangle = e^{i\\pi/8}\\left(\\cos\\frac{\\pi}{8}|0\\rangle - i\\sin\\frac{\\pi}{8}|1\\rangle\\right)$$\n"
                            "De modo que $P(0) = \\cos^2(\\pi/8) \\approx 85.36\\%$ y $P(1) = \\sin^2(\\pi/8) \\approx 14.64\\%$! Fíjate además en que por el Teorema de Euler $H T H = H R_z(\\pi/4) H = R_x(\\pi/4)$ salvo fase global $e^{i\\pi/8}$.\n"
                            "2. **Compilación nativa con `scipy.linalg.expm` y Qiskit `Operator`**: comprobaremos en código Python exacto que `expm(-1j * (pi/8) * X)` coincide salvo fase global con `H @ T @ H` y con `Rz(pi) @ sx @ Rz(pi/4 + pi) @ sx` en el ISA superconductor.\n"
                            "3. **Desglose explícito matricial e impacto en latencia de hardware:** multiplicando $H = \\frac{1}{\\sqrt{2}}\\begin{pmatrix}1 & 1\\\\ 1 & -1\\end{pmatrix}$ por $T = \\operatorname{diag}(1, e^{i\\pi/4})$, las entradas de la matriz resultante valen exactamente $[H T H]_{00} = \\frac{1+e^{i\\pi/4}}{2} = e^{i\\pi/8}\\cos(\\pi/8)$ y $[H T H]_{10} = \\frac{1-e^{i\\pi/4}}{2} = -i e^{i\\pi/8}\\sin(\\pi/8)$, mientras $[H T H]_{01} = [H T H]_{10}$ y $[H T H]_{11} = [H T H]_{00}$. Al inspeccionar el circuito transpilado sobre `['rz', 'sx', 'x']`, veremos un patrón llamativo para cualquier ingeniero de compiladores: aunque el circuito lógico tenía tres compuertas (`H`, `T`, `H`), el transpilador fusiona todas las rotaciones alrededor de $Z$ y reduce la secuencia completa a apenas dos pulsos físicos `sx` rodeados por desplazamientos digitales `Virtual-Rz` de duración cero. De ese modo, rotar $\\pi/4$, $\\pi/17$ o cualquier ángulo continuo cuesta exactamente el mismo tiempo de microondas en el chip físico sin degradación adicional por calibración analógica."
                        ),
                        en=(
                            "Let us trace both the interferometric action of $T$ and its hardware-native compilation:\n\n"
                            "1. **Analytical evaluation of $H\\,T\\,H|0\\rangle$**: $H|0\\rangle = |+\\rangle$; $T$ rotates relative phase by $\\pi/4$ on $|1\\rangle$, yielding $\\frac{1}{\\sqrt{2}}(|0\\rangle + e^{i\\pi/4}|1\\rangle)$. The closing $H$ interferes both branches into:\n"
                            "$$H T H |0\\rangle = e^{i\\pi/8}\\left(\\cos\\frac{\\pi}{8}|0\\rangle - i\\sin\\frac{\\pi}{8}|1\\rangle\\right)$$\n"
                            "This yields $P(0) = \\cos^2(\\pi/8) \\approx 85.36\\%$ and $P(1) = \\sin^2(\\pi/8) \\approx 14.64\\%$! Notice $H T H = R_x(\\pi/4)$ up to global phase $e^{i\\pi/8}$.\n"
                            "2. **Hardware-native synthesis check**: we verify in Python using `scipy.linalg.expm` and Qiskit's `transpile(..., basis_gates=['rz', 'sx', 'x'])` that the transpiled `sx` + `rz` circuit matches $H T H$ up to global phase via `Operator.equiv`.\n"
                            "3. **Explicit entrywise matrix check & constant-time pulse budget:** multiplying $H = \\frac{1}{\\sqrt{2}}\\begin{pmatrix}1 & 1\\\\ 1 & -1\\end{pmatrix}$ and $T = \\operatorname{diag}(1, e^{i\\pi/4})$ explicitly gives $[H T H]_{00} = [H T H]_{11} = \\frac{1+e^{i\\pi/4}}{2} = e^{i\\pi/8}\\cos(\\pi/8)$ alongside $[H T H]_{10} = [H T H]_{01} = \\frac{1-e^{i\\pi/4}}{2} = -i e^{i\\pi/8}\\sin(\\pi/8)$. Notice why Qiskit's `Operator.equiv` plays a crucial verification role here: $H T H$ equals $\\exp(-i\\frac{\\pi}{8}X)$ multiplied by scalar global phase $e^{i\\pi/8}$, so naive matrix equality `np.allclose` would wrongly report a mismatch! Inspecting the transpiled ISA circuit further demonstrates compiler peephole fusion: three high-level logical gates (`h`, `t`, `h`) collapse into at most two fixed-duration microwave `sx` pulses separated by instant zero-nanosecond `rz` frame shifts, keeping circuit runtime completely constant regardless of continuous target rotation angle $\\phi$."
                        ),
                    ),
                    equations=[
                        r"P(0) = \left|\frac{1 + e^{i\pi/4}}{2}\right|^2 = \cos^2\!\left(\frac{\pi}{8}\right) \approx 0.853553, \qquad H\,T\,H = e^{i\pi/8} R_x\!\left(\frac{\pi}{4}\right)",
                    ],
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Equivalencia Matrix Exponential (expm) ↔ H·T·H ↔ Compilación Virtual-Rz + √X",
                            en="Worked Example · Equivalence of SciPy expm ↔ H·T·H ↔ Virtual-Rz + √X Compilation",
                        ),
                        problem=BiText(
                            es="Verifica numéricamente que $H T H$, $\\exp(-i\\frac{\\pi}{8}X)$ y el circuito transpilado sobre `['rz', 'sx', 'x']` coinciden salvo fase global, y comprueba $P(0) = \\cos^2(\\pi/8)$.",
                            en="Numerically confirm that $H T H$, $\\exp(-i\\frac{\\pi}{8}X)$, and the compiled `['rz', 'sx', 'x']` circuit agree up to global phase, and verify $P(0) = \\cos^2(\\pi/8)$.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Matriz exponencial Rx(pi/4) vía SciPy", en="Step 1 · SciPy matrix exponential Rx(pi/4)"),
                                explanation=BiText(
                                    es="Calculamos U_rx = expm(-1j * (pi/8) * X) y confirmamos que |⟨0|U_rx|0⟩|² = cos²(pi/8) ≈ 0.85355.",
                                    en="Compute U_rx = expm(-1j * (pi/8) * X) and confirm |⟨0|U_rx|0⟩|² = cos²(pi/8) ≈ 0.85355.",
                                ),
                                equation=r"U_{\text{rx}} = \exp\!\left(-i \frac{\pi}{8} X\right), \qquad P(0) = \cos^2(\pi/8) \approx 0.853553",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Circuito H-T-H y transpilación a ['rz', 'sx', 'x']", en="Step 2 · H-T-H circuit & compilation to ['rz', 'sx', 'x']"),
                                explanation=BiText(
                                    es="Construimos qc con h(0), t(0), h(0) y lo transpilamos al ISA nativo ['rz', 'sx', 'x'].",
                                    en="Build qc with h(0), t(0), h(0) and transpile onto native hardware gates ['rz', 'sx', 'x'].",
                                ),
                                equation=r"U_{\text{ISA}} \equiv H\,T\,H \equiv R_x(\pi/4) \pmod{\text{fase global}}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Verificación unitaria con Operator.equiv", en="Step 3 · Exact unitary equivalence via Operator.equiv"),
                                explanation=BiText(
                                    es="Verificamos con Qiskit Operator.equiv que ambas representaciones y el circuito transpiled difieren únicamente por una fase global.",
                                    en="Verify via Qiskit Operator.equiv that the SciPy exponential, H-T-H, and native transpiled circuit match up to global phase.",
                                ),
                                equation=r"\text{Operator}(\text{ISA}) \equiv \text{Operator}(U_{\text{rx}}) \implies \text{Prob}(0) = 0.853553",
                            ),
                        ],
                        result=BiText(
                            es="La rotación generada por Pauli-X, la secuencia interferométrica H-T-H y la compilación hardware virtual-Rz + sx representan exactamente el mismo operador físico en SU(2).",
                            en="The Pauli-X generator exponential, H-T-H interferometry, and hardware virtual-Rz + sx compilation describe the identical SU(2) physical operator.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from scipy.linalg import expm\n"
                            "from qiskit import QuantumCircuit, transpile\n"
                            "from qiskit.quantum_info import Operator, Statevector\n\n"
                            "X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)\n"
                            "U_rx = expm(-1j * (math.pi / 8.0) * X)\n\n"
                            "qc = QuantumCircuit(1)\n"
                            "qc.h(0); qc.t(0); qc.h(0)\n"
                            "isa = transpile(qc, basis_gates=['rz', 'sx', 'x'], optimization_level=3)\n\n"
                            "op_hth = Operator(qc)\n"
                            "op_rx = Operator(U_rx)\n"
                            "op_isa = Operator(isa)\n"
                            "sv = Statevector.from_instruction(isa)\n"
                            "p0 = float(sv.probabilities_dict().get('0', 0.0))\n"
                            "print('ISA ops:', isa.count_ops())\n"
                            "print('All equivalent mod global phase:', op_hth.equiv(op_rx) and op_hth.equiv(op_isa))\n"
                            "print(f'P(0) = {p0:.6f} vs cos^2(pi/8) = {math.cos(math.pi / 8.0)**2:.6f}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Fase Global vs. Fase Relativa y Trampas del Grupo Clifford",
                        en="4. Global vs. Relative Phase & Clifford Group Pitfalls",
                    ),
                    body=BiText(
                        es=(
                            "Antes de combinar varios qubits en la lección 3, consolida dos distinciones decisivas:\n"
                            "* **Fase global $e^{i\\gamma}$ vs. fase relativa entre amplitudes**: multiplicar $|-\\rangle$ por $-1$ produce $-(|0\\rangle - |1\\rangle)/\\sqrt{2} = (-|0\\rangle + |1\\rangle)/\\sqrt{2}$, que es físicamente **idéntico** a $|-\\rangle$ como estado aislado porque el signo afecta por igual a ambas componentes. En cambio, cambiar el signo únicamente de $|1\\rangle$ convierte $|+\\rangle$ en $|-\\rangle$, un estado **ortogonal** distinguible al 100% midiendo en base $X$.\n"
                            "* **Orden de multiplicación de puertas ($A B \\neq B A$)**: en un circuito cuántico las compuertas se leen **de izquierda a derecha** en el diagrama temporal (`qc.h(0); qc.z(0)` aplica primero `H` y luego `Z`), mientras que en álgebra matricial escrita se aplican **de derecha a izquierda** (`Z @ H @ ket0`). Confundir el orden invierte la rotación porque en 3D las rotaciones no conmutan ($X Z = -Z X$).\n"
                            "* **Ignorar cómo una fase global cambia cuando añades control o verificas transpilación:** cuando `Operator(c1).equiv(Operator(c2))` devuelve `True`, ambos circuitos producen estadísticas idénticas mientras permanezcan sin controlar. No obstante, al convertir una unitaria en compuerta controlada (`U.control(1)`), su fase global $e^{i\\gamma}$ se vuelve una puerta de fase relativa observable $P(\\gamma) = \\operatorname{diag}(1, e^{i\\gamma})$ sobre el qubit de control! Asimismo, al depurar transpiladores en Qiskit nunca compares unitarias con igualdad elemento a elemento `np.allclose(U, V)` sino usando la fidelidad promedio invariante de fase $|\\operatorname{Tr}(U^\\dagger V)|/2^n$, porque los pasos de fusión `Virtual-Rz` descartan libremente fases globales irrelevantes. Por último, recuerda que aunque las puertas Clifford escalan en tiempo clásico polinómico mediante cuadros estabilizadores (*stabilizer tableaux*), basta añadir unas pocas decenas de puertas no-Clifford $T$ entrelazadas para disparar el coste de simulación clásica exponencialmente en el número de compuertas $T$ (*stabilizer rank*)."
                        ),
                        en=(
                            "Before scaling to two qubits in Lesson 3, solidify two practical distinctions:\n"
                            "* **Global phase $e^{i\\gamma}$ vs. relative superposition phase**: multiplying $|-\\rangle$ by $-1$ rescales both $|0\\rangle$ and $|1\\rangle$ equally and changes zero measurement statistics. Flipping only the $|1\\rangle$ sign turns $|+\\rangle$ into orthogonal $|-\\rangle$, which is 100% distinguishable in the $X$ basis.\n"
                            "* **Circuit order vs. matrix multiplication order ($AB \\neq BA$)**: circuit diagrams read left-to-right in execution time (`qc.h(0); qc.z(0)` runs `H` then `Z`), whereas matrix notation acts right-to-left (`Z @ H @ ket0`). Since 3D rotations do not commute ($XZ = -ZX$), reversing gate order produces completely different outcomes.\n"
                            "* **Underestimating global phase inside controlled circuits & transpiler checks:** when `Operator(c1).equiv(Operator(c2))` passes, $U$ and $V$ match up to global phase $e^{i\\gamma}$ and produce identical observables on standalone qubits. Once wrapped inside a controlled gate `Ctrl-U`, however, that global scalar becomes an observable relative phase gate $P(\\gamma) = \\operatorname{diag}(1, e^{i\\gamma})$ kicking back onto the control! When validating transpiled circuits on `['rz', 'sx', 'x']`, never assert raw `np.allclose(U, V)` because `Virtual-Rz` frame synthesis freely modifies overall global scalars; check phase-invariant process fidelity $|\\operatorname{Tr}(U^\\dagger V)| / 2^n$ instead. Finally, recall that while stabilizer tableaux simulate pure Clifford circuits in polynomial classical time $O(n^2)$, inserting non-Clifford $T$ gates grows exact classical simulation cost exponentially in $T$-count rather than qubit count alone."
                        ),
                    ),
                    code_example=(
                        "from qiskit import QuantumCircuit\n"
                        "from qiskit.quantum_info import Operator\n\n"
                        "c1 = QuantumCircuit(1); c1.h(0); c1.s(0)\n"
                        "c2 = QuantumCircuit(1); c2.s(0); c2.h(0)\n"
                        "print('HS == SH?:', Operator(c1).equiv(Operator(c2)))\n"
                        "c3 = QuantumCircuit(1); c3.t(0); c3.t(0)\n"
                        "c4 = QuantumCircuit(1); c4.s(0)\n"
                        "print('T^2 == S?:', Operator(c3).equiv(Operator(c4)))\n"
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-clifford-t-universal",
                        prompt=BiText(
                            es="¿Por qué añadir la puerta T al grupo de Clifford {H, S, CNOT} vuelve al conjunto computacionalmente universal?",
                            en="Why does adding the T gate to the Clifford group {H, S, CNOT} make the gate set computationally universal?",
                        ),
                        options=[
                            BiText(es="Porque la puerta T convierte el circuito Clifford plano en matrices no unitarias irreversibles", en="Because the T gate converts planar Clifford operations into non-unitary irreversible collapses"),
                            BiText(es="Porque T aporta una rotación de ángulo irracional respecto a las simetrías de octaedro de Clifford (π/4)", en="Because T generates rotations outside the discrete octahedral symmetries of Clifford gates, densely filling SU(2)"),
                            BiText(es="Porque S² = T permite duplicar continuamente los ángulos sin necesitar Hadamard", en="Because S² = T continuously doubles Bloch angles without ever needing Hadamard gates"),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="El grupo de Clifford de 1 qubit tiene solo 24 rotaciones discretas (simetrías de un cubo/octaedro en Bloch). Combinando H y T (como HTH = Rx(π/4)) los ángulos son inconmensurables con π, cubriendo densamente SU(2) (Solovay-Kitaev).",
                            en="Single-qubit Cliffords form a finite 24-element octahedral symmetry group. Mixing T and H (e.g. HTH = Rx(π/4)) creates non-commensurate rotation angles that densely fill SU(2).",
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="bloch",
                preset_id="bloch-gates",
                title=BiText(
                    es="Prueba Secuencias H → Z → H y H → T → H en la Esfera de Bloch",
                    en="Test H → Z → H & H → T → H Sequences on the Bloch Sphere",
                ),
                instructions=BiText(
                    es="Reinicia a |0⟩ y pulsa H, luego Z, luego H para verificar visualmente HZH|0⟩ = |1⟩. Después explora cómo T gira el ecuador en el laboratorio.",
                    en="Reset to |0⟩ and click H, then Z, then H to verify visually that HZH|0⟩ = |1⟩. Then explore T phase steps on the equator.",
                ),
                missions=[
                    LabMission(
                        id="mission-bloch-hzh",
                        title=BiText(
                            es="Misión POE: Convierte una rotación de fase Z en un bit-flip X",
                            en="POE Mission: Convert a Z Phase Flip into an X Bit-Flip",
                        ),
                        poe_predict_prompt=BiText(
                            es="Partiendo de |0⟩, ¿qué ocurre al aplicar H, luego Z y finalmente H?",
                            en="Starting from |0⟩, what final state does H → Z → H produce?",
                        ),
                        poe_predict_options=[
                            BiText(es="Regresa a |0⟩ porque H²=I anula Z", en="Returns to |0⟩ because H²=I cancels Z"),
                            BiText(es="Aterriza en |−⟩ en el ecuador", en="Lands on equatorial |−⟩"),
                            BiText(es="Llega al polo sur |1⟩ ya que HZH = X", en="Reaches south pole |1⟩ because HZH = X"),
                            BiText(es="Aterriza en |+i⟩ en el eje +Y", en="Ends at |+i⟩ on the +Y axis"),
                        ],
                        poe_predict_correct=2,
                        goal=BiText(
                            es="Aplica la secuencia H → Z → H en los botones del laboratorio para llevar el vector hasta el polo sur |1⟩ (z ≈ −1).",
                            en="Click H, then Z, then H in the Bloch controls to steer the state to the south pole |1⟩ (z ≈ −1).",
                        ),
                        verify_kind="bloch_target",
                        verify_params={"target": [0.0, 0.0, -1.0], "tolerance": 0.18, "label": "|1⟩"},
                        explain_prompt=BiText(
                            es="Reflexiona: Z por sí sola no cambia P(0) ni P(1) en |0⟩, pero entre dos Hadamards su cambio de fase se vuelve una inversión total de bits.",
                            en="Reflect: Z alone never alters P(0)/P(1) on |0⟩, yet sandwiched between two Hadamards that phase flip turns into a full bit-flip.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-hzh",
                    prompt=BiText(
                        es="¿Qué estado se obtiene al aplicar H → Z → H sobre |0⟩?",
                        en="What state results from applying H → Z → H to |0⟩?",
                    ),
                    options=[
                        BiText(es="|0⟩ en el polo norte de la esfera de Bloch sin modificación de fase", en="|0⟩ at the north pole of the Bloch sphere with zero phase shift"),
                        BiText(es="|+⟩ en el ecuador +X como superposición equiprobable constructiva", en="|+⟩ along equatorial +X in constructive equal superposition"),
                        BiText(es="|−⟩ en el ecuador −X tras invertir el signo de la rama |1⟩", en="|−⟩ along equatorial −X after flipping the |1⟩ branch sign"),
                        BiText(es="|1⟩ en el polo sur", en="|1⟩ at the south pole"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="H|0⟩ = |+⟩, Z|+⟩ = |−⟩, y H|−⟩ = |1⟩. Equivalentemente HZH = X.",
                        en="H|0⟩ = |+⟩, Z|+⟩ = |−⟩, and H|−⟩ = |1⟩ because HZH = X.",
                    ),
                ),
                QuizQuestion(
                    id="q2-global-phase",
                    prompt=BiText(
                        es="¿En qué se diferencian físicamente dos estados aislados |ψ⟩ y −|ψ⟩ al medir cualquier observable?",
                        en="How do two isolated single-qubit states |ψ⟩ and −|ψ⟩ differ physically under any measurement?",
                    ),
                    options=[
                        BiText(es="Sus probabilidades en base X se invierten intercambiando exactamente |+⟩ y |−⟩", en="Their X-basis probabilities swap exactly between |+⟩ and |−⟩"),
                        BiText(es="En nada: −1 = e^{iπ} es una fase global indistinguible", en="Nothing: −1 = e^{iπ} is an unobservable global phase"),
                        BiText(es="La pureza Tr(ρ²) cae a cero cuando hay signo negativo delante del ket", en="The purity Tr(ρ²) drops toward zero whenever a minus sign leads"),
                        BiText(es="Sus fases relativas internas entre |0⟩ y |1⟩ duplican su ángulo azimutal φ", en="Their internal relative phase φ between |0⟩ and |1⟩ doubles"),
                    ],
                    correct_index=1,
                    misconception_tag="global-vs-relative-phase",
                    explanation=BiText(
                        es="|⟨m|e^{iγ}|ψ⟩|² = |e^{iγ}|² |⟨m|ψ⟩|² = |⟨m|ψ⟩|² para toda base de medición; cuidado con no confundirlo con la fase relativa (|0⟩−|1⟩)/√2.",
                        en="|⟨m|e^{iγ}|ψ⟩|² = |⟨m|ψ⟩|² for every measurement basis; do not confuse it with relative phase inside (|0⟩−|1⟩)/√2.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Cuándo SÍ se vuelve observable una fase negativa −1 puesta por una puerta Z?",
                        en="Tier 2 (Reasoning): When DOES a negative phase −1 applied by a Z gate become physically observable?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Cuando multiplica únicamente a la rama |1⟩ de una superposición (como |0⟩ − |1⟩) o cuando el estado recibe la puerta de forma controlada desde otro qubit.",
                            en="When it multiplies only the |1⟩ branch of a superposition (like |0⟩ − |1⟩) or arises conditionally inside a controlled operation.",
                        ),
                        BiText(
                            es="Siempre que se repiten más de 1024 shots en cualquier medidor Z porque los dispositivos criogénicos distinguen el signo global en la amplitud.",
                            en="Whenever more than 1024 shots are sampled in the Z basis because cryogenic detectors directly resolve global amplitude signs.",
                        ),
                        BiText(
                            es="Cuando el qubit se prepara exactamente en |0⟩ y nunca se aplica ninguna puerta Hadamard ni antes ni después de medir.",
                            en="When the qubit stays strictly in |0⟩ with no Hadamard gates applied either before or after measurement.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Solo las diferencias de fase entre ramas de superposición (fase relativa o controlada) producen interferencia observable.",
                        en="Only phase differences between branches of a superposition (relative or controlled phase) drive observable interference.",
                    ),
                ),
                QuizQuestion(
                    id="q3-t-squared",
                    prompt=BiText(
                        es="¿A qué puerta elemental equivale aplicar dos puertas T consecutivas (T²)?",
                        en="Applying two consecutive T gates (T²) equals which standard gate?",
                    ),
                    options=[
                        BiText(es="Puerta I (Identidad nula sin cambios de fase)", en="Identity gate I (zero net phase change)"),
                        BiText(es="Puerta X (bit-flip completo alrededor del eje X)", en="X gate (full bit-flip around the X axis)"),
                        BiText(es="Puerta S (rotación Z de π/2)", en="S gate (π/2 Z-rotation)"),
                        BiText(es="Puerta Hadamard H (rotación diagonal X+Z)", en="Hadamard gate H (diagonal X+Z rotation)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="T = diag(1, e^{iπ/4}), luego T² = diag(1, e^{iπ/2}) = diag(1, i) = S, y S² = Z.",
                        en="T = diag(1, e^{iπ/4}), so T² = diag(1, i) = S, and S² = Z.",
                    ),
                ),
                QuizQuestion(
                    id="q4-rx-pi",
                    prompt=BiText(
                        es="¿A qué equivale una rotación Rx(2π) = exp(−i π X) aplicada a un qubit (y por qué importa el signo en SU(2))?",
                        en="What does an Rx(2π) = exp(−i π X) rotation equal on a qubit (and why does its sign matter in SU(2))?",
                    ),
                    options=[
                        BiText(es="−I (fase −1 global en 1 qubit, pero detectable como −1 en puertas controladas)", en="−I (unobservable global −1 on 1 qubit, yet physical phase kickback if controlled)"),
                        BiText(es="+I idéntico en toda circunstancia porque 2π radianes coinciden en SO(3) y SU(2) sin signo", en="+I under all circumstances because 2π radians match across SO(3) and SU(2) identically"),
                        BiText(es="+X exactamente porque 2π equivale a invertir dos veces el eje Z en el plano complejo", en="+X exactly because 2π flips the Z axis twice inside the complex Hilbert plane"),
                        BiText(es="i·Z debido al conmutador antisimétrico entre X y la matriz identidad I", en="i·Z resulting from the antisymmetric commutator between Pauli-X and identity I"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Rx(2π) = cos(π)I − i sin(π)X = −I. Solo tras 4π radianes (cos 2π = +1) vuelve exactamente a +I.",
                        en="Rx(2π) = cos(π)I − i sin(π)X = −I. Only a 4π turn restores +I exactly.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si aplicas una rotación controlada Ctrl-Rx(2π) sobre (|+⟩_ctrl ⊗ |ψ⟩_targ), ¿a qué estado pasa el qubit de control?",
                        en="Tier 2 · Applying controlled Ctrl-Rx(2π) on (|+⟩_ctrl ⊗ |ψ⟩_targ) turns the control qubit into which state?",
                    ),
                    tier2_options=[
                        BiText(es="Permanece intacto en |+⟩_ctrl porque toda rotación 2π equivale a identidad física absoluta", en="Remains intact in |+⟩_ctrl because every 2π rotation acts as an absolute physical identity"),
                        BiText(es="Pasa a |−⟩_ctrl = (|0⟩ − |1⟩)/√2 al capturar el signo espinorial −1 exclusivamente en la rama |1⟩_ctrl", en="Becomes |−⟩_ctrl = (|0⟩ − |1⟩)/√2 by catching the −1 spinor sign strictly on the |1⟩_ctrl branch"),
                        BiText(es="Colapsa instantáneamente a |0⟩_ctrl al medir el cambio de paridad del objetivo", en="Collapses instantaneously to |0⟩_ctrl by measuring target parity"),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Como Rx(2π)|ψ⟩ = −|ψ⟩ para cualquier |ψ⟩, la rama |1⟩_ctrl recibe −1 relativa convirtiendo |+⟩ en |−⟩.",
                        en="Since Rx(2π)|ψ⟩ = −|ψ⟩ for any target |ψ⟩, the |1⟩_ctrl branch picks up relative −1, mapping |+⟩ to |−⟩.",
                    ),
                ),
                QuizQuestion(
                    id="q5-zyz-universal",
                    prompt=BiText(
                        es="¿Cuántas rotaciones elementales alrededor de ejes Y y Z bastan para sintetizar CUALQUIER compuerta unitaria de 1 qubit (salvo fase global)?",
                        en="How many elementary Y and Z rotations suffice to synthesize ANY single-qubit unitary (up to global phase)?",
                    ),
                    options=[
                        BiText(es="1 rotación Z de fase variable exclusivamente alrededor del eje longitudinal", en="1 variable Z phase rotation solely around the longitudinal axis"),
                        BiText(es="3 rotaciones en secuencia Z-Y-Z (ángulos Euler)", en="3 rotations in Z-Y-Z order (Euler angles)"),
                        BiText(es="12 rotaciones como mínimo por las cotas de geometría del grupo de Clifford", en="At least 12 rotations by finite Clifford group bounds"),
                        BiText(es="Resulta imposible sin entrelazar previamente con una compuerta CNOT externa", en="Impossible without first entangling through an external CNOT gate"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Todo operador en SU(2) tiene 3 grados de libertad reales (ángulos de Euler θ, φ, λ), cubiertos exactamente por Rz(φ) Ry(θ) Rz(λ).",
                        en="SU(2) has 3 real parameters (Euler angles), exactly captured by Rz(φ) Ry(θ) Rz(λ).",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-1q-hth-phi",
                    prompt=BiText(
                        es="Un qubit en $|0\\rangle$ atraviesa la secuencia interferométrica $H \\to P(\\phi) \\to H$ donde $P(\\phi) = \\operatorname{{diag}}(1, e^{{i\\phi}})$. Para $\\phi = {deg}^\\circ$, calcula la probabilidad exacta $P(|1\\rangle) = \\sin^2(\\phi/2)$.",
                        en="A qubit in $|0\\rangle$ runs through $H \\to P(\\phi) \\to H$ where $P(\\phi) = \\operatorname{{diag}}(1, e^{{i\\phi}})$. For $\\phi = {deg}^\\circ$, compute the exact measurement probability $P(|1\\rangle) = \\sin^2(\\phi/2)$.",
                    ),
                    unit="",
                    numeric_answer=0.25,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$P(1) = |(1 - e^{{i\\phi}})/2|^2 = \\sin^2(\\phi/2)$",
                        en="$P(1) = |(1 - e^{{i\\phi}})/2|^2 = \\sin^2(\\phi/2)$",
                    ),
                    explanation=BiText(
                        es="Como $H P(\\phi) H |0\\rangle = \\frac{{1+e^{{i\\phi}}}}{{2}}|0\\rangle + \\frac{{1-e^{{i\\phi}}}}{{2}}|1\\rangle$, se cumple $P(1) = \\sin^2(\\phi/2)$.",
                        en="Since $H P(\\phi) H |0\\rangle = \\frac{{1+e^{{i\\phi}}}}{{2}}|0\\rangle + \\frac{{1-e^{{i\\phi}}}}{{2}}|1\\rangle$, $P(1) = \\sin^2(\\phi/2)$.",
                    ),
                    misconception_tag="global-vs-relative-phase",
                    variants=[
                        NumericVariant(params={"deg": 60}, numeric_answer=0.25),
                        NumericVariant(params={"deg": 90}, numeric_answer=0.50),
                        NumericVariant(params={"deg": 120}, numeric_answer=0.75),
                    ],
                ),
                NumericQuestion(
                    id="num-1q-rx-prob",
                    prompt=BiText(
                        es="Aplicas la rotación $R_x(\\theta) = \\exp(-i\\frac{{\\theta}}{{2}}X)$ al estado $|0\\rangle$ con $\\theta = \\pi / {k}$. Calcula la probabilidad exacta $P(|1\\rangle) = \\sin^2(\\theta/2)$.",
                        en="You apply $R_x(\\theta) = \\exp(-i\\frac{{\\theta}}{{2}}X)$ to $|0\\rangle$ with $\\theta = \\pi / {k}$. Compute the exact probability $P(|1\\rangle) = \\sin^2(\\theta/2)$.",
                    ),
                    unit="",
                    numeric_answer=0.25,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$R_x(\\theta)|0\\rangle = \\cos(\\theta/2)|0\\rangle - i\\sin(\\theta/2)|1\\rangle \\implies P(1) = \\sin^2(\\pi/(2k))$",
                        en="$R_x(\\theta)|0\\rangle = \\cos(\\theta/2)|0\\rangle - i\\sin(\\theta/2)|1\\rangle \\implies P(1) = \\sin^2(\\pi/(2k))$",
                    ),
                    explanation=BiText(
                        es="El módulo al cuadrado del término $-i\\sin(\\theta/2)$ es $\\sin^2(\\theta/2)$.",
                        en="Taking squared modulus of $-i\\sin(\\theta/2)$ yields $\\sin^2(\\theta/2)$.",
                    ),
                    variants=[
                        NumericVariant(params={"k": 3}, numeric_answer=0.25),
                        NumericVariant(params={"k": 2}, numeric_answer=0.50),
                        NumericVariant(params={"k": 1}, numeric_answer=1.00),
                    ],
                ),
                NumericQuestion(
                    id="num-1q-tgate-order",
                    prompt=BiText(
                        es="La puerta de fase no-Clifford $T = \\operatorname{{diag}}(1, e^{{i\\pi/4}})$ aplica un giro de $\\pi/4$ rad. ¿Cuál es la fase total $\\Phi$ en **grados** aplicada a $|1\\rangle$ tras aplicar $T^{{{n}}}$ ($n = {n}$ puertas $T$ seguidas)?",
                        en="Non-Clifford gate $T = \\operatorname{{diag}}(1, e^{{i\\pi/4}})$ adds a $\\pi/4$-radian phase. What total phase $\\Phi$ in **degrees** is applied to $|1\\rangle$ after $T^{{{n}}}$ ($n = {n}$ consecutive $T$ gates)?",
                    ),
                    unit="deg",
                    numeric_answer=135.0,
                    tolerance=0.1,
                    formula_hint=BiText(
                        es="$T^1 = 45^\\circ \\implies T^n = 45^\\circ \\cdot n$",
                        en="$T^1 = 45^\\circ \\implies T^n = 45^\\circ \\cdot n$",
                    ),
                    explanation=BiText(
                        es="Cada puerta $T$ suma $\\pi/4 = 45^\\circ$ sobre la amplitud de $|1\\rangle$.",
                        en="Each $T$ gate advances phase on $|1\\rangle$ by $\\pi/4 = 45^\\circ$.",
                    ),
                    variants=[
                        NumericVariant(params={"n": 3}, numeric_answer=135.0),
                        NumericVariant(params={"n": 4}, numeric_answer=180.0),
                        NumericVariant(params={"n": 6}, numeric_answer=270.0),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Qiskit API Reference: Standard Circuit Library Gates",
                    authors_or_org="IBM Quantum / Qiskit",
                    year=2026,
                    url="https://docs.quantum.ibm.com/api/qiskit/circuit_library",
                ),
                Reference(
                    title="Elementary Gates for Quantum Computation (ZYZ & Controlled Decomposition)",
                    authors_or_org="A. Barenco et al. (Physical Review A)",
                    year=1995,
                    url="https://journals.aps.org/pra/abstract/10.1103/PhysRevA.52.3457",
                ),
            ],
            tags=["gates", "phase", "hadamard", "pauli", "clifford-t", "virtual-rz"],
        ),
        Lesson(
            id="qm-two-qubit-kickback",
            track_id="core-qm",
            order=3,
            title=BiText(
                es="Puertas de 2 Qubits, Convención Little-Endian, KAK y Phase Kickback",
                en="Two-Qubit Gates, Little-Endian Convention, KAK & Phase Kickback",
            ),
            summary=BiText(
                es="Capítulo completo de cátedra: espacio tensorial de 2 qubits, ordenamiento little-endian |q1 q0⟩ de Qiskit, matrices bloque de puertas controladas, síntesis KAK óptima con 3 CNOTs y Phase Kickback.",
                en="Full university chapter: 2-qubit tensor space, Qiskit little-endian |q1 q0⟩ bit ordering, block matrices for controlled gates, optimal 3-CNOT KAK synthesis, and Phase Kickback.",
            ),
            difficulty="intermediate",
            estimated_minutes=55,
            prerequisites=["qm-single-qubit-gates"],
            learning_objectives=[
                BiText(
                    es="Decodificar exactamente bitstrings y vectores de estado en convención little-endian |q_{n-1}...q_0⟩ de Qiskit sin permutar índices.",
                    en="Decode Qiskit's little-endian |q_{n-1}...q_0⟩ bitstrings and Statevector array indices accurately without swapping qubits.",
                ),
                BiText(
                    es="Demostrar algebraicamente el Phase Kickback C-U(|+⟩⊗|u⟩) y la inversión de control por Hadamards (H⊗H)CNOT(H⊗H).",
                    en="Prove Phase Kickback C-U(|+⟩⊗|u⟩) algebraically alongside Hadamard control reversal (H⊗H)CNOT(H⊗H).",
                ),
                BiText(
                    es="Comprender cómo el teorema de Cartan/KAK en SU(4) descompone SWAP y toda puerta arbitraria de 2 qubits en como máximo 3 puertas CNOT.",
                    en="Explain how Cartan/KAK decomposition in SU(4) synthesizes SWAP and any arbitrary 2-qubit unitary using at most 3 CNOTs.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Espacio Tensorial de 2 Qubits y Convención Little-Endian en Qiskit",
                        en="1. Two-Qubit Tensor Space & Qiskit Little-Endian Ordering",
                    ),
                    body=BiText(
                        es=(
                            "Al combinar dos qubits $q_0$ y $q_1$, el espacio de Hilbert compuesto es $\\mathbb{C}^2 \\otimes \\mathbb{C}^2 \\cong \\mathbb{C}^4$ con base computacional ortonormal de 4 dimensiones $\\{|00\\rangle, |01\\rangle, |10\\rangle, |11\\rangle\\}$. Sin embargo, existe una convención práctica en ingeniería cuántica que causa la mayoría de los errores silenciosos al comparar ecuaciones de libros físicos contra código ejecutable en Qiskit: el **ordenamiento de bits (*endianness*)**.\n\n"
                            "En libros clásicos como Nielsen y Chuang, el qubit `0` se escribe a la izquierda ($|q_0 q_1\\rangle$). **En Qiskit, OpenQASM y la documentación IBM**, las cadenas de bits y el producto tensorial siguen el orden **little-endian**: $|q_{n-1} \\cdots q_1 q_0\\rangle$, exactamente igual que escribimos números binarios convencionales donde el dígito de menor peso $2^0$ (`q0`) va a la **derecha** y el bit más significativo (`q_{n-1}`) va a la **izquierda**:\n"
                            "* Si en `QuantumCircuit(3)` aplicas únicamente `qc.x(0)` y `qc.x(2)`, los valores binarios son $q_2=1, q_1=0, q_0=1$, por lo que `get_counts()` imprime `'101'` (índice decimal $1\\cdot 4 + 0\\cdot 2 + 1\\cdot 1 = 5$).\n"
                            "* Al calcular un producto tensorial matricial en NumPy para que coincida índice por índice con `Statevector.from_instruction(qc).data`, debes multiplicar en orden $q_1 \\otimes q_0$ (`np.kron(state_q1, state_q0)`), **no** $q_0 \\otimes q_1$. Por la misma razón, la matriz de una compuerta $X$ aplicada únicamente sobre el qubit `q0` en un circuito de 2 qubits es $I \\otimes X$, mientras aplicarla sobre `q1` es $X \\otimes I$.\n\n"
                            "Esta convención mantiene una consistencia perfecta entre enteros, bitstrings de `counts` e índices del arreglo `Statevector`: la amplitud del bitstring binario $b$ está siempre en `sv.data[int(b, 2)]`!\n\n"
                            "**Propiedad del producto mixto y criterio determinante de separabilidad:** al actuar simultáneamente sobre dos qubits distintos, los operadores tensoriales obedecen la identidad del producto mixto $(A_1 \\otimes A_0)(B_1 \\otimes B_0) = (A_1 B_1) \\otimes (A_0 B_0)$, preservando siempre la factorizabilidad de todo estado producto $|\\psi_1\\rangle \\otimes |\\psi_0\\rangle$. Algebraicamente, dado un estado puro general de 2 qubits $|\\Psi\\rangle = c_{00}|00\\rangle + c_{01}|01\\rangle + c_{10}|10\\rangle + c_{11}|11\\rangle$, existe un producto tensorial exacto $|\\psi_1\\rangle \\otimes |\\psi_0\\rangle$ si y solo si su determinante $2\\times 2$ se anula: $c_{00} c_{11} - c_{01} c_{10} = 0$. En cuanto un operador entrelazador rompe esa condición bilineal ($c_{00} c_{11} \\neq c_{01} c_{10}$, como sucede en $|\\Phi^+\\rangle$ donde $\\frac{1}{2} - 0 = \\frac{1}{2}$), ninguna secuencia de compuertas locales de 1 qubit $U_1 \\otimes U_0$ podrá factorizarlo jamás. Por último, al leer la matriz `Operator(qc).data` de $4\\times 4$ o matrices mayores de $2^n \\times 2^n$, etiquetar filas y columnas mediante `int(bitstring, 2)` en orden little-endian asegura compatibilidad exacta entre Python, NumPy y OpenQASM 3.\n\n"
                            "**Traza parcial rápida en orden little-endian:** al reorganizar el vector de estado `sv.data` de tamaño $2^n$ como un tensor multidimensional en NumPy o usar `qiskit.quantum_info.partial_trace(sv, qargs)`, recuerda que el eje `0` en `reshape([2]*n)` corresponde al qubit más significativo $q_{n-1}$ y el último eje al menos significativo $q_0$. Verificar este indexado sobre un estado asimétrico producto como $|1\\rangle_1 \\otimes |+\\rangle_0$ evita confundir ejes en simulaciones multi-qubit."
                        ),
                        en=(
                            "Combining two qubits $q_0$ and $q_1$ builds the 4-dimensional composite Hilbert space $\\mathbb{C}^2 \\otimes \\mathbb{C}^2 \\cong \\mathbb{C}^4$ spanned by $\\{|00\\rangle, |01\\rangle, |10\\rangle, |11\\rangle\\}$. One practical convention trips up nearly every newcomer moving from physics textbooks into Qiskit engineering code: **bit endianness**.\n\n"
                            "While textbooks like Nielsen & Chuang write qubit `0` on the left ($|q_0 q_1\\rangle$), **Qiskit, OpenQASM, and IBM tooling use little-endian ordering**: $|q_{n-1} \\cdots q_1 q_0\\rangle$, matching ordinary binary integers where the $2^0$ units bit (`q0`) sits **rightmost** and the most-significant bit (`q_{n-1}`) sits **leftmost**:\n"
                            "* If you apply `qc.x(0)` and `qc.x(2)` on a 3-qubit circuit, Qiskit outputs bitstring `'101'` (`q2=1, q1=0, q0=1`), index $1\\cdot 4 + 0\\cdot 2 + 1 = 5$.\n"
                            "* To match `Statevector.from_instruction(qc).data` entry-by-entry in NumPy, Kronecker products must be ordered $q_1 \\otimes q_0$ (`np.kron(op_q1, op_q0)`), **not** $q_0 \\otimes q_1$. Consequently, applying Pauli-$X$ solely to `q0` produces matrix $I \\otimes X$, whereas acting on `q1` produces $X \\otimes I$.\n\n"
                            "The major benefit of Qiskit's convention is exact integer alignment: any measured bitstring $b$ maps directly to `Statevector.data[int(b, 2)]`.\n\n"
                            "**Mixed-product operator law & determinant separability criterion:** independent single-qubit operations acting simultaneously obey the mixed-product algebra $(A_1 \\otimes A_0)(B_1 \\otimes B_0) = (A_1 B_1) \\otimes (A_0 B_0)$, mapping product states strictly back onto product states. Algebraically, a general pure 2-qubit ket $|\\Psi\\rangle = c_{00}|00\\rangle + c_{01}|01\\rangle + c_{10}|10\\rangle + c_{11}|11\\rangle$ factors into a separable product $|\\psi_1\\rangle \\otimes |\\psi_0\\rangle$ if and only if its $2\\times 2$ coefficient matrix has zero determinant: $c_{00} c_{11} - c_{01} c_{10} = 0$. Whenever an entangler makes $|c_{00} c_{11} - c_{01} c_{10}| > 0$ (such as Bell state $|\\Phi^+\\rangle$ where $1/2 - 0 = 1/2$), no local product unitary $U_1 \\otimes U_0$ can undo that correlation. Keeping little-endian bit weights $2^0$ (`q0`), $2^1$ (`q1`), ..., $2^{n-1}$ (`q_{n-1}`) fixed also eliminates silent ordering bugs when reshaping `sv.data` for partial traces, marginal probability slices, or inspecting hardware coupling edges `[control, target]` inside Qiskit `Target` backends.\n\n"
                            "**Reshaping little-endian statevectors & Schmidt rank intuition:** when reshaping a flat $2^n$-element array `psi = sv.data` into a $2\\times 2$ matrix $M$ for two-qubit Schmidt SVD verification, little-endian ordering places qubit `q1` along rows and `q0` along columns (`M = psi.reshape(2, 2)`). Applying NumPy singular-value decomposition $M = U \\Sigma V^\\dagger$ immediately extracts Schmidt coefficients $\\sigma_0, \\sigma_1$ satisfying $\\sigma_0^2 + \\sigma_1^2 = 1$: a pure state is product if and only if $\\sigma_1 = 0$, maximally entangled when $\\sigma_0 = \\sigma_1 = 1/\\sqrt{2}$, and carries von Neumann entanglement entropy $S(\\rho_0) = -\\sigma_0^2\\log_2\\sigma_0^2 - \\sigma_1^2\\log_2\\sigma_1^2$. Checking SVD singular values on small circuits catches missing CNOTs or swapped wire indices immediately."
                        ),
                    ),
                    equations=[
                        r"|\psi\rangle_{q_1} \otimes |\phi\rangle_{q_0} = \begin{pmatrix}\alpha_1 \\ \beta_1\end{pmatrix} \otimes \begin{pmatrix}\alpha_0 \\ \beta_0\end{pmatrix} = \begin{pmatrix}\alpha_1\alpha_0 \\ \alpha_1\beta_0 \\ \beta_1\alpha_0 \\ \beta_1\beta_0\end{pmatrix} \;\begin{matrix}\leftarrow |00\rangle\;(\text{idx } 0) \\ \leftarrow |01\rangle\;(q_0=1,\;\text{idx } 1) \\ \leftarrow |10\rangle\;(q_1=1,\;\text{idx } 2) \\ \leftarrow |11\rangle\;(\text{idx } 3)\end{matrix}",
                        r"\text{CNOT}_{q_1 \to q_0} = |0\rangle\langle 0|\otimes I + |1\rangle\langle 1|\otimes X = \begin{pmatrix}I & 0 \\ 0 & X\end{pmatrix},\qquad \text{CNOT}_{q_0 \to q_1} = I\otimes|0\rangle\langle 0| + X\otimes|1\rangle\langle 1|",
                    ],
                    callout=BiText(
                        es="Truco infalible al leer matrices de 2 qubits en Qiskit: mira los bits binarios de columna (00, 01, 10, 11) con q0 a la derecha. Así CNOT(0→1) deja intactas columnas '00' y '10' (q0=0) e intercambia '01' ↔ '11' (q0=1).",
                        en="Foolproof check when reading 4x4 Qiskit matrices: label columns by little-endian binary (00, 01, 10, 11) with q0 rightmost. Thus CNOT(0→1) leaves '00' and '10' unchanged (q0=0) and swaps '01' ↔ '11' (q0=1).",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-little-endian-prep",
                        prompt=BiText(
                            es="En Qiskit inicializas un registro de 3 qubits en |000⟩ y aplicas únicamente `qc.x(0)` y `qc.x(2)`. ¿Qué cadena de bits imprime `get_counts()`?",
                            en="In Qiskit, you start 3 qubits in |000⟩ and apply only `qc.x(0)` and `qc.x(2)`. Which bitstring does `get_counts()` output?",
                        ),
                        options=[
                            BiText(es="'101', porque q2 está a la izquierda y q0 a la derecha en |q2 q1 q0⟩", en="'101', since q2 sits on the left and q0 sits on the right in |q2 q1 q0⟩"),
                            BiText(es="'110', porque los índices de qubit en diagramas crecen siempre de izquierda a derecha", en="'110', since circuit indices in Qiskit always grow strictly from left to right"),
                            BiText(es="'011', porque qc.x(0) activa los dos bits de menor índice arriba en el registro", en="'011', since qc.x(0) shifts active bits inward from bottom to top"),
                            BiText(es="'1010', porque la medición proyectiva duplica el tamaño del registro clásico", en="'1010', because projective readout automatically doubles the classical register width"),
                        ],
                        correct_index=0,
                        explanation=BiText(
                            es="En orden little-endian |q2 q1 q0⟩, q2=1, q1=0 y q0=1 forman el bitstring '101' (índice 5).",
                            en="In little-endian |q2 q1 q0⟩, setting q2=1, q1=0, q0=1 produces bitstring '101' (integer index 5).",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Puertas Controladas, Simetría de CZ, SWAP y Síntesis Óptima KAK (SU(4))",
                        en="2. Controlled Gates, CZ Symmetry, SWAP & Optimal KAK Synthesis in SU(4)",
                    ),
                    body=BiText(
                        es=(
                            "Clásicamente describimos `CNOT(c, t)` mediante su tabla de verdad: \"si $c = 1$, invierte $t$\". Pero cuánticamente `CNOT` es el operador unitario lineal:\n"
                            "$$\\text{CNOT}_{c\\to t} = |0\\rangle\\langle 0|_c \\otimes I_t + |1\\rangle\\langle 1|_c \\otimes X_t$$\n"
                            "Esta descomposición en proyectores revela inmediatamente dos propiedades invisibles en lógica booleana clásica:\n"
                            "1. **Simetría total de la puerta `CZ` y relación con `CNOT`**: como $H X H = Z$, conjugar únicamente el qubit **objetivo** con Hadamards convierte una `CNOT` en una puerta `CZ`: $(I \\otimes H)\\text{CNOT}_{c\\to t}(I \\otimes H) = |0\\rangle\\langle 0|\\otimes I + |1\\rangle\\langle 1|\\otimes Z = \\operatorname{diag}(1, 1, 1, -1)$. Al aplicar fase $-1$ únicamente cuando *ambos* qubits valen $|11\\rangle$, **`CZ(0, 1)` es idéntica a `CZ(1, 0)`**: es perfectamente simétrica y nativa en procesadores superconductores sintonizables como IBM Heron o Google Sycamore.\n"
                            "2. **Inversión de dirección de `CNOT` mediante 4 Hadamards**: conjugando tanto control como objetivo con Hadamards obtenemos $(H \\otimes H)\\,\\text{CNOT}_{0\\to 1}\\,(H \\otimes H) = \\text{CNOT}_{1\\to 0}$. En la base $X$ (`|+⟩, |−⟩`), ¡el qubit que creías objetivo controla la inversión de fase del otro!\n\n"
                            "**Síntesis $\\text{SWAP}$ y el Teorema de Cartan/KAK en $SU(4)$:** si un procesador solo conecta linealmente `q0 - q1 - q2`, enrutar `q0` hacia `q1` requiere una puerta $\\text{SWAP}$ (`[[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]]`). ¿Cuántas puertas `CNOT` exige un $\\text{SWAP}$? Tres: $\\text{CNOT}_{0\\to 1} \\cdot \\text{CNOT}_{1\\to 0} \\cdot \\text{CNOT}_{0\\to 1}$. Más aún, el famoso **Teorema KAK (descomposición de Cartan en $SU(4)$)** de Vidal-Dawson demuestra que *cualquier* puerta unitaria de 2 qubits arbitraria en todo $SU(4)$ (incluyendo iSWAP, B-gate o rotaciones entrelazantes acopladas arbitrarias) se sintetiza exactamente usando **como máximo 3 puertas `CNOT`** y rotaciones locales de 1 qubit!\n\n"
                            "**Física de hardware (`CZ`, `ECR`, `iSWAP`) y geometría de la cámara de Weyl:** en procesadores superconductores con acoplador sintonizable como IBM Heron, un pulso rápido de flujo magnético sintoniza el nivel $|11\\rangle$ en resonancia temporal con el nivel $|20\\rangle$ del transmon para acumular una fase condicional $\\pi$ en $\\sim 40$ a $68\\text{ ns}$, realizando `CZ` de modo simétrico sin calibrar dirección de control. En chips de acoplamiento fijo como IBM Eagle, pulsos de resonancia cruzada (*Echoed Cross-Resonance*, `ECR`) generan una interacción efectiva $Z \\otimes X$ mientras cancelan ecos de desfase estático. Desde el álgebra de Cartan en $SU(4)$, el grupo unitario de dos qubits tiene $15$ parámetros reales: $12$ corresponden a rotaciones locales $(A_1 \\otimes A_2)$ y $(B_1 \\otimes B_2)$, y únicamente $3$ invariantes de Makhlin $(\\alpha, \\beta, \\gamma)$ dentro de la **cámara de Weyl** determinan el costo mínimo de compuertas: `CNOT` reside en $(\\pi/4, 0, 0)$ (1 puerta), `iSWAP` en $(\\pi/4, \\pi/4, 0)$ (2 puertas) y `SWAP` en $(\\pi/4, \\pi/4, \\pi/4)$ (3 puertas).\n\n"
                            "**Compuertas multi-controladas y descomposición Toffoli:** al escalar de 2 a 3 qubits aparece la puerta **Toffoli** (`CCX`), universal para lógica reversible clásica y necesaria en sumadores cuánticos y oráculos aritméticos. Descomponer una sola `CCX` en puertas elementales de 1 y 2 qubits exige exactamente **6 puertas `CNOT`** y **7 puertas $T$** (o 4 `T` usando ancillas medidas con feed-forward), ilustrando por qué reemplazar controles múltiples con trucos de fase relativa ahorra hardware drásticamente."
                        ),
                        en=(
                            "Classically we summarize `CNOT(c, t)` by its truth table: \"if $c = 1$, flip $t$\". Quantumly, `CNOT` is the unitary operator:\n"
                            "$$\\text{CNOT}_{c\\to t} = |0\\rangle\\langle 0|_c \\otimes I_t + |1\\rangle\\langle 1|_c \\otimes X_t$$\n"
                            "This projector form unlocks two major identities invisible in classical logic:\n"
                            "1. **Total symmetry of `CZ`**: since $H X H = Z$, wrapping just the target qubit with Hadamards converts `CNOT` into `CZ`: $(I \\otimes H)\\text{CNOT}(I \\otimes H) = \\operatorname{diag}(1, 1, 1, -1)$. Because `CZ` only multiplies $|11\\rangle$ by $-1$, **`CZ(0, 1)` equals `CZ(1, 0)` identically**! This symmetry makes `CZ` the favored native two-qubit coupler on tunable-frequency superconducting processors such as IBM Heron and Google Sycamore.\n"
                            "2. **Control reversal via four Hadamards**: conjugating both qubits gives $(H \\otimes H)\\,\\text{CNOT}_{0\\to 1}\\,(H \\otimes H) = \\text{CNOT}_{1\\to 0}$. In the $X$-basis (`|+⟩, |−⟩`), control and target effectively trade roles!\n\n"
                            "**SWAP Synthesis & the Cartan/KAK $SU(4)$ Optimality Theorem:** moving qubit information across neighboring topology requires a `SWAP` gate, implemented using three alternating `CNOT`s: $\\text{CNOT}_{0\\to 1} \\cdot \\text{CNOT}_{1\\to 0} \\cdot \\text{CNOT}_{0\\to 1}$. Remarkable group theory (Cartan **KAK decomposition** of $SU(4)$, proved by Vidal & Dawson) guarantees that **every arbitrary 2-qubit unitary** decomposes cleanly into at most **3 CNOT gates** plus single-qubit Euler rotations!\n\n"
                            "**Native pulse physics (`CZ`, `ECR`, `iSWAP`) & Weyl chamber invariants:** real processors rarely pulse `CNOT` directly. On tunable-coupler architectures like IBM Heron, a fast magnetic flux excursion brings $|11\\rangle$ briefly into resonance with an adjacent non-computational $|20\\rangle$ energy level to impart an exact $\\pi$ conditional phase in $\\sim 40$ to $68\\text{ ns}$, naturally executing symmetric `CZ`. Fixed-frequency superconducting lattices alternatively irradiate control wires at the target frequency via *Echoed Cross-Resonance* (`ECR`), sculpting $Z \\otimes X$ while refocusing static $ZZ$ crosstalk. Structurally, a general $SU(4)$ matrix holds $15$ real parameters, of which $12$ live purely in local $SU(2)^{\\otimes 2}$ factors $(A_1\\otimes A_2)$ and $(B_1\\otimes B_2)$, leaving just three Weyl-chamber interaction coordinates $(\\alpha, \\beta, \\gamma)$ governing hardware entangling cost: `CNOT`/`CZ` lies at $(\\pi/4, 0, 0)$ (1 CNOT), `iSWAP` sits at $(\\pi/4, \\pi/4, 0)$ (2 CNOTs), and full `SWAP` occupies $(\\pi/4, \\pi/4, \\pi/4)$ (irreducibly 3 CNOTs).\n\n"
                            "**Three-qubit Toffoli decomposition & hardware connectivity costs:** scaling from two to three wires introduces the doubly-controlled Toffoli gate (`CCX`), universal for classical reversible Boolean logic inside quantum adders and modular multipliers. Exact unitary decomposition proves a general `CCX` requires **6 native CNOT gates** plus **7 $T$-gates** (reducible to 4 $T$-gates when relative phases are permissible or via measurement-based uncomputation). On sparse physical connectivity lattices such as IBM heavy-hex (degree at most 3), embedding even one `CCX` among three logical qubits triggers additional `SWAP` routing passes and idle-time exposure, explaining why hardware-aware transpiler synthesis, qubit placement, and layout optimization levels reshape total depth and circuit fidelity dramatically."
                        ),
                    ),
                    equations=[
                        r"\text{SWAP} = \text{CNOT}_{0\to 1}\,\text{CNOT}_{1\to 0}\,\text{CNOT}_{0\to 1} = \text{CNOT}_{0\to 1}\,(H\otimes H)\,\text{CNOT}_{0\to 1}\,(H\otimes H)\,\text{CNOT}_{0\to 1}",
                        r"U \in SU(4) \implies U = (A_1\otimes A_2)\, \exp\!\big(i(\alpha X\otimes X + \beta Y\otimes Y + \gamma Z\otimes Z)\big)\,(B_1\otimes B_2)",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Phase Kickback General y Reversión (H⊗H) CNOT (H⊗H)",
                            en="Formal Proof · General Eigenstate Phase Kickback & (H⊗H) CNOT (H⊗H) Reversal",
                        ),
                        summary=BiText(
                            es="Derivamos algebraicamente por qué un autoestado en el objetivo transfiere su fase propia al control sin entrelazarse y probamos la inversión Hadamard de CNOT.",
                            en="Algebraic proof that a target eigenstate kicks its eigenvalue onto the control without entangling, plus Hadamard reversal of CNOT.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Acción de Ctrl-U sobre un autoestado U|u⟩ = e^{iφ}|u⟩", en="Step 1 · Action of Ctrl-U on eigenstate U|u⟩ = e^{iφ}|u⟩"),
                                explanation=BiText(
                                    es="Sea el control en cualquier superposición α|0⟩ + β|1⟩ y el objetivo en un autoestado |u⟩ de U. Expandimos el proyector de Ctrl-U.",
                                    en="Set control in α|0⟩ + β|1⟩ and target in eigenstate |u⟩ of U, expanding Ctrl-U = |0⟩⟨0|⊗I + |1⟩⟨1|⊗U.",
                                ),
                                equation=r"\text{Ctrl-}U\big((\alpha|0\rangle + \beta|1\rangle)\otimes|u\rangle\big) = \alpha|0\rangle\otimes|u\rangle + \beta|1\rangle\otimes(U|u\rangle) = \alpha|0\rangle|u\rangle + e^{i\phi}\beta|1\rangle|u\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Factorización de |u⟩ intacto (Phase Kickback)", en="Step 2 · Factoring out intact |u⟩ (Phase Kickback)"),
                                explanation=BiText(
                                    es="Como |u⟩ aparece en ambos sumandos, factorizamos |u⟩ hacia la derecha: el objetivo queda sin alterarse ni entrelazarse mientras e^{iφ} retrocede como fase relativa del control.",
                                    en="Because |u⟩ appears identically in both terms, factor it out on the right: the target stays unentangled while e^{iφ} kicks back onto the control.",
                                ),
                                equation=r"\text{Ctrl-}U\big((\alpha|0\rangle + \beta|1\rangle)\otimes|u\rangle\big) = (\alpha|0\rangle + e^{i\phi}\beta|1\rangle)\otimes|u\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Prueba rápida de (H⊗H) CNOT_{0→1} (H⊗H) = CNOT_{1→0}", en="Step 3 · Proof of (H⊗H) CNOT_{0→1} (H⊗H) = CNOT_{1→0}"),
                                explanation=BiText(
                                    es="Usamos H|0⟩⟨0|H = |+⟩⟨+| = ½(I+X), H|1⟩⟨1|H = |−⟩⟨−| = ½(I−X) y HXH = Z en CNOT_{0→1} = |0⟩⟨0|⊗I + |1⟩⟨1|⊗X.",
                                    en="Substitute H|0⟩⟨0|H = ½(I+X), H|1⟩⟨1|H = ½(I−X), and HXH = Z into (H⊗H)(|0⟩⟨0|⊗I + |1⟩⟨1|⊗X)(H⊗H).",
                                ),
                                equation=r"\frac{1}{2}(I+X)\otimes I + \frac{1}{2}(I-X)\otimes Z = I\otimes\frac{I+Z}{2} + X\otimes\frac{I-Z}{2} = I\otimes|0\rangle\langle 0| + X\otimes|1\rangle\langle 1| = \text{CNOT}_{1\to 0}",
                            ),
                        ],
                        takeaway=BiText(
                            es="El Phase Kickback es la piedra angular de Deutsch-Jozsa, Bernstein-Vazirani, Grover y QPE: transforma oráculos reversibles clásicos y autoestados unitarios en interferencia de fases sobre el registro de control.",
                            en="Phase Kickback powers Deutsch-Jozsa, Bernstein-Vazirani, Grover, and QPE by encoding target eigenvalues cleanly as relative phases on the control register.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Resuelto: Verificación KAK SWAP, Little-Endian y Kickback en Qiskit",
                        en="3. Worked Example: 3-CNOT KAK SWAP, Little-Endian Indexing & Kickback in Qiskit",
                    ),
                    body=BiText(
                        es=(
                            "Pongamos a prueba en Python y Qiskit tres identidades clave de 2 qubits de manera simultánea:\n"
                            "1. **Verificación de `little-endian` en `Statevector`**: preparamos `qc.x(0)` en 2 qubits (dejando `q1 = 0, q0 = 1`) y comprobamos que el estado con probabilidad 1.0 es `'01'` en `probabilities_dict()` y ocupa exactamente el índice `1` en `sv.data`.\n"
                            "2. **Identidad de `SWAP` en 3 CNOTs (y usando solo `CNOT_{0→1}` + Hadamards)**: reemplazando la `CNOT_{1→0}` central por `(H⊗H) CNOT_{0→1} (H⊗H)`, obtenemos la matriz exacta de `SWAP` incluso si un chip direccional únicamente soportara `CX(0, 1)`!\n"
                            "3. **Phase Kickback con fase arbitraria `cp(pi/3)`**: si el objetivo está en $|1\\rangle$ (autoestado de $P(\\pi/3) = \\operatorname{diag}(1, e^{i\\pi/3})$ con autovalor $e^{i\\pi/3}$) y el control en $|+\\rangle$, aplicar `cp(pi/3, 0, 1)` deja el control en $\\frac{|0\\rangle + e^{i\\pi/3}|1\\rangle}{\\sqrt{2}}$ y medir el control en base $X$ (`qc.h(0)`) entrega $P(0) = \\cos^2(\\pi/6) = 0.75$ y $P(1) = 0.25$ mientras el objetivo permanece inalterado en $|1\\rangle$.\n\n"
                            "**Diagnóstico fino de separabilidad vs. entrelazamiento durante kickback:** observa un fenómeno decisivo en el tercer experimento anterior: debido a que preparamos el qubit objetivo $q_1$ exactamente en un autoestado de $P(\\pi/3)$ (con autovalor $e^{i\\pi/3}$), `cp(pi/3)` nunca entrelaza el control y el objetivo: si calculamos la traza parcial de cualquier subsistema, ambos mantienen pureza unidad ($\\operatorname{Tr}(\\rho_0^2) = \\operatorname{Tr}(\\rho_1^2) = 1.0$) antes y después de la interferencia en $H$. En contraste, si inicializáramos el objetivo en una superposición $|+\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + |1\\rangle)$ fuera de la base propia del operador controlado, las dos ramas de autovalor distinto ($+1$ y $e^{i\\pi/3}$) quedarían correlacionadas con el control produciendo entrelazamiento genuino cuya magnitud crece proporcionalmente a $\\sin(\\phi/2)$. Asimismo, nuestra segunda prueba confirma que cualquier procesador direccional restringido a compuertas `cx(0, 1)` unidireccionales conserva universalidad plena combinando `H` en control y objetivo."
                        ),
                        en=(
                            "Let us verify three foundational 2-qubit identities directly in Python & Qiskit:\n"
                            "1. **Little-Endian `Statevector` indexing**: apply `qc.x(0)` on 2 qubits (`q1=0, q0=1`) and confirm `probabilities_dict()` reports `'01'` sitting cleanly at `sv.data[1]`.\n"
                            "2. **Directional 3-CNOT `SWAP` identity**: replacing the middle reversed `cx(1, 0)` with `(H⊗H) cx(0, 1) (H⊗H)` yields the exact `SWAP` unitary via `Operator.equiv`, proving any chip with unidirectional CNOT + H remains universal.\n"
                            "3. **Controlled-Phase Kickback (`cp(pi/3)`)**: preparing control `q0` in $|+\\rangle$ and target `q1` in eigenstate $|1\\rangle$ kicks eigenvalue $e^{i\\pi/3}$ back onto `q0`; rotating `q0` back with $H$ yields $P(q_0=0) = \\cos^2(\\pi/6) = 0.75$ with zero entanglement!\n\n"
                            "**Fine diagnostic separating phase kickback from entanglement:** pay close attention to purity in Experiment 3 above. Because target $q_1$ starts cleanly inside an eigenstate $|1\\rangle$ of $P(\\pi/3)$ with scalar eigenvalue $e^{i\\pi/3}$, applying `cp(pi/3, 0, 1)` transfers phase strictly cleanly onto control $q_0$ with zero entanglement: evaluating reduced density matrices gives $\\operatorname{Tr}(\\rho_0^2) = \\operatorname{Tr}(\\rho_1^2) = 1.0$ throughout! Conversely, preparing $q_1$ in non-eigenstate superposition $|+\\rangle = (|0\\rangle + |1\\rangle)/\\sqrt{2}$ couples distinct eigenvalues $+1$ and $e^{i\\pi/3}$ to control branches $|0\\rangle$ and $|1\\rangle$, immediately generating bipartite entanglement that lowers subsystem purity strictly below unity as $\\sin(\\phi/2)$ increases. Simultaneously, Experiment 2 proves numerically via `Operator.equiv` that unidirectional `cx(0, 1)` hardware graphs plus single-qubit Hadamards synthesize exact bidirectional `SWAP` operations."
                        ),
                    ),
                    equations=[
                        r"\text{CP}(\pi/3)(|+\rangle_0 \otimes |1\rangle_1) = \frac{|0\rangle + e^{i\pi/3}|1\rangle}{\sqrt{2}} \otimes |1\rangle_1 \xrightarrow{H\otimes I} P(q_0=0) = \cos^2\!\left(\frac{\pi}{6}\right) = 0.75",
                    ],
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Equivalencia SWAP-3CNOT Direccional y Kickback Cuantitativo cp(π/3)",
                            en="Worked Example · Directional 3-CNOT SWAP & Quantitative cp(π/3) Kickback",
                        ),
                        problem=BiText(
                            es="Verifica en Qiskit: (a) que 3 CNOTs (usando solo cx(0,1) + H) equivalen exactamente a `qc.swap(0,1)`; (b) el índice `1` para `x(0)`; y (c) que `cp(pi/3, 0, 1)` sobre `|+⟩⊗|1⟩` da `P(11)=0.25` y `P(10)=0.75` tras `h(0)`.",
                            en="Verify in Qiskit: (a) 3 unidirectional `cx(0,1)` + `H` gates match `qc.swap(0,1)` via `Operator.equiv`; (b) index `1` holds `'01'`; and (c) `cp(pi/3, 0, 1)` on `|+⟩⊗|1⟩` gives `P(10)=0.75` and `P(11)=0.25` after `h(0)`.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Verificación little-endian", en="Step 1 · Little-endian check"),
                                explanation=BiText(
                                    es="Al aplicar x(0) sobre |00⟩, sv.data[1] vale 1.0 y probabilities_dict() contiene {'01': 1.0}.",
                                    en="Applying x(0) on |00⟩ sets sv.data[1] == 1.0 and probabilities_dict() == {'01': 1.0}.",
                                ),
                                equation=r"X_0 |00\rangle = |q_1=0,\, q_0=1\rangle = [0, 1, 0, 0]^T",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · SWAP con CNOTs direccionales + Hadamards", en="Step 2 · SWAP via unidirectional CNOTs + Hadamards"),
                                explanation=BiText(
                                    es="Construimos cx(0,1); h([0,1]); cx(0,1); h([0,1]); cx(0,1) y comparamos con Operator(swap) usando Operator.equiv.",
                                    en="Compose cx(0,1); h([0,1]); cx(0,1); h([0,1]); cx(0,1) and confirm Operator.equiv against SWAP.",
                                ),
                                equation=r"\text{CX}_{0\to 1}(H\otimes H)\text{CX}_{0\to 1}(H\otimes H)\text{CX}_{0\to 1} = \text{SWAP}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Kickback continuo con cp(π/3)", en="Step 3 · Continuous kickback via cp(π/3)"),
                                explanation=BiText(
                                    es="Preparamos q1=|1⟩ y q0=|+⟩, aplicamos cp(pi/3, 0, 1) y h(0). Como q1=1 fijo (bit izquierdo), medimos '10' (q0=0) con 0.75 y '11' (q0=1) con 0.25.",
                                    en="Prepare q1=|1⟩ and q0=|+⟩, apply cp(pi/3, 0, 1) then h(0). With q1=1 fixed (left bit), we measure '10' (0.75) and '11' (0.25).",
                                ),
                                equation=r"\text{probs} = \{'10': 0.75,\; '11': 0.25\}",
                            ),
                        ],
                        result=BiText(
                            es="Toda puerta controlada puede transferir autovalores complejos e^{iφ} al qubit de control sin entrelazar cuando el objetivo habita un autoestado.",
                            en="Any controlled unitary transfers complex eigenvalues e^{iφ} onto the control wire with zero entanglement when the target sits in an eigenstate.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import Operator, Statevector\n\n"
                            "le_qc = QuantumCircuit(2); le_qc.x(0)\n"
                            "sv_le = Statevector.from_instruction(le_qc)\n"
                            "print('Little-endian x(0) idx 1 == 1?:', np.isclose(abs(sv_le.data[1]), 1.0), sv_le.probabilities_dict())\n\n"
                            "sw_ref = QuantumCircuit(2); sw_ref.swap(0, 1)\n"
                            "sw_dir = QuantumCircuit(2)\n"
                            "sw_dir.cx(0, 1); sw_dir.h([0, 1]); sw_dir.cx(0, 1); sw_dir.h([0, 1]); sw_dir.cx(0, 1)\n"
                            "print('Unidirectional 3-CNOT == SWAP?:', Operator(sw_dir).equiv(Operator(sw_ref)))\n\n"
                            "kb = QuantumCircuit(2)\n"
                            "kb.h(0); kb.x(1)          # q0=|+>, q1=|1>\n"
                            "kb.cp(math.pi / 3.0, 0, 1)\n"
                            "kb.h(0)\n"
                            "probs = {k: round(float(v), 4) for k, v in Statevector.from_instruction(kb).probabilities_dict().items()}\n"
                            "print('Kickback probs after H(0):', probs)\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Puente Algorítmico y Errores Comunes con Puertas de 2 Qubits",
                        en="4. Algorithmic Bridge & Common Pitfalls with 2-Qubit Gates",
                    ),
                    body=BiText(
                        es=(
                            "El mecanismo de Phase Kickback es la pieza maestra detrás del aceleramiento de casi todos los algoritmos cuánticos clásicos:\n"
                            "* **Oráculos de Deutsch-Jozsa, Bernstein-Vazirani y Grover**: un oráculo booleano reversible aplica $|x\\rangle|y\\rangle \\mapsto |x\\rangle|y \\oplus f(x)\\rangle$. Si simplemente fijamos la ancilla en $|-\\rangle$, el kickback transforma $U_f$ automáticamente en un **oráculo de fase** $(-1)^{f(x)}|x\\rangle|-\rangle$, marcando la solución con un signo negativo sin cambiar los valores clásicos de entrada.\n"
                            "* **Estimación Cuántica de Fase (QPE) y Shor**: en QPE, aplicamos potencias controladas $U^{2^k}$ sobre un autoestado $U|u\\rangle = e^{2\\pi i\\varphi}|u\\rangle$. Por kickback, el $k$-ésimo qubit de control recibe la fase relativa $e^{2\\pi i (2^k \\varphi)}$ y la QFT inversa decodifica los bits de $\\varphi$ sin alterar nunca $|u\\rangle$.\n\n"
                            "**Errores típicos:** (1) olvidar el orden little-endian al escribir `'01'` vs `'10'` en `qiskit`; (2) asumir que toda aplicación de `CNOT` entrelaza dos qubits (`CNOT(|+⟩|−⟩) = |−⟩|−⟩` y `CNOT(|0⟩|0⟩) = |00⟩` producen cero entrelazamiento); (3) pensar que si cambias el orden de control y objetivo en `CX(c, t)` solo cambia la dirección clásica, olvidando que en superposición ambas bases interactúan por dualidad Hadamard.\n\n"
                            "**Presupuesto de error de 2 qubits y propagación de errores Clifford:** dado que las puertas nativas de 2 qubits exhiben tasas de error entre $2 \\times 10^{-3}$ y $8 \\times 10^{-3}$ (casi un orden de magnitud superiores a `sx` y enormemente mayores que `Virtual-Rz`), cada `SWAP` insertado por enrutamiento SABRE sobre una malla *heavy-hex* añade tres compuertas entrelazantes físicas junto con tiempo adicional de relajación $T_1/T_2$, erosionando la señal exponencialmente. Además, entender la propagación de errores de Pauli bajo `CNOT` resulta vital para algoritmos y QEC: una falla $X$ en el qubit de control se copia hacia el objetivo ($\\text{CNOT}(X\\otimes I)\\text{CNOT} = X\\otimes X$), mientras una falla $Z$ en el qubit objetivo retrocede exactamente al control ($\\text{CNOT}(I\\otimes Z)\\text{CNOT} = Z\\otimes Z$). Reconocer esta dualidad asimétrica permite diseñar circuitos tolerantes y evitar que un único error local contamine múltiples registros lógicos."
                        ),
                        en=(
                            "Phase Kickback sits at the algorithmic core of nearly every foundational quantum speedup:\n"
                            "* **Deutsch-Jozsa, Bernstein-Vazirani & Grover oracles**: initializing the target ancilla in $|-\\rangle$ converts a reversible Boolean adder $|x\\rangle|y\\rangle \\mapsto |x\\rangle|y \\oplus f(x)\\rangle$ directly into a phase oracle $(-1)^{f(x)}|x\\rangle|-\rangle$.\n"
                            "* **Quantum Phase Estimation (QPE) & Shor**: controlled powers $U^{2^k}$ acting on eigenstate $U|u\\rangle = e^{2\\pi i\\varphi}|u\\rangle$ kick phases $e^{2\\pi i (2^k\\varphi)}$ into the control register for the inverse QFT to read out while $|u\\rangle$ remains pristine.\n\n"
                            "**Three frequent mistakes to watch:** (1) mixing up little-endian `'01'` vs `'10'` when reading Qiskit counts; (2) believing every `CNOT` entangles qubits (`CNOT(|+⟩|−⟩) = |−⟩|−⟩` stays 100% separable); and (3) forgetting that `CZ(0,1) == CZ(1,0)` even though `CX(0,1) != CX(1,0)`.\n\n"
                            "**Two-qubit error budgets & Pauli error propagation rules:** on real NISQ hardware, native two-qubit entangling gates exhibit error rates between $2 \\times 10^{-3}$ and $8 \\times 10^{-3}$ (an order of magnitude worse than physical `sx` and dominating zero-error `Virtual-Rz`). Every uncancelled `SWAP` injected by SABRE routing across heavy-hex or linear coupling topologies costs three physical CNOT/CZ pulses plus extra idle $T_1/T_2$ exposure, shrinking circuit fidelity exponentially. Equally critical for debugging and QEC syndrome extraction is tracking how Pauli errors propagate across `CNOT`: an $X$ bit-flip on the control copies forward onto the target ($\\text{CNOT}(X\\otimes I)\\text{CNOT} = X\\otimes X$), whereas a $Z$ phase-flip on the target kicks backward onto the control ($\\text{CNOT}(I\\otimes Z)\\text{CNOT} = Z\\otimes Z$). Mastering that forward-$X$ / backward-$Z$ asymmetry underpins both phase-kickback algorithms and fault-tolerant parity checks."
                        ),
                    ),
                    equations=[
                        r"U_f\big(|x\rangle \otimes |-\rangle\big) = (-1)^{f(x)}|x\rangle \otimes |-\rangle, \qquad \text{Ctrl-}U^{2^k}\big(|+\rangle|u\rangle\big) = \frac{|0\rangle + e^{2\pi i 2^k \varphi}|1\rangle}{\sqrt{2}}|u\rangle",
                    ],
                    code_example=(
                        "from qiskit import QuantumCircuit\n"
                        "from qiskit.quantum_info import Statevector\n\n"
                        "qc = QuantumCircuit(2)\n"
                        "qc.h(1)        # q1 (control) -> |+>\n"
                        "qc.x(0); qc.h(0)  # q0 (target) -> |->\n"
                        "qc.cx(1, 0)    # Phase kickback flips control q1 to |->\n"
                        "qc.h([0, 1])   # Rotate both |-> to |1>\n"
                        "print('Final after kickback + H:', Statevector.from_instruction(qc).probabilities_dict())\n"
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-kickback-eigenstate",
                        prompt=BiText(
                            es="¿Qué condición necesita el qubit objetivo |u⟩ para que CNOT_{c→t} transfiera una fase relativa al control SIN entrelazarse con él?",
                            en="What condition must the target state |u⟩ satisfy for CNOT_{c→t} to kick a relative phase back onto the control WITHOUT entangling?",
                        ),
                        options=[
                            BiText(es="Debe encontrarse inicializado en |0⟩ computacional puro para evitar colapsos previos", en="It must be initialized strictly in pure computational |0⟩ to prevent pre-collapse"),
                            BiText(es="Debe ser autoestado |−⟩ (o |+⟩) de X para poder factorizarse", en="It must be an X eigenstate |−⟩ (or |+⟩) so the product factors"),
                            BiText(es="Debe recibir antes una compuerta de fase T no Clifford tras ejecutar CNOT", en="It must first undergo a non-Clifford T rotation immediately after the CNOT gate"),
                            BiText(es="No importa el objetivo: cualquier estado devuelve fase sin crear entrelazamiento", en="Any arbitrary target state kicks a clean phase back without ever entangling"),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="Solo cuando X|u⟩ = λ|u⟩ con λ = ±1 el término compuesto factoriza en (|0⟩ + λ|1⟩)/√2 ⊗ |u⟩ sin entrelazamiento.",
                            en="Only when X|u⟩ = λ|u⟩ (λ = ±1) does the joint state factor cleanly into (|0⟩ + λ|1⟩)/√2 ⊗ |u⟩ with zero entanglement.",
                        ),
                        misconception_tag="kickback-direction",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="phase_kickback",
                title=BiText(
                    es="Observar Phase Kickback en Tiempo Real (Circuit Studio)",
                    en="Watch Phase Kickback Step-by-Step in Circuit Studio",
                ),
                instructions=BiText(
                    es="Ejecuta el preset Phase Kickback, avanza puerta a puerta con el Stepper y verifica en Círculos/Bloch cómo q0 cambia de |+⟩ a |−⟩ sin alterarse q1.",
                    en="Run the Phase Kickback preset, step gate-by-gate with the Scrubber, and watch in Circles/Bloch how control q0 flips from |+⟩ to |−⟩ while q1 stays unchanged.",
                ),
                default_result_tab="circles",
                missions=[
                    LabMission(
                        id="mission-kickback-poe",
                        title=BiText(
                            es="Misión POE: Verifica el retroceso de fase en Circuit Studio",
                            en="POE Mission: Verify Phase Kickback in Circuit Studio",
                        ),
                        poe_predict_prompt=BiText(
                            es="El preset `phase_kickback` prepara |+⟩ en q0 y |−⟩ en q1, aplica CNOT(0→1) y luego H en q0. ¿Qué estados aparecerán al medir?",
                            en="Preset `phase_kickback` prepares |+⟩ on q0 and |−⟩ on q1, applies CNOT(0→1), then H on q0. Which bitstrings will appear on measurement?",
                        ),
                        poe_predict_options=[
                            BiText(es="Solo '00' y '10' porque CNOT nunca modifica el bit q0", en="Only '00' and '10' since CNOT never alters the q0 control"),
                            BiText(es="Solo '01' y '11' (q0=1 determinista gracias al kickback de −1)", en="Only '01' and '11' (q0=1 deterministically from −1 kickback)"),
                            BiText(es="Únicamente '00' con 100% por interferencia constructiva en ambos", en="Strictly '00' at 100% from double constructive cancellation"),
                            BiText(es="Distribución uniforme de los cuatro resultados 00, 01, 10, 11", en="Uniform 25% mix over all four bitstrings 00, 01, 10, 11"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Simula `phase_kickback` y verifica que las únicas cadenas medidas sean '01' y '11' (bit derecho q0 = 1 con probabilidad ≥ 95%).",
                            en="Simulate `phase_kickback` and verify measured outcomes concentrate exclusively on '01' and '11' (rightmost q0 = 1 at ≥ 95%).",
                        ),
                        verify_kind="circuit_state",
                        verify_params={"expected_outcomes": ["01", "11"], "min_combined_prob": 0.95},
                        explain_prompt=BiText(
                            es="Confirma usando la barra paso a paso del estudio que justo tras CNOT ambos vectores quedan en el eje −X antes de que el último H convierta q0 en |1⟩.",
                            en="Check in the step-through scrubber that immediately after CNOT the control vector lands at −X before the final H turns q0 into |1⟩.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-little-endian",
                    prompt=BiText(
                        es="En un circuito Qiskit de 2 qubits inicializado en |00⟩, aplicas únicamente `qc.x(0)` y mides ambos qubits. ¿Qué bitstring reporta `get_counts()`?",
                        en="In a 2-qubit Qiskit circuit initialized to |00⟩, you apply only `qc.x(0)` and measure both qubits. What bitstring does `get_counts()` report?",
                    ),
                    options=[
                        BiText(es="'10', ya que el qubit de menor índice ocupa siempre la primera posición de la izquierda en el diagrama", en="'10', because the lowest qubit index always occupies the leftmost position in string dumps"),
                        BiText(es="'11', ya que la puerta X(0) invierte la paridad global conjunta de los dos registros clásicos", en="'11', because the X(0) gate flips total joint parity across both classical measurement bits"),
                        BiText(es="'01' (little-endian |q1 q0⟩)", en="'01' (little-endian |q1 q0⟩)"),
                        BiText(es="'00', ya que sin Hadamard previa la puerta X no actualiza los contadores del simulador", en="'00', because without a prior Hadamard the X gate leaves counts unchanged"),
                    ],
                    correct_index=2,
                    misconception_tag="little-endian",
                    explanation=BiText(
                        es="Qiskit adopta orden little-endian |q1 q0⟩: q0 es el bit menos significativo (derecha), así que |q1=0, q0=1⟩ se imprime como '01'.",
                        en="Qiskit follows little-endian |q1 q0⟩: q0 is the least-significant rightmost bit, so |q1=0, q0=1⟩ renders as '01'.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): En representación matricial del vector de estado `Statevector([a, b, c, d])` en Qiskit, ¿a qué posición del arreglo corresponde el estado |01⟩ (`q1=0, q0=1`)?",
                        en="Tier 2 (Reasoning): Inside Qiskit's statevector array `Statevector([a, b, c, d])`, which element holds the amplitude of |01⟩ (`q1=0, q0=1`)?",
                    ),
                    tier2_options=[
                        BiText(
                            es="El índice 1 (`b`), porque en binario '01' vale 1.",
                            en="Index 1 (`b`), because binary '01' equals integer 1.",
                        ),
                        BiText(
                            es="El índice 2 (`c`), porque en álgebra lineal siempre se coloca q0 como el bit más significativo a la izquierda.",
                            en="Index 2 (`c`), because linear algebra conventions always place q0 as the leftmost most-significant bit.",
                        ),
                        BiText(
                            es="El índice 3 (`d`), porque los componentes excitados con q0=1 se agrupan siempre al final del vector completo.",
                            en="Index 3 (`d`), because any excited component with q0=1 is packed at the tail of the statevector.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Counts y Statevector son 100% consistentes en Qiskit: 'q1 q0' = '01' está siempre en índice binario 1.",
                        en="Qiskit keeps counts and Statevector indices aligned: bitstring 'q1 q0' = '01' maps directly to index 1.",
                    ),
                ),
                QuizQuestion(
                    id="q2-cz-symmetry",
                    prompt=BiText(
                        es="¿En qué se diferencia `qc.cz(0, 1)` de `qc.cz(1, 0)` sobre cualquier estado de entrada de 2 qubits?",
                        en="How does `qc.cz(0, 1)` differ from `qc.cz(1, 0)` on an arbitrary 2-qubit input state?",
                    ),
                    options=[
                        BiText(es="En nada: ambos operadores equivalen exactamente a diag(1, 1, 1, −1)", en="Not at all: both operators equal diag(1, 1, 1, −1) identically"),
                        BiText(es="Intercambian el signo entre |01⟩ y |10⟩ según qué índice de qubit aparezca primero como control", en="They flip signs differently between |01⟩ and |10⟩ depending on which qubit wire is listed first"),
                        BiText(es="cz(1, 0) equivale a concatenar SWAP completo seguido de una puerta CNOT sobre q0", en="cz(1, 0) equals concatenating a full SWAP followed by a CNOT gate targeting q0"),
                        BiText(es="Solo cz(0, 1) puede crear un estado de Bell máximamente entrelazado junto con puertas Hadamard", en="Only cz(0, 1) can generate a maximally entangled Bell state alongside Hadamard gates"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="CZ invierte el signo exclusivamente en |11⟩, una condición completamente simétrica en ambos qubits.",
                        en="CZ negates the phase solely on |11⟩, treating both qubits symmetrically.",
                    ),
                ),
                QuizQuestion(
                    id="q3-kickback-target",
                    prompt=BiText(
                        es="Se prepara el estado |+⟩₀ ⊗ |−⟩₁ y se aplica CNOT(control=q0, target=q1). ¿Cuál es el estado de 2 qubits resultante?",
                        en="You prepare |+⟩₀ ⊗ |−⟩₁ and apply CNOT(control=q0, target=q1). What is the resulting 2-qubit state?",
                    ),
                    options=[
                        BiText(es="Un estado de Bell máximo |Φ+⟩ = (|00⟩+|11⟩)/√2 entre los dos registros físicos", en="A maximally entangled Bell pair |Φ+⟩ = (|00⟩+|11⟩)/√2 across both physical wires"),
                        BiText(es="|+⟩₀ ⊗ |−⟩₁ sin cambio alguno, ya que q1 no sufre ninguna inversión de bit medible", en="|+⟩₀ ⊗ |−⟩₁ unchanged because q1 picks up no observable bit flip"),
                        BiText(es="|+⟩₀ ⊗ |+⟩₁ tras cambiar el signo relativo interno del qubit objetivo q1 exclusivamente", en="|+⟩₀ ⊗ |+⟩₁ after flipping solely the internal relative sign on target q1"),
                        BiText(es="|−⟩₀ ⊗ |−⟩₁ (kickback de fase hacia q0)", en="|−⟩₀ ⊗ |−⟩₁ (phase kickback onto q0)"),
                    ],
                    correct_index=3,
                    misconception_tag="phase-kickback",
                    explanation=BiText(
                        es="Como X|−⟩ = −|−⟩, CNOT(|+⟩|−⟩) = (|0⟩|−⟩ + |1⟩(−|−⟩))/√2 = |−⟩₀ ⊗ |−⟩₁: el control cambia de |+⟩ a |−⟩.",
                        en="Because X|−⟩ = −|−⟩, CNOT(|+⟩|−⟩) yields |−⟩₀ ⊗ |−⟩₁: the control flips from |+⟩ to |−⟩.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): Mucha gente piensa que una puerta CNOT solo altera al qubit objetivo. ¿Por qué cambió aquí el estado del qubit de control?",
                        en="Tier 2 (Reasoning): People often assume CNOT can only change its target qubit. Why did the control qubit change here?",
                    ),
                    tier2_options=[
                        BiText(
                            es="En la base X, (H⊗H)CNOT(H⊗H) invierte control y objetivo: |−⟩ absorbe X|−⟩ = −|−⟩ y el signo retrocede a la rama |1⟩ del control.",
                            en="In the Hadamard (X) basis, (H⊗H)CNOT(H⊗H) swaps roles: X|−⟩ = −|−⟩ returns −1 onto the control's |1⟩ branch.",
                        ),
                        BiText(
                            es="Porque CNOT envía información hacia atrás en el tiempo cuando el objetivo está preparado en superposición.",
                            en="Because CNOT transmits measurement collapse backward in time whenever the target starts in superposition.",
                        ),
                        BiText(
                            es="Porque las puertas de dos qubits siempre introducen acoplamiento parásito hacia atrás sobre el control.",
                            en="Because physical two-qubit gates always leak backward cross-talk phases onto control wires.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="No se viola ninguna causalidad: la operación conjunta cambia el signo de |1⟩_c|−⟩_t, que factoriza en |−⟩_c ⊗ |−⟩_t.",
                        en="No backward causation occurs: the joint unitary negates |1⟩_c|−⟩_t, factoring directly into |−⟩_c ⊗ |−⟩_t.",
                    ),
                ),
                QuizQuestion(
                    id="q4-hadamard-cnot-flip",
                    prompt=BiText(
                        es="¿A qué circuito equivale la secuencia (H⊗H) · CNOT_{0→1} · (H⊗H)?",
                        en="Which single gate does the circuit (H⊗H) · CNOT_{0→1} · (H⊗H) equal?",
                    ),
                    options=[
                        BiText(es="La puerta SWAP(0, 1) completa que intercambia estados entre ambos qubits", en="A full SWAP(0, 1) gate exchanging states across both qubits"),
                        BiText(es="CNOT_{1→0} (invierte control y target)", en="CNOT_{1→0} (reverses control and target)"),
                        BiText(es="La puerta identidad I⊗I sin ningún cambio apreciable sobre las amplitudes", en="Identity I⊗I leaving every two-qubit amplitude completely untouched"),
                        BiText(es="La puerta simétrica CZ(0, 1) actuando en la base computacional Z", en="The symmetric CZ(0, 1) gate acting in the Z computational basis"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Al encerrar la CNOT entre cuatro Hadamards se invierte dirección de control y target: una identidad estándar en arquitecturas con CNOT direccionales.",
                        en="Conjugating CNOT with Hadamards on all four terminals reverses control and target: a classic compilation identity.",
                    ),
                ),
                QuizQuestion(
                    id="q5-kak-swap-cnot",
                    prompt=BiText(
                        es="Según la descomposición óptima de Cartan/KAK en SU(4), ¿cuál es el número mínimo exacto de puertas CNOT requerido para implementar un SWAP(0, 1) y cuál es la cota máxima para CUALQUIER unitaria de 2 qubits?",
                        en="By optimal Cartan/KAK decomposition in SU(4), what is the exact minimum CNOT count for SWAP(0, 1) and the universal upper bound for ANY 2-qubit unitary?",
                    ),
                    options=[
                        BiText(es="Mínimo 2 CNOTs para SWAP y hasta 4 CNOTs para una unitaria general de SU(4)", en="Minimum 2 CNOTs for SWAP and up to 4 CNOTs for a general SU(4) unitary"),
                        BiText(es="Mínimo 6 CNOTs para SWAP y hasta 12 CNOTs para una unitaria general de SU(4)", en="Minimum 6 CNOTs for SWAP and up to 12 CNOTs for a general SU(4) unitary"),
                        BiText(es="Exactamente 3 CNOTs para SWAP y como máximo 3 CNOTs para cualquier puerta en SU(4)", en="Strictly 3 CNOTs for SWAP and at most 3 CNOTs for any SU(4) gate"),
                        BiText(es="1 CNOT para SWAP combinada con cuatro rotaciones de fase virtuales Rz únicamente", en="1 CNOT for SWAP paired solely with four zero-duration Virtual-Rz rotations"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="KAK demuestra que 3 CNOTs más rotaciones locales 1Q bastan para SWAP y son cota máxima suficiente para toda puerta arbitraria de 2 qubits en SU(4).",
                        en="KAK guarantees 3 CNOTs plus local 1Q gates synthesize SWAP as well as any arbitrary SU(4) 2-qubit gate.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-2q-little-endian-idx",
                    prompt=BiText(
                        es="En un registro de 3 qubits $|q_2 q_1 q_0\\rangle$ en orden little-endian de Qiskit, preparas $q_2 = {q2}$, $q_1 = {q1}$ y $q_0 = {q0}$. ¿Qué índice entero `idx` del vector `Statevector.data[idx]` almacena la amplitud igual a 1.0?",
                        en="In a 3-qubit register $|q_2 q_1 q_0\\rangle$ following Qiskit little-endian ordering, you set $q_2 = {q2}$, $q_1 = {q1}$, and $q_0 = {q0}$. Which integer index `idx` of `Statevector.data[idx]` holds amplitude 1.0?",
                    ),
                    unit="index",
                    numeric_answer=5.0,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$\\text{{idx}} = 4 q_2 + 2 q_1 + 1 q_0$",
                        en="$\\text{{idx}} = 4 q_2 + 2 q_1 + 1 q_0$",
                    ),
                    explanation=BiText(
                        es="En little-endian `q0` tiene peso $2^0=1$, `q1` peso $2^1=2$ y `q2` peso $2^2=4$.",
                        en="In little-endian `q0` has weight $2^0=1$, `q1` weight $2^1=2$, and `q2` weight $2^2=4$.",
                    ),
                    misconception_tag="little-endian",
                    variants=[
                        NumericVariant(params={"q2": 1, "q1": 0, "q0": 1}, numeric_answer=5.0),
                        NumericVariant(params={"q2": 0, "q1": 1, "q0": 1}, numeric_answer=3.0),
                        NumericVariant(params={"q2": 1, "q1": 1, "q0": 0}, numeric_answer=6.0),
                    ],
                ),
                NumericQuestion(
                    id="num-2q-cp-kickback-prob",
                    prompt=BiText(
                        es="Aplicas `cp(phi, control=0, target=1)` sobre $|+\\rangle_0 \\otimes |1\\rangle_1$ con $\\phi = {deg}^\\circ$, seguido de $H$ sobre el control $q_0$. Calcula la probabilidad exacta de medir $q_0 = 1$ al final ($P(q_0=1) = \\sin^2(\\phi/2)$).",
                        en="You run `cp(phi, control=0, target=1)` on $|+\\rangle_0 \\otimes |1\\rangle_1$ at $\\phi = {deg}^\\circ$, followed by $H$ on control $q_0$. Compute the final probability of observing $q_0 = 1$ ($P(q_0=1) = \\sin^2(\\phi/2)$).",
                    ),
                    unit="",
                    numeric_answer=0.25,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="Por kickback $q_0 \\to (|0\\rangle + e^{{i\\phi}}|1\\rangle)/\\sqrt{{2}}$, y tras $H$ da $P(1) = \\sin^2(\\phi/2)$.",
                        en="By kickback $q_0 \\to (|0\\rangle + e^{{i\\phi}}|1\\rangle)/\\sqrt{{2}}$, then $H$ yields $P(1) = \\sin^2(\\phi/2)$.",
                    ),
                    explanation=BiText(
                        es="La fase controlada retrocede al control exactamente igual que un giro $P(\\phi)$ aislado en $q_0$.",
                        en="Controlled-phase kickback transfers $e^{{i\\phi}}$ onto control $q_0$ without entangling.",
                    ),
                    misconception_tag="phase-kickback",
                    variants=[
                        NumericVariant(params={"deg": 60}, numeric_answer=0.25),
                        NumericVariant(params={"deg": 90}, numeric_answer=0.50),
                        NumericVariant(params={"deg": 180}, numeric_answer=1.00),
                    ],
                ),
                NumericQuestion(
                    id="num-2q-swap-cnots",
                    prompt=BiText(
                        es="En un chip con acoplamiento lineal donde `q0` está a distancia de ${hops}$ saltos (`SWAP`s) del qubit objetivo para una puerta `CX`, más 1 `CX` final al alcanzarse vecindad, ¿cuántas `CX` físicas totales se ejecutan sin optimización inversa si cada `SWAP` cuesta 3 `CX` ($3 \\cdot \\text{{hops}} + 1$)?",
                        en="On a linear chain where moving data ${hops}$ hops (`SWAP`s) brings qubits adjacent before a final 1 `CX` gate, how many physical `CX` gates run (without gate cancellation) if each `SWAP` costs 3 `CX` ($3 \\cdot \\text{{hops}} + 1$)?",
                    ),
                    unit="CX",
                    numeric_answer=7.0,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$N_{{\\text{{CX}}}} = 3 \\cdot \\text{{hops}} + 1$",
                        en="$N_{{\\text{{CX}}}} = 3 \\cdot \\text{{hops}} + 1$",
                    ),
                    explanation=BiText(
                        es="Cada puerta SWAP se compila a exactamente 3 puertas CNOT nativas en hardware estándar.",
                        en="Every routed SWAP gate compiles down to 3 native CNOT gates.",
                    ),
                    variants=[
                        NumericVariant(params={"hops": 2}, numeric_answer=7.0),
                        NumericVariant(params={"hops": 3}, numeric_answer=10.0),
                        NumericVariant(params={"hops": 4}, numeric_answer=13.0),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="IBM Quantum Learning: Basics of Quantum Information (Multiple Systems)",
                    authors_or_org="John Watrous / IBM Quantum",
                    year=2025,
                    url="https://learning.quantum.ibm.com/course/basics-of-quantum-information/multiple-systems",
                ),
                Reference(
                    title="Qiskit Documentation: Bit Ordering (Little-Endian Convention)",
                    authors_or_org="IBM Quantum / Qiskit",
                    year=2026,
                    url="https://docs.quantum.ibm.com/guides/bit-ordering",
                ),
            ],
            tags=["two-qubit", "cnot", "cz", "little-endian", "phase-kickback", "kak"],
        ),
        Lesson(
            id="qm-entanglement-teleport",
            track_id="core-qm",
            order=4,
            title=BiText(
                es="Entrelazamiento (Bell/GHZ/W), No-Clonación, Bell-CHSH y Teletransportación",
                en="Entanglement (Bell/GHZ/W), No-Cloning, Bell-CHSH & Teleportation",
            ),
            summary=BiText(
                es="Capítulo completo de cátedra: base estabilizadora de Bell, desigualdad CHSH (cota clásica ≤ 2 vs. Tsirelson 2√2), demostración de No-Clonación, No-Comunicación, Teletransportación, Superdenso y clases GHZ vs. W.",
                en="Full university chapter: Bell stabilizer basis, CHSH inequality (classical ≤ 2 vs. Tsirelson bound 2√2), No-Cloning proof, No-Communication, Teleportation, Superdense Coding, and GHZ vs. W classes.",
            ),
            difficulty="intermediate",
            estimated_minutes=60,
            prerequisites=["qm-two-qubit-kickback"],
            learning_objectives=[
                BiText(
                    es="Demostrar el Teorema de No-Clonación y derivar la identidad de 4 ramas de la Teletransportación Cuántica.",
                    en="Prove the No-Cloning Theorem and derive the full 4-branch Quantum Teleportation identity.",
                ),
                BiText(
                    es="Evaluar la desigualdad Bell-CHSH en un par de Bell para alcanzar S = 2√2 > 2 y explicar por qué el entrelazamiento respeta la causalidad (No-Comunicación).",
                    en="Evaluate the Bell-CHSH correlator on a Bell pair reaching S = 2√2 > 2 and prove why entanglement respects relativity (No-Communication).",
                ),
                BiText(
                    es="Diferenciar Codificación Superdensa frente a Teletransportación y las clases tripartitas GHZ vs. W.",
                    en="Contrast Superdense Coding vs. Teleportation and tripartite GHZ vs. W entanglement robustness.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. La Base de Bell y Violación Bell-CHSH (Límite Clásico 2 vs. Tsirelson 2√2)",
                        en="1. Bell Stabilizer Basis & Bell-CHSH Violation (Classical 2 vs. Tsirelson 2√2)",
                    ),
                    body=BiText(
                        es=(
                            "Combinando una compuerta $H$ en el control y una `CNOT` sobre los cuatro estados de la base computacional obtenemos la **base ortonormal de Bell** en $\\mathbb{C}^4$:\n"
                            "$$|\\Phi^\\pm\\rangle = \\frac{|00\\rangle \\pm |11\\rangle}{\\sqrt{2}}, \\qquad |\\Psi^\\pm\\rangle = \\frac{|01\\rangle \\pm |10\\rangle}{\\sqrt{2}}$$\n"
                            "Lo notable de estos cuatro estados es que son los **autoestados simultáneos** de los dos operadores estabilizadores que conmutan entre sí $X\\otimes X$ y $Z\\otimes Z$: cada estado queda unívocamente etiquetado por un par de autovalores $(\\pm 1, \\pm 1)$! Por ejemplo, $|\\Phi^+\\rangle$ es el único estado con $(X\\otimes X)|\\Phi^+\\rangle = +|\\Phi^+\\rangle$ y $(Z\\otimes Z)|\\Phi^+\\rangle = +|\\Phi^+\\rangle$. Medir en la **base de Bell** equivale simplemente a medir ambos estabilizadores (lo cual el circuito inverso `cx(0,1); h(0)` convierte en mediciones individuales $Z$).\n\n"
                            "**Desigualdad de Bell-CHSH y Cota de Tsirelson:** en 1964 John Bell demostró cómo distinguir el entrelazamiento de cualquier modelo clásico de *variables ocultas locales* (LHV). Alice mide uno de dos observables $\\pm 1$ ($A_0 = Z, A_1 = X$) y Bob mide uno de dos observables rotados a $45^\\circ$: $B_0 = \\frac{Z+X}{\\sqrt{2}}$ y $B_1 = \\frac{Z-X}{\\sqrt{2}}$. Definimos la suma de correlaciones:\n\n"
                            "$$\\langle S \\rangle = \\langle A_0 B_0 \\rangle + \\langle A_0 B_1 \\rangle + \\langle A_1 B_0 \\rangle - \\langle A_1 B_1 \\rangle$$\n\n"
                            "Bajo *cualquier* teoría clásica determinista o probabilística local con $A_i, B_j \\in \\{\\pm 1\\}$, se cumple algebraicamente que $A_0(B_0 + B_1) + A_1(B_0 - B_1) = \\pm 2$ siempre (porque o bien $B_0+B_1 = \\pm 2, B_0-B_1=0$ o viceversa), forzando $|\\langle S \\rangle_{\\text{LHV}}| \\le 2$. En cambio, sobre el par cuántico $|\\Phi^+\\rangle$, como $\\langle Z\\otimes Z \\rangle = +1$ y $\\langle X\\otimes X \\rangle = +1$, cada uno de los tres primeros términos aporta $+1/\\sqrt{2}$ y el último $-(-1/\\sqrt{2})$, sumando:\n\n"
                            "$$\\langle \\Phi^+ | S | \\Phi^+ \\rangle = \\frac{4}{\\sqrt{2}} = 2\\sqrt{2} \\approx 2.8284 > 2$$\n\n"
                            "Este valor $2\\sqrt{2}$ es el límite máximo permitido por la mecánica cuántica, conocido como la **Cota de Tsirelson** (las correlaciones sin señalización más generales en teorías post-cuánticas llamadas cajas PR llegarían a 4, pero la naturaleza unitaria impide superar $2\\sqrt{2}$).\n\n"
                            "**Prueba algebraica de Tsirelson y pruebas sin lagunas experimentales:** elevando al cuadrado el operador hermítico $S = A_0(B_0 + B_1) + A_1(B_0 - B_1)$ con $A_i^2 = B_j^2 = I$ y conmutación entre partes $[A_i, B_j] = 0$, todos los productos cruzados simétricos se cancelan dejando la identidad algebraica exacta $S^2 = 4I - [A_0, A_1][B_0, B_1]$. Como cada conmutador dicotómico tiene norma acotada por $\\|[A_0, A_1]\\| \\le 2$ y $\\|[B_0, B_1]\\| \\le 2$, resulta necesariamente $\\|S^2\\| \\le 4 + 4 = 8$, forzando $|\\langle S \\rangle| \\le 2\\sqrt{2}$ en *todo* sistema cuántico de cualquier dimensión! En laboratorio, cerrar falsas explicaciones clásicas exige superar simultáneamente dos lagunas experimentales: la **laguna de localidad** (separación tipo espacio entre las elecciones aleatorias de base de Alice y Bob) y la **laguna de detección** (eficiencia global superior a $\\eta > 82.8\\%$ en pares simétricos para que los fotones perdidos no puedan sesgar el subconjunto observado).\n\n"
                            "**Juegos no-locales CHSH como protocolo de aleatoriedad certificada:** más allá de su rol fundacional en física cuántica, la desigualdad CHSH funciona en criptografía contemporánea como un juego cooperativo donde Alice y Bob ganan con probabilidad clásica máxima $\\frac{3}{4} = 75\\%$, pero alcanzan $\\cos^2(\\pi/8) \\approx 85.36\\%$ usando un par de Bell. Cualquier violación estadística sostenida por encima de $75\\%$ certifica entrelazamiento auténtico e imprevisibilidad física incluso si un fabricante adversario hubiese ensamblado los detectores."
                        ),
                        en=(
                            "Applying Hadamard $H$ followed by `CNOT` across the four computational states yields the orthonormal **Bell basis** of $\\mathbb{C}^4$:\n"
                            "$$|\\Phi^\\pm\\rangle = \\frac{|00\\rangle \\pm |11\\rangle}{\\sqrt{2}}, \\qquad |\\Psi^\\pm\\rangle = \\frac{|01\\rangle \\pm |10\\rangle}{\\sqrt{2}}$$\n"
                            "Remarkably, all four Bell states are **simultaneous eigenstates** of the two commuting stabilizers $X\\otimes X$ and $Z\\otimes Z$: each state carries a unique $(\\pm 1, \\pm 1)$ stabilizer fingerprint! Running the Bell inverse `cx(0,1); h(0)` translates a joint Bell-basis measurement straight into computational $Z$ readouts.\n\n"
                            "**Bell-CHSH Inequality & Tsirelson Bound:** in 1964 John Bell showed how joint experiments falsify any *local hidden variable* (LHV) theory. Alice picks from observables $A_0 = Z, A_1 = X$ ($\\pm 1$) while Bob picks from $45^\\circ$-tilted observables $B_0 = \\frac{Z+X}{\\sqrt{2}}, B_1 = \\frac{Z-X}{\\sqrt{2}}$. Consider the CHSH correlator:\n\n"
                            "$$\\langle S \\rangle = \\langle A_0 B_0 \\rangle + \\langle A_0 B_1 \\rangle + \\langle A_1 B_0 \\rangle - \\langle A_1 B_1 \\rangle$$\n\n"
                            "For *any* classical deterministic assignment $A_i, B_j \\in \\{\\pm 1\\}$, either $B_0+B_1 = 0$ or $B_0-B_1 = 0$, guaranteeing $|\\langle S \\rangle_{\\text{LHV}}| \\le 2$. Yet on Bell state $|\\Phi^+\\rangle$, since $\\langle Z\\otimes Z\\rangle = +1$ and $\\langle X\\otimes X\\rangle = +1$, the four terms add cleanly to:\n\n"
                            "$$\\langle \\Phi^+ | S | \\Phi^+ \\rangle = \\frac{1}{\\sqrt{2}} + \\frac{1}{\\sqrt{2}} + \\frac{1}{\\sqrt{2}} - \\left(-\\frac{1}{\\sqrt{2}}\\right) = 2\\sqrt{2} \\approx 2.8284 > 2$$\n\n"
                            "$2\\sqrt{2}$ is the **Tsirelson Bound**: the sharp upper ceiling on bipartite quantum correlations consistent with Hilbert-space norm preservation.\n\n"
                            "**Algebraic proof of Tsirelson's ceiling & loophole-free Bell experiments:** squaring the Hermitian CHSH operator $S = A_0(B_0 + B_1) + A_1(B_0 - B_1)$ under involutions $A_i^2 = B_j^2 = I$ and cross-party commutation $[A_i, B_j] = 0$ cancels symmetric terms cleanly to give the Landau identity $S^2 = 4I - [A_0, A_1][B_0, B_1]$. Because bounded involutions obey $\\|[A_0, A_1]\\| \\le 2$ and $\\|[B_0, B_1]\\| \\le 2$, norm submultiplicativity forces $\\|S^2\\| \\le 4 + 2\\cdot 2 = 8$, proving $|\\langle S \\rangle| \\le 2\\sqrt{2}$ universally across every Hilbert-space dimension and mixed state! Experimentally, falsifying local hidden variables beyond loopholes demands closing both the **locality loophole** (spacelike separation between Alice and Bob's random analyzer choices, forbidding even light-speed signaling) and the **detection loophole** (exceeding the Eberhard/Garg-Mermin symmetric efficiency threshold $\\eta > 82.8\\%$ so lost particles cannot mimic Bell violation via post-selection bias), achieved across photonic, diamond NV-center, and superconducting links.\n\n"
                            "**CHSH as a nonlocal game & device-independent randomness certification:** rephrasing the CHSH inequality as a two-player cooperative game makes its operational power transparent: referee picks uniform random bits $x, y \\in \\{0, 1\\}$, Alice outputs $a$, Bob outputs $b$, and the team wins whenever $a \\oplus b = x \\land y$. Any classical strategy (even shared pre-agreed tables) caps average win rate at $\\frac{3}{4} = 75\\%$, whereas optimal quantum measurements on $|\\Phi^+\\rangle$ achieve $\\frac{1}{2} + \\frac{1}{2\\sqrt{2}} = \\cos^2(\\pi/8) \\approx 85.36\\%$! Remarkably, observing a sustained quantum win rate strictly above $75\\%$ certifies genuine unpredictability and entanglement even without trusting internal device calibrations."
                        ),
                    ),
                    equations=[
                        r"(X\otimes X)|\Phi^+\rangle = +|\Phi^+\rangle, \qquad (Z\otimes Z)|\Phi^+\rangle = +|\Phi^+\rangle",
                        r"|S_{\text{LHV}}| \le 2 < 2\sqrt{2} \approx 2.8284 = S_{\text{Tsirelson}}",
                    ],
                    callout=BiText(
                        es="Monogamia del entrelazamiento: si Alice y Bob comparten un par de Bell perfecto |Φ+⟩, ningún tercer sistema Eve puede tener la más mínima correlación cuántica con Alice o Bob (garantía física detrás de QKD E91 y BB84).",
                        en="Monogamy of entanglement: whenever Alice and Bob share a pure maximally entangled Bell pair, no third eavesdropper Eve can hold any entanglement with either party, physically underwriting QKD security.",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Teoremas de No-Clonación y No-Comunicación, Teletransportación y GHZ vs. W",
                        en="2. No-Cloning & No-Communication Theorems, Teleportation & GHZ vs. W",
                    ),
                    body=BiText(
                        es=(
                            "A diferencia de la información clásica, donde `cp` duplica archivos sin límite, la linealidad y unitariedad de la mecánica cuántica prohíben copiar un estado arbitrario desconocido (**Teorema de No-Clonación**, Wootters y Zurek 1982). Sin embargo, ¿es posible *mover* un estado cuántico desconocido $|\\psi\\rangle$ a kilómetros de distancia sin enviar la partícula física original? Sí, destruyendo la copia original: eso es la **Teletransportación Cuántica**.\n\n"
                            "En Teletransportación, Alice posee un qubit arbitrario desconocido $|\\psi\\rangle_0$ y comparte un par de Bell $|\\Phi^+\\rangle_{12}$ con Bob. Alice ejecuta una medición conjunta de Bell (`cx(0,1); h(0)`) sobre sus dos qubits `(0, 1)`, obteniendo **2 bits clásicos** $(m_0, m_1) \\in \\{00, 01, 10, 11\\}$ equiprobables con probabilidad exactísima $1/4$ cada uno, y los envía a Bob por teléfono o fibra clásica. Al recibir $(m_0, m_1)$, Bob aplica $Z^{m_0} X^{m_1}$ y recupera el ket intacto $|\\psi\\rangle$.\n\n"
                            "**Por qué NO hay comunicación más rápida que la luz (Teorema de No-Comunicación):** antes de que lleguen los 2 bits clásicos de Alice, si promediamos sobre las 4 salidas igualmente probables obtenemos la matriz densidad reducida de Bob $\\rho_{\\text{Bob}} = \\frac{1}{4}(I\\rho I + X\\rho X + Z\\rho Z + XZ\\rho ZX) = \\frac{I}{2}$ independientemente de qué estado $|\\psi\\rangle$ preparó Alice o en qué base midió. Bob ve puro ruido 50/50 hasta recibir el mensaje clásico a velocidad $\\le c$.\n\n"
                            "**Protocolo Dual (Codificación Superdensa) y Clases Multipartitas GHZ vs. W:** en **Codificación Superdensa**, compartiendo 1 ebit de Bell inicialmente, Alice aplica localmente $\\{I, X, Z, XZ\\}$ sobre *un solo qubit* y se lo envía físicamente a Bob, permitiéndole distinguir los 4 estados de Bell y transmitir **2 bits clásicos en 1 qubit** (doble de la capacidad clásica sin ebit). Finalmente, en 3 qubits emergen dos clases inequivalentes bajo operaciones LOCC: $|\\text{GHZ}\\rangle = (|000\\rangle+|111\\rangle)/\\sqrt{2}$ colapsa inmediatamente a producto separable si pierdes o mides 1 qubit en $Z$, mientras $|W\\rangle = (|100\\rangle+|010\\rangle+|001\\rangle)/\\sqrt{3}$ sobrevive en un par de Bell $(|10\\rangle+|01\\rangle)/\\sqrt{2}$ si mides un qubit obteniendo $|0\\rangle$.\n\n"
                            "**Intercambio de entrelazamiento en repetidores y latencia clásica de feed-forward:** en comunicaciones cuánticas sobre cientos de kilómetros, la pérdida exponencial de fotones en fibra impide transmitir directamente un qubit desconocido; la arquitectura de repetidores cuánticos distribuye pares $|\\Phi^+\\rangle$ en enlaces cortos $(A, R)$ y $(R, B)$ y ejecuta una proyección conjunta de Bell en el nodo intermedio $R$ (**entanglement swapping**), proyectando $(A, B)$ en uno de los 4 estados de Bell tras comunicar dos bits clásicos al receptor. Dentro de chips cuánticos modulares, el factor limitante real de la teletransportación reside en la latencia clásica de **feed-forward** $\\tau_{\\text{ff}}$: mientras la FPGA integra el pulso dispersivo de Alice y despacha las correcciones $Z^{m_0} X^{m_1}$, el qubit receptor $q_2$ espera en memoria expuesto a relajación $T_1/T_2$, haciendo esencial combinar secuencias de desacoplamiento dinámico durante la espera.\n\n"
                            "**Simetrías de Clifford y destilación de entrelazamiento (BBPSSW):** en redes ruidosas reales, compartir un par de Bell perfecto $|\\Phi^+\\rangle$ resulta imposible de entrada; dos nodos pueden tomar múltiples pares degradados de fidelidad $F > 0.5$, aplicar puertas bilaterales `CNOT` seguidas de mediciones proyectivas de paridad y descartar post-selectivamente los desacuerdos para destilar menos pares con fidelidad arbitrariamente cercana a $1.0$. Combinar purificación por pasos con intercambio (*swapping*) permite escalar redes cuánticas metropolitanas sin enviar estados desconocidos vulnerables por fibras ruidosas."
                        ),
                        en=(
                            "Unlike classical bytes copied effortlessly, unitary linearity forbids duplicating an arbitrary unknown quantum state (**No-Cloning Theorem**, Wootters & Zurek 1982). Yet we *can* transfer an arbitrary state $|\\psi\\rangle$ across distance without shipping the original carrier, at the strict cost of erasing the original via **Quantum Teleportation**.\n\n"
                            "In Teleportation, Alice holds unknown $|\\psi\\rangle_0$ alongside half of a shared Bell pair $|\\Phi^+\\rangle_{12}$. Alice applies a Bell measurement (`cx(0,1); h(0)`) on `(0, 1)`, observing **2 classical bits** $(m_0, m_1) \\in \\{00, 01, 10, 11\\}$ uniformly at random (probability $1/4$ each regardless of $|\\psi\\rangle$) and transmits those 2 classical bits over an ordinary channel. Upon receipt, Bob applies $Z^{m_0} X^{m_1}$ to reconstruct $|\\psi\\rangle$ identically.\n\n"
                            "**Why Teleportation Respects Relativity (No-Communication Theorem):** before Alice's classical message arrives, tracing over Alice's uniform 4 branches leaves Bob with $\\rho_{\\text{Bob}} = \\frac{1}{4}(I\\rho I + X\\rho X + Z\\rho Z + XZ\\rho ZX) = I/2$ for *any* $|\\psi\\rangle$ or measurement choice by Alice: pure featureless 50/50 randomness until the speed-of-light-limited bits arrive.\n\n"
                            "**Dual Protocol (Superdense Coding) & GHZ vs. W:** in **Superdense Coding**, Alice uses 1 local Pauli gate from $\\{I, X, Z, XZ\\}$ on her half of a shared Bell pair and ships that **single qubit** to Bob, conveying **2 classical bits**. Meanwhile, with 3 qubits, $|\\text{GHZ}\\rangle = (|000\\rangle+|111\\rangle)/\\sqrt{2}$ loses all bipartite entanglement upon tracing/measuring 1 wire, whereas $|W\\rangle = (|100\\rangle+|010\\rangle+|001\\rangle)/\\sqrt{3}$ retains Bell entanglement if one qubit is lost or measured in $|0\\rangle$.\n\n"
                            "**Entanglement swapping (quantum repeaters) & dynamic feed-forward latency:** because optical fiber attenuation destroys single photons exponentially over long links, quantum repeaters generate short-hop Bell pairs $(A, R)$ and $(R, B)$ and perform a joint Bell measurement at station $R$ (**entanglement swapping**), stitching distant nodes $(A, B)$ into a single shared entangled pair once 2 classical correction bits arrive. Inside dynamic QPU processors, end-to-end teleportation fidelity hinges critically on classical **feed-forward latency** $\\tau_{\\text{ff}}$: while the control FPGA integrates Alice's resonator signal and branches toward $Z^{m_0} X^{m_1}$, Bob's idle receiver qubit $q_2$ undergoes amplitude and phase decay scaling with $\\tau_{\\text{ff}}/T_2$, motivating CPMG decoupling pulses throughout the classical window.\n\n"
                            "**Entanglement purification (distillation) across noisy quantum links:** real fiber links distribute noisy mixed pairs rather than pure singlets. Provided initial Bell fraction exceeds $F > 0.5$, Alice and Bob can execute **BBPSSW / DEJMPS entanglement distillation**: taking two imperfect pairs, running bilateral `CNOT` parity checks locally across both nodes, measuring the sacrificial target pair classically, and keeping source pairs solely when parity outcomes match. Iterative post-selection concentrates entanglement fidelity exponentially toward $F \\to 1$, enabling long-distance quantum repeaters and modular multi-chip interconnects."
                        ),
                    ),
                    equations=[
                        r"|W\rangle = \frac{|100\rangle + |010\rangle + |001\rangle}{\sqrt{3}}, \qquad |\text{GHZ}\rangle = \frac{|000\rangle + |111\rangle}{\sqrt{2}}",
                        r"\text{Teleport: } 1\text{ ebit} + 2\text{ cbits} \ge 1\text{ qubit}, \qquad \text{Superdense: } 1\text{ ebit} + 1\text{ qubit} \ge 2\text{ cbits}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · No-Clonación Unitaria y Expansión de 4 Ramas de Teletransportación",
                            en="Formal Proof · Unitary No-Cloning Theorem & 4-Branch Teleportation Identity",
                        ),
                        summary=BiText(
                            es="Dos demostraciones centrales de la teoría de información cuántica: imposibilidad de U|ψ⟩|0⟩=|ψ⟩|ψ⟩ y factorización exacta de teletransportación.",
                            en="Two centerpiece proofs of quantum information theory: impossibility of U|ψ⟩|0⟩=|ψ⟩|ψ⟩ and exact 4-branch teleportation algebra.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Prueba de No-Clonación vía producto interno", en="Step 1 · Proof of No-Cloning via inner products"),
                                explanation=BiText(
                                    es="Supón que existe una unitaria U capaz de clonar dos estados arbitrarios |ψ⟩ y |φ⟩: U(|ψ⟩|0⟩) = |ψ⟩|ψ⟩ y U(|φ⟩|0⟩) = |φ⟩|φ⟩. Calculamos el producto interno antes y después de U.",
                                    en="Suppose unitary U clones arbitrary states |ψ⟩ and |φ⟩: U(|ψ⟩|0⟩) = |ψ⟩|ψ⟩ and U(|φ⟩|0⟩) = |φ⟩|φ⟩. Take the inner product before and after U.",
                                ),
                                equation=r"\langle \psi | \phi \rangle = (\langle \psi | \langle 0 |) U^\dagger U (| \phi \rangle | 0 \rangle) = (\langle \psi | \phi \rangle)(\langle \psi | \phi \rangle) = \langle \psi | \phi \rangle^2 \implies \langle \psi | \phi \rangle \in \{0, 1\}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Expansión de |ψ⟩₀ ⊗ |Φ+⟩₁₂ antes de medir", en="Step 2 · Pre-measurement expansion of |ψ⟩₀ ⊗ |Φ+⟩₁₂"),
                                explanation=BiText(
                                    es="Expresamos |ψ⟩ = α|0⟩ + β|1⟩ junto al par de Bell (|00⟩+|11⟩)/√2 y reescribimos los pares computacionales de Alice (0,1) en la base de Bell {|Φ±⟩, |Ψ±⟩}.",
                                    en="Expand |ψ⟩ = α|0⟩ + β|1⟩ beside (|00⟩+|11⟩)/√2 and regroup Alice's (0,1) qubit states directly into the 4 orthogonal Bell states.",
                                ),
                                equation=r"|\psi\rangle_0 |\Phi^+\rangle_{12} = \frac{1}{2}\Big[ |\Phi^+\rangle_{01}(I|\psi\rangle)_2 + |\Phi^-\rangle_{01}(Z|\psi\rangle)_2 + |\Psi^+\rangle_{01}(X|\psi\rangle)_2 + |\Psi^-\rangle_{01}(XZ|\psi\rangle)_2 \Big]",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Verificación de No-Comunicación antes de recibir bits", en="Step 3 · Verification of No-Communication before classical bits"),
                                explanation=BiText(
                                    es="Trazando los qubits (0,1) de Alice antes de conocer su resultado, promediamos con peso 1/4 las cuatro correcciones de Pauli (identidad clásica de twirling).",
                                    en="Tracing out Alice's wires (0,1) averages all four Pauli-twirled branches with equal 1/4 weight, yielding I/2 identically.",
                                ),
                                equation=r"\rho_{\text{Bob}} = \frac{1}{4}\big(I\rho I + X\rho X + Z\rho Z + Y\rho Y\big) = \frac{I}{2}",
                            ),
                        ],
                        takeaway=BiText(
                            es="La misma identidad de twirling de Pauli demuestra dos teoremas a la vez: Bob recupera |ψ⟩ al 100% si recibe 2 cbits, pero ve I/2 (cero información) si no los recibe.",
                            en="Pauli twirling unifies both theorems: Bob recovers |ψ⟩ with fidelity 1.0 given Alice's 2 classical bits, yet observes zero information (I/2) without them.",
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-nocloning-scope",
                        prompt=BiText(
                            es="La puerta CNOT copia estados de la base computacional: CNOT(|0⟩|0⟩)=|00⟩ y CNOT(|1⟩|0⟩)=|11⟩. ¿Por qué NO contradice al Teorema de No-Clonación?",
                            en="CNOT cleanly copies computational basis states: CNOT(|0⟩|0⟩)=|00⟩ and CNOT(|1⟩|0⟩)=|11⟩. Why does this NOT contradict the No-Cloning Theorem?",
                        ),
                        options=[
                            BiText(es="Porque solo falla cuando aplicamos puertas no unitarias con ruido térmico encima", en="Because copying only fails when noisy non-unitary hardware errors corrupt qubits"),
                            BiText(es="Porque |0⟩ y |1⟩ son ortogonales (⟨0|1⟩ = 0); al pasar |+⟩ produce el par entrelazado |Φ+⟩ en vez de |+⟩⊗|+⟩", en="Because |0⟩ and |1⟩ are orthogonal (⟨0|1⟩ = 0); passing |+⟩ yields entangled |Φ+⟩ instead of |+⟩⊗|+⟩"),
                            BiText(es="Porque CNOT invierte secretamente el signo global cuando copia el bit |1⟩", en="Because CNOT secretly attaches a global minus phase whenever copying state |1⟩"),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="El Teorema de No-Clonación admite copiar bases ortogonales conocidas (⟨0|1⟩=0 cumple x=x²), pero prohíbe copiar superposiciones no ortogonales desconocidas como |0⟩ y |+⟩.",
                            en="No-Cloning permits copying known orthogonal bases (⟨0|1⟩=0 solves x=x²), yet forbids cloning non-orthogonal unknown states like |0⟩ and |+⟩ simultaneously.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Resuelto: Violación CHSH S = 2√2 y Teletransportación Completa en Qiskit",
                        en="3. Worked Example: Quantitative Bell-CHSH S = 2√2 & Full Teleportation in Qiskit",
                    ),
                    body=BiText(
                        es=(
                            "Comprobemos en Python y Qiskit simultáneamente la física cuantitativa de la violación CHSH y la fidelidad unidad de la teletransportación:\n"
                            "1. **Simulación de Bell-CHSH con `SparsePauliOp` y `Statevector`**: preparamos $|\\Phi^+\\rangle$ en 2 qubits (`h(0); cx(0,1)`). Construimos el operador lineal $S_{\\text{CHSH}} = Z \\otimes B_0 + Z \\otimes B_1 + X \\otimes B_0 - X \\otimes B_1$ donde $B_0 = (Z+X)/\\sqrt{2}$ y $B_1 = (Z-X)/\\sqrt{2}$. Al simplificar simbólicamente, los términos cruzados se agrupan produciendo $S_{\\text{CHSH}} = \\sqrt{2}(Z\\otimes Z + X\\otimes X)$! Evaluar `sv.expectation_value(S_op)` entrega exactamente $+2.828427 = 2\\sqrt{2}$, violando el límite clásico $|S| \\le 2$.\n"
                            "2. **Verificación de Teletransportación por linealidad sobre un estado genérico**: inicializamos $q_0$ en un estado asimétrico arbitrario $U|\\psi\\rangle = R_z(1.1) R_y(0.7)|0\\rangle$, entrelazamos $q_1, q_2$ en $|\\Phi^+\\rangle$, aplicamos la medición diferida de Bell (`cx(0,1); h(0)`), aplicamos las correcciones controladas equivalentes `cx(1, 2)` y `cz(0, 2)` sobre $q_2$, y verificamos con `partial_trace(sv, [0, 1])` que la matriz densidad reducida del qubit receptor $q_2$ tiene fidelidad `state_fidelity(rho_q2, psi_target) == 1.000000`!\n\n"
                            "3. **Principio de Medición Diferida y degradación bajo canal de Werner:** reemplazar mediciones proyectivas intermedias junto con ramificación clásica (`if_test`) por puertas unitarias coherentemente controladas (`cx(1, 2); cz(0, 2)`) seguidas de traza parcial sobre `(q0, q1)` produce exactamente la misma matriz reducida $\\rho_{q_2}$ (**Principio de Medición Diferida**). Más aún, si el par de Bell compartido experimenta ruido depolarizante reduciéndose a un estado de Werner $\\rho_W = F|\\Phi^+\\rangle\\langle\\Phi^+| + \\frac{1-F}{3}(I - |\\Phi^+\\rangle\\langle\\Phi^+|)$, la fidelidad media de teletransportación cae a $F_{\\text{tel}} = (2F + 1)/3$, superando la estrategia clásica óptima de medir y re-preparar ($2/3$) estrictamente cuando $F > 0.5$.\n\n"
                            "Verificar simultáneamente la invariancia de la tasa de éxito $1/4$ por rama en `cx(0,1); h(0)` frente a cualquier ángulo inicial $(\\theta, \\phi)$ confirma que Alice jamás obtiene información sobre $|\\psi\\rangle$ en sus bits clásicos locales, mientras Bob reconstruye exactamente la superposición entera al completar la corrección. Incluso bajo ruido asimétrico de desfase puro $T_\\phi$, las correlaciones de Pauli mantienen ventaja no-clásica mientras la fidelidad de singlete supere $0.5$."
                        ),
                        en=(
                            "Let us test both Bell-CHSH violation and arbitrary-state Teleportation numerically in Qiskit:\n"
                            "1. **CHSH Violation via `SparsePauliOp`**: prepare $|\\Phi^+\\rangle$ (`h(0); cx(0,1)`) and assemble $S_{\\text{CHSH}} = Z \\otimes B_0 + Z \\otimes B_1 + X \\otimes B_0 - X \\otimes B_1$ with $B_0 = (Z+X)/\\sqrt{2}$ and $B_1 = (Z-X)/\\sqrt{2}$. Grouping coefficients reveals $S = \\sqrt{2}(Z\\otimes Z + X\\otimes X)$, so `sv.expectation_value(S)` outputs exact $2\\sqrt{2} \\approx 2.828427 > 2$.\n"
                            "2. **Arbitrary-State Teleportation Fidelity**: prepare an asymmetric state $R_z(1.1)R_y(0.7)|0\\rangle$ on $q_0$, share $|\\Phi^+\\rangle$ across $(q_1, q_2)$, apply `cx(0,1); h(0)` plus coherent feed-forward `cx(1,2); cz(0,2)`, and verify `state_fidelity(partial_trace(sv, [0, 1]), target_sv) == 1.0`!\n\n"
                            "3. **Principle of Deferred Measurement & depolarized Werner fidelity threshold:** substituting mid-circuit projective measurements plus classical conditional gates (`if_test`) with coherent quantum-controlled unitaries `cx(1, 2); cz(0, 2)` followed by tracing `(q0, q1)` yields the identical reduced state $\\rho_{q_2}$ (**Principle of Deferred Measurement**). Furthermore, when shared channel noise degrades the Bell resource into a Werner state with singlet fidelity $F$, Haar-averaged teleportation fidelity scales linearly as $F_{\\text{tel}} = (2F + 1)/3$, beating the classical measure-and-reprepare limit of $2/3$ strictly above the quantum threshold $F > 0.5$.\n\n"
                            "Simultaneously verifying that Alice's Bell measurement probabilities sit strictly fixed at $(1/4, 1/4, 1/4, 1/4)$ across arbitrary input state angles confirms why Alice extracts zero information about $|\\psi\\rangle$ from her classical outcomes, while Bob cleanly restores every phase and amplitude component once both Pauli corrections execute. Even when asymmetric dephasing $T_\\phi$ reduces entanglement visibility on physical superconducting or trapped-ion links, quantum teleportation preserves an explicit non-classical advantage strictly as long as the shared singlet fraction exceeds the classical measure-and-reprepare ceiling of $0.5$, cleanly linking bipartite Bell-state fidelity directly to communication-channel quantum capacity."
                        ),
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Experimento CHSH S = 2√2 y Teletransportación de Fidelidad 1.0",
                            en="Worked Example · Bell-CHSH S = 2√2 Correlator & Fidelity-1.0 Teleportation",
                        ),
                        problem=BiText(
                            es="Calcula el valor esperado de $S_{\\text{CHSH}}$ sobre $|\\Phi^+\\rangle$ en Qiskit comprobando $S = 2\\sqrt{2}$, y teletransporta el estado arbitrario $R_z(1.1)R_y(0.7)|0\\rangle$ de $q_0$ a $q_2$ verificando `state_fidelity == 1.0`.",
                            en="Evaluate $S_{\\text{CHSH}}$ on $|\\Phi^+\\rangle$ verifying $S = 2\\sqrt{2}$, then teleport arbitrary state $R_z(1.1)R_y(0.7)|0\\rangle$ from $q_0$ to $q_2$ verifying `state_fidelity == 1.0`.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Construcción del operador CHSH", en="Step 1 · Building the CHSH SparsePauliOp"),
                                explanation=BiText(
                                    es="Combinamos A_0=Z, A_1=X y B_0=(Z+X)/√2, B_1=(Z−X)/√2 sobre el estado de Bell |Φ+⟩.",
                                    en="Combine A_0=Z, A_1=X with B_0=(Z+X)/√2, B_1=(Z−X)/√2 on Bell state |Φ+⟩.",
                                ),
                                equation=r"\langle \Phi^+ | S_{\text{CHSH}} | \Phi^+ \rangle = \sqrt{2}(\langle ZZ\rangle + \langle XX\rangle) = 2\sqrt{2} \approx 2.8284",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Circuito de Teletransportación de q0 hacia q2", en="Step 2 · Teleportation circuit from q0 to q2"),
                                explanation=BiText(
                                    es="Preparamos el estado arbitrario en q0, un par de Bell en (q1, q2), análisis de Bell cx(0,1); h(0) y correcciones cx(1,2); cz(0,2).",
                                    en="Prepare arbitrary q0, entangle (q1, q2), apply Bell analysis cx(0,1); h(0), and execute corrections cx(1,2); cz(0,2).",
                                ),
                                equation=r"|\psi\rangle_0 \otimes |\Phi^+\rangle_{12} \xrightarrow{\text{Bell + Corr}} \rho_{q_2} = |\psi\rangle\langle\psi|",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Traza parcial y Fidelidad exacta", en="Step 3 · Partial trace & exact State Fidelity"),
                                explanation=BiText(
                                    es="Trazamos (q0, q1) y confirmamos que la matriz reducida en q2 reproduce |ψ⟩ con fidelidad 1.000000.",
                                    en="Trace out (q0, q1) and confirm reduced q2 matches |ψ⟩ with fidelity 1.000000.",
                                ),
                                equation=r"F(\rho_{q_2}, |\psi\rangle) = \langle\psi|\rho_{q_2}|\psi\rangle = 1.000000",
                            ),
                        ],
                        result=BiText(
                            es="CHSH supera el techo clásico local 2 exactamente hasta el límite de Tsirelson 2√2, mientras la teletransportación reconstruye estados continuos desconocidos con fidelidad perfecta.",
                            en="CHSH saturates the Tsirelson ceiling 2√2 > 2, while teleportation reconstructs arbitrary continuous states with unit fidelity.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import SparsePauliOp, Statevector, partial_trace, state_fidelity\n\n"
                            "bell = QuantumCircuit(2); bell.h(0); bell.cx(0, 1)\n"
                            "sv_bell = Statevector.from_instruction(bell)\n"
                            "inv_s2 = 1.0 / math.sqrt(2.0)\n"
                            "S_op = SparsePauliOp.from_list([\n"
                            "    ('ZZ', inv_s2), ('ZX', inv_s2), ('ZZ', inv_s2), ('ZX', -inv_s2),\n"
                            "    ('XZ', inv_s2), ('XX', inv_s2), ('XZ', -inv_s2), ('XX', inv_s2),\n"
                            "]).simplify()\n"
                            "s_val = float(np.real(sv_bell.expectation_value(S_op)))\n"
                            "print(f'CHSH <S> on Bell = {s_val:.6f} (2*sqrt(2) = {2*math.sqrt(2):.6f})')\n\n"
                            "prep = QuantumCircuit(1); prep.ry(0.7, 0); prep.rz(1.1, 0)\n"
                            "target_sv = Statevector.from_instruction(prep)\n"
                            "tp = QuantumCircuit(3)\n"
                            "tp.ry(0.7, 0); tp.rz(1.1, 0)\n"
                            "tp.h(1); tp.cx(1, 2)\n"
                            "tp.cx(0, 1); tp.h(0)\n"
                            "tp.cx(1, 2); tp.cz(0, 2)\n"
                            "rho_q2 = partial_trace(Statevector.from_instruction(tp), [0, 1])\n"
                            "fid = float(state_fidelity(rho_q2, target_sv))\n"
                            "print(f'Teleported fidelity on q2 = {fid:.6f}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Errores Conceptuales Frecuentes sobre Entrelazamiento y Causalidad",
                        en="4. Common Conceptual Pitfalls on Entanglement & Causality",
                    ),
                    body=BiText(
                        es=(
                            "Al estudiar redes cuánticas y algoritmos multipartitos, evita estas tres confusiones habituales:\n"
                            "* **Creer que al medir Alice en un par de Bell, Bob ve cambiar sus probabilidades locales**: el estado marginal de Bob permanece siempre exactamente igual a $I/2$ ($P(0)=P(1)=0.5$ en cualquier eje) haga lo que haga Alice. El entrelazamiento solo se detecta comparando **correlaciones conjuntas** entre ambos registros.\n"
                            "* **Confundir los recursos duales de Teletransportación y Superdenso**: Teletransportación consume `1 ebit + 2 bits clásicos` para enviar `1 qubit` (usando 2 bits clásicos, no superlumínicos); Superdenso consume `1 ebit + 1 qubit físico` para enviar `2 bits clásicos`.\n"
                            "* **Suponer que todo estado entrelazado de $N$ qubits se comporta como GHZ**: mientras un solo error de medición o fuga rompe por completo la coherencia restante en $|\\text{GHZ}\\rangle$, los estados *cluster* 2D y los estados $|W\\rangle$ toleran pérdidas parciales.\n"
                            "* **Ignorar el teorema general de no-comunicación bajo POVMs y la desigualdad CKW de monogamia:** bajo cualquier medición generalizada $\\{M_k\\}$ en el lado de Alice con completitud $\\sum_k M_k^\\dagger M_k = I$, el promedio incondicional sobre todas las salidas entrega $\\rho_B^{\\prime} = \\operatorname{Tr}_A(\\sum_k (M_k \\otimes I)\\rho_{AB}(M_k^\\dagger \\otimes I)) = \\operatorname{Tr}_A(\\rho_{AB}) = \\rho_B$, blindando la causalidad relativista ante cualquier truco experimental local. En paralelo, la desigualdad cuantitativa de Coffman-Kundu-Wootters $\\tau_{AB} + \\tau_{AC} \\le \\tau_{A(BC)}$ demuestra formalmente que si Alice y Bob comparten un ebit puro máximo, la correlación cuántica residual entre Alice y cualquier espía Eve es exactamente nula, fundamento de la criptografía cuántica independiente del dispositivo (DI-QKD)."
                        ),
                        en=(
                            "When studying quantum networking and multi-qubit states, keep three conceptual safeguards clear:\n"
                            "* **Believing Alice's measurement shifts Bob's local statistics**: Bob's marginal density matrix stays $I/2$ (pure 50/50 along every axis) regardless of Alice's choices; entanglement lives strictly in joint correlations.\n"
                            "* **Mixing up Teleportation and Superdense resource budgets**: Teleportation trades `1 ebit + 2 cbits` for `1 qubit`; Superdense trades `1 ebit + 1 qubit` for `2 cbits`.\n"
                            "* **Treating all N-qubit entangled states as GHZ-like**: unlike fragile GHZ states, W states and 2D cluster states survive single-qubit loss.\n"
                            "* **Overlooking POVM no-signaling invariance and quantitative monogamy:** for any generalized local measurement $\\{M_k\\}$ chosen by Alice obeying completeness $\\sum_k M_k^\\dagger M_k = I$, ensemble averaging yields $\\rho_B^{\\prime} = \\operatorname{Tr}_A(\\sum_k (M_k\\otimes I)\\rho_{AB}(M_k^\\dagger\\otimes I)) = \\operatorname{Tr}_A(\\rho_{AB}) = \\rho_B$ by cyclicity of partial trace, enforcing strict relativistic causality regardless of local basis choice. Simultaneously, the Coffman-Kundu-Wootters tangle inequality $\\tau_{AB} + \\tau_{AC} \\le \\tau_{A(BC)}$ proves quantitatively that maximal Bell entanglement between Alice and Bob leaves zero entanglement capacity with any third party Eve, physically anchoring device-independent quantum key distribution (DI-QKD)."
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-entangle-nocomm",
                        prompt=BiText(
                            es="Alice y Bob comparten un par de Bell |Φ+⟩ a 1 año luz de distancia. Alice decide aplicar una puerta X o no hacer nada antes de medir su qubit en Z. ¿Puede Bob detectar esa elección local midiendo solo su qubit?",
                            en="Alice and Bob share a Bell pair |Φ+⟩ one light-year apart. Alice chooses to either apply X or do nothing before measuring her qubit in Z. Can Bob detect Alice's choice locally on his qubit alone?",
                        ),
                        options=[
                            BiText(es="Sí, porque X en Alice invierte el histograma de Bob de 100% |0⟩ a 100% |1⟩ al instante", en="Yes, because Alice's X flips Bob's histogram from 100% |0⟩ to 100% |1⟩ instantaneously"),
                            BiText(es="Sí, pero únicamente si Bob rota primero su qubit con Hadamard H antes de medir en base Z", en="Yes, provided Bob first rotates his qubit with Hadamard H prior to Z measurement"),
                            BiText(es="No: su estado reducido ρ_Bob sigue siendo I/2 (50% |0⟩, 50% |1⟩) en cualquier base que elija Bob", en="No: Bob's reduced state ρ_Bob stays I/2 (50% |0⟩, 50% |1⟩) in every local basis he chooses"),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="Por el Teorema de No-Comunicación, las operaciones y mediciones locales de Alice dejan invariante Tr_A(ρ_AB) = I/2.",
                            en="By the No-Communication Theorem, any local action or readout by Alice leaves Bob's partial trace ρ_B = I/2 invariant.",
                        ),
                        misconception_tag="entanglement-ftl",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="teleportation",
                title=BiText(
                    es="Simular Teletransportación en Circuit Studio",
                    en="Simulate Quantum Teleportation in Circuit Studio",
                ),
                instructions=BiText(
                    es="Carga 'Teletransportación Cuántica' en Circuit Studio, simula y comprueba que el vector de Bloch del receptor q2 iguala al |+i⟩ preparado inicialmente en q0.",
                    en="Load 'Quantum Teleportation' in Circuit Studio, run the simulation, and verify receiver q2's Bloch vector reproduces the initial |+i⟩ state on q0.",
                ),
                missions=[
                    LabMission(
                        id="mission-teleport-bloch",
                        title=BiText(
                            es="Misión POE: Verifica la reconstrucción fiel del estado en q2",
                            en="POE Mission: Verify Faithful State Reconstruction on q2",
                        ),
                        poe_predict_prompt=BiText(
                            es="En el circuito `teleportation`, q0 comienza en |+i⟩ y se entrelaza q1–q2. Tras las correcciones coherentes en q2, ¿hacia dónde apunta el vector Bloch de q2?",
                            en="In preset `teleportation`, q0 starts in |+i⟩ while q1–q2 form a Bell pair. After coherent corrections on q2, where does q2's Bloch vector point?",
                        ),
                        poe_predict_options=[
                            BiText(es="En el centro (0,0,0) como mezcla máxima por medirse Alice", en="At the origin (0,0,0) as a mixed state after measurement"),
                            BiText(es="En el eje +Y (0, +1, 0), recuperando el |+i⟩ exacto de q0", en="Along +Y (0, +1, 0), reproducing q0's exact |+i⟩ state"),
                            BiText(es="En el eje +Z (0, 0, +1) reiniciado a |0⟩ tras las CNOTs", en="Along +Z (0, 0, +1) reset to |0⟩ after the CNOTs"),
                            BiText(es="En el eje −X (−1, 0, 0) invertido por la base de Bell", en="Along −X (−1, 0, 0) inverted by the Bell basis"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Simula `teleportation` en Circuit Studio y verifica que el vector Bloch de q2 aterrice en (0, +1, 0) con tolerancia < 0.25.",
                            en="Simulate `teleportation` in Circuit Studio and verify q2's Bloch vector arrives at (0, +1, 0) within 0.25 tolerance.",
                        ),
                        verify_kind="circuit_entangled",
                        verify_params={"bloch_qubit": 2, "target": [0.0, 1.0, 0.0], "tolerance": 0.25},
                        explain_prompt=BiText(
                            es="Conecta este resultado con la linealidad: aunque el circuito funciona para cualquier (α, β), el |+i⟩ original en q0 dejó de existir en su registro original.",
                            en="Connect this to linearity: the same circuit transports any unknown (α, β), yet the original |+i⟩ in q0 vanishes from Alice's side.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-nocloning",
                    prompt=BiText(
                        es="¿Por qué no existe una compuerta unitaria que clone cualquier qubit desconocido |ψ⟩ → |ψ⟩|ψ⟩?",
                        en="Why can no unitary gate clone an arbitrary unknown state |ψ⟩ → |ψ⟩|ψ⟩?",
                    ),
                    options=[
                        BiText(es="Porque la compuerta CNOT física solo acepta amplitudes reales en el estado base |0⟩", en="Because physical CNOT hardware only operates cleanly on real-valued |0⟩ inputs"),
                        BiText(es="Porque unitariedad exige ⟨ψ|φ⟩ = (⟨ψ|φ⟩)², solo cierto si ⟨ψ|φ⟩ ∈ {0, 1}", en="Because unitarity enforces ⟨ψ|φ⟩ = (⟨ψ|φ⟩)², true only when ⟨ψ|φ⟩ ∈ {0, 1}"),
                        BiText(es="Porque el ruido térmico de los criostatos borra inevitablemente el registro antes de copiar", en="Because thermal cryostat noise inevitably erases the workspace before copying finishes"),
                        BiText(es="Porque esta prohibición rige exclusivamente en sistemas ópticos fotónicos de fibra larga", en="Because the no-cloning limit applies exclusively to long-distance photonic fiber links"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Si U clona tanto |ψ⟩ como |φ⟩, conservar el producto interno da ⟨ψ|φ⟩ = ⟨ψ|φ⟩², lo cual fuerza a que los estados sean idénticos u ortogonales.",
                        en="Preserving inner products yields ⟨ψ|φ⟩ = ⟨ψ|φ⟩², holding solely for identical or orthogonal states.",
                    ),
                ),
                QuizQuestion(
                    id="q2-teleport-bits",
                    prompt=BiText(
                        es="¿Por qué la teletransportación cuántica NO permite comunicación más rápida que la luz?",
                        en="Why does quantum teleportation NOT enable faster-than-light communication?",
                    ),
                    options=[
                        BiText(es="Porque el entrelazamiento entre partículas pierde correlación automáticamente tras superar 1 km", en="Because entanglement correlations decay automatically once distance exceeds 1 km"),
                        BiText(es="Porque los protocolos de teletransportación funcionan únicamente dentro de un mismo chip criogénico", en="Because teleportation protocols operate strictly inside a single cryogenic chip"),
                        BiText(es="Porque el circuito no emplea mediciones y obliga a enviar físicamente el qubit q0 por fibra", en="Because the circuit uses no measurements and forces shipping qubit q0 down optical fiber"),
                        BiText(es="Porque Bob necesita recibir 2 bits clásicos de Alice para decodificar", en="Because Bob must wait for 2 classical bits from Alice to decode"),
                    ],
                    correct_index=3,
                    misconception_tag="entanglement-ftl",
                    explanation=BiText(
                        es="Sin los 2 bits clásicos de Alice, el qubit de Bob promedio resulta la mezcla máxima I/2 (ruido uniforme indistinguible).",
                        en="Without Alice's 2 classical bits, Bob's qubit averages to maximally mixed I/2 (completely featureless).",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si Alice omite enviar los 2 bits clásicos (por lo que cada corrección {I, X, Z, XZ} ocurre implícitamente con igual peso 1/4 al promediar), ¿a qué matriz densidad equivale el estado de Bob?",
                        en="Tier 2 · If Alice withholds her 2 classical bits (making all four branches {I, X, Z, XZ} average equally at weight 1/4), what density matrix describes Bob's qubit?",
                    ),
                    tier2_options=[
                        BiText(es="La mezcla máxima I/2 independientemente del estado desconocido |ψ⟩", en="Maximally mixed I/2 identically regardless of Alice's unknown state |ψ⟩"),
                        BiText(es="El estado puro |+⟩ ecuatorial orientado siempre sobre el eje +X", en="Pure equatorial state |+⟩ always aligned along the +X axis"),
                        BiText(es="Exactamente |ψ⟩⟨ψ| sin distorsión alguna salvo un signo negativo", en="Exact |ψ⟩⟨ψ| intact up to an unobservable overall sign"),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Promediar un estado sobre las 4 matrices de Pauli devuelve exactamente I/2 (Twirling completo en 1 qubit).",
                        en="Uniformly Pauli-twirling any 1-qubit density matrix produces I/2 identically.",
                    ),
                ),
                QuizQuestion(
                    id="q3-bell-phase",
                    prompt=BiText(
                        es="¿Qué puerta hay que aplicar tras preparar |Φ+⟩ = (|00⟩+|11⟩)/√2 para obtener el estado singlete |Ψ−⟩ = (|01⟩ − |10⟩)/√2?",
                        en="Which gates transform |Φ+⟩ = (|00⟩+|11⟩)/√2 into the singlet state |Ψ−⟩ = (|01⟩ − |10⟩)/√2?",
                    ),
                    options=[
                        BiText(es="Aplicar Hadamard H simultáneamente sobre los dos qubits del par entrelazado", en="Apply Hadamard H simultaneously across both entangled qubits in the pair"),
                        BiText(es="Aplicar una compuerta SWAP(0,1) entre ambos registros entrelazados del par", en="Apply a full SWAP(0,1) permutation gate across both entangled wires"),
                        BiText(es="Aplicar Z seguido de X en q1", en="Apply Z followed by X on q1"),
                        BiText(es="Aplicar una rotación de fase S de cuarto de vuelta únicamente sobre q0", en="Apply a quarter-turn S phase gate strictly onto q0 alone"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="(I⊗Z)|Φ+⟩ = (|00⟩−|11⟩)/√2 = |Φ−⟩, y luego (I⊗X)|Φ−⟩ = (|01⟩−|10⟩)/√2 = |Ψ−⟩.",
                        en="(I⊗Z)|Φ+⟩ gives |Φ−⟩, then (I⊗X) flips the second bit to yield (|01⟩−|10⟩)/√2.",
                    ),
                ),
                QuizQuestion(
                    id="q4-superdense-coding",
                    prompt=BiText(
                        es="En Codificación Superdensa, ¿cuántos bits clásicos transmite Alice enviando 1 solo qubit de un par de Bell compartido?",
                        en="In Superdense Coding, how many classical bits can Alice send by transmitting just 1 qubit of a shared Bell pair?",
                    ),
                    options=[
                        BiText(es="2 bits clásicos (mediante {I, X, Z, XZ})", en="2 classical bits (via {I, X, Z, XZ})"),
                        BiText(es="1 bit clásico únicamente, acotado simétricamente por la frontera de Holevo sin ebit", en="1 classical bit only, bounded symmetrically by Holevo capacity without an ebit"),
                        BiText(es="4 bits clásicos combinando rotaciones continuas simultáneas en ejes X, Y y Z", en="4 classical bits by combining simultaneous continuous X, Y, and Z rotations"),
                        BiText(es="Infinitos bits gracias a las amplitudes reales continuas de la esfera de Bloch", en="Infinitely many bits stored in the continuous real coordinates of the Bloch sphere"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Las 4 operaciones locales {I, X, Z, XZ} mapean |Φ+⟩ en los 4 estados de Bell ortogonales, que Bob distingue con 100% de certeza.",
                        en="Local Pauli operations {I, X, Z, XZ} map |Φ+⟩ onto 4 mutually orthogonal Bell states.",
                    ),
                ),
                QuizQuestion(
                    id="q5-chsh-tsirelson",
                    prompt=BiText(
                        es="En un experimento de Bell-CHSH sobre el estado |Φ+⟩ con ángulos óptimos de Bob a 45°, ¿qué valor teórico alcanza el correlador cuántico S frente a la cota clásica local 2?",
                        en="In a Bell-CHSH experiment on |Φ+⟩ using optimal 45°-tilted settings, what theoretical value does quantum correlator S reach vs. the classical LHV bound 2?",
                    ),
                    options=[
                        BiText(es="Alcanza exactamente S = 2.00, igualando sin superar nunca la cota de variables ocultas locales", en="Reaches strictly S = 2.00, matching without ever exceeding local hidden variable theories"),
                        BiText(es="Satura el límite algebraico máximo S = 4.00 propio de cajas no-señalizadoras ideales", en="Saturates the algebraic ceiling S = 4.00 matching idealized non-signaling PR boxes"),
                        BiText(es="Alcanza S = 2√2 ≈ 2.828 (Cota de Tsirelson)", en="Reaches S = 2√2 ≈ 2.828 (Tsirelson bound)"),
                        BiText(es="Se anula exactamente a S = 0.00 debido a la simetría entre |00⟩ y |11⟩ en la base Z", en="Cancels to S = 0.00 because of mirror symmetry between |00⟩ and |11⟩ in Z"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Con ángulos óptimos de 45°, cada uno de los cuatro correladores aporta +1/√2 sumando 4/√2 = 2√2 ≈ 2.8284 (cota máxima de Tsirelson).",
                        en="With optimal 45° analyzer angles, all four terms contribute +1/√2 summing to 2√2 ≈ 2.8284 (Tsirelson's bound).",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si mides en su lugar el primer qubit de un estado |W⟩ = (|100⟩+|010⟩+|001⟩)/√3 y obtienes |0⟩, ¿qué estado queda en los otros dos qubits comparado con GHZ?",
                        en="Tier 2 · If instead you measure the first qubit of |W⟩ = (|100⟩+|010⟩+|001⟩)/√3 and obtain |0⟩, what state remains on the other two qubits compared to GHZ?",
                    ),
                    tier2_options=[
                        BiText(es="Permanece el par de Bell entrelazado (|10⟩+|01⟩)/√2, mientras GHZ colapsa completamente a producto separable", en="Entangled Bell pair (|10⟩+|01⟩)/√2 remains, whereas GHZ collapses completely to a separable product"),
                        BiText(es="Tanto W como GHZ pierden el 100% de su entrelazamiento bipartito al medir cualquier qubit en base Z", en="Both W and GHZ lose 100% of their remaining bipartite entanglement whenever any qubit is measured in Z"),
                        BiText(es="Los dos qubits restantes de W se convierten deterministamente en el producto |11⟩ sin superposición", en="The two remaining qubits of W turn deterministically into product |11⟩ with zero superposition"),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Si q0=0 en W, quedan los términos (|10⟩+|01⟩)/√2 (|Ψ+⟩ entrelazado), mostrando robustez frente a pérdida parcial frente a GHZ.",
                        en="Observing |0⟩ on qubit 0 of W leaves (|10⟩+|01⟩)/√2 (entangled |Ψ+⟩), illustrating W's resilience compared to GHZ.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-bell-chsh-theta",
                    prompt=BiText(
                        es="En una prueba CHSH sobre $|\\Phi^+\\rangle$ el correlador para ángulo de desajuste $\\theta$ toma la forma $S(\\theta) = 3\\cos(\\theta) - \\cos(3\\theta)$. Evalúa $|S|$ en $\\theta = {deg}^\\circ$ (nota: en $\\theta = 45^\\circ$ vale $2\\sqrt{{2}} \\approx 2.8284$).",
                        en="In a CHSH test on $|\\Phi^+\\rangle$, the correlator at analyzer offset angle $\\theta$ reads $S(\\theta) = 3\\cos(\\theta) - \\cos(3\\theta)$. Evaluate $|S|$ at $\\theta = {deg}^\\circ$ (note $\\theta = 45^\\circ$ reaches $2\\sqrt{{2}} \\approx 2.8284$).",
                    ),
                    unit="",
                    numeric_answer=2.8284,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$|S(\\theta)| = |3\\cos(\\theta) - \\cos(3\\theta)|$",
                        en="$|S(\\theta)| = |3\\cos(\\theta) - \\cos(3\\theta)|$",
                    ),
                    explanation=BiText(
                        es="En $\\theta = 45^\\circ$ es $3/\\sqrt{{2}} - (-1/\\sqrt{{2}}) = 2\\sqrt{{2}}$; en $30^\\circ$ vale $3\\sqrt{{3}}/2$; en $60^\\circ$ vale $2.5$.",
                        en="At $45^\\circ$ it yields $2\\sqrt{{2}}$; at $30^\\circ$ it gives $3\\sqrt{{3}}/2 \\approx 2.598$; at $60^\\circ$ it gives $2.5$.",
                    ),
                    variants=[
                        NumericVariant(params={"deg": 45}, numeric_answer=2.8284),
                        NumericVariant(params={"deg": 60}, numeric_answer=2.5000),
                        NumericVariant(params={"deg": 30}, numeric_answer=2.5981),
                    ],
                ),
                NumericQuestion(
                    id="num-w-state-survive",
                    prompt=BiText(
                        es="En el estado $|W_N\\rangle = \\frac{{1}}{{\\sqrt{{{N}}}}}(|10\\dots 0\\rangle + \\dots + |0\\dots 01\\rangle)$ de $N = {N}$ qubits (con exactamente un $|1\\rangle$), mides el primer qubit en base $Z$. ¿Cuál es la probabilidad exacta $\\frac{{N - 1}}{{N}}$ de obtener `0` y preservar un estado entrelazado $|W_{{N-1}}\\rangle$ en los restantes?",
                        en="On an $N = {N}$-qubit single-excitation state $|W_N\\rangle = \\frac{{1}}{{\\sqrt{{{N}}}}}(|10\\dots 0\\rangle + \\dots + |0\\dots 01\\rangle)$, you measure qubit 0 in Z. What is the exact probability $\\frac{{N - 1}}{{N}}$ of observing `0` and retaining an entangled $|W_{{N-1}}\\rangle$ state on the remaining wires?",
                    ),
                    unit="",
                    numeric_answer=0.80,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$P(q_0 = 0) = (N - 1) / N$",
                        en="$P(q_0 = 0) = (N - 1) / N$",
                    ),
                    explanation=BiText(
                        es="Solo 1 de los $N$ términos tiene $q_0 = 1$; los otros $N - 1$ tienen $q_0 = 0$.",
                        en="Only 1 of the $N$ equal-amplitude terms has $q_0 = 1$; the remaining $N - 1$ have $q_0 = 0$.",
                    ),
                    variants=[
                        NumericVariant(params={"N": 5}, numeric_answer=0.80),
                        NumericVariant(params={"N": 4}, numeric_answer=0.75),
                        NumericVariant(params={"N": 8}, numeric_answer=0.875),
                    ],
                ),
                NumericQuestion(
                    id="num-superdense-cbits",
                    prompt=BiText(
                        es="Alice y Bob comparten $k = {k}$ pares de Bell ($|\\Phi^+\\rangle$) independientes y ejecutan Codificación Superdensa en paralelo enviando 1 qubit físico por par. ¿Cuántos bits clásicos totales ($2k$) logran transmitir?",
                        en="Alice and Bob share $k = {k}$ independent Bell pairs ($|\\Phi^+\\rangle$) and execute parallel Superdense Coding by sending 1 physical qubit per pair. How many total classical bits ($2k$) are transmitted?",
                    ),
                    unit="bits",
                    numeric_answer=8.0,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$\\text{{Bits clásicos}} = 2k$",
                        en="$\\text{{Classical bits}} = 2k$",
                    ),
                    explanation=BiText(
                        es="Cada qubit enviado junto a un ebit precompartido codifica 2 bits clásicos de información.",
                        en="Each transmitted qubit paired with a shared Bell ebit carries 2 classical bits.",
                    ),
                    variants=[
                        NumericVariant(params={"k": 4}, numeric_answer=8.0),
                        NumericVariant(params={"k": 6}, numeric_answer=12.0),
                        NumericVariant(params={"k": 10}, numeric_answer=20.0),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Teleporting an Unknown Quantum State via Dual Classical and EPR Channels",
                    authors_or_org="C. H. Bennett et al. (PRL)",
                    year=1993,
                    url="https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.70.1895",
                ),
                Reference(
                    title="Three Qubits Can Be Entangled in Two Inequivalent Ways (GHZ vs. W)",
                    authors_or_org="W. Dür, G. Vidal, J. I. Cirac (PRA)",
                    year=2000,
                    url="https://journals.aps.org/pra/abstract/10.1103/PhysRevA.62.062314",
                ),
            ],
            tags=["entanglement", "bell-state", "ghz", "chsh", "teleportation", "no-cloning"],
        ),
        Lesson(
            id="qm-density-noise",
            track_id="core-qm",
            order=5,
            title=BiText(
                es="Sistemas Abiertos: Matrices de Densidad, Traza Parcial, Kraus y Ruido T1/T2",
                en="Open Quantum Systems: Density Matrices, Partial Trace, Kraus & T1/T2 Noise",
            ),
            summary=BiText(
                es="Capítulo completo de cátedra: ensambles estadísticos vs. superposición coherente, operador densidad ρ, entropía de von Neumann, traza parcial, canales CPTP de Kraus y demostración de T2 ≤ 2 T1.",
                en="Full university chapter: statistical ensembles vs. coherent superposition, density operator ρ, von Neumann entropy, partial trace, CPTP Kraus maps, and derivation of T2 ≤ 2 T1.",
            ),
            difficulty="intermediate",
            estimated_minutes=60,
            prerequisites=["qm-entanglement-teleport"],
            learning_objectives=[
                BiText(
                    es="Distinguir una superposición pura coherente de un ensamble mixto usando pureza Tr(ρ²) y entropía de von Neumann S(ρ).",
                    en="Distinguish a coherent pure superposition from a mixed statistical ensemble using purity Tr(ρ²) and von Neumann entropy S(ρ).",
                ),
                BiText(
                    es="Calcular la matriz densidad reducida ρ_A = Tr_B(ρ_{AB}) de sistemas compuestos entrelazados y separables.",
                    en="Compute the reduced density operator ρ_A = Tr_B(ρ_{AB}) for entangled and separable bipartite systems.",
                ),
                BiText(
                    es="Representar canales físicos CPTP (depolarizante, bit-flip, amortiguamiento de amplitud T1 y desfasamiento Tφ) con operadores de Kraus y derivar la cota universal T2 ≤ 2 T1.",
                    en="Model CPTP channels (depolarizing, bit-flip, T1 amplitude damping, and Tφ phase damping) via Kraus operators and derive T2 ≤ 2 T1.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Superposición Coherente vs. Mezcla Estadística, Pureza y Entropía S(ρ)",
                        en="1. Coherent Superposition vs. Mixed Ensemble, Purity & Entropy S(ρ)",
                    ),
                    body=BiText(
                        es=(
                            "Un error conceptual profundo consiste en confundir la superposición pura $|+\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + |1\\rangle)$ con una mezcla estadística clásica 50/50 entre $|0\\rangle$ y $|1\\rangle$. Aunque ambas entregan $50\\%$ de ceros y $50\\%$ de unos en la base $Z$, sus predicciones divergen drásticamente en cualquier base rotada (como la base $X$ tras aplicar $H$). Para unificar descripción coherente e incertidumbre clásica en una sola estructura algebraica definimos el **operador densidad** (o matriz de densidad):\n\n"
                            "$$\\rho = \\sum_{k} p_k |\\psi_k\\rangle\\langle\\psi_k|, \\qquad p_k \\ge 0,\\; \\sum_k p_k = 1$$\n\n"
                            "Todo operador densidad físicamente válido sobre un espacio de Hilbert $\\mathbb{C}^d$ cumple exactamente tres axiomas equivalentes: (1) Hermiticidad ($\\rho = \\rho^\\dagger$), (2) Semidefinición positiva ($\\langle\\phi|\\rho|\\phi\\rangle \\ge 0$, es decir autovalores $\\lambda_i \\ge 0$), y (3) Traza unitaria ($\\operatorname{Tr}(\\rho) = 1$, suma de autovalores igual a 1). La regla de Born se reescribe elegantemente como $p(m) = \\operatorname{Tr}(P_m \\rho)$ y el valor esperado como $\\langle A \\rangle = \\operatorname{Tr}(A \\rho)$.\n\n"
                            "Compara la matriz de densidad de $|+\\rangle$ frente a la mezcla uniforme 50/50:\n"
                            "* **Estado puro $|+\\rangle\\langle +|$**: $\\rho_{\\text{puro}} = \\begin{pmatrix} 1/2 & 1/2 \\\\ 1/2 & 1/2 \\end{pmatrix}$. Las entradas diagonales son **poblaciones**, mientras las entradas fuera de la diagonal son **coherencias**. Al calcular $\\rho_{\\text{puro}}^2 = \\rho_{\\text{puro}}$, obtenemos **pureza** $\\gamma = \\operatorname{Tr}(\\rho^2) = 1$ y **entropía de von Neumann** $S(\\rho) = -\\operatorname{Tr}(\\rho \\log_2 \\rho) = 0$ bits.\n"
                            "* **Mezcla clásica $\\rho_{\\text{mix}}$**: $\\rho_{\\text{mix}} = \\frac{1}{2}|0\\rangle\\langle 0| + \\frac{1}{2}|1\\rangle\\langle 1| = \\begin{pmatrix} 1/2 & 0 \\\\ 0 & 1/2 \\end{pmatrix} = \\frac{I}{2}$. Sus coherencias fuera de la diagonal son nulas ($0$), su pureza cae al mínimo $\\operatorname{Tr}(\\rho^2) = 1/4 + 1/4 = 0.50$, y su entropía de von Neumann sube al máximo $S(I/2) = 1.0$ bit! Para dimensión $d$, todo estado mixto cumple $1/d \\le \\operatorname{Tr}(\\rho^2) \\le 1$.\n\n"
                            "**Ambigüedad fundamental de ensambles (Teorema HJW) y entropía binaria:** resulta llamativo que infinitas preparaciones estadísticas distintas produzcan exactamente el mismo operador $\\rho = I/2$: mezclar $50/50$ $|0\\rangle$ y $|1\\rangle$, mezclar $50/50$ $|+\\rangle$ y $|-\\rangle$, o promediar isotrópicamente sobre toda la esfera Bloch arrojan una misma matriz diagonal con idéntica física observable. Ningún detector local imaginable distingue qué receta clásica generó $\\rho$, confirmando que la matriz densidad agota la información físicamente accesible del subsistema. En términos del radio Bloch $r = \\|\\vec{r}\\|$, los autovalores $(1 \\pm r)/2$ conectan directamente la geometría con la entropía de von Neumann mediante la entropía binaria de Shannon $S(\\rho) = H_2(\\frac{1+r}{2})$, creciendo desde $0$ en estados puros hasta $1\\text{ bit}$ en el centro.\n\n"
                            "**Criterio espectral de separabilidad vs. entropía condicional cuántica negativa:** en sistemas compuestos clásicos, la entropía conjunta nunca puede ser inferior a la entropía de sus partes ($H(A,B) \\ge H(A)$). En mecánica cuántica ocurre lo opuesto cuando existe entrelazamiento: sobre un par de Bell puro vale $S(\\rho_{AB}) = 0$ mientras cada marginal alcanza $S(\\rho_A) = 1\\text{ bit}$, dando una **entropía condicional negativa** $S(A|B) = S(\\rho_{AB}) - S(\\rho_B) = -1$ que actúa como firma inequívoca de correlaciones cuánticas más fuertes que cualquier distribución clásica."
                        ),
                        en=(
                            "A classic misconception equates the pure superposition $|+\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + |1\\rangle)$ with an incoherent 50/50 classical coin flip between $|0\\rangle$ and $|1\\rangle$. Although both yield 50/50 counts in the $Z$ basis, they diverge completely once rotated into $X$ via $H$. To handle both quantum coherence and classical statistical ignorance cleanly in one formalism, quantum information defines the **density operator**:\n\n"
                            "$$\\rho = \\sum_k p_k |\\psi_k\\rangle\\langle\\psi_k|, \\qquad p_k \\ge 0,\\; \\sum_k p_k = 1$$\n\n"
                            "Every valid physical density matrix on $\\mathbb{C}^d$ satisfies three defining axioms: Hermiticity ($\\rho = \\rho^\\dagger$), positive semidefiniteness ($\\rho \\succeq 0$, real non-negative eigenvalues $\\lambda_i \\ge 0$), and unit trace ($\\operatorname{Tr}(\\rho) = 1$). Born probabilities become $p(m) = \\operatorname{Tr}(P_m \\rho)$ and observable expectations read $\\langle A \\rangle = \\operatorname{Tr}(A \\rho)$.\n\n"
                            "Compare $|+\\rangle$ side by side against the 50/50 classical coin mixture:\n"
                            "* **Pure $|+\\rangle\\langle +|$**: $\\rho_{\\text{pure}} = \\begin{pmatrix} 1/2 & 1/2 \\\\ 1/2 & 1/2 \\end{pmatrix}$. Diagonal terms are **populations**, while off-diagonal terms ($1/2$) represent **quantum coherences**. Since $\\rho_{\\text{pure}}^2 = \\rho_{\\text{pure}}$, **purity** equals $\\operatorname{Tr}(\\rho^2) = 1$ and **von Neumann entropy** $S(\\rho) = -\\operatorname{Tr}(\\rho\\log_2\\rho) = 0$ bits.\n"
                            "* **Classical mixture $\\rho_{\\text{mix}}$**: $\\rho_{\\text{mix}} = \\frac{1}{2}|0\\rangle\\langle 0| + \\frac{1}{2}|1\\rangle\\langle 1| = \\frac{I}{2}$. Off-diagonal coherences vanish, purity drops to the minimum $\\operatorname{Tr}(\\rho^2) = 0.50$, and von Neumann entropy saturates at $S(I/2) = 1.0$ bit! Generally in $d$ dimensions, $1/d \\le \\operatorname{Tr}(\\rho^2) \\le 1$.\n\n"
                            "**Ensemble non-uniqueness (Schrödinger-HJW theorem) & binary Bloch entropy:** infinitely many distinct statistical preparations yield the identical density matrix $\\rho = I/2$, including a 50/50 ensemble of $|0\\rangle, |1\\rangle$, a 50/50 ensemble of $|+\\rangle, |-\\rangle$, or a Haar-uniform random state! No local quantum experiment can ever discriminate which physical recipe prepared $\\rho$, proving the density matrix contains 100% of locally accessible predictions. Furthermore, expressed via Bloch radius $r = \\|\\vec{r}\\|$, eigenvalues $(1 \\pm r)/2$ map von Neumann entropy directly onto the binary Shannon entropy $S(\\rho) = H_2((1+r)/2)$: strictly zero on pure shells ($r = 1$) and monotonically increasing to $1\\text{ bit}$ at $r = 0$.\n\n"
                            "**Negative conditional quantum entropy as an entanglement signature:** in classical Shannon information theory, adding a subsystem never reduces uncertainty ($H(A, B) \\ge H(B)$, forcing $H(A|B) \\ge 0$). Quantum mechanics violates this classical rule dramatically whenever entanglement exists: for any pure Bell pair, joint entropy vanishes ($S(\\rho_{AB}) = 0$) yet individual reduced states are maximally disordered ($S(\\rho_B) = 1\\text{ bit}$), yielding **negative conditional entropy** $S(A|B) = S(\\rho_{AB}) - S(\\rho_B) = -1\\text{ bit}$! Physically, negative $S(A|B)$ measures the exact net entanglement credit consumed or gained during quantum state merging protocols."
                        ),
                    ),
                    equations=[
                        r"\rho \succeq 0,\quad \operatorname{Tr}(\rho) = 1,\quad \frac{1}{d} \le \operatorname{Tr}(\rho^2) \le 1,\quad S(\rho) = -\sum_i \lambda_i \log_2 \lambda_i",
                        r"\langle A \rangle_\rho = \operatorname{Tr}(A\rho), \qquad \rho_{\text{puro}}^2 = \rho_{\text{puro}} \iff \operatorname{Tr}(\rho^2) = 1",
                    ],
                    callout=BiText(
                        es="Cuidado con Tr(ρ) vs Tr(ρ²): TODO estado físico (por ruidoso que sea) siempre tiene Tr(ρ) = 1 porque las probabilidades suman 1. Lo que cae con el ruido o el entrelazamiento es la pureza Tr(ρ²)!",
                        en="Watch Tr(ρ) vs. Tr(ρ²): EVERY valid physical state always keeps Tr(ρ) = 1 (probabilities sum to 1). Decoherence and partial entanglement lower the purity Tr(ρ²), never Tr(ρ)!",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Traza Parcial, Canales CPTP de Kraus y Cota Física T₂ ≤ 2 T₁",
                        en="2. Partial Trace, CPTP Kraus Channels & the Universal Bound T₂ ≤ 2 T₁",
                    ),
                    body=BiText(
                        es=(
                            "¿Cómo describimos un subsistema $A$ cuando forma parte de un sistema entrelazado $\\rho_{AB}$ sin medir ni observar a $B$? Aplicando la **traza parcial** $\\rho_A = \\operatorname{Tr}_B(\\rho_{AB}) = \\sum_k (I_A \\otimes \\langle k|_B) \\rho_{AB} (I_A \\otimes |k\\rangle_B)$, que promedia todos los estados de $B$. Para cualquier par de Bell puro (como $|\\Phi^+\\rangle$), su entropía conjunta vale $S(\\rho_{AB}) = 0$, pero al trazar $B$ obtenemos $\\rho_A = I/2$ con pureza $0.5$ y $S(\\rho_A) = 1$ bit: en estados puros bipartitos, ¡la entropía de von Neumann del subsistema mide exactamente el **entrelazamiento de formación**!\n\n"
                            "Cuando un qubit abierto interactúa con su entorno térmico $E$ bajo una evolución unitaria global $U_{AE}$ y luego trazamos el entorno, la dinámica reducida sobre el qubit sigue un **mapa completamente positivo que preserva la traza (CPTP)** representado mediante **operadores de Kraus** $\\{E_k\\}$:\n"
                            "$$\\mathcal{E}(\\rho) = \\sum_k E_k \\rho E_k^\\dagger, \\qquad \\sum_k E_k^\\dagger E_k = I$$\n"
                            "Los cuatro canales de Kraus esenciales en computación cuántica son:\n"
                            "* **Depolarización isotrópica ($p$)**: encoge el vector Bloch uniformemente $\\vec{r} \\mapsto (1 - p)\\vec{r}$ mediante $E_0 = \\sqrt{1 - 3p/4}\\,I$ y $\\sqrt{p/4}\\,\\{X, Y, Z\\}$.\n"
                            "* **Bit-flip ($X$) y Phase-flip ($Z$)**: invierten bit o fase con probabilidad $p$.\n"
                            "* **Amortiguamiento de Amplitud ($T_1$, probabilidad $\\gamma = 1 - e^{-t/T_1}$)**: modela la emisión espontánea irreversible de energía desde el estado excitado $|1\\rangle$ hacia el estado fundamental $|0\\rangle$ mediante $E_0 = \\begin{pmatrix}1 & 0 \\\\ 0 & \\sqrt{1-\\gamma}\\end{pmatrix}$ y $E_1 = \\begin{pmatrix}0 & \\sqrt{\\gamma} \\\\ 0 & 0\\end{pmatrix}$.\n"
                            "* **Desfasamiento Puro ($T_\\phi$, probabilidad $\\lambda = 1 - e^{-2t/T_\\phi}$)**: destruye coherencias $\\rho_{01}$ por fluctuaciones de frecuencia sin cambiar poblaciones diagonales ($T_1$).\n\n"
                            "Al componer ambos procesos físicos simultáneamente obtenemos la relación fundamental de coherencia $\\frac{1}{T_2} = \\frac{1}{2 T_1} + \\frac{1}{T_\\phi}$. Como cualquier proceso físico tiene tasa de desfasamiento puro no negativa ($T_\\phi > 0 \\implies 1/T_\\phi \\ge 0$), incluso eliminando por completo el ruido de fase queda $1/T_2 \\ge 1/(2T_1)$, imponiendo la **cota física universal $T_2 \\le 2 T_1$**.\n\n"
                            "**Dilatación de Stinespring, ecuación maestra de Lindblad y eco de espín (CPMG):** por el Teorema de Stinespring, cualquier mapa físico CPTP $\\mathcal{E}$ se obtiene acoplando unitariamente el sistema con un entorno auxiliar mediante $U_{AE}$ y trazando el entorno, siendo el proceso estrictamente irreversible siempre que varios estados del entorno queden ortogonalmente correlacionados con la fuga de información. En dinámica continua markoviana, esta interacción diferencial obedece la **ecuación maestra de Lindblad** $\\dot{\\rho} = -i[H,\\rho] + \\sum_j \\gamma_j (L_j \\rho L_j^\\dagger - \\frac{1}{2}\\{L_j^\\dagger L_j, \\rho\\})$ con saltos de decaimiento energético $L_1 = |0\\rangle\\langle 1|$ (tasa $1/T_1$) y desfasamiento $L_\\phi = Z$. En procesadores reales, el ruido magnético lento ($1/f$) degrada rápido el tiempo libre de Ramsey $T_2^*$, pero intercalar pulsos $\\pi$ periódicos (**eco de Hahn / secuencias CPMG**) revierte las derivas cuasiestáticas acercando el tiempo efectivo $T_2^{\\text{echo}}$ al techo teórico $2T_1$.\n\n"
                            "**Tiempos de vida característicos y error de compuerta limitado por coherencia ($T_{\\text{gate}}/T_2$):** en ingeniería experimental de QPUs, la relación entre la duración física de una puerta $\\tau_g$ y la coherencia $T_2$ establece una cota inferior fundamental sobre la infidelidad por compuerta: incluso sin errores de calibración de pulso, un ciclo `CZ` de $50\\text{ ns}$ sobre un qubit con $T_1 = 200\\,\\mu\\text{s}$ y $T_2 = 150\\,\\mu\\text{s}$ acumula una infidelidad intrínseca incoherente de orden $\\sim \\tau_g / T_2 \\approx 3.3 \\times 10^{-4}$, guiando el diseño de arquitecturas superconductoras rápidas e iones de alta coherencia."
                        ),
                        en=(
                            "How do we describe subsystem $A$ alone inside a composite state $\\rho_{AB}$ without observing $B$? By taking the **partial trace** $\\rho_A = \\operatorname{Tr}_B(\\rho_{AB}) = \\sum_k (I_A \\otimes \\langle k|_B) \\rho_{AB} (I_A \\otimes |k\\rangle_B)$. For any pure Bell pair $|\\Phi^+\\rangle$, joint entropy is $S(\\rho_{AB}) = 0$, yet $\\rho_A = I/2$ has purity $0.5$ and marginal entropy $S(\\rho_A) = 1$ bit: for pure bipartite states, subsystem von Neumann entropy directly quantifies **entanglement entropy**!\n\n"
                            "Whenever an open qubit interacts with environment $E$ under global unitary $U_{AE}$ and we trace out $E$, the qubit evolves under a **completely positive trace-preserving (CPTP) map** written in **Kraus operator-sum** form:\n"
                            "$$\\mathcal{E}(\\rho) = \\sum_k E_k \\rho E_k^\\dagger, \\qquad \\sum_k E_k^\\dagger E_k = I$$\n"
                            "Four physical Kraus channels dominate QPU engineering:\n"
                            "* **Depolarizing channel ($p$)**: shrinks Bloch vector uniformly $\\vec{r} \\mapsto (1 - p)\\vec{r}$ using $E_0 = \\sqrt{1 - 3p/4}\\,I$ and $\\sqrt{p/4}\\,\\{X, Y, Z\\}$.\n"
                            "* **Bit-flip ($X$) & Phase-flip ($Z$)**: stochastically apply $X$ or $Z$ with error rate $p$.\n"
                            "* **Amplitude Damping ($T_1$, rate $\\gamma = 1 - e^{-t/T_1}$)**: models spontaneous energy relaxation $|1\\rangle \\to |0\\rangle$ via $E_0 = \\begin{pmatrix}1 & 0 \\\\ 0 & \\sqrt{1-\\gamma}\\end{pmatrix}$ and $E_1 = \\begin{pmatrix}0 & \\sqrt{\\gamma} \\\\ 0 & 0\\end{pmatrix}$.\n"
                            "* **Pure Dephasing ($T_\\phi$, rate $\\lambda = 1 - e^{-2t/T_\\phi}$)**: suppresses off-diagonal coherences $\\rho_{01}$ via frequency jitter without relaxing energy ($T_1$).\n\n"
                            "Composing both mechanisms yields the transverse coherence law $\\frac{1}{T_2} = \\frac{1}{2 T_1} + \\frac{1}{T_\\phi}$. Since pure dephasing cannot run negative ($1/T_\\phi \\ge 0$), even zero frequency noise leaves $T_1$-induced coherence loss at rate $1/(2T_1)$, proving the **universal physical bound $T_2 \\le 2 T_1$**.\n\n"
                            "**Stinespring dilation, Lindblad master equation & dynamical decoupling:** Stinespring's dilation theorem proves that every valid CPTP quantum channel $\\mathcal{E}$ originates from a joint unitary interaction $U_{AE}$ across system and bath followed by partial trace over $E$. Under weak Markovian bath coupling, continuous time evolution integrates the **Lindblad master equation** $\\dot{\\rho} = -i[H,\\rho] + \\sum_j \\gamma_j (L_j\\rho L_j^\\dagger - \\frac{1}{2}\\{L_j^\\dagger L_j, \\rho\\})$ driven by energy-relaxation jump operator $L_1 = |0\\rangle\\langle 1|$ (rate $1/T_1$) and dephasing jump $L_\\phi = Z$. Because low-frequency $1/f$ flux and charge drifts depress free-induction decay $T_2^*$ well below $T_2$, inserting periodic $\\pi$-inversion pulses (**Hahn spin echo / CPMG sequences**) cancels slow static detuning phase errors and recovers transverse coherence close to the $2T_1$ physical ceiling.\n\n"
                            "**Coherence-limited gate infidelity floor ($\\tau_{\\text{gate}} / T_2$):** in experimental QPU engineering, the ratio of physical gate duration $\\tau_g$ to coherence times $T_1, T_2$ fixes an irreducible decoherence error floor per operation. Even with mathematically flawless microwave or laser calibration, a $50\\text{ ns}$ entangling `CZ` gate executed on a transmon with $T_1 = 200\\,\\mu\\text{s}$ and $T_2 = 150\\,\\mu\\text{s}$ suffers an intrinsic stochastic error $\\epsilon_{\\text{coh}} \\sim \\tau_g / T_2 \\approx 3.3 \\times 10^{-4}$ across both interacting qubits, setting a hard ceiling on bare circuit depth and explaining why hardware roadmaps jointly push faster couplers alongside cleaner dielectric interfaces to suppress two-level-system defects."
                        ),
                    ),
                    equations=[
                        r"\mathcal{E}(\rho) = \sum_k E_k \rho E_k^\dagger, \qquad \sum_k E_k^\dagger E_k = I, \qquad E_1^{(T_1)} = \begin{pmatrix}0 & \sqrt{\gamma}\\ 0 & 0\end{pmatrix}",
                        r"\frac{1}{T_2} = \frac{1}{2T_1} + \frac{1}{T_\phi} \implies T_2 \le 2T_1",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Composición Continua T₁ + T_φ y Derivación Exacta de T₂ ≤ 2 T₁",
                            en="Formal Proof · Continuous Composition of T₁ & T_φ Yielding T₂ ≤ 2 T₁",
                        ),
                        summary=BiText(
                            es="Derivamos exactamente por qué la relajación energética T₁ atenúa las coherencias fuera de la diagonal como exp(−t / 2T₁) produciendo 1/T₂ = 1/(2T₁) + 1/T_φ.",
                            en="Exact Kraus calculation showing why T₁ energy relaxation damps off-diagonal coherence as exp(−t / 2T₁), giving 1/T₂ = 1/(2T₁) + 1/T_φ.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Acción del canal de Amortiguamiento de Amplitud (T₁) sobre ρ", en="Step 1 · Action of T₁ Amplitude Damping Kraus channel on ρ"),
                                explanation=BiText(
                                    es="Aplicamos E_0 = diag(1, √(1−γ)) y E_1 = [[0, √γ], [0, 0]] sobre una matriz ρ arbitraria [[ρ₀₀, ρ₀₁], [ρ₁₀, ρ₁₁]]. Observa que la población excitada cae como (1−γ) mientras las coherencias caen solo como √(1−γ)!",
                                    en="Apply E_0 = diag(1, √(1−γ)) and E_1 = [[0, √γ], [0, 0]] to general ρ = [[ρ₀₀, ρ₀₁], [ρ₁₀, ρ₁₁]]. Notice ρ₁₁ decays by (1−γ) whereas off-diagonal coherence decays by √(1−γ)!",
                                ),
                                equation=r"\mathcal{E}_{T_1}(\rho) = \begin{pmatrix} \rho_{00} + \gamma\rho_{11} & \sqrt{1-\gamma}\,\rho_{01} \\ \sqrt{1-\gamma}\,\rho_{10} & (1-\gamma)\rho_{11} \end{pmatrix}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Sustitución exponencial γ(t) = 1 − e^{−t/T₁} y composición con Desfasamiento Puro", en="Step 2 · Exponential substitution γ(t) = 1 − e^{−t/T₁} & pure dephasing composition"),
                                explanation=BiText(
                                    es="Como √(1 − γ) = √(e^{−t/T₁}) = e^{−t/(2T₁)}, la relajación T₁ contribuye exactamente 1/(2T₁) a la caída de ρ₀₁. El canal de desfase puro E_φ multiplica además ρ₀₁ por e^{−t/T_φ}.",
                                    en="Since √(1 − γ) = e^{−t/(2T₁)}, T₁ relaxation alone attenuates ρ₀₁ at rate 1/(2T₁). Composing pure dephasing multiplies ρ₀₁ additionally by e^{−t/T_φ}.",
                                ),
                                equation=r"\rho_{01}(t) = \rho_{01}(0)\, e^{-\frac{t}{2T_1}}\, e^{-\frac{t}{T_\phi}} = \rho_{01}(0)\, e^{-t\left(\frac{1}{2T_1} + \frac{1}{T_\phi}\right)} \equiv \rho_{01}(0)\, e^{-t / T_2}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Positividad de 1/T_φ e implicación T₂ ≤ 2 T₁", en="Step 3 · Positivity of 1/T_φ enforcing T₂ ≤ 2 T₁"),
                                explanation=BiText(
                                    es="Igualando exponentes resulta 1/T₂ = 1/(2T₁) + 1/T_φ. Al ser 1/T_φ ≥ 0 para todo ruido físico markoviano (sin bombeo externo), necesariamente 1/T₂ ≥ 1/(2T₁) ⇒ T₂ ≤ 2 T₁.",
                                    en="Equating exponents yields 1/T₂ = 1/(2T₁) + 1/T_φ. Since physical pure dephasing satisfies 1/T_φ ≥ 0, we immediately obtain 1/T₂ ≥ 1/(2T₁), i.e., T₂ ≤ 2 T₁.",
                                ),
                                equation=r"\frac{1}{T_2} = \frac{1}{2T_1} + \frac{1}{T_\phi} \ge \frac{1}{2T_1} \implies T_2 \le 2T_1",
                            ),
                        ],
                        takeaway=BiText(
                            es="La raíz cuadrada √(1 − γ) explica físicamente el mítico factor '2' en T₂ ≤ 2 T₁: las poblaciones escalan con el cuadrado de las amplitudes, mientras las coherencias fuera de la diagonal escalan linealmente con la amplitud sobreviviente!",
                            en="That square root √(1 − γ) explains the famous factor of 2 in T₂ ≤ 2 T₁: populations decay at rate 1/T₁ while off-diagonal coherences scale as amplitude √(1−γ), decaying at half rate 1/(2T₁)!",
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-density-kraus-trace",
                        prompt=BiText(
                            es="Construyes un modelo de ruido con operadores de Kraus {E₀, E₁, E₂}, pero olvidas ajustar E₀ de modo que ∑_k E_k† E_k ≠ I. ¿Qué propiedad física fundamental del operador densidad resultante E(ρ) se rompe de inmediato?",
                            en="You build a Kraus noise channel {E₀, E₁, E₂}, yet forget to normalize E₀ so that ∑_k E_k† E_k ≠ I. Which core physical invariant of E(ρ) fails immediately?",
                        ),
                        options=[
                            BiText(es="La simetría hermítica respecto al eje Z de rotación en la Esfera de Bloch", en="Hermitian reflection symmetry about the computational Z axis on the Bloch sphere"),
                            BiText(es="La conmutación exacta con todos los estabilizadores de Clifford en circuitos multi-qubit", en="Exact commutation with every multi-qubit Clifford stabilizer generator in the quantum register"),
                            BiText(es="La preservación de la traza Tr(E(ρ)) = 1, impidiendo que las probabilidades sumen 1", en="Trace preservation Tr(E(ρ)) = 1, preventing Born outcome probabilities from summing to 1"),
                            BiText(es="La linealidad temporal de la puerta de Hadamard en simulaciones de vector de estado", en="Time-translation linearity of Hadamard gates inside ideal noiseless statevector simulations"),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="La identidad de completitud ∑_k E_k† E_k = I es la condición algebraica exacta que garantiza Tr(∑_k E_k ρ E_k†) = Tr(ρ) = 1 para todo estado ρ.",
                            en="Kraus completeness ∑_k E_k† E_k = I is the exact condition forcing Tr(∑_k E_k ρ E_k†) = Tr(ρ) = 1 for every input density operator ρ.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Resuelto: Operadores de Kraus Directos vs. Aer Density-Matrix T1/T2",
                        en="3. Worked Example: Direct NumPy Kraus Maps vs. Aer Density-Matrix T1/T2 Simulation",
                    ),
                    body=BiText(
                        es=(
                            "Verifiquemos numéricamente la equivalencia exacta entre el formalismo de matrices de Kraus calculado a mano en NumPy y el simulador de sistemas abiertos `AerSimulator(method='density_matrix')` de Qiskit Aer.\n\n"
                            "Considera un qubit con $T_1 = 80\\,\\mu\\text{s}$, $T_2 = 60\\,\\mu\\text{s}$, preparado en el estado ecuatorial $|+\\rangle$ (donde $\\rho_{01}(0) = 0.50$) y mantenido en reposo durante un tiempo $t = 40\\,\\mu\\text{s}$:\n"
                            "1. Despejamos el desfasamiento puro: $\\frac{1}{T_\\phi} = \\frac{1}{60} - \\frac{1}{160} = \\frac{5}{480}\\,\\mu\\text{s}^{-1}$, es decir $T_\\phi = 96\\,\\mu\\text{s}$.\n"
                            "2. Calculamos los factores analíticos exactos: $\\gamma = 1 - e^{-40/80} = 1 - e^{-0.5} \\approx 0.39347$, $\\lambda = 1 - e^{-2\\cdot 40/96} = 1 - e^{-5/6} \\approx 0.56540$.\n"
                            "3. Predicción exacta para las entradas de $\\rho(t)$: población fundamental $\\rho_{00}(t) = 1 - 0.5 e^{-t/T_1} = 1 - 0.5 e^{-0.5} \\approx 0.69673$, y coherencia fuera de diagonal $\\rho_{01}(t) = 0.5 e^{-40/60} = 0.5 e^{-2/3} \\approx 0.25671$.\n"
                            "4. Confirmamos en código Python que componer las matrices de Kraus de amplitud + desfase en NumPy produce **exactamente hasta el séptimo decimal** la misma matriz $2\\times 2$ que `thermal_relaxation_error(t1_ns, t2_ns, wait_ns)` ejecutado en `AerSimulator(method='density_matrix')`!\n\n"
                            "5. **Representación de Choi en el régimen $T_1 < T_2 \\le 2 T_1$:** conviene entender un detalle técnico esencial dentro de Qiskit Aer: cuando $T_2 \\le T_1$, la composición de relajación térmica se factoriza cómodamente como relajación de amplitud seguida de un canal estocástico clásico de fase $Z$; sin embargo, cuando $T_1 < T_2 \\le 2 T_1$, el canal continúa siendo estrictamente válido y completamente positivo pero *ya no* admite interpretación como mezcla clásica probabilística sobre canales de Pauli aislados. En ese régimen cuántico genuino, Aer diagonaliza directamente la **matriz de Choi-Jamiołkowski** $4\\times 4$ asociada al superoperador para extraer automáticamente los operadores de Kraus válidos y preservar positividad física en cualquier profundidad.\n\n"
                            "El mismo patrón cuantitativo se extiende a compilaciones multi-qubit: incorporar `NoiseModel` con probabilidades térmicas dependientes de la duración exacta de cada instrucción permite predecir con notable fidelidad en qué profundidad crítica un algoritmo variacional deja de distinguir mínimos de energía frente al piso de ruido del chip."
                        ),
                        en=(
                            "Let us cross-check hand-coded NumPy Kraus matrices directly against Qiskit Aer's `AerSimulator(method='density_matrix')` physical engine.\n\n"
                            "Take a qubit with $T_1 = 80\\,\\mu\\text{s}$, $T_2 = 60\\,\\mu\\text{s}$, initialized in $|+\\rangle$ ($\\rho_{01}(0) = 0.50$) and idling for $t = 40\\,\\mu\\text{s}$:\n"
                            "1. Solve for pure dephasing time: $\\frac{1}{T_\\phi} = \\frac{1}{60} - \\frac{1}{160} = \\frac{5}{480}\\,\\mu\\text{s}^{-1} \\implies T_\\phi = 96\\,\\mu\\text{s}$.\n"
                            "2. Evaluate decay weights: $\\gamma = 1 - e^{-40/80} \\approx 0.39347$, $\\lambda = 1 - e^{-2\\cdot 40/96} \\approx 0.56540$.\n"
                            "3. Analytical matrix entries: ground population $\\rho_{00}(t) = 1 - 0.5 e^{-0.5} \\approx 0.69673$, off-diagonal coherence $\\rho_{01}(t) = 0.5 e^{-40/60} \\approx 0.25671$.\n"
                            "4. Executing both the NumPy Kraus operator composition AND Qiskit Aer's `thermal_relaxation_error` on `AerSimulator(method='density_matrix')` yields exact machine agreement!\n\n"
                            "5. **Choi-matrix eigendecomposition in the $T_1 < T_2 \\le 2T_1$ regime:** inside Qiskit Aer, note a crucial structural distinction: whenever $T_2 \\le T_1$, thermal relaxation cleanly decomposes into amplitude damping followed by a classical stochastic Pauli-$Z$ phase flip mixture. By contrast, inside the physically valid window $T_1 < T_2 \\le 2T_1$, the open-system map remains completely positive yet cannot be simulated as simple probabilistic gate switching; Aer automatically constructs and diagonalizes the associated $4\\times 4$ **Choi-Jamiołkowski state** to extract rigorous Kraus operators and preserve complete positivity across arbitrary idle or gate durations.\n\n"
                            "Extending this quantitative workflow to realistic multi-qubit circuits lets engineers attach per-instruction gate durations directly into Aer `NoiseModel` sweeps, predicting precisely the critical circuit depth where signal visibility collapses below hardware shot-noise ceilings and guiding compiler choices between dynamical decoupling insertion and circuit compression."
                        ),
                    ),
                    equations=[
                        r"\rho_{00}(t) = 1 - \frac{1}{2}e^{-t/T_1} \approx 0.69673, \qquad |\rho_{01}(t)| = \frac{1}{2}e^{-t/T_2} \approx 0.25671",
                    ],
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Kraus T₁+T_φ en NumPy vs. AerSimulator(method='density_matrix')",
                            en="Worked Example · Direct NumPy Kraus Composition vs. AerSimulator(method='density_matrix')",
                        ),
                        problem=BiText(
                            es="Simula $|+\\rangle$ bajo relajación $T_1 = 80\\,\\mu\\text{s}$, $T_2 = 60\\,\\mu\\text{s}$ durante $t = 40\\,\\mu\\text{s}$ mediante: (a) operadores de Kraus directos en NumPy y (b) `thermal_relaxation_error` en Qiskit Aer, verificando `np.allclose` y el cálculo de pureza y entropía.",
                            en="Simulate $|+\\rangle$ under $T_1 = 80\\,\\mu\\text{s}$, $T_2 = 60\\,\\mu\\text{s}$ for $t = 40\\,\\mu\\text{s}$ via: (a) explicit NumPy Kraus matrices and (b) Qiskit Aer `thermal_relaxation_error`, checking `np.allclose` alongside purity and entropy.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Construcción y completitud de Kraus en NumPy", en="Step 1 · NumPy Kraus construction & completeness check"),
                                explanation=BiText(
                                    es="Calculamos gamma = 1 - exp(-t/T1) y tasa de desfase puro p_z = 0.5 * (1 - exp(-t/T_phi)) para Z-flip de fase pura; verificamos ∑ E_k† E_k = I.",
                                    en="Compute gamma = 1 - exp(-t/T1) and pure dephasing Z-flip rate p_z = 0.5 * (1 - exp(-t/T_phi)); verify ∑ E_k† E_k = I.",
                                ),
                                equation=r"E_0^{\text{amp}} E_0^{\text{amp}\dagger} + \dots \implies \sum_k E_k^\dagger E_k = I",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Simulación en AerSimulator(method='density_matrix')", en="Step 2 · Execution on AerSimulator(method='density_matrix')"),
                                explanation=BiText(
                                    es="Adjuntamos thermal_relaxation_error(80_000, 60_000, 40_000) a la compuerta id(0) sobre |+⟩ y extraemos ρ_Aer.",
                                    en="Attach thermal_relaxation_error(80_000, 60_000, 40_000) to gate id(0) acting on |+⟩ and retrieve ρ_Aer.",
                                ),
                                equation=r"\rho_{\text{Aer}} \approx \begin{pmatrix} 0.69673 & 0.25671 \\ 0.25671 & 0.30327 \end{pmatrix}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Concordancia exacta y cálculo de Pureza y Entropía", en="Step 3 · Exact matrix agreement, Purity & Entropy"),
                                explanation=BiText(
                                    es="Comparamos np.allclose(rho_kraus, rho_aer), pureza Tr(ρ²) ≈ 0.7094 < 1 y entropía de von Neumann S(ρ) ≈ 0.659 bits.",
                                    en="Verify np.allclose(rho_kraus, rho_aer), purity Tr(ρ²) ≈ 0.7094 < 1, and von Neumann entropy S(ρ) ≈ 0.659 bits.",
                                ),
                                equation=r"\|\rho_{\text{Kraus}} - \rho_{\text{Aer}}\| < 10^{-7}, \qquad \operatorname{Tr}(\rho^2) \approx 0.7094 < 1",
                            ),
                        ],
                        result=BiText(
                            es="La composición directa de canales de Kraus reproduce exactamente la evolución física T1/T2 de Qiskit Aer.",
                            en="Explicit Kraus channel composition matches Qiskit Aer's physical T1/T2 simulator identically.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import DensityMatrix, entropy\n"
                            "from qiskit_aer import AerSimulator\n"
                            "from qiskit_aer.noise import NoiseModel, thermal_relaxation_error\n\n"
                            "t1, t2, wait = 80.0, 60.0, 40.0\n"
                            "gamma = 1.0 - math.exp(-wait / t1)\n"
                            "rate_phi = (1.0 / t2) - (1.0 / (2.0 * t1))\n"
                            "p_z = 0.5 * (1.0 - math.exp(-wait * rate_phi))\n\n"
                            "rho0 = np.array([[0.5, 0.5], [0.5, 0.5]], dtype=complex)\n"
                            "A0 = np.array([[1.0, 0.0], [0.0, math.sqrt(1.0 - gamma)]], dtype=complex)\n"
                            "A1 = np.array([[0.0, math.sqrt(gamma)], [0.0, 0.0]], dtype=complex)\n"
                            "Z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)\n"
                            "I2 = np.eye(2, dtype=complex)\n\n"
                            "rho_amp = A0 @ rho0 @ A0.conj().T + A1 @ rho0 @ A1.conj().T\n"
                            "rho_kraus = (1.0 - p_z) * rho_amp + p_z * (Z @ rho_amp @ Z.conj().T)\n\n"
                            "nm = NoiseModel()\n"
                            "nm.add_all_qubit_quantum_error(thermal_relaxation_error(t1 * 1000.0, t2 * 1000.0, wait * 1000.0), ['id'])\n"
                            "qc = QuantumCircuit(1); qc.h(0); qc.id(0); qc.save_density_matrix()\n"
                            "res = AerSimulator(method='density_matrix', noise_model=nm).run(qc).result()\n"
                            "rho_aer = DensityMatrix(res.data(0)['density_matrix']).data\n\n"
                            "purity = float(np.real(np.trace(rho_kraus @ rho_kraus)))\n"
                            "s_vn = float(entropy(DensityMatrix(rho_kraus), base=2))\n"
                            "print('Kraus == Aer exact match?:', np.allclose(rho_kraus, rho_aer, atol=1e-7))\n"
                            "print(f'rho00={rho_kraus[0,0].real:.5f} | rho01={rho_kraus[0,1].real:.5f} | Purity={purity:.4f} | S(rho)={s_vn:.4f} bits')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Errores Frecuentes en Sistemas Abiertos y Criterio de Pureza en Entrelazamiento",
                        en="4. Common Open-System Pitfalls & Purity Diagnostic Checklist",
                    ),
                    body=BiText(
                        es=(
                            "Al modelar sistemas ruidosos y estados mixtos, ten presentes estas tres trampas frecuentes:\n"
                            "* **Asumir que un estado con pureza $< 1$ siempre proviene de ruido térmico ambiental**: en un sistema perfectamente cerrado y sin ruido ($T_1, T_2 = \\infty$), si preparas un par de Bell puro $(|00\\rangle+|11\\rangle)/\\sqrt{2}$ y miras únicamente el qubit `0`, su matriz reducida es $I/2$ con pureza $0.5$. La pérdida de pureza local puede deberse tanto a **ruido ambiental** como a **entrelazamiento con otro subsistema**!\n"
                            "* **Violar la completitud de Kraus $\\sum E_k^\\dagger E_k = I$**: si olvidas escalar $E_0 = \\sqrt{1-p}I$ cuando añades $E_1 = \\sqrt{p}X$, la traza $\\operatorname{Tr}(\\mathcal{E}(\\rho))$ dejará de valer 1 y las probabilidades explotarán o desaparecerán.\n"
                            "* **Confundir desfasamiento ($T_2$) con relajación energética ($T_1$)**: si inyectas $|0\\rangle$ en frío absoluto ($T \\approx 10\\text{ mK}$), el desfasamiento puro $T_\\phi$ NO altera $|0\\rangle$ en absoluto ($Z|0\\rangle\\langle 0|Z = |0\\rangle\\langle 0|$), mientras que una superposición ecuatorial $|+\\rangle$ pierde coherencia a tasa $1/T_2$ aún sin cambiar poblaciones $P(0)=P(1)=0.5$.\n"
                            "* **Confundir positividad simple con completa positividad (Criterio PPT de Peres-Horodecki):** exigir que un mapa transforme estados válidos de 1 qubit en matrices semidefinidas positivas no basta cuando dicho mapa actúa localmente sobre un par entrelazado. La transposición parcial $(I \\otimes T)$ conserva la positividad en todo estado separable, pero aplicada al estado de Bell $|\\Phi^+\\rangle\\langle\\Phi^+|$ genera un autovalor negativo $-1/2$, probando que la transposición es positiva pero no **completamente positiva** (y actuando precisamente como criterio algebraico infalible para detectar entrelazamiento bipartito en sistemas $2\\times 2$ y $2\\times 3$). Igualmente, a temperaturas reales de criostato ($15\\text{ mK}$), una población térmica residual de $\\sim 1\\text{--}2\\%$ en $|1\\rangle$ obliga a realizar *active reset* antes de iniciar un circuito."
                        ),
                        en=(
                            "Keep three practical open-system diagnostics clear:\n"
                            "* **Assuming purity $< 1$ always comes from thermal hardware noise**: even on an ideal noiseless QPU, tracing out one half of a pure Bell pair leaves $\\rho_A = I/2$ with purity $0.5$. Reduced purity $< 1$ indicates either environmental decoherence OR entanglement with another register.\n"
                            "* **Forgetting Kraus completeness $\\sum E_k^\\dagger E_k = I$**: dropping weights breaks trace preservation ($\\operatorname{Tr}(\\rho') \\neq 1$).\n"
                            "* **Mixing up $T_1$ vs. pure $T_\\phi$ signatures**: at mK dilution temperatures, $|0\\rangle$ is immune to pure dephasing $T_\\phi$, whereas equatorial $|+\\rangle$ loses off-diagonal coherence at $1/T_2$ while keeping populations fixed at 50/50.\n"
                            "* **Confusing positivity with complete positivity (Peres-Horodecki PPT test):** requiring a linear map to keep single-qubit matrices positive semidefinite fails when applied locally to half of an entangled register. Matrix transpose $(I \\otimes T)$ preserves positivity across all separable states, yet yields negative eigenvalue $-1/2$ on Bell state $|\\Phi^+\\rangle\\langle\\Phi^+|$, proving transpose is positive yet *not* completely positive (serving directly as an exact entanglement witness in $2\\times 2$ and $2\\times 3$ Hilbert spaces). Moreover, finite dilution-fridge temperatures ($\\sim 15\\text{ mK}$) populate $|1\\rangle$ at $1\\text{--}2\\%$, demanding pre-circuit active reset for high-fidelity experiments."
                        ),
                    ),
                    code_example=(
                        "import numpy as np\n"
                        "from qiskit import QuantumCircuit\n"
                        "from qiskit.quantum_info import DensityMatrix, partial_trace, entropy\n\n"
                        "qc = QuantumCircuit(2); qc.h(0); qc.cx(0, 1)\n"
                        "rho_ab = DensityMatrix.from_instruction(qc)\n"
                        "rho_0 = partial_trace(rho_ab, [1])\n"
                        "print('Bell total purity:', round(float(np.real(np.trace(rho_ab.data @ rho_ab.data))), 4))\n"
                        "print('Reduced q0 purity:', round(float(np.real(np.trace(rho_0.data @ rho_0.data))), 4), '| S(q0) bits:', round(float(entropy(rho_0, base=2)), 4))\n"
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-open-pure-sub",
                        prompt=BiText(
                            es="Dos qubits ideales sin ningún ruido ambiental forman un estado puro global |Ψ⟩_{AB}. Al calcular la traza parcial de A obtienes pureza Tr(ρ_A²) = 0.50. ¿Qué demuestra ese valor?",
                            en="Two ideal noiseless qubits occupy a pure global state |Ψ⟩_{AB}. Taking partial trace on A yields purity Tr(ρ_A²) = 0.50. What does this prove?",
                        ),
                        options=[
                            BiText(es="El simulador sufrió pérdida de normalización al olvidar dividir por √2", en="The simulator lost trace normalization by dropping a 1/√2 prefactor"),
                            BiText(es="A y B están máximamente entrelazados (por ejemplo en un par de Bell)", en="Subsystems A and B are maximally entangled (such as a Bell pair)"),
                            BiText(es="Los dos qubits son necesariamente separables y ambos descansan en |0⟩", en="Both qubits must be in a separable product state sitting at |0⟩"),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="Para un estado puro global |Ψ⟩_{AB}, Tr(ρ_A²) = 1 si y solo si es separable; un mínimo de 1/2 en un qubit demuestra entrelazamiento máximo bipartito.",
                            en="For a pure joint state |Ψ⟩_{AB}, reduced purity equals 1 iff separable; hitting the 1/2 minimum proves maximal bipartite entanglement.",
                        ),
                        misconception_tag="bloch-multi-qubit",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="bell_noisy",
                title=BiText(
                    es="Experimentar Decoherencia Real T1/T2 en Qiskit Aer",
                    en="Simulate Physical T1/T2 Decoherence in Qiskit Aer",
                ),
                instructions=BiText(
                    es="El preset `bell_noisy` inicia en la pestaña Densidad con ruido T1/T2 activo. Modifica los parámetros de ruido y observa caer la Fidelidad Clásica y surgir elementos erróneos |01⟩/|10⟩.",
                    en="Preset `bell_noisy` opens on the Density tab with T1/T2 noise enabled. Adjust noise rates and watch Classical Fidelity drop as spurious |01⟩/|10⟩ counts emerge.",
                ),
                default_noise_enabled=True,
                default_result_tab="density",
                missions=[
                    LabMission(
                        id="mission-density-noise",
                        title=BiText(
                            es="Misión POE: Mide la caída de fidelidad bajo ruido T1/T2",
                            en="POE Mission: Measure Fidelity Drop under T1/T2 Noise",
                        ),
                        poe_predict_prompt=BiText(
                            es="Al simular el estado de Bell con ruido térmico T1/T2 activo, ¿qué le ocurrirá a las poblaciones diagonales y coherencias de ρ?",
                            en="When simulating a Bell pair under thermal T1/T2 noise, what happens to populations and off-diagonal coherences of ρ?",
                        ),
                        poe_predict_options=[
                            BiText(es="Aumentan los términos no diagonales volviendo el estado más entrelazado", en="Off-diagonal coherences grow larger and strengthen entanglement"),
                            BiText(es="La traza total Tr(ρ) baja de 1.0 proporcionalmente a las puertas CNOT", en="Total trace Tr(ρ) falls below 1.0 proportionally to gate depth"),
                            BiText(es="Surgen poblaciones '01'/'10' y caen coherencias fuera de la diagonal", en="Spurious '01'/'10' errors appear while off-diagonal coherences shrink"),
                            BiText(es="Las cuentas permanecen fijas en 50/50 '00'/'11' y solo cambia la fase global", en="Counts stay strictly 50/50 '00'/'11' with only global phase shifted"),
                        ],
                        poe_predict_correct=2,
                        goal=BiText(
                            es="Mantén activo el Modelo de Ruido Físico, ejecuta `bell_noisy` y observa Fidelidad Clásica < 0.99 junto a errores en la matriz ρ.",
                            en="Keep the Physical Noise Model enabled, run `bell_noisy`, and confirm Classical Fidelity < 0.99 alongside damped coherences in ρ.",
                        ),
                        verify_kind="circuit_noisy",
                        verify_params={"require_noise": True, "max_fidelity": 0.99},
                        explain_prompt=BiText(
                            es="Compara la barra de estado con el modo sin ruido: el desfase atenúa primero las esquinas (|00⟩⟨11|) antes de igualar poblaciones diagonales.",
                            en="Compare against the noiseless run: dephasing suppresses off-diagonal coherences first before thermal relaxation shifts diagonal populations.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-purity-bell",
                    prompt=BiText(
                        es="Para un par de Bell perfecto |Φ+⟩ = (|00⟩+|11⟩)/√2, ¿cuánto vale la pureza Tr(ρ₀²) de uno solo de los qubits (traza parcial) y dónde cae en su Esfera de Bloch?",
                        en="For a perfect Bell pair |Φ+⟩ = (|00⟩+|11⟩)/√2, what is the single-qubit reduced purity Tr(ρ₀²) and where does its local Bloch vector sit?",
                    ),
                    options=[
                        BiText(es="Tr(ρ₀²) = 1.0 en un vector fijo apuntando exactamente sobre el ecuador +X", en="Tr(ρ₀²) = 1.0 at a fixed pure surface vector pointing strictly along +X"),
                        BiText(es="Tr(ρ₀²) = 0.25 fuera de la esfera unitaria con radio euclidiano mayor a 1", en="Tr(ρ₀²) = 0.25 outside the unit sphere with Euclidean radius above 1"),
                        BiText(es="Tr(ρ₀²) = 0.50 en el origen (0, 0, 0)", en="Tr(ρ₀²) = 0.50 at the origin (0, 0, 0)"),
                        BiText(es="Tr(ρ₀²) = 0.0 porque el entrelazamiento conjunto anula la traza completa de ρ₀", en="Tr(ρ₀²) = 0.0 since joint entanglement forces total trace of ρ₀ to zero"),
                    ],
                    correct_index=2,
                    misconception_tag="bloch-multi-qubit",
                    explanation=BiText(
                        es="Al trazar el segundo qubit queda ρ₀ = I/2 = diag(0.5, 0.5), luego Tr(ρ₀²) = 0.5² + 0.5² = 0.5 y su vector de Bloch es (0,0,0).",
                        en="Tracing out qubit 1 yields ρ₀ = I/2 = diag(0.5, 0.5), giving Tr(ρ₀²) = 0.5 and Bloch vector (0, 0, 0).",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Por qué dos esferas de Bloch individuales de 1 qubit NO alcanzan para representar completamente un par de Bell puro?",
                        en="Tier 2 (Reasoning): Why can two separate 1-qubit Bloch spheres NOT capture a pure Bell pair completely?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque un estado puro entrelazado guarda su información en correlaciones conjuntas: cada subsistema por separado parece ruido I/2 (r=0).",
                            en="Because an entangled pure state stores its information in joint correlations; each marginal alone looks maximally mixed (r=0).",
                        ),
                        BiText(
                            es="Porque cada qubit entrelazado apunta simultáneamente en dos direcciones opuestas en su superficie (+Z y −Z).",
                            en="Because an entangled qubit points simultaneously in opposite directions on the unit shell (+Z and −Z).",
                        ),
                        BiText(
                            es="Porque la esfera de Bloch únicamente define ángulo θ para 1 qubit sin admitir componentes de fase φ cuando hay 2 qubits.",
                            en="Because the Bloch sphere only encodes angle θ and drops azimuthal phase φ once a second qubit exists.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="En sistemas compuestos, las correlaciones viven en los términos XX, YY, ZZ conjuntos, invisibles en los marginales individuales.",
                        en="In composite systems, joint correlations reside in two-body Pauli expectations (XX, YY, ZZ) invisible to single-qubit marginals.",
                    ),
                ),
                QuizQuestion(
                    id="q2-t1-t2-bound",
                    prompt=BiText(
                        es="¿Qué restricción física fundamental vincula siempre T1 y T2 en un qubit real?",
                        en="What fundamental physical bound always constrains T1 and T2 in any real qubit?",
                    ),
                    options=[
                        BiText(es="T2 ≤ 2·T1 por 1/T2 = 1/(2T1) + 1/Tφ", en="T2 ≤ 2·T1 via 1/T2 = 1/(2T1) + 1/Tφ"),
                        BiText(es="T1 ≤ T2 / 2 porque el desfase frena siempre la emisión espontánea de fotones", en="T1 ≤ T2 / 2 since phase jitter physically blocks spontaneous energy decay"),
                        BiText(es="T1 + T2 = 100 µs constante en todos los procesadores superconductores criogénicos", en="T1 + T2 = 100 µs constant across every cryogenic superconducting device"),
                        BiText(es="T1 y T2 son canales completamente independientes sin ninguna desigualdad mutua", en="T1 and T2 are fully independent processes with zero mutual physical bound"),
                    ],
                    correct_index=0,
                    misconception_tag="t1-t2-decoherence",
                    explanation=BiText(
                        es="Dado que 1/T2 = 1/(2T1) + 1/Tφ con Tφ > 0, es imposible físicamente tener T2 > 2T1.",
                        en="Because 1/T2 = 1/(2T1) + 1/Tφ with pure dephasing rate 1/Tφ ≥ 0, T2 can never exceed 2·T1.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): Si un ingeniero logra T1 = 120 µs, ¿por qué medir T2 = 300 µs indicaría un error de calibración?",
                        en="Tier 2 (Reasoning): If hardware exhibits T1 = 120 µs, why would a reported T2 = 300 µs signal a calibration error?",
                    ),
                    tier2_options=[
                        BiText(
                            es="La relajación T1 induce inevitablemente pérdida de coherencia a tasa 1/(2T1), limitando cualquier T2 posible a 2·120 = 240 µs como máximo absoluto.",
                            en="Energy decay T1 inherently destroys off-diagonal coherence at rate 1/(2T1), capping any physical T2 at an upper limit of 2·120 = 240 µs.",
                        ),
                        BiText(
                            es="La fase relativa decae siempre exactamente al doble de velocidad que T1, de modo que T2 nunca supera T1/2 = 60 µs.",
                            en="Cryogenic phase always decays at twice the relaxation rate, so T2 can never physically exceed T1/2 = 60 µs.",
                        ),
                        BiText(
                            es="Los algoritmos cuánticos universales requieren estrictamente T1 = T2 idénticos para conservar la unitariedad.",
                            en="Universal quantum algorithms strictly require identical T1 = T2 to stay unitary during execution.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Incluso con desfase puro nulo (Tφ → ∞), la relajación de población limita la coherencia off-diagonal a T2 = 2·T1.",
                        en="Even with zero pure dephasing (Tφ → ∞), amplitude damping alone limits off-diagonal coherence to T2 = 2·T1.",
                    ),
                ),
                QuizQuestion(
                    id="q3-dephasing-offdiag",
                    prompt=BiText(
                        es="En la matriz densidad ρ = [[1/2, c], [c*, 1/2]] del estado |+⟩ bajo desfase puro (Tφ), ¿qué elementos decaen exponencialmente hacia 0?",
                        en="In ρ = [[1/2, c], [c*, 1/2]] of |+⟩ undergoing pure dephasing (Tφ), which entries decay exponentially toward 0?",
                    ),
                    options=[
                        BiText(es="Las poblaciones diagonales (1/2, 1/2) hasta colapsar toda probabilidad a 0", en="Diagonal populations (1/2, 1/2) exclusively until total probability drops to 0"),
                        BiText(es="La traza total Tr(ρ) que normaliza los autovalores positivos del operador", en="Total trace Tr(ρ) normalizing positive eigenvalues of the density operator"),
                        BiText(es="Únicamente la componente imaginaria pura de P(0) sin tocar |c| ni el eje X", en="Solely the pure imaginary piece of P(0) without touching |c| or X-coherence"),
                        BiText(es="Las coherencias fuera de la diagonal (c, c*)", en="Off-diagonal coherences (c and c*)"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="El desfase borra las fases relativas (términos fuera de la diagonal), convirtiendo |+⟩⟨+| en la mezcla clásica I/2 sin cambiar P(0)=P(1)=0.5.",
                        en="Dephasing suppresses off-diagonal coherences toward 0, turning |+⟩⟨+| into classical mixture I/2 without altering P(0)=P(1)=0.5.",
                    ),
                ),
                QuizQuestion(
                    id="q4-kraus-completeness",
                    prompt=BiText(
                        es="¿Qué condición deben cumplir los operadores de Kraus {E_k} para que el canal E(ρ) = ∑ E_k ρ E_k† conserve Tr(ρ') = 1?",
                        en="What condition must Kraus operators {E_k} satisfy so E(ρ) = ∑ E_k ρ E_k† preserves Tr(ρ') = 1?",
                    ),
                    options=[
                        BiText(es="Cada operador individual E_k debe ser unitario y reversible (E_k† E_k = I por separado)", en="Every individual E_k must itself be strictly unitary and reversible (E_k† E_k = I separately)"),
                        BiText(es="∑ E_k† E_k = I (completitud de Kraus)", en="∑ E_k† E_k = I (Kraus completeness relation)"),
                        BiText(es="La traza de cada operador de Kraus debe anularse exactamente: Tr(E_k) = 0 para todo k", en="Trace of every individual Kraus operator must vanish: Tr(E_k) = 0 for every k"),
                        BiText(es="Todos los operadores deben ser involuciones hermíticas que cumplen E_k² = I", en="All Kraus operators must be Hermitian involutions satisfying E_k² = I"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Tr(∑ E_k ρ E_k†) = Tr((∑ E_k† E_k) ρ) = Tr(ρ) = 1 para todo ρ si y solo si ∑ E_k† E_k = I.",
                        en="Cyclicity of trace ensures Tr(E(ρ)) = Tr(ρ) = 1 for all ρ iff ∑ E_k† E_k = I.",
                    ),
                ),
                QuizQuestion(
                    id="q5-t1-decay",
                    prompt=BiText(
                        es="Si inicializas un qubit físico en |1⟩ y esperas mucho tiempo t ≫ T₁ sin aplicar pulsos, ¿hacia qué estado tiende debido a la relajación energética?",
                        en="If you initialize a physical qubit in |1⟩ and wait t ≫ T₁ without pulses, what state does energy relaxation drive it toward?",
                    ),
                    options=[
                        BiText(es="El estado ecuatorial |+⟩ en superposición simétrica tras amortiguamiento térmico", en="Equatorial |+⟩ in symmetric superposition after thermal amplitude decay"),
                        BiText(es="El estado de fase imaginaria |−i⟩ sobre el eje −Y por precesión continua", en="Imaginary phase state |−i⟩ on the −Y axis from continuous Larmor precession"),
                        BiText(es="El estado fundamental |0⟩ (en frío criogénico)", en="The ground state |0⟩ (at cryogenic temperatures)"),
                        BiText(es="Se mantiene atrapado indefinidamente en |1⟩ porque T₁ solo afecta a fases relativas", en="Remains trapped indefinitely in |1⟩ because T₁ only suppresses relative phase"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="T₁ gobierna la emisión espontánea de energía hacia el entorno térmico frío, relajando poblaciones desde |1⟩ hacia |0⟩.",
                        en="T₁ governs spontaneous energy decay to the cold environment, relaxing |1⟩ populations back to |0⟩.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-density-tphi",
                    prompt=BiText(
                        es="Un qubit superconductor calibrado exhibe tiempo de relajación $T_1 = {t1}\\,\\mu\\text{{s}}$ y coherencia medida $T_2 = {t2}\\,\\mu\\text{{s}}$. Usando $\\frac{{1}}{{T_2}} = \\frac{{1}}{{2T_1}} + \\frac{{1}}{{T_\\phi}}$, calcula el tiempo de desfasamiento puro $T_\\phi$ en microsegundos.",
                        en="A calibrated superconducting qubit has energy relaxation time $T_1 = {t1}\\,\\mu\\text{{s}}$ and coherence time $T_2 = {t2}\\,\\mu\\text{{s}}$. Using $\\frac{{1}}{{T_2}} = \\frac{{1}}{{2T_1}} + \\frac{{1}}{{T_\\phi}}$, compute pure dephasing time $T_\\phi$ in microseconds.",
                    ),
                    unit="us",
                    numeric_answer=200.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$T_\\phi = \\left(\\frac{{1}}{{T_2}} - \\frac{{1}}{{2T_1}}\\right)^{{-1}}$",
                        en="$T_\\phi = \\left(\\frac{{1}}{{T_2}} - \\frac{{1}}{{2T_1}}\\right)^{{-1}}$",
                    ),
                    explanation=BiText(
                        es="Despejando $1/T_\\phi = 1/T_2 - 1/(2T_1)$ obtenemos el tiempo de desfasamiento puro en microsegundos.",
                        en="Solving $1/T_\\phi = 1/T_2 - 1/(2T_1)$ gives the pure dephasing timescale.",
                    ),
                    misconception_tag="t1-t2-decoherence",
                    variants=[
                        NumericVariant(params={"t1": 100, "t2": 100}, numeric_answer=200.0),
                        NumericVariant(params={"t1": 80, "t2": 60}, numeric_answer=96.0),
                        NumericVariant(params={"t1": 150, "t2": 100}, numeric_answer=150.0),
                    ],
                ),
                NumericQuestion(
                    id="num-density-purity-depol",
                    prompt=BiText(
                        es="Una mezcla estadística tiene autovalores $\\lambda_0 = {lam}$ y $\\lambda_1 = 1 - {lam}$ (por ejemplo $\\rho = \\operatorname{{diag}}(\\lambda_0, 1 - \\lambda_0)$). Calcula la pureza exacta $\\operatorname{{Tr}}(\\rho^2) = \\lambda_0^2 + (1 - \\lambda_0)^2$.",
                        en="A statistical mixture has eigenvalues $\\lambda_0 = {lam}$ and $\\lambda_1 = 1 - {lam}$ (i.e. $\\rho = \\operatorname{{diag}}(\\lambda_0, 1 - \\lambda_0)$). Compute exact purity $\\operatorname{{Tr}}(\\rho^2) = \\lambda_0^2 + (1 - \\lambda_0)^2$.",
                    ),
                    unit="",
                    numeric_answer=0.68,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$\\operatorname{{Tr}}(\\rho^2) = \\lambda_0^2 + (1 - \\lambda_0)^2$",
                        en="$\\operatorname{{Tr}}(\\rho^2) = \\lambda_0^2 + (1 - \\lambda_0)^2$",
                    ),
                    explanation=BiText(
                        es="La pureza de cualquier matriz densidad es la suma de los cuadrados de sus autovalores.",
                        en="Density-matrix purity equals the sum of squared eigenvalues.",
                    ),
                    misconception_tag="purity-vs-trace",
                    variants=[
                        NumericVariant(params={"lam": 0.8}, numeric_answer=0.68),
                        NumericVariant(params={"lam": 0.9}, numeric_answer=0.82),
                        NumericVariant(params={"lam": 0.5}, numeric_answer=0.50),
                    ],
                ),
                NumericQuestion(
                    id="num-density-t1-survive",
                    prompt=BiText(
                        es="Un qubit se prepara en el estado excitado $|1\\rangle$ y decae libremente bajo relajación energética con $T_1 = {t1}\\,\\mu\\text{{s}}$ durante un tiempo de espera $t = {t}\\,\\mu\\text{{s}}$. Calcula la población restante en $|1\\rangle$, $\\rho_{{11}}(t) = \\exp(-t / T_1)$.",
                        en="A qubit is initialized in excited state $|1\\rangle$ and decays freely under energy relaxation $T_1 = {t1}\\,\\mu\\text{{s}}$ for wait time $t = {t}\\,\\mu\\text{{s}}$. Compute remaining $|1\\rangle$ population $\\rho_{{11}}(t) = \\exp(-t / T_1)$.",
                    ),
                    unit="",
                    numeric_answer=0.6065,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$\\rho_{{11}}(t) = e^{{-t / T_1}}$",
                        en="$\\rho_{{11}}(t) = e^{{-t / T_1}}$",
                    ),
                    explanation=BiText(
                        es="En amortiguamiento de amplitud sin excitación térmica inversa, $\\rho_{{11}}(t) = (1 - \\gamma)\\rho_{{11}}(0) = e^{{-t/T_1}}$.",
                        en="Under amplitude damping without upward thermal excitation, $\\rho_{{11}}(t) = e^{{-t/T_1}}$.",
                    ),
                    variants=[
                        NumericVariant(params={"t1": 100.0, "t": 50.0}, numeric_answer=0.6065),
                        NumericVariant(params={"t1": 80.0, "t": 80.0}, numeric_answer=0.3679),
                        NumericVariant(params={"t1": 120.0, "t": 30.0}, numeric_answer=0.7788),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Quantum Computation and Quantum Information (Ch. 8: Quantum Operations)",
                    authors_or_org="M. A. Nielsen & I. L. Chuang",
                    year=2010,
                    url="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE",
                ),
                Reference(
                    title="Preskill Caltech Lecture Notes (Ch. 3: Foundations II, Open Quantum Systems)",
                    authors_or_org="John Preskill / Caltech",
                    year=2020,
                    url="https://theory.caltech.edu/~preskill/ph229/",
                ),
            ],
            tags=["density-matrix", "kraus", "t1-t2", "noise", "entropy"],
        ),
    ],
)
