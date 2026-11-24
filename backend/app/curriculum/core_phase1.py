"""Core Phase 1: Quantum Mechanics Foundations, Entanglement, and Open Quantum Systems."""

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
                es="Estado, evolución unitaria, regla de Born y sistemas compuestos; parametrización geométrica (θ, φ) de un qubit puro y radio interior r < 1 para estados mixtos.",
                en="State space, unitary evolution, Born rule, composite systems, and (θ, φ) Bloch Sphere geometry for pure states plus interior radius r < 1 for mixed states.",
            ),
            difficulty="beginner",
            estimated_minutes=45,
            prerequisites=["math-prob-complexity"],
            learning_objectives=[
                BiText(
                    es="Enunciar los 4 postulados de la mecánica cuántica aplicada al cómputo y explicar el colapso proyectivo.",
                    en="State the 4 postulates of quantum mechanics applied to computation and explain projective collapse.",
                ),
                BiText(
                    es="Mapear cualquier estado puro de 1 qubit a coordenadas (x, y, z) en la Esfera de Bloch y reconocer estados mixtos con ||r|| < 1.",
                    en="Map any pure 1-qubit state to coordinates (x, y, z) on the Bloch Sphere and recognize mixed states inside (||r|| < 1).",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Los 4 Postulados Operativos",
                        en="1. The 4 Operational Postulates",
                    ),
                    body=BiText(
                        es="1) **Espacio de Estados**: un sistema aislado vive en un espacio de Hilbert $\\mathcal{H}$ mediante un vector unitario $|\\psi\\rangle$. 2) **Evolución**: entre mediciones evoluciona por un operador unitario reversible $|\\psi'\\rangle = U|\\psi\\rangle$. 3) **Medición (Regla de Born)**: al medir en una base ortonormal $\\{|m\\rangle\\}$, el resultado $m$ ocurre con probabilidad $p(m)=|\\langle m|\\psi\\rangle|^2$ y el estado colapsa proyectivamente a $|m\\rangle$. 4) **Sistemas Compuestos**: el espacio conjunto se construye con el producto tensorial $\\mathcal{H}_A \\otimes \\mathcal{H}_B$.",
                        en="1) **State Space**: an isolated quantum system lives in a complex Hilbert space $\\mathcal{H}$ described by a unit state vector $|\\psi\\rangle$. 2) **Evolution**: closed-system evolution is reversible and unitary, $|\\psi'\\rangle = U|\\psi\\rangle$. 3) **Measurement (Born Rule)**: measuring in an orthonormal basis $\\{|m\\rangle\\}$ yields outcome $m$ with probability $p(m)=|\\langle m|\\psi\\rangle|^2$ and projects the state onto $|m\\rangle$. 4) **Composite Systems**: joint state spaces combine through the tensor product $\\mathcal{H}_A \\otimes \\mathcal{H}_B$.",
                    ),
                    equations=[
                        r"|\psi\rangle = \cos\left(\frac{\theta}{2}\right)|0\rangle + e^{i\phi}\sin\left(\frac{\theta}{2}\right)|1\rangle",
                        r"\vec{r} = (x, y, z) = (\sin\theta\cos\phi,\; \sin\theta\sin\phi,\; \cos\theta)",
                    ],
                    callout=BiText(
                        es="Observa el factor θ/2: en la Esfera de Bloch estados ortogonales como |0⟩ y |1⟩ están a 180° (polos opuestos), ¡no a 90° como en ℝ²!",
                        en="Notice the half-angle θ/2: on the Bloch sphere, orthogonal basis states |0⟩ and |1⟩ sit 180° apart (opposite poles), not 90° as in ℝ²!",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Geometría de la Esfera de Bloch y Puntos Cardinales",
                        en="2. Bloch Sphere Geometry, Cardinal Points & Mixed Interior",
                    ),
                    body=BiText(
                        es="Todo estado puro de 1 qubit (salvo fase global irrelevante) corresponde a un punto único en la superficie de la esfera unitaria ($\\|\\vec{r}\\|=1$): los polos $+Z, -Z$ son $|0\\rangle, |1\\rangle$; el ecuador $+X, -X$ contiene $|+\\rangle, |-\\rangle$; y el eje $\\pm Y$ aloja $|+i\\rangle, |-i\\rangle$. Si el qubit interactúa con ruido ambiental o está entrelazado con otro qubit no observado, su descripción local se vuelve mixta y el vector se encoge hacia el interior ($\\|\\vec{r}\\| < 1$).",
                        en="Every pure 1-qubit state maps uniquely (up to an unobservable global phase) onto the surface of the unit sphere ($\\|\\vec{r}\\|=1$): poles $+Z, -Z$ represent $|0\\rangle, |1\\rangle$; equatorial axes $+X, -X$ host $|+\\rangle, |-\\rangle$; and $\\pm Y$ hold $|+i\\rangle, |-i\\rangle$. Whenever environmental decoherence or entanglement with an unobserved partner reduces purity, the Bloch vector shrinks strictly inside the ball ($\\|\\vec{r}\\| < 1$).",
                    ),
                    equations=[
                        r"\rho = \frac{I + x X + y Y + z Z}{2}, \quad x^2 + y^2 + z^2 \le 1",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Numérico Paso a Paso: De Coordenadas Bloch a Probabilidades",
                        en="3. Worked Numerical Example: From Bloch Angles to Measurement Probabilities",
                    ),
                    body=BiText(
                        es="Supongamos $\\theta = \\frac{\\pi}{3}$ ($60^\\circ$) y $\\phi = \\frac{\\pi}{2}$ ($90^\\circ$):\n1) **Amplitudes**: $\\alpha = \\cos(\\frac{\\pi}{6}) = \\frac{\\sqrt{3}}{2} \\approx 0.866$, y $\\beta = e^{i\\pi/2}\\sin(\\frac{\\pi}{6}) = i \\cdot \\frac{1}{2} = 0.5i$.\n2) **Normalización**: $|\\alpha|^2 + |\\beta|^2 = \\frac{3}{4} + \\frac{1}{4} = 1$ ✓.\n3) **Coordenadas 3D en Bloch**: $x = \\sin(\\frac{\\pi}{3})\\cos(\\frac{\\pi}{2}) = 0$, $y = \\frac{\\sqrt{3}}{2} \\cdot 1 \\approx 0.866$, $z = \\cos(\\frac{\\pi}{3}) = 0.50$.\n4) **Regla de Born en base Z**: $P(0) = 0.75$, $P(1) = 0.25$.",
                        en="Consider $\\theta = \\frac{\\pi}{3}$ ($60^\\circ$) and $\\phi = \\frac{\\pi}{2}$ ($90^\\circ$):\n1) **Amplitudes**: $\\alpha = \\cos(\\frac{\\pi}{6}) = \\frac{\\sqrt{3}}{2} \\approx 0.866$, and $\\beta = e^{i\\pi/2}\\sin(\\frac{\\pi}{6}) = 0.5i$.\n2) **Normalization**: $|\\alpha|^2 + |\\beta|^2 = \\frac{3}{4} + \\frac{1}{4} = 1$ ✓.\n3) **3D Bloch Coordinates**: $x = \\sin(\\frac{\\pi}{3})\\cos(\\frac{\\pi}{2}) = 0$, $y = \\frac{\\sqrt{3}}{2} \\approx 0.866$, $z = \\cos(\\frac{\\pi}{3}) = 0.50$.\n4) **Z-Basis Born Probabilities**: $P(0) = 0.75$ ($75\\%$), $P(1) = 0.25$ ($25\\%$).",
                    ),
                    equations=[
                        r"|\psi\rangle = \frac{\sqrt{3}}{2}|0\rangle + \frac{i}{2}|1\rangle \implies \vec{r} = \left(0,\; \frac{\sqrt{3}}{2},\; \frac{1}{2}\right)",
                    ],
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
                        BiText(es="Eje +X (θ=π/2, φ=0, fase relativa +1)", en="+X axis (θ=π/2, φ=0, relative phase +1)"),
                        BiText(es="Eje +Y (θ=π/2, φ=π/2, fase relativa +i)", en="+Y axis (θ=π/2, φ=π/2, relative phase +i)"),
                        BiText(es="Eje −X (θ=π/2, φ=π, fase relativa −1)", en="−X axis (θ=π/2, φ=π, relative phase −1)"),
                        BiText(es="Polo −Z (θ=π, φ=0, estado base |1⟩)", en="−Z pole (θ=π, φ=0, computational |1⟩)"),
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
                        es="Si θ = 2π/3 en la Esfera de Bloch, ¿cuál es la probabilidad de medir |0⟩ en la base computacional?",
                        en="If θ = 2π/3 on the Bloch Sphere, what is the probability of measuring |0⟩ in the computational basis?",
                    ),
                    options=[
                        BiText(es="0.25, pues cos²(π/3) = (1/2)²", en="0.25, since cos²(π/3) = (1/2)²"),
                        BiText(es="0.75, pues cos²(π/6) = (√3/2)²", en="0.75, since cos²(π/6) = (√3/2)²"),
                        BiText(es="0.50, por estar cerca del ecuador", en="0.50, near equatorial balance"),
                        BiText(es="0.125, ya que cos³(π/3) = 1/8", en="0.125, since cos³(π/3) = 1/8"),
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
                        BiText(es="θ = π, φ = 0 en el polo sur", en="θ = π, φ = 0 at the south pole"),
                        BiText(es="θ = π/2, φ = π sobre el eje −X", en="θ = π/2, φ = π along −X"),
                        BiText(es="θ = 0, φ = π/2 en el polo norte", en="θ = 0, φ = π/2 at the north pole"),
                        BiText(es="θ = π/2, φ = π/2 sobre el eje +Y", en="θ = π/2, φ = π/2 along +Y"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="En θ=π/2 tenemos cos(π/4)=sin(π/4)=1/√2, y en φ=π/2 resulta e^{iπ/2} = +i en (+0, +1, 0).",
                        en="θ=π/2 yields equal 1/√2 weights while φ=π/2 sets relative phase e^{iπ/2} = +i at (0, 1, 0).",
                    ),
                ),
                QuizQuestion(
                    id="q4-collapse-repeat",
                    prompt=BiText(
                        es="Si mides |+⟩ en la base Z={|0⟩,|1⟩}, obtienes |1⟩, y acto seguido vuelves a medir inmediatamente en base Z sin aplicar puertas entre medio, ¿qué obtendrás?",
                        en="If you measure |+⟩ in the Z basis, obtain |1⟩, and immediately re-measure in the Z basis without intermediate gates, what happens?",
                    ),
                    options=[
                        BiText(es="50% |0⟩ y 50% |1⟩ como antes porque el estado recuerda su preparación |+⟩", en="50% |0⟩ and 50% |1⟩ again because the qubit remembers its initial |+⟩"),
                        BiText(es="100% |1⟩ por colapso proyectivo al autoestado |1⟩ recién observado", en="100% |1⟩ due to projective collapse onto the measured eigenstate |1⟩"),
                        BiText(es="100% |0⟩ siempre porque todo qubit excitado relaja al instante tras medir", en="100% |0⟩ because measurement instantly relaxes any qubit back to |0⟩"),
                        BiText(es="Un estado mixto uniforme que alterna |0⟩ y |1⟩ en cada lectura rápida", en="A uniform mixed state alternating |0⟩ and |1⟩ on every consecutive readout"),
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
                        BiText(
                            es="En hardware superconductor solo es posible leer cada qubit una sola vez antes de que desaparezca por completo.",
                            en="Superconducting hardware destroys the physical qubit on every shot so the second read must start from scratch.",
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
                        BiText(es="Un estado puro con fase global e^{iπ} no trivial", en="A pure state carrying a nontrivial e^{iπ} global phase"),
                        BiText(es="Una rotación incompleta antes de normalizar el vector de estado", en="An unnormalized state vector stopped mid-gate before scaling"),
                        BiText(es="Un estado mixto con pérdida de pureza por ruido o entrelazamiento parcial", en="A mixed state with reduced purity from noise or partial entanglement"),
                        BiText(es="Un qubit en una frecuencia de microondas por debajo de la banda nominal", en="A qubit idling at a microwave detuning below nominal resonance"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="La pureza es Tr(ρ²) = (1 + ||r||²)/2; estados puros están en la superficie (||r||=1) y el estado totalmente mixto I/2 en el origen (0,0,0).",
                        en="Purity equals (1 + ||r||²)/2; pure states sit on the unit shell while mixed states lie inside down to I/2 at the origin.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="IBM Quantum Learning — Basics of Quantum Information",
                    authors_or_org="John Watrous / IBM Quantum",
                    year=2025,
                    url="https://learning.quantum.ibm.com/course/basics-of-quantum-information",
                ),
                Reference(
                    title="Quantum Computation and Quantum Information (Ch. 1 & 2 — The Postulates)",
                    authors_or_org="M. A. Nielsen & I. L. Chuang",
                    year=2010,
                    url="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE",
                ),
            ],
            tags=["postulates", "bloch-sphere", "born-rule"],
        ),
        Lesson(
            id="qm-single-qubit-gates",
            track_id="core-qm",
            order=2,
            title=BiText(
                es="Puertas de 1 Qubit, Fase Global vs. Relativa e Interferencia",
                en="Single-Qubit Gates, Global vs. Relative Phase & Interference",
            ),
            summary=BiText(
                es="Rotaciones de Pauli (X, Y, Z), Hadamard (H), puertas de fase (S, T), descomposición ZYZ y por qué HZH = X es el corazón de la interferencia.",
                en="Pauli rotations (X, Y, Z), Hadamard (H), phase gates (S, T), ZYZ Euler decomposition, and why HZH = X powers quantum interference.",
            ),
            difficulty="beginner",
            estimated_minutes=40,
            prerequisites=["qm-postulates-bloch"],
            learning_objectives=[
                BiText(
                    es="Visualizar X, Y, Z, H, S, T como rotaciones de ángulo exacto en la Esfera de Bloch.",
                    en="Visualize X, Y, Z, H, S, T as exact axis rotations on the Bloch Sphere.",
                ),
                BiText(
                    es="Distinguir fase global inobservable (e^{iγ}|ψ⟩) de fase relativa observable mediante interferencia.",
                    en="Distinguish unobservable global phase (e^{iγ}|ψ⟩) from observable relative phase through interference.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Conjunto Universal de 1 Qubit",
                        en="1. Single-Qubit Gate Toolkit",
                    ),
                    body=BiText(
                        es="Las puertas **Pauli** $X, Y, Z$ rotan $\\pi$ radianes alrededor de los ejes $x, y, z$. La puerta **Hadamard** $H$ rota $\\pi$ alrededor del eje diagonal $(X+Z)/\\sqrt{2}$, mapeando $|0\\rangle \\leftrightarrow |+\\rangle$ y $|1\\rangle \\leftrightarrow |-\\rangle$. Las puertas de fase $S = R_z(\\pi/2)$ y $T = R_z(\\pi/4)$ introducen giros de precisión alrededor del eje $Z$ imprescindibles para escapar del grupo de Clifford y lograr universalidad.",
                        en="**Pauli gates** $X, Y, Z$ rotate by $\\pi$ radians around the $x, y, z$ axes. **Hadamard** $H$ rotates by $\\pi$ around the diagonal axis $(X+Z)/\\sqrt{2}$, mapping $|0\\rangle \\leftrightarrow |+\\rangle$ and $|1\\rangle \\leftrightarrow |-\\rangle$. Phase gates $S = R_z(\\pi/2)$ and $T = R_z(\\pi/4)$ rotate cleanly around $Z$ to move beyond the Clifford group and achieve universality.",
                    ),
                    equations=[
                        r"X = \begin{pmatrix}0 & 1\\ 1 & 0\end{pmatrix},\; Z = \begin{pmatrix}1 & 0\\ 0 & -1\end{pmatrix},\; S = \begin{pmatrix}1 & 0\\ 0 & i\end{pmatrix},\; T = \begin{pmatrix}1 & 0\\ 0 & e^{i\pi/4}\end{pmatrix}",
                        r"H Z H = X, \quad H X H = Z, \quad R_{\hat{n}}(\theta) = \exp\!\left(-i \frac{\theta}{2} \hat{n}\cdot\vec{\sigma}\right)",
                    ],
                    callout=BiText(
                        es="HZH = X demuestra la esencia algorítmica cuántica: un cambio de fase Z invisible en la base computacional se convierte en un bit-flip medible al encerrarlo entre Hadamards.",
                        en="HZH = X captures the essence of quantum algorithms: an invisible Z phase flip converts into a measurable X bit-flip when sandwiched between Hadamards.",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Descomposición Universal ZYZ y Fase Relativa vs. Global",
                        en="2. Universal ZYZ Decomposition & Global vs. Relative Phase",
                    ),
                    body=BiText(
                        es="Cualquier puerta unitaria arbitraria de 1 qubit $U \\in SU(2)$ puede factorizarse exactamente mediante tres rotaciones alrededor de ejes ortogonales: $U = e^{i\\alpha} R_z(\\beta) R_y(\\gamma) R_z(\\delta)$ (la compuerta `qc.u(theta, phi, lam, q)` en Qiskit). Mientras una **fase global** $e^{i\\alpha}$ multiplica a todas las amplitudes por igual y desaparece en $|e^{i\\alpha}\\langle m|\\psi\\rangle|^2$, una **fase relativa** cambia la diferencia de fase entre $|0\\rangle$ y $|1\\rangle$ y controla directamente qué camino se cancela o refuerza tras $H$.",
                        en="Any arbitrary single-qubit unitary $U$ decomposes cleanly into three orthogonal Euler rotations: $U = e^{i\\alpha} R_z(\\beta) R_y(\\gamma) R_z(\\delta)$ (implemented via `qc.u(theta, phi, lam, q)` in Qiskit). A **global phase** $e^{i\\alpha}$ scales every amplitude equally and vanishes inside $|e^{i\\alpha}\\langle m|\\psi\\rangle|^2$, whereas a **relative phase** shifts $|0\\rangle$ against $|1\\rangle$ and governs constructive or destructive interference after $H$.",
                    ),
                    equations=[
                        r"U(\theta, \phi, \lambda) = \begin{pmatrix} \cos(\theta/2) & -e^{i\lambda}\sin(\theta/2) \\ e^{i\phi}\sin(\theta/2) & e^{i(\phi+\lambda)}\cos(\theta/2) \end{pmatrix}",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Numérico Paso a Paso: Secuencia H → T → H",
                        en="3. Worked Numerical Example: H → T → H Interference",
                    ),
                    body=BiText(
                        es="Sigamos el vector $|0\\rangle$ a través de $H \\to T \\to H$:\n1) $H|0\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + |1\\rangle)$.\n2) $T(|+\\rangle) = \\frac{1}{\\sqrt{2}}(|0\\rangle + e^{i\\pi/4}|1\\rangle)$ (solo cambia la fase relativa en $|1\\rangle$).\n3) Aplicamos $H$ final usando $H|0\\rangle=(|0\\rangle+|1\\rangle)/\\sqrt{2}$ y $H|1\\rangle=(|0\\rangle-|1\\rangle)/\\sqrt{2}$:\n$H T H|0\\rangle = \\frac{1+e^{i\\pi/4}}{2}|0\\rangle + \\frac{1-e^{i\\pi/4}}{2}|1\\rangle$.\n4) Probabilidades: $P(0) = \\cos^2(\\pi/8) \\approx 85.4\\%$, $P(1) = \\sin^2(\\pi/8) \\approx 14.6\\%$. ¡La fase relativa controló la probabilidad final!",
                        en="Trace $|0\\rangle$ step by step through $H \\to T \\to H$:\n1) $H|0\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + |1\\rangle)$.\n2) $T(|+\\rangle) = \\frac{1}{\\sqrt{2}}(|0\\rangle + e^{i\\pi/4}|1\\rangle)$ (only $|1\\rangle$ picks up a relative phase).\n3) The final $H$ interferes both paths into $\\frac{1+e^{i\\pi/4}}{2}|0\\rangle + \\frac{1-e^{i\\pi/4}}{2}|1\\rangle$.\n4) Applying the Born rule gives $P(0) = \\cos^2(\\pi/8) \\approx 85.4\\%$ and $P(1) = \\sin^2(\\pi/8) \\approx 14.6\\%$!",
                    ),
                    equations=[
                        r"P(0) = \left|\frac{1 + e^{i\pi/4}}{2}\right|^2 = \cos^2\!\left(\frac{\pi}{8}\right) \approx 0.8536",
                    ],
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
                        BiText(es="|0⟩ en el polo norte", en="|0⟩ at the north pole"),
                        BiText(es="|+⟩ en el ecuador +X", en="|+⟩ along equatorial +X"),
                        BiText(es="|−⟩ en el ecuador −X", en="|−⟩ along equatorial −X"),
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
                        BiText(es="Sus probabilidades en base X se invierten respecto a |+⟩ y |−⟩", en="Their X-basis probabilities swap between |+⟩ and |−⟩"),
                        BiText(es="En nada: −1 = e^{iπ} es una fase global físicamente indistinguible", en="Nothing: −1 = e^{iπ} is a physically unobservable global phase"),
                        BiText(es="La pureza Tr(ρ²) cae a cero cuando hay signo negativo delante", en="The purity Tr(ρ²) drops toward zero whenever a minus sign leads"),
                        BiText(es="Sus fases relativas internas entre |0⟩ y |1⟩ duplican su ángulo φ", en="Their internal relative phase φ between |0⟩ and |1⟩ doubles"),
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
                        BiText(
                            es="Únicamente si aplicamos dos puertas Z seguidas (Z² = I), porque la duplicación del signo revierte el vector en la esfera.",
                            en="Only when applying two Z gates back to back (Z² = I), since doubling the minus sign flips the Bloch vector.",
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
                        BiText(es="Puerta I (Identidad nula)", en="Identity gate I (zero phase)"),
                        BiText(es="Puerta X (bit-flip en eje X)", en="X gate (X-axis bit-flip)"),
                        BiText(es="Puerta S (rotación Z de π/2)", en="S gate (π/2 Z-rotation)"),
                        BiText(es="Puerta Hadamard H (rotación diagonal)", en="Hadamard gate H (diagonal rotation)"),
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
                        es="¿A qué equivale una rotación Rx(π) salvo fase global?",
                        en="What does an Rx(π) rotation equal up to global phase?",
                    ),
                    options=[
                        BiText(es="Puerta X (concretamente −i X)", en="X gate (specifically −i X)"),
                        BiText(es="Puerta Z (concretamente −i Z)", en="Z gate (specifically −i Z)"),
                        BiText(es="Puerta H (diagonal X+Z)", en="H gate (diagonal X+Z)"),
                        BiText(es="Identidad I (rotación completa)", en="Identity I (full turn)"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Rx(θ) = cos(θ/2)I − i sin(θ/2)X; en θ=π da −i X (inversión bit-flip |0⟩ ↔ |1⟩).",
                        en="Rx(θ) = cos(θ/2)I − i sin(θ/2)X; at θ=π it reduces to −i X.",
                    ),
                ),
                QuizQuestion(
                    id="q5-zyz-universal",
                    prompt=BiText(
                        es="¿Cuántas rotaciones elementales alrededor de ejes Y y Z bastan para sintetizar CUALQUIER compuerta unitaria de 1 qubit (salvo fase global)?",
                        en="How many elementary Y and Z rotations suffice to synthesize ANY single-qubit unitary (up to global phase)?",
                    ),
                    options=[
                        BiText(es="1 rotación Z de fase variable únicamente", en="1 variable Z phase rotation only"),
                        BiText(es="3 rotaciones en secuencia Z-Y-Z (ángulos Euler)", en="3 rotations in Z-Y-Z order (Euler angles)"),
                        BiText(es="12 rotaciones como mínimo por teorema de Clifford", en="At least 12 rotations by Clifford bounds"),
                        BiText(es="No es posible sin entrelazar antes con CNOT", en="Impossible without first entangling via CNOT"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Todo operador en SU(2) tiene 3 grados de libertad reales (ángulos de Euler θ, φ, λ), cubiertos exactamente por Rz(φ) Ry(θ) Rz(λ).",
                        en="SU(2) has 3 real parameters (Euler angles), exactly captured by Rz(φ) Ry(θ) Rz(λ).",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="Qiskit API Reference — Standard Circuit Library Gates",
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
            tags=["gates", "phase", "hadamard", "pauli"],
        ),
        Lesson(
            id="qm-two-qubit-kickback",
            track_id="core-qm",
            order=3,
            title=BiText(
                es="Puertas de 2 Qubits, Convención Little-Endian y Phase Kickback",
                en="Two-Qubit Gates, Little-Endian Convention & Phase Kickback",
            ),
            summary=BiText(
                es="Domina el espacio tensorial de 2 qubits, el orden de bits |q1 q0⟩ en Qiskit, CNOT/CZ en superposición y el mecanismo de Phase Kickback que sustenta DJ, BV, Grover y QPE.",
                en="Master 2-qubit tensor spaces, Qiskit's |q1 q0⟩ little-endian bit ordering, CNOT/CZ action in superposition, and Phase Kickback powering DJ, BV, Grover, and QPE.",
            ),
            difficulty="intermediate",
            estimated_minutes=45,
            prerequisites=["qm-single-qubit-gates"],
            learning_objectives=[
                BiText(
                    es="Decodificar cadenas de bits |q_{n-1}...q_0⟩ en notación little-endian de Qiskit sin confundir control y objetivo.",
                    en="Decode Qiskit's little-endian |q_{n-1}...q_0⟩ bitstrings accurately without swapping control and target.",
                ),
                BiText(
                    es="Explicar cuándo CNOT entrelaza y cuándo permanece separable, y demostrar por qué (H⊗H)CNOT(H⊗H) invierte control y objetivo.",
                    en="Explain when CNOT creates entanglement vs. remains separable, and derive why (H⊗H)CNOT(H⊗H) flips control and target.",
                ),
                BiText(
                    es="Derivar el fenómeno de Phase Kickback sobre estados propios |−⟩ o U|u⟩=e^{iφ}|u⟩ como motor de los algoritmos cuánticos.",
                    en="Derive Phase Kickback on eigenstates such as |−⟩ or U|u⟩=e^{iφ}|u⟩ as the core engine behind quantum algorithms.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Espacio Tensorial de 2 Qubits y Ordenamiento Little-Endian en Qiskit",
                        en="1. Two-Qubit Tensor Space & Qiskit Little-Endian Bit Ordering",
                    ),
                    body=BiText(
                        es="Dos qubits viven en $\\mathbb{C}^2 \\otimes \\mathbb{C}^2 \\cong \\mathbb{C}^4$ con base computacional $\\{|00\\rangle, |01\\rangle, |10\\rangle, |11\\rangle\\}$. Un detalle práctico crítico donde tropiezan incluso programadores avanzados: **Qiskit ordena sus bitstrings en little-endian**, es decir $|q_{n-1} \\cdots q_1 q_0\\rangle$, donde `q0` siempre es el **bit más a la derecha**. Por ejemplo, si ejecutas `qc.x(0)` en un circuito de 2 qubits sin tocar `q1`, las cuentas (`counts`) devuelven `'01'`, ¡no `'10'`! Igualmente, para un vector estado `Statevector`, el índice `1` corresponde a $|01\\rangle$ (`q1=0, q0=1`) y el índice `2` a $|10\\rangle$ (`q1=1, q0=0`).",
                        en="Two qubits inhabit $\\mathbb{C}^2 \\otimes \\mathbb{C}^2 \\cong \\mathbb{C}^4$ spanned by $\\{|00\\rangle, |01\\rangle, |10\\rangle, |11\\rangle\\}$. A crucial practical convention trips up even experienced engineers: **Qiskit formats bitstrings in little-endian order**, meaning $|q_{n-1} \\cdots q_1 q_0\\rangle$ places `q0` at the **rightmost** character. Applying `qc.x(0)` on a 2-qubit circuit without touching `q1` produces measurement count `'01'`, NOT `'10'`! Likewise, inside `Statevector` array indexing, index `1` means $|01\\rangle$ (`q1=0, q0=1`) and index `2` means $|10\\rangle$ (`q1=1, q0=0`).",
                    ),
                    equations=[
                        r"|\psi\rangle_{q_1} \otimes |\phi\rangle_{q_0} = \begin{pmatrix}\alpha_1 \\ \beta_1\end{pmatrix} \otimes \begin{pmatrix}\alpha_0 \\ \beta_0\end{pmatrix} = \begin{pmatrix}\alpha_1\alpha_0 \\ \alpha_1\beta_0 \\ \beta_1\alpha_0 \\ \beta_1\beta_0\end{pmatrix} \;\begin{matrix}\leftarrow |00\rangle \\ \leftarrow |01\rangle\;(q_0=1) \\ \leftarrow |10\rangle\;(q_1=1) \\ \leftarrow |11\rangle\end{matrix}",
                    ],
                    callout=BiText(
                        es="Regla nemotécnica: en Qiskit `q0` es el dígito de las unidades ($2^0$, derecha) y `q_{n-1}` el más significativo ($2^{n-1}$, izquierda).",
                        en="Memory rule: in Qiskit `q0` is the least-significant units digit ($2^0$, rightmost) and `q_{n-1}` sits at the left ($2^{n-1}$).",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-little-endian-prep",
                        prompt=BiText(
                            es="En Qiskit inicializas un registro de 3 qubits en |000⟩ y aplicas únicamente `qc.x(0)` y `qc.x(2)`. ¿Qué cadena de bits imprime `get_counts()`?",
                            en="In Qiskit, you start 3 qubits in |000⟩ and apply only `qc.x(0)` and `qc.x(2)`. Which bitstring does `get_counts()` output?",
                        ),
                        options=[
                            BiText(es="'101', porque q2 está a la izquierda y q0 a la derecha en |q2 q1 q0⟩", en="'101', since q2 sits on the left and q0 sits on the right in |q2 q1 q0⟩"),
                            BiText(es="'110', porque los índices de qubit crecen de izquierda a derecha", en="'110', since qubit indices increase from left to right"),
                            BiText(es="'011', porque qc.x(0) activa los bits de menor índice arriba", en="'011', since qc.x(0) shifts active bits inward"),
                            BiText(es="'1010', porque se duplica el registro al medir en base Z", en="'1010', because measuring duplicates classical bits"),
                        ],
                        correct_index=0,
                        explanation=BiText(
                            es="En orden little-endian |q2 q1 q0⟩, q2=1, q1=0 y q0=1 forman el bitstring '101' (valor entero 5).",
                            en="In little-endian |q2 q1 q0⟩, setting q2=1, q1=0, q0=1 produces bitstring '101' (integer 5).",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Puertas Controladas (CNOT y CZ): Más Allá de la Tabla de Verdad Clásica",
                        en="2. Controlled Gates (CNOT & CZ): Beyond the Classical Truth Table",
                    ),
                    body=BiText(
                        es="Clásicamente pensamos la puerta **CNOT** (`cx(control, target)`) simplemente como: 'si el control es 1, invierte el objetivo'. En mecánica cuántica debemos escribir su operador completo: $\\text{CNOT}_{c\\to t} = |0\\rangle\\langle 0|_c \\otimes I_t + |1\\rangle\\langle 1|_c \\otimes X_t$. Por su parte, la puerta **CZ** (`cz(c, t)`) vale $\\operatorname{diag}(1,1,1,-1)$: ¡aplica fase $-1$ únicamente al estado $|11\\rangle$, por lo que **CZ es completamente simétrica** entre control y objetivo! Además, al rodear una CNOT con Hadamards en ambos qubits se cumple la identidad fundamental $(H\\otimes H)\\,\\text{CNOT}_{c\\to t}\\,(H\\otimes H) = \\text{CNOT}_{t\\to c}$: ¡en la base Hadamard $X$ (`|+⟩, |−⟩`) es el qubit objetivo quien modifica la fase del control!",
                        en="Classically we view **CNOT** (`cx(control, target)`) simply as 'if control is 1, flip target'. Quantumly, its full operator is $\\text{CNOT}_{c\\to t} = |0\\rangle\\langle 0|_c \\otimes I_t + |1\\rangle\\langle 1|_c \\otimes X_t$. Meanwhile, **CZ** (`cz(c, t)`) equals $\\operatorname{diag}(1,1,1,-1)$, adding phase $-1$ only to $|11\\rangle$—making **CZ completely symmetric** between control and target! Furthermore, conjugating CNOT with Hadamards on both qubits satisfies $(H\\otimes H)\\,\\text{CNOT}_{c\\to t}\\,(H\\otimes H) = \\text{CNOT}_{t\\to c}$: in the $X$ Hadamard basis (`|+⟩, |−⟩`), the target effectively flips the control!",
                    ),
                    equations=[
                        r"\text{CZ} = |00\rangle\langle 00| + |01\rangle\langle 01| + |10\rangle\langle 10| - |11\rangle\langle 11|, \quad (I\otimes H)\,\text{CNOT}\,(I\otimes H) = \text{CZ}",
                        r"(H \otimes H)\,\text{CNOT}_{0\to 1}\,(H \otimes H) = \text{CNOT}_{1\to 0}",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="3. Phase Kickback Paso a Paso y Verificación en Qiskit",
                        en="3. Phase Kickback Step-by-Step & Qiskit Verification",
                    ),
                    body=BiText(
                        es="El **Phase Kickback** (retroceso de fase) ocurre cuando el qubit objetivo se prepara en un estado propio de la operación controlada, típicamente $|-\\rangle = (|0\\rangle - |1\\rangle)/\\sqrt{2}$ respecto a $X$ ($X|-\\rangle = -|-\\rangle$). Hagamos la cuenta exacta sobre $|+\\rangle_c \\otimes |-\\rangle_t$ tras aplicar $\\text{CNOT}_{c\\to t}$:\n1) Expandimos el control: $\\frac{1}{\\sqrt{2}}(|0\\rangle_c + |1\\rangle_c)|-\\rangle_t$.\n2) CNOT aplica $I$ sobre $|-\\rangle$ cuando el control es $|0\\rangle$ y $X$ sobre $|-\\rangle$ cuando el control es $|1\\rangle$:\n$\\text{CNOT}(|+\\rangle|-\\rangle) = \\frac{1}{\\sqrt{2}}\\big(|0\\rangle|-\\rangle + |1\\rangle(X|-\\rangle)\\big) = \\frac{1}{\\sqrt{2}}(|0\\rangle|-\\rangle - |1\\rangle|-\\rangle)$.\n3) Factorizamos $|-\\rangle_t$ intacto: $\\left(\\frac{|0\\rangle - |1\\rangle}{\\sqrt{2}}\\right)_c \\otimes |-\\rangle_t = |-\\rangle_c \\otimes |-\\rangle_t$!\nEl objetivo quedó inalterado (sin entrelazarse), mientras la fase propia $-1$ 'retrocedió' hacia el qubit de control convirtiendo $|+\\rangle_c$ en $|-\\rangle_c$.",
                        en="**Phase Kickback** emerges whenever the target sits in an eigenstate of the controlled unitary, classically $|-\\rangle = (|0\\rangle - |1\\rangle)/\\sqrt{2}$ under $X$ ($X|-\\rangle = -|-\\rangle$). Let us trace $\\text{CNOT}_{c\\to t}$ acting on $|+\\rangle_c \\otimes |-\\rangle_t$ explicitly:\n1) Expand control: $\\frac{1}{\\sqrt{2}}(|0\\rangle_c + |1\\rangle_c)|-\\rangle_t$.\n2) CNOT leaves $|-\\rangle$ untouched on $|0\\rangle_c$ and applies $X$ on $|1\\rangle_c$:\n$\\text{CNOT}(|+\\rangle|-\\rangle) = \\frac{1}{\\sqrt{2}}\\big(|0\\rangle|-\\rangle + |1\\rangle(X|-\\rangle)\\big) = \\frac{1}{\\sqrt{2}}(|0\\rangle|-\\rangle - |1\\rangle|-\\rangle)$.\n3) Factor out the unchanged $|-\\rangle_t$: $\\left(\\frac{|0\\rangle - |1\\rangle}{\\sqrt{2}}\\right)_c \\otimes |-\\rangle_t = |-\\rangle_c \\otimes |-\\rangle_t$!\nNotice zero entanglement is formed: the target stays completely intact while its $-1$ eigenvalue kicks back into the control qubit!",
                    ),
                    equations=[
                        r"U|u\rangle = e^{i\phi}|u\rangle \implies \text{Ctrl-}U\big((\alpha|0\rangle + \beta|1\rangle)\otimes |u\rangle\big) = (\alpha|0\rangle + e^{i\phi}\beta|1\rangle)\otimes |u\rangle",
                    ],
                    code_example=(
                        "from qiskit import QuantumCircuit\n"
                        "from qiskit.quantum_info import Statevector\n\n"
                        "qc = QuantumCircuit(2)\n"
                        "qc.h(1)        # q1 (control) -> |+>\n"
                        "qc.x(0); qc.h(0)  # q0 (target) -> |->\n"
                        "before = Statevector.from_instruction(qc)\n"
                        "qc.cx(1, 0)    # Phase kickback from q0 onto q1\n"
                        "after = Statevector.from_instruction(qc)\n"
                        "qc.h([0, 1])   # Map |-> back to |1>\n"
                        "probs = Statevector.from_instruction(qc).probabilities_dict()\n"
                        "print('Before:', before.probabilities_dict())\n"
                        "print('Final after H:', {k: round(v, 3) for k, v in probs.items()})\n"
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-kickback-eigenstate",
                        prompt=BiText(
                            es="¿Qué condición necesita el qubit objetivo |u⟩ para que CNOT_{c→t} transfiera una fase relativa al control SIN entrelazarse con él?",
                            en="What condition must the target state |u⟩ satisfy for CNOT_{c→t} to kick a relative phase back onto the control WITHOUT entangling?",
                        ),
                        options=[
                            BiText(es="Debe encontrarse en |0⟩ puro para evitar colapsos previos", en="It must start in pure |0⟩ to prevent pre-collapse"),
                            BiText(es="Debe ser autoestado |−⟩ (o |+⟩) de X para poder factorizarse", en="It must be an X eigenstate |−⟩ (or |+⟩) so the product factors"),
                            BiText(es="Debe recibir antes una puerta T no Clifford tras CNOT", en="It must first undergo a T rotation after the CNOT gate"),
                            BiText(es="No importa el objetivo: CNOT siempre copia fase al control", en="Any target state kicks phase back without entangling"),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="Solo cuando X|u⟩ = λ|u⟩ con λ = ±1 el término compuesto factoriza en (|0⟩ + λ|1⟩)/√2 ⊗ |u⟩ sin entrelazamiento.",
                            en="Only when X|u⟩ = λ|u⟩ (λ = ±1) does the joint state factor cleanly into (|0⟩ + λ|1⟩)/√2 ⊗ |u⟩ with zero entanglement.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Puente Algorítmico: Por Qué el Kickback Mueve DJ, BV, Grover y QPE",
                        en="4. Algorithmic Bridge: Why Kickback Powers DJ, BV, Grover & QPE",
                    ),
                    body=BiText(
                        es="Casi todos los aceleramientos cuánticos clásicos usan Phase Kickback como traductor entre cómputo clásico reversible $|x\\rangle|y\\rangle \\mapsto |x\\rangle|y \\oplus f(x)\\rangle$ y fases algorítmicas $(-1)^{f(x)}|x\\rangle$. Al preparar el registro auxiliar en $|-\\rangle$, un oráculo clásico de suma módulo 2 se convierte automáticamente en un **oráculo de fase**. De forma idéntica, en **Estimación de Fase Cuántica (QPE)** aplicamos potencias controladas $U^{2^k}$ sobre un autoestado $|u\\rangle$ de autovalor $e^{2\\pi i\\theta}$ y toda la fase $\\theta$ queda grabada en el registro de control para que la QFT inversa la extraiga.",
                        en="Nearly every canonical quantum speedup uses Phase Kickback to turn a reversible classical oracle $|x\\rangle|y\\rangle \\mapsto |x\\rangle|y \\oplus f(x)\\rangle$ into a phase oracle $(-1)^{f(x)}|x\\rangle$. Initializing the ancilla in $|-\\rangle$ converts boolean evaluations into sign interference patterns across all states in superposition. The exact same trick powers **Quantum Phase Estimation (QPE)**: controlled powers $U^{2^k}$ act on eigenstate $|u\\rangle$ with eigenvalue $e^{2\\pi i\\theta}$, writing binary multiples of $\\theta$ directly into the control phases for the inverse QFT to read out.",
                    ),
                    equations=[
                        r"U_f\big(|x\rangle \otimes |-\rangle\big) = (-1)^{f(x)}|x\rangle \otimes |-\rangle",
                    ],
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
                    es="Ejecuta el preset Phase Kickback, avanza puerta a puerta con el Stepper y verifica en Círculos/Bloch cómo q1 cambia de |+⟩ a |−⟩ sin alterarse q0.",
                    en="Run the Phase Kickback preset, step gate-by-gate with the Scrubber, and watch in Circles/Bloch how control q1 flips from |+⟩ to |−⟩ while q0 stays unchanged.",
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
                        BiText(es="'10', ya que el qubit de menor índice ocupa la primera posición izquierda", en="'10', because the lowest qubit index occupies the leftmost character"),
                        BiText(es="'11', ya que X(0) invierte la paridad global del registro de dos bits", en="'11', because X(0) flips total parity across both classical bits"),
                        BiText(es="'01', ya que Qiskit usa convención little-endian |q1 q0⟩ con q0 a la derecha", en="'01', because Qiskit uses little-endian |q1 q0⟩ placing q0 on the right"),
                        BiText(es="'00', ya que sin Hadamard previa la puerta X no actualiza los bits clásicos", en="'00', because without Hadamard the X gate leaves counts unchanged"),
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
                            es="El índice 1 (`b`), porque en binario '01' vale 1 = 0·2¹ + 1·2⁰.",
                            en="Index 1 (`b`), because binary '01' equals 1 = 0·2¹ + 1·2⁰.",
                        ),
                        BiText(
                            es="El índice 2 (`c`), porque en álgebra lineal siempre se pone q0 como bit más significativo.",
                            en="Index 2 (`c`), because linear algebra always places q0 as the most-significant bit.",
                        ),
                        BiText(
                            es="El índice 3 (`d`), porque los bits excitados se agrupan al final del vector completo.",
                            en="Index 3 (`d`), because excited components gather at the tail of the statevector.",
                        ),
                        BiText(
                            es="El índice 0 (`a`), porque Statevector almacena siempre en orden inverso respecto a counts.",
                            en="Index 0 (`a`), because Statevector reverses bitstring order relative to counts.",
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
                        BiText(es="En nada: ambos operadores valen diag(1, 1, 1, −1) y son completamente simétricos", en="Not at all: both equal diag(1, 1, 1, −1) and act identically"),
                        BiText(es="Intercambian el signo de |01⟩ y |10⟩ según qué qubit figura primero", en="They swap the sign between |01⟩ and |10⟩ depending on argument order"),
                        BiText(es="cz(1, 0) equivale a aplicar SWAP seguido de CNOT sobre q0", en="cz(1, 0) equals applying SWAP followed by CNOT on q0"),
                        BiText(es="Solo cz(0, 1) puede crear un par de Bell cuando se combina con Hadamard", en="Only cz(0, 1) can generate a Bell pair alongside Hadamard"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="CZ invierte el signo exclusivamente en |11⟩, una condición simétrica en ambos qubits.",
                        en="CZ negates the phase solely on |11⟩, which treats both qubits identically.",
                    ),
                ),
                QuizQuestion(
                    id="q3-kickback-target",
                    prompt=BiText(
                        es="Se prepara el estado |+⟩₀ ⊗ |−⟩₁ y se aplica CNOT(control=q0, target=q1). ¿Cuál es el estado de 2 qubits resultante?",
                        en="You prepare |+⟩₀ ⊗ |−⟩₁ and apply CNOT(control=q0, target=q1). What is the resulting 2-qubit state?",
                    ),
                    options=[
                        BiText(es="Un estado de Bell máximo |Φ+⟩ = (|00⟩+|11⟩)/√2 entre ambos qubits", en="A maximally entangled Bell pair |Φ+⟩ = (|00⟩+|11⟩)/√2"),
                        BiText(es="|+⟩₀ ⊗ |−⟩₁ sin cambios, pues q1 no recibe ninguna rotación visible", en="|+⟩₀ ⊗ |−⟩₁ unchanged because q1 picks up no bit change"),
                        BiText(es="|+⟩₀ ⊗ |+⟩₁ tras invertirse únicamente el signo relativo del objetivo q1", en="|+⟩₀ ⊗ |+⟩₁ after flipping only the relative sign on target q1"),
                        BiText(es="|−⟩₀ ⊗ |−⟩₁: la fase −1 de X|−⟩ retrocede y transforma el control q0", en="|−⟩₀ ⊗ |−⟩₁: the −1 eigenvalue of X|−⟩ kicks back onto control q0"),
                    ],
                    correct_index=3,
                    misconception_tag="phase-kickback",
                    explanation=BiText(
                        es="Como X|−⟩ = −|−⟩, CNOT(|+⟩|−⟩) = (|0⟩|−⟩ + |1⟩(−|−⟩))/√2 = |−⟩₀ ⊗ |−⟩₁: el control cambia de |+⟩ a |−⟩.",
                        en="Because X|−⟩ = −|−⟩, CNOT(|+⟩|−⟩) yields (|0⟩|−⟩ − |1⟩|−⟩)/√2 = |−⟩₀ ⊗ |−⟩₁: the control flips from |+⟩ to |−⟩.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): Mucha gente piensa que una puerta CNOT solo altera al qubit objetivo. ¿Por qué cambió aquí el estado del qubit de control?",
                        en="Tier 2 (Reasoning): People often assume CNOT can only change its target qubit. Why did the control qubit change here?",
                    ),
                    tier2_options=[
                        BiText(
                            es="En la base de Hadamard (X), (H⊗H)CNOT(H⊗H) invierte los roles: |−⟩ es inmutable bajo X y la superposición del control absorbe la fase −1 asociada a la rama |1⟩.",
                            en="In the Hadamard (X) basis, (H⊗H)CNOT(H⊗H) swaps control and target: X|−⟩ = −|−⟩ leaves the target unchanged while attaching −1 to the control's |1⟩ branch.",
                        ),
                        BiText(
                            es="Porque CNOT envía información hacia atrás en el tiempo cuando medimos el objetivo antes que el control en la base computacional Z.",
                            en="Because CNOT transmits measurement collapse backward in time whenever the target qubit is initialized in any superposition.",
                        ),
                        BiText(
                            es="Porque las puertas de dos qubits en hardware siempre inducen ruido térmico hacia el qubit de control sin importar los estados preparados.",
                            en="Because physical two-qubit gates always leak thermal phase shifts back onto the control regardless of qubit input states.",
                        ),
                        BiText(
                            es="Porque q0 y q1 forman un estado GHZ acoplado donde cada Hadamard posterior colapsa simultáneamente ambos registros.",
                            en="Because q0 and q1 become maximally entangled so the target stays correlated until measured separately in the Y basis.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="No se viola ninguna causalidad: la operación conjunta cambia la amplitud relativa de la base compartida |1⟩_c|−⟩_t, que factoriza en |−⟩_c ⊗ |−⟩_t.",
                        en="No backward causation occurs: the joint unitary multiplies |1⟩_c|−⟩_t by −1, which factors cleanly back onto |−⟩_c ⊗ |−⟩_t.",
                    ),
                ),
                QuizQuestion(
                    id="q4-hadamard-cnot-flip",
                    prompt=BiText(
                        es="¿A qué circuito equivale la secuencia (H⊗H) · CNOT_{0→1} · (H⊗H)?",
                        en="Which single gate does the circuit (H⊗H) · CNOT_{0→1} · (H⊗H) equal?",
                    ),
                    options=[
                        BiText(es="La puerta SWAP(0, 1) completa", en="A full SWAP(0, 1) gate"),
                        BiText(es="CNOT_{1→0} con control y objetivo invertidos", en="CNOT_{1→0} with control and target reversed"),
                        BiText(es="La puerta identidad I⊗I sin efecto", en="Identity I⊗I leaving states untouched"),
                        BiText(es="La puerta CZ(0, 1) en base computacional", en="A CZ(0, 1) gate in the Z basis"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Al encerrar la CNOT entre cuatro Hadamards se invierte dirección de control y target: una identidad estándar en arquitecturas con CNOT direccionales.",
                        en="Conjugating CNOT with Hadamards on all four terminals reverses control and target—a classic compilation identity for directional hardware.",
                    ),
                ),
                QuizQuestion(
                    id="q5-cnot-entanglement-check",
                    prompt=BiText(
                        es="¿Cuál de estas entradas de 2 qubits NO queda entrelazada tras aplicar CNOT(control=0, target=1)?",
                        en="Which of these 2-qubit input states remains UNENTANGLED (separable) after CNOT(control=0, target=1)?",
                    ),
                    options=[
                        BiText(es="|+⟩₀ ⊗ |0⟩₁, que produce un par de Bell", en="|+⟩₀ ⊗ |0⟩₁, creating a Bell pair"),
                        BiText(es="|+⟩₀ ⊗ |1⟩₁, que genera el par |Ψ+⟩", en="|+⟩₀ ⊗ |1⟩₁, creating |Ψ+⟩"),
                        BiText(es="|+⟩₀ ⊗ |−⟩₁, gracias al phase kickback", en="|+⟩₀ ⊗ |−⟩₁, thanks to phase kickback"),
                        BiText(es="(|0⟩+i|1⟩)/√2 ⊗ |0⟩₁, que produce entrelazamiento máximo", en="(|0⟩+i|1⟩)/√2 ⊗ |0⟩₁, maximizing entanglement"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="En |+⟩|−⟩ el resultado es |−⟩|−⟩, un producto tensorial separable sin entrelazamiento; los otros tres forman estados de Bell.",
                        en="|+⟩|−⟩ maps to |−⟩|−⟩, a pure separable product state; the remaining three choices yield maximally entangled Bell states.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="IBM Quantum Learning — Basics of Quantum Information: Multiple Systems",
                    authors_or_org="John Watrous / IBM Quantum",
                    year=2025,
                    url="https://learning.quantum.ibm.com/course/basics-of-quantum-information/multiple-systems",
                ),
                Reference(
                    title="Qiskit Documentation — Bit Ordering (Little-Endian Convention)",
                    authors_or_org="IBM Quantum / Qiskit",
                    year=2026,
                    url="https://docs.quantum.ibm.com/guides/bit-ordering",
                ),
            ],
            tags=["two-qubit", "cnot", "cz", "little-endian", "phase-kickback"],
        ),
        Lesson(
            id="qm-entanglement-teleport",
            track_id="core-qm",
            order=4,
            title=BiText(
                es="Entrelazamiento (Bell/GHZ/W), No-Clonación, Superdenso y Teletransportación",
                en="Entanglement (Bell/GHZ/W), No-Cloning, Superdense & Teleportation",
            ),
            summary=BiText(
                es="Por qué CNOT + H crea correlaciones más fuertes que cualquier variable oculta local (Bell/CHSH = 2√2), contraste GHZ vs. W, Codificación Superdensa y teletransportación.",
                en="Why CNOT + H yields correlations beating local hidden variables (CHSH = 2√2), GHZ vs. W entanglement, Superdense Coding, and quantum teleportation.",
            ),
            difficulty="intermediate",
            estimated_minutes=50,
            prerequisites=["qm-two-qubit-kickback"],
            learning_objectives=[
                BiText(
                    es="Construir los 4 estados de Bell, comparar estados multiqubit GHZ vs. W y demostrar el Teorema de No-Clonación.",
                    en="Construct the 4 Bell states, contrast multipartite GHZ vs. W entanglement, and prove the No-Cloning Theorem.",
                ),
                BiText(
                    es="Explicar por qué la teletransportación requiere 2 bits clásicos y su protocolo dual: Codificación Superdensa.",
                    en="Explain why quantum teleportation requires 2 classical bits alongside its dual protocol, Superdense Coding.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Estados de Bell, GHZ vs. W, No-Clonación y Desigualdad CHSH",
                        en="1. Bell States, GHZ vs. W, No-Cloning & CHSH Inequality",
                    ),
                    body=BiText(
                        es="Al aplicar $H$ sobre $q_0$ seguido de $\\text{CNOT}(q_0, q_1)$ obtenemos $|\\Phi^+\\rangle = (|00\\rangle+|11\\rangle)/\\sqrt{2}$. Si medimos un qubit, su estado reducido es la mezcla máxima $I/2$, pero las correlaciones alcanzan $S_{\\text{CHSH}} = 2\\sqrt{2} > 2$. En 3 o más qubits existen clases distintas: el estado **GHZ** $(|000\\rangle+|111\\rangle)/\\sqrt{2}$ pierde todo entrelazamiento restante al medir 1 qubit en Z (colapsando a $|00\\rangle$ o $|11\\rangle$), mientras el estado **W** $(|100\\rangle+|010\\rangle+|001\\rangle)/\\sqrt{3}$ conserva entrelazamiento bipartito si pierdes o mides un qubit obteniendo `0`. Finalmente, la linealidad unitaria prohíbe clonar un estado desconocido (**No-Clonación**).",
                        en="Applying $H$ on $q_0$ then $\\text{CNOT}(q_0, q_1)$ builds $|\\Phi^+\\rangle = (|00\\rangle+|11\\rangle)/\\sqrt{2}$. Each reduced qubit looks maximally mixed ($I/2$), yet joint correlations hit $S_{\\text{CHSH}} = 2\\sqrt{2} > 2$. With 3 qubits, two inequivalent entanglement classes emerge: **GHZ** $(|000\\rangle+|111\\rangle)/\\sqrt{2}$ loses all remaining entanglement upon measuring 1 qubit in Z (collapsing to $|00\\rangle$ or $|11\\rangle$), whereas the **W state** $(|100\\rangle+|010\\rangle+|001\\rangle)/\\sqrt{3}$ keeps bipartite Bell entanglement even if one qubit leaves in $|0\\rangle$. Finally, unitary linearity forbids cloning an unknown state (**No-Cloning Theorem**).",
                    ),
                    equations=[
                        r"|\Phi^\pm\rangle = \frac{|00\rangle \pm |11\rangle}{\sqrt{2}}, \quad |W\rangle = \frac{|100\rangle + |010\rangle + |001\rangle}{\sqrt{3}}",
                        r"|S_{\text{clásico}}| \le 2 < 2\sqrt{2} \approx 2.828 = S_{\text{cuántico}}",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Protocolos Duales: Teletransportación y Codificación Superdensa",
                        en="2. Dual Protocols: Quantum Teleportation & Superdense Coding",
                    ),
                    body=BiText(
                        es="En **Teletransportación**, Alice envía un qubit desconocido $|\\psi\\rangle$ a Bob consumiendo 1 par de Bell compartido: realiza una medición de Bell (`cx(0,1); h(0)`) y transmite **2 bits clásicos** $(m_0, m_1)$ para que Bob aplique $Z^{m_0} X^{m_1}$ y reconstruya $|\\psi\\rangle$ sin viajar más rápido que la luz. El protocolo **dual** es la **Codificación Superdensa**: partiendo de un par de Bell compartido, Alice aplica localmente una de las 4 operaciones $\\{I, X, Z, XZ\\}$ sobre SU qubit para transformarlo en uno de los 4 estados de Bell ortogonales y envía **1 solo qubit físico** a Bob, transmitiendo **2 bits clásicos** completos tras medir en la base de Bell.",
                        en="In **Teleportation**, Alice transfers an unknown qubit $|\\psi\\rangle$ to Bob consuming 1 shared Bell pair: she runs a Bell-basis measurement (`cx(0,1); h(0)`) and sends **2 classical bits** $(m_0, m_1)$ so Bob applies $Z^{m_0} X^{m_1}$ and recovers $|\\psi\\rangle$ respecting relativity. The exact **dual protocol** is **Superdense Coding**: sharing a Bell pair beforehand, Alice applies one local Pauli operation from $\\{I, X, Z, XZ\\}$ to steer the joint pair into any of the 4 orthogonal Bell states and sends just **1 physical qubit** to Bob, delivering **2 classical bits** upon Bell readout.",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Algebraico Paso a Paso: Teletransportando α|0⟩ + β|1⟩",
                        en="3. Worked Algebraic Trace: Teleporting α|0⟩ + β|1⟩",
                    ),
                    body=BiText(
                        es="Partimos de $|\\psi\\rangle_0 \\otimes |\\Phi^+\\rangle_{12} = \\frac{1}{\\sqrt{2}}(\\alpha|0\\rangle + \\beta|1\\rangle)(|00\\rangle + |11\\rangle)$.\n1) Tras `CNOT(0,1)`: $\\frac{1}{\\sqrt{2}}(\\alpha|000\\rangle + \\alpha|011\\rangle + \\beta|110\\rangle + \\beta|101\\rangle)$.\n2) Tras `H(0)`: reagrupando los dos primeros qubits de Alice (`q0 q1`) queda:\n$\\frac{1}{2}\\big[ |00\\rangle(\\alpha|0\\rangle+\\beta|1\\rangle) + |01\\rangle(\\alpha|1\\rangle+\\beta|0\\rangle) + |10\\rangle(\\alpha|0\\rangle-\\beta|1\\rangle) + |11\\rangle(\\alpha|1\\rangle-\\beta|0\\rangle) \\big]$.\n3) Si Alice mide `10` (m₀=1, m₁=0), Bob tiene $\\alpha|0\\rangle - \\beta|1\\rangle$ y al aplicar $Z$ recupera intacto $|\\psi\\rangle = \\alpha|0\\rangle + \\beta|1\\rangle$ ✓.",
                        en="Start from $|\\psi\\rangle_0 \\otimes |\\Phi^+\\rangle_{12} = \\frac{1}{\\sqrt{2}}(\\alpha|0\\rangle + \\beta|1\\rangle)(|00\\rangle + |11\\rangle)$.\n1) After `CNOT(0,1)`: $\\frac{1}{\\sqrt{2}}(\\alpha|000\\rangle + \\alpha|011\\rangle + \\beta|110\\rangle + \\beta|101\\rangle)$.\n2) After `H(0)`, factoring Alice's `(q0, q1)` branches yields:\n$\\frac{1}{2}\\big[ |00\\rangle(\\alpha|0\\rangle+\\beta|1\\rangle) + |01\\rangle X|\\psi\\rangle + |10\\rangle Z|\\psi\\rangle + |11\\rangle XZ|\\psi\\rangle \\big]$.\n3) When Alice measures `10`, Bob holds $Z|\\psi\\rangle$ and applies $Z$ to restore $|\\psi\\rangle$ intact ✓.",
                    ),
                    equations=[
                        r"|\Psi_{\text{pre-med}}\rangle = \frac{1}{2}\sum_{a,b\in\{0,1\}} |ab\rangle_{A} \otimes (X^b Z^a |\psi\rangle)_B",
                    ],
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
                        BiText(es="Porque la puerta CNOT física solo acepta amplitudes reales en |0⟩", en="Because physical CNOT hardware only accepts real inputs on |0⟩"),
                        BiText(es="Porque la unitariedad exige ⟨ψ|φ⟩ = (⟨ψ|φ⟩)², solo cierto si ⟨ψ|φ⟩ ∈ {0, 1}", en="Because unitarity forces ⟨ψ|φ⟩ = (⟨ψ|φ⟩)², valid only if ⟨ψ|φ⟩ ∈ {0, 1}"),
                        BiText(es="Porque el ruido térmico de los criostatos borra el registro antes de copiar", en="Because thermal cryostat noise erases the register before copying"),
                        BiText(es="Porque la prohibición rige únicamente en óptica fotónica de fibra", en="Because the no-cloning limit only applies to optical photon setups"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Si U clona tanto |ψ⟩ como |φ⟩, conservar el producto interno da ⟨ψ|φ⟩ = ⟨ψ|φ⟩², lo cual fuerza a que los estados sean idénticos u ortogonales.",
                        en="Preserving inner products yields ⟨ψ|φ⟩ = ⟨ψ|φ⟩², which holds solely for identical or orthogonal states.",
                    ),
                ),
                QuizQuestion(
                    id="q2-teleport-bits",
                    prompt=BiText(
                        es="¿Por qué la teletransportación cuántica NO permite comunicación más rápida que la luz?",
                        en="Why does quantum teleportation NOT enable faster-than-light communication?",
                    ),
                    options=[
                        BiText(es="Porque el entrelazamiento entre partículas pierde correlación tras 1 km", en="Because entanglement correlations decay automatically beyond 1 km"),
                        BiText(es="Porque los protocolos cuánticos funcionan únicamente dentro del mismo chip", en="Because teleportation protocols operate strictly inside a single chip"),
                        BiText(es="Porque el circuito no emplea mediciones y debe enviarse físicamente q0", en="Because the protocol uses no measurements and ships q0 physically"),
                        BiText(es="Porque Bob necesita recibir 2 bits clásicos de Alice para decodificar |ψ⟩", en="Because Bob must wait for 2 classical bits from Alice to decode |ψ⟩"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Sin los 2 bits clásicos de Alice, el qubit de Bob promedio resulta la mezcla máxima I/2 (ruido uniforme indistinguible).",
                        en="Without Alice's 2 classical bits, Bob's qubit averages to maximally mixed I/2 (completely featureless).",
                    ),
                ),
                QuizQuestion(
                    id="q3-bell-phase",
                    prompt=BiText(
                        es="¿Qué puerta hay que aplicar tras preparar |Φ+⟩ = (|00⟩+|11⟩)/√2 para obtener el estado singlete |Ψ−⟩ = (|01⟩ − |10⟩)/√2?",
                        en="Which gates transform |Φ+⟩ = (|00⟩+|11⟩)/√2 into the singlet state |Ψ−⟩ = (|01⟩ − |10⟩)/√2?",
                    ),
                    options=[
                        BiText(es="Aplicar Hadamard H simultáneamente en ambos qubits", en="Apply Hadamard H simultaneously on both qubits"),
                        BiText(es="Aplicar SWAP(0,1) entre ambos registros entrelazados", en="Apply SWAP(0,1) across both entangled registers"),
                        BiText(es="Aplicar Z seguido de X sobre el segundo qubit (q1)", en="Apply Z followed by X on the second qubit (q1)"),
                        BiText(es="Aplicar una rotación de fase S únicamente en q0", en="Apply a single S phase rotation solely on q0"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="(I⊗Z)|Φ+⟩ = (|00⟩−|11⟩)/√2 = |Φ−⟩, y luego (I⊗X)|Φ−⟩ = (|01⟩−|10⟩)/√2 = |Ψ−⟩.",
                        en="(I⊗Z)|Φ+⟩ gives |Φ−⟩ = (|00⟩−|11⟩)/√2, then (I⊗X) flips the second bit to yield (|01⟩−|10⟩)/√2.",
                    ),
                ),
                QuizQuestion(
                    id="q4-superdense-coding",
                    prompt=BiText(
                        es="En el protocolo dual a la teletransportación (Codificación Superdensa), ¿cuántos bits clásicos transmite Alice enviando 1 solo qubit de un par de Bell compartido?",
                        en="In the dual protocol to teleportation (Superdense Coding), how many classical bits can Alice send by transmitting just 1 entangled qubit?",
                    ),
                    options=[
                        BiText(es="2 bits clásicos (elige {I, X, Z, XZ} para crear 4 Bell ortogonales)", en="2 classical bits (applying {I, X, Z, XZ} for 4 orthogonal Bell states)"),
                        BiText(es="1 bit clásico únicamente (el máximo por el límite clásico de Holevo)", en="1 classical bit only (capped symmetrically per qubit transmitted)"),
                        BiText(es="4 bits clásicos al combinar simultáneamente bases X, Y y Z locales", en="4 classical bits by multiplexing local X, Y, and Z Pauli rotations"),
                        BiText(es="Infinitos bits gracias a las amplitudes continuas en ℝ² de un qubit", en="Infinitely many bits using the continuous amplitudes of one qubit"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Las 4 operaciones locales {I, X, Z, XZ} mapean |Φ+⟩ en los 4 estados de Bell ortogonales, que Bob distingue con 100% de certeza.",
                        en="Local Pauli operations {I, X, Z, XZ} map |Φ+⟩ onto the 4 mutually orthogonal Bell states.",
                    ),
                ),
                QuizQuestion(
                    id="q5-ghz-fragile",
                    prompt=BiText(
                        es="Si mides únicamente el primer qubit de un estado GHZ₃ = (|000⟩+|111⟩)/√2 en base Z, ¿qué ocurre con los otros dos qubits?",
                        en="If you measure only the first qubit of GHZ₃ = (|000⟩+|111⟩)/√2 in the Z basis, what happens to the other two qubits?",
                    ),
                    options=[
                        BiText(es="Permanecen en un estado de Bell |Φ+⟩ totalmente entrelazado", en="They remain inside a maximally entangled Bell state |Φ+⟩"),
                        BiText(es="Se convierten en un estado producto |+−⟩ con fase relativa", en="They transform into a relative-phase product |+−⟩"),
                        BiText(es="Colapsan a producto separable |00⟩ o |11⟩ sin entrelazamiento", en="They collapse into separable |00⟩ or |11⟩ with zero entanglement"),
                        BiText(es="Conservan intactas todas sus amplitudes originales antes de medir", en="They keep all original joint amplitudes completely untouched"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="La medición proyectiva en Z sobre un qubit de GHZ destruye todo entrelazamiento restante (a diferencia del estado W, que sobrevive si mides 0).",
                        en="Z measurement on one qubit of GHZ destroys all remaining entanglement (unlike the W state, which survives a |0⟩ outcome).",
                    ),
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
                es="El puente hacia el hardware real: cómo describir estados mixtos, subsistemas entrelazados, operadores de Kraus y decoherencia física T1/T2 en Qiskit Aer.",
                en="The bridge to real hardware: mixed states, reduced density operators, Kraus channels, and physical T1/T2 decoherence in Qiskit Aer.",
            ),
            difficulty="intermediate",
            estimated_minutes=50,
            prerequisites=["qm-entanglement-teleport"],
            learning_objectives=[
                BiText(
                    es="Distinguir estados puros (Tr(ρ²)=1) de estados mixtos (Tr(ρ²)<1) y calcular trazas parciales.",
                    en="Distinguish pure states (Tr(ρ²)=1) from mixed states (Tr(ρ²)<1) and compute partial traces.",
                ),
                BiText(
                    es="Modelar canales de ruido (depolarización, relajación térmica T1 y desfase T2) con operadores de Kraus.",
                    en="Model noise channels (depolarizing, T1 relaxation, T2 dephasing) using Kraus operators.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Operador Densidad ρ y Traza Parcial",
                        en="1. Density Operator ρ & Partial Trace",
                    ),
                    body=BiText(
                        es="Un procesador cuántico real nunca está perfectamente aislado: interactúa con fotones térmicos, defectos y líneas de control. Para describir ensambles estadísticos o una parte de un sistema entrelazado usamos la **matriz de densidad** $\\rho = \\sum_i p_i |\\psi_i\\rangle\\langle\\psi_i|$. La **pureza** $\\operatorname{Tr}(\\rho^2)$ vale 1 únicamente en estados puros y cae hasta $1/d$ en la mezcla máxima. Al observar un solo qubit de un par de Bell mediante la traza parcial $\\rho_A = \\operatorname{Tr}_B(\\rho_{AB}) = I/2$, dicho qubit aparece en el **centro (0,0,0)** de su propia Esfera de Bloch, no en la superficie.",
                        en="A real quantum processor is never perfectly isolated from thermal photons and control noise. Statistical ensembles and subsystems of entangled pairs are described by the **density operator** $\\rho = \\sum_i p_i |\\psi_i\\rangle\\langle\\psi_i|$. **Purity** $\\operatorname{Tr}(\\rho^2)$ equals 1 iff the state is pure, dropping to $1/d$ at maximum mixture. Tracing out one partner of a Bell pair gives $\\rho_A = \\operatorname{Tr}_B(\\rho_{AB}) = I/2$, placing that local qubit strictly at the **origin (0,0,0)** of its 1-qubit Bloch ball rather than anywhere on the pure shell.",
                    ),
                    equations=[
                        r"\rho \ge 0,\; \operatorname{Tr}(\rho)=1,\; \rho_A = \operatorname{Tr}_B(\rho_{AB}),\; S(\rho) = -\operatorname{Tr}(\rho \log_2 \rho)",
                        r"\mathcal{E}(\rho) = \sum_k E_k \rho E_k^\dagger, \quad \sum_k E_k^\dagger E_k = I",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. T1, T2 y Canales de Ruido Físicos",
                        en="2. T1, T2 & Physical Noise Channels",
                    ),
                    body=BiText(
                        es="$T_1$ (**relajación de amplitud**) mide el tiempo medio en que un estado excitado $|1\\rangle$ decae espontáneamente hacia $|0\\rangle$ cediendo energía al entorno. $T_2$ (**desfase / tiempo de coherencia**) mide cuánto tiempo sobrevive la coherencia de fase entre $|0\\rangle$ y $|1\\rangle$. Como todo evento $T_1$ destruye además la fase relativa, se cumple siempre $1/T_2 = 1/(2T_1) + 1/T_\\phi$, imponiendo la cota física universal $T_2 \\le 2T_1$.",
                        en="$T_1$ (**amplitude damping**) measures energy decay as $|1\\rangle$ relaxes down toward $|0\\rangle$. $T_2$ (**dephasing / coherence time**) measures how long relative phase survives between $|0\\rangle$ and $|1\\rangle$. Because any $T_1$ decay event also destroys phase coherence, physical qubits obey $1/T_2 = 1/(2T_1) + 1/T_\\phi$, enforcing the universal bound $T_2 \\le 2T_1$.",
                    ),
                    equations=[
                        r"\frac{1}{T_2} = \frac{1}{2T_1} + \frac{1}{T_\phi} \implies T_2 \le 2T_1",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Numérico Paso a Paso: Canal Bit-Flip Kraus y Traza Parcial",
                        en="3. Worked Numerical Example: Kraus Bit-Flip Channel & Partial Trace",
                    ),
                    body=BiText(
                        es="Apliquemos un canal de bit-flip con probabilidad $p=0.2$ sobre $|0\\rangle$ ($\\rho = |0\\rangle\\langle 0| = \\begin{pmatrix}1 & 0 \\\\ 0 & 0\\end{pmatrix}$):\n1) Operadores de Kraus: $E_0 = \\sqrt{0.8}\\,I$ y $E_1 = \\sqrt{0.2}\\,X$.\n2) Verificación de completitud: $E_0^\\dagger E_0 + E_1^\\dagger E_1 = 0.8 I + 0.2 I = I$ ✓.\n3) Evolución: $\\mathcal{E}(\\rho) = 0.8 |0\\rangle\\langle 0| + 0.2 |1\\rangle\\langle 1| = \\begin{pmatrix}0.8 & 0 \\\\ 0 & 0.2\\end{pmatrix}$.\n4) Pureza resultante: $\\operatorname{Tr}(\\mathcal{E}(\\rho)^2) = 0.8^2 + 0.2^2 = 0.64 + 0.04 = 0.68 < 1$ (ahora es estado mixto).",
                        en="Apply a bit-flip Kraus channel ($p=0.2$) to $\\rho = |0\\rangle\\langle 0|$:\n1) Kraus operators: $E_0 = \\sqrt{0.8}\\,I$, $E_1 = \\sqrt{0.2}\\,X$.\n2) Completeness check: $E_0^\\dagger E_0 + E_1^\\dagger E_1 = 0.8 I + 0.2 I = I$ ✓.\n3) Output density matrix: $\\mathcal{E}(\\rho) = \\operatorname{diag}(0.8, 0.2)$.\n4) Resulting purity: $\\operatorname{Tr}(\\mathcal{E}(\\rho)^2) = 0.8^2 + 0.2^2 = 0.68 < 1$ (strictly mixed state).",
                    ),
                    equations=[
                        r"\mathcal{E}(|0\rangle\langle 0|) = \begin{pmatrix} 0.8 & 0 \\ 0 & 0.2 \end{pmatrix}, \quad \operatorname{Tr}(\rho'^2) = 0.68",
                    ],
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
                        BiText(es="Tr(ρ₀²) = 1.0 en un vector fijo sobre el ecuador +X", en="Tr(ρ₀²) = 1.0 at a fixed vector along +X"),
                        BiText(es="Tr(ρ₀²) = 0.25 fuera de la esfera con radio mayor a 1", en="Tr(ρ₀²) = 0.25 outside the sphere with radius > 1"),
                        BiText(es="Tr(ρ₀²) = 0.50 en el origen (0, 0, 0) por mezcla máxima local", en="Tr(ρ₀²) = 0.50 at the origin (0, 0, 0) as maximally mixed"),
                        BiText(es="Tr(ρ₀²) = 0.0 porque la superposición conjunta cancela toda norma", en="Tr(ρ₀²) = 0.0 since joint entanglement cancels trace"),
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
                            es="Porque un estado puro entrelazado guarda toda su información en correlaciones conjuntas: cada subsistema por separado parece ruido I/2 (r=0).",
                            en="Because an entangled pure state stores its information in non-local joint correlations; each marginal alone looks maximally mixed (r=0).",
                        ),
                        BiText(
                            es="Porque cada qubit entrelazado apunta en dos direcciones opuestas en su superficie a la vez (r=1 simultáneo en +Z y −Z).",
                            en="Because an entangled qubit points simultaneously in opposite directions on the unit surface (r=1 at both +Z and −Z).",
                        ),
                        BiText(
                            es="Porque la esfera de Bloch únicamente define ángulos reales θ para 1 qubit sin admitir componentes de fase φ en espacios compuestos.",
                            en="Because the Bloch sphere only encodes polar angle θ for single qubits and omits phase angle φ once a second qubit exists.",
                        ),
                        BiText(
                            es="Porque el par de Bell viola la condición Tr(ρ) = 1 y exige tres esferas auxiliares por cada puerta CNOT agregada.",
                            en="Because Bell pairs violate Tr(ρ) = 1 and require three auxiliary spheres per added CNOT gate.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="En sistemas compuestos (ℂ^4, 6 grados reales tras normalizar/fase vs. 15 parámetros de ρ_{AB}), las correlaciones viven en los términos XX, YY, ZZ conjuntos.",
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
                        BiText(es="T2 ≤ 2·T1 por la relación 1/T2 = 1/(2T1) + 1/Tφ", en="T2 ≤ 2·T1 due to 1/T2 = 1/(2T1) + 1/Tφ"),
                        BiText(es="T1 ≤ T2 / 2 porque el desfase frena siempre al decaimiento", en="T1 ≤ T2 / 2 since dephasing limits energy emission"),
                        BiText(es="T1 + T2 = 100 µs en circuitos superconductores reales", en="T1 + T2 = 100 µs for all superconducting hardware"),
                        BiText(es="T1 y T2 son procesos desacoplados sin límite físico mutuo", en="T1 and T2 are fully independent with zero mutual bound"),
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
                            es="La relajación energética T1 induce inevitablemente pérdida de coherencia a tasa 1/(2T1), limitando cualquier T2 posible a 2·120 = 240 µs como máximo absoluto.",
                            en="Energy decay T1 inherently destroys off-diagonal coherence at rate 1/(2T1), capping any physical T2 at an upper limit of 2·120 = 240 µs.",
                        ),
                        BiText(
                            es="La fase relativa en sistemas criogénicos decae siempre exactamente al doble de velocidad que T1, de modo que T2 nunca supera T1/2.",
                            en="Cryogenic phase always decays at twice the relaxation rate, so T2 can never physically exceed T1/2 = 60 µs.",
                        ),
                        BiText(
                            es="Los algoritmos cuánticos en circuito requieren T1 = T2 idénticos para construir compuertas Clifford universales.",
                            en="Universal Clifford gate sets require strictly equal T1 = T2 to stay unitary during execution.",
                        ),
                        BiText(
                            es="Superar los 250 µs en cualquier parámetro viola el límite de Nyquist de los generadores de microondas.",
                            en="Exceeding 250 µs on any qubit metric violates the Nyquist bandwidth limit of control electronics.",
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
                        BiText(es="Las poblaciones diagonales (1/2, 1/2) únicamente", en="Diagonal populations (1/2, 1/2) exclusively"),
                        BiText(es="La traza total Tr(ρ) normalizadora del sistema", en="Total trace Tr(ρ) normalizing the operator"),
                        BiText(es="Únicamente la componente imaginaria de P(0)", en="Only the imaginary part of computational P(0)"),
                        BiText(es="Las coherencias fuera de la diagonal (c y c*)", en="Off-diagonal coherences (c and c*)"),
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
                        BiText(es="Cada E_k individual debe ser unitario (E_k† E_k = I)", en="Every single E_k must itself be unitary (E_k† E_k = I)"),
                        BiText(es="∑ E_k† E_k = I (relación de completitud de Kraus)", en="∑ E_k† E_k = I (Kraus trace-preserving completeness)"),
                        BiText(es="La traza de cada operador debe anularse: Tr(E_k) = 0", en="Each Kraus operator must be traceless: Tr(E_k) = 0"),
                        BiText(es="Todos los operadores deben ser involutivos: E_k² = I", en="All Kraus operators must square to identity: E_k² = I"),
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
                        BiText(es="El estado ecuatorial |+⟩ en superposición simétrica", en="Equatorial |+⟩ in symmetric superposition"),
                        BiText(es="El estado de fase imaginaria |−i⟩ sobre el eje Y", en="Imaginary phase state |−i⟩ on the Y axis"),
                        BiText(es="El estado fundamental |0⟩ (en frío criogénico)", en="The ground state |0⟩ (at cryogenic temperatures)"),
                        BiText(es="Se mantiene atrapado en |1⟩ indefinidamente sin cambio", en="Remains trapped indefinitely in |1⟩ unchanged"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="T₁ gobierna la emisión espontánea de energía hacia el entorno térmico frío, relajando poblaciones desde |1⟩ hacia |0⟩.",
                        en="T₁ governs spontaneous energy decay to the cold environment, relaxing |1⟩ populations back to |0⟩.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="Quantum Computation and Quantum Information (Ch. 8 — Quantum Operations)",
                    authors_or_org="M. A. Nielsen & I. L. Chuang",
                    year=2010,
                    url="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE",
                ),
                Reference(
                    title="Preskill Caltech Lecture Notes (Ch. 3 — Foundations II: Open Quantum Systems)",
                    authors_or_org="John Preskill / Caltech",
                    year=2020,
                    url="https://theory.caltech.edu/~preskill/ph229/",
                ),
            ],
            tags=["density-matrix", "kraus", "t1-t2", "noise"],
        ),
    ],
)
