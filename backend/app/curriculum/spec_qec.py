"""Specialization 3: Quantum Error Correction (QEC) & Fault-Tolerant Quantum Computing (FTQC)."""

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
        es="El epicentro de la revolución 2025-2026: cómo proteger información cuántica continua sin medirla directamente, por qué el código completo mínimo mide 5 qubits y cómo escalar qLDPC y Magic States.",
        en="The heart of the 2025-2026 fault-tolerance revolution: stabilizer syndrome discretization, the Quantum Singleton bound ([[5,1,3]]), below-threshold Surface/qLDPC codes, decoders, and Magic State Cultivation.",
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
                es="Cómo discretizar errores continuos mediante paridades sin colapsar |ψ_L⟩, por qué 3 qubits ([3,1,3] / [[3,1,1]]) solo corrigen X, el código perfecto [[5,1,3]], CSS de Shor/Steane y propagación de fallos.",
                en="Discretizing continuous noise via parity syndromes without collapsing |ψ_L⟩, why 3-qubit codes ([3,1,3] / [[3,1,1]]) only fix X errors, the optimal [[5,1,3]] code, Shor/Steane CSS codes, and hook faults.",
            ),
            difficulty="intermediate",
            estimated_minutes=55,
            prerequisites=["qm-density-noise"],
            learning_objectives=[
                BiText(
                    es="Explicar cómo la medición de síndromes proyecta cualquier error continuo en errores discretos de Pauli {I, X, Y, Z} sin revelar las amplitudes lógicas.",
                    en="Explain how syndrome measurement discretizes arbitrary continuous errors into Pauli {I, X, Y, Z} faults without revealing logical amplitudes.",
                ),
                BiText(
                    es="Aplicar la Cota Cuántica de Singleton n - k ≥ 2(d - 1) y la cota de Hamming cuántica para distinguir [[3,1,1]] (d_X=3) del código mínimo completo [[5,1,3]] y Steane [[7,1,3]].",
                    en="Apply the Quantum Singleton Bound n - k ≥ 2(d - 1) and Quantum Hamming Bound to distinguish [[3,1,1]] (d_X=3) from minimal full code [[5,1,3]] and Steane [[7,1,3]].",
                ),
                BiText(
                    es="Verificar la condición de conmutación CSS H_X H_Z^T ≡ 0 (mod 2) y diagnosticar fallos de peso 2 y errores gancho (hook errors) en extracción secuencial de síndromes.",
                    en="Verify the CSS commutativity condition H_X H_Z^T ≡ 0 (mod 2) and diagnose weight-2 miscorrections and CNOT hook errors in sequential syndrome extraction.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Discretización de Errores, Repetición [3,1,3] / [[3,1,1]] y Cota Singleton",
                        en="1. Error Discretization, [3,1,3] / [[3,1,1]] Bit-Flip & Quantum Singleton Bound",
                    ),
                    body=BiText(
                        es=(
                            "A primera vista, corregir errores en un computador cuántico parece contradecir las leyes fundamentales de la mecánica cuántica. En primer lugar, el **Teorema de No-Clonación** prohíbe copiar un estado arbitrario $|\\psi\\rangle = \\alpha|0\\rangle + \\beta|1\\rangle$ hacia tres registros redundantes $|\\psi\\rangle^{\\otimes 3}$. En segundo lugar, medir directamente los qubits físicos colapsa la superposición coherente hacia $|0\\rangle$ o $|1\\rangle$, destruyendo precisamente la fase relativa y las amplitudes $(\\alpha, \\beta)$ que deseamos preservar. En tercer lugar, a diferencia de los bits clásicos que solo sufren inversiones discretas $0 \\leftrightarrow 1$, un qubit físico está expuesto a un continuo infinito de perturbaciones analógicas: rotaciones coherentes $\\exp(-i\\epsilon \\hat{n}\\cdot\\vec{\\sigma})$, deriva de frecuencia y acoplamientos entrelazados con el entorno térmico.\n\n"
                            "La salida elegante de la **Corrección de Errores Cuánticos (QEC)** consiste en sustituir la clonación por **entrelazamiento codificado** y la lectura directa por **medición colectiva de paridad**. Para proteger un único qubit lógico frente a errores bit-flip ($X$), mapeamos sus estados base a un subespacio bidimensional dentro de $\\mathcal{H} = (\\mathbb{C}^2)^{\\otimes 3}$:\n\n"
                            "$$|\\psi_L\\rangle = \\alpha|0_L\\rangle + \\beta|1_L\\rangle = \\alpha|000\\rangle + \\beta|111\\rangle$$\n\n"
                            "En lugar de leer cada qubit individual, acoplamos dos qubits auxiliares (**ancillas**) mediante compuertas CNOT para medir exclusivamente los operadores estabilizadores $S_1 = Z_0 Z_1$ y $S_2 = Z_1 Z_2$. Como $|000\\rangle$ y $|111\\rangle$ poseen ambos paridad par bajo $Z_0 Z_1$ y $Z_1 Z_2$, cualquier superposición arbitraria $\\alpha|000\\rangle + \\beta|111\\rangle$ es autoestado simultáneo con autovalor $(+1, +1)$. Si una rotación física continua $U(\\epsilon) = \\exp(-i\\epsilon X_0) = \\cos(\\epsilon)I - i\\sin(\\epsilon)X_0$ golpea al qubit $q_0$, el estado antes de medir es $\\cos(\\epsilon)|\\psi_L\\rangle - i\\sin(\\epsilon) X_0|\\psi_L\\rangle$. Al proyectar las ancillas sobre los autoespacios de $S_1$ y $S_2$, la función de onda colapsa estocásticamente a uno de dos sectores ortogonales: con probabilidad $\\cos^2(\\epsilon)$ obtenemos síndrome $(0, 0)$ y el estado queda restaurado exactamente a $|\\psi_L\\rangle$; con probabilidad $\\sin^2(\\epsilon)$ medimos síndrome $(1, 0)$ y el error continuo queda **discretizado** en un Pauli puro $X_0|\\psi_L\\rangle$, reversible al aplicar $X_0$ sin haber aprendido absolutamente nada sobre $(\\alpha, \\beta)$.\n\n"
                            "**Precision de notación e insuficiencia del código de 3 qubits:** aunque clásicamente este bloque recibe los parámetros `[3, 1, 3]` (3 bits físicos, 1 bit lógico, distancia 3), en el dominio cuántico su notación estricta es **$[[3, 1, 1]]$** porque su distancia frente a errores de bit es $d_X = 3$, pero su distancia frente a errores de fase es $d_Z = 1$. Un único error $Z_0$ mapea $|\\psi_L\\rangle \\mapsto \\alpha|000\\rangle - \\beta|111\\rangle = Z_L|\\psi_L\\rangle$, conmutando con $Z_0 Z_1$ y $Z_1 Z_2$, por lo que pasa totalmente inadvertido como un error lógico silencioso. Para corregir *cualquier* error arbitrario de un solo qubit ($X$, $Y = iXZ$ o $Z$, es decir distancia total $d = 3$), necesitamos satisfacer las dos cotas fundamentales de empaquetamiento cuántico. La **Cota Cuántica de Singleton** (Knill-Laflamme) exige $n - k \\ge 2(d - 1)$: para $k=1$ y $d=3$ obliga a $n \\ge 5$ qubits físicos, límite saturado exactamente por el célebre **código perfecto `[[5,1,3]]`** de Laflamme et al. (1996). De forma complementaria, la **Cota Cuántica de Hamming** para códigos no degenerados que corrigen $t = \\lfloor (d-1)/2 \\rfloor$ errores establece $\\sum_{j=0}^{t} \\binom{n}{j} 3^j \\le 2^{n-k}$, verificando para $k=1, t=1$ que $1 + 3n \\le 2^{n-1}$ solo se cumple a partir de $n = 5$ ($1 + 15 = 16 = 2^4$)."
                        ),
                        en=(
                            "At first glance, correcting errors in a quantum computer appears to violate the bedrock rules of quantum mechanics. First, the **No-Cloning Theorem** forbids copying an unknown superposition $|\\psi\\rangle = \\alpha|0\\rangle + \\beta|1\\rangle$ into three redundant registers $|\\psi\\rangle^{\\otimes 3}$. Second, directly reading out individual physical qubits collapses coherence onto $|0\\rangle$ or $|1\\rangle$, destroying the exact amplitudes $(\\alpha, \\beta)$ and relative phase we want to protect. Third, unlike classical bits that only suffer discrete $0 \\leftrightarrow 1$ flips, physical qubits experience a continuous spectrum of analog perturbations: coherent over-rotations $\\exp(-i\\epsilon \\hat{n}\\cdot\\vec{\\sigma})$, frequency drift, and entangling bath interactions.\n\n"
                            "**Quantum Error Correction (QEC)** resolves all three obstacles by replacing cloning with **encoded entanglement** and single-qubit readout with **collective parity measurements**. To shield one logical qubit against bit-flip ($X$) errors, we embed it into a two-dimensional codespace inside $\\mathcal{H} = (\\mathbb{C}^2)^{\\otimes 3}$:\n\n"
                            "$$|\\psi_L\\rangle = \\alpha|0_L\\rangle + \\beta|1_L\\rangle = \\alpha|000\\rangle + \\beta|111\\rangle$$\n\n"
                            "Rather than measuring data qubits individually, we couple two auxiliary **ancilla** qubits via CNOT gates to extract solely the parity stabilizers $S_1 = Z_0 Z_1$ and $S_2 = Z_1 Z_2$. Because $|000\\rangle$ and $|111\\rangle$ both carry $+1$ eigenvalue under $Z_0 Z_1$ and $Z_1 Z_2$, every logical superposition $\\alpha|000\\rangle + \\beta|111\\rangle$ resides cleanly in their joint $+1$ eigenspace. Now suppose a continuous coherent rotation $U(\\epsilon) = \\exp(-i\\epsilon X_0) = \\cos(\\epsilon)I - i\\sin(\\epsilon)X_0$ strikes qubit $q_0$, leaving $\\cos(\\epsilon)|\\psi_L\\rangle - i\\sin(\\epsilon) X_0|\\psi_L\\rangle$. Measuring the ancillas projects onto orthogonal syndrome sectors: with probability $\\cos^2(\\epsilon)$ we observe syndrome $(0, 0)$ and project straight back to $|\\psi_L\\rangle$; with probability $\\sin^2(\\epsilon)$ we observe syndrome $(1, 0)$ and **discretize** the continuous drift into a pure Pauli $X_0|\\psi_L\\rangle$, which an $X_0$ recovery gate reverses without ever learning $(\\alpha, \\beta)$.\n\n"
                            "**Crucial notation precision and the 3-qubit limit:** while classically a `[3, 1, 3]` repetition code has distance 3, as a quantum code it is strictly **`[[3, 1, 1]]`** ($d_X = 3$, $d_Z = 1$). A single phase error $Z_0$ maps $|\\psi_L\\rangle \\mapsto \\alpha|000\\rangle - \\beta|111\\rangle = Z_L|\\psi_L\\rangle$, commuting with both $Z_0 Z_1$ and $Z_1 Z_2$ and propagating silently as an undetectable logical phase flip. To correct *arbitrary* single-qubit Pauli errors ($X$, $Y = iXZ$, and $Z$, i.e., full quantum distance $d = 3$), any stabilizer code must satisfy two fundamental packing limits. The **Quantum Singleton Bound** (Knill-Laflamme) requires $n - k \\ge 2(d - 1)$, forcing $n \\ge 5$ physical qubits for $k = 1, d = 3$, a bound tightly saturated by Laflamme's **perfect `[[5,1,3]]` code** (1996). Equivalently, the non-degenerate **Quantum Hamming Bound** $\\sum_{j=0}^{t} \\binom{n}{j} 3^j \\le 2^{n-k}$ for $t = \\lfloor (d-1)/2 \\rfloor = 1$ yields $1 + 3n \\le 2^{n-1}$, which fails for $n=3$ ($10 > 4$) and $n=4$ ($13 > 8$) before hitting exact equality at $n=5$ ($16 = 16$)."
                        ),
                    ),
                    equations=[
                        r"[[n, k, d]] \implies n - k \ge 2(d - 1) \;\; (\text{Cota Cuántica de Singleton: } d=3,\, k=1 \Rightarrow n_{\min}=5)",
                        r"\sum_{j=0}^{t} \binom{n}{j} 3^j \le 2^{n-k}, \qquad t = \left\lfloor \frac{d - 1}{2} \right\rfloor \quad ([[5,1,3]],\; [[7,1,3]],\; [[9,1,3]])",
                    ],
                    callout=BiText(
                        es="Clave conceptual: medir estabilizadores proyecta un canal continuo de Kraus E(ρ) = ∑ K_a ρ K_a† al expandirse cada K_a en la base completa de Pauli {I, X, Y, Z}⊗ⁿ. Al leer el síndrome, las interferencias cruzadas entre sectores de síndrome distinto se anulan.",
                        en="Core insight: stabilizer projection discretizes any continuous Kraus channel E(ρ) = ∑ K_a ρ K_a† by expanding each K_a in the Pauli basis {I, X, Y, Z}⊗ⁿ. Reading the syndrome decoheres cross-terms between distinct syndrome sectors.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-stab-commute",
                        prompt=BiText(
                            es="Comprueba antes de seguir: dos operadores de Pauli de n qubits S₁ y S₂ solo pueden medirse simultáneamente sin perturbarse si conmutan ([S₁, S₂]=0), es decir si anticonmutan en un número PAR de posiciones. ¿Conmutan X⊗X⊗I y Z⊗Z⊗I?",
                            en="Quick Check: two n-qubit Pauli stabilizers S₁, S₂ commute iff they differ (anticommute) on an EVEN number of qubits. Do X⊗X⊗I and Z⊗Z⊗I commute?",
                        ),
                        options=[
                            BiText(es="Sí: anticonmutan en 2 qubits (q₀ y q₁, par), así que conmutan (+1)", en="Yes: they anticommute on 2 qubits (even: q₀, q₁), so overall they commute"),
                            BiText(es="No, porque los operadores X y Z nunca conmutan entre sí sobre un solo qubit", en="No, because X and Z fail to commute individually on single qubits"),
                            BiText(es="Solo al preparar inicialmente ambos registros en el estado |000⟩ puro", en="Only whenever the input register begins in pure separable |000⟩ state"),
                        ],
                        correct_index=0,
                        explanation=BiText(
                            es="(X⊗X)(Z⊗Z) = (XZ)⊗(XZ) = (−ZX)⊗(−ZX) = (+1)(Z⊗Z)(X⊗X). Por eso las plaquetas X y Z de Steane y del Surface Code comparten siempre 0, 2 o 4 qubits.",
                            en="Two minus signs cancel: (−1)² = +1! That is why valid CSS X and Z stabilizers must always overlap on an EVEN number of qubits.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Formalismo Estabilizador y Códigos CSS: Shor [[9,1,3]] y Steane [[7,1,3]]",
                        en="2. Stabilizer Formalism & CSS Codes: Shor [[9,1,3]] & Steane [[7,1,3]]",
                    ),
                    body=BiText(
                        es=(
                            "El marco algebraico introducido por Daniel Gottesman (1997) describe cualquier código estabilizador $[[n, k, d]]$ no por una lista exponencial de vectores en $\\mathbb{C}^{2^n}$, sino mediante un subgrupo abeliano $\\mathcal{S} = \\langle g_1, g_2, \\dots, g_{n-k} \\rangle$ del grupo de Pauli $\\mathcal{G}_n = \\{\\pm 1, \\pm i\\} \\times \\{I, X, Y, Z\\}^{\\otimes n}$ tal que $-I^{\\otimes n} \\notin \\mathcal{S}$. El **espacio de código** $\\mathcal{C}$ se define como el subespacio común de autovalor $+1$ para todo generador: $\\mathcal{C} = \\{|\\psi\\rangle \\in (\\mathbb{C}^2)^{\\otimes n} : g_i|\\psi\\rangle = |\\psi\\rangle,\\; \\forall i\\}$. Dado que cada generador independiente divide a la mitad la dimensión del espacio de Hilbert, imponiendo $n - k$ restricciones independientes obtenemos $\\dim(\\mathcal{C}) = 2^{n - (n-k)} = 2^k$, alojando exactamente $k$ qubits lógicos. Los operadores que conmutan con todo $\\mathcal{S}$ constituyen el normalizador $\\mathcal{N}(\\mathcal{S})$; los elementos no triviales de $\\mathcal{N}(\\mathcal{S}) \\setminus \\mathcal{S}$ implementan los operadores lógicos $(\\bar{X}_j, \\bar{Z}_j)$, y la **distancia** $d$ del código es el peso mínimo (número de posiciones distintas de $I$) de cualquier operador en $\\mathcal{N}(\\mathcal{S}) \\setminus \\mathcal{S}$.\n\n"
                            "Una subfamilia de enorme importancia práctica son los **códigos CSS (Calderbank-Shor-Steane)**, en los cuales los generadores estabilizadores se separan limpiamente en chequeos puramente tipo $X$ (que detectan errores $Z$) y chequeos puramente tipo $Z$ (que detectan errores $X$). Tomando dos códigos lineales binarios clásicos $C_1$ ($[n, k_1, d_1]$) y $C_2$ ($[n, k_2, d_2]$) tales que $C_2^\\perp \\subseteq C_1$, sus matrices de verificación de paridad satisfacen la condición de ortogonalidad módulo 2:\n\n"
                            "$$H_X H_Z^T \\equiv 0 \\pmod 2$$\n\n"
                            "Esta identidad garantiza algebraicamente que cada fila $i$ de $H_X$ y cada fila $j$ de $H_Z$ coinciden en un número par de posiciones, asegurando $[S_i^X, S_j^Z] = 0$. El número de qubits lógicos codificados vale $k = n - \\operatorname{rank}_2(H_X) - \\operatorname{rank}_2(H_Z) = k_1 + k_2 - n$.\n\n"
                            "**Shor `[[9,1,3]]` vs. Steane `[[7,1,3]]`:** el código histórico de Peter Shor (1995) concatena un código de repetición de 3 qubits contra fase ($|+_L\\rangle \\leftrightarrow |-_L\\rangle$) en la capa exterior con tres bloques de repetición contra bit-flip en la capa interior, usando 9 qubits y 8 generadores (seis pares $Z_a Z_b$ y dos sextetas $X^{\\otimes 6}$). Es un código **degenerado**: errores distintos como $Z_0$ y $Z_1$ comparten el mismo síndrome porque su producto $Z_0 Z_1$ pertenece al estabilizador y actúa como identidad lógica. Por el contrario, el código de **Steane `[[7,1,3]]`** construye ambos sectores a partir del código clásico autodual-contenido de Hamming $[7, 4, 3]$ ($C^\\perp = [7, 3, 4] \\subset C$). Sus palabras base lógicas $|0_L\\rangle$ y $|1_L\\rangle$ son superposiciones uniformes de las 8 palabras pares y las 8 palabras impares del código $[7, 3, 4]$ respectivamente. Al ser simétrico en $X/Z$ y doblemente par (pesos múltiplos de 4 en todo estabilizador), Steane admite **compuertas Clifford transversales completas**: aplicar $\\bar{H} = H^{\\otimes 7}$, $\\bar{S} = (S^\\dagger)^{\\otimes 7}$ y $\\overline{\\text{CNOT}} = \\text{CNOT}^{\\otimes 7}$ ejecuta la operación lógica correspondiente bit a bit sin acoplar qubits dentro del mismo bloque, impidiendo que un fallo físico único se multiplique dentro del código."
                        ),
                        en=(
                            "The stabilizer formalism introduced by Daniel Gottesman (1997) characterizes an $[[n, k, d]]$ quantum error-correcting code not through exponentially large statevectors in $\\mathbb{C}^{2^n}$, but through an abelian subgroup $\\mathcal{S} = \\langle g_1, g_2, \\dots, g_{n-k} \\rangle$ of the $n$-qubit Pauli group $\\mathcal{G}_n = \\{\\pm 1, \\pm i\\} \\times \\{I, X, Y, Z\\}^{\\otimes n}$ satisfying $-I^{\\otimes n} \\notin \\mathcal{S}$. The **codespace** $\\mathcal{C}$ is defined as the simultaneous $+1$ eigenspace of all stabilizer generators: $\\mathcal{C} = \\{|\\psi\\rangle \\in (\\mathbb{C}^2)^{\\otimes n} : g_i|\\psi\\rangle = |\\psi\\rangle,\\; \\forall i\\}$. Because each independent generator halves the Hilbert-space dimension, imposing $n - k$ independent parity checks leaves $\\dim(\\mathcal{C}) = 2^{n-(n-k)} = 2^k$, encoding exactly $k$ logical qubits. Operators commuting with every element of $\\mathcal{S}$ form the normalizer $\\mathcal{N}(\\mathcal{S})$; non-trivial cosets in $\\mathcal{N}(\\mathcal{S}) \\setminus \\mathcal{S}$ implement the logical Pauli operators $(\\bar{X}_j, \\bar{Z}_j)$, and the **code distance** $d$ equals the minimum Pauli weight (number of non-identity sites) of any operator in $\\mathcal{N}(\\mathcal{S}) \\setminus \\mathcal{S}$.\n\n"
                            "A cornerstone subfamily of enormous practical importance is **CSS codes (Calderbank-Shor-Steane)**, which cleanly partition stabilizer generators into pure $X$-type checks (detecting $Z$ phase errors) and pure $Z$-type checks (detecting $X$ bit-flip errors). Choosing two classical binary linear codes $C_1$ ($[n, k_1, d_1]$) and $C_2$ ($[n, k_2, d_2]$) obeying the dual containment condition $C_2^\\perp \\subseteq C_1$, their parity-check matrices satisfy the binary orthogonality equation modulo 2:\n\n"
                            "$$H_X H_Z^T \\equiv 0 \\pmod 2$$\n\n"
                            "This algebraic identity guarantees that every row of $H_X$ and every row of $H_Z$ overlap on an even number of physical qubits, forcing $[S_i^X, S_j^Z] = 0$. The resulting number of encoded logical qubits equals $k = n - \\operatorname{rank}_2(H_X) - \\operatorname{rank}_2(H_Z) = k_1 + k_2 - n$.\n\n"
                            "**Shor `[[9,1,3]]` vs. Steane `[[7,1,3]]`:** Peter Shor's historic 9-qubit code (1995) concatenates an outer 3-qubit phase-flip code ($|+_L\\rangle \\leftrightarrow |-_L\\rangle$) with three inner 3-qubit bit-flip blocks using six weight-2 $Z$-checks ($Z_a Z_b$) and two weight-6 $X$-checks ($X^{\\otimes 6}$). It is inherently **degenerate**: distinct physical faults such as $Z_0$ and $Z_1$ trigger identical syndromes because their product $Z_0 Z_1 \\in \\mathcal{S}$ acts as the logical identity on the codespace. By contrast, **Steane's `[[7,1,3]]` code** derives both sectors symmetrically from the self-orthogonal classical Hamming $[7, 4, 3]$ code ($C^\\perp = [7, 3, 4] \\subset C$). Its logical $|0_L\\rangle$ and $|1_L\\rangle$ basis codewords are uniform superpositions over the 8 even-weight and 8 odd-weight codewords of $[7,3,4]$, respectively. Because Steane is $X/Z$-symmetric and doubly even (every stabilizer generator has weight divisible by 4), it supports **full transversal logical Clifford gates**: applying $\\bar{H} = H^{\\otimes 7}$, $\\bar{S} = (S^\\dagger)^{\\otimes 7}$, and $\\overline{\\text{CNOT}} = \\text{CNOT}^{\\otimes 7}$ bitwise across blocks executes logical operations without coupling qubits within the same block, preventing any single physical gate fault from propagating into a multi-qubit error inside one code block."
                        ),
                    ),
                    equations=[
                        r"H_X H_Z^T \equiv 0 \pmod 2 \implies [S_i^X, S_j^Z] = 0, \qquad k = n - \operatorname{rank}_2(H_X) - \operatorname{rank}_2(H_Z)",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Condiciones de Knill-Laflamme, Cota Singleton y Ortogonalidad CSS",
                            en="Formal Proof · Knill-Laflamme Conditions, Quantum Singleton Bound & CSS Commutativity",
                        ),
                        summary=BiText(
                            es="Cómo las condiciones algebraicas de corregibilidad implican n - k >= 2(d - 1), por qué n = 5 es el mínimo absoluto para d = 3 y por qué H_X H_Z^T ≡ 0 (mod 2) garantiza la conmutación CSS.",
                            en="How Knill-Laflamme error-correction conditions enforce n - k >= 2(d - 1), why n = 5 is minimal for d = 3, and how H_X H_Z^T ≡ 0 (mod 2) proves CSS commutativity.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Condiciones de Knill-Laflamme y subespacios ortogonales", en="Step 1 · Knill-Laflamme conditions and syndrome subspace packing"),
                                explanation=BiText(
                                    es="Un conjunto de errores {E_a} es corregible si y solo si P_C E_a† E_b P_C = C_{ab} P_C, donde C es hermítica e independiente del estado lógico. Para errores no degenerados de peso <= t con k=1 qubit lógico, los 1 + ∑_{j=1}^t C(n,j) 3^j subespacios de dimensión 2^k deben caber ortogonalmente en 2^n, dando 1 + 3n <= 2^{n-1} para t=1.",
                                    en="An error set {E_a} is correctable iff P_C E_a† E_b P_C = C_{ab} P_C for Hermitian matrix C independent of logical state. For non-degenerate weight <= t faults with k logical qubits, the 1 + ∑_{j=1}^t C(n,j) 3^j disjoint 2^k-dimensional subspaces must pack inside 2^n, giving 1 + 3n <= 2^{n-1} at k=1, t=1.",
                                ),
                                equation=r"P_{\mathcal{C}} E_a^\dagger E_b P_{\mathcal{C}} = C_{ab} P_{\mathcal{C}}, \qquad \sum_{j=0}^{t} \binom{n}{j} 3^j \le 2^{n-k}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Cota Cuántica de Singleton vía borrado bipartito", en="Step 2 · Quantum Singleton Bound via bipartite erasure splitting"),
                                explanation=BiText(
                                    es="Purificamos el estado lógico máximamente mixto con una referencia M de k qubits y particionamos los n qubits de datos en A (d-1 qubits), B (d-1 qubits) y R (n - 2(d-1) restantes). Al corregir d-1 borrados localizados, ni A ni B tienen información mutua con M (S(MA)=S(M)+S(A), S(MB)=S(M)+S(B)). Por pureza global S(MA)=S(BR)<=S(B)+S(R) y S(MB)=S(AR)<=S(A)+S(R); sumando ambas desigualdades se cancela S(A)+S(B) y queda 2S(M) <= 2S(R), es decir k <= n - 2(d-1).",
                                    en="Purify the maximally mixed logical state using a k-qubit reference M and partition the n physical qubits into A (d-1), B (d-1), and R (remaining n - 2(d-1)). Because any d-1 erasures are recoverable, neither A nor B carries mutual information with M, so S(MA)=S(M)+S(A) and S(MB)=S(M)+S(B). Global purity gives S(MA)=S(BR)<=S(B)+S(R) and S(MB)=S(AR)<=S(A)+S(R); adding both cancels S(A)+S(B) to yield 2S(M) <= 2S(R), hence k <= n - 2(d-1).",
                                ),
                                equation=r"n - k \ge 2(d - 1) \quad \overset{k=1,\, d=3}{\Longrightarrow} \quad n \ge 1 + 2(2) = 5",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Conmutación de generadores CSS desde H_X H_Z^T ≡ 0 (mod 2)", en="Step 3 · CSS stabilizer commutativity from H_X H_Z^T ≡ 0 (mod 2)"),
                                explanation=BiText(
                                    es="Sean x_i la fila i de H_X (soporte del chequeo X_i = ∏_m X_m^{x_{im}}) y z_j la fila j de H_Z (soporte de Z_j = ∏_m Z_m^{z_{jm}}). Como X_m Z_m = (-1) Z_m X_m, intercambiar ambos productos acumula un factor (-1)^{x_i · z_j}, que vale +1 si y solo si x_i · z_j ≡ 0 (mod 2).",
                                    en="Let row x_i of H_X define X_i = ∏_m X_m^{x_{im}} and row z_j of H_Z define Z_j = ∏_m Z_m^{z_{jm}}. Since X_m Z_m = (-1) Z_m X_m on shared sites and commutes elsewhere, commuting X_i past Z_j multiplies by (-1)^{x_i · z_j}, which equals +1 iff x_i · z_j ≡ 0 (mod 2).",
                                ),
                                equation=r"X_i Z_j = (-1)^{\sum_m x_{im} z_{jm}} Z_j X_i \implies [X_i, Z_j] = 0 \iff (H_X H_Z^T)_{ij} \equiv 0 \pmod 2",
                            ),
                        ],
                        takeaway=BiText(
                            es="Singleton (n - k >= 2(d-1)) y Hamming establecen que n = 5 es el código cuántico completo más pequeño con d=3, mientras la condición binaria H_X H_Z^T = 0 (mod 2) reduce el diseño de códigos CSS a álgebra lineal sobre F_2.",
                            en="Singleton (n - k >= 2(d-1)) and Hamming prove n = 5 is the smallest full d=3 quantum code, while binary orthogonality H_X H_Z^T = 0 (mod 2) reduces CSS code design to F_2 linear algebra.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Numérico y Código: Síndromes Bit-Flip [[3,1,1]] (d_X=3), Steane [[7,1,3]] y Stim",
                        en="3. Worked Numerical Example: [[3,1,1]] (d_X=3) & Steane [[7,1,3]] Syndromes with Stim",
                    ),
                    body=BiText(
                        es=(
                            "Analicemos paso a paso la tabla exacta de síndromes del código de repetición bit-flip (clásico `[3,1,3]` / cuántico **`[[3,1,1]]`** con $d_X = 3, d_Z = 1$, recordando que el código cuántico completo mínimo con $d=3$ es `[[5,1,3]]` por Singleton). Con generadores $S_1 = Z_0 Z_1$ y $S_2 = Z_1 Z_2$, la matriz de chequeo es $H_Z = \\begin{pmatrix} 1 & 1 & 0 \\\\ 0 & 1 & 1 \\end{pmatrix}$:\n"
                            "* Sin error ($III$): $(+1, +1) \\to$ síndrome binario `(0, 0)` $\\implies$ sin corrección.\n"
                            "* Error $X_0$ en $q_0$: anticonmuta solo con $Z_0 Z_1$ $\\implies$ síndrome `(1, 0)` $\\implies$ aplicar $X_0$.\n"
                            "* Error $X_1$ en $q_1$: anticonmuta con **ambos** $Z_0 Z_1$ y $Z_1 Z_2$ $\\implies$ síndrome `(1, 1)` $\\implies$ aplicar $X_1$.\n"
                            "* Error $X_2$ en $q_2$: anticonmuta solo con $Z_1 Z_2$ $\\implies$ síndrome `(0, 1)` $\\implies$ aplicar $X_2$.\n\n"
                            "En **Steane `[[7,1,3]]`**, empleamos la matriz de paridad $H$ de Hamming $[7, 4, 3]$ de $3 \\times 7$ tanto para $H_X = H$ como para $H_Z = H$. Observa la ingeniosa indexación binaria de sus columnas: la columna $q \\in \\{0, \\dots, 6\\}$ representa en binario el entero $q + 1 \\in \\{1, \\dots, 7\\}$ (con el bit menos significativo arriba). Por ejemplo, un fallo de fase $Z_4$ en el qubit `q4` (columna 5, binario `101`) produce el síndrome $X$ igual a `(1, 0, 1)`, cuyo valor binario $1\\cdot 1 + 0\\cdot 2 + 1\\cdot 4 = 5$ identifica inmediatamente al qubit $5 - 1 = 4$ (`q4`)! De forma análoga, un bit-flip $X_2$ en `q2` (columna 3, binario `110` de arriba abajo) dispara el síndrome $Z$ `(1, 1, 0)` ($1 + 2 = 3 \\to q_2$). Las $2^3 - 1 = 7$ combinaciones no nulas de 3 bits quedan saturadas de forma biyectiva para cada qubit individual, y como toda fila de $H$ tiene peso 4 (par) y cada par de filas se solapa en exactamente 2 columnas, $H H^T \\equiv 0 \\pmod 2$ se cumple automáticamente."
                        ),
                        en=(
                            "Let us trace step by step the exact syndrome table for the 3-qubit bit-flip repetition code (classical `[3,1,3]` / quantum **`[[3,1,1]]`** with $d_X=3, d_Z=1$; remember that a full $d=3$ quantum code correcting arbitrary $X, Y, Z$ faults requires at least `[[5,1,3]]` by the Singleton Bound!). With stabilizer generators $S_1 = Z_0 Z_1$ and $S_2 = Z_1 Z_2$, the binary parity-check matrix is $H_Z = \\begin{pmatrix} 1 & 1 & 0 \\\\ 0 & 1 & 1 \\end{pmatrix}$:\n"
                            "* No fault ($III$): eigenvalues $(+1, +1) \\to$ binary syndrome `(0, 0)` $\\implies$ apply no recovery.\n"
                            "* Fault $X_0$ on $q_0$: anticommutes only with $Z_0 Z_1$ $\\implies$ syndrome `(1, 0)` $\\implies$ apply recovery $X_0$.\n"
                            "* Fault $X_1$ on $q_1$: anticommutes with **both** $Z_0 Z_1$ and $Z_1 Z_2$ $\\implies$ syndrome `(1, 1)` $\\implies$ apply recovery $X_1$.\n"
                            "* Fault $X_2$ on $q_2$: anticommutes only with $Z_1 Z_2$ $\\implies$ syndrome `(0, 1)` $\\implies$ apply recovery $X_2$.\n\n"
                            "In **Steane `[[7,1,3]]`**, Hamming's $3 \\times 7$ parity-check matrix $H$ serves symmetrically as both $H_X = H$ and $H_Z = H$. Observe the clever binary column indexing: column $q \\in \\{0, \\dots, 6\\}$ encodes the binary expansion of the integer $q + 1 \\in \\{1, \\dots, 7\\}$ (with the least significant bit at the top). Consequently, a single phase fault $Z_4$ on qubit `q4` (the 5th column, binary `101`) triggers $X$-syndrome `(1, 0, 1)`, whose binary integer value $1\\cdot 1 + 0\\cdot 2 + 1\\cdot 4 = 5$ immediately pins target qubit $5 - 1 = 4$ (`q4`)! Likewise, a single bit-flip $X_2$ on `q2` (3rd column, binary `110` from top to bottom) triggers $Z$-syndrome `(1, 1, 0)` ($1 + 2 = 3 \\to q_2$). All $2^3 - 1 = 7$ non-zero 3-bit syndromes are exhausted bijectively across the 7 individual data qubits, while every row of $H$ has even weight 4 and every pair of rows overlaps on exactly 2 columns, guaranteeing $H H^T \\equiv 0 \\pmod 2$ automatically."
                        ),
                    ),
                    equations=[
                        r"H_{\text{Steane}} = \begin{pmatrix} 1 & 0 & 1 & 0 & 1 & 0 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 & 1 & 1 & 1 \end{pmatrix}, \quad H_{\text{Steane}} H_{\text{Steane}}^T \equiv 0 \pmod 2",
                    ],
                    code_example=(
                        "import numpy as np\n\n"
                        "# Steane [[7, 1, 3]] CSS parity check matrix H (cols 1..7 in binary)\n"
                        "H = np.array([\n"
                        "    [1, 0, 1, 0, 1, 0, 1],\n"
                        "    [0, 1, 1, 0, 0, 1, 1],\n"
                        "    [0, 0, 0, 1, 1, 1, 1],\n"
                        "], dtype=int)\n"
                        "print('CSS orthogonality H @ H.T mod 2 == 0?:', np.all((H @ H.T) % 2 == 0))\n"
                        "for q in range(7):\n"
                        "    err = np.zeros(7, dtype=int)\n"
                        "    err[q] = 1\n"
                        "    syn = (H @ err) % 2\n"
                        "    print(f'Fault on q{q} -> 3-bit syndrome = {syn.tolist()} (binary val {syn[0] + 2*syn[1] + 4*syn[2]})')\n"
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Extracción de Síndromes en Stim, Ortogonalidad CSS de Steane y Memoria Ruidosa",
                            en="Worked Example · Stim Syndrome Extraction, Steane CSS Verification & Noisy Repetition Memory",
                        ),
                        problem=BiText(
                            es="Verifica algebraicamente la matriz CSS de Steane [[7,1,3]], simula en `stim.TableauSimulator` el circuito `bit_flip_qec` (inyectando $X_1$ y restaurando $|+_L\\rangle$) y evalúa con `pymatching` la tasa de error lógico de una memoria de repetición ruidosa a $p = 0.005$.",
                            en="Algebraically verify Steane [[7,1,3]] CSS orthogonality, simulate the `bit_flip_qec` syndrome circuit in `stim.TableauSimulator` (injecting $X_1$ and restoring $|+_L\\rangle$), and benchmark a noisy `stim` + `pymatching` repetition memory at $p = 0.005$.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Verificación CSS de Steane [[7,1,3]] y tabla [[3,1,1]]", en="Step 1 · Steane [[7,1,3]] CSS orthogonality & [[3,1,1]] lookup"),
                                explanation=BiText(
                                    es="Evaluamos H_Steane @ H_Steane^T mod 2 == 0 y comprobamos que cada columna de H_Steane codifica en binario su índice 1..7, mientras H_Z del bloque [[3,1,1]] distingue X_0 -> (1,0), X_1 -> (1,1), X_2 -> (0,1).",
                                    en="Check H_Steane @ H_Steane^T mod 2 == 0 and confirm each Steane column encodes its 1..7 binary index while [[3,1,1]] H_Z maps X_0 -> (1,0), X_1 -> (1,1), X_2 -> (0,1).",
                                ),
                                equation=r"H_Z = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix}, \quad H_{\text{Steane}} H_{\text{Steane}}^T \equiv 0 \pmod 2",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Extracción de síndrome sin colapso en TableauSimulator", en="Step 2 · Non-destructive syndrome readout in Stim TableauSimulator"),
                                explanation=BiText(
                                    es="Preparamos |+_L⟩ = (|000⟩+|111⟩)/√2, inyectamos X_1, acoplamos ancillas q3, q4 mediante CNOTs para medir Z_0 Z_1 y Z_1 Z_2 obteniendo (1, 1), aplicamos recuperación X_1 y verificamos que ⟨X_L⟩ = +1 y ⟨Z_0 Z_1⟩ = +1 sin destruir la coherencia lógica.",
                                    en="Prepare |+_L⟩ = (|000⟩+|111⟩)/√2, inject X_1, couple ancillas q3, q4 via CNOTs to measure Z_0 Z_1 and Z_1 Z_2 yielding (1, 1), apply recovery X_1, and verify ⟨X_L⟩ = +1 and ⟨Z_0 Z_1⟩ = +1 intact.",
                                ),
                                equation=r"X_1 |\psi_L\rangle \xrightarrow{\text{anc }(q_3, q_4)=(1,1)} X_1 (X_1 |\psi_L\rangle) = |\psi_L\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Memoria de repetición ruidosa d=3 con Stim + PyMatching", en="Step 3 · Noisy d=3 repetition memory benchmark with Stim + PyMatching"),
                                explanation=BiText(
                                    es="Generamos 3 rondas ruidosas con despolarización de circuito p = 0.005 y decodificamos 2,000 disparos mediante grafo de acoplamiento mínimo (MWPM) en PyMatching, confirmando supresión de error lógico por debajo de la tasa física p.",
                                    en="Generate 3 noisy rounds at circuit depolarization p = 0.005 and decode 2,000 shots via PyMatching MWPM, confirming logical error suppression below physical error rate p.",
                                ),
                                equation=r"\varepsilon_L(d=3, p=0.005) < p = 0.005",
                            ),
                        ],
                        result=BiText(
                            es="La simulación en Stim confirma ⟨X_L⟩ = +1 tras la recuperación por síndrome (1,1) y la memoria ruidosa decodificada por PyMatching suprime el error lógico por debajo de la tasa física p = 0.005.",
                            en="Stim simulation confirms exact ⟨X_L⟩ = +1 recovery from syndrome (1,1) and PyMatching decoding suppresses noisy d=3 repetition logical error below physical p = 0.005.",
                        ),
                        verification_code=(
                            "import numpy as np\n"
                            "import stim\n"
                            "import pymatching\n\n"
                            "Hz_rep = np.array([[1, 1, 0], [0, 1, 1]], dtype=int)\n"
                            "for q in range(3):\n"
                            "    err = np.zeros(3, dtype=int)\n"
                            "    err[q] = 1\n"
                            "    syn = (Hz_rep @ err) % 2\n"
                            "    print(f'3-qubit X_{q} -> syndrome {syn.tolist()}')\n\n"
                            "H_steane = np.array([\n"
                            "    [1, 0, 1, 0, 1, 0, 1],\n"
                            "    [0, 1, 1, 0, 0, 1, 1],\n"
                            "    [0, 0, 0, 1, 1, 1, 1],\n"
                            "], dtype=int)\n"
                            "css_ok = bool(np.all((H_steane @ H_steane.T) % 2 == 0))\n"
                            "print(f'Steane CSS H @ H.T mod 2 == 0: {css_ok}')\n\n"
                            "sim = stim.TableauSimulator()\n"
                            "sim.h(0)\n"
                            "sim.cx(0, 1)\n"
                            "sim.cx(0, 2)\n"
                            "sim.x(1)\n"
                            "sim.cx(0, 3)\n"
                            "sim.cx(1, 3)\n"
                            "sim.cx(1, 4)\n"
                            "sim.cx(2, 4)\n"
                            "s3 = int(sim.measure(3))\n"
                            "s4 = int(sim.measure(4))\n"
                            "print(f'Stim syndrome (s3, s4) for X on q1: ({s3}, {s4})')\n"
                            "if s3 == 1 and s4 == 1:\n"
                            "    sim.x(1)\n"
                            "x_L = sim.peek_observable_expectation(stim.PauliString('XXX'))\n"
                            "z_01 = sim.peek_observable_expectation(stim.PauliString('ZZI'))\n"
                            "print(f'Restored <X_L>={x_L}, <Z0Z1>={z_01}')\n\n"
                            "p = 0.005\n"
                            "c = stim.Circuit.generated(\n"
                            "    'repetition_code:memory',\n"
                            "    distance=3,\n"
                            "    rounds=3,\n"
                            "    after_clifford_depolarization=p,\n"
                            "    before_measure_flip_probability=p,\n"
                            ")\n"
                            "matcher = pymatching.Matching.from_detector_error_model(c.detector_error_model(decompose_errors=True))\n"
                            "dets, obs = c.compile_detector_sampler(seed=7).sample(shots=2000, separate_observables=True)\n"
                            "preds = matcher.decode_batch(dets)\n"
                            "err_rate = float(np.mean(np.any(preds != obs, axis=1)))\n"
                            "print(f'Noisy repetition d=3 memory p={p}: logical_err={err_rate:.4f}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Trampas en QEC Básico: Fallos de Peso 2, Hook Errors y Flag Qubits",
                        en="4. Classic QEC Pitfalls: Weight-2 Miscorrection, CNOT Hook Errors & Flag Qubits",
                    ),
                    body=BiText(
                        es=(
                            "Implementar QEC en hardware real exige ir mucho más allá del álgebra ideal de la capacidad de código (*code capacity*), donde asumimos mediciones perfectas de síndrome y errores independientes sobre los qubits de datos:\n\n"
                            "* **Ambigüedad de peso 2 en códigos $d=3$:** en el código de repetición `[3,1,3]` / `[[3,1,1]]` ($d_X = 3$), un error solitario $X_1$ y el error doble $X_0 X_2$ generan exactamente el mismo síndrome `(1, 1)`. Al elegir el decodificador la explicación más probable de menor peso ($X_1$), aplica $X_1$ sobre $X_0 X_2|\\psi_L\\rangle$, completando el operador lógico $X_0 X_1 X_2 = X_L$ y corrompiendo el estado protegido a tasa $\\approx 3p^2$. El mismo mecanismo aparece en Steane `[[7,1,3]]` o `[[5,1,3]]` cuando ocurren dos fallos simultáneos dentro del mismo ciclo: la tolerancia a fallos exige que la distancia efectiva de circuito cubra $t = \\lfloor (d-1)/2 \\rfloor$ eventos, no únicamente errores aislados de datos.\n"
                            "* **Propagación de CNOT y errores gancho (*hook errors*):** al medir una plaqueta de peso 4 como $Z_0 Z_1 Z_2 Z_3$ usando una sola ancilla preparada en $|0\\rangle$ (o en $|+\\rangle$ tras Hadamard para chequeos $X$), debemos ejecutar cuatro CNOTs secuenciales en instantes $t_1, t_2, t_3, t_4$. Un error único en la ancilla *a mitad del circuito* (después del segundo CNOT, entre $t_2$ y $t_3$) se propaga hacia los dos qubits de datos restantes mediante los dos últimos CNOTs! Si la ordenación de esos CNOTs conecta dos qubits alineados a lo largo de una cadena lógica mínima, un **único fallo físico** en la ancilla se convierte en un **error correlacionado de peso 2** sobre los datos, reduciendo a la mitad la distancia efectiva de circuito ($d_{\\text{eff}} \\le \\lceil d/2 \\rceil$)! La solución estándar consiste en diseñar agendas diagonales de CNOTs (orden *Zig-Zag* / *N-W-E-S*) para que el par propagado sea perpendicular al operador lógico, o añadir un **flag qubit** auxiliar (Chao-Reichardt, 2018) cuyo disparo alerta al decodificador de la presencia de un fallo correlacionado en mitad de la extracción.\n"
                            "* **Errores coherentes vs. incoherentes y relajación durante lectura:** aunque la medición de síndrome proyecta rotaciones coherentes $\\exp(-i\\epsilon X)$ en Pauli discretos, si quedan pequeñas coherencias residuales que se suman constructivamente entre rondas antes de proyectar, su probabilidad puede crecer cuadráticamente como $\\sin^2(N\\epsilon) \\approx N^2\\epsilon^2$ en lugar de linealmente $N\\epsilon^2$. El compilado aleatorio (*randomized compiling* o *Pauli twirling*) convierte errores coherentes sistemáticos en canales estocásticos de Pauli para garantizar supresión fiable bajo umbral."
                        ),
                        en=(
                            "Deploying QEC on real quantum hardware requires looking well beyond idealized *code-capacity* models, where syndrome measurements are assumed completely noiseless and errors act solely on idle data qubits:\n\n"
                            "* **Weight-2 miscorrection on distance-3 blocks:** in the 3-qubit bit-flip code (`[3,1,3]` / `[[3,1,1]]`, $d_X = 3$), a single error $X_1$ and a weight-2 fault $X_0 X_2$ generate the exact same syndrome `(1, 1)`. Selecting the minimum-weight explanation ($X_1$), the decoder applies $X_1$ onto $X_0 X_2|\\psi_L\\rangle$, completing the logical operator $X_0 X_1 X_2 = X_L$ and corrupting the encoded state at rate $\\approx 3p^2$. The exact same mechanism afflicts `[[5,1,3]]` and Steane `[[7,1,3]]` whenever two faults occur within a single extraction round: genuine fault tolerance requires that the effective circuit-level distance covers $t = \\lfloor (d-1)/2 \\rfloor$ spacetime fault events, not merely static data errors.\n"
                            "* **CNOT propagation and hook errors:** measuring a weight-4 stabilizer plaquette such as $Z_0 Z_1 Z_2 Z_3$ with a single ancilla prepared in $|0\\rangle$ (or $|+\\rangle$ after Hadamard for $X$-checks) requires executing four sequential CNOT gates at steps $t_1, t_2, t_3, t_4$. A single fault striking the ancilla *mid-circuit* (after the second CNOT, between $t_2$ and $t_3$) propagates via the remaining two CNOTs onto two data qubits simultaneously! If the CNOT gate ordering connects two data qubits aligned parallel to a minimum-weight logical string, a **single physical ancilla fault** turns into a **correlated weight-2 data error**, cutting the effective circuit-level distance in half ($d_{\\text{eff}} \\le \\lceil d/2 \\rceil$)! The standard hardware solution designs diagonal Zig-Zag CNOT schedules (such as *N-W-E-S*) so that any propagated weight-2 pair lies perpendicular to the logical operator, or adds an auxiliary **flag qubit** (Chao-Reichardt, 2018) whose measurement alerts the decoder whenever a mid-cycle ancilla fault occurred.\n"
                            "* **Coherent error accumulation vs. Pauli twirling:** although stabilizer syndrome readout projects coherent rotations $\\exp(-i\\epsilon X)$ into discrete Pauli sectors, residual coherent biases left unprojected across consecutive gates can interfere constructively across $N$ steps, growing quadratically as $\\sin^2(N\\epsilon) \\approx N^2\\epsilon^2$ rather than incoherently as $N\\epsilon^2$. **Randomized compiling** (or **Pauli twirling**) inserts random virtual Pauli frames around two-qubit gates to tailor systematic coherent drift into reliable stochastic Pauli channels below threshold."
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-weight2-3qec",
                        prompt=BiText(
                            es="En el código bit-flip de 3 qubits ([3,1,3] / [[3,1,1]] con d_X=3), si ocurren fallos X en q0 y q2 simultáneamente (tasa p²), ¿qué síndrome leen Z₀Z₁ y Z₁Z₂?",
                            en="In the 3-qubit bit-flip code ([3,1,3] / [[3,1,1]] with d_X=3), if bit-flips strike BOTH q0 and q2 simultaneously, what syndrome do Z₀Z₁ and Z₁Z₂ report?",
                        ),
                        options=[
                            BiText(es="Síndrome (0, 0) engañando al sistema como ausencia total de cualquier fallo físico", en="Syndrome (0, 0) falsely mimicking zero physical faults anywhere on chip"),
                            BiText(es="Síndrome (1, 1), idéntico al de X₁ (causando un error lógico X_L)", en="Syndrome (1, 1), matching single X₁ (causing a logical error X_L)"),
                            BiText(es="Síndrome único (2, 2) alertando al instante de dos errores físicos", en="Unique syndrome (2, 2) flagging a double weight-2 event cleanly"),
                        ],
                        correct_index=1,
                        misconception_tag="qec-singleton-distance",
                        explanation=BiText(
                            es="Un código d_X=3 solo corrige ⌊(3−1)/2⌋ = 1 error X; 2 errores se confunden con el complemento de peso 1 y producen error lógico (~3p²).",
                            en="A d_X=3 check only guarantees weight-1 X recovery; weight-2 faults flip into the wrong logical sector at rate O(p²).",
                        ),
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
                        verify_kind="circuit_state",
                        verify_params={
                            "target_bitstring": "11000",
                            "target_bitstring_2": "11111",
                            "min_prob": 0.45,
                        },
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
                QuizQuestion(
                    id="q3-css-cond",
                    prompt=BiText(
                        es="Para construir un código CSS válido a partir de matrices de chequeo binarias H_X y H_Z, ¿qué identidad matricial módulo 2 deben satisfacer?",
                        en="To form a valid CSS stabilizer code from binary parity-check matrices H_X and H_Z, which mod-2 identity must hold?",
                    ),
                    options=[
                        BiText(es="H_X + H_Z = I asegurándose que ningún qubit quede sin verificar", en="H_X + H_Z = I guaranteeing full register coverage on chips"),
                        BiText(es="det(H_X) = −1 para garantizar paridad impar en los síndromes", en="det(H_X) = −1 guaranteeing odd parity eigenvalues globally"),
                        BiText(es="H_X^T H_Z = I forzando que cada qubit soporte exactamente un chequeo", en="H_X^T H_Z = I forcing each qubit to join exactly one parity check"),
                        BiText(es="H_X · H_Zᵀ ≡ 0 (mod 2) para que todo estabilizador conmute", en="H_X · H_Zᵀ ≡ 0 (mod 2) so all X and Z stabilizers commute"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="H_X H_Zᵀ = 0 (mod 2) garantiza que todo chequeo X comparte un número par de qubits con todo chequeo Z, haciendo que todos los estabilizadores conmuten.",
                        en="H_X H_Zᵀ ≡ 0 (mod 2) ensures every X-check overlaps every Z-check on an even number of qubits so all stabilizers commute.",
                    ),
                ),
                QuizQuestion(
                    id="q4-transversal-steane",
                    prompt=BiText(
                        es="¿Qué propiedad práctica tan especial hace atractivo al código Steane [[7,1,3]] (además de sus 7 qubits)?",
                        en="What special fault-tolerant property makes the Steane [[7,1,3]] code attractive?",
                    ),
                    options=[
                        BiText(es="Toda puerta Clifford (H, S, CNOT) es transversal sin propagación", en="Every logical Clifford (H, S, CNOT) is transversal across blocks"),
                        BiText(es="Alcanza distancia lógica d=7 protegiendo hasta 3 fallos simultáneos", en="Reaches full code distance d=7 correcting up to 3 faults safely"),
                        BiText(es="Hace transversales también las puertas no-Clifford T sin magia", en="Makes non-Clifford T gates transversal bypassing magic states"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Las puertas transversales son naturalmente tolerantes a fallos porque un defecto en un qubit físico solo infecta como máximo 1 qubit por bloque lógico.",
                        en="Transversal gates confine any physical fault to at most 1 qubit per logical block, naturally respecting code distance.",
                    ),
                ),
                QuizQuestion(
                    id="q5-discretization-magic",
                    prompt=BiText(
                        es="Un error físico real aplica exp(-i·0.05·X) = cos(0.05)I − i·sin(0.05)X sobre el qubit q0 de un bloque codificado. ¿Qué ocurre exactamente al medir los estabilizadores?",
                        en="A tiny coherent fault exp(-i·0.05·X) strikes qubit q0 of an encoded block. What happens upon measuring the stabilizer syndromes?",
                    ),
                    options=[
                        BiText(es="El ángulo continuo 0.05 queda atascado sin posibilidad de corrección", en="The continuous 0.05 drift angle locks permanently unrecoverable"),
                        BiText(es="La medición de paridad revela α y β destruyendo toda la superposición lógica", en="Parity readout reveals α and β collapsing the encoded logical superposition"),
                        BiText(es="Colapsa en I puro (~99.75%) o error discreto X₀ (~0.25%) corregible", en="Projects onto discrete I (~99.75%) or fixable Pauli X₀ (~0.25%)"),
                    ],
                    correct_index=2,
                    misconception_tag="measurement-reversible",
                    explanation=BiText(
                        es="Es el principio fundamental de QEC: medir proyectores estabilizadores discretiza cualquier perturbación analógica en Paulis puros sin alterar la información lógica.",
                        en="Syndrome projection discretizes arbitrary continuous rotations into discrete Pauli sectors without revealing logical amplitudes.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Por qué el paso de medir el síndrome es irreversible pero permite recuperar exactamente el estado lógico puro |ψ_L⟩?",
                        en="Tier 2 (Reasoning): Why is syndrome measurement irreversible yet allows exact recovery of the pure logical state |ψ_L⟩?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque la medición es en realidad una compuerta unitaria reversible que invierte el signo de ε sin entrelazar ancillas.",
                            en="Because syndrome extraction is strictly a reversible unitary gate that flips the sign of ε without entangling ancillas.",
                        ),
                        BiText(
                            es="Porque colapsa las amplitudes α y β hacia |000⟩, permitiendo reescribir después una copia fresca del qubit lógico.",
                            en="Because it collapses amplitudes α and β onto |000⟩, letting classical control rewrite a fresh logical qubit copy.",
                        ),
                        BiText(
                            es="Porque los proyectores estabilizadores borran las coherencias entre sectores de síndrome distintos, transfiriendo la entropía del error a la ancilla leída.",
                            en="Because stabilizer projectors decohere cross-terms between distinct syndrome sectors, dumping error entropy into the measured ancilla.",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="El proyector Π_s no es invertible (irreversible), pero preserva intacta la coherencia interna del subespacio lógico s; al reiniciar la ancilla se expulsa la entropía del ruido.",
                        en="Projector Π_s is non-unitary (irreversible), yet preserves logical coherence inside syndrome sector s while resetting the ancilla removes noise entropy.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-qec-correctable-weight",
                    prompt=BiText(
                        es="Un código estabilizador cuántico posee parámetros $[[n, k, d]]$ con distancia $d = {d}$. Calcula el número máximo $t = \\lfloor (d - 1)/2 \\rfloor$ de errores arbitrarios simultáneos de Pauli que garantiza corregir.",
                        en="A quantum stabilizer code has parameters $[[n, k, d]]$ with distance $d = {d}$. Compute the maximum number $t = \\lfloor (d - 1)/2 \\rfloor$ of simultaneous arbitrary Pauli errors it deterministically corrects.",
                    ),
                    unit="errors",
                    numeric_answer=2.0,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$t = \\lfloor (d - 1)/2 \\rfloor$ (para $d = {d}$)",
                        en="$t = \\lfloor (d - 1)/2 \\rfloor$ (for $d = {d}$)",
                    ),
                    explanation=BiText(
                        es="Con distancia $d = {d}$, el peso máximo garantizado de corrección es $t = \\lfloor ({d} - 1)/2 \\rfloor$.",
                        en="At distance $d = {d}$, the guaranteed correctable Pauli weight is $t = \\lfloor ({d} - 1)/2 \\rfloor$.",
                    ),
                    variants=[
                        NumericVariant(params={"d": 5}, numeric_answer=2.0),
                        NumericVariant(params={"d": 7}, numeric_answer=3.0),
                        NumericVariant(params={"d": 11}, numeric_answer=5.0),
                    ],
                ),
                NumericQuestion(
                    id="num-qec-singleton-nmin",
                    prompt=BiText(
                        es="Según la Cota Cuántica de Singleton $n - k \\ge 2(d - 1)$, ¿cuál es el número mínimo $n_{{\\min}}$ de qubits físicos necesarios para codificar $k = {k}$ qubits lógicos con distancia cuántica completa $d = {d}$?",
                        en="By the Quantum Singleton Bound $n - k \\ge 2(d - 1)$, what is the minimum physical qubit count $n_{{\\min}}$ required to encode $k = {k}$ logical qubits at full quantum distance $d = {d}$?",
                    ),
                    unit="qubits",
                    numeric_answer=5.0,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$n_{{\\min}} = k + 2(d - 1)$",
                        en="$n_{{\\min}} = k + 2(d - 1)$",
                    ),
                    explanation=BiText(
                        es="Sustituyendo $k = {k}$ y $d = {d}$ en $n - k \\ge 2(d - 1)$ resulta $n_{{\\min}} = {k} + 2({d} - 1)$.",
                        en="Substituting $k = {k}$ and $d = {d}$ into $n - k \\ge 2(d - 1)$ gives $n_{{\\min}} = {k} + 2({d} - 1)$.",
                    ),
                    misconception_tag="qec-singleton-distance",
                    variants=[
                        NumericVariant(params={"k": 1, "d": 3}, numeric_answer=5.0),
                        NumericVariant(params={"k": 1, "d": 5}, numeric_answer=9.0),
                        NumericVariant(params={"k": 2, "d": 3}, numeric_answer=6.0),
                    ],
                ),
                NumericQuestion(
                    id="num-qec-coherent-error-prob",
                    prompt=BiText(
                        es="Un error coherente $U = \\exp(-i\\theta X_0) = \\cos(\\theta)I - i\\sin(\\theta)X_0$ con ángulo $\\theta = {theta}$ rad golpea al qubit $q_0$ de un código estabilizador. Tras medir las ancillas, ¿qué porcentaje ($0$ a $100$) de los disparos colapsará al síndrome discreto de $X_0$?",
                        en="A coherent error $U = \\exp(-i\\theta X_0) = \\cos(\\theta)I - i\\sin(\\theta)X_0$ with angle $\\theta = {theta}$ rad hits qubit $q_0$ of a stabilizer block. Upon syndrome readout, what percentage ($0$ to $100$) of shots collapse onto the discrete $X_0$ sector?",
                    ),
                    unit="%",
                    numeric_answer=0.9967,
                    tolerance=0.02,
                    formula_hint=BiText(
                        es="$P(X_0) = 100 \\cdot \\sin^2(\\theta)$",
                        en="$P(X_0) = 100 \\cdot \\sin^2(\\theta)$",
                    ),
                    explanation=BiText(
                        es="La proyección sobre el subespacio de síndrome de $X_0$ ocurre con probabilidad $\\sin^2({theta})$ (en porcentaje, $100 \\cdot \\sin^2({theta})\\%$).",
                        en="Projection onto the $X_0$ syndrome sector occurs with probability $\\sin^2({theta})$ (as percentage, $100 \\cdot \\sin^2({theta})\\%$).",
                    ),
                    variants=[
                        NumericVariant(params={"theta": 0.10}, numeric_answer=0.9967),
                        NumericVariant(params={"theta": 0.20}, numeric_answer=3.9470),
                        NumericVariant(params={"theta": 0.05}, numeric_answer=0.2498),
                    ],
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
                Reference(
                    title="Flag Fault-Tolerant Error Correction with Arbitrary Distance Codes",
                    authors_or_org="R. Chao, B. W. Reichardt (PRL)",
                    year=2018,
                    url="https://arxiv.org/abs/1705.05365",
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
                es="Por qué el código de superficie rotado [[d²,1,d]] es el caballo de batalla 2D, derivación del escalado exponencial por debajo del umbral, CNOTs lógicos por Lattice Surgery y decodificación 3D con Stim + PyMatching.",
                en="Why the rotated Surface Code [[d²,1,d]] dominates 2D planar hardware, exponential below-threshold scaling proof, logical gates via Lattice Surgery, and 3D space-time decoding with Stim + PyMatching.",
            ),
            difficulty="advanced",
            estimated_minutes=55,
            prerequisites=["qec-stabilizers-basics"],
            learning_objectives=[
                BiText(
                    es="Identificar plaquetas X y Z, fronteras rugosas/lisas, cadenas de error y operadores lógicos en un Surface Code rotado [[d², 1, d]].",
                    en="Identify X/Z plaquettes, rough/smooth boundaries, error chains, and logical strings in a rotated [[d², 1, d]] Surface Code.",
                ),
                BiText(
                    es="Derivar y aplicar la ley de supresión exponencial ε_L ≈ C (p / p_th)^{(d+1)/2} = C Λ^{-(d+1)/2} cuando p < p_th.",
                    en="Derive and apply the sub-threshold scaling law ε_L ≈ C (p / p_th)^{(d+1)/2} = C Λ^{-(d+1)/2} below threshold p < p_th.",
                ),
                BiText(
                    es="Explicar cómo Lattice Surgery ejecuta puertas entrelazantes lógicas en arquitecturas planas y cómo MWPM empareja eventos de detección en grafos espacio-temporales 3D.",
                    en="Explain how Lattice Surgery executes entangling logical gates on planar chips and how MWPM matches detection events on 3D space-time graphs.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. El Código de Superficie Rotado, Teorema del Umbral y el Hito Willow",
                        en="1. Rotated Surface Codes, the Threshold Theorem & Below-Threshold Scaling",
                    ),
                    body=BiText(
                        es=(
                            "Mientras códigos concatenados como Shor o Steane exigen acoplamientos de largo alcance que crecen con la jerarquía de concatenación, el **Surface Code** (introducido originalmente como código tórico por Alexei Kitaev en 1997 y adaptado a fronteras planas por Bravyi-Kitaev y Dennis-Kitaev-Landahl-Preskill) solo requiere conectividad entre **primeros vecinos sobre una rejilla bidimensional plana**. Cada estabilizador tiene peso máximo 4 (peso 2 en los bordes) y cada qubit físico participa en como máximo 4 chequeos (dos de tipo $X$ y dos de tipo $Z$). Mientras que en un toro periódico de característica de Euler $\\chi = V - E + F = 0$ el código tórico aloja $k = 2$ qubits lógicos gracias a sus dos ciclos no contractibles independientes, al abrir fronteras planas obtenemos un parche compacto de $k = 1$ qubit lógico. En la geometría **rotada** de 45 grados, un parche de distancia impar $d$ utiliza exactamente $n = d^2$ qubits de datos dispuestos en una matriz $d \\times d$, junto con $d^2 - 1$ ancillas alternadas en damero (mitad para plaquetas $X$ y mitad para plaquetas $Z$), sumando un presupuesto total de $N_{\\text{tot}} = 2d^2 - 1$ qubits físicos (`[[d^2, 1, d]]`). Esto ahorra casi un factor 2 de área frente al diseño planar sin rotar `[[2d^2 - 2d + 1, 1, d]]`.\n\n"
                            "La razón por la cual el Surface Code se ha convertido en el estándar industrial para hardware superconductor y arquitecturas modulares reside en su altísimo **umbral de tolerancia a fallos** (*circuit-level threshold*) cercano a $p_{\\text{th}} \\approx 0.7\\% - 1.0\\%$ bajo ruido despolarizante de circuito completo. El **Teorema del Umbral** garantiza que, siempre que la tasa de error físico por compuerta y lectura permanezca estrictamente por debajo del umbral ($p < p_{\\text{th}}$), es posible suprimir la tasa de error lógico por ciclo $\\varepsilon_L$ de forma **exponencial** incrementando la distancia $d$:\n\n"
                            "$$\\varepsilon_L(d) \\approx C \\left(\\frac{p}{p_{\\text{th}}}\\right)^{\\frac{d+1}{2}} \\propto \\Lambda^{-\\frac{d+1}{2}}, \\qquad \\Lambda = \\frac{\\varepsilon_L(d)}{\\varepsilon_L(d+2)} \\approx \\frac{p_{\\text{th}}}{p}$$\n\n"
                            "El parámetro adimensional $\\Lambda$ cuantifica la ganancia de supresión cada vez que aumentamos la distancia en $\\Delta d = +2$. Si $\\Lambda > 1$, cada incremento de tamaño suprime los fallos lógicos exponencialmente; si $p > p_{\\text{th}}$ ($\\Lambda < 1$), añadir más qubits introduce más ruido físico del que la decodificación puede corregir y $\\varepsilon_L$ empeora exponencialmente. En 2024-2025, el procesador superconductor **Willow** de Google Quantum AI cruzó decisivamente este régimen en hardware real con ciclos de extracción de $1.1\\,\\mu\\text{s}$ y vidas físicas medianas $T_1 \\approx 68\\,\\mu\\text{s}$, escalando memorias de Surface Code rotado de $d=3 \\to 5 \\to 7$ con $\\Lambda = 2.14 \\pm 0.02$, alcanzando $\\varepsilon_L = 0.143\\%$ por ciclo en $d=7$ y logrando que la vida de la memoria lógica superara en $2.4\\times$ al mejor qubit físico aislado del mismo chip."
                        ),
                        en=(
                            "While concatenated codes such as Shor or Steane require long-range wiring that proliferates rapidly with concatenation depth, the **Surface Code** (originally pioneered as the toric code by Alexei Kitaev in 1997 and adapted to planar boundaries by Bravyi-Kitaev and Dennis-Kitaev-Landahl-Preskill) requires strictly **nearest-neighbor couplings on a flat 2D grid**. Every stabilizer check has weight at most 4 (weight 2 along open boundaries), and every interior data qubit participates in at most 4 checks (two $X$-type and two $Z$-type). Whereas wrapping a lattice onto a periodic torus of Euler characteristic $\\chi = V - E + F = 0$ yields $k = 2$ logical qubits from two independent non-contractible homology cycles, introducing open boundaries isolates a single compact $k = 1$ logical qubit. In the **rotated** 45-degree layout, a patch of odd distance $d$ arranges $n = d^2$ data qubits in a $d \\times d$ square alongside $d^2 - 1$ alternating checkerboard ancillas (half for $X$-plaquettes and half for $Z$-plaquettes), giving a total physical budget of $N_{\\text{tot}} = 2d^2 - 1$ qubits (`[[d^2, 1, d]]`). This geometry saves nearly half the physical qubit footprint compared to unrotated planar patches (`[[2d^2 - 2d + 1, 1, d]]`).\n\n"
                            "The Surface Code has become the industrial baseline for superconducting and modular QPU roadmaps because it combines strictly local 2D wiring with an exceptionally high **circuit-level fault-tolerance threshold** of $p_{\\text{th}} \\approx 0.7\\% - 1.0\\%$ under full depolarizing gate, reset, and readout noise. The **Threshold Theorem** guarantees that whenever physical gate and readout error rates remain strictly below threshold ($p < p_{\\text{th}}$), increasing code distance $d$ suppresses the logical error rate per syndrome cycle $\\varepsilon_L$ **exponentially**:\n\n"
                            "$$\\varepsilon_L(d) \\approx C \\left(\\frac{p}{p_{\\text{th}}}\\right)^{\\frac{d+1}{2}} \\propto \\Lambda^{-\\frac{d+1}{2}}, \\qquad \\Lambda = \\frac{\\varepsilon_L(d)}{\\varepsilon_L(d+2)} \\approx \\frac{p_{\\text{th}}}{p}$$\n\n"
                            "The dimensionless ratio $\\Lambda$ quantifies the exponential suppression gain per $\\Delta d = +2$ distance step. When $\\Lambda > 1$, larger patches suppress logical errors exponentially; when $p > p_{\\text{th}}$ ($\\Lambda < 1$), adding physical qubits injects noise faster than decoding can correct it and logical error degrades exponentially. In 2024-2025, Google Quantum AI's superconducting **Willow** processor crossed decisively into this below-threshold regime with $1.1\\,\\mu\\text{s}$ syndrome cycles and $T_1 \\approx 68\\,\\mu\\text{s}$ median physical lifetimes, scaling rotated Surface Code memories from $d=3 \\to 5 \\to 7$ with $\\Lambda = 2.14 \\pm 0.02$, reaching $\\varepsilon_L = 0.143\\%$ per cycle at $d=7$, and extending logical memory lifetime $2.4\\times$ beyond the best isolated physical qubit on the same chip."
                        ),
                    ),
                    equations=[
                        r"\varepsilon_L(d) \approx C \left(\frac{p}{p_{\text{th}}}\right)^{\frac{d+1}{2}} \propto \Lambda^{-\frac{d+1}{2}}, \qquad \Lambda = \frac{\varepsilon_L(d)}{\varepsilon_L(d+2)} > 1",
                        r"N_{\text{tot}}(d) = d^2_{\text{data}} + (d^2 - 1)_{\text{ancilla}} = 2d^2 - 1 \quad (\text{parche rotado } [[d^2, 1, d]])",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-surface-params",
                        prompt=BiText(
                            es="Comprueba antes de seguir: un parche rotado de Surface Code de distancia d = 5 tiene parámetros [[n, k, d]] = [[25, 1, 5]] (25 qubits de datos + 24 ancillas = 49 físicos totales). ¿Cuántos errores de datos arbitrarios puede corregir de forma determinista y cuánto aumenta si pasamos a d = 7?",
                            en="Quick Check: a rotated d = 5 Surface Code patch has [[25, 1, 5]] (25 data + 24 ancillas = 49 total qubits). How many arbitrary data errors does it guarantee correcting?",
                        ),
                        options=[
                            BiText(es="1 error en d=5 (2 en d=7) según una escala lineal por borde externo del parche", en="1 error at d=5 (2 at d=7) following linear outer boundary edge scaling"),
                            BiText(es="2 errores en d=5 (⌊(5−1)/2⌋ = 2) y 3 en d=7 (sobre 49 datos + 48 anc)", en="2 errors at d=5 (⌊(5−1)/2⌋ = 2) and 3 at d=7 (49 data + 48 anc)"),
                            BiText(es="5 errores en d=5 (7 en d=7) cubriendo la columna entera de datos", en="5 errors at d=5 (7 at d=7) spanning a full column of data"),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="La distancia siempre define t = ⌊(d−1)/2⌋ errores garantizados corregibles; en rejilla rotada n = d² datos y d² − 1 ancillas estabilizadoras.",
                            en="Distance d guarantees t = ⌊(d−1)/2⌋ errors; rotated patches use d² data + (d² − 1) ancillas.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Fronteras Topológicas, Agenda CNOT y Operaciones Lógicas por Lattice Surgery",
                        en="2. Topological Boundaries, CNOT Scheduling & Logical Gates via Lattice Surgery",
                    ),
                    body=BiText(
                        es=(
                            "La geometría topológica del Surface Code se comprende a través de sus **dos tipos de fronteras opuestas**. En un parche rotado, los bordes superior e inferior terminan en semicírculos de peso 2 de tipo $X$ (fronteras **lisas** para cadenas $Z$, o *X-boundaries* donde una cadena $Z$ puede terminar sin crear defecto), mientras que los bordes izquierdo y derecho terminan en semicírculos de tipo $Z$ (fronteras **rugosas** o *Z-boundaries* donde una cadena $X$ termina silenciosamente). Un lazo cerrado de operadores $X$ o $Z$ en el interior, o una cadena que comienza y termina en el *mismo* borde, siempre se puede contraer como un producto de plaquetas estabilizadoras y actúa como la identidad lógica. Por el contrario, una cadena de $X$ que conecta la frontera superior con la inferior ($X_L$) y una cadena de $Z$ que cruza de izquierda a derecha ($Z_L$) conmutan con todos los estabilizadores pero no pueden contraerse; además, por topología plana, ambas cuerdas deben cruzarse en un número impar de qubits (al menos 1), garantizando $\\{X_L, Z_L\\} = 0$!\n\n"
                            "Para mantener esta distancia $d$ intacta a nivel de circuito, la agenda temporal de los cuatro pasos de CNOT alrededor de cada plaqueta no puede elegirse al azar. Un ordenamiento ingenuo genera errores gancho (*hook errors*) de peso 2 paralelos al operador lógico de menor peso. Al programar las plaquetas $Z$ en orden *N-W-E-S* (o Zig-Zag perpendicular a $Z_L$) y las plaquetas $X$ en orden ortogonal *N-E-W-S* sin colisiones de puerta sobre un mismo qubit de datos en el mismo ciclo, garantizamos simultáneamente que el circuito respete la conmutación entre chequeos $X$ y $Z$ y que cada error único en la ancilla solo se propague perpendicularmente a la cadena lógica crítica, preservando la distancia completa $d_{\\text{eff}} = d$.\n\n"
                            "**Lattice Surgery (Horsman et al., 2012):** en un chip planar 2D resulta prohibitivo cruzar cables largos para ejecutar una puerta CNOT transversal entre dos parches distantes. La solución elegante es **Lattice Surgery**: en lugar de mover qubits o tender puentes no locales, ejecutamos computación mediante mediciones conjuntas de paridad entre parches vecinos separados por un canal de enrutamiento (*routing bus*):\n"
                            "1. **Fusión (*Merge*):** activamos nuevas plaquetas puente entre el borde $Z$ de un parche control y el borde $Z$ de un parche auxiliar durante $d$ rondas de síndrome (para ser tolerantes a fallos frente a errores temporales de lectura). El producto de estas nuevas plaquetas mide conjuntamente el operador lógico de dos qubits $Z_L^{(A)} \\otimes Z_L^{(B)}$ sin revelar individualmente $Z_L^{(A)}$ ni $Z_L^{(B)}$.\n"
                            "2. **Separación (*Split*):** apagamos los estabilizadores puente y devolvemos los parches a su aislamiento original. Combinando una fusión $Z_L \\otimes Z_L$ con una fusión $X_L \\otimes X_L$ sobre un parche ancilla preparado en $|+\\rangle_L$ y aplicando correcciones clásicas de Pauli (*Pauli frame tracking*), sintetizamos un **CNOT lógico completo tolerante a fallos** con conectividad estrictamente 2D local en un volumen espacio-temporal de $O(d)$ ciclos (y operaciones $S$ o inyección de estados mágicos $|T\\rangle$ mediante defectos *twist* o fusiones en base $Y$)."
                        ),
                        en=(
                            "The topological protection of a rotated Surface Code emerges directly from its **two pairs of opposite boundaries**. Top and bottom edges terminate in weight-2 $X$-type boundary plaquettes (providing *X-boundaries* where $X$ error chains terminate invisibly without leaving an odd defect), whereas left and right edges terminate in weight-2 $Z$-type boundary plaquettes (*Z-boundaries* where $Z$ error chains terminate silently). Any closed loop of $X$ or $Z$ operators in the bulk, or any open string beginning and ending on the *same* boundary type, contracts cleanly into a product of stabilizer plaquettes and acts as the logical identity. Conversely, a vertical $X$ string linking top to bottom ($X_L$) and a horizontal $Z$ string linking left to right ($Z_L$) commute with every stabilizer yet cannot contract; by planar topology, the two orthogonal strings must intersect at an odd number of data qubits (at least 1), enforcing $\\{X_L, Z_L\\} = 0$.\n\n"
                            "Preserving this full code distance $d$ at the circuit level demands carefully coordinated **4-step CNOT scheduling** around every plaquette. A naive gate ordering allows a single mid-cycle ancilla fault to propagate onto two data qubits aligned parallel to a minimum-weight logical string, halving effective circuit distance. Scheduling $Z$-plaquettes in *N-W-E-S* order (Zig-Zag perpendicular to $Z_L$) and $X$-plaquettes in orthogonal *N-E-W-S* order without two-qubit gate collisions on any shared data qubit guarantees both proper $X/Z$ extraction commutativity and that any weight-2 hook fault lies strictly perpendicular to the critical logical axis, preserving $d_{\\text{eff}} = d$.\n\n"
                            "**Lattice Surgery (Horsman et al., 2012):** on a planar 2D chip, crossing long wires to run transversal CNOTs between distant logical patches is hardware-prohibitive. **Lattice Surgery** solves this by compiling entangling gates into local boundary parity measurements along a shared **routing bus**:\n"
                            "1. **Merge:** new bridge stabilizer plaquettes are activated between the $Z$ boundary of control patch $A$ and an adjacent routing patch $B$ for $d$ syndrome extraction rounds (protecting the joint parity outcome against temporal readout errors). Multiplying these bridge plaquettes jointly measures the two-qubit logical operator $Z_L^{(A)} \\otimes Z_L^{(B)}$ without revealing $Z_L^{(A)}$ or $Z_L^{(B)}$ individually.\n"
                            "2. **Split:** the bridge stabilizers are turned off, restoring isolated patches. Sequencing a $Z_L \\otimes Z_L$ merge-and-split with an $X_L \\otimes X_L$ merge-and-split across a routing ancilla initialized in $|+\\rangle_L$, followed by classical **Pauli frame tracking**, executes a complete **fault-tolerant logical CNOT** using strictly nearest-neighbor 2D couplings in $O(d)$ syndrome cycles (while $Y$-basis twist defects and merges handle logical $S$ gates and $|T\\rangle$ state injection)."
                        ),
                    ),
                    equations=[
                        r"\text{CNOT}_L \equiv \text{Merge/Split}(Z_L^{(C)} Z_L^{(A)}) \longrightarrow \text{Merge/Split}(X_L^{(A)} X_L^{(T)}) + \text{Pauli Frame}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Ley de Supresión Exponencial Sub-Umbral y Sobrecarga O(ln²(1/ε))",
                            en="Formal Proof · Sub-Threshold Exponential Error Suppression & O(ln²(1/ε)) Qubit Overhead",
                        ),
                        summary=BiText(
                            es="Cómo el peso mínimo de fallo t + 1 = (d+1)/2 y el conteo combinatorio de cadenas autoevitantes producen ε_L ≈ C (p/p_th)^{(d+1)/2} y fijan el tamaño de parche necesario para algoritmos profundos.",
                            en="How minimum failure weight t + 1 = (d+1)/2 and self-avoiding chain combinatorics yield ε_L ≈ C (p/p_th)^{(d+1)/2} and determine the physical qubit budget for deep algorithms.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Peso mínimo de fallo lógico bajo MWPM", en="Step 1 · Minimum logical failure weight under MWPM"),
                                explanation=BiText(
                                    es="Una cadena lógica elemental atraviesa d vértices (o aristas espacio-temporales). El decodificador de emparejamiento de peso mínimo (MWPM) solo selecciona la cadena complementaria errónea si al menos t + 1 = (d+1)/2 fallos independientes ocurren a lo largo de un camino mínimo de longitud d, de los cuales hay C(d, (d+1)/2) subconjuntos.",
                                    en="An elementary logical path spans d edges in space-time. Minimum-weight perfect matching (MWPM) chooses the wrong homology class only when at least t + 1 = (d+1)/2 independent faults occur along a length-d path, yielding binomial multiplicity C(d, (d+1)/2).",
                                ),
                                equation=r"P_{\text{fail}}(\text{camino}) \approx \binom{d}{(d+1)/2} p^{\frac{d+1}{2}} \sim (4p)^{\frac{d+1}{2}}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Conteo de caminos, umbral p_th y factor Λ", en="Step 2 · Path combinatorics, threshold p_th, and suppression factor Λ"),
                                explanation=BiText(
                                    es="El número de caminos mínimos de longitud d entre fronteras opuestas crece como N_paths(d) <= c_0 d · μ^d (constante conectiva μ de la red 3D). Absorbiendo el factor exponencial α = 4μ^2 = 1/p_th obtenemos la ley sub-umbral y la razón de supresión Λ = p_th / p cuando p < p_th.",
                                    en="The count of simple boundary-to-boundary walks of length d scales as N_paths(d) <= c_0 d · μ^d (where μ is the 3D lattice connective constant). Absorbing α = 4μ^2 = 1/p_th gives the sub-threshold scaling law and suppression ratio Λ = p_th / p for p < p_th.",
                                ),
                                equation=r"\varepsilon_L(d) \approx C \left(\frac{p}{p_{\text{th}}}\right)^{\frac{d+1}{2}} = C\,\Lambda^{-\frac{d+1}{2}}, \qquad \Lambda = \frac{\varepsilon_L(d)}{\varepsilon_L(d+2)} \approx \frac{p_{\text{th}}}{p}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Distancia requerida y sobrecarga cuadrática-logarítmica", en="Step 3 · Required code distance and polylogarithmic qubit overhead"),
                                explanation=BiText(
                                    es="Exigiendo ε_L <= ε_target despejamos d ≈ 2 ln(C/ε_target)/ln(Λ) - 1. Como el parche rotado usa N_tot = 2d^2 - 1 qubits físicos por qubit lógico, la sobrecarga espacial crece como el cuadrado del logaritmo de la precisión objetivo: O(ln^2(1/ε_target)).",
                                    en="Requiring ε_L <= ε_target yields d ≈ 2 ln(C/ε_target)/ln(Λ) - 1. Since each rotated patch consumes N_tot = 2d^2 - 1 physical qubits per logical qubit, total spatial overhead scales as O(ln^2(1/ε_target)).",
                                ),
                                equation=r"d \approx \frac{2 \ln(C / \varepsilon_{\text{target}})}{\ln \Lambda} - 1 \implies N_{\text{tot}} = 2d^2 - 1 = \mathcal{O}\!\left(\frac{\ln^2(1/\varepsilon_{\text{target}})}{\ln^2 \Lambda}\right)",
                            ),
                        ],
                        takeaway=BiText(
                            es="Por debajo del umbral (Λ > 1), la distancia necesaria solo crece logarítmicamente con la profundidad del algoritmo, pero el área 2D del Surface Code multiplica ese logaritmo al cuadrado (~1,000 físicos por qubit lógico a ε_target = 10^-10).",
                            en="Below threshold (Λ > 1), required distance grows only logarithmically with circuit depth, yet 2D planar geometry squares that logarithm (~1,000 physical qubits per logical qubit at ε_target = 10^-10).",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Práctico: Rejilla Rotada d=3, Operadores Lógicos y Simulación Stim + PyMatching",
                        en="3. Worked Example: Rotated d=3 Surface Geometry, Logical Strings & Stim + PyMatching",
                    ),
                    body=BiText(
                        es=(
                            "Examinemos explícitamente la estructura algebraica del parche rotado $d=3$ implementado en nuestro laboratorio **Surface Code 2D** (`preset_id=\"d3\"`). Los 9 qubits de datos `q0..q8` forman una cuadrícula $3 \\times 3$ indexada por fila (`q0, q1, q2` arriba; `q3, q4, q5` centro; `q6, q7, q8` abajo):\n"
                            "* **4 Estabilizadores $Z$** (detectan errores $X$): dos plaquetas cuadradas interiores `(0, 1, 3, 4)` y `(4, 5, 7, 8)`, más dos semicírculos de frontera lateral izquierda `(3, 6)` y derecha `(2, 5)`.\n"
                            "* **4 Estabilizadores $X$** (detectan errores $Z$): dos plaquetas cuadradas interiores `(1, 2, 4, 5)` y `(3, 4, 6, 7)`, más dos semicírculos de frontera superior `(0, 1)` e inferior `(7, 8)`.\n"
                            "* **Operadores Lógicos $X_L, Z_L$:** la cadena vertical $X_L = X_0 X_3 X_6$ cruza de la frontera superior a la inferior compartiendo 0 o 2 qubits con cada plaqueta $Z$ (luego $[X_L, S_Z] = 0$), mientras la cadena horizontal $Z_L = Z_0 Z_1 Z_2$ cruza de izquierda a derecha conmutando con todas las plaquetas $X$. Ambas cadenas se intersecan únicamente en `q0`, forzando $X_L Z_L = -Z_L X_L$!\n\n"
                            "Comprueba cómo responden estos síndromes ante fallos individuales: un error $X_4$ en el qubit central enciende simultáneamente ambas plaquetas interiores `(0,1,3,4)` y `(4,5,7,8)`, definiendo una arista interna única; en cambio, $X_0$ solo dispara `(0,1,3,4)` porque su otro extremo termina en la frontera virtual externa. Para decodificar un circuito real de $d$ rondas ruidosas con `stim` y `pymatching`, no trabajamos directamente sobre paridades absolutas $m_t$, sino sobre **eventos de detección** (*detection events*): $D_t = m_t \\oplus m_{t-1}$ (con $D_0 = m_0$ en inicialización determinista). Un error de datos persiste en el tiempo y enciende un solo par espacial en $D_t$; un error de lectura invierte $m_t$ temporalmente y dispara dos eventos consecutivos $D_t = 1, D_{t+1} = 1$ separados en el eje temporal! Compilando el **Detector Error Model (DEM)** del circuito en un grafo de emparejamiento ponderado por log-verosimilitud en PyMatching, comprobamos cuantitativamente tanto el régimen sub-umbral ($p = 0.002 \\implies \\Lambda > 1$) como la inversión sobre el umbral ($p = 0.015 \\implies \\Lambda < 1$)."
                        ),
                        en=(
                            "Let us inspect the exact algebra of the rotated $d=3$ patch powering our interactive **2D Surface Code** lab (`preset_id=\"d3\"`). Its 9 data qubits `q0..q8` sit on a $3 \\times 3$ grid (`q0, q1, q2` top row; `q3, q4, q5` middle; `q6, q7, q8` bottom):\n"
                            "* **4 $Z$-Stabilizers** (catch $X$ faults): two interior weight-4 squares `(0, 1, 3, 4)` and `(4, 5, 7, 8)`, plus two weight-2 lateral boundary checks `(3, 6)` (left) and `(2, 5)` (right).\n"
                            "* **4 $X$-Stabilizers** (catch $Z$ faults): two interior weight-4 squares `(1, 2, 4, 5)` and `(3, 4, 6, 7)`, plus two weight-2 top/bottom boundary checks `(0, 1)` and `(7, 8)`.\n"
                            "* **Logical Operators $X_L, Z_L$:** vertical string $X_L = X_0 X_3 X_6$ connects top to bottom while overlapping every $Z$-check on 0 or 2 qubits ($[X_L, S_Z] = 0$); horizontal string $Z_L = Z_0 Z_1 Z_2$ connects left to right while commuting with every $X$-check. Because they intersect at exactly one qubit (`q0`), $X_L Z_L = -Z_L X_L$!\n\n"
                            "Notice how individual faults translate into graph edges: a single $X_4$ fault on the center qubit excites both interior $Z$-plaquettes `(0,1,3,4)` and `(4,5,7,8)`, creating an internal graph edge between them; by contrast, $X_0$ flips only `(0,1,3,4)` because its second endpoint terminates invisibly at the virtual boundary node. When decoding $d$ noisy hardware cycles via `stim` and `pymatching`, decoders operate on **detection events** $D_t = m_t \\oplus m_{t-1}$ (with $D_0 = m_0$ after deterministic reset). A persistent data fault flips $m_t$ onward, firing a single spatial pair at slice $t$; a readout error flips $m_t$ only once, firing two consecutive events $D_t = 1, D_{t+1} = 1$ separated along the time axis! Compiling the circuit's **Detector Error Model (DEM)** into a log-likelihood weighted matching graph in PyMatching verifies both sub-threshold exponential suppression ($p = 0.002 \\implies \\Lambda > 1$) and above-threshold degradation ($p = 0.015 \\implies \\Lambda < 1$)."
                        ),
                    ),
                    equations=[
                        r"X_L = X_0 X_3 X_6, \quad Z_L = Z_0 Z_1 Z_2, \quad \{X_L, Z_L\} = 0, \quad H_X H_Z^T \equiv 0 \pmod 2",
                        r"D_t = m_t \oplus m_{t-1} \quad (\text{evento de detección espacio-temporal 3D})",
                    ],
                    code_example=(
                        "import numpy as np\n\n"
                        "z_stabs = [[0,1,3,4], [4,5,7,8], [3,6], [2,5]]\n"
                        "x_stabs = [[1,2,4,5], [3,4,6,7], [0,1], [7,8]]\n"
                        "Hz = np.zeros((4, 9), dtype=int)\n"
                        "Hx = np.zeros((4, 9), dtype=int)\n"
                        "for i, qs in enumerate(z_stabs):\n"
                        "    Hz[i, qs] = 1\n"
                        "for i, qs in enumerate(x_stabs):\n"
                        "    Hx[i, qs] = 1\n"
                        "xl = np.array([1,0,0, 1,0,0, 1,0,0])\n"
                        "zl = np.array([1,1,1, 0,0,0, 0,0,0])\n"
                        "print('Hx @ Hz.T mod 2 all zero?:', np.all((Hx @ Hz.T) % 2 == 0))\n"
                        "print('X_L in kernel(Hz)?:', np.all((Hz @ xl) % 2 == 0), 'Z_L in kernel(Hx)?:', np.all((Hx @ zl) % 2 == 0))\n"
                        "print('{X_L, Z_L} anticommute (dot=1 mod 2)?:', int((xl @ zl) % 2))\n"
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Álgebra d=3 Rotada y Benchmark Sub-Umbral vs. Sobre-Umbral en Stim + PyMatching",
                            en="Worked Example · Rotated d=3 Algebra & Stim + PyMatching Below/Above-Threshold Benchmark",
                        ),
                        problem=BiText(
                            es="Comprueba la conmutación CSS de la rejilla rotada d=3, compila el Detector Error Model (DEM) de `surface_code:rotated_memory_z` en `stim` para $d=3$ y $d=5$ con decodificación MWPM en `pymatching`, y compara $\\Lambda = \\varepsilon_L(3)/\\varepsilon_L(5)$ en $p = 0.002$ (bajo umbral) frente a $p = 0.015$ (sobre umbral).",
                            en="Verify rotated d=3 CSS commutativity, compile the `stim` Detector Error Model for `surface_code:rotated_memory_z` at $d=3$ and $d=5$ with `pymatching` MWPM decoding, and benchmark $\\Lambda = \\varepsilon_L(3)/\\varepsilon_L(5)$ at $p = 0.002$ (below threshold) vs. $p = 0.015$ (above threshold).",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Matriz CSS d=3 y anticonmutación lógica {X_L, Z_L} = 0", en="Step 1 · Rotated d=3 CSS matrices & logical anticommutation"),
                                explanation=BiText(
                                    es="Construimos H_X y H_Z de 4x9 para el parche d=3, comprobando H_X @ H_Z^T mod 2 == 0, que X_L y Z_L pertenecen al núcleo de H_Z y H_X respectivamente, y que su producto punto binario vale 1.",
                                    en="Construct 4x9 H_X and H_Z for the d=3 patch, confirming H_X @ H_Z^T mod 2 == 0, X_L in ker(H_Z), Z_L in ker(H_X), and binary overlap 1.",
                                ),
                                equation=r"H_X H_Z^T \equiv 0 \pmod 2, \quad X_L \cdot Z_L \equiv 1 \pmod 2",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Grafo DEM 3D y decodificación MWPM debajo del umbral (p = 0.002)", en="Step 2 · 3D DEM graph & MWPM decoding below threshold (p = 0.002)"),
                                explanation=BiText(
                                    es="Muestreamos 2,000 trayectorias de d rondas ruidosas en `stim` con ruido de circuito completo p = 0.002 (< p_th) y decodificamos vía `pymatching.Matching.from_detector_error_model(dem)`, obteniendo ε_L(5) < ε_L(3) y Λ > 1.",
                                    en="Sample 2,000 shots over d noisy rounds in `stim` at full circuit noise p = 0.002 (< p_th) and decode with `pymatching`, observing ε_L(5) < ε_L(3) and Λ > 1.",
                                ),
                                equation=r"p = 0.002 < p_{\text{th}} \implies \Lambda = \frac{\varepsilon_L(d=3)}{\varepsilon_L(d=5)} > 1",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Inversión de pendiente por encima del umbral (p = 0.015)", en="Step 3 · Slope inversion above threshold (p = 0.015)"),
                                explanation=BiText(
                                    es="Repetimos el muestreo a p = 0.015 (> p_th): al exceder la capacidad de emparejamiento, el parche mayor d=5 falla con más frecuencia que d=3, dando Λ < 1.",
                                    en="Repeat sampling at p = 0.015 (> p_th): exceeding the fault-tolerance threshold causes the larger d=5 patch to fail more often than d=3, yielding Λ < 1.",
                                ),
                                equation=r"p = 0.015 > p_{\text{th}} \implies \Lambda = \frac{\varepsilon_L(d=3)}{\varepsilon_L(d=5)} < 1",
                            ),
                        ],
                        result=BiText(
                            es="La simulación confirma supresión exponencial sub-umbral (Λ > 1 a p=0.002) e inversión sobre-umbral (Λ < 1 a p=0.015) sobre grafos espacio-temporales 3D exactos.",
                            en="Simulation confirms below-threshold exponential suppression (Λ > 1 at p=0.002) and above-threshold inversion (Λ < 1 at p=0.015) on exact 3D space-time matching graphs.",
                        ),
                        verification_code=(
                            "import numpy as np\n"
                            "import stim\n"
                            "import pymatching\n\n"
                            "z_stabs = [[0, 1, 3, 4], [4, 5, 7, 8], [3, 6], [2, 5]]\n"
                            "x_stabs = [[1, 2, 4, 5], [3, 4, 6, 7], [0, 1], [7, 8]]\n"
                            "Hz = np.zeros((4, 9), dtype=int)\n"
                            "Hx = np.zeros((4, 9), dtype=int)\n"
                            "for i, qs in enumerate(z_stabs):\n"
                            "    Hz[i, qs] = 1\n"
                            "for i, qs in enumerate(x_stabs):\n"
                            "    Hx[i, qs] = 1\n"
                            "xl = np.array([1, 0, 0, 1, 0, 0, 1, 0, 0], dtype=int)\n"
                            "zl = np.array([1, 1, 1, 0, 0, 0, 0, 0, 0], dtype=int)\n"
                            "print(f'Surface CSS commute={bool(np.all((Hx @ Hz.T) % 2 == 0))}, XL_Z_anticomm={int((xl @ zl) % 2)}')\n\n"
                            "shots = 2000\n"
                            "for regime, p in [('below_threshold', 0.002), ('above_threshold', 0.015)]:\n"
                            "    rates = {}\n"
                            "    for d in (3, 5):\n"
                            "        c = stim.Circuit.generated(\n"
                            "            'surface_code:rotated_memory_z',\n"
                            "            rounds=d,\n"
                            "            distance=d,\n"
                            "            after_clifford_depolarization=p,\n"
                            "            after_reset_flip_probability=p,\n"
                            "            before_measure_flip_probability=p,\n"
                            "            before_round_data_depolarization=p,\n"
                            "        )\n"
                            "        dem = c.detector_error_model(decompose_errors=True)\n"
                            "        matcher = pymatching.Matching.from_detector_error_model(dem)\n"
                            "        dets, obs = c.compile_detector_sampler(seed=100 + d).sample(shots=shots, separate_observables=True)\n"
                            "        preds = matcher.decode_batch(dets)\n"
                            "        rates[d] = float(np.mean(np.any(preds != obs, axis=1)))\n"
                            "    lam = rates[3] / rates[5] if rates[5] > 0 else float('inf')\n"
                            "    print(f'{regime} p={p}: P_L(d=3)={rates[3]:.4f}, P_L(d=5)={rates[5]:.4f}, Lambda={lam:.2f}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Errores Temporales (Grafos 3D) y el Cuello de Botella de Sobrecarga Física",
                        en="4. Measurement Errors (3D Space-Time Graphs) & the Physical Overhead Bottleneck",
                    ),
                    body=BiText(
                        es=(
                            "Al pasar de un simulador didáctico bidimensional a un chip físico criogénico o de átomos neutros, emergen cuatro fenómenos críticos que gobiernan la ingeniería del Surface Code:\n\n"
                            "* **Rondas ruidosas y pesos espacio-temporales en el grafo 3D:** en un laboratorio ideal de 1 ronda asumimos que los síndromes reportados son 100% veraces. En hardware real, la medición dispersiva o de fluorescencia de la ancilla sufre errores de lectura $q \\sim 0.3\\% - 1\\%$. Si una ancilla falla en el ciclo $t$, el estabilizador parece invertirse en $t$ y volver a la normalidad en $t+1$, generando dos eventos de detección verticales ($D_t = 1, D_{t+1} = 1$) separados únicamente en tiempo! Por ello, cualquier operación lógica (incluidas fusiones de Lattice Surgery) requiere repetir $O(d)$ rondas de síndrome y ejecutar MWPM sobre un grafo 3D cuyas aristas espaciales y temporales llevan pesos log-verosimilitud $w_e = \\ln((1 - p_e)/p_e)$. Además, errores de puerta de dos qubits (como $I\\otimes Z$ o $Z\\otimes Z$ en CNOTs) crean aristas **diagonales espacio-temporales** en el DEM que unen una plaqueta en $t$ con una vecina en $t+1$.\n"
                            "* **Fugas fuera del subespacio computacional (*leakage*) y *crosstalk*:** los qubits físicos como los *transmon* no son sistemas ideales de 2 niveles sino osciladores anarmónicos; una excitación accidental $|1\\rangle \\to |2\\rangle$ (*leakage*) no equivale a un error $X, Y, Z$, sino que permanece atascada durante decenas de ciclos corrompiendo todas las plaquetas adyacentes hasta aplicar protocolos activos de **LRL (Leakage Reduction Units)** o *reset* de datos. Asimismo, pulsos de lectura largos acumulan decaimiento $T_1$ y diafonía (*crosstalk*) correlacionada que degrada $\\Lambda$ si el decodificador supone ruido independiente.\n"
                            "* **Conversión a borrado (*erasure conversion*):** en arquitecturas *dual-rail* superconductoras o átomos neutros metaestables ($^{171}\\text{Yb}$), detectar en qué qubit ocurrió una fuga convierte errores de Pauli desconocidos en **borrados localizados** (*erasures*), elevando el umbral del Surface Code hacia $p_{\\text{th}} \\sim 4\\%$ y duplicando el exponente efectivo de supresión.\n"
                            "* **El muro de escala de 1,000:1 en algoritmos útiles:** supongamos un procesador excelente con $p = 10^{-3}$ ($\\Lambda \\approx 3 - 4$ por cada $+2$ de distancia). Para ejecutar algoritmos químicamente útiles o criptográficos (que requieren $10^8 - 10^{12}$ operaciones lógicas sin fallo, es decir $\\varepsilon_L \\sim 10^{-10}$), necesitamos $d \\approx 21 - 25$. Como cada parche rotado consume $N_{\\text{tot}} = 2d^2 - 1$ qubits físicos, un **solo qubit lógico** exige entre **881 y 1,249 qubits físicos** (más espacio de enrutamiento para Lattice Surgery y fábricas de estados mágicos)! Construir 1,000 qubits lógicos costaría más de un millón de qubits físicos. Este cuello de botella espacial es la motivación directa del salto hacia códigos **qLDPC** de tasa constante en la Lección 3."
                        ),
                        en=(
                            "Transitioning from an idealized 2D code-capacity toy model to real cryogenic or neutral-atom hardware reveals four dominant engineering realities governing Surface Code deployment:\n\n"
                            "* **Noisy readout and 3D space-time edge weights:** in a 1-round simulator we assume reported syndromes never lie. In real QPUs, dispersive microwave or optical fluorescence readout fails with probability $q \\sim 0.3\\% - 1\\%$, flipping $m_t$ once and firing two vertically aligned detection events ($D_t = 1, D_{t+1} = 1$) at the exact same spatial plaquette! Every fault-tolerant memory block or Lattice Surgery merge must therefore repeat $O(d)$ syndrome rounds and decode via MWPM on a 3D space-time graph whose spatial and temporal edges carry log-likelihood weights $w_e = \\ln((1 - p_e)/p_e)$. Furthermore, two-qubit gate faults (such as $I \\otimes Z$ or $Z \\otimes Z$ during CNOTs) introduce **diagonal space-time edges** inside the DEM linking a plaquette at round $t$ to its spatial neighbor at $t+1$.\n"
                            "* **Leakage out of the computational subspace and correlated crosstalk:** physical superconducting transmons are weakly anharmonic oscillators rather than pure two-level qubits. Accidental excitation into $|2\\rangle$ (*leakage*) is not a Pauli error; left unchecked, a leaked qubit corrupts adjacent parity checks across dozens of cycles until active **Leakage Reduction Units (LRUs)** or multi-level reset pulses return population to $\\{|0\\rangle, |1\\rangle\\}$. Similarly, long dispersive readout windows accumulate $T_1$ decay and spatial crosstalk that degrade $\\Lambda$ unless decoders model correlated DEM hyperedges.\n"
                            "* **Hardware erasure conversion:** architectures built on dual-rail superconducting cavities or metastable $^{171}\\text{Yb}$ neutral atoms actively flag leakage out of the computational manifold, converting unknown Pauli errors into **located erasures** whose known positions boost the Surface Code threshold toward $p_{\\text{th}} \\sim 4\\%$ and double the effective error-suppression exponent.\n"
                            "* **The 1,000:1 physical-to-logical overhead wall:** suppose hardware reaches $p = 10^{-3}$ with suppression factor $\\Lambda \\approx 3 - 4$ per $+2$ distance step. Deep fault-tolerant algorithms in quantum chemistry or cryptography demand $10^8 - 10^{12}$ logical gate operations, requiring $\\varepsilon_L \\sim 10^{-10}$ per cycle and distance $d \\approx 21 - 25$. Since each rotated patch needs $N_{\\text{tot}} = 2d^2 - 1$ physical qubits, **a single logical qubit** consumes **881 to 1,249 physical qubits** (before adding Lattice Surgery routing buses and magic state factories). Scaling to 1,000 logical qubits would exceed one million physical qubits, motivating the leap to constant-rate **qLDPC** codes in Lesson 3."
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-surface-spacetime",
                        prompt=BiText(
                            es="En un experimento real de Surface Code en hardware ruidoso, ¿por qué se repiten d rondas de extracción de síndrome antes de concluir una operación lógica en vez de medir una sola vez?",
                            en="In real Surface Code hardware experiments, why must stabilizer syndromes be extracted across ~d repeated rounds instead of just 1 round?",
                        ),
                        options=[
                            BiText(es="Para separar fallos persistentes de datos frente a errores de lectura 3D", en="To separate persistent data errors from readout flips on 3D graphs"),
                            BiText(es="Para esperar a que T1 suba asintóticamente durante la calibración RF", en="To let physical T1 lifetimes grow passively across RF calibration"),
                            BiText(es="Porque las puertas físicas CNOT solo se activan tras completar d ciclos", en="Because superconducting CNOT pulses only engage after d cycles"),
                        ],
                        correct_index=0,
                        misconception_tag="t1-t2-decoherence",
                        explanation=BiText(
                            es="Los cambios entre ronda t y ronda t+1 (detection events) emparejan errores de datos en el espacio y errores de medición a lo largo del eje temporal.",
                            en="Space-time detection events (differences between round t and t+1) pair data errors spatially and measurement flips along time.",
                        ),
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
                        BiText(es="Se reduce exactamente a la mitad (2× menor de forma lineal en distancia)", en="Exactly halved (2× lower linearly as extra distance grows slowly)"),
                        BiText(es="Se reduce apenas un 10% debido al ruido adicional de lectura ancilla", en="Reduced only 10% due to extra ancilla readout errors per cycle"),
                        BiText(es="Aumenta 8× al tener mayor número de qubits físicos expuestos al ruido", en="Increases 8× because more physical qubits suffer continuous noise"),
                        BiText(es="Se reduce 8× (2³ = 8 veces menor tras tres saltos de +2)", en="Reduced 8× (2³ = 8 times lower across three Δd=+2 jumps)"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="De d=3 a d=9 hay tres saltos de Δd=2 (3→5→7→9), por lo que el error lógico se divide por Λ³ = 2³ = 8.",
                        en="d=3 → 5 → 7 → 9 spans three Δd=2 steps, cutting logical error by Λ³ = 2³ = 8.",
                    ),
                    tier2_prompt=BiText(
                        es="Verifica la fórmula escalar exacta de supresión lógica p_L(d) al aumentar distancia de d=3 a d=9:",
                        en="Verify the exact scaling law for logical error p_L(d) when increasing distance from d=3 to d=9:",
                    ),
                    tier2_options=[
                        BiText(
                            es="De d=3 a d=9 hay 6 saltos unitarios, por lo que el error decae linealmente 2 × 6 = 12 veces",
                            en="Between d=3 and d=9 there are 6 units, cutting logical errors linearly by 2 × 6 = 12×",
                        ),
                        BiText(
                            es="De d=3→5→7→9 hay tres incrementos Δd=+2, dividiendo p_L por Λ³ = 2³ = 8",
                            en="Going 3→5→7→9 takes three Δd=+2 jumps, dividing p_L by Λ³ = 2³ = 8",
                        ),
                        BiText(
                            es="El factor Λ se aplica por cada qubit físico añadido: Λ^{81-9} = 2^{72}",
                            en="Factor Λ compounds per physical data qubit added: Λ^{81-9} = 2^{72}",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Por definición experimental (Google Willow/Sycamore), p_L ∝ Λ^{-(d+1)/2}, bajando en factor Λ por cada +2 de distancia bajo umbral.",
                        en="Under sub-threshold QEC scaling, p_L ∝ Λ^{-(d+1)/2}, suppressing logical error by factor Λ each Δd=+2 step.",
                    ),
                ),
                QuizQuestion(
                    id="q2-lattice-surgery",
                    prompt=BiText(
                        es="¿Para qué sirve la técnica de Lattice Surgery en procesadores planos con Surface Code?",
                        en="What is Lattice Surgery used for in planar Surface Code architectures?",
                    ),
                    options=[
                        BiText(es="Para fabricar uniones Josephson con menor fluctuación crítica en placa", en="To anneal Josephson junctions with lower critical variance on wafer"),
                        BiText(es="Para enfriar pasivamente las líneas coaxiales hacia el plato base 15 mK", en="To passively cool microwave coaxial wiring toward the 15 mK plate"),
                        BiText(es="Para ejecutar puertas CNOT midiendo fronteras locales", en="To run logical CNOTs by merging local patch borders"),
                        BiText(es="Para suprimir por completo todos los decodificadores MWPM en tiempo real", en="To eliminate real-time MWPM syndrome decoders completely on chip"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Lattice Surgery evita movimientos de larga distancia implementando mediciones conjuntas XX/ZZ mediante parches de enrutamiento locales.",
                        en="Lattice surgery avoids long-range physical routing by realizing joint Pauli measurements along patch boundaries.",
                    ),
                ),
                QuizQuestion(
                    id="q3-surface-rotated-count",
                    prompt=BiText(
                        es="¿Por qué se prefiere el Surface Code 'rotado' [[d², 1, d]] frente al Surface Code plano sin rotar [[2d² − 2d + 1, 1, d]]?",
                        en="Why is the rotated Surface Code [[d², 1, d]] preferred over the unrotated planar [[2d² − 2d + 1, 1, d]] layout?",
                    ),
                    options=[
                        BiText(es="Porque la versión rotada soporta puertas no-Clifford T transversales siempre", en="Because the rotated layout directly supports transversal T gates always"),
                        BiText(es="Logra la misma distancia d con casi la mitad de qubits (~d² vs ~2d²)", en="Hits identical distance d with nearly half the qubits (~d² vs ~2d²)"),
                        BiText(es="Porque exige conectividad global todo-con-todo reduciendo SWAPs lógicos", en="Because rotated patches use all-to-all long-range qubit links"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Rotar la red 45° recorta casi un factor 2 de qubits físicos para idéntica distancia lógica d (ej. 9 datos vs. 13 para d=3).",
                        en="Rotating the lattice by 45° cuts physical qubit requirements roughly in half for the exact same code distance d.",
                    ),
                ),
                QuizQuestion(
                    id="q4-surface-boundary",
                    prompt=BiText(
                        es="En el Surface Code rotado, ¿por qué los bordes tienen pares opuestos de 'fronteras rugosas/lisas' (dos horizontales para cadenas X y dos verticales para cadenas Z)?",
                        en="Why do Surface Code patches pair opposite boundaries (rough vs. smooth edges) along top/bottom vs. left/right?",
                    ),
                    options=[
                        BiText(es="Para separar X_L vertical de Z_L horizontal garantizando {X_L, Z_L}=0", en="So vertical X_L meets horizontal Z_L at an odd crossing ({X_L, Z_L}=0)"),
                        BiText(es="Únicamente para colorear plaquetas alternadas simétricas en los esquemas", en="Purely for visual alternating checkerboard contrast in schematic diagrams"),
                        BiText(es="Para apagar todos los estabilizadores interiores durante lattice surgery", en="To disable interior bulk parity checks during lattice surgery merges"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Un operador topológico que une un borde consigo mismo se contrae como producto de estabilizadores (identidad lógica); solo los caminos que unen bordes opuestos codifican X_L y Z_L.",
                        en="Boundary conditions ensure loops/self-edge chains reduce to stabilizer products while opposite-edge paths realize non-commuting X_L and Z_L.",
                    ),
                ),
                QuizQuestion(
                    id="q5-below-threshold-slope",
                    prompt=BiText(
                        es="Si el error físico p está POR ENCIMA del umbral (p > p_th), ¿qué le ocurre al error lógico ε_L cuando aumentamos la distancia de código d=3 → 5 → 7?",
                        en="When physical noise p sits ABOVE threshold (p > p_th), what happens to logical error ε_L as code distance scales d=3 → 5 → 7?",
                    ),
                    options=[
                        BiText(es="Sigue decayendo exponencialmente por mera redundancia de área 2D", en="Continues dropping exponentially simply via larger 2D patch area"),
                        BiText(es="Se vuelve exactamente 0.0 al compensarse errores X y Z entre sí", en="Cancels smoothly down to 0.0 once X and Z errors balance out"),
                        BiText(es="Empeora exponencialmente (Λ < 1): entra más ruido del que se corrige", en="Worsens exponentially (Λ < 1): extra noise outpaces syndrome decoding"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="¡Pruébalo en el benchmark de Surface Code 2D a p=16%! Encima del umbral, d=5 tiene PEOR tasa de fallo lógico que d=3.",
                        en="Verify this right in the 2D Surface Code benchmark at p=16%: above threshold, d=5 suffers HIGHER logical error than d=3!",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Por qué aumentar el tamaño d del parche agrava el error lógico cuando p > p_th?",
                        en="Tier 2 (Reasoning): Why does increasing patch distance d degrade logical fidelity when physical error sits at p > p_th?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque la razón (p/p_th) > 1 y el número combinatorio de cadenas de error crece más rápido que la supresión p^{(d+1)/2}, dando Λ < 1.",
                            en="Because ratio (p/p_th) > 1 and the combinatorial multiplicity of fault paths outgrows suppression p^{(d+1)/2}, yielding Λ < 1.",
                        ),
                        BiText(
                            es="Porque la Cota de Singleton prohíbe construir parches de Surface Code con distancia mayor o igual que d = 5.",
                            en="Because the Quantum Singleton Bound mathematically forbids building Surface Code patches at distance d >= 5.",
                        ),
                        BiText(
                            es="Porque los operadores lógicos X_L y Z_L comienzan a conmutar entre sí cuando d supera el valor 3.",
                            en="Because logical operators X_L and Z_L begin commuting with each other once patch distance exceeds 3.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="En el modelo combinatorial ε_L ∝ (p/p_th)^{(d+1)/2}, cruzar p > p_th invierte la base de la potencia exponencial haciéndola mayor que 1.",
                        en="In the combinatorial scaling law ε_L ∝ (p/p_th)^{(d+1)/2}, crossing p > p_th flips the exponential base above 1.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-surf-total-qubits",
                    prompt=BiText(
                        es="Un parche rotado de Surface Code `[[d^2, 1, d]]` de distancia $d = {d}$ emplea $d^2$ qubits de datos y $d^2 - 1$ ancillas de medición. Calcula el total de qubits físicos $N_{{\\text{{tot}}}} = 2d^2 - 1$.",
                        en="A rotated Surface Code patch `[[d^2, 1, d]]` of distance $d = {d}$ uses $d^2$ data qubits plus $d^2 - 1$ measurement ancillas. Compute the total physical qubit count $N_{{\\text{{tot}}}} = 2d^2 - 1$.",
                    ),
                    unit="qubits",
                    numeric_answer=17.0,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$N_{{\\text{{tot}}}} = 2d^2 - 1$ (para $d = {d}$)",
                        en="$N_{{\\text{{tot}}}} = 2d^2 - 1$ (for $d = {d}$)",
                    ),
                    explanation=BiText(
                        es="Para distancia $d = {d}$, hay ${d}^2$ datos y ${d}^2 - 1$ ancillas, totalizando $2({d}^2) - 1$ qubits físicos.",
                        en="At distance $d = {d}$, there are ${d}^2$ data qubits and ${d}^2 - 1$ ancillas, totaling $2({d}^2) - 1$ physical qubits.",
                    ),
                    variants=[
                        NumericVariant(params={"d": 3}, numeric_answer=17.0),
                        NumericVariant(params={"d": 5}, numeric_answer=49.0),
                        NumericVariant(params={"d": 7}, numeric_answer=97.0),
                    ],
                ),
                NumericQuestion(
                    id="num-surf-lambda-suppression",
                    prompt=BiText(
                        es="Un procesador QEC opera bajo umbral con factor de supresión $\\Lambda = {lam}$ por cada incremento $+2$ de distancia. Si a distancia $d_1 = {d1}$ la tasa de error lógico por ciclo es $\\varepsilon_L({d1}) = {eps1}$, calcula la tasa esperada $\\varepsilon_L({d2})$ a distancia $d_2 = {d2}$.",
                        en="A QEC processor operates below threshold with suppression factor $\\Lambda = {lam}$ per $+2$ distance increment. Given logical error per cycle $\\varepsilon_L({d1}) = {eps1}$ at distance $d_1 = {d1}$, compute $\\varepsilon_L({d2})$ at distance $d_2 = {d2}$.",
                    ),
                    unit="",
                    numeric_answer=0.003,
                    tolerance=0.0002,
                    formula_hint=BiText(
                        es="$\\varepsilon_L(d_2) = \\varepsilon_L(d_1)\\,\\Lambda^{{-(d_2 - d_1)/2}}$",
                        en="$\\varepsilon_L(d_2) = \\varepsilon_L(d_1)\\,\\Lambda^{{-(d_2 - d_1)/2}}$",
                    ),
                    explanation=BiText(
                        es="Entre $d_1 = {d1}$ y $d_2 = {d2}$ hay $({d2} - {d1})/2$ saltos de distancia $+2$, reduciendo ${eps1}$ por un factor ${lam}^{{({d2}-{d1})/2}}$.",
                        en="Between $d_1 = {d1}$ and $d_2 = {d2}$ there are $({d2} - {d1})/2$ steps of $+2$, dividing ${eps1}$ by ${lam}^{{({d2}-{d1})/2}}$.",
                    ),
                    variants=[
                        NumericVariant(params={"d1": 3, "d2": 7, "eps1": 0.012, "lam": 2.0}, numeric_answer=0.003),
                        NumericVariant(params={"d1": 3, "d2": 9, "eps1": 0.016, "lam": 2.0}, numeric_answer=0.002),
                        NumericVariant(params={"d1": 5, "d2": 9, "eps1": 0.009, "lam": 3.0}, numeric_answer=0.001),
                    ],
                ),
                NumericQuestion(
                    id="num-surf-threshold-scaling",
                    prompt=BiText(
                        es="Usando el modelo fenomenológico $\\varepsilon_L(d) = C\\,(p / p_{{\\text{{th}}}})^{{(d+1)/2}}$ con $C = {c}$, umbral $p_{{\\text{{th}}}} = {pth}$ y tasa física $p = {p}$, calcula $\\varepsilon_L(d)$ en porcentaje ($0$ a $100$) para distancia $d = {d}$.",
                        en="Using the phenomenological scaling model $\\varepsilon_L(d) = C\\,(p / p_{{\\text{{th}}}})^{{(d+1)/2}}$ with $C = {c}$, threshold $p_{{\\text{{th}}}} = {pth}$, and physical rate $p = {p}$, compute $\\varepsilon_L(d)$ as a percentage ($0$ to $100$) at distance $d = {d}$.",
                    ),
                    unit="%",
                    numeric_answer=0.40,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$\\varepsilon_L(\\%) = 100 \\cdot C \\cdot (p / p_{{\\text{{th}}}})^{{(d+1)/2}}$",
                        en="$\\varepsilon_L(\\%) = 100 \\cdot C \\cdot (p / p_{{\\text{{th}}}})^{{(d+1)/2}}$",
                    ),
                    explanation=BiText(
                        es="La razón $p/p_{{\\text{{th}}}} = {p}/{pth}$ elevada a $({d}+1)/2$ multiplicada por $100 \\cdot {c}$ entrega el error lógico porcentual por ciclo.",
                        en="Raising $p/p_{{\\text{{th}}}} = {p}/{pth}$ to power $({d}+1)/2$ and multiplying by $100 \\cdot {c}$ yields the logical error percentage per cycle.",
                    ),
                    variants=[
                        NumericVariant(params={"c": 0.1, "p": 0.002, "pth": 0.01, "d": 3}, numeric_answer=0.40),
                        NumericVariant(params={"c": 0.1, "p": 0.002, "pth": 0.01, "d": 5}, numeric_answer=0.08),
                        NumericVariant(params={"c": 0.1, "p": 0.001, "pth": 0.01, "d": 3}, numeric_answer=0.10),
                    ],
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
                Reference(
                    title="Surface Code Quantum Computing by Lattice Surgery",
                    authors_or_org="C. Horsman, A. G. Fowler, S. Devitt, R. Van Meter (NJP)",
                    year=2012,
                    url="https://arxiv.org/abs/1111.4022",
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
                es="Cómo romper la cota 2D de Bravyi-Terhal y reducir la sobrecarga de ~1000:1 a ~24:1 con códigos qLDPC Bivariate Bicycle ([[144,12,12]]), códigos bosónicos Cat/GKP, decodificadores BP+OSD y neuronales, Teorema Eastin-Knill y Magic State Cultivation.",
                en="Breaking the 2D Bravyi-Terhal ceiling to slash physical overhead from ~1000:1 toward ~24:1 with Bivariate Bicycle qLDPC codes ([[144,12,12]]), bosonic Cat/GKP qubits, BP+OSD & neural decoders, Eastin-Knill, and Magic State Cultivation.",
            ),
            difficulty="frontier",
            estimated_minutes=60,
            prerequisites=["qec-surface-threshold"],
            learning_objectives=[
                BiText(
                    es="Comparar la tasa de codificación k/n del Surface Code (O(1/d²)) con códigos qLDPC Bivariate Bicycle como [[144, 12, 12]] y derivar la conmutatividad abeliana H_X H_Z^T = 0 (mod 2).",
                    en="Compare the k/n encoding rate of Surface Codes (O(1/d²)) against Bivariate Bicycle qLDPC codes like [[144, 12, 12]] and derive abelian commutativity H_X H_Z^T = 0 (mod 2).",
                ),
                BiText(
                    es="Explicar cómo los códigos bosónicos Cat y GKP aprovechan espacios infinitos de osciladores armónicos y sesgo de ruido para simplificar el código exterior a repetición 1D.",
                    en="Explain how bosonic Cat and GKP codes leverage harmonic oscillator phase space and exponential noise bias to collapse 2D outer QEC into 1D repetition.",
                ),
                BiText(
                    es="Analizar la latencia de decodificación en tiempo real (MWPM vs. BP+OSD vs. AlphaQubit), el Teorema Eastin-Knill y el salto espacial de Magic State Cultivation.",
                    en="Analyze real-time decoder latency (MWPM vs. BP+OSD vs. AlphaQubit), the Eastin-Knill Theorem, and the spatial breakthrough of Magic State Cultivation.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. La Revolución qLDPC: Rompiendo la Cota 2D y el Código 'Gross' de IBM",
                        en="1. The qLDPC Revolution: Breaking the 2D Limit & IBM's Gross Code",
                    ),
                    body=BiText(
                        es=(
                            "El Surface Code rotado `[[d^2, 1, d]]` es topológicamente hermoso, pero arrastra una debilidad matemática severa: su **tasa de codificación** $k / n = 1 / d^2$ tiende a cero conforme aumentamos la distancia para ejecutar algoritmos largos. Peor aún, el **Teorema de No-Go de Bravyi-Poulin-Terhal (BPT, 2010)** demostró que cualquier código estabilizador con chequeos geométricamente locales en un plano euclidiano 2D obedece inexorablemente la cota $k d^2 = \\mathcal{O}(n)$. Ningún rediseño puramente planar de primeros vecinos puede escapar de esta penalización cuadrática en distancia.\n\n"
                            "La revolución de los **códigos qLDPC (*Quantum Low-Density Parity-Check*)** rompe este techo manteniendo dos propiedades simultáneas: (1) el **peso de cada chequeo** $w_c$ (qubits tocados por cada estabilizador) y el **grado de cada qubit** $w_q$ permanecen acotados por una constante pequeña independiente de $n$, pero (2) relajamos la localidad estricta 2D permitiendo algunas conexiones de medio o largo alcance. El primer puente algebraico sistemático fue el **producto hipergrafo de Tillich-Zémor (2014)**, que combina dos códigos lineales clásicos $H_1, H_2$ mediante $H_X = [H_1 \\otimes I \\mid I \\otimes H_2^T]$ y $H_Z = [I \\otimes H_2 \\mid H_1^T \\otimes I]$, alcanzando tasa constante $k = \\Theta(n)$ con distancia $d = \\Theta(\\sqrt{n})$. Posteriormente, Panteleev y Kalachev (2022) demostraron mediante productos equilibrados sobre expansores la existencia de códigos qLDPC **asintóticamente buenos** ($k = \\Theta(n)$ y $d = \\Theta(n)$ simultáneamente), resolviendo un problema abierto durante décadas.\n\n"
                            "En el frente práctico de hardware cercano, Bravyi et al. (IBM Quantum, *Nature* 2024) descubrieron la familia **Bivariate Bicycle (BB)** definida sobre álgebras grupales abelianas finitas, cuyos representantes incluyen `[[72, 12, 6]]`, el célebre **Gross Code `[[144, 12, 12]]`** (llamado así porque 144 equivale a una gruesa o *gross*) y `[[288, 12, 18]]`. El Gross Code codifica **$k = 12$ qubits lógicos con distancia $d = 12$** empleando solamente $n = 144$ qubits de datos y $144$ ancillas (**288 qubits físicos totales**, peso de chequeo constante $w_c = 6$, tasa de datos $k/n = 1/12$ y tasa física total $12/288 = 1/24$). Proteger los mismos 12 qubits lógicos a distancia 12 con 12 parches rotados de Surface Code requeriría $12 \\times (2 \\cdot 12^2 - 1) = 3,444$ qubits físicos (tasa física total $1/287$). Al igualar además el alto umbral de circuito del Surface Code ($p_{\\text{th}} \\approx 0.7\\%$), el Gross Code recorta la sobrecarga física en **~12×**, impulsando arquitecturas con acopladores biplanares o pinzas ópticas reconfigurables."
                        ),
                        en=(
                            "While the rotated Surface Code `[[d^2, 1, d]]` excels in planar simplicity, it suffers a harsh asymptotic bottleneck: its **encoding rate** $k/n = 1/d^2$ vanishes to zero as distance grows for deep quantum algorithms. Worse still, the **Bravyi-Poulin-Terhal (BPT, 2010) No-Go Bound** proves that any stabilizer code whose checks remain geometrically local in 2D Euclidean space must obey $k d^2 = \\mathcal{O}(n)$. No strictly nearest-neighbor 2D planar layout can escape this quadratic distance penalty.\n\n"
                            "**Quantum Low-Density Parity-Check (qLDPC)** codes shatter this 2D ceiling by preserving check sparsity while relaxing strict planar locality: both **check weight** $w_c$ (qubits per stabilizer) and **qubit degree** $w_q$ stay bounded by small constants independent of $n$, while sparse non-local couplings connect distant qubits across the processor. The first systematic algebraic bridge was the **Tillich-Zémor hypergraph product (2014)**, combining two classical LDPC parity matrices $H_1, H_2$ via $H_X = [H_1 \\otimes I \\mid I \\otimes H_2^T]$ and $H_Z = [I \\otimes H_2 \\mid H_1^T \\otimes I]$ to achieve constant rate $k = \\Theta(n)$ with distance $d = \\Theta(\\sqrt{n})$. Later, Panteleev and Kalachev (2022) constructed **asymptotically good qLDPC codes** ($k = \\Theta(n)$ and $d = \\Theta(n)$ simultaneously) using balanced products over expander graphs, resolving a decades-old open conjecture.\n\n"
                            "For near-term hardware deployment, Bravyi et al. (IBM Quantum, *Nature* 2024) discovered the **Bivariate Bicycle (BB)** code family over finite abelian group algebras, spanning `[[72, 12, 6]]`, the flagship **Gross Code `[[144, 12, 12]]`** (144 equals one gross), and `[[288, 12, 18]]`. The Gross Code protects **$k = 12$ logical qubits at distance $d = 12$** using just $n = 144$ data qubits plus $144$ check ancillas (**288 total physical qubits**, constant check weight $w_c = 6$, data encoding rate $k/n = 1/12$, and total physical rate $12/288 = 1/24$). By contrast, 12 independent rotated Surface Code patches at $d = 12$ consume $12 \\times (2 \\cdot 12^2 - 1) = 3,444$ physical qubits (total rate $1/287$)! Because the Gross Code also matches the Surface Code's high circuit-level threshold ($p_{\\text{th}} \\approx 0.7\\%$), it delivers an immediate **~12× physical-qubit reduction**, driving biplanar superconducting bridge and reconfigurable neutral-atom roadmaps."
                        ),
                    ),
                    equations=[
                        r"\text{Cota 2D BPT: } k d^2 = \mathcal{O}(n) \implies \frac{k}{n_{\text{Surface}}} = \frac{1}{d^2} \to 0 \quad \text{vs.} \quad \text{Gross Code: } [[144, 12, 12]] \;\; \left(\frac{k}{n} = \frac{1}{12}\right)",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-qldpc-rate",
                        prompt=BiText(
                            es="Comprueba antes de seguir: para proteger k = 12 qubits lógicos a distancia d = 12 usando 12 parches independientes de Surface Code rotado (cada uno [[144, 1, 12]] + 143 ancillas = 287 físicos), ¿cuántos qubits físicos totales harían falta vs. los 288 totales del Gross Code Bivariate Bicycle?",
                            en="Quick Check: protecting k = 12 logical qubits at distance d = 12 via 12 rotated Surface Code patches ([[144,1,12]] + 143 ancillas each) takes how many physical qubits vs. 288 total in IBM's Gross Code?",
                        ),
                        options=[
                            BiText(es="288 qubits físicos totales en ambos códigos por igual distancia lógica d=12", en="288 total physical qubits in both families for matched logical distance d=12"),
                            BiText(es="~3,444 físicos en Surface Code vs. 288 totales en Gross Code (~12×)", en="~3,444 physical qubits in Surface Code vs. 288 in Gross Code (~12×)"),
                            BiText(es="144 físicos únicamente en Surface Code al compartir fronteras ancillas", en="144 physical qubits in Surface Code by sharing boundary ancillas"),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="Surface Code solo guarda k=1 lógico por parche de ~287 qubits físicos (12 × 287 = 3,444), mientras Bivariate Bicycle [[144,12,12]] empaqueta k=12 lógicos en un solo bloque de 288 qubits.",
                            en="Surface Code stores only 1 logical qubit per ~287-qubit patch (12 × 287 = 3,444), whereas Gross Code packs all 12 logicals into 288 qubits!",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Códigos Bosónicos (Cat/GKP), Decodificadores en Tiempo Real y Magic State Cultivation",
                        en="2. Bosonic Codes (Cat/GKP), Real-Time Decoders & Magic State Cultivation",
                    ),
                    body=BiText(
                        es=(
                            "Más allá de los códigos discretos sobre múltiples qubits de dos niveles, tres avances convergentes redefinen las arquitecturas tolerantes a fallos de 2025-2026:\n\n"
                            "* **Códigos Bosónicos en osciladores armónicos (Cat y GKP):** un resonador de microondas o modo vibracional posee un espacio de Hilbert infinito-dimensional ($|0\\rangle, |1\\rangle, |2\\rangle, \\dots$) en un único elemento físico. Los **Cat qubits** (estabilizados mediante disipación de dos fotones $\\hat{a}^2 - \\alpha^2$ en plataformas como AWS Ocelot y Alice & Bob) codifican $|0_L\\rangle \\approx |+\\alpha\\rangle$ y $|1_L\\rangle \\approx |-\\alpha\\rangle$ en estados coherentes opuestos en el espacio de fases. Como el túnel entre $+\\alpha$ y $-\\alpha$ exige cruzar una barrera de amplitud $2\\alpha$, los errores bit-flip caen exponencialmente ($p_X \\propto e^{-2|\\alpha|^2}$), dejando como ruido dominante los phase-flips ($p_Z \\propto |\\alpha|^2$) y permitiendo reemplazar el código exterior 2D por una simple cadena de repetición 1D! Por su parte, los estados de rejilla **GKP (Gottesman-Kitaev-Preskill)** estabilizan desplazamientos conmutantes $S_q = e^{i2\\sqrt{\\pi}\\hat{q}}$ y $S_p = e^{-i2\\sqrt{\\pi}\\hat{p}}$ ($[\\hat{q},\\hat{p}]=i \\implies S_q S_p = e^{i4\\pi}S_p S_q = S_p S_q$), empaquetando información lógica en peines periódicos de espaciado $\\sqrt{\\pi}$ capaces de corregir desplazamientos continuos de cuadratura $|\\Delta q|, |\\Delta p| < \\sqrt{\\pi}/2$ dentro de una sola cavidad.\n"
                            "* **Decodificadores en tiempo real y el problema del *syndrome backlog*:** en hardware superconductor, cada ciclo de medición dura $\\sim 1\\,\\mu\\text{s}$ (frente a $\\sim 1\\,\\text{ms}$ en átomos neutros o iones). Para evitar una acumulación exponencial de síndromes pendientes (*backlog*) antes de aplicar puertas lógicas condicionales no-Clifford, el decodificador clásico debe sostener un rendimiento medio inferior al tiempo de ciclo. Mientras el Surface Code usa **MWPM** (Sparse Blossom) o **Union-Find** en tiempo casi lineal $O(n\\alpha(n))$, los códigos qLDPC generan hipergrafos donde un fallo dispara $w/2 \\ge 3$ chequeos, exigiendo algoritmos iterativos como **BP+OSD** (*Belief Propagation + Ordered Statistics Decoding*) o decodificadores neuronales basados en transformadores como **AlphaQubit** capaces de ingerir señales analógicas *soft I/Q* y correlaciones de *leakage*.\n"
                            "* **Teorema Eastin-Knill y Magic State Cultivation:** el **Teorema de Eastin-Knill (2009)** demuestra que ningún código QEC puede implementar un conjunto **universal** de compuertas lógicas de forma puramente transversal. Por ello, tras ejecutar Clifford transversales o por Lattice Surgery, las puertas no-Clifford ($T = \\operatorname{diag}(1, e^{i\\pi/4})$) se implementan inyectando **estados mágicos** $|T\\rangle = (|0\\rangle + e^{i\\pi/4}|1\\rangle)/\\sqrt{2}$ vía teleportación de puerta. Históricamente, purificar estados $|T\\rangle$ mediante **destilación 15-a-1** de Bravyi-Kitaev consumía enormes fábricas espaciales. En 2024-2025, **Magic State Cultivation** (Gidney, Shutty y Jones) combinó inyección sobre códigos de color pequeños, verificación post-seleccionada temprana (descartando intentos con defectos antes de expandir el parche) y crecimiento controlado (*grafting*) hasta el código destino, alcanzando fidelidades $\\sim 10^{-9}$ con un volumen espacio-temporal **~10× menor** que las fábricas clásicas."
                        ),
                        en=(
                            "Alongside multi-qubit qLDPC blocks, three hardware-algorithmic pillars define the 2025-2026 fault-tolerance frontier:\n\n"
                            "* **Bosonic Codes inside harmonic oscillators (Cat & GKP):** a single microwave resonator or trapped-ion motional mode naturally hosts an infinite-dimensional Fock Hilbert space ($|0\\rangle, |1\\rangle, |2\\rangle, \\dots$) inside one physical hardware element. **Cat qubits** (stabilized via engineered two-photon dissipation $\\hat{a}^2 - \\alpha^2$ in platforms such as AWS Ocelot and Alice & Bob) encode $|0_L\\rangle \\approx |+\\alpha\\rangle$ and $|1_L\\rangle \\approx |-\\alpha\\rangle$ in opposite-phase coherent states. Because bit-flips must tunnel across phase-space separation $2\\alpha$, $p_X$ drops exponentially ($p_X \\propto e^{-2|\\alpha|^2}$), concentrating errors almost exclusively into phase-flips ($p_Z \\propto |\\alpha|^2$) and collapsing the outer 2D surface patch into a compact 1D repetition chain! Complementary **GKP (Gottesman-Kitaev-Preskill)** grid states stabilize commuting quadrature shift operators $S_q = e^{i2\\sqrt{\\pi}\\hat{q}}$ and $S_p = e^{-i2\\sqrt{\\pi}\\hat{p}}$ ($[\\hat{q},\\hat{p}]=i \\implies S_q S_p = e^{i4\\pi}S_p S_q = S_p S_q$), packing logical qubits into periodic $\\sqrt{\\pi}$-spaced combs that correct analog displacement shifts $|\\Delta q|, |\\Delta p| < \\sqrt{\\pi}/2$ directly within a single cavity.\n"
                            "* **Real-time decoders & the syndrome backlog problem:** superconducting QPUs execute syndrome cycles every $\\sim 1\\,\\mu\\text{s}$ (versus $\\sim 1\\,\\text{ms}$ in neutral atoms or trapped ions). Whenever classical decoding throughput lags behind hardware cycle duration, conditional non-Clifford feedforward operations stall under an exponential **syndrome backlog**. While Surface Codes leverage near-linear $O(n\\alpha(n))$ **MWPM** (Sparse Blossom) or **Union-Find** decoders, general qLDPC codes produce Tanner hypergraphs where a single qubit fault lights $w/2 \\ge 3$ checks, requiring iterative **BP+OSD** (*Belief Propagation + Ordered Statistics Decoding*) or transformer neural decoders such as **AlphaQubit** that ingest analog *soft I/Q* readout and leakage correlations.\n"
                            "* **Eastin-Knill Theorem & Magic State Cultivation:** the **Eastin-Knill Theorem (2009)** proves that no QEC code admits a computationally universal gate set composed entirely of transversal gates. Consequently, after executing transversal or Lattice Surgery Clifford gates, non-Clifford rotations ($T = \\operatorname{diag}(1, e^{i\\pi/4})$) require injecting **magic states** $|T\\rangle = (|0\\rangle + e^{i\\pi/4}|1\\rangle)/\\sqrt{2}$ via gate teleportation. Legacy **15-to-1 Bravyi-Kitaev distillation** factories consumed vast physical footprints; **Magic State Cultivation** (Gidney, Shutty & Jones, 2024-2025) replaces giant factories by injecting $|T\\rangle$ into a small post-selected color code, discarding flagged defects early before growing the patch, and grafting onto the target Surface Code to reach $\\sim 10^{-9}$ infidelity at roughly **10× smaller** spacetime volume."
                        ),
                    ),
                    equations=[
                        r"p_X(\text{Cat}) \propto e^{-2|\alpha|^2} \ll p_Z(\text{Cat}) \propto |\alpha|^2 \implies \text{QEC exterior 1D en lugar de 2D}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Álgebra Bivariate Bicycle, Teorema Eastin-Knill y Reducción 1D por Sesgo Cat",
                            en="Formal Proof · Bivariate Bicycle Commutativity, Eastin-Knill Trade-off & Cat-Qubit 1D Reduction",
                        ),
                        summary=BiText(
                            es="Cómo el anillo conmutativo F_2[x,y]/(x^l-1, y^m-1) fuerza H_X H_Z^T = 0 (mod 2), por qué la continuidad de grupos de Lie prohíbe puertas universales transversales y cuánto ahorra el sesgo bosónico.",
                            en="How the commutative group algebra F_2[x,y]/(x^l-1, y^m-1) forces H_X H_Z^T = 0 (mod 2), why Lie-group continuity forbids universal transversal gates, and the exact Cat-qubit outer savings.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Ortogonalidad CSS automática en códigos Bivariate Bicycle", en="Step 1 · Automatic CSS orthogonality in Bivariate Bicycle codes"),
                                explanation=BiText(
                                    es="Definimos matrices circulantes S_x = C_l ⊗ I_m y S_y = I_l ⊗ C_m sobre F_2 de tamaño lm x lm, donde C_r es la matriz de desplazamiento cíclico r x r. Como S_x S_y = S_y S_x, cualesquiera polinomios A(S_x, S_y) y B(S_x, S_y) conmutan (AB = BA). Fijando H_X = [A | B] y H_Z = [B^T | A^T] sobre n = 2lm qubits, la transpuesta H_Z^T = [B; A] cumple H_X H_Z^T = AB + BA = 2AB ≡ 0 (mod 2).",
                                    en="Define lm x lm circulant shift matrices S_x = C_l ⊗ I_m and S_y = I_l ⊗ C_m over F_2. Because S_x S_y = S_y S_x, any two polynomials A(S_x, S_y) and B(S_x, S_y) commute (AB = BA). Setting H_X = [A | B] and H_Z = [B^T | A^T] on n = 2lm data qubits gives H_Z^T = [B; A], hence H_X H_Z^T = AB + BA = 2AB ≡ 0 (mod 2).",
                                ),
                                equation=r"H_X = [A \mid B], \; H_Z = [B^T \mid A^T] \implies H_X H_Z^T = AB + BA \equiv 0 \pmod 2",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Esencia del Teorema de Eastin-Knill (grupos de Lie transversales)", en="Step 2 · Core of the Eastin-Knill Theorem (transversal Lie groups)"),
                                explanation=BiText(
                                    es="El conjunto de puertas lógicas transversales G = ⊗_i U_i que preservan el espacio de código C forma un subgrupo de Lie cerrado del grupo unitario. Si fuera universal sería denso, haciendo su componente conexa de la identidad no trivial con generadores locales H = ∑_i h_i que preservan C. Pero en todo código que detecta errores de peso 1 (d >= 2), la condición de Knill-Laflamme fuerza P_C h_i P_C = c_i P_C, luego la componente conexa actúa trivialmente como fase global, dejando un grupo lógico transversal finito (no universal).",
                                    en="The set of code-preserving transversal gates G = ⊗_i U_i forms a closed Lie subgroup. Were it universal, it would be dense, forcing a non-trivial connected identity component generated by local Hamiltonians H = ∑_i h_i preserving C. For any code detecting weight-1 errors (d >= 2), Knill-Laflamme forces P_C h_i P_C = c_i P_C, so the connected component acts trivially on C and the logical transversal group must be finite (non-universal).",
                                ),
                                equation=r"P_{\mathcal{C}} h_i P_{\mathcal{C}} = c_i P_{\mathcal{C}} \implies \text{Grupo transversal lógico } \mathcal{G}_{\text{trans}} / \mathcal{S} \text{ es finito}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Compresión de área 2D -> 1D por sesgo exponencial Cat", en="Step 3 · 2D -> 1D outer code compression via exponential Cat bias"),
                                explanation=BiText(
                                    es="Si el canal físico satisface p_X << ε_target (mediante |α|^2 suficientemente grande en un qubit Cat), el código exterior solo necesita suprimir p_Z mediante d_Z repeticiones lineales (N_1D = 2d - 1 con ancillas) en vez de d^2 datos en 2D (N_2D = 2d^2 - 1), reduciendo el recuento físico en un factor (2d^2 - 1)/(2d - 1) ~ d.",
                                    en="Once hardware dissipation guarantees p_X << ε_target at large |α|^2, the outer QEC layer only suppresses Z flips via a 1D repetition chain (N_1D = 2d - 1 total qubits) rather than a 2D surface patch (N_2D = 2d^2 - 1), yielding an O(d) spatial saving factor (2d^2 - 1)/(2d - 1).",
                                ),
                                equation=r"\frac{N_{\text{Surface}}(d)}{N_{\text{Cat-1D}}(d)} = \frac{2d^2 - 1}{2d - 1} \approx d \quad (d=11 \Rightarrow 11.48\times)",
                            ),
                        ],
                        takeaway=BiText(
                            es="La conmutatividad polinomial en BB-qLDPC rompe la cota 2D, Eastin-Knill explica por qué necesitamos Magic State Cultivation para puertas T, y el sesgo bosónico Cat convierte el escalado O(d²) en O(d).",
                            en="Polynomial commutativity in BB-qLDPC breaks the 2D BPT bound, Eastin-Knill mandates Magic State Cultivation for T gates, and bosonic Cat bias collapses O(d²) outer QEC down to O(d).",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Numérico y Código: Construcción Algebraica BB-qLDPC y Rango Exacto sobre F₂",
                        en="3. Worked Numerical Example: Exact Bivariate Bicycle Construction & GF(2) Rank Verification",
                    ),
                    body=BiText(
                        es=(
                            "Comprobemos con álgebra lineal exacta sobre el cuerpo finito $\\mathbb{F}_2$ cómo nacen los parámetros del código **BB-72 (`[[72, 12, 6]]`)** y del célebre **Gross Code (`[[144, 12, 12]]`)** de IBM:\n"
                            "1. Elegimos las dimensiones del toro discreto $(\\ell, m)$: $(\\ell=6, m=6)$ para BB-72 ($n = 2\\ell m = 72$) y $(\\ell=12, m=6)$ para el Gross Code ($n = 2\\ell m = 144$).\n"
                            "2. Construimos los dos operadores de desplazamiento cíclico $S_x = C_\\ell \\otimes I_m$ y $S_y = I_\\ell \\otimes C_m$ y formamos los dos polinomios de peso 3 definidos en Bravyi et al. (2024): $A = S_x^3 + S_y + S_y^2 \\pmod 2$ y $B = S_y^3 + S_x + S_x^2 \\pmod 2$. Cada matriz bloque cuadrada de tamaño $\\ell m \\times \\ell m$ contiene exactamente 3 unos por fila y por columna.\n"
                            "3. Ensamblamos $H_X = [A \\mid B]$ y $H_Z = [B^T \\mid A^T]$. Cada fila de $H_X$ y $H_Z$ tiene peso $3 + 3 = 6$ (baja densidad constante). Aunque $H_X$ y $H_Z$ tienen $\\ell m$ filas cada una, las relaciones algebraicas del ideal polinomial generado por $(A, B)$ en $\\mathbb{F}_2[x,y]/(x^\\ell - 1, y^m - 1)$ introducen exactamente 6 dependencias lineales redundantes entre chequeos de cada sector ($\\operatorname{rank}_2(H_X) = \\operatorname{rank}_2(H_Z) = \\ell m - 6$)! Específicamente, para el Gross Code ($\\ell m = 72$), $\\operatorname{rank}_2(H_X) = \\operatorname{rank}_2(H_Z) = 66$, por lo que:\n\n"
                            "$$k = n - \\operatorname{rank}_2(H_X) - \\operatorname{rank}_2(H_Z) = 144 - 66 - 66 = 12\\text{ qubits lógicos}$$\n\n"
                            "La misma estructura de 6 redundancias por sector aparece en BB-72 ($\\ell m = 36 \\implies \\operatorname{rank}_2 = 30 \\implies k = 72 - 30 - 30 = 12$). En el `WorkedExample` inferior ejecutamos eliminación gaussiana exacta módulo 2 en NumPy sobre tanto BB-72 como Gross-144 (confirmando $k = 12$, peso 6 y $H_X H_Z^T \\equiv 0 \\pmod 2$), junto con una simulación en `stim` + `pymatching` de un código de repetición 1D de distancia $d=5$ ($2d - 1 = 9$ qubits totales frente a $2d^2 - 1 = 49$ en Surface Code 2D) representando la capa exterior de un qubit bosónico Cat con sesgo de fase."
                        ),
                        en=(
                            "Let us verify via exact linear algebra over the finite field $\\mathbb{F}_2$ how **BB-72 (`[[72, 12, 6]]`)** and IBM's flagship **Gross Code (`[[144, 12, 12]]`)** derive their exact logical qubit counts:\n"
                            "1. Pick discrete torus dimensions $(\\ell, m)$: $(\\ell=6, m=6)$ for BB-72 ($n = 2\\ell m = 72$) and $(\\ell=12, m=6)$ for the Gross Code ($n = 2\\ell m = 144$).\n"
                            "2. Form commuting cyclic shift matrices $S_x = C_\\ell \\otimes I_m$ and $S_y = I_\\ell \\otimes C_m$, and evaluate the two weight-3 polynomials from Bravyi et al. (2024): $A = S_x^3 + S_y + S_y^2 \\pmod 2$ and $B = S_y^3 + S_x + S_x^2 \\pmod 2$. Each $\\ell m \\times \\ell m$ square block carries exactly 3 ones per row and per column.\n"
                            "3. Assemble $H_X = [A \\mid B]$ and $H_Z = [B^T \\mid A^T]$. Every check row has weight $3 + 3 = 6$ (strictly constant-degree LDPC). Although $H_X$ and $H_Z$ each contain $\\ell m$ rows, algebraic relations inside the polynomial ideal generated by $(A, B)$ over $\\mathbb{F}_2[x,y]/(x^\\ell - 1, y^m - 1)$ introduce exactly 6 redundant linear dependencies among checks in each sector ($\\operatorname{rank}_2(H_X) = \\operatorname{rank}_2(H_Z) = \\ell m - 6$). Specifically, for the Gross Code ($\\ell m = 72$), $\\operatorname{rank}_2(H_X) = \\operatorname{rank}_2(H_Z) = 66$, leaving:\n\n"
                            "$$k = n - \\operatorname{rank}_2(H_X) - \\operatorname{rank}_2(H_Z) = 144 - 66 - 66 = 12\\text{ logical qubits}$$\n\n"
                            "The exact same 6-redundancy structure yields $k = 72 - 30 - 30 = 12$ for BB-72. In the `WorkedExample` below we run exact GF(2) Gaussian elimination in NumPy on both BB-72 and Gross-144 (verifying $k = 12$, check weight 6, and $H_X H_Z^T \\equiv 0 \\pmod 2$), paired with a `stim` + `pymatching` 1D repetition simulation at $d=5$ ($2d - 1 = 9$ total qubits versus $2d^2 - 1 = 49$ in 2D Surface Code) modeling a phase-biased Cat-qubit outer layer."
                        ),
                    ),
                    equations=[
                        r"H_X = \begin{bmatrix} A & B \end{bmatrix},\; H_Z = \begin{bmatrix} B^T & A^T \end{bmatrix} \implies H_X H_Z^T = A B + B A \equiv 0 \pmod 2",
                        r"k = 2\ell m - \operatorname{rank}_2(H_X) - \operatorname{rank}_2(H_Z) = 144 - 66 - 66 = 12",
                    ],
                    code_example=(
                        "import numpy as np\n\n"
                        "# Demonstrate tiny Commuting Circulant CSS Construction (like Bivariate Bicycle qLDPC)\n"
                        "m = 7\n"
                        "S = np.roll(np.eye(m, dtype=int), 1, axis=1)  # cyclic shift matrix\n"
                        "A = (np.eye(m, dtype=int) + S + np.linalg.matrix_power(S, 3)) % 2\n"
                        "B = (np.eye(m, dtype=int) + np.linalg.matrix_power(S, 2) + np.linalg.matrix_power(S, 4)) % 2\n"
                        "Hx = np.hstack([A, B])\n"
                        "Hz = np.hstack([B.T, A.T])\n"
                        "print('Shape:', Hx.shape, 'Check weights:', Hx.sum(axis=1).tolist())\n"
                        "print('CSS Hx @ Hz.T mod 2 == 0?:', np.all((Hx @ Hz.T) % 2 == 0))\n"
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Rango GF(2) de BB-72 / Gross-144 y Capa Exterior 1D Cat en Stim",
                            en="Worked Example · Exact GF(2) Rank of BB-72 / Gross-144 & 1D Cat Outer Code in Stim",
                        ),
                        problem=BiText(
                            es="Construye las matrices exactas $H_X = [A|B]$ y $H_Z = [B^T|A^T]$ de BB-72 ($\\ell=6, m=6$) y Gross-144 ($\\ell=12, m=6$), calcula $k = n - \\operatorname{rank}_2(H_X) - \\operatorname{rank}_2(H_Z)$ por eliminación gaussiana en $\\mathbb{F}_2$ y verifica la supresión 1D de ruido de fase con `stim` + `pymatching`.",
                            en="Construct exact $H_X = [A|B]$ and $H_Z = [B^T|A^T]$ for BB-72 ($\\ell=6, m=6$) and Gross-144 ($\\ell=12, m=6$), compute $k = n - \\operatorname{rank}_2(H_X) - \\operatorname{rank}_2(H_Z)$ via exact $\\mathbb{F}_2$ Gaussian elimination, and verify 1D phase-biased suppression via `stim` + `pymatching`.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Generación polinomial de A y B sobre el toro (l, m)", en="Step 1 · Polynomial construction of A and B over torus (l, m)"),
                                explanation=BiText(
                                    es="Generamos S_x y S_y mediante productos de Kronecker de desplazamientos cíclicos y evaluamos A = S_x^3 + S_y + S_y^2 y B = S_y^3 + S_x + S_x^2 módulo 2, confirmando peso 6 por chequeo.",
                                    en="Build S_x and S_y via Kronecker products of cyclic shifts and evaluate A = S_x^3 + S_y + S_y^2 and B = S_y^3 + S_x + S_x^2 mod 2, verifying weight-6 checks.",
                                ),
                                equation=r"A = S_x^3 + S_y + S_y^2, \quad B = S_y^3 + S_x + S_x^2 \pmod 2",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Eliminación Gaussiana sobre F_2 y cálculo de tasa k/n", en="Step 2 · Exact F_2 Gaussian elimination and k/n encoding rate"),
                                explanation=BiText(
                                    es="Calculamos rank_2(H_X) y rank_2(H_Z) recuperando exactamente k=12 para BB-72 (rango 30, tasa 0.1667) y k=12 para Gross-144 (rango 66, tasa 0.0833), además de H_X H_Z^T == 0 mod 2.",
                                    en="Compute rank_2(H_X) and rank_2(H_Z), recovering exact k=12 for BB-72 (rank 30, rate 0.1667) and k=12 for Gross-144 (rank 66, rate 0.0833), alongside H_X H_Z^T == 0 mod 2.",
                                ),
                                equation=r"k_{\text{Gross}} = 144 - 66 - 66 = 12, \quad R_{\text{data}} = \frac{12}{144} = \frac{1}{12}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Simulación 1D Cat-biased en Stim + PyMatching", en="Step 3 · 1D Cat-biased outer repetition check in Stim + PyMatching"),
                                explanation=BiText(
                                    es="Evaluamos una memoria de repetición 1D (d=5, 5 rondas) con ruido de fase Z dominante p_Z = 0.005 y comprobamos con PyMatching una supresión drástica del error lógico usando solo 9 qubits totales (2d - 1).",
                                    en="Run a 1D repetition memory (d=5, 5 rounds) under dominant phase noise p_Z = 0.005 and verify via PyMatching strong logical suppression using just 9 total qubits (2d - 1).",
                                ),
                                equation=r"N_{\text{1D}}(d=5) = 2(5) - 1 = 9 \text{ vs. } N_{\text{Surface}}(d=5) = 49",
                            ),
                        ],
                        result=BiText(
                            es="La verificación exacta entrega k=12 y CSS_ok=True tanto para BB-72 como para Gross-144, mientras la capa 1D Cat d=5 suprime el error lógico por debajo de 10^-3 con apenas 9 qubits totales.",
                            en="Exact verification returns k=12 and CSS_ok=True for both BB-72 and Gross-144, while the 1D Cat d=5 outer layer suppresses logical error below 10^-3 using only 9 total qubits.",
                        ),
                        verification_code=(
                            "import numpy as np\n"
                            "import stim\n"
                            "import pymatching\n\n"
                            "def gf2_rank(mat):\n"
                            "    M = mat.copy() % 2\n"
                            "    rows, cols = M.shape\n"
                            "    r = 0\n"
                            "    for c in range(cols):\n"
                            "        piv = -1\n"
                            "        for i in range(r, rows):\n"
                            "            if M[i, c] == 1:\n"
                            "                piv = i\n"
                            "                break\n"
                            "        if piv == -1:\n"
                            "            continue\n"
                            "        if piv != r:\n"
                            "            tmp = M[r].copy()\n"
                            "            M[r] = M[piv]\n"
                            "            M[piv] = tmp\n"
                            "        for i in range(rows):\n"
                            "            if i != r and M[i, c] == 1:\n"
                            "                M[i] = (M[i] + M[r]) % 2\n"
                            "        r += 1\n"
                            "    return r\n\n"
                            "for name, ell, m in [('BB-72', 6, 6), ('Gross-144', 12, 6)]:\n"
                            "    Sx = np.kron(np.roll(np.eye(ell, dtype=int), 1, axis=1), np.eye(m, dtype=int))\n"
                            "    Sy = np.kron(np.eye(ell, dtype=int), np.roll(np.eye(m, dtype=int), 1, axis=1))\n"
                            "    A = (np.linalg.matrix_power(Sx, 3) + Sy + np.linalg.matrix_power(Sy, 2)) % 2\n"
                            "    B = (np.linalg.matrix_power(Sy, 3) + Sx + np.linalg.matrix_power(Sx, 2)) % 2\n"
                            "    Hx = np.hstack([A, B])\n"
                            "    Hz = np.hstack([B.T, A.T])\n"
                            "    n = Hx.shape[1]\n"
                            "    k = n - gf2_rank(Hx) - gf2_rank(Hz)\n"
                            "    css_ok = bool(np.all((Hx @ Hz.T) % 2 == 0))\n"
                            "    w = int(Hx[0].sum())\n"
                            "    print(f'{name}: [[n={n}, k={k}]], check_weight={w}, CSS_ok={css_ok}, rate={k/n:.4f}')\n\n"
                            "cat_rep = stim.Circuit.generated(\n"
                            "    'repetition_code:memory',\n"
                            "    distance=5,\n"
                            "    rounds=5,\n"
                            "    before_round_data_depolarization=0.005,\n"
                            "    before_measure_flip_probability=0.005,\n"
                            ")\n"
                            "matcher = pymatching.Matching.from_detector_error_model(cat_rep.detector_error_model(decompose_errors=True))\n"
                            "dets, obs = cat_rep.compile_detector_sampler(seed=99).sample(shots=2000, separate_observables=True)\n"
                            "preds = matcher.decode_batch(dets)\n"
                            "err_1d = float(np.mean(np.any(preds != obs, axis=1)))\n"
                            "print(f'1D Cat-biased d=5 repetition (9 qubits): logical_err={err_1d:.4f}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Trade-offs de Frontera: Conectividad No Local en qLDPC, Trapping Sets y Límites Bosónicos",
                        en="4. Frontier Engineering Trade-offs: Non-Local Routing, BP+OSD Trapping Sets & Bosonic Limits",
                    ),
                    body=BiText(
                        es=(
                            "La ingeniería de frontera en QEC obliga a equilibrar densidades lógicas récord frente a restricciones físicas de cableado, complejidad clásica de decodificación, latencia de control en tiempo real y límites hardware del sesgo:\n\n"
                            "* **El costo físico de la conectividad no local en qLDPC:** aunque el Gross Code `[[144, 12, 12]]` reduce el número de qubits por un factor ~12 frente al Surface Code, su grafo de Tanner tiene grado 6 (cuatro vecinos locales sobre una rejilla toroidal 2D más **dos aristas no locales de largo alcance**). La familia Bivariate Bicycle posee espesor biplanar 2, permitiendo incrustar su grafo en dos capas planas en procesadores superconductores mediante acopladores multinivel (*coupler bridges* previstos en IBM Nighthawk/Kookaburra), aunque añadiendo pérdidas dieléctricas y riesgo de diafonía (*crosstalk*) en los cruces. En **átomos neutros** (arquitecturas zonificadas tipo QuEra/Harvard con almacenamiento, entrelazamiento y lectura separados), las pinzas ópticas reconfigurables implementan grafos no locales de forma natural, pero el tiempo de transporte físico (cientos de microsegundos) reduce la frecuencia de reloj lógico frente a chips superconductores.\n"
                            "* **Por qué BP+OSD y el riesgo del *syndrome backlog*:** en códigos LDPC clásicos, *Belief Propagation* (BP) converge en tiempo lineal sobre grafos localmente tipo árbol. En códigos **qLDPC**, la conmutatividad CSS entre estabilizadores de bajo peso introduce abundantes **ciclos cortos de longitud 4** y **degeneración cuántica** (múltiples patrones de error equivalentes comparten idéntica firma de síndrome). Esto atrapa a BP en oscilaciones simétricas (*trapping sets* o *split-beliefs*), impidiendo que converja. El post-procesamiento **OSD (*Ordered Statistics Decoding*)** ordena los qubits más inciertos según las verosimilitudes de BP e invierte una submatriz por eliminación gaussiana ($O(n^3)$ en el peor caso), restaurando el umbral completo a costa de mayor latencia en FPGA/ASIC: si la latencia media supera el ciclo de extracción, la cola de síndromes pendientes crece exponencialmente durante secuencias con retroalimentación no-Clifford.\n"
                            "* **Límites del sesgo bosónico y direccionamiento lógico en bloques qLDPC:** en qubits *Cat*, aunque la disipación de dos fotones suprime $p_X \\propto e^{-2|\\alpha|^2}$, al aumentar el número medio de fotones $|\\alpha|^2$ crecen linealmente las pérdidas de un solo fotón ($p_Z \\propto |\\alpha|^2$) y emergen efectos no lineales de Kerr o calentamiento inducido por el bombeo que saturan el sesgo práctico cerca de $p_Z/p_X \\sim 10^4 - 10^5$. Asimismo, operar selectivamente *uno solo* de los $k = 12$ qubits lógicos empaquetados dentro de un bloque Gross sin perturbar a los otros 11 exige protocolos de **Lattice Surgery generalizada sobre qLDPC** (mediante parches ancilla auxiliares externos acoplados a soportes lógicos individuales), intercambiando área auxiliar y ciclos extra de medición por compresión masiva de memoria en aplicaciones prácticas."
                        ),
                        en=(
                            "Frontier fault-tolerant engineering balances record logical encoding density against physical wiring topology, classical decoder complexity, real-time control latency, and hardware bias saturation:\n\n"
                            "* **The physical price of non-local qLDPC wiring:** while the Gross Code `[[144, 12, 12]]` cuts physical qubits ~12× compared to Surface Codes, its Tanner graph demands degree-6 connectivity (four local planar neighbors on a 2D toroidal lattice plus **two long-range non-local couplers**). Conveniently, Bivariate Bicycle graphs have biplanar thickness 2, allowing embedding across two planar routing layers in superconducting QPUs via multi-layer *biplanar coupler bridges* (IBM Nighthawk/Kookaburra), at the cost of extra dielectric loss and crossing crosstalk. In **zoned neutral-atom** arrays (QuEra/Harvard architectures separating storage, entangling, and readout zones), optical tweezer shuttling implements arbitrary non-local graphs natively, trading slower $\\sim 100\\,\\mu\\text{s} - 1\\,\\text{ms}$ physical cycle speeds for full connectivity.\n"
                            "* **Why pure Belief Propagation stalls on qLDPC trapping sets and backlog risks:** in classical LDPC codes, Belief Propagation (BP) decodes in linear time on locally tree-like Tanner graphs. In **qLDPC**, CSS commutativity inevitably generates numerous **short length-4 cycles** and **quantum degeneracy** (equivalent physical error patterns differing by a stabilizer yield identical syndromes). Pure BP frequently stalls inside symmetric **trapping sets** (*split-beliefs*). **OSD (Ordered Statistics Decoding)** post-processes BP marginals via $O(n^3)$ Gaussian elimination on the least reliable columns, rescuing full threshold accuracy while challenging real-time FPGA/ASIC latency budgets: if average decoding latency exceeds hardware cycle duration, pending syndrome queues grow exponentially during conditional non-Clifford feedforward operations.\n"
                            "* **Cat-qubit bias saturation & logical addressing inside dense qLDPC blocks:** in bosonic Cat qubits, pushing mean photon number $|\\alpha|^2$ too high linearly increases single-photon loss ($p_Z \\propto |\\alpha|^2$) alongside parasitic Kerr nonlinearities and pump-induced heating, typically saturating practical noise bias near $p_Z / p_X \\sim 10^4 - 10^5$. Likewise, selectively addressing *just one* logical qubit among the $k = 12$ packed inside a shared Gross Code block without disturbing the remaining 11 requires **generalized qLDPC lattice surgery** using auxiliary external surface-code patches coupled to individual logical supports, trading modest ancilla overhead and extra measurement cycles for massive bulk memory compression compared to isolated planar patches."
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-cat-bias",
                        prompt=BiText(
                            es="Si un qubit bosónico Cat reduce sus bit-flips (X) en 10,000× frente a sus phase-flips (Z) (ruido altamente sesgado), ¿qué simplificación arquitectónica permite?",
                            en="When a bosonic Cat qubit suppresses bit-flips (X) 10,000× below phase-flips (Z) (strongly biased noise), what outer code simplification becomes possible?",
                        ),
                        options=[
                            BiText(es="Basta un código de repetición 1D para Z en lugar de rejilla 2D", en="A light 1D Z-repetition code suffices instead of full 2D grids"),
                            BiText(es="Prescinde de medir síndromes o ejecutar decodificadores en tiempo real", en="Skips parity syndrome measurements and real-time decoders entirely"),
                            BiText(es="Convierte automáticamente el oscilador de microondas en óptica lineal", en="Converts the microwave cavity directly into linear room-temp optics"),
                        ],
                        correct_index=0,
                        explanation=BiText(
                            es="Es la apuesta exacta de AWS Ocelot y Alice & Bob: corregir hardware-nativo los errores X por disipación bosónica y usar solo repetición 1D contra fase Z.",
                            en="AWS Ocelot and Alice & Bob exploit this noise bias: cat stabilization kills X errors in hardware while a compact 1D code handles Z phase-flips.",
                        ),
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
                        verify_kind="sandbox_run",
                        verify_params={"stdout_contains": "low-density", "require_chart": True},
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
                        BiText(es="1 qubit lógico con distancia 12 por cada parche unitario", en="1 logical qubit with distance 12 per unit planar patch"),
                        BiText(es="144 qubits lógicos con distancia 12 sin ancillas extra", en="144 logical qubits with distance 12 and zero ancillas"),
                        BiText(es="12 qubits lógicos con distancia 144 de umbral muy alto", en="12 logical qubits with high-threshold distance 144"),
                        BiText(es="12 qubits lógicos con distancia 12 en 144 datos", en="12 logical qubits with distance 12 on 144 data qubits"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="En la notación [[n, k, d]], n=144 qubits de datos codifican k=12 qubits lógicos con distancia d=12.",
                        en="In [[n, k, d]] notation, n=144 data qubits encode k=12 logical qubits at distance d=12.",
                    ),
                    misconception_tag="qec-singleton-distance",
                    tier2_prompt=BiText(
                        es="¿Qué sobrecarga física exige un Surface Code rotado [[d², 1, d]] de d=12 para codificar los mismos k=12 qubits lógicos frente al Gross Code (n=144 datos + 144 chequeos = 288)?",
                        en="How many data+ancilla qubits would rotated Surface Code [[d², 1, d]] at d=12 require for k=12 logical qubits compared to the 288-qubit Gross Code?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Exactamente 144 qubits en total porque todo código CSS con d=12 satura la cota de Singleton plana",
                            en="Exactly 144 physical qubits total since any d=12 CSS code saturates the planar bound",
                        ),
                        BiText(
                            es="Solo 36 qubits físicos gracias a la descomposición transversal de compuertas T",
                            en="Only 36 physical qubits by leveraging transversal T gates on planar grids",
                        ),
                        BiText(
                            es="Aproximadamente ~12 × (2×12² - 1) ≈ 3,444 qubits físicos (más de 10× más qubits por la tasa constante k/n = 1/12)",
                            en="Roughly ~12 × (2×12² - 1) ≈ 3,444 physical qubits (over 10× higher overhead due to constant rate k/n = 1/12)",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="El Surface Code codifica k=1 qubit por bloque (~287 físicos cada uno en d=12), mientras [[144,12,12]] empaqueta los 12 lógicos en un único bloque.",
                        en="Each rotated d=12 surface patch holds k=1 logical qubit (~287 total each), whereas Gross Code packs 12 logical qubits into one block.",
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
                        BiText(es="Por Eastin-Knill: ningún código QEC tiene conjunto universal transversal", en="By Eastin-Knill: no QEC code admits a fully transversal universal set"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Eastin-Knill demuestra que las puertas transversales forman siempre un grupo finito no universal; la puerta T se inyecta mediante estados mágicos.",
                        en="Eastin-Knill proves transversal gates cannot be computationally universal; non-Clifford T gates come from magic state injection.",
                    ),
                ),
                QuizQuestion(
                    id="q3-qldpc-decoder",
                    prompt=BiText(
                        es="¿Por qué el decodificador MWPM estándar no funciona directamente sobre códigos qLDPC generales (como Bivariate Bicycle [[144,12,12]])?",
                        en="Why cannot standard graph-matching MWPM directly decode general qLDPC codes like [[144,12,12]]?",
                    ),
                    options=[
                        BiText(es="Porque un fallo dispara >2 síndromes (hipergrafo), necesitando BP+OSD", en="Because faults light >2 checks (hypergraph), needing BP+OSD"),
                        BiText(es="Porque los códigos qLDPC omiten por completo extraer síndromes Z", en="Because qLDPC constructions omit measuring Z parity checks"),
                        BiText(es="Porque BP+OSD únicamente decodifica bloques de distancia máxima 1", en="Because BP+OSD algorithms operate solely on distance-1 blocks"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="En Surface Code cada qubit de datos interior toca exactamente 2 plaquetas Z y 2 plaquetas X (grafo simple). En qLDPC generales cada columna toca w>=3 chequeos (hipergrafo).",
                        en="In Surface Code each data qubit triggers <=2 checks per type (matching graph). General qLDPC codes trigger >=3 checks per qubit (requiring BP+OSD).",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Por qué Belief Propagation (BP) por sí solo suele necesitar post-procesamiento OSD en códigos qLDPC?",
                        en="Tier 2 (Reasoning): Why does Belief Propagation (BP) alone usually require Ordered Statistics Decoding (OSD) post-processing on qLDPC codes?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque los códigos qLDPC carecen de matriz de paridad binaria y obligan a diagonalizar matrices unitarias completas de tamaño 2^n.",
                            en="Because qLDPC codes lack binary parity-check matrices and force full 2^n unitary matrix diagonalization.",
                        ),
                        BiText(
                            es="Porque la conmutatividad CSS genera ciclos cortos de longitud 4 y degeneración cuántica que atrapan a BP en oscilaciones simétricas (trapping sets).",
                            en="Because CSS commutativity creates short 4-cycles and quantum degeneracy that stall BP inside symmetric trapping sets (split-beliefs).",
                        ),
                        BiText(
                            es="Porque OSD reemplaza la lectura de síndromes cuánticos por puertas Toffoli transversales sin necesidad de medir ancillas.",
                            en="Because OSD replaces quantum syndrome readout with transversal Toffoli gates without measuring any ancillas.",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Cuando dos patrones degenerados de peso mínimo empatan en verosimilitud local, BP oscila; OSD resuelve el sistema lineal F_2 sobre los bits más inciertos.",
                        en="When degenerate minimum-weight errors tie locally, BP oscillates; OSD solves the F_2 linear system over the least reliable qubits.",
                    ),
                ),
                QuizQuestion(
                    id="q4-magic-cultivation",
                    prompt=BiText(
                        es="¿Qué impacto concreto tuvo la técnica 'Magic State Cultivation' frente a las fábricas tradicionales 15-a-1 de destilación de estados |T⟩?",
                        en="What concrete engineering breakthrough did 'Magic State Cultivation' achieve compared to legacy 15-to-1 |T⟩ factories?",
                    ),
                    options=[
                        BiText(es="Refuta el Teorema Eastin-Knill haciendo T transversal sin estados |T⟩", en="Refutes Eastin-Knill, running transversal T gates without |T⟩ states"),
                        BiText(es="Cultiva |T⟩ a ~10⁻⁹ con un orden de magnitud menos qubits", en="Grows |T⟩ at ~10⁻⁹ error with ~10× smaller spacetime footprint"),
                        BiText(es="Elimina todas las compuertas Clifford usando mediciones de base Y", en="Removes Clifford gates completely via continuous Y-basis projections"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Gidney et al. (2024/2025) combinaron inyección en código color pequeño, post-selección temprana y crecimiento gradual, reduciendo drásticamente el footprint de puertas no-Clifford.",
                        en="Growing a small post-selected color-code patch carefully cuts the massive spatial footprint of non-Clifford factories by ~10×.",
                    ),
                ),
                QuizQuestion(
                    id="q5-alphaqubit",
                    prompt=BiText(
                        es="¿Qué ventaja persiguen los decodificadores basados en transformadores/redes neuronales (como AlphaQubit) frente a MWPM analítico en chips físicos reales?",
                        en="What advantage do neural/transformer syndrome decoders (like AlphaQubit) target over analytical MWPM on real hardware?",
                    ),
                    options=[
                        BiText(es="Permiten apagar por completo la refrigeración criogénica por debajo de 10 K", en="Allow disabling dilution cryogenics completely above 10 Kelvin safely"),
                        BiText(es="Duplican la distancia geométrica d sin agregar ningún qubit físico en chip", en="Double geometric code distance d without adding any physical data qubits"),
                        BiText(es="Aprenden correlaciones complejas (leakage, crosstalk, soft readout)", en="Learn correlated device noise (leakage, crosstalk, soft readout)"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Pueden ingerir incluso señales analógicas I/Q de lectura antes de binarizar (soft readout) y adaptar pesos de error a los defectos particulares del procesador.",
                        en="They ingest analog soft-readout features and correlate Y/crosstalk/leakage patterns better than simplified independent-noise graphs.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-qldpc-bb-rate",
                    prompt=BiText(
                        es="Un código qLDPC Bivariate Bicycle sobre $\\mathbb{{F}}_2[x,y]/(x^{{\\ell}}-1, y^m-1)$ con parámetros $(\\ell={ell}, m={m})$ utiliza $n = 2\\ell m$ qubits de datos para proteger $k = {k}$ qubits lógicos. Calcula su tasa de codificación de datos $R = k / n$.",
                        en="A Bivariate Bicycle qLDPC code over $\\mathbb{{F}}_2[x,y]/(x^{{\\ell}}-1, y^m-1)$ with parameters $(\\ell={ell}, m={m})$ uses $n = 2\\ell m$ data qubits to encode $k = {k}$ logical qubits. Compute its data encoding rate $R = k / n$.",
                    ),
                    unit="",
                    numeric_answer=0.1667,
                    tolerance=0.002,
                    formula_hint=BiText(
                        es="$R = \\frac{{k}}{{2\\ell m}}$ (con $\\ell={ell}, m={m}, k={k}$)",
                        en="$R = \\frac{{k}}{{2\\ell m}}$ (with $\\ell={ell}, m={m}, k={k}$)",
                    ),
                    explanation=BiText(
                        es="El número de qubits de datos es $n = 2 \\cdot {ell} \\cdot {m}$, por lo que la tasa vale $R = {k} / (2 \\cdot {ell} \\cdot {m})$.",
                        en="The data qubit count is $n = 2 \\cdot {ell} \\cdot {m}$, giving encoding rate $R = {k} / (2 \\cdot {ell} \\cdot {m})$.",
                    ),
                    variants=[
                        NumericVariant(params={"ell": 6, "m": 6, "k": 12}, numeric_answer=0.1667),
                        NumericVariant(params={"ell": 12, "m": 6, "k": 12}, numeric_answer=0.0833),
                        NumericVariant(params={"ell": 15, "m": 6, "k": 18}, numeric_answer=0.1000),
                    ],
                ),
                NumericQuestion(
                    id="num-qldpc-vs-surface-ratio",
                    prompt=BiText(
                        es="Un bloque qLDPC protege $k = {k}$ qubits lógicos a distancia $d = {d}$ usando $N_{{\\text{{qLDPC}}}} = {nqldpc}$ qubits físicos totales (datos + ancillas). ¿Cuántas veces más qubits físicos necesitarían $k$ parches independientes de Surface Code rotado de la misma distancia ($2d^2 - 1$ cada uno)?",
                        en="A qLDPC block protects $k = {k}$ logical qubits at distance $d = {d}$ using $N_{{\\text{{qLDPC}}}} = {nqldpc}$ total physical qubits (data + ancillas). How many times more physical qubits would $k$ independent rotated Surface Code patches ($2d^2 - 1$ each) require?",
                    ),
                    unit="x",
                    numeric_answer=11.9583,
                    tolerance=0.05,
                    formula_hint=BiText(
                        es="$\\text{{Ratio}} = \\frac{{k(2d^2 - 1)}}{{N_{{\\text{{qLDPC}}}}}}$",
                        en="$\\text{{Ratio}} = \\frac{{k(2d^2 - 1)}}{{N_{{\\text{{qLDPC}}}}}}$",
                    ),
                    explanation=BiText(
                        es="Los ${k}$ parches de Surface Code consumen ${k}(2\\cdot {d}^2 - 1)$ qubits frente a ${nqldpc}$ del bloque qLDPC.",
                        en="The ${k}$ Surface Code patches consume ${k}(2\\cdot {d}^2 - 1)$ physical qubits versus ${nqldpc}$ in the qLDPC block.",
                    ),
                    variants=[
                        NumericVariant(params={"k": 12, "d": 12, "nqldpc": 288}, numeric_answer=11.9583),
                        NumericVariant(params={"k": 12, "d": 6, "nqldpc": 144}, numeric_answer=5.9167),
                        NumericVariant(params={"k": 18, "d": 18, "nqldpc": 720}, numeric_answer=16.1750),
                    ],
                ),
                NumericQuestion(
                    id="num-qldpc-cat-1d-savings",
                    prompt=BiText(
                        es="Un qubit bosónico Cat suprime exponencialmente los errores $X$, permitiendo sustituir un Surface Code 2D rotado de distancia $d = {d}$ ($2d^2 - 1$ qubits totales) por un código de repetición 1D contra fase $Z$ ($2d - 1$ qubits totales). Calcula el factor de ahorro espacial $(2d^2 - 1)/(2d - 1)$.",
                        en="A bosonic Cat qubit exponentially suppresses $X$ flips, replacing a 2D rotated Surface Code of distance $d = {d}$ ($2d^2 - 1$ total qubits) with a 1D $Z$-repetition code ($2d - 1$ total qubits). Compute the qubit savings factor $(2d^2 - 1)/(2d - 1)$.",
                    ),
                    unit="x",
                    numeric_answer=7.4615,
                    tolerance=0.05,
                    formula_hint=BiText(
                        es="$\\text{{Ahorro}} = \\frac{{2d^2 - 1}}{{2d - 1}}$ (para $d = {d}$)",
                        en="$\\text{{Savings}} = \\frac{{2d^2 - 1}}{{2d - 1}}$ (for $d = {d}$)",
                    ),
                    explanation=BiText(
                        es="Para $d = {d}$, el parche 2D exige $2({d}^2)-1$ qubits y el código 1D solo $2({d})-1$, logrando razón $(2\\cdot {d}^2 - 1)/(2\\cdot {d} - 1)$.",
                        en="At $d = {d}$, the 2D patch needs $2({d}^2)-1$ qubits while 1D repetition needs only $2({d})-1$, yielding ratio $(2\\cdot {d}^2 - 1)/(2\\cdot {d} - 1)$.",
                    ),
                    variants=[
                        NumericVariant(params={"d": 7}, numeric_answer=7.4615),
                        NumericVariant(params={"d": 9}, numeric_answer=9.4706),
                        NumericVariant(params={"d": 11}, numeric_answer=11.4762),
                    ],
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
                Reference(
                    title="Learning high-accuracy error decoding for quantum processors (AlphaQubit)",
                    authors_or_org="J. Bausch et al. / Google DeepMind & Quantum AI (Nature)",
                    year=2024,
                    url="https://www.nature.com/articles/s41586-024-08148-8",
                ),
            ],
            tags=["qldpc", "gross-code", "bosonic", "decoders", "magic-states", "ftqc"],
        ),
    ],
)
