"""Specialization 3: Quantum Error Correction (QEC) & Fault-Tolerant Quantum Computing (FTQC)."""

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

SPEC_QEC_TRACK = Track(
    id="spec-qec",
    category="specialization",
    phase_order=5,
    title=BiText(
        es="3 · Corrección de Errores (QEC) y Tolerancia a Fallos",
        en="3 · Quantum Error Correction (QEC) & Fault Tolerance",
    ),
    subtitle=BiText(
        es="Estabilizadores, cota Singleton & [[5,1,3]], Surface Code, qLDPC (Gross Code), decodificadores y Magic State Cultivation",
        en="Stabilizers, Singleton bound & [[5,1,3]], Surface Codes, qLDPC (Gross Code), decoders & Magic State Cultivation",
    ),
    description=BiText(
        es="El epicentro de la revolución 2025–2026: cómo proteger información cuántica continua sin medirla directamente, por qué el código completo mínimo mide 5 qubits y cómo escalar qLDPC y Magic States.",
        en="The heart of the 2025–2026 fault-tolerance revolution: stabilizer syndrome discretization, the Quantum Singleton bound ([[5,1,3]]), below-threshold Surface/qLDPC codes, decoders, and Magic State Cultivation.",
    ),
    badge="QEC / FTQC",
    color_token="rose",
    prerequisites=["core-programming"],
    lessons=[
        Lesson(
            id="qec-stabilizers-basics",
            track_id="spec-qec",
            order=1,
            title=BiText(
                es="Códigos de Repetición, Discretización de Errores, Cota Singleton y Estabilizadores",
                en="Repetition Codes, Error Discretization, Singleton Bound & Stabilizers",
            ),
            summary=BiText(
                es="Cómo discretizar errores continuos mediante paridades sin colapsar |ψ_L⟩, por qué 3 qubits ([3,1,3] / [[3,1,1]]) solo corrigen X y el código perfecto [[5,1,3]].",
                en="Discretizing continuous noise via syndromes without collapsing |ψ_L⟩, why 3-qubit codes ([3,1,3] / [[3,1,1]]) only fix X errors, and the optimal [[5,1,3]] code.",
            ),
            difficulty="intermediate",
            estimated_minutes=55,
            prerequisites=["qm-density-noise"],
            learning_objectives=[
                BiText(
                    es="Explicar cómo la medición de síndromes proyecta cualquier error continuo en errores discretos de Pauli {I, X, Y, Z}.",
                    en="Explain how syndrome measurement discretizes arbitrary continuous errors into Pauli {I, X, Y, Z} faults.",
                ),
                BiText(
                    es="Aplicar la Cota Cuántica de Singleton n - k ≥ 2(d - 1) para distinguir el código bit-flip [[3,1,1]] (d_X=3) del código completo mínimo [[5,1,3]] y Steane [[7,1,3]].",
                    en="Apply the Quantum Singleton Bound n - k ≥ 2(d - 1) to distinguish 3-qubit bit-flip [[3,1,1]] (d_X=3) from the minimal full code [[5,1,3]] and Steane [[7,1,3]].",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Discretización de Errores, Repetición [3,1,3] / [[3,1,1]] y Cota Singleton",
                        en="1. Error Discretization, [3,1,3] / [[3,1,1]] Bit-Flip & Quantum Singleton Bound",
                    ),
                    body=BiText(
                        es="Parecería imposible corregir un qubit: no puedes copiarlo (No-Clonación), medirlo destruye la superposición, y los errores físicos son rotaciones continuas $\\exp(-i\\epsilon X)$. La solución es codificar un **qubit lógico** en un subespacio entrelazado de $n$ qubits físicos, $|\\psi_L\\rangle = \\alpha|000\\rangle + \\beta|111\\rangle$, y medir únicamente **operadores de paridad** ($Z_0 Z_1$ y $Z_1 Z_2$) con ancillas. Esa medición colapsa el error continuo en un bit-flip discreto o identidad, ¡revelando *dónde* ocurrió el error sin saber jamás $\\alpha$ o $\\beta$!\n\n**Precisión crucial de notación**: el código de repetición de 3 qubits suele verse como el código clásico `[3,1,3]`, pero como código cuántico su distancia verdadera es **$[[3,1,1]]$** ($d_X=3$, $d_Z=1$), pues un error $Z$ en un solo qubit produce $\\alpha|000\\rangle - \\beta|111\\rangle$ sin disparar ningún síndrome. ¿Cuál es el código más pequeño que corrige *cualquier* error de 1 qubit ($X, Y, Z$, distancia $d=3$)? Por la **Cota Cuántica de Singleton** ($n - k \\ge 2(d - 1)$), para $k=1, d=3$ se necesitan al menos $n \\ge 5$ qubits —satisfecho por el célebre **código perfecto `[[5,1,3]]`** de Laflamme et al.!",
                        en="Quantum error correction seems impossible at first: no-cloning forbids copying, measurement collapses superpositions, and physical errors are continuous rotations $\\exp(-i\\epsilon X)$. Encoding one logical qubit into an entangled $n$-qubit subspace, $|\\psi_L\\rangle = \\alpha|000\\rangle + \\beta|111\\rangle$, and measuring **parity stabilizers** ($Z_0 Z_1$, $Z_1 Z_2$) via ancillas discretizes continuous noise into discrete Pauli flips while keeping $(\\alpha, \\beta)$ completely unknown.\n\n**Crucial notation accuracy**: while classically `[3,1,3]`, as a quantum code the 3-qubit repetition code is strictly **$[[3,1,1]]$** ($d_X=3, d_Z=1$) because a single $Z$ phase error maps $|\\psi_L\\rangle \\to \\alpha|000\\rangle - \\beta|111\\rangle$ invisibly! To correct arbitrary 1-qubit Pauli errors ($X, Y, Z$, $d=3$), the **Quantum Singleton Bound** $n - k \\ge 2(d - 1)$ demands $n \\ge 1 + 2(3-1) = 5$ qubits—saturated by Laflamme's minimal **`[[5,1,3]]` perfect code**!",
                    ),
                    equations=[
                        r"[[n, k, d]] \implies n - k \ge 2(d - 1) \;\; (\text{Cota Cuántica de Singleton: } d=3,\, k=1 \Rightarrow n_{\min}=5)",
                        r"t = \left\lfloor \frac{d - 1}{2} \right\rfloor \text{ errores arbitrarios corregibles} \quad ([[5,1,3]],\; [[7,1,3]],\; [[9,1,3]])",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Códigos CSS: Shor [[9,1,3]] y Steane [[7,1,3]]",
                        en="2. CSS Codes: Shor [[9,1,3]] & Steane [[7,1,3]]",
                    ),
                    body=BiText(
                        es="Un qubit sufre tanto errores de bit ($X$) como de fase ($Z$, y $Y=iXZ$). Los códigos **CSS (Calderbank–Shor–Steane)** combinan dos códigos clásicos duales que contienen a su dual para atrapar ambos en paralelo sin no-conmutar ($H_X H_Z^T = 0 \\bmod 2$): el código de **Shor `[[9,1,3]]`** concatena repetición en base $Z$ y base $X$, mientras que **Steane `[[7,1,3]]`** parte del código clásico de Hamming `[7,4,3]` logrando además puertas Clifford (`H, S, CNOT`) **transversales** (operación bit a bit sin propagar errores dentro del bloque).",
                        en="Qubits experience both bit-flips ($X$) and phase-flips ($Z$, plus $Y=iXZ$). **CSS codes (Calderbank–Shor–Steane)** pair two dual classical linear codes obeying $H_X H_Z^T = 0 \\pmod 2$ to monitor both errors simultaneously: **Shor `[[9,1,3]]`** concatenates $X$ and $Z$ repetition blocks, whereas **Steane `[[7,1,3]]`** builds upon Hamming `[7,4,3]` to achieve fully **transversal** logical Clifford gates (`H, S, CNOT`) that never amplify single-qubit faults inside a code block.",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="bit_flip_qec",
                title=BiText(
                    es="Ejecutar Código Bit-Flip [[3,1,1]] (d_X=3) con Inyección de Error",
                    en="Run [[3,1,1]] (d_X=3) Bit-Flip QEC with Error Injection",
                ),
                instructions=BiText(
                    es="Carga `bit_flip_qec` en Circuit Studio: q0 prepara |+⟩, se codifica en (q0,q1,q2), se inyecta un error X en q1, ancillas q3,q4 extraen el síndrome (11) y Toffoli restaura el estado lógico.",
                    en="Load `bit_flip_qec` in Circuit Studio: |+⟩ encodes across q0..q2, an X error strikes q1, ancillas q3,q4 extract syndrome (11), and Toffoli heals the logical qubit.",
                ),
                missions=[
                    LabMission(
                        id="mission-bitflip-syndrome",
                        title=BiText(
                            es="Misión POE: Verifica el síndrome (11) y la restauración lógica",
                            en="POE Mission: Verify Syndrome (11) & Logical State Recovery",
                        ),
                        poe_predict_prompt=BiText(
                            es="Al codificar α|000⟩+β|111⟩, inyectar un error X únicamente en el qubit medio q1 y medir los dos estabilizadores Z₀Z₁ (ancilla q3) y Z₁Z₂ (ancilla q4), ¿qué síndrome clásico aparece?",
                            en="After encoding α|000⟩+β|111⟩, injecting an X flip strictly on middle qubit q1, and measuring Z₀Z₁ (ancilla q3) and Z₁Z₂ (ancilla q4), what syndrome bitpair triggers?",
                        ),
                        poe_predict_options=[
                            BiText(es="(0, 0) porque q1 queda cancelado entre los dos extremos q0 y q2", en="(0, 0) because middle q1 cancels out across outer neighbors q0 and q2"),
                            BiText(es="(1, 1) porque q1 participa en ambos chequeos de paridad Z₀Z₁ y Z₁Z₂", en="(1, 1) because q1 enters both Z₀Z₁ and Z₁Z₂ parity checks symmetrically"),
                            BiText(es="(1, 0) afectando únicamente al primer estabilizador Z₀Z₁ de q0", en="(1, 0) tripping solely the leftmost Z₀Z₁ parity stabilizer"),
                            BiText(es="Un colapso completo de α y β a |000⟩ al revelar qué qubit falló", en="Immediate collapse of α and β to |000⟩ once locating the fault"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Ejecuta `bit_flip_qec` en Circuit Studio y confirma con el Stepper cómo q3,q4 marcan ambos `1` para disparar la corrección sobre q1.",
                            en="Run `bit_flip_qec` in Circuit Studio and inspect via the step-through scrubber how both ancillas q3,q4 flip `1` to correct q1.",
                        ),
                        verify_kind="manual_poe",
                        verify_params={"preset": "bit_flip_qec"},
                        explain_prompt=BiText(
                            es="Reflexiona sobre el límite del código: ¿qué pasaría si inyectaras un error Z en q0 dentro de este circuito de 3 qubits?",
                            en="Reflect on the code's limitation: what happens if you instead inject a phase error Z on q0 inside this 3-qubit circuit?",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-qec-distance",
                    prompt=BiText(
                        es="Un código cuántico con parámetros [[15, 1, 5]] utiliza 15 qubits físicos para codificar 1 lógico. ¿Cuántos errores simultáneos garantiza corregir?",
                        en="A [[15, 1, 5]] quantum code uses 15 physical qubits for 1 logical qubit. How many simultaneous errors can it deterministically correct?",
                    ),
                    options=[
                        BiText(es="1 error aislado de tipo Pauli antes de ambigüedad", en="1 isolated single-qubit Pauli error before ambiguity"),
                        BiText(es="5 errores arbitrarios iguales a la distancia d completa", en="5 arbitrary errors matching the full code distance d"),
                        BiText(es="2 errores simultáneos (⌊(5−1)/2⌋ = 2)", en="2 simultaneous errors (⌊(5−1)/2⌋ = 2)"),
                        BiText(es="15 errores, uno por cada qubit físico codificado", en="15 errors, one per physical data qubit in the block"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="La distancia d=5 permite detectar hasta d−1=4 errores y corregir hasta ⌊(d−1)/2⌋ = 2 errores.",
                        en="Code distance d=5 detects up to d−1=4 errors and corrects up to ⌊(d−1)/2⌋ = 2 errors.",
                    ),
                ),
                QuizQuestion(
                    id="q2-qec-nocollapse",
                    prompt=BiText(
                        es="¿Por qué medir el estabilizador Z₀Z₁ en |ψL⟩ = α|000⟩ + β|111⟩ NO destruye la superposición lógica?",
                        en="Why does measuring stabilizer Z₀Z₁ on |ψL⟩ = α|000⟩ + β|111⟩ NOT collapse the logical superposition?",
                    ),
                    options=[
                        BiText(es="Porque Z₀Z₁ es un operador no hermítico sin espectro discreto", en="Because Z₀Z₁ is non-Hermitian and induces no projective readout"),
                        BiText(es="Porque el circuito extrae el síndrome evitando toda ancilla física", en="Because stabilizer syndromes read data parity without ancillas"),
                        BiText(es="Porque la codificación fuerza α = 0 siempre en códigos CSS", en="Because stabilizer encoding always fixes α = 0 in CSS codes"),
                        BiText(es="Porque |000⟩ y |111⟩ comparten autovalor +1 ocultando α y β", en="Because |000⟩ and |111⟩ share +1 eigenvalue, hiding α and β"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Z₀Z₁|000⟩ = +|000⟩ y Z₀Z₁|111⟩ = +|111⟩, luego no extrae ninguna información sobre si el qubit lógico es 0 o 1.",
                        en="Z₀Z₁ has identical +1 eigenvalue on both |000⟩ and |111⟩, learning zero bits about the encoded state.",
                    ),
                ),
                QuizQuestion(
                    id="q3-qec-singleton",
                    prompt=BiText(
                        es="Por la Cota Cuántica de Singleton (n − k ≥ 2(d − 1)), ¿cuál es el número MÍNIMO de qubits físicos necesarios para corregir CUALQUIER error de 1 qubit (X, Y o Z; k=1, d=3)?",
                        en="By the Quantum Singleton Bound (n − k ≥ 2(d − 1)), what is the MINIMUM physical qubit count n needed to correct ANY 1-qubit error (X, Y, or Z; k=1, d=3)?",
                    ),
                    options=[
                        BiText(es="n = 3 qubits (código de repetición clásico extendido [3, 1, 3])", en="n = 3 qubits (extended classical repetition block [3, 1, 3])"),
                        BiText(es="n = 5 qubits (el código perfecto mínimo [[5,1,3]])", en="n = 5 qubits (the minimal perfect [[5,1,3]] code)"),
                        BiText(es="n = 7 qubits (el código CSS mínimo posible de Steane [[7,1,3]])", en="n = 7 qubits (Steane [[7,1,3]] is the smallest possible)"),
                        BiText(es="n = 9 qubits (el código concatenado original de Shor [[9,1,3]])", en="n = 9 qubits (Shor's concatenated [[9,1,3]] bound)"),
                    ],
                    correct_index=1,
                    misconception_tag="qec-singleton-distance",
                    explanation=BiText(
                        es="n − 1 ≥ 2(3 − 1) = 4 ⇒ n ≥ 5. El código de 3 qubits es solo [3,1,3] clásico ([[3,1,1]] cuántico porque d_Z = 1); el verdadero mínimo cuántico d=3 es [[5,1,3]].",
                        en="n − 1 ≥ 2(3 − 1) = 4 ⇒ n ≥ 5. The 3-qubit repetition code is only [3,1,3] classical (quantum [[3,1,1]] with d_Z=1); [[5,1,3]] saturates the n=5 quantum minimum.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Por qué es imposible construir un código estabilizador cuántico de 3 qubits con distancia d=3 que corrija simultáneamente 1 error X y 1 error Z?",
                        en="Tier 2 (Reasoning): Why is it mathematically impossible to build a 3-qubit distance-3 quantum stabilizer code correcting both 1 X error and 1 Z error?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Para corregir errores X, Y, Z distintos en 3 qubits más la identidad harían falta 1 + 3·3 = 10 síndromes ortogonales × 2 estados lógicos = dim 20 > 2³ = 8.",
                            en="Distinguishing no-error plus X, Y, Z errors across 3 qubits needs 1 + 3·3 = 10 syndrome subspaces × 2 logical dimensions = 20 > 2³ = 8.",
                        ),
                        BiText(
                            es="Porque un sistema de 3 qubits solo permite medir un estabilizador global Z₀Z₁Z₂ antes de violar el teorema de no-clonación.",
                            en="Because a 3-qubit register admits at most one global Z₀Z₁Z₂ stabilizer before violating the no-cloning theorem.",
                        ),
                        BiText(
                            es="Porque las matrices de Pauli en 3 qubits no conmutan por pares y prohíben definir tanto estabilizadores X como Z simultáneamente.",
                            en="Because multi-qubit Pauli strings on 3 qubits never commute pairwise, preventing any simultaneous X and Z checks.",
                        ),
                        BiText(
                            es="Porque el código de 3 qubits únicamente funciona en fotónica donde no existen errores de fase Z.",
                            en="Because 3-qubit repetition codes exist solely in photonic chips where Z dephasing errors never physically happen.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="El conteo de Hamming cuántico (cota de Hamming no degenerada ∑_{j=0}^t C(n,j) 3^j ≤ 2^{n-k}) y Singleton coinciden: 1 + 3n ≤ 2^{n-1} falla para n=3 (10 > 4) y n=4 (13 > 8), funcionando por primera vez en n=5 (16 ≤ 16).",
                        en="Quantum Hamming packing (1 + 3n ≤ 2^{n-1}) fails at n=3 (10 > 4) and n=4 (13 > 8), and saturates tightly at n=5 (16 = 16) for [[5,1,3]].",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="Stabilizer Codes and Quantum Error Correction",
                    authors_or_org="Daniel Gottesman (PhD Thesis / Caltech)",
                    year=1997,
                    url="https://arxiv.org/abs/quant-ph/9705052",
                ),
                Reference(
                    title="Perfect Quantum Error-Correcting Code ([[5,1,3]])",
                    authors_or_org="R. Laflamme, C. Miquel, J. P. Paz, W. H. Zurek (PRL)",
                    year=1996,
                    url="https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.77.198",
                ),
            ],
            tags=["qec", "stabilizers", "singleton-bound", "steane", "syndrome"],
        ),
        Lesson(
            id="qec-surface-threshold",
            track_id="spec-qec",
            order=2,
            title=BiText(
                es="Surface Codes, Teorema del Umbral (Willow) y Lattice Surgery",
                en="Surface Codes, the Threshold Theorem (Willow) & Lattice Surgery",
            ),
            summary=BiText(
                es="Por qué el código de superficie es el caballo de batalla 2D, cómo funciona el escalado exponencial por debajo del umbral y cómo se ejecutan CNOTs lógicos por cirugía de red.",
                en="Why rotated Surface Codes dominate 2D grids, below-threshold exponential error suppression, and logical CNOTs via lattice surgery.",
            ),
            difficulty="advanced",
            estimated_minutes=55,
            prerequisites=["qec-stabilizers-basics"],
            learning_objectives=[
                BiText(
                    es="Identificar plaquetas X y Z, cadenas de error y operadores lógicos en un Surface Code rotado [[d², 1, d]].",
                    en="Identify X/Z plaquettes, error chains, and logical strings in a rotated [[d², 1, d]] Surface Code.",
                ),
                BiText(
                    es="Calcular la supresión exponencial ε_L ∝ (p / p_th)^{(d+1)/2} cuando la tasa física p < p_th.",
                    en="Apply the scaling law ε_L ∝ (p / p_th)^{(d+1)/2} below threshold p < p_th.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. El Teorema del Umbral y el Hito Below-Threshold",
                        en="1. The Threshold Theorem & Below-Threshold Scaling",
                    ),
                    body=BiText(
                        es="En un **Surface Code rotado** `[[d², 1, d]]` sobre una rejilla 2D con conectividad únicamente entre vecinos cercanos, el umbral de error de circuito es extraordinariamente tolerante: $p_{\\text{th}} \\approx 0.7\\% - 1\\%$. Cuando el error físico $p < p_{\\text{th}}$, aumentar la distancia $d$ reduce exponencialmente el error lógico por ciclo $\\varepsilon_L$. El procesador **Willow** de Google demostró un factor de supresión $\\Lambda \\approx 2.14$ al pasar de $d=3 \\to 5 \\to 7$, alcanzando una memoria lógica que vive más que el mejor qubit físico del chip.",
                        en="A rotated **Surface Code** `[[d², 1, d]]` needs only nearest-neighbor 2D couplings while offering a remarkably high circuit-level threshold $p_{\\text{th}} \\approx 0.7\\% - 1\\%$. Whenever physical noise sits below threshold ($p < p_{\\text{th}}$), increasing code distance $d$ suppresses logical error per cycle $\\varepsilon_L$ exponentially. Google's **Willow** chip achieved suppression factor $\\Lambda \\approx 2.14$ stepping from $d=3 \\to 5 \\to 7$, achieving a logical memory lifetime surpassing every constituent physical qubit.",
                    ),
                    equations=[
                        r"\varepsilon_L \approx C \left(\frac{p}{p_{\text{th}}}\right)^{\frac{d+1}{2}} \propto \Lambda^{-\frac{d}{2}}, \quad \Lambda = \frac{\varepsilon_L(d)}{\varepsilon_L(d+2)} > 1",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Operaciones Lógicas por Lattice Surgery",
                        en="2. Logical Operations via Lattice Surgery",
                    ),
                    body=BiText(
                        es="En chips planos 2D no podemos cruzar cables para hacer un CNOT transversal entre parches distantes. La solución es **Lattice Surgery**: fusionar (*merge*) temporalmente los bordes de dos parches de Surface Code midiendo estabilizadores conjuntos de frontera ($Z_L \\otimes Z_L$ o $X_L \\otimes X_L$) y luego separarlos (*split*), implementando puertas entrelazadas lógicas sin conectividad física larga.",
                        en="In planar 2D chips we cannot cross long transversal CNOT wires across distant patches. **Lattice Surgery** solves this locally by temporarily merging neighboring patch edges through joint boundary parity checks ($Z_L \\otimes Z_L$ or $X_L \\otimes X_L$) and splitting them again, implementing fault-tolerant entangling gates using nearest-neighbor wiring.",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="surface_code",
                preset_id="d3",
                title=BiText(
                    es="Simulador Interactivo de Surface Code Rotado (d=3 y d=5)",
                    en="Interactive Rotated Surface Code Simulator (d=3 & d=5)",
                ),
                instructions=BiText(
                    es="Haz clic en qubits de datos para inyectar errores X, Z o Y, observa encenderse las plaquetas estabilizadoras Z/X, ejecuta el decodificador MWPM exacto y compara la tasa lógica d=3 vs d=5 debajo y encima del umbral.",
                    en="Click data qubits to inject X, Z, or Y faults, watch Z/X stabilizer plaquettes light up, run the exact MWPM decoder, and benchmark d=3 vs d=5 logical error rates below/above threshold.",
                ),
                missions=[
                    LabMission(
                        id="mission-surface-mwpm",
                        title=BiText(
                            es="Misión POE: Inyecta errores y decodifica síndromes con MWPM",
                            en="POE Mission: Inject Data Faults & Decode Syndromes via MWPM",
                        ),
                        poe_predict_prompt=BiText(
                            es="En una grilla d=3 del Surface Code, inyectas 1 único error X en un qubit interior. ¿Cuántas plaquetas estabilizadoras Z adyacentes esperas ver encendidas, y logra MWPM corregirlo?",
                            en="On a d=3 Surface Code grid, you inject 1 single X fault on an interior data qubit. How many adjacent Z stabilizer plaquettes light up, and can MWPM heal it?",
                        ),
                        poe_predict_options=[
                            BiText(es="4 plaquetas X vecinas; MWPM falla siempre en errores de peso 1", en="4 neighboring X plaquettes light up; MWPM always fails at weight-1 errors"),
                            BiText(es="2 plaquetas Z adyacentes (pares); MWPM empareja ambas y corrige al 100%", en="2 adjacent Z plaquettes (endpoints); MWPM pairs them and heals 100%"),
                            BiText(es="Ninguna plaqueta visible; el error X solo cambia fronteras lógicas X_L", en="Zero plaquettes light up; single X flips commute with all stabilizers"),
                            BiText(es="Todas las plaquetas de la fila horizontal completan un operador lógico", en="Every plaquette across the entire horizontal row flips into a logical fault"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Inyecta al menos 1 error en el Surface Code Lab y ejecuta el botón de decodificación MWPM para comprobar el emparejamiento de defectos.",
                            en="Inject at least 1 fault in the Surface Code Lab and run the MWPM decoder to observe defect matching and logical status.",
                        ),
                        verify_kind="surface_decode",
                        verify_params={"min_errors": 1},
                        explain_prompt=BiText(
                            es="Prueba ahora inyectar 2 errores X contiguos cruzando d=3: al superar ⌊(3−1)/2⌋ = 1, observarás cómo MWPM elige la cadena corta complementaria produciendo un error lógico X_L.",
                            en="Now try injecting 2 aligned X faults across d=3: exceeding weight ⌊(3−1)/2⌋ = 1 tricks MWPM into closing the loop with the shorter boundary path, causing a logical X_L flip.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-surface-lambda",
                    prompt=BiText(
                        es="Si un procesador QEC logra un factor de supresión Λ = 2.0 al incrementar la distancia d en +2, ¿cómo cambia el error lógico al pasar de d=3 a d=9?",
                        en="If a QEC processor achieves suppression factor Λ = 2.0 per Δd=+2 step, how does logical error change from d=3 to d=9?",
                    ),
                    options=[
                        BiText(es="Se reduce 8× (2³ = 8 veces menor tras tres saltos de +2)", en="Reduced 8× (2³ = 8 times lower across three Δd=+2 jumps)"),
                        BiText(es="Se reduce exactamente a la mitad (2× menor lineal en distancia)", en="Exactly halved (2× lower linearly with extra distance)"),
                        BiText(es="Se reduce apenas un 10% por ruido adicional de lectura", en="Reduced only 10% due to extra ancilla readout errors"),
                        BiText(es="Aumenta 8× al tener mayor número de qubits físicos expuestos", en="Increases 8× because more physical qubits suffer noise"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="De d=3 a d=9 hay tres saltos de Δd=2 (3→5→7→9), por lo que el error lógico se divide por Λ³ = 2³ = 8.",
                        en="d=3 → 5 → 7 → 9 spans three Δd=2 steps, cutting logical error by Λ³ = 2³ = 8.",
                    ),
                ),
                QuizQuestion(
                    id="q2-lattice-surgery",
                    prompt=BiText(
                        es="¿Para qué sirve la técnica de Lattice Surgery en procesadores planos con Surface Code?",
                        en="What is Lattice Surgery used for in planar Surface Code architectures?",
                    ),
                    options=[
                        BiText(es="Para fabricar uniones Josephson con menor fluctuación crítica", en="To anneal Josephson junctions with lower critical variance"),
                        BiText(es="Para enfriar pasivamente las líneas coaxiales hacia el plato 15 mK", en="To passively cool microwave coaxial wiring toward 15 mK"),
                        BiText(es="Para ejecutar puertas entrelazantes (CNOT) midiendo fronteras locales", en="To run logical CNOTs by merging/measuring local patch borders"),
                        BiText(es="Para suprimir por completo los decodificadores MWPM en tiempo real", en="To eliminate real-time MWPM syndrome decoders completely"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Lattice Surgery evita movimientos de larga distancia implementando mediciones conjuntas XX/ZZ mediante parches de enrutamiento locales.",
                        en="Lattice surgery avoids long-range physical routing by realizing joint Pauli measurements along patch boundaries.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="Surface Codes: Towards Practical Large-Scale Quantum Computation",
                    authors_or_org="A. G. Fowler, M. Mariantoni, J. M. Martinis, A. N. Cleland",
                    year=2012,
                    url="https://arxiv.org/abs/1208.0928",
                ),
                Reference(
                    title="Quantum Error Correction Below the Surface Code Threshold (Willow)",
                    authors_or_org="Google Quantum AI (Nature)",
                    year=2025,
                    url="https://www.nature.com/articles/s41586-024-08449-y",
                ),
            ],
            tags=["surface-code", "threshold", "lattice-surgery", "willow"],
        ),
        Lesson(
            id="qec-qldpc-frontier",
            track_id="spec-qec",
            order=3,
            title=BiText(
                es="Frontera QEC: Códigos qLDPC (Gross Code), Bosónicos (GKP/Cat), Decodificadores y Magic State Cultivation",
                en="QEC Frontier: qLDPC (Gross Code), Bosonic (GKP/Cat), Decoders & Magic State Cultivation",
            ),
            summary=BiText(
                es="Cómo reducir la sobrecarga de 1000:1 a ~10:1 con qLDPC, códigos bosónicos de AWS/Alice&Bob, decodificadores MWPM/BP+OSD en tiempo real y Magic State Cultivation.",
                en="Slashing qubit overhead from 1000:1 toward ~10:1 with qLDPC, bosonic cat/GKP qubits, real-time MWPM/BP+OSD decoders, and Magic State Cultivation.",
            ),
            difficulty="frontier",
            estimated_minutes=60,
            prerequisites=["qec-surface-threshold"],
            learning_objectives=[
                BiText(
                    es="Comparar la tasa de codificación k/n del Surface Code (O(1/d²)) frente a códigos qLDPC Bivariate Bicycle como [[144, 12, 12]].",
                    en="Compare k/n encoding rate of Surface Codes vs. Bivariate Bicycle qLDPC codes like [[144, 12, 12]].",
                ),
                BiText(
                    es="Explicar el rol del Teorema Eastin-Knill, los decodificadores MWPM/BP+OSD y el cultivo de estados mágicos (Magic State Cultivation).",
                    en="Explain Eastin–Knill, MWPM vs. BP+OSD syndrome decoders, and Magic State Cultivation for T gates.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. La Revolución qLDPC y el Código 'Gross' de IBM",
                        en="1. The qLDPC Revolution & IBM's Gross Code",
                    ),
                    body=BiText(
                        es="El Surface Code solo guarda $k=1$ qubit lógico por parche ($O(d^2)$ físicos). En contraste, los códigos **qLDPC** (*Quantum Low-Density Parity-Check*) mantienen bajo peso en cada chequeo pero permiten conexiones no locales, logrando tasa constante $k = \\Theta(n)$ y distancia creciente. Un hito clave es el **Gross Code `[[144, 12, 12]]`** (Bravyi et al., Nature 2024): codifica **12 qubits lógicos con distancia 12** usando solo 288 qubits físicos (144 datos + 144 chequeos), una mejora de ~10× en eficiencia frente al Surface Code.",
                        en="Surface Codes encode just $k=1$ logical qubit per $O(d^2)$ patch. **qLDPC** codes keep parity check weights constant while adding sparse non-local couplings, achieving constant rate $k = \\Theta(n)$. IBM's **Gross Code `[[144, 12, 12]]`** (Nature 2024) stores **12 distance-12 logical qubits** in 288 total physical qubits (144 data + 144 ancillas)—roughly 10× more qubit-efficient than Surface Codes.",
                    ),
                    equations=[
                        r"\text{Surface: } [[d^2, 1, d]] \implies \frac{k}{n} \to 0 \quad \text{vs.} \quad \text{qLDPC (Gross): } [[144, 12, 12]]",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Códigos Bosónicos, Decodificadores en Tiempo Real y Magic States",
                        en="2. Bosonic Codes, Real-Time Decoders & Magic States",
                    ),
                    body=BiText(
                        es="* **Códigos Bosónicos (Cat / GKP)**: codifican un qubit dentro de los múltiples fotones de un oscilador armónico (ej. AWS Ocelot, Alice & Bob), suprimiendo exponencialmente bit-flips desde el hardware.\n* **Decodificadores**: cada ciclo de Surface Code (~1 µs en superconductores) genera síndromes que el decodificador (**MWPM / Union-Find** para Surface Code; **BP+OSD** o redes neuronales como AlphaQubit para qLDPC/correlaciones) debe resolver sin acumular *backlog*.\n* **Universalidad (Eastin-Knill)**: ningún código tiene todas las puertas universales transversales. Para puertas no-Clifford ($T$) inyectamos **estados mágicos** $|T\\rangle = (|0\\rangle + e^{i\\pi/4}|1\\rangle)/\\sqrt{2}$. El avance de **Magic State Cultivation** (2024-2025) reduce en un orden de magnitud el costo espacial frente a la destilación clásica 15-a-1.",
                        en="* **Bosonic Codes (Cat / GKP)**: embed redundancy inside multi-photon harmonic resonator modes (AWS Ocelot, Alice & Bob), exponentially suppressing bit-flips directly in hardware.\n* **Real-Time Decoders**: MWPM / Union-Find for Surface Codes and BP+OSD or neural decoders (AlphaQubit) for qLDPC must keep pace with ~1 µs cycle latencies to avoid syndrome backlog.\n* **Non-Clifford Universality (Eastin–Knill)**: no QEC code admits a fully transversal universal gate set. **Magic State Cultivation** (2024–2025) shrinks the spacetime footprint required to prepare high-fidelity $|T\\rangle$ states by an order of magnitude vs. legacy 15-to-1 distillation.",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="sandbox",
                preset_id="qldpc_parity_check",
                title=BiText(
                    es="Sandbox QEC: Verificador CSS H_X·H_Z^T = 0 y Tasa qLDPC vs. Surface",
                    en="QEC Sandbox: CSS Check H_X·H_Z^T = 0 & qLDPC vs. Surface Rate",
                ),
                instructions=BiText(
                    es="Ejecuta el template `qldpc_parity_check` en el Sandbox para verificar la condición de conmutación CSS en [[7,1,3]] (Steane) y comparar la tasa de codificación k/n frente al Gross Code [[144,12,12]].",
                    en="Run the `qldpc_parity_check` Sandbox template to check CSS commutativity H_X·H_Z^T = 0 (mod 2) on Steane [[7,1,3]] and benchmark logical encoding efficiency against the [[144,12,12]] Gross Code.",
                ),
                missions=[
                    LabMission(
                        id="mission-qldpc-check",
                        title=BiText(
                            es="Misión POE: Verifica conmutación CSS y ganancia espacial qLDPC",
                            en="POE Mission: Verify CSS Commutativity & qLDPC Spatial Gain",
                        ),
                        poe_predict_prompt=BiText(
                            es="Para proteger 12 qubits lógicos a distancia d=12, el Surface Code rotado estándar (2d²−1 qubits por parche incluyendo ancillas) consume ~3444 qubits frente a 288 del Gross Code [[144,12,12]]. ¿Qué exige la estructura matemática CSS (H_X H_Z^T mod 2) para medir ambos síndromes sin destruirse?",
                            en="Encoding 12 distance-12 logical qubits requires ~3,444 physical qubits with rotated Surface patches vs. 288 total in [[144,12,12]] Gross Code. What condition must CSS parity matrices H_X and H_Z satisfy so stabilizers commute?",
                        ),
                        poe_predict_options=[
                            BiText(es="H_X y H_Z deben ser diagonales con determinante igual a cero", en="H_X and H_Z must both be diagonal matrices with determinant zero"),
                            BiText(es="H_X · H_Z^T ≡ 0 (mod 2) garantizando intersecciones pares X/Z", en="H_X · H_Z^T ≡ 0 (mod 2) ensuring even X/Z overlap per pair"),
                            BiText(es="H_X + H_Z ≡ I (mod 2) eliminando todas las puertas Clifford CNOT", en="H_X + H_Z ≡ I (mod 2) eliminating all CNOT syndrome checks"),
                            BiText(es="Cada fila debe tener peso lineal n/2 rompiendo el carácter LDPC", en="Every row requires dense O(n) weight dropping the sparse LDPC bound"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Ejecuta `qldpc_parity_check` en el Sandbox y comprueba que `(H_X @ H_Z.T) % 2` sea la matriz nula y observa el ahorro ~12× de qubits.",
                            en="Execute `qldpc_parity_check` in the Sandbox and verify `(H_X @ H_Z.T) % 2 == 0` alongside the ~12× physical qubit savings.",
                        ),
                        verify_kind="manual_poe",
                        verify_params={"template": "qldpc_parity_check"},
                        explain_prompt=BiText(
                            es="Conecta QEC con Hardware (Módulo 2): ¿por qué qLDPC necesita conectividad de medio/largo alcance (como átomos neutros o multicapa) mientras Surface Code corre en grilla plana 2D?",
                            en="Connect QEC to Hardware: explain why qLDPC demands non-local couplings (ideal for neutral atoms or multi-layer routing) whereas Surface Codes sit purely planar.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-gross-code",
                    prompt=BiText(
                        es="¿Cuántos qubits lógicos y qué distancia de código alcanza el Gross Code Bivariate Bicycle [[144, 12, 12]]?",
                        en="How many logical qubits and what code distance does the [[144, 12, 12]] Bivariate Bicycle Gross Code achieve?",
                    ),
                    options=[
                        BiText(es="1 qubit lógico con distancia 12 por parche unitario", en="1 logical qubit with distance 12 per unit patch"),
                        BiText(es="144 qubits lógicos con distancia 12 sin ancillas extra", en="144 logical qubits with distance 12 and zero ancillas"),
                        BiText(es="12 qubits lógicos con distancia 12 en 144 datos", en="12 logical qubits with distance 12 on 144 data qubits"),
                        BiText(es="12 qubits lógicos con distancia 144 de umbral alto", en="12 logical qubits with high-threshold distance 144"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="En la notación [[n, k, d]], n=144 qubits de datos codifican k=12 qubits lógicos con distancia d=12.",
                        en="In [[n, k, d]] notation, n=144 data qubits encode k=12 logical qubits at distance d=12.",
                    ),
                ),
                QuizQuestion(
                    id="q2-eastin-knill",
                    prompt=BiText(
                        es="¿Por qué la tolerancia a fallos requiere inyección/cultivo de estados mágicos (|T⟩) además de puertas Clifford?",
                        en="Why does fault-tolerant computing require magic state distillation/cultivation for |T⟩ in addition to Clifford gates?",
                    ),
                    options=[
                        BiText(es="Porque Clifford sí es universal pero demasiado lento en chips", en="Because Clifford gates are universal yet slow on QPU hardware"),
                        BiText(es="Porque las compuertas no-Clifford T rompen la unitariedad lógica", en="Because non-Clifford T rotations fail to preserve unitarity"),
                        BiText(es="Para evitar por completo la extracción de síndromes en ancillas", en="To skip stabilizer syndrome extraction circuits completely"),
                        BiText(es="Por Eastin–Knill: ningún código QEC tiene conjunto universal transversal", en="By Eastin–Knill: no QEC code admits a fully transversal universal set"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Eastin–Knill demuestra que las puertas transversales forman siempre un grupo finito no universal; la puerta T se inyecta mediante estados mágicos.",
                        en="Eastin–Knill proves transversal gates cannot be computationally universal; non-Clifford T gates come from magic state injection.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="High-threshold and low-overhead fault-tolerant quantum memory (qLDPC Gross Code)",
                    authors_or_org="S. Bravyi et al. / IBM Quantum (Nature)",
                    year=2024,
                    url="https://www.nature.com/articles/s41586-024-07107-7",
                ),
                Reference(
                    title="Magic State Cultivation: Growing T states as cheap as CNOT gates",
                    authors_or_org="C. Gidney, N. Shutty, C. Jones",
                    year=2024,
                    url="https://arxiv.org/abs/2409.17595",
                ),
            ],
            tags=["qldpc", "gross-code", "bosonic", "decoders", "magic-states", "ftqc"],
        ),
    ],
)
