"""Specialization 4: Quantum Software, Compilation & Error Mitigation."""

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

SPEC_SOFTWARE_TRACK = Track(
    id="spec-software",
    category="specialization",
    phase_order=6,
    title=BiText(
        es="4 · Software Cuántico, Compilación y Mitigación",
        en="4 · Quantum Software, Compilation & Error Mitigation",
    ),
    subtitle=BiText(
        es="Síntesis Clifford+T (Solovay-Kitaev vs. Gridsynth), routing SABRE, ZNE/PEC/M3, OpenQASM 3 / QIR y HPC-Quantum",
        en="Clifford+T synthesis (Solovay-Kitaev vs. Gridsynth), SABRE routing, ZNE/PEC/M3, OpenQASM 3 / QIR & HPC-Quantum",
    ),
    description=BiText(
        es="La ingeniería de compiladores cuánticos: cómo convertir un algoritmo abstracto en pulsos nativos óptimos y extraer señales precisas de hardware ruidoso junto a clústeres HPC.",
        en="Quantum compiler engineering: lowering abstract circuits to hardware ISA topologies, mitigating noise without full QEC, and orchestrating HPC-Quantum supercomputing.",
    ),
    badge="SOFTWARE",
    color_token="teal",
    prerequisites=["core-programming"],
    lessons=[
        Lesson(
            id="sw-compilation-routing",
            track_id="spec-software",
            order=1,
            title=BiText(
                es="Síntesis de Puertas (Clifford+T), Routing Topológico (SABRE) y Compiladores Modernos",
                en="Gate Synthesis (Clifford+T), Topology Routing (SABRE) & Modern Compilers",
            ),
            summary=BiText(
                es="Solovay-Kitaev O(log^c(1/ε)) frente a síntesis exacta 1Q Gridsynth O(log(1/ε)), inserción de SWAPs con SABRE, descomposición KAK en SU(4) y arquitectura de pases en Qiskit / OpenQASM 3 / QIR.",
                en="Solovay-Kitaev O(log^c(1/ε)) vs. exact 1Q Gridsynth O(log(1/ε)), SABRE SWAP routing on heavy-hex topologies, SU(4) KAK synthesis, and Qiskit / OpenQASM 3 / QIR compiler passes.",
            ),
            difficulty="intermediate",
            estimated_minutes=60,
            prerequisites=["prog-qiskit2-primitives"],
            learning_objectives=[
                BiText(
                    es="Distinguir la cota general de Solovay-Kitaev O(log^c(1/ε)) del óptimo 1Q O(log(1/ε)) de Ross-Selinger (Gridsynth) y optimizar T-count y T-depth.",
                    en="Distinguish Solovay-Kitaev's general O(log^c(1/ε)) bound from Ross-Selinger (Gridsynth) O(log(1/ε)) 1Q optimality while minimizing T-count and T-depth.",
                ),
                BiText(
                    es="Analizar la representación DAG de circuitos, el Teorema de Gottesman-Knill, el cálculo ZX y las representaciones intermedias OpenQASM 3 y LLVM QIR.",
                    en="Analyze circuit DAG representations, the Gottesman-Knill Theorem, ZX-calculus rewrites, and OpenQASM 3 / LLVM QIR intermediate representations.",
                ),
                BiText(
                    es="Formular el algoritmo bidireccional SABRE y la descomposición de Cartan (KAK) en SU(4) para minimizar puertas nativas de dos qubits en topologías restringidas.",
                    en="Formulate bidirectional SABRE routing and SU(4) Cartan KAK decomposition to minimize native two-qubit gate counts on constrained coupling graphs.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Síntesis Discreta Clifford+T: Solovay-Kitaev, Ross-Selinger (Gridsynth) y Presupuestos de T-Count",
                        en="1. Discrete Clifford+T Gate Synthesis: Solovay-Kitaev, Ross-Selinger (Gridsynth) & T-Count Budgets",
                    ),
                    body=BiText(
                        es=(
                            "En procesadores cuánticos tolerantes a fallos, el **Teorema de Eastin-Knill** prohíbe que un código corrector de errores posea un conjunto universal de puertas transversales. Los códigos estándar implementan de forma transversal y económica las puertas del grupo de **Clifford** $\\mathcal{C}_n = \\langle H, S, \\text{CNOT} \\rangle$, mientras que la puerta no-Clifford $T = \\operatorname{diag}(1, e^{i\\pi/4})$ debe inyectarse mediante **destilación de estados mágicos** $|A\\rangle = T|+\\rangle$ (con fábricas 15-a-1 cuya huella espacio-temporal domina el costo del chip). En consecuencia, un compilador tolerante a fallos debe aproximar rotaciones continuas arbitrarias $R_z(\\theta) = e^{-i\\theta Z/2}$ o unitarias generales $U \\in SU(d)$ mediante secuencias finitas sobre el alfabeto discreto **Clifford+$T$** hasta una tolerancia de norma de operador $\\varepsilon = \\|U - V\\|_\\infty$ (o norma diamante).\n\n"
                            "Un argumento elemental de empaquetamiento de volúmenes ($\\varepsilon$-redes) en la variedad tridimensional $SU(2)$ muestra que existen $\\Omega(\\varepsilon^{-3})$ bolas disjuntas de radio $\\varepsilon$; dado que palabras de longitud $L$ sobre un alfabeto de $b$ generadores generan a lo sumo $b^L$ unitarias distintas, ninguna familia de síntesis puede bajar de la **cota inferior teórica de información** $L = \\Omega(\\log(1/\\varepsilon))$. Una búsqueda por fuerza bruta exigiría recorrer $O(\\varepsilon^{-3})$ secuencias, inviable para $\\varepsilon = 10^{-12}$.\n\n"
                            "El **Teorema de Solovay-Kitaev** resuelve esta explosión constructivamente para *cualquier* conjunto universal finito cerrado bajo inversos en $SU(d)$: partiendo de una $\\varepsilon_0$-red precalculada de base, construye recursivamente una aproximación de orden $k$ expresando la unitaria residual $\\Delta = U V_{k-1}^\\dagger \\approx I + i \\delta H$ como un **conmutador de grupo balanceado** $[V, W] = V W V^\\dagger W^\\dagger$. Gracias a la identidad de Baker-Campbell-Hausdorff en el álgebra de Lie $\\mathfrak{su}(d)$, errores de orden $\\sqrt{\\varepsilon_{k-1}}$ en $V$ y $W$ producen un error en el conmutador de orden $\\varepsilon_k = c\\,\\varepsilon_{k-1}^{3/2}$. Como cada nivel invoca cinco subrutinas recursivas ($V_{k-1}$ más los cuatro factores del conmutador), la longitud crece como $5^k$ mientras el error cae doblemente exponencialmente como $\\varepsilon_0^{(3/2)^k}$, resultando en una longitud polilogarítmica $O(\\log^c(1/\\varepsilon))$ con $c = \\ln 5 / \\ln(3/2) \\approx 3.97$ (reducida posteriormente a $c \\approx 1.44$ mediante conmutadores de orden superior).\n\n"
                            "Aunque universal, Solovay-Kitaev desperdicia órdenes de magnitud en rotaciones axiales de un qubit frente al óptimo absoluto. El algoritmo algebraico **Ross-Selinger (`gridsynth`)** aprovecha la estructura exacta de las matrices Clifford+$T$ en $SU(2)$: toda unitaria sintetizable exactamente sin ancillas pertenece al anillo ciclotómico $\\mathbb{Z}[\\omega, 1/\\sqrt{2}]$ donde $\\omega = e^{i\\pi/4}$. Dado un ángulo $\\theta$ y precisión $\\varepsilon$, `gridsynth` reduce el problema de aproximación matricial a resolver ecuaciones de norma en el anillo de enteros cuadráticos $\\mathbb{Z}[\\sqrt{2}]$ buscando puntos enteros dentro de una elipse delgada en $\\mathbb{R}^2$. De este modo alcanza el óptimo teórico **$T\\text{-count} \\approx 3\\log_2(1/\\varepsilon) + O(\\log\\log(1/\\varepsilon))$** (con promedio empírico $\\approx 3.07\\log_2(1/\\varepsilon)$) en tiempo clásico polilogarítmico. Para $\\varepsilon = 10^{-10}$, Solovay-Kitaev produce miles de puertas $T$ frente a apenas ~100 con `gridsynth`. Finalmente, sobre bloques multi-qubit `{CNOT, T}`, compiladores de **polinomios de fase** (como *T-par* o *TODD*) expresan capas de rotaciones $R_z$ mediante formas lineales $f(\\vec{x}) = \\sum_\\alpha a_\\alpha (\\vec{y}_\\alpha \\cdot \\vec{x}) \\bmod 8$ en $\\mathbb{F}_2^n$, fusionando términos con paridades equivalentes y aplicando partición de matroides para minimizar simultáneamente el *T-count* y el *T-depth*."
                        ),
                        en=(
                            "In fault-tolerant quantum processors, the **Eastin-Knill Theorem** forbids any quantum error-correcting code from supporting a universal set of transversal gates. Standard stabilizer codes execute the **Clifford group** $\\mathcal{C}_n = \\langle H, S, \\text{CNOT} \\rangle$ transversally at low cost, whereas the non-Clifford gate $T = \\operatorname{diag}(1, e^{i\\pi/4})$ requires **magic-state distillation** $|A\\rangle = T|+\\rangle$ (where 15-to-1 distillation factories dominate both physical qubit footprint and fault-tolerant cycle time). Consequently, a fault-tolerant compiler must approximate continuous rotations $R_z(\\theta) = e^{-i\\theta Z/2}$ or general multi-qubit unitaries $U \\in SU(d)$ using discrete **Clifford+$T$** gate sequences within a target operator-norm (or diamond-norm) precision $\\varepsilon = \\|U - V\\|_\\infty$.\n\n"
                            "An elementary $\\varepsilon$-net volume-packing argument on the 3-dimensional Lie group manifold $SU(2)$ shows there are $\\Omega(\\varepsilon^{-3})$ pairwise disjoint balls of radius $\\varepsilon$; because gate words of length $L$ over $b$ generators produce at most $b^L$ distinct unitaries, any discrete synthesis algorithm is bounded below by the **information-theoretic limit** $L = \\Omega(\\log(1/\\varepsilon))$. Naive brute-force enumeration over $O(\\varepsilon^{-3})$ candidate sequences is classically intractable at practical fault-tolerant precisions such as $\\varepsilon = 10^{-12}$.\n\n"
                            "The **Solovay-Kitaev Theorem** solves this constructively for *any* finite inverse-closed universal gate set in $SU(d)$: starting from a precomputed base $\\varepsilon_0$-net, it recursively refines approximations at level $k$ by factoring the residual error $\\Delta = U V_{k-1}^\\dagger \\approx I + i\\delta H$ into a **balanced group commutator** $[V, W] = V W V^\\dagger W^\\dagger$. By the Baker-Campbell-Hausdorff expansion in the Lie algebra $\\mathfrak{su}(d)$, approximating the factors $V$ and $W$ to accuracy $O(\\sqrt{\\varepsilon_{k-1}})$ cancels linear error terms and contracts the residual error superlinearly as $\\varepsilon_k = c\\,\\varepsilon_{k-1}^{3/2}$. Because each recursion level invokes five sub-approximations ($V_{k-1}$ plus the four commutator factors), circuit word length scales as $5^k$ while approximation error shrinks doubly exponentially as $\\varepsilon_0^{(3/2)^k}$, yielding polylogarithmic depth $O(\\log^c(1/\\varepsilon))$ with exponent $c = \\ln 5 / \\ln(3/2) \\approx 3.97$ (later tightened to $c \\approx 1.44$ via higher-order inverse-free constructions).\n\n"
                            "Despite its universality across $SU(d)$, Solovay-Kitaev incurs large constant overheads on single-qubit axial rotations. The number-theoretic **Ross-Selinger (`gridsynth`)** algorithm exploits exact algebraic characterization of ancilla-free Clifford+$T$ matrices in $SU(2)$: every exact unitary lives over the cyclotomic ring $\\mathbb{Z}[\\omega, 1/\\sqrt{2}]$ with eighth root of unity $\\omega = e^{i\\pi/4}$. Given target angle $\\theta$ and error tolerance $\\varepsilon$, `gridsynth` reduces unitary synthesis to solving norm equations in the quadratic integer ring $\\mathbb{Z}[\\sqrt{2}]$ via integer-point enumeration inside a narrow rotated ellipse in $\\mathbb{R}^2$. This achieves the information-theoretic optimum **$T\\text{-count} \\approx 3\\log_2(1/\\varepsilon) + O(\\log\\log(1/\\varepsilon))$** (empirically $\\approx 3.07\\log_2(1/\\varepsilon)$) in classical polylogarithmic runtime, shrinking $\\varepsilon = 10^{-10}$ decompositions from thousands of $T$ gates down to roughly $100$. Across multi-qubit `{CNOT, T}` subcircuits, **phase-polynomial optimizers** (*T-par*, *TODD*) represent $R_z$ layers as linear parity sums $f(\\vec{x}) = \\sum_\\alpha a_\\alpha (\\vec{y}_\\alpha \\cdot \\vec{x}) \\bmod 8$ over $\\mathbb{F}_2^n$, merging duplicate parity terms and using matroid partitioning to compress both *T-count* and *T-depth* simultaneously."
                        ),
                    ),
                    equations=[
                        r"\text{Solovay-Kitaev: } O\!\left(\log^c(1/\varepsilon)\right) \quad (c \approx 3.97 \to 1.44) \qquad \text{vs.} \qquad \text{Gridsynth (1Q): } N_T \approx 3\log_2(1/\varepsilon)",
                        r"[V, W] = V W V^\dagger W^\dagger = \exp\!\big([X, Y] + O(\|X\|^3 + \|Y\|^3)\big) \implies \varepsilon_k = c\,\varepsilon_{k-1}^{3/2}",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-sw-heavyhex",
                        prompt=BiText(
                            es="Comprueba antes de seguir: una cadena de 4 qubits lineales q0-q1-q2-q3 necesita aplicar CX(q0, q3). ¿Cuántas puertas SWAP como mínimo necesita insertar el compilador para acercar q0 a q3?",
                            en="Quick Check: on a 4-qubit line q0-q1-q2-q3, we want CX(q0, q3). How many SWAP gates minimum must the router insert to make q0 and q3 adjacent?",
                        ),
                        options=[
                            BiText(
                                es="0 SWAPs porque toda compuerta CX física actúa de forma nativa entre nodos no adyacentes del chip",
                                en="0 SWAPs because physical CX couplings operate natively between arbitrary non-adjacent chip nodes",
                            ),
                            BiText(
                                es="2 SWAPs mínimo (= 6 CNOTs extra para acercarlos)",
                                en="2 SWAPs minimum (= 6 extra CNOTs to bring adjacent)",
                            ),
                            BiText(
                                es="10 SWAPs obligatorios para estabilizar fases locales",
                                en="10 SWAPs needed to preserve relative frame phases",
                            ),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="La distancia de grafo entre q0 y q3 es 3 aristas, así que hacen falta d-1 = 2 SWAPs para poner un extremo junto al otro. Cada SWAP cuesta 3 CNOTs.",
                            en="Graph distance is 3 hops, requiring 3-1 = 2 SWAPs (3 CNOTs each) to bring operands onto an adjacent edge.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Teorema de Gottesman-Knill, Cálculo ZX, DAG de Conmutación y Stack IR (OpenQASM 3 / QIR)",
                        en="2. Gottesman-Knill Theorem, ZX-Calculus, Commutation DAGs & IR Stack (OpenQASM 3 / QIR)",
                    ),
                    body=BiText(
                        es=(
                            "Comprender qué parte de un circuito es clásicamente fácil y qué parte genera complejidad cuántica guía todo el diseño de un compilador. El **Teorema de Gottesman-Knill** establece que cualquier circuito iniciado en $|0\\rangle^{\\otimes n}$, compuesto exclusivamente por puertas del normalizador de Pauli (**grupo de Clifford** $\\langle H, S, \\text{CNOT} \\rangle$) y mediciones en la base $Z$ (incluso con control clásico adaptativo), puede simularse en **tiempo polinomial clásico** $O(n^2)$ por puerta y $O(n^3)$ (o $O(n^2)$ en simuladores modernos basados en cuadros simplécticos como **Stim**). La razón algebraica es que cada estado estabilizador queda completamente especificado por $n$ generadores conmutativos en el espacio vectorial binario $\\mathbb{F}_2^{2n+1}$ (*tableau* $X|Z|r$), y conjugar un generador por $H$, $S$ o $\\text{CNOT}$ actualiza filas y columnas linealmente sobre $\\mathbb{F}_2$.\n\n"
                            "Al introducir $N_T$ puertas no-Clifford $T$, cada puerta $T$ se descompone como combinación lineal de dos operadores de Clifford $T = \\frac{1+e^{i\\pi/4}}{2}I + \\frac{1-e^{i\\pi/4}}{2}Z$ (o equivalentemente vía inyección de $|A\\rangle$), ramificando el estado en suma de términos estabilizadores cuyo costo escala exponencialmente en $N_T$ como $O(2^{\\alpha N_T})$ (con $\\alpha \\approx 0.396$ usando *stabilizer rank* de Bravyi-Gosset). Esto explica un doble principio de ingeniería: los compiladores de QEC pueden verificar códigos de miles de qubits en milisegundos con Stim, mientras los compiladores algorítmicos deben comprimir al máximo $N_T$.\n\n"
                            "Para optimizar circuitos antes de bajarlos al hardware, los transpiladores representan el circuito no como una lista plana, sino como un **Grafo Acíclico Dirigido (DAG)** de dependencias donde cada nodo es una operación y las aristas dirigidas siguen el orden temporal sobre cables cuánticos y clásicos. Recorrer el DAG en orden topológico permite ejecutar pases de **cancelación por mirilla (*peephole*)** ($H^2 = I$, $R_z(\\alpha)R_z(\\beta) = R_z(\\alpha+\\beta)$) y **análisis de conmutación**: por ejemplo, $Z\\otimes I$ conmuta con $\\text{CNOT}_{0,1}$ y $I\\otimes X$ también, permitiendo deslizar rotaciones $R_z$ a través de controles de CNOT hasta fusionarse y desaparecer. Más allá del DAG estándar, el **cálculo ZX** (implementado en `PyZX`) representa cualquier circuito como un grafo tensorial no dirigido de *arañas* verdes ($Z$) y rojas ($X$) conectadas por cables y aristas de Hadamard. Mediante reglas locales exactas (*fusión de arañas*, *cambio de color*, *bialgebra* y *complementación local*), el cálculo ZX descubre cancelaciones no locales invisibles a plantillas locales, extrayendo circuitos con menor *T-count* y menor densidad de puertas de dos qubits.\n\n"
                            "En el ecosistema industrial, esta optimización se organiza en tuberías multi-etapa como el `PassManager` de Qiskit 2.x (`init -> layout -> routing -> translation -> optimization -> scheduling`), guiadas por un objeto `Target` con calibraciones de error, duraciones y topología. Para interoperar entre lenguajes de alto nivel, simuladores HPC y distintas QPUs, la industria converge en dos representaciones intermedias complementarias: **OpenQASM 3** (lenguaje imperativo con tipos clásicos `bit`, `int[32]`, `float[64]`, flujo de control en tiempo real `if/else`, `for`/`while` y directivas de temporización física `delay`, `box`, `stretch`) y **QIR (*Quantum Intermediate Representation*)**, un perfil basado en **LLVM** que modela qubits como punteros opacos `%Qubit*` en forma SSA (*Static Single Assignment*), heredando décadas de optimizaciones clásicas (eliminación de código muerto, desenrollado de bucles, propagación de constantes) antes de emitir instrucciones nativas para circuitos superconductores, iones atrapados o átomos neutros."
                        ),
                        en=(
                            "Understanding where classical simulability ends and genuine quantum hardness begins drives modern compiler architecture. The **Gottesman-Knill Theorem** proves that any quantum circuit initialized in $|0\\rangle^{\\otimes n}$, built solely from Pauli-normalizer gates (**Clifford group** $\\langle H, S, \\text{CNOT} \\rangle$) and $Z$-basis projective measurements (even with adaptive classical feed-forward control), is efficiently simulable classically in $O(n^2)$ time per gate using a binary symplectic **stabilizer tableau** ($X|Z|r$) over $\\mathbb{F}_2^{2n+1}$ (the algebraic engine powering **Stim**). Conjugating stabilizer generators by $H$, $S$, or $\\text{CNOT}$ reduces strictly to sparse linear row and column updates over $\\mathbb{F}_2$.\n\n"
                            "Once $N_T$ non-Clifford $T$ gates enter the circuit, each $T = \\frac{1+e^{i\\pi/4}}{2}I + \\frac{1-e^{i\\pi/4}}{2}Z$ (or magic-state $|A\\rangle$ injection) branches the stabilizer state into a superposition of stabilizer terms whose exact classical simulation cost scales exponentially in $N_T$ as $O(2^{\\alpha N_T})$ (with $\\alpha \\approx 0.396$ via Bravyi-Gosset stabilizer rank decomposition). This creates a sharp dual engineering principle: fault-tolerant QEC decoders and stabilizer checks scale effortlessly to thousands of qubits in Stim, while application compilers aggressively minimize $N_T$ to shrink magic-state distillation factories.\n\n"
                            "Internally, production compilers manipulate circuits not as flat gate lists, but as a **Directed Acyclic Graph (DAG)** whose vertices represent gate or measurement operations and whose directed edges enforce qubit and classical-bit dataflow dependencies. Topological traversal enables **peephole cancellation** ($H^2 = I$, $R_z(\\alpha)R_z(\\beta) = R_z(\\alpha+\\beta)$) and **algebraic commutation analysis**: since $Z \\otimes I$ and $I \\otimes X$ commute with $\\text{CNOT}_{0,1}$, compilers slide diagonal $R_z$ rotations past CNOT controls until distant rotations collide and merge. Going beyond standard gate-list DAGs, **ZX-calculus** (implemented in `PyZX`) rewrites circuits into undirected tensor graphs of green ($Z$) and red ($X$) spiders linked by wires and Hadamard edges. Exact local rewrites (spider fusion, color change, bialgebra, and local complementation) expose non-local *phase-gadget* cancellations invisible to fixed peephole templates, cutting both $T$-count and two-qubit entangling depth.\n\n"
                            "Industrial stacks organize these transformations as staged pipelines, such as Qiskit 2.x's `PassManager` (`init -> layout -> routing -> translation -> optimization -> scheduling`), parameterized by a hardware `Target` encoding native basis gates, pulse durations, and calibrated error rates. To bridge high-level frontends, classical co-processors, and heterogeneous QPUs, modern toolchains standardize on two complementary IR layers: **OpenQASM 3**, an imperative hardware-aware IR with typed classical variables (`bit`, `int[32]`, `float[64]`), real-time FPGA control flow (`if/else`, `for`/`while`), and physical timing primitives (`delay`, `box`, `stretch`); and **QIR (Quantum Intermediate Representation)**, an **LLVM-based** SSA (*Static Single Assignment*) profile modeling qubits as opaque `%Qubit*` pointers so mature LLVM passes (dead-code elimination, loop unrolling, constant propagation) optimize hybrid classical-quantum programs prior to emitting native instructions for superconducting, trapped-ion, or neutral-atom targets."
                        ),
                    ),
                    equations=[
                        r"C \in \mathcal{C}_n \implies C P C^\dagger \in \pm \mathcal{P}_n \quad (\text{Tableau } \mathbb{F}_2^{2n+1}), \qquad T = \frac{1+e^{i\pi/4}}{2}I + \frac{1-e^{i\pi/4}}{2}Z",
                        r"[R_z(\theta)\otimes I,\; \text{CX}_{0,1}] = 0, \qquad [I\otimes R_x(\phi),\; \text{CX}_{0,1}] = 0",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Contracción por Conmutador de Solovay-Kitaev frente al Límite de Gridsynth",
                            en="Formal Derivation · Solovay-Kitaev Commutator Contraction vs. Gridsynth Lower Bound",
                        ),
                        summary=BiText(
                            es="Por qué el conmutador balanceado contrae el error superlinealmente produciendo O(log^c(1/ε)) puertas, y por qué la síntesis ciclotómica alcanza la cota inferior O(log(1/ε)).",
                            en="Why balanced group commutators contract error superlinearly to O(log^c(1/ε)) gate count, and why cyclotomic synthesis saturates the O(log(1/ε)) lower bound.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="Paso 1 · Cota volumétrica de ε-redes en SU(2)",
                                    en="Step 1 · Volumetric ε-net lower bound in SU(2)",
                                ),
                                explanation=BiText(
                                    es="SU(2) tiene dimensión real 3 (isomorfo a S³), por lo que cubrirlo con bolas de norma de operador de radio ε requiere al menos N_balls = Ω(ε⁻³) centros. Con un alfabeto de b generadores y longitud L, existen a lo sumo b^L secuencias distintas, imponiendo L >= 3 log_b(1/ε) = Ω(log(1/ε)).",
                                    en="SU(2) has real dimension 3 (isomorphic to S³), so covering it with ε-radius operator-norm balls requires N_balls = Ω(ε⁻³) distinct unitaries. Words of length L over b generators give at most b^L circuits, forcing L >= 3 log_b(1/ε) = Ω(log(1/ε)).",
                                ),
                                equation=r"b^L \ge \Omega(\varepsilon^{-3}) \implies L_{\min}(\varepsilon) = \Omega\!\big(\log(1/\varepsilon)\big)",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 2 · Contracción ε_k = c ε_{k-1}^{3/2} por conmutador de grupo",
                                    en="Step 2 · Group commutator contraction ε_k = c ε_{k-1}^{3/2}",
                                ),
                                explanation=BiText(
                                    es="Sea Δ = U V_{k-1}† ≈ exp(i A) con ||A|| = ε_{k-1}. Factorizando A = [X, Y] en su(2) con ||X||, ||Y|| = O(ε_{k-1}^{1/2}) y aproximando exp(iX), exp(iY) a error ε_{k-1} en el nivel anterior, los términos de orden O(ε_{k-1}) se cancelan en el conmutador [V, W] = V W V† W†, dejando error residual ε_k = c ε_{k-1}^{3/2}.",
                                    en="Write the residual Δ = U V_{k-1}† ≈ exp(i A) with ||A|| = ε_{k-1}. Factoring A = [X, Y] in su(2) with ||X||, ||Y|| = O(ε_{k-1}^{1/2}) and approximating exp(iX), exp(iY) to ε_{k-1} cancels first-order deviations in [V, W] = V W V† W†, leaving residual error ε_k = c ε_{k-1}^{3/2}.",
                                ),
                                equation=r"\varepsilon_k = c\,\varepsilon_{k-1}^{3/2} \implies \varepsilon_k \sim \varepsilon_0^{(3/2)^k}, \qquad L_k = 5 L_{k-1} = 5^k L_0",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 3 · Exponente de Solovay-Kitaev vs. anillo ciclotómico Z[ω]",
                                    en="Step 3 · Solovay-Kitaev exponent vs. cyclotomic ring Z[ω]",
                                ),
                                explanation=BiText(
                                    es="Despejando k ≈ log_{3/2}(log(1/ε)) en L_k = 5^k L_0 resulta L(ε) = O(log^{ln 5 / ln(3/2)}(1/ε)) ≈ O(log^{3.97}(1/ε)). En cambio, para R_z(θ), Ross-Selinger resuelve |u|² + |t|² = 2^m en Z[ω] saturando la cota lineal N_T ≈ 3 log_2(1/ε).",
                                    en="Substituting k ≈ log_{3/2}(log(1/ε)) into L_k = 5^k L_0 yields L(ε) = O(log^{ln 5 / ln(3/2)}(1/ε)) ≈ O(log^{3.97}(1/ε)). Conversely, for R_z(θ), Ross-Selinger solves |u|² + |t|² = 2^m over Z[ω], saturating the linear bound N_T ≈ 3 log_2(1/ε).",
                                ),
                                equation=r"L_{\text{SK}}(\varepsilon) = O\!\left(\log^{\frac{\ln 5}{\ln(3/2)}}(1/\varepsilon)\right), \qquad N_T^{\text{Gridsynth}}(\varepsilon) \approx 3\log_2(1/\varepsilon)",
                            ),
                        ],
                        takeaway=BiText(
                            es="La recursión de conmutadores demuestra universalidad polilogarítmica para cualquier SU(d), pero en compiladores de producción las rotaciones Z de 1 qubit usan síntesis ciclotómica exacta para ahorrar órdenes de magnitud en fábricas de estados mágicos.",
                            en="Commutator recursion proves polylogarithmic universality for arbitrary SU(d), whereas production compilers use exact cyclotomic synthesis for 1Q Z-rotations to save orders of magnitude in magic-state distillation overhead.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Mapeo Inicial, Routing Topológico SABRE sobre Heavy-Hex y Rejillas 2D",
                        en="3. Initial Layout, SABRE Bidirectional Routing on Heavy-Hex & 2D Grids",
                    ),
                    body=BiText(
                        es=(
                            "Una vez optimizado el circuito lógico, el compilador debe resolver la brecha entre la conectividad ideal todos-con-todos del algoritmo y el **grafo de acoplamiento físico** $G = (V, E)$ del procesador. En arquitecturas superconductoras, la conectividad es necesariamente dispersa para mitigar diafonía (*crosstalk*) y colisiones de frecuencia entre uniones Josephson: por ejemplo, las rejillas 2D tipo Sycamore (`sycamore_grid_9q`, grado máximo 4) o la topología **heavy-hex** de IBM Heron (`heron_heavy_hex_12q`, grado máximo 3 con nodos puente entre hexágonos). Encontrar una asignación inicial $\\pi: Q_{\\text{log}} \\to V$ libre de `SWAP`s equivale al problema de **isomorfismo de subgrafos** (NP-completo), y minimizar los `SWAP`s dinámicos cuando ningún embedding estático existe equivale al problema NP-difícil de *token swapping*.\n\n"
                            "En Qiskit 2.x y compiladores modernos, el estándar industrial de routing es **SABRE** (*SWAP-based Bidirectional Heuristic Search*). En cada iteración durante el recorrido del DAG, SABRE mantiene una **capa frontal** $F$ de puertas de dos qubits cuyas dependencias previas ya se ejecutaron, junto con un **conjunto extendido de anticipación (*lookahead*)** $E$ de puertas futuras a profundidad acotada. Usando la matriz precalculada de distancias mínimas $D[u][v]$ sobre el grafo $G$, para cada posible `SWAP` candidato $(u, v) \\in E_{\\text{edges}}$ incidente en algún qubit activo de $F$, el algoritmo evalúa la función heurística normalizada:\n"
                            "$$H_{\\text{SABRE}}(\\pi') = \\frac{1}{|F|} \\sum_{(q_i, q_j) \\in F} D[\\pi'(q_i)][\\pi'(q_j)] + W \\cdot \\frac{1}{|E|} \\sum_{(q_i, q_j) \\in E} D[\\pi'(q_i)][\\pi'(q_j)] + \\text{decay}$$\n"
                            "donde $W \\in [0.1, 0.5]$ pondera el horizonte futuro para evitar movimientos miopes que rompan interacciones inmediatas siguientes, y un factor de decaimiento temporal penaliza intercambiar repetidamente el mismo par de qubits físicos (*thrashing*). Como cada `SWAP` cuesta **3 CNOTs** (o 3 `CZ` + rotaciones 1Q de Hadamard/SX), reducir un solo `SWAP` evita tres fuentes de error de dos qubits.\n\n"
                            "Igualmente decisivo es el **mapeo inicial bidireccional** (`SabreLayout`). Partiendo de un layout aleatorio $\\pi_0$, SABRE enruta el circuito hacia adelante obteniendo una permutación final $\\pi_f$; a continuación invierte el circuito $C \\mapsto C^\\dagger$ y ejecuta el mismo enrutamiento hacia atrás comenzando desde $\\pi_f$, usando la permutación resultante como nuevo layout inicial mejorado en otra pasada hacia adelante. Repetir este ciclo adelante-atrás-adelante en múltiples ensayos paralelos descubre layouts conscientes de la topología, como situar el nodo central de una estrella `CX(0, t)` en un vértice de grado 3 de `heron_heavy_hex_12q` o en el centro de una cadena lineal. Finalmente, pases conscientes de ruido como `VF2PostLayout` reubican el subgrafo ya enrutado sobre los pares físicos con menor tasa de error calibrada $-\\ln(1 - \\varepsilon_{ij})$.\n\n"
                            "En el ejemplo de abajo comparamos un circuito estrella de 5 qubits compilado sobre una línea `0-1-2-3-4` con `optimization_level=0` (layout trivial en el extremo `0`) frente a `optimization_level=3` (`SabreLayout` + `SabreSwap` + cancelación KAK). Verás cómo `level=3` reubica el nodo central reduciendo drásticamente el conteo de `cx` y la profundidad."
                        ),
                        en=(
                            "After logical optimization, the compiler must bridge the gap between idealized all-to-all circuit connectivity and the processor's sparse **physical coupling graph** $G = (V, E)$. Superconducting chips restrict qubit degree to suppress frequency crowding and residual $ZZ$ crosstalk across Josephson junctions: examples include 2D square grids (`sycamore_grid_9q`, maximum degree 4) and IBM Heron's **heavy-hex** lattice (`heron_heavy_hex_12q`, maximum degree 3 with bridge qubits connecting hexagonal vertices). Finding a zero-`SWAP` static initial assignment $\\pi: Q_{\\text{log}} \\to V$ reduces to **subgraph isomorphism** (NP-complete), and inserting minimal dynamic `SWAP`s across time layers when no static embedding exists maps to NP-hard *token swapping*.\n\n"
                            "Production transpilers such as Qiskit 2.x rely on **SABRE** (*SWAP-based Bidirectional Heuristic Search*). Traversing the circuit DAG, SABRE maintains a **front layer** $F$ of ready two-qubit gates whose predecessors have already executed, alongside a bounded-depth **extended lookahead set** $E$ of upcoming two-qubit gates. Using precomputed all-pairs shortest-path distances $D[u][v]$ on $G$, every candidate `SWAP` touching an active qubit in $F$ is scored by the normalized heuristic objective:\n"
                            "$$H_{\\text{SABRE}}(\\pi') = \\frac{1}{|F|} \\sum_{(q_i, q_j) \\in F} D[\\pi'(q_i)][\\pi'(q_j)] + W \\cdot \\frac{1}{|E|} \\sum_{(q_i, q_j) \\in E} D[\\pi'(q_i)][\\pi'(q_j)] + \\text{decay}$$\n"
                            "Here $W \\in [0.1, 0.5]$ weights downstream interactions to avoid myopic moves that break the very next layer, while a temporal decay penalty discourages oscillating back and forth across the same physical edge (*thrashing*). Because each routed `SWAP` decomposes into **3 native CNOTs** (or 3 `CZ` gates dressed with single-qubit Hadamard/SX rotations), eliminating even one unnecessary `SWAP` directly avoids three noisy two-qubit gates.\n\n"
                            "Equally impactful is **bidirectional initial layout discovery** (`SabreLayout`). Starting from a random seed layout $\\pi_0$, SABRE routes circuit $C$ forward to obtain final permutation $\\pi_f$, reverses the circuit $C \\mapsto C^\\dagger$ and runs the same routing backward from $\\pi_f$, and feeds the resulting layout into a fresh forward pass. Repeating this forward-backward-forward cycle across multiple parallel trials quickly discovers topology-matched embeddings, such as placing the hub of a 5-qubit star onto a degree-3 node in `heron_heavy_hex_12q` or the midpoint of a linear chain. Noise-aware passes such as `VF2PostLayout` then relocate the routed subgraph onto physical links with minimal calibrated infidelity $-\\ln(1 - \\varepsilon_{ij})$.\n\n"
                            "In the code example below, we compare a 5-qubit star circuit compiled onto a linear chain `0-1-2-3-4` at `optimization_level=0` (naive endpoint placement at `0`) versus `optimization_level=3` (`SabreLayout` + `SabreSwap` + KAK peephole cancellation), observing how `level=3` relocates the hub and sharply cuts both `cx` count and circuit depth."
                        ),
                    ),
                    equations=[
                        r"\text{CX}_{\text{físicos}} = \text{CX}_{\text{lógicos}} + 3 \cdot N_{\text{SWAP}} - \text{cancelaciones}",
                        r"H_{\text{SABRE}}(\pi') = \frac{1}{|F|}\sum_{(i,j)\in F} D[\pi'(i)][\pi'(j)] + W \cdot \frac{1}{|E|}\sum_{(i,j)\in E} D[\pi'(i)][\pi'(j)] + \text{decay}",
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
                        "cx0 = t0.count_ops().get('cx', 0)\n"
                        "cx3 = t3.count_ops().get('cx', 0)\n"
                        "print(f'Level 0 cx count: {cx0}, depth: {t0.depth()}')\n"
                        "print(f'Level 3 cx count: {cx3}, depth: {t3.depth()}')\n"
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Routing SABRE en Heavy-Hex (Heron 12Q) y Equivalencia SWAP = 3 CNOTs",
                            en="Worked Example · SABRE Routing on Heavy-Hex (Heron 12Q) & SWAP = 3 CNOTs Equivalence",
                        ),
                        problem=BiText(
                            es="Compila un circuito estrella de 5 qubits (`h(0)`, `cx(0,1..4)`) sobre la topología física `heron_heavy_hex_12q` con puertas nativas `['rz', 'sx', 'x', 'cz']` comparando `optimization_level=0` frente a `optimization_level=3`, y verifica matricialmente que un `SWAP` equivale exactamente a 3 `CNOT` alternadas.",
                            en="Compile a 5-qubit star circuit (`h(0)`, `cx(0,1..4)`) onto the physical `heron_heavy_hex_12q` topology with native basis `['rz', 'sx', 'x', 'cz']` comparing `optimization_level=0` vs. `optimization_level=3`, and verify unitarily that `SWAP` equals 3 alternating `CNOT`s.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="Paso 1 · Construir la estrella abstracta y cargar el perfil Heron Heavy-Hex",
                                    en="Step 1 · Build the abstract star circuit and load Heron Heavy-Hex profile",
                                ),
                                explanation=BiText(
                                    es="El nodo lógico q0 tiene grado de interacción 4 mientras ningún vértice de `heron_heavy_hex_12q` supera grado 3, por lo que al menos un SWAP es topológicamente inevitable incluso con layout óptimo.",
                                    en="Logical qubit q0 has interaction degree 4 whereas `heron_heavy_hex_12q` nodes have max degree 3, making at least one routed SWAP topologically unavoidable even under optimal layout.",
                                ),
                                equation=r"\deg_{\text{log}}(q_0) = 4 > \Delta(G_{\text{heavy-hex}}) = 3 \implies N_{\text{SWAP}} \ge 1",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 2 · Comparar mapeo trivial (Opt-0) frente a SabreLayout + SabreSwap (Opt-3)",
                                    en="Step 2 · Compare trivial layout (Opt-0) vs. SabreLayout + SabreSwap (Opt-3)",
                                ),
                                explanation=BiText(
                                    es="`optimization_level=0` ancla q0 en el vértice de grado 2 (`0`), disparando las cadenas de SWAP hasta `q4`; `optimization_level=3` reubica q0 en un nodo central de grado 3, recortando las puertas `cz` físicas y la profundidad total.",
                                    en="`optimization_level=0` pins q0 on degree-2 vertex `0`, triggering long SWAP chains to reach `q4`; `optimization_level=3` moves q0 onto a degree-3 hub, slashing physical `cz` count and circuit depth.",
                                ),
                                equation=r"N_{\text{CZ}}(\text{Opt-3}) < N_{\text{CZ}}(\text{Opt-0}), \qquad \text{depth}(\text{Opt-3}) < \text{depth}(\text{Opt-0})",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 3 · Verificar la identidad unitaria exacta SWAP = CNOT_{01}·CNOT_{10}·CNOT_{01}",
                                    en="Step 3 · Verify exact unitary equivalence SWAP = CNOT_{01}·CNOT_{10}·CNOT_{01}",
                                ),
                                explanation=BiText(
                                    es="Comprobamos con `Operator.equiv` que la descomposición de 3 CNOT alternadas coincide exactamente con la puerta SWAP en SU(4) hasta fase global, confirmando por qué cada SWAP añade 3 puertas nativas de 2 qubits.",
                                    en="Using `Operator.equiv`, we confirm that the 3-alternating-CNOT sequence matches `SWAP` in SU(4) up to global phase, proving why every routed SWAP costs 3 native two-qubit gates.",
                                ),
                                equation=r"\text{SWAP}(0,1) = \text{CX}_{0,1}\,\text{CX}_{1,0}\,\text{CX}_{0,1}",
                            ),
                        ],
                        result=BiText(
                            es="SABRE Opt-3 reduce significativamente el conteo de `cz` y la profundidad sobre Heavy-Hex respecto a Opt-0, mientras la equivalencia unitaria de 3 CNOTs por SWAP se verifica exactamente.",
                            en="SABRE Opt-3 sharply cuts `cz` gate count and depth on Heavy-Hex compared to Opt-0, while the 3-CNOT SWAP identity holds identically.",
                        ),
                        verification_code=(
                            "from qiskit import QuantumCircuit, transpile\n"
                            "from qiskit.quantum_info import Operator\n"
                            "from quanta_hw import build_qpu_coupling_map, get_qpu_profile\n\n"
                            "prof = get_qpu_profile('heron_heavy_hex_12q')\n"
                            "cmap = build_qpu_coupling_map('heron_heavy_hex_12q')\n\n"
                            "qc_star = QuantumCircuit(5)\n"
                            "qc_star.h(0)\n"
                            "for target in [1, 2, 3, 4]:\n"
                            "    qc_star.cx(0, target)\n\n"
                            "t0 = transpile(\n"
                            "    qc_star,\n"
                            "    coupling_map=cmap,\n"
                            "    basis_gates=prof['basis_gates'],\n"
                            "    optimization_level=0,\n"
                            "    seed_transpiler=42,\n"
                            ")\n"
                            "t3 = transpile(\n"
                            "    qc_star,\n"
                            "    coupling_map=cmap,\n"
                            "    basis_gates=prof['basis_gates'],\n"
                            "    optimization_level=3,\n"
                            "    seed_transpiler=42,\n"
                            ")\n"
                            "cz0 = t0.count_ops().get('cz', 0)\n"
                            "cz3 = t3.count_ops().get('cz', 0)\n"
                            "assert cz3 < cz0, f'Expected Opt-3 cz={cz3} < Opt-0 cz={cz0}'\n\n"
                            "qc_swap = QuantumCircuit(2)\n"
                            "qc_swap.swap(0, 1)\n"
                            "qc_3cx = QuantumCircuit(2)\n"
                            "qc_3cx.cx(0, 1)\n"
                            "qc_3cx.cx(1, 0)\n"
                            "qc_3cx.cx(0, 1)\n"
                            "assert Operator(qc_swap).equiv(Operator(qc_3cx)), 'SWAP != 3 CNOTs'\n\n"
                            "print(f'Opt-0 cz={cz0}, depth={t0.depth()} | Opt-3 cz={cz3}, depth={t3.depth()}')\n"
                            "print(f'Final layout indices: {t3.layout.final_index_layout()[:5]}')\n"
                            "print('SWAP_KAK_AND_HERON_ROUTING_OK')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Descomposición de Cartan (KAK) en SU(4), Inversión de CNOT, Virtual-Z y Trampas del Compilador",
                        en="4. KAK Cartan Decomposition in SU(4), CNOT Reversal, Virtual-Z & Compiler Traps",
                    ),
                    body=BiText(
                        es=(
                            "Incluso cuando dos qubits son adyacentes, un algoritmo puede contener bloques consecutivos arbitrarios entre ese par (por ejemplo `CZ`, rotaciones `RZZ`, `CRy` o puertas `SWAP`). En lugar de sintetizar cada puerta por separado, el pase `ConsolidateBlocks` de un compilador moderno multiplica toda la submatriz $4\\times 4$ acumulada $U \\in SU(4)$ y le aplica la **descomposición de Cartan (KAK)** sobre el álgebra de Lie $\\mathfrak{su}(4)$:\n"
                            "$$U = (k_1 \\otimes k_2) \\, \\exp\\!\\big(i(c_x X\\otimes X + c_y Y\\otimes Y + c_z Z\\otimes Z)\\big) \\, (k_3 \\otimes k_4)$$\n"
                            "donde $k_1, k_2, k_3, k_4 \\in SU(2)$ son rotaciones locales de un qubit y la terna canónica $(c_x, c_y, c_z)$ vive en el tetraedro de la **cámara de Weyl** $\\frac{\\pi}{4} \\ge c_x \\ge c_y \\ge |c_z| \\ge 0$. Esta parametrización geométrica demuestra un resultado extraordinario: **cualquier unitaria arbitraria de dos qubits en $SU(4)$ se sintetiza con a lo sumo 3 puertas CNOT** (o 3 `CZ` / `ECR`). Más concretamente: si $c_y = c_z = 0$ basta **1 CNOT** (como `CX` o `CZ`); si $c_z = 0$ bastan **2 CNOTs** (como `CRy` o `iSWAP`); y solo un bloque genérico con las tres coordenadas no nulas, incluida `SWAP` en $(c_x, c_y, c_z) = (\\frac{\\pi}{4}, \\frac{\\pi}{4}, \\frac{\\pi}{4})$, requiere **3 CNOTs**.\n\n"
                            "Al traducir un circuito KAK al conjunto nativo del hardware (como `['rz', 'sx', 'x', 'cz']` en Heron), conviene recordar las **puertas virtuales $Z$ (*Virtual-Z*)**: en chips superconductores e iones atrapados, `rz(theta)` no envía ningún pulso de microondas ni láser, sino que desplaza numéricamente la fase de referencia del reloj FPGA para todos los pulsos `sx`/`x` posteriores sobre ese qubit. Por tanto `rz` tiene **duración cero y error físico nulo** frente a las rotaciones activas `sx` ($X_{\\pi/2}$) y a las puertas de dos qubits `cz`/`cx`.\n\n"
                            "**Cuatro trampas frecuentes en compiladores de producción:**\n"
                            "1. **Direccionalidad de puertas 2Q**: en enlaces asimétricos de resonancia cruzada donde solo existe `CX(b, a)`, invertir la dirección mediante $(H\\otimes H)\\text{CX}(b, a)(H\\otimes H) = \\text{CX}(a, b)$ evita errores de calibración con apenas 4 Hadamards locales (o `CZ` simétricas combinadas con `H` en el objetivo).\n"
                            "2. **No determinismo de SABRE**: como `SabreLayout` y `SabreSwap` rompen empates aleatoriamente, omitir `seed_transpiler` produce profundidades y conteos de puertas distintos entre ejecuciones.\n"
                            "3. **Olvidar `apply_layout` en observables**: tras `SabreLayout` y `SabreSwap`, los qubits lógicos quedan permutados sobre los $n_{\\text{phys}}$ cables del chip; pasar un `SparsePauliOp` abstracto directamente a `EstimatorV2` sin `H.apply_layout(isa_qc.layout)` mide los qubits físicos equivocados.\n"
                            "4. **Desalineación de fidelidad 1Q vs. 2Q**: minimizar el número de CNOTs forzando ángulos 1Q patológicos puede ser contraproducente si se rompe la fidelidad con `approximation_degree < 1.0` sin acotar el error espectral acumulado."
                        ),
                        en=(
                            "Even when two qubits are physically adjacent, algorithms frequently apply consecutive two-qubit operations along the same edge (`CZ`, `RZZ`, `CRy`, or `SWAP`). Instead of lowering each gate separately, modern passes such as `ConsolidateBlocks` fuse the entire two-qubit subcircuit into a single $4 \\times 4$ unitary matrix $U \\in SU(4)$ and apply **Cartan's KAK decomposition** on the Lie algebra $\\mathfrak{su}(4)$:\n"
                            "$$U = (k_1 \\otimes k_2) \\, \\exp\\!\\big(i(c_x X\\otimes X + c_y Y\\otimes Y + c_z Z\\otimes Z)\\big) \\, (k_3 \\otimes k_4)$$\n"
                            "where $k_1, k_2, k_3, k_4 \\in SU(2)$ are single-qubit rotations and the canonical interaction vector $(c_x, c_y, c_z)$ lies inside the **Weyl chamber** tetrahedron $\\frac{\\pi}{4} \\ge c_x \\ge c_y \\ge |c_z| \\ge 0$. This Lie-theoretic factorization proves a sharp universality theorem: **every arbitrary two-qubit unitary in $SU(4)$ requires at most 3 CNOT gates** (or 3 native `CZ`/`ECR` gates). Specifically, $c_y = c_z = 0$ takes **1 CNOT** (`CX`, `CZ`); $c_z = 0$ takes **2 CNOTs** (`CRy`, `iSWAP`); and generic $SU(4)$ gates, including `SWAP` at $(\\frac{\\pi}{4}, \\frac{\\pi}{4}, \\frac{\\pi}{4})$, saturate the **3-CNOT** upper bound.\n\n"
                            "When translating KAK blocks into native hardware instructions (`['rz', 'sx', 'x', 'cz']`), **Virtual-Z gates** reshape compiler cost models: in superconducting transmons and trapped-ion architectures, `rz(theta)` requires no microwave or laser pulse at all. Instead, the classical FPGA control electronics update the local-oscillator phase frame in software for all subsequent pulses on that qubit, giving `rz` **zero physical duration and zero gate error** compared to active microwave `sx` ($X_{\\pi/2}$) and entangling `cz`/`cx` pulses.\n\n"
                            "**Four recurring compiler traps in production quantum workflows:**\n"
                            "1. **Directional 2Q coupling**: on asymmetric cross-resonance couplers supporting only `CX(b, a)`, reversing direction via $(H \\otimes H)\\text{CX}(b, a)(H \\otimes H) = \\text{CX}(a, b)$ avoids extra SWAP routing using purely four local Hadamard rotations (or symmetric `CZ` gates dressed with target Hadamards).\n"
                            "2. **Stochastic SABRE reproducibility**: because `SabreLayout` and `SabreSwap` break ties pseudo-randomly across routing trials, omitting `seed_transpiler` causes silent run-to-run variance in compiled circuit depth and two-qubit gate counts across benchmarks.\n"
                            "3. **Missing `apply_layout` on observables**: after initial mapping and SABRE routing permute logical wires onto the $n_{\\text{phys}}$ chip indices, passing an abstract `SparsePauliOp` directly to `EstimatorV2` without calling `H.apply_layout(isa_qc.layout)` measures the wrong physical qubits.\n"
                            "4. **Unbounded approximate synthesis**: setting aggressive `approximation_degree < 1.0` in KAK synthesis drops weak entanglers below nominal hardware error thresholds, which can introduce silent coherent bias unless total accumulated spectral-norm error is budgeted explicitly across the entire circuit."
                        ),
                    ),
                    equations=[
                        r"U \in SU(4) \implies U = (k_1 \otimes k_2) \exp\!\big(i(c_x XX + c_y YY + c_z ZZ)\big) (k_3 \otimes k_4), \quad \frac{\pi}{4} \ge c_x \ge c_y \ge |c_z| \ge 0",
                        r"(H \otimes H)\,\text{CX}(b, a)\,(H \otimes H) = \text{CX}(a, b)",
                    ],
                    callout=BiText(
                        es="En un chip con base ['rz', 'sx', 'x', 'cz'], el costo real de compilación está dominado por las puertas `cz` (~0.15-0.5% error) y en menor medida por `sx`/`x` (~0.02% error), mientras `rz` es un desplazamiento de fase virtual en FPGA con duración y error físicos nulos.",
                        en="On a ['rz', 'sx', 'x', 'cz'] target, physical infidelity is dominated by `cz` entanglers (~0.15-0.5% error) and secondarily `sx`/`x` pulses (~0.02%), whereas `rz` is a zero-duration, zero-error virtual FPGA frame update.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-kak-3cnots",
                        prompt=BiText(
                            es="Por la descomposición Cartan/KAK en SU(4), ¿cuántas puertas CNOT como MÁXIMO bastan para sintetizar CUALQUIER compuerta unitaria arbitraria de 2 qubits?",
                            en="By Cartan's KAK theorem on SU(4), at most how many CNOT gates are required to synthesize ANY arbitrary 2-qubit unitary gate?",
                        ),
                        options=[
                            BiText(
                                es="1 CNOT basta siempre porque toda unitaria de 2 qubits tiene un único parámetro de entrelazamiento en Weyl",
                                en="1 CNOT suffices because every 2-qubit unitary carries only a single Weyl interaction parameter",
                            ),
                            BiText(
                                es="16 CNOTs proporcionales a la dimensión matricial 4×4 de SU(4)",
                                en="16 CNOTs matching the 4×4 complex matrix dimensions of SU(4)",
                            ),
                            BiText(
                                es="3 CNOTs más rotaciones locales arbitrarias de 1 qubit",
                                en="3 CNOTs alongside arbitrary local 1-qubit rotations",
                            ),
                        ],
                        correct_index=2,
                        misconception_tag="unitary-vs-hermitian",
                        explanation=BiText(
                            es="Cualquier elemento de SU(4) requiere <= 3 CNOTs (precisamente la puerta SWAP satura esa cota máxima de 3 CNOTs).",
                            en="Every 2-qubit unitary takes <= 3 CNOTs plus local 1Q rotations (SWAP itself saturates the 3-CNOT bound).",
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="sandbox",
                preset_id="transpile_sabre_routing",
                title=BiText(
                    es="Sandbox Compilador: Transpilación ISA y Routing SABRE (Nivel 0 vs. 3)",
                    en="Compiler Sandbox: ISA Transpilation & SABRE Routing (Opt 0 vs. 3)",
                ),
                instructions=BiText(
                    es="Ejecuta `transpile_sabre_routing` en el Sandbox y compara profundidad y total de puertas `cz`/`cx`/`swap` al compilar un circuito acoplado sobre una topología restringida lineal con optimización 0 frente a 3.",
                    en="Run `transpile_sabre_routing` in the Sandbox and benchmark depth and 2Q/SWAP gate overhead on a constrained linear coupling map across optimization levels 0 vs. 3.",
                ),
                missions=[
                    LabMission(
                        id="mission-sabre-routing",
                        title=BiText(
                            es="Misión POE: Reduce puertas de 2Q optimizando Layout + SABRE",
                            en="POE Mission: Slash 2Q Overhead via Layout + SABRE Optimization",
                        ),
                        poe_predict_prompt=BiText(
                            es="Un circuito GHZ de 5 qubits pide `cx(0,4)` sobre una línea física 0-1-2-3-4 de vecinos cercanos. Si `optimization_level=0` usa mapeo trivial frente a `level=3` (layout + SABRE + cancelación KAK), ¿qué pasará?",
                            en="A 5-qubit circuit includes `cx(0,4)` on a nearest-neighbor linear chain 0-1-2-3-4. Compared against `optimization_level=0`, what does `optimization_level=3` (layout + SABRE + KAK) change?",
                        ),
                        poe_predict_options=[
                            BiText(es="Elimina todas las puertas de 1 qubit reemplazándolas por CNOT extras", en="Strips all 1Q rotations while adding extra noisy CNOTs instead"),
                            BiText(es="El conteo de 2Q aumenta en 3× para compensar errores de fase locales", en="2Q count multiplies by 3× to compensate local phase drift errors"),
                            BiText(es="Reasigna qubits lógicos a adyacentes reduciendo drásticamente los SWAPs", en="Remaps logical wires onto adjacent nodes, sharply cutting SWAP overhead"),
                            BiText(es="Convierte automáticamente la topología lineal física en una todo-a-todo", en="Reconfigures physical chip traces dynamically into all-to-all mesh"),
                        ],
                        poe_predict_correct=2,
                        goal=BiText(
                            es="Ejecuta `transpile_sabre_routing` en el Sandbox y observa en stdout la caída en número de puertas `cz`/profundidad al pasar a `optimization_level=3`.",
                            en="Run `transpile_sabre_routing` in the Sandbox and verify in printed stdout how `optimization_level=3` drops 2Q/depth counts.",
                        ),
                        verify_kind="sandbox_run",
                        verify_params={"stdout_contains": "Abstract depth=", "require_chart": True},
                        explain_prompt=BiText(
                            es="Recuerda: cada SWAP innecesario cuesta 3 puertas de 2 qubits (~0.5-1% error c/u), por lo que elegir un buen layout inicial salva la fidelidad del experimento.",
                            en="Remember: every avoided SWAP spares 3 two-qubit gates, directly compounding whole-circuit fidelity.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-routing-swap",
                    prompt=BiText(
                        es="¿Cuántas puertas CNOT cuesta típicamente insertar 1 puerta SWAP si el hardware no la tiene de forma nativa?",
                        en="How many CNOT gates does a single inserted SWAP gate typically cost when decomposed?",
                    ),
                    options=[
                        BiText(
                            es="1 CNOT directa cambiando la polaridad de la puerta nativa sin rotaciones locales adicionales",
                            en="1 direct CNOT simply reversing native control polarity without extra local gates",
                        ),
                        BiText(
                            es="6 CNOTs alternadas para aislar ambos registros del crosstalk en la cámara de Weyl",
                            en="6 alternating CNOTs isolating neighbor wires from crosstalk inside the Weyl chamber",
                        ),
                        BiText(
                            es="3 CNOTs alternadas (CNOT_{ab}·CNOT_{ba}·CNOT_{ab})",
                            en="3 alternating CNOTs (CNOT_{ab}·CNOT_{ba}·CNOT_{ab})",
                        ),
                        BiText(
                            es="0 CNOTs reetiquetando cables clásicamente siempre",
                            en="0 CNOTs by relabeling virtual registers purely in software",
                        ),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="SWAP(a,b) = CNOT(a,b)·CNOT(b,a)·CNOT(a,b) cuesta 3 puertas de 2 qubits, multiplicando el ruido si el routing es pobre.",
                        en="SWAP decomposes into 3 alternating CNOT gates, making good qubit layout & SABRE routing critical.",
                    ),
                    tier2_prompt=BiText(
                        es="¿Por qué una sola compuerta SWAP entre qubits no adyacentes triplica rápidamente la tasa de error 2Q del enlace?",
                        en="Why does inserting a single SWAP between non-adjacent qubits roughly triple the effective two-qubit link error?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque SWAP añade además dos mediciones intermedias y un reset térmico obligatorio",
                            en="Because every SWAP requires two intermediate measurements plus thermal qubit resets",
                        ),
                        BiText(
                            es="Porque cada SWAP consume 3 puertas CNOT/CZ nativas en serie (las puertas más ruidosas del chip) más rotaciones 1Q en bases CZ/ECR",
                            en="Because SWAP decomposes into 3 back-to-back native 2Q entangling gates (plus 1Q dressing on CZ/ECR chips)",
                        ),
                        BiText(
                            es="Porque la puerta SWAP es irreversible y duplica la anchura del circuito compilado",
                            en="Because SWAP is non-unitary and doubles the logical qubit register width",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Con p_{2Q} ~ 0.3% por CNOT/CZ, 1 SWAP suma ~3·p_{2Q} ≈ 0.9% de error adicional, motivando el enrutamiento inteligente SABRE.",
                        en="Each native 2Q gate adds ~0.3% infidelity, so minimizing routed SWAPs directly preserves circuit fidelity.",
                    ),
                ),
                QuizQuestion(
                    id="q2-clifford-t",
                    prompt=BiText(
                        es="Según el Teorema de Gottesman-Knill, un circuito compuesto solo por puertas Clifford (H, S, CNOT) sin puertas T:",
                        en="By the Gottesman-Knill Theorem, a circuit using only Clifford gates (H, S, CNOT) without T gates:",
                    ),
                    options=[
                        BiText(
                            es="Puede simularse eficientemente en tiempo polinomial clásico (como Stim)",
                            en="Can be simulated efficiently in classical polynomial time (as in Stim)",
                        ),
                        BiText(
                            es="Es computacionalmente universal para toda la clase cuántica BQP mediante rotaciones continuas implícitas",
                            en="Is already computationally universal for the entire BQP class via implicit continuous rotations",
                        ),
                        BiText(
                            es="Es incapaz de generar estados entrelazados como pares de Bell o estados GHZ multi-qubit",
                            en="Cannot create any multi-qubit entanglement such as Bell pairs or GHZ states",
                        ),
                        BiText(
                            es="Exige tiempos de coherencia física T1 infinitos para ejecutarse sin destilación de estados mágicos",
                            en="Requires infinite physical T1 coherence times to run reliably without magic-state distillation",
                        ),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Clifford puede crear alto entrelazamiento (ej. Bell/GHZ y QEC), pero es simulable clásicamente en tiempo polinomial (como hace Stim); las puertas no-Clifford como T aportan la universalidad cuántica.",
                        en="Clifford circuits generate entanglement yet stay classically simulable (powering Stim); non-Clifford gates like T unlock universal quantum power.",
                    ),
                    tier2_prompt=BiText(
                        es="¿Por qué minimizar el T-count y el T-depth es mucho más crítico que reducir puertas H o CNOT en un compilador tolerante a fallos?",
                        en="Why is minimizing T-count and T-depth far more critical than reducing H or CNOT gates in a fault-tolerant compiler?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque las puertas H y CNOT no pueden ejecutarse sobre códigos estabilizadores de superficie",
                            en="Because H and CNOT gates cannot execute on topological surface stabilizer codes",
                        ),
                        BiText(
                            es="Porque cada puerta T altera el número de qubits lógicos del registro aumentando el ancho del circuito",
                            en="Because every T gate increases logical register width throughout circuit execution",
                        ),
                        BiText(
                            es="Porque H, S y CNOT son transversales/Clifford de bajo costo, mientras que T exige destilación de estados mágicos (15-a-1) y también domina el costo clásico O(2^{α N_T})",
                            en="Because H, S, and CNOT are cheap transversal Clifford ops, whereas T requires magic-state distillation (15-to-1) and governs classical O(2^{α N_T}) simulation hardness",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="Por Eastin-Knill, ninguna puerta no-Clifford es transversal junto a Clifford en códigos estándar, convirtiendo las fábricas de estados mágicos para T en el cuello de botella dominante.",
                        en="By Eastin-Knill, non-Clifford gates cannot be transversal alongside Clifford gates in standard codes, making T-gate magic-state factories the dominant overhead.",
                    ),
                ),
                QuizQuestion(
                    id="q3-solovay-kitaev",
                    prompt=BiText(
                        es="¿Qué afirma el Teorema de Solovay-Kitaev sobre un conjunto universal finito de puertas como {H, S, T, CNOT}?",
                        en="What does the Solovay-Kitaev Theorem guarantee for a finite universal gate set like {H, S, T, CNOT}?",
                    ),
                    options=[
                        BiText(
                            es="Funciona únicamente para ángulos exactos múltiplos de π/2 dentro del grupo Clifford estabilizador sin usar T",
                            en="Applies strictly to orthogonal rotation angles calibrated to multiples of π/2 inside the Clifford stabilizer group",
                        ),
                        BiText(
                            es="Exige secuencias exponenciales de longitud O(2^{1/ε}) puertas discretas incluso usando conmutadores balanceados",
                            en="Requires exponentially scaling circuit depths of length O(2^{1/ε}) elementary gates even with balanced commutators",
                        ),
                        BiText(
                            es="Garantiza exactamente 1 puerta T por rotación continua arbitraria R_z(θ) independiente de la tolerancia ε",
                            en="Guarantees exactly 1 T gate per arbitrary continuous R_z(θ) rotation regardless of target error tolerance ε",
                        ),
                        BiText(
                            es="Aproxima cualquier unitaria a error ε en longitud polilogarítmica O(log^c(1/ε))",
                            en="Approximates any continuous unitary within ε in polylog length O(log^c(1/ε))",
                        ),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Solovay-Kitaev garantiza O(log^c(1/ε)) para SU(d) general, mientras algoritmos exactos en rotaciones Z de 1 qubit como Ross-Selinger (Gridsynth) alcanzan el óptimo O(log(1/ε)) en T-count.",
                        en="Solovay-Kitaev gives O(log^c(1/ε)) for general SU(d), while Ross-Selinger's Gridsynth achieves information-theoretically optimal O(log(1/ε)) T-count for single-qubit Z rotations.",
                    ),
                    tier2_prompt=BiText(
                        es="¿Qué ventaja algebraica permite a Ross-Selinger (Gridsynth) mejorar de O(log^c(1/ε)) a O(log(1/ε)) en rotaciones R_z(θ) de 1 qubit?",
                        en="What algebraic property enables Ross-Selinger (Gridsynth) to improve from O(log^c(1/ε)) down to O(log(1/ε)) for 1-qubit R_z(θ) rotations?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Caracteriza exactamente las unitarias Clifford+T en el anillo ciclotómico Z[ω, 1/√2] y resuelve búsqueda entera en Z[√2]",
                            en="It characterizes exact Clifford+T unitaries over the cyclotomic ring Z[ω, 1/√2] and solves integer grid search in Z[√2]",
                        ),
                        BiText(
                            es="Reemplaza todas las rotaciones continuas por puertas SWAP dinámicas sin usar fases de Clifford",
                            en="It replaces all continuous rotations with dynamic SWAP operations avoiding Clifford phases",
                        ),
                        BiText(
                            es="Aplica medición adaptativa clásica tras cada puerta X para cancelar errores de aproximación en SU(4)",
                            en="It applies classical adaptive readout after each X gate to cancel SU(4) approximation errors",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Al explotar la aritmética exacta de Z[ω] para rotaciones axiales 1Q, Gridsynth satura la cota inferior volumétrica ~3 log_2(1/ε) puertas T.",
                        en="By exploiting exact Z[ω] arithmetic for axial 1Q rotations, Gridsynth saturates the volumetric lower bound at ~3 log_2(1/ε) T gates.",
                    ),
                ),
                QuizQuestion(
                    id="q4-reverse-cx",
                    prompt=BiText(
                        es="¿Qué identidad de puertas invierte exactamente el qubit de control y el qubit objetivo de una CNOT: CX(a, b) = ...?",
                        en="Which identity swaps the control and target roles of a CNOT gate: CX(a, b) = ...?",
                    ),
                    options=[
                        BiText(
                            es="(X ⊗ X) · CX(b, a) invirtiendo ambos estados computacionales directamente en la base Z",
                            en="(X ⊗ X) · CX(b, a) flipping computational basis states directly in the Z basis",
                        ),
                        BiText(
                            es="(H ⊗ H) · CX(b, a) · (H ⊗ H) conjugando en base X",
                            en="(H ⊗ H) · CX(b, a) · (H ⊗ H) via X-basis conjugation",
                        ),
                        BiText(
                            es="(S ⊗ I) · CX(b, a) · (S† ⊗ I) rotando fases relativas en el eje Y del bloque",
                            en="(S ⊗ I) · CX(b, a) · (S† ⊗ I) rotating relative phases around the block Y axis",
                        ),
                        BiText(
                            es="(Z ⊗ I) · CX(b, a) · (I ⊗ Z) desplazando el signo del estado |11⟩ sin cambiar base",
                            en="(Z ⊗ I) · CX(b, a) · (I ⊗ Z) shifting the |11⟩ sign without changing bases",
                        ),
                    ],
                    correct_index=1,
                    misconception_tag="phase-kickback",
                    explanation=BiText(
                        es="Como HXH=Z y HZH=X, encerrar CX(b,a) entre 4 Hadamards transforma la propagación del bit de control/objetivo exactamente en CX(a,b).",
                        en="Sandwiching CX(b, a) with 4 Hadamards converts Z-phase kickback on b into an X flip on a, identical to CX(a, b).",
                    ),
                ),
                QuizQuestion(
                    id="q5-qir-purpose",
                    prompt=BiText(
                        es="¿Cuál es el propósito de QIR (Quantum Intermediate Representation, basado en LLVM) en la arquitectura de software cuántico moderno?",
                        en="What is the role of QIR (Quantum Intermediate Representation, built on LLVM) in modern software stacks?",
                    ),
                    options=[
                        BiText(
                            es="Reemplazar la visualización Bloch por registros textuales planos en formato JSON sin optimizaciones de grafo",
                            en="Replace 3D Bloch spheres entirely with plain JSON state dumps without graph optimizations",
                        ),
                        BiText(
                            es="Calcular autovalores químicos exactamente mediante diagonales analíticas sin matrices Hamiltonianas",
                            en="Diagonalize molecular Hamiltonians analytically bypassing sparse Pauli matrix algebra natively",
                        ),
                        BiText(
                            es="Sustituir el grafo físico de acoplamiento del chip por conectividad completa sin insertar SWAPs",
                            en="Replace physical chip coupling graphs with all-to-all connectivity without inserting any SWAPs",
                        ),
                        BiText(
                            es="Unificar IR híbrido clásico/cuántico sobre LLVM entre frontends y QPUs",
                            en="Unify classical/quantum IR over LLVM across frontends and QPU targets",
                        ),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="QIR hereda optimizaciones clásicas maduras de LLVM (eliminación de código muerto, desenrollado de bucles) para circuitos híbridos con feedback clásico.",
                        en="Built on LLVM, QIR unifies classical real-time control flow and quantum operations across compilers and vendors.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-sw-ross-selinger-tcount",
                    prompt=BiText(
                        es="El algoritmo de Ross-Selinger (`gridsynth`) sintetiza una rotación continua $R_z(\\theta)$ de 1 qubit sin ancillas con un costo asintótico óptimo de $N_T \\approx 3\\log_2(1/\\varepsilon)$ puertas $T$. Para una precisión objetivo $\\varepsilon = 2^{{-{b}}}$ ($b = {b}$ bits), ¿cuántas puertas $T$ predice la fórmula $N_T = 3b$?",
                        en="The Ross-Selinger (`gridsynth`) algorithm synthesizes an ancilla-free single-qubit rotation $R_z(\\theta)$ at the optimal asymptotic cost $N_T \\approx 3\\log_2(1/\\varepsilon)$ $T$-gates. For target precision $\\varepsilon = 2^{{-{b}}}$ ($b = {b}$ bits), how many $T$-gates does $N_T = 3b$ predict?",
                    ),
                    unit="T-gates",
                    numeric_answer=48.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$N_T \\approx 3\\log_2(1/2^{{-{b}}}) = 3 \\cdot {b}$",
                        en="$N_T \\approx 3\\log_2(1/2^{{-{b}}}) = 3 \\cdot {b}$",
                    ),
                    explanation=BiText(
                        es="Al sustituir $\\varepsilon = 2^{{-{b}}}$, $\\log_2(1/\\varepsilon) = {b}$, por lo que la cota ciclotómica de Ross-Selinger requiere $3 \\times {b}$ puertas $T$.",
                        en="Substituting $\\varepsilon = 2^{{-{b}}}$ gives $\\log_2(1/\\varepsilon) = {b}$, so the Ross-Selinger cyclotomic bound predicts $3 \\times {b}$ $T$-gates.",
                    ),
                    variants=[
                        NumericVariant(params={"b": 16}, numeric_answer=48.0),
                        NumericVariant(params={"b": 24}, numeric_answer=72.0),
                        NumericVariant(params={"b": 32}, numeric_answer=96.0),
                    ],
                ),
                NumericQuestion(
                    id="num-sw-sabre-swap-overhead",
                    prompt=BiText(
                        es="Un circuito lógico contiene $N_{{\\text{{logic}}}} = {n_logic}$ compuertas `CX` y el enrutador SABRE inserta $N_{{\\text{{SWAP}}}} = {n_swap}$ puertas `SWAP` sobre una topología lineal sin cancelaciones posteriores. Si cada `SWAP` se descompone en $3$ puertas `CX`, ¿cuántas compuertas `CX` físicas totales ($N_{{2Q}} = N_{{\\text{{logic}}}} + 3 N_{{\\text{{SWAP}}}}$) tendrá el circuito compilado?",
                        en="A logical circuit contains $N_{{\\text{{logic}}}} = {n_logic}$ `CX` gates and the SABRE router inserts $N_{{\\text{{SWAP}}}} = {n_swap}$ `SWAP` gates on a linear coupling map with no subsequent cancellations. Since each `SWAP` decomposes into $3$ `CX` gates, how many total physical `CX` gates ($N_{{2Q}} = N_{{\\text{{logic}}}} + 3 N_{{\\text{{SWAP}}}}$) appear in the compiled circuit?",
                    ),
                    unit="CX",
                    numeric_answer=29.0,
                    tolerance=0.1,
                    formula_hint=BiText(
                        es="$N_{{2Q}} = {n_logic} + 3 \\cdot {n_swap}$",
                        en="$N_{{2Q}} = {n_logic} + 3 \\cdot {n_swap}$",
                    ),
                    explanation=BiText(
                        es="Cada SWAP equivale a 3 CNOTs alternadas en $SU(4)$, de modo que $N_{{2Q}} = {n_logic} + 3 \\cdot {n_swap}$.",
                        en="Each routed SWAP decomposes into 3 alternating CNOTs in $SU(4)$, yielding $N_{{2Q}} = {n_logic} + 3 \\cdot {n_swap}$.",
                    ),
                    variants=[
                        NumericVariant(params={"n_logic": 14, "n_swap": 5}, numeric_answer=29.0),
                        NumericVariant(params={"n_logic": 22, "n_swap": 8}, numeric_answer=46.0),
                        NumericVariant(params={"n_logic": 10, "n_swap": 6}, numeric_answer=28.0),
                    ],
                ),
                NumericQuestion(
                    id="num-sw-kak-weyl-cnot",
                    prompt=BiText(
                        es="Tras el pase `ConsolidateBlocks`, un circuito contiene $k = {k_gen}$ bloques genéricos de $SU(4)$ ($c_z \\ne 0$, que cuestan $3$ CNOTs cada uno por KAK) y $m = {m_cry}$ bloques tipo `CRy` ($c_z = 0$, $c_y \\ne 0$, que cuestan $2$ CNOTs cada uno). ¿Cuál es el conteo exacto de CNOTs sintetizadas $N_{{\\text{{CNOT}}}} = 3k + 2m$?",
                        en="After `ConsolidateBlocks`, a circuit consists of $k = {k_gen}$ generic $SU(4)$ blocks ($c_z \\ne 0$, costing $3$ CNOTs each via KAK) and $m = {m_cry}$ `CRy`-type blocks ($c_z = 0$, $c_y \\ne 0$, costing $2$ CNOTs each). What is the exact synthesized CNOT count $N_{{\\text{{CNOT}}}} = 3k + 2m$?",
                    ),
                    unit="CNOTs",
                    numeric_answer=22.0,
                    tolerance=0.1,
                    formula_hint=BiText(
                        es="$N_{{\\text{{CNOT}}}} = 3 \\cdot {k_gen} + 2 \\cdot {m_cry}$",
                        en="$N_{{\\text{{CNOT}}}} = 3 \\cdot {k_gen} + 2 \\cdot {m_cry}$",
                    ),
                    explanation=BiText(
                        es="Por la cámara de Weyl de Cartan, los bloques con $c_z \\ne 0$ requieren 3 CNOTs y los de plano $c_z = 0$ requieren 2 CNOTs, sumando $3 \\cdot {k_gen} + 2 \\cdot {m_cry}$.",
                        en="By Cartan's Weyl chamber classification, $c_z \\ne 0$ blocks require 3 CNOTs while $c_z = 0$ blocks require 2 CNOTs, totaling $3 \\cdot {k_gen} + 2 \\cdot {m_cry}$.",
                    ),
                    variants=[
                        NumericVariant(params={"k_gen": 4, "m_cry": 5}, numeric_answer=22.0),
                        NumericVariant(params={"k_gen": 6, "m_cry": 3}, numeric_answer=24.0),
                        NumericVariant(params={"k_gen": 5, "m_cry": 7}, numeric_answer=29.0),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Tackling the Qubit Mapping Problem for NISQ-Era Quantum Devices (SABRE)",
                    authors_or_org="G. Li, Y. Ding, Y. Xie (ASPLOS)",
                    year=2019,
                    url="https://arxiv.org/abs/1809.02573",
                ),
                Reference(
                    title="Optimal Ancilla-Free Clifford+T Approximation of Z-Rotations (Gridsynth)",
                    authors_or_org="N. J. Ross & P. Selinger (QIC)",
                    year=2016,
                    url="https://arxiv.org/abs/1403.2975",
                ),
                Reference(
                    title="Optimal Quantum Circuits for General Two-Qubit Gates (Cartan KAK)",
                    authors_or_org="F. Vatan & C. Williams (Physical Review A)",
                    year=2004,
                    url="https://arxiv.org/abs/quant-ph/0308006",
                ),
            ],
            tags=["compilers", "sabre", "clifford-t", "gridsynth", "gottesman-knill", "kak"],
        ),
        Lesson(
            id="sw-mitigation-hpc",
            track_id="spec-software",
            order=2,
            title=BiText(
                es="Mitigación de Errores (ZNE, PEC, M3) y Supercomputación Híbrida HPC-Quantum",
                en="Error Mitigation (ZNE, PEC, M3) & Hybrid HPC-Quantum Supercomputing",
            ),
            summary=BiText(
                es="Extraer observables sin sesgo mediante Zero-Noise Extrapolation (Richardson y exponencial), Pauli Twirling, Probabilistic Error Cancellation (Pauli-Lindblad), mitigación M3, redes tensoriales y arquitecturas QPU+GPU (SQD).",
                en="Extracting unbiased observables via Zero-Noise Extrapolation (Richardson & exponential), Pauli Twirling, Probabilistic Error Cancellation (Pauli-Lindblad), M3 readout mitigation, tensor networks & QPU+GPU workflows (SQD).",
            ),
            difficulty="advanced",
            estimated_minutes=65,
            prerequisites=["sw-compilation-routing"],
            learning_objectives=[
                BiText(
                    es="Distinguir Mitigación de Errores (post-procesado estadístico con sobrecarga exponencial en profundidad) frente a QEC (supresión activa escalable de entropía).",
                    en="Distinguish Quantum Error Mitigation (classical sampling overhead) from QEC (active fault-tolerant entropy removal).",
                ),
                BiText(
                    es="Derivar el sesgo y la varianza en ZNE (extrapolación de Richardson vs. exponencial), Pauli Twirling y PEC con modelos dispersos Pauli-Lindblad.",
                    en="Derive bias-variance trade-offs in ZNE (Richardson vs. exponential fits), Pauli Twirling, and sparse Pauli-Lindblad PEC.",
                ),
                BiText(
                    es="Analizar la mitigación M3 en subespacios, el desacoplamiento dinámico (XY4/CPMG), los límites de redes tensoriales MPS/PEPS y la orquestación QPU+GPU (SQD).",
                    en="Analyze subspace M3 readout mitigation, Dynamical Decoupling (XY4/CPMG), MPS/PEPS tensor-network bounds, and QPU+GPU orchestration (SQD).",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Mitigación de Errores (QEM) vs. QEC, Zero-Noise Extrapolation (ZNE) y Pauli Twirling",
                        en="1. Error Mitigation (QEM) vs. QEC, Zero-Noise Extrapolation (ZNE) & Pauli Twirling",
                    ),
                    body=BiText(
                        es=(
                            "Antes de disponer de millones de qubits físicos para tolerancia a fallos completa, la **Mitigación de Errores Cuánticos (QEM)** permite extraer valores esperados precisos $\\langle O \\rangle = \\operatorname{Tr}(O\\rho)$ de hardware ruidoso sin añadir qubits auxiliares de código. La diferencia fundamental frente a la **Corrección de Errores (QEC)** es termodinámica y asintótica: QEC bombea activamente la entropía del ruido fuera del sistema en cada ciclo mediante mediciones de síndrome y decodificación, logrando supresión exponencial del error lógico con sobrecarga polinómica de espacio y tiempo; por el contrario, QEM **no reduce la entropía física del chip**, sino que intercambia sesgo sistemático por un incremento de **varianza estadística** en el post-procesado clásico.\n\n"
                            "La técnica más extendida en el nivel intermedio de resiliencia es **ZNE (*Zero-Noise Extrapolation*)**. En **plegado unitario digital (*gate folding*)**, reemplazamos puertas (localmente) o capas completas (globalmente) por identidades ruidosas $G \\mapsto G (G^\\dagger G)^k$, induciendo factores discretos de ruido $\\lambda = 2k + 1 \\in \\{1, 3, 5, \\dots\\}$ sin alterar la evolución ideal; también pueden lograrse escalas fraccionarias $\\lambda \\in \\mathbb{R}_{\\ge 1}$ doblando selectivamente un subconjunto de puertas o estirando la duración del pulso de microondas. Al medir $E(\\lambda_j)$ en $M$ factores $\\lambda_1 < \\dots < \\lambda_M$, la **extrapolación polinomial de Richardson** reconstruye $E_{\\text{Rich}}(0) = \\sum_{j=1}^M \\gamma_j E(\\lambda_j)$ con pesos de Lagrange exactos $\\gamma_j = \\prod_{m \\ne j} \\frac{\\lambda_m}{\\lambda_m - \\lambda_j}$. Estos pesos satisfacen $\\sum_j \\gamma_j = 1$ y $\\sum_j \\gamma_j \\lambda_j^r = 0$ para $1 \\le r \\le M-1$, cancelando todo sesgo hasta orden $O(\\bar{\\varepsilon}^M)$ cuando $E(\\lambda)$ admite expansión de Taylor suave. Sin embargo, dado que $|\\gamma_j|$ crece con el grado (acotado por la constante de Lebesgue), la varianza muestral se multiplica por $\\Lambda_{\\text{ZNE}}^2 = \\sum_{j=1}^M \\gamma_j^2 > 1$. Cuando el volumen total de ruido $\\lambda \\bar{\\varepsilon} \\sim O(1)$ hace decaer la señal exponencialmente, los polinomios de grado alto oscilan y sobrepasan el rango físico $[-1, +1]$; en ese régimen un **ajuste exponencial** $E(\\lambda) = A e^{-c\\lambda} + B_\\infty$ captura la atenuación multiplicativa con mucha mayor estabilidad.\n\n"
                            "Tanto ZNE como PEC requieren que el ruido escale de forma suave y predecible bajo plegado. Sin embargo, las puertas reales sufren **errores coherentes** (sobre-rotaciones sistemáticas $e^{-i\\delta Z\\otimes Z}$ o derivas de fase) que interfieren constructivamente creciendo de forma cuadrática $O(L^2 \\delta^2)$ y pueden invertirse o cancelarse erráticamente al plegar $G G^\\dagger G$. El remedio estándar es el **Pauli Twirling (*Randomized Compiling*)**: antes y después de cada puerta de dos qubits Clifford $U_{\\text{2q}}$, se insertan capas aleatorias de Paulis $P_L, P_R$ elegidas uniformemente de modo que el conjugado $P'_L U_{\\text{2q}} P_R = U_{\\text{2q}}$ conserve la lógica ideal (y las capas vecinas de 1 qubit se fusionan con las rotaciones adyacentes sin añadir profundidad). Promediar sobre múltiples realizaciones aleatorias elimina todos los términos fuera de la diagonal del superoperador de ruido $\\chi_{ij}$, transformando cualquier error coherente complejo en un **canal estocástico diagonal de Pauli** $\\mathcal{E}(\\rho) = \\sum_k p_k P_k \\rho P_k$ cuyo error crece solo linealmente en profundidad y escala limpiamente bajo amplificación de ruido."
                        ),
                        en=(
                            "Before millions of physical qubits enable full fault tolerance, **Quantum Error Mitigation (QEM)** recovers accurate expectation values $\\langle O \\rangle = \\operatorname{Tr}(O\\rho)$ from noisy quantum hardware without allocating extra logical code qubits. The distinction from active **Quantum Error Correction (QEC)** is both thermodynamic and asymptotic: QEC actively pumps noise entropy out of the processor during every cycle via stabilizer syndrome measurements and real-time classical decoding, achieving exponential logical error suppression at polynomial space-time overhead; by contrast, QEM **never removes physical entropy during circuit execution**, instead trading systematic bias for inflated **statistical sampling variance** during classical post-processing.\n\n"
                            "The workhorse baseline for intermediate resilience on near-term hardware is **ZNE (*Zero-Noise Extrapolation*)**. Via **digital unitary gate folding**, individual two-qubit gates (local folding) or entire circuit layers (global folding) are replaced by logically equivalent noisy identities $G \\mapsto G (G^\\dagger G)^k$, generating odd integer noise amplification factors $\\lambda = 2k + 1 \\in \\{1, 3, 5, \\dots\\}$; fractional noise scales $\\lambda \\in \\mathbb{R}_{\\ge 1}$ are produced by folding a random subset of gates or stretching microwave pulse schedules. Measuring $E(\\lambda_j)$ across $M$ distinct scale factors $\\lambda_1 < \\dots < \\lambda_M$, **Richardson polynomial extrapolation** forms $E_{\\text{Rich}}(0) = \\sum_{j=1}^M \\gamma_j E(\\lambda_j)$ using exact Lagrange interpolation weights $\\gamma_j = \\prod_{m \\ne j} \\frac{\\lambda_m}{\\lambda_m - \\lambda_j}$. Because $\\sum_j \\gamma_j = 1$ and $\\sum_j \\gamma_j \\lambda_j^r = 0$ for $1 \\le r \\le M-1$, Richardson eliminates systematic bias up to order $O(\\bar{\\varepsilon}^M)$ whenever $E(\\lambda)$ is smooth and perturbative. However, alternating weights $|\\gamma_j|$ (bounded by the Lebesgue constant) inflate estimator sampling variance by $\\Lambda_{\\text{ZNE}}^2 = \\sum_{j=1}^M \\gamma_j^2 > 1$. Once total circuit noise volume $\\lambda \\bar{\\varepsilon} \\sim O(1)$ drives expectation values onto an exponential decay curve, high-degree polynomial fits oscillate and overshoot physical eigenvalue bounds $[-1, +1]$; in that regime an **exponential fit** $E(\\lambda) = A e^{-c\\lambda} + B_\\infty$ models multiplicative damping far more reliably.\n\n"
                            "Both ZNE and PEC assume gate noise scales smoothly and predictably without destructive interference. Real two-qubit gates suffer from **coherent errors** (systematic over-rotations $e^{-i\\delta Z\\otimes Z}$ or phase miscalibrations) that interfere constructively, growing quadratically as $O(L^2 \\delta^2)$ and behaving erratically under $G G^\\dagger G$ folding. **Pauli Twirling (*Randomized Compiling*)** resolves this by bracketing every noisy Clifford two-qubit gate $U_{\\text{2q}}$ with uniformly sampled Pauli layers $P_L, P_R$ chosen so the conjugate $P'_L U_{\\text{2q}} P_R = U_{\\text{2q}}$ preserves ideal circuit logic (merging adjacent single-qubit Paulis into neighboring 1Q rotations at zero extra two-qubit depth). Averaging across randomized circuit instances zeroes out all off-diagonal coherence entries of the noise process matrix $\\chi_{ij}$, shaping arbitrary coherent drift into a clean **diagonal stochastic Pauli channel** $\\mathcal{E}(\\rho) = \\sum_k p_k P_k \\rho P_k$ whose error grows linearly with depth and scales predictably under noise amplification."
                        ),
                    ),
                    equations=[
                        r"E_{\text{Rich}}(0) = \sum_{j=1}^M \gamma_j E(\lambda_j), \qquad \gamma_j = \prod_{m \ne j} \frac{\lambda_m}{\lambda_m - \lambda_j}, \qquad \Lambda_{\text{ZNE}}^2 = \sum_{j=1}^M \gamma_j^2",
                        r"\mathcal{E}_{\text{twirl}}(\rho) = \frac{1}{|\mathcal{P}_2|} \sum_{P \in \mathcal{P}_2} (U P U^\dagger) \mathcal{E}(P \rho P) (U P^\dagger U^\dagger) = \sum_k p_k P_k \rho P_k",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-zne-lambda",
                        prompt=BiText(
                            es="Comprueba antes de seguir: en ZNE por plegado unitario local (gate folding), si sustituyes cada CNOT por CNOT · CNOT† · CNOT (= CNOT · CNOT · CNOT), ¿qué factor de escala de ruido aproximado λ estás induciendo y cuál es el circuito lógico ideal?",
                            en="Quick Check: in ZNE local gate folding, replacing each CNOT with CNOT · CNOT† · CNOT (= 3 CNOTs) produces what effective noise scale λ and what ideal unitary?",
                        ),
                        options=[
                            BiText(
                                es="Factor λ = 1/3 reduciendo proporcionalmente las puertas físicas reales del chip y el error de dos qubits",
                                en="Noise scale λ = 1/3 cutting physical gate counts and two-qubit error rates proportionally across qubits",
                            ),
                            BiText(
                                es="Factor de ruido λ = 3 manteniendo exactamente el mismo circuito ideal",
                                en="Noise factor λ = 3 while keeping the exact same ideal unitary",
                            ),
                            BiText(
                                es="Cambia el estado lógico final hacia |00⟩ por triple reflexión X",
                                en="Steers the logical output state onto |00⟩ by triple reflection",
                            ),
                        ],
                        correct_index=1,
                        misconception_tag="purity-vs-trace",
                        explanation=BiText(
                            es="Al añadir pares G†·G = I (para CNOT, G† = G), la matemática ideal no cambia, pero el ruido 2Q se multiplica ~3×; midiendo en λ=1, 3, 5 extrapolamos a λ=0.",
                            en="Inserting cancelling G†G pairs leaves ideal logic intact while tripling 2Q noise, giving points λ=1, 3, 5 to extrapolate back to λ=0.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Probabilistic Error Cancellation (PEC), Pauli-Lindblad Esparso, CDR y Mitigación de Lectura M3",
                        en="2. Probabilistic Error Cancellation (PEC), Sparse Pauli-Lindblad Models, CDR & M3 Readout Mitigation",
                    ),
                    body=BiText(
                        es=(
                            "Mientras ZNE es heurístico porque asume una forma funcional $E(\\lambda)$, **PEC (*Probabilistic Error Cancellation*)** elimina el sesgo por construcción invirtiendo algebraicamente el mapa de ruido caracterizado de cada capa de puertas. En arquitecturas modernas de más de 100 qubits (como los experimentos de utilidad cuántica de IBM en 2023), la tomografía completa de procesos de $4^n \\times 4^n$ es imposible. En su lugar, tras aplicar Pauli twirling, el ruido de una capa de dos qubits se aprende eficientemente mediante un **modelo disperso de Pauli-Lindblad**:\n"
                            "$$\\mathcal{E}(\\rho) = \\exp\\!\\left(\\sum_{k \\in \\mathcal{K}} \\lambda_k \\mathcal{L}_{P_k}\\right)(\\rho), \\qquad \\mathcal{L}_{P_k}(\\rho) = P_k \\rho P_k - \\rho$$\n"
                            "donde $\\mathcal{K}$ solo incluye cadenas de Pauli locales de peso 1 y 2 soportadas sobre las aristas físicas del grafo de acoplamiento, y las tasas $\\lambda_k \\ge 0$ se calibran mediante *cycle benchmarking*. Como cada generador conmuta tras el twirling, el canal inverso exacto factoriza en producto de superoperadores elementales $\\mathcal{E}^{-1} = \\prod_{k \\in \\mathcal{K}} e^{\\lambda_k}\\big(\\cosh(\\lambda_k)\\mathcal{I} - \\sinh(\\lambda_k)\\mathcal{P}_k\\big)$.\n\n"
                            "Como los coeficientes negativos $-\\sinh(\\lambda_k)$ hacen que $\\mathcal{E}^{-1}$ no sea completamente positivo (es decir, no ejecutable directamente como puerta física), PEC reescribe el inverso global como una **descomposición de cuasiprobabilidad** $\\mathcal{E}^{-1} = \\gamma \\sum_i p_i \\operatorname{sgn}(\\eta_i) \\mathcal{P}_i$, donde $p_i = |\\eta_i| / \\gamma$ es una distribución de probabilidad genuina y $\\gamma = \\sum_i |\\eta_i| = \\exp\\!\\left(2\\sum_{k \\in \\mathcal{K}} \\lambda_k\\right) \\ge 1$ es la **norma $L_1$ de sobrecarga**. En cada *shot* de Monte Carlo se muestrea aleatoriamente una corrección de Pauli $\\mathcal{P}_i$ con probabilidad $p_i$, se ejecuta el circuito y se multiplica el resultado por $\\gamma \\operatorname{sgn}(\\eta_i)$. Aunque el estimador es **estrictamente insesgado**, a lo largo de $L$ capas ruidosas sobre $n$ qubits el factor total crece multiplicativamente $\\gamma_{\\text{tot}} = \\prod_{\\ell=1}^L \\gamma_\\ell \\approx \\exp(2\\bar{\\varepsilon} L n)$, lo que dispara el número de *shots* necesarios como $\\gamma_{\\text{tot}}^2 \\approx \\exp(4\\bar{\\varepsilon} L n)$.\n\n"
                            "Cuando el presupuesto de muestreo de PEC resulta prohibitivo, **CDR (*Clifford Data Regression*)** ofrece un puente híbrido práctico: construye un conjunto de circuitos de entrenamiento casi-Clifford reemplazando casi todas las puertas no-Clifford por puertas Clifford cercanas, simula exactamente sus valores ideales $\\langle O \\rangle_{\\text{ideal}}$ en tiempo polinomial clásico (con Stim o rango estabilizador), los ejecuta en la QPU ruidosa para obtener $\\langle O \\rangle_{\\text{noisy}}$, y ajusta una regresión lineal $\\langle O \\rangle_{\\text{ideal}} \\approx a \\langle O \\rangle_{\\text{noisy}} + b$ que luego corrige el circuito objetivo completo.\n\n"
                            "Por último, todo circuito termina en la medición, cuya tasa de error por qubit ($1\\%\\text{-}3\\%$) suele superar a la de las puertas de 1 qubit. Invertir directamente la matriz completa de confusión $A \\in \\mathbb{R}^{2^n \\times 2^n}$ resulta imposible más allá de $n \\approx 16\\text{-}20$ qubits. La técnica **M3 (*Matrix-free Measurement Mitigation*)** evita construir $A$ explotando que, con $N_{\\text{shots}}$ muestras, el vector empírico de frecuencias $\\vec{p}_{\\text{noisy}}$ tiene a lo sumo $|\\mathcal{S}| \\le N_{\\text{shots}}$ bitstrings distintos observados (y una vecindad de distancia de Hamming acotada). M3 restringe la matriz de calibración tensorial a ese subespacio reducido $\\mathcal{S}$ y resuelve $\\tilde{A}\\vec{p}_{\\text{ideal}} = \\vec{p}_{\\text{noisy}}$ sin almacenar matrices densas usando métodos iterativos de Krylov (GMRES precondicionado) o factorización LU en segundos incluso para $n > 100$ qubits."
                        ),
                        en=(
                            "While ZNE is heuristic because it assumes a functional ansatz $E(\\lambda)$, **PEC (*Probabilistic Error Cancellation*)** removes systematic bias by construction, algebraically inverting the calibrated noise channel of each gate layer. On modern 100+ qubit processors (such as IBM's 2023 quantum utility experiments), full $4^n \\times 4^n$ process tomography is intractable. Instead, after Pauli twirling converts layer noise into a stochastic Pauli channel, the noise map is efficiently learned as a **sparse Pauli-Lindblad model**:\n"
                            "$$\\mathcal{E}(\\rho) = \\exp\\!\\left(\\sum_{k \\in \\mathcal{K}} \\lambda_k \\mathcal{L}_{P_k}\\right)(\\rho), \\qquad \\mathcal{L}_{P_k}(\\rho) = P_k \\rho P_k - \\rho$$\n"
                            "where $\\mathcal{K}$ includes only local weight-1 and weight-2 Pauli generators supported on physical edges of the coupling graph, and non-negative error rates $\\lambda_k \\ge 0$ are calibrated via cycle benchmarking. Because these twirled Lindblad generators commute, the exact inverse superoperator factorizes into elementary local terms $\\mathcal{E}^{-1} = \\prod_{k \\in \\mathcal{K}} e^{\\lambda_k}\\big(\\cosh(\\lambda_k)\\mathcal{I} - \\sinh(\\lambda_k)\\mathcal{P}_k\\big)$.\n\n"
                            "Because negative coefficients $-\\sinh(\\lambda_k)$ make $\\mathcal{E}^{-1}$ non-completely-positive (and thus impossible to run directly as a physical quantum gate), PEC rewrites the global inverse map as a **quasiprobability decomposition** $\\mathcal{E}^{-1} = \\gamma \\sum_i p_i \\operatorname{sgn}(\\eta_i) \\mathcal{P}_i$, where $p_i = |\\eta_i| / \\gamma$ forms a genuine probability distribution and $\\gamma = \\sum_i |\\eta_i| = \\exp\\!\\left(2\\sum_{k \\in \\mathcal{K}} \\lambda_k\\right) \\ge 1$ is the **$L_1$ sampling overhead factor**. Each Monte Carlo shot samples a corrective Pauli operator $\\mathcal{P}_i$ with probability $p_i$, executes the modified circuit, and weights the measurement outcome by $\\gamma \\operatorname{sgn}(\\eta_i)$. Although the resulting estimator is **provably unbiased**, across $L$ noisy layers on $n$ qubits the total overhead multiplies as $\\gamma_{\\text{tot}} = \\prod_{\\ell=1}^L \\gamma_\\ell \\approx \\exp(2\\bar{\\varepsilon} L n)$, forcing required shots to grow exponentially as $\\gamma_{\\text{tot}}^2 \\approx \\exp(4\\bar{\\varepsilon} L n)$.\n\n"
                            "When PEC's $\\gamma^2$ shot budget exceeds feasible QPU wall-clock time, **CDR (*Clifford Data Regression*)** offers a scalable hybrid alternative: it constructs near-Clifford training circuits by replacing most non-Clifford rotations with nearby Clifford gates, evaluates their exact noiseless expectations $\\langle O \\rangle_{\\text{ideal}}$ classically in polynomial time (via Stim or stabilizer rank), executes them on the noisy QPU to gather $\\langle O \\rangle_{\\text{noisy}}$, and fits a linear calibration model $\\langle O \\rangle_{\\text{ideal}} \\approx a \\langle O \\rangle_{\\text{noisy}} + b$ applied to the target circuit.\n\n"
                            "Finally, every quantum circuit terminates in projective readout, whose per-qubit assignment error rate ($1\\%\\text{-}3\\%$) frequently exceeds single-qubit gate errors. Inverting the full $2^n \\times 2^n$ assignment confusion matrix $A$ hits an exponential memory wall past $n \\approx 16\\text{-}20$ qubits. **M3 (*Matrix-free Measurement Mitigation*)** bypasses constructing dense $A$ by exploiting that $N_{\\text{shots}}$ experimental samples populate at most $|\\mathcal{S}| \\le N_{\\text{shots}}$ unique bitstrings (plus bounded Hamming-distance neighbors). M3 restricts tensor-product calibration to that active subspace $\\mathcal{S}$ and solves $\\tilde{A}\\vec{p}_{\\text{ideal}} = \\vec{p}_{\\text{noisy}}$ via matrix-free Krylov solvers (preconditioned GMRES) or sparse LU in seconds even above $100$ qubits."
                        ),
                    ),
                    equations=[
                        r"\mathcal{E}(\rho) = \exp\!\left(\sum_{k\in\mathcal{K}} \lambda_k \mathcal{L}_{P_k}\right)(\rho) \implies \mathcal{E}^{-1} = \prod_{k\in\mathcal{K}} e^{\lambda_k}\big(\cosh(\lambda_k)\mathcal{I} - \sinh(\lambda_k)\mathcal{P}_k\big)",
                        r"\gamma_{\text{layer}} = \exp\!\left(2\sum_{k\in\mathcal{K}} \lambda_k\right), \qquad N_{\text{shots}} \propto \gamma_{\text{tot}}^2 = \prod_{\ell=1}^L \gamma_\ell^2",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Insesgadez de PEC y Cota de Varianza γ² en Muestreo Cuasiprobabilístico",
                            en="Formal Derivation · PEC Estimator Unbiasedness & γ² Variance Bound in Quasiprobability Sampling",
                        ),
                        summary=BiText(
                            es="Demostración de que la ponderación aleatoria γ·sgn(η_i) recupera exactamente el valor esperado ideal pero amplifica la varianza muestral y el número de shots como γ².",
                            en="Proof that randomized γ·sgn(η_i) weighting exactly recovers the ideal expectation value while inflating estimator variance and shot complexity as γ².",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="Paso 1 · Normalización L1 del inverso de Pauli-Lindblad",
                                    en="Step 1 · L1 normalization of the Pauli-Lindblad inverse",
                                ),
                                explanation=BiText(
                                    es="Escribimos el canal inverso exacto como combinación lineal de operaciones unitarias de Pauli E⁻¹ = ∑ η_i P_i. Definiendo γ = ∑ |η_i| >= 1 y probabilidades p_i = |η_i|/γ >= 0 (∑ p_i = 1), obtenemos E⁻¹ = γ ∑ p_i sgn(η_i) P_i.",
                                    en="Express the exact inverse superoperator as a linear combination of Pauli unitaries E⁻¹ = ∑ η_i P_i. Setting γ = ∑ |η_i| >= 1 and probabilities p_i = |η_i|/γ >= 0 (with ∑ p_i = 1) yields E⁻¹ = γ ∑ p_i sgn(η_i) P_i.",
                                ),
                                equation=r"\mathcal{E}^{-1} = \sum_i \eta_i \mathcal{P}_i = \gamma \sum_i p_i \operatorname{sgn}(\eta_i) \mathcal{P}_i, \qquad \gamma = \sum_i |\eta_i| = e^{2\sum_k \lambda_k}",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 2 · Prueba de sesgo nulo (insesgadez exacta)",
                                    en="Step 2 · Proof of zero systematic bias (exact unbiasedness)",
                                ),
                                explanation=BiText(
                                    es="Al muestrear i ~ p_i, aplicar P_i tras el canal ruidoso E y multiplicar el resultado medido O_i (con E[O_i | i] = Tr(O P_i E(ρ))) por γ sgn(η_i), la esperanza matemática por linealidad de la traza coincide exactamente con el estado ideal ρ_ideal = E⁻¹(E(ρ)).",
                                    en="Sampling i ~ p_i, inserting P_i after noisy channel E, and scaling the readout outcome O_i (where E[O_i | i] = Tr(O P_i E(ρ))) by γ sgn(η_i) yields by linearity of trace the exact noiseless expectation value Tr(O ρ_ideal).",
                                ),
                                equation=r"\mathbb{E}[\hat{O}_{\text{PEC}}] = \sum_i p_i \gamma \operatorname{sgn}(\eta_i) \operatorname{Tr}(O \mathcal{P}_i \mathcal{E}(\rho)) = \operatorname{Tr}\!\big(O \mathcal{E}^{-1}\mathcal{E}(\rho)\big) = \langle O \rangle_{\text{ideal}}",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 3 · Cota de segundo momento, varianza γ² y cota de Hoeffding",
                                    en="Step 3 · Second-moment bound, γ² variance & Hoeffding shot complexity",
                                ),
                                explanation=BiText(
                                    es="Como cada variable aleatoria acotada satisfacía |O_i| <= ||O||_∞, el estimador reescalado satisface |γ sgn(η_i) O_i| <= γ ||O||_∞. Por tanto Var(O_PEC) <= E[O_PEC²] <= γ² ||O||_∞² y la desigualdad de Hoeffding exige N_shots >= 2 γ² ||O||_∞² ln(2/δ) / ε².",
                                    en="Since each unmitigated measurement obeys |O_i| <= ||O||_∞, the weighted sample obeys |γ sgn(η_i) O_i| <= γ ||O||_∞. Hence Var(O_PEC) <= E[O_PEC²] <= γ² ||O||_∞², and Hoeffding's inequality mandates N_shots >= 2 γ² ||O||_∞² ln(2/δ) / ε².",
                                ),
                                equation=r"\operatorname{Var}(\hat{O}_{\text{PEC}}) \le \gamma^2 \|O\|_\infty^2 \implies N_{\text{shots}} \ge \frac{2\,\gamma^2 \|O\|_\infty^2}{\varepsilon^2}\ln\!\left(\frac{2}{\delta}\right)",
                            ),
                        ],
                        takeaway=BiText(
                            es="PEC transforma error sistemático en ruido estadístico puro, pero como γ crece exponencialmente con la tasa de error total, el factor γ² define la frontera estricta de escalabilidad de la mitigación sin QEC.",
                            en="PEC converts systematic bias into pure zero-mean variance, yet because γ grows exponentially with total circuit error volume, γ² sets the hard scalability ceiling of uncoded error mitigation.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Redes Tensoriales (MPS/PEPS), Simulación Distribuida HPC y Supercomputación Quantum-Centric (SQD)",
                        en="3. Tensor Networks (MPS/PEPS), Distributed HPC Simulation & Quantum-Centric Supercomputing (SQD)",
                    ),
                    body=BiText(
                        es=(
                            "Toda afirmación de utilidad o ventaja cuántica mitigada se mide frente al estado del arte de la **simulación clásica en HPC**. Más allá del simulador estabilizador (Gottesman-Knill), las dos familias principales en supercomputadores son las **redes tensoriales** y los **simuladores distribuidos de vector de estado**.\n\n"
                            "En una dimensión, un **MPS (*Matrix Product State*)** factoriza el tensor de amplitudes $c_{i_1\\dots i_n}$ en una cadena de $n$ tensores de rango 3 con **dimensión de enlace (*bond dimension*)** $\\chi$: $c_{i_1\\dots i_n} = \\sum_{\\alpha_1,\\dots,\\alpha_{n-1}=1}^\\chi A^{(1)\\alpha_1}_{i_1} A^{(2)\\alpha_1\\alpha_2}_{i_2} \\cdots A^{(n)\\alpha_{n-1}}_{i_n}$. La memoria escala solo linealmente en $n$ como $O(n d \\chi^2)$ y cada puerta vecina actualiza los tensores mediante una descomposición en valores singulares (SVD) de costo $O(\\chi^3)$. Sin embargo, por la ley de área del entrelazamiento, representar fielmente una bipartición con entropía $S(\\rho_A)$ requiere $\\chi \\ge 2^{S(\\rho_A)}$: mientras circuitos poco entrelazados se simulan exactamente para miles de qubits, el crecimiento lineal de entropía satura $\\chi$ exponencialmente. En dos dimensiones (**PEPS**) o grafos generales, el costo de contracción exacta (problema `#P`-difícil) está regido por el **ancho de árbol (*treewidth*)** $\\operatorname{tw}(G)$ del grafo de contracción espacio-temporal, escalando como $O(\\chi^{\\operatorname{tw}(G)+1})$. Simuladores modernos en la imagen de Heisenberg (*Pauli-path* / *sparse Pauli dynamics*) también podan cadenas de Pauli de alto peso cuando el ruido Hardware o ángulos pequeños amortiguan coeficientes, compitiendo directamente con chips NISQ.\n\n"
                            "Cuando se requiere exactitud libre de truncamiento, los **simuladores de vector de estado distribuidos** almacenan los $2^n$ números complejos `complex128` ($16$ bytes cada uno): $n=30$ qubits exigen $16\\,\\text{GiB}$ (1 GPU), $n=34$ exigen $256\\,\\text{GiB}$, y $n=40$ exigen $16\\,\\text{TiB}$ repartidos entre miles de GPUs. Al particionar $n = n_{\\text{local}} + n_{\\text{global}}$ en $2^{n_{\\text{global}}}$ nodos MPI/NCCL, cualquier puerta sobre un qubit local se ejecuta sin red, mientras que una puerta sobre un qubit global requiere intercambio colectivo `MPI_Alltoall` entre pares de nodos, haciendo que el ancho de banda NVLink/InfiniBand domine el tiempo de ejecución.\n\n"
                            "En la era actual de **Supercomputación Quantum-Centric (QPU + GPU)**, la QPU deja de operar aislada y actúa como acelerador de muestreo acoplado por baja latencia a nodos GPU. Un ejemplo paradigmático es **SQD (*Sample-based Quantum Diagonalization*)** en química cuántica: la QPU prepara un ansatz correlacionado y genera millones de *shots* ruidosos en segundos; inmediatamente las GPUs clásicas filtran bitstrings fuera del sector correcto de número de partículas y espín (**recuperación de configuraciones**), reconstruyen un subespacio disperso de determinantes de Slater y ejecutan diagonalización exacta distribuida (Davidson) para obtener energías moleculares variacionales libres del ruido directo de medición."
                        ),
                        en=(
                            "Every claim of mitigated quantum utility is benchmarked directly against frontier **classical HPC simulators**. Beyond Clifford stabilizer simulation, the two dominant classical paradigms on supercomputers are **tensor networks** and **distributed statevector engines**.\n\n"
                            "In one dimension, a **Matrix Product State (MPS)** factorizes the $2^n$ amplitude tensor $c_{i_1\\dots i_n}$ into a chain of $n$ rank-3 tensors bounded by **bond dimension** $\\chi$: $c_{i_1\\dots i_n} = \\sum_{\\alpha_1,\\dots,\\alpha_{n-1}=1}^\\chi A^{(1)\\alpha_1}_{i_1} A^{(2)\\alpha_1\\alpha_2}_{i_2} \\cdots A^{(n)\\alpha_{n-1}}_{i_n}$. Memory scales linearly in $n$ as $O(n d \\chi^2)$ and two-qubit gate updates via singular value decomposition (SVD) cost $O(\\chi^3)$. By the entanglement area law, accurately representing a bipartition with entanglement entropy $S(\\rho_A)$ requires $\\chi \\ge 2^{S(\\rho_A)}$: shallow or weakly entangled circuits simulate cleanly to thousands of qubits, whereas linear volume-law entanglement growth drives $\\chi$ exponentially. On 2D lattices (**PEPS**) and arbitrary circuit graphs, exact contraction (`#P`-hard) is governed by the **treewidth** $\\operatorname{tw}(G)$ of the spacetime contraction graph, scaling as $O(\\chi^{\\operatorname{tw}(G)+1})$. Heisenberg-picture **Pauli-path** (*sparse Pauli dynamics*) simulators similarly prune high-weight Pauli trajectories damped by physical hardware noise or small rotation angles, competing directly with NISQ devices.\n\n"
                            "For truncation-free exact simulation, **distributed statevector simulators** store all $2^n$ double-precision `complex128` amplitudes ($16$ bytes each): $n=30$ qubits require $16\\,\\text{GiB}$ (fitting on a single GPU), $n=34$ require $256\\,\\text{GiB}$, and $n=40$ require $16\\,\\text{TiB}$ sharded across thousands of GPU ranks. Partitioning $n = n_{\\text{local}} + n_{\\text{global}}$ across $2^{n_{\\text{global}}}$ MPI/NCCL nodes keeps local-qubit gates strictly inside local VRAM, whereas gates targeting global qubits trigger collective `MPI_Alltoall` exchanges across node pairs where NVLink and InfiniBand interconnect bandwidth dominates runtime.\n\n"
                            "In modern **Quantum-Centric Supercomputing (QPU + GPU)**, QPUs operate not in isolation, but as tightly coupled sampling accelerators connected via low-latency links to GPU clusters. A flagship workflow is **SQD (*Sample-based Quantum Diagonalization*)** for molecular quantum chemistry: the QPU prepares a correlated ansatz and samples millions of noisy bitstrings in seconds; coupled GPUs immediately apply symmetry **configuration recovery** (filtering and restoring conserved particle-number and spin sectors), extract a sparse Slater-determinant subspace, and execute distributed Davidson diagonalization to recover variational ground-state energies resilient to direct readout noise."
                        ),
                    ),
                    equations=[
                        r"M_{\text{statevector}}(n) = 16 \cdot 2^n\;\text{bytes}, \qquad \text{Cost}_{\text{MPS}} = O(n \chi^3), \qquad \text{Cost}_{\text{TN}} = O\!\left(\chi^{\operatorname{tw}(G)+1}\right)",
                        r"E_{\text{Richardson}}(0) = \frac{\lambda_2 E(\lambda_1) - \lambda_1 E(\lambda_2)}{\lambda_2 - \lambda_1} = \frac{3 E(1) - E(3)}{2}",
                    ],
                    code_example=(
                        "import math\n"
                        "import numpy as np\n"
                        "from qiskit import QuantumCircuit\n"
                        "from qiskit.quantum_info import DensityMatrix, Kraus, Pauli\n\n"
                        "p = 0.06\n"
                        "paulis = [Pauli(s).to_matrix() for s in ['I', 'X', 'Y', 'Z']]\n"
                        "kraus_ops = [\n"
                        "    (math.sqrt(1.0 - 15.0 * p / 16.0) if (i == 0 and j == 0) else math.sqrt(p / 16.0)) * np.kron(P1, P2)\n"
                        "    for i, P1 in enumerate(paulis)\n"
                        "    for j, P2 in enumerate(paulis)\n"
                        "]\n"
                        "dep_chan = Kraus(kraus_ops)\n"
                        "obs = Pauli('ZZ')\n\n"
                        "def run_folded(lam):\n"
                        "    qc_h = QuantumCircuit(2)\n"
                        "    qc_h.h(0)\n"
                        "    qc_cx = QuantumCircuit(2)\n"
                        "    qc_cx.cx(0, 1)\n"
                        "    dm = DensityMatrix.from_label('00').evolve(qc_h)\n"
                        "    for _ in range(lam):\n"
                        "        dm = dm.evolve(qc_cx).evolve(dep_chan, [0, 1])\n"
                        "    return float(dm.expectation_value(obs).real)\n\n"
                        "e1, e3 = run_folded(1), run_folded(3)\n"
                        "e_zne = (3.0 * e1 - e3) / 2.0\n"
                        "print(f'Raw (lam=1)={e1:.4f}, Folded (lam=3)={e3:.4f}, ZNE(lam=0)={e_zne:.4f} (ideal=1.0)')\n"
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · ZNE Depolarizante (λ = 1, 3, 5): Richardson vs. Ajuste Exponencial",
                            en="Worked Example · Depolarizing Bell ZNE (λ = 1, 3, 5): Richardson vs. Exponential Fit",
                        ),
                        problem=BiText(
                            es="Simula un circuito de Bell bajo el canal de Kraus depolarizante de 2 qubits ($p = 0.05$ por `cx`) en `DensityMatrix` para factores de plegado $\\lambda \\in \\{1, 3, 5\\}$, compara la extrapolación de Richardson de 2 y 3 puntos frente al ajuste exponencial $E(1)\\sqrt{E(1)/E(3)}$, y calcula la inflación de varianza $\\Lambda_2^2$.",
                            en="Simulate a Bell state under a 2-qubit depolarizing Kraus channel ($p = 0.05$ per `cx`) via `DensityMatrix` across folding factors $\\lambda \\in \\{1, 3, 5\\}$, compare 2-point and 3-point Richardson extrapolation against the exponential fit $E(1)\\sqrt{E(1)/E(3)}$, and compute the variance inflation factor $\\Lambda_2^2$.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="Paso 1 · Medir ⟨ZZ⟩ a factores de ruido λ = 1, 3, 5 mediante gate folding",
                                    en="Step 1 · Evaluate ⟨ZZ⟩ at noise factors λ = 1, 3, 5 via gate folding",
                                ),
                                explanation=BiText(
                                    es="Plegar la CNOT imparmente (`cx` repetida λ veces) conserva el estado ideal |Φ+⟩ mientras multiplica la acción del canal depolarizante λ veces: E(λ) = (1-p)^λ.",
                                    en="Odd-integer CNOT folding (`cx` repeated λ times) preserves the ideal |Φ+⟩ state while applying the depolarizing channel λ times: E(λ) = (1-p)^λ.",
                                ),
                                equation=r"E(\lambda) = \langle \Phi^+ | \mathcal{E}_{\text{dep}}^\lambda(| \Phi^+ \rangle\langle \Phi^+ |)\, ZZ | \Phi^+ \rangle = (1 - p)^\lambda",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 2 · Extrapolación de Richardson (2 y 3 puntos) frente a ajuste exponencial",
                                    en="Step 2 · 2-point & 3-point Richardson extrapolation vs. exponential fit",
                                ),
                                explanation=BiText(
                                    es="Con λ = {1, 3}, los pesos (3/2, -1/2) dan Rich2 = (3E(1)-E(3))/2 con factor de varianza Λ₂² = (3/2)² + (-1/2)² = 2.5. Con λ = {1, 3, 5}, los pesos (15/8, -10/8, 3/8) cancelan términos cuadráticos en λ. Además, la ley exponencial E(λ) = A e^{-cλ} recupera exactamente A = E(1)√(E(1)/E(3)) = +1.0000.",
                                    en="At λ = {1, 3}, Lagrange weights (3/2, -1/2) yield Rich2 = (3E(1)-E(3))/2 with variance factor Λ₂² = (3/2)² + (-1/2)² = 2.5. At λ = {1, 3, 5}, weights (15/8, -10/8, 3/8) cancel O(λ²) bias, while the exponential ansatz A = E(1)√(E(1)/E(3)) recovers +1.0000 exactly.",
                                ),
                                equation=r"E_{\text{Rich2}}(0) = \frac{3E(1)-E(3)}{2}, \quad E_{\text{Rich3}}(0) = \frac{15E(1)-10E(3)+3E(5)}{8}, \quad E_{\text{exp}}(0) = E(1)\sqrt{\frac{E(1)}{E(3)}}",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 3 · Verificar numéricamente la reducción de sesgo frente al crudo E(1)",
                                    en="Step 3 · Numerically assert bias reduction against raw E(1)",
                                ),
                                explanation=BiText(
                                    es="El script en `qiskit.quantum_info` verifica que tanto Rich2 como el ajuste exponencial reducen estrictamente el error absoluto |1 - E| respecto al circuito sin mitigar E(1), cuantificando además la varianza extra Λ₂² = 2.5.",
                                    en="The `qiskit.quantum_info` script asserts that both Rich2 and the exponential fit strictly lower absolute error |1 - E| relative to raw E(1), while reporting the 2.5× variance inflation factor.",
                                ),
                                equation=r"|1 - E_{\text{exp}}(0)| < |1 - E_{\text{Rich2}}(0)| < |1 - E(1)|, \qquad \Lambda_2^2 = 2.5",
                            ),
                        ],
                        result=BiText(
                            es="Richardson reduce el error sistemático por órdenes de magnitud y el ajuste exponencial recupera el valor exacto +1.0000 bajo decaimiento depolarizante puro, pagando una varianza Λ₂² = 2.5.",
                            en="Richardson cuts systematic bias sharply and the exponential fit recovers +1.0000 under pure depolarizing decay, at a 2.5× variance inflation factor.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import DensityMatrix, Kraus, Pauli\n\n"
                            "p = 0.05\n"
                            "paulis = [Pauli(s).to_matrix() for s in ['I', 'X', 'Y', 'Z']]\n"
                            "kraus_ops = [\n"
                            "    (math.sqrt(1.0 - 15.0 * p / 16.0) if (i == 0 and j == 0) else math.sqrt(p / 16.0)) * np.kron(P1, P2)\n"
                            "    for i, P1 in enumerate(paulis)\n"
                            "    for j, P2 in enumerate(paulis)\n"
                            "]\n"
                            "dep_chan = Kraus(kraus_ops)\n"
                            "obs = Pauli('ZZ')\n\n"
                            "def eval_folded(lam):\n"
                            "    qc_h = QuantumCircuit(2)\n"
                            "    qc_h.h(0)\n"
                            "    qc_cx = QuantumCircuit(2)\n"
                            "    qc_cx.cx(0, 1)\n"
                            "    dm = DensityMatrix.from_label('00').evolve(qc_h)\n"
                            "    for _ in range(lam):\n"
                            "        dm = dm.evolve(qc_cx).evolve(dep_chan, [0, 1])\n"
                            "    return float(dm.expectation_value(obs).real)\n\n"
                            "e1 = eval_folded(1)\n"
                            "e3 = eval_folded(3)\n"
                            "e5 = eval_folded(5)\n\n"
                            "rich2 = (3.0 * e1 - e3) / 2.0\n"
                            "rich3 = (15.0 * e1 - 10.0 * e3 + 3.0 * e5) / 8.0\n"
                            "exp_fit = e1 * math.sqrt(e1 / e3)\n\n"
                            "err_raw = abs(1.0 - e1)\n"
                            "err_rich2 = abs(1.0 - rich2)\n"
                            "err_exp = abs(1.0 - exp_fit)\n"
                            "assert err_rich2 < err_raw, f'Rich2 err {err_rich2} >= raw {err_raw}'\n"
                            "assert err_exp < err_raw, f'Exp err {err_exp} >= raw {err_raw}'\n\n"
                            "lam2_var = (3.0 / 2.0) ** 2 + (-1.0 / 2.0) ** 2\n"
                            "print(f'E(1)={e1:.4f}, E(3)={e3:.4f}, E(5)={e5:.4f}')\n"
                            "print(f'Rich2={rich2:.4f}, Rich3={rich3:.4f}, Exp={exp_fit:.4f}, VarFactor={lam2_var:.2f}')\n"
                            "print('ZNE_RICHARDSON_EXP_OK')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Desacoplamiento Dinámico (DD) y Trampas Críticas en Mitigación y Escalado HPC",
                        en="4. Dynamical Decoupling (DD) & Critical Pitfalls in Mitigation & HPC Scaling",
                    ),
                    body=BiText(
                        es=(
                            "Antes incluso de aplicar ZNE o PEC, los compiladores de producción suprimen el desfase coherente de qubits inactivos (*idle*) mediante **Desacoplamiento Dinámico (DD)** sin gastar *shots* adicionales. En un circuito plano con capas de distinta duración, muchos qubits esperan ociosos durante cientos de nanosegundos acumulando error de fase $\\exp(-i\\delta\\omega t Z)$ por deriva de frecuencia o acoplamiento residual $ZZ$ con vecinos. Insertar secuencias balanceadas de pulsos $\\pi$ en las ventanas `delay` de OpenQASM 3, como **CPMG** ($\\tau/2 - X - \\tau - X - \\tau/2$) o **XY4** ($\\tau/2 - X - \\tau - Y - \\tau - X - \\tau - Y - \\tau/2$), invierte periódicamente el signo de la interacción parásita $Z \\mapsto -Z$ como un eco de espín y la promedia a cero a primer orden (siempre acotado por la relajación energética irreversible $T_2 \\le 2T_1$).\n\n"
                            "**Cuatro trampas fundamentales al combinar QEM y simulación HPC:**\n"
                            "1. **Colapso por saturación y extrapolación lineal en ruido alto**: cuando el ruido total del circuito ya atenuó el observable hacia la mezcla máxima ($E(\\lambda) \\approx A e^{-c\\lambda}$ plano cerca de $0$), la extrapolación lineal o polinomial de grado alto amplifica el ruido muestral y produce estimaciones absurdas fuera del espectro físico $[-1, +1]$ del observable.\n"
                            "2. **Muro de varianza $\\gamma^2$**: tanto en ZNE ($\\sum \\gamma_j^2$) como en PEC ($\\gamma_{\\text{tot}}^2 = \\exp(4\\bar{\\varepsilon} L n)$), eliminar el sesgo no es gratuito; si el presupuesto de *shots* no crece proporcionalmente a $\\gamma^2$, las barras de error destruyen toda señal útil.\n"
                            "3. **Confundir observables con *bitstrings* individuales**: ZNE y PEC reconstruyen valores esperados estadísticos $\\langle O \\rangle$ combinando múltiples circuitos, pero **no producen *bitstrings* individuales limpios**. Por ello QEM acelera algoritmos variacionales o de dinámica hamiltoniana (VQE, QAOA, evolución Trotter), pero no sustituye a QEC en algoritmos de salida única como Shor o estimación de fase.\n"
                            "4. **Sesgo por truncamiento de $\\chi$ y cuello de latencia QPU-HPC**: en benchmarks frente a redes tensoriales MPS, fijar una dimensión de enlace $\\chi$ demasiado pequeña trunca el entrelazamiento produciendo curvas aparentemente suaves pero físicamente falsas; paralelamente, en flujos QPU+GPU, enviar circuitos uno a uno sin empaquetamiento por lotes (*batching*) hace que la latencia de red clásica eclipse la computación cuántica."
                        ),
                        en=(
                            "Even before invoking ZNE or PEC, production compilers suppress coherent low-frequency dephasing on idle qubits via **Dynamical Decoupling (DD)** at zero extra shot overhead. Whenever parallel circuit layers finish unevenly across the chip, idle qubits sit in hardware `delay` windows for hundreds of nanoseconds accumulating coherent phase drift $\\exp(-i\\delta\\omega t Z)$ and spectator $ZZ$ crosstalk with active neighbors. Scheduling balanced $\\pi$-pulse echo trains inside OpenQASM 3 `delay` slots, such as **CPMG** ($\\tau/2 - X - \\tau - X - \\tau/2$) or **XY4** ($\\tau/2 - X - \\tau - Y - \\tau - X - \\tau - Y - \\tau/2$), periodically reverses the sign of parasitic interactions ($Z \\mapsto -Z$) like a spin echo to refocus low-frequency dephasing to first order (always bounded physically by irreversible energy relaxation $T_2 \\le 2T_1$).\n\n"
                            "**Four critical pitfalls when engineering QEM and hybrid HPC pipelines:**\n"
                            "1. **High-noise saturation and linear ZNE overshoot**: once total circuit error volume drives the noisy signal $E(\\lambda) \\approx A e^{-c\\lambda}$ into the flat saturation tail near zero (maximal mixing), linear or high-degree polynomial extrapolation amplifies finite-shot noise and produces unphysical estimates outside the observable's eigenvalue bounds $[-1, +1]$.\n"
                            "2. **The $\\gamma^2$ variance wall**: whether via ZNE weights ($\\sum \\gamma_j^2$) or PEC quasiprobabilities ($\\gamma_{\\text{tot}}^2 = \\exp(4\\bar{\\varepsilon} L n)$), bias removal is never free; failing to scale measurement shot budgets proportionally to $\\gamma^2$ leaves statistical error bars larger than the physical signal being estimated.\n"
                            "3. **Expectation-value vs. bitstring fallacy**: ZNE and PEC reconstruct ensemble expectation values $\\langle O \\rangle$ across weighted circuit variants, **not fault-free individual shot bitstrings**. Consequently, QEM empowers Hamiltonian expectation workflows (Trotter dynamics, VQE, QAOA), whereas single-shot integer-readout algorithms such as Shor's factoring or phase estimation still require full active QEC.\n"
                            "4. **MPS truncation bias and QPU-HPC latency walls**: when benchmarking against tensor networks, undersizing the bond dimension $\\chi$ artificially truncates entanglement and produces deceptively smooth but physically biased curves; meanwhile, unbatched QPU-GPU round-trips stall hybrid SQD workflows on classical network latency."
                        ),
                    ),
                    equations=[
                        r"\text{XY4}: \; \frac{\tau}{2} - X - \tau - Y - \tau - X - \tau - Y - \frac{\tau}{2}, \qquad T_2 \le 2 T_1",
                        r"\operatorname{Var}(\hat{O}_{\text{QEM}}) \propto \gamma^2 \cdot \frac{\sigma_O^2}{N_{\text{shots}}}",
                    ],
                    callout=BiText(
                        es="Nunca juzgues el éxito de ZNE solo porque E_ZNE(0) parezca cercano al valor ideal si la barra de error amplificada por Λ_ZNE supera el tamaño de la señal física.",
                        en="Never judge ZNE solely by E_ZNE(0) point accuracy without reporting the amplified uncertainty bar scaled by Λ_ZNE.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-mitigation-shots",
                        prompt=BiText(
                            es="Aumentas la profundidad de un circuito para PEC y su factor de sobrecarga sube a γ = 4.0. ¿Aproximadamente cuántas veces MÁS shots necesita el procesador para mantener la misma precisión estadística?",
                            en="Doubling circuit size pushes your PEC overhead factor to γ = 4.0. Roughly how many MORE measurement shots are required to retain the same statistical precision?",
                        ),
                        options=[
                            BiText(
                                es="4× más shots escalando linealmente con el factor γ de normalización cuasiprobabilística",
                                en="4× more shots scaling linearly with the quasiprobability normalization gamma factor",
                            ),
                            BiText(
                                es="Los mismos shots porque el estimador PEC no tiene sesgo estadístico ni varianza extra",
                                en="The same shot count because PEC estimators have zero bias and zero variance inflation",
                            ),
                            BiText(
                                es="16× más shots porque la varianza escala como γ² = 16",
                                en="16× more shots because estimator variance grows as γ² = 16",
                            ),
                        ],
                        correct_index=2,
                        misconception_tag="shot-noise",
                        explanation=BiText(
                            es="La varianza de Monte Carlo crece con la norma L1 al cuadrado γ² = (∑|η_i|)² = 16, obligando a tomar ~γ² veces más muestras.",
                            en="Quasi-probability estimator variance inflates by γ² = 16, requiring 16× more shots for the same error bar.",
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="ghz3",
                title=BiText(
                    es="Simular ZNE Manual: Plegado de Puertas G·G†·G con Ruido",
                    en="Simulate Manual ZNE: Gate Folding G·G†·G under Noise",
                ),
                instructions=BiText(
                    es="En Circuit Studio activa el Modelo de Ruido sobre `ghz3` (λ=1), luego añade un par CNOT+CNOT redundante (λ=3) y compara cómo decae la fidelidad para proyectar la extrapolación a λ=0.",
                    en="Enable Noise on `ghz3` (λ=1), insert a redundant CNOT+CNOT canceling pair (noise factor λ=3), and measure fidelity decay to observe zero-noise extrapolation toward λ=0.",
                ),
                default_noise_enabled=True,
                missions=[
                    LabMission(
                        id="mission-zne-noisy-ghz",
                        title=BiText(
                            es="Misión POE: Observa cómo amplificar profundidad reduce fidelidad en ZNE",
                            en="POE Mission: Observe Noise Amplification Scaling for ZNE",
                        ),
                        poe_predict_prompt=BiText(
                            es="Al mantener el circuito lógico de `ghz3` idéntico (`G`) pero multiplicar las puertas físicas usando identidades `CX·CX = I` (factor λ=3) bajo ruido de hardware, ¿qué ocurre con la fidelidad clásica respecto a λ=1?",
                            en="Keeping the logical `ghz3` operation unchanged while tripling noisy gate layers via canceling pairs `CX·CX = I` (noise scale λ=3), what happens to fidelity compared to λ=1?",
                        ),
                        poe_predict_options=[
                            BiText(es="La fidelidad cae progresivamente con λ, permitiendo ajustar f(λ) hacia λ→0", en="Fidelity drops cleanly with λ, giving data points to extrapolate λ→0"),
                            BiText(es="La fidelidad sube porque dos errores consecutivos siempre se cancelan entre sí", en="Fidelity improves because consecutive noisy CNOT errors cancel cleanly"),
                            BiText(es="La fidelidad permanece invariable al no cambiar la unitaria ideal total", en="Fidelity stays identical because the net ideal unitary has not changed"),
                            BiText(es="La pureza del estado retorna a 1.0 gracias al plegado algebraico de Pauli", en="State purity returns to 1.0 via algebraic gate folding symmetry"),
                        ],
                        poe_predict_correct=0,
                        goal=BiText(
                            es="Activa el Modelo de Ruido sobre `ghz3`, anota la Fidelidad Clásica (λ=1) y verifica que cae debajo de 0.99 al simular ruido físico.",
                            en="Run `ghz3` with the Physical Noise Model enabled and verify Classical Fidelity drops below 0.99 cleanly under realistic hardware noise.",
                        ),
                        verify_kind="circuit_noisy",
                        verify_params={"require_noise": True, "max_fidelity": 0.99},
                        explain_prompt=BiText(
                            es="¿Por qué ZNE falla si el ruido de partida ya saturó hacia mezcla uniforme (fidelidad ≈ 1/2ⁿ)? Porque la curva f(λ) se aplana y la extrapolación explota en varianza.",
                            en="Why does ZNE fail once baseline noise approaches uniform mixing (1/2ⁿ)? Because f(λ) flattens out, blowing up variance during extrapolation.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-qem-vs-qec",
                    prompt=BiText(
                        es="¿Por qué la mitigación de errores (ZNE/PEC) no reemplaza a QEC para algoritmos profundos a gran escala como Shor?",
                        en="Why can error mitigation (ZNE/PEC) not replace QEC for deep large-scale algorithms like Shor?",
                    ),
                    options=[
                        BiText(
                            es="Porque ZNE está limitada matemáticamente a sistemas hamiltonianos de 1 o 2 qubits sin entrelazamiento",
                            en="Because ZNE is algebraically limited to single- or two-qubit unentangled Hamiltonian systems",
                        ),
                        BiText(
                            es="Porque QEC protege información lógica continuamente sin requerir ninguna medición física de síndrome",
                            en="Because QEC preserves logical quantum states continuously without performing any syndrome measurements",
                        ),
                        BiText(
                            es="Porque PEC viola la linealidad de los superoperadores cuánticos y la conservación física de la traza",
                            en="Because PEC breaks linearity of quantum superoperators and violates physical trace preservation",
                        ),
                        BiText(
                            es="Porque la sobrecarga de muestreo crece exponencialmente con el ruido",
                            en="Because sampling overhead grows exponentially with circuit noise volume",
                        ),
                    ],
                    correct_index=3,
                    misconception_tag="shot-noise",
                    explanation=BiText(
                        es="A medida que crece la profundidad y el número de qubits, γ^(2N) explota exponencialmente; solo QEC suprime errores activamente durante el cómputo.",
                        en="As circuit depth and qubit count scale, γ^(2N) blows up exponentially; only active QEC scales to fault tolerance.",
                    ),
                    tier2_prompt=BiText(
                        es="¿Qué relación liga el factor de amplificación γ (y varianza γ²) con la profundidad/tamaño del circuito bajo QEM?",
                        en="What scaling law links sampling overhead γ² to circuit volume (depth × width) under quantum error mitigation?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Crece exponencialmente como ~exp(2 · N_gates · ε) porque cada capa ruidosa multiplica γ por (1 + 2ε), exigiendo γ² shots",
                            en="It grows exponentially as ~exp(2 · N_gates · ε) because every noisy layer multiplies γ by (1 + 2ε), needing γ² shots",
                        ),
                        BiText(
                            es="Decae polinómicamente como 1/N_gates al promediarse el ruido entre todos los qubits paralelos",
                            en="It shrinks polynomially as 1/N_gates as parallel noise self-averages across qubits",
                        ),
                        BiText(
                            es="Permanece constante γ = 1 siempre que se ejecute Zero-Noise Extrapolation polinómica de grado 2",
                            en="It stays fixed at γ = 1 whenever quadratic polynomial Zero-Noise Extrapolation is used",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="A diferencia de QEC (umbral exponencialmente favorable con distancia d polinómica), QEM no reduce entropía física por ciclo sino que compensa sesgo a costa de varianza exponencial.",
                        en="Unlike QEC which actively pumps entropy out per cycle, QEM trades systematic bias for exponentially growing shot variance γ².",
                    ),
                ),
                QuizQuestion(
                    id="q2-pauli-twirling",
                    prompt=BiText(
                        es="¿Qué logra el Pauli Twirling antes de aplicar ZNE o PEC?",
                        en="What does Pauli Twirling achieve before applying ZNE or PEC?",
                    ),
                    options=[
                        BiText(
                            es="Convierte errores coherentes en canales estocásticos simples de Pauli",
                            en="Averages coherent gate drifts into simpler stochastic Pauli channels",
                        ),
                        BiText(
                            es="Prolonga físicamente el tiempo de relajación energética T1 de las uniones superconductoras del chip",
                            en="Physically extends superconducting T1 energy relaxation lifetimes across the chip hardware",
                        ),
                        BiText(
                            es="Reduce a la mitad el número de qubits lógicos requeridos por el algoritmo antes del routing SABRE",
                            en="Compresses logical register width by half prior to SABRE topological circuit routing",
                        ),
                        BiText(
                            es="Traduce directamente circuitos OpenQASM 3 hacia instrucciones binarias nativas de controlador FPGA",
                            en="Compiles OpenQASM 3 source code directly into binary FPGA controller instructions",
                        ),
                    ],
                    correct_index=0,
                    misconception_tag="purity-vs-trace",
                    explanation=BiText(
                        es="Los errores coherentes se acumulan cuadráticamente y rompen la extrapolación simple; twirling los vuelve ruido Pauli estocástico modelable.",
                        en="Coherent errors drift unpredictably; randomized Pauli twirling shapes noise into clean Pauli channels.",
                    ),
                    tier2_prompt=BiText(
                        es="¿Por qué eliminar las coherencias fuera de la diagonal del canal de ruido es crucial antes de calibrar un modelo Pauli-Lindblad para PEC?",
                        en="Why is eliminating off-diagonal coherent terms crucial before learning a Pauli-Lindblad noise model for PEC?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque los errores coherentes impiden ejecutar mediciones proyectivas en la base computacional Z",
                            en="Because coherent errors prevent executing projective measurements in the computational Z basis",
                        ),
                        BiText(
                            es="Porque un canal diagonal de Pauli factoriza en generadores conmutativos exp(∑ λ_k L_{P_k}) y escala linealmente en profundidad",
                            en="Because a diagonal stochastic Pauli channel factorizes into commuting generators exp(∑ λ_k L_{P_k}) with linear depth scaling",
                        ),
                        BiText(
                            es="Porque el twirling reduce automáticamente la norma L1 de cuasiprobabilidad a γ = 1 sin costo de shots",
                            en="Because twirling automatically lowers the quasiprobability L1 norm to γ = 1 with zero shot overhead",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Solo tras promediar las coherencias fuera de la diagonal el ruido queda representado exactamente como un canal de Pauli disperso invertible mediante tasas λ_k >= 0.",
                        en="Only after averaging off-diagonal coherences does gate noise reduce to a sparse Pauli channel cleanly inverted via rates λ_k >= 0.",
                    ),
                ),
                QuizQuestion(
                    id="q3-m3-readout",
                    prompt=BiText(
                        es="¿Qué problema específico resuelve el algoritmo M3 (Matrix-free Measurement Mitigation) en comparación con invertir la matriz completa de confusión 2ⁿ × 2ⁿ?",
                        en="What scaling obstacle does M3 (Matrix-free Measurement Mitigation) solve compared to inverting a full 2ⁿ × 2ⁿ readout confusion matrix?",
                    ),
                    options=[
                        BiText(
                            es="Corrige automáticamente la relajación física T2 y la diafonía ZZ durante puertas de 2 qubits",
                            en="Automatically cancels physical T2 dephasing and ZZ crosstalk across 2Q entangling gates",
                        ),
                        BiText(
                            es="Reemplaza todas las puertas CNOT del circuito por puertas SWAP reduciendo la profundidad física",
                            en="Replaces all CNOT couplings with SWAPs minimizing compiled physical circuit depth",
                        ),
                        BiText(
                            es="Resuelve únicamente en el subespacio de bitstrings observados",
                            en="Operates strictly on the subspace of observed shot bitstrings",
                        ),
                        BiText(
                            es="Elimina la necesidad de calibrar tasas de error de lectura individuales de los qubits del chip",
                            en="Eliminates the need to calibrate per-qubit readout assignment error rates on hardware",
                        ),
                    ],
                    correct_index=2,
                    misconception_tag="little-endian",
                    explanation=BiText(
                        es="A partir de ~20 qubits una matriz 2ⁿ×2ⁿ ya no cabe en memoria; M3 restringe el sistema lineal al subespacio observado en los shots.",
                        en="Past ~20 qubits a 2ⁿ×2ⁿ calibration matrix explodes; M3 solves the readout system cleanly inside the sampled bitstring subspace.",
                    ),
                    tier2_prompt=BiText(
                        es="¿Por qué la dimensión del sistema lineal que resuelve M3 permanece manejable en RAM clásica incluso para procesadores de 100+ qubits?",
                        en="Why does the linear system solved by M3 stay tractable in classical RAM even on 100+ qubit processors?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque el número de bitstrings únicos observados está acotado por N_shots (y vecindades Hamming), usando resolución iterativa matrix-free sin construir 2ⁿ×2ⁿ",
                            en="Because unique observed bitstrings are bounded by N_shots (plus bounded Hamming neighbors) and solved via matrix-free Krylov iteration",
                        ),
                        BiText(
                            es="Porque M3 asume que toda medición cuántica colapsa únicamente sobre los estados |0...0⟩ y |1...1⟩",
                            en="Because M3 assumes every quantum readout collapses strictly onto |0...0⟩ and |1...1⟩",
                        ),
                        BiText(
                            es="Porque los errores de lectura en hardware real decaen exactamente como 2⁻ⁿ al aumentar n",
                            en="Because hardware readout errors shrink exponentially as 2⁻ⁿ with increasing qubit count n",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Incluso si 2¹⁰⁰ es astronómico, 10⁴ o 10⁵ shots solo visitan a lo sumo ese orden de bitstrings distintos; M3 evalúa productos matriz-vector sobre ese soporte disperso.",
                        en="Even though 2¹⁰⁰ is astronomical, 10⁴ to 10⁵ shots populate at most that many distinct bitstrings; M3 evaluates matrix-vector products strictly on that sparse support.",
                    ),
                ),
                QuizQuestion(
                    id="q4-dynamical-decoupling",
                    prompt=BiText(
                        es="¿Qué técnica simple inserta secuencias simétricas de pulsos X/Y (ej. XY4) durante los tiempos muertos (idle) de qubits que esperan que otros terminen su puerta?",
                        en="Which low-overhead error suppression technique inserts symmetric X/Y pulse sequences (e.g., XY4) onto idle qubits waiting during parallel layers?",
                    ),
                    options=[
                        BiText(
                            es="Dynamical Decoupling (DD) cancelando deriva Z/ZZ sin shots extra",
                            en="Dynamical Decoupling (DD) refocussing Z/ZZ drift at zero extra shots",
                        ),
                        BiText(
                            es="Codificación Superdensa enviando dos bits clásicos por cada pulso de microondas de control",
                            en="Superdense Coding packing two classical control bits into every microwave control pulse",
                        ),
                        BiText(
                            es="Transformada Cuántica de Fourier inversa insertada automáticamente tras cada puerta Z virtual",
                            en="Inverse Quantum Fourier Transform automatically inserted after every virtual Z gate",
                        ),
                        BiText(
                            es="Tomografía completa de procesos de orden cuadrático ejecutada antes de cada medición final",
                            en="Full quadratic-order process tomography executed prior to every terminal readout layer",
                        ),
                    ],
                    correct_index=0,
                    misconception_tag="t1-t2-decoherence",
                    explanation=BiText(
                        es="DD aplica inversiones rápidas tipo eco de espín (X-I-X o XY4) en tiempos inactivos para promediar a cero las interacciones Z parásitas con vecinos/entorno.",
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
                        BiText(
                            es="Sustituir haces láser estabilizados en vacío por cables USB síncronos de control clásico",
                            en="Replacing stabilized laser beams in ultra-high vacuum with synchronous classical USB cables",
                        ),
                        BiText(
                            es="Decodificación QEC, recuperación de simetrías SQD y mitigación",
                            en="Real-time QEC decoding, SQD symmetry recovery & noise mitigation",
                        ),
                        BiText(
                            es="Dibujar esferas de Bloch manuales individuales para circuitos entrelazados de >100 qubits",
                            en="Manually plotting individual single-qubit Bloch arrows on entangled >100-qubit circuits",
                        ),
                        BiText(
                            es="Ejecutar compilación de OpenQASM 2 sin restricciones de topología ni errores de lectura",
                            en="Running legacy OpenQASM 2 compilation without hardware topology or readout constraints",
                        ),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Las QPUs aportan muestreo de estados cuánticos fuertemente correlacionados mientras los supercomputadores GPU limpian ruido, decodifican síndromes y resuelven subespacios exactos.",
                        en="QPUs sample classically hard distributions while coupled GPUs decode syndromes, recover symmetries, and diagonalize subspaces (SQD).",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-sw-zne-richardson",
                    prompt=BiText(
                        es="En ZNE con dos puntos $\\lambda_1 = 1$ y $\\lambda_2 = {lam2}$, mides un observable con valores crudos $E(1) = {e1}$ y $E({lam2}) = {e2}$. Calcula el valor extrapolado mediante la fórmula lineal de Richardson $E_{{\\text{{ZNE}}}}(0) = \\frac{{\\lambda_2 E(1) - E(\\lambda_2)}}{{\\lambda_2 - 1}}$.",
                        en="In two-point ZNE at noise scales $\\lambda_1 = 1$ and $\\lambda_2 = {lam2}$, you measure raw expectations $E(1) = {e1}$ and $E({lam2}) = {e2}$. Compute the linear Richardson extrapolated value $E_{{\\text{{ZNE}}}}(0) = \\frac{{\\lambda_2 E(1) - E(\\lambda_2)}}{{\\lambda_2 - 1}}$.",
                    ),
                    unit="",
                    numeric_answer=0.98,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$E_{{\\text{{ZNE}}}}(0) = \\frac{{{lam2} \\cdot {e1} - {e2}}}{{{lam2} - 1}}$",
                        en="$E_{{\\text{{ZNE}}}}(0) = \\frac{{{lam2} \\cdot {e1} - {e2}}}{{{lam2} - 1}}$",
                    ),
                    explanation=BiText(
                        es="Los pesos de Lagrange de Richardson para $\\lambda_1 = 1$ y $\\lambda_2 = {lam2}$ cancelan el término lineal de error, evaluándose como $({lam2} \\cdot {e1} - {e2}) / ({lam2} - 1)$.",
                        en="Richardson Lagrange weights at $\\lambda_1 = 1$ and $\\lambda_2 = {lam2}$ cancel the linear error bias, evaluating to $({lam2} \\cdot {e1} - {e2}) / ({lam2} - 1)$.",
                    ),
                    misconception_tag="shot-noise",
                    variants=[
                        NumericVariant(params={"lam2": 3, "e1": 0.92, "e2": 0.80}, numeric_answer=0.98),
                        NumericVariant(params={"lam2": 3, "e1": 0.88, "e2": 0.72}, numeric_answer=0.96),
                        NumericVariant(params={"lam2": 5, "e1": 0.90, "e2": 0.58}, numeric_answer=0.98),
                    ],
                ),
                NumericQuestion(
                    id="num-sw-pec-shot-overhead",
                    prompt=BiText(
                        es="Un circuito tiene $L = {layers}$ capas ruidosas idénticas, cada una con factor de sobrecarga cuasiprobabilística PEC $\\gamma_0 = {g0}$. Si la ejecución sin mitigar requiere $N_0 = {n0}$ *shots* para alcanzar la precisión deseada, ¿cuántos *shots* totales requiere PEC según la fórmula $N_{{\\text{{PEC}}}} = N_0 \\cdot \\gamma_0^{{2L}}$?",
                        en="A circuit has $L = {layers}$ identical noisy layers, each with PEC quasiprobability overhead $\\gamma_0 = {g0}$. If an unmitigated run requires $N_0 = {n0}$ shots for target precision, how many total shots does PEC require via $N_{{\\text{{PEC}}}} = N_0 \\cdot \\gamma_0^{{2L}}$?",
                    ),
                    unit="shots",
                    numeric_answer=20736.0,
                    tolerance=1.0,
                    formula_hint=BiText(
                        es="$N_{{\\text{{PEC}}}} = {n0} \\cdot {g0}^{{2 \\cdot {layers}}}$",
                        en="$N_{{\\text{{PEC}}}} = {n0} \\cdot {g0}^{{2 \\cdot {layers}}}$",
                    ),
                    explanation=BiText(
                        es="El factor total es $\\gamma_{{\\text{{tot}}}} = {g0}^{{{layers}}}$ y la varianza escala con el cuadrado $\\gamma_{{\\text{{tot}}}}^2 = {g0}^{{2 \\cdot {layers}}}$, multiplicando los ${n0}$ shots base.",
                        en="The cumulative overhead is $\\gamma_{{\\text{{tot}}}} = {g0}^{{{layers}}}$ and shot variance scales as $\\gamma_{{\\text{{tot}}}}^2 = {g0}^{{2 \\cdot {layers}}}$, multiplying the ${n0}$ baseline shots.",
                    ),
                    misconception_tag="shot-noise",
                    variants=[
                        NumericVariant(params={"g0": 1.2, "layers": 2, "n0": 10000}, numeric_answer=20736.0),
                        NumericVariant(params={"g0": 1.5, "layers": 2, "n0": 1600}, numeric_answer=8100.0),
                        NumericVariant(params={"g0": 1.25, "layers": 2, "n0": 4096}, numeric_answer=10000.0),
                    ],
                ),
                NumericQuestion(
                    id="num-sw-hpc-statevector-gib",
                    prompt=BiText(
                        es="Un simulador distribuido de vector de estado almacena $2^n$ amplitudes en doble precisión `complex128` ($16$ bytes por amplitud). Para $n = {n}$ qubits, ¿cuántos gibibytes ($\\text{{GiB}} = 2^{{30}}$ bytes) de memoria RAM/VRAM requiere el vector completo $M = 16 \\cdot 2^{{n - 30}}$?",
                        en="A distributed statevector simulator stores $2^n$ amplitudes in double-precision `complex128` ($16$ bytes per amplitude). For $n = {n}$ qubits, how many gibibytes ($\\text{{GiB}} = 2^{{30}}$ bytes) of RAM/VRAM does the full statevector require via $M = 16 \\cdot 2^{{n - 30}}$?",
                    ),
                    unit="GiB",
                    numeric_answer=16.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$M = 16 \\cdot 2^{{{n} - 30}}\\;\\text{{GiB}}$",
                        en="$M = 16 \\cdot 2^{{{n} - 30}}\\;\\text{{GiB}}$",
                    ),
                    explanation=BiText(
                        es="Como $1\\,\\text{{GiB}} = 2^{{30}}$ bytes y cada amplitud `complex128` ocupa $16 = 2^4$ bytes, el vector ocupa $16 \\cdot 2^{{{n} - 30}}$ GiB.",
                        en="Since $1\\,\\text{{GiB}} = 2^{{30}}$ bytes and each `complex128` amplitude takes $16 = 2^4$ bytes, the statevector requires $16 \\cdot 2^{{{n} - 30}}$ GiB.",
                    ),
                    variants=[
                        NumericVariant(params={"n": 30}, numeric_answer=16.0),
                        NumericVariant(params={"n": 32}, numeric_answer=64.0),
                        NumericVariant(params={"n": 34}, numeric_answer=256.0),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Evidence for the utility of quantum computing before fault tolerance",
                    authors_or_org="Y. Kim et al. / IBM Quantum (Nature)",
                    year=2023,
                    url="https://www.nature.com/articles/s41586-023-06096-3",
                ),
                Reference(
                    title="Probabilistic Error Cancellation with Sparse Pauli-Lindblad Models",
                    authors_or_org="E. van den Berg, Z. K. Minev, A. Kandala, K. Temme (Nature Physics)",
                    year=2023,
                    url="https://www.nature.com/articles/s41567-023-02042-2",
                ),
                Reference(
                    title="Scalable Mitigation of Measurement Errors on Quantum Computers (M3)",
                    authors_or_org="P. D. Nation, H. Kang, N. Sundaresan, J. M. Gambetta (PRX Quantum)",
                    year=2021,
                    url="https://arxiv.org/abs/2108.12518",
                ),
            ],
            tags=["error-mitigation", "zne", "pec", "hpc-quantum", "pauli-twirling", "m3"],
        ),
    ],
)
