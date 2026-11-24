"""Deep pedagogical enrichments for Specializations 5-7 (Chemistry, Cryptography/Networks, QML/Optimization)."""

from __future__ import annotations

from typing import Any

from app.curriculum.schema import BiText, LessonSection, QuizQuestion

SPECS_B_ENRICHMENTS: dict[str, dict[str, Any]] = {
    # =========================================================================
    # SPEC 5 — QUANTUM CHEMISTRY & SIMULATION
    # =========================================================================
    "chem-fermion-mappings": {
        "section1_checkpoint": QuizQuestion(
            id="chk-jw-anticommute",
            prompt=BiText(
                es="Comprueba antes de seguir: en el mapeo Jordan–Wigner sobre 3 orbitales, el operador de creación en el orbital j=2 lleva delante Z₀ Z₁. Si actúas primero en q₀ (creando un electrón) y luego en q₂, ¿por qué aparece un signo menos cuando intercambias el orden?",
                en="Quick Check: in Jordan–Wigner over 3 orbitals, orbital j=2 carries a Z₀ Z₁ parity string. Why does flipping creation order on q₀ and q₂ yield an antisymmetric (−1) sign?",
            ),
            options=[
                BiText(
                    es="Porque los qubits superconductores tienen masa térmica dependiente del orden",
                    en="Because qubits carry spin-dependent mass changing under temporal permutation",
                ),
                BiText(
                    es="Porque X₀ / Y₀ anticonmutan con el Z₀ incluido en la cadena del orbital 2",
                    en="Because X₀ / Y₀ anticommutes with the Z₀ factor inside orbital 2's chain",
                ),
                BiText(
                    es="Por ruido de lectura asimétrico en el qubit intermedio q₁ durante el ciclo",
                    en="Due to asymmetric thermal readout errors occurring on middle qubit q₁",
                ),
            ],
            correct_index=1,
            explanation=BiText(
                es="Z₀|0⟩ = +|0⟩ (orbital 0 vacío) mientras Z₀|1⟩ = −|1⟩ (orbital 0 ocupado): ese factor Z₀ literalmente multiplica por (−1) según la paridad acumulada de orbitales anteriores.",
                en="Z₀|0⟩ = +|0⟩ and Z₀|1⟩ = −|1⟩ literally count parity (-1)^(occupied orbitals < j), enforcing Fermi–Dirac statistics on commuting qubits.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico y Código: Construcción Jordan–Wigner y Conservación de Partículas",
                    en="3. Worked Numerical Example & Code: Jordan–Wigner Excitation a†₁ a₀ + a†₀ a₁",
                ),
                body=BiText(
                    es="Transformemos manualmente el término de salto (*hopping*) $a_1^\\dagger a_0 + a_0^\\dagger a_1$ de dos orbitales a cadenas de Pauli usando Jordan–Wigner:\n1) $a_0^\\dagger = \\frac{X_0 - iY_0}{2}$ y $a_1^\\dagger = Z_0 \\frac{X_1 - iY_1}{2}$.\n2) Al multiplicar $a_1^\\dagger a_0 = Z_0 \\frac{X_1 - iY_1}{2} \\frac{X_0 + iY_0}{2}$, recuerda las identidades de Pauli $Z_0 X_0 = i Y_0$ y $Z_0 Y_0 = -i X_0$!\n3) Sumando el conjugado hermítico $a_0^\\dagger a_1$, las partes imaginarias se cancelan limpiamente y queda exactamente la suma real simple $\\frac{1}{2}(X_0 X_1 + Y_0 Y_1)$ —un Hamiltoniano **XX+YY** que preserva el número total de electrones!",
                    en="Derive the 2-orbital hopping operator $a_1^\\dagger a_0 + a_0^\\dagger a_1$ via Jordan–Wigner:\n1) $a_0 = \\frac{X_0 + iY_0}{2}$ and $a_1^\\dagger = Z_0 \\frac{X_1 - iY_1}{2}$.\n2) Using $Z X = iY$ and $Z Y = -iX$, cross-terms cancel upon adding Hermitian conjugate $a_0^\\dagger a_1$.\n3) Result: $\\frac{1}{2}(X_0 X_1 + Y_0 Y_1)$—a particle-conserving spin-exchange term whose eigenstates preserve $N_{\\text{electrons}}$!",
                ),
                equations=[
                    r"a_1^\dagger a_0 + a_0^\dagger a_1 \xrightarrow{\text{Jordan–Wigner}} \frac{1}{2}(X_0 X_1 + Y_0 Y_1)",
                ],
                code_example=(
                    "import numpy as np\n"
                    "from qiskit.quantum_info import SparsePauliOp\n\n"
                    "# JW mapped hopping H_hop = 0.5*(XX + YY) on 2 spin-orbitals\n"
                    "H_hop = SparsePauliOp.from_list([('XX', 0.5), ('YY', 0.5)])\n"
                    "mat = H_hop.to_matrix()\n"
                    "evals, evecs = np.linalg.eigh(mat)\n"
                    "print('Eigenvalues of a_1^dag a_0 + h.c.:', np.round(evals, 4))\n"
                    "print('Matrix block-diagonal in particle sectors (0, 1, 2 electrons):\\n', np.round(mat.real, 2))\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Errores Comunes en Química Cuántica: Qubits vs. Espín-Orbitales y Tapering",
                    en="4. Common Chemistry Pitfalls: Spin-Orbitals vs. Spatial Orbitals & Tapering",
                ),
                body=BiText(
                    es="* **¡1 orbital espacial = 2 espín-orbitales (2 qubits en JW)!**: $\\text{H}_2$ en base mínima STO-3G tiene 2 orbitales moleculares ($\\sigma_g, \\sigma_u^*$), lo que significa **4 espín-orbitales** ($\\uparrow, \\downarrow$ para cada uno) $\\implies$ 4 qubits sin tapering.\n* **¿Cómo baja $\\text{H}_2$ de 4 a 2 qubits (o incluso 1 qubit)?**: aprovechando dos simetrías $\\mathbb{Z}_2$ exactas —paridad de número de electrones con espín arriba ($N_\\uparrow$) y con espín abajo ($N_\\downarrow$)— mediante el mapeo de **Paridad + Tapering**, eliminamos 2 qubits que quedan fijos en autovalores $\\pm 1$, pasando del problema de 4 qubits exacto al Hamiltoniano de 2 qubits que optimizas en nuestro explorador VQE!",
                    en="* **Spatial orbitals vs. Spin-orbitals**: minimal-basis $\\text{H}_2$ (STO-3G) has 2 molecular spatial orbitals, meaning **4 spin-orbitals** ($\\alpha,\\beta$ spins) → 4 qubits in direct Jordan–Wigner.\n* **Why H₂ reduces from 4 to 2 qubits**: enforcing conserved spin-up parity ($Z_0 Z_1$) and spin-down parity ($Z_2 Z_3$) tapers away two fixed $\\mathbb{Z}_2$ qubits cleanly—leaving the exact 2-qubit $\\text{H}_2$ Hamiltonian used in our VQE landscape lab!",
                ),
                checkpoint=QuizQuestion(
                    id="chk-h2-orbitals-qubits",
                    prompt=BiText(
                        es="Si simulas una molécula con 6 orbitales espaciales (12 espín-orbitales) usando mapeo Jordan–Wigner directo sin tapering, ¿cuántos qubits necesita el registro?",
                        en="If you simulate a molecule with 6 spatial orbitals (12 spin-orbitals) using direct Jordan–Wigner without tapering, how many qubits does the register require?",
                    ),
                    options=[
                        BiText(es="6 qubits totales usando únicamente ocupación espacial sin espín", en="6 qubits tracking pure spatial occupation without spin degrees"),
                        BiText(es="24 qubits duplicando ancillas de paridad en cada término Fermi", en="24 qubits duplicating parity ancillas around every hopping term"),
                        BiText(es="12 qubits (1 qubit dedicado por cada espín-orbital α y β)", en="12 qubits (1 qubit allocated per α and β spin-orbital)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Por el principio de exclusión de Pauli, cada orbital espacial aloja 2 estados fermiónicos (espín arriba y espín abajo), requiriendo 2 × 6 = 12 qubits en mapeos sin reducción.",
                        en="Each spatial orbital holds two fermionic spin states (spin-up and spin-down), totaling 12 spin-orbitals / 12 qubits.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-bk-tree",
                prompt=BiText(
                    es="¿Qué dos piezas de información almacena simultáneamente cada qubit en la transformación Bravyi–Kitaev frente a Jordan–Wigner (solo ocupación) o Paridad?",
                    en="What two pieces of information does Bravyi–Kitaev hybridize across a binary Fenwick tree?",
                ),
                options=[
                    BiText(es="Ocupación local y sumas parciales de paridad en árbol binario", en="Local occupation and logarithmic partial parity sums in a tree"),
                    BiText(es="Coordenadas cartesianas clásicas y momento nuclear de los átomos", en="Classical atomic nuclear coordinates and molecular momentum values"),
                    BiText(es="Únicamente tasas calibradas de relajación física T1 y desfase T2", en="Strictly calibrated hardware T1 relaxation and T2 dephasing rates"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Al guardar sumas parciales jerárquicas de paridad y ocupación en árbol binario, tanto la actualización de paridad como la de ocupación tocan a lo sumo O(log N) qubits.",
                    en="Binary tree partial sums ensure both parity lookups and occupation updates touch only O(log N) qubits.",
                ),
            ),
            QuizQuestion(
                id="q4-pauli-symmetry-tapering",
                prompt=BiText(
                    es="¿Cuándo puede la técnica de Z₂ Qubit Tapering eliminar de manera EXACTA (sin aproximación) un qubit de un Hamiltoniano molecular H?",
                    en="When can Z₂ Qubit Tapering EXACTLY eliminate a qubit from a molecular Hamiltonian H without losing ground-state precision?",
                ),
                options=[
                    BiText(es="En cualquier Hamiltoniano denso aleatorio carente de leyes simétricas", en="On any dense random Hermitian operator lacking conserved symmetries"),
                    BiText(es="Solo cuando el tiempo de coherencia físico T1 tiende al infinito", en="Strictly when hardware physical T1 relaxation approaches infinity"),
                    BiText(es="Cuando un Pauli S conmuta con todo H ([H, S]=0) en sector conocido", en="When a Pauli string S commutes with H ([H, S]=0) in a known sector"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="Si H conmuta con una simetría Pauli Clifford-mapeada a un único Z_q, el qubit q queda en un autoestado fijo |0⟩ o |1⟩ y se reemplaza por ±1 algebraicamente.",
                    en="Cliffords rotate a commuting Pauli symmetry onto a single-qubit Z_q whose eigenvalue ±1 fixes that qubit out of the Hamiltonian.",
                ),
            ),
            QuizQuestion(
                id="q5-elec-terms-scaling",
                prompt=BiText(
                    es="Aproximadamente, ¿cómo crece el número de términos de Pauli en un Hamiltoniano químico de estructura electrónica con N orbitales moleculares por culpa de la repulsión electrón-electrón de 2 cuerpos?",
                    en="Roughly how does the number of Pauli terms in an ab-initio electronic structure Hamiltonian scale with N molecular orbitals due to 2-electron integrals?",
                ),
                options=[
                    BiText(es="O(1) constante independiente del tamaño molecular considerado", en="O(1) constant size regardless of active-space orbital count"),
                    BiText(es="O(N⁴) términos antes de compresiones por doble factorización", en="O(N⁴) terms before double-factorization / tensor compression"),
                    BiText(es="O(log N) gracias a simetrías espaciales de la red periódica", en="O(log N) via spatial point-group crystal lattice symmetries"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="Las integrales de 2 electrones h_{pqrs} a_p† a_q† a_r a_s tienen 4 índices orbitales (O(N⁴)), motivando técnicas modernas como Double Factorization y LCU compacto.",
                    en="Two-body Coulomb integrals h_{pqrs} span 4 orbital indices → O(N⁴) Pauli terms, driving double factorization in fault-tolerant chemistry.",
                ),
            ),
        ],
    },
    "chem-trotter-qubitization": {
        "section1_checkpoint": QuizQuestion(
            id="chk-trotter-bch",
            prompt=BiText(
                es="Comprueba antes de seguir: supón que H = Z₀Z₁ + Z₁Z₂. ¿Cuántos pasos de Trotter r hacen falta para que e^{-i(Z₀Z₁)t} · e^{-i(Z₁Z₂)t} reproduzca e^{-iHt} sin ningún error de conmutación?",
                en="Quick Check: let H = Z₀Z₁ + Z₁Z₂. How many Trotter steps r are needed so e^{-i Z₀Z₁ t} e^{-i Z₁Z₂ t} matches e^{-iHt} with zero error?",
            ),
            options=[
                BiText(es="Infinitos pasos r → ∞ al compartir ambos operadores el qubit q₁", en="Infinite steps r → ∞ since both operators share middle qubit q₁"),
                BiText(es="r = 100 pasos mínimo para acotar el conmutador debajo de 1 mHa", en="At least r = 100 slices to bound commutators below 1 mHa"),
                BiText(es="r = 1 único paso pues términos Z conmutan ([Z₀Z₁, Z₁Z₂] = 0)", en="r = 1 single step since pure-Z operators commute ([Z₀Z₁, Z₁Z₂]=0)"),
            ],
            correct_index=2,
            explanation=BiText(
                es="¡Ojo a los términos que sí conmutan! Como todas las cadenas Z conmutan entre sí, no existe error Trotter en hamiltonianos clásicos tipo Ising/QAOA; el error surge solo entre partes que NO conmutan como X⊗X y Z⊗Z.",
                en="Pure-Z Hamiltonians (like QAOA cost layers) commute mutually and suffer zero Trotter error; commutator errors arise between non-commuting blocks like XX and ZZ.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico y Código: Trotter 1er Orden vs. 2do Orden (Strang) en Spin XX+ZZ",
                    en="3. Worked Numerical Example: 1st- vs. 2nd-Order Trotter Error on H = XX + ZZ",
                ),
                body=BiText(
                    es="Comparemos la evolución de $|01\\rangle$ bajo $H = X_0 X_1 + Z_0 Z_1 + 0.5\\,Z_0$ hasta $t = 0.8$ (nótese que $[X_0 X_1, Z_0] = -2i Y_0 X_1 \\neq 0$, luego SÍ hay error de no conmutación!):\n* **Trotter 1er Orden**: $S_1(\\Delta t) = \\prod_\\ell e^{-i H_\\ell \\Delta t}$ comete error local $O(\\Delta t^2)$ por paso, acumulando error global $O(t^2 / r)$.\n* **Trotter Simétrico 2do Orden (Strang)**: $S_2(\\Delta t) = e^{-i A \\Delta t / 2} e^{-i B \\Delta t} e^{-i A \\Delta t / 2}$ cancela simétricamente el conmutador de primer orden $[A, B]$, ¡bajando el error global a **$O(t^3 / r^2)$** sin apenas más puertas!",
                    en="Compare evolving $|01\\rangle$ under non-commuting $H = XX + ZZ + 0.5\\,ZI$ at $t=0.8$ ($[XX, ZI] \\neq 0$):\n* **1st-Order Trotter** $S_1(t/r)$ yields global error $O(t^2 / r)$.\n* **Symmetric 2nd-Order Strang Trotter** $e^{-i A \\Delta t/2} e^{-i B \\Delta t} e^{-i A \\Delta t/2}$ cancels the leading commutator term, dropping global error quadratically down to **$O(t^3 / r^2)$**! Run the script to observe it.",
                ),
                equations=[
                    r"S_2(\Delta t) = e^{-i A \Delta t/2} e^{-i B \Delta t} e^{-i A \Delta t/2} \implies \|e^{-i(A+B)t} - S_2(t/r)^r\| = O\!\left(\frac{t^3}{r^2}\right)",
                ],
                code_example=(
                    "import numpy as np\n"
                    "from qiskit import QuantumCircuit\n"
                    "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
                    "H = SparsePauliOp.from_list([('XX', 1.0), ('ZZ', 1.0), ('IZ', 0.5)])\n"
                    "evals, evecs = np.linalg.eigh(H.to_matrix())\n"
                    "t = 0.8\n"
                    "U_exact = evecs @ np.diag(np.exp(-1j * evals * t)) @ evecs.conj().T\n"
                    "psi0 = np.array([0, 1, 0, 0], dtype=complex)  # |01>\n"
                    "exact_state = U_exact @ psi0\n\n"
                    "def run_trotter2(steps):\n"
                    "    dt = t / steps\n"
                    "    qc = QuantumCircuit(2); qc.x(0)  # |01>\n"
                    "    for _ in range(steps):\n"
                    "        qc.rxx(dt, 0, 1); qc.rzz(dt, 0, 1)\n"
                    "        qc.rz(dt * 1.0, 0)  # 0.5*2*dt\n"
                    "        qc.rzz(dt, 0, 1); qc.rxx(dt, 0, 1)\n"
                    "    sv = Statevector.from_instruction(qc).data\n"
                    "    return float(np.linalg.norm(sv - exact_state))\n\n"
                    "for r in [1, 2, 4, 8]:\n"
                    "    print(f'2nd-order Trotter steps r={r}: L2 error = {run_trotter2(r):.6f}')\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Cuándo Elegir Trotter vs. Qubitization (y el Fenómeno del Ordenamiento de Términos)",
                    en="4. Choosing Between Product Formulas vs. Qubitization (Empirical Commutator Bounds)",
                ),
                body=BiText(
                    es="* **¡Trotter en la práctica supera sus cotas teóricas!**: aunque teóricamente Trotter escala polinomialmente en $1/\\epsilon$, Childs et al. (PRX 2021) demostraron cotas basadas en normas de conmutadores que muestran por qué Trotter de 2do/4to orden requiere **cero ancillas** y con un ordenamiento inteligente de Paulis a menudo compite con Qubitization para tiempos cortos/medios.\n* **¿Cuándo gana Qubitization?**: en moléculas químicas gigantes de alta precisión (como FeMoco en fijación de nitrógeno), los millones de términos de Coulomb inflan $\\lambda = \\sum |\\alpha_\\ell|$ y exigen error $\\epsilon \\le 10^{-3}$ Ha, donde el escalado $O(\\log(1/\\epsilon))$ de Qubitization + QSVT logra T-counts menores (cuando disponemos de cientos de ancillas de `SELECT`).",
                    en="* **Commutator-bound surprise**: product formulas use **zero ancilla qubits** and empirically outperform worst-case bounds whenever Pauli terms nearly commute (Childs et al., PRX 2021).\n* **Where Qubitization dominates**: high-precision fault-tolerant catalysis (like FeMoco nitrogenase) demands chemical accuracy with massive $N^4$ term counts, favoring Qubitization + QPE's optimal $O(\\log(1/\\epsilon))$ precision scaling despite ancilla overhead.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-trotter-ancilla",
                    prompt=BiText(
                        es="Si estás programando un chip NISQ o FTQC temprano con un presupuesto MUY ajustado de qubits y cero ancillas libres disponibles, ¿qué algoritmo de evolución Hamiltoniana elegirías?",
                        en="If you are compiling for an early processor with zero spare ancilla qubits, which Hamiltonian simulation method fits best?",
                    ),
                    options=[
                        BiText(es="Trotter–Suzuki (2do/4to orden) sin registros ancilla PREPARE", en="2nd/4th-order Trotter–Suzuki using zero PREPARE ancilla qubits"),
                        BiText(es="LCU + Qubitization usando tabla QROM con 30 qubits auxiliares", en="LCU + Qubitization allocating 30 extra index/QROM ancillas"),
                        BiText(es="Factorización modular de Shor adaptada a fases químicas", en="Shor's modular exponentiation adapted to molecular terms"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="LCU/Qubitization necesita un registro ancilla de índice log(L) más circuitos QROM multi-controlados; Trotter trabaja únicamente sobre los n qubits del Hamiltoniano.",
                        en="LCU/Qubitization pays log(L) ancillas + SELECT multiplexers, whereas product formulas operate purely in-place on system qubits.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-strang-scaling",
                prompt=BiText(
                    es="Si reduces el tamaño del paso de tiempo Δt = t/r a la mitad (duplicando el número de pasos r) en un integrador Trotter simétrico de 2do orden (Strang), ¿en qué factor se reduce el error de simulación?",
                    en="If you halve the step size Δt = t/r (doubling steps r) in a 2nd-order symmetric Strang Trotter integrator, by roughly what factor does simulation error drop?",
                ),
                options=[
                    BiText(es="Se reduce ~2× linealmente por cancelar términos de orden impar", en="Shrinks ~2× linearly due to partial term symmetry"),
                    BiText(es="Se reduce ~4× (error global escala como O(1/r²))", en="Shrinks ~4× (global error scales as O(1/r²))"),
                    BiText(es="Empeora 2× debido al incremento en la profundidad del circuito", en="Worsens 2× because gate count doubles sequentially"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="En Trotter de orden p, el error global escala como O(t^{p+1} / r^p); para p=2, duplicar r divide el error por 2² = 4.",
                    en="For p-th order Trotter, error scales as O(1/r^p), so p=2 gives quadratic 4× error reduction when doubling r.",
                ),
            ),
            QuizQuestion(
                id="q4-lcu-one-norm",
                prompt=BiText(
                    es="En LCU / Qubitization, ¿qué magnitud λ = ∑ |α_ℓ| gobierna directamente la profundidad del circuito para simular tiempo t?",
                    en="In LCU / Qubitization for H = ∑ α_ℓ P_ℓ, which quantity λ = ∑ |α_ℓ| directly governs circuit query count over time t?",
                ),
                options=[
                    BiText(es="Únicamente el desplazamiento escalar de la matriz identidad II", en="Strictly the constant scalar shift attached to the identity II"),
                    BiText(es="La temperatura criogénica T de operación en las etapas 15 mK", en="The cryogenic dilution stage temperature T inside the fridge"),
                    BiText(es="La norma L1 de los coeficientes de Pauli (λ = ∑ |α_ℓ|)", en="The L1 1-norm of Hamiltonian weights (λ = ∑ |α_ℓ|)"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="La amplitud de block-encoding escala por 1/λ, por lo que simular tiempo físico t exige O(λt + log(1/ε)) llamadas al operador walk. Comprimir λ reduce linealmente el runtime.",
                    en="Block-encoding rescales H by 1/λ, making total runtime O(λt + log(1/ε)); Hamiltonian norm reduction directly speeds up Qubitization!",
                ),
            ),
            QuizQuestion(
                id="q5-femoco",
                prompt=BiText(
                    es="¿Por qué moléculas como la nitrogenasa (cofactor FeMoco) o catalizadores de electrolitos son objetivos emblemáticos de la simulación cuántica Química sobre métodos clásicos como DFT / CCSD(T)?",
                    en="Why are strongly correlated transition-metal clusters like nitrogenase FeMoco flagship targets for quantum chemistry over classical DFT / CCSD(T)?",
                ),
                options=[
                    BiText(es="Fuerte correlación multireferencia d/f derrota DFT y FCI explota", en="Strong d/f multi-reference correlation defeats DFT & FCI explodes"),
                    BiText(es="Contienen únicamente 1 electrón activo con espín no relativista", en="Contain strictly 1 active valence electron without spin couplings"),
                    BiText(es="Sus núcleos atómicos son neutros y evitan la aproximación de Born", en="Their heavy metal nuclei are neutral, breaking Born–Oppenheimer"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Mientras moléculas orgánicas simples de capa cerrada son fáciles para CCSD(T) clásico, complejos metálicos con múltiples estados de espín casi degenerados requieren un tratamiento multiconfiguracional cuántico.",
                    en="Unlike closed-shell molecules well-captured by CCSD(T), multi-reference transition-metal catalysts overwhelm classical exact solvers.",
                ),
            ),
        ],
    },
    "chem-vqe-sqd": {
        "section1_checkpoint": QuizQuestion(
            id="chk-vqe-chemical-acc",
            prompt=BiText(
                es="Comprueba antes de seguir: en química computacional, ¿qué umbral máximo de error respecto a la energía exacta (1.6 mHa ≈ 1 kcal/mol) define la 'Precisión Química' necesaria para predecir velocidades de reacción a temperatura ambiente?",
                en="Quick Check: in quantum chemistry, what maximum error threshold (~1.6 mHa ≈ 1 kcal/mol) defines 'Chemical Accuracy' needed to predict room-temperature reaction rates?",
            ),
            options=[
                BiText(es="1.0 Hartree para aproximar moléculas orgánicas simples", en="1.0 Hartree to approximate small organic diatomics"),
                BiText(es="0.0016 Hartree (1.6 mHa, equivalente a 1 kcal/mol)", en="0.0016 Hartree (1.6 mHa, roughly 1 kcal/mol)"),
                BiText(es="100 Hartree considerando energías totales de núcleo", en="100 Hartree covering full core relativistic offsets"),
            ],
            correct_index=1,
            explanation=BiText(
                es="Como la tasa de reacción sigue Arrhenius ~exp(-ΔE/RT) y RT a 298 K es ~0.001 Ha, errores de >1 kcal/mol (1.594 mHa) cambian predicciones cinéticas en órdenes de magnitud.",
                en="Because Arrhenius rates scale as exp(-ΔE/k_BT), errors beyond 1 kcal/mol (1.59 mHa) skew chemical reaction predictions exponentially.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico y Código: Evaluando ⟨ψ(θ)|H|ψ(θ)⟩ de H₂ con QWC + Ansatz UCCSD Mínimo",
                    en="3. Worked Numerical Example & Code: H₂ VQE Grouping (Z + X Cliques) & Energy Check",
                ),
                body=BiText(
                    es="En $\\text{H}_2$ (`H = -1.0524 II + 0.3979 IZ - 0.3979 ZI - 0.0113 ZZ + 0.1809 XX`):\n1) **Estado Hartree–Fock (`θ = 0`, $|01\\rangle$)**: como $\\langle 01|IZ|01\\rangle = -1$, $\\langle 01|ZI|01\\rangle = +1$, $\\langle 01|ZZ|01\\rangle = -1$ y $\\langle 01|XX|01\\rangle = 0$, la energía HF vale $-1.0524 - 0.3979 - 0.3979 + 0.0113 = -1.8370\\text{ Ha}$.\n2) **Agrupación de mediciones (QWC)**: `IZ, ZI, ZZ` se miden todos juntos en **1 sola medición base Z**, y `XX` en **1 sola medición base X** (aplicando `h(0); h(1)`): pasamos de 5 circuitos separados a solo **2 circuitos**.\n3) **Al entrelazar $|01\\rangle \\to \\cos(\\theta/2)|01\\rangle + \\sin(\\theta/2)|10\\rangle$** en $\\theta^* \\approx -0.223$, el término negativo de correlación $0.1809\\langle XX\\rangle$ baja la energía hasta **$-1.8573\\text{ Ha}$ exacto**! Prueba este cálculo exacto aquí y compáralo con el explorador interactivo **VQE H₂**.",
                    en="Compute $\\text{H}_2$'s ground energy in Hartrees (`H = -1.0524 II + 0.3979 IZ - 0.3979 ZI - 0.0113 ZZ + 0.1809 XX`):\n1) **Hartree–Fock (`θ = 0`, $|01\\rangle$)**: $E_{\\text{HF}} = -1.8370\\text{ Ha}$ (error $\\approx 20.3\\text{ mHa}$, far outside chemical accuracy!).\n2) **Pauli QWC Grouping**: `{IZ, ZI, ZZ}` measure simultaneously in 1 Z-basis circuit, `{XX}` in 1 X-basis circuit → just **2 measurement groups** total.\n3) Turning on double excitation $\\theta^* \\approx -0.2231$ harvests correlation via $0.1809\\langle XX\\rangle < 0$, dropping smoothly to **$-1.8573\\text{ Ha}$**!",
                ),
                equations=[
                    r"E_{\text{HF}} = -1.8370\text{ Ha} \xrightarrow{\text{VQE }(\theta = -0.2231)} E_0 = -1.8573\text{ Ha}\quad (\Delta_{\text{corr}} = -20.3\text{ mHa})",
                ],
                code_example=(
                    "import math, numpy as np\n"
                    "from qiskit import QuantumCircuit\n"
                    "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
                    "H2 = SparsePauliOp.from_list([('II', -1.0523732), ('IZ', 0.3979374), ('ZI', -0.3979374), ('ZZ', -0.0112801), ('XX', 0.1809312)])\n"
                    "print('Exact FCI E0 =', round(float(np.linalg.eigvalsh(H2.to_matrix())[0]), 6), 'Ha')\n"
                    "print('Number of commuting QWC cliques:', len(H2.group_commuting(qubit_wise=True)))\n\n"
                    "for label, theta in [('HF (theta=0)', 0.0), ('Opt VQE (theta=-0.2231)', -0.2231)]:\n"
                    "    qc = QuantumCircuit(2); qc.x(0); qc.ry(theta, 1); qc.cx(1, 0)\n"
                    "    e = float(np.real(Statevector.from_instruction(qc).expectation_value(H2)))\n"
                    "    print(f'{label:24s}: E = {e:.6f} Ha')\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Por Qué el Ruido Rompe el Principio Variacional Clásico y Cómo SQD Lo Corrige",
                    en="4. Why Hardware Noise Breaks VQE's Lower Bound — And How SQD Recovers Purity",
                ),
                body=BiText(
                    es="* **La paradoja variacional con ruido**: en VQE ideal $E(\\theta) \\ge E_0$ porque toda superposición está dentro del espacio válido; con ruido de desfase/readout, puedes medir términos sin filtrar simetrías o peor aún, los estimadores mitigados tienen mucha varianza estadística.\n* **¿Por qué SQD (2024–2026) está ganando a VQE en 50–80 qubits?**: SQD nunca intenta optimizar miles de parámetros ruidosos ni sumar $O(N^4)$ Paulis directamente en la QPU. En su lugar:\n  1) Muestrea un ansatz cuántico fijo (ej. LUCJ) en la base computacional Z.\n  2) Si un determinante tiene 4 electrones en lugar de 6 por fallo `T₁` (bit flip $|1\\rangle\\to|0\\rangle$), el post-procesador **configuration recovery** en HPC lo repara por simetría física.\n  3) La matriz exacta $H_{\\text{sub}}$ se diagonaliza clásicamente en GPU/CPU, **garantizando matemáticamente cota variacional exacta $E_{\\text{SQD}} \\ge E_0$**!",
                    en="* **Noise vs. Variational Bound**: raw QPU noise and error-mitigation variance distort VQE energy surfaces. **SQD** solves both scalability and noise by sampling bitstrings once in the Z-basis, repairing broken electron counts on HPC (**configuration recovery**), and computing an exact classical Rayleigh–Ritz eigenvalue inside the recovered Slater determinant subspace—restoring a strict variational bound $E_{\\text{SQD}} \\ge E_0$!",
                ),
                checkpoint=QuizQuestion(
                    id="chk-sqd-recovery",
                    prompt=BiText(
                        es="En un experimento SQD para N₂ (10 electrones activos) sobre una QPU con pérdida T₁, algunos bitstrings muestreados salen con solo 8 o 9 '1's en vez de 10. ¿Qué hace SQD con esas muestras?",
                        en="In an SQD chemistry run for N₂ (10 active electrons) on noisy hardware, some QPU bitstrings arrive with only 8 or 9 ones instead of 10. What does SQD do?",
                    ),
                    options=[
                        BiText(es="Aborta la ejecución completa rechazando todo el subespacio muestreado", en="Aborts the experiment immediately and discards the full sampled pool"),
                        BiText(es="Aumenta artificialmente la carga nuclear añadiendo protones virtuales", en="Adjusts nuclear point charges up by adding extra virtual protons"),
                        BiText(es="Aplica configuration recovery probabilístico restaurando el número exacto", en="Runs probabilistic configuration recovery back into valid particle sectors"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="En vez de descartar el 95% de muestras ruidosas (lo cual no escalaría), configuration recovery repara iterativamente bitstrings cercanos al sector correcto de espín-partícula.",
                        en="Rather than discarding 95%+ of noisy shots, configuration recovery probabilistically repairs spin-orbital flips back into valid particle sectors.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-qwc-cliques",
                prompt=BiText(
                    es="Dos cadenas de Pauli actúan sobre 2 qubits: P₁ = Z⊗I y P₂ = Z⊗Z. ¿Se pueden medir simultáneamente en el MISMO circuito de disparos (qubit-wise commuting / QWC)?",
                    en="Can two 2-qubit Pauli terms P₁ = Z⊗I and P₂ = Z⊗Z be estimated from the EXACT SAME measurement circuit shots (qubit-wise commuting)?",
                ),
                options=[
                    BiText(es="Sí: ambos usan Z o I por qubit, midiendo juntos en base Z", en="Yes: both have compatible Z/I per qubit in one Z-basis run"),
                    BiText(es="No, porque P₁ actúa en 1 qubit y P₂ en 2, exigiendo circuitos separados", en="No, differing weights force separate readout circuit batches"),
                    BiText(es="Únicamente si θ = 0 preparando la configuración pura Hartree-Fock", en="Only at θ = 0 preparing the pure Hartree–Fock determinant"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Medir en base Z arroja bitstrings b₁b₀: de esos mismos shots calculamos el signo de Z₀ y el producto Z₁·Z₀ = ZZ simultáneamente.",
                    en="One Z-basis shot register immediately gives expectations for IZ, ZI, and ZZ via classical bit post-processing!",
                ),
            ),
            QuizQuestion(
                id="q4-uccsd-vs-hea",
                prompt=BiText(
                    es="¿Qué ventaja clave tiene un ansatz físicamente inspirado (como UCCSD / LUCJ) frente a un Hardware-Efficient Ansatz (HEA) genérico aleatorio en moléculas grandes?",
                    en="What main advantage does a chemically inspired ansatz (UCCSD / LUCJ) hold over a generic random Hardware-Efficient Ansatz (HEA)?",
                ),
                options=[
                    BiText(es="Elimina totalmente los parámetros de ángulo en la optimización variacional", en="Removes all continuous variational angle parameters from circuits"),
                    BiText(es="Conserva número de electrones y espín evitando barren plateaus iniciales", en="Preserves particle/spin symmetries avoiding unphysical plateau states"),
                    BiText(es="Reduce el número real de términos del Hamiltoniano molecular original", en="Alters and simplifies the underlying physical molecular Hamiltonian"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="HEA genérico mezcla sectores con distinto número de electrones y sufre barren plateaus mucho antes; UCCSD/LUCJ restringen el ansatz al subespacio químicamente válido.",
                    en="Unconstrained HEAs mix particle-number sectors and suffer flat landscapes; physically motivated ansätze stay inside the relevant Fock sector.",
                ),
            ),
            QuizQuestion(
                id="q5-qpe-vs-vqe",
                prompt=BiText(
                    es="Cuando tengamos computadores cuánticos tolerantes a fallos maduros, ¿por qué QPE/Qubitization reemplazará a VQE para química de precisión?",
                    en="Once large fault-tolerant quantum computers mature, why will QPE/Qubitization replace VQE for precision quantum chemistry?",
                ),
                options=[
                    BiText(es="Porque VQE no logra resolver siquiera moléculas mínimas como H₂ de 2 qubits", en="Because VQE mathematically fails even on small 2-qubit molecules like H₂"),
                    BiText(es="Porque QPE calcula energías moleculares sin construir ningún Hamiltoniano", en="Because QPE extracts ground energies without Hamiltonian inputs"),
                    BiText(es="Porque QPE proyecta el estado base sin bucles no convexos ni O(N⁴) medidas", en="Because QPE projects eigenstates directly without non-convex O(N⁴) loops"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="En máquinas tolerantes a fallos QPE extrae energía directamente por fase cuántica en tiempo polinomial con precisión controlable, evitando heurísticas variacionales lentas.",
                    en="Fault-tolerant QPE replaces noisy multi-iteration optimization loops with direct eigenphase projection.",
                ),
            ),
        ],
    },
    # =========================================================================
    # SPEC 6 — QUANTUM CRYPTOGRAPHY, PQC & QUANTUM INTERNET
    # =========================================================================
    "crypto-threat-qkd": {
        "section1_checkpoint": QuizQuestion(
            id="chk-hndl-timeline",
            prompt=BiText(
                es="Comprueba antes de seguir: ¿por qué agencias como NIST, NSA y gobiernos exigen migrar hoy datos cifrados con RSA-2048 o ECC si en 2026 todavía no existe un computador cuántico que ejecute Shor de 4000 qubits lógicos?",
                en="Quick Check: why do NIST and cybersecurity agencies mandate migrating RSA-2048/ECC today even though a 4000-logical-qubit Shor machine does not yet exist in 2026?",
            ),
            options=[
                BiText(es="Por 'Harvest Now, Decrypt Later': se graba hoy para descifrar con FTQC", en="Because of HNDL: encrypted traffic recorded today decays later via FTQC"),
                BiText(es="Porque Shor también rompe AES-256 en tiempo polinomial logarítmico hoy", en="Because Shor breaks symmetric AES-256 in polynomial time already"),
                BiText(es="Porque BB84 deja de funcionar sobre enlaces ópticos después de 2030", en="Because optical BB84 channels cease operating past year 2030"),
            ],
            correct_index=0,
            explanation=BiText(
                es="Si tu secreto médico, gubernamental o propiedad intelectual debe seguir confidencial X años, X + tiempo_migración ya supera el horizonte estimado para criptografía cuántica fault-tolerant (Teorema de Mosca).",
                en="By Mosca's theorem, whenever shelf-life + migration time > time-to-quantum, migrating today against HNDL recording is urgent.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico Paso a Paso: Derivación Exacta del QBER = 25% y Simulación E91 (CHSH)",
                    en="3. Worked Derivation: Exact 25% Intercept-Resend QBER & E91 CHSH Security Proof",
                ),
                body=BiText(
                    es="Calculemos paso a paso la probabilidad exacta de error cuando Eve intercepta en BB84:\n1) Conservamos solo bits donde **Base(Alice) == Base(Bob)** (descartamos el 50% restante durante el tamizado clásico).\n2) En esos bits tamizados, **50% de veces** Eve adivina la base correcta (`E == A`): Eve lee el bit exacto y reenvía el estado intacto → **0% error** en Bob.\n3) El otro **50% de veces** Eve elige la base conjugada (`E ≠ A`): el fotón colapsa 50/50 en la base de Eve, borrando la información original. Cuando Bob vuelve a medir en la base original de Alice, obtiene el bit opuesto con **50% probabilidad**!\n4) Promedio total de QBER: $(0.5 \\times 0) + (0.5 \\times 0.5) = \\mathbf{0.25 = 25\\%}$ ✓ (compruébalo en nuestro visualizador **BB84 QKD**). Y ejecutando E91 sobre singlete $|\\Psi^-\\rangle$, medimos $|S_{\\text{CHSH}}| = 2\\sqrt{2} > 2$ para certificar el enlace!",
                    en="Verify the exact 25% QBER formula when Eve intercepts and resends every photon in BB84:\n1) Alice and Bob sift down to matching bases (`A_basis == B_basis`).\n2) **50% of the time**, Eve guesses `E_basis == A_basis`, causing **0% error**.\n3) **50% of the time**, Eve guesses the wrong basis, randomizing the qubit so Bob flips with **50% probability**.\n4) Overall expected QBER: $(0.5 \\times 0) + (0.5 \\times 0.5) = \\mathbf{25\\%}$, well above the 11% Shor–Preskill bound!",
                ),
                equations=[
                    r"\text{QBER} = \underbrace{\frac{1}{2}(0)}_{\text{Eve acierta base}} + \underbrace{\frac{1}{2}\left(\frac{1}{2}\right)}_{\text{Eve erra base}} = 0.25 = 25\% > 11\%",
                ],
                code_example=(
                    "import math, numpy as np\n"
                    "from qiskit import QuantumCircuit\n"
                    "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
                    "# Demonstrate E91 Bell security witness S = <Z a1> + <Z a2> + <X a1> - <X a2> = 2*sqrt(2)\n"
                    "bell = QuantumCircuit(2)\n"
                    "bell.h(0); bell.cx(0, 1)\n"
                    "sv = Statevector.from_instruction(bell)\n"
                    "rot = lambda th: SparsePauliOp.from_list([('Z', math.cos(th)), ('X', math.sin(th))])\n"
                    "A0, A1 = SparsePauliOp('Z'), SparsePauliOp('X')\n"
                    "B0, B1 = rot(math.pi / 4), rot(-math.pi / 4)\n"
                    "S = (\n"
                    "    sv.expectation_value(A0 ^ B0).real\n"
                    "    + sv.expectation_value(A0 ^ B1).real\n"
                    "    + sv.expectation_value(A1 ^ B0).real\n"
                    "    - sv.expectation_value(A1 ^ B1).real\n"
                    ")\n"
                    "print(f'E91 Bell CHSH witness |S| = {abs(S):.5f} (Classical <= 2.0, Quantum max = {2*math.sqrt(2):.5f})')\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Trampas Reales de QKD: Ataques PNS (Multi-Fotón), Límite de Distancia en Fibra y PQC",
                    en="4. Real-World QKD Pitfalls: Multi-Photon PNS Attacks, Distance Loss & Authentication",
                ),
                body=BiText(
                    es="* **Los láseres reales no emiten 1 fotón perfecto**: fuentes láser atenuadas a veces emiten 2 fotones en el mismo pulso; un espía puede desviar 1 fotón sin cambiar el estado (**Photon-Number-Splitting attack, PNS**), exigiendo protocolos **Decoy-State BB84**.\n* **QKD necesita autenticación clásica previa**: Alice y Bob DEBEN autenticar clásicamente sus mensajes de tamizado de bases (usando claves precompartidas o firmas PQC) o sufrirían un ataque clásico *Man-in-the-Middle*!\n* **¿Por qué QKD no reemplaza TLS de Internet?**: la atenuación en fibra óptica ($\\sim 0.2\\text{ dB/km}$) limita QKD punto a punto a ~100–200 km (o enlaces satelitales Micius) y exige hardware óptico dedicado; por eso para proteger toda la web y nube desplegamos **PQC (ML-KEM / ML-DSA)**.",
                    en="* **Multi-photon PNS vulnerability**: weak coherent laser pulses sometimes emit 2 photons; adversaries can split off 1 quietly (**PNS attack**), defeated via **Decoy-State BB84**.\n* **Classical authentication required**: QKD still needs an authenticated classical channel (PQC signatures or pre-shared keys) to defeat trivial Man-in-the-Middle impersonation.\n* **Fiber attenuation limit**: ~0.2 dB/km loss caps point-to-point fiber QKD near ~100–200 km without repeaters—making mathematical **PQC** essential for general internet TLS.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-qkd-auth",
                    prompt=BiText(
                        es="Si Alice y Bob ejecutan BB84 sobre una fibra cuántica perfecta, pero olvidan autenticar el canal clásico donde anuncian sus bases (y no tienen firma PQC ni secreto previo), ¿sigue siendo seguro el protocolo?",
                        en="If Alice and Bob run BB84 over an ideal quantum fiber yet leave their classical basis-reconciliation channel completely unauthenticated, is the protocol still secure?",
                    ),
                    options=[
                        BiText(es="Sí: BB84 prescinde por diseño de autenticación clásica previa", en="Yes: BB84 structurally needs zero classical authentication steps"),
                        BiText(es="No: Eve hace Man-in-the-Middle entre ambos sin generar ningún QBER", en="No: Eve runs Man-in-the-Middle keys with both sides showing zero QBER"),
                        BiText(es="Sí: la ley física de no-clonación autentica identidades digitales", en="Yes: physical no-cloning inherently authenticates sender identities"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="QKD distribuye/expande claves secretas entre dos partes YA autenticadas; por eso en seguridad real se combina PQC (autenticación) + QKD.",
                        en="QKD is key expansion, not identity authentication—real deployments authenticate the public classical channel with PQC or pre-shared symmetric MACs.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-shor-preskill-11",
                prompt=BiText(
                    es="En BB84 ideal, ¿cuál es aproximadamente la cota máxima de QBER (Shor–Preskill) por encima de la cual ya NO se puede extraer ninguna clave segura positiva mediante reconciliación y amplificación de privacidad?",
                    en="In ideal BB84, roughly above which Shor–Preskill QBER bound is it impossible to distill a positive secret key rate?",
                ),
                options=[
                    BiText(es="~50% equivalente al azar puro en bases ortogonales", en="~50% corresponding to unbiased random guesses across bases"),
                    BiText(es="~0.01% tolerable solo bajo criogenia óptica ultra-estable", en="~0.01% sustainable solely inside stabilized cryogenic cavities"),
                    BiText(es="~11% (donde la tasa secreta asintótica 1 − 2·h₂(Q) cae a 0)", en="~11% (where asymptotic key capacity 1 − 2·h₂(Q) hits zero)"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="Por debajo de h₂(QBER) < 0.5 (entropía binaria → QBER ≈ 11%), la tasa asintótica 1 − 2·h₂(Q) > 0 garantiza clave secreta tras amplificación de privacidad.",
                    en="Secret key capacity 1 − 2·h₂(Q) drops below 0 near Q ≈ 11%, defining the fundamental abort threshold.",
                ),
            ),
            QuizQuestion(
                id="q4-privacy-amplification",
                prompt=BiText(
                    es="¿Qué hacen exactamente la 'Reconciliación de Información' y la 'Amplificación de Privacidad' al final de BB84 cuando hay un QBER pequeño (ej. 3% por ruido óptico)?",
                    en="What do 'Information Reconciliation' and 'Privacy Amplification' accomplish at the end of BB84 when optical noise leaves a small ~3% QBER?",
                ),
                options=[
                    BiText(es="Reenvían los fotones al pasado para corregir el canal físico óptico", en="Resend photons backward along time to erase noise losses"),
                    BiText(es="Corrigen discrepancias y comprimen con hash 2-universal vs Eve", en="Fix errors classically and hash 2-universally to zero out Eve's bits"),
                    BiText(es="Factorizan claves públicas RSA mediante la QFT para validar firmas", en="Factor public RSA moduli via QFT to authenticate basis announcements"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="Si Eve supo un pequeño porcentaje de bits (en ruido aceptable <11%), aplicar un hash universal acorta la clave resultante garantizando que Eve tenga información exponencialmente cercana a 0.",
                    en="Privacy amplification hashes a slightly noisy reconciled string into a shorter final key completely uncorrelated from Eve.",
                ),
            ),
            QuizQuestion(
                id="q5-decoy-states",
                prompt=BiText(
                    es="¿Contra qué ataque físico específico sobre fuentes láser imperfectas (pulsos que ocasionalmente llevan ≥ 2 fotones) protege el protocolo 'Decoy-State BB84'?",
                    en="Against which real-world vulnerability in attenuated laser pulses (occasionally emitting ≥ 2 photons) does 'Decoy-State BB84' defend?",
                ),
                options=[
                    BiText(es="Photon-Number-Splitting (PNS), detectando robo con intensidades variables", en="Photon-Number-Splitting (PNS), catching split photons via variable pulse intensity"),
                    BiText(es="Ataque cuántico cuadrático de Grover contra claves simétricas AES-128", en="Quadratic Grover search attacking symmetric AES-128 ciphertexts"),
                    BiText(es="Desbordamiento de precisión en coma flotante al tabular bases clásicas", en="Floating-point truncation rounding during software basis reconciliation"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Al mezclar señales con intensidades 'señuelo' (decoy), Alice y Bob miden por separado la transmitancia de pulsos de 1 fotón, bloqueando ataques PNS.",
                    en="Randomizing decoy pulse intensities lets Alice & Bob tightly bound single-photon channel yield and defeat PNS eavesdropping.",
                ),
            ),
        ],
    },
    "crypto-nist-pqc-networks": {
        "section1_checkpoint": QuizQuestion(
            id="chk-lwe-noise",
            prompt=BiText(
                es="Comprueba antes de seguir: en criptografía de retículos (ML-KEM / LWE), si elimináramos por completo el término pequeño de error 'e' dejando simplemente b = A·s (mod q), ¿seguiría siendo seguro frente a un computador clásico?",
                en="Quick Check: in lattice cryptography (LWE / ML-KEM), if we removed the small error term 'e' leaving pure noiseless b = A·s (mod q), would it remain secure even classically?",
            ),
            options=[
                BiText(es="Sí: la aritmética modular clásica mantendría la misma dureza LWE", en="Yes: prime modular arithmetic retains identical worst-case LWE hardness"),
                BiText(es="No: sin error e, b = A·s mod q cae al instante por eliminación gaussiana", en="No: without noise e, b = A·s mod q yields to Gaussian elimination fast"),
                BiText(es="Únicamente un algoritmo cuántico de Grover podría encontrar s en √q", en="Only a quantum Grover attacker could invert exact modular systems"),
            ],
            correct_index=1,
            explanation=BiText(
                es="¡El pequeño ruido secreto 'e' en b = As + e mod q es el ingrediente mágico que convierte álgebra lineal trivial en un problema duro de retículos (SVP/BDD) incluso para QPUs!",
                en="That tiny secret error vector 'e' transforms trivial Gaussian elimination into hard worst-case lattice geometry resistant to Shor and Grover alike.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico y Código: Juguete Learning With Errors (LWE) y Red de Entanglement Swapping",
                    en="3. Worked Numerical Example: Toy Learning With Errors (LWE) Roundtrip & Repeater Swapping",
                ),
                body=BiText(
                    es="Veamos cómo cifra y descifra 1 bit un esquema LWE aritmético sobre módulo primo $q = 97$:\n1) **Clave privada**: vector pequeño secreto $s \\in \\{0, 1, 2\\}^4$.\n2) **Clave pública**: matriz aleatoria $A \\pmod{97}$ y $b = (A\\cdot s + e) \\pmod{97}$ con ruido pequeño $e \\in \\{-1, 0, 1\\}$.\n3) **Cifrado de bit $m \\in \\{0, 1\\}$**: se suma un subconjunto aleatorio de filas formando $(u, v) = (r^T A, r^T b + m \\cdot \\lfloor q/2 \\rfloor) \\pmod q$.\n4) **Descifrado**: el receptor calcula $v - u \\cdot s \\equiv r^T e + m \\cdot 48 \\pmod{97}$: como $r^T e$ es pequeño (ej. $|r^T e| < 15$), si el residuo cae cerca de $0$ el bit fue `0`; si cae cerca de $48$ ($\approx q/2$) el bit fue `1` ✓!",
                    en="Trace bit encryption/decryption in a toy mod-$q=97$ Learning With Errors scheme:\n1) Secret key $s \\in \\{0,1,2\\}^4$; Public key $(A, b = A\\cdot s + e \\bmod 97)$ with tiny noise $e$.\n2) Encrypt bit $m\\in\\{0,1\\}$ by masking $(u, v) = (r^T A, r^T b + m \\lfloor 97/2\\rfloor) \\bmod 97$.\n3) Decrypt via $d = (v - u\\cdot s) \\bmod 97 \\equiv r^T e + 48 m$: values near $0$ decode to `0`, values near $48$ decode to `1`! No quantum algorithm known breaks Module-LWE cleanly.",
                ),
                equations=[
                    r"\text{LWE: } b = A s + e \pmod q, \qquad d = (v - u \cdot s) \bmod q \approx m \left\lfloor \frac{q}{2} \right\rfloor + \text{pequeño ruido}",
                ],
                code_example=(
                    "import numpy as np\n\n"
                    "q = 97\n"
                    "rng = np.random.default_rng(7)\n"
                    "s = rng.integers(0, 3, size=4)\n"
                    "A = rng.integers(0, q, size=(6, 4))\n"
                    "e = rng.integers(-1, 2, size=6)\n"
                    "b = (A @ s + e) % q\n\n"
                    "for bit in (0, 1):\n"
                    "    r = rng.integers(0, 2, size=6)\n"
                    "    u = (r @ A) % q\n"
                    "    v = int((r @ b + bit * (q // 2)) % q)\n"
                    "    diff = int((v - (u @ s)) % q)\n"
                    "    dist_zero = min(diff, q - diff)\n"
                    "    decoded = 1 if dist_zero > q // 4 else 0\n"
                    "    print(f'Plain bit={bit} -> LWE noisy phase diff={diff:2d} -> Decoded={decoded}')\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Agilidad Criptográfica, Modo Híbrido y Repetidores Cuánticos",
                    en="4. Crypto-Agility, Hybrid TLS (X25519 + ML-KEM) & Quantum Repeaters",
                ),
                body=BiText(
                    es="* **Por qué hoy se despliega PQC en modo HÍBRIDO (`X25519MLKEM768` en Chrome/Cloudflare/TLS 1.3)**: combinar un algoritmo clásico probado (`ECDH X25519`) + el nuevo estándar PQC (`ML-KEM-768`) garantiza que la comunicación sea al menos tan segura como el **más fuerte de los dos**.\n* **¿Cuál PQC elegir?** **ML-KEM** (FIPS 203) para intercambio de claves; **ML-DSA** (FIPS 204) para firmas de propósito general rápidas; **SLH-DSA** (FIPS 205) como firma ultra-conservadora que depende únicamente de la seguridad de hashes (sin supuestos algebraicos de retículos) y **HQC** como respaldo KEM basado en códigos correctores de errores.",
                    en="* **Hybrid PQC in TLS 1.3 today (`X25519MLKEM768`)**: concatenating classical `X25519` + `ML-KEM-768` guarantees security as strong as the stronger primitive against both classical cryptanalysis and future Q-Day machines.\n* **Choosing NIST PQC tools**: **ML-KEM** (key exchange), **ML-DSA** (fast general-purpose lattice signatures), **SLH-DSA** (conservative stateless hash-only signatures), and **HQC** (code-based KEM diversity).",
                ),
                checkpoint=QuizQuestion(
                    id="chk-pqc-hybrid-tls",
                    prompt=BiText(
                        es="¿Por qué los navegadores modernos y servidores TLS 1.3 despliegan modos híbridos como `X25519 + ML-KEM-768` durante esta década de transición?",
                        en="Why do modern browsers and TLS 1.3 servers use hybrid key exchange (`X25519 + ML-KEM-768`) during this transition decade?",
                    ),
                    options=[
                        BiText(es="Para ejecutar protocolos QKD cuánticos sobre redes inalámbricas Wi-Fi", en="To transmit entangled photonic QKD frames over Wi-Fi routers"),
                        BiText(es="Para reducir la longitud de clave pública a solamente 8 bytes fijos", en="To compress handshake public keys down to 8 fixed bytes"),
                        BiText(es="Para unir dureza cuántica (ML-KEM) y defensa clásica probada (X25519)", en="To pair quantum hardness (ML-KEM) with proven classical defense (X25519)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="En el intercambio híbrido, la clave de sesión final mezcla ambos secretos compartidos: el atacante tendría que romper AMBOS algoritmos.",
                        en="Hybrid KEM combines both shared secrets in key derivation, forcing attackers to defeat both classical and lattice hardness simultaneously.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-entanglement-swap",
                prompt=BiText(
                    es="En un repetidor cuántico con tres nodos Alice (A), Estación Intermedia (R) y Bob (B): A–R comparten un par de Bell y R–B otro par de Bell que nunca viajaron de extremo a extremo. ¿Qué operación realiza R para entrelazar directamente A y B a larga distancia?",
                    en="In a quantum repeater spanning Alice (A), Middle Station (R), and Bob (B) with two short-range Bell pairs A–R and R–B, how does R entangle A directly with B?",
                ),
                options=[
                    BiText(es="Medición conjunta de Bell en R + 2 bits clásicos (swapping)", en="Joint Bell-basis measurement at R + 2 classical bits (swapping)"),
                    BiText(es="Amplificar ópticamente el fotón mediante un repetidor EDFA", en="Optically cloning photons inside an active EDFA laser amplifier"),
                    BiText(es="Aplicar una compuerta Toffoli continua sin efectuar mediciones", en="Running a unitary Toffoli step while omitting intermediate readout"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="El entanglement swapping teletransporta el entrelazamiento mismo extendiendo correlaciones cuánticas sin que ningún fotón único sobreviva toda la pérdida exponencial de fibra.",
                    en="Entanglement swapping teleports entanglement across repeater segments, overcoming exponential fiber attenuation.",
                ),
            ),
            QuizQuestion(
                id="q4-slhdsa-hash",
                prompt=BiText(
                    es="¿Qué diferencia filosófica y de riesgo hace valioso tener SLH-DSA (FIPS 205 / SPHINCS+) además de ML-DSA (FIPS 204)?",
                    en="What makes SLH-DSA (FIPS 205 / SPHINCS+) valuable alongside ML-DSA (FIPS 204)?",
                ),
                options=[
                    BiText(es="Funciona enteramente en comunicaciones cifradas sin claves públicas", en="Operates transparently across networks without any public verification key"),
                    BiText(es="Depende solo de hashes sin retículos dando respaldo conservador", en="Relies strictly on cryptographic hashes (zero lattice assumptions)"),
                    BiText(es="Produce firmas digitales más cortas que el estándar clásico ECDSA", en="Generates digital signatures physically smaller than legacy ECDSA"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="Las firmas basadas en hashes son la tecnología post-cuántica matemáticamente más conservadora y estudiada desde Merkle/Lamport (años 70), ideal para firmware/CA raíz.",
                    en="Hash-based signatures trace back to 1970s Merkle trees and need zero structured algebraic hardness—ideal for long-lived root CAs and firmware.",
                ),
            ),
            QuizQuestion(
                id="q5-hqc-code",
                prompt=BiText(
                    es="¿Sobre qué familia matemática descansa el estándar complementario de encapsulación de claves HQC (elegido por NIST para diversidad fuera de retículos junto a ML-KEM)?",
                    en="Which mathematical hardness family underpins NIST's backup KEM standard HQC (selected for non-lattice diversity alongside ML-KEM)?",
                ),
                options=[
                    BiText(es="Factorización clásica de enteros primos grandes (tipo RSA clásico)", en="Factorization of large integer composite primes (classical RSA-style)"),
                    BiText(es="Logaritmo discreto sobre curvas elípticas estándar de Montgomery", en="Discrete logarithm computations across standard elliptic curves"),
                    BiText(es="Decodificación de códigos lineales cuasi-cíclicos (Code-Based)", en="Decoding quasi-cyclic error-correcting linear codes (Code-Based)"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="HQC (Hamming Quasi-Cyclic) no depende de Module-LWE; si alguna vez apareciera un ataque contra retículos estructurados, HQC ofrece diversidad inmediata.",
                    en="Code-based HQC guarantees diversity: if structured lattice assumptions were ever weakened, HQC provides an independent fallback.",
                ),
            ),
        ],
    },
    # =========================================================================
    # SPEC 7 — QUANTUM MACHINE LEARNING & COMBINATORIAL OPTIMIZATION
    # =========================================================================
    "qml-pqc-kernels-shift": {
        "section1_checkpoint": QuizQuestion(
            id="chk-ps-identity",
            prompt=BiText(
                es="Comprueba antes de seguir: aplicamos Ry(θ) sobre |0⟩ y medimos Z = |0⟩⟨0| − |1⟩⟨1|, cuyo valor esperado exacto es ⟨Z⟩(θ) = cos(θ). Si evalúas la regla Parameter-Shift ½[cos(θ+π/2) − cos(θ−π/2)], ¿qué derivada exacta obtienes?",
                en="Quick Check: apply Ry(θ) to |0⟩ and measure ⟨Z⟩(θ) = cos(θ). What exact derivative does the Parameter-Shift formula ½[cos(θ+π/2) − cos(θ−π/2)] return?",
            ),
            options=[
                BiText(es="+cos(θ) invariante como autoestado periódico simétrico", en="+cos(θ) unchanged as a periodic symmetric eigenstate"),
                BiText(es="0 siempre al cancelarse desplazamientos opuestos simétricos", en="0 identically as symmetric opposing step shifts cancel"),
                BiText(es="−sin(θ) exacto para todo θ sin aproximación de paso pequeño", en="−sin(θ) identically exact for all θ without small-step limits"),
            ],
            correct_index=2,
            explanation=BiText(
                es="cos(θ + π/2) = −sin(θ) y cos(θ − π/2) = +sin(θ). Luego ½(−sin(θ) − sin(θ)) = −sin(θ) = d/dθ cos(θ) idénticamente!",
                en="By trig identities ½(−sin(θ) − sin(θ)) = −sin(θ) = d/dθ cos(θ) identically without taking Δθ → 0.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico y Código: Serie de Fourier por Data Re-Uploading y Kernel Cuántico",
                    en="3. Worked Example: Fourier Expressivity via Data Re-Uploading & Quantum Kernel Gram Matrix",
                ),
                body=BiText(
                    es="Un circuito de 1 solo qubit con **una** rotación de entrada $R_x(x)$ solo representa frecuencias $\\cos(x), \\sin(x)$ (grado 1). Si intercalamos **2 capas** ($U(\\theta_1) R_x(x) U(\\theta_2) R_x(x)$), ¡las fases $e^{\\pm i x/2}$ se suman generando $e^{\\pm i x}$ y frecuencias armónicas $0, 1, 2$ (**Schuld, Sweke & Meyer, PRA 2021**)! De forma dual, el **kernel cuántico** $\\kappa(x_i, x_j) = |\\langle\\Phi(x_i)|\\Phi(x_j)\\rangle|^2$ calcula similitudes en el espacio de Hilbert para alimentar modelos convexos SVM sin mesetas de entrenamiento por descenso estocástico local.",
                    en="A 1-qubit model encoding $x$ once via $R_x(x)$ only fits degree-1 trig functions. Interleaving $L=2$ data re-uploading layers doubles its accessible Fourier spectrum! Dually, the **quantum kernel** $K_{ij} = |\\langle\\Phi(x_i)|\\Phi(x_j)\\rangle|^2$ measures Hilbert-space overlap directly for convex classical kernel machines.",
                ),
                equations=[
                    r"f_{\vec{\theta}}(x) = \sum_{\omega \in \Omega} c_\omega(\vec{\theta}) e^{i \omega x}, \qquad |\Omega_{\text{1-qubit, } L \text{ capas}}| \implies \omega \in \{-L, \dots, 0, \dots, +L\}",
                ],
                code_example=(
                    "import math, numpy as np\n"
                    "from qiskit import QuantumCircuit\n"
                    "from qiskit.quantum_info import Statevector\n\n"
                    "def feature_map(x):\n"
                    "    qc = QuantumCircuit(2)\n"
                    "    for _ in range(2):  # 2 layers of data re-uploading\n"
                    "        qc.ry(x, 0); qc.ry(2 * x, 1); qc.cx(0, 1)\n"
                    "    return Statevector.from_instruction(qc)\n\n"
                    "xs = [0.0, 0.5, 1.0, math.pi]\n"
                    "svs = [feature_map(x) for x in xs]\n"
                    "K = np.array([[abs(np.vdot(a.data, b.data))**2 for b in svs] for a in svs])\n"
                    "print('Quantum Kernel Matrix K(x_i, x_j):\\n', np.round(K, 4))\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Cuándo Falla un Kernel Cuántico (Concentración Exponencial) y Parameter-Shift Multi-Paramétrico",
                    en="4. Kernel Concentration Pitfall at Scale & Multi-Gate Parameter-Shift",
                ),
                body=BiText(
                    es="* **¡Trampa de concentración de kernel!**: si tu mapa de características $U_\\phi(x)$ usa demasiados qubits y compuertas entrelazadoras genéricas, dos puntos arbitrarios $x \\neq x'$ quedan casi siempre ortogonales ($|\\langle\\Phi(x)|\\Phi(x')\\rangle|^2 \\in O(2^{-n})$), haciendo que la matriz de Gram $K$ parezca la matriz identidad $I + O(2^{-n})$ (equivalente a un **Barren Plateau** en kernels!). La solución pasa por *projected quantum kernels* o simetrías locales.\n* **¿Cuánto cuesta Parameter-Shift con $M$ parámetros?**: requiere $2M$ evaluaciones de circuito distintas (cada evaluación estima con *shots*), mucho más caro que *backpropagation* clásico ($O(1)$ pasadas en memoria), lo que obliga a cuidar el número de parámetros en QPUs físicas.",
                    en="* **Exponential Kernel Concentration**: overly expressive feature maps push unrelated inputs exponentially orthogonal ($K_{ij} \\to \\delta_{ij}$ with $O(2^{-n})$ off-diagonals), erasing generalization unless structured symmetries or **projected quantum kernels** are used.\n* **Gradient shot cost**: estimating exact Parameter-Shift across $M$ independent parameters requires $2M$ separate QPU circuit evaluations (unlike $O(1)$ classical AD), penalizing parameter-heavy circuits.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-kernel-concentration",
                    prompt=BiText(
                        es="En un algoritmo de Quantum Kernel SVM sobre 40 qubits, notas que todas las entradas fuera de la diagonal de la matriz K_ij = |⟨Φ(x_i)|Φ(x_j)⟩|² valen ~10⁻¹² indistinguibles del ruido de shots (K ≈ I). ¿Qué ocurre?",
                        en="In a 40-qubit Quantum Kernel SVM, every off-diagonal Gram entry K_ij = |⟨Φ(x_i)|Φ(x_j)⟩|² shrinks to ~10⁻¹² (K ≈ I), drowned in shot noise. What happened?",
                    ),
                    options=[
                        BiText(es="El clasificador SVM alcanzó el 100% de generalización perfecta", en="The classifier reached optimal 100% out-of-sample accuracy"),
                        BiText(es="Concentración exponencial de kernel: casi todo dato es ortogonal", en="Exponential kernel concentration: distinct points map near-orthogonally"),
                        BiText(es="Apareció un error sistemático en las rotaciones de Pauli X iniciales", en="A systematic Pauli X gate error wiped training Gram rows"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Si K ≈ I, el clasificador solo memoriza ejemplos exactos de entrenamiento y predice azar sobre cualquier punto nuevo.",
                        en="When K ≈ I within shot noise, kernel learners memorize training points purely and fail to generalize.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-shift-eigen-general",
                prompt=BiText(
                    es="¿Cuándo aplica exactamente la fórmula estándar de desplazamiento ±π/2 (con coeficiente 1/2)?",
                    en="When does the standard ±π/2 shift rule (with 1/2 prefactor) hold strictly analytically?",
                ),
                options=[
                    BiText(es="Únicamente cuando θ está muy cerca del ángulo trivial cero", en="Strictly when parameter θ sits infinitesimally close to zero"),
                    BiText(es="Solamente en circuitos planos de 1 solo qubit sin compuertas CX", en="Solely on single-qubit circuits containing zero entangling CX gates"),
                    BiText(es="Cuando el generador G de exp(−iθG/2) tiene 2 autovalores ±1", en="When generator G of exp(−iθG/2) has two eigenvalues ±1"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="Si el generador tiene ≥3 autovalores distintos (ej. suma de Paulis sin descomponer), la regla se generaliza a desplazamiento multipunto de 4+ términos.",
                    en="Two-eigenvalue generators G² = I guarantee the clean 2-point ±π/2 shift; higher-spectrum generators require generalized multi-shift rules.",
                ),
            ),
            QuizQuestion(
                id="q4-data-reuploading",
                prompt=BiText(
                    es="¿Por qué funciona el truco de 'Data Re-Uploading' (repetir rotaciones con el dato de entrada x varias veces intercaladas con pesos entrenables) incluso con 1 solo qubit?",
                    en="Why does 'Data Re-Uploading' boost a quantum neural network's expressive power even on a single qubit?",
                ),
                options=[
                    BiText(es="Cada repetición amplía las frecuencias ω en la serie de Fourier f(x)", en="Each repeat widens frequencies ω in truncated Fourier series f(x)"),
                    BiText(es="Permite clonar estados desconocidos de entrada en varias copias", en="Enables cloning unknown input feature states into parallel wires"),
                    BiText(es="Reduce dinámicamente la tasa física de relajación T₁ del hardware", en="Physically extends chip T₁ lifetimes across extra circuit steps"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Pérez-Salinas et al. y Schuld et al. probaron el teorema universal de aproximación en 1 qubit vía re-uploading: el número de re-codificaciones determina la frecuencia máxima del modelo.",
                    en="Repeating data encodings widens the accessible frequency spectrum, making single/few-qubit models universal function approximators.",
                ),
            ),
            QuizQuestion(
                id="q5-qcbm",
                prompt=BiText(
                    es="¿En qué se diferencia una Quantum Circuit Born Machine (QCBM) de un regresor VQE/QML estándar?",
                    en="How does a Quantum Circuit Born Machine (QCBM) differ from an expectation-value QML regressor?",
                ),
                options=[
                    BiText(es="QCBM únicamente resuelve ecuaciones diferenciales lineales de Poisson", en="QCBM strictly solves classical linear differential equations only"),
                    BiText(es="QCBM entrena muestreo generativo P_θ(x)=|⟨x|ψ(θ)⟩|² vía Sampler", en="QCBM trains generative Born distributions P_θ(x)=|⟨x|ψ(θ)⟩|² via Sampler"),
                    BiText(es="QCBM trabaja sin parámetros variacionales entrenables sobre la QPU", en="QCBM trains purely non-parameterized fixed hardware stabilizers"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="Las QCBMs explotan directamente la Regla de Born como modelo generativo nativo de distribuciones discretas complejas (ej. finanzas, grafos, moléculas discretas).",
                    en="QCBMs use Born sampling natively for generative modeling over combinatorial binary distributions.",
                ),
            ),
        ],
    },
    "qml-barren-qaoa": {
        "section1_checkpoint": QuizQuestion(
            id="chk-bp-local-vs-global",
            prompt=BiText(
                es="Comprueba antes de seguir: incluso con circuitos de poca profundidad O(1), Cerezo et al. (Nature Comm. 2021) demostraron que elegir una función de costo GLOBAL |0…0⟩⟨0…0| en lugar de una LOCAL (1−Z_i)/2 induce Barren Plateaus. ¿Por qué?",
                en="Quick Check: even at shallow O(1) circuit depth, choosing a GLOBAL cost projector |0…0⟩⟨0…0| triggers Barren Plateaus whereas local Pauli sums Z_i do not. Why?",
            ),
            options=[
                BiText(es="Porque la probabilidad inicial aleatoria de todos los n bits a '0' cae como 1/2ⁿ", en="Because matching ALL n bits to '0' decays as ~1/2ⁿ flattening landscapes"),
                BiText(es="Porque los observables Pauli locales dejan de ser operadores hermíticos válidos", en="Because local single-qubit Pauli Z sums cease to stay Hermitian observables"),
                BiText(es="Porque la compuerta Hadamard pierde unitariedad en profundidades constantes", en="Because Hadamard layers lose exact unitarity at O(1) constant circuit depth"),
            ],
            correct_index=0,
            explanation=BiText(
                es="El objetivo global |0…0⟩⟨0…0| forma una 'aguja en un pajar' exponencial de área 2⁻ⁿ incluso con 1 capa; costos locales ∑ (I − Z_i)/2 mantienen varianza polinomial en profundidad O(log n)!",
                en="Global projectors form an exponentially tiny needle-in-a-haystack target (width ~2⁻ⁿ); replacing them with local cost sums preserves trainability at shallow depth.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico y Código: Midiendo el Desplome de Varianza en Barren Plateaus (n=2 vs n=5)",
                    en="3. Worked Experiment: Empirically Observing Barren Plateau Variance Collapse (n=2 → 5)",
                ),
                body=BiText(
                    es="Midamos directamente en Qiskit 2.x la varianza del gradiente $\\partial_{\\theta_0} \\langle |0\\dots0\\rangle\\langle 0\\dots0| \\rangle$ sobre un *ansatz* aleatorio `ry + cz/cx` en anillo cuando subimos de $n=2$ a $n=5$ qubits:\n* En $n=2$ qubits (espacio $2^2=4$), $\\operatorname{Var}(\\partial_{\\theta_0} C) \\sim 10^{-2}$: el optimizador encuentra fácilmente pendiente clara.\n* En $n=5$ qubits (espacio $2^5=32$), la varianza cae más de $10\\times$ (hacia $O(2^{-n})$): con 100 qubits, los gradientes típicos serían $10^{-30}$, ¡requiriendo $\\sim 10^{60}$ shots para distinguir la pendiente del ruido de muestreo!",
                    en="Measure $\\operatorname{Var}(\\partial_{\\theta_0}\\langle P_{0\\dots 0}\\rangle)$ on random parameterized circuits in Qiskit 2.x as $n$ grows from 2 to 5:\n* At $n=2$, variance sits near $\\sim 10^{-2}$ with crisp gradients.\n* At $n=5$, variance plummets exponentially! Scaling this naive ansatz to 50+ qubits forces shot budgets exceeding $2^{2n}$, proving why random HEAs fail without problem structure.",
                ),
                equations=[
                    r"N_{\text{shots necesarios}} \propto \frac{1}{\operatorname{Var}(\partial_\theta C)} \in \Omega(2^n) \implies \text{No escalable si hay Barren Plateau}",
                ],
                code_example=(
                    "import math, numpy as np\n"
                    "from qiskit import QuantumCircuit\n"
                    "from qiskit.quantum_info import Statevector\n\n"
                    "def grad_zero_proj(n, params):\n"
                    "    def eval_c(p):\n"
                    "        qc = QuantumCircuit(n)\n"
                    "        for l in range(len(p) // n):\n"
                    "            for q in range(n): qc.ry(float(p[l*n + q]), q)\n"
                    "            for q in range(n - 1): qc.cx(q, q + 1)\n"
                    "        return float(Statevector.from_instruction(qc).probabilities()[0])\n"
                    "    p_plus = params.copy(); p_plus[0] += math.pi / 2\n"
                    "    p_minus = params.copy(); p_minus[0] -= math.pi / 2\n"
                    "    return 0.5 * (eval_c(p_plus) - eval_c(p_minus))\n\n"
                    "rng = np.random.default_rng(42)\n"
                    "for n in [2, 3, 5]:\n"
                    "    grads = [grad_zero_proj(n, rng.uniform(0, 2*math.pi, size=3*n)) for _ in range(30)]\n"
                    "    print(f'n={n} qubits -> Var(dC/dtheta_0) = {np.var(grads):.6f}')\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. El Equilibrio Expresividad vs. Simulabilidad Clásica y Cuándo Usar QAOA",
                    en="4. The Trainability–Simulability Dilemma & Practical QAOA Engineering",
                ),
                body=BiText(
                    es="* **La gran tensión teórica de 2024–2026 (Cerezo et al.)**: todo método diseñado para demostrar *ausencia garantizada de barren plateaus* restringe el álgebra de Lie dinámica (**DLA**) a dimensión polinomial... ¡lo cual a su vez permite simular la evolución en un clúster clásico! ¿Dónde vive entonces la verdadera ventaja en QML? En **inicializaciones cálidas** (warm-start), **QML geométrico con simetrías** físicas o datos **directamente cuánticos** procedentes de sensores o simulación molecular.\n* **Regla práctica para QAOA**: el QAOA con $p=1$ rara vez supera las heurísticas clásicas Goemans–Williamson en grafos grandes; se investiga en $p$ moderado junto a concentración de parámetros (transferir ángulos $(\\vec{\\gamma}, \\vec{\\beta})$ óptimos desde instancias pequeñas o medias).",
                    en="* **Trainability vs. Simulability (Cerezo et al. 2024/2025)**: nearly every architecture with provable absence of barren plateaus has a polynomially sized Dynamical Lie Algebra (DLA)—often making it classically simulable! Promising paths forward focus on **warm-starts** (starting inside a narrow valley), **geometric equivariant models**, and **quantum sensing data**.\n* **QAOA reality check**: $p=1$ QAOA serves as a conceptual stepping stone; practical optimization uses deeper $p$, **parameter concentration** (transferring optimal angles), and warm-starting.",
                ),
                checkpoint=QuizQuestion(
                    id="chk-dla-simulability",
                    prompt=BiText(
                        es="¿Por qué sorprendió al campo el resultado de Cerezo et al. sobre la 'paradoja entre ausencia de Barren Plateaus y simulabilidad clásica'?",
                        en="Why did Cerezo et al.'s theorem linking 'provable absence of Barren Plateaus' to 'classical simulability' reshape QML research?",
                    ),
                    options=[
                        BiText(es="Porque demostró que ningún par de qubits puede sostener entrelazamiento", en="Because it proved multi-qubit gates cannot generate true entanglement"),
                        BiText(es="Porque prohibió ejecutar heurísticas QAOA sobre grafos combinatorios", en="Because it ruled out variational QAOA circuits on combinatorial graphs"),
                        BiText(es="Porque muchas arquitecturas entrenables confinan a un DLA clásico simulable", en="Because trainable structured designs collapse to classically simulable DLAs"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Evitar explorar el espacio exponencial completo evita el desvanecimiento O(2⁻ⁿ), pero si el subespacio resultante es pequeño también lo es la complejidad clásica—empujando hacia warm-starts fuera del régimen aleatorio.",
                        en="Escaping O(2⁻ⁿ) variance at random initialization often compresses the effective Lie algebra to polynomial size—pointing research toward informed warm-starts and genuine quantum data.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-bp-noise",
                prompt=BiText(
                    es="¿Qué ocurre con el paisaje variacional de un circuito profundo incluso si usamos un observable local cuando el hardware tiene ruido depolarizante por capa?",
                    en="Even if we pick a local cost observable, what happens to the variational landscape as circuit depth grows under hardware depolarizing noise?",
                ),
                options=[
                    BiText(es="El ruido aleatorio acelera la convergencia al suavizar mínimos falsos", en="Depolarizing noise speeds gradient convergence by smoothing fake traps"),
                    BiText(es="Noise-Induced Barren Plateau: ruido contrae a I/2ⁿ y aplana gradientes", en="Noise-Induced Barren Plateau: states contract to I/2ⁿ flattening gradients"),
                    BiText(es="Las pendientes del parámetro Parameter-Shift divergen hacia el infinito", en="Parameter-Shift expectation slopes diverge unboundedly toward infinity"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="A diferencia del BP libre de ruido (evitable con costos locales), el BP inducido por ruido aplana el paisaje independientemente del ansatz si la profundidad escala linealmente sin QEC.",
                    en="Hardware noise flattens gradients exponentially in depth regardless of observable locality, capping noisy NISQ variational depth.",
                ),
            ),
            QuizQuestion(
                id="q4-qaoa-maxcut-weight",
                prompt=BiText(
                    es="En MaxCut sobre un grafo no ponderado, cada arista (i, j) contribuye (1 − Z_i Z_j)/2 al costo de corte. ¿Cuánto aporta esa fórmula si los dos vértices están en lados OPUESTOS (ej. q_i=0, q_j=1)?",
                    en="In MaxCut, each edge (i, j) contributes (1 − Z_i Z_j)/2 to the cut value. What value does this term return when vertices i and j lie in OPPOSITE partitions (e.g., 0 and 1)?",
                ),
                options=[
                    BiText(es="(1 − (+1)(−1))/2 = +1 contando la arista cortada", en="(1 − (+1)(−1))/2 = +1 counting a cut edge"),
                    BiText(es="0 porque los signos opuestos anulan el producto", en="0 because opposing spin eigenvalues cancel out"),
                    BiText(es="−1 penalizando los nodos de partición alterna", en="−1 penalizing vertices across opposite clusters"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Z|0⟩ = +1|0⟩ y Z|1⟩ = −1|1⟩, por lo que Z_i Z_j = −1 cuando difieren (arista cortada = 1) y +1 cuando coinciden (arista no cortada = 0).",
                    en="Opposite bits give Z_i Z_j = −1 → (1−(−1))/2 = +1, while equal bits give Z_i Z_j = +1 → 0.",
                ),
            ),
            QuizQuestion(
                id="q5-qaoa-p-limit",
                prompt=BiText(
                    es="Al aumentar el número de capas p → ∞ en QAOA sobre cualquier problema combinatorio, ¿con qué teorema clásico converge garantizando encontrar el óptimo exacto?",
                    en="As QAOA layer count p → ∞ increases on a combinatorial problem, which physical theorem guarantees convergence toward the exact optimal cut?",
                ),
                options=[
                    BiText(es="Teorema de No-Clonación que protege copias exactas en cada capa p", en="The No-Cloning Theorem safeguarding intermediate candidate states"),
                    BiText(es="Teorema de Solovay–Kitaev sobre aproximación polilogarítmica Clifford+T", en="Solovay–Kitaev Theorem governing polylog Clifford+T approximation"),
                    BiText(es="Teorema Adiabático Cuántico (QAOA discretiza el camino adiabático)", en="Quantum Adiabatic Theorem (QAOA Trotterizes an adiabatic sweep)"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="Por construcción de Trotter, alternar H_C y H_M aproxima cualquier camino adiabático de recocido conforme p crece.",
                    en="Alternating e^{-iγH_C} and e^{-iβH_M} Trotterizes an adiabatic sweep, recovering the exact optimum in the p → ∞ limit.",
                ),
            ),
        ],
    },
    "qml-annealing-adiabatic": {
        "section1_checkpoint": QuizQuestion(
            id="chk-qubo-penalty",
            prompt=BiText(
                es="Comprueba antes de seguir: queremos codificar como QUBO sin restricciones ('Unconstrained') la restricción dura de que dos tareas binarias x₁ y x₂ NO se ejecuten al mismo tiempo (penalizar si x₁=1 y x₂=1). ¿Qué término de penalización cuadrático con peso λ > 0 añadiríamos al objetivo de minimización?",
                en="Quick Check: to enforce inside an unconstrained QUBO that two binary tasks x₁, x₂ NEVER run together (x₁·x₂ = 0), which quadratic penalty term with λ > 0 should we add to the minimization cost?",
            ),
            options=[
                BiText(es="− λ · x₁ · x₂ favoreciendo activar ambas tareas al mismo tiempo", en="− λ · x₁ · x₂ rewarding executing both binary tasks concurrently"),
                BiText(es="+ λ · (x₁ − x₂) manteniendo balance entre ambas decisiones pares", en="+ λ · (x₁ − x₂) enforcing signed balance across binary variables"),
                BiText(es="+ λ · x₁ · x₂ (0 si seguras, +λ > 0 si ambas x₁=1 y x₂=1)", en="+ λ · x₁ · x₂ (0 whenever safe, +λ > 0 iff both x₁=1 and x₂=1)"),
            ],
            correct_index=2,
            explanation=BiText(
                es="Para x_i ∈ {0, 1}, el producto x₁·x₂ es 1 únicamente en el caso prohibido (1,1). Sumar +λ x₁x₂ convierte restricciones lógicas duras en paisaje energético QUBO!",
                en="For binary variables, x₁·x₂ equals 1 exclusively when both are active; adding +λ x₁x₂ encodes mutual exclusion directly into the energy matrix Q.",
            ),
        ),
        "extra_sections": [
            LessonSection(
                title=BiText(
                    es="3. Ejemplo Numérico y Código: Conversión Completa QUBO → Hamiltoniano Ising y Brecha Espectral",
                    en="3. Worked Numerical Example: Converting a QUBO Objective to Ising Spin Hamiltonian",
                ),
                body=BiText(
                    es="Convirtamos el problema QUBO mínimo $f(x_0, x_1) = -3 x_0 - 2 x_1 + 6 x_0 x_1$ (`x_i ∈ {0, 1}`, donde claramente el óptimo es elegir $x_0 = 1, x_1 = 0$ con costo $-3$, evitando la penalización $+6$!):\n1) Sustituimos $x_0 = \\frac{1 - Z_0}{2}$ y $x_1 = \\frac{1 - Z_1}{2}$.\n2) Expandiendo $x_0 x_1 = \\frac{1}{4}(1 - Z_0 - Z_1 + Z_0 Z_1)$:\n$H_P = -\\frac{3}{2}(1 - Z_0) - (1 - Z_1) + \\frac{6}{4}(1 - Z_0 - Z_1 + Z_0 Z_1) = -1 - \\frac{1}{2} Z_1 + \\frac{3}{2} Z_0 Z_1$.\n3) Al evaluar en `|01⟩` ($x_0=1, x_1=0 \\iff Z_0=-1, Z_1=+1$): energía $= -1 - 0.5(1) + 1.5(-1)(1) = \\mathbf{-3.0}$ ✓ exacto!",
                    en="Convert the 2-variable QUBO $f(x_0, x_1) = -3 x_0 - 2 x_1 + 6 x_0 x_1$ directly into Ising form via $x_i = (1 - Z_i)/2$:\n1) Expand $6 x_0 x_1 = 1.5(1 - Z_0 - Z_1 + Z_0 Z_1)$.\n2) Collect Pauli terms: $H_P = -1.0\\,II - 0.5\\,ZI + 1.5\\,ZZ$.\n3) Evaluate on Qiskit bitstring `01` ($q_1=0\\implies Z_1=+1$, $q_0=1\\implies Z_0=-1$): energy $= -1.0 - 0.5 - 1.5 = \\mathbf{-3.0}$! Inspect the minimum spectral gap $\\Delta(s)$ along the adiabatic sweep $H(s) = (1-s)(-X_0 - X_1) + s H_P$ in code.",
                ),
                equations=[
                    r"x_i = \frac{1 - Z_i}{2} \implies f(x_0,x_1) = -3x_0 - 2x_1 + 6x_0x_1 \equiv -1.0 I - 0.5 Z_1 + 1.5 Z_0 Z_1",
                ],
                code_example=(
                    "import numpy as np\n"
                    "from qiskit.quantum_info import SparsePauliOp\n\n"
                    "# Little-endian: ZI acts with Z on q1 (left bit) and I on q0 (right bit)\n"
                    "H0 = SparsePauliOp.from_list([('IX', -1.0), ('XI', -1.0)])\n"
                    "HP = SparsePauliOp.from_list([('II', -1.0), ('ZI', -0.5), ('ZZ', 1.5)])\n"
                    "m0, mp = H0.to_matrix(), HP.to_matrix()\n\n"
                    "gaps = []\n"
                    "for s in np.linspace(0.0, 1.0, 21):\n"
                    "    evals = np.linalg.eigvalsh((1.0 - s) * m0 + s * mp)\n"
                    "    gaps.append((round(float(s), 2), round(float(evals[1] - evals[0]), 4)))\n"
                    "print('Exact QUBO optimal energy:', round(float(np.linalg.eigvalsh(mp)[0]), 4))\n"
                    "print('Minimum spectral gap along sweep:', min(gaps, key=lambda kv: kv[1]))\n"
                ),
            ),
            LessonSection(
                title=BiText(
                    es="4. Trampas del Annealing Real: Rango de Acoplamientos J_ij, Cadenas Minor-Embedding y Ruido Térmico",
                    en="4. Real Quantum Annealing Pitfalls: Minor-Embedding Chains, Precision & Thermal Excitation",
                ),
                body=BiText(
                    es="* **Minor-Embedding en topologías Pegasus/Zephyr**: si tu problema QUBO tiene un grafo denso donde muchas variables interactúan entre sí, el procesador físico escaso tiene que clonar una variable lógica en una **cadena de qubits físicos acoplados fuertemente** (`J_chain`). Si la cadena se rompe por fluctuaciones térmicas (~15 mK en criostato), la solución pierde calidad.\n* **Efecto de escalas grandes de penalización $\\lambda$**: si pones $\\lambda = 1000$ frente a costos reales $1$, el hardware analógico (que tiene rango dinámico finito de DACs de ~5–8 bits) ahoga las diferencias finas entre soluciones factibles!",
                    en="* **Minor-Embedding chains**: mapping dense QUBOs onto sparse Pegasus/Zephyr hardware forces splitting logical variables into strongly coupled ferromagnetic **chains** that can fracture under noise.\n* **Penalty weight Pitfall**: choosing oversized penalty $\\lambda = 1000$ squeezes real objective differences below analog control DAC precision (~5–8 bits); keep $\\lambda$ tight!",
                ),
                checkpoint=QuizQuestion(
                    id="chk-qubo-penalty-scale",
                    prompt=BiText(
                        es="En un QUBO real enviado a un quantum annealer analógico, ¿por qué es un ERROR elegir una penalización gigantesca λ = 1,000,000 cuando los pesos del costo objetivo valen entre 1 y 5?",
                        en="On analog quantum annealers, why is setting an arbitrarily huge penalty λ = 1,000,000 (against objective terms of size 1–5) counterproductive?",
                    ),
                    options=[
                        BiText(es="Porque Python y Qiskit rechazan enteros superiores al millar en QUBO", en="Because Python integer tensors overflow past thousands in QUBO tools"),
                        BiText(es="Porque normalizar a [−1, +1] encoge costos 1–5 bajo el ruido DAC", en="Because scaling to [−1, +1] buries weights 1–5 under analog DAC noise"),
                        BiText(es="Porque pesos altos convierten al recocido en factorización de Shor", en="Because huge λ forces adiabatic sweeps into Shor period finding"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Todo hamiltoniano Ising se normaliza a las energías físicas máximas del chip; elegir λ ligeramente por encima del máximo beneficio de violar una restricción preserva máxima relación señal-ruido.",
                        en="Chips normalize couplings to bounded energy scales; setting λ barely above the worst constraint violation keeps maximum dynamic range.",
                    ),
                ),
            ),
        ],
        "extra_quiz": [
            QuizQuestion(
                id="q3-onehot-qubo",
                prompt=BiText(
                    es="¿Qué polinomio QUBO cuadrático alcanza su mínimo exacto (= 0) SI Y SOLO SI exactamente UNA de tres opciones binarias x₁, x₂, x₃ es elegida (codificación One-Hot)?",
                    en="Which quadratic QUBO penalty equals its minimum (= 0) IF AND ONLY IF exactly ONE of three binary choices x₁, x₂, x₃ is selected (One-Hot constraint)?",
                ),
                options=[
                    BiText(es="λ · (x₁ + x₂ + x₃ − 1)² (cero únicamente cuando la suma es 1)", en="λ · (x₁ + x₂ + x₃ − 1)² (equals 0 strictly when sum is 1)"),
                    BiText(es="λ · (x₁ + x₂ + x₃) favoreciendo escoger cero variables activas", en="λ · (x₁ + x₂ + x₃) favoring setting every bit down to zero"),
                    BiText(es="λ · x₁ · x₂ · x₃ término cúbico penalizando tripletas juntas", en="λ · x₁ · x₂ · x₃ cubic cost penalizing selecting all three"),
                ],
                correct_index=0,
                explanation=BiText(
                    es="Al ser cuadrado de enteros, (∑ x_i − 1)² ≥ 0 siempre y vale 0 exactamente cuando ∑ x_i = 1; al expandir usando x_i² = x_i queda estrictamente cuadrático.",
                    en="Since x_i ∈ {0,1}, (∑ x_i − 1)² = 0 iff ∑ x_i = 1, and expanding with idempotency x_i² = x_i produces pure linear + pairwise quadratic terms.",
                ),
            ),
            QuizQuestion(
                id="q4-tunneling-vs-thermal",
                prompt=BiText(
                    es="¿Qué ventaja conceptual explota el Quantum Annealing (efecto túnel cuántico mediante campo transverso −Γ∑X_i) frente al Simulated Annealing clásico térmico en ciertos paisajes rugosos?",
                    en="What physical mechanism can help Quantum Annealing traverse certain thin high energy barriers compared to classical thermal Simulated Annealing?",
                ),
                options=[
                    BiText(es="Clonar sin medir copias exactas del estado de mínima energía local", en="Copying ground-state bitstrings repeatedly without projective noise"),
                    BiText(es="Tunelamiento cuántico coherente a través de barreras altas y estrechas", en="Coherent quantum tunneling straight across tall, narrow energy barriers"),
                    BiText(es="Aplicar la Transformada de Fourier QFT sobre el campo transverso", en="Executing Quantum Fourier period sampling over transverse couplers"),
                ],
                correct_index=1,
                explanation=BiText(
                    es="Si las barreras energéticas son altas pero estrechas en espacio de Hamming, el campo transverso permite tunelar hacia el valle más profundo; en barreras anchas el gap Δ_min igualmente colapsa.",
                    en="Transverse fields induce quantum tunneling across tall, thin Hamming-space barriers, though wide barriers still close spectral gaps.",
                ),
            ),
            QuizQuestion(
                id="q5-qubo-idempotent",
                prompt=BiText(
                    es="En simplificación algebraica de QUBOs con variables binarias x_i ∈ {0, 1}, ¿a qué se simplifica automáticamente cualquier término cuadrático diagonal c · x_i²?",
                    en="When simplifying QUBO expressions over binary variables x_i ∈ {0, 1}, what does any diagonal quadratic term c · x_i² simplify to?",
                ),
                options=[
                    BiText(es="Se anula idénticamente a cero al expandir elementos de la diagonal", en="Vanishes identically to zero along main QUBO matrix entries"),
                    BiText(es="Se convierte siempre en el complemento invertido c · (1 − x_i)", en="Converts universally into the flipped complement c · (1 − x_i)"),
                    BiText(es="Al término lineal c · x_i dado que 0² = 0 y 1² = 1 exactamente", en="Linear term c · x_i since idempotency x_i² = x_i holds on {0,1}"),
                ],
                correct_index=2,
                explanation=BiText(
                    es="Por idempotencia binaria x_i² = x_i, los términos lineales forman la diagonal de la matriz QUBO Q y las interacciones cruzadas x_i x_j forman los elementos fuera de la diagonal.",
                    en="Binary idempotency x_i² = x_i places linear weights along Q's diagonal and pairwise couplings off-diagonal.",
                ),
            ),
        ],
    },
}
