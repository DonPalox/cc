"""Specialization 5: Quantum Simulation, Chemistry & Materials Science."""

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

SPEC_CHEMISTRY_TRACK = Track(
    id="spec-chemistry",
    category="specialization",
    phase_order=7,
    title=BiText(
        es="5 · Simulación Cuántica, Química y Materiales",
        en="5 · Quantum Simulation, Chemistry & Materials",
    ),
    subtitle=BiText(
        es="Segunda cuantización, mapeos Jordan-Wigner / Bravyi-Kitaev, Trotterización, LCU, Qubitization y VQE/SQD",
        en="Second quantization, Jordan–Wigner / Bravyi–Kitaev mappings, Trotterization, LCU, Qubitization & VQE/SQD",
    ),
    description=BiText(
        es="La aplicación original soñada por Feynman: cómo simular sistemas fermiónicos correlacionados, catálisis (FeMoco), baterías y materiales cuánticos.",
        en="Feynman's original dream: encoding correlated fermionic Hamiltonians, catalysis (FeMoco), batteries, and quantum materials onto qubits.",
    ),
    badge="CHEMISTRY",
    color_token="emerald",
    prerequisites=["core-programming"],
    lessons=[
        Lesson(
            id="chem-fermion-mappings",
            track_id="spec-chemistry",
            order=1,
            title=BiText(
                es="Segunda Cuantización y Mapeos Fermión-a-Qubit (Jordan–Wigner y Bravyi–Kitaev)",
                en="Second Quantization & Fermion-to-Qubit Mappings (Jordan–Wigner & Bravyi–Kitaev)",
            ),
            summary=BiText(
                es="Cómo traducir operadores fermiónicos antisimétricos (a†, a) a cadenas de Pauli respetando el principio de exclusión de Pauli, con puente práctico a circuitos en Qiskit.",
                en="Translating antisymmetric fermionic operators (a†, a) into Pauli strings while enforcing Fermi–Dirac statistics, bridged to Qiskit circuit compilation.",
            ),
            difficulty="intermediate",
            estimated_minutes=50,
            prerequisites=["prog-qiskit2-primitives"],
            learning_objectives=[
                BiText(
                    es="Distinguir la simetría bosónica/qubit de la antisimetría fermiónica ({a_i, a_j†} = δ_ij).",
                    en="Distinguish qubit commutation from fermionic anticommutation ({a_i, a_j†} = δ_ij).",
                ),
                BiText(
                    es="Comparar el peso Pauli O(N) de Jordan-Wigner frente al O(log N) de Bravyi-Kitaev y su traducción a escaleras CNOT.",
                    en="Compare O(N) Pauli weight of Jordan–Wigner vs. O(log N) scaling of Bravyi–Kitaev and its CNOT-ladder circuit compilation.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. El Problema del Signo Fermiónico y los Mapeos a Qubits",
                        en="1. Fermionic Antisymmetry & Qubit Encodings",
                    ),
                    body=BiText(
                        es="Los qubits distintos conmutan ($[X_i, X_j]=0$), pero los electrones son fermiones: intercambiar dos electrones cambia el signo de la función de onda ($a_i^\\dagger a_j^\\dagger = -a_j^\\dagger a_i^\\dagger$). El mapeo **Jordan–Wigner** guarda la ocupación de cada espín-orbital en un qubit (`0` = vacío, `1` = ocupado) y añade una cadena de $Z_0 Z_1 \\cdots Z_{j-1}$ para rastrear la paridad acumulada (peso $O(N)$). El mapeo **Bravyi–Kitaev** combina información local de paridad y ocupación en un árbol binario de Fenwick, reduciendo la longitud media de las cadenas de Pauli a $O(\\log N)$.",
                        en="Distinct qubits commute ($[X_i, X_j]=0$), whereas electrons obey fermionic anticommutation ($a_i^\\dagger a_j^\\dagger = -a_j^\\dagger a_i^\\dagger$). **Jordan–Wigner** stores orbital occupation in each qubit (`0` = empty, `1` = occupied) and prepends $Z_0\\cdots Z_{j-1}$ strings to track cumulative occupation parity ($O(N)$ weight). **Bravyi–Kitaev** stores partial sums inside a binary Fenwick tree, cutting Pauli string locality down to $O(\\log N)$.",
                    ),
                    equations=[
                        r"a_j^\dagger \mapsto \left(\prod_{k=0}^{j-1} Z_k\right) \frac{X_j - iY_j}{2}, \quad H_{\text{mol}} = \sum_{p,q} h_{pq} a_p^\dagger a_q + \frac{1}{2}\sum_{p,q,r,s} h_{pqrs} a_p^\dagger a_q^\dagger a_r a_s",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Simetrías Moleculares (Tapering) y Puente para Software Engineers",
                        en="2. Molecular Z₂ Tapering & Software-Engineer Bridge",
                    ),
                    body=BiText(
                        es="Un Hamiltoniano molecular real tiene cientos de términos Pauli, pero conserva el número de electrones con espín arriba/abajo y simetrías espaciales del grupo puntual ($\\mathbb{Z}_2$). Identificando qué qubits tienen paridad fija en el sector de interés, la técnica de **qubit tapering** elimina qubits redundantes antes de compilar.\n\n**Puente para Desarrolladores de Software**: piensa la **ocupación de orbitales** simplemente como una *máscara de bits (bitmask)* clásica de $N$ bits (`|01⟩` = electrón solo en orbital 0) y cada cadena de Pauli tipo $Z_0 Z_1 Z_2$ como un término de evolución $\\exp(-i\\theta\\, Z^{\\otimes k})$ que el compilador convierte en una escalera simétrica de **CNOTs → `rz(2θ)` → CNOTs inversas** sobre el chip. Por eso pasar de $O(N)$ a $O(\\log N)$ en Bravyi–Kitaev ahorra directamente CNOTs y profundidad de ruido.",
                        en="Molecular Hamiltonians carry hundreds of Pauli strings yet conserve spin-up/down particle numbers and spatial $\\mathbb{Z}_2$ symmetries. Identifying fixed-parity generators lets **qubit tapering** remove redundant qubits before compilation.\n\n**Software-Engineer Bridge**: treat **orbital occupation** simply as an $N$-bit classical bitmask (`|01⟩` = electron occupying orbital 0) and each mapped Pauli chain $Z_0 Z_1 Z_2$ as a phase-evolution primitive $\\exp(-i\\theta\\, Z^{\\otimes k})$ that compilers lower into a symmetric **CNOT ladder → single `rz(2θ)` → uncomputing CNOT ladder**. Consequently, shrinking Pauli weight from $O(N)$ to $O(\\log N)$ cuts 2Q gate depth directly.",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="vqe_h2_ansatz",
                title=BiText(
                    es="Ansatz Electrónico de H₂ en Mapeo Mínimo (2 Qubits)",
                    en="H₂ Electronic Structure Ansatz (2 Qubits)",
                ),
                instructions=BiText(
                    es="Ejecuta el preset `vqe_h2_ansatz` en Circuit Studio para observar cómo se conserva el número de electrones entre la configuración Hartree-Fock |01⟩ y la doble excitación |10⟩.",
                    en="Run `vqe_h2_ansatz` in Circuit Studio and inspect particle-number conservation spanning Hartree–Fock |01⟩ and doubly-excited |10⟩ configurations.",
                ),
                missions=[
                    LabMission(
                        id="mission-chem-h2-sector",
                        title=BiText(
                            es="Misión POE: Comprueba conservación de partículas en H₂ (|01⟩ vs |10⟩)",
                            en="POE Mission: Verify Particle Conservation in H₂ (|01⟩ vs |10⟩)",
                        ),
                        poe_predict_prompt=BiText(
                            es="En el espacio reducido de 2 qubits del ansatz H₂, `|01⟩` representa los 2 electrones en el orbital fundamental y `|10⟩` representa una excitación válida al orbital antienlazante. ¿Por qué `|00⟩` y `|11⟩` deberían tener probabilidad 0%?",
                            en="In the 2-qubit tapered H₂ model, `|01⟩` encodes ground occupation and `|10⟩` encodes valid excitation while preserving parity. Why should `|00⟩` and `|11⟩` stay at 0%?",
                        ),
                        poe_predict_options=[
                            BiText(es="Porque la puerta CNOT física bloquea siempre estados de paridad par", en="Because physical CNOT hardware blocks all even-parity bitstrings"),
                            BiText(es="Porque los términos de excitación conservan el número/paridad de electrones", en="Because hopping excitations conserve total electron parity/number"),
                            BiText(es="Porque el ruido T1 colapsa siempre los electrones hacia el orbital |10⟩", en="Because thermal T1 noise forces electrons strictly toward |10⟩"),
                            BiText(es="Porque Hadamard suprime completamente todos los términos con amplitudes iguales", en="Because Hadamard cancels out equal-parity occupations uniformly"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Simula `vqe_h2_ansatz` en Circuit Studio y verifica que ≥ 95% de las mediciones caen exclusivamente dentro de `01` y `10`.",
                            en="Simulate `vqe_h2_ansatz` in Circuit Studio and confirm ≥ 95% of measurement counts stay strictly inside `{01, 10}`.",
                        ),
                        verify_kind="circuit_state",
                        verify_params={"expected_outcomes": ["01", "10"], "min_combined_prob": 0.95},
                        explain_prompt=BiText(
                            es="Observa cómo la conservación física de electrones reduce las configuraciones posibles: SQD aprovecha justamente este filtro de simetrías para limpiar muestras ruidosas de la QPU.",
                            en="Notice how particle conservation narrows valid bitstrings: SQD explicitly uses this symmetry projector to discard noisy invalid samples from QPUs.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-jw-bk",
                    prompt=BiText(
                        es="¿Qué ventaja principal ofrece el mapeo Bravyi–Kitaev frente a Jordan–Wigner al escalar el número de espín-orbitales N?",
                        en="What key advantage does Bravyi–Kitaev offer over Jordan–Wigner as orbital count N grows?",
                    ),
                    options=[
                        BiText(es="Elimina por completo las interacciones Coulombianas bi-electrónicas", en="Eliminates two-electron Coulomb repulsion operators entirely"),
                        BiText(es="Reduce la longitud (peso) típica de cadenas de Pauli de O(N) a O(log N)", en="Cuts typical Pauli operator string weight from O(N) to O(log N)"),
                        BiText(es="Permite simular moléculas correlacionadas usando cero puertas de 2 qubits", en="Simulates correlated molecules using zero two-qubit entangling gates"),
                        BiText(es="Reduce a la mitad el número de electrones físicos presentes en la base", en="Halves the physical electron particle count inside the active space"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Al balancear paridad y ocupación en estructura de árbol, Bravyi–Kitaev reduce el peso Pauli a O(log N), acortando la profundidad de circuito.",
                        en="Balancing parity and occupation in a binary tree shrinks Pauli string locality from O(N) to O(log N).",
                    ),
                ),
                QuizQuestion(
                    id="q2-fermion-anticomm",
                    prompt=BiText(
                        es="¿Por qué Jordan–Wigner inserta una cadena de compuertas Z₀…Z_{j-1} delante de cada operador de creación en el orbital j?",
                        en="Why does Jordan–Wigner prepend Z₀…Z_{j-1} strings before creation operators on orbital j?",
                    ),
                    options=[
                        BiText(es="Para corregir espontáneamente errores térmicos T1 sobre orbitales vacíos", en="To passively heal thermal T1 relaxation faults on unoccupied qubits"),
                        BiText(es="Para convertir grados electrónicos en excitaciones bosónicas fotónicas", en="To map fermionic modes continuously onto photonic oscillator modes"),
                        BiText(es="Para imponer el signo (−1) de antisimetría fermiónica al permutar electrones", en="To enforce the (−1) fermionic antisymmetry sign under orbital exchange"),
                        BiText(es="Para comprimir mediciones Z leyendo la mitad de qubits en el registro", en="To save readout ancillas by measuring half the spin-orbitals in Z"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Los operadores Z cuentan la paridad de electrones ocupados en los orbitales anteriores 0..j−1, garantizando las reglas de anticonmutación.",
                        en="Z strings track occupied-orbital parity on indices 0..j−1, reproducing fermionic anticommutation exactly.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="The Bravyi-Kitaev Transformation for Quantum Computation of Electronic Structure",
                    authors_or_org="J. T. Seeley, M. J. Richard, P. J. Love (J. Chem. Phys.)",
                    year=2012,
                    url="https://pubs.aip.org/aip/jcp/article/137/22/224109/191844",
                ),
                Reference(
                    title="Quantum Computational Chemistry (Review of Modern Physics)",
                    authors_or_org="S. McArdle, S. Endo, A. Aspuru-Guzik, S. C. Benjamin, X. Yuan",
                    year=2020,
                    url="https://journals.aps.org/rmp/abstract/10.1103/RevModPhys.92.015003",
                ),
            ],
            tags=["chemistry", "jordan-wigner", "bravyi-kitaev", "fermions"],
        ),
        Lesson(
            id="chem-trotter-qubitization",
            track_id="spec-chemistry",
            order=2,
            title=BiText(
                es="Simulación Hamiltoniana: Trotter–Suzuki, LCU y Qubitization",
                en="Hamiltonian Simulation: Trotter–Suzuki, LCU & Qubitization",
            ),
            summary=BiText(
                es="Cómo evolucionar e^{-iHt} cuando los términos de H no conmutan, desde fórmulas producto hasta escalado óptimo por Qubitization + QSVT.",
                en="Implementing e^{-iHt} for non-commuting Hamiltonians, from product formulas to optimal-scaling LCU & Qubitization.",
            ),
            difficulty="advanced",
            estimated_minutes=50,
            prerequisites=["chem-fermion-mappings"],
            learning_objectives=[
                BiText(
                    es="Aplicar la fórmula de Lie-Trotter y acotar el error de conmutación en simulación de dinámica cuántica.",
                    en="Apply Lie–Trotter product formulas and understand commutator error scaling.",
                ),
                BiText(
                    es="Comprender cómo LCU (Linear Combination of Unitaries) y Qubitization alcanzan complejidad óptima en tiempo y precisión.",
                    en="Understand how LCU and Qubitization achieve optimal time/precision scaling for fault-tolerant chemistry.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. De Trotterización a Qubitization",
                        en="1. From Trotterization to Qubitization",
                    ),
                    body=BiText(
                        es="Dado $H = \\sum_\\ell H_\\ell$ donde los términos $H_\\ell$ no conmutan, $e^{-i(A+B)t} \\neq e^{-iAt}e^{-iBt}$. La **Trotterización** divide $t$ en $r$ pasos pequeños ($e^{-iHt} \\approx (\\prod_\\ell e^{-i H_\\ell t/r})^r$), sin qubits extra pero con escalado polinomial en $1/\\epsilon$. En máquinas tolerantes a fallos, **LCU + Qubitization** usa operadores `PREPARE` y `SELECT` para hacer un *quantum walk* cuyo espectro es exactamente $\\arccos(H/\\lambda)$, logrando el límite óptimo $O(\\lambda t + \\log(1/\\epsilon))$ junto con QPE/QSVT.",
                        en="When terms in $H = \\sum_\\ell H_\\ell$ do not commute, $e^{-i(A+B)t} \\neq e^{-iAt}e^{-iBt}$. **Trotter–Suzuki** slices $t$ into $r$ small steps using zero ancillas yet polynomial scaling in $1/\\epsilon$. For fault-tolerant chemistry, **LCU + Qubitization** uses `PREPARE`/`SELECT` oracles to encode a quantum walk with eigenphases $\\arccos(H/\\lambda)$, achieving optimal $O(\\lambda t + \\log(1/\\epsilon))$ complexity alongside QPE/QSVT.",
                    ),
                    equations=[
                        r"e^{-i(A+B)t} = \left(e^{-iAt/r} e^{-iBt/r}\right)^r + O\!\left(\frac{t^2}{r}\|[A,B]\|\right)",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Complejidad Óptima con LCU + Qubitization",
                        en="2. Optimal Scaling with LCU + Qubitization",
                    ),
                    body=BiText(
                        es="Al representar $H = \\sum_\\ell \\alpha_\\ell U_\\ell$ como combinación lineal de unitarias (**LCU**), un registro auxiliar preparado con pesos $\\sqrt{\\alpha_\\ell / \\lambda}$ selecciona cada término unitario $U_\\ell$. Un operador de reflexión forma entonces el paso de caminata cuántica (**Qubitization**), cuyos autovalores codifican exactamente $\\arccos(E_k/\\lambda)$ para extraerlos con precisión química vía QPE.",
                        en="Decomposing $H = \\sum_\\ell \\alpha_\\ell U_\\ell$ as a **Linear Combination of Unitaries (LCU)** pairs a `PREPARE` state prepared with weights $\\sqrt{\\alpha_\\ell / \\lambda}$ and a `SELECT` multiplexer. Adding a reflection operator creates the **Qubitization** walk step whose eigenphases cleanly encode $\\arccos(E_k/\\lambda)$ for QPE readout.",
                    ),
                    equations=[
                        r"\lambda = \sum_\ell |\alpha_\ell|, \quad \text{Coste Qubitization} = O\!\left(\lambda t + \frac{\log(1/\epsilon)}{\log\log(1/\epsilon)}\right)",
                    ],
                ),
            ],
            lab=LabPreset(
                kind="sandbox",
                preset_id="trotter_vs_exact",
                title=BiText(
                    es="Sandbox Simulación: Convergencia Trotter-Suzuki vs. Exacto e^{-iHt}",
                    en="Simulation Sandbox: Trotter–Suzuki Error vs. Exact e^{-iHt}",
                ),
                instructions=BiText(
                    es="Ejecuta el template `trotter_vs_exact` en el Sandbox y observa cómo disminuye el error de fidelidad respecto a la evolución matricial exacta de Heisenberg XX+ZZ al aumentar el número de pasos Trotter r.",
                    en="Run the `trotter_vs_exact` Sandbox template and track how state error against exact matrix exponential Heisenberg evolution decays as Trotter step count r rises.",
                ),
                missions=[
                    LabMission(
                        id="mission-trotter-error",
                        title=BiText(
                            es="Misión POE: Verifica convergencia O(1/r) en pasos Trotter",
                            en="POE Mission: Verify O(1/r) Convergence of Trotter Steps",
                        ),
                        poe_predict_prompt=BiText(
                            es="Al simular H = XX + ZZ (términos no conmutativos en pares con Z local/campos) para tiempo fijo t=1.2 aumentando pasos r = 1 → 4 → 16 en Trotter de primer orden, ¿qué pasa con la infidelidad 1 − F frente a exp(−iHt)?",
                            en="Simulating non-commuting Heisenberg-field terms over fixed t=1.2 while raising first-order Trotter steps r = 1 → 4 → 16, how does infidelity 1 − F against exact exp(−iHt) behave?",
                        ),
                        poe_predict_options=[
                            BiText(es="Permanece constante porque XX y ZZ siempre conmutan término a término", en="Stays constant identically because XX and ZZ commute on every pair"),
                            BiText(es="Crece linealmente con r debido al error de redondeo en punto flotante", en="Grows linearly with r due to floating-point matrix roundoff errors"),
                            BiText(es="Oscila aleatoriamente al introducir mediciones intermedias entre pasos", en="Oscillates randomly since every Trotter slice performs measurement"),
                            BiText(es="Disminuye cuadráticamente en la infidelidad (amplitud O(t²/r)) al subir r", en="Shrinks rapidly as error amplitude scales O(t²/r) when r increases"),
                        ],
                        poe_predict_correct=3,
                        goal=BiText(
                            es="Ejecuta `trotter_vs_exact` en el Sandbox y confirma en stdout cómo la distancia de traza / infidelidad disminuye conforme aumenta r = 1, 2, 4, 8.",
                            en="Run `trotter_vs_exact` in the Sandbox and verify in printed stdout that trace error / infidelity shrinks cleanly across r = 1, 2, 4, 8.",
                        ),
                        verify_kind="manual_poe",
                        verify_params={"template": "trotter_vs_exact"},
                        explain_prompt=BiText(
                            es="Explica la disyuntiva NISQ vs FTQC: Trotter no usa ancillas adicionales pero acumula profundidad polinomial en 1/ε; Qubitization gasta ancillas `PREPARE`/`SELECT` pero escala en O(log(1/ε)).",
                            en="Contrast NISQ vs. FTQC trade-offs: Trotter uses zero extra ancillas at the cost of deeper circuits, whereas Qubitization spends PREPARE/SELECT ancillas for optimal O(log(1/ε)) scaling.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-trotter-commute",
                    prompt=BiText(
                        es="¿En qué caso la descomposición e^{-i(A+B)t} = e^{-iAt}e^{-iBt} es EXACTA con r=1 paso?",
                        en="When is the factorization e^{-i(A+B)t} = e^{-iAt}e^{-iBt} EXACT in r=1 step?",
                    ),
                    options=[
                        BiText(es="Cuando el tiempo total t crece por encima del límite adiabático", en="Whenever total simulation time t grows past the adiabatic limit"),
                        BiText(es="Siempre que A y B sean simultáneamente matrices hermíticas reales", en="Always whenever both A and B are real Hermitian observables"),
                        BiText(es="Siempre que A y B sean por separado operadores unitarios puros", en="Whenever A and B are independently pure unitary matrices"),
                        BiText(es="Cuando los operadores A y B conmutan exactamente ([A, B] = 0)", en="When operators A and B commute identically ([A, B] = 0)"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Por la fórmula Baker–Campbell–Hausdorff, los términos de error dependen de conmutadores [A, B], [A,[A,B]], etc.; si [A,B]=0 el error es idénticamente cero.",
                        en="By Baker–Campbell–Hausdorff, all Trotter error terms vanish identically when [A, B] = 0.",
                    ),
                ),
                QuizQuestion(
                    id="q2-qubitization",
                    prompt=BiText(
                        es="¿Por qué se prefiere Qubitization + QPE sobre Trotter de primer orden para simulaciones químicas fault-tolerant como la nitrogenasa FeMoco?",
                        en="Why is Qubitization + QPE preferred over first-order Trotter for large fault-tolerant chemistry like FeMoco?",
                    ),
                    options=[
                        BiText(es="Porque evita codificar el problema sobre qubits lógicos con QEC", en="Because it avoids needing fault-tolerant logical error correction"),
                        BiText(es="Porque logra dependencia logarítmica O(log(1/ε)) y menor T-count", en="Because it reaches logarithmic O(log(1/ε)) precision and lower T-count"),
                        BiText(es="Porque elimina la segunda cuantización y orbitales moleculares base", en="Because it discards second quantization and spin-orbital bases entirely"),
                        BiText(es="Porque hace al circuito inmune al ruido térmico sin usar estabilizadores", en="Because circuits run immune to hardware thermal noise without stabilizers"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Para alcanzar precisión química (~1.6 mHa), la dependencia logarítmica en 1/ε de Qubitization reduce drásticamente el número de puertas T frente a Trotter.",
                        en="Reaching chemical accuracy (~1.6 mHa) benefits massively from Qubitization's O(log(1/ε)) error scaling.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="Hamiltonian Simulation by Qubitization",
                    authors_or_org="G. H. Low & I. L. Chuang (Quantum)",
                    year=2019,
                    url="https://quantum-journal.org/papers/q-2019-07-12-163/",
                ),
                Reference(
                    title="Theory of Trotter Error with Commutator Scaling",
                    authors_or_org="A. M. Childs et al. (PRX)",
                    year=2021,
                    url="https://journals.aps.org/prx/abstract/10.1103/PhysRevX.11.011020",
                ),
            ],
            tags=["hamiltonian-simulation", "trotter", "lcu", "qubitization"],
        ),
        Lesson(
            id="chem-vqe-sqd",
            track_id="spec-chemistry",
            order=3,
            title=BiText(
                es="VQE (Variational Quantum Eigensolver) y Diagonalización Cuántica por Muestreo (SQD)",
                en="VQE (Variational Quantum Eigensolver) & Sample-Based Quantum Diagonalization (SQD)",
            ),
            summary=BiText(
                es="Principio variacional de Rayleigh-Ritz para estimar estados fundamentales hoy, cuellos de botella de medición y el salto híbrido SQD con supercomputadores.",
                en="Rayleigh–Ritz variational bounds, measurement overhead bottlenecks, and modern hybrid SQD workflows paired with HPC.",
            ),
            difficulty="frontier",
            estimated_minutes=45,
            prerequisites=["chem-trotter-qubitization"],
            learning_objectives=[
                BiText(
                    es="Aplicar el principio variacional E(θ) = ⟨ψ(θ)|H|ψ(θ)⟩ ≥ E₀.",
                    en="Apply the variational principle E(θ) = ⟨ψ(θ)|H|ψ(θ)⟩ ≥ E₀.",
                ),
                BiText(
                    es="Entender cómo SQD reemplaza miles de evaluaciones variacionales con muestreo cuántico + diagonalización clásica en subespacios.",
                    en="Understand how SQD replaces slow variational loops with quantum sampling + HPC subspace diagonalization.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Del VQE Clásico al Paradigma Híbrido SQD (2024–2026)",
                        en="1. From Classical VQE to Hybrid SQD (2024–2026)",
                    ),
                    body=BiText(
                        es="El **VQE** optimiza parámetros $\\vec{\\theta}$ de un *ansatz* (ej. UCCSD) midiendo miles de términos Pauli hasta minimizar $\\langle H \\rangle$, pero sufre de alta varianza de muestreo y mesetas estériles (*barren plateaus*). Para escalar a moléculas reales (>40–70 qubits) antes de QPE puro, métodos modernos como **SQD** (*Sample-Based Quantum Diagonalization*, Robledo-Moreno et al. 2024/2025) usan la QPU para muestrear configuraciones electrónicas importantes en la base computacional, aplican recuperación de simetrías físicas (número de partículas/espín) en supercomputadores y diagonalizan exactamente el subespacio clásico resultante.",
                        en="**VQE** minimizes $\\langle H \\rangle$ over an ansatz (e.g. UCCSD), yet suffers from measurement overhead and barren plateaus at scale. To tackle 40–77+ qubit molecules today, **SQD** (*Sample-Based Quantum Diagonalization*) uses a QPU to sample dominant Slater determinants, enforces particle/spin symmetries on classical HPC nodes, and diagonalizes the resulting electronic subspace cleanly without thousands of outer gradient loops.",
                    ),
                    equations=[
                        r"E(\vec{\theta}) = \langle \psi(\vec{\theta}) | H | \psi(\vec{\theta}) \rangle \ge E_0, \quad H_{\text{sub}} = P_{\mathcal{S}} H P_{\mathcal{S}}",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. Desafíos de Medición en VQE y Agrupación QWC",
                        en="2. VQE Measurement Overhead & Pauli Grouping",
                    ),
                    body=BiText(
                        es="Evaluar un Hamiltoniano molecular con $O(N^4)$ términos Pauli requiere agrupar operadores que conmutan qubit a qubit (**QWC / Commuting Clique Grouping**) para medir cientos de términos simultáneamente por lote. SQD simplifica esta carga midiendo únicamente en la base computacional Z y delegando la evaluación matricial exacta al supercomputador.",
                        en="Measuring $O(N^4)$ molecular Pauli terms in VQE demands **qubit-wise commuting (QWC)** clique grouping to estimate commuting observables concurrently per circuit batch. SQD bypasses multi-basis Pauli estimation by sampling strictly in the computational Z-basis and delegating exact matrix evaluation to HPC.",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="variational",
                preset_id="vqe_h2",
                title=BiText(
                    es="Explorador Variacional VQE para H₂ con Gradiente Parameter-Shift",
                    en="H₂ VQE Energy Landscape & Parameter-Shift Optimizer",
                ),
                instructions=BiText(
                    es="Explora la curva de energía E(θ) de H₂ en STO-3G, ejecuta pasos exactos de Parameter-Shift y converge dentro de la banda de precisión química (±1.6 mHa respecto a E₀ = −1.8573 Ha).",
                    en="Explore the 1D H₂ energy landscape E(θ), take exact Parameter-Shift gradient steps, and converge inside the chemical-accuracy band (±1.6 mHa of E₀ = −1.8573 Ha).",
                ),
                missions=[
                    LabMission(
                        id="mission-vqe-chemical-accuracy",
                        title=BiText(
                            es="Misión POE: Alcanza la banda de precisión química (±1.6 mHa)",
                            en="POE Mission: Reach Chemical Accuracy Band (±1.6 mHa)",
                        ),
                        poe_predict_prompt=BiText(
                            es="Al optimizar θ para minimizar E(θ) = ⟨ψ(θ)|H_{H2}|ψ(θ)⟩ en el laboratorio variacional, ¿puede algún ángulo válido θ arrojar energía MENOR que la exacta E₀ = −1.8573 Ha?",
                            en="When optimizing θ to minimize E(θ) = ⟨ψ(θ)|H_{H2}|ψ(θ)⟩ in the variational explorer, can any valid parameter θ ever drop BELOW the exact ground energy E₀ = −1.8573 Ha?",
                        ),
                        poe_predict_options=[
                            BiText(es="No, el principio de Rayleigh-Ritz garantiza E(θ) ≥ E₀ como cota superior", en="No, the Rayleigh–Ritz principle enforces E(θ) ≥ E₀ as an upper bound"),
                            BiText(es="Sí, cuando Parameter-Shift sobrepasa un paso largo cruza debajo de E₀", en="Yes, overshoot steps from Parameter-Shift temporarily cross below E₀"),
                            BiText(es="Sí, siempre que los electrones roten en superposición simétrica |+⟩", en="Yes, whenever electron spins align in symmetric |+⟩ superposition"),
                            BiText(es="Depende únicamente del mapeo: Bravyi-Kitaev da cotas inferiores a E₀", en="Depends purely on encoding: Bravyi–Kitaev gives lower bounds below E₀"),
                        ],
                        poe_predict_correct=0,
                        goal=BiText(
                            es="Mueve θ o pulsa Step Gradient en `vqe_h2` hasta converger con error ΔE ≤ 0.002 Ha respecto al mínimo exacto.",
                            en="Adjust θ or click Parameter-Shift steps in `vqe_h2` until error ΔE drops to ≤ 0.002 Ha from exact ground energy.",
                        ),
                        verify_kind="vqe_accurate",
                        verify_params={"preset": "vqe_h2", "max_error_ha": 0.002},
                        explain_prompt=BiText(
                            es="Nota práctica: en hardware real sin SQD o mitigación perfecta, los errores de muestreo sí pueden sesgar ligeramente la energía por debajo o arriba de E₀.",
                            en="Practical caveat: in noisy unmitigated experiments, finite shot variance or readout errors can scatter individual noisy estimates around E₀, making HPC error filtering crucial in SQD.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-variational-bound",
                    prompt=BiText(
                        es="Según el principio variacional de Rayleigh–Ritz, la energía E(θ) de cualquier estado normalizado de prueba |ψ(θ)⟩ cumple:",
                        en="By the Rayleigh–Ritz variational principle, the energy E(θ) of any normalized trial state |ψ(θ)⟩ obeys:",
                    ),
                    options=[
                        BiText(es="E(θ) ≥ E₀ (cota superior garantizada del estado fundamental)", en="E(θ) ≥ E₀ (guaranteed upper bound on ground-state energy)"),
                        BiText(es="E(θ) ≤ E₀ (cota inferior estricta en cualquier ansatz UCCSD)", en="E(θ) ≤ E₀ (strict lower bound across any UCCSD ansatz)"),
                        BiText(es="E(θ) = 0 idéntico en toda combinación simétrica de orbitales", en="E(θ) = 0 identically for every symmetric orbital mix"),
                        BiText(es="E(θ) diverge exponencialmente al incluir términos de espín", en="E(θ) diverges exponentially once including spin couplings"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Expandiendo |ψ(θ)⟩ en autoestados de H, el valor esperado es una combinación convexa de autovalores ≥ E₀ (en ausencia de ruido/errores de lectura).",
                        en="Expanding |ψ(θ)⟩ in H's eigenbasis gives a weighted average of eigenvalues ≥ E₀.",
                    ),
                ),
                QuizQuestion(
                    id="q2-sqd-hybrid",
                    prompt=BiText(
                        es="¿Qué papel cumple la supercomputación clásica (HPC) dentro de Sample-Based Quantum Diagonalization (SQD)?",
                        en="What role does classical HPC play inside Sample-Based Quantum Diagonalization (SQD)?",
                    ),
                    options=[
                        BiText(es="Sustituir por completo al computador cuántico en electrónica correlacionada", en="Completely replacing the quantum processor across correlated systems"),
                        BiText(es="Generar claves post-cuánticas ML-KEM para cifrar orbitales moleculares", en="Generating post-quantum ML-KEM keys to encrypt Hamiltonian coefficients"),
                        BiText(es="Regular la temperatura criogénica de las líneas coaxiales mediante GPUs", en="Controlling cryostat dilution stage temperatures via GPU feedback loops"),
                        BiText(es="Recuperar simetrías de muestras QPU y diagonalizar el subespacio clásico", en="Recovering particle symmetries on QPU samples & solving the subspace classically"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="La QPU aporta configuraciones electrónicas difíciles de hallar y el clúster clásico garantiza precisión variacional sin sesgo de ruido.",
                        en="The QPU discovers important electronic configurations while HPC filters symmetry errors and solves the subspace eigensystem.",
                    ),
                ),
            ],
            references=[
                Reference(
                    title="Chemistry Beyond Exact Solutions on a Quantum-Centric Supercomputer (SQD)",
                    authors_or_org="J. Robledo-Moreno et al. / IBM & RIKEN (Science Advances / arXiv)",
                    year=2025,
                    url="https://arxiv.org/abs/2405.05068",
                ),
                Reference(
                    title="A variational eigenvalue solver on a photonic quantum processor (Original VQE)",
                    authors_or_org="A. Peruzzo et al. (Nature Communications)",
                    year=2014,
                    url="https://www.nature.com/articles/ncomms5213",
                ),
            ],
            tags=["vqe", "sqd", "quantum-chemistry", "hpc-quantum"],
        ),
    ],
)
