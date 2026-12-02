"""Specialization 5: Quantum Simulation, Chemistry & Materials Science."""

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
        en="Second quantization, Jordan-Wigner / Bravyi-Kitaev mappings, Trotterization, LCU, Qubitization & VQE/SQD",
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
                es="Segunda Cuantización y Mapeos Fermión-a-Qubit (Jordan-Wigner y Bravyi-Kitaev)",
                en="Second Quantization & Fermion-to-Qubit Mappings (Jordan-Wigner & Bravyi-Kitaev)",
            ),
            summary=BiText(
                es="Cómo traducir operadores fermiónicos antisimétricos (a†, a) a cadenas de Pauli respetando el principio de exclusión de Pauli, con puente práctico a circuitos en Qiskit.",
                en="Translating antisymmetric fermionic operators (a†, a) into Pauli strings while enforcing Fermi-Dirac statistics, bridged to Qiskit circuit compilation.",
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
                    en="Compare O(N) Pauli weight of Jordan-Wigner vs. O(log N) scaling of Bravyi-Kitaev and its CNOT-ladder circuit compilation.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Espacio de Fock, Anticonmutación Fermiónica y el Mapeo de Jordan-Wigner",
                        en="1. Fock Space, Fermionic Anticommutation & the Jordan-Wigner Mapping",
                    ),
                    body=BiText(
                        es=(
                            "En estructura electrónica *ab initio*, partimos de la aproximación de Born-Oppenheimer fijando las posiciones nucleares $\\mathbf{R}_I$ y resolvemos el problema de $N_e$ electrones en un conjunto finito de $M$ orbitales moleculares espaciales (obtenidos típicamente mediante Hartree-Fock en una base gaussiana como STO-3G, 6-31G o cc-pVDZ). Cada orbital espacial aloja dos estados de espín ($\u2191 = \\alpha$, $\\downarrow = \\beta$), generando $N = 2M$ **espín-orbitales**. En primera cuantización, la función de onda electrónica $\\Psi(\\mathbf{x}_1, \\dots, \\mathbf{x}_{N_e})$ debe ser estrictamente antisimétrica bajo permutación de cualquier par de coordenadas espín-espaciales $\\mathbf{x}_i \\leftrightarrow \\mathbf{x}_j$. Gestionar determinantes de Slater antisimetrizados en primera cuantización exige mallas espaciales enormes, por lo que la química cuántica en procesadores de puertas adopta la **segunda cuantización** sobre el espacio de Fock.\n\n"
                            "En el espacio de Fock de $N$ espín-orbitales, cada estado base se especifica mediante un vector de ocupación $|n_0 n_1 \\dots n_{N-1}\\rangle$ con $n_j \\in \\{0, 1\\}$, generado desde el vacío $|\\text{vac}\\rangle$ como $|\\mathbf{n}\\rangle = (a_0^\\dagger)^{n_0}(a_1^\\dagger)^{n_1}\\cdots (a_{N-1}^\\dagger)^{n_{N-1}}|\\text{vac}\\rangle$. Los operadores fermiónicos de creación $a_p^\\dagger$ y aniquilación $a_q$ obedecen las **relaciones canónicas de anticonmutación (CAR)**:\n"
                            "* $\\{a_p, a_q^\\dagger\\} = a_p a_q^\\dagger + a_q^\\dagger a_p = \\delta_{pq} I$,\n"
                            "* $\\{a_p, a_q\\} = \\{a_p^\\dagger, a_q^\\dagger\\} = 0$.\n\n"
                            "De $\\{a_p^\\dagger, a_p^\\dagger\\} = 2(a_p^\\dagger)^2 = 0$ emerge de forma automática el **principio de exclusión de Pauli**: ningún espín-orbital puede alojar dos electrones. En esta representación, el Hamiltoniano electrónico molecular adopta una forma universal independiente del número concreto de electrones:\n"
                            "$$H_{\\text{mol}} = E_{\\text{nuc}} + \\sum_{p,q=0}^{N-1} h_{pq} a_p^\\dagger a_q + \\frac{1}{2}\\sum_{p,q,r,s=0}^{N-1} h_{pqrs} a_p^\\dagger a_q^\\dagger a_r a_s$$\n"
                            "donde $h_{pq} = \\langle \\phi_p | (-\\frac{1}{2}\\nabla^2 - \\sum_I \\frac{Z_I}{|\\mathbf{r}-\\mathbf{R}_I|}) | \\phi_q \\rangle$ agrupa la energía cinética y la atracción núcleo-electrón (integrales de 1 electrón), mientras $h_{pqrs} = \\int d\\mathbf{x}_1 d\\mathbf{x}_2\\, \\phi_p^*(\\mathbf{x}_1)\\phi_q^*(\\mathbf{x}_2) r_{12}^{-1} \\phi_r(\\mathbf{x}_2)\\phi_s(\\mathbf{x}_1)$ codifica la repulsión coulombiana de 2 electrones (nótese el orden $a_p^\\dagger a_q^\\dagger a_r a_s$ en notación física).\n\n"
                            "Aquí surge el obstáculo fundamental del compilador cuántico: **los qubits distinguibles conmutan entre sitios diferentes** ($[X_i, X_j] = [\\sigma_i^+, \\sigma_j^-] = 0$ para $i \\neq j$), mientras los operadores fermiónicos **anticonmutan** en sitios distintos ($a_i^\\dagger a_j^\\dagger = -a_j^\\dagger a_i^\\dagger$). El mapeo de **Jordan-Wigner (JW)** (1928) resuelve esta discrepancia guardando la ocupación local $n_j \\in \\{0, 1\\}$ en la base computacional del qubit $j$, y anteponiendo una cadena de operadores $Z$ sobre todos los índices anteriores $0, 1, \\dots, j-1$: $a_j^\\dagger \\mapsto (\\prod_{k=0}^{j-1} Z_k) \\sigma_j^+$ con $\\sigma_j^+ = |1\\rangle\\langle 0| = \\frac{1}{2}(X_j - iY_j)$. Como $Z_k |n_k\\rangle = (-1)^{n_k} |n_k\\rangle$, el producto $\\prod_{k<j} Z_k$ mide exactamente la paridad acumulada $\\sum_{k<j} n_k \\bmod 2$. Sin embargo, esta simplicidad conceptual tiene un precio computacional claro: los operadores simples $a_j^\\dagger$ y los términos de salto de largo alcance $a_j^\\dagger a_i$ ($i \\ll j$) adquieren peso de Pauli $O(N)$, generando largas cadenas de compuertas entrelazantes al compilar sobre hardware."
                        ),
                        en=(
                            "In *ab initio* electronic structure, we start from the Born-Oppenheimer approximation by clamping nuclear coordinates $\\mathbf{R}_I$ and solving the $N_e$-electron problem within a finite set of $M$ spatial molecular orbitals (typically generated via Hartree-Fock in a Gaussian basis set such as STO-3G, 6-31G, or cc-pVDZ). Each spatial orbital accommodates two spin states ($\\uparrow = \\alpha$, $\\downarrow = \\beta$), producing $N = 2M$ **spin-orbitals**. In first quantization, the electronic wavefunction $\\Psi(\\mathbf{x}_1, \\dots, \\mathbf{x}_{N_e})$ must remain strictly antisymmetric under the exchange of any pair of spin-spatial coordinates $\\mathbf{x}_i \\leftrightarrow \\mathbf{x}_j$. Storing antisymmetrized Slater determinants on spatial grids requires prohibitive memory, so gate-model quantum chemistry adopts **second quantization** over Fock space.\n\n"
                            "In $N$-spin-orbital Fock space, each basis state is specified by an occupation vector $|n_0 n_1 \\dots n_{N-1}\\rangle$ with $n_j \\in \\{0, 1\\}$, built from the vacuum $|\\text{vac}\\rangle$ via $|\\mathbf{n}\\rangle = (a_0^\\dagger)^{n_0}(a_1^\\dagger)^{n_1}\\cdots (a_{N-1}^\\dagger)^{n_{N-1}}|\\text{vac}\\rangle$. Fermionic creation operators $a_p^\\dagger$ and annihilation operators $a_q$ obey the **canonical anticommutation relations (CAR)**:\n"
                            "* $\\{a_p, a_q^\\dagger\\} = a_p a_q^\\dagger + a_q^\\dagger a_p = \\delta_{pq} I$,\n"
                            "* $\\{a_p, a_q\\} = \\{a_p^\\dagger, a_q^\\dagger\\} = 0$.\n\n"
                            "From $\\{a_p^\\dagger, a_p^\\dagger\\} = 2(a_p^\\dagger)^2 = 0$, the **Pauli exclusion principle** follows automatically: no spin-orbital can ever host two electrons. In this representation, the molecular electronic Hamiltonian takes a universal form independent of particle count:\n"
                            "$$H_{\\text{mol}} = E_{\\text{nuc}} + \\sum_{p,q=0}^{N-1} h_{pq} a_p^\\dagger a_q + \\frac{1}{2}\\sum_{p,q,r,s=0}^{N-1} h_{pqrs} a_p^\\dagger a_q^\\dagger a_r a_s$$\n"
                            "where $h_{pq} = \\langle \\phi_p | (-\\frac{1}{2}\\nabla^2 - \\sum_I \\frac{Z_I}{|\\mathbf{r}-\\mathbf{R}_I|}) | \\phi_q \\rangle$ captures kinetic energy and electron-nuclear attraction (one-electron integrals), while $h_{pqrs} = \\int d\\mathbf{x}_1 d\\mathbf{x}_2\\, \\phi_p^*(\\mathbf{x}_1)\\phi_q^*(\\mathbf{x}_2) r_{12}^{-1} \\phi_r(\\mathbf{x}_2)\\phi_s(\\mathbf{x}_1)$ encodes two-electron Coulomb repulsion (note the operator ordering $a_p^\\dagger a_q^\\dagger a_r a_s$ in physicist notation).\n\n"
                            "Here lies the central compiler challenge: **distinct qubits commute across different wires** ($[X_i, X_j] = [\\sigma_i^+, \\sigma_j^-] = 0$ for $i \\neq j$), whereas fermionic operators **anticommute** across distinct sites ($a_i^\\dagger a_j^\\dagger = -a_j^\\dagger a_i^\\dagger$). The **Jordan-Wigner (JW)** transformation (1928) bridges this algebraic gap by storing local occupation $n_j \\in \\{0, 1\\}$ on qubit $j$ and prepending a Pauli-$Z$ string over all prior indices $0, 1, \\dots, j-1$: $a_j^\\dagger \\mapsto (\\prod_{k=0}^{j-1} Z_k) \\sigma_j^+$ with $\\sigma_j^+ = |1\\rangle\\langle 0| = \\frac{1}{2}(X_j - iY_j)$. Because $Z_k |n_k\\rangle = (-1)^{n_k} |n_k\\rangle$, the product $\\prod_{k<j} Z_k$ evaluates the exact cumulative occupation parity $\\sum_{k<j} n_k \\bmod 2$. However, this conceptual clarity comes with a steep hardware cost: single creation operators $a_j^\\dagger$ and long-range hopping terms $a_j^\\dagger a_i$ ($i \\ll j$) acquire $O(N)$ Pauli weight, inflating two-qubit gate depth."
                        ),
                    ),
                    equations=[
                        r"a_j^\dagger \mapsto \left(\prod_{k=0}^{j-1} Z_k\right) \frac{X_j - iY_j}{2}, \quad H_{\text{mol}} = \sum_{p,q} h_{pq} a_p^\dagger a_q + \frac{1}{2}\sum_{p,q,r,s} h_{pqrs} a_p^\dagger a_q^\dagger a_r a_s",
                    ],
                    callout=BiText(
                        es="Regla nemotécnica clave: en Jordan-Wigner la ocupación es local O(1) y la paridad es no local O(N); en el mapeo de Paridad ocurre exactamente lo contrario, y Bravyi-Kitaev equilibra ambos en O(log N).",
                        en="Key rule of thumb: in Jordan-Wigner occupation is local O(1) while parity is nonlocal O(N); the Parity mapping flips this trade-off, and Bravyi-Kitaev balances both at O(log N).",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-jw-anticommute",
                        prompt=BiText(
                            es="Comprueba antes de seguir: en el mapeo Jordan-Wigner sobre 3 orbitales, el operador de creación en el orbital j=2 lleva delante Z₀ Z₁. Si actúas primero en q₀ (creando un electrón) y luego en q₂, ¿por qué aparece un signo menos cuando intercambias el orden?",
                            en="Quick Check: in Jordan-Wigner over 3 orbitals, orbital j=2 carries a Z₀ Z₁ parity string. Why does flipping creation order on q₀ and q₂ yield an antisymmetric (−1) sign?",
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
                            en="Z₀|0⟩ = +|0⟩ and Z₀|1⟩ = −|1⟩ literally count parity (-1)^(occupied orbitals < j), enforcing Fermi-Dirac statistics on commuting qubits.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Mapeo de Paridad, Bravyi-Kitaev (Árbol de Fenwick), Tapering Z₂ y Escaleras CNOT",
                        en="2. Parity Mapping, Bravyi-Kitaev (Fenwick Tree), Z₂ Tapering & CNOT Ladders",
                    ),
                    body=BiText(
                        es=(
                            "¿Es inevitable pagar peso $O(N)$ por operador fermiónico? No. Observa que Jordan-Wigner almacena en el qubit $j$ la ocupación $n_j$, obligando a leer todos los qubits $0 \\dots j-1$ para conocer la paridad $\\sum_{k<j} n_k \\bmod 2$. El mapeo dual, denominado **mapeo de Paridad**, invierte la matriz lineal sobre $\\mathbb{F}_2$: cada qubit $j$ almacena la suma acumulada $p_j = \\bigoplus_{k=0}^j n_k$. Ahora consultar la paridad cuesta $O(1)$ (basta leer $Z_{j-1}$), pero actualizar la ocupación al crear un electrón en el sitio $j$ exige voltear todos los qubits posteriores $j, j+1, \\dots, N-1$ mediante $X_j X_{j+1}\\cdots X_{N-1}$, conservando peso $O(N)$.\n\n"
                            "La transformación **Bravyi-Kitaev (BK)** (Seeley, Richard & Love, 2012) alcanza el punto medio óptimo mediante una **matriz de Fenwick** (árbol binario implícito sobre $\\mathbb{F}_2$). Cada qubit $j$ almacena la paridad parcial de un bloque diádico de orbitales de longitud potencia de dos determinado por los ceros finales de la representación binaria de $j+1$. De este modo, todo operador $a_j^\\dagger$ solo necesita acceder a tres conjuntos logarítmicos:\n"
                            "* **Update set $U(j)$**: los ancestros en el árbol cuya suma parcial incluye a $n_j$ (actúan con $X$).\n"
                            "* **Parity set $P(j)$**: los nodos disjuntos necesarios para reconstruir $\\bigoplus_{k<j} n_k$ (actúan con $Z$).\n"
                            "* **Flip set $F(j)$**: los hijos directos de $j$ para determinar $n_j$ a partir del bit almacenado.\n\n"
                            "Como la profundidad del árbol binario es $\\lceil \\log_2 N \\rceil$, los tres conjuntos tienen cardinalidad $O(\\log N)$, reduciendo el peso medio de Pauli de $O(N)$ a $O(\\log N)$. Aunque las constantes asintóticas favorecen a JW para $N \\lesssim 16$ en chips de conectividad limitada, BK domina en simulaciones tolerantes a fallos y en arquitecturas con enrutamiento flexible.\n\n"
                            "Adicionalmente, antes de compilar ningún circuito conviene explotar las simetrías discretas exactas del Hamiltoniano mediante **Z₂ Qubit Tapering** (Bravyi et al., 2017). Un Hamiltoniano molecular real conserva el número total de electrones de espín arriba ($N_\\uparrow$), el de espín abajo ($N_\\downarrow$) y simetrías de reflexión del grupo puntual (como $C_{2v}$ o $D_{\\infty h}$). En la base de Pauli, estas leyes de conservación corresponden a generadores de Pauli independientes $S_1, \\dots, S_k$ que conmutan con todo término de $H$ ($[H, S_r] = 0$). Mediante una rotación Clifford $U_C$ de bajo coste, cada simetría se diagonaliza en un único qubit $U_C S_r U_C^\\dagger = Z_{q_r}$. Dentro de un sector físico fijado (por ejemplo, número par/impar de electrones $\\alpha$ y $\\beta$), cada $Z_{q_r}$ toma un autovalor fijo $\\pm 1$ y se sustituye algebraicamente por ese escalar, eliminando $k$ qubits exactos sin pérdida alguna de precisión.\n\n"
                            "**Puente para Desarrolladores de Software**: trata la ocupación fermiónica como una *bitmask* de $N$ bits (`|01⟩` significa electrón único en el orbital 0) y cada cadena de Pauli $Z^{\\otimes w}$ en un paso de evolución $\\exp(-i\\theta\\, Z^{\\otimes w})$ como un módulo compilado en tres fases: rotaciones locales de cambio de base ($H$ para $X$, $HS^\\dagger$ para $Y$), una escalera descendente de $w-1$ compuertas `CNOT` que calcula la paridad XOR sobre el último qubit, una rotación única `rz(2*theta)` en ese qubit destino y la escalera inversa de $w-1$ `CNOT`s para descomputar la paridad. Por eso recortar el peso $w$ de $O(N)$ a $O(\\log N)$ reduce directamente el recuento total de compuertas de dos qubits."
                        ),
                        en=(
                            "Is paying $O(N)$ Pauli weight per fermionic operator unavoidable? No. Notice that Jordan-Wigner stores raw occupation $n_j$ on qubit $j$, forcing any operator to inspect all prior qubits $0 \\dots j-1$ to evaluate parity $\\sum_{k<j} n_k \\bmod 2$. Its linear dual over $\\mathbb{F}_2$, the **Parity mapping**, stores cumulative sums $p_j = \\bigoplus_{k=0}^j n_k$ on qubit $j$. Parity lookups now cost $O(1)$ (just reading $Z_{j-1}$), yet updating an occupation at site $j$ requires flipping all trailing parities $j, j+1, \\dots, N-1$ with $X_j X_{j+1}\\cdots X_{N-1}$, still leaving $O(N)$ Pauli weight.\n\n"
                            "The **Bravyi-Kitaev (BK)** transformation (Seeley, Richard & Love, 2012) achieves the optimal midpoint using a **Fenwick tree** (an implicit binary tree over $\\mathbb{F}_2$). Each qubit $j$ stores the partial parity over a dyadic block of orbitals whose size matches the trailing zeros of $j+1$ in binary. Consequently, any operator $a_j^\\dagger$ touches only three logarithmic index sets:\n"
                            "* **Update set $U(j)$**: tree ancestors whose partial sum includes $n_j$ (acted on with $X$).\n"
                            "* **Parity set $P(j)$**: disjoint nodes reconstructing $\\bigoplus_{k<j} n_k$ (acted on with $Z$).\n"
                            "* **Flip set $F(j)$**: direct children of $j$ needed to decode $n_j$ from the stored parity bit.\n\n"
                            "Because binary tree depth is $\\lceil \\log_2 N \\rceil$, all three sets scale as $O(\\log N)$, compressing average Pauli weight from $O(N)$ down to $O(\\log N)$. While JW often remains competitive for $N \\lesssim 16$ on restricted planar topologies, BK pulls ahead in fault-tolerant synthesis and flexible connectivity.\n\n"
                            "Before compiling any circuit, exact discrete symmetries should also be pruned via **Z₂ Qubit Tapering** (Bravyi et al., 2017). Electronic Hamiltonians conserve spin-up electron count ($N_\\uparrow$), spin-down count ($N_\\downarrow$), and molecular point-group reflections ($C_{2v}$, $D_{\\infty h}$). In Pauli space, these conservation laws map to commuting generators $S_1, \\dots, S_k$ satisfying $[H, S_r] = 0$. A low-depth Clifford unitary $U_C$ rotates each symmetry onto a single qubit $U_C S_r U_C^\\dagger = Z_{q_r}$. Within a fixed chemical sector, $Z_{q_r}$ acts strictly as $\\pm 1$, allowing algebraic substitution that eliminates $k$ exact qubits with zero approximation error.\n\n"
                            "**Software-Engineer Bridge**: treat orbital occupation as an $N$-bit integer bitmask (`|01⟩` denotes a single electron occupying orbital 0) and compile every Pauli exponential $\\exp(-i\\theta\\, Z^{\\otimes w})$ as a three-stage macro: local basis-change rotations ($H$ for $X$, $HS^\\dagger$ for $Y$), a descending cascade of $w-1$ `CNOT` gates accumulating XOR parity onto the target wire, one single-qubit `rz(2*theta)` rotation, and the mirrored `CNOT` ladder uncomputing parity. Cutting Pauli weight $w$ from $O(N)$ to $O(\\log N)$ therefore slashes two-qubit gate depth directly across every Trotter or variational layer."
                        ),
                    ),
                    equations=[
                        r"P_{\text{JW}}(a_j^\dagger) = O(N), \quad P_{\text{BK}}(a_j^\dagger) = O(\log N), \quad U_C S_r U_C^\dagger = Z_{q_r} \implies N_q = 2M - k",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Verificación CAR de Jordan-Wigner y Mapeo del Salto a†₁ a₀ + a†₀ a₁",
                            en="Formal Derivation · Jordan-Wigner CAR Proof & Hopping Term a†₁ a₀ + a†₀ a₁",
                        ),
                        summary=BiText(
                            es="Demostración paso a paso de que las cadenas de paridad Z garantizan las reglas de anticonmutación fermiónicas y transforman el salto de dos orbitales en 0.5*(X₀X₁ + Y₀Y₁).",
                            en="Step-by-step proof that Z-parity strings enforce fermionic anticommutation and map two-orbital hopping onto 0.5*(X₀X₁ + Y₀Y₁).",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Álgebra local de escalera σ± en un sitio", en="Step 1 · Single-site ladder algebra σ±"),
                                explanation=BiText(
                                    es="Definimos σ_j^+ = (X_j - iY_j)/2 = |1⟩⟨0| y σ_j^- = (X_j + iY_j)/2 = |0⟩⟨1|. En un mismo qubit cumplen {σ_j^+, σ_j^-} = |1⟩⟨1| + |0⟩⟨0| = I y (σ_j^+)² = (σ_j^-)² = 0.",
                                    en="Define σ_j^+ = (X_j - iY_j)/2 = |1⟩⟨0| and σ_j^- = (X_j + iY_j)/2 = |0⟩⟨1|. On the same qubit they satisfy {σ_j^+, σ_j^-} = I and (σ_j^+)² = (σ_j^-)² = 0.",
                                ),
                                equation=r"\sigma_j^\pm = \frac{X_j \mp iY_j}{2}, \quad \{\sigma_j^+, \sigma_j^-\} = I, \quad Z_j \sigma_j^\pm = \mp \sigma_j^\pm",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Anticonmutación cruzada para i < j vía cadena Z", en="Step 2 · Cross-site anticommutation for i < j via Z string"),
                                explanation=BiText(
                                    es="Para i < j, a_j† contiene Z_i dentro de P_{<j} = ∏_{k<j} Z_k, mientras a_i solo toca Z_0...Z_{i-1} y σ_i^-. Como Z_i σ_i^- = +σ_i^- mientras σ_i^- Z_i = -σ_i^- (Z_i anticonmuta con X_i e Y_i), al intercambiar a_i y a_j† aparece un signo menos exacto.",
                                    en="For i < j, a_j† carries Z_i inside P_{<j} = ∏_{k<j} Z_k, whereas a_i touches Z_0...Z_{i-1} and σ_i^-. Since Z_i anticommutes with both X_i and Y_i (Z_i σ_i^- = -σ_i^- Z_i), swapping a_i and a_j† yields an exact minus sign.",
                                ),
                                equation=r"\{a_i, a_j^\dagger\} = \left(\prod_{k<i} Z_k^2\right) \left(\prod_{i<m<j} Z_m\right) \{ \sigma_i^-, Z_i \} \sigma_j^+ = 0 \quad (i < j)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Producto de salto a†₁ a₀ con identidades de Pauli", en="Step 3 · Hopping product a†₁ a₀ using Pauli identities"),
                                explanation=BiText(
                                    es="Al multiplicar a₁† a₀ = (Z₀ σ₁^+)(σ₀^-) = (Z₀ σ₀^-) ⊗ σ₁^+, usamos Z₀X₀ = iY₀ y Z₀Y₀ = -iX₀ para simplificar Z₀(X₀ + iY₀)/2 = (iY₀ + X₀)/2 = σ₀^- (o directamente porque Z₀|0⟩ = +|0⟩ sobre el estado de salida |0⟩). Expandiendo en Paulis resulta (X₀X₁ + Y₀Y₁ + iY₀X₁ - iX₀Y₁)/4.",
                                    en="Multiplying a₁† a₀ = (Z₀ σ₁^+)(σ₀^-) = (Z₀ σ₀^-) ⊗ σ₁^+ and applying Z₀X₀ = iY₀, Z₀Y₀ = -iX₀ gives Z₀ σ₀^- = σ₀^-. Expanding in Pauli matrices yields (X₀X₁ + Y₀Y₁ + iY₀X₁ - iX₀Y₁)/4.",
                                ),
                                equation=r"a_1^\dagger a_0 = \frac{1}{4}(X_0 X_1 + Y_0 Y_1 + i Y_0 X_1 - i X_0 Y_1)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Suma del conjugado hermítico y cancelación imaginaria", en="Step 4 · Adding Hermitian conjugate to cancel imaginary cross-terms"),
                                explanation=BiText(
                                    es="Sumando a₀† a₁ = (a₁† a₀)† = (X₀X₁ + Y₀Y₁ - iY₀X₁ + iX₀Y₁)/4, los términos imaginarios se cancelan exactamente, dejando un Hamiltoniano hermítico XX+YY que preserva el número de electrones.",
                                    en="Adding a₀† a₁ = (a₁† a₀)† = (X₀X₁ + Y₀Y₁ - iY₀X₁ + iX₀Y₁)/4 cancels the imaginary terms identically, leaving a particle-conserving Hermitian XX+YY interaction.",
                                ),
                                equation=r"a_1^\dagger a_0 + a_0^\dagger a_1 = \frac{1}{2}(X_0 X_1 + Y_0 Y_1), \quad a_j^\dagger a_j = \frac{I - Z_j}{2}",
                            ),
                        ],
                        takeaway=BiText(
                            es="La cadena de paridad Z entre orbitales p y q en a_p† a_q cancela exactamente para índices menores que min(p,q) y permanece solo entre min(p,q)+1 y max(p,q)-1, manteniendo localidad de bloques.",
                            en="In any hopping term a_p† a_q, Jordan-Wigner Z-strings cancel completely below min(p,q), leaving Z gates strictly on indices between min(p,q)+1 and max(p,q)-1.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Numérico y Código: Construcción Jordan-Wigner, Espacios Activos y Sector H₂",
                        en="3. Worked Example & Code: Jordan-Wigner Construction, Active Spaces & H₂ Sector",
                    ),
                    body=BiText(
                        es=(
                            "Llevemos el formalismo a un cálculo concreto verificable en Qiskit para dos sistemas estrechamente ligados: el término de salto $H_{\\text{hop}} = a_1^\\dagger a_0 + a_0^\\dagger a_1$ y el modelo de dos qubits de $\\text{H}_2$ en equilibrio ($R = 0.735\\text{ \\AA}$, base STO-3G).\n\n"
                            "Primero, consideremos la estructura matricial de $H_{\\text{hop}} = \\frac{1}{2}(X_0 X_1 + Y_0 Y_1)$ en la base computacional $\\{|00\\rangle, |01\\rangle, |10\\rangle, |11\\rangle\\}$. Como $X|0\\rangle = |1\\rangle$ y $Y|0\\rangle = i|1\\rangle$, $X_0 X_1 |00\\rangle = |11\\rangle$ mientras $Y_0 Y_1 |00\\rangle = -|11\\rangle$, por lo que su suma aniquila exactamente los sectores de 0 electrones ($|00\\rangle$) y 2 electrones ($|11\\rangle$). En cambio, dentro del subespacio de 1 electrón $\\{|01\\rangle, |10\\rangle\\}$, $X_0 X_1 |01\\rangle = |10\\rangle$ y $Y_0 Y_1 |01\\rangle = (+i)(-i)|10\\rangle = +|10\\rangle$, de modo que $H_{\\text{hop}}$ acopla $|01\\rangle \\leftrightarrow |10\\rangle$ con amplitud $+1$, dando autovalores $\\{-1, 0, 0, +1\\}$ y diagonalizándose por bloques según el número total de partículas.\n\n"
                            "En una molécula completa como $\\text{H}_2$ en STO-3G, existen 2 orbitales moleculares espaciales (enlazante $\\sigma_g$ y antienlazante $\\sigma_u^*$), es decir, **4 espín-orbitales** ($\\sigma_g\\alpha, \\sigma_g\\beta, \\sigma_u^*\\alpha, \\sigma_u^*\\beta$) que tras Jordan-Wigner ocupan 4 qubits y 15 cadenas de Pauli. Al aplicar mapeo de Paridad más *tapering* sobre las dos paridades exactas de espín ($N_\\alpha = 1$, $N_\\beta = 1$, codificadas por las simetrías $Z_0 Z_1$ y $Z_2 Z_3$ en el registro completo), ambos qubits redundantes quedan fijados algebraicamente y el sistema se comprime sin error al Hamiltoniano de 2 qubits usado en el laboratorio `vqe_h2_ansatz`: `(-1.0524 II + 0.3979 IZ - 0.3979 ZI - 0.0113 ZZ + 0.1809 XX)`. Nota importante sobre convenciones de signo: en `vqe_h2_ansatz` (`x(0); ry(0.223, 1); cx(1, 0)`), el ángulo `+0.223` produce las mismas probabilidades de ocupación sobre `|01⟩` y `|10⟩` (conservando estrictamente el sector con probabilidad 1.0), mientras que en el minimizador VQE de la Lección 3 el signo relativo de `+0.1809 XX` selecciona $\\theta^* \\approx -0.2235\\text{ rad}$ como estado fundamental.\n\n"
                            "Cuando una molécula supera el límite manipulable de qubits (como $\\text{N}_2$ en cc-pVDZ con 28 orbitales = 56 espín-orbitales), seleccionamos un **espacio activo completo (CAS: Complete Active Space)** denotado $\\text{CAS}(N_e^{\\text{act}}, M_{\\text{act}})$: congelamos los orbitales internos (*core*) doblemente ocupados incorporando su campo medio al potencial efectivo de un cuerpo $h_{pq}^{\\text{eff}}$, y descartamos los orbitales virtuales de muy alta energía para concentrar los qubits en la ventana química HOMO-LUMO."
                        ),
                        en=(
                            "Let us carry this formalism into a concrete calculation verified in Qiskit across two tightly connected systems: the two-site hopping operator $H_{\\text{hop}} = a_1^\\dagger a_0 + a_0^\\dagger a_1$ and the equilibrium $\\text{H}_2$ 2-qubit model ($R = 0.735\\text{ \\AA}$, STO-3G basis).\n\n"
                            "First examine the explicit matrix structure of $H_{\\text{hop}} = \\frac{1}{2}(X_0 X_1 + Y_0 Y_1)$ in the two-qubit computational basis $\\{|00\\rangle, |01\\rangle, |10\\rangle, |11\\rangle\\}$. Since $X|0\\rangle = |1\\rangle$ and $Y|0\\rangle = i|1\\rangle$, we obtain $X_0 X_1 |00\\rangle = |11\\rangle$ while $Y_0 Y_1 |00\\rangle = -|11\\rangle$, so their sum annihilates both the 0-electron ($|00\\rangle$) and 2-electron ($|11\\rangle$) sectors identically. Inside the 1-electron subspace $\\{|01\\rangle, |10\\rangle\\}$, however, $X_0 X_1 |01\\rangle = |10\\rangle$ and $Y_0 Y_1 |01\\rangle = (+i)(-i)|10\\rangle = +|10\\rangle$, coupling $|01\\rangle \\leftrightarrow |10\\rangle$ with unit weight, yielding eigenvalues $\\{-1, 0, 0, +1\\}$, and enforcing strict block-diagonal conservation of total particle number.\n\n"
                            "For full STO-3G $\\text{H}_2$, two spatial molecular orbitals (bonding $\\sigma_g$ and antibonding $\\sigma_u^*$) expand into **4 spin-orbitals** ($\\sigma_g\\alpha, \\sigma_g\\beta, \\sigma_u^*\\alpha, \\sigma_u^*\\beta$), requiring 4 qubits and 15 Pauli terms under direct Jordan-Wigner. Applying the Parity mapping plus $\\mathbb{Z}_2$ tapering over conserved spin-up and spin-down parities ($N_\\alpha = 1$, $N_\\beta = 1$, represented by commuting symmetries $Z_0 Z_1$ and $Z_2 Z_3$ in the full register) freezes two qubits algebraically and compresses the problem with zero approximation to the 2-qubit Hamiltonian used in the `vqe_h2_ansatz` lab: `(-1.0524 II + 0.3979 IZ - 0.3979 ZI - 0.0113 ZZ + 0.1809 XX)`. One subtle phase detail deserves careful attention: `vqe_h2_ansatz` (`x(0); ry(0.223, 1); cx(1, 0)`) sets `+0.223`, producing identical bitstring probabilities on `|01⟩` and `|10⟩` (100% confinement inside the 1-excitation sector), whereas minimizing the `+0.1809 XX` coupling in Lesson 3 selects the opposite phase $\\theta^* \\approx -0.2235\\text{ rad}$ as the exact ground state.\n\n"
                            "When larger molecules exceed available hardware qubits (for instance $\\text{N}_2$ in cc-pVDZ with 28 spatial orbitals = 56 spin-orbitals), quantum chemists construct a **Complete Active Space (CAS)** denoted $\\text{CAS}(N_e^{\\text{act}}, M_{\\text{act}})$ by freezing deeply bound core orbitals as doubly occupied (folding their mean-field repulsion into an effective one-electron core operator $h_{pq}^{\\text{eff}}$) and truncating high-lying virtual orbitals, focusing qubit resources strictly on chemically active HOMO-LUMO frontier orbitals."
                        ),
                    ),
                    equations=[
                        r"a_1^\dagger a_0 + a_0^\dagger a_1 \xrightarrow{\text{Jordan-Wigner}} \frac{1}{2}(X_0 X_1 + Y_0 Y_1)",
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
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Verificación Matricial de CAR, Hopping XX+YY y Sector H₂",
                            en="Worked Example · Matrix Verification of CAR, XX+YY Hopping & H₂ Sector",
                        ),
                        problem=BiText(
                            es="Construye explícitamente los operadores Jordan-Wigner $a_0, a_1^\\dagger$ sobre 2 qubits, verifica $\\|\\{a_0, a_1^\\dagger\\}\\|_2 = 0$ y $\\|\\{a_0, a_0^\\dagger\\} - I\\|_2 = 0$, confirma la igualdad con $\\frac{1}{2}(X_0X_1 + Y_0Y_1)$ y comprueba que el circuito `vqe_h2_ansatz` conserva al 100% el sector `{|01⟩, |10⟩}`.",
                            en="Explicitly construct 2-qubit Jordan-Wigner operators $a_0, a_1^\\dagger$, verify $\\|\\{a_0, a_1^\\dagger\\}\\|_2 = 0$ and $\\|\\{a_0, a_0^\\dagger\\} - I\\|_2 = 0$, confirm equivalence to $\\frac{1}{2}(X_0X_1 + Y_0Y_1)$, and verify that `vqe_h2_ansatz` preserves the `{|01⟩, |10⟩}` sector with probability 1.0.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Matrices Jordan-Wigner en orden little-endian de Qiskit", en="Step 1 · Jordan-Wigner matrices in Qiskit little-endian order"),
                                explanation=BiText(
                                    es="En Qiskit el qubit 0 es el bit menos significativo (producto tensorial a la derecha). Así a₀ = I₁ ⊗ σ₀⁻ y a₁† = σ₁⁺ ⊗ Z₀.",
                                    en="In Qiskit qubit 0 is the least-significant bit (rightmost tensor factor). Thus a₀ = I₁ ⊗ σ₀⁻ and a₁† = σ₁⁺ ⊗ Z₀.",
                                ),
                                equation=r"a_0 = I \otimes \sigma^-, \qquad a_1^\dagger = \sigma^+ \otimes Z",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Comprobación matricial de CAR y equivalencia XX+YY", en="Step 2 · Matrix check of CAR and XX+YY equivalence"),
                                explanation=BiText(
                                    es="Calculamos {a₀, a₁†} = a₀ a₁† + a₁† a₀ obteniendo exactamente la matriz nula, y comprobamos que a₁† a₀ + a₀† a₁ coincide con 0.5*(XX + YY) de SparsePauliOp con norma de diferencia 0.",
                                    en="Computing {a₀, a₁†} = a₀ a₁† + a₁† a₀ yields the exact zero matrix, and a₁† a₀ + a₀† a₁ matches SparsePauliOp 0.5*(XX + YY) to zero difference norm.",
                                ),
                                equation=r"\|\{a_0, a_1^\dagger\}\|_2 = 0, \quad \| (a_1^\dagger a_0 + a_0^\dagger a_1) - \tfrac{1}{2}(XX+YY)\|_2 = 0",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Conservación del sector en el circuito vqe_h2_ansatz", en="Step 3 · Sector conservation in the vqe_h2_ansatz circuit"),
                                explanation=BiText(
                                    es="Simulando `x(0); ry(0.223, 1); cx(1, 0)` con `Statevector`, toda la densidad de probabilidad recae en `01` (cos²(0.1115) ≈ 0.9876) y `10` (sin²(0.1115) ≈ 0.0124), sumando 1.000000.",
                                    en="Simulating `x(0); ry(0.223, 1); cx(1, 0)` via `Statevector`, 100% of probability weight lies inside `01` (cos²(0.1115) ≈ 0.9876) and `10` (sin²(0.1115) ≈ 0.0124).",
                                ),
                                equation=r"P(01) + P(10) = \cos^2(\theta/2) + \sin^2(\theta/2) = 1.0, \quad P(00) = P(11) = 0",
                            ),
                        ],
                        result=BiText(
                            es="Las reglas CAR se satisfacen con precisión numérica de máquina (< 1e-15) y el ansatz H₂ permanece confinado exactamente al subespacio de excitación simple.",
                            en="Fermionic CAR hold to machine precision (< 1e-15) and the H₂ ansatz stays strictly confined to the single-excitation subspace.",
                        ),
                        verification_code=(
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
                            "I2 = np.eye(2, dtype=complex)\n"
                            "X = np.array([[0, 1], [1, 0]], dtype=complex)\n"
                            "Y = np.array([[0, -1j], [1j, 0]], dtype=complex)\n"
                            "Z = np.array([[1, 0], [0, -1]], dtype=complex)\n"
                            "sp = 0.5 * (X - 1j * Y)\n"
                            "sm = 0.5 * (X + 1j * Y)\n\n"
                            "a0 = np.kron(I2, sm)\n"
                            "a0d = np.kron(I2, sp)\n"
                            "a1 = np.kron(sm, Z)\n"
                            "a1d = np.kron(sp, Z)\n\n"
                            "anti_01 = float(np.linalg.norm(a0 @ a1d + a1d @ a0))\n"
                            "anti_00 = float(np.linalg.norm(a0 @ a0d + a0d @ a0 - np.eye(4)))\n"
                            "H_hop = SparsePauliOp.from_list([('XX', 0.5), ('YY', 0.5)]).to_matrix()\n"
                            "diff_hop = float(np.linalg.norm((a1d @ a0 + a0d @ a1) - H_hop))\n\n"
                            "assert anti_01 < 1e-12 and anti_00 < 1e-12 and diff_hop < 1e-12\n"
                            "qc = QuantumCircuit(2)\n"
                            "qc.x(0)\n"
                            "qc.ry(0.223, 1)\n"
                            "qc.cx(1, 0)\n"
                            "probs = Statevector.from_instruction(qc).probabilities_dict()\n"
                            "sector_prob = float(probs.get('01', 0.0) + probs.get('10', 0.0))\n"
                            "assert abs(sector_prob - 1.0) < 1e-12\n\n"
                            "print(f'CAR ||{{a0, a1^dag}}|| = {anti_01:.2e}, Hopping diff = {diff_hop:.2e}')\n"
                            "print(f'H2 ansatz sector P(01)+P(10) = {sector_prob:.6f}')\n"
                            "chart = {\n"
                            "    'title': 'H2 Ansatz Basis Probabilities (vqe_h2_ansatz)',\n"
                            "    'labels': ['00', '01', '10', '11'],\n"
                            "    'values': [round(float(probs.get(k, 0.0)), 6) for k in ['00', '01', '10', '11']],\n"
                            "}\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Errores Comunes en Química Cuántica: Espín-Orbitales, Little-Endian y Explosión O(N⁴)",
                        en="4. Common Chemistry Pitfalls: Spin-Orbitals, Little-Endian & O(N⁴) Term Explosion",
                    ),
                    body=BiText(
                        es=(
                            "* **1 orbital espacial equivale a 2 espín-orbitales (2 qubits en JW)**: $\\text{H}_2$ en base mínima STO-3G tiene 2 orbitales moleculares ($\\sigma_g, \\sigma_u^*$), lo que significa **4 espín-orbitales** ($\\uparrow, \\downarrow$ para cada uno) y, por tanto, 4 qubits antes de reducir simetrías. Confundir orbitales espaciales $M$ con espín-orbitales $N = 2M$ es uno de los errores más frecuentes al dimensionar simulaciones y subestimar el tamaño real del espacio de Hilbert ($2^{2M}$).\n"
                            "* **¿Cómo baja $\\text{H}_2$ de 4 a 2 qubits?**: aprovechando dos simetrías $\\mathbb{Z}_2$ exactas (paridad de electrones con espín arriba $N_\\uparrow$ y con espín abajo $N_\\downarrow$) mediante el mapeo de **Paridad + Tapering**, eliminamos 2 qubits que quedan fijos en autovalores $\\pm 1$, pasando del problema exacto de 4 qubits al Hamiltoniano de 2 qubits del laboratorio VQE. Además, al restringirnos al subespacio de excitación simple de espín cero se reduce la dimensión efectiva relevante de $16$ a solo $2$ determinantes físicos.\n"
                            "* **Ordenación *little-endian* en Qiskit (`|q_1 q_0⟩`)**: Qiskit imprime cadenas de bits y listas de Pauli de derecha a izquierda (`q_0` es el bit más a la derecha). En un término como `'IZ'`, la `Z` actúa sobre `q_0`, mientras que en el estado de Hartree-Fock `|01⟩` el electrón ocupa `q_0` (y `q_1 = 0`). Invertir el orden de los qubits al construir Hamiltonianos manuales rompe inmediatamente la correspondencia espectral y los signos de intercambio.\n"
                            "* **Explosión de términos $O(N^4)$ y factorización moderna**: como las integrales bi-electrónicas $h_{pqrs}$ poseen cuatro índices sobre $N$ espín-orbitales, el número bruto de términos de Pauli crece como $O(N^4)$. Para moléculas de tamaño industrial (50 a 100 orbitales), las tuberías modernas descomponen el tensor de Coulomb mediante Cholesky o **Double Factorization (DF)** ($h_{pqrs} \\approx \\sum_t L_{pq}^{(t)} L_{rs}^{(t)}$) y **Tensor Hypercontraction (THC)**, comprimiendo el rango del tensor de $O(N^4)$ a $O(N \\text{–} N^2)$ para reducir tanto las agrupaciones de medición en VQE como la norma $L_1$ $\\lambda$ en Qubitization."
                        ),
                        en=(
                            "* **1 spatial orbital equals 2 spin-orbitals (2 qubits in JW)**: minimal-basis $\\text{H}_2$ (STO-3G) has 2 spatial orbitals ($\\sigma_g, \\sigma_u^*$), meaning **4 spin-orbitals** ($\\alpha, \\beta$ spin projections) and 4 qubits in direct Jordan-Wigner before symmetry reduction. Confusing spatial orbital count $M$ with spin-orbital count $N = 2M$ is one of the most common resource-estimation errors and immediately underestimates the true Hilbert-space dimension ($2^{2M}$).\n"
                            "* **Why H₂ reduces cleanly from 4 to 2 qubits**: enforcing conserved spin-up parity ($Z_0 Z_1$) and spin-down parity ($Z_2 Z_3$) via **Parity + Tapering** eliminates two fixed $\\mathbb{Z}_2$ qubits with zero approximation, yielding the exact 2-qubit $\\text{H}_2$ Hamiltonian used in our VQE landscape lab. Restricting attention to the particle-conserving spin-zero sector shrinks the active computational manifold further from $16$ states down to $2$ physical determinants.\n"
                            "* **Qiskit little-endian ordering (`|q_1 q_0⟩`)**: Qiskit orders bitstrings and Pauli strings right-to-left (`q_0` is the rightmost character). In `'IZ'`, `Z` acts on `q_0`; in the Hartree-Fock determinant `'01'`, `q_0` is occupied (`1`) while `q_1` is empty (`0`). Reversing qubit indices when assembling manual Hamiltonians breaks spectral signs and exchange phases immediately.\n"
                            "* **The $O(N^4)$ Coulomb term explosion and modern factorization**: because two-electron integrals $h_{pqrs}$ carry four orbital indices across $N$ spin-orbitals, raw Pauli string counts scale as $O(N^4)$. Modern fault-tolerant chemistry compilers apply Cholesky decomposition, **Double Factorization (DF)** ($h_{pqrs} \\approx \\sum_t L_{pq}^{(t)} L_{rs}^{(t)}$), and **Tensor Hypercontraction (THC)** to compress the two-electron tensor rank from $O(N^4)$ down to $O(N\\text{–}N^2)$, simultaneously slashing VQE measurement cliques, quantum circuit depth, and Qubitization $L_1$ norms $\\lambda$ for realistic industrial active spaces."
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-h2-orbitals-qubits",
                        prompt=BiText(
                            es="Si simulas una molécula con 6 orbitales espaciales (12 espín-orbitales) usando mapeo Jordan-Wigner directo sin tapering, ¿cuántos qubits necesita el registro?",
                            en="If you simulate a molecule with 6 spatial orbitals (12 spin-orbitals) using direct Jordan-Wigner without tapering, how many qubits does the register require?",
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
                        misconception_tag="tensor-dimension-2n",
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
                    en="Run `vqe_h2_ansatz` in Circuit Studio and inspect particle-number conservation spanning Hartree-Fock |01⟩ and doubly-excited |10⟩ configurations.",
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
                        es="¿Qué ventaja principal ofrece el mapeo Bravyi-Kitaev frente a Jordan-Wigner al escalar el número de espín-orbitales N?",
                        en="What key advantage does Bravyi-Kitaev offer over Jordan-Wigner as orbital count N grows?",
                    ),
                    options=[
                        BiText(es="Elimina por completo las interacciones Coulombianas bi-electrónicas", en="Eliminates two-electron Coulomb repulsion operators entirely"),
                        BiText(es="Reduce la longitud (peso) típica de cadenas de Pauli de O(N) a O(log N)", en="Cuts typical Pauli operator string weight from O(N) to O(log N)"),
                        BiText(es="Permite simular moléculas correlacionadas usando cero puertas de 2 qubits", en="Simulates correlated molecules using zero two-qubit entangling gates"),
                        BiText(es="Reduce a la mitad el número de electrones físicos presentes en la base", en="Halves the physical electron particle count inside the active space"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Al balancear paridad y ocupación en estructura de árbol, Bravyi-Kitaev reduce el peso Pauli a O(log N), acortando la profundidad de circuito.",
                        en="Balancing parity and occupation in a binary tree shrinks Pauli string locality from O(N) to O(log N).",
                    ),
                    tier2_prompt=BiText(
                        es="¿Qué estructura de datos permite a Bravyi-Kitaev reducir las cadenas de paridad Z de longitud O(N) a O(log N)?",
                        en="Which structure lets Bravyi-Kitaev compress Jordan-Wigner O(N) Z-parity strings down to O(log N)?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Un árbol binario de Fenwick donde cada qubit almacena sumas parciales de paridad, dejando O(log N) conjuntos update/parity/flip",
                            en="A binary Fenwick tree where each qubit stores partial occupation-parity sums, restricting update and parity sets to O(log N)",
                        ),
                        BiText(
                            es="Un grafo plano 2D donde cada orbital interactúa únicamente con su vecino inmediato sin cadenas Z",
                            en="A planar 2D lattice restricting fermionic operators strictly to weight-1 Z neighbors",
                        ),
                        BiText(
                            es="Ignorar la antisimetría fermiónica para términos separados por más de log₂(N) orbitales",
                            en="Dropping fermionic anticommutation signs beyond log₂(N) spatial separation",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="En Jordan-Wigner la paridad es local en Z (O(N)) y la ocupación O(1); en Parity al revés; Bravyi-Kitaev balancea ambos árboles en O(log N).",
                        en="JW optimizes occupation (O(1)) while Parity optimizes parity sums (O(1)); BK balances both via a Fenwick tree at O(log N) weight.",
                    ),
                ),
                QuizQuestion(
                    id="q2-fermion-anticomm",
                    prompt=BiText(
                        es="¿Por qué Jordan-Wigner inserta una cadena de compuertas Z₀…Z_{j-1} delante de cada operador de creación en el orbital j?",
                        en="Why does Jordan-Wigner prepend Z₀…Z_{j-1} strings before creation operators on orbital j?",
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
                QuizQuestion(
                    id="q3-bk-tree",
                    prompt=BiText(
                        es="¿Qué dos piezas de información almacena simultáneamente cada qubit en la transformación Bravyi-Kitaev frente a Jordan-Wigner (solo ocupación) o Paridad?",
                        en="What two pieces of information does Bravyi-Kitaev hybridize across a binary Fenwick tree?",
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
                    misconception_tag="tensor-dimension-2n",
                    tier2_prompt=BiText(
                        es="¿Por qué rotar la simetría S mediante un circuito Clifford U_C hacia un único Z_q permite eliminar el qubit q sin perder el estado fundamental?",
                        en="Why does Clifford-rotating a symmetry S onto a single-qubit Z_q let us drop qubit q without losing the true ground state?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque los circuitos Clifford promedian el espectro de todos los sectores de espín hasta anular la energía de correlación",
                            en="Because Clifford gates average spin sectors together until electron correlation cancels out",
                        ),
                        BiText(
                            es="Porque U_C H U_C† conmuta con Z_q, por lo que H se vuelve diagonal en el qubit q y Z_q puede fijarse a su autovalor ±1 del sector químico",
                            en="Because U_C H U_C† commutes with Z_q, making the transformed Hamiltonian diagonal on qubit q so Z_q reduces to its ±1 sector eigenvalue",
                        ),
                        BiText(
                            es="Porque reemplazar Z_q por un escalar elimina todas las interacciones bi-electrónicas de Coulomb del Hamiltoniano",
                            en="Because replacing Z_q with a scalar removes all two-electron Coulomb interactions from the Hamiltonian",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Al conmutar U_C H U_C† con Z_q, ningún término contiene X_q ni Y_q; fijar el autovalor ±1 selecciona exactamente el bloque espectral correspondiente al número de partículas deseado.",
                        en="Because U_C H U_C† commutes with Z_q, no terms carry X_q or Y_q; substituting the sector eigenvalue ±1 isolates the exact particle-number spectral block.",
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
            problem_set=[
                NumericQuestion(
                    id="num-chem-jw-weight",
                    prompt=BiText(
                        es="Bajo el mapeo de Jordan-Wigner con indexación base cero, el operador de creación fermiónico en el espín-orbital $j = {j}$ toma la forma $a_{{{j}}}^\\dagger = \\left(\\prod_{{k=0}}^{{{j}-1}} Z_k\\right) \\frac{{X_{{{j}}} - iY_{{{j}}}}}{{2}}$. ¿Cuál es el peso de Pauli (número de qubits en los que actúa de forma no trivial) de cada cadena de Pauli de $a_{{{j}}}^\\dagger$?",
                        en="Under zero-indexed Jordan-Wigner mapping, the fermionic creation operator on spin-orbital $j = {j}$ reads $a_{{{j}}}^\\dagger = \\left(\\prod_{{k=0}}^{{{j}-1}} Z_k\\right) \\frac{{X_{{{j}}} - iY_{{{j}}}}}{{2}}$. What is the Pauli weight (number of non-identity qubits acted upon) of each Pauli string in $a_{{{j}}}^\\dagger$?",
                    ),
                    unit="qubits",
                    numeric_answer=6.0,
                    tolerance=0.1,
                    formula_hint=BiText(
                        es="$w = j + 1$ ($j$ operadores $Z_0\\cdots Z_{{j-1}}$ más 1 operador $X_j$ o $Y_j$)",
                        en="$w = j + 1$ ($j$ parity $Z_0\\cdots Z_{{j-1}}$ factors plus 1 local $X_j$ or $Y_j$ factor)",
                    ),
                    explanation=BiText(
                        es="La cadena de paridad cubre los $j$ qubits $0, 1, \\dots, j-1$ con $Z$ y el qubit $j$ aporta $X_j$ o $Y_j$, sumando exactamente $j + 1$ qubits no triviales.",
                        en="The parity string places $Z$ on the $j$ qubits $0, 1, \\dots, j-1$ and $X_j$ or $Y_j$ on qubit $j$, totaling $j + 1$ non-identity qubits.",
                    ),
                    variants=[
                        NumericVariant(params={"j": 5}, numeric_answer=6.0),
                        NumericVariant(params={"j": 9}, numeric_answer=10.0),
                        NumericVariant(params={"j": 14}, numeric_answer=15.0),
                    ],
                ),
                NumericQuestion(
                    id="num-chem-tapering-qubits",
                    prompt=BiText(
                        es="Un espacio activo molecular cuenta con $M = {m}$ orbitales espaciales (con dos estados de espín $\\alpha, \\beta$ por orbital). Si aplicamos el mapeo Jordan-Wigner seguido de $k = {k}$ reducciones exactas de simetría $\\mathbb{{Z}}_2$ mediante qubit tapering, ¿cuántos qubits quedan en el Hamiltoniano comprimido?",
                        en="A molecular active space comprises $M = {m}$ spatial orbitals (with two spin states $\\alpha, \\beta$ per orbital). After Jordan-Wigner mapping followed by $k = {k}$ exact $\\mathbb{{Z}}_2$ qubit tapering reductions, how many qubits remain in the compressed Hamiltonian?",
                    ),
                    unit="qubits",
                    numeric_answer=6.0,
                    tolerance=0.1,
                    formula_hint=BiText(
                        es="$N_q = 2M - k$",
                        en="$N_q = 2M - k$",
                    ),
                    explanation=BiText(
                        es="Cada orbital espacial requiere 2 espín-orbitales ($2M$ qubits iniciales) y cada simetría $\\mathbb{{Z}}_2$ independiente elimina exactamente 1 qubit.",
                        en="Each spatial orbital contributes 2 spin-orbitals ($2M$ initial qubits) and each independent $\\mathbb{{Z}}_2$ symmetry eliminates exactly 1 qubit.",
                    ),
                    variants=[
                        NumericVariant(params={"m": 4, "k": 2}, numeric_answer=6.0),
                        NumericVariant(params={"m": 6, "k": 3}, numeric_answer=9.0),
                        NumericVariant(params={"m": 10, "k": 4}, numeric_answer=16.0),
                    ],
                ),
                NumericQuestion(
                    id="num-chem-fci-subspace",
                    prompt=BiText(
                        es="Considera un sistema molecular en un espacio activo de $M = {m}$ orbitales espaciales con $n_\\alpha = 2$ electrones de espín arriba y $n_\\beta = 2$ de espín abajo. ¿Cuántos determinantes de Slater conservadores de $(n_\\alpha, n_\\beta)$ existen en el subespacio FCI exacto según la fórmula $\\binom{{M}}{{2}}^2$?",
                        en="Consider a molecular active space with $M = {m}$ spatial orbitals hosting $n_\\alpha = 2$ spin-up electrons and $n_\\beta = 2$ spin-down electrons. How many $(n_\\alpha, n_\\beta)$-conserving Slater determinants span the exact FCI subspace according to $\\binom{{M}}{{2}}^2$?",
                    ),
                    unit="determinants",
                    numeric_answer=9.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$N_{{\\text{{det}}}} = \\left(\\frac{{M(M-1)}}{{2}}\\right)^2$",
                        en="$N_{{\\text{{det}}}} = \\left(\\frac{{M(M-1)}}{{2}}\\right)^2$",
                    ),
                    explanation=BiText(
                        es="Hay $\\binom{{M}}{{2}}$ maneras de distribuir los 2 electrones $\\alpha$ en $M$ orbitales y $\\binom{{M}}{{2}}$ maneras independientes para los 2 electrones $\\beta$, dando $\\binom{{M}}{{2}}^2$ configuraciones válidas dentro del espacio de Hilbert de $2^{{2M}}$ dimensiones.",
                        en="There are $\\binom{{M}}{{2}}$ ways to place 2 $\\alpha$ electrons across $M$ spatial orbitals and $\\binom{{M}}{{2}}$ independent ways for the 2 $\\beta$ electrons, yielding $\\binom{{M}}{{2}}^2$ valid determinants inside the full $2^{{2M}}$-dimensional Hilbert space.",
                    ),
                    misconception_tag="tensor-dimension-2n",
                    variants=[
                        NumericVariant(params={"m": 3}, numeric_answer=9.0),
                        NumericVariant(params={"m": 4}, numeric_answer=36.0),
                        NumericVariant(params={"m": 5}, numeric_answer=100.0),
                    ],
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
                es="Simulación Hamiltoniana: Trotter-Suzuki, LCU y Qubitization",
                en="Hamiltonian Simulation: Trotter-Suzuki, LCU & Qubitization",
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
                    en="Apply Lie-Trotter product formulas and understand commutator error scaling.",
                ),
                BiText(
                    es="Comprender cómo LCU (Linear Combination of Unitaries) y Qubitization alcanzan complejidad óptima en tiempo y precisión.",
                    en="Understand how LCU and Qubitization achieve optimal time/precision scaling for fault-tolerant chemistry.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Evolución Temporal No Conmutativa, Fórmulas Producto y Escala de Conmutadores",
                        en="1. Non-Commuting Time Evolution, Product Formulas & Commutator Scaling",
                    ),
                    body=BiText(
                        es=(
                            "Una vez expresado un Hamiltoniano molecular o de materiales como suma ponderada de cadenas de Pauli $H = \\sum_{\\ell=1}^L H_\\ell$ (con $H_\\ell = \\alpha_\\ell P_\\ell$), el objetivo central de la simulación dinámica y de la Estimación de Fase Cuántica (QPE) es implementar el operador unitario de evolución temporal $U(t) = e^{-iHt}$ con error espectral acotado $\\|\\tilde{U}(t) - e^{-iHt}\\|_2 \\le \\varepsilon$. Aunque cada sub-evolución elemental $e^{-i H_\\ell \\Delta t}$ se compila fácilmente mediante rotaciones de un qubit y escaleras CNOT, los términos moleculares (como el operador cinético de salto frente a la repulsión coulombiana diagonal, o $X_0 X_1$ frente a $Z_0$) **no conmutan entre sí**: $[A, B] \\neq 0$ implica inmediatamente que $e^{-i(A+B)t} \\neq e^{-iAt}e^{-iBt}$.\n\n"
                            "La familia más directa de algoritmos, llamada **fórmulas producto de Lie-Trotter-Suzuki**, evita por completo el uso de qubits auxiliares (*ancillas*) dividiendo el intervalo $t$ en $r$ pasos cortos de duración $\\Delta t = t / r$. La fórmula de **primer orden** $S_1(\\Delta t) = \\prod_{\\ell=1}^L e^{-i H_\\ell \\Delta t}$ rompe la simetría de inversión temporal e introduce un error local $O(\\Delta t^2)$ por paso, que al multiplicarse $r$ veces acumula un error global $O(t^2 / r)$. Exigir un error menor o igual que $\\varepsilon$ obliga a tomar $r = O(t^2 / \\varepsilon)$ pasos, lo cual encarece rápidamente la profundidad para tiempos largos o precisión química ($\\varepsilon \\le 1.6\\text{ mHa}$).\n\n"
                            "Para mejorar drásticamente la convergencia sin ampliar el registro de qubits, la fórmula **simétrica de segundo orden (Strang)** invierte el orden de los términos a mitad de camino:\n"
                            "$$S_2(\\Delta t) = \\left(\\prod_{\\ell=1}^{L} e^{-i H_\\ell \\Delta t / 2}\\right)\\left(\\prod_{\\ell=L}^{1} e^{-i H_\\ell \\Delta t / 2}\\right)$$\n"
                            "Gracias a su simetría de inversión temporal $S_2(-\\Delta t) S_2(\\Delta t) = I$, si escribimos $S_2(\\Delta t) = \\exp(\\sum_{m \\ge 1} \\Omega_m \\Delta t^m)$ en la expansión de Magnus o BCH, todos los generadores de error de orden par en $\\Delta t$ ($m = 2, 4, \\dots$) desaparecen idénticamente. El error local salta a $O(\\Delta t^3)$, reduciendo el error global acumulado tras $r$ pasos a $O(t^3 / r^2)$, lo que exige solo $r = O(t^{3/2} / \\varepsilon^{1/2})$ pasos. Además, al encadenar $r$ bloques consecutivos $S_2(\\Delta t)^r$, el último término del bloque $j$ y el primero del bloque $j+1$ actúan sobre el mismo generador $H_L$ (o $H_1$) y se fusionan en una única rotación $\\Delta t$, ahorrando casi la mitad de las puertas en implementaciones continuas. Recursiones fractales de Suzuki de orden $2k$ ($S_{2k}(\\Delta t) = S_{2k-2}(u_k \\Delta t)^2 S_{2k-2}((1-4u_k)\\Delta t) S_{2k-2}(u_k \\Delta t)^2$ con $u_k = (4 - 4^{1/(2k-1)})^{-1}$) llevan la cota a $O(t^{1+1/(2k)} / \\varepsilon^{1/(2k)})$, aunque el factor exponencial $5^{k-1}$ de etapas por paso hace que $k=1$ (2do orden) y $k=2$ (4to orden) dominen la práctica.\n\n"
                            "Un resultado decisivo demostrado por Childs et al. (PRX 2021) es que las cotas ingenuas basadas en la suma de normas $\\sum_\\ell \\|H_\\ell\\|$ sobreestiman enormemente el coste real: el error verdadero de una fórmula de orden $p$ depende exclusivamente de **normas de conmutadores anidados** $\\tilde{\\alpha}_{\\text{comm}} = \\sum_{\\gamma_1, \\dots, \\gamma_{p+1}} \\|[H_{\\gamma_{p+1}}, \\dots [H_{\\gamma_2}, H_{\\gamma_1}]]\\|$. En redes locales y muchos Hamiltonianos químicos cuyas integrales decaen espacialmente, gran parte de estos conmutadores son nulos o diminutos, explicando por qué Trotter suele rendir órdenes de magnitud mejor que sus cotas asintóticas pesimistas."
                        ),
                        en=(
                            "Once a molecular or materials Hamiltonian is encoded as a weighted sum of Pauli strings $H = \\sum_{\\ell=1}^L H_\\ell$ (with $H_\\ell = \\alpha_\\ell P_\\ell$), the core primitive for quantum dynamics and Quantum Phase Estimation (QPE) is implementing the time-evolution unitary $U(t) = e^{-iHt}$ within bounded spectral error $\\|\\tilde{U}(t) - e^{-iHt}\\|_2 \\le \\varepsilon$. Although each individual term $e^{-i H_\\ell \\Delta t}$ compiles cleanly into single-qubit rotations and CNOT ladders, distinct molecular operators (such as kinetic hopping versus diagonal Coulomb repulsion, or $X_0 X_1$ versus $Z_0$) **fail to commute**: $[A, B] \\neq 0$ implies $e^{-i(A+B)t} \\neq e^{-iAt}e^{-iBt}$.\n\n"
                            "The most direct algorithm family, **Lie-Trotter-Suzuki product formulas**, requires **zero ancilla qubits** by slicing total time $t$ into $r$ small intervals $\\Delta t = t / r$. The **first-order** formula $S_1(\\Delta t) = \\prod_{\\ell=1}^L e^{-i H_\\ell \\Delta t}$ breaks time-reversal symmetry and incurs a local step error $O(\\Delta t^2)$, which accumulates across $r$ slices into a global error $O(t^2 / r)$. Bounding error below $\\varepsilon$ therefore demands $r = O(t^2 / \\varepsilon)$ steps, rapidly inflating circuit depth for long propagation times or chemical accuracy ($\\varepsilon \\le 1.6\\text{ mHa}$).\n\n"
                            "To sharpen convergence without allocating extra qubits, the **symmetric second-order Strang** splitting reverses term ordering across the midpoint:\n"
                            "$$S_2(\\Delta t) = \\left(\\prod_{\\ell=1}^{L} e^{-i H_\\ell \\Delta t / 2}\\right)\\left(\\prod_{\\ell=L}^{1} e^{-i H_\\ell \\Delta t / 2}\\right)$$\n"
                            "Because of its time-reversal symmetry $S_2(-\\Delta t) S_2(\\Delta t) = I$, writing $S_2(\\Delta t) = \\exp(\\sum_{m \\ge 1} \\Omega_m \\Delta t^m)$ via the Magnus/BCH expansion forces all even-order error generators ($m = 2, 4, \\dots$) to vanish identically. Local step error improves to $O(\\Delta t^3)$, compressing global error over $r$ steps to $O(t^3 / r^2)$ and step count to $r = O(t^{3/2} / \\varepsilon^{1/2})$. Moreover, when chaining $r$ consecutive blocks $S_2(\\Delta t)^r$, the trailing exponential of slice $j$ and leading exponential of slice $j+1$ act on the same Pauli term and merge into a single $\\Delta t$ rotation, saving nearly half the gates across long runs. Higher $2k$-th order Suzuki fractal recursions ($S_{2k}(\\Delta t) = S_{2k-2}(u_k \\Delta t)^2 S_{2k-2}((1-4u_k)\\Delta t) S_{2k-2}(u_k \\Delta t)^2$ with $u_k = (4 - 4^{1/(2k-1)})^{-1}$) achieve $O(t^{1+1/(2k)} / \\varepsilon^{1/(2k)})$ scaling, though their $5^{k-1}$ stage overhead per step makes orders 2 and 4 the standard practical sweet spots.\n\n"
                            "A landmark result by Childs et al. (PRX 2021) proved that naive norm-sum bounds in $\\sum_\\ell \\|H_\\ell\\|$ drastically overpredict circuit depth: true $p$-th order Trotter error scales strictly with **nested commutator norms** $\\tilde{\\alpha}_{\\text{comm}} = \\sum_{\\gamma_1, \\dots, \\gamma_{p+1}} \\|[H_{\\gamma_{p+1}}, \\dots [H_{\\gamma_2}, H_{\\gamma_1}]]\\|$. In lattice models and structured chemical active spaces with spatially decaying integrals, most Pauli pairs commute or have tiny commutators, explaining why product formulas routinely beat naive asymptotic bounds by orders of magnitude."
                        ),
                    ),
                    equations=[
                        r"e^{-i(A+B)t} = \left(e^{-iAt/r} e^{-iBt/r}\right)^r + O\!\left(\frac{t^2}{r}\|[A,B]\|\right)",
                    ],
                    callout=BiText(
                        es="La división clave en ingeniería de algoritmos: las fórmulas Trotter trabajan in-place con 0 qubits auxiliares y dependen de conmutadores; LCU + Qubitization gastan ancillas pero dependen de la norma L1 λ y log(1/ε).",
                        en="The core algorithm engineering split: Trotter product formulas run in-place with 0 ancillas and scale with commutators; LCU + Qubitization spend ancillas to scale linearly in λ and logarithmically in 1/ε.",
                    ),
                    checkpoint=QuizQuestion(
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
                        misconception_tag="unitary-vs-hermitian",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Block-Encoding con LCU (`PREPARE`/`SELECT`) y Complejidad Óptima de Qubitization",
                        en="2. LCU Block-Encoding (`PREPARE`/`SELECT`) & Optimal Qubitization Scaling",
                    ),
                    body=BiText(
                        es=(
                            "Incluso con Trotter de orden alto, la profundidad del circuito crece polinomialmente con $1/\\varepsilon$ y superlinealmente con $t$. En computación cuántica tolerante a fallos (FTQC), el teorema *no-fast-forwarding* establece que la complejidad mínima posible para simular un Hamiltoniano genérico en tiempo $t$ y precisión $\\varepsilon$ es aditiva y lineal en $t$: $\\Omega(\\lambda t + \\frac{\\log(1/\\varepsilon)}{\\log\\log(1/\\varepsilon)})$, donde $\\lambda = \\sum_\\ell |\\alpha_\\ell|$ es la norma $L_1$ de los coeficientes de Pauli (absorbiendo eventuales signos en $U_\\ell = \\operatorname{sgn}(\\alpha_\\ell) P_\\ell$). **LCU + Qubitization** (Low & Chuang, 2019) satura exactamente esta cota óptima.\n\n"
                            "La idea parte de construir un **block-encoding** unitario de $H/\\lambda$ añadiendo un registro auxiliar de índice $|\\ell\\rangle_a$ de $n_a = \\lceil \\log_2 L \\rceil$ qubits mediante dos oráculos:\n"
                            "1. **`PREPARE`**: prepara la superposición ponderada por raíces cuadradas sobre las ancillas: $\\text{PREPARE}|0\\rangle_a = \\sum_{\\ell=0}^{L-1} \\sqrt{\\frac{|\\alpha_\\ell|}{\\lambda}} |\\ell\\rangle_a$. En química con millones de términos, este estado se sintetiza de forma coherente mediante muestreo alias cuántico y tablas **QROM** (Babbush et al., 2018) en coste de puertas $T$ casi lineal en $L$.\n"
                            "2. **`SELECT`**: aplica condicionalmente la cadena de Pauli $U_\\ell$ sobre el registro del sistema controlado por el índice ancilla: $\\text{SELECT} = \\sum_{\\ell=0}^{L-1} |\\ell\\rangle\\langle \\ell|_a \\otimes U_\\ell$.\n\n"
                            "Al encerrar `SELECT` entre `PREPARE` y `PREPARE†` obtenemos $U_{\\text{BE}} = (\\text{PREPARE}^\\dagger \\otimes I)\\,\\text{SELECT}\\,(\\text{PREPARE} \\otimes I)$. Proyectando el bloque superior izquierdo sobre $|0\\rangle_a$, todo término cruzado ortogonal desaparece y emerge exactamente $\\langle 0|_a U_{\\text{BE}} |0\\rangle_a = \\sum_\\ell \\frac{|\\alpha_\\ell|}{\\lambda} U_\\ell = \\frac{H}{\\lambda}$.\n\n"
                            "En una LCU ingenua, medir $|0\\rangle_a$ falla con probabilidad $1 - \\|H|\\psi\\rangle/\\lambda\\|^2$, lo que obligaría a costosas rondas de amplificación de amplitud en cada paso. **Qubitization** elimina este fallo probabilístico combinando $U_{\\text{BE}}$ (que es hermítico e involutivo cuando `SELECT` lo es) con el reflector sobre las ancillas $R = 2|0\\rangle\\langle 0|_a \\otimes I - I$ en el **operador de caminata cuántica de Szegedy**:\n"
                            "$$W = (2|0\\rangle\\langle 0|_a \\otimes I - I)\\, U_{\\text{BE}}$$\n"
                            "Por el lema de Jordan sobre dos proyectores, para cada autoestado exacto $|E_k\\rangle$ de $H$ ($H|E_k\\rangle = E_k |E_k\\rangle$), el operador $W$ deja invariante un **subespacio bidimensional exacto** $\\mathcal{B}_k = \\text{span}\\{|0\\rangle_a|E_k\\rangle, |\\perp_k\\rangle\\}$ dentro del rango de $U_{\\text{BE}}$. Restringido a este plano 2D, $W$ adopta la matriz de rotación ortogonal $\\begin{pmatrix} E_k/\\lambda & -\\sqrt{1-(E_k/\\lambda)^2} \\\\ \\sqrt{1-(E_k/\\lambda)^2} & E_k/\\lambda \\end{pmatrix}$, cuyos autovalores exactos son $e^{\\pm i\\theta_k}$ con eigenfase $\\theta_k = \\arccos(E_k / \\lambda)$! Ejecutar Estimación de Fase Cuántica (QPE) directamente sobre $W$ extrae $\\theta_k$ y recupera $E_k = \\lambda \\cos(\\theta_k)$ con **cero error de Trotter**; como la sensibilidad es $|d\\theta_k / dE_k| = (\\lambda^2 - E_k^2)^{-1/2} \\propto 1/\\lambda$, reducir $\\lambda$ a la mitad reduce a la mitad las consultas necesarias para distinguir un gap químico $\\Delta E$. Alternativamente, **QSVT** (*Quantum Singular Value Transformation*) aplica polinomios de Chebyshev de Jacobi-Anger sobre $W$ para sintetizar $e^{-iHt}$ con escalado logarítmico en $1/\\varepsilon$."
                        ),
                        en=(
                            "Even with high-order Trotter splittings, circuit depth scales polynomially in $1/\\varepsilon$ and superlinearly in $t$. In fault-tolerant quantum computing (FTQC), the no-fast-forwarding theorem sets the optimal asymptotic query complexity for simulating a general Hamiltonian over time $t$ to precision $\\varepsilon$ at $\\Omega(\\lambda t + \\frac{\\log(1/\\varepsilon)}{\\log\\log(1/\\varepsilon)})$, where $\\lambda = \\sum_\\ell |\\alpha_\\ell|$ is the Hamiltonian Pauli $L_1$ norm (absorbing coefficient signs into $U_\\ell = \\operatorname{sgn}(\\alpha_\\ell) P_\\ell$). **LCU + Qubitization** (Low & Chuang, 2019) saturates this optimal lower bound.\n\n"
                            "The construction begins by building a unitary **block-encoding** of $H/\\lambda$ using an index ancilla register $|\\ell\\rangle_a$ of $n_a = \\lceil \\log_2 L \\rceil$ qubits and two oracles:\n"
                            "1. **`PREPARE`**: maps $|0\\rangle_a$ to a square-root amplitude superposition: $\\text{PREPARE}|0\\rangle_a = \\sum_{\\ell=0}^{L-1} \\sqrt{\\frac{|\\alpha_\\ell|}{\\lambda}} |\\ell\\rangle_a$. In large chemistry workflows with millions of terms, coherent quantum alias sampling and **QROM** lookup tables (Babbush et al., 2018) synthesize `PREPARE` with near-linear $T$-gate cost.\n"
                            "2. **`SELECT`**: applies unitary $U_\\ell$ to the system register conditioned on ancilla state $|\\ell\\rangle_a$: $\\text{SELECT} = \\sum_{\\ell=0}^{L-1} |\\ell\\rangle\\langle \\ell|_a \\otimes U_\\ell$.\n\n"
                            "Sandwiching `SELECT` between `PREPARE` and `PREPARE†` yields $U_{\\text{BE}} = (\\text{PREPARE}^\\dagger \\otimes I)\\,\\text{SELECT}\\,(\\text{PREPARE} \\otimes I)$. Projecting onto $|0\\rangle_a$ cancels all off-diagonal ancilla components, leaving the exact operator identity $\\langle 0|_a U_{\\text{BE}} |0\\rangle_a = \\sum_\\ell \\frac{|\\alpha_\\ell|}{\\lambda} U_\\ell = \\frac{H}{\\lambda}$.\n\n"
                            "In naive LCU, post-selecting on $|0\\rangle_a$ succeeds only with probability $\\|H|\\psi\\rangle\\|^2 / \\lambda^2$, forcing expensive amplitude amplification at every step. **Qubitization** eliminates post-selection altogether by pairing $U_{\\text{BE}}$ with the ancilla reflection $R = 2|0\\rangle\\langle 0|_a \\otimes I - I$ to form a **Szegedy quantum walk operator**:\n"
                            "$$W = (2|0\\rangle\\langle 0|_a \\otimes I - I)\\, U_{\\text{BE}}$$\n"
                            "By Jordan's two-projector lemma, every exact eigenstate $|E_k\\rangle$ of $H$ ($H|E_k\\rangle = E_k |E_k\\rangle$) generates a decoupled **2-dimensional invariant subspace** $\\mathcal{B}_k = \\text{span}\\{|0\\rangle_a|E_k\\rangle, |\\perp_k\\rangle\\}$ under $U_{\\text{BE}}$. Restricted to this 2D plane, $W$ acts as the exact real rotation matrix $\\begin{pmatrix} E_k/\\lambda & -\\sqrt{1-(E_k/\\lambda)^2} \\\\ \\sqrt{1-(E_k/\\lambda)^2} & E_k/\\lambda \\end{pmatrix}$, whose eigenvalues are $e^{\\pm i\\theta_k}$ with eigenphase $\\theta_k = \\arccos(E_k / \\lambda)$! Running Quantum Phase Estimation (QPE) directly on $W$ recovers $\\theta_k$ and $E_k = \\lambda \\cos(\\theta_k)$ with **zero Trotter discretization error**; because angular sensitivity is $|d\\theta_k / dE_k| = (\\lambda^2 - E_k^2)^{-1/2} \\propto 1/\\lambda$, halving $\\lambda$ directly halves walk queries needed to resolve a chemical gap $\\Delta E$. Equivalently, **QSVT** (*Quantum Singular Value Transformation*) applies Jacobi-Anger Chebyshev polynomials to $W$ to synthesize $e^{-iHt}$ with logarithmic $1/\\varepsilon$ scaling."
                        ),
                    ),
                    equations=[
                        r"\lambda = \sum_\ell |\alpha_\ell|, \quad \text{Coste Qubitization} = O\!\left(\lambda t + \frac{\log(1/\epsilon)}{\log\log(1/\epsilon)}\right)",
                        r"W |0\rangle_a |E_k\rangle \in \text{span}\{|0\rangle_a |E_k\rangle, |\perp_k\rangle\} \implies \operatorname{spec}(W_k) = \{e^{+i\arccos(E_k/\lambda)}, e^{-i\arccos(E_k/\lambda)}\}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Cancelación BCH de Segundo Orden en Strang y Block-Encoding LCU",
                            en="Formal Derivation · BCH Cancellation in 2nd-Order Strang & LCU Block-Encoding",
                        ),
                        summary=BiText(
                            es="Demostración mediante Baker-Campbell-Hausdorff de por qué Strang S₂ elimina el conmutador lineal y cómo PREPARE/SELECT codifican H/λ exactamente.",
                            en="Baker-Campbell-Hausdorff proof showing why Strang S₂ cancels the linear commutator and how PREPARE/SELECT encode H/λ exactly.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Expansión BCH de primer orden S₁(Δt)", en="Step 1 · First-order BCH expansion of S₁(Δt)"),
                                explanation=BiText(
                                    es="Aplicando la identidad de Baker-Campbell-Hausdorff e^X e^Y = exp(X + Y + ½[X,Y] + 1/12[X,[X,Y]] + ...) con X = -iAΔt y Y = -iBΔt, aparece un residuo cuadrático proporcional a -[A,B]Δt²/2.",
                                    en="Applying the Baker-Campbell-Hausdorff identity e^X e^Y = exp(X + Y + ½[X,Y] + ...) with X = -iAΔt and Y = -iBΔt leaves a quadratic residual proportional to -[A,B]Δt²/2.",
                                ),
                                equation=r"S_1(\Delta t) = e^{-iA\Delta t} e^{-iB\Delta t} = \exp\!\left(-i(A+B)\Delta t - \frac{\Delta t^2}{2}[A,B] + O(\Delta t^3)\right)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Cancelación simétrica en Strang S₂(Δt)", en="Step 2 · Symmetric error cancellation in Strang S₂(Δt)"),
                                explanation=BiText(
                                    es="Para S₂(Δt) = e^{-iAΔt/2} e^{-iBΔt} e^{-iAΔt/2}, la inversión temporal cumple S₂(-Δt) S₂(Δt) = I. Si S₂(Δt) = exp(∑ c_m Δt^m), entonces c_m (-1)^m + c_m = 0 obliga a que c₂ = c₄ = ... = 0 exactamente, dejando error O(Δt³) por paso y O(t³/r²) global.",
                                    en="For S₂(Δt) = e^{-iAΔt/2} e^{-iBΔt} e^{-iAΔt/2}, time reversal yields S₂(-Δt) S₂(Δt) = I. Writing S₂(Δt) = exp(∑ c_m Δt^m) forces c_m((-1)^m + 1) = 0, killing all even powers c₂ = c₄ = 0 and yielding O(t³/r²) global error.",
                                ),
                                equation=r"S_2(-\Delta t) S_2(\Delta t) = I \implies \|e^{-i(A+B)t} - S_2(t/r)^r\| = O\!\left((\|[A,[A,B]]\| + \|[B,[B,A]]\|)\frac{t^3}{r^2}\right)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Identidad de Block-Encoding LCU ⟨0|U_BE|0⟩ = H/λ", en="Step 3 · LCU Block-Encoding identity ⟨0|U_BE|0⟩ = H/λ"),
                                explanation=BiText(
                                    es="Evaluando ⟨0|_a (PREP† ⊗ I) SELECT (PREP ⊗ I) |0⟩_a, el estado preparado es ∑ √(|α_ℓ|/λ)|ℓ⟩ y SELECT aplica U_ℓ sobre cada rama ortogonal |ℓ⟩, de modo que al proyectar con ⟨0|_a PREP† se obtiene ∑ (|α_ℓ|/λ) U_ℓ = H/λ.",
                                    en="Evaluating ⟨0|_a (PREP† ⊗ I) SELECT (PREP ⊗ I) |0⟩_a expands PREP|0⟩_a = ∑ √(|α_ℓ|/λ)|ℓ⟩; SELECT acts on orthogonal |ℓ⟩ branches so projecting onto PREP|0⟩_a returns ∑ (|α_ℓ|/λ) U_ℓ = H/λ.",
                                ),
                                equation=r"\langle 0|_a (\text{PREP}^\dagger \otimes I)\,\text{SELECT}\,(\text{PREP} \otimes I)|0\rangle_a = \sum_{\ell=0}^{L-1} \frac{|\alpha_\ell|}{\lambda} U_\ell = \frac{H}{\lambda}",
                            ),
                        ],
                        takeaway=BiText(
                            es="La simetría temporal de Strang duplica la precisión asintótica por paso sin añadir ancillas, mientras que Qubitization convierte un block-encoding LCU probabilístico en una rotación unitaria exacta de fase arccos(E_k/λ).",
                            en="Strang's time-reversal symmetry cancels O(Δt²) errors with zero ancillas, while Qubitization turns a probabilistic LCU block-encoding into a deterministic walk rotation with eigenphases arccos(E_k/λ).",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Numérico y Código: Trotter 1er vs. 2do Orden (Strang) y Fase Qubitization",
                        en="3. Worked Numerical Example: 1st- vs. 2nd-Order Strang Trotter & Qubitization Phase",
                    ),
                    body=BiText(
                        es=(
                            "Comparemos cuantitativamente el error espectral $\\|U_{\\text{approx}} - e^{-iHt}\\|_2$ sobre el Hamiltoniano no conmutante de espines $H = X_0 X_1 + 0.7\\,Z_0 Z_1 + 0.4\\,Z_1$ hasta $t = 1.2$, idéntico al empleado en el laboratorio `trotter_vs_exact` (nótese que $[X_0 X_1, Z_1] = -2i X_0 Y_1 \\neq 0$, generando error genuino de no conmutación, mientras $[X_0 X_1, Z_0 Z_1] = 0$ porque ambos factores $X$ y $Z$ anticonmutan en dos sitios simultáneamente).\n\n"
                            "En **Trotter de primer orden** $S_1(\\Delta t) = e^{-i X_0 X_1 \\Delta t} e^{-i 0.7 Z_0 Z_1 \\Delta t} e^{-i 0.4 Z_1 \\Delta t}$, cada rotación de dos qubits se compila como `rxx(2 * 1.0 * dt, 0, 1)` y `rzz(2 * 0.7 * dt, 0, 1)` (recordando la convención de Qiskit `R_P(\\phi) = \\exp(-i \\phi P / 2)`). Al duplicar los pasos de $r=4$ a $r=8$, el error espectral cae desde $\\approx 0.1078$ hasta $\\approx 0.0537$, es decir, un factor $\\approx 2.01\\times$ coherente con la ley $O(1/r)$. En cambio, con el **integrador simétrico de Strang** $S_2(\\Delta t)$ aplicado sobre los mismos $r=4$ y $r=8$ pasos (aplicando medio paso $\\Delta t / 2$ en las puertas externas `rxx`, `rzz`, paso completo $\\Delta t$ en el término central `rz`, y espejo `rzz`, `rxx` al regreso), el error espectral cae desde $\\approx 0.00716$ hasta $\\approx 0.00178$: una reducción cuadrática de $\\approx 4.03\\times$ (escalado $O(1/r^2)$) y **30 veces más preciso** que el primer orden a igualdad de $r=8$ pasos! Además, fusionando las puertas externas adyacentes entre pasos consecutivos, $S_2(r=8)$ solo necesita una rotación extra de borde frente a $S_1(r=8)$.\n\n"
                            "Para contrastar con **Qubitization**, la norma $L_1$ de este Hamiltoniano vale $\\lambda = |1.0| + |0.7| + |0.4| = 2.1$. Diagonalizando exactamente $H$ hallamos el estado fundamental $E_0 \\approx -1.777033$, de modo que $E_0 / \\lambda \\approx -0.846206$ y la eigenfase del operador de caminata $W$ es $\\theta_0 = \\arccos(E_0 / \\lambda) \\approx 2.579621\\text{ rad}$."
                        ),
                        en=(
                            "Let us quantitatively compare the spectral error $\\|U_{\\text{approx}} - e^{-iHt}\\|_2$ on the non-commuting spin Hamiltonian $H = X_0 X_1 + 0.7\\,Z_0 Z_1 + 0.4\\,Z_1$ up to $t = 1.2$, matching the `trotter_vs_exact` Sandbox template (where $[X_0 X_1, Z_1] = -2i X_0 Y_1 \\neq 0$ ensures genuine commutator error, while $[X_0 X_1, Z_0 Z_1] = 0$ because two Pauli anticommutations cancel).\n\n"
                            "Under **1st-order Trotter** $S_1(\\Delta t) = e^{-i X_0 X_1 \\Delta t} e^{-i 0.7 Z_0 Z_1 \\Delta t} e^{-i 0.4 Z_1 \\Delta t}$, each two-qubit term compiles directly to `rxx(2 * 1.0 * dt, 0, 1)` and `rzz(2 * 0.7 * dt, 0, 1)` (recalling Qiskit's convention `R_P(\\phi) = \\exp(-i \\phi P / 2)`). Doubling step count from $r=4$ to $r=8$ cuts spectral-norm error from $\\approx 0.1078$ to $\\approx 0.0537$, a $2.01\\times$ drop matching $O(1/r)$. Under **2nd-order symmetric Strang** $S_2(\\Delta t)$ at the same $r=4$ and $r=8$ (half-steps $\\Delta t / 2$ on outer `rxx`, `rzz` gates, full $\\Delta t$ on the inner `rz` gate, and mirrored `rzz`, `rxx` on return), spectral error plunges from $\\approx 0.00716$ to $\\approx 0.00178$: a quadratic $4.03\\times$ reduction ($O(1/r^2)$) and **30 times more accurate** than 1st-order at $r=8$! Merging consecutive boundary half-steps across adjacent slices costs only one extra edge gate over $S_1(r=8)$, demonstrating why symmetric splitting is the default baseline whenever zero ancilla qubits are available.\n\n"
                            "Contrasting this with **Qubitization**, the $L_1$ norm of $H$ is $\\lambda = 1.0 + 0.7 + 0.4 = 2.1$. Exact diagonalization yields ground energy $E_0 \\approx -1.777033$, giving normalized ratio $E_0 / \\lambda \\approx -0.846206$ and Qubitization walk eigenphase $\\theta_0 = \\arccos(E_0 / \\lambda) \\approx 2.579621\\text{ rad}$, which QPE extracts directly without any time-slicing approximation error."
                        ),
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
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Comparación Espectral S₁ vs. S₂ en H = XX + 0.7 ZZ + 0.4 ZI y Eigenfase LCU",
                            en="Worked Example · Spectral Error Ratio S₁ vs. S₂ on H = XX + 0.7 ZZ + 0.4 ZI & Walk Phase",
                        ),
                        problem=BiText(
                            es="Para $H = X_0 X_1 + 0.7\\,Z_0 Z_1 + 0.4\\,Z_1$ en $t = 1.2$, construye los circuitos unitarios exactos de Trotter 1er orden $S_1(r)$ y 2do orden Strang $S_2(r)$ para $r \\in \\{4, 8\\}$, verifica las razones de reducción de error $\\approx 2\\times$ y $\\approx 4\\times$, y calcula la eigenfase $\\arccos(E_0 / \\lambda)$ de Qubitization.",
                            en="For $H = X_0 X_1 + 0.7\\,Z_0 Z_1 + 0.4\\,Z_1$ at $t = 1.2$, build 1st-order $S_1(r)$ and 2nd-order Strang $S_2(r)$ unitaries at $r \\in \\{4, 8\\}$, verify the $\\approx 2\\times$ and $\\approx 4\\times$ error-reduction ratios, and compute the Qubitization walk eigenphase $\\arccos(E_0 / \\lambda)$.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Evolución matricial exacta e^{-iHt} y energía fundamental E₀", en="Step 1 · Exact matrix exponential e^{-iHt} and ground energy E₀"),
                                explanation=BiText(
                                    es="Diagonalizamos H con np.linalg.eigh obteniendo E₀ = -1.777033 y construimos U_exact = V diag(exp(-i E t)) V† para t = 1.2.",
                                    en="Diagonalize H via np.linalg.eigh yielding E₀ = -1.777033 and construct U_exact = V diag(exp(-i E t)) V† at t = 1.2.",
                                ),
                                equation=r"U_{\text{exact}}(t) = \sum_k e^{-i E_k t} |E_k\rangle\langle E_k|, \qquad E_0 = -1.777033",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Razón de error espectral S₁ vs. S₂ entre r=4 y r=8", en="Step 2 · Spectral error ratio S₁ vs. S₂ between r=4 and r=8"),
                                explanation=BiText(
                                    es="Usando `Operator(qc).data` para medir la norma espectral ||U_trotter - U_exact||₂, al pasar de r=4 a r=8 el error de S₁ baja ~2.01x (de 0.1078 a 0.0537) mientras S₂ cae ~4.03x (de 0.00716 a 0.00178).",
                                    en="Measuring spectral norm ||U_trotter - U_exact||₂ via `Operator(qc).data`, doubling r=4 to r=8 cuts S₁ error by ~2.01x (0.1078 to 0.0537) while S₂ drops ~4.03x (0.00716 to 0.00178).",
                                ),
                                equation=r"\frac{\varepsilon_1(4)}{\varepsilon_1(8)} \approx 2.01, \qquad \frac{\varepsilon_2(4)}{\varepsilon_2(8)} \approx 4.03",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Norma L1 λ y eigenfase del operador walk de Qubitization", en="Step 3 · L1 norm λ and Qubitization walk eigenphase"),
                                explanation=BiText(
                                    es="Sumando valores absolutos λ = 1.0 + 0.7 + 0.4 = 2.1, la eigenfase del plano invariante fundamental vale θ₀ = arccos(E₀/λ) = arccos(-1.777033 / 2.1) ≈ 2.579621 rad.",
                                    en="Summing magnitudes λ = 1.0 + 0.7 + 0.4 = 2.1, the ground-state invariant-plane eigenphase is θ₀ = arccos(E₀/λ) = arccos(-1.777033 / 2.1) ≈ 2.579621 rad.",
                                ),
                                equation=r"\lambda = 2.1, \qquad \theta_0 = \arccos\!\left(\frac{E_0}{\lambda}\right) \approx 2.579621\text{ rad}",
                            ),
                        ],
                        result=BiText(
                            es="La simulación numérica reproduce las leyes asintóticas O(1/r) y O(1/r²) con exactitud y vincula el espectro exacto con la eigenfase θ₀ de Qubitization.",
                            en="Numerical simulation confirms O(1/r) vs O(1/r²) convergence laws cleanly and links the exact eigenvalue to Qubitization walk phase θ₀.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import SparsePauliOp, Operator\n\n"
                            "H = SparsePauliOp.from_list([('XX', 1.0), ('ZZ', 0.7), ('ZI', 0.4)])\n"
                            "evals, evecs = np.linalg.eigh(H.to_matrix())\n"
                            "t = 1.2\n"
                            "U_exact = evecs @ np.diag(np.exp(-1j * evals * t)) @ evecs.conj().T\n\n"
                            "def s1_err(r):\n"
                            "    dt = t / r\n"
                            "    qc = QuantumCircuit(2)\n"
                            "    for _ in range(r):\n"
                            "        qc.rxx(2.0 * dt, 0, 1)\n"
                            "        qc.rzz(1.4 * dt, 0, 1)\n"
                            "        qc.rz(0.8 * dt, 1)\n"
                            "    return float(np.linalg.norm(Operator(qc).data - U_exact, ord=2))\n\n"
                            "def s2_err(r):\n"
                            "    dt = t / r\n"
                            "    qc = QuantumCircuit(2)\n"
                            "    for _ in range(r):\n"
                            "        qc.rxx(1.0 * dt, 0, 1)\n"
                            "        qc.rzz(0.7 * dt, 0, 1)\n"
                            "        qc.rz(0.8 * dt, 1)\n"
                            "        qc.rzz(0.7 * dt, 0, 1)\n"
                            "        qc.rxx(1.0 * dt, 0, 1)\n"
                            "    return float(np.linalg.norm(Operator(qc).data - U_exact, ord=2))\n\n"
                            "e1_4, e1_8 = s1_err(4), s1_err(8)\n"
                            "e2_4, e2_8 = s2_err(4), s2_err(8)\n"
                            "ratio_1 = e1_4 / e1_8\n"
                            "ratio_2 = e2_4 / e2_8\n"
                            "lam = 1.0 + 0.7 + 0.4\n"
                            "e0 = float(evals[0])\n"
                            "theta0 = math.acos(e0 / lam)\n\n"
                            "assert 1.85 < ratio_1 < 2.20\n"
                            "assert 3.70 < ratio_2 < 4.30\n"
                            "assert e2_8 < e1_8 / 20.0\n"
                            "print(f'S1 r=4: {e1_4:.6f}, r=8: {e1_8:.6f} (ratio={ratio_1:.2f}x)')\n"
                            "print(f'S2 r=4: {e2_4:.6f}, r=8: {e2_8:.6f} (ratio={ratio_2:.2f}x)')\n"
                            "print(f'E0={e0:.6f}, lambda={lam:.2f}, arccos(E0/lambda)={theta0:.6f} rad')\n"
                            "chart = {\n"
                            "    'title': 'Spectral Error: 1st-Order vs 2nd-Order Strang (t=1.2)',\n"
                            "    'labels': ['S1 (r=4)', 'S1 (r=8)', 'S2 (r=4)', 'S2 (r=8)'],\n"
                            "    'values': [round(e1_4, 6), round(e1_8, 6), round(e2_4, 6), round(e2_8, 6)],\n"
                            "}\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. NISQ vs. FTQC: Ordenamiento de Términos, Factorización Doble y el Benchmark FeMoco",
                        en="4. NISQ vs. FTQC: Term Ordering, Double Factorization & the FeMoco Benchmark",
                    ),
                    body=BiText(
                        es=(
                            "* **Trotter supera a menudo las cotas pesimistas**: como las fórmulas producto requieren **cero ancillas lógicas** y con un ordenamiento lexicográfico, por capas de espín o por bloques conmutantes minimizan los conmutadores anidados, las simulaciones de dinámica molecular en hardware NISQ o FTQC temprano suelen emplear Trotter de 2do o 4to orden. Cuando un Hamiltoniano molecular contiene millones de integrales diminutas que harían prohibitivo un ciclo determinista completo, el compilador estocástico **qDRIFT** (Campbell, 2019) muestrea puertas aleatorias con probabilidad $p_\\ell = |\\alpha_\\ell| / \\lambda$, logrando una complejidad $O(\\lambda^2 t^2 / \\varepsilon)$ totalmente independiente del número bruto de términos $L$.\n"
                            "* **¿Dónde domina Qubitization + QSVT?**: en problemas de catálisis fuertemente correlacionados con electrones $d/f$ como el **cofactor FeMoco** de la enzima nitrogenasa (~54 a 76 orbitales espaciales activos en los benchmarks clásicos de Reiher et al. 2017 y Li et al. 2019), donde la DFT y CCSD(T) fallan por carácter multireferencia casi degenerado. Allí, millones de términos de repulsión elevan $\\lambda$ y la meta de precisión química ($\\varepsilon \\le 1.6\\text{ mHa}$) convierte el escalado logarítmico $O(\\log(1/\\varepsilon))$ en decisivo sobre el conteo total de puertas $T$ (*T-count*) y la memoria lógica.\n"
                            "* **Compresión de $\\lambda$ y compromiso ancilla-T con QROM**: como el coste de Qubitization es lineal en $\\lambda$, la frontera de compilación combina **Double Factorization (DF)** y **Tensor Hypercontraction (THC)** (Lee et al., PRX Quantum 2021) para bajar $\\lambda$ de varios miles de Hartrees a unos pocos cientos y el conteo de puertas Toffoli de $\\sim 10^{10}$ a $\\sim 10^9$ en FeMoco, usando circuitos de tabla cuántica **QROM** que intercambian ancillas temporales limpias (*dirty/clean ancillas*) por reducciones drásticas en profundidad de puertas $T$.\n"
                            "* **Regla práctica de selección**: emplea Trotter simétrico cuando el presupuesto de qubits sea mínimo o $t$ sea corto con pocos términos no conmutantes; usa qDRIFT si $L$ es enorme pero $\\lambda$ es moderado; y elige Qubitization + QPE cuando requieras precisión espectral $\\varepsilon \\le 1.6\\text{ mHa}$ sobre un computador tolerante a fallos."
                        ),
                        en=(
                            "* **Why Trotter and qDRIFT stay competitive**: because product formulas need **zero extra logical ancillas** and smart lexicographic or commuting-block ordering suppresses nested commutators, short-to-medium-time dynamics on NISQ and early FTQC processors strongly favor 2nd- or 4th-order Trotter-Suzuki. When a molecular Hamiltonian carries millions of tiny two-body terms that make full deterministic sweeps prohibitive, the stochastic **qDRIFT** protocol (Campbell, 2019) samples Pauli rotations randomly with probability $p_\\ell = |\\alpha_\\ell| / \\lambda$, achieving gate complexity $O(\\lambda^2 t^2 / \\varepsilon)$ completely independent of total term count $L$.\n"
                            "* **Where Qubitization + QSVT dominates**: in strongly correlated transition-metal catalysis featuring $d/f$ multi-reference electrons such as the **FeMoco cofactor** of nitrogenase (~54 to 76 active spatial orbitals in standard Reiher 2017 and Li 2019 benchmarks), where single-reference DFT and CCSD(T) break down due to near-degenerate spin states. There, millions of two-body integrals inflate $\\lambda$ and strict chemical accuracy ($\\varepsilon \\le 1.6\\text{ mHa}$) makes $O(\\log(1/\\varepsilon))$ scaling decisive for total fault-tolerant **T-count** and logical footprint.\n"
                            "* **Compressing $\\lambda$ and QROM ancilla-T trade-offs**: because Qubitization runtime scales linearly in $\\lambda$, modern FTQC compilers pair **Double Factorization (DF)** and **Tensor Hypercontraction (THC)** (Lee et al., PRX Quantum 2021) to drop $\\lambda$ from thousands of Hartrees to hundreds and cut FeMoco Toffoli counts from $\\sim 10^{10}$ to $\\sim 10^9$, deploying **QROM** lookup circuits that trade clean scratch ancillas for sharp reductions in $T$-gate depth.\n"
                            "* **Practical selection rule**: choose symmetric Trotter-Suzuki when logical qubit count is tight, when zero spare ancilla qubits are available, or when evolution time $t$ is moderate; pick randomized qDRIFT when term count $L$ is huge yet $L_1$ norm $\\lambda$ stays modest; and deploy LCU + Qubitization with Quantum Phase Estimation (QPE) whenever fault-tolerant chemical accuracy ($\\varepsilon \\le 1.6\\text{ mHa}$) across strongly correlated multi-reference electronic ground states is mandatory for industrial reaction discovery."
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-trotter-ancilla",
                        prompt=BiText(
                            es="Si estás programando un chip NISQ o FTQC temprano con un presupuesto MUY ajustado de qubits y cero ancillas libres disponibles, ¿qué algoritmo de evolución Hamiltoniana elegirías?",
                            en="If you are compiling for an early processor with zero spare ancilla qubits, which Hamiltonian simulation method fits best?",
                        ),
                        options=[
                            BiText(es="Trotter-Suzuki (2do/4to orden) sin registros ancilla PREPARE", en="2nd/4th-order Trotter-Suzuki using zero PREPARE ancilla qubits"),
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
            lab=LabPreset(
                kind="sandbox",
                preset_id="trotter_vs_exact",
                title=BiText(
                    es="Sandbox Simulación: Convergencia Trotter-Suzuki vs. Exacto e^{-iHt}",
                    en="Simulation Sandbox: Trotter-Suzuki Error vs. Exact e^{-iHt}",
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
                        verify_kind="sandbox_run",
                        verify_params={"stdout_contains": "Strang err=", "require_chart": True},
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
                        es="Por la fórmula Baker-Campbell-Hausdorff, los términos de error dependen de conmutadores [A, B], [A,[A,B]], etc.; si [A,B]=0 el error es idénticamente cero.",
                        en="By Baker-Campbell-Hausdorff, all Trotter error terms vanish identically when [A, B] = 0.",
                    ),
                    tier2_prompt=BiText(
                        es="Justifica por expansión de Baker-Campbell-Hausdorff qué ocurre en e^{-i(A+B)t} cuando [A, B] ≠ 0:",
                        en="Justify via Baker-Campbell-Hausdorff what appears in e^{-iAt}e^{-iBt} when [A, B] ≠ 0:",
                    ),
                    tier2_options=[
                        BiText(
                            es="Los términos de error desaparecen automáticamente si el paso de tiempo t se elige múltiplo entero de π",
                            en="Error terms vanish identically whenever the step size t is a multiple of π",
                        ),
                        BiText(
                            es="Aparece un residuo proporcional al conmutador -([A,B]/2)t² + O(t³) que solo se anula en general cuando [A, B] = 0",
                            en="A commutator remainder proportional to ([A, B]/2)t² + O(t³) enters, vanishing identically only when [A, B] = 0",
                        ),
                        BiText(
                            es="Las exponenciales suman directamente sus autovalores independientemente de que A y B no conmuten",
                            en="Matrix exponentials add eigenvalues linearly even when A and B fail to commute",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Por BCH, e^{X}e^{Y} = e^{X+Y + 1/2[X,Y] + ...}; dividir t en r pasos reduce el error acumulado de O(t²) a O(t²/r) en 1er orden.",
                        en="By BCH, e^X e^Y = e^{X+Y + 1/2[X,Y] + ...}; splitting t into r slices suppresses first-order error to O(t²/r).",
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
                    misconception_tag="phase-kickback",
                    tier2_prompt=BiText(
                        es="¿Cómo mapea el operador de caminata W de Qubitization cada energía E_k del Hamiltoniano a una fase extraíble mediante QPE, y por qué reducir λ a la mitad reduce a la mitad las consultas?",
                        en="How does Qubitization's walk operator W encode each Hamiltonian energy E_k into a QPE-readable phase, and why does halving λ halve the query count?",
                    ),
                    tier2_options=[
                        BiText(
                            es="W proyecta aleatoriamente las ancillas hasta que el valor esperado converge por muestreo de Monte Carlo en O(λ²/ε²)",
                            en="W randomly projects the ancillas until Monte Carlo sampling converges in O(λ²/ε²) shots",
                        ),
                        BiText(
                            es="W aplica una fórmula de Trotter de orden infinito dentro del subespacio ancilla donde los errores escalan con λ/r",
                            en="W implements an infinite-order Trotter expansion inside the ancilla space whose step errors scale as λ/r",
                        ),
                        BiText(
                            es="W rota subespacios 2D con eigenfases ±arccos(E_k/λ); cerca de E_k≈0, Δθ ≈ ΔE/λ, luego reducir λ duplica la resolución de fase por paso",
                            en="W rotates invariant 2D planes by eigenphases ±arccos(E_k/λ); near E_k≈0, Δθ ≈ ΔE/λ, so halving λ doubles phase resolution per walk step",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="Dado θ_k = arccos(E_k/λ), la sensibilidad dθ/dE = -1/√(λ² - E²) ∝ 1/λ. Comprimir λ mediante factorización doble amplifica directamente la separación angular entre niveles energéticos.",
                        en="Since θ_k = arccos(E_k/λ), phase sensitivity |dθ/dE| = 1/√(λ² - E²) ∝ 1/λ. Compressing λ via double factorization directly widens angular phase spacing.",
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
                        BiText(es="Sus núcleos atómicos son neutros y evitan la aproximación de Born", en="Their heavy metal nuclei are neutral, breaking Born-Oppenheimer"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Mientras moléculas orgánicas simples de capa cerrada son fáciles para CCSD(T) clásico, complejos metálicos con múltiples estados de espín casi degenerados requieren un tratamiento multiconfiguracional cuántico.",
                        en="Unlike closed-shell molecules well-captured by CCSD(T), multi-reference transition-metal catalysts overwhelm classical exact solvers.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-chem-trotter2-steps",
                    prompt=BiText(
                        es="El error espectral de un integrador Trotter simétrico de segundo orden (Strang) sigue la cota $\\varepsilon \\le C \\frac{{t^3}}{{r^2}}$. Si $C = {c}$ $\\text{{Ha}}^3$, deseas simular hasta $t = {t}$ $\\text{{Ha}}^{{-1}}$ y exiges error máximo $\\varepsilon = {eps}$, ¿cuántos pasos de Trotter $r = \\sqrt{{C t^3 / \\varepsilon}}$ necesitas?",
                        en="The spectral error of a 2nd-order symmetric Strang Trotter integrator follows $\\varepsilon \\le C \\frac{{t^3}}{{r^2}}$. Given $C = {c}$ $\\text{{Ha}}^3$, total time $t = {t}$ $\\text{{Ha}}^{{-1}}$, and error budget $\\varepsilon = {eps}$, how many Trotter steps $r = \\sqrt{{C t^3 / \\varepsilon}}$ are required?",
                    ),
                    unit="steps",
                    numeric_answer=20.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$r = \\sqrt{{C \\cdot t^3 / \\varepsilon}}$",
                        en="$r = \\sqrt{{C \\cdot t^3 / \\varepsilon}}$",
                    ),
                    explanation=BiText(
                        es="Despejando $r$ de $C t^3 / r^2 = \\varepsilon$ resulta $r = \\sqrt{{C t^3 / \\varepsilon}}$. Nótese la ventaja cuadrática frente al primer orden ($C t^2 / \\varepsilon$).",
                        en="Solving $C t^3 / r^2 = \\varepsilon$ for $r$ gives $r = \\sqrt{{C t^3 / \\varepsilon}}$, achieving quadratic savings over 1st-order Trotter.",
                    ),
                    variants=[
                        NumericVariant(params={"c": 0.5, "t": 2.0, "eps": 0.01}, numeric_answer=20.0),
                        NumericVariant(params={"c": 0.5, "t": 4.0, "eps": 0.02}, numeric_answer=40.0),
                        NumericVariant(params={"c": 0.2, "t": 5.0, "eps": 0.01}, numeric_answer=50.0),
                    ],
                ),
                NumericQuestion(
                    id="num-chem-lcu-lambda",
                    prompt=BiText(
                        es="Un Hamiltoniano molecular de 2 qubits se escribe en la base de Pauli como $H = ({a1}) Z_0 + ({a2}) Z_1 + ({a3}) Z_0 Z_1 + ({a4}) X_0 X_1$ (en Hartrees). Calcula la norma $L_1$ de block-encoding $\\lambda = \\sum_\\ell |\\alpha_\\ell|$ que controla la complejidad de Qubitization.",
                        en="A 2-qubit molecular Hamiltonian reads $H = ({a1}) Z_0 + ({a2}) Z_1 + ({a3}) Z_0 Z_1 + ({a4}) X_0 X_1$ (in Hartrees). Compute the LCU block-encoding 1-norm $\\lambda = \\sum_\\ell |\\alpha_\\ell|$ governing Qubitization query complexity.",
                    ),
                    unit="Ha",
                    numeric_answer=1.25,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$\\lambda = |a_1| + |a_2| + |a_3| + |a_4|$",
                        en="$\\lambda = |a_1| + |a_2| + |a_3| + |a_4|$",
                    ),
                    explanation=BiText(
                        es="En `PREPARE` los signos de cada término se absorben dentro de las unitarias $U_\\ell = \\operatorname{{sgn}}(\\alpha_\\ell) P_\\ell$ de `SELECT`, de modo que $\\lambda$ suma siempre los valores absolutos $|\\alpha_\\ell|$.",
                        en="In `PREPARE`, coefficient signs are absorbed into the signed Pauli unitaries $U_\\ell = \\operatorname{{sgn}}(\\alpha_\\ell) P_\\ell$ inside `SELECT`, so $\\lambda$ always sums absolute magnitudes $|\\alpha_\\ell|$.",
                    ),
                    variants=[
                        NumericVariant(params={"a1": 0.4, "a2": -0.4, "a3": 0.2, "a4": 0.25}, numeric_answer=1.25),
                        NumericVariant(params={"a1": 0.55, "a2": -0.55, "a3": 0.15, "a4": 0.35}, numeric_answer=1.60),
                        NumericVariant(params={"a1": 0.75, "a2": -0.75, "a3": 0.3, "a4": 0.4}, numeric_answer=2.20),
                    ],
                ),
                NumericQuestion(
                    id="num-chem-walk-eigenphase",
                    prompt=BiText(
                        es="Un block-encoding LCU normaliza un Hamiltoniano por $\\lambda = {lam}$ Ha. Si el estado fundamental exacto tiene energía $E_0 = {e0}$ Ha, ¿qué eigenfase positiva $\\theta_0 = \\arccos(E_0 / \\lambda)$ (en radianes) mide QPE sobre el operador de caminata $W$ de Qubitization?",
                        en="An LCU block-encoding rescales a Hamiltonian by $\\lambda = {lam}$ Ha. If the exact ground state has energy $E_0 = {e0}$ Ha, what positive eigenphase $\\theta_0 = \\arccos(E_0 / \\lambda)$ (in radians) does QPE extract from Qubitization's walk operator $W$?",
                    ),
                    unit="rad",
                    numeric_answer=2.0944,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$\\theta_0 = \\arccos(E_0 / \\lambda)$ en radianes",
                        en="$\\theta_0 = \\arccos(E_0 / \\lambda)$ in radians",
                    ),
                    explanation=BiText(
                        es="En el plano bidimensional invariante asociado a $|E_0\\rangle$, los autovalores de $W$ son $e^{{\\pm i \\theta_0}}$ con $\\cos(\\theta_0) = E_0 / \\lambda$. Como $E_0 < 0$, $\\theta_0$ cae en $(\\pi/2, \\pi]$.",
                        en="Inside the 2D invariant subspace of $|E_0\\rangle$, $W$ has eigenvalues $e^{{\\pm i \\theta_0}}$ with $\\cos(\\theta_0) = E_0 / \\lambda$. Because $E_0 < 0$, $\\theta_0$ lies in $(\\pi/2, \\pi]$.",
                    ),
                    misconception_tag="phase-kickback",
                    variants=[
                        NumericVariant(params={"e0": -1.0, "lam": 2.0}, numeric_answer=2.0944),
                        NumericVariant(params={"e0": -1.2, "lam": 2.0}, numeric_answer=2.2143),
                        NumericVariant(params={"e0": -1.6, "lam": 2.0}, numeric_answer=2.4981),
                    ],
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
                en="Rayleigh-Ritz variational bounds, measurement overhead bottlenecks, and modern hybrid SQD workflows paired with HPC.",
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
                        es="1. Principio Variacional de Rayleigh-Ritz, Precisión Química y Diseño de Ansätze",
                        en="1. Rayleigh-Ritz Variational Principle, Chemical Accuracy & Ansatz Design",
                    ),
                    body=BiText(
                        es=(
                            "Mientras QPE con Qubitization exige miles de qubits lógicos corregidos frente a errores para simular catálisis industrial, los procesadores cuánticos de escala media ruidosa (NISQ) y los sistemas híbridos actuales operan con circuitos de profundidad moderada. El **Variational Quantum Eigensolver (VQE)** (Peruzzo et al., 2014) aborda el cálculo de energías moleculares fundamentales convirtiendo la diagonalización en un problema de optimización híbrido cuántico-clásico basado en el **principio variacional de Rayleigh-Ritz**: para cualquier estado normalizado parametrizado $|\\psi(\\vec{\\theta})\\rangle = U(\\vec{\\theta})|\\psi_{\\text{ref}}\\rangle$, su valor esperado energético satisface\n"
                            "$$E(\\vec{\\theta}) = \\langle \\psi(\\vec{\\theta}) | H | \\psi(\\vec{\\theta}) \\rangle \\ge E_0$$\n"
                            "donde $E_0$ es el menor autovalor exacto (Full CI) de $H$ dentro del espacio activo elegido.\n\n"
                            "Aunque el método clásico de Hartree-Fock captura alrededor del $99\\%$ de la energía electrónica total mediante un único determinante de Slater $|\\Phi_{\\text{HF}}\\rangle$, el $1\\%$ restante denominado **energía de correlación** ($E_{\\text{corr}} = E_0 - E_{\\text{HF}}$) gobierna la ruptura de enlaces, las barreras de activación y los desdoblamientos de espín. El objetivo cuantitativo de referencia en química computacional es alcanzar **precisión química**: un error $|E(\\vec{\\theta}) - E_0| \\le 1.6\\text{ mHa}$ ($\\approx 1\\text{ kcal/mol}$). Este umbral proviene directamente de la cinética química de Arrhenius, donde las constantes de velocidad de reacción escalan exponencialmente como $k \\propto e^{-\\Delta E^\\ddagger / (k_B T)}$. Dado que a temperatura ambiente ($298\\text{ K}$) la energía térmica vale $k_B T \\approx 0.6\\text{ kcal/mol} \\approx 0.95\\text{ mHa}$, un error energético superior a $1.6\\text{ mHa}$ distorsiona las predicciones de velocidad de reacción en más de un orden de magnitud.\n\n"
                            "La elección del circuito parametrizado $U(\\vec{\\theta})$ determina si el paisaje variacional es entrenable y capaz de capturar tanto la correlación **dinámica** como la correlación **estática** (multireferencia, típica de enlaces estirados y complejos metálicos):\n"
                            "* **Ansätze genéricos Hardware-Efficient (HEA)**: alternan capas de rotaciones locales (`ry`, `rz`) y enredadores nativos (`cx`, `cz`). Aunque su profundidad por capa es mínima, exploran todo el espacio de Hilbert sin respetar el número de electrones ni el espín, y al crecer en profundidad forman 2-diseños unitarios aproximados que sufren **mesetas estériles (*barren plateaus*)**: la varianza del gradiente colapsa exponencialmente como $\\operatorname{Var}(\\partial_{\\theta_k} E) \\in O(2^{-n})$.\n"
                            "* **Ansätze químicamente inspirados (UCCSD, ADAPT-VQE y LUCJ)**: parten del determinante de Hartree-Fock $|\\Phi_{\\text{HF}}\\rangle$ y aplican exponenciales unitarias de excitaciones simples y dobles $U(\\vec{\\theta}) = \\exp(T(\\vec{\\theta}) - T^\\dagger(\\vec{\\theta}))$ (en su forma factorizada Trotterizada). A diferencia del CCSD clásico no unitario, que pierde la cota variacional al estirarse los enlaces, UCCSD es estrictamente unitario y hermítico-variacional. Variantes adaptativas como **ADAPT-VQE** añaden operadores de excitación uno a uno según su gradiente máximo, mientras **LUCJ** (*Local Unitary Cluster Jastrow*) adapta esta física a topologías planas usando rotaciones orbitales de Givens e interacciones locales de densidad-densidad, conservando el número de electrones $(N_\\uparrow, N_\\downarrow)$.\n\n"
                            "Para escalar más allá de 40 a 77 qubits sin quedar atrapados en miles de iteraciones variacionales ruidosas, el paradigma **SQD** (*Sample-Based Quantum Diagonalization*, Robledo-Moreno et al., 2024/2025) sustituye el bucle externo de medición completa de Pauli por un protocolo de muestreo directo en la base computacional seguido de diagonalización exacta en supercomputador (HPC)."
                        ),
                        en=(
                            "While Qubitization-based QPE demands thousands of error-corrected logical qubits for industrial catalysis, present-day noisy intermediate-scale quantum (NISQ) and early hybrid processors operate under strict circuit-depth budgets. The **Variational Quantum Eigensolver (VQE)** (Peruzzo et al., 2014) tackles molecular ground-state energies by recasting eigenvalue estimation as a hybrid quantum-classical optimization loop governed by the **Rayleigh-Ritz variational principle**: for any normalized trial state $|\\psi(\\vec{\\theta})\\rangle = U(\\vec{\\theta})|\\psi_{\\text{ref}}\\rangle$, the energy expectation satisfies\n"
                            "$$E(\\vec{\\theta}) = \\langle \\psi(\\vec{\\theta}) | H | \\psi(\\vec{\\theta}) \\rangle \\ge E_0$$\n"
                            "where $E_0$ denotes the exact Full CI ground eigenvalue of $H$ inside the chosen active space.\n\n"
                            "Although classical Hartree-Fock captures roughly $99\\%$ of total electronic energy using a single Slater determinant $|\\Phi_{\\text{HF}}\\rangle$, the remaining $1\\%$ (called **electron correlation energy**, $E_{\\text{corr}} = E_0 - E_{\\text{HF}}$) governs bond dissociation, reaction barrier heights, and spin-state splittings. The benchmark target in computational chemistry is **chemical accuracy**: an error $|E(\\vec{\\theta}) - E_0| \\le 1.6\\text{ mHa}$ ($\\approx 1\\text{ kcal/mol}$). This threshold originates in Arrhenius chemical kinetics, where reaction rate constants scale exponentially as $k \\propto e^{-\\Delta E^\\ddagger / (k_B T)}$. Because thermal energy at room temperature ($298\\text{ K}$) is $k_B T \\approx 0.6\\text{ kcal/mol} \\approx 0.95\\text{ mHa}$, energy errors larger than $1.6\\text{ mHa}$ skew predicted reaction rates by over an order of magnitude.\n\n"
                            "The choice of parameterized ansatz $U(\\vec{\\theta})$ governs both trainability and the ability to capture **dynamic** and **static** (multireference) correlation in stretched bonds or transition-metal catalysts:\n"
                            "* **Generic Hardware-Efficient Ansätze (HEA)**: interleave native single-qubit rotations (`ry`, `rz`) with hardware entanglers (`cx`, `cz`). Although shallow per layer, they leak across unphysical particle-number sectors and, as depth grows toward approximate unitary 2-designs, trigger **barren plateaus** where gradient variance collapses exponentially as $\\operatorname{Var}(\\partial_{\\theta_k} E) \\in O(2^{-n})$.\n"
                            "* **Chemically inspired ansätze (UCCSD, ADAPT-VQE, and LUCJ)**: initialize the Hartree-Fock determinant $|\\Phi_{\\text{HF}}\\rangle$ and apply unitary single/double excitation operators $U(\\vec{\\theta}) = \\exp(T(\\vec{\\theta}) - T^\\dagger(\\vec{\\theta}))$ (in Trotterized factorized form). Unlike classical non-unitary CCSD, which breaks down on stretched bonds, UCCSD remains strictly unitary and variational. **ADAPT-VQE** grows compact circuits iteratively by selecting operators with largest energy gradient, while **LUCJ** (*Local Unitary Cluster Jastrow*) maps this physics onto planar hardware using orbital Givens rotations and local density-density couplings, strictly conserving $(N_\\uparrow, N_\\downarrow)$.\n\n"
                            "To push beyond 40 to 77+ qubits without getting stalled in thousands of noisy variational gradient updates, **SQD** (*Sample-Based Quantum Diagonalization*, Robledo-Moreno et al., 2024/2025) replaces full Pauli expectation loops with computational-basis quantum sampling paired with exact classical subspace diagonalization on HPC nodes."
                        ),
                    ),
                    equations=[
                        r"E(\vec{\theta}) = \langle \psi(\vec{\theta}) | H | \psi(\vec{\theta}) \rangle \ge E_0, \quad H_{\text{sub}} = P_{\mathcal{S}} H P_{\mathcal{S}}",
                    ],
                    callout=BiText(
                        es="1.6 mHa (1 kcal/mol) es la frontera de utilidad química: por encima de ese error, la exponencial de Arrhenius exp(-ΔE/k_BT) invalida predicciones de catálisis y cinética.",
                        en="1.6 mHa (1 kcal/mol) is the threshold of chemical utility: errors above it distort Arrhenius reaction kinetics exp(-ΔE/k_BT) exponentially.",
                    ),
                    checkpoint=QuizQuestion(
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
                ),
                LessonSection(
                    title=BiText(
                        es="2. Cuello de Botella de Medición en VQE, Agrupación QWC y Escalado de Varianza",
                        en="2. VQE Measurement Bottleneck, QWC Cliques & Shot-Variance Scaling",
                    ),
                    body=BiText(
                        es=(
                            "Incluso si dispusiéramos de un ansatz expresivo y libre de mesetas estériles, el VQE convencional tropieza con un segundo muro práctico: el **cuello de botella de medición** (*measurement bottleneck*). Al descomponer el Hamiltoniano electrónico en cadenas de Pauli $H = \\sum_{k=1}^M c_k P_k$ con $M = O(N^4)$ términos, cada disparo (*shot*) sobre una cadena $P_k$ devuelve un resultado binario $\\pm 1$ con varianza $\\sigma_k^2 = \\operatorname{Var}(P_k) = \\langle P_k^2 \\rangle - \\langle P_k \\rangle^2 = 1 - \\langle P_k \\rangle^2 \\le 1$ (usando $P_k^2 = I$). Si asignamos $N_k$ disparos independientes al término $k$, la varianza total del estimador energético vale $\\operatorname{Var}(\\hat{H}) = \\sum_{k=1}^M c_k^2 \\sigma_k^2 / N_k$.\n\n"
                            "Minimizando esta varianza sujeta a un presupuesto fijo $N_{\\text{tot}} = \\sum_k N_k$ mediante el lagrangiano $\\mathcal{L}(\\{N_k\\}) = \\sum_k c_k^2 \\sigma_k^2 / N_k + \\mu(\\sum_k N_k - N_{\\text{tot}})$, igualar $\\partial\\mathcal{L}/\\partial N_k = 0$ da la asignación óptima $N_k^* = N_{\\text{tot}} |c_k| \\sigma_k / \\sum_j |c_j| \\sigma_j$. Sustituyendo $N_k^*$ y acotando $\\sigma_k \\le 1$ obtenemos la cota peor-caso:\n"
                            "$$N_{\\text{tot}} \\le \\left(\\frac{\\Lambda}{\\varepsilon}\\right)^2, \\qquad \\Lambda = \\sum_{k=1}^M |c_k|$$\n"
                            "Para moléculas realistas de 30 a 50 orbitales donde $\\Lambda \\sim 50\\text{–}200\\text{ Ha}$ y $\\varepsilon = 1.6\\times 10^{-3}\\text{ Ha}$, $(\\Lambda / \\varepsilon)^2$ asciende a $10^9\\text{–}10^{10}$ disparos por cada única evaluación de energía, volviendo inviable ejecutar miles de pasos de gradiente en hardware QPU real.\n\n"
                            "Para comprimir el número de circuitos distintos por evaluación de energía, se recurre a la **agrupación de operadores conmutantes** y a protocolos de medición avanzada:\n"
                            "* **Qubit-Wise Commuting (QWC)**: dos cadenas $P_a, P_b$ conmutan qubit a qubit si en cada índice $i$ coinciden o al menos una es $I$ (por ejemplo `IZ`, `ZI` y `ZZ` forman un único clique QWC). Coloreando el grafo de incompatibilidad QWC, todos los términos de un clique se miden juntos aplicando únicamente rotaciones locales de 1 qubit (profundidad 1) antes de la lectura en $Z$.\n"
                            "* **General Commutativity (GC) y Sombras Clásicas**: términos como `XX`, `YY` y `ZZ` conmutan globalmente ($[XX, YY] = 0$) aunque no sean QWC, reduciendo los grupos de $O(N^4)$ a $O(N^3)$, a costa de intercalar circuitos Clifford entrelazantes de profundidad $O(N)$ antes de medir. Estrategias como *classical shadows* desaleatorizadas también permiten estimar múltiples observables sin fijar de antemano una única partición.\n\n"
                            "Por el contrario, **SQD evita medir términos de Pauli X/Y por completo**: ejecuta un único circuito ansatz fijo (como LUCJ), muestrea cadenas de bits exclusivamente en la base computacional $Z$, y calcula los elementos matriciales exactos $\\langle \\mathbf{x}_i | H | \\mathbf{x}_j \\rangle$ clásicamente mediante las reglas de Slater-Condon en supercomputación."
                        ),
                        en=(
                            "Even with an expressive ansatz free of barren plateaus, conventional VQE hits a second wall: the **measurement bottleneck**. Expanding the electronic Hamiltonian into Pauli strings $H = \\sum_{k=1}^M c_k P_k$ with $M = O(N^4)$ terms, each single shot of $P_k$ returns $\\pm 1$ with variance $\\sigma_k^2 = \\operatorname{Var}(P_k) = \\langle P_k^2 \\rangle - \\langle P_k \\rangle^2 = 1 - \\langle P_k \\rangle^2 \\le 1$ (since $P_k^2 = I$). Allocating $N_k$ independent shots to term $k$ yields total estimator variance $\\operatorname{Var}(\\hat{H}) = \\sum_{k=1}^M c_k^2 \\sigma_k^2 / N_k$.\n\n"
                            "Minimizing this variance under a fixed shot budget $N_{\\text{tot}} = \\sum_k N_k$ via the Lagrangian $\\mathcal{L}(\\{N_k\\}) = \\sum_k c_k^2 \\sigma_k^2 / N_k + \\mu(\\sum_k N_k - N_{\\text{tot}})$ sets $\\partial\\mathcal{L}/\\partial N_k = 0$, giving optimal weights $N_k^* = N_{\\text{tot}} |c_k| \\sigma_k / \\sum_j |c_j| \\sigma_j$. Substituting $N_k^*$ and bounding $\\sigma_k \\le 1$ produces the worst-case sample complexity:\n"
                            "$$N_{\\text{tot}} \\le \\left(\\frac{\\Lambda}{\\varepsilon}\\right)^2, \\qquad \\Lambda = \\sum_{k=1}^M |c_k|$$\n"
                            "For realistic 30-to-50-orbital molecules where $\\Lambda \\sim 50\\text{–}200\\text{ Ha}$ and $\\varepsilon = 1.6\\times 10^{-3}\\text{ Ha}$, $(\\Lambda / \\varepsilon)^2$ reaches $10^9\\text{–}10^{10}$ shots per single energy evaluation, making thousands of outer optimizer iterations prohibitive on real QPUs.\n\n"
                            "To shrink the number of distinct measurement circuits per energy call, compilers apply **commuting clique partitioning** and randomized readout protocols:\n"
                            "* **Qubit-Wise Commuting (QWC)**: two Pauli strings $P_a, P_b$ are QWC whenever on every qubit $i$ their factors match or at least one is $I$ (for instance `IZ`, `ZI`, and `ZZ` belong to one QWC clique). Graph-coloring the non-QWC graph lets an entire clique be sampled concurrently using only depth-1 single-qubit basis rotations prior to $Z$ readout.\n"
                            "* **General Commutativity (GC) & Classical Shadows**: strings such as `XX`, `YY`, and `ZZ` commute globally ($[XX, YY] = 0$) even though they are not QWC, cutting clique count from $O(N^4)$ down to $O(N^3)$ at the expense of $O(N)$-depth entangling Clifford diagonalization circuits before measurement. Derandomized **classical shadows** likewise batch many observables without committing to a single clique cover.\n\n"
                            "By contrast, **SQD eliminates X/Y Pauli estimation altogether**: it executes a fixed physically inspired ansatz (such as LUCJ), samples bitstrings strictly in the computational $Z$ basis, and evaluates exact matrix elements $\\langle \\mathbf{x}_i | H | \\mathbf{x}_j \\rangle$ classically via Slater-Condon rules on HPC hardware."
                        ),
                    ),
                    equations=[
                        r"N_{\text{tot}} \le \frac{\Lambda^2}{\varepsilon^2}, \quad \Lambda = \sum_{k=1}^{M} |c_k| \implies \text{QWC reduces } M \text{ cliques with depth-1 local rotations}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Cota de Rayleigh-Ritz y Regla Exacta Parameter-Shift en H₂",
                            en="Formal Derivation · Rayleigh-Ritz Bound & Exact Parameter-Shift Rule for H₂",
                        ),
                        summary=BiText(
                            es="Prueba espectral de E(θ) ≥ E₀ seguida de la derivación trigonométrica exacta de la curva energética de H₂ y su gradiente Parameter-Shift.",
                            en="Spectral proof of E(θ) ≥ E₀ followed by the exact trigonometric derivation of the H₂ energy curve and its Parameter-Shift gradient.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Demostración espectral del límite inferior E(θ) ≥ E₀", en="Step 1 · Spectral proof of the variational lower bound E(θ) ≥ E₀"),
                                explanation=BiText(
                                    es="Expandiendo todo estado normalizado |ψ(θ)⟩ en la base ortonormal de autoestados de H (H|E_k⟩ = E_k|E_k⟩), ∑ |c_k|² = 1 y E_k ≥ E₀ implican inmediatamente que el promedio ponderado no puede bajar de E₀.",
                                    en="Expanding any normalized state |ψ(θ)⟩ in the orthonormal eigenbasis of H (H|E_k⟩ = E_k|E_k⟩), ∑ |c_k|² = 1 and E_k ≥ E₀ immediately bound the convex average above E₀.",
                                ),
                                equation=r"\langle \psi(\theta)|H|\psi(\theta)\rangle = \sum_k |c_k(\theta)|^2 E_k \ge E_0 \sum_k |c_k(\theta)|^2 = E_0",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Energía analítica del ansatz de H₂ en el sector {|01⟩, |10⟩}", en="Step 2 · Analytic H₂ ansatz energy in the {|01⟩, |10⟩} sector"),
                                explanation=BiText(
                                    es="El circuito x(0); ry(θ, 1); cx(1, 0) prepara |ψ(θ)⟩ = cos(θ/2)|01⟩ + sin(θ/2)|10⟩. Con H₁₁ = ⟨01|H|01⟩, H₂₂ = ⟨10|H|10⟩ y H₁₂ = ⟨01|H|10⟩ reales, 2 cos(θ/2) sin(θ/2) = sin(θ) produce una función periódica exacta.",
                                    en="The circuit x(0); ry(θ, 1); cx(1, 0) prepares |ψ(θ)⟩ = cos(θ/2)|01⟩ + sin(θ/2)|10⟩. Using real matrix elements H₁₁ = ⟨01|H|01⟩, H₂₂ = ⟨10|H|10⟩, and H₁₂ = ⟨01|H|10⟩, 2 cos(θ/2) sin(θ/2) = sin(θ) yields an exact closed form.",
                                ),
                                equation=r"E(\theta) = H_{11}\cos^2(\theta/2) + H_{22}\sin^2(\theta/2) + H_{12}\sin(\theta)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Derivada Parameter-Shift exacta y ángulo óptimo θ*", en="Step 3 · Exact Parameter-Shift derivative and optimal angle θ*"),
                                explanation=BiText(
                                    es="Usando cos²((θ±π/2)/2) = (1 ∓ sin θ)/2 y sin(θ±π/2) = ±cos θ, la diferencia ½[E(θ+π/2) - E(θ-π/2)] coincide exactamente con dE/dθ = ½(H₂₂ - H₁₁)sin θ + H₁₂ cos θ, anulándose en tan(θ*) = 2H₁₂ / (H₁₁ - H₂₂).",
                                    en="Using cos²((θ±π/2)/2) = (1 ∓ sin θ)/2 and sin(θ±π/2) = ±cos θ, ½[E(θ+π/2) - E(θ-π/2)] equals dE/dθ = ½(H₂₂ - H₁₁)sin θ + H₁₂ cos θ identically, vanishing at tan(θ*) = 2H₁₂ / (H₁₁ - H₂₂).",
                                ),
                                equation=r"\frac{dE}{d\theta} = \frac{E(\theta + \pi/2) - E(\theta - \pi/2)}{2}, \qquad \tan(\theta^*) = \frac{2 H_{12}}{H_{11} - H_{22}}",
                            ),
                        ],
                        takeaway=BiText(
                            es="La regla Parameter-Shift no es una aproximación de diferencias finitas: recupera la derivada analítica exacta de puertas de rotación de Pauli y guía el descenso de gradiente hacia el mínimo de Rayleigh-Ritz.",
                            en="The Parameter-Shift rule is not a finite-difference approximation: it yields the exact analytic derivative of Pauli rotations, driving gradient descent smoothly to the Rayleigh-Ritz minimum.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Numérico y Código: Diagonalización H₂, Cliques QWC y Descenso Parameter-Shift",
                        en="3. Worked Numerical Example & Code: H₂ Diagonalization, QWC Cliques & Parameter-Shift",
                    ),
                    body=BiText(
                        es=(
                            "Evaluemos numéricamente el Hamiltoniano de 2 qubits de $\\text{H}_2$ en STO-3G (`H = -1.0523732 II + 0.3979374 IZ - 0.3979374 ZI - 0.0112801 ZZ + 0.1809312 XX`), descomponiendo paso a paso tanto la visión VQE como la perspectiva de subespacio SQD:\n"
                            "1. **Energía de Hartree-Fock ($\\theta = 0$, $|01\\rangle$)**: como $\\langle 01|IZ|01\\rangle = -1$, $\\langle 01|ZI|01\\rangle = +1$, $\\langle 01|ZZ|01\\rangle = -1$ y $\\langle 01|XX|01\\rangle = 0$, obtenemos $E_{\\text{HF}} = H_{11} = -1.836968\\text{ Ha}$. La diferencia frente a la solución exacta FCI ($E_0 = -1.857275\\text{ Ha}$) es $\\Delta_{\\text{corr}} = -20.307\\text{ mHa}$, más de 12 veces por encima de la precisión química ($1.6\\text{ mHa}$).\n"
                            "2. **Agrupación QWC de mediciones**: `{II, IZ, ZI, ZZ}` comparten todas factores `I` o `Z`, midiéndose simultáneamente en **1 único circuito en base Z** mediante posprocesado de paridades de bits; `{XX}` forma un segundo grupo medido en **1 circuito en base X** (aplicando `h(0); h(1)` antes de medir en Z). Reducimos 5 términos a solo **2 grupos QWC** (la norma $L_1$ total vale $\\Lambda \\approx 2.04\\text{ Ha}$).\n"
                            "3. **Optimización Parameter-Shift y paralelismo con SQD**: en la base $\\{|01\\rangle, |10\\rangle\\}$ el bloque proyectado tiene $H_{22} = -0.245218\\text{ Ha}$ y acoplamiento $H_{12} = 0.180931\\text{ Ha}$, fijando el ángulo óptimo en $\\theta^* = \\arctan(2H_{12}/(H_{11}-H_{22})) = -0.223537\\text{ rad}$ (mientras $|00\\rangle$ y $|11\\rangle$ permanecen completamente desacoplados del estado fundamental). Partiendo desde Hartree-Fock $\\theta_0 = 0.0$, el gradiente inicial vale $g_0 = H_{12} = +0.180931\\text{ Ha}$; con tasa de aprendizaje `lr = 0.6` (idéntica a `step_vqe_h2` en el laboratorio), avanzamos a $\\theta_1 = -0.1086\\text{ rad}$ (error $5.39\\text{ mHa}$), en el **paso 2** alcanzamos $\\theta_2 = -0.1647\\text{ rad}$ ($1.41\\text{ mHa} < 1.6\\text{ mHa}$), y tras el paso 3 bajamos a $0.37\\text{ mHa}$. De forma equivalente, si una QPU muestrea las configuraciones `{|01⟩, |10⟩}` y el supercomputador clásico construye y diagonaliza el bloque $2\\times 2$ resultante, SQD recupera el valor exacto $-1.857275\\text{ Ha}$ en un único paso clásico sin iteraciones de gradiente."
                        ),
                        en=(
                            "Let us numerically solve the 2-qubit STO-3G $\\text{H}_2$ Hamiltonian (`H = -1.0523732 II + 0.3979374 IZ - 0.3979374 ZI - 0.0112801 ZZ + 0.1809312 XX`), tracing both the VQE optimization loop and the SQD subspace viewpoint side by side:\n"
                            "1. **Hartree-Fock energy ($\\theta = 0$, $|01\\rangle$)**: since $\\langle 01|IZ|01\\rangle = -1$, $\\langle 01|ZI|01\\rangle = +1$, $\\langle 01|ZZ|01\\rangle = -1$, and $\\langle 01|XX|01\\rangle = 0$, we obtain $E_{\\text{HF}} = H_{11} = -1.836968\\text{ Ha}$. Its gap to the exact FCI eigenvalue ($E_0 = -1.857275\\text{ Ha}$) is $\\Delta_{\\text{corr}} = -20.307\\text{ mHa}$, more than 12 times worse than chemical accuracy ($1.6\\text{ mHa}$).\n"
                            "2. **QWC measurement grouping**: `{II, IZ, ZI, ZZ}` use only `I` and `Z`, measuring together in **1 Z-basis circuit** via classical bit-parity post-processing; `{XX}` forms a second clique measured in **1 X-basis circuit** (`h(0); h(1)` prior to Z readout), compressing 5 terms into just **2 QWC groups** (with total Pauli $L_1$ norm $\\Lambda \\approx 2.04\\text{ Ha}$).\n"
                            "3. **Parameter-Shift optimization and SQD equivalence**: inside the `{|01⟩, |10⟩}` sector, the projected block has $H_{22} = -0.245218\\text{ Ha}$ and off-diagonal coupling $H_{12} = 0.180931\\text{ Ha}$, placing the exact minimum at $\\theta^* = \\arctan(2H_{12}/(H_{11}-H_{22})) = -0.223537\\text{ rad}$ (while $|00\\rangle$ and $|11\\rangle$ remain completely decoupled from the ground sector). Starting from Hartree-Fock $\\theta_0 = 0.0$, the initial gradient is $g_0 = H_{12} = +0.180931\\text{ Ha}$; with learning rate `lr = 0.6` (matching the `vqe_h2` lab), step 1 moves to $\\theta_1 = -0.1086\\text{ rad}$ ($5.39\\text{ mHa}$ error), **step 2** reaches $\\theta_2 = -0.1647\\text{ rad}$ ($1.41\\text{ mHa} < 1.6\\text{ mHa}$), and step 3 drops error to $0.37\\text{ mHa}$. Equivalently, once a QPU samples the determinants `{|01⟩, |10⟩}` and a classical HPC eigensolver constructs and diagonalizes that $2\\times 2$ block, SQD recovers the exact $-1.857275\\text{ Ha}$ ground energy in a single classical pass without gradient loops."
                        ),
                    ),
                    equations=[
                        r"E_{\text{HF}} = -1.8370\text{ Ha} \xrightarrow{\text{VQE }(\theta^* = -0.2235)} E_0 = -1.8573\text{ Ha}\quad (\Delta_{\text{corr}} = -20.3\text{ mHa})",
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
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Optimización Parameter-Shift de H₂ y Verificación en Subespacio 2×2",
                            en="Worked Example · H₂ Parameter-Shift Optimization & Exact 2×2 Subspace Check",
                        ),
                        problem=BiText(
                            es="Partiendo del estado Hartree-Fock $\\theta_0 = 0.0$ sobre el Hamiltoniano reducido de $\\text{H}_2$, ejecuta 3 pasos de gradiente Parameter-Shift (`lr = 0.6`), verifica que el error respecto al valor exacto $E_0 = -1.857275\\text{ Ha}$ cae por debajo de la precisión química ($< 1.6\\text{ mHa}$), y comprueba la coincidencia con la diagonalización exacta del subespacio `2x2` generado por `{|01⟩, |10⟩}`.",
                            en="Starting from Hartree-Fock $\\theta_0 = 0.0$ on the tapered $\\text{H}_2$ Hamiltonian, run 3 Parameter-Shift gradient steps (`lr = 0.6`), verify convergence within chemical accuracy ($< 1.6\\text{ mHa}$ of $E_0 = -1.857275\\text{ Ha}$), and confirm exact agreement with 2×2 subspace diagonalization over `{|01⟩, |10⟩}`.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Diagonalización exacta en el subespacio {|01⟩, |10⟩} y cliques QWC", en="Step 1 · Exact 2×2 {|01⟩, |10⟩} subspace diagonalization & QWC cliques"),
                                explanation=BiText(
                                    es="Extraemos el bloque 2×2 de índices (1, 2) de H₂ (H₁₁ = -1.836968, H₂₂ = -0.245218, H₁₂ = 0.180931) cuyo menor autovalor coincide exactamente con FCI E₀ = -1.857275 Ha, y verificamos 2 grupos QWC.",
                                    en="Extract the (1, 2) 2×2 block of H₂ (H₁₁ = -1.836968, H₂₂ = -0.245218, H₁₂ = 0.180931) whose lowest eigenvalue matches full FCI E₀ = -1.857275 Ha, and verify 2 QWC cliques.",
                                ),
                                equation=r"E_0 = \frac{H_{11}+H_{22}}{2} - \sqrt{\left(\frac{H_{11}-H_{22}}{2}\right)^2 + H_{12}^2} = -1.857275\text{ Ha}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Bucle Parameter-Shift en 3 iteraciones (lr = 0.6)", en="Step 2 · 3-iteration Parameter-Shift loop (lr = 0.6)"),
                                explanation=BiText(
                                    es="Evaluando g = 0.5*(E(θ+π/2) - E(θ-π/2)) y actualizando θ ← θ - 0.6*g desde θ₀ = 0.0, obtenemos: paso 1 θ=-0.1086 (error 5.39 mHa), paso 2 θ=-0.1647 (1.41 mHa), paso 3 θ=-0.1935 (0.37 mHa).",
                                    en="Evaluating g = 0.5*(E(θ+π/2) - E(θ-π/2)) and updating θ ← θ - 0.6*g from θ₀ = 0.0 yields: step 1 θ=-0.1086 (5.39 mHa err), step 2 θ=-0.1647 (1.41 mHa), step 3 θ=-0.1935 (0.37 mHa).",
                                ),
                                equation=r"\theta_3 = -0.193517\text{ rad} \implies E(\theta_3) - E_0 = 0.3677\text{ mHa} < 1.6\text{ mHa}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Mínimo analítico θ* y cota variacional", en="Step 3 · Analytic minimum θ* and variational bound"),
                                explanation=BiText(
                                    es="Comprobamos que θ* = arctan(2*H₁₂/(H₁₁-H₂₂)) = -0.223537 rad reproduce E₀ con error < 1e-12 Ha y todas las iteraciones mantienen E(θ) ≥ E₀.",
                                    en="Confirm that θ* = arctan(2*H₁₂/(H₁₁-H₂₂)) = -0.223537 rad reproduces E₀ to < 1e-12 Ha and every iterate obeys E(θ) ≥ E₀.",
                                ),
                                equation=r"\theta^* = \arctan\!\left(\frac{2 H_{12}}{H_{11}-H_{22}}\right) = -0.223537\text{ rad} \implies E(\theta^*) = E_0",
                            ),
                        ],
                        result=BiText(
                            es="En 3 pasos de Parameter-Shift el error baja de 20.31 mHa (HF) a 0.37 mHa, superando con holgura la precisión química (1.6 mHa) y respetando siempre E(θ) ≥ E₀.",
                            en="Within 3 Parameter-Shift steps, energy error drops from 20.31 mHa (HF) down to 0.37 mHa, comfortably inside chemical accuracy (1.6 mHa) while strictly preserving E(θ) ≥ E₀.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
                            "H2 = SparsePauliOp.from_list([\n"
                            "    ('II', -1.0523732), ('IZ', 0.3979374), ('ZI', -0.3979374),\n"
                            "    ('ZZ', -0.0112801), ('XX', 0.1809312),\n"
                            "])\n"
                            "mat = H2.to_matrix()\n"
                            "e0_full = float(np.linalg.eigvalsh(mat)[0])\n"
                            "sub2x2 = mat[np.ix_([1, 2], [1, 2])]\n"
                            "e0_sub = float(np.linalg.eigvalsh(sub2x2)[0])\n"
                            "assert abs(e0_full - e0_sub) < 1e-12\n"
                            "assert len(H2.group_commuting(qubit_wise=True)) == 2\n\n"
                            "def vqe_energy(theta):\n"
                            "    qc = QuantumCircuit(2)\n"
                            "    qc.x(0)\n"
                            "    qc.ry(theta, 1)\n"
                            "    qc.cx(1, 0)\n"
                            "    return float(np.real(Statevector.from_instruction(qc).expectation_value(H2)))\n\n"
                            "theta = 0.0\n"
                            "trace = [('HF (step 0)', (vqe_energy(theta) - e0_full) * 1000.0)]\n"
                            "for step in range(1, 4):\n"
                            "    grad = 0.5 * (vqe_energy(theta + 0.5 * math.pi) - vqe_energy(theta - 0.5 * math.pi))\n"
                            "    theta = theta - 0.6 * grad\n"
                            "    e_cur = vqe_energy(theta)\n"
                            "    assert e_cur >= e0_full - 1e-12\n"
                            "    trace.append((f'Step {step}', (e_cur - e0_full) * 1000.0))\n\n"
                            "h11, h22, h12 = float(mat[1, 1].real), float(mat[2, 2].real), float(mat[1, 2].real)\n"
                            "theta_star = math.atan(2.0 * h12 / (h11 - h22))\n"
                            "assert abs(vqe_energy(theta_star) - e0_full) < 1e-12\n"
                            "assert trace[-1][1] < 1.6\n\n"
                            "print(f'Exact FCI/2x2 E0 = {e0_full:.6f} Ha, analytic theta* = {theta_star:.6f} rad')\n"
                            "for lbl, err_mha in trace:\n"
                            "    print(f'{lbl}: error = {err_mha:.4f} mHa')\n"
                            "chart = {\n"
                            "    'title': 'H2 VQE Error vs Exact FCI (mHa)',\n"
                            "    'labels': [lbl for lbl, _ in trace],\n"
                            "    'values': [round(err, 4) for _, err in trace],\n"
                            "}\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Supercomputación Cuántico-Céntrica (SQD): Cómo el Ruido Rompe VQE y Cómo Lo Repara la Recuperación de Configuraciones",
                        en="4. Quantum-Centric Supercomputing (SQD): How Noise Breaks VQE & Configuration Recovery",
                    ),
                    body=BiText(
                        es=(
                            "* **La paradoja variacional bajo ruido**: en un ordenador cuántico ideal, todo estado puro normalizado cumple $E(\\vec{\\theta}) \\ge E_0$. Sin embargo, en hardware real, la relajación térmica $T_1$, el ruido de lectura y la amplificación de varianza introducida por técnicas de mitigación de errores como **Zero-Noise Extrapolation (ZNE)** o **Probabilistic Error Cancellation (PEC)** pueden producir estimadores estadísticos individuales por debajo de $E_0$. Esta pérdida de cota variacional rigurosa impide certificar energías experimentales frente a referencias clásicas de estructura electrónica.\n"
                            "* **¿Por qué SQD (2024-2026) está superando a VQE puro entre 50 y 80+ qubits?**: en lugar de optimizar cientos de parámetros ruidosos ni evaluar $O(N^4)$ sumas de Pauli sobre el chip, el flujo **Sample-Based Quantum Diagonalization** (demostrado en $\\text{N}_2$ cc-pVDZ y cúmulos hierro-azufre `[2Fe-2S]` y `[4Fe-4S]` hasta 77 qubits) combina QPU y supercomputador clásico en cuatro pasos:\n"
                            "  1. Se prepara un circuito cuántico físicamente motivado (típicamente un ansatz LUCJ parametrizado desde amplitudes CCSD clásicas) y se muestrean millones de cadenas de bits en la base computacional $Z$.\n"
                            "  2. Muchos disparos llegan corrompidos por decaimiento $T_1$ ($|1\\rangle \\to |0\\rangle$), mostrando un número total de electrones inferior al físico ($N_\\uparrow$ o $N_\\downarrow$ incorrecto).\n"
                            "  3. En el clúster clásico (HPC), el bucle autoconsistente de **configuration recovery** parte de ocupaciones medias orbitales estimadas $\\bar{n}_p$, calcula probabilidades de volteo según la distancia respecto al sector físico correcto, repara probabilísticamente las muestras dañadas hacia el sector exacto $(N_\\uparrow, N_\\downarrow)$ y actualiza $\\bar{n}_p$ tras cada iteración hasta converger.\n"
                            "  4. Sobre subconjuntos muestreados (*batches*) de determinantes válidos $\\mathcal{S}$ así recuperados, un diagonalizador clásico de Davidson/CI construye y resuelve exactamente la proyección $H_{\\text{sub}} = P_{\\mathcal{S}} H P_{\\mathcal{S}}$. Al tratarse de una diagonalización exacta de Rayleigh-Ritz en un subespacio válido, **la cota variacional estricta $E_{\\text{SQD}} \\ge E_0$ queda matemáticamente restaurada** y el parámetro cuántico se reduce a hallar el soporte relevante de configuraciones electrónicas.\n"
                            "* **Puente hacia química tolerante a fallos**: mientras VQE y SQD extraen el máximo partido de los procesadores ruidosos actuales mediante circuitos poco profundos y acoplamiento estrecho con nodos HPC clásicos, cuando madure la corrección de errores cuánticos (QEC) a escala industrial, QPE sobre operadores de Qubitization tomará el relevo para obtener autoenergías con precisión certificada en tiempo polinomial sin bucles de optimización variacional no convexos ni explosión de mediciones $O(N^4)$."
                        ),
                        en=(
                            "* **The noisy variational paradox**: on an ideal quantum processor, every pure normalized state satisfies $E(\\vec{\\theta}) \\ge E_0$. On noisy hardware, however, $T_1$ amplitude damping, readout confusion, and variance inflation from quantum error mitigation techniques such as **Zero-Noise Extrapolation (ZNE)** or **Probabilistic Error Cancellation (PEC)** can scatter individual estimated energies below $E_0$, destroying the strict variational upper-bound guarantee needed to benchmark against classical electronic-structure solvers.\n"
                            "* **Why SQD (2024-2026) is outscaling pure VQE at 50-80+ qubits**: rather than running thousands of noisy optimizer steps or estimating $O(N^4)$ Pauli strings on quantum hardware, **Sample-Based Quantum Diagonalization** (demonstrated on cc-pVDZ $\\text{N}_2$ and `[2Fe-2S]` / `[4Fe-4S]` iron-sulfur clusters up to 77 qubits) couples a QPU with classical HPC in four self-consistent stages:\n"
                            "  1. Execute a chemically motivated circuit (typically an LUCJ ansatz initialized from classical CCSD amplitudes) and sample millions of bitstrings strictly in the computational $Z$ basis.\n"
                            "  2. Hardware $T_1$ decay ($|1\\rangle \\to |0\\rangle$) causes many bitstrings to arrive with missing electrons (violating $N_\\uparrow$ or $N_\\downarrow$ conservation).\n"
                            "  3. Classical HPC executes an iterative **configuration recovery** loop: starting from estimated average spin-orbital occupancies $\\bar{n}_p$, it computes bit-flip probabilities weighted by occupancy mismatch, probabilistically repairs corrupted shots back into the exact $(N_\\uparrow, N_\\downarrow)$ sector, and updates $\\bar{n}_p$ from the resulting eigenvector until self-consistent convergence.\n"
                            "  4. Across batched subsets of repaired valid determinants $\\mathcal{S}$, an exact HPC Davidson/CI eigensolver diagonalizes the projected subspace matrix $H_{\\text{sub}} = P_{\\mathcal{S}} H P_{\\mathcal{S}}$. Because this step solves a true Rayleigh-Ritz matrix inside a valid Fock subspace, **the strict variational bound $E_{\\text{SQD}} \\ge E_0$ is mathematically restored**, reducing the quantum processor's burden to discovering the dominant determinant support.\n"
                            "* **Bridge toward fault-tolerant chemistry**: while VQE and SQD extract maximum scientific value from present-day shallow-depth noisy quantum processors via tight hybrid coupling to classical HPC supercomputers, once fault-tolerant quantum error correction (QEC) matures at full industrial scale, QPE over Qubitization walk operators will take over to project certified molecular ground-state and excited-state energies in polynomial time for catalysis, batteries, and correlated materials without non-convex variational optimization loops or $O(N^4)$ Pauli readout overhead."
                        ),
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
                        misconception_tag="t1-t2-decoherence",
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
                            BiText(es="No, el principio de Rayleigh-Ritz garantiza E(θ) ≥ E₀ como cota superior", en="No, the Rayleigh-Ritz principle enforces E(θ) ≥ E₀ as an upper bound"),
                            BiText(es="Sí, cuando Parameter-Shift sobrepasa un paso largo cruza debajo de E₀", en="Yes, overshoot steps from Parameter-Shift temporarily cross below E₀"),
                            BiText(es="Sí, siempre que los electrones roten en superposición simétrica |+⟩", en="Yes, whenever electron spins align in symmetric |+⟩ superposition"),
                            BiText(es="Depende únicamente del mapeo: Bravyi-Kitaev da cotas inferiores a E₀", en="Depends purely on encoding: Bravyi-Kitaev gives lower bounds below E₀"),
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
                        es="Según el principio variacional de Rayleigh-Ritz, la energía E(θ) de cualquier estado normalizado de prueba |ψ(θ)⟩ cumple:",
                        en="By the Rayleigh-Ritz variational principle, the energy E(θ) of any normalized trial state |ψ(θ)⟩ obeys:",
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
                    misconception_tag="shot-noise",
                    tier2_prompt=BiText(
                        es="Si tu VQE devuelve un valor esperado ⟨ψ(θ)|H|ψ(θ)⟩ MENOR que la energía exacta FCI conocida E₀, ¿qué te indica inmediatamente?",
                        en="If a VQE run outputs expectation ⟨ψ(θ)|H|ψ(θ)⟩ BELOW the exact known ground energy E₀, what does that prove immediately?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Que has encontrado un sesgo de medición no físico o extrapolación/mitigación sobrecorregida (ningún estado puro viola E(θ) ≥ E₀)",
                            en="Shot noise bias, buggy Hamiltonian coefficients, or over-extrapolated QEM violated physical bounds (no normalized state has E < E₀)",
                        ),
                        BiText(
                            es="Que el ansatz UCCSD superó la exactitud química descubriendo un orbital molecular más profundo que FCI",
                            en="That the UCCSD ansatz outperformed Full CI diagonalization via quantum interference",
                        ),
                        BiText(
                            es="Que las compuertas CNOT introdujeron entrelazamiento constructivo más allá del espacio de Hilbert",
                            en="That two-qubit CNOT entanglement lowered energy below the smallest eigenvalue of H",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Al expandir |ψ⟩ = ∑ c_k |E_k⟩, ⟨H⟩ = ∑ |c_k|² E_k ≥ E₀ ∑ |c_k|² = E₀ siempre; caer por debajo de E₀ delata invariablemente un artefacto numérico o de QEM.",
                        en="Expanding |ψ⟩ in H's eigenbasis gives ∑|c_k|²E_k ≥ E₀; dropping below E₀ only happens via finite-shot or unmitigated estimation artifacts.",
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
                QuizQuestion(
                    id="q3-qwc-cliques",
                    prompt=BiText(
                        es="Dos cadenas de Pauli actúan sobre 2 qubits: P₁ = Z⊗I y P₂ = Z⊗Z. ¿Se pueden medir simultáneamente en el MISMO circuito de disparos (qubit-wise commuting / QWC)?",
                        en="Can two 2-qubit Pauli terms P₁ = Z⊗I and P₂ = Z⊗Z be estimated from the EXACT SAME measurement circuit shots (qubit-wise commuting)?",
                    ),
                    options=[
                        BiText(es="Sí: ambos usan Z o I por qubit, midiendo juntos en base Z", en="Yes: both have compatible Z/I per qubit in one Z-basis run"),
                        BiText(es="No, porque P₁ actúa en 1 qubit y P₂ en 2, exigiendo circuitos separados", en="No, differing weights force separate readout circuit batches"),
                        BiText(es="Únicamente si θ = 0 preparando la configuración pura Hartree-Fock", en="Only at θ = 0 preparing the pure Hartree-Fock determinant"),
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
                    misconception_tag="barren-plateau",
                    tier2_prompt=BiText(
                        es="¿Por qué colapsa exponencialmente la varianza del gradiente Var(∂_θ ⟨H⟩) en un Hardware-Efficient Ansatz profundo aleatorio frente a un ansatz químico?",
                        en="Why does gradient variance Var(∂_θ ⟨H⟩) collapse exponentially in a deep random Hardware-Efficient Ansatz compared to a chemically inspired ansatz?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque las rotaciones locales Ry cambian el Hamiltoniano molecular obligándolo a conmutar con la matriz identidad",
                            en="Because local Ry rotations alter the molecular Hamiltonian until it commutes with the identity matrix",
                        ),
                        BiText(
                            es="Porque medir en la base Z destruye siempre la coherencia de fase entre orbitales moleculares α y β",
                            en="Because computational Z-basis readout destroys phase coherence between α and β molecular orbitals",
                        ),
                        BiText(
                            es="Porque al aproximarse a un 2-diseño unitario en dimensión 2^n, las medias sobre Haar aplanan la varianza como O(2^-n)",
                            en="Because approaching a unitary 2-design across dimension 2^n concentrates Haar averages exponentially as O(2^-n)",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="Por el teorema de McClean et al., un ansatz aleatorio profundo muestrea el grupo unitario completo U(2^n), donde la varianza de gradientes de Pauli cae exponencialmente en n qubits.",
                        en="By McClean et al.'s barren-plateau theorem, deep random circuits approximate Haar 2-designs on U(2^n), shrinking gradient variance exponentially with qubit count n.",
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
            problem_set=[
                NumericQuestion(
                    id="num-chem-vqe-shots",
                    prompt=BiText(
                        es="Un Hamiltoniano molecular posee norma $L_1$ agrupada $\\Lambda = {lam}$ Ha y se requiere alcanzar error estadístico $\\varepsilon = {eps}$ Ha (precisión química). Según la cota óptima de Cauchy-Schwarz $N = (\\Lambda / \\varepsilon)^2$, ¿cuántos disparos totales $N$ exige una sola evaluación de energía?",
                        en="A molecular Hamiltonian has grouped Pauli $L_1$ norm $\\Lambda = {lam}$ Ha and requires statistical uncertainty $\\varepsilon = {eps}$ Ha (chemical accuracy). Under the Cauchy-Schwarz optimal shot budget $N = (\\Lambda / \\varepsilon)^2$, how many total shots $N$ are required per energy evaluation?",
                    ),
                    unit="shots",
                    numeric_answer=1000000.0,
                    tolerance=1.0,
                    formula_hint=BiText(
                        es="$N = (\\Lambda / \\varepsilon)^2$",
                        en="$N = (\\Lambda / \\varepsilon)^2$",
                    ),
                    explanation=BiText(
                        es="Dividiendo $\\Lambda = {lam}$ entre $\\varepsilon = {eps}$ y elevando al cuadrado se obtiene el presupuesto peor-caso de disparos con asignación proporcional $N_k^* \\propto |c_k|\\sigma_k$.",
                        en="Squaring $\\Lambda / \\varepsilon$ with $\\Lambda = {lam}$ and $\\varepsilon = {eps}$ yields the worst-case shot budget under optimal proportional allocation $N_k^* \\propto |c_k|\\sigma_k$.",
                    ),
                    misconception_tag="shot-noise",
                    variants=[
                        NumericVariant(params={"lam": 1.6, "eps": 0.0016}, numeric_answer=1000000.0),
                        NumericVariant(params={"lam": 3.2, "eps": 0.0016}, numeric_answer=4000000.0),
                        NumericVariant(params={"lam": 0.8, "eps": 0.0016}, numeric_answer=250000.0),
                    ],
                ),
                NumericQuestion(
                    id="num-chem-sqd-2x2",
                    prompt=BiText(
                        es="En el paso clásico HPC de SQD, el subespacio recuperado consta de 2 determinantes de Slater con matriz proyectada $H_{{\\text{{sub}}}} = \\begin{{pmatrix}} {h11} & {h12} \\\\ {h12} & {h22} \\end{{pmatrix}}$ Ha. Calcula la menor energía propia $E_0 = \\frac{{H_{{11}}+H_{{22}}}}{{2}} - \\sqrt{{\\left(\\frac{{H_{{11}}-H_{{22}}}}{{2}}\\right)^2 + H_{{12}}^2}}$.",
                        en="In the classical HPC stage of SQD, the recovered subspace spans 2 Slater determinants with projected matrix $H_{{\\text{{sub}}}} = \\begin{{pmatrix}} {h11} & {h12} \\\\ {h12} & {h22} \\end{{pmatrix}}$ Ha. Compute its lowest eigenvalue $E_0 = \\frac{{H_{{11}}+H_{{22}}}}{{2}} - \\sqrt{{\\left(\\frac{{H_{{11}}-H_{{22}}}}{{2}}\\right)^2 + H_{{12}}^2}}$.",
                    ),
                    unit="Ha",
                    numeric_answer=-2.0,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$E_0 = \\frac{{H_{{11}}+H_{{22}}}}{{2}} - \\sqrt{{\\left(\\frac{{H_{{11}}-H_{{22}}}}{{2}}\\right)^2 + H_{{12}}^2}}$",
                        en="$E_0 = \\frac{{H_{{11}}+H_{{22}}}}{{2}} - \\sqrt{{\\left(\\frac{{H_{{11}}-H_{{22}}}}{{2}}\\right)^2 + H_{{12}}^2}}$",
                    ),
                    explanation=BiText(
                        es="Diagonalizando la matriz simétrica $2\\times 2$, el acoplamiento fuera de la diagonal $H_{{12}} = {h12}$ mezcla ambos determinantes y reduce la energía por debajo del elemento diagonal mínimo $H_{{11}} = {h11}$.",
                        en="Diagonalizing the $2\\times 2$ symmetric matrix mixes both determinants via off-diagonal coupling $H_{{12}} = {h12}$, lowering ground energy below the bare diagonal $H_{{11}} = {h11}$.",
                    ),
                    variants=[
                        NumericVariant(params={"h11": -1.8, "h22": -0.2, "h12": 0.6}, numeric_answer=-2.0),
                        NumericVariant(params={"h11": -1.9, "h22": -0.5, "h12": 2.4}, numeric_answer=-3.7),
                        NumericVariant(params={"h11": -2.0, "h22": -0.4, "h12": 0.6}, numeric_answer=-2.2),
                    ],
                ),
                NumericQuestion(
                    id="num-chem-correlation-mha",
                    prompt=BiText(
                        es="Un cálculo de Hartree-Fock arroja $E_{{\\text{{HF}}}} = {ehf}$ Ha mientras que una simulación correlacionada exacta FCI obtiene $E_0 = {e0}$ Ha. Calcula la magnitud de la energía de correlación en mili-Hartrees: $\\Delta_{{\\text{{corr}}}} = (E_{{\\text{{HF}}}} - E_0) \\times 1000$.",
                        en="A Hartree-Fock calculation yields $E_{{\\text{{HF}}}} = {ehf}$ Ha whereas exact correlated FCI yields $E_0 = {e0}$ Ha. Compute the correlation energy magnitude in milli-Hartrees: $\\Delta_{{\\text{{corr}}}} = (E_{{\\text{{HF}}}} - E_0) \\times 1000$.",
                    ),
                    unit="mHa",
                    numeric_answer=20.3,
                    tolerance=0.2,
                    formula_hint=BiText(
                        es="$\\Delta_{{\\text{{corr}}}} = (E_{{\\text{{HF}}}} - E_0) \\times 1000$ mHa",
                        en="$\\Delta_{{\\text{{corr}}}} = (E_{{\\text{{HF}}}} - E_0) \\times 1000$ mHa",
                    ),
                    explanation=BiText(
                        es="La energía de correlación cuantifica la energía electrónica que Hartree-Fock de campo medio omite; un salto de {ehf} a {e0} Ha supera ampliamente el umbral químico de $1.6$ mHa.",
                        en="Correlation energy captures the electronic correlation omitted by mean-field Hartree-Fock; shifting from {ehf} to {e0} Ha far exceeds the $1.6$ mHa chemical-accuracy target.",
                    ),
                    variants=[
                        NumericVariant(params={"ehf": -1.837, "e0": -1.8573}, numeric_answer=20.3),
                        NumericVariant(params={"ehf": -75.420, "e0": -75.645}, numeric_answer=225.0),
                        NumericVariant(params={"ehf": -108.900, "e0": -109.250}, numeric_answer=350.0),
                    ],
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
