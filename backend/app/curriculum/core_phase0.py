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
    prerequisites=[],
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
                es="Por qué un qubit NO es una moneda clásica 50/50: descubre amplitudes con signo, interferencia constructiva/destructiva y entrelazamiento antes del álgebra lineal formal.",
                en="Why a qubit is NOT a 50/50 classical coin: discover signed amplitudes, constructive/destructive interference, and entanglement before formal linear algebra.",
            ),
            difficulty="beginner",
            estimated_minutes=25,
            prerequisites=[],
            learning_objectives=[
                BiText(
                    es="Distinguir una mezcla probabilística clásica (moneda lanzada) de una superposición cuántica coherente mediante el experimento H → H.",
                    en="Distinguish a classical probabilistic coin flip from coherent quantum superposition using the H → H experiment.",
                ),
                BiText(
                    es="Predecir cuándo dos caminos computacionales se refuerzan o se cancelan por interferencia antes de medir.",
                    en="Predict when two computational paths reinforce or cancel via interference before measurement.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Por Qué un Qubit No Es una Moneda Aleatoria",
                        en="1. Why a Qubit Is Not a Random Coin",
                    ),
                    body=BiText(
                        es="Un error inicial muy extendido es imaginar que poner un qubit en superposición significa *\"está en 0 o en 1, pero aún no miramos\"*. Si eso fuera cierto, aplicar una compuerta de aleatorización dos veces seguiría dando cara o cruz al 50%.\n\nCon un qubit ocurre algo imposible en probabilidad clásica: partiendo de $|0\\rangle$, una compuerta **Hadamard ($H$)** produce un resultado 50/50 al medir. Pero si aplicas una **segunda $H$ sin medir en medio** ($H \\to H$), ¡el qubit regresa a $|0\\rangle$ el **100% de las veces**! Eso prueba que antes de medir no había una moneda ya decidida en secreto, sino **dos caminos coexistentes cuyas amplitudes interfieren**.",
                        en="A common misconception is thinking superposition means *\"the qubit is secretly 0 or 1, we just haven't looked yet\"*. If that were true, applying a coin-flipping operation twice would still yield 50% heads and 50% tails.\n\nWith a qubit, something classically impossible happens: starting from $|0\\rangle$, one **Hadamard ($H$)** gate gives 50/50 outcomes upon measurement. Yet applying a **second $H$ without measuring in between** ($H \\to H$) returns $|0\\rangle$ **100% of the time**! This proves the pre-measurement state is not a hidden classical coin, but **two coexisting paths whose amplitudes interfere**.",
                    ),
                    equations=[
                        r"|0\rangle \xrightarrow{H} \frac{|0\rangle + |1\rangle}{\sqrt{2}} \xrightarrow{H} |0\rangle \quad (100\%)",
                    ],
                    callout=BiText(
                        es="Idea clave: la computación cuántica no gana velocidad \"probando todo en paralelo\", sino orquestando interferencia destructiva sobre las respuestas incorrectas.",
                        en="Key insight: quantum computers do not gain speed by \"reading all answers in parallel\", but by engineering destructive interference to cancel wrong paths.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-visual-hh",
                        prompt=BiText(
                            es="Partes de |0⟩, aplicas Hadamard H, NO mides, y aplicas otra H antes de medir en base Z. ¿Qué resultado observas?",
                            en="You start in |0⟩, apply Hadamard H, do NOT measure, and apply a second H before Z-measurement. What do you observe?",
                        ),
                        options=[
                            BiText(es="50% |0⟩ y 50% |1⟩ porque H siempre aleatoriza", en="50% |0⟩ and 50% |1⟩ because H always randomizes"),
                            BiText(es="100% |1⟩ porque dos Hadamards invierten el bit", en="100% |1⟩ because two Hadamards flip the bit"),
                            BiText(es="100% |0⟩ por interferencia constructiva en |0⟩ y destructiva en |1⟩", en="100% |0⟩ via constructive interference on |0⟩ and destructive on |1⟩"),
                            BiText(es="75% |0⟩ y 25% |1⟩ por ruido de fase", en="75% |0⟩ and 25% |1⟩ due to phase noise"),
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
                        es="2. Amplitudes como Flechas (Relojes de Fase) e Interferencia",
                        en="2. Amplitudes as Phase Clocks & Quantum Interference",
                    ),
                    body=BiText(
                        es="Antes de usar números complejos formales, puedes visualizar la amplitud de cada estado como una **pequeña flecha (manecilla de reloj)**:\n* El **tamaño** de la flecha al cuadrado te da la probabilidad de medir ese estado ($P = \\text{longitud}^2$).\n* La **dirección** de la flecha es su **fase**. Si dos flechas de igual tamaño apuntan en la misma dirección, se duplican; si apuntan en direcciones opuestas ($180^\\circ$, signo $+$ vs. $-$), **se anulan por completo**.\n\nLa puerta **$Z$** no cambia el tamaño de ninguna flecha (por eso no cambia las probabilidades si mides inmediatamente), pero gira $180^\\circ$ la flecha de $|1\\rangle$. Al encerrarla entre dos Hadamards ($H \\to Z \\to H$), ese giro invisible invierte por completo la interferencia y transforma $|0\\rangle$ en $|1\\rangle$ al 100%.",
                        en="Before introducing formal complex numbers, picture each state's amplitude as a **tiny clock hand (arrow)**:\n* The **squared length** of the arrow gives measurement probability ($P = \\text{length}^2$).\n* The **direction** of the arrow is its **phase**. Equal arrows pointing the same way reinforce; equal arrows pointing opposite ways ($180^\\circ$, $+$ vs. $-$) **cancel completely**.\n\nThe **$Z$** gate leaves arrow lengths unchanged (so immediate probabilities stay identical), yet rotates the $|1\\rangle$ arrow by $180^\\circ$. Sandwiched between two Hadamards ($H \\to Z \\to H$), that hidden rotation flips the interference pattern and converts $|0\\rangle$ into $|1\\rangle$ with 100% certainty.",
                    ),
                    equations=[
                        r"|0\rangle \xrightarrow{H} \frac{|0\rangle + |1\rangle}{\sqrt{2}} \xrightarrow{Z} \frac{|0\rangle - |1\rangle}{\sqrt{2}} \xrightarrow{H} |1\rangle",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Paso a Paso en Código y Medición Destructiva",
                        en="3. Worked Example in Code & Why Mid-Circuit Measurement Breaks Interference",
                    ),
                    body=BiText(
                        es="Observa qué ocurre si comparamos dos circuitos de 1 qubit:\n1) **Sin medición intermedia (`H -> Z -> H`)**: las amplitudes viajan coherentes y el resultado final es determinista (`'1'` al 100%).\n2) **Con medición entre las dos `H` (`H -> measure -> H`)**: el colapso proyectivo destruye la relación de fase entre $|0\\rangle$ y $|1\\rangle$; cada rama queda aislada como un bit clásico y el segundo Hadamard solo puede entregar `50% '0' / 50% '1'`.\n3) **¿Por qué necesitaremos álgebra lineal en las siguientes lecciones?**: cuando pasamos de 1 qubit (2 flechas) a 3 qubits (8 flechas) o 50 qubits ($2^{50}$ flechas), la notación Bra-Ket $\\mathbb{C}^n$ y las matrices unitarias nos permiten calcular exactamente hacia dónde apuntan todas las flechas sin perder precisión.",
                        en="Compare two 1-qubit circuits side by side:\n1) **Unmeasured coherent path (`H -> Z -> H`)**: amplitudes stay coherent and interfere deterministically into `'1'` (100%).\n2) **Measured mid-circuit (`H -> measure -> H`)**: projective collapse destroys relative phase between $|0\\rangle$ and $|1\\rangle$; each branch turns into a classical bit and the second Hadamard yields pure `50% '0' / 50% '1'`.\n3) **Why linear algebra comes next**: scaling from 1 qubit (2 arrows) to 3 qubits (8 arrows) or 50 qubits ($2^{50}$ arrows) requires Bra-Ket vectors in $\\mathbb{C}^n$ and unitary matrices to track every amplitude cleanly.",
                    ),
                    code_example=(
                        "from qiskit import QuantumCircuit\n"
                        "from qiskit.quantum_info import Statevector\n\n"
                        "qc = QuantumCircuit(1)\n"
                        "qc.h(0)  # |+> = (|0> + |1>)/sqrt(2)\n"
                        "qc.z(0)  # |-> = (|0> - |1>)/sqrt(2)  (phase flip!)\n"
                        "qc.h(0)  # Interferes to |1> with 100% probability\n"
                        "sv = Statevector.from_instruction(qc)\n"
                        "print('Final probabilities H->Z->H:', {k: round(float(v), 4) for k, v in sv.probabilities_dict().items()})\n"
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Trampas Iniciales: Paralelismo Exponencial y Monedas Clásicas",
                        en="4. Beginner Pitfalls: The Parallelism Myth & Classical Mixtures",
                    ),
                    body=BiText(
                        es="Antes de pasar al formalismo matemático, graba estas dos reglas:\n* **La medición entrega UN solo resultado**: aunque prepares una superposición uniforme de $2^{30}$ estados, al medir obtendrás únicamente una cadena de 30 bits, jamás las $2^{30}$ respuestas a la vez. La ventaja cuántica surge únicamente cuando haces interferir las amplitudes antes de medir.\n* **Entrelazamiento no es telepatía**: dos qubits entrelazados comparten correlaciones conjuntas más fuertes que cualquier par de monedas clásicas, pero medir uno nunca te permite enviar señales instantáneas sin comunicación clásica.",
                        en="Keep two foundational rules in mind before entering formal math:\n* **Measurement yields ONE outcome**: even a uniform superposition over $2^{30}$ states returns just a single 30-bit string when measured—never all $2^{30}$ answers at once. Quantum speedups require interfering amplitudes *before* readout.\n* **Entanglement is not FTL signaling**: entangled qubits exhibit stronger joint correlations than any classical coins, yet local measurements alone never transmit information faster than light.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-visual-parallel-myth",
                        prompt=BiText(
                            es="Un circuito de 20 qubits prepara la superposición uniforme de todos los estados |x⟩|f(x)⟩ y mide inmediatamente en base Z. ¿Cuántos valores de f(x) logra leer en una ejecución?",
                            en="A 20-qubit circuit prepares the uniform superposition over all |x⟩|f(x)⟩ and measures immediately in Z. How many values of f(x) can you read in one shot?",
                        ),
                        options=[
                            BiText(es="Todos los 2²⁰ ≈ 1 millón de valores simultáneamente", en="All 2²⁰ ≈ 1 million values simultaneously"),
                            BiText(es="Solo 1 par aleatorio (x, f(x)) porque la medición proyecta a un único estado base", en="Only 1 random pair (x, f(x)) because measurement collapses to one basis state"),
                            BiText(es="Los 20 bits correspondientes al mínimo global de f(x)", en="The 20 bits encoding the global minimum of f(x)"),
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
                    es="Usa la barra Paso a Paso en Circuit Studio y la pestaña 'Discos de Fase' para observar H → H (100% |0⟩), luego inserta una puerta Z en medio para ver cómo gira la aguja 180° y convierte el resultado en 100% |1⟩.",
                    en="Use the Step-Through scrubber and 'Phase Clocks' tab in Circuit Studio to watch H → H (100% |0⟩), then insert a Z gate in the middle to flip the phase hand by 180° and reach 100% |1⟩.",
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
                        es="Tienes una caja negra con 1 bit/qubit y aplicas una puerta H sobre |0⟩. Luego aplicas una segunda puerta H y mides en base Z, obteniendo |0⟩ en 1000 de 1000 disparos. ¿Qué había dentro de la caja?",
                        en="You start a black-box bit/qubit in |0⟩, apply H, then apply a second H and measure in Z, getting |0⟩ in 1000/1000 shots. What was inside the box?",
                    ),
                    options=[
                        BiText(es="Un qubit cuántico coherente cuyo estado intermedio |+⟩ interfirió constructivamente hacia |0⟩", en="A coherent qubit whose intermediate |+⟩ state constructively interfered back to |0⟩"),
                        BiText(es="Una moneda clásica justa lanzada dos veces seguidas de forma estadísticamente independiente sin memoria de fase", en="A fair classical coin flipped twice in a row with full statistical independence and no phase memory"),
                        BiText(es="Un generador pseudoaleatorio clásico con semilla fija en cada compuerta", en="A classical PRNG with a fixed seed inside each gate"),
                        BiText(es="Un estado mixto clásico 50% |0⟩ + 50% |1⟩ tras la primera puerta", en="A classical 50/50 statistical mixture after the first gate"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Una moneda clásica o mezcla 50/50 lanzada dos veces daría 50/50 al final. Solo amplitudes coherentes pueden cancelarse exactamente en |1⟩ y recombinarse en |0⟩.",
                        en="A classical coin or 50/50 mixture flipped twice yields 50/50 at the end. Only coherent amplitudes cancel on |1⟩ and recombine on |0⟩.",
                    ),
                    misconception_tag="classical-hidden-variable",
                    tier2_prompt=BiText(
                        es="Nivel 2 · ¿Por qué falla la explicación de la mezcla clásica 50/50 tras la primera Hadamard?",
                        en="Tier 2 · Why does the 50/50 classical mixture explanation fail after the first Hadamard?",
                    ),
                    tier2_options=[
                        BiText(es="Porque la puerta H no actúa sobre estados de la base {|0⟩, |1⟩}", en="Because the H gate cannot act on {|0⟩, |1⟩} basis states"),
                        BiText(es="Porque en una mezcla clásica se suman probabilidades positivas y nunca pueden cancelarse a 0", en="Because classical mixtures add non-negative probabilities that can never cancel to 0"),
                        BiText(es="Porque toda mezcla clásica tiene fase compleja e^{iπ} en el bit 1", en="Because classical mixtures always carry an e^{iπ} phase on bit 1"),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Las probabilidades clásicas son ≥ 0: dos caminos con prob > 0 nunca suman 0. Las amplitudes cuánticas sí llevan signos/fases opuestas y se cancelan.",
                        en="Classical probabilities are non-negative so two positive-weight paths cannot sum to 0. Quantum amplitudes carry opposite phases that cancel out.",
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
                        es="En el circuito H → [Medir Z] → H partiendo de |0⟩, ¿cuál es la distribución estadística final tras el segundo H?",
                        en="In the circuit H → [Measure Z] → H starting from |0⟩, what is the final output distribution after the second H?",
                    ),
                    options=[
                        BiText(es="100% |0⟩ porque la primera y la segunda compuerta Hadamard siempre se cancelan algebraicamente (H² = I) sin importar mediciones", en="100% |0⟩ because the first and second Hadamard gates always cancel algebraically (H² = I) regardless of mid-circuit measurements"),
                        BiText(es="50% |0⟩ y 50% |1⟩ porque la medición intermedia colapsó a |0⟩ o |1⟩ destruyendo la interferencia", en="50% |0⟩ and 50% |1⟩ because mid-circuit readout collapsed to |0⟩ or |1⟩, breaking interference"),
                        BiText(es="100% |1⟩ porque medir introduce una fase relativa de π", en="100% |1⟩ because measurement applies a π relative phase"),
                        BiText(es="75% |0⟩ y 25% |1⟩ por superposición parcial", en="75% |0⟩ and 25% |1⟩ due to partial superposition"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Tras medir en Z, el estado es definitivamente |0⟩ (50%) o |1⟩ (50%); el segundo H envía |0⟩→|+⟩ y |1⟩→|−⟩, dando 50/50.",
                        en="Mid-circuit Z readout collapses the state to |0⟩ or |1⟩; the second H maps either to a 50/50 Z distribution.",
                    ),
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
                        BiText(es="De ejecutar las puertas a velocidades superiores a la luz dentro del criostato", en="From running gates faster than light inside the cryostat"),
                        BiText(es="De clonar el estado antes de medir para conservar todas las ramas intactas", en="From cloning the quantum state prior to readout to keep every branch intact"),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="La interferencia dirigida (QFT en Shor, difusión en Grover) concentra la probabilidad sobre las respuestas buscadas antes de colapsar.",
                        en="Engineered interference (QFT in Shor, diffusion in Grover) focuses probability onto target outcomes before collapse.",
                    ),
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
                    title="IBM Quantum Learning — Basics of Quantum Information (Single Systems)",
                    authors_or_org="John Watrous / IBM Quantum",
                    year=2025,
                    url="https://learning.quantum.ibm.com/course/basics-of-quantum-information/single-systems",
                ),
            ],
            tags=["intuition", "superposition", "interference", "measurement", "visual-first"],
        ),
        Lesson(
            id="math-complex-braket",
            track_id="core-math",
            order=2,
            title=BiText(
                es="Números Complejos, Espacios C^n y Notación Bra-Ket",
                en="Complex Numbers, C^n Vector Spaces & Dirac Bra-Ket Notation",
            ),
            summary=BiText(
                es="Por qué las amplitudes cuánticas viven en los complejos, cómo calcular normas, conjugados y productos internos ⟨ψ|φ⟩.",
                en="Why quantum amplitudes live in complex numbers, and how to compute norms, conjugates, and inner products ⟨ψ|φ⟩.",
            ),
            difficulty="beginner",
            estimated_minutes=35,
            prerequisites=["math-visual-intuition"],
            learning_objectives=[
                BiText(
                    es="Representar números complejos en forma cartesiana a+bi y polar r·e^{iθ}.",
                    en="Represent complex numbers in Cartesian a+bi and polar r·e^{iθ} forms.",
                ),
                BiText(
                    es="Traducir entre vectores columna |ψ⟩ (ket), vectores fila conjugados ⟨ψ| (bra) y calcular probabilidades |⟨ψ|φ⟩|².",
                    en="Translate between column vectors |ψ⟩ (ket), conjugate-transpose row vectors ⟨ψ| (bra), and overlap probabilities |⟨ψ|φ⟩|².",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. La Geometría Compleja y la Fase",
                        en="1. Complex Geometry and Phase",
                    ),
                    body=BiText(
                        es="A diferencia de la probabilidad clásica —que solo usa números reales no negativos en $[0,1]$—, la mecánica cuántica asigna **amplitudes complejas** $z = a + bi = r e^{i\\theta}$ a cada estado de la base. Al tener tanto magnitud $r$ como ángulo de fase $\\theta$, dos caminos computacionales hacia el mismo resultado pueden reforzarse ($r_1 + r_2$, interferencia constructiva) o cancelarse exactamente ($1 + (-1) = 0$, interferencia destructiva).\n\nEn el plano complejo $\\mathbb{C}$, el conjugado $z^* = a - bi = r e^{-i\\theta}$ refleja el número respecto al eje real y garantiza que el módulo al cuadrado $|z|^2 = z^* z = a^2 + b^2$ sea siempre un número real no negativo que interpretamos como probabilidad al medir.",
                        en="Unlike classical probability—which restricts weights to non-negative real numbers in $[0,1]$—quantum mechanics assigns **complex amplitudes** $z = a + bi = r e^{i\\theta}$ to each basis state. Because amplitudes carry both magnitude $r$ and phase angle $\\theta$, distinct computational paths to the same outcome can reinforce (constructive interference) or cancel out cleanly ($1 + (-1) = 0$, destructive interference).\n\nIn the complex plane $\\mathbb{C}$, complex conjugation $z^* = a - bi = r e^{-i\\theta}$ reflects across the real axis and ensures the squared modulus $|z|^2 = z^* z = a^2 + b^2$ is always a non-negative real number suitable for measurement probabilities.",
                    ),
                    equations=[
                        r"z = a + bi = r e^{i\theta}, \quad z^* = a - bi, \quad |z|^2 = z^* z = a^2 + b^2",
                    ],
                    callout=BiText(
                        es="Regla de oro: nunca sumas probabilidades directamente en evolución cuántica; primero sumas amplitudes complejas y al final tomas el módulo al cuadrado.",
                        en="Golden rule: never add probabilities during coherent evolution; first add complex amplitudes, then square the modulus at measurement.",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Kets, Bras y Producto Interno (⟨ψ|φ⟩)",
                        en="2. Kets, Bras & the Inner Product (⟨ψ|φ⟩)",
                    ),
                    body=BiText(
                        es="Un estado puro de $n$ estados básicos es un vector columna normalizado $|\\psi\\rangle \\in \\mathbb{C}^N$ (**ket**). Su dual es el **bra** $\\langle\\psi| = (|\\psi\\rangle)^\\dagger$, obtenido transponiendo y conjugando cada entrada. El producto interno $\\langle\\psi|\\phi\\rangle$ mide el solapamiento complejo entre estados y define la **ortogonalidad** ($\\langle\\psi|\\phi\\rangle = 0$).",
                        en="A pure state over $N$ basis states is a normalized column vector $|\\psi\\rangle \\in \\mathbb{C}^N$ (**ket**). Its dual **bra** $\\langle\\psi| = (|\\psi\\rangle)^\\dagger$ is the conjugate transpose. The inner product $\\langle\\psi|\\phi\\rangle$ measures complex overlap and defines **orthogonality** ($\\langle\\psi|\\phi\\rangle = 0$).",
                    ),
                    equations=[
                        r"|\psi\rangle = \begin{pmatrix} \alpha \\ \beta \end{pmatrix}, \quad \langle \psi| = \begin{pmatrix} \alpha^* & \beta^* \end{pmatrix}, \quad \langle \psi | \psi \rangle = |\alpha|^2 + |\beta|^2 = 1",
                        r"\langle \psi | \phi \rangle = \sum_{k=0}^{N-1} \psi_k^* \phi_k, \quad P(\psi \to \phi) = |\langle \psi | \phi \rangle|^2",
                    ],
                    code_example=(
                        "import numpy as np\n"
                        "ket_plus = np.array([1, 1], dtype=complex) / np.sqrt(2)\n"
                        "ket_i = np.array([1, 1j], dtype=complex) / np.sqrt(2)\n"
                        "overlap = np.vdot(ket_plus, ket_i)  # <+|+i>\n"
                        "print('|<+|+i>|^2 =', round(abs(overlap)**2, 4))  # 0.5\n"
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Numérico Paso a Paso (De 0 a Probabilidades)",
                        en="3. Worked Numerical Example (From Scratch to Probabilities)",
                    ),
                    body=BiText(
                        es="Normalicemos el vector $|v\\rangle = (3, 4i)^T$ y calculemos la probabilidad de medirlo en $|+\\rangle = \\frac{1}{\\sqrt{2}}(1, 1)^T$:\n1) Norma: $\\|v\\| = \\sqrt{|3|^2 + |4i|^2} = \\sqrt{9 + 16} = 5$.\n2) Ket normalizado: $|\\psi\\rangle = \\frac{1}{5}(3, 4i)^T = (0.6, 0.8i)^T$.\n3) Bra de $|+\\rangle$: $\\langle +| = \\frac{1}{\\sqrt{2}}(1, 1)$.\n4) Producto interno: $\\langle +|\\psi\\rangle = \\frac{1}{5\\sqrt{2}}(3 + 4i)$.\n5) Probabilidad de Born: $P(+) = |\\langle +|\\psi\\rangle|^2 = \\frac{3^2 + 4^2}{25 \\cdot 2} = \\frac{25}{50} = 0.50$.",
                        en="Let us normalize $|v\\rangle = (3, 4i)^T$ and compute its measurement probability along $|+\\rangle = \\frac{1}{\\sqrt{2}}(1, 1)^T$:\n1) Norm: $\\|v\\| = \\sqrt{|3|^2 + |4i|^2} = \\sqrt{9 + 16} = 5$.\n2) Normalized ket: $|\\psi\\rangle = (0.6, 0.8i)^T$.\n3) Bra: $\\langle +| = \\frac{1}{\\sqrt{2}}(1, 1)$.\n4) Inner product: $\\langle +|\\psi\\rangle = \\frac{3 + 4i}{5\\sqrt{2}}$.\n5) Born probability: $P(+) = |\\langle +|\\psi\\rangle|^2 = \\frac{9 + 16}{50} = 0.50$.",
                    ),
                    equations=[
                        r"|\psi\rangle = \frac{1}{5}\begin{pmatrix}3 \\ 4i\end{pmatrix} \implies P(+) = \left|\frac{3+4i}{5\sqrt{2}}\right|^2 = \frac{25}{50} = 0.50",
                    ],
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
                        BiText(es="c = 2/3 (amplitud real igual al complemento)", en="c = 2/3 (real complement to one third)"),
                        BiText(es="c = 1/√3 (pesos simétricos en ambos estados)", en="c = 1/√3 (equal weights on both basis states)"),
                        BiText(es="c = i·√(2/3) (cumple |c|² = 2/3)", en="c = i·√(2/3) (satisfies |c|² = 2/3)"),
                        BiText(es="c = √3 (inverso multiplicativo de 1/√3)", en="c = √3 (reciprocal of the first amplitude)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="|1/√3|² + |c|² = 1/3 + |c|² = 1 ⇒ |c|² = 2/3. Tanto √(2/3) como i·√(2/3) cumplen |c|² = 2/3.",
                        en="|1/√3|² + |c|² = 1/3 + |c|² = 1 ⇒ |c|² = 2/3, which holds for c = i·√(2/3).",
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
                        BiText(es="1 (estados idénticos)", en="1 (identical states)"),
                        BiText(es="i (fase imaginaria neta)", en="i (net imaginary overlap)"),
                        BiText(es="1/2 (solapamiento parcial)", en="1/2 (partial overlap)"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="⟨+i| = (1/√2)[1, −i] (al conjugar +i se vuelve −i). Luego ⟨+i|−i⟩ = (1/2)(1·1 + (−i)(−i)) = (1/2)(1 − 1) = 0.",
                        en="⟨+i| = (1/√2)[1, −i] (complex conjugation flips +i to −i). Thus ⟨+i|−i⟩ = (1/2)(1 − 1) = 0.",
                    ),
                    misconception_tag="bra-conjugation",
                ),
                QuizQuestion(
                    id="q3-braket-polar",
                    prompt=BiText(
                        es="Si z = 1 + i, ¿cuál es su forma polar r·e^{iθ}?",
                        en="If z = 1 + i, what is its polar form r·e^{iθ}?",
                    ),
                    options=[
                        BiText(es="2 · e^{iπ/2} (módulo al cuadrado)", en="2 · e^{iπ/2} (squared modulus)"),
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
                        BiText(es="0.36 (correspondiente a |0⟩)", en="0.36 (corresponding to |0⟩)"),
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
                        BiText(es="Porque todas las matrices físicas son simétricas reales", en="Because all physical operators are real symmetric matrices"),
                        BiText(es="Porque el producto interno en ℂⁿ conjuga el vector izquierdo", en="Because the inner product on ℂⁿ conjugates the left bra"),
                        BiText(es="Porque |0⟩ y |1⟩ pierden ortogonalidad bajo fases complejas", en="Because |0⟩ and |1⟩ lose orthogonality under complex phases"),
                        BiText(es="Porque la regla de Born invierte el signo de la parte real", en="Because Born's rule flips the sign of the real component"),
                    ],
                    correct_index=1,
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
                        BiText(es="Obtienes 1.0 igual porque ambos vectores tienen norma unidad", en="You still get 1.0 because both vectors have unit norm"),
                        BiText(es="Obtienes 0.0 porque (1 + i²)/2 = (1 − 1)/2 sin conjugar", en="You get 0.0 because (1 + i²)/2 = (1 − 1)/2 without conjugation"),
                        BiText(es="Obtienes −1.0 porque NumPy multiplica todo por −1 al transponer", en="You get −1.0 because NumPy negates entries on transposition"),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="`np.dot` no conjuga el primer argumento: calcula (1·1 + i·i)/2 = 0 en vez de (1·1 + (−i)·i)/2 = 1.",
                        en="`np.dot` omits left conjugation: it computes (1·1 + i·i)/2 = 0 instead of (1·1 + (−i)·i)/2 = 1.",
                    ),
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
            tags=["linear-algebra", "bra-ket", "complex-numbers"],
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
                            "2. **Columnas y filas ortonormales**: el elemento $(j, k)$ de $U^\\dagger U$ es el producto interno entre la columna $j$ y la columna $k$ de $U$. Como $U^\\dagger U = I$, las columnas $\{U|0\\rangle, U|1\\rangle, \\dots, U|N-1\\rangle\}$ forman una nueva **base ortonormal** de $\\mathbb{C}^N$ (y sus filas también, ya que $U U^\\dagger = I$).\n"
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
                            "2. **Orthonormal columns and rows**: the $(j, k)$ entry of $U^\\dagger U$ is the inner product of column $j$ with column $k$ of $U$. Hence the images $\{U|0\\rangle, U|1\\rangle, \\dots, U|N-1\\rangle\}$ form an **orthonormal basis** of $\\mathbb{C}^N$, and likewise its rows are orthonormal because $U U^\\dagger = I$.\n"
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
                        es="Normalizando $|\\tilde{\\psi}\\rangle$ por $\\sqrt{a^2 + b^2}$, el coeficiente sobre $|v_-\\rangle$ tiene módulo cuadrado $b^2 / (a^2 + b^2)$.",
                        en="Normalizing $|\\tilde{\\psi}\\rangle$ by $\\sqrt{a^2 + b^2}$ yields $P(-\\lambda) = b^2 / (a^2 + b^2)$.",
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
                        es="$\\langle A \\rangle = \\lambda_0 p_0 + \\lambda_1 (1 - p_0)$ (la fase relativa $e^{i\\pi/3}$ no afecta $|c_1|^2$).",
                        en="$\\langle A \\rangle = \\lambda_0 p_0 + \\lambda_1 (1 - p_0)$ (the relative phase $e^{i\\pi/3}$ cancels in $|c_1|^2$).",
                    ),
                    explanation=BiText(
                        es="Por la regla de Born, $p_0 = |\\sqrt{p_0}|^2$ y $p_1 = 1 - p_0$, por lo que $\\langle A \\rangle = \\lambda_0 p_0 + \\lambda_1 (1 - p_0)$.",
                        en="By Born's rule, $p_0 = |\\sqrt{p_0}|^2$ and $p_1 = 1 - p_0$, yielding $\\langle A \\rangle = \\lambda_0 p_0 + \\lambda_1 (1 - p_0)$.",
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
                        es="$U(t)|+\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + e^{-i\\omega t}|1\\rangle)$ tiene solapamiento $|\\langle - | U(t) | + \\rangle|^2 = \\frac{1}{4}|1 - e^{-i\\omega t}|^2 = \\sin^2(\\omega t / 2)$.",
                        en="$U(t)|+\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + e^{-i\\omega t}|1\\rangle)$ gives $|\\langle - | U(t) | + \\rangle|^2 = \\sin^2(\\omega t / 2)$.",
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
                es="Producto Tensorial (⊗), Escalado 2^n y Separabilidad vs. Entrelazamiento",
                en="Tensor Products (⊗), 2^n Scaling & Separable vs. Entangled States",
            ),
            summary=BiText(
                es="Cómo se combinan múltiples sistemas cuánticos mediante el producto de Kronecker y por qué 50 qubits ya desbordan la RAM clásica.",
                en="How multi-qubit spaces combine via the Kronecker product and why 50 qubits exceed classical RAM.",
            ),
            difficulty="beginner",
            estimated_minutes=40,
            prerequisites=["math-operators-eigen"],
            learning_objectives=[
                BiText(
                    es="Calcular productos tensoriales |a⟩ ⊗ |b⟩ y A ⊗ B.",
                    en="Compute tensor products |a⟩ ⊗ |b⟩ and A ⊗ B.",
                ),
                BiText(
                    es="Distinguir matemáticamente un estado producto |ψ⟩⊗|φ⟩ de un estado entrelazado como (|00⟩+|11⟩)/√2.",
                    en="Mathematically distinguish a product state |ψ⟩⊗|φ⟩ from an entangled state like (|00⟩+|11⟩)/√2.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. El Espacio de Hilbert Compuesto y la Explosión Exponencial",
                        en="1. Composite Hilbert Space and Exponential Growth",
                    ),
                    body=BiText(
                        es="En computación clásica, unir $n$ bits requiere $n$ variables. En mecánica cuántica, dos sistemas de dimensión $d_1$ y $d_2$ forman un espacio compuesto de dimensión $d_1 \\cdot d_2$ mediante el **producto tensorial** $\\mathcal{H}_A \\otimes \\mathcal{H}_B$. Con $n$ qubits, el vector de estado tiene $2^n$ amplitudes complejas: 50 qubits requieren $\\approx 16\\text{ PiB}$ de memoria para almacenar su vector completo.",
                        en="Joining $n$ classical bits takes $n$ numbers. In quantum mechanics, spaces of dimension $d_1$ and $d_2$ combine via the **tensor product** $\\mathcal{H}_A \\otimes \\mathcal{H}_B$ of dimension $d_1 \\cdot d_2$. For $n$ qubits, the statevector holds $2^n$ complex amplitudes: 50 qubits already require $\\approx 16\\text{ PiB}$ of RAM.",
                    ),
                    equations=[
                        r"|a\rangle \otimes |b\rangle = \begin{pmatrix} a_0 b_0 \\ a_0 b_1 \\ a_1 b_0 \\ a_1 b_1 \end{pmatrix}, \quad \dim\left((\mathbb{C}^2)^{\otimes n}\right) = 2^n",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Test Algebraico de Entrelazamiento",
                        en="2. Algebraic Test for Entanglement",
                    ),
                    body=BiText(
                        es="Si escribimos un estado de 2 qubits como $c_{00}|00\\rangle + c_{01}|01\\rangle + c_{10}|10\\rangle + c_{11}|11\\rangle$, el estado es separable ($|\\psi\\rangle_A \\otimes |\\phi\\rangle_B$) **si y solo si** $c_{00} c_{11} = c_{01} c_{10}$. Para el estado de Bell $(|00\\rangle + |11\\rangle)/\\sqrt{2}$, tenemos $c_{00} c_{11} = 1/2 \\neq 0 = c_{01} c_{10}$: es imposible factorizarlo.",
                        en="For a 2-qubit state $c_{00}|00\\rangle + c_{01}|01\\rangle + c_{10}|10\\rangle + c_{11}|11\\rangle$, separability ($|\\psi\\rangle_A \\otimes |\\phi\\rangle_B$) holds **if and only if** $c_{00} c_{11} = c_{01} c_{10}$. For the Bell state $(|00\\rangle + |11\\rangle)/\\sqrt{2}$, $c_{00}c_{11} = 1/2 \\neq 0$, proving non-separability.",
                    ),
                    equations=[
                        r"|\Phi^+\rangle = \frac{|00\rangle + |11\rangle}{\sqrt{2}} \neq (\alpha_0|0\rangle + \alpha_1|1\rangle) \otimes (\beta_0|0\rangle + \beta_1|1\rangle)",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Numérico Paso a Paso: |+⟩ ⊗ |1⟩ y Operador X ⊗ Z",
                        en="3. Worked Numerical Example: |+⟩ ⊗ |1⟩ & Operator X ⊗ Z",
                    ),
                    body=BiText(
                        es="Calculemos paso a paso $|+\\rangle \\otimes |1\\rangle$:\n1) $|+\\rangle = \\frac{1}{\\sqrt{2}}(1, 1)^T$ y $|1\\rangle = (0, 1)^T$.\n2) Multiplicamos cada entrada de $|+\\rangle$ por el vector $|1\\rangle$ completo:\n$\\frac{1}{\\sqrt{2}}\\begin{pmatrix} 1 \\cdot \\binom{0}{1} \\\\ 1 \\cdot \\binom{0}{1} \\end{pmatrix} = \\frac{1}{\\sqrt{2}}(0, 1, 0, 1)^T = \\frac{|01\\rangle + |11\\rangle}{\\sqrt{2}}$.\n3) Test de separabilidad: $c_{00}c_{11} = 0 \\cdot \\frac{1}{\\sqrt{2}} = 0$ y $c_{01}c_{10} = \\frac{1}{\\sqrt{2}} \\cdot 0 = 0$ ✓ (es separable).",
                        en="Step-by-step calculation of $|+\\rangle \\otimes |1\\rangle$:\n1) $|+\\rangle = \\frac{1}{\\sqrt{2}}(1, 1)^T$, $|1\\rangle = (0, 1)^T$.\n2) Multiply each scalar of $|+\\rangle$ by the full $|1\\rangle$ vector: $\\frac{1}{\\sqrt{2}}(0, 1, 0, 1)^T = \\frac{|01\\rangle + |11\\rangle}{\\sqrt{2}}$.\n3) Separability determinant: $c_{00}c_{11} - c_{01}c_{10} = 0 - 0 = 0$ ✓.",
                    ),
                    equations=[
                        r"(X \otimes Z)(|+\rangle \otimes |1\rangle) = (X|+\rangle) \otimes (Z|1\rangle) = |+\rangle \otimes (-|1\rangle) = -|+\rangle \otimes |1\rangle",
                    ],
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
                    es="Observa cómo |+⟩⊗|0⟩ tiene 4 componentes factorizables, y al aplicar la matriz CNOT de 4×4 se transforma en el estado entrelazado de Bell.",
                    en="Observe how |+⟩⊗|0⟩ forms a 4D separable vector, and applying the 4×4 CNOT matrix turns it into the entangled Bell state.",
                ),
                missions=[
                    LabMission(
                        id="mis-tensor-bell",
                        title=BiText(
                            es="Misión · Crea entrelazamiento aplicando CNOT 4×4 a |+⟩⊗|0⟩",
                            en="Mission · Create Entanglement via 4×4 CNOT on |+⟩⊗|0⟩",
                        ),
                        poe_predict_prompt=BiText(
                            es="Con `|v1⟩ = |+⟩` y `|v2⟩ = |0⟩`, su producto tensorial es `[1/√2, 0, 1/√2, 0]`. Al multiplicar por la matriz `CNOT(0, 1)` de 4×4, ¿en qué vector 4D se convierte?",
                            en="With `|v1⟩ = |+⟩` and `|v2⟩ = |0⟩`, their tensor product is `[1/√2, 0, 1/√2, 0]`. Multiplying by the 4×4 `CNOT(0, 1)` matrix produces which 4D vector?",
                        ),
                        poe_predict_options=[
                            BiText(es="[1/√2, 1/√2, 0, 0] (estado separable |0⟩⊗|+⟩)", en="[1/√2, 1/√2, 0, 0] (separable state |0⟩⊗|+⟩)"),
                            BiText(es="[1/√2, 0, 0, 1/√2] (estado entrelazado de Bell |Φ+⟩)", en="[1/√2, 0, 0, 1/√2] (entangled Bell state |Φ+⟩)"),
                            BiText(es="[0, 1/√2, 1/√2, 0] (estado singlete sin fase negativa)", en="[0, 1/√2, 1/√2, 0] (triplet |Ψ+⟩ state)"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Carga el preset 'Operador CNOT (4×4) en |+⟩⊗|0⟩' y comprueba el vector de salida `[0.707, 0, 0, 0.707]`.",
                            en="Load 'CNOT (4×4) Operator on |+⟩⊗|0⟩' in the lab and inspect the resulting vector `[0.707, 0, 0, 0.707]`.",
                        ),
                        verify_kind="manual_poe",
                        explain_prompt=BiText(
                            es="CNOT permuta las filas |10⟩ ↔ |11⟩, moviendo la amplitud del índice 2 al índice 3 y generando entrelazamiento no factorizable.",
                            en="CNOT swaps rows |10⟩ ↔ |11⟩, shifting index-2 amplitude to index 3 and creating a non-separable Bell state.",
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
                        BiText(es="20 amplitudes", en="20 amplitudes"),
                        BiText(es="100 amplitudes", en="100 amplitudes"),
                        BiText(es="1024 amplitudes", en="1024 amplitudes"),
                        BiText(es="2048 amplitudes", en="2048 amplitudes"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="La dimensión del espacio es 2¹⁰ = 1024 amplitudes complejas.",
                        en="Hilbert space dimension scales as 2¹⁰ = 1024 complex amplitudes.",
                    ),
                ),
                QuizQuestion(
                    id="q2-separable-test",
                    prompt=BiText(
                        es="¿Cuál de los siguientes estados de 2 qubits es SEPARABLE (no entrelazado)?",
                        en="Which of the following 2-qubit states is SEPARABLE (not entangled)?",
                    ),
                    options=[
                        BiText(es="(|00⟩ + |11⟩)/√2", en="(|00⟩ + |11⟩)/√2"),
                        BiText(es="(|00⟩ + |01⟩ + |10⟩ + |11⟩)/2", en="(|00⟩ + |01⟩ + |10⟩ + |11⟩)/2"),
                        BiText(es="(|01⟩ − |10⟩)/√2", en="(|01⟩ − |10⟩)/√2"),
                        BiText(es="(|00⟩ − |11⟩)/√2", en="(|00⟩ − |11⟩)/√2"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="(|00⟩+|01⟩+|10⟩+|11⟩)/2 = |+⟩ ⊗ |+⟩, y cumple c00·c11 = 1/4 = c01·c10.",
                        en="(|00⟩+|01⟩+|10⟩+|11⟩)/2 factors cleanly as |+⟩ ⊗ |+⟩, satisfying c00·c11 = c01·c10.",
                    ),
                ),
                QuizQuestion(
                    id="q3-kron-basis",
                    prompt=BiText(
                        es="¿Qué vector columna 4D representa el estado |1⟩ ⊗ |0⟩ = |10⟩?",
                        en="Which 4D column vector represents |1⟩ ⊗ |0⟩ = |10⟩?",
                    ),
                    options=[
                        BiText(es="[1, 0, 0, 0]ᵀ", en="[1, 0, 0, 0]ᵀ"),
                        BiText(es="[0, 1, 0, 0]ᵀ", en="[0, 1, 0, 0]ᵀ"),
                        BiText(es="[0, 0, 0, 1]ᵀ", en="[0, 0, 0, 1]ᵀ"),
                        BiText(es="[0, 0, 1, 0]ᵀ", en="[0, 0, 1, 0]ᵀ"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="En orden binario estándar (|00⟩, |01⟩, |10⟩, |11⟩), |10⟩ corresponde al índice 2 → [0, 0, 1, 0]ᵀ.",
                        en="In standard binary index order (|00⟩, |01⟩, |10⟩, |11⟩), |10⟩ sits at index 2 → [0, 0, 1, 0]ᵀ.",
                    ),
                ),
                QuizQuestion(
                    id="q4-tensor-op",
                    prompt=BiText(
                        es="¿A qué equivale aplicar (A ⊗ B) sobre un estado producto (|u⟩ ⊗ |v⟩)?",
                        en="What does (A ⊗ B)(|u⟩ ⊗ |v⟩) simplify to?",
                    ),
                    options=[
                        BiText(es="(A|u⟩) ⊗ (B|v⟩)", en="(A|u⟩) ⊗ (B|v⟩)"),
                        BiText(es="(A + B)(|u⟩ ⊗ |v⟩)", en="(A + B)(|u⟩ ⊗ |v⟩)"),
                        BiText(es="(A|v⟩) ⊗ (B|u⟩)", en="(A|v⟩) ⊗ (B|u⟩)"),
                        BiText(es="(A·B)|u⟩ + |v⟩", en="(A·B)|u⟩ + |v⟩"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Por la propiedad del producto mixto de Kronecker, los operadores locales actúan independientemente en cada subsistema.",
                        en="By the mixed-product property of Kronecker products, local operators act independently on their respective subsystems.",
                    ),
                ),
                QuizQuestion(
                    id="q5-ram-scaling",
                    prompt=BiText(
                        es="Si añadir 1 qubit extra multiplica por 2 el número de amplitudes, ¿en cuánto aumenta la memoria respecto a 30 qubits si pasamos a 33 qubits?",
                        en="If each extra qubit doubles the amplitude count, how much more RAM does a 33-qubit statevector need compared to 30 qubits?",
                    ),
                    options=[
                        BiText(es="3× más memoria", en="3× more memory"),
                        BiText(es="8× más memoria", en="8× more memory"),
                        BiText(es="10× más memoria", en="10× more memory"),
                        BiText(es="1000× más memoria", en="1000× more memory"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="3 qubits adicionales multiplican la dimensión por 2³ = 8 veces.",
                        en="Three additional qubits multiply Hilbert-space dimension by 2³ = 8.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="Qiskit Textbook — Multiple Qubits and Entangled States",
                    authors_or_org="IBM Quantum Learning",
                    year=2025,
                    url="https://learning.quantum.ibm.com/course/basics-of-quantum-information/multiple-systems",
                ),
                Reference(
                    title="Quantum Computation and Quantum Information (Ch. 2.1.7 — Tensor Products)",
                    authors_or_org="M. A. Nielsen & I. L. Chuang",
                    year=2010,
                    url="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE",
                ),
            ],
            tags=["tensor-product", "kronecker", "entanglement"],
        ),
        Lesson(
            id="math-prob-complexity",
            track_id="core-math",
            order=5,
            title=BiText(
                es="Estadística de Shots, Lógica Reversible y Clases de Complejidad (P, NP, BPP, BQP)",
                en="Shot Statistics, Reversible Logic & Complexity Classes (P, NP, BPP, BQP)",
            ),
            summary=BiText(
                es="Error de muestreo 1/√N, entropía de Shannon, compuertas reversibles (Toffoli) y la frontera teórica entre BPP, NP y BQP.",
                en="1/√N shot noise, Shannon entropy, reversible gates (Toffoli), and the complexity boundary between BPP, NP, and BQP.",
            ),
            difficulty="intermediate",
            estimated_minutes=45,
            prerequisites=["math-tensor-products"],
            learning_objectives=[
                BiText(
                    es="Calcular la incertidumbre estadística de muestreo σ = √(p(1−p)/N) y la entropía clásica de Shannon H(X).",
                    en="Compute finite-shot sampling uncertainty σ = √(p(1−p)/N) and classical Shannon entropy H(X).",
                ),
                BiText(
                    es="Comprender el principio de Landauer, la lógica reversible con Toffoli y la relación de BQP con P, BPP, NP y PSPACE.",
                    en="Understand Landauer's principle, reversible Toffoli logic, and how BQP relates to P, BPP, NP, and PSPACE.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Estadística de Shots (1/√N), Entropía de Shannon y Reversibilidad",
                        en="1. Shot-Noise Statistics (1/√N), Shannon Entropy & Reversibility",
                    ),
                    body=BiText(
                        es="Al ejecutar un circuito cuántico $N$ veces (*shots*), estimar una probabilidad real $p$ tiene desviación estándar binomial $\\sigma = \\sqrt{p(1-p)/N}$: reducir el error estadístico $10\\times$ cuesta **$100\\times$ más shots** (motivo por el que algoritmos como VQE o QML necesitan cuidado con la varianza). Además, la incertidumbre de una distribución clásica $p_i$ se mide con la **entropía de Shannon** $H(p) = -\\sum_i p_i \\log_2 p_i$ (0 bits si es determinista, 1 bit en una moneda justa).\n\nEn el plano físico, una puerta clásica `AND(a, b)` borra información (2 entradas → 1 salida) y disipa al menos $k_B T \\ln 2$ de calor por bit borrado (**Principio de Landauer**). Como toda puerta cuántica unitaria es invertible, debemos incrustar la lógica clásica de manera **reversible** mediante la compuerta universal **Toffoli (`CCX`)**.",
                        en="Sampling a quantum circuit $N$ times (*shots*) estimates a probability $p$ with binomial standard error $\\sigma = \\sqrt{p(1-p)/N}$: cutting shot noise by $10\\times$ demands **$100\\times$ more shots** (a major bottleneck in VQE and QML). Meanwhile, classical distribution uncertainty is measured by **Shannon entropy** $H(p) = -\\sum_i p_i \\log_2 p_i$ (0 bits if deterministic, 1 bit for a fair coin).\n\nPhysically, classical `AND(a, b)` erases 1 bit (2 inputs → 1 output) and dissipates at least $k_B T \\ln 2$ heat (**Landauer's Principle**). Because unitary quantum evolution is invertible, classical logic must embed reversibly using universal **Toffoli (`CCX`)** gates.",
                    ),
                    equations=[
                        r"\sigma_{\hat{p}} = \sqrt{\frac{p(1-p)}{N_{\text{shots}}}}, \quad H(X) = -\sum_i p_i \log_2 p_i, \quad \text{CCX}: |a, b, c\rangle \mapsto |a, b, c \oplus (a \cdot b)\rangle",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Qué es BQP y el Mito de NP-Completo",
                        en="2. What BQP Is (and the NP-Complete Myth)",
                    ),
                    body=BiText(
                        es="**BQP** (*Bounded-Error Quantum Polynomial Time*) es la clase de problemas de decisión resolubles por un circuito cuántico de tamaño polinomial con error $< 1/3$ (amplificable a $10^{-9}$ repitiendo el circuito y tomando voto mayoritario por la cota de Chernoff). Problemas como factorización entera y logaritmo discreto están en BQP gracias a Shor, mientras se conjetura que escapan de P y BPP.\n\nSin embargo, el consenso científico sostiene que $\\text{NP} \\not\\subseteq \\text{BQP}$: los computadores cuánticos aprovechan **estructura algebraica e interferencia**, no resuelven problemas NP-completos por fuerza bruta probando todas las ramas en paralelo.",
                        en="**BQP** (*Bounded-Error Quantum Polynomial Time*) captures decision problems solvable by polynomial-size quantum circuits with error $< 1/3$ (amplified to $10^{-9}$ via Chernoff majority voting). Factoring and discrete log lie in BQP via Shor while conjectured outside P/BPP.\n\nCrucially, complexity theorists strongly conjecture $\\text{NP} \\not\\subseteq \\text{BQP}$: quantum speedups rely on **algebraic structure and interference**, not brute-force parallel search over exponential branches.",
                    ),
                    equations=[
                        r"P \subseteq BPP \subseteq BQP \subseteq PP \subseteq PSPACE",
                    ],
                    callout=BiText(
                        es="Separaciones conocidas: Raz y Tal (2019/2022) probaron con el problema Forrelation que existe un oráculo relativo donde BQP no está contenido en PH (la jerarquía polinomial clásica).",
                        en="Oracle separation milestone: Raz and Tal proved via Forrelation that there exists an oracle relative to which BQP lies outside PH (the classical Polynomial Hierarchy).",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Paso a Paso: Construyendo NOT y AND Reversibles con Toffoli",
                        en="3. Worked Example: Reversible NOT and AND via Toffoli",
                    ),
                    body=BiText(
                        es="Veamos cómo la compuerta reversible de 3 bits `CCX(a, b, c): (a, b, c) -> (a, b, c XOR (a AND b))` emula cualquier circuito clásico sin borrar información:\n1) Para calcular `a AND b` reversiblemente, fijamos el bit auxiliar `c = 0`: la salida en el 3er cable es `0 XOR (a AND b) = a AND b`, mientras `a` y `b` se conservan intactos.\n2) Para calcular `NOT(x)`, fijamos `a = 1, b = 1, c = x`: obtenemos `(1, 1, x XOR 1) = (1, 1, NOT x)`.\n3) Si aplicamos `CCX` dos veces seguidas, volvemos exactamente a la entrada original: $(c \\oplus ab) \\oplus ab = c$ ✓.",
                        en="See how 3-bit `CCX(a, b, c): (a, b, c) -> (a, b, c XOR (a AND b))` embeds classical logic reversibly:\n1) **AND**: set ancilla `c = 0`; the 3rd wire outputs `a AND b` while `a, b` remain intact.\n2) **NOT(x)**: fix `a = 1, b = 1, c = x`; the 3rd wire outputs `x XOR 1 = NOT(x)`.\n3) **Self-Inverse**: applying `CCX` twice yields $(c \\oplus ab) \\oplus ab = c$, recovering all inputs cleanly ✓.",
                    ),
                    equations=[
                        r"\text{CCX}|a, b, 0\rangle = |a, b, a \land b\rangle, \qquad \text{CCX}^2 = I",
                    ],
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="deutsch_jozsa",
                title=BiText(
                    es="Experimento: Oráculo Reversible de Deutsch–Jozsa",
                    en="Experiment: Reversible Deutsch–Jozsa Oracle",
                ),
                instructions=BiText(
                    es="Ejecuta el circuito Deutsch-Jozsa en Circuit Studio y usa la barra Paso a Paso para observar cómo la interferencia destructiva elimina |00⟩ en una sola consulta.",
                    en="Run the Deutsch–Jozsa preset in Circuit Studio and step through gate by gate to see destructive interference suppress |00⟩ in one oracle query.",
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
                        BiText(es="BQP contiene por completo a toda la clase NP-completa", en="BQP strictly contains the entire NP-complete class"),
                        BiText(es="BQP coincide exactamente con P en máquinas sin ruido", en="BQP equals P when restricted to noiseless circuits"),
                        BiText(es="P ⊆ BPP ⊆ BQP ⊆ PSPACE, pero NP y BQP se conjeturan incomparables", en="P ⊆ BPP ⊆ BQP ⊆ PSPACE, while NP and BQP are conjectured incomparable"),
                        BiText(es="BQP contiene por completo a toda la clase PSPACE", en="BQP strictly contains the entire PSPACE complexity class"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Sabemos con certeza P ⊆ BPP ⊆ BQP ⊆ PP ⊆ PSPACE, y se conjetura que ni NP ⊆ BQP ni BQP ⊆ NP.",
                        en="It is proven that P ⊆ BPP ⊆ BQP ⊆ PSPACE, while neither NP ⊆ BQP nor BQP ⊆ NP is believed to hold.",
                    ),
                ),
                QuizQuestion(
                    id="q2-reversible-toffoli",
                    prompt=BiText(
                        es="¿Por qué la compuerta NAND clásica no puede usarse directamente como compuerta cuántica unitaria?",
                        en="Why can a classical NAND gate not serve directly as a unitary quantum gate?",
                    ),
                    options=[
                        BiText(es="Porque NAND no es universal en circuitos booleanos clásicos", en="Because NAND is not universal for classical Boolean circuits"),
                        BiText(es="Porque mapea 2 entradas a 1 salida (no es biyectiva ni invertible)", en="Because it maps 2 inputs to 1 output (non-bijective and non-invertible)"),
                        BiText(es="Porque requiere fases complejas para distinguir sus dos salidas", en="Because it requires complex phases to separate its two output states"),
                        BiText(es="Porque viola el límite de Tsirelson en la desigualdad CHSH", en="Because it violates Tsirelson's bound in the CHSH inequality"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Toda matriz unitaria es cuadrada e invertible (mismo número de cables de entrada que de salida y mapeo uno-a-uno).",
                        en="Every unitary operator must be square and bijective (preserving input-output dimension reversibly).",
                    ),
                ),
                QuizQuestion(
                    id="q3-landauer",
                    prompt=BiText(
                        es="Según el Principio de Landauer, ¿qué operación física disipa inevitablemente al menos k_B T ln(2) de calor?",
                        en="According to Landauer's Principle, which physical operation inevitably dissipates at least k_B T ln(2) of heat?",
                    ),
                    options=[
                        BiText(es="Aplicar cualquier compuerta unitaria reversible sobre un qubit", en="Applying any reversible unitary gate to a single qubit"),
                        BiText(es="Rotar continuamente la fase relativa mediante una puerta Rz(θ)", en="Continuously rotating relative phase with an Rz(θ) gate"),
                        BiText(es="Preparar un estado puro |0⟩ partiendo de |0⟩ conocido", en="Applying an identity operation on a known |0⟩ state"),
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
                ),
                QuizQuestion(
                    id="q5-raz-tal",
                    prompt=BiText(
                        es="¿Qué separó el teorema de Raz y Tal mediante el problema de Forrelation?",
                        en="What separation did the Raz–Tal theorem establish via the Forrelation problem?",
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
            tags=["complexity", "bqp", "reversible-logic", "shot-noise"],
        ),
    ],
)
