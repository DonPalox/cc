"""Specialization 4: Quantum Software, Compilation & Error Mitigation."""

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
        en="Clifford+T synthesis (Solovay–Kitaev vs. Gridsynth), SABRE routing, ZNE/PEC/M3, OpenQASM 3 / QIR & HPC-Quantum",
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
                es="Solovay–Kitaev O(log^c(1/ε)) frente a síntesis exacta 1Q Gridsynth O(log(1/ε)), inserción de SWAPs con SABRE y arquitectura de pases en Qiskit / QIR.",
                en="Solovay–Kitaev O(log^c(1/ε)) vs. exact 1Q Gridsynth O(log(1/ε)), SABRE SWAP routing on heavy-hex topologies, and Qiskit / QIR compiler passes.",
            ),
            difficulty="intermediate",
            estimated_minutes=45,
            prerequisites=["prog-qiskit2-primitives"],
            learning_objectives=[
                BiText(
                    es="Distinguir la cota general de Solovay–Kitaev O(log^c(1/ε)) del óptimo 1Q O(log(1/ε)) de Ross–Selinger (Gridsynth) y minimizar T-count.",
                    en="Distinguish Solovay–Kitaev's general O(log^c(1/ε)) bound from Ross–Selinger (Gridsynth) O(log(1/ε)) 1Q optimality while minimizing T-count.",
                ),
                BiText(
                    es="Entender el algoritmo SABRE de mapeo/routing para grafos de conectividad limitada.",
                    en="Understand SABRE qubit layout and SWAP routing on constrained coupling graphs.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. De Puertas Continuas a Clifford+T (Solovay–Kitaev vs. Gridsynth) y Routing Físico",
                        en="1. Continuous Rotations to Clifford+T (Solovay–Kitaev vs. Gridsynth) & Physical Routing",
                    ),
                    body=BiText(
                        es="En procesadores tolerantes a fallos, no podemos ejecutar rotaciones continuas arbitrarias $R_z(\\theta)$ de forma transversal: deben aproximarse con secuencias discretas de `{H, S, CNOT, T}`. Históricamente, el **Teorema de Solovay–Kitaev** demostró que cualquier puerta en $SU(d)$ puede aproximarse con precisión $\\epsilon$ en profundidad polilogarítmica $O(\\log^c(1/\\epsilon))$ ($c \\approx 3.97$ originalmente, mejorado hasta $\\approx 1.44$). Para rotaciones de **1 qubit** $R_z(\\theta)$ sin ancillas, algoritmos algebraicos exactos como **Ross–Selinger (`gridsynth`)** alcanzan hoy el óptimo absoluto **$O(\\log(1/\\epsilon))$** puertas $T$. En chips NISQ/tempranos, además, el transpilador ejecuta heurísticas como **SABRE** (*SWAP-based Bidirectional Heuristic Search*) para rutear interacciones lógicas sobre grafos restrictivos como *heavy-hex* insertando el mínimo número de SWAPs.",
                        en="Fault-tolerant processors cannot run continuous $R_z(\\theta)$ rotations directly: they must approximate them using discrete `{H, S, CNOT, T}` sequences. Historically, the **Solovay–Kitaev Theorem** proved any gate in $SU(d)$ is approximable to error $\\epsilon$ using polylogarithmic gate count $O(\\log^c(1/\\epsilon))$ ($c \\approx 3.97$ originally, improved to $\\approx 1.44$). For ancilla-free **single-qubit** $R_z(\\theta)$ synthesis, number-theoretic algorithms like **Ross–Selinger (`gridsynth`)** now achieve the information-theoretic optimum **$O(\\log(1/\\epsilon))$** $T$-count. On restricted hardware graphs (such as *heavy-hex*), transpilers also invoke **SABRE** bidirectional search to minimize inserted SWAP gates and 2-qubit noise.",
                    ),
                    equations=[
                        r"\text{Solovay–Kitaev: } O(\log^c(1/\epsilon)) \quad \text{vs.} \quad \text{Ross–Selinger Gridsynth (1Q exacto): } O\!\left(\log(1/\epsilon)\right)",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Teorema de Gottesman–Knill y Stack de Compilación (OpenQASM 3 / QIR)",
                        en="2. Gottesman–Knill Theorem & Compiler IR Stack (OpenQASM 3 / QIR)",
                    ),
                    body=BiText(
                        es="El Teorema de **Gottesman–Knill** demuestra que cualquier circuito solo de compuertas Clifford (`H, S, CNOT`) puede simularse en tiempo polinomial clásico (base del simulador **Stim**). De ahí que el costo crítico de un compilador tolerante a fallos sea minimizar las puertas **no-Clifford ($T$)** (el *T-count*). A nivel industrial, lenguajes intermedios como **OpenQASM 3** y **QIR** (basado en LLVM) optimizan bloques híbridos clásicos/cuánticos antes de bajar a pulsos.",
                        en="The **Gottesman–Knill Theorem** proves Clifford-only circuits (`H, S, CNOT`) are efficiently simulable on classical computers (powering **Stim**), making non-Clifford **$T$-count** and $T$-depth the true fault-tolerant compiler bottlenecks. Modern toolchains lower hybrid circuits through **OpenQASM 3** or LLVM-based **QIR** IR layers prior to pulse scheduling.",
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
                            es="Un circuito GHZ de 5 qubits pide `cx(0,4)` sobre una línea física 0–1–2–3–4 de vecinos cercanos. Si `optimization_level=0` usa mapeo trivial frente a `level=3` (layout + SABRE + cancelación KAK), ¿qué pasará?",
                            en="A 5-qubit circuit includes `cx(0,4)` on a nearest-neighbor linear chain 0–1–2–3–4. Compared against `optimization_level=0`, what does `optimization_level=3` (layout + SABRE + KAK) change?",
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
                        verify_kind="manual_poe",
                        verify_params={"template": "transpile_sabre_routing"},
                        explain_prompt=BiText(
                            es="Recuerda: cada SWAP innecesario cuesta 3 puertas de 2 qubits (~0.5–1% error c/u), por lo que elegir un buen layout inicial salva la fidelidad del experimento.",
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
                        BiText(es="1 CNOT directa cambiando la polaridad de la puerta nativa", en="1 direct CNOT simply reversing native control polarity"),
                        BiText(es="6 CNOTs alternadas para aislar ambos registros del crosstalk", en="6 alternating CNOTs isolating neighbor wires from crosstalk"),
                        BiText(es="3 CNOTs alternadas (CNOT_{ab}·CNOT_{ba}·CNOT_{ab})", en="3 alternating CNOTs (CNOT_{ab}·CNOT_{ba}·CNOT_{ab})"),
                        BiText(es="0 CNOTs reetiquetando cables clásicamente siempre", en="0 CNOTs by relabeling virtual registers purely in software"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="SWAP(a,b) = CNOT(a,b)·CNOT(b,a)·CNOT(a,b) cuesta 3 puertas de 2 qubits, multiplicando el ruido si el routing es pobre.",
                        en="SWAP decomposes into 3 alternating CNOT gates, making good qubit layout & SABRE routing critical.",
                    ),
                ),
                QuizQuestion(
                    id="q2-clifford-t",
                    prompt=BiText(
                        es="Según el Teorema de Gottesman–Knill, un circuito compuesto solo por puertas Clifford (H, S, CNOT) sin puertas T:",
                        en="By the Gottesman–Knill Theorem, a circuit using only Clifford gates (H, S, CNOT) without T gates:",
                    ),
                    options=[
                        BiText(es="Puede simularse eficientemente en tiempo polinomial clásico (como Stim)", en="Can be simulated efficiently in classical polynomial time (as in Stim)"),
                        BiText(es="Es computacionalmente universal para toda la clase cuántica BQP", en="Is already computationally universal for the entire BQP class"),
                        BiText(es="Es incapaz de generar estados entrelazados como pares de Bell o GHZ", en="Cannot create any multi-qubit entanglement such as Bell or GHZ"),
                        BiText(es="Exige tiempos de coherencia física T1 infinitos para ejecutarse", en="Requires infinite physical T1 coherence times to run reliably"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Clifford puede crear alto entrelazamiento (ej. Bell/GHZ y QEC), pero es simulable clásicamente en tiempo polinomial (como hace Stim); ¡las puertas no-Clifford como T aportan la magia computacional!",
                        en="Clifford circuits generate entanglement yet stay classically simulable (powering Stim!); non-Clifford gates like T unlock universal quantum power.",
                    ),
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
            ],
            tags=["compilers", "sabre", "clifford-t", "gridsynth", "gottesman-knill"],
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
                es="Extraer observables sin sesgo en circuitos útiles mediante Zero-Noise Extrapolation, Probabilistic Error Cancellation, Pauli Twirling y arquitecturas QPU+GPU.",
                en="Extracting unbiased observables via Zero-Noise Extrapolation, Probabilistic Error Cancellation, Pauli Twirling & QPU+GPU architectures.",
            ),
            difficulty="advanced",
            estimated_minutes=50,
            prerequisites=["sw-compilation-routing"],
            learning_objectives=[
                BiText(
                    es="Distinguir Mitigación de Errores (post-procesado estadístico con sobrecarga exponencial en profundidad) vs. QEC (corrección activa escalable).",
                    en="Distinguish Error Mitigation (classical sampling overhead) from QEC (active fault-tolerant suppression).",
                ),
                BiText(
                    es="Explicar cómo funcionan ZNE, PEC y la arquitectura Quantum-Centric Supercomputing (SQD / Qiskit + HPC).",
                    en="Explain ZNE, PEC, and Quantum-Centric Supercomputing (QPU + GPU/CPU workflows).",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. ZNE, Pauli Twirling y PEC",
                        en="1. ZNE, Pauli Twirling & PEC",
                    ),
                    body=BiText(
                        es="Antes de tener millones de qubits lógicos, la **mitigación de errores** mejora estimadores $\\langle O \\rangle$ a costa de más muestreos (*shots*):\n* **ZNE (Zero-Noise Extrapolation)**: amplifica deliberadamente el ruido del circuito por factores $\\lambda = 1, 3, 5$ (plegando puertas $G \\to G G^\\dagger G$) y extrapola al límite $\\lambda \\to 0$.\n* **Pauli Twirling**: inserta Paulis aleatorias alrededor de CNOTs para convertir errores coherentes complejos en ruido estocástico simple.\n* **PEC (Probabilistic Error Cancellation)**: invierte el canal de ruido aprendiendo su mapa inverso como combinación cuasi-probabilística, eliminando el sesgo pero pagando un costo de muestreo $\\gamma^{2N}$.\n* **M3**: corrige errores de medición en subespacios visitados.\nEn 2025-2026 esto converge con **HPC-Quantum**: los GPUs/CPUs decodifican, filtran muestras (ej. SQD) y orquestan múltiples QPUs en paralelo.",
                        en="**Quantum Error Mitigation (QEM)** boosts expectation values $\\langle O \\rangle$ at the expense of extra sampling shots:\n* **ZNE (Zero-Noise Extrapolation)**: intentionally amplifies gate noise by scaling factors $\\lambda = 1, 3, 5$ (folding gates $G \\to G G^\\dagger G$) and extrapolates to the $\\lambda \\to 0$ noiseless limit.\n* **Pauli Twirling**: brackets noisy 2Q gates with random Paulis to average coherent errors into diagonal stochastic Pauli noise.\n* **PEC (Probabilistic Error Cancellation)**: samples a calibrated quasi-probability inverse of the noise channel, giving unbiased estimates at $\\gamma^{2N}$ shot overhead.\n* **M3**: mitigates readout assignment errors within sampled subspaces, tightly coupled with **HPC-Quantum** (GPU clusters filtering SQD configurations in real time).",
                    ),
                    equations=[
                        r"\mathcal{E}^{-1} = \sum_i \eta_i \mathcal{P}_i, \quad \gamma = \sum_i |\eta_i| \ge 1 \implies N_{\text{shots}} \propto \gamma^2",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Límites de Muestreo y Orquestación HPC-Quantum",
                        en="2. Sampling Overhead Bounds & HPC-Quantum Orchestration",
                    ),
                    body=BiText(
                        es="A diferencia de QEC, toda mitigación de errores intercambia sesgo por **varianza**: el número de *shots* necesarios escala exponencialmente con la profundidad y tasa de error total. Por eso la industria moderna integra QPUs junto a nodos GPU/CPU (**Quantum-Centric Supercomputing**) para acelerar aprendizaje de ruido, decodificación y post-procesado en tiempo real.",
                        en="Unlike active QEC, error mitigation trades bias for **variance**, causing required shot counts to grow exponentially with total circuit noise volume. Consequently, modern deployments pair QPUs closely with GPU/CPU supercomputers (**Quantum-Centric Supercomputing**) for noise characterization and real-time post-processing.",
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
                        BiText(es="Porque ZNE está limitada matemáticamente a sistemas de 1 solo qubit", en="Because ZNE is algebraically limited to single-qubit Hilbert spaces"),
                        BiText(es="Porque QEC protege información sin requerir ninguna medición física", en="Because QEC preserves quantum states without performing any measurements"),
                        BiText(es="Porque PEC viola la linealidad unitaria y la normalización física", en="Because PEC breaks trace preservation and violates quantum unitarity"),
                        BiText(es="Porque la sobrecarga de muestreo crece exponencialmente con el ruido", en="Because sampling overhead grows exponentially with circuit noise volume"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="A medida que crece la profundidad y el número de qubits, γ^(2N) explota exponencialmente; solo QEC suprime errores activamente durante el cómputo.",
                        en="As circuit depth and qubit count scale, γ^(2N) blows up exponentially; only active QEC scales to fault tolerance.",
                    ),
                ),
                QuizQuestion(
                    id="q2-pauli-twirling",
                    prompt=BiText(
                        es="¿Qué logra el Pauli Twirling antes de aplicar ZNE o PEC?",
                        en="What does Pauli Twirling achieve before applying ZNE or PEC?",
                    ),
                    options=[
                        BiText(es="Prolonga directamente el tiempo de relajación energética T1 del chip", en="Physically extends superconducting T1 energy relaxation lifetimes"),
                        BiText(es="Convierte errores coherentes en canales estocásticos simples de Pauli", en="Averages coherent gate drifts into simpler stochastic Pauli channels"),
                        BiText(es="Reduce a la mitad el número de qubits requeridos por el algoritmo", en="Compresses physical register size by half before circuit routing"),
                        BiText(es="Traduce directamente OpenQASM 3 hacia instrucciones nativas de FPGA", en="Compiles OpenQASM 3 source code directly into FPGA instructions"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Los errores coherentes se acumulan cuadráticamente y rompen la extrapolación simple; twirling los vuelve ruido Pauli estocástico modelable.",
                        en="Coherent errors drift unpredictably; randomized Pauli twirling shapes noise into clean Pauli channels.",
                    ),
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
                    title="Probabilistic Error Cancellation with Sparse Pauli–Lindblad Models",
                    authors_or_org="E. van den Berg, Z. K. Minev, A. Kandala, K. Temme (Nature Physics)",
                    year=2023,
                    url="https://www.nature.com/articles/s41567-023-02042-2",
                ),
            ],
            tags=["error-mitigation", "zne", "pec", "hpc-quantum", "pauli-twirling"],
        ),
    ],
)
