"""Specialization 2: Quantum Hardware & Experimental Physics."""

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
                    es="Comparar el rol de Google Willow (Surface Code bajo umbral) e IBM Heron/Nighthawk (acopladores sintonizables) y traducir T2/topología al presupuesto del software.",
                    en="Compare Google Willow (below-threshold Surface Code) and IBM Heron/Nighthawk (tunable couplers), translating T2 and topology into software gate budgets.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Los 5+2 Criterios de DiVincenzo y el Átomo Artificial Superconductor",
                        en="1. The 5+2 DiVincenzo Criteria & the Artificial Superconducting Atom",
                    ),
                    body=BiText(
                        es="Antes de construir un chip, toda plataforma debe superar los **5 criterios de cómputo de DiVincenzo** (1: sistema escalable de qubits bien caracterizados; 2: inicialización fiable en $|0\\cdots 0\\rangle$; 3: tiempo de coherencia $T_2$ muy superior al tiempo de puerta $t_{\\text{gate}}$; 4: conjunto universal de puertas; 5: medición individual específica por qubit) más **2 criterios de comunicación** (6: interconversión entre qubits estacionarios y voladores/fotónicos; 7: transmisión fiel entre nodos distantes).\n\nEn **qubits superconductores**, un circuito LC lineal tiene niveles equiespaciados $\\hbar\\omega$, de modo que un pulso excitaría $|0\\rangle\\to|1\\rangle\\to|2\\rangle\\dots$ sin control. Reemplazando la inductancia lineal por una **unión Josephson** (efecto túnel no disipativo de pares de Cooper), obtenemos un potencial cosenoidal anarmónico donde $\\omega_{01} \\neq \\omega_{12}$ (~4–6 GHz, anarmonicidad ~−200 MHz en **transmon**). El chip se enfría a ~15 mK en un criostato de dilución para satisfacer $k_B T \\ll \\hbar\\omega_{01}$.",
                        en="Any candidate quantum hardware must satisfy **DiVincenzo's 5 computational criteria** (1: scalable, well-characterized physical qubits; 2: reliable reset to $|0\\cdots 0\\rangle$; 3: long coherence $T_2$ far exceeding gate duration $t_{\\text{gate}}$; 4: universal gate set; 5: qubit-specific measurement) plus **2 networking criteria** (6: coherent stationary-to-flying photon interconversion; 7: faithful transmission between remote QPUs).\n\nIn **superconducting circuits**, an ideal linear LC resonator has uniformly spaced energy levels $\\hbar\\omega$, so microwave pulses would pump $|0\\rangle\\to|1\\rangle\\to|2\\rangle\\dots$ indiscriminately. Replacing the inductor with a **Josephson junction** (nonlinear Cooper-pair tunneling) creates an anharmonic cosine potential separating $\\omega_{01} \\neq \\omega_{12}$ (~4–6 GHz with ~−200 MHz anharmonicity in **transmons**). Dilution refrigerators cool chips to ~15 mK so thermal fluctuations satisfy $k_B T \\ll \\hbar\\omega_{01}$.",
                    ),
                    equations=[
                        r"H = 4 E_C (n - n_g)^2 - E_J \cos\varphi, \quad E_J / E_C \gg 1 \text{ (Régimen Transmon)}",
                        r"\text{Criterio 3 (Presupuesto de puertas): } N_{\text{ops}} \lesssim \frac{T_2}{t_{\text{2Q}}} \sim \frac{100\,\mu\text{s}}{50\,\text{ns}} \approx 2000",
                    ],
                    callout=BiText(
                        es="Estado del arte 2025-2026: IBM migró de acoplamiento fijo (crosstalk ZZ alto) a acopladores sintonizables en Heron/Nighthawk; Google demostró con Willow (105 qubits) supresión exponencial Λ≈2.14 de error lógico al escalar d=3 → 5 → 7.",
                        en="2025–2026 frontier: IBM transitioned from fixed cross-resonance to tunable couplers in Heron/Nighthawk; Google's 105-qubit Willow demonstrated Λ≈2.14 exponential logical error suppression across d=3 → 5 → 7.",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Lectura cQED, Fluxonium y Puente para Ingenieros de Software",
                        en="2. Dispersive cQED Readout, Fluxonium & the Software-Engineer Bridge",
                    ),
                    body=BiText(
                        es="¿Cómo medimos sin destruir el chip? Acoplando dispersivamente cada qubit a un resonador de microondas (**cQED**): la frecuencia del resonador se corre en $\\pm \\chi$ según $|0\\rangle$ vs. $|1\\rangle$. Los chips actuales emplean **acopladores sintonizables** que apagan la interacción en reposo casi a cero, mientras **Fluxonium** supera coherencias de 1 ms.\n\n**Puente para Software Engineers — ¿Por qué importa esto al programar en Qiskit?**\n1) **Puerta nativa `cz` vs `ecr` vs `rzz`**: tu código usa `qc.cx()`, pero un transmon con acopladores sintonizables ejecuta `cz` nativamente —transpilar con `basis_gates` adecuados evita puertas `H` redundantes.\n2) **Topología plana (Heavy-Hex / Square Grid)**: los enlaces de microondas limitan cada qubit a 2–4 vecinos; el enrutamiento SABRE inserta SWAPs costosos.\n3) **Latencia T2 vs `if_test`**: las mediciones y decodificaciones clásicas (~500 ns) consumen presupuesto real del tiempo $T_2$.",
                        en="In **circuit QED (cQED)**, a microwave resonator shifts resonant frequency by $\\pm \\chi$ conditioned on $|0\\rangle$ vs. $|1\\rangle$, enabling rapid non-demolition readout. Chips deploy **tunable couplers** to turn off idle $ZZ$ crosstalk, while **Fluxonium** pushes coherence past 1 ms.\n\n**Software-Engineer Bridge — Why does physics dictate Qiskit compilation?**\n1) **Native ISA (`cz` vs `ecr` vs `rzz`)**: logical `qc.cx()` lowers differently depending on tunable vs. fixed couplers; matching target `basis_gates` cancels neighboring Hadamards.\n2) **2D Planar Coupling (Heavy-Hex / Grid)**: planar wiring caps connectivity at degree 2–4, making SWAP-aware SABRE routing decisive.\n3) **Timing Budgets ($T_2$ vs `if_test`)**: mid-circuit readout + classical FPGA latency (~500 ns) eat directly into finite $T_2$ budgets.",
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
                        verify_kind="manual_poe",
                        verify_params={"tab": "superconducting"},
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
                        BiText(es="Para operar establemente a temperatura ambiente (300 K) sin dilución", en="To operate reliably at room temperature (300 K) without cooling"),
                        BiText(es="Para emitir fotones ópticos coherentes directamente sobre fibra", en="To emit optical telecom photons directly into optical fibers"),
                        BiText(es="Para crear anarmonicidad y separar la frecuencia |0⟩→|1⟩ de |1⟩→|2⟩", en="To add anharmonicity so ω₀₁(|0⟩→|1⟩) separates cleanly from ω₁₂(|1⟩→|2⟩)"),
                        BiText(es="Para suprimir la lectura dispersiva eliminando resonadores cQED", en="To bypass dispersive cQED readout via direct DC probing"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Sin no-linealidad, el espectro armónico impediría direccionar solo los dos estados del qubit sin poblar |2⟩, |3⟩...",
                        en="Without nonlinearity, equally spaced levels prevent isolating a two-level computational subspace.",
                    ),
                ),
                QuizQuestion(
                    id="q2-sc-tradeoff",
                    prompt=BiText(
                        es="¿Cuál es la principal ventaja y el principal cuello de botella de los qubits superconductores?",
                        en="What are the primary strength and primary bottleneck of superconducting qubits?",
                    ),
                    options=[
                        BiText(es="Puertas rápidas (ns) vs. cableado criogénico a ~15 mK y conectividad local", en="Nanosecond gates vs. ~15 mK cryogenic cabling density & planar connectivity"),
                        BiText(es="Coherencia natural de minutos vs. puertas de varios segundos por ciclo", en="Minute-long bare coherence vs. multi-second two-qubit gate cycles"),
                        BiText(es="Conectividad todo-con-todo sin cables vs. pérdida rápida de átomos", en="Native all-to-all connectivity vs. stochastic background atom loss"),
                        BiText(es="Operación libre de criostatos vs. ausencia de rotaciones de 1 qubit", en="Cryogen-free chip operation vs. absence of arbitrary 1Q rotations"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Los superconductores lideran en velocidad de reloj (decenas de ns), pero requieren cableado coaxial hasta mK y conectividad restringida.",
                        en="Superconductors lead in gate clock speed (tens of ns) but face cryogenic cabling limits and local 2D connectivity.",
                    ),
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
                    es="Comprender las puertas Mølmer-Sørensen en arquitectura QCCD y el bloqueo de Rydberg en pinzas ópticas.",
                    en="Understand Mølmer–Sørensen gates in QCCD ion traps and Rydberg blockade in optical tweezer arrays.",
                ),
                BiText(
                    es="Evaluar qué hardware encaja mejor con códigos qLDPC vs. Surface Codes vs. MBQC fotónico.",
                    en="Evaluate which hardware modalities best match qLDPC codes vs. Surface Codes vs. photonic MBQC.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Iones Atrapados y Átomos Neutros: Conectividad Reconfigurable",
                        en="1. Trapped Ions & Neutral Atoms: Reconfigurable Connectivity",
                    ),
                    body=BiText(
                        es="Los **iones atrapados** (Quantinuum Helios/H2) almacenan información en átomos idénticos suspendidos en vacío mediante campos electromagnéticos. Usando transporte físico (**QCCD**), cualquier par de iones puede acercarse a una zona de interacción para ejecutar puertas **Mølmer-Sørensen** de 2 qubits con fidelidades $>99.9\\%$, aunque a velocidades de microsegundos. Por su parte, los **átomos neutros** (QuEra / Harvard) atrapan miles de átomos de Rb o Yb en rejillas dinámicas de haces láser (**pinzas ópticas**) y los entrelazan mediante el **bloqueo de Rydberg**, permitiendo mover físicamente bloques enteros en paralelo para aplicar puertas transversales sobre códigos qLDPC.",
                        en="**Trapped ions** (Quantinuum Helios/H2) store information in identical atomic ions suspended by electromagnetic traps in ultra-high vacuum. Via physical ion shuttling (**QCCD**), arbitrary qubit pairs meet in interaction zones for **Mølmer–Sørensen** 2Q gates exceeding $>99.9\\%$ fidelity at microsecond clock speeds. Meanwhile, **neutral atoms** (QuEra / Harvard) hold thousands of Rb or Yb atoms inside programmable **optical tweezers**, entangling via **Rydberg blockade** and shuttling whole logical blocks simultaneously to execute transversal gates on qLDPC architectures.",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Fotónica, Espines en Silicio y Qubits Topológicos",
                        en="2. Photonics, Silicon Spins & Topological Qubits",
                    ),
                    body=BiText(
                        es="La **fotónica** (PsiQuantum, Xanadu) ejecuta computación basada en mediciones y fusión de estados recurso (**FBQC/MBQC**) con chips ópticos integrados operando a temperatura ambiente (300 K) conectados a detectores superconductores SNSPD a ~2 K. Los **espines en silicio** (Intel, Diraq) aprovechan la litografía industrial CMOS nanométrica (~100 nm entre qubits) con operación tolerante hasta ~1 K cerca de electrónica criogénica de control. Finalmente, los **qubits topológicos** buscan codificar paridad no local en modos cero de Majorana para suprimir errores exponencialmente desde la física misma de la materia.",
                        en="**Photonic** platforms (PsiQuantum, Xanadu) implement fusion-based and measurement-based computation (**FBQC/MBQC**) using integrated room-temperature photonic chips coupled to superconducting SNSPD detectors near ~2 K. **Silicon spin qubits** (Intel, Diraq) exploit commercial nanometer CMOS fabrication (~100 nm qubit pitch) operating at warmer ~1 K stages right next to cryo-CMOS controllers. Finally, **topological qubits** pursue non-local parity encoding via Majorana zero modes to suppress local decoherence at the physical material level.",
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
                        verify_kind="manual_poe",
                        verify_params={"tab": "all"},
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
                        BiText(es="Porque sus puertas lógicas de 2 qubits tardan menos de 1 picosegundo", en="Because their native two-qubit gates execute in under 1 picosecond"),
                        BiText(es="Porque el transporte físico coherente (pinzas / QCCD) conecta sin cables fijos", en="Because coherent physical shuttling (tweezers / QCCD) links non-local pairs"),
                        BiText(es="Porque carecen totalmente de errores de bit-flip o pérdida de lectura", en="Because atomic registers suffer strictly zero gate or readout errors"),
                        BiText(es="Porque operan sin cámaras de vacío ni haces láser ni campos RF", en="Because these traps function without ultra-high vacuum or lasers"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Los códigos qLDPC requieren chequeos entre qubits distantes; el transporte físico coherente evita el costo de cadenas largas de SWAPs en rejillas 2D fijas.",
                        en="qLDPC parity checks require non-local connections; physical qubit shuttling avoids long 2D SWAP chains.",
                    ),
                ),
                QuizQuestion(
                    id="q2-silicon-advantage",
                    prompt=BiText(
                        es="¿Cuál es el mayor atractivo estratégico de los qubits de espín en silicio?",
                        en="What is the primary strategic advantage of silicon spin qubits?",
                    ),
                    options=[
                        BiText(es="Conectividad óptica directa por satélite a temperatura ambiente", en="Direct room-temperature satellite fiber connectivity natively"),
                        BiText(es="Fidelidad 2Q de 99.9999% ya demostrada a escala de 10,000 qubits", en="Proven 99.9999% two-qubit gate fidelity at 10,000-qubit scale"),
                        BiText(es="Densidad extrema (~100 nm) y compatibilidad con fábricas CMOS", en="Ultra-high density (~100 nm) and compatibility with CMOS fabs"),
                        BiText(es="Ausencia completa de campos magnéticos, ruido 1/f o microondas", en="Complete freedom from magnetic fields, 1/f noise, or microwaves"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Su tamaño nanométrico y base de silicio permiten pensar en millones de qubits empaquetados junto a electrónica criogénica CMOS.",
                        en="Nanometer footprints on silicon unlock massive integration alongside cryo-CMOS control electronics.",
                    ),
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
            ],
            tags=["trapped-ions", "neutral-atoms", "photonics", "silicon-spin", "topological"],
        ),
    ],
)
