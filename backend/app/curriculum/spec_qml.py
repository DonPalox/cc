"""Specialization 7: Quantum Machine Learning (QML) & Combinatorial Optimization."""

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

SPEC_QML_TRACK = Track(
    id="spec-qml",
    category="specialization",
    phase_order=9,
    title=BiText(
        es="7 · Quantum Machine Learning (QML) y Optimización",
        en="7 · Quantum Machine Learning (QML) & Optimization",
    ),
    subtitle=BiText(
        es="Circuitos parametrizados (PQC), Regla Parameter-Shift, Kernels Cuánticos, Barren Plateaus y QAOA",
        en="Parameterized Circuits (PQC), Parameter-Shift Rule, Quantum Kernels, Barren Plateaus & QAOA",
    ),
    description=BiText(
        es="Rigor científico en QML y optimización combinatoria: cómo entrenar circuitos, calcular gradientes exactos en hardware, evitar mesetas estériles (barren plateaus) y resolver MaxCut con QAOA.",
        en="Scientific rigor in QML and combinatorial optimization: training variational circuits, exact parameter-shift gradients, diagnosing barren plateaus, and running QAOA.",
    ),
    badge="QML / OPT",
    color_token="indigo",
    prerequisites=["core-programming"],
    lessons=[
        Lesson(
            id="qml-pqc-kernels-shift",
            track_id="spec-qml",
            order=1,
            title=BiText(
                es="Circuitos Parametrizados, Data Re-Uploading, Kernels Cuánticos y Parameter-Shift",
                en="Parameterized Circuits, Data Re-Uploading, Quantum Kernels & Parameter-Shift",
            ),
            summary=BiText(
                es="Cómo codificar datos clásicos en espacios de Hilbert, calcular gradientes exactos directamente en QPUs reales sin backpropagation y usar kernels cuánticos.",
                en="Encoding classical features into Hilbert space, computing exact gradients on real QPUs without classical backprop, and quantum kernel methods.",
            ),
            difficulty="intermediate",
            estimated_minutes=45,
            prerequisites=["prog-qiskit2-primitives"],
            learning_objectives=[
                BiText(
                    es="Derivar la regla Parameter-Shift ∂f/∂θ = (f(θ+π/2) − f(θ−π/2))/2.",
                    en="Apply the exact Parameter-Shift Rule ∂f/∂θ = (f(θ+π/2) − f(θ−π/2))/2.",
                ),
                BiText(
                    es="Explicar la equivalencia entre redes neuronales cuánticas variacionales y métodos de kernel k(x,x') = |⟨Φ(x)|Φ(x')⟩|².",
                    en="Explain the connection between variational quantum models and quantum kernel methods k(x,x') = |⟨Φ(x)|Φ(x')⟩|².",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Codificación, Kernels y Gradientes Exactos en Hardware",
                        en="1. Feature Maps, Kernels & Hardware-Native Gradients",
                    ),
                    body=BiText(
                        es="En un **Circuito Cuántico Parametrizado (PQC)** codificamos un vector clásico $x$ mediante un mapa de características unitario $U_\\phi(x)$ (a menudo intercalado varias veces con capas entrenables: *data re-uploading*, que forma series de Fourier de mayor frecuencia). Dado que una QPU real no permite guardar estados intermedios para hacer *backpropagation* clásico sin destruir la superposición, usamos la **regla Parameter-Shift**: para puertas generadas por matrices de Pauli $e^{-i\\frac{\\theta}{2}P}$, el gradiente exacto se obtiene evaluando el mismo circuito desplazado en $\\pm \\pi/2$, ¡inmune a errores de paso infinitesimal!",
                        en="A **Parameterized Quantum Circuit (PQC)** embeds classical features $x$ via a unitary feature map $U_\\phi(x)$ (often interleaved across layers via *data re-uploading* to expand frequency expressivity). Because physical QPUs cannot cache intermediate quantum states for reverse-mode backprop without collapse, exact derivatives rely on the **Parameter-Shift Rule**: evaluating at $\\theta \\pm \\pi/2$ on Pauli-generated gates avoids finite-difference shot-noise blowup.",
                    ),
                    equations=[
                        r"\frac{\partial \langle H \rangle}{\partial \theta} = \frac{1}{2}\left[\langle H \rangle_{\theta + \pi/2} - \langle H \rangle_{\theta - \pi/2}\right], \quad \kappa(x, x') = |\langle 0 | U_\phi^\dagger(x) U_\phi(x') | 0 \rangle|^2",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Expresividad por Data Re-Uploading y Series de Fourier",
                        en="2. Expressivity via Data Re-Uploading & Quantum Fourier Models",
                    ),
                    body=BiText(
                        es="Un resultado teórico clave demuestra que cualquier circuito variacional con codificación en rotaciones $R(\\alpha x)$ representa exactamente una **serie de Fourier truncada** en los datos de entrada $x$. Repetir la codificación de datos en múltiples capas (*data re-uploading*) multiplica las frecuencias accesibles incluso con pocos qubits.",
                        en="Variational quantum models built with Pauli feature encodings $R(\\alpha x)$ compute exact **truncated Fourier series** of input features $x$. Interleaving repeated data encodings across layers (*data re-uploading*) multiplies the accessible Fourier frequencies even on tiny qubit registers.",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="sandbox",
                preset_id="pqc_parameter_shift",
                title=BiText(
                    es="Sandbox QML: Gradiente Analítico Parameter-Shift (±π/2)",
                    en="QML Sandbox: Analytical Parameter-Shift Gradient (±π/2)",
                ),
                instructions=BiText(
                    es="Ejecuta el template `pqc_parameter_shift` en el Sandbox para verificar en un PQC entrelazado que `(f(θ+π/2) − f(θ−π/2))/2` iguala el gradiente analítico exacto y supera ampliamente a diferencias finitas ruidosas.",
                    en="Run the `pqc_parameter_shift` Sandbox template to confirm across a parameterized circuit that `(f(θ+π/2) − f(θ−π/2))/2` hits the exact analytical derivative without small-δ shot blowup.",
                ),
                missions=[
                    LabMission(
                        id="mission-pqc-shift",
                        title=BiText(
                            es="Misión POE: Verifica exactitud de la derivada Parameter-Shift",
                            en="POE Mission: Verify Analytical Parameter-Shift Accuracy",
                        ),
                        poe_predict_prompt=BiText(
                            es="Para un ansatz de 1 qubit con `ry(θ, 0)`, el valor esperado es f(θ) = ⟨0|R_y†(θ) Z R_y(θ)|0⟩ = cos(θ). ¿Qué entrega la fórmula Parameter-Shift (cos(θ+π/2) − cos(θ−π/2)) / 2?",
                            en="For a 1-qubit `ry(θ, 0)` circuit giving expectation f(θ) = ⟨Z⟩ = cos(θ), what does the Parameter-Shift formula (cos(θ+π/2) − cos(θ−π/2)) / 2 return?",
                        ),
                        poe_predict_options=[
                            BiText(es="Aproximación de primer orden con error cuadrático O((π/2)²)", en="A rough first-order approximation carrying O((π/2)²) truncation error"),
                            BiText(es="Exactamente −sin(θ) para cualquier θ gracias a la identidad trigonométrica", en="Identically −sin(θ) for every θ by exact trigonometric identities"),
                            BiText(es="Siempre cero porque +π/2 y −π/2 producen amplitudes opuestas", en="Identically zero since +π/2 and −π/2 give opposite amplitudes"),
                            BiText(es="La segunda derivada cos(θ) multiplicada por la fase global del circuito", en="The second derivative cos(θ) scaled by global phase factor"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Ejecuta `pqc_parameter_shift` en el Sandbox y comprueba que la diferencia |grad_shift − grad_exact| es ~0 (orden 10⁻¹⁵ sin shots).",
                            en="Run `pqc_parameter_shift` in the Sandbox and verify |grad_shift − grad_exact| matches exact zero (~1e-15).",
                        ),
                        verify_kind="manual_poe",
                        verify_params={"template": "pqc_parameter_shift"},
                        explain_prompt=BiText(
                            es="Comprende la magia práctica: aunque el paso es enorme (δ = π/2 ≈ 1.57 rad), funciona de forma exacta porque los observables cuánticos respecto a puertas de Pauli tienen espectro puramente sinusoidal de frecuencia 1.",
                            en="Appreciate why macro step size δ = π/2 works: Pauli-generated expectations vary purely as first-harmonic sinusoids in each parameter.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-parameter-shift",
                    prompt=BiText(
                        es="¿Por qué se utiliza la regla Parameter-Shift (±π/2) en lugar de diferencias finitas pequeñas (θ + 10⁻⁶) para entrenar PQCs en hardware real?",
                        en="Why is the Parameter-Shift rule (±π/2) used instead of tiny finite differences (θ + 10⁻⁶) on real quantum hardware?",
                    ),
                    options=[
                        BiText(es="Porque las puertas físicas del hardware prohíben rotar ángulos menores a 0.1 rad", en="Because physical QPU pulse synthesizers prohibit angles below 0.1 rad"),
                        BiText(es="Porque el ruido de shots explota al dividir por 10⁻⁶; ±π/2 es exacto y estable", en="Because shot noise blows up when dividing by 10⁻⁶; ±π/2 is exact and stable"),
                        BiText(es="Porque reduce automáticamente el circuito a la mitad de qubits al derivar", en="Because evaluating shifts halves the physical register count required"),
                        BiText(es="Porque permite obtener gradientes analíticos sin realizar ninguna medición", en="Because it yields gradients classically without running circuit measurements"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="En un dispositivo con muestreo finito (shots), dividir dos estimaciones ruidosas por Δθ=10⁻⁶ amplifica la varianza por 10¹²; Parameter-Shift da el gradiente exacto sin dividir por un δ diminuto.",
                        en="With finite measurement shots, dividing noisy differences by 10⁻⁶ blows up variance; Parameter-Shift is exact with O(1) shift.",
                    ),
                ),
                QuizQuestion(
                    id="q2-quantum-kernel",
                    prompt=BiText(
                        es="Un kernel cuántico clásico-híbrido κ(x, x') = |⟨Φ(x)|Φ(x')⟩|² mide:",
                        en="A quantum kernel κ(x, x') = |⟨Φ(x)|Φ(x')⟩|² measures:",
                    ),
                    options=[
                        BiText(es="El tiempo de relajación energética T1 promedio durante la codificación", en="The mean physical T1 relaxation lifetime during state preparation"),
                        BiText(es="La profundidad total del circuito tras optimización SABRE nivel 3", en="The transpiled circuit depth output by SABRE routing passes"),
                        BiText(es="La entropía de Shannon clásica de las características de entrada x", en="The classical discrete Shannon entropy of dataset features x"),
                        BiText(es="El solapamiento (fidelidad) en Hilbert entre los estados de x y x'", en="The Hilbert-space state fidelity overlap between encodings of x and x'"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Los métodos de kernel evalúan similitudes |⟨Φ(x)|Φ(x')⟩|² en el computador cuántico y pasan la matriz de Gram resultante a una SVM clásica.",
                        en="Quantum kernel estimation measures |⟨Φ(x)|Φ(x')⟩|² on the QPU and feeds the Gram matrix into a classical SVM/ridge learner.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="Supervised learning with quantum-enhanced feature spaces",
                    authors_or_org="V. Havlíček et al. / IBM Quantum (Nature)",
                    year=2019,
                    url="https://www.nature.com/articles/s41586-019-0980-2",
                ),
                Reference(
                    title="Evaluating analytic gradients on quantum hardware (Parameter-Shift)",
                    authors_or_org="M. Schuld, V. Bergholm, C. Gogolin, J. Izaac, N. Killoran (PRA)",
                    year=2019,
                    url="https://journals.aps.org/pra/abstract/10.1103/PhysRevA.99.032331",
                ),
            ],
            tags=["qml", "parameter-shift", "quantum-kernels", "pqc"],
        ),
        Lesson(
            id="qml-barren-qaoa",
            track_id="spec-qml",
            order=2,
            title=BiText(
                es="Barren Plateaus (Mesetas Estériles), QAOA para MaxCut y Límites Científicos de QML",
                en="Barren Plateaus, QAOA for MaxCut & Scientific Limits of QML",
            ),
            summary=BiText(
                es="El resultado más importante de los últimos años en QML: cuándo desaparecen exponencialmente los gradientes (y cuándo no es simulable clásicamente), además de QAOA y annealing.",
                en="The defining QML insight of recent years: when gradients vanish exponentially (and the trainability-vs-simulability trade-off), plus QAOA and quantum annealing.",
            ),
            difficulty="frontier",
            estimated_minutes=50,
            prerequisites=["qml-pqc-kernels-shift"],
            learning_objectives=[
                BiText(
                    es="Identificar las 4 causas principales de Barren Plateaus (expresividad global, observables globales, exceso de entrelazamiento y ruido).",
                    en="Identify the 4 drivers of Barren Plateaus (global expressivity, global observables, excess entanglement, and hardware noise).",
                ),
                BiText(
                    es="Construir e interpretar el ansatz QAOA (costo + mezclador) sobre grafos para problemas QUBO / MaxCut.",
                    en="Build and interpret QAOA cost+mixer layers for QUBO / MaxCut graph optimization.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. El Teorema de Mesetas Estériles (Barren Plateaus) y la Paradoja de Simulabilidad",
                        en="1. Barren Plateaus & the Trainability–Simulability Tension",
                    ),
                    body=BiText(
                        es="McClean et al. (2018) y Cerezo et al. (2024) demostraron un límite fundamental: si un *ansatz* profundo se vuelve demasiado expresivo (acercándose a un 2-diseño de Haar), el espacio de Hilbert es tan vasto que la varianza del gradiente cae **exponencialmente** con el número de qubits ($\\operatorname{Var}(\\partial_\\theta C) \\in O(2^{-n})$), volviendo imposible entrenarlo con shots polinomiales. Más aún, Cerezo et al. (2024/2025) mostraron que muchas arquitecturas diseñadas para evitar mesetas estériles resultan **clásicamente simulables** en subespacios pequeños (DLA polinomial), empujando la frontera actual hacia **QML geométrico con simetrías** y entrenamiento de estados cuánticos nativos (datos cuánticos de química/física).",
                        en="McClean et al. (2018) and Cerezo et al. (2024) proved that overly expressive deep ansätze cause gradient variance to vanish **exponentially** in qubit count ($\\operatorname{Var}(\\partial_\\theta C) \\in O(2^{-n})$), making optimization require exponentially many shots. Furthermore, Cerezo et al. revealed a deep tension: many ansatz classes engineered to stay trainable turn out to be **classically simulable** within polynomial dynamical Lie algebras—guiding frontier QML toward symmetry-equivariant circuits and genuine quantum data.",
                    ),
                    equations=[
                        r"\operatorname{Var}\!\left[\frac{\partial C(\vec{\theta})}{\partial \theta_k}\right] \le F(n) \in O(2^{-n}) \text{ (Barren Plateau)}",
                        r"|\psi(\vec{\gamma}, \vec{\beta})\rangle = \prod_{l=1}^{p} e^{-i \beta_l H_M} e^{-i \gamma_l H_C} |+\rangle^{\otimes n} \text{ (QAOA)}",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. QAOA para Optimización Combinatoria en Grafos (MaxCut)",
                        en="2. QAOA for Combinatorial Graph Optimization (MaxCut)",
                    ),
                    body=BiText(
                        es="El algoritmo **QAOA** (*Quantum Approximate Optimization Algorithm*) codifica aristas de un grafo en un Hamiltoniano de costo $H_C = \\sum_{(i,j)\\in E} \\frac{1 - Z_i Z_j}{2}$ y alterna rotaciones de costo $e^{-i\\gamma_l H_C}$ con un mezclador transversal $e^{-i\\beta_l \\sum X_i}$ durante $p$ capas, buscando bitstrings que maximicen el número de aristas cortadas.",
                        en="**QAOA** encodes graph edges into a cost Hamiltonian $H_C = \\sum_{(i,j)\\in E} \\frac{1 - Z_i Z_j}{2}$ and alternates $p$ layers of cost phases $e^{-i\\gamma_l H_C}$ and transverse mixers $e^{-i\\beta_l \\sum X_i}$ to amplify bitstrings maximizing cut edges.",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="variational",
                preset_id="qaoa_k3",
                title=BiText(
                    es="Mapa de Calor 2D QAOA MaxCut en Grafo Triángulo K₃",
                    en="2D QAOA MaxCut Heatmap Explorer on Triangle Graph K₃",
                ),
                instructions=BiText(
                    es="Haz clic sobre el paisaje P_cut(γ, β) de QAOA p=1 para inspeccionar en vivo cómo los ángulos óptimos amplifican la probabilidad de corte de 75% (azar uniforme) a 99.9%.",
                    en="Click across the 2D p=1 QAOA P_cut(γ, β) heatmap to inspect how optimal mixing and cost angles amplify MaxCut probability from 75% to 99.9%.",
                ),
                missions=[
                    LabMission(
                        id="mission-qaoa-heatmap",
                        title=BiText(
                            es="Misión POE: Encuentra el máximo periódico en el paisaje QAOA K₃",
                            en="POE Mission: Locate the Periodic Peak in QAOA K₃ Landscape",
                        ),
                        poe_predict_prompt=BiText(
                            es="En QAOA p=1 sobre el triángulo K₃ (3 vértices, corte máximo = 2 de 3 aristas), al inicializar al azar (γ=0, β=0) sobre |+++⟩, ¿qué probabilidad de obtener un bitstring de corte máximo (excluyendo '000' y '111') tienes antes de optimizar?",
                            en="In p=1 QAOA on triangle K₃ (3 nodes, max cut = 2 of 3 edges), at initial angles (γ=0, β=0) on |+++⟩, what probability hits a max-cut bitstring (anything except '000' and '111') before optimizing?",
                        ),
                        poe_predict_options=[
                            BiText(es="0%, porque |+++⟩ no contiene ningún término válido de corte", en="0%, since uniform |+++⟩ holds zero weight on max-cut strings"),
                            BiText(es="50%, pues la mitad de los 8 bitstrings cortan exactamente 2 aristas", en="50%, since half of the 8 bitstrings cut cleanly across 2 edges"),
                            BiText(es="75% (6 de los 8 estados base cortan 2 aristas; luego QAOA lo sube a ~99.9%)", en="75% (6 of 8 bitstrings cut 2 edges; QAOA then amplifies it toward ~99.9%)"),
                            BiText(es="100% ya desde el inicio sin necesidad de ajustar ningún parámetro", en="100% immediately from initialization with no parameter tuning needed"),
                        ],
                        poe_predict_correct=2,
                        goal=BiText(
                            es="Explora el mapa de calor 2D `qaoa_k3` seleccionando zonas brillantes hasta observar cómo la probabilidad de corte supera el 95%.",
                            en="Inspect the 2D `qaoa_k3` heatmap by clicking peak zones to observe cut probability rising cleanly past 95%.",
                        ),
                        verify_kind="manual_poe",
                        verify_params={"preset": "qaoa_k3"},
                        explain_prompt=BiText(
                            es="Observa también los valles oscuros: elegir mal los ángulos en paisajes variacionales puede incluso empeorar al propio azar uniforme (75%).",
                            en="Also inspect the dark valleys: poor angles drop well below uniform guessing (75%), underscoring why structured initializations matter for deep QAOA.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-barren-plateau",
                    prompt=BiText(
                        es="¿Qué significa que un circuito variacional QML sufra un Barren Plateau?",
                        en="What does it mean when a variational QML circuit suffers from a Barren Plateau?",
                    ),
                    options=[
                        BiText(es="El paisaje se aplana exponencialmente (Var(∂C) ∈ O(2⁻ⁿ)), necesitando exponenciales shots", en="The landscape flattens exponentially (Var(∂C) ∈ O(2⁻ⁿ)), needing exponential shots"),
                        BiText(es="El optimizador converge prematuramente al mínimo global exacto en dos pasos", en="The classical optimizer converges too rapidly to the exact minimum in two steps"),
                        BiText(es="El ansatz usa exclusivamente puertas Clifford y se vuelve clásicamente integrable", en="The ansatz uses solely Clifford primitives and trains via closed-form tables"),
                        BiText(es="El ruido de lectura física fuerza al estado hacia |0⟩ provocando gradiente infinito", en="Physical readout noise relaxes the circuit to |0⟩ yielding infinite gradients"),
                    ],
                    correct_index=0,
                    misconception_tag="barren-plateau",
                    explanation=BiText(
                        es="En un Barren Plateau casi todo punto aleatorio tiene gradiente exponencialmente cercano a cero, indistinguible del ruido estadístico de los shots.",
                        en="In a barren plateau almost every initial parameter region is exponentially flat, drowned out by finite-shot sampling noise.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Cuál es la causa geométrica de fondo que produce los Barren Plateaus cuando un ansatz profundo se vuelve altamente expresivo (2-diseño de Haar)?",
                        en="Tier 2 (Reasoning): What underlying geometry triggers Barren Plateaus when deep ansätze approach high expressivity (Haar 2-designs)?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Concentración de medida en espacios de Hilbert de dimensión N = 2ⁿ: vectores aleatorios son casi ortogonales entre sí, haciendo que los valores esperados concentren exponencialmente en su media.",
                            en="Concentration of measure in exponentially large Hilbert space (dim 2ⁿ): nearly all random unitaries map expectations tightly around a constant mean, flattening gradients as O(2⁻ⁿ).",
                        ),
                        BiText(
                            es="El optimizador clásico Adam se queda atascado en mínimos locales agudos muy profundos donde la segunda derivada es inmensa.",
                            en="Classical optimizers like Adam get trapped inside extremely narrow sharp local minima with huge positive Hessian curvature.",
                        ),
                        BiText(
                            es="La regla Parameter-Shift pierde su factor 1/2 cada vez que encadenamos más de tres capas entrelazantes CNOT.",
                            en="The Parameter-Shift rule loses its analytical exactness whenever more than three entangling CNOT layers are composed.",
                        ),
                        BiText(
                            es="Los algoritmos variacionales violan la regla de Born cuando superan 10 qubits y provocan sobreajuste clásico por exceso de datos.",
                            en="Variational circuits violate the Born rule above 10 qubits and fail simply from classical training-set overfitting.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="No es sobreajuste ni mínimos estrechos: es un paisaje gigantescamente plano causado por concentración de medida en ℂ^{2^n}, que también pueden provocar el exceso de ruido o observables globales.",
                        en="Barren plateaus stem from measure concentration across ℂ^{2^n} (as well as global cost functions or hardware noise)—not tiny narrow minima.",
                    ),
                ),
                QuizQuestion(
                    id="q2-qaoa-layers",
                    prompt=BiText(
                        es="En QAOA, ¿cuáles son los dos operadores alternados por capa p?",
                        en="In QAOA, what are the two alternating operators applied per layer p?",
                    ),
                    options=[
                        BiText(es="QFT directa seguida de QFT⁻¹ inversa en cada iteración de parámetros", en="Forward QFT followed by inverse QFT⁻¹ at every variational loop step"),
                        BiText(es="Medición proyectiva intermedia y reinicio completo a cero de ancillas", en="Mid-circuit projective readout followed by unconditional qubit reset"),
                        BiText(es="Hamiltoniano de costo problema e^{-iγH_C} y mezclador transversal e^{-iβ∑X_j}", en="Problem cost Hamiltonian e^{-iγH_C} and transverse mixer e^{-iβ∑X_j}"),
                        BiText(es="Dos capas consecutivas idénticas de Hadamard H sobre el registro completo", en="Two consecutive identical layers of global Hadamard gates across qubits"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="QAOA discretiza una evolución adiabática alternando fases de costo H_C (diagonal en Z) y rotaciones mezcladoras X.",
                        en="QAOA alternates cost phases H_C (diagonal in Z) with non-commuting X mixer rotations.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="Does provable absence of barren plateaus imply classical simulability?",
                    authors_or_org="M. Cerezo et al. / Los Alamos National Lab (Nature Communications)",
                    year=2025,
                    url="https://arxiv.org/abs/2312.09121",
                ),
                Reference(
                    title="Barren plateaus in quantum neural network training landscapes",
                    authors_or_org="J. R. McClean, S. Boixo, V. N. Smelyanskiy, R. Babbush, H. Neven (Nature Communications)",
                    year=2018,
                    url="https://www.nature.com/articles/s41467-018-07090-4",
                ),
            ],
            tags=["barren-plateaus", "qaoa", "maxcut", "qml-limits"],
        ),
        Lesson(
            id="qml-annealing-adiabatic",
            track_id="spec-qml",
            order=3,
            title=BiText(
                es="Teorema Adiabático, Quantum Annealing y Problemas QUBO Industriales",
                en="Adiabatic Theorem, Quantum Annealing & Industrial QUBO Problems",
            ),
            summary=BiText(
                es="Optimización analógica por túnel cuántico frente a computación de compuertas: formulación QUBO/Ising, brecha espectral Δ_min y aplicaciones en logística y carteras.",
                en="Analog quantum tunneling optimization vs. gate-model circuits: QUBO/Ising mappings, minimum spectral gap Δ_min, and logistics/finance workloads.",
            ),
            difficulty="advanced",
            estimated_minutes=40,
            prerequisites=["qml-barren-qaoa"],
            learning_objectives=[
                BiText(
                    es="Convertir restricciones combinatorias en hamiltonianos QUBO / Ising H_C = ∑ J_ij Z_i Z_j + ∑ h_i Z_i.",
                    en="Formulate combinatorial constraints as QUBO / Ising Hamiltonians H_C = ∑ J_ij Z_i Z_j + ∑ h_i Z_i.",
                ),
                BiText(
                    es="Explicar cómo la brecha espectral mínima Δ_min gobierna el tiempo adiabático T ≫ 1/Δ_min².",
                    en="Explain how the minimum spectral gap Δ_min governs adiabatic runtime T ≫ 1/Δ_min².",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Evolución Adiabática, Brecha Espectral y QUBO",
                        en="1. Adiabatic Evolution, Spectral Gap & QUBO",
                    ),
                    body=BiText(
                        es="Mientras el modelo de compuertas aplica circuitos discretos como QAOA, el **Quantum Annealing** interpola de forma continua desde un Hamiltoniano inicial fácil $H_0 = -\\sum X_i$ (cuyo estado base es $|+\\rangle^{\\otimes n}$) hasta el Hamiltoniano de Ising $H_P$ que codifica un problema **QUBO** (*Quadratic Unconstrained Binary Optimization*). Por el Teorema Adiabático, el sistema permanece en el estado base óptimo si el tiempo de recocido $T$ crece al menos como $1/\\Delta_{\\min}^2$, donde $\\Delta_{\\min}$ es la brecha energética mínima entre el estado base y el primer excitado.",
                        en="Whereas gate-based QAOA applies discrete layers, **Quantum Annealing** continuously interpolates from an easy transverse-field Hamiltonian $H_0 = -\\sum X_i$ (ground state $|+\\rangle^{\\otimes n}$) to a target Ising Hamiltonian $H_P$ encoding a **QUBO** problem. By the Adiabatic Theorem, the state tracks the instantaneous ground state whenever anneal schedule duration $T$ scales as $T \\gg 1/\\Delta_{\\min}^2$, where $\\Delta_{\\min}$ is the minimum spectral gap separating ground and first excited levels.",
                    ),
                    equations=[
                        r"H(s) = (1 - s)H_0 + s H_P, \quad s = \frac{t}{T} \in [0, 1], \quad T \gg \frac{\|\frac{dH}{ds}\|}{\Delta_{\min}^2}",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Formulación QUBO / Ising y Comparación con Modelo de Compuertas",
                        en="2. QUBO / Ising Formulation & Gate-Model Comparison",
                    ),
                    body=BiText(
                        es="Problemas industriales de ruteo, asignación de frecuencias o selección de portafolios se expresan como polinomios binarios cuadráticos $\\min_{x\\in\\{0,1\\}^n} x^T Q x$ (**QUBO**). Mediante $x_i = (1 - Z_i)/2$ se mapean directamente a vidrios de espín de Ising, equivalentes computacionalmente en su versión universal adiabática al modelo de compuertas (Aharonov et al.), aunque en hardware comercial actual (D-Wave) carecen de corrección de errores universal.",
                        en="Industrial routing, scheduling, and portfolio optimization problems convert cleanly into quadratic binary objectives $\\min_{x\\in\\{0,1\\}^n} x^T Q x$ (**QUBO**). Substituting $x_i = (1 - Z_i)/2$ maps variables directly onto Ising spin couplings ($Z_i Z_j$); while universal adiabatic computation equals the gate model polynomially (Aharonov et al.), current commercial annealers lack full universal fault tolerance.",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="qaoa_maxcut",
                title=BiText(
                    es="Comparar QAOA Discreto (Trotterización del Recocido)",
                    en="Explore Discrete QAOA (Trotterized Adiabatic Annealing)",
                ),
                instructions=BiText(
                    es="QAOA es la versión digital trotterizada de la evolución adiabática. Experimenta con `qaoa_maxcut` en Circuit Studio y observa cómo suprime |000⟩ y |111⟩ frente a cortes válidos.",
                    en="QAOA is the gate-model Trotterization of adiabatic annealing. Simulate `qaoa_maxcut` in Circuit Studio and watch cut probabilities suppress trivial all-zero |000⟩ and |111⟩ states.",
                ),
                missions=[
                    LabMission(
                        id="mission-annealing-qaoa",
                        title=BiText(
                            es="Misión POE: Conecta el mínimo de Ising con MaxCut QAOA",
                            en="POE Mission: Connect Ising Ground State to QAOA MaxCut",
                        ),
                        poe_predict_prompt=BiText(
                            es="En el mapeo x_i = (1 − Z_i)/2 de MaxCut sobre 3 nodos, ¿por qué los estados '000' y '111' tienen el PEOR costo energético posible en H_P?",
                            en="Under the MaxCut Ising mapping x_i = (1 − Z_i)/2 across 3 nodes, why do uniform bitstrings '000' and '111' receive the WORST possible cost eigenvalue?",
                        ),
                        poe_predict_options=[
                            BiText(es="Porque tienen la paridad impar bloqueada por el mezclador X", en="Because odd parity states are blocked by transverse mixer X"),
                            BiText(es="Porque todos los espines coinciden (Z_i·Z_j = +1), cortando 0 aristas", en="Because all adjacent spins match (Z_i·Z_j = +1), cutting zero edges"),
                            BiText(es="Porque la brecha espectral Δ_min diverge al infinito en '000' y '111'", en="Because minimum spectral gap Δ_min diverges to infinity on uniform strings"),
                            BiText(es="Porque el ruido térmico los convierte en mezcla máxima antes de medir", en="Because thermal noise relaxes uniform strings into I/8 before measurement"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Simula `qaoa_maxcut` en Circuit Studio y confirma que la probabilidad combinada de los bitstrings de corte válido supera ampliamente la de |000⟩ y |111⟩.",
                            en="Simulate `qaoa_maxcut` in Circuit Studio and confirm valid cut bitstrings strongly dominate trivial |000⟩ and |111⟩.",
                        ),
                        verify_kind="manual_poe",
                        verify_params={"preset": "qaoa_maxcut"},
                        explain_prompt=BiText(
                            es="Compara brevemente cuándo preferir QAOA digital (flexible, compatible con QEC futura) vs. recocido cuántico analógico (miles de espines hoy con acoplamiento restringido tipo Zephyr).",
                            en="Contrast when to choose digital QAOA (universal gate-model, FTQC-compatible) vs. analog quantum annealing (thousands of physical spins on connectivity graphs like Zephyr).",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-adiabatic-gap",
                    prompt=BiText(
                        es="En computación adiabática / quantum annealing, ¿qué magnitud física impone el cuello de botella de velocidad al cruzar una transición de fase?",
                        en="In adiabatic quantum computation / annealing, what physical quantity sets the runtime bottleneck across a phase transition?",
                    ),
                    options=[
                        BiText(es="El número total de puertas T no-Clifford tras compilar Gridsynth", en="The total non-Clifford T-gate count produced by Gridsynth compiling"),
                        BiText(es="La brecha espectral mínima Δ_min entre estado fundamental y primer excitado", en="The minimum energy gap Δ_min between ground state and first excited state"),
                        BiText(es="La longitud de onda del haz láser de lectura en trampas ópticas", en="The readout optical laser wavelength used in ion trap diagnostics"),
                        BiText(es="La velocidad de parseo sintáctico del archivo intermedio OpenQASM 3", en="The syntactic parsing throughput of serialized OpenQASM 3 files"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Si Δ_min se cierra exponencialmente en instancias difíciles, el tiempo necesario T ∝ 1/Δ_min² también crece exponencialmente para evitar transiciones Landau-Zener.",
                        en="When Δ_min closes exponentially on hard instances, T ∝ 1/Δ_min² grows exponentially to avoid diabatic Landau–Zener excitations.",
                    ),
                ),
                QuizQuestion(
                    id="q2-qubo-mapping",
                    prompt=BiText(
                        es="¿Cómo se transforman variables binarias x_i ∈ {0, 1} de un QUBO a operadores de espín Z_i ∈ {+1, −1} de un Hamiltoniano de Ising?",
                        en="How are binary QUBO variables x_i ∈ {0, 1} mapped to Ising spin eigenvalues Z_i ∈ {+1, −1}?",
                    ),
                    options=[
                        BiText(es="x_i = Z_i² (siempre constante unitario +1 en la base Z)", en="x_i = Z_i² (always constant identity +1 in the Z basis)"),
                        BiText(es="x_i = X_i + Y_i (combinación transversal no conmutativa)", en="x_i = X_i + Y_i (non-commuting transverse spin combination)"),
                        BiText(es="x_i = log(Z_i) (escala logarítmica sobre autovalores reales)", en="x_i = log(Z_i) (logarithmic scaling across real spin signs)"),
                        BiText(es="x_i = (1 − Z_i) / 2 (mapeando +1 → 0 y −1 → 1 exactamente)", en="x_i = (1 − Z_i) / 2 (mapping +1 → 0 and −1 → 1 cleanly)"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Cuando Z_i = +1 (|0⟩), x_i = 0; cuando Z_i = −1 (|1⟩), x_i = 1. Esto mapea directamente cualquier QUBO a interacciones Pauli ZZ y campos Z.",
                        en="When Z_i = +1 (|0⟩), x_i = 0; when Z_i = −1 (|1⟩), x_i = 1, mapping QUBO polynomials directly into Ising Z and ZZ terms.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="Adiabatic Quantum Computation",
                    authors_or_org="T. Albash & D. A. Lidar (Rev. Mod. Phys.)",
                    year=2018,
                    url="https://journals.aps.org/rmp/abstract/10.1103/RevModPhys.90.015002",
                ),
                Reference(
                    title="Ising formulations of many NP problems",
                    authors_or_org="Andrew Lucas (Frontiers in Physics)",
                    year=2014,
                    url="https://arxiv.org/abs/1302.5843",
                ),
            ],
            tags=["quantum-annealing", "adiabatic", "qubo", "ising"],
        ),
    ],
)
