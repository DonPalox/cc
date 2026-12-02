"""Specialization 2: Quantum Hardware & Experimental Physics."""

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

SPEC_HARDWARE_TRACK = Track(
    id="spec-hardware",
    category="specialization",
    phase_order=4,
    title=BiText(
        es="2 · Hardware y Física Experimental Cuántica",
        en="2 · Quantum Hardware & Experimental Physics",
    ),
    subtitle=BiText(
        es="DiVincenzo, Superconductores (Willow/Heron), Iones (QCCD), Átomos Neutros (QuEra), Fotónica, Espines y Topológicos",
        en="DiVincenzo criteria, Superconductors (Willow/Heron), Ions (QCCD), Neutral Atoms (QuEra), Photonics, Spins & Topological",
    ),
    description=BiText(
        es="Cómo se fabrican, controlan a nivel de microondas/láser y escalan físicamente todas las modalidades de hardware cuántico que compiten hoy, junto a sus implicaciones directas para compiladores.",
        en="How every competing physical qubit platform is engineered, controlled with microwaves/lasers, benchmarked against the DiVincenzo criteria, and mapped onto compiler abstractions.",
    ),
    badge="HARDWARE",
    color_token="amber",
    prerequisites=["core-programming"],
    lessons=[
        Lesson(
            id="hw-superconducting",
            track_id="spec-hardware",
            order=1,
            title=BiText(
                es="Criterios de DiVincenzo y Qubits Superconductores (Transmon, Fluxonium, Willow, Heron)",
                en="DiVincenzo Criteria & Superconducting Qubits (Transmon, Fluxonium, Willow, Heron)",
            ),
            summary=BiText(
                es="Los 5+2 criterios de DiVincenzo, uniones Josephson, anarmonicidad del oscilador, lectura dispersiva cQED, Google Willow / IBM Heron y puente hacia compiladores.",
                en="The 5+2 DiVincenzo criteria, Josephson junctions, anharmonic oscillators, dispersive cQED readout, Google Willow / IBM Heron, and compiler implications.",
            ),
            difficulty="intermediate",
            estimated_minutes=55,
            prerequisites=["qm-density-noise"],
            learning_objectives=[
                BiText(
                    es="Evaluar cualquier procesador usando los 5+2 criterios de DiVincenzo y la unión Josephson (inductancia no lineal) en transmons.",
                    en="Evaluate physical processors with the 5+2 DiVincenzo criteria and Josephson-junction anharmonicity in transmons.",
                ),
                BiText(
                    es="Derivar la anarmonicidad α ≈ -E_C del transmon, el corrimiento dispersivo χ en cQED y el presupuesto de dephasing puro T_φ.",
                    en="Derive transmon anharmonicity α ≈ -E_C, dispersive cQED readout shift χ, and pure-dephasing coherence budgets T_φ.",
                ),
                BiText(
                    es="Comparar el rol de Google Willow (Surface Code bajo umbral) e IBM Heron/Nighthawk (acopladores sintonizables) y traducir T2/topología al presupuesto del software.",
                    en="Compare Google Willow (below-threshold Surface Code) and IBM Heron/Nighthawk (tunable couplers), translating T2 and topology into software gate budgets.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Los 5+2 Criterios de DiVincenzo, la Unión Josephson y el Hamiltoniano del Transmon",
                        en="1. The 5+2 DiVincenzo Criteria, Josephson Tunneling & the Transmon Hamiltonian",
                    ),
                    body=BiText(
                        es=(
                            "Toda plataforma física candidata a procesador cuántico universal debe satisfacer los **5 criterios de cómputo de DiVincenzo** más **2 criterios de comunicación cuántica**:\n"
                            "1. **Sistema físico escalable con qubits bien caracterizados**: grados de libertad de dos niveles ($|0\\rangle, |1\\rangle$) con parámetros espectrales calibrables sin explosión exponencial de diafonía.\n"
                            "2. **Inicialización fiable en un estado fiduciario $|0\\cdots 0\\rangle$**: requiere pureza térmica o reinicio activo antes de cada ronda lógica y cada ciclo de corrección de errores.\n"
                            "3. **Tiempos de decoherencia $T_1, T_2$ muy superiores al tiempo de compuerta $t_{\\text{gate}}$**: razón $T_2 / t_{2Q} \\gtrsim 10^3 - 10^4$ para sostener circuitos profundos y ciclos completos de síndrome.\n"
                            "4. **Conjunto universal de compuertas**: rotaciones arbitrarias de 1 qubit más al menos una compuerta entrelazante de 2 qubits (`CZ`, `ECR` o `RXX`).\n"
                            "5. **Medición individual de alta eficiencia y QND** (*quantum non-demolition*) que resuelva cada qubit sin destruir la coherencia de sus vecinos.\n"
                            "6. **Interconversión coherente estacionario-volador** (microondas o espín a fotón óptico de telecomunicación) y 7. **Transmisión fiel entre nodos distantes** para arquitectura modular.\n\n"
                            "En **circuitos superconductores**, un resonador lineal $LC$ de aluminio o niobio tiene espectro armónico equiespaciado $E_m = \\hbar\\omega(m + 1/2)$ con $\\omega = 1/\\sqrt{LC}$: cualquier pulso resonante a $\\omega$ bombearía en escalera $|0\\rangle \\to |1\\rangle \\to |2\\rangle \\to \\cdots$, haciendo imposible aislar un qubit. Al sustituir la inductancia lineal por una **unión Josephson** (dos superconductores separados por una barrera aislante de $\\sim 1\\text{ nm}$ de $\\text{AlO}_x$), el efecto túnel no disipativo de pares de Cooper obedece las relaciones de Josephson $I = I_c \\sin\\varphi$ y $V = \\frac{\\Phi_0}{2\\pi}\\dot{\\varphi}$, donde $\\Phi_0 = h/(2e) \\approx 2.068 \\times 10^{-15}\\text{ Wb}$ es el cuanto de flujo magnético. Esto produce una inductancia cinética no lineal $L_J(\\varphi) = \\Phi_0 / (2\\pi I_c \\cos\\varphi)$ y un potencial cosenoidal $-E_J\\cos\\varphi$ con energía Josephson $E_J = \\Phi_0 I_c / (2\\pi)$.\n\n"
                            "El Hamiltoniano de la **caja de pares de Cooper** acoplada a una capacitancia total $C_\\Sigma$ es $H = 4 E_C (n - n_g)^2 - E_J \\cos\\varphi$, donde $E_C = e^2/(2C_\\Sigma)$ es la energía de carga y $n_g$ el desplazamiento por cargas parásitas en el sustrato. En el diseño **transmon**, una gran capacitancia de derivación (*shunt*) coloca el circuito en el régimen $E_J / E_C \\sim 50 - 100$. Esta elección resuelve una disyuntiva crítica: la dispersión espectral frente a ruido de carga $1/f$ cae **exponencialmente** como $\\epsilon_m \\propto \\exp(-\\sqrt{8 E_J / E_C})$, mientras la anarmonicidad relativa $\\alpha = \\omega_{12} - \\omega_{01} \\approx -E_C/\\hbar$ disminuye solo algebraicamente, dejando frecuencias típicas $\\omega_{01}/(2\\pi) \\approx 4.5 - 5.5\\text{ GHz}$ y $\\alpha/(2\\pi) \\approx -200$ a $-320\\text{ MHz}$.\n\n"
                            "¿Por qué se enfría el chip hasta la placa de mezcla de un **criostato de dilución** a $T \\approx 10 - 15\\text{ mK}$? A $\\omega_{01}/(2\\pi) = 5\\text{ GHz}$, la escala térmica equivalente vale $\\hbar\\omega_{01}/k_B \\approx 0.24\\text{ K}$. Con nitrógeno líquido ($77\\text{ K}$), $k_B T / (\\hbar\\omega_{01}) > 300$ satura los niveles $|0\\rangle$ y $|1\\rangle$ en una mezcla casi $50/50$ y rompe además la brecha superconductora del aluminio ($T_c \\approx 1.2\\text{ K}$). En contraste, a $15\\text{ mK}$ el factor de Boltzmann $p_1 \\approx \\exp(-\\hbar\\omega_{01}/k_B T) \\approx 10^{-7}$ garantiza inicialización pasiva ultra-limpia, que hoy se acelera mediante protocolos activos de *reset* condicional por microondas en $< 300\\text{ ns}$."
                        ),
                        en=(
                            "Every physical platform competing to build a universal fault-tolerant quantum processor must satisfy **DiVincenzo's 5 computational criteria** alongside **2 quantum networking criteria**:\n"
                            "1. **Scalable physical system with well-characterized qubits**: isolable two-level manifolds ($|0\\rangle, |1\\rangle$) whose transition frequencies and couplings remain calibratable without exponential crosstalk.\n"
                            "2. **Reliable initialization to a fiducial state $|0\\cdots 0\\rangle$**: requires high thermal purity or active ground-state reset before computation and between every error-correction cycle.\n"
                            "3. **Decoherence times $T_1, T_2$ far exceeding gate duration $t_{\\text{gate}}$**: achieving ratios $T_2 / t_{2Q} \\gtrsim 10^3 - 10^4$ to sustain deep circuits and full syndrome extraction.\n"
                            "4. **Universal gate set**: arbitrary single-qubit rotations combined with at least one entangling two-qubit gate (`CZ`, `ECR`, or `RXX`).\n"
                            "5. **Qubit-specific, high-efficiency QND readout** (*quantum non-demolition*) that distinguishes $|0\\rangle$ from $|1\\rangle$ without destroying neighboring registers' coherence.\n"
                            "6. **Coherent stationary-to-flying interconversion** (microwave or spin to telecom optical photon) and 7. **faithful transmission across distant nodes** for modular multi-fridge architectures.\n\n"
                            "In **superconducting circuits**, a linear aluminum or niobium $LC$ resonator forms an equally spaced harmonic ladder $E_m = \\hbar\\omega(m + 1/2)$ with $\\omega = 1/\\sqrt{LC}$. Any resonant pulse at $\\omega$ climbs $|0\\rangle \\to |1\\rangle \\to |2\\rangle \\to \\cdots$ indiscriminately, making two-level qubit isolation impossible. Replacing the linear inductor with a **Josephson junction** (two superconducting electrodes separated by an $\\sim 1\\text{ nm}$ $\\text{AlO}_x$ insulating barrier) introduces lossless Cooper-pair tunneling governed by $I = I_c \\sin\\varphi$ and $V = \\frac{\\Phi_0}{2\\pi}\\dot{\\varphi}$, with magnetic flux quantum $\\Phi_0 = h/(2e) \\approx 2.068 \\times 10^{-15}\\text{ Wb}$. The resulting nonlinear kinetic Josephson inductance $L_J(\\varphi) = \\Phi_0 / (2\\pi I_c \\cos\\varphi)$ creates a cosine potential $-E_J\\cos\\varphi$ with Josephson energy $E_J = \\Phi_0 I_c / (2\\pi)$.\n\n"
                            "Together with total shunting capacitance $C_\\Sigma$ and charging energy $E_C = e^2/(2C_\\Sigma)$, the **Cooper-pair box** obeys $H = 4 E_C (n - n_g)^2 - E_J \\cos\\varphi$, where $n_g$ captures random offset charges in the dielectric substrate. The **transmon** engineers a large shunting capacitor so that $E_J / E_C \\sim 50 - 100$. This design resolves a critical trade-off: sensitivity of transition frequencies to $1/f$ offset-charge fluctuations decays **exponentially** as $\\epsilon_m \\propto \\exp(-\\sqrt{8 E_J / E_C})$, whereas relative anharmonicity $\\alpha = \\omega_{12} - \\omega_{01} \\approx -E_C/\\hbar$ shrinks only algebraically, yielding typical frequencies $\\omega_{01}/(2\\pi) \\approx 4.5 - 5.5\\text{ GHz}$ and $\\alpha/(2\\pi) \\approx -200$ to $-320\\text{ MHz}$.\n\n"
                            "Why must chips sit on the mixing chamber plate of a **dilution refrigerator** at $T \\approx 10 - 15\\text{ mK}$? For a $5\\text{ GHz}$ qubit, the equivalent thermal scale is $\\hbar\\omega_{01}/k_B \\approx 0.24\\text{ K}$. At liquid nitrogen ($77\\text{ K}$), $k_B T / (\\hbar\\omega_{01}) > 300$ thermally scrambles $|0\\rangle$ and $|1\\rangle$ toward a $50/50$ mixture while exceeding the superconducting critical gap of aluminum ($T_c \\approx 1.2\\text{ K}$). By contrast, cooling to $15\\text{ mK}$ suppresses the Boltzmann excited population $p_1 \\approx \\exp(-\\hbar\\omega_{01}/k_B T) \\approx 10^{-7}$, giving ultra-clean passive initialization further accelerated by sub-$300\\text{ ns}$ active conditional microwave reset protocols."
                        ),
                    ),
                    equations=[
                        r"H = 4 E_C (n - n_g)^2 - E_J \cos\varphi, \qquad \varphi_{\text{zpf}} = \left(\frac{2 E_C}{E_J}\right)^{1/4} \ll 1, \qquad E_J / E_C \sim 50\text{--}100",
                        r"\hbar\omega_{01} \approx \sqrt{8 E_J E_C} - E_C, \qquad \hbar\alpha = \hbar(\omega_{12} - \omega_{01}) \approx -E_C",
                    ],
                    callout=BiText(
                        es="Estado del arte 2025-2026: IBM migró de acoplamiento fijo (crosstalk ZZ alto) a acopladores sintonizables en Heron/Nighthawk; Google demostró con Willow (105 qubits) supresión exponencial Λ≈2.14 de error lógico al escalar d=3 → 5 → 7.",
                        en="2025-2026 frontier: IBM transitioned from fixed cross-resonance to tunable couplers in Heron/Nighthawk; Google's 105-qubit Willow demonstrated Λ≈2.14 exponential logical error suppression across d=3 → 5 → 7.",
                    ),
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Expansión de Duffing del Potencial Josephson y Anarmonicidad α ≈ -E_C",
                            en="Formal Derivation · Duffing Expansion of the Josephson Potential & Anharmonicity α ≈ -E_C",
                        ),
                        summary=BiText(
                            es="Partiendo del Hamiltoniano de caja de pares de Cooper en el régimen transmon (E_J/E_C ≫ 1), derivamos la frecuencia fundamental ω_01 y la anarmonicidad negativa α ≈ -E_C.",
                            en="Starting from the Cooper-pair box Hamiltonian in the transmon limit (E_J/E_C ≫ 1), derive the qubit transition ω_01 and negative anharmonicity α ≈ -E_C.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Cuantización canónica y fluctuaciones de punto cero", en="Step 1 · Canonical quantization & zero-point phase fluctuations"),
                                explanation=BiText(
                                    es="Con [φ, n] = i y E_J/E_C ≫ 1, el estado base permanece confinado cerca de φ ≈ 0 (donde la dependencia en n_g es exponencialmente suprimida), expandiendo -cos φ ≈ -1 + φ²/2 - φ⁴/24.",
                                    en="With [φ, n] = i and E_J/E_C ≫ 1, low-energy eigenstates localize near φ ≈ 0 (exponentially suppressing n_g dependence), justifying -cos φ ≈ -1 + φ²/2 - φ⁴/24.",
                                ),
                                equation=r"H \approx 4 E_C n^2 + \frac{1}{2} E_J \varphi^2 - \frac{1}{24} E_J \varphi^4",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Diagonalización de la parte armónica (frecuencia de plasma)", en="Step 2 · Diagonalizing the quadratic harmonic part (plasma frequency)"),
                                explanation=BiText(
                                    es="Introduciendo operadores bosónicos a, a† con φ = φ_zpf(a + a†) y n = -i n_zpf(a - a†), donde φ_zpf = (2 E_C / E_J)^{1/4}, igualamos los coeficientes cuadráticos obteniendo ℏω_p = √(8 E_J E_C).",
                                    en="Defining ladder operators via φ = φ_zpf(a + a†) and n = -i n_zpf(a - a†) with φ_zpf = (2 E_C / E_J)^{1/4}, matching quadratic coefficients gives the plasma energy ℏω_p = √(8 E_J E_C).",
                                ),
                                equation=r"H_0 = \sqrt{8 E_J E_C}\left(a^\dagger a + \frac{1}{2}\right), \qquad H_{\text{quart}} = -\frac{E_C}{12}(a + a^\dagger)^4",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Teoría de perturbaciones de primer orden sobre (a + a†)⁴", en="Step 3 · First-order perturbation of the quartic (a + a†)⁴ Kerr term"),
                                explanation=BiText(
                                    es="Solo los términos que conservan el número de excitaciones contribuyen en primer orden ⟨m|(a + a†)⁴|m⟩ = 6m² + 6m + 3 (aproximación de onda rotante / Kerr anharmónico).",
                                    en="Only excitation-number-conserving terms contribute at first order: ⟨m|(a + a†)⁴|m⟩ = 6m² + 6m + 3 (rotating-wave Kerr correction).",
                                ),
                                equation=r"E_m \approx \sqrt{8 E_J E_C}\left(m + \frac{1}{2}\right) - \frac{E_C}{12}\left(6m^2 + 6m + 3\right)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Brechas E_01, E_12 y anarmonicidad α = -E_C/ℏ", en="Step 4 · Level spacings E_01, E_12 & transmon anharmonicity α = -E_C/ℏ"),
                                explanation=BiText(
                                    es="Evaluando diferencias consecutivas ΔE_m = E_{m+1} - E_m obtenemos ℏω_01 = √(8E_J E_C) - E_C y ℏω_12 = √(8E_J E_C) - 2E_C, separando las transiciones por exactamente -E_C.",
                                    en="Taking consecutive differences ΔE_m = E_{m+1} - E_m yields ℏω_01 = √(8E_J E_C) - E_C and ℏω_12 = √(8E_J E_C) - 2E_C, separating the two transitions by exactly -E_C.",
                                ),
                                equation=r"\hbar\omega_{01} = \sqrt{8 E_J E_C} - E_C, \qquad \hbar\alpha = \hbar(\omega_{12} - \omega_{01}) = -E_C",
                            ),
                        ],
                        takeaway=BiText(
                            es="La anarmonicidad negativa α ≈ -E_C (~-200 a -320 MHz) fija el ancho espectral mínimo de los pulsos de control y define directamente el corrimiento dispersivo χ de lectura en cQED.",
                            en="The negative anharmonicity α ≈ -E_C (~-200 to -320 MHz) sets the minimum microwave pulse duration before leakage and directly governs the cQED dispersive readout shift χ.",
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-sc-temp",
                        prompt=BiText(
                            es="Comprueba antes de seguir: un qubit transmon opera a ω₀₁/2π ≈ 5 GHz (h·f / k_B ≈ 0.24 K). ¿Por qué debe enfriarse hasta ~15 mK (0.015 K) y no basta con nitrógeno líquido a 77 K?",
                            en="Quick Check: a superconducting transmon runs at ~5 GHz (hf/k_B ≈ 0.24 K). Why must it cool to ~15 mK rather than 77 K liquid nitrogen?",
                        ),
                        options=[
                            BiText(
                                es="Porque los cables coaxiales superconductores de niobio pierden rigidez mecánica por debajo de 77 K",
                                en="Because niobium superconducting coaxial lines fracture mechanically below 77 K liquid nitrogen",
                            ),
                            BiText(
                                es="A 77 K k_B T supera 300× la brecha mezclando |0⟩/|1⟩; a 15 mK cae a ~10⁻⁷",
                                en="At 77 K k_B T > 300× hf saturates |0⟩/|1⟩; at 15 mK thermal noise is ~10⁻⁷",
                            ),
                            BiText(
                                es="Para acelerar los pares de Cooper dentro de la barrera Josephson por encima de la velocidad de la luz",
                                en="To accelerate Cooper pairs inside the tunnel junction barrier faster than the speed of light",
                            ),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="Por la estadística de Boltzmann exp(-ℏω/k_BT), necesitas k_B T ≪ ℏω₀₁ para inicializar el qubit en |0⟩ con alta pureza térmica, además de mantener al aluminio por debajo de su temperatura crítica superconductora.",
                            en="By Boltzmann factor exp(-ℏω/k_BT), k_B T ≪ ℏω₀₁ is required for clean thermal initialization in |0⟩, while keeping aluminum far below its superconducting Tc.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Lectura Dispersiva cQED, Acopladores Sintonizables, Fluxonium y Puente de Compilación",
                        en="2. Dispersive cQED Readout, Tunable Couplers, Fluxonium & the Compiler Bridge",
                    ),
                    body=BiText(
                        es=(
                            "Medir un qubit superconductor sin absorber su excitación exige **electrodinámica cuántica de circuitos (cQED)**. Cada qubit se acopla capacitivamente con tasa $g$ a un resonador coplanar de microondas de frecuencia $\\omega_r$ y ancho de línea $\\kappa$, operando en el **régimen dispersivo** donde la desintonía $|\\Delta| = |\\omega_{01} - \\omega_r| \\gg g$. Aplicando la transformación unitaria de Schrieffer-Wolff hasta segundo orden sobre el Hamiltoniano generalizado de Jaynes-Cummings de tres niveles ($|0\\rangle, |1\\rangle, |2\\rangle$), el acoplamiento directo se convierte en una interacción longitudinal $Z\\,a^\\dagger a$:\n\n"
                            "$$H_{\\text{disp}} \\approx \\hbar\\left(\\omega_r + \\chi Z\\right)a^\\dagger a + \\frac{1}{2}\\hbar\\tilde{\\omega}_{01} Z, \\qquad \\chi \\approx -\\frac{g^2 \\alpha}{\\Delta(\\Delta + \\alpha)}$$\n\n"
                            "Como el operador $Z$ conmuta con $H_{\\text{disp}}$, enviar un tono sonda al resonador permite inferir el estado del qubit midiendo el corrimiento de fase $\\Delta\\phi = 2\\arctan(2\\chi/\\kappa)$ de la señal reflejada o transmitida (**lectura QND**). Sin embargo, el número de fotones de lectura $n$ debe mantenerse debajo del **número crítico** $n_{\\text{crit}} = \\Delta^2 / (4 g^2)$ para evitar transiciones inducidas por medición hacia $|2\\rangle$ o estados superiores. Además, el acoplamiento residual al resonador abre un canal de emisión espontánea hacia la línea de salida (**decaimiento de Purcell**) con tasa $\\gamma_\\kappa \\approx (g/\\Delta)^2 \\kappa$; los procesadores modernos intercalan **filtros pasa-banda de Purcell** para suprimir $\\gamma_\\kappa$ en dos órdenes de magnitud manteniendo una integración rápida de $300 - 600\\text{ ns}$.\n\n"
                            "Para escalar compuertas de 2 qubits sin *crosstalk* estático, los procesadores recientes (IBM Heron, Google Willow) reemplazan los enlaces fijos por **acopladores sintonizables** basados en SQUID: un tercer circuito intermedio cuyo flujo magnético externo ajusta la interferencia entre el acoplamiento capacitivo directo $g_{12}$ y el mediado por el acoplador, dando $g_{\\text{eff}}(\\Phi) = g_{12} - g_{1c} g_{2c} / \\Delta_c(\\Phi)$. En el punto de reposo (*idle*), $g_{\\text{eff}} \\to 0$ apaga casi por completo el desplazamiento residual $\\zeta_{ZZ}$ sobre qubits vecinos; durante la compuerta, un pulso de flujo diabatico o paramétrico activa una interacción $CZ$ en $32 - 68\\text{ ns}$ (frente a $\\sim 300\\text{ ns}$ de la compuerta *cross-resonance* `ECR` de chips con acoplamiento fijo).\n\n"
                            "En paralelo, la arquitectura **Fluxonium** añade una cadena superinductora de decenas de uniones Josephson ($E_L \\ll E_C, E_J$), gobernada por $H = 4E_C n^2 + \\frac{1}{2}E_L(\\varphi - \\varphi_{\\text{ext}})^2 - E_J\\cos\\varphi$. Al polarizar el bucle en el punto dulce de medio cuanto de flujo ($\\Phi_{\\text{ext}} = \\Phi_0/2$), la frecuencia $\\omega_{01}/(2\\pi) \\approx 0.2 - 1.0\\text{ GHz}$ queda protegida en primer orden contra ruido de flujo y la regla de Fermi reduce dramáticamente la relajación dieléctrica, alcanzando $T_1, T_2 > 1\\text{ ms}$ con anarmonicidades positivas superiores a $1 - 3\\text{ GHz}$.\n\n"
                            "**Puente para Software Engineers: ¿Por qué la física del chip dicta la compilación en Qiskit?**\n"
                            "1. **ISA nativa (`cz` vs `ecr` vs `rzz`)**: tu circuito lógico invoca `qc.cx(0, 1)`, pero un procesador con acopladores sintonizables como `heron_heavy_hex_12q` ejecuta `basis_gates = ['rz', 'sx', 'x', 'cz']` (donde `rz` es virtual por desplazamiento de fase en el oscilador local con error cero y duración $0\\text{ ns}$). Transpilar explícitamente al conjunto nativo fusiona Hadamards adyacentes y reduce la profundidad de pulsos.\n"
                            "2. **Topología planar (Heavy-Hex vs. Rejilla 2D)**: en Heavy-Hex (grado máximo 3) se minimizan colisiones de frecuencia y diafonía ZZ, a costa de exigir más compuertas `SWAP` ($3\\,\\text{CZ}$ cada una) en el enrutador SABRE que una rejilla cuadrada 2D de grado 4 como Willow/Sycamore.\n"
                            "3. **Latencia de control clásico (`if_test` / QEC)**: las mediciones intermedias más la latencia del decodificador FPGA ($\\sim 300 - 600\\text{ ns}$) consumen directamente parte de $T_2$, obligando a insertar secuencias de *dynamical decoupling* (`XY4`) en qubits ociosos."
                        ),
                        en=(
                            "Measuring a superconducting qubit without destroying its excitation requires **circuit quantum electrodynamics (cQED)**. Each qubit couples capacitively at rate $g$ to a coplanar microwave resonator of frequency $\\omega_r$ and linewidth $\\kappa$, operating in the **dispersive regime** $|\\Delta| = |\\omega_{01} - \\omega_r| \\gg g$. Applying a second-order Schrieffer-Wolff transformation to the three-level Jaynes-Cummings Hamiltonian ($|0\\rangle, |1\\rangle, |2\\rangle$) converts transverse photon exchange into a longitudinal dispersive interaction:\n\n"
                            "$$H_{\\text{disp}} \\approx \\hbar\\left(\\omega_r + \\chi Z\\right)a^\\dagger a + \\frac{1}{2}\\hbar\\tilde{\\omega}_{01} Z, \\qquad \\chi \\approx -\\frac{g^2 \\alpha}{\\Delta(\\Delta + \\alpha)}$$\n\n"
                            "Because $Z$ commutes with $H_{\\text{disp}}$, probing the resonator with a microwave pulse extracts $|0\\rangle$ versus $|1\\rangle$ from the reflected or transmitted phase shift $\\Delta\\phi = 2\\arctan(2\\chi/\\kappa)$ (**QND readout**). However, the probe photon occupancy $n$ must remain strictly below the **critical photon number** $n_{\\text{crit}} = \\Delta^2/(4g^2)$ to prevent measurement-induced state transitions (MIST) into $|2\\rangle$ or higher non-computational levels. Moreover, residual resonator hybridization opens a spontaneous emission channel into the output feedline (**Purcell decay**) at rate $\\gamma_\\kappa \\approx (g/\\Delta)^2 \\kappa$; modern processors insert **Purcell bandpass filters** to suppress $\\gamma_\\kappa$ by orders of magnitude while supporting fast $300 - 600\\text{ ns}$ readout integration.\n\n"
                            "To scale two-qubit gates without static crosstalk, contemporary processors (IBM Heron, Google Willow) replace fixed capacitive couplings with **tunable SQUID couplers**. Destructive interference between direct capacitive coupling $g_{12}$ and coupler-mediated exchange yields $g_{\\text{eff}}(\\Phi) = g_{12} - g_{1c}g_{2c}/\\Delta_c(\\Phi)$. At the idle flux bias, $g_{\\text{eff}} \\to 0$ cancels parasitic residual $\\zeta_{ZZ}$ frequency shifts on neighboring spectator qubits; pulsing the coupler flux with a diabatic or parametric waveform activates a fast `CZ` gate in $32 - 68\\text{ ns}$ (compared to $\\sim 300\\text{ ns}$ fixed-coupling cross-resonance `ECR` gates).\n\n"
                            "Complementing the transmon, **Fluxonium** shunts the small Josephson junction with a high-inductance superinductor chain of dozens of junctions ($E_L \\ll E_C, E_J$) governed by $H = 4E_C n^2 + \\frac{1}{2}E_L(\\varphi - \\varphi_{\\text{ext}})^2 - E_J\\cos\\varphi$. Biased at the half-flux-quantum sweet spot $\\Phi_{\\text{ext}} = \\Phi_0/2$, its $\\omega_{01}/(2\\pi) \\approx 0.2 - 1.0\\text{ GHz}$ transition gains first-order flux-noise immunity and suppressed dielectric relaxation matrix elements by Fermi's golden rule, routinely surpassing $T_1, T_2 > 1\\text{ ms}$ with positive anharmonicities above $1 - 3\\text{ GHz}$.\n\n"
                            "**Software-Engineer Bridge: Why does chip physics dictate Qiskit compilation?**\n"
                            "1. **Native ISA (`cz` vs `ecr` vs `rzz`)**: user circuits invoke `qc.cx(0, 1)`, whereas tunable-coupler devices such as `heron_heavy_hex_12q` expose `basis_gates = ['rz', 'sx', 'x', 'cz']` (where `rz` executes as a zero-duration, zero-error virtual frame update in the local oscillator). Lowering directly to native gates merges adjacent Hadamards and shrinks pulse depth.\n"
                            "2. **Planar Topology (Heavy-Hex vs. 2D Grid)**: Heavy-Hex (max vertex degree 3) suppresses frequency collisions and parasitic ZZ crosstalk at the price of heavier SABRE `SWAP` routing overhead ($3\\,\\text{CZ}$ gates per SWAP) than a degree-4 planar grid such as Willow or Sycamore.\n"
                            "3. **Classical Control Latency (`if_test` / QEC)**: mid-circuit measurement plus real-time FPGA syndrome decoding latency ($\\sim 300 - 600\\text{ ns}$) directly consumes $T_2$ coherence budget, requiring `XY4` dynamical decoupling sequences on idling spectator qubits."
                        ),
                    ),
                    equations=[
                        r"H_{\text{disp}} \approx \hbar\left(\omega_r + \chi Z\right)a^\dagger a + \frac{1}{2}\hbar\tilde{\omega}_{01}Z, \qquad \chi \approx -\frac{g^2 \alpha}{\Delta(\Delta + \alpha)}, \qquad n_{\text{crit}} = \frac{\Delta^2}{4 g^2}",
                        r"g_{\text{eff}}(\Phi) = g_{12} - \frac{g_{1c} g_{2c}}{\Delta_c(\Phi)}, \qquad \gamma_{\text{Purcell}} \approx \left(\frac{g}{\Delta}\right)^2 \kappa",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="3. Presupuestos de Coherencia T₁/T₂/T_φ y Simulación Heterogénea con quanta_hw",
                        en="3. T₁/T₂/T_φ Coherence Budgets & Heterogeneous QPU Simulation via quanta_hw",
                    ),
                    body=BiText(
                        es=(
                            "La calidad operativa de un chip superconductor se resume combinando sus tasas de disipación longitudinal ($T_1$, relajación de energía $|1\\rangle \\to |0\\rangle$ con emisión de fotones o fonones al entorno) y de pérdida de fase transversal ($T_2$, decaimiento de coherencias fuera de la diagonal $\\rho_{01}(t) \\propto e^{-t/T_2}$). A partir de la ecuación maestra de Lindblad con tasas de relajación $\\Gamma_1 = 1/T_1$ y de *dephasing* puro $\\Gamma_\\varphi = 1/T_\\varphi$ (causado por ruido $1/f$ de flujo magnético, fotones térmicos residuales en el resonador o fluctuaciones de carga), se cumple la identidad fundamental:\n\n"
                            "$$\\frac{1}{T_2} = \\frac{1}{2 T_1} + \\frac{1}{T_\\varphi} \\implies T_2 \\le 2 T_1$$\n\n"
                            "En el límite ideal libre de ruido de fase ($T_\\varphi \\to \\infty$), la coherencia transversal alcanza su cota física $T_2 = 2 T_1$. En hardware real, debemos distinguir entre el tiempo de **Ramsey** $T_2^*$ (sensible a deriva lenta de baja frecuencia) y el tiempo de **eco de Hahn** $T_{2\\text{E}}$ (que refocaliza derivas cuasi-estáticas mediante pulsos $\\pi$ intermedios). Para una compuerta de duración $t_g$, el piso inevitable de infidelidad por decoherencia durante el pulso escala aproximadamente como $\\epsilon_{\\text{coh}} \\approx \\frac{t_g}{3}\\left(\\frac{1}{T_1} + \\frac{1}{T_\\varphi}\\right)$ en un qubit, o el doble para dos qubits activos durante una puerta `CZ`.\n\n"
                            "Evaluemos cuantitativamente esta relación sobre un procesador superconductor representativo de 2025-2026 con $t_{1Q} = 30\\text{ ns}$, $t_{2Q} = 80\\text{ ns}$, $t_{\\text{meas}} = 800\\text{ ns}$, $T_1 = 250\\,\\mu\\text{s}$ y $T_2 = 180\\,\\mu\\text{s}$. El cociente bruto de ciclos dentro de una vida coherente es $T_2 / t_{2Q} = 180\\,000\\text{ ns} / 80\\text{ ns} = 2\\,250$ puertas secuenciales de 2 qubits. Sin embargo, al incluir errores de control, *crosstalk* residual, defectos locales y fuga a $|2\\rangle$, si el error promedio por puerta de 2 qubits vale $p_{2Q} = 0.002$ ($99.8\\%$), la probabilidad aproximada de que un circuito sin corrección de errores sobreviva $D = 300$ capas cae como $(1 - 0.002)^{300} \\exp(-300 \\times 0.08 / 180) \\approx 0.48$. Esto demuestra por qué **la fidelidad por puerta** (y no solamente $T_2/t_{2Q}$) gobierna los algoritmos NISQ y el umbral de QEC.\n\n"
                            "El módulo interno `quanta_hw` modela exactamente esta heterogeneidad por qubit y por arista combinando errores de relajación térmica (`thermal_relaxation_error`), ruido despolarizante calibrado por arista (`depolarizing_error`) y error asimétrico de lectura (`ReadoutError`). En el ejemplo resuelto comparamos un estado GHZ de 4 qubits transpilado sobre `heron_heavy_hex_12q` ($\\bar{T}_2 \\approx 143\\,\\mu\\text{s}$, $t_{2Q}=68\\text{ ns}$, conectividad Heavy-Hex de 12 qubits) frente a `sycamore_grid_9q` ($\\bar{T}_2 \\approx 57\\,\\mu\\text{s}$, $t_{2Q}=32\\text{ ns}$, rejilla 2D $3\\times 3$)."
                        ),
                        en=(
                            "Operational performance on a superconducting processor combines longitudinal energy relaxation ($T_1$, irreversible $|1\\rangle \\to |0\\rangle$ decay emitting photons or substrate phonons into the environment) with transverse coherence decay ($T_2$, damping off-diagonal density-matrix coherence $\\rho_{01}(t) \\propto e^{-t/T_2}$). From the Markovian Lindblad master equation with energy relaxation rate $\\Gamma_1 = 1/T_1$ and pure dephasing rate $\\Gamma_\\varphi = 1/T_\\varphi$ (driven by $1/f$ magnetic flux noise, residual thermal resonator photons, and substrate charge fluctuators), both timescales satisfy the fundamental coherence identity:\n\n"
                            "$$\\frac{1}{T_2} = \\frac{1}{2 T_1} + \\frac{1}{T_\\varphi} \\implies T_2 \\le 2 T_1$$\n\n"
                            "In an ideal dephasing-free device ($T_\\varphi \\to \\infty$), transverse coherence reaches the physical ceiling $T_2 = 2 T_1$. Experimentally, engineers distinguish free-induction **Ramsey** decay $T_2^*$ (sensitive to slow quasi-static frequency drift) from **Hahn-echo** coherence $T_{2\\text{E}}$ (which refocuses low-frequency noise via intermediate $\\pi$ pulses). Over a single-qubit gate of duration $t_g$, the unavoidable incoherent error floor scales approximately as $\\epsilon_{\\text{coh}} \\approx \\frac{t_g}{3}\\left(\\frac{1}{T_1} + \\frac{1}{T_\\varphi}\\right)$ per active qubit, and roughly doubles across a two-qubit `CZ` interaction.\n\n"
                            "Let us evaluate this budget quantitatively on a representative 2025-2026 superconducting device with $t_{1Q} = 30\\text{ ns}$, $t_{2Q} = 80\\text{ ns}$, $t_{\\text{meas}} = 800\\text{ ns}$, $T_1 = 250\\,\\mu\\text{s}$, and $T_2 = 180\\,\\mu\\text{s}$. The raw cycle capacity within one coherence lifetime equals $T_2 / t_{2Q} = 180\\,000\\text{ ns} / 80\\text{ ns} = 2\\,250$ sequential 2Q gates. Yet when control imperfections, residual crosstalk, local defects, and leakage combine into an average 2Q gate error $p_{2Q} = 0.002$ ($99.8\\%$ fidelity), the unmitigated survival probability after $D = 300$ circuit layers drops as $(1 - 0.002)^{300} \\exp(-300 \\times 0.08 / 180) \\approx 0.48$, proving why **two-qubit gate fidelity** (not $T_2 / t_{2Q}$ alone) governs NISQ depth and error-correction thresholds.\n\n"
                            "The platform's `quanta_hw` engine models this device-level heterogeneity per qubit and per coupler edge by composing Qiskit Aer `thermal_relaxation_error`, edge-calibrated `depolarizing_error`, and asymmetric `ReadoutError`. In the worked example below, we transpile and simulate a 4-qubit GHZ circuit across `heron_heavy_hex_12q` (higher average $\\bar{T}_2 \\approx 143\\,\\mu\\text{s}$, $t_{2Q} = 68\\text{ ns}$, sparse 12-qubit Heavy-Hex graph) versus `sycamore_grid_9q` (shorter $\\bar{T}_2 \\approx 57\\,\\mu\\text{s}$, faster $t_{2Q} = 32\\text{ ns}$, dense $3\\times 3$ planar grid)."
                        ),
                    ),
                    equations=[
                        r"\frac{1}{T_2} = \frac{1}{2 T_1} + \frac{1}{T_\varphi}, \qquad T_\varphi = \frac{2 T_1 T_2}{2 T_1 - T_2}, \qquad \frac{T_2}{t_{2Q}} = \frac{180\,\mu\text{s}}{0.08\,\mu\text{s}} = 2\,250",
                    ],
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Compilación GHZ-4 y Fidelidad Ruidosa: IBM Heron Heavy-Hex vs. Willow/Sycamore Grid (quanta_hw)",
                            en="Worked Example · GHZ-4 Compilation & Noisy Survival: IBM Heron Heavy-Hex vs. Willow/Sycamore Grid (quanta_hw)",
                        ),
                        problem=BiText(
                            es="Transpila un circuito GHZ de 4 qubits a puertas nativas ['rz', 'sx', 'x', 'cz'] sobre las topologías heterogéneas `heron_heavy_hex_12q` y `sycamore_grid_9q` de `quanta_hw`, calcula su presupuesto T₂/t₂Q y mide la fidelidad experimental (P(0000)+P(1111)) en AerSimulator.",
                            en="Transpile a 4-qubit GHZ circuit into native ['rz', 'sx', 'x', 'cz'] gates onto `quanta_hw`'s heterogeneous `heron_heavy_hex_12q` and `sycamore_grid_9q` profiles, evaluate T₂/t₂Q budgets, and simulate noisy GHZ survival P(0000)+P(1111) in AerSimulator.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Perfilado de coherencia media y presupuesto T₂ / t₂Q", en="Step 1 · Average coherence profiling & T₂ / t₂Q cycle budget"),
                                explanation=BiText(
                                    es="Calculamos la media de `t2_us` dividida por `gate_time_2q_ns`: `heron_heavy_hex_12q` promedia ~143 μs / 68 ns ≈ 2100 operaciones 2Q, mientras `sycamore_grid_9q` promedia ~57 μs / 32 ns ≈ 1788 operaciones.",
                                    en="Compute mean `t2_us` divided by `gate_time_2q_ns`: `heron_heavy_hex_12q` averages ~143 μs / 68 ns ≈ 2100 2Q ops, while `sycamore_grid_9q` averages ~57 μs / 32 ns ≈ 1788 ops.",
                                ),
                                equation=r"\text{Budget}_{\text{Heron}} \approx \frac{142.8\,\mu\text{s}}{68\,\text{ns}} \approx 2100, \qquad \text{Budget}_{\text{Sycamore}} \approx \frac{57.2\,\mu\text{s}}{32\,\text{ns}} \approx 1788",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Transpilación SABRE al conjunto nativo ['rz','sx','x','cz']", en="Step 2 · SABRE transpilation onto native ['rz','sx','x','cz'] ISA"),
                                explanation=BiText(
                                    es="Con `optimization_level=3`, el compilador mapea la cadena lineal 0-1-2-3 sin SWAPs adicionales sobre un camino conexo en ambas topologías, produciendo exactamente 3 puertas `cz` y profundidad 12.",
                                    en="At `optimization_level=3`, the router embeds the linear 0-1-2-3 chain onto a connected path in both graphs with zero SWAPs, yielding exactly 3 `cz` gates and circuit depth 12.",
                                ),
                                equation=r"\text{CNOT}_{3\times} \xrightarrow{\text{transpile}} 3\,\text{CZ} + \text{virtual } R_z + \sqrt{X}, \quad \text{depth} = 12",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Simulación ruidosa heterogénea en AerSimulator (1024 shots)", en="Step 3 · Heterogeneous noisy simulation in AerSimulator (1024 shots)"),
                                explanation=BiText(
                                    es="El modelo compuesto (relajación térmica + despolarización por arista + error de lectura) produce fidelidad GHZ-4 cercana a ~0.932 en Heron y ~0.935 en Sycamore/Willow (la lectura ~1-2% domina circuitos cortos).",
                                    en="Composing thermal relaxation, edge-specific depolarizing noise, and readout errors yields GHZ-4 survival near ~0.932 on Heron and ~0.935 on Sycamore/Willow, illustrating how ~1-2% readout error dominates shallow circuits.",
                                ),
                                equation=r"F_{\text{GHZ-4}} = P(0000) + P(1111) \approx 0.93",
                            ),
                        ],
                        result=BiText(
                            es="Para circuitos de profundidad baja sobre cadenas lineales, ambos procesadores logran ~93% de supervivencia GHZ-4 (limitados sobre todo por error de lectura ~1-1.5% por qubit); la ventaja del grafo 2D de grado 4 emerge cuando el algoritmo exige conectividad bidimensional densa que obligaría a SWAPs en Heavy-Hex.",
                            en="For shallow linear-chain circuits, both chips achieve ~93% GHZ-4 survival (bounded chiefly by ~1-1.5% per-qubit readout error); the degree-4 2D grid advantage emerges on dense two-dimensional circuits where Heavy-Hex incurs extra SWAP routing.",
                        ),
                        verification_code=(
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit, transpile\n"
                            "from qiskit_aer import AerSimulator\n"
                            "from quanta_hw import get_qpu_profile, build_qpu_coupling_map, build_qpu_noise_model\n\n"
                            "qc = QuantumCircuit(4, 4)\n"
                            "qc.h(0)\n"
                            "qc.cx(0, 1)\n"
                            "qc.cx(1, 2)\n"
                            "qc.cx(2, 3)\n"
                            "qc.measure([0, 1, 2, 3], [0, 1, 2, 3])\n\n"
                            "results = {}\n"
                            "for name in ('heron_heavy_hex_12q', 'sycamore_grid_9q'):\n"
                            "    prof = get_qpu_profile(name)\n"
                            "    cm = build_qpu_coupling_map(name)\n"
                            "    nm = build_qpu_noise_model(name)\n"
                            "    tqc = transpile(qc, coupling_map=cm, basis_gates=prof['basis_gates'], optimization_level=3, seed_transpiler=42)\n"
                            "    sim = AerSimulator(noise_model=nm)\n"
                            "    counts = sim.run(tqc, shots=1024, seed_simulator=42).result().get_counts()\n"
                            "    ghz_fid = (counts.get('0000', 0) + counts.get('1111', 0)) / 1024.0\n"
                            "    t2_avg_ns = float(np.mean(prof['t2_us'])) * 1000.0\n"
                            "    budget = t2_avg_ns / float(prof['gate_time_2q_ns'])\n"
                            "    cz_count = tqc.count_ops().get('cz', 0)\n"
                            "    results[name] = ghz_fid\n"
                            "    print(f'{name}: budget={budget:.0f} 2Q_ops | routed_cz={cz_count} | depth={tqc.depth()} | GHZ_fid={ghz_fid:.4f}')\n\n"
                            "chart = {'title': 'GHZ-4 Survival on Superconducting QPUs', 'labels': list(results.keys()), 'values': list(results.values())}\n"
                        ),
                    ),
                    code_example=(
                        "import math\n\n"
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
                        es="4. Fugas a |2⟩ (DRAG), Defectos TLS, Rayos Cósmicos y Surface Code Bajo Umbral (Willow)",
                        en="4. Leakage to |2⟩ (DRAG), TLS Defects, Quasiparticle Bursts & Below-Threshold QEC (Willow)",
                    ),
                    body=BiText(
                        es=(
                            "Cuando pasamos de experimentos de pocos qubits a procesadores tolerantes a fallos como Google Willow ($105$ qubits) o los arreglos IBM Heron/Nighthawk, cuatro mecanismos físicos no markovianos determinan si el sistema cruza el umbral de corrección de errores:\n"
                            "* **Fuga fuera del espacio computacional (*Leakage*) y conformación DRAG**: por dualidad tiempo-frecuencia de Fourier, un pulso gaussiano muy corto de duración $\\tau_p$ adquiere un ancho de banda $\\Delta\\omega \\sim 0.44/\\tau_p$. Como la anarmonicidad del transmon es modesta ($|\\alpha|/2\\pi \\approx 200 - 300\\text{ MHz}$), intentar puertas de 1 qubit por debajo de $10 - 15\\text{ ns}$ excita la transición vecina $|1\\rangle \\to |2\\rangle$. La técnica estándar **DRAG** (*Derivative Removal by Adiabatic Gate*) añade una componente en cuadratura proporcional a la derivada temporal de la envolvente, $\\Omega_Q(t) = -\\frac{\\lambda}{\\alpha}\\dot{\\Omega}_I(t)$, creando un cero espectral exactamente en $\\omega_{12}$ y suprimiendo la fuga por debajo de $10^{-4}$ por compuerta.\n"
                            "* **Unidades de Reducción de Fuga (LRU) en QEC**: en un código de superficie, las mediciones estabilizadoras de Pauli proyectan errores $X$ y $Z$, pero **no corrigen población atrapada en $|2\\rangle$**, la cual propaga errores correlacionados durante múltiples ciclos. Los procesadores QEC actuales ejecutan protocolos activos de *Leakage Reduction Units* (o *reset* multinivel tras cada lectura de ancilla) para devolver $|2\\rangle \\to |0\\rangle$ en cada ronda.\n"
                            "* **Defectos de dos niveles (TLS) y ráfagas de cuasipartículas**: impurezas microscópicas en la capa amorfa de $\\text{AlO}_x$ de la unión o en interfaces sustrato-metal actúan como dipolos resonantes a frecuencias GHz que drenan bruscamente $T_1$ y sufren difusión espectral con el tiempo. Por su parte, la radiación ionizante ambiental y los **rayos cósmicos** depositan fonones de alta energía en el sustrato de silicio, rompiendo miles de pares de Cooper y generando errores correlacionados simultáneos en decenas de qubits a menos que se incorporen trampas de fonones metálicas y blindaje subterráneo.\n"
                            "* **Hito bajo umbral en Google Willow (2025)**: combinando tiempos de ciclo de Surface Code de $t_{\\text{cycle}} \\approx 1.1\\,\\mu\\text{s}$ con $T_1 \\approx 68\\,\\mu\\text{s}$, acopladores sintonizables rápidos, LRUs y decodificación en tiempo real, Willow demostró que aumentar la distancia del código $d = 3 \\to 5 \\to 7$ suprime la tasa de error lógico por ronda por un factor $\\Lambda = \\varepsilon_d / \\varepsilon_{d+2} \\approx 2.14$, manteniendo la memoria lógica por encima del punto de equilibrio (*break-even*) frente al mejor qubit físico del chip."
                        ),
                        en=(
                            "Scaling from few-qubit laboratory demonstrations to fault-tolerant processors such as Google Willow ($105$ qubits) and IBM Heron/Nighthawk confronts four non-Markovian physical failure mechanisms that determine whether a surface code crosses below threshold:\n"
                            "* **Leakage to $|2\\rangle$ and DRAG Pulse Shaping**: by Fourier time-frequency duality, shortening a Gaussian drive pulse of duration $\\tau_p$ broadens its spectral bandwidth $\\Delta\\omega \\sim 0.44/\\tau_p$. Because transmon anharmonicity is modest ($|\\alpha|/2\\pi \\approx 200 - 300\\text{ MHz}$), aggressive sub-$15\\text{ ns}$ single-qubit pulses spectrally overlap $\\omega_{12}$ and pump $|1\\rangle \\to |2\\rangle$. **DRAG** (*Derivative Removal by Adiabatic Gate*) injects a quadrature pulse component proportional to the envelope time derivative, $\\Omega_Q(t) = -\\frac{\\lambda}{\\alpha}\\dot{\\Omega}_I(t)$, carving a spectral notch precisely at $\\omega_{12}$ and suppressing gate-induced leakage below $10^{-4}$ per operation.\n"
                            "* **Leakage Reduction Units (LRUs) in QEC**: standard Pauli stabilizer parity checks detect and correct $X$ and $Z$ errors within the computational manifold, yet **cannot correct population trapped in $|2\\rangle$**, which seeds time-correlated fault chains across many syndrome cycles. Fault-tolerant processors therefore execute active Leakage Reduction Units or multi-level reset protocols after ancilla readout to evacuate $|2\\rangle \\to |0\\rangle$ every round.\n"
                            "* **Two-Level System (TLS) Defects & Quasiparticle Bursts**: microscopic structural impurities inside the amorphous $\\text{AlO}_x$ tunnel barrier or metal-substrate interfaces act as resonant GHz dipoles, causing severe $T_1$ dropouts and spectral frequency drift that demand periodic recalibration. Furthermore, ambient ionizing radiation and **cosmic rays** deposit high-energy substrate phonons that break thousands of Cooper pairs simultaneously across wide chip regions unless mitigated by metallic phonon traps and underground shielding.\n"
                            "* **Below-Threshold Surface Code Milestone (Google Willow, 2025)**: combining a fast $t_{\\text{cycle}} \\approx 1.1\\,\\mu\\text{s}$ surface-code round with $T_1 \\approx 68\\,\\mu\\text{s}$, tunable couplers, active LRUs, and real-time syndrome decoding, Willow demonstrated exponential logical error suppression $\\Lambda = \\varepsilon_d / \\varepsilon_{d+2} \\approx 2.14$ across code distances $d = 3 \\to 5 \\to 7$, sustaining logical memory above break-even relative to the best physical qubit on the processor."
                        ),
                    ),
                    equations=[
                        r"\Omega_Q(t) = -\frac{\lambda}{\alpha}\frac{d\Omega_I(t)}{dt}, \qquad \varepsilon_L(d) \propto \Lambda^{-(d+1)/2} \;\;(\Lambda \approx 2.14 \text{ en Willow})",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-sc-leakage",
                        prompt=BiText(
                            es="En un qubit transmon, si aplicamos un pulso de microondas extremadamente corto y potente para hacer X más rápido, ¿qué riesgo físico aumenta?",
                            en="On a superconducting transmon, if you drive an ultra-short, high-power microwave X pulse to run faster, what physical error spikes?",
                        ),
                        options=[
                            BiText(es="El circuito entra en un régimen fotónico lineal anulando por completo su lectura dispersiva cQED", en="The circuit transitions into a linear photonic regime completely breaking dispersive cQED readout"),
                            BiText(es="Aumenta el entrelazamiento parásito constructivo con todos los qubits vecinos en el chip planar", en="Beneficial passive multi-qubit entanglement grows uniformly across all neighboring planar qubits"),
                            BiText(es="El espectro ancho excita |1⟩ → |2⟩ (Leakage fuera del qubit)", en="Broad spectrum excites |1⟩ → |2⟩ (leakage outside the qubit)"),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="Por transformada de Fourier, pulsos más cortos en el tiempo tienen frecuencia más ancha y solapan con ω₁₂ (anarmonicidad ~200-300 MHz); la conformación de pulsos DRAG en cuadratura cancela esta componente de fuga.",
                            en="By time-frequency duality, ultra-short pulses broaden spectrally and excite |1⟩ → |2⟩; quadrature DRAG pulse shaping cancels this leakage transition.",
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="hardware_compare",
                preset_id="superconducting",
                title=BiText(
                    es="Comparador Interactivo de Plataformas de Hardware",
                    en="Interactive Hardware Platform Comparator",
                ),
                instructions=BiText(
                    es="Abre el Comparador de Hardware y contrasta velocidad de puerta (ns vs µs), tiempos T1/T2, fidelidad 2Q y topología entre Superconductores, Iones, Átomos Neutros y Espines.",
                    en="Open the Hardware Comparator and contrast gate speed (ns vs µs), T1/T2 coherence, 2Q fidelity, and coupling topology across Superconducting, Ion Trap, Neutral Atom, and Spin qubits.",
                ),
                missions=[
                    LabMission(
                        id="mission-hw-divincenzo-sc",
                        title=BiText(
                            es="Misión POE: Diagnostica el cuello de botella DiVincenzo en Superconductores",
                            en="POE Mission: Diagnose DiVincenzo Trade-Offs in Superconductors",
                        ),
                        poe_predict_prompt=BiText(
                            es="Antes de filtrar el comparador: si comparas transmons superconductores (~40 ns/puerta 2Q) frente a iones atrapados QCCD (~50 µs/puerta 2Q), ¿qué criterio domina cada plataforma?",
                            en="Before checking the comparator: contrasting superconducting transmons (~40 ns 2Q gate) vs. QCCD trapped ions (~50 µs 2Q gate), which advantage belongs to each?",
                        ),
                        poe_predict_options=[
                            BiText(es="Superconductores lideran en conectividad global y iones en reloj GHz", en="Superconductors lead in all-to-all connectivity while ions run GHz clocks"),
                            BiText(es="Ambos poseen idénticas fidelidades 2Q, T2 de segundos y temperatura ambiente", en="Both share identical 2Q fidelities, second-long T2, and room-temp operation"),
                            BiText(es="Superconductores lideran en reloj (ns) vs conectividad plana; iones en fidelidad y conectividad QCCD", en="Superconductors lead in clock speed (ns) vs 2D grid; ions lead in 2Q fidelity & QCCD routing"),
                            BiText(es="Solo los superconductores cumplen los 5 criterios de DiVincenzo en laboratorio", en="Only superconducting chips satisfy DiVincenzo's 5 computational criteria today"),
                        ],
                        poe_predict_correct=2,
                        goal=BiText(
                            es="Inspecciona en el Comparador la razón aproximada T₂ / t_2Q y anota la diferencia entre conectividad planar (Willow/Heron) y QCCD.",
                            en="Inspect the approximate T₂ / t_2Q gate-budget ratio and topology trade-offs in the Hardware Comparator table.",
                        ),
                        verify_kind="hardware_explore",
                        verify_params={"min_visited": 2, "required_id": "superconducting"},
                        explain_prompt=BiText(
                            es="Resume por qué ningún hardware gana en todos los ejes de DiVincenzo a la vez: velocidad criogénica CMOS vs. coherencia atómica pura.",
                            en="Summarize why no modality dominates all 7 DiVincenzo axes simultaneously: fast solid-state clocks vs. ultralong atomic coherence.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-josephson",
                    prompt=BiText(
                        es="¿Por qué un qubit superconductor transmon necesita una unión Josephson en lugar de un inductor lineal estándar?",
                        en="Why does a superconducting transmon require a Josephson junction instead of a standard linear inductor?",
                    ),
                    options=[
                        BiText(es="Para operar establemente a temperatura ambiente (300 K) sin ningún criostato de dilución ni blindaje", en="To operate reliably at room temperature (300 K) without any dilution refrigerator or shielding"),
                        BiText(es="Para emitir fotones ópticos coherentes directamente sobre fibra monomodo de telecomunicaciones", en="To emit coherent optical photons directly into standard telecom single-mode optical fibers"),
                        BiText(es="Para suprimir por completo la lectura dispersiva eliminando todos los resonadores microondas cQED", en="To bypass dispersive cQED readout completely by eliminating all microwave coplanar resonators"),
                        BiText(es="Para crear anarmonicidad y separar |0⟩→|1⟩ de |1⟩→|2⟩", en="To create anharmonicity separating |0⟩→|1⟩ from |1⟩→|2⟩"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="La inductancia no lineal Josephson introduce un término -E_J cos(φ) cuya expansión cuártica produce α ≈ -E_C < 0, separando ω₀₁ de ω₁₂ para aislar un qubit de 2 niveles.",
                        en="Nonlinear Josephson inductance yields -E_J cos(φ), whose quartic term produces α ≈ -E_C < 0 so ω₀₁ differs cleanly from ω₁₂.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Mecanismo): ¿Qué ocurriría si intentaras excitar |0⟩ → |1⟩ en un resonador armónico lineal LC (anarmonicidad α = 0)?",
                        en="Tier 2 (Mechanism): What goes wrong if you drive |0⟩ → |1⟩ in a linear harmonic LC oscillator (anharmonicity α = 0)?",
                    ),
                    tier2_options=[
                        BiText(
                            es="El mismo pulso resonante excitaría en cascada |1⟩→|2⟩→|3⟩ porque todas las brechas ℏω son idénticas",
                            en="The exact same drive frequency pumps |1⟩→|2⟩→|3⟩ up the ladder because every energy spacing ℏω is identical",
                        ),
                        BiText(
                            es="El estado |0⟩ queda bloqueado por conservación estricta de paridad y la frecuencia cae exactamente a cero",
                            en="The state |0⟩ stays frozen by strict parity conservation and the qubit frequency collapses identically to zero",
                        ),
                        BiText(
                            es="El inductor lineal sufre colapso térmico inmediato en microsegundos al aplicar cualquier tono microondas",
                            en="A linear inductor immediately loses superconductivity within microseconds under any microwave drive pulse",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Con α = 0, ω₀₁ = ω₁₂ = ω₂₃; es físicamente imposible dirigir un subespacio computacional aislado de 2 niveles.",
                        en="When α = 0, ω₀₁ = ω₁₂ = ω₂₃, making selective two-level quantum control impossible.",
                    ),
                ),
                QuizQuestion(
                    id="q2-sc-tradeoff",
                    prompt=BiText(
                        es="¿Cuál es la principal ventaja y el principal cuello de botella de los qubits superconductores?",
                        en="What are the primary strength and primary bottleneck of superconducting qubits?",
                    ),
                    options=[
                        BiText(es="Puertas rápidas (ns) vs. cableado a ~15 mK y conectividad local", en="Nanosecond gates vs. ~15 mK cabling density & planar connectivity"),
                        BiText(es="Coherencia natural de minutos en vacío vs. puertas secuenciales de varios segundos por ciclo lógico", en="Minute-long bare vacuum coherence vs. multi-second two-qubit gate cycles per logical step"),
                        BiText(es="Conectividad todo-con-todo sin cables fijos vs. pérdida estocástica de átomos fuera de trampas ópticas", en="Native all-to-all connectivity without fixed wires vs. stochastic atom loss from optical traps"),
                        BiText(es="Operación libre de criostatos a temperatura ambiente vs. ausencia física de rotaciones arbitrarias de 1 qubit", en="Cryogen-free chip operation at room temperature vs. physical absence of arbitrary 1Q rotations"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Los superconductores lideran en velocidad de reloj (decenas de ns), pero requieren cableado coaxial atenuado hasta ~15 mK y conectividad planar local.",
                        en="Superconductors lead in gate clock speed (tens of ns) but face ~15 mK cryogenic cabling limits and local 2D connectivity.",
                    ),
                    misconception_tag="t1-t2-decoherence",
                    tier2_prompt=BiText(
                        es="Nivel 2 (Presupuesto físico): Si un transmon tiene T₁ = 150 μs y T₂ = 150 μs, ¿qué nos dice 1/T₂ = 1/(2T₁) + 1/T_φ sobre sus errores?",
                        en="Tier 2 (Physical budget): If a transmon measures T₁ = 150 μs and T₂ = 150 μs, what does 1/T₂ = 1/(2T₁) + 1/T_φ imply?",
                    ),
                    tier2_options=[
                        BiText(
                            es="El dephasing puro es nulo (T_φ → ∞), por lo que la coherencia alcanzó su techo absoluto T₂ = 2T₁",
                            en="Pure dephasing is zero (T_φ → ∞), so transverse coherence already hits its physical ceiling T₂ = 2T₁",
                        ),
                        BiText(
                            es="La relación viola la positividad del mapa de Lindblad porque todo qubit físico cumple T₂ ≥ 2T₁",
                            en="The measurement violates Lindblad positivity because every physical qubit must satisfy T₂ ≥ 2T₁",
                        ),
                        BiText(
                            es="Existe dephasing puro significativo (T_φ = 300 μs) reduciendo T₂ por debajo del límite ideal 2T₁ = 300 μs",
                            en="Significant pure dephasing is present (T_φ = 300 μs), pulling T₂ below the ideal 2T₁ = 300 μs limit",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="Como 1/150 = 1/300 + 1/T_φ, se obtiene T_φ = 300 μs; reducir ruido de flujo o fotones térmicos podría acercar T₂ hacia 2T₁ = 300 μs.",
                        en="Since 1/150 = 1/300 + 1/T_φ, T_φ = 300 μs; suppressing flux or thermal photon noise can push T₂ toward 2T₁ = 300 μs.",
                    ),
                ),
                QuizQuestion(
                    id="q3-cqed-readout",
                    prompt=BiText(
                        es="¿Cómo distingue la lectura dispersiva (cQED) entre |0⟩ y |1⟩ en un qubit superconductor sin absorber directamente el fotón del qubit?",
                        en="How does dispersive cQED readout distinguish |0⟩ vs. |1⟩ on a superconducting chip?",
                    ),
                    options=[
                        BiText(es="Mediante microscopía óptica visible directa enfocada sobre cada barrera túnel de AlOx", en="Scanning each AlOx Josephson tunnel barrier with a visible-light optical microscope probe"),
                        BiText(es="Midiendo el desplazamiento ±χ de frecuencia en un resonador acoplado", en="Measuring the ±χ frequency/phase shift of a coupled resonator"),
                        BiText(es="Midiendo la resistencia óhmica en corriente continua a través del bucle superconductor Josephson", en="Sampling raw DC ohmic resistance across the closed superconducting Josephson loop"),
                        BiText(es="Contando electrones libres eyectados hacia el sustrato de silicio tras colapsar la unión", en="Counting free ballistic electrons ejected into the silicon wafer after collapsing the junction"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="El término dispersivo χ Z a†a desplaza la frecuencia del resonador en ±χ según el estado del qubit, permitiendo lectura QND sin intercambiar un cuanto de energía con el qubit.",
                        en="The dispersive χ Z a†a term shifts resonator frequency by ±χ conditioned on qubit state, giving QND readout without absorbing the qubit photon.",
                    ),
                    misconception_tag="measurement-reversible",
                ),
                QuizQuestion(
                    id="q4-fluxonium",
                    prompt=BiText(
                        es="¿Por qué ha ganado fuerza la arquitectura Fluxonium como sucesora/complemento del Transmon clásico en 2025-2026?",
                        en="Why is Fluxonium emerging as a high-coherence alternative/complement to Transmon in 2025-2026?",
                    ),
                    options=[
                        BiText(es="Porque opera sin superconductividad a temperatura ambiente de 300 K sin dilución", en="Because Fluxonium runs non-superconducting cleanly at 300 K room temperature without cooling"),
                        BiText(es="Porque prescinde totalmente de uniones Josephson eliminando el efecto túnel cuántico", en="Because it eliminates all Josephson tunnel junctions and Cooper-pair tunneling from the chip"),
                        BiText(es="Porque sus compuertas de 2 qubits operan en menos de un picosegundo sin microondas", en="Because its native two-qubit entangling gates execute in under one picosecond without microwaves"),
                        BiText(es="Por su alta anarmonicidad y coherencia T₁/T₂ > 1 ms en el punto dulce", en="For large anharmonicity and >1 ms T₁/T₂ lifetimes at its sweet spot"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="La superinductancia protege a Fluxonium en Φ_ext = Φ₀/2, entregando anarmonicidades > 1-3 GHz y tiempos T₁, T₂ por encima de 1 ms.",
                        en="Superinductance protects Fluxonium at Φ_ext = Φ₀/2, delivering >1-3 GHz anharmonicity and >1 ms T₁/T₂ lifetimes.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Diseño de circuito): ¿Qué elemento físico distingue al Fluxonium del Transmon en su Hamiltoniano y habilita ese punto dulce Φ₀/2?",
                        en="Tier 2 (Circuit design): Which physical circuit element distinguishes Fluxonium from a Transmon and enables the Φ₀/2 sweet spot?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Una cadena superinductora (E_L ≪ E_J) en paralelo con la unión pequeña que añade un término inductivo ½E_L(φ - φ_ext)²",
                            en="A high-inductance superinductor array (E_L ≪ E_J) in parallel with the small junction adding ½E_L(φ - φ_ext)²",
                        ),
                        BiText(
                            es="Una cavidad óptica de Fabry-Pérot acoplada a un láser de rubidio sobre el mismo sustrato de zafiro",
                            en="An optical Fabry-Pérot mirror cavity coupled to a rubidium vapor cell integrated on the sapphire substrate",
                        ),
                        BiText(
                            es="Un condensador ferroeléctrico de alto voltaje que fuerza a la carga parásita n_g a ser estrictamente entera",
                            en="A high-voltage ferroelectric capacitor that clamps offset substrate charge n_g to exact integers",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="El término ½E_L(φ - φ_ext)² rompe la periodicidad de 2π en fase, eliminando la sensibilidad de carga y creando en φ_ext = π (Φ₀/2) un doble pozo simétrico protegido.",
                        en="The quadratic ½E_L(φ - φ_ext)² superinductor potential removes charge sensitivity and forms a flux-insensitive symmetric double well at φ_ext = π.",
                    ),
                ),
                QuizQuestion(
                    id="q5-divincenzo-all",
                    prompt=BiText(
                        es="¿Cuál de los 5+2 Criterios de DiVincenzo exige específicamente que el tiempo de coherencia T₂ sea mucho mayor que el tiempo de compuerta?",
                        en="Which DiVincenzo criterion specifically requires coherence time T₂ ≫ gate execution time?",
                    ),
                    options=[
                        BiText(es="Criterio 3: tiempos de decoherencia largos respecto a la duración de las puertas", en="Criterion 3: long decoherence times compared to elementary gate duration"),
                        BiText(es="Criterio 6: conversión fiel exclusiva hacia fotones voladores por fibra óptica monomodo", en="Criterion 6: strict conversion of stationary qubits exclusively into flying fiber photons"),
                        BiText(es="Criterio 1: construcción uniforme obligatoria sobre obleas monocristalinas de silicio puro", en="Criterion 1: mandatory uniform wafer lithography strictly on crystalline pure silicon"),
                        BiText(es="Criterio 7: transmisión coherente entre nodos distantes mediante acopladores capacitivos fijos", en="Criterion 7: coherent state transfer between distant nodes via static capacitive couplers"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="El Criterio 3 de DiVincenzo compara T₂ frente a t_gate; los criterios 1-5 cubren cómputo local y los 6-7 cubren interfaces de comunicación cuántica.",
                        en="DiVincenzo Criterion 3 benchmarks T₂ relative to gate duration; criteria 1-5 cover local computation while 6-7 cover quantum networking.",
                    ),
                    misconception_tag="t1-t2-decoherence",
                ),
                QuizQuestion(
                    id="q6-sc-drag-willow",
                    prompt=BiText(
                        es="En procesadores superconductores QEC como Google Willow (d = 3 → 5 → 7, Λ ≈ 2.14), ¿por qué se integran Unidades de Reducción de Fuga (LRU) junto a pulsos DRAG?",
                        en="On superconducting QEC processors such as Google Willow (d = 3 → 5 → 7, Λ ≈ 2.14), why are Leakage Reduction Units (LRUs) paired with DRAG pulses?",
                    ),
                    options=[
                        BiText(es="Para convertir automáticamente las puertas nativas `cz` en compuertas de tres qubits `ccz` sin recalibración", en="To automatically convert native two-qubit `cz` gates into three-qubit `ccz` gates without pulse recalibration"),
                        BiText(es="Para elevar la temperatura del criostato de dilución desde 15 mK hasta 4 K reduciendo consumo eléctrico", en="To raise the dilution refrigerator mixing-chamber temperature from 15 mK to 4 K and save electrical power"),
                        BiText(es="Porque la fuga residual a |2⟩ escapa de los chequeos Pauli y necesita LRU", en="Because residual |2⟩ leakage evades Pauli checks and requires LRUs"),
                        BiText(es="Para sustituir por completo la necesidad de cualquier lectura dispersiva cQED en los qubits de datos", en="To replace dispersive cQED readout completely across both data and ancilla qubits during syndrome rounds"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="DRAG suprime la fuga de pulso al nivel de ~10⁻⁴, pero cualquier población residual que alcance |2⟩ no es corregida por estabilizadores Pauli ordinarios; las LRU la evacuan hacia |0⟩/|1⟩ evitando errores correlacionados.",
                        en="DRAG suppresses gate-induced leakage to ~10⁻⁴, yet any residual |2⟩ population escapes standard Pauli stabilizers; LRUs reset leaked qubits back into the computational subspace.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-hw-transmon-f01-alpha",
                    prompt=BiText(
                        es="Un qubit transmon tiene energía Josephson $E_J / h = {ej_ghz}\\text{{ GHz}}$ y energía de carga $E_C / h = {ec_mhz}\\text{{ MHz}}$ ($={ec_ghz}\\text{{ GHz}}$). Usando la aproximación de Duffing $f_{{01}} = \\sqrt{{8 E_J E_C}}/h - E_C/h$ y anarmonicidad $\\alpha \\approx -E_C/h$, calcula la frecuencia de transición del segundo escalón $f_{{12}} = f_{{01}} + \\alpha$ en GHz.",
                        en="A transmon qubit has Josephson energy $E_J / h = {ej_ghz}\\text{{ GHz}}$ and charging energy $E_C / h = {ec_mhz}\\text{{ MHz}}$ ($={ec_ghz}\\text{{ GHz}}$). Using the Duffing approximation $f_{{01}} = \\sqrt{{8 E_J E_C}}/h - E_C/h$ and anharmonicity $\\alpha \\approx -E_C/h$, compute the second-transition frequency $f_{{12}} = f_{{01}} + \\alpha$ in GHz.",
                    ),
                    unit="GHz",
                    numeric_answer=4.5,
                    tolerance=0.02,
                    formula_hint=BiText(
                        es="$f_{{12}} = \\frac{{\\sqrt{{8 E_J E_C}}}}{{h}} - 2\\frac{{E_C}}{{h}}$ (en GHz)",
                        en="$f_{{12}} = \\frac{{\\sqrt{{8 E_J E_C}}}}{{h}} - 2\\frac{{E_C}}{{h}}$ (in GHz)",
                    ),
                    explanation=BiText(
                        es="Evaluamos $\\sqrt{{8 \\cdot {ej_ghz} \\cdot {ec_ghz}}}$ en GHz y restamos $2 \\cdot {ec_ghz}\\text{{ GHz}}$ ($f_{{01}} = \\sqrt{{8 E_J E_C}}/h - {ec_ghz}$, $f_{{12}} = f_{{01}} - {ec_ghz}$).",
                        en="Evaluate $\\sqrt{{8 \\cdot {ej_ghz} \\cdot {ec_ghz}}}$ in GHz and subtract $2 \\cdot {ec_ghz}\\text{{ GHz}}$ ($f_{{01}} = \\sqrt{{8 E_J E_C}}/h - {ec_ghz}$, $f_{{12}} = f_{{01}} - {ec_ghz}$).",
                    ),
                    variants=[
                        NumericVariant(params={"ej_ghz": 12.5, "ec_mhz": 250, "ec_ghz": 0.25}, numeric_answer=4.5),
                        NumericVariant(params={"ej_ghz": 14.4, "ec_mhz": 200, "ec_ghz": 0.20}, numeric_answer=4.4),
                        NumericVariant(params={"ej_ghz": 15.0, "ec_mhz": 300, "ec_ghz": 0.30}, numeric_answer=5.4),
                    ],
                ),
                NumericQuestion(
                    id="num-hw-cqed-dispersive-chi",
                    prompt=BiText(
                        es="Un transmon con anarmonicidad $\\alpha/(2\\pi) = {alpha_mhz}\\text{{ MHz}}$ se acopla con tasa $g/(2\\pi) = {g_mhz}\\text{{ MHz}}$ a un resonador de lectura con desintonía positiva $\\Delta/(2\\pi) = f_{{01}} - f_r = +{delta_mhz}\\text{{ MHz}}$. Calcula la magnitud del corrimiento dispersivo $|\\chi|/(2\\pi) = \\left|\\frac{{g^2 \\alpha}}{{\\Delta(\\Delta + \\alpha)}}\\right|$ en MHz.",
                        en="A transmon with anharmonicity $\\alpha/(2\\pi) = {alpha_mhz}\\text{{ MHz}}$ couples at rate $g/(2\\pi) = {g_mhz}\\text{{ MHz}}$ to a readout resonator at detuning $\\Delta/(2\\pi) = f_{{01}} - f_r = +{delta_mhz}\\text{{ MHz}}$. Compute the dispersive shift magnitude $|\\chi|/(2\\pi) = \\left|\\frac{{g^2 \\alpha}}{{\\Delta(\\Delta + \\alpha)}}\\right|$ in MHz.",
                    ),
                    unit="MHz",
                    numeric_answer=2.0,
                    tolerance=0.02,
                    formula_hint=BiText(
                        es="$|\\chi|/(2\\pi) = \\frac{{g^2 |\\alpha|}}{{\\Delta(\\Delta + \\alpha)}}$ con $g={g_mhz}$, $\\alpha={alpha_mhz}$, $\\Delta={delta_mhz}$ MHz",
                        en="$|\\chi|/(2\\pi) = \\frac{{g^2 |\\alpha|}}{{\\Delta(\\Delta + \\alpha)}}$ with $g={g_mhz}$, $\\alpha={alpha_mhz}$, $\\Delta={delta_mhz}$ MHz",
                    ),
                    explanation=BiText(
                        es="Sustituyendo en el corrimiento de Schrieffer-Wolff de tres niveles: $|\\chi|/(2\\pi) = ({g_mhz}^2 \\cdot |{alpha_mhz}|) / ({delta_mhz} \\cdot ({delta_mhz} + ({alpha_mhz})))$ MHz.",
                        en="Substituting into the three-level Schrieffer-Wolff dispersive formula: $|\\chi|/(2\\pi) = ({g_mhz}^2 \\cdot |{alpha_mhz}|) / ({delta_mhz} \\cdot ({delta_mhz} + ({alpha_mhz})))$ MHz.",
                    ),
                    variants=[
                        NumericVariant(params={"g_mhz": 100, "alpha_mhz": -250, "delta_mhz": 1250}, numeric_answer=2.0),
                        NumericVariant(params={"g_mhz": 120, "alpha_mhz": -300, "delta_mhz": 1500}, numeric_answer=2.4),
                        NumericVariant(params={"g_mhz": 80, "alpha_mhz": -200, "delta_mhz": 1000}, numeric_answer=1.6),
                    ],
                ),
                NumericQuestion(
                    id="num-hw-pure-dephasing-tphi",
                    prompt=BiText(
                        es="En la caracterización de un qubit superconductor se miden $T_1 = {t1_us}\\,\\mu\\text{{s}}$ y $T_2 = {t2_us}\\,\\mu\\text{{s}}$. Usando $\\frac{{1}}{{T_2}} = \\frac{{1}}{{2 T_1}} + \\frac{{1}}{{T_\\varphi}}$, calcula el tiempo de dephasing puro $T_\\varphi$ en microsegundos ($\\mu\\text{{s}}$).",
                        en="Device characterization measures $T_1 = {t1_us}\\,\\mu\\text{{s}}$ and $T_2 = {t2_us}\\,\\mu\\text{{s}}$ on a superconducting qubit. Using $\\frac{{1}}{{T_2}} = \\frac{{1}}{{2 T_1}} + \\frac{{1}}{{T_\\varphi}}$, compute the pure dephasing time $T_\\varphi$ in microseconds ($\\mu\\text{{s}}$).",
                    ),
                    unit="us",
                    numeric_answer=300.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$T_\\varphi = \\frac{{2 T_1 T_2}}{{2 T_1 - T_2}}$",
                        en="$T_\\varphi = \\frac{{2 T_1 T_2}}{{2 T_1 - T_2}}$",
                    ),
                    explanation=BiText(
                        es="Despejando $1/T_\\varphi = 1/{t2_us} - 1/(2\\cdot {t1_us})$ obtenemos $T_\\varphi = (2 \\cdot {t1_us} \\cdot {t2_us}) / (2 \\cdot {t1_us} - {t2_us})\\,\\mu\\text{{s}}$.",
                        en="Solving $1/T_\\varphi = 1/{t2_us} - 1/(2\\cdot {t1_us})$ gives $T_\\varphi = (2 \\cdot {t1_us} \\cdot {t2_us}) / (2 \\cdot {t1_us} - {t2_us})\\,\\mu\\text{{s}}$.",
                    ),
                    misconception_tag="t1-t2-decoherence",
                    variants=[
                        NumericVariant(params={"t1_us": 150, "t2_us": 150}, numeric_answer=300.0),
                        NumericVariant(params={"t1_us": 200, "t2_us": 240}, numeric_answer=600.0),
                        NumericVariant(params={"t1_us": 180, "t2_us": 120}, numeric_answer=180.0),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Quantum Error Correction Below the Surface Code Threshold (Willow)",
                    authors_or_org="Google Quantum AI (Nature)",
                    year=2025,
                    url="https://www.nature.com/articles/s41586-024-08449-y",
                ),
                Reference(
                    title="The Physical Implementation of Quantum Computation (DiVincenzo Criteria)",
                    authors_or_org="David P. DiVincenzo (Fortschritte der Physik)",
                    year=2000,
                    url="https://arxiv.org/abs/quant-ph/0002077",
                ),
                Reference(
                    title="Charge-insensitive qubit design derived from the Cooper pair box (Transmon)",
                    authors_or_org="J. Koch et al. (Physical Review A)",
                    year=2007,
                    url="https://journals.aps.org/pra/abstract/10.1103/PhysRevA.76.042319",
                ),
            ],
            tags=["divincenzo", "hardware", "superconducting", "transmon", "willow", "heron"],
        ),
        Lesson(
            id="hw-ions-atoms-frontier",
            track_id="spec-hardware",
            order=2,
            title=BiText(
                es="Iones Atrapados (QCCD), Átomos Neutros (Rydberg), Fotónica, Espines en Silicio y Topológicos",
                en="Trapped Ions (QCCD), Neutral Atoms (Rydberg), Photonics, Silicon Spins & Topological",
            ),
            summary=BiText(
                es="Por qué Quantinuum (iones), QuEra (átomos neutros), PsiQuantum (fotónica), Intel/Diraq (silicio) y Microsoft (topológicos) apuestan por físicas radicalmente distintas.",
                en="Why Quantinuum (ions), QuEra (neutral atoms), PsiQuantum (photonics), Intel/Diraq (silicon), and Microsoft (topological) pursue radically different physics.",
            ),
            difficulty="advanced",
            estimated_minutes=55,
            prerequisites=["hw-superconducting"],
            learning_objectives=[
                BiText(
                    es="Derivar la fase geométrica de Mølmer-Sørensen en arquitectura QCCD y el radio de bloqueo de Rydberg en pinzas ópticas.",
                    en="Derive the Mølmer-Sørensen geometric phase in QCCD ion traps and the Rydberg blockade radius in optical tweezer arrays.",
                ),
                BiText(
                    es="Comparar el hardware fotónico (FBQC/GKP), espines isotópicos ²⁸Si y tetrones topológicos de Majorana en densidad, errores dominantes y tiempo pared.",
                    en="Compare photonic (FBQC/GKP), isotopically enriched ²⁸Si spin, and topological Majorana platforms across density, dominant noise, and wall-clock runtime.",
                ),
                BiText(
                    es="Evaluar qué arquitectura encaja mejor con códigos qLDPC transversales vs. Surface Codes vs. MBQC y cuantificar la ganancia de erasure conversion.",
                    en="Evaluate which hardware modalities best match transversal qLDPC codes vs. Surface Codes vs. MBQC and quantify erasure-conversion threshold gains.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Iones Atrapados (QCCD), Compuerta Mølmer-Sørensen y Congestión Fonónica",
                        en="1. Trapped Ions (QCCD), Mølmer-Sørensen Gates & Phononic Mode Crowding",
                    ),
                    body=BiText(
                        es=(
                            "A diferencia de los átomos artificiales litográficos, los **iones atrapados** (Quantinuum H-Series/Helios, IonQ) codifican cada qubit en niveles internos hiperfinos ($^{171}\\text{Yb}^+$, $^{137}\\text{Ba}^+$) u ópticos ($^{40}\\text{Ca}^+$) de átomos idénticos suspendidos en ultra-alto vacío mediante potenciales de Paul (combinación de campos RF cuadrupolares para confinamiento radial y electrodos DC segmentados para confinamiento axial con frecuencias seculares $\\omega_z / (2\\pi) \\sim 1 - 5\\text{ MHz}$). En particular, los estados reloj hiperfinos de $^{171}\\text{Yb}^+$ ($|F=0, m_F=0\\rangle \\leftrightarrow |F=1, m_F=0\\rangle$ a $12.64\\text{ GHz}$) son insensibles en primer orden a fluctuaciones del campo magnético (efecto Zeeman cuadrático únicamente). Al ser idénticos por naturaleza, exhiben cero variabilidad de fabricación y coherencias de segundos a minutos tras bombeo óptico.\n\n"
                            "El entrelazamiento entre iones se media por sus modos vibracionales colectivos (fonones) del cristal coulombiano. En el **régimen de Lamb-Dicke** ($\\eta \\sqrt{2\\bar{n} + 1} \\ll 1$, donde $\\eta = \\Delta k \\sqrt{\\hbar / (2 m \\omega_m)}$ mide el acoplamiento entre el impulso transferido por el láser y la amplitud de punto cero del modo normal $\\omega_m$), un par de haces Raman desintonizados (limitados fundamentalmente por dispersión espontánea Raman $\\propto \\gamma / \\Delta$) o campos cercanos de microondas generan una fuerza dependiente del espín (*bichromatic drive* $\\omega_0 \\pm (\\omega_m + \\delta)$). Esta interacción implementa la compuerta **Mølmer-Sørensen** $\\text{RXX}(\\theta) = \\exp(-i \\frac{\\theta}{2} X \\otimes X)$ con fidelidades de 2 qubits líderes en la industria ($99.8\\% - 99.95\\%$), permaneciendo insensible en primer orden al número térmico inicial de fonones $\\bar{n}$ cuando la trayectoria en el espacio de fases fonónico cierra exactamente $K$ bucles completos ($\\delta t_g = 2\\pi K$).\n\n"
                            "¿Por qué no meter $200$ iones en una sola cadena lineal? Una cadena de $N$ iones posee $3N$ modos normales vibracionales; al crecer $N$, las frecuencias fonónicas se apiñan espectralmente (**congestión de modos**), provocando acoplamiento espurio entre modos vecinos y caídas de fidelidad. La solución industrial es la arquitectura modular **QCCD** (*Quantum Charge-Coupled Device*): los iones residen en trampas segmentadas con zonas especializadas de memoria, cruce en X y zonas de puerta aisladas. Pulsos de voltaje transportan físicamente pequeños cristales de $2 - 4$ iones hacia zonas limpias de interacción. Como el transporte y el acoplamiento con ruido eléctrico de superficie ($1/f$ en electrodos) calientan levemente el movimiento traslacional, se co-atrapa un ion refrigerante de otra especie ($^{88}\\text{Sr}^+$ o $^{138}\\text{Ba}^+$) para **enfriamiento simpático** por láser sin perturbar la información cuántica almacenada en el qubit de datos.\n\n"
                            "Esta reconfiguración física otorga **conectividad efectiva todo-con-todo** sin cables fijos, haciendo de QCCD una plataforma idónea para códigos qLDPC de alta tasa, aunque al precio de tiempos de ciclo totales (puerta $\\sim 50 - 220\\,\\mu\\text{s}$ más transporte y enfriamiento) del orden de cientos de microsegundos a milisegundos."
                        ),
                        en=(
                            "Unlike lithographic artificial atoms, **trapped ions** (Quantinuum H-Series/Helios, IonQ) encode each qubit inside internal hyperfine ($^{171}\\text{Yb}^+$, $^{137}\\text{Ba}^+$) or optical ($^{40}\\text{Ca}^+$) clock states of identical atomic ions suspended inside RF Paul traps in ultra-high vacuum (combining quadrupolar RF fields for radial confinement with segmented DC electrodes for axial confinement at secular frequencies $\\omega_z / (2\\pi) \\sim 1 - 5\\text{ MHz}$). In particular, $^{171}\\text{Yb}^+$ hyperfine clock states ($|F=0, m_F=0\\rangle \\leftrightarrow |F=1, m_F=0\\rangle$ at $12.64\\text{ GHz}$) enjoy first-order magnetic-field insensitivity with only a weak quadratic Zeeman shift. Because nature guarantees identical atoms, fabrication disorder vanishes completely and coherence lifetimes routinely span seconds to minutes following optical pumping.\n\n"
                            "Two-qubit entanglement is mediated by collective quantized vibrational modes (phonons) of the Coulomb crystal. In the **Lamb-Dicke regime** ($\\eta \\sqrt{2\\bar{n} + 1} \\ll 1$, where $\\eta = \\Delta k \\sqrt{\\hbar/(2 m \\omega_m)}$ measures coupling between laser momentum transfer and the zero-point motional amplitude at normal-mode frequency $\\omega_m$), far-detuned Raman laser pairs (fundamentally bounded by off-resonant spontaneous Raman scattering $\\propto \\gamma / \\Delta$) or near-field microwave gradients drive a bichromatic spin-dependent force at $\\omega_0 \\pm (\\omega_m + \\delta)$. This implements the native **Mølmer-Sørensen** gate $\\text{RXX}(\\theta) = \\exp(-i \\frac{\\theta}{2} X \\otimes X)$ at industry-leading $99.8\\% - 99.95\\%$ two-qubit fidelity, remaining independent of initial thermal phonon occupation $\\bar{n}$ to first order whenever the phase-space trajectory closes exactly $K$ integer loops ($\\delta t_g = 2\\pi K$).\n\n"
                            "Why not trap $200$ ions inside a single static linear crystal? An $N$-ion string supports $3N$ collective vibrational normal modes whose frequencies crowd together densely as $N$ grows (**mode crowding**), causing off-resonant crosstalk across spectator motional modes and degrading gate fidelity. The scalable industrial architecture is **QCCD** (*Quantum Charge-Coupled Device*): segmented micro-fabricated surface electrodes physically shuttle small $2 - 4$ ion pairs among dedicated memory regions, X-junctions, and isolated gate interaction zones. Because electrode shuttling and anomalous $1/f$ surface electric-field noise inject translational heating, co-trapped auxiliary coolant ions of a distinct atomic species ($^{88}\\text{Sr}^+$ or $^{138}\\text{Ba}^+$) provide **sympathetic laser cooling** without disturbing the quantum information stored in neighboring data qubits.\n\n"
                            "This physical reconfiguration delivers effective **all-to-all connectivity** without fixed wires, making QCCD an ideal match for high-rate non-local qLDPC parity checks, while trading nanosecond solid-state clocks for microsecond-to-millisecond total cycle times ($\\sim 50 - 220\\,\\mu\\text{s}$ two-qubit gates plus transport and sympathetic recooling)."
                        ),
                    ),
                    equations=[
                        r"\eta = \Delta k \sqrt{\frac{\hbar}{2 m \omega_m}} \ll 1, \qquad U_{\text{MS}}\left(\frac{\pi}{2}\right) = \exp\left(-i \frac{\pi}{4} \sigma_x^{(1)} \sigma_x^{(2)}\right) = \text{RXX}\left(\frac{\pi}{2}\right)",
                        r"t_g = \frac{\pi \sqrt{K}}{\eta \Omega} = \frac{\sqrt{K}}{2 \eta f_R} \qquad (\delta t_g = 2\pi K)",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Fase Geométrica de Mølmer-Sørensen y Desacoplamiento Espín-Fonón",
                            en="Formal Derivation · Mølmer-Sørensen Geometric Phase & Spin-Motion Disentanglement",
                        ),
                        summary=BiText(
                            es="Usando la expansión exacta de Magnus sobre la fuerza bicromática de Lamb-Dicke, mostramos cómo el movimiento retorna a su estado inicial mientras los espines acumulan fase entrelazante π/2.",
                            en="Using the exact Magnus expansion on the bichromatic Lamb-Dicke spin-dependent force, derive exact spin-motion disentanglement and the π/2 entangling geometric phase.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Hamiltoniano de interacción bicromática en Lamb-Dicke", en="Step 1 · Bichromatic Lamb-Dicke interaction Hamiltonian"),
                                explanation=BiText(
                                    es="Con dos tonos simétricos desintonizados en ±(ω_m + δ) y operador colectivo de espín J_x = ½(σ_x^(1) + σ_x^(2)), expandir e^{iη(a+a†)} a primer orden en η da una fuerza lineal en cuadraturas fonónicas.",
                                    en="Driving symmetrically at ±(ω_m + δ) with collective spin J_x = ½(σ_x^(1) + σ_x^(2)), expanding e^{iη(a+a†)} to first order in η yields a force linear in motional quadratures.",
                                ),
                                equation=r"H_I(t) = \hbar \eta \Omega J_x \left(a e^{-i\delta t} + a^\dagger e^{i\delta t}\right)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Expansión de Magnus exacta de segundo orden", en="Step 2 · Exact second-order Magnus expansion"),
                                explanation=BiText(
                                    es="Dado que [H_I(t₁), H_I(t₂)] ∝ [a, a†] J_x² = J_x² es un c-número en el espacio fonónico, todos los conmutadores anidados de orden ≥ 3 se anulan idénticamente.",
                                    en="Because [H_I(t₁), H_I(t₂)] ∝ [a, a†] J_x² = J_x² is proportional to the identity on the phonon mode, all nested commutators of order ≥ 3 vanish identically.",
                                ),
                                equation=r"U(t) = \exp\left(-\frac{i}{\hbar}\int_0^t H_I(t_1)\,dt_1 - \frac{1}{2\hbar^2}\int_0^t dt_1 \int_0^{t_1} dt_2 \,[H_I(t_1), H_I(t_2)]\right)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Operador desplazamiento D(α(t)J_x) y fase geométrica Θ(t)", en="Step 3 · Displacement D(α(t)J_x) and enclosed phase-space area Θ(t)"),
                                explanation=BiText(
                                    es="Evaluando ambas integrales obtenemos el desplazamiento dependiente del espín α(t) = (ηΩ/δ)(e^{iδt} - 1) y el área acumulada Θ(t) = (ηΩ)²/δ · (t - sin(δt)/δ).",
                                    en="Evaluating both integrals produces the spin-dependent displacement α(t) = (ηΩ/δ)(e^{iδt} - 1) and geometric area Θ(t) = (ηΩ)²/δ · (t - sin(δt)/δ).",
                                ),
                                equation=r"U(t) = D\!\left(\alpha(t) J_x\right)\exp\!\left(-i\,\Theta(t)\,J_x^2\right)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Cierre del bucle δ t_g = 2πK y compuerta entrelazante RXX(π/2)", en="Step 4 · Loop closure δ t_g = 2πK & maximally entangling RXX(π/2)"),
                                explanation=BiText(
                                    es="Imponiendo δ t_g = 2πK se anula α(t_g) = 0 (desacoplando por completo los fonones térmicos) y fijando Θ(t_g) = π/2 en J_x² = ½(I + σ_x^(1)σ_x^(2)) resulta RXX(π/2) en tiempo t_g = π√K/(ηΩ).",
                                    en="Setting δ t_g = 2πK enforces α(t_g) = 0 (completely disentangling thermal phonons), while Θ(t_g) = π/2 in J_x² = ½(I + σ_x^(1)σ_x^(2)) yields RXX(π/2) at t_g = π√K/(ηΩ).",
                                ),
                                equation=r"U(t_g) = e^{-i\frac{\pi}{4}}\exp\!\left(-i\frac{\pi}{4}\sigma_x^{(1)}\sigma_x^{(2)}\right), \qquad t_g = \frac{\pi\sqrt{K}}{\eta\Omega} = \frac{\sqrt{K}}{2\eta f_R}",
                            ),
                        ],
                        takeaway=BiText(
                            es="La insensibilidad térmica de la puerta Mølmer-Sørensen nace del cierre exacto de K bucles en el espacio de fases fonónico: al terminar la puerta, el movimiento vuelve intacto a su estado inicial mientras el espín retiene solo la fase geométrica.",
                            en="Thermal robustness of the Mølmer-Sørensen gate arises from closing K phase-space loops: at t_g, motional modes disentangle cleanly while the spin register retains pure geometric entanglement.",
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-ion-vs-sc-speed",
                        prompt=BiText(
                            es="Comprueba antes de seguir: los iones atrapados tienen fidelidad 2Q excelente (>99.9%) y conectividad total por QCCD, pero ¿por qué suele ser un reto correr algoritmos con miles de millones de puertas de Shor a corto plazo?",
                            en="Quick Check: trapped ions boast >99.9% 2Q fidelity and all-to-all QCCD connectivity, yet what bottleneck constrains billion-gate algorithms?",
                        ),
                        options=[
                            BiText(es="Su reloj de puerta y transporte QCCD (µs–ms) es ~1000× más lento que ns", en="Much slower gate/shuttling clock rates (µs–ms vs. ~50 ns in superconductors)"),
                            BiText(es="Los isótopos atómicos cambian espontáneamente su número másico y carga nuclear cada semana en vacío", en="Individual atomic ion isotopes drift randomly in nuclear mass and net charge from week to week"),
                            BiText(es="No admiten rotaciones universales arbitrarias de 1 solo qubit cuando operan dentro de cámaras de ultra alto vacío", en="Ion traps physically lack arbitrary single-qubit rotations whenever operated inside ultra-high vacuum"),
                        ],
                        correct_index=0,
                        explanation=BiText(
                            es="Aunque T2 es altísimo (segundos/minutos), los ciclos de puerta Mølmer-Sørensen + enfriamiento simpático + transporte QCCD toman cientos de microsegundos/milisegundos, haciendo largo el tiempo pared.",
                            en="Coherence is seconds-long, yet µs-ms gate, sympathetic cooling, and shuttling cycles make total wall-clock runtime a central engineering target.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Átomos Neutros (Rydberg, qLDPC Transversal), Fotónica (FBQC/GKP), Espines en Silicio y Topológicos",
                        en="2. Neutral Atoms (Rydberg, Transversal qLDPC), Photonics (FBQC/GKP), Silicon Spins & Topological",
                    ),
                    body=BiText(
                        es=(
                            "**Átomos Neutros (QuEra, Harvard/MIT, Pasqal, Atom Computing):** miles de átomos neutros idénticos ($^{87}\\text{Rb}$, $^{171}\\text{Yb}$) enfriados por láser a $\\sim 10\\,\\mu\\text{K}$ se capturan mediante fuerza dipolar óptica ($U_{\\text{dip}}(\\mathbf{r}) \\propto I(\\mathbf{r})/\\Delta_{\\text{trap}}$) en arreglos 2D/3D de **pinzas ópticas**: una zona estática generada por un modulador espacial de luz (**SLM**) almacena qubits en reposo, mientras deflectores acusto-ópticos (**AOD**) mueven filas y columnas enteras en paralelo mediante rampas suaves de frecuencia RF ($\\sim 100 - 200\\,\\mu\\text{s}$ sin calentamiento ni pérdida apreciable de coherencia hiperfina). Para entrelazar dos átomos cercanos, un esquema láser de dos fotones (por ejemplo $5S_{1/2} \\to 6P_{3/2} \\to 70S_{1/2}$ en rubidio) excita temporalmente al nivel gigante de **Rydberg** ($n \\sim 50 - 70$), cuya enorme polarizabilidad induce un corrimiento dipolo-dipolo de van der Waals $V_{\\text{vdW}}(R) = C_6 / R^6$. Cuando los átomos se encuentran dentro del **radio de bloqueo** $R_b = (C_6 / (\\hbar\\Omega))^{1/6}$ (típicamente $4 - 10\\,\\mu\\text{m}$), la doble excitación $|rr\\rangle$ queda fuera de resonancia ($V_{\\text{vdW}} \\gg \\hbar\\Omega$), generando en $\\sim 0.3 - 1\\,\\mu\\text{s}$ puertas nativas `CZ` con fidelidad $>99.5\\%$ e incluso `CCZ` multi-control. Al trasladar bloques completos en paralelo, ejecutan compuertas transversales sobre códigos **qLDPC** de alta tasa eludiendo la restricción geométrica local 2D de Bravyi-Poulin-Terhal.\n\n"
                            "**Fotónica (PsiQuantum, Xanadu):** al no interactuar directamente los fotones entre sí en vacío ni permanecer estacionarios en memoria, los procesadores fotónicos adoptan computación basada en mediciones y fusión (**MBQC / FBQC**). Pequeños estados recurso entrelazados (estados grafo de 4 a 6 fotones con codificación *dual-rail* en camino o estados bosónicos continuos **GKP** *Gottesman-Kitaev-Preskill* robustos ante desplazamientos pequeños en cuadratura) generados de forma multiplexada en chips integrados de nitruro de silicio a $300\\text{ K}$ pasan por interferómetros programables (fusión de Bell lineal con probabilidad intrínseca $1/2$, ampliable a $3/4$ con fotones auxiliares) hacia detectores superconductores de nanocable (**SNSPD**) a $1 - 4\\text{ K}$. Su ventaja natural reside en relojes ópticos de GHz y conectividad directa por fibra telecom para redes modulares (Criterios 6 y 7 de DiVincenzo).\n\n"
                            "**Espines en Silicio (Intel, Diraq, QuTech):** confinan el espín de un único electrón o hueco en puntos cuánticos litográficos (paso $\\sim 100\\text{ nm}$) sobre heteroestructuras $\\text{Si/SiGe}$ o FD-SOI compatibles con fábricas industriales CMOS. El enriquecimiento isotópico a $^{28}\\text{Si}$ (espín nuclear cero) elimina el baño magnético de $^{29}\\text{Si}$, extendiendo $T_2^*$ más allá de $20\\,\\mu\\text{s}$ y $T_2^{\\text{echo}} > 1\\text{ ms}$. Las puertas de 1 qubit emplean resonancia de espín controlada eléctricamente (**EDSR**) mediante microimanes integrados, y las de 2 qubits modulan simétricamente por voltaje la interacción de intercambio de Heisenberg $J(V_g)\\,\\mathbf{S}_1 \\cdot \\mathbf{S}_2$ en $50 - 200\\text{ ns}$, permitiendo además *hot qubits* a $0.5 - 1.5\\text{ K}$ junto a electrónica cryo-CMOS.\n\n"
                            "**Qubits Topológicos (Microsoft Quantum):** buscan codificar un qubit protegido físicamente en la **paridad fermiónica no local** $i\\gamma_1\\gamma_2$ de cuatro **modos cero de Majorana** (*tetrones*) en nanocables híbridos $\\text{InAs/Al}$ con $\\{\\gamma_i, \\gamma_j\\} = 2\\delta_{ij}$. La lectura interferométrica de paridad acoplando dos extremos del tetron a un punto cuántico de capacitancia cuántica permite trenzado basado en mediciones con supresión exponencial $\\exp(-L/\\xi)$, aunque la ingeniería de materiales enfrenta el reto crítico de distinguir modos topológicos genuinos frente a estados triviales de Andreev inducidos por desorden."
                        ),
                        en=(
                            "**Neutral Atoms (QuEra, Harvard/MIT, Pasqal, Atom Computing):** thousands of identical laser-cooled atoms ($^{87}\\text{Rb}$, $^{171}\\text{Yb}$ at $\\sim 10\\,\\mu\\text{K}$) are captured by optical dipole forces ($U_{\\text{dip}}(\\mathbf{r}) \\propto I(\\mathbf{r})/\\Delta_{\\text{trap}}$) inside 2D/3D **optical tweezer arrays**: a static spatial light modulator (**SLM**) zone serves as storage memory while mobile acousto-optic deflectors (**AOD**) shuttle entire qubit rows and columns coherently in parallel using smooth RF frequency chirps ($\\sim 100 - 200\\,\\mu\\text{s}$ without motional heating or appreciable hyperfine decoherence). Entanglement relies on two-photon laser excitation (such as $5S_{1/2} \\to 6P_{3/2} \\to 70S_{1/2}$ in rubidium) into giant **Rydberg** orbitals ($n \\sim 50 - 70$), whose huge polarizability induces a strong van der Waals dipole-dipole shift $V_{\\text{vdW}}(R) = C_6 / R^6$. Within the **Rydberg blockade radius** $R_b = (C_6 / (\\hbar\\Omega))^{1/6}$ (typically $4 - 10\\,\\mu\\text{m}$), double excitation $|rr\\rangle$ shifts far off resonance ($V_{\\text{vdW}} \\gg \\hbar\\Omega$), implementing native $>99.5\\%$-fidelity `CZ` and multi-control `CCZ` gates in $\\sim 0.3 - 1\\,\\mu\\text{s}$. Parallel block shuttling directly unlocks transversal `CNOT` operations on high-rate **qLDPC** codes, bypassing the 2D Bravyi-Poulin-Terhal geometric locality bound.\n\n"
                            "**Photonics (PsiQuantum, Xanadu):** because photons neither interact directly in vacuum nor pause inside static memory registers, photonic processors adopt **Measurement- and Fusion-Based Quantum Computation (MBQC / FBQC)**. Multiplexed entangled resource states (4- to 6-photon dual-rail path-encoded graph states or continuous-variable bosonic **GKP** *Gottesman-Kitaev-Preskill* grid modes resilient against small quadrature displacement errors) generated on $300\\text{ K}$ silicon-nitride photonic chips enter programmable interferometric Bell-fusion circuits (intrinsic $1/2$ success probability, boostable to $3/4$ with ancillary single photons) terminated by $1 - 4\\text{ K}$ superconducting nanowire single-photon detectors (**SNSPDs**), natively satisfying DiVincenzo criteria 6 and 7 over standard telecom optical fiber.\n\n"
                            "**Silicon Spin Qubits (Intel, Diraq, QuTech):** confine single electron or hole spins inside $\\sim 100\\text{ nm}$-pitch lithographic quantum dots on CMOS-compatible $\\text{Si/SiGe}$ or FD-SOI wafers. Isotopic purification to spin-zero $^{28}\\text{Si}$ eliminates the $^{29}\\text{Si}$ hyperfine nuclear spin bath, pushing $T_2^* > 20\\,\\mu\\text{s}$ and $T_2^{\\text{echo}} > 1\\text{ ms}$. Single-qubit rotations employ electric-dipole spin resonance (**EDSR**) via integrated on-chip micromagnets, while symmetric voltage pulsing modulates Heisenberg exchange $J(V_g)\\,\\mathbf{S}_1 \\cdot \\mathbf{S}_2$ for $50 - 200\\text{ ns}$ two-qubit gates and enables 'hot qubits' operating at $0.5 - 1.5\\text{ K}$ directly beside cryo-CMOS control electronics.\n\n"
                            "**Topological Qubits (Microsoft Quantum):** encode logical information in the **non-local fermion parity** $i\\gamma_1\\gamma_2$ of four **Majorana zero modes** ($\\{\\gamma_i, \\gamma_j\\} = 2\\delta_{ij}$) arranged as **tetrons** in hybrid $\\text{InAs/Al}$ superconducting-semiconducting nanowires. Interferometric parity readout coupling two tetron ends to an adjacent quantum-dot quantum capacitance sensor executes measurement-based braiding with exponential local-noise suppression $\\exp(-L/\\xi)$, though materials engineering must rigorously separate genuine topological Majorana modes from disorder-induced trivial Andreev bound states."
                        ),
                    ),
                    equations=[
                        r"V_{\text{vdW}}(R) = \frac{C_6}{R^6}, \qquad R_b = \left(\frac{C_6}{\hbar\Omega}\right)^{1/6}, \qquad H_{\text{ex}} = J(V_g)\,\mathbf{S}_1 \cdot \mathbf{S}_2",
                        r"\{\gamma_i, \gamma_j\} = 2\delta_{ij}, \qquad P_{12} = i\gamma_1\gamma_2 \in \{\pm 1\} \text{ (Paridad topológica)}",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="3. Auditoría Cuantitativa Cross-Platform: Presupuesto de Ciclos y Compilación No Local en quanta_hw",
                        en="3. Cross-Platform Quantitative Audit: Cycle Budgets & Non-Local Compilation via quanta_hw",
                    ),
                    body=BiText(
                        es=(
                            "Al comparar las seis modalidades sobre un algoritmo cuántico real, ninguna métrica aislada decide la plataforma ganadora. El número máximo de ciclos coherentes $N_{\\text{cycles}} = T_2 / t_{2Q}$ mide cuántas operaciones caben antes de la decoherencia, pero debe normalizarse por la **conectividad efectiva** (el multiplicador de `SWAP`s para circuitos no locales o códigos qLDPC, donde cada `SWAP` cuesta $3\\,\\text{CZ}$ en grafos planos frente a permutación libre de `SWAP`s en QCCD/AOD) y ponderarse frente al **tiempo pared total** del algoritmo:\n"
                            "* **Superconductor típico** ($T_2 = 180\\,\\mu\\text{s}, t_{2Q} = 0.08\\,\\mu\\text{s}$): $2\\,250$ ciclos coherentes en conectividad planar local (`['rz', 'sx', 'x', 'cz']`), ideal para Surface Codes rápidos con tiempos de ronda cercanos al microsegundo.\n"
                            "* **Ion Atrapado QCCD** ($T_2 \\approx 1.5 - 2\\text{ s}, t_{2Q} \\approx 150 - 220\\,\\mu\\text{s}$): $\\sim 6\\,800 - 13\\,300$ ciclos con conectividad all-to-all (`['rx', 'ry', 'rz', 'rxx']`) y fidelidad $>99.85\\%$, aunque el presupuesto incluye latencia de transporte y enfriamiento simpático.\n"
                            "* **Átomo Neutro Rydberg** ($T_2 = 1\\text{ s}, t_{2Q} \\approx 0.5 - 1\\,\\mu\\text{s}$ + movimiento zonal $\\sim 200\\,\\mu\\text{s}$): combina miles de ciclos con **paralelismo masivo transversal**, ejecutando un bloque entero de estabilizadores en un único barrido óptico AOD sin añadir errores de enrutamiento.\n"
                            "* **Espín en Silicio $^{28}\\text{Si}$** ($T_2 \\approx 500\\,\\mu\\text{s}, t_{2Q} = 0.1\\,\\mu\\text{s}$): $5\\,000$ ciclos a escala nanométrica de $100\\text{ nm}$, limitado hoy por acoplamiento a primeros vecinos, diafonía de microimanes y variabilidad de *valleys*.\n\n"
                            "El impacto arquitectónico de la topología se vuelve inmediato cuando compilamos una red estrella no local típica de un chequeo de paridad qLDPC (el qubit $0$ interactuando con cinco socios distantes `5, 2, 4, 1, 3`). En el ejemplo resuelto ejecutamos el experimento directamente dentro del simulador heterogéneo `quanta_hw`: sobre la topología plana `heron_heavy_hex_12q`, el enrutador SABRE debe insertar `SWAP`s adicionales multiplicando los $5$ `CX` lógicos hasta **$11$ compuertas nativas `cz`** (`depth = 25`), degradando la fidelidad GHZ-6 a $\\approx 0.8857$. En contraste, el perfil `ion_qccd_8q` (conectividad completa y conjunto nativo `['rx', 'ry', 'rz', 'rxx']`) compila exactamente **$5$ puertas `rxx`** (`depth = 15`) alcanzando fidelidad GHZ-6 $\\approx 0.9688$, a cambio de un reloj $2Q$ alrededor de $3\\,235\\times$ más lento ($220\\,\\mu\\text{s}$ frente a $68\\text{ ns}$)."
                        ),
                        en=(
                            "Benchmarking all six hardware families on real quantum algorithms reveals why no single isolated figure of merit crowns a universal winner. The raw coherent operation budget $N_{\\text{cycles}} = T_2 / t_{2Q}$ sets the coherence ceiling before decoherence, yet it must be normalized by **effective connectivity** (`SWAP` overhead on non-local circuits or qLDPC codes, where each planar `SWAP` costs $3\\,\\text{CZ}$ gates versus SWAP-free physical permutation in QCCD or AOD arrays) and weighed jointly against total **wall-clock execution time** of the algorithm:\n"
                            "* **Representative Superconducting** ($T_2 = 180\\,\\mu\\text{s}, t_{2Q} = 0.08\\,\\mu\\text{s}$): $2\\,250$ coherent cycles constrained to sparse local planar connectivity (`['rz', 'sx', 'x', 'cz']`), ideal for fast Surface Codes with syndrome round times near one microsecond.\n"
                            "* **Trapped Ion QCCD** ($T_2 \\approx 1.5 - 2\\text{ s}, t_{2Q} \\approx 150 - 220\\,\\mu\\text{s}$): $\\sim 6\\,800 - 13\\,300$ coherent cycles with native all-to-all connectivity (`['rx', 'ry', 'rz', 'rxx']`) and $>99.85\\%$ two-qubit fidelity, though total round budgets must account for ion shuttling and sympathetic cooling latency.\n"
                            "* **Neutral Atom Rydberg** ($T_2 = 1\\text{ s}, t_{2Q} \\approx 0.5 - 1\\,\\mu\\text{s}$ plus $\\sim 200\\,\\mu\\text{s}$ zonal transport): combines thousands of cycles with **massive transversal parallelism**, executing an entire stabilizer block in a single AOD optical sweep without incurring routing errors.\n"
                            "* **Silicon Spin $^{28}\\text{Si}$** ($T_2 \\approx 500\\,\\mu\\text{s}, t_{2Q} = 0.1\\,\\mu\\text{s}$): $5\\,000$ coherent cycles at $100\\text{ nm}$ lithographic pitch, currently bounded by nearest-neighbor exchange coupling, micromagnet crosstalk, and valley-splitting disorder.\n\n"
                            "The architectural impact of topology becomes immediate when compiling a non-local 6-qubit star parity check typical of a qLDPC stabilizer (hub qubit `0` interacting with five distant partners `5, 2, 4, 1, 3`). In the worked example below executed directly inside the heterogeneous `quanta_hw` simulator, `heron_heavy_hex_12q` forces the SABRE router to insert extra `SWAP`s, inflating $5$ logical CNOTs into **$11$ native `cz` gates** (`depth = 25`) and dropping 6-qubit GHZ fidelity to $\\approx 0.8857$. Meanwhile, the `ion_qccd_8q` profile (all-to-all coupling, `['rx', 'ry', 'rz', 'rxx']` native basis) compiles directly into **$5$ native `rxx` gates** (`depth = 15`) reaching GHZ-6 survival $\\approx 0.9688$, trading a $\\sim 3\\,235\\times$ slower 2Q gate clock ($220\\,\\mu\\text{s}$ vs. $68\\text{ ns}$) for higher non-local circuit fidelity."
                        ),
                    ),
                    equations=[
                        r"\text{Fidelidad de bloque QEC} \propto \text{Conectividad} \times \text{Paralelismo} \times \frac{1}{p_{\text{físico}}}, \qquad T_{\text{wall}} = N_L \cdot d \cdot t_{\text{round}}",
                    ],
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Compilación No Local GHZ-6: Heavy-Hex Planar (heron_heavy_hex_12q) vs. QCCD All-to-All (ion_qccd_8q)",
                            en="Worked Example · Non-Local 6Q GHZ Compilation: Planar Heavy-Hex (heron_heavy_hex_12q) vs. All-to-All QCCD (ion_qccd_8q)",
                        ),
                        problem=BiText(
                            es="Compila un circuito estrella GHZ de 6 qubits (5 CNOT desde qubit 0 hacia 5, 2, 4, 1, 3) sobre `heron_heavy_hex_12q` y `ion_qccd_8q` en `quanta_hw`, comparando expansión de puertas 2Q, profundidad, presupuesto T₂/t₂Q y fidelidad ruidosa en AerSimulator.",
                            en="Compile a 6-qubit star GHZ circuit (5 CNOTs from qubit 0 to 5, 2, 4, 1, 3) onto `quanta_hw`'s `heron_heavy_hex_12q` and `ion_qccd_8q` profiles, comparing routed 2Q gate counts, circuit depth, T₂/t₂Q budgets, and noisy AerSimulator fidelity.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Circuito estrella no local tipo estabilizador qLDPC", en="Step 1 · Non-local qLDPC-like star syndrome circuit"),
                                explanation=BiText(
                                    es="Construimos H(0) seguido de cinco CNOT(0 → k) hacia nodos dispersos en el registro, emulando un chequeo de paridad de alto grado.",
                                    en="Build H(0) followed by five CNOT(0 → k) operations across scattered registers, mimicking a high-weight non-local parity check.",
                                ),
                                equation=r"|\text{GHZ}_6\rangle = \frac{1}{\sqrt{2}}(|000000\rangle + |111111\rangle), \qquad 5\text{ CNOT lógicos}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Sobrecarga de enrutamiento planar vs. acoplamiento total QCCD", en="Step 2 · Planar SWAP routing overhead vs. QCCD all-to-all coupling"),
                                explanation=BiText(
                                    es="En `heron_heavy_hex_12q` (grado máximo 3), SABRE expande los 5 CNOT a 11 `cz` (`depth=25`); en `ion_qccd_8q`, el mapa completo permite exactamente 5 `rxx` (`depth=15`).",
                                    en="On `heron_heavy_hex_12q` (max degree 3), SABRE expands the 5 CNOTs into 11 `cz` gates (`depth=25`), whereas `ion_qccd_8q`'s all-to-all map executes exactly 5 `rxx` gates (`depth=15`).",
                                ),
                                equation=r"N_{\text{2Q}}^{\text{Heavy-Hex}} = 11\,\text{CZ} \;\;(\text{depth } 25) \quad \text{vs.} \quad N_{\text{2Q}}^{\text{QCCD}} = 5\,\text{RXX} \;\;(\text{depth } 15)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Simulación ruidosa y compromiso fidelidad vs. tiempo pared", en="Step 3 · Noisy simulation & fidelity vs. wall-clock trade-off"),
                                explanation=BiText(
                                    es="AerSimulator arroja GHZ6_fid ≈ 0.8857 en Heavy-Hex (T₂/t₂Q ≈ 2100) frente a ≈ 0.9688 en QCCD (T₂/t₂Q ≈ 6818), confirmando el contraste entre velocidad en ns y conectividad atómica.",
                                    en="AerSimulator yields GHZ6_fid ≈ 0.8857 on Heavy-Hex (T₂/t₂Q ≈ 2100) versus ≈ 0.9688 on QCCD (T₂/t₂Q ≈ 6818), quantifying the speed-versus-connectivity trade-off.",
                                ),
                                equation=r"F_{\text{GHZ-6}}^{\text{Heron}} \approx 0.886 \;\;(68\,\text{ns/2Q}) \quad \text{vs.} \quad F_{\text{GHZ-6}}^{\text{QCCD}} \approx 0.969 \;\;(220\,\mu\text{s/2Q})",
                            ),
                        ],
                        result=BiText(
                            es="La conectividad todo-con-todo de QCCD ahorra más de la mitad de las puertas 2Q en interacciones no locales y eleva la supervivencia GHZ-6 en +8 puntos porcentuales, aunque su tiempo de puerta 3235× mayor exige algoritmos de menor conteo total de ciclos o códigos qLDPC compactos.",
                            en="QCCD all-to-all connectivity cuts 2Q gate count by more than half on non-local circuits and raises GHZ-6 survival by +8 percentage points, though its 3235× slower gate clock favors compact qLDPC codes and moderate circuit depths.",
                        ),
                        verification_code=(
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit, transpile\n"
                            "from qiskit_aer import AerSimulator\n"
                            "from quanta_hw import get_qpu_profile, build_qpu_coupling_map, build_qpu_noise_model\n\n"
                            "qc = QuantumCircuit(6, 6)\n"
                            "qc.h(0)\n"
                            "for tgt in (5, 2, 4, 1, 3):\n"
                            "    qc.cx(0, tgt)\n"
                            "qc.measure(range(6), range(6))\n\n"
                            "fids = {}\n"
                            "for name, gate2q in (('heron_heavy_hex_12q', 'cz'), ('ion_qccd_8q', 'rxx')):\n"
                            "    prof = get_qpu_profile(name)\n"
                            "    cm = build_qpu_coupling_map(name)\n"
                            "    nm = build_qpu_noise_model(name)\n"
                            "    tqc = transpile(qc, coupling_map=cm, basis_gates=prof['basis_gates'], optimization_level=3, seed_transpiler=42)\n"
                            "    sim = AerSimulator(noise_model=nm)\n"
                            "    counts = sim.run(tqc, shots=1024, seed_simulator=42).result().get_counts()\n"
                            "    ghz_fid = (counts.get('000000', 0) + counts.get('111111', 0)) / 1024.0\n"
                            "    n2q = tqc.count_ops().get(gate2q, 0)\n"
                            "    cycles = (float(np.mean(prof['t2_us'])) * 1000.0) / float(prof['gate_time_2q_ns'])\n"
                            "    fids[name] = ghz_fid\n"
                            "    print(f'{name}: {gate2q}_count={n2q} | depth={tqc.depth()} | T2/t2Q={cycles:.0f} | GHZ6_fid={ghz_fid:.4f}')\n\n"
                            "chart = {'title': 'Non-Local 6Q GHZ: Heavy-Hex vs QCCD', 'labels': list(fids.keys()), 'values': list(fids.values())}\n"
                        ),
                    ),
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
                        es="4. Retos de Escalamiento Real: Erasure Conversion, Pérdida Fotónica, Tiempo Pared y Co-Diseño QEC",
                        en="4. Real Scaling Challenges: Erasure Conversion, Photon Loss, Wall-Clock Time & QEC Co-Design",
                    ),
                    body=BiText(
                        es=(
                            "Al escalar desde decenas hacia millones de qubits físicos para ejecutar algoritmos útiles (química cuántica, factorización), cada arquitectura enfrenta un cuello de botella propio que determina su co-diseño con la corrección de errores:\n"
                            "* **Pérdida de átomos y *Erasure Conversion* en $^{171}\\text{Yb}$ y cavidades dual-rail**: las colisiones con gas residual y la emisión espontánea desde estados Rydberg hacen que $\\sim 0.1 - 1\\%$ de los átomos escapen de las pinzas durante un circuito largo. Si un átomo se pierde en silencio, actúa como un error desconocido. Sin embargo, al diseñar transiciones metaestables en iterbio ($^{171}\\text{Yb}$ $^{3}P_0$) o qubits *dual-rail* en cavidades superconductoras ($\\{|01\\rangle, |10\\rangle\\} \\to |00\\rangle$) de modo que la mayoría de los decaimientos terminen en un estado auxiliar detectable por fluorescencia o sonda sin destruir el resto del registro, el error desconocido se convierte en un **borrado localizado (*erasure*)**. Como el decodificador conoce *dónde* ocurrió la falla, un código de distancia $d$ tolera hasta $d - 1$ borrados frente a solo $\\lfloor(d - 1)/2\\rfloor$ errores de Pauli silenciosos, duplicando prácticamente el exponente de supresión $(p / p_{\\text{th}})^d$ y elevando el umbral tolerante a fallos desde $\\sim 1\\%$ hasta $\\sim 4 - 5\\%$.\n"
                            "* **Pérdida óptica y percolación en FBQC fotónico**: en computación por fusión sobre redes grafo 3D de tipo Raussendorf-Harrington-Goyal, el número de fotones decae exponencialmente con la atenuación en guías de onda y acoplamientos chip-fibra. Para sostener el umbral de percolación del estado grafo de fusión, la eficiencia combinada fuente-interferómetro-SNSPD debe superar $\\sim 90 - 95\\%$ por ciclo ($\\text{pérdida total} < 5 - 10\\%$), exigiendo multiplexación espacial/temporal masiva.\n"
                            "* **Desorden de valles y regla de Rent en Silicio CMOS**: aunque los puntos cuánticos permiten millones de qubits por $\\text{cm}^2$, la rugosidad atómica de la interfaz $\\text{Si/SiGe}$ provoca fluctuaciones locales del desdoblamiento de valle $\\Delta_v$, mientras llevar cables individuales de microondas y compuertas de voltaje a pasos de $100\\text{ nm}$ choca contra la **regla de Rent** del cableado 2D, impulsando arquitecturas con barras cruzadas compartidas y electrónica cryo-CMOS a $1\\text{ K}$.\n"
                            "* **Presupuesto de tiempo pared $T_{\\text{wall}} = N_L \\cdot d \\cdot t_{\\text{round}}$ y sobrecarga física**: para $N_L = 10^6$ ciclos lógicos con distancia $d = 15$, un superconductor ($t_{\\text{round}} \\approx 1\\,\\mu\\text{s}$) completa la ejecución en apenas $15\\text{ s}$ usando Surface Codes locales ($\\sim 450 - 900$ qubits físicos por qubit lógico), mientras un procesador atómico ($t_{\\text{round}} \\approx 200\\,\\mu\\text{s}$) tarda $300\\text{ s}$ pero compensa empleando códigos qLDPC *bivariate bicycle* que comprimen drásticamente el número de qubits físicos necesarios por qubit lógico."
                        ),
                        en=(
                            "Scaling from tens of physical qubits toward millions of qubits for utility-scale fault-tolerant algorithms (quantum chemistry, factoring) exposes distinct hardware bottlenecks that shape hardware-QEC co-design:\n"
                            "* **Atom Loss & Erasure Conversion in $^{171}\\text{Yb}$ and Dual-Rail Cavities**: background vacuum collisions and spontaneous emission from Rydberg levels cause $\\sim 0.1 - 1\\%$ atom loss during deep circuits. If an atom vanishes silently, it acts as an unknown fault. However, engineering $^{171}\\text{Yb}$ $^{3}P_0$ metastable levels or superconducting dual-rail cavities ($\\{|01\\rangle, |10\\rangle\\} \\to |00\\rangle$) so that dominant decays land in an auxiliary state detectable via fluorescence or microwave probe without disturbing the rest of the register converts silent Pauli noise into **located erasures**. Because decoders know *where* the fault occurred, a distance-$d$ code tolerates up to $d - 1$ erasures instead of only $\\lfloor(d - 1)/2\\rfloor$ silent Pauli faults, effectively doubling the logical error suppression exponent toward $(p/p_{\\text{th}})^d$ and lifting fault-tolerant thresholds from $\\sim 1\\%$ to $\\sim 4 - 5\\%$.\n"
                            "* **Optical Insertion Loss & Percolation in Photonic FBQC**: in fusion-based computation over 3D Raussendorf-Harrington-Goyal fusion graphs, photon survival drops exponentially with waveguide attenuation and chip-to-fiber coupling losses. Sustaining the cluster percolation threshold demands $> 90 - 95\\%$ combined source-interferometer-SNSPD efficiency per cycle ($\\text{total loss} < 5 - 10\\%$), driving heavy spatial and temporal multiplexing.\n"
                            "* **Valley Disorder & Rent's Rule in Silicon CMOS**: although quantum dots pack millions of qubits per $\\text{cm}^2$, atomic $\\text{Si/SiGe}$ interface roughness fluctuates local valley splitting $\\Delta_v$, while routing individual nanosecond microwave and voltage-gate lines at $100\\text{ nm}$ pitch confronts **Rent's rule** 2D wiring congestion, motivating shared crossbar addressing and integrated $1\\text{ K}$ cryo-CMOS controllers.\n"
                            "* **Wall-Clock Budget $T_{\\text{wall}} = N_L \\cdot d \\cdot t_{\\text{round}}$ & Physical Overhead**: executing $N_L = 10^6$ sequential logical cycles at code distance $d = 15$ completes in just $15\\text{ s}$ on a $1\\,\\mu\\text{s}$-round superconducting chip running local Surface Codes ($\\sim 450 - 900$ physical qubits per logical qubit), whereas a reconfigurable neutral-atom processor ($t_{\\text{round}} \\approx 200\\,\\mu\\text{s}$) takes $300\\text{ s}$ yet compensates via high-rate bivariate-bicycle qLDPC codes that dramatically compress physical-to-logical qubit overhead."
                        ),
                    ),
                    equations=[
                        r"t_{\text{erasure}} = d - 1 \quad \text{vs.} \quad t_{\text{Pauli}} = \left\lfloor\frac{d - 1}{2}\right\rfloor, \qquad p_{\text{th}}^{\text{erasure}} \approx 4\text{--}5\% \gg p_{\text{th}}^{\text{Pauli}} \approx 1\%",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-erasure-qec",
                        prompt=BiText(
                            es="¿Por qué detectar exactamente qué átomo cayó en una fuga o pérdida (Erasure Error) hace muchísimo más eficiente a QEC que un error de Pauli silencioso?",
                            en="Why does flagging an exact qubit loss/leakage site (Erasure Error) dramatically boost QEC performance over silent Pauli errors?",
                        ),
                        options=[
                            BiText(es="Porque las fugas localizadas nunca alteran los valores propios de los chequeos estabilizadores", en="Because localized qubit erasures never alter the eigenvalues of parity stabilizer checks"),
                            BiText(es="Porque la pérdida física flaggeada reemplaza por completo la destilación de estados mágicos T", en="Because flagged physical loss completely replaces non-Clifford T-state magic distillation"),
                            BiText(es="Porque la conversión a borrado elimina físicamente los errores de lectura óptica en los detectores", en="Because erasure conversion physically eliminates all optical photon-counting readout errors"),
                            BiText(es="Porque el decodificador conoce dónde falló, corrigiendo hasta d−1 borrados", en="Because decoders know fault locations, tolerating up to d−1 erasures"),
                        ],
                        correct_index=3,
                        explanation=BiText(
                            es="En teoría de códigos clásica y cuántica, conocer la posición del error reduce la incógnita a solo el valor/fase, permitiendo corregir hasta d-1 erasures y elevando el umbral de ~1% hasta ~4-5%.",
                            en="Knowing fault locations cuts decoder uncertainty in half, tolerating up to d-1 erasures and boosting thresholds above 4% in Yb neutral atoms and dual-rail cavities.",
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="hardware_compare",
                preset_id="all",
                title=BiText(
                    es="Auditoría Comparativa de las 6 Modalidades Físicas",
                    en="Comparative Audit of All 6 Hardware Modalities",
                ),
                instructions=BiText(
                    es="Filtra las plataformas en el comparador de Hardware y compara qué arquitectura lidera cada eje: fidelidad 2Q, velocidad de reloj, densidad y conectividad.",
                    en="Filter platforms in the Hardware Comparator to identify which architecture leads in 2Q fidelity, clock speed, spatial density, and non-local connectivity.",
                ),
                missions=[
                    LabMission(
                        id="mission-hw-all-compare",
                        title=BiText(
                            es="Misión POE: Empareja cada código QEC con su hardware afín",
                            en="POE Mission: Match Each QEC Family to Its Optimal Hardware",
                        ),
                        poe_predict_prompt=BiText(
                            es="Un código qLDPC de tasa alta exige chequeos de paridad de largo alcance entre qubits distantes. ¿Qué arquitecturas evitan cadenas largas de SWAPs moviendo físicamente los qubits?",
                            en="A high-rate qLDPC code requires non-local parity checks between distant qubits. Which architectures avoid long SWAP chains by physically shuttling qubits?",
                        ),
                        poe_predict_options=[
                            BiText(es="Transmons de acoplamiento fijo en rejilla cuadrada planar", en="Fixed-coupling superconducting transmons on a static 2D grid"),
                            BiText(es="Qubits de espín CMOS cableados rígidamente cada 100 nm", en="Silicon spin dots wired with rigid static 100 nm CMOS interconnects"),
                            BiText(es="Circuitos resonadores cQED sin acopladores sintonizables", en="Static cQED microwave cavities without tunable routing buses"),
                            BiText(es="Átomos neutros con pinzas ópticas e iones atrapados QCCD", en="Neutral atoms with optical tweezers and QCCD trapped ions"),
                        ],
                        poe_predict_correct=3,
                        goal=BiText(
                            es="Filtra y compara las 6 plataformas en el comparador para verificar las diferencias en conectividad, velocidad de puerta y escala espacial.",
                            en="Inspect all 6 platforms in the Hardware Comparator to benchmark connectivity, clock rate, and physical qubit footprint.",
                        ),
                        verify_kind="hardware_explore",
                        verify_params={"min_visited": 3},
                        explain_prompt=BiText(
                            es="Argumenta cómo los criterios de comunicación 6 y 7 de DiVincenzo favorecen a la fotónica y átomos para redes modulares inter-criostato.",
                            en="Explain how DiVincenzo communication criteria 6 and 7 favor photonic interfaces for modular inter-fridge scaling.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-rydberg-qldpc",
                    prompt=BiText(
                        es="¿Por qué los átomos neutros e iones atrapados tienen ventaja natural al implementar códigos qLDPC de largo alcance?",
                        en="Why do neutral atoms and trapped ions hold a natural advantage for long-range qLDPC codes?",
                    ),
                    options=[
                        BiText(es="Porque sus puertas lógicas nativas de 2 qubits tardan menos de un picosegundo sin láseres", en="Because their native two-qubit logic gates execute in under one picosecond without lasers"),
                        BiText(es="Porque el transporte coherente conecta sin cables fijos", en="Because coherent shuttling links non-local pairs"),
                        BiText(es="Porque los registros atómicos carecen totalmente de errores de bit-flip o pérdida de lectura óptica", en="Because atomic registers suffer strictly zero bit-flip gate errors or optical readout loss"),
                        BiText(es="Porque ambas trampas operan a presión atmosférica sin cámaras de vacío ni haces láser ni campos RF", en="Because both traps operate at room pressure without ultra-high vacuum, lasers, or RF fields"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Los códigos qLDPC requieren chequeos entre qubits distantes; el transporte físico coherente (pinzas ópticas o QCCD) evita el costo de cadenas largas de SWAPs en rejillas 2D fijas.",
                        en="qLDPC parity checks require non-local connections; coherent physical shuttling (tweezers or QCCD) avoids long 2D SWAP chains.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Teorema BPT): ¿Por qué la conectividad fija 2D de vecinos cercanos penaliza códigos qLDPC modernos de alta tasa frente al transporte físico?",
                        en="Tier 2 (BPT bound): Why do fixed 2D nearest-neighbor couplers penalize high-rate qLDPC codes compared to physical qubit shuttling?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque los códigos topológicos bidimensionales obligan a usar tres ancillas físicas por cada plaqueta local cuadrada",
                            en="Because 2D topological codes mandate three physical ancillas per local square plaquette stabilizer check",
                        ),
                        BiText(
                            es="Por el teorema BPT: incrustar chequeos qLDPC de largo alcance en un plano 2D estático exige largas cadenas SWAP que degradan fidelidad",
                            en="By the BPT bound, embedding long-range qLDPC stabilizer checks in a static 2D grid incurs heavy SWAP overhead",
                        ),
                        BiText(
                            es="Porque las trampas de iones y átomos neutros carecen de rotaciones de microondas compatibles con Surface Codes",
                            en="Because trapped ions and neutral atoms lack microwave pulses needed for planar Surface Codes",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="La reconfiguración coherente con pinzas ópticas o zonas QCCD acerca directamente cualquier par (q_i, q_j) burlando la cota geométrica local 2D.",
                        en="Optical tweezers and QCCD ion shuttling establish dynamical all-to-all links with minimal decoherence, bypassing 2D geometric limits.",
                    ),
                ),
                QuizQuestion(
                    id="q2-silicon-advantage",
                    prompt=BiText(
                        es="¿Cuál es el mayor atractivo estratégico de los qubits de espín en silicio?",
                        en="What is the primary strategic advantage of silicon spin qubits?",
                    ),
                    options=[
                        BiText(es="Conectividad óptica directa por satélite a temperatura ambiente sin criogenia ni cables", en="Direct room-temperature satellite fiber connectivity natively without cryogenics or wires"),
                        BiText(es="Fidelidad 2Q de 99.9999% ya demostrada experimentalmente a escala de diez mil qubits lógicos", en="Proven 99.9999% two-qubit gate fidelity already demonstrated at ten-thousand-qubit scale"),
                        BiText(es="Densidad extrema (~100 nm) y compatibilidad con fábricas CMOS", en="Ultra-high density (~100 nm) and compatibility with CMOS fabs"),
                        BiText(es="Ausencia completa de campos magnéticos, ruido 1/f de carga, valles o control por microondas", en="Complete freedom from magnetic fields, 1/f charge noise, valley splitting, or microwaves"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Su paso nanométrico (~100 nm) sobre ²⁸Si isotópicamente puro y su base industrial CMOS permiten empaquetar millones de qubits por cm² junto a electrónica cryo-CMOS a ~1 K.",
                        en="Nanometer footprints (~100 nm) on isotopically pure ²⁸Si unlock massive CMOS integration alongside ~1 K cryo-CMOS control electronics.",
                    ),
                ),
                QuizQuestion(
                    id="q3-ion-qccd",
                    prompt=BiText(
                        es="¿Qué resuelve la arquitectura modular QCCD (Quantum Charge-Coupled Device) frente a meter 200 iones en una sola cadena lineal rígida?",
                        en="What bottleneck does modular QCCD shuttling solve compared to trapping 200 ions in a single long chain?",
                    ),
                    options=[
                        BiText(es="Evita congestión de modos fonónicos moviendo grupos a zonas de puerta", en="Avoids vibrational mode crowding by shuttling small ion groups"),
                        BiText(es="Elimina por completo las bombas de ultra alto vacío operando establemente a presión atmosférica", en="Eliminates ultra-high vacuum pumping completely by operating reliably at atmospheric room pressure"),
                        BiText(es="Convierte físicamente los iones cargados en átomos neutros sin carga eléctrica para evitar repulsión", en="Neutralizes charged ions dynamically into neutral optical arrays to cancel Coulomb repulsion"),
                        BiText(es="Reduce el tiempo de cada puerta de microsegundos a femtosegundos mediante acopladores Josephson", en="Shortens every two-qubit gate from microseconds down to femtoseconds using Josephson couplers"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="En cadenas de >20-30 iones los 3N modos fonónicos se apilan espectralmente; QCCD transporta grupos de 2-4 iones a zonas de interacción limpias con enfriamiento simpático.",
                        en="Long ion strings suffer 3N spectral mode crowding; QCCD shuttles small ion groups into isolated interaction zones paired with sympathetic cooling.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Física vibracional): Al pasar de N = 4 a N = 200 iones en una trampa lineal única, ¿qué le ocurre al espectro de modos fonónicos y cómo responde QCCD?",
                        en="Tier 2 (Vibrational physics): Scaling a single linear trap from N = 4 to N = 200 ions, what happens to the phonon spectrum and how does QCCD solve it?",
                    ),
                    tier2_options=[
                        BiText(
                            es="La brecha de energía entre el primer y segundo modo crece proporcionalmente a N², acelerando la puerta Mølmer-Sørensen",
                            en="The frequency spacing between normal modes grows as N², making Mølmer-Sørensen gates exponentially faster",
                        ),
                        BiText(
                            es="Los modos transversales desaparecen por simetría cilíndrica, dejando únicamente un modo colectivo centro-de-masa",
                            en="Transverse vibrational modes vanish by cylindrical symmetry, leaving only a single collective center-of-mass mode",
                        ),
                        BiText(
                            es="Los 3N modos se comprimen espectralmente generando diafonía; QCCD opera sobre cristales locales pequeños y re-enfría por simpatía",
                            en="The 3N modes crowd spectrally causing off-resonant crosstalk; QCCD gates small crystals and applies sympathetic cooling",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="Mantener cristales pequeños (2-4 iones) en la zona de puerta conserva modos bien separados mientras el enfriamiento simpático disipa el calor de transporte.",
                        en="Keeping 2-4 ion crystals inside gate zones preserves clean mode separation while sympathetic cooling removes shuttling heating.",
                    ),
                ),
                QuizQuestion(
                    id="q4-photonics-fbqc",
                    prompt=BiText(
                        es="¿En qué modelo se basan empresas fotónicas como PsiQuantum o Xanadu ya que los fotones no interactúan directamente entre sí?",
                        en="Which computational model do photonic builders (PsiQuantum, Xanadu) use since photons do not directly collide?",
                    ),
                    options=[
                        BiText(es="Resonadores Josephson criogénicos integrados sobre obleas de aluminio enfriadas a 15 mK", en="Cryogenic superconducting Josephson resonators fabricated on aluminum wafers cooled to 15 mK"),
                        BiText(es="Bloqueo dipolar de Rydberg disparado con haces láser focalizados en pinzas ópticas", en="Dipole-dipole Rydberg blockade induced by focused laser tweezers across cold neutral-atom arrays"),
                        BiText(es="Interacción de intercambio de Heisenberg controlada por compuertas de voltaje en silicio CMOS", en="Voltage-tuned Heisenberg spin-exchange gates patterned in nanometer CMOS silicon quantum dots"),
                        BiText(es="MBQC / FBQC: fusionando estados recurso ópticos con divisores + SNSPDs", en="MBQC / FBQC: fusing optical resource states via beam splitters + SNSPDs"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Se generan pequeños estados grafo entrelazados (estados recurso) y el cómputo avanza ejecutando mediciones de Bell (fusión lineal) sobre ellos hacia detectores SNSPD.",
                        en="Small entangled resource states are multiplexed and fused via linear-optical Bell measurements terminated by SNSPD photon counters.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Presupuesto de fusión): ¿Cuál es el mayor obstáculo físico que limita la escalabilidad de FBQC frente a chips fotónicos a 300 K?",
                        en="Tier 2 (Fusion budget): What is the decisive physical bottleneck limiting FBQC scalability despite 300 K photonic interferometers?",
                    ),
                    tier2_options=[
                        BiText(
                            es="La pérdida de fotones en acoplamientos chip-fibra y la naturaleza probabilística (1/2) de la fusión lineal exigen pérdidas totales < 5-10%",
                            en="Chip-to-fiber photon insertion loss combined with probabilistic (1/2) linear Bell fusion demands < 5-10% total loss",
                        ),
                        BiText(
                            es="El efecto túnel de pares de Cooper dentro de las guías de nitruro de silicio a temperatura ambiente destruye la polarización",
                            en="Cooper-pair tunneling inside room-temperature silicon-nitride waveguides scrambles photon polarization",
                        ),
                        BiText(
                            es="Los fotones en fibra óptica sufren relajación térmica longitudinal T₁ idéntica a los electrones en silicio",
                            en="Optical photons inside telecom fibers suffer longitudinal thermal T₁ decay identical to silicon electron spins",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Sin acoplamiento directo fotón-fotón, la fusión lineal falla la mitad de las veces sin refuerzo y cada decibelio de pérdida óptica destruye aristas del estado grafo.",
                        en="Without direct photon-photon nonlinearity, unboosted linear fusion succeeds with probability 1/2 and optical loss directly erases cluster edges.",
                    ),
                ),
                QuizQuestion(
                    id="q5-rydberg-blockade",
                    prompt=BiText(
                        es="¿Qué fenómeno físico implementa puertas nativas CZ de 2 qubits en arreglos de átomos neutros?",
                        en="Which physical mechanism implements native 2-qubit CZ gates in neutral-atom arrays?",
                    ),
                    options=[
                        BiText(es="Efecto túnel cuántico coherente de pares de Cooper sobre barreras delgadas de óxido de aluminio", en="Coherent Cooper-pair tunneling across thin oxidized aluminum Josephson tunnel barriers"),
                        BiText(es="Bloqueo de Rydberg: interacción dipolo impide doble excitación vecina", en="Rydberg blockade: dipole shift blocks neighboring double excitation"),
                        BiText(es="Fusión probabilística de pares de fotones idénticos en divisores de haz lineales 50/50", en="Probabilistic fusion of indistinguishable single-photon pairs on 50/50 linear beam splitters"),
                        BiText(es="Trenzado no abeliano por medición conjunta de paridad de Majorana en nanocables híbridos", en="Non-Abelian measurement-based braiding of Majorana parity modes in hybrid nanowires"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="El corrimiento dipolar V_vdW = C₆/R⁶ dentro del radio de bloqueo R_b suprime la doble excitación |rr⟩, imprimiendo una fase controlada π en puertas nativas CZ y CCZ.",
                        en="Within the blockade radius R_b, V_vdW = C₆/R⁶ suppresses |rr⟩ double excitation, yielding fast native CZ (and native CCZ) gates.",
                    ),
                ),
                QuizQuestion(
                    id="q6-hw-topological-parity",
                    prompt=BiText(
                        es="En una arquitectura de qubits topológicos basados en tetrones de Majorana (Microsoft), ¿cómo se protege físicamente la información y cuál es su principal desafío experimental?",
                        en="In Majorana tetron topological qubits (Microsoft), how is information physically protected and what remains the primary experimental challenge?",
                    ),
                    options=[
                        BiText(es="Se codifica en espines nucleares de ²⁹Si a 300 K; el reto es evitar la radiación térmica infrarroja de la oblea", en="Encoded in ²⁹Si nuclear spins at 300 K; the challenge is preventing infrared thermal wafer radiation"),
                        BiText(es="Se codifica en modos fonónicos de una cadena de 200 iones; el reto es eliminar la gravedad terrestre sobre los electrodos", en="Encoded in phonon modes of a 200-ion chain; the challenge is canceling Earth's gravity on RF electrodes"),
                        BiText(es="Paridad no local iγ₁γ₂; el reto es distinguirla de estados de Andreev", en="Non-local parity iγ₁γ₂; challenge is distinguishing Andreev states"),
                        BiText(es="Se codifica en niveles armónicos equiespaciados de un circuito LC lineal; el reto es evitar el acoplamiento capacitivo", en="Encoded in equally spaced harmonic levels of a linear LC tank; the challenge is removing capacitive coupling"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Los modos de Majorana almacenan paridad fermiónica no local exponencialmente protegida (~e^{-L/ξ}), pero el desorden en nanocables InAs/Al produce estados triviales de Andreev que imitan firmas de sesgo cero.",
                        en="Majorana zero modes store non-local fermion parity protected as ~e^{-L/ξ}, yet nanowire disorder creates trivial Andreev bound states mimicking zero-bias conductance signatures.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-hw-rydberg-blockade-radius",
                    prompt=BiText(
                        es="Un arreglo de átomos neutros acopla el estado fundamental al nivel de Rydberg con coeficiente de van der Waals $C_6 / (2\\pi) = {c6_val}\\text{{ GHz}}\\cdot\\mu\\text{{m}}^6$ y frecuencia de Rabi $\\Omega / (2\\pi) = {omega_mhz}\\text{{ MHz}}$. Calcula el radio de bloqueo de Rydberg $R_b = \\left(\\frac{{1000\\,C_6/(2\\pi)}}{{\\Omega/(2\\pi)}}\\right)^{{1/6}}$ en micrómetros ($\\mu\\text{{m}}$).",
                        en="A neutral-atom tweezer array drives the Rydberg transition with van der Waals coefficient $C_6 / (2\\pi) = {c6_val}\\text{{ GHz}}\\cdot\\mu\\text{{m}}^6$ and Rabi frequency $\\Omega / (2\\pi) = {omega_mhz}\\text{{ MHz}}$. Compute the Rydberg blockade radius $R_b = \\left(\\frac{{1000\\,C_6/(2\\pi)}}{{\\Omega/(2\\pi)}}\\right)^{{1/6}}$ in micrometers ($\\mu\\text{{m}}$).",
                    ),
                    unit="um",
                    numeric_answer=5.0,
                    tolerance=0.05,
                    formula_hint=BiText(
                        es="$R_b = \\left(\\frac{{1000 \\cdot {c6_val}}}{{{omega_mhz}}}\\right)^{{1/6}}$ en $\\mu\\text{{m}}$",
                        en="$R_b = \\left(\\frac{{1000 \\cdot {c6_val}}}{{{omega_mhz}}}\\right)^{{1/6}}$ in $\\mu\\text{{m}}$",
                    ),
                    explanation=BiText(
                        es="Convirtiendo $C_6/(2\\pi)$ a $\\text{{MHz}}\\cdot\\mu\\text{{m}}^6$ multiplicando por $1000$, evaluamos $(1000 \\cdot {c6_val} / {omega_mhz})^{{1/6}}\\,\\mu\\text{{m}}$.",
                        en="Converting $C_6/(2\\pi)$ to $\\text{{MHz}}\\cdot\\mu\\text{{m}}^6$ by multiplying by $1000$, evaluate $(1000 \\cdot {c6_val} / {omega_mhz})^{{1/6}}\\,\\mu\\text{{m}}$.",
                    ),
                    variants=[
                        NumericVariant(params={"c6_val": 500, "omega_mhz": 32}, numeric_answer=5.0),
                        NumericVariant(params={"c6_val": 466.56, "omega_mhz": 10}, numeric_answer=6.0),
                        NumericVariant(params={"c6_val": 1000, "omega_mhz": 1}, numeric_answer=10.0),
                    ],
                ),
                NumericQuestion(
                    id="num-hw-ms-gate-time",
                    prompt=BiText(
                        es="Una compuerta entrelazante Mølmer-Sørensen $\\text{{RXX}}(\\pi/2)$ opera con parámetro de Lamb-Dicke $\\eta = {eta_ld}$, frecuencia de Rabi de portadora $f_R = \\Omega/(2\\pi) = {fr_khz}\\text{{ kHz}}$ y cierra exactamente $K = {k_loops}$ bucles en el espacio de fases fonónico. Calcula la duración óptima de puerta $t_g = \\frac{{1000\\,\\sqrt{{K}}}}{{2\\,\\eta\\,f_R}}$ en microsegundos ($\\mu\\text{{s}}$).",
                        en="A Mølmer-Sørensen $\\text{{RXX}}(\\pi/2)$ entangling gate operates with Lamb-Dicke parameter $\\eta = {eta_ld}$, carrier Rabi frequency $f_R = \\Omega/(2\\pi) = {fr_khz}\\text{{ kHz}}$, and closes exactly $K = {k_loops}$ phase-space loops. Compute the optimal gate duration $t_g = \\frac{{1000\\,\\sqrt{{K}}}}{{2\\,\\eta\\,f_R}}$ in microseconds ($\\mu\\text{{s}}$).",
                    ),
                    unit="us",
                    numeric_answer=100.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$t_g(\\mu\\text{{s}}) = \\frac{{1000\\,\\sqrt{{K}}}}{{2\\,\\eta\\,f_R(\\text{{kHz}})}}$",
                        en="$t_g(\\mu\\text{{s}}) = \\frac{{1000\\,\\sqrt{{K}}}}{{2\\,\\eta\\,f_R(\\text{{kHz}})}}$",
                    ),
                    explanation=BiText(
                        es="Imponiendo $\\Theta(t_g) = \\pi/2$ y $\\delta t_g = 2\\pi K$, resulta $t_g = 1000 \\cdot \\sqrt{{{k_loops}}} / (2 \\cdot {eta_ld} \\cdot {fr_khz})\\,\\mu\\text{{s}}$.",
                        en="Enforcing $\\Theta(t_g) = \\pi/2$ and $\\delta t_g = 2\\pi K$ yields $t_g = 1000 \\cdot \\sqrt{{{k_loops}}} / (2 \\cdot {eta_ld} \\cdot {fr_khz})\\,\\mu\\text{{s}}$.",
                    ),
                    variants=[
                        NumericVariant(params={"eta_ld": 0.05, "fr_khz": 100, "k_loops": 1}, numeric_answer=100.0),
                        NumericVariant(params={"eta_ld": 0.10, "fr_khz": 125, "k_loops": 1}, numeric_answer=40.0),
                        NumericVariant(params={"eta_ld": 0.05, "fr_khz": 125, "k_loops": 4}, numeric_answer=160.0),
                    ],
                ),
                NumericQuestion(
                    id="num-hw-logical-wallclock",
                    prompt=BiText(
                        es="Un algoritmo tolerante a fallos requiere $N_L = {n_cycles}$ ciclos lógicos secuenciales sobre un código QEC de distancia $d = {d_code}$, donde cada ronda de extracción de síndrome dura $t_{{\\text{{round}}}} = {t_round_us}\\,\\mu\\text{{s}}$. Calcula el tiempo pared total $T_{{\\text{{wall}}}} = N_L \\cdot d \\cdot t_{{\\text{{round}}}} \\times 10^{{-6}}$ en segundos.",
                        en="A fault-tolerant algorithm requires $N_L = {n_cycles}$ sequential logical clock cycles on a distance-$d = {d_code}$ QEC code whose single syndrome extraction round lasts $t_{{\\text{{round}}}} = {t_round_us}\\,\\mu\\text{{s}}$. Compute the total wall-clock runtime $T_{{\\text{{wall}}}} = N_L \\cdot d \\cdot t_{{\\text{{round}}}} \\times 10^{{-6}}$ in seconds.",
                    ),
                    unit="s",
                    numeric_answer=15.0,
                    tolerance=0.1,
                    formula_hint=BiText(
                        es="$T_{{\\text{{wall}}}} = N_L \\cdot d \\cdot t_{{\\text{{round}}}} \\times 10^{{-6}}\\text{{ s}}$",
                        en="$T_{{\\text{{wall}}}} = N_L \\cdot d \\cdot t_{{\\text{{round}}}} \\times 10^{{-6}}\\text{{ s}}$",
                    ),
                    explanation=BiText(
                        es="Multiplicando ${n_cycles} \\cdot {d_code} \\cdot {t_round_us} \\times 10^{{-6}}$ obtenemos directamente el tiempo pared lógico en segundos.",
                        en="Multiplying ${n_cycles} \\cdot {d_code} \\cdot {t_round_us} \\times 10^{{-6}}$ directly yields the logical wall-clock runtime in seconds.",
                    ),
                    variants=[
                        NumericVariant(params={"n_cycles": 1000000, "d_code": 15, "t_round_us": 1.0}, numeric_answer=15.0),
                        NumericVariant(params={"n_cycles": 100000, "d_code": 15, "t_round_us": 200.0}, numeric_answer=300.0),
                        NumericVariant(params={"n_cycles": 10000, "d_code": 11, "t_round_us": 1000.0}, numeric_answer=110.0),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Logical Quantum Processor Based on Reconfigurable Atom Arrays",
                    authors_or_org="D. Bluvstein et al. / Harvard & QuEra (Nature)",
                    year=2024,
                    url="https://www.nature.com/articles/s41586-023-06927-3",
                ),
                Reference(
                    title="A Race-Track Trapped-Ion Quantum Processor (Quantinuum H2 QCCD)",
                    authors_or_org="S. A. Moses et al. / Quantinuum (PRX)",
                    year=2023,
                    url="https://journals.aps.org/prx/abstract/10.1103/PhysRevX.13.041052",
                ),
                Reference(
                    title="Interferometric single-shot parity measurement in InAs-Al hybrid devices",
                    authors_or_org="Microsoft Azure Quantum (Nature)",
                    year=2025,
                    url="https://www.nature.com/articles/s41586-024-08445-2",
                ),
            ],
            tags=["trapped-ions", "neutral-atoms", "photonics", "silicon-spin", "topological"],
        ),
    ],
)
