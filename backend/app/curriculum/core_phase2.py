"""Core Phase 2: Modern Quantum Programming with Qiskit 2.x, OpenQASM 3, and Dynamic Circuits."""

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

CORE_PHASE2_TRACK = Track(
    id="core-programming",
    category="core",
    phase_order=2,
    title=BiText(
        es="Fase 2 · Programación Cuántica Moderna (Qiskit 2.x)",
        en="Phase 2 · Modern Quantum Programming (Qiskit 2.x)",
    ),
    subtitle=BiText(
        es="Arquitectura Qiskit 2.x, transpilación ISA, primitivas SamplerV2/EstimatorV2, OpenQASM 3 y circuitos dinámicos",
        en="Qiskit 2.x architecture, ISA transpilation, SamplerV2/EstimatorV2 primitives, OpenQASM 3 & dynamic circuits",
    ),
    description=BiText(
        es="Domina el estándar profesional de ingeniería cuántica en Qiskit 2.x: circuitos abstractos vs. ISA, primitivas V2, agrupación de Pauli, OpenQASM 3, control clásico en tiempo real if_test y mitigación en Qiskit Aer.",
        en="Master modern Qiskit 2.x quantum engineering standards: abstract vs. ISA circuits, V2 Primitives, Pauli grouping, OpenQASM 3, real-time if_test control flow, and noise modeling in Qiskit Aer.",
    ),
    badge="PHASE 2",
    color_token="emerald",
    prerequisites=["core-qm"],
    lessons=[
        Lesson(
            id="prog-qiskit2-primitives",
            track_id="core-programming",
            order=1,
            title=BiText(
                es="Qiskit 2.x, Transpilación ISA, Primitivas V2 y OpenQASM 3",
                en="Qiskit 2.x, ISA Transpilation, V2 Primitives & OpenQASM 3",
            ),
            summary=BiText(
                es="Capítulo completo de ingeniería cuántica: separación entre circuito abstracto y circuito ISA compilado, Primitivas SamplerV2/EstimatorV2 con PUBs, agrupación de observables Pauli y representación intermedia OpenQASM 3.",
                en="Full quantum engineering chapter: separating abstract circuits from compiled ISA circuits, V2 Primitives (SamplerV2 & EstimatorV2) with PUBs, Pauli observable grouping, and OpenQASM 3 intermediate representation.",
            ),
            difficulty="intermediate",
            estimated_minutes=55,
            prerequisites=["qm-density-noise"],
            learning_objectives=[
                BiText(
                    es="Distinguir la arquitectura moderna de Qiskit 2.x (circuitos ISA y primitivas V2) frente a APIs eliminadas de Qiskit 0.x.",
                    en="Distinguish modern Qiskit 2.x architecture (ISA circuits and V2 primitives) from removed Qiskit 0.x APIs.",
                ),
                BiText(
                    es="Construir PUBs correctos para SamplerV2 (muestreo de cuentas) y EstimatorV2 (valores esperados de SparsePauliOp con broadcasting).",
                    en="Construct valid PUBs for SamplerV2 (bitstring sampling) and EstimatorV2 (SparsePauliOp expectation values with parameter broadcasting).",
                ),
                BiText(
                    es="Optimizar el presupuesto de shots mediante rotación de bases de Pauli, agrupación QWC y asignación óptima de varianza.",
                    en="Optimize shot budgets via Pauli basis rotations, qubit-wise commuting (QWC) grouping, and variance-optimal shot allocation.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. La Arquitectura Qiskit 2.x: Circuito Abstracto, ISA y Adiós a APIs Legacy",
                        en="1. Qiskit 2.x Architecture: Abstract Circuits, ISA Targets & Retired Legacy APIs",
                    ),
                    body=BiText(
                        es=(
                            "Durante los primeros años de Qiskit (versiones 0.x), casi todos los tutoriales llamaban a una única función monolítica `qiskit.execute(qc, backend, shots=1024)` que mezclaba construcción lógica, compilación opaca y ejecución sin separar qué estaba ocurriendo en el hardware. Desde el salto mayor a **Qiskit 1.0 y Qiskit 2.x**, ese diseño monolítico fue retirado por completo para reflejar cómo operan realmente los procesadores cuánticos modernos.\n\n"
                            "En el estándar profesional actual de Qiskit 2.x, todo flujo de trabajo cuántico se divide explícitamente en **tres capas desacopladas**:\n"
                            "1. **Construcción Lógica Abstracta (`QuantumCircuit`)**: defines tu algoritmo en un espacio ideal donde cualquier par de qubits parece conectado y puedes usar puertas de alto nivel (`H`, `CX`, `MCX`, `QFT`, bloques `Parameter` y `ParameterVector`), sin preocuparte aún por la geometría física del chip.\n"
                            "2. **Compilación ISA (*Instruction Set Architecture*) mediante `transpile` / `PassManager`**: antes de ejecutar sobre un backend físico real (como IBM Heron `heavy-hex` o Sycamore en rejilla 2D), debes reescribir el circuito abstracto respecto a un objeto `Target` que modela puertas nativas, calibraciones de error, duraciones de pulso y el grafo de acoplamiento. El `PassManager` ejecuta las etapas `init`, `layout`, `routing`, `translation`, `optimization` y `scheduling` para emitir un circuito **exclusivamente en puertas base nativas** (por ejemplo `['rz', 'sx', 'x', 'cz']`), respetando la **topología de acoplamiento** mediante enrutamiento estocástico SABRE con el mínimo de puertas `SWAP` y ubicando los qubits lógicos sobre los pares físicos de mayor fidelidad.\n"
                            "3. **Ejecución vía Primitivas V2 (`SamplerV2` y `EstimatorV2`)**: las primitivas V2 reemplazan a las primitivas V1 y al antiguo `execute()` con un modelo unificado de **PUBs (*Primitive Unified Blocs*)**. Un PUB empaqueta en una sola tupla `(circuito_isa, observables?, valores_de_parametros?, shots/precision?)`. Gracias a las reglas de **broadcasting tipo NumPy** en V2, puedes pasar arreglos multidimensionales de parámetros `(B_1, ..., B_r, num_params)` y listas de observables alineados, barriendo miles de configuraciones variacionales en un único envío sin recompilar el circuito en cada iteración del optimizador clásico.\n\n"
                            "Además, la interfaz V2 separa claramente las implementaciones de referencia exacta (`StatevectorSampler`, `StatevectorEstimator`) de los adaptadores de backend (`BackendSamplerV2`, `BackendEstimatorV2`) y las primitivas gestionadas de Runtime (`OptionsV2`), donde configuras `resilience_level`, desacoplamiento dinámico (`dynamical_decoupling`) y *Pauli twirling* sin alterar el circuito lógico.\n\n"
                            "**Mapa rápido de migración de código obsoleto a Qiskit 2.x:**\n"
                            "* `from qiskit import Aer, execute` ya **no existe**: `AerSimulator` vive en el paquete independiente `qiskit_aer`, y ejecutas con `sim.run(isa_qc)` o mediante primitivas V2.\n"
                            "* `qc.cnot(0, 1)` fue eliminado: utiliza `qc.cx(0, 1)`. Asimismo `qc.u1`, `qc.u2`, `qc.u3` fueron unificados en `qc.p(lam, q)` y `qc.u(theta, phi, lam, q)`.\n"
                            "* `qc.qasm()` (OpenQASM 2) fue reemplazado por `from qiskit import qasm3; qasm3.dumps(qc)`.\n"
                            "* `.c_if(creg, val)` desapareció en favor de bloques estructurales dinámicos `with qc.if_test((creg, val)):`.\n\n"
                            "Entender esta frontera limpia entre circuito abstracto e ISA es esencial en producción: muchos fallos silenciosos en hardware real ocurren cuando un desarrollador olvida transpilar tanto el circuito como la distribución de qubits del observable (`observable.apply_layout(isa_qc.layout)`). Matemáticamente, el compilador aplica una permutación final $\\pi$ y añade qubits auxiliares inactivos hasta cubrir los $n_{\\text{phys}}$ cables del chip, por lo que `apply_layout` transforma el operador $H \\mapsto U_\\pi (H \\otimes I_{\\text{anc}}) U_\\pi^\\dagger$ para evitar medir operadores de Pauli sobre los qubits físicos equivocados tras los `SWAP` de SABRE."
                        ),
                        en=(
                            "During the early Qiskit 0.x era, tutorials routinely called a single monolithic helper `qiskit.execute(qc, backend, shots=1024)` that blurred logical circuit construction, opaque compilation, and hardware execution. Starting with the major **Qiskit 1.0 and 2.x** architectural redesign, that monolithic pattern was completely retired so software workflows mirror the physical constraints of real quantum processors.\n\n"
                            "Production Qiskit 2.x strictly enforces **three decoupled engineering layers**:\n"
                            "1. **Abstract Logical Authoring (`QuantumCircuit`)**: express your algorithm cleanly under idealized all-to-all connectivity using high-level gates (`H`, `CX`, `MCX`, `QFT`, `Parameter`, and `ParameterVector`) without hardcoding physical chip geometry or calibration artifacts.\n"
                            "2. **ISA Compilation (*Instruction Set Architecture*) via `transpile` / `PassManager`**: before executing on real hardware (such as an IBM Heron `heavy-hex` lattice or a 2D grid), compile the abstract circuit against a backend `Target` object that encodes native basis gates, gate durations, error rates, and qubit connectivity. A staged `PassManager` (`init`, `layout`, `routing`, `translation`, `optimization`, `scheduling`) rewrites the circuit strictly in terms of **native basis gates** (e.g. `['rz', 'sx', 'x', 'cz']`), maps logical qubits onto low-error physical qubits, and inserts minimal `SWAP` chains via stochastic SABRE routing.\n"
                            "3. **Execution via V2 Primitives (`SamplerV2` and `EstimatorV2`)**: V2 primitives unify exact statevector simulators and noisy QPU backends around **PUBs (*Primitive Unified Blocs*)**. Each PUB bundles `(isa_circuit, observables?, param_sweep_array?, shots_or_precision?)`. Leveraging **NumPy-style broadcasting semantics**, a single PUB accepts multi-dimensional parameter arrays of shape `(B_1, ..., B_r, num_params)` paired with observable arrays, evaluating thousands of variational grid points in one vectorized submission without re-transpiling on every classical optimizer step.\n\n"
                            "The V2 architecture also separates reference statevector implementations (`StatevectorSampler`, `StatevectorEstimator`) from backend wrappers (`BackendSamplerV2`, `BackendEstimatorV2`) and managed Runtime primitives configured via `OptionsV2` (`resilience_level`, `dynamical_decoupling`, and Pauli twirling), keeping error-mitigation policies cleanly decoupled from circuit semantics.\n\n"
                            "**Quick migration checklist from obsolete pre-1.0 snippets to Qiskit 2.x:**\n"
                            "* `from qiskit import Aer, execute` is gone: import `AerSimulator` from `qiskit_aer` and run through `sim.run(isa_qc)` or V2 primitives.\n"
                            "* `qc.cnot(0, 1)` is removed: use `qc.cx(0, 1)`; `u1`, `u2`, and `u3` are unified into `qc.p(lam, q)` and `qc.u(theta, phi, lam, q)`.\n"
                            "* `qc.qasm()` (OpenQASM 2) is replaced by `from qiskit import qasm3; qasm3.dumps(qc)`.\n"
                            "* `.c_if(creg, val)` is replaced by structured control-flow blocks `with qc.if_test((creg, val)):`.\n\n"
                            "Respecting the abstract-to-ISA boundary is critical for numerical correctness on multi-qubit hardware: after initial layout and SABRE `SWAP` routing permute logical wires across physical indices and pad unused chip wires with idle qubits, an abstract `SparsePauliOp` must be lifted to the compiled chip register via `H.apply_layout(isa_qc.layout)`. Mathematically, this applies the final wire permutation $\\pi$ and tensor-pads ancillas as $H \\mapsto U_\\pi (H \\otimes I_{\\text{anc}}) U_\\pi^\\dagger$, ensuring `EstimatorV2` measures the exact physical qubits holding each logical degree of freedom."
                        ),
                    ),
                    equations=[
                        r"\text{Abstract Circuit } \xrightarrow{\text{PassManager (Layout + Routing + Basis + Opt)}} \text{ISA Circuit (Native Gates + CouplingMap)}",
                        r"\text{PUB}_{\text{Sampler}} = (\text{qc}_{\text{meas}}, \vec{\theta}), \qquad \text{PUB}_{\text{Estimator}} = (\text{qc}_{\text{no-meas}}, H_{\text{SparsePauliOp}}, \vec{\theta})",
                    ],
                    callout=BiText(
                        es="Trampa número uno al pasar de simulación ideal a hardware ISA: si olvidas llamar `observable.apply_layout(isa_qc.layout)` después de `transpile`, el layout inicial y los SWAPs finales desplazan los qubits lógicos y evalúas un operador equivocado.",
                        en="Top production trap when moving from ideal simulation to ISA hardware: forgetting `observable.apply_layout(isa_qc.layout)` after `transpile` evaluates your Pauli observable on the wrong physical qubits.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-q2-api-modern",
                        prompt=BiText(
                            es="En Qiskit 2.x transpilaste `qc` al coupling map físico generando `isa_qc`, y luego quieres evaluar un observable `H` con `Estimator`. ¿Qué paso crítico debes aplicar sobre `H` antes de armar el PUB?",
                            en="In Qiskit 2.x you transpile `qc` to a physical coupling map producing `isa_qc`, then prepare to evaluate observable `H` with `Estimator`. What critical step must be applied to `H` before submitting the PUB?",
                        ),
                        options=[
                            BiText(
                                es="Agregar mediciones terminales `measure_all()` directamente sobre `isa_qc` antes de pasar la tupla a Estimator",
                                en="Append terminal `measure_all()` instructions directly onto `isa_qc` before passing the tuple to Estimator",
                            ),
                            BiText(
                                es="Mapear el observable al layout compilado con `H_isa = H.apply_layout(isa_qc.layout)`",
                                en="Map the observable to the compiled layout using `H_isa = H.apply_layout(isa_qc.layout)`",
                            ),
                            BiText(
                                es="Convertir el circuito completo a un string clásico de OpenQASM 2 con `qc.qasm()`",
                                en="Serialize the compiled circuit into a legacy OpenQASM 2 string via `qc.qasm()`",
                            ),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="Durante la transpilación, Layout y SABRE Routing reubican y permutan qubits lógicos sobre índices físicos; `apply_layout(isa_qc.layout)` reordena los factores de Pauli para que coincidan exactamente.",
                            en="Layout and SABRE routing permute logical qubits across physical wires; `apply_layout(isa_qc.layout)` aligns the Pauli operator onto those exact final physical qubits.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. SamplerV2 vs. EstimatorV2, Agrupación QWC y OpenQASM 3",
                        en="2. SamplerV2 vs. EstimatorV2, QWC Grouping & OpenQASM 3",
                    ),
                    body=BiText(
                        es=(
                            "La elección entre `SamplerV2` y `EstimatorV2` no es meramente sintáctica: define cómo se extraen los datos cuánticos, qué garantías estadísticas rigen el error muestral y cómo escala el costo de medición en el laboratorio:\n\n"
                            "* **Cuándo usar `SamplerV2` (`StatevectorSampler` o `BackendSamplerV2`)**: cuando tu algoritmo necesita la **distribución de bitstrings** producida al proyectar en la base computacional $Z$. Ejemplos típicos: algoritmo de Grover, Deutsch-Jozsa, Bernstein-Vazirani, QPE (para leer la cadena binaria de fase), generación de números aleatorios o muestreo QAOA final para extraer soluciones candidatas. El circuito **debe contener mediciones** explícitas (`qc.measure_all()` o registros clásicos nombrados). La salida en `result[idx].data.meas.get_counts()` entrega un diccionario clásico de frecuencias, mientras `.get_bitcounts()` o arreglos `BitArray` conservan la traza temporal shot a shot.\n"
                            "* **Cuándo usar `EstimatorV2` (`StatevectorEstimator` o `BackendEstimatorV2`)**: cuando necesitas el **valor esperado lineal** $\\langle\\psi(\\vec{\\theta})|H|\\psi(\\vec{\\theta})\\rangle$ de un operador hermítico $H = \\sum_k c_k P_k$ escrito como `SparsePauliOp` (energías moleculares en VQE, funciones de costo Ising en QAOA, gradientes por *parameter-shift* o observables locales). **Regla estricta**: el circuito que recibe `EstimatorV2` **NO debe contener mediciones**, pues la primitiva anexa automáticamente las rotaciones de base ($H$ para $X$, $HS^\\dagger$ para $Y$) antes de medir cada término de Pauli.\n\n"
                            "**Escalado de *shot noise* y cotas de varianza:** dado que cada cadena de Pauli satisface $P_k^2 = I$, una medición individual arroja $\\pm 1$ como variable de Bernoulli escalada con varianza $\\sigma_k^2 = 1 - \\langle P_k \\rangle^2 \\le 1$. Al distribuir $N_k$ shots por término (o por clique), el estimador $\\hat{H}$ cumple $\\operatorname{Var}(\\hat{H}) = \\sum_k c_k^2 \\sigma_k^2 / N_k$. Por la desigualdad de Cauchy-Schwarz y multiplicadores de Lagrange, la asignación óptima $N_k^* \\propto |c_k| \\sigma_k$ alcanza la cota mínima de complejidad muestral $N_{\\text{tot}} \\le (\\Lambda / \\varepsilon)^2$, donde $\\Lambda = \\sum_k |c_k|$ es la norma $L_1$ Pauli; por la cota de Hoeffding, la probabilidad de desviarse más de $\\varepsilon$ decae exponencialmente como $2\\exp(-N_{\\text{tot}} \\varepsilon^2 / (2\\Lambda^2))$.\n\n"
                            "**Agrupación por Conmutatividad Qubit a Qubit (QWC) vs. Conmutatividad General:** un Hamiltoniano químico de 12 qubits puede contener cientos de cadenas de Pauli no triviales. Dos cadenas $P_a, P_b$ son **QWC** si en cada qubit $i$ ambos términos coinciden ($X, Y, Z$) o al menos uno vale identidad $I$ (por ejemplo `XZIZ` y `IZIY`). Resolver el problema de coloración de grafos sobre el grafo de no-QWC agrupa los términos en cliques $G_g$ diagonalizables simultáneamente mediante **rotaciones locales de 1 qubit** (profundidad extra 1). Si dos cadenas comparten shots dentro de un clique $G_g$, aparece una covarianza intra-clique $\\operatorname{Cov}(P_a, P_b) = \\langle P_a P_b \\rangle - \\langle P_a \\rangle \\langle P_b \\rangle$ que puede aumentar o reducir la varianza neta. Aunque la conmutatividad general (*Full Commuting*) reduce aún más el número de cliques, exige circuitos de diagonalización Clifford de profundidad $O(n)$ con puertas de 2 qubits adicionales, que en hardware NISQ suelen degradar la fidelidad más que el ahorro de circuitos.\n\n"
                            "**Mitigación en Runtime (`Pauli Twirling`, `TREX` y `ZNE`) y Broadcasting en PUBs:** en `EstimatorV2` de producción, el *Pauli twirling* (*Randomized Compiling*) envuelve cada puerta de 2 qubits Clifford (`CX`/`CZ`) entre capas aleatorias de Paulis $P_L, P_R$ elegidas de modo que la acción lógica ideal permanezca invariante ($U_{\\text{2q}} = P_L' U_{\\text{2q}} P_R'$), promediando errores coherentes sistemáticos en un canal estocástico de Pauli mucho más benigno. Sobre ese ruido estocástico, **TREX** (*Twirled Readout Error Extinction*) aplica aleatorización de bits $X$ antes de medir para diagonalizar la matriz de confusión de lectura, mientras **ZNE** (*Zero-Noise Extrapolation*) evalúa el observable a factores de amplificación de ruido $\\lambda \\in \\{1, 3, 5\\}$ (mediante plegado unitario $U \\to U(U^\\dagger U)^k$) y extrapola hacia $\\lambda \\to 0$ (lineal, polinomial de Richardson o exponencial), asumiendo el compromiso fundamental entre sesgo de truncamiento $O(\\epsilon^{m+1})$ e inflación de varianza estadística acotada por las constantes de Lebesgue del esquema de extrapolación. Por su parte, pasar un arreglo NumPy `(K, num_params)` en el PUB permite evaluar los $K$ puntos vectorialmente en una sola llamada.\n\n"
                            "**OpenQASM 3 como IR universal:** finalmente, `qasm3.dumps(isa_qc)` exporta el circuito a **OpenQASM 3**, el sucesor moderno de OpenQASM 2. A diferencia de las listas planas estáticas de OpenQASM 2, OpenQASM 3 incorpora tipos clásicos (`bit`, `int[32]`, `float[64]`), bucles `for`/`while`, bloques condicionales `if/else` evaluados en tiempo real dentro de la FPGA de control, subrutinas `gate`/`def` y directivas de temporización física (`delay`, `box`, `stretch`) indispensables para desacoplamiento dinámico `XY4` y corrección de errores."
                        ),
                        en=(
                            "Choosing between `SamplerV2` and `EstimatorV2` determines how quantum information is extracted, how shot-noise variance propagates, and how experimental measurement budgets scale:\n\n"
                            "* **When to use `SamplerV2` (`StatevectorSampler` or `BackendSamplerV2`)**: whenever your algorithm consumes the **distribution of bitstrings** projected onto the computational $Z$ basis, such as Grover search, Deutsch-Jozsa, Bernstein-Vazirani, QPE bitstring readout, quantum random sampling, or extracting candidate QAOA solutions. Input circuits **must carry explicit measurements** (`qc.measure_all()` or custom `ClassicalRegister`s), returning counts via `result[idx].data.meas.get_counts()` alongside shot-ordered `BitArray` buffers.\n"
                            "* **When to use `EstimatorV2` (`StatevectorEstimator` or `BackendEstimatorV2`)**: whenever you require the linear **expectation value** $\\langle\\psi(\\vec{\\theta})|H|\\psi(\\vec{\\theta})\\rangle$ of a Hermitian `SparsePauliOp` $H = \\sum_k c_k P_k$ (molecular ground energies in VQE, Ising cost functions in QAOA, parameter-shift gradients, or local order parameters). **Strict rule**: circuits passed to `EstimatorV2` must contain **no measurements**, because Estimator automatically appends basis-change rotations ($H$ for $X$, $HS^\\dagger$ for $Y$) prior to readout for each Pauli clique.\n\n"
                            "**Shot-Noise Scaling & Concentration Bounds:** because every tensor-product Pauli satisfies $P_k^2 = I$, each single-shot outcome is $\\pm 1$ with variance $\\sigma_k^2 = 1 - \\langle P_k \\rangle^2 \\le 1$. Allocating $N_k$ shots per term yields total estimator variance $\\operatorname{Var}(\\hat{H}) = \\sum_k c_k^2 \\sigma_k^2 / N_k$. By Cauchy-Schwarz and Lagrange optimization, allocating $N_k^* \\propto |c_k| \\sigma_k$ achieves worst-case sample complexity $N_{\\text{tot}} \\le (\\Lambda / \\varepsilon)^2$, where $\\Lambda = \\sum_k |c_k|$ is the Pauli $L_1$ norm; by Hoeffding's inequality, tail deviations beyond $\\varepsilon$ decay exponentially as $2\\exp(-N_{\\text{tot}} \\varepsilon^2 / (2\\Lambda^2))$.\n\n"
                            "**Qubit-Wise Commuting (QWC) Grouping vs. General Commutativity:** even modest 12-qubit molecular Hamiltonians expand into hundreds of Pauli strings. Two Pauli strings $P_a, P_b$ are **QWC** when on every single qubit index $i$, either their Pauli factors match ($X, Y, Z$) or at least one is $I$ (for instance `XXIZ` and `IXIZ`). Graph-coloring the non-QWC incompatibility graph partitions terms into cliques $G_g$ that share a single-qubit tensor-product eigenbasis, requiring only depth-1 local rotations per circuit batch. Within any shared clique $G_g$, simultaneous sampling introduces intra-clique covariance $\\operatorname{Cov}(P_a, P_b) = \\langle P_a P_b \\rangle - \\langle P_a \\rangle \\langle P_b \\rangle$ into the total variance budget. While full general-commutativity grouping achieves slightly fewer cliques, it demands $O(n)$-depth entangling Clifford diagonalization circuits whose extra two-qubit gate errors often outweigh shot savings on NISQ hardware.\n\n"
                            "**Runtime Error Mitigation (`Pauli Twirling`, `TREX`, `ZNE`) & PUB Broadcasting:** inside production `EstimatorV2` pipelines, **Pauli twirling** (*Randomized Compiling*) brackets each noisy 2-qubit Clifford gate (`CX`/`CZ`) with random Pauli layers $P_L, P_R$ chosen so the ideal unitary remains invariant ($U_{\\text{2q}} = P_L' U_{\\text{2q}} P_R'$), converting coherent systematic over-rotations and phase miscalibrations into a tractable stochastic Pauli channel $\\mathcal{E}_{\\text{Pauli}}(\\rho) = \\sum_k p_k P_k \\rho P_k$. **TREX** (*Twirled Readout Error Extinction*) inserts random bit-flips before measurement to diagonalize the readout confusion channel, while **ZNE** (*Zero-Noise Extrapolation*) evaluates observables at amplified noise factors $\\lambda \\in \\{1, 3, 5\\}$ (via unitary gate folding $U \\to U(U^\\dagger U)^k$ or pulse stretching) and extrapolates to $\\lambda \\to 0$ (linear, Richardson polynomial, or exponential fits), balancing $O(\\epsilon^{m+1})$ truncation bias against variance inflation governed by the Lebesgue constants of the extrapolation weights. Meanwhile, passing an array of shape `(K, num_params)` inside a single PUB `(isa_qc, H_isa, param_grid)` broadcasts all $K$ parameter evaluations in one vectorized job and returns matching `.data.evs` and `.data.stds` shapes without repeated network round-trips.\n\n"
                            "**OpenQASM 3 as Standard IR:** calling `qasm3.dumps(isa_qc)` lowers circuits into **OpenQASM 3**. Unlike static OpenQASM 2 gate lists, OpenQASM 3 provides typed real-time classical variables (`bit`, `int[32]`, `float[64]`), structured `for`/`while` loops, low-latency `if/else` control-FPGA feedback, subroutines, and pulse-level timing primitives (`delay`, `box`, `stretch`) essential for dynamical decoupling (`XY4`) and fault-tolerant QEC."
                        ),
                    ),
                    equations=[
                        r"\langle H \rangle_\psi = \sum_{k=1}^{M} c_k \langle \psi | P_k | \psi \rangle, \qquad P_k \in \{I, X, Y, Z\}^{\otimes n}",
                        r"\operatorname{Var}(\hat{H}) = \sum_{k=1}^{M} \frac{c_k^2 \operatorname{Var}_\psi(P_k)}{N_k} \le \varepsilon^2",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Rotación de Bases de Pauli y Asignación Óptima de Shots por Lagrange",
                            en="Formal Derivation · Pauli Basis Rotations & Lagrange-Optimal Shot Allocation",
                        ),
                        summary=BiText(
                            es="Cómo transforma EstimatorV2 observables Pauli arbitrarios en mediciones Z y distribuye el presupuesto N_tot para minimizar la varianza estadística.",
                            en="How EstimatorV2 converts arbitrary Pauli observables to Z-basis measurements and allocates total shots N_tot to minimize sampling variance.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Diagonalización unitaria de X y Y hacia Z", en="Step 1 · Unitary diagonalization of X and Y into Z"),
                                explanation=BiText(
                                    es="Un chip estándar mide únicamente en la base Z = (+1)|0⟩⟨0| + (−1)|1⟩⟨1|. Usando HXH = Z y (HS†)Y(SH) = Z, medir X o Y en el qubit j consiste en anteponer H o HS† antes de medir en Z.",
                                    en="Standard QPU readout measures strictly in Z. Since HXH = Z and (HS†)Y(SH) = Z, measuring X or Y on qubit j simply prepends H or HS† right before Z readout.",
                                ),
                                equation=r"\langle \psi | X | \psi \rangle = \langle H\psi | Z | H\psi \rangle, \qquad \langle \psi | Y | \psi \rangle = \langle H S^\dagger \psi | Z | H S^\dagger \psi \rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Varianza binomial de una cadena de Pauli P_k", en="Step 2 · Sampling variance of a single Pauli string P_k"),
                                explanation=BiText(
                                    es="Como todo producto tensorial de Paulis cumple P_k² = I, sus únicas salidas posibles al medir son +1 y −1, luego Var(P_k) = ⟨P_k²⟩ − ⟨P_k⟩² = 1 − ⟨P_k⟩² ≤ 1.",
                                    en="Because every tensor product of Paulis satisfies P_k² = I, single-shot outcomes are strictly ±1, yielding Var(P_k) = ⟨P_k²⟩ − ⟨P_k⟩² = 1 − ⟨P_k⟩² ≤ 1.",
                                ),
                                equation=r"\sigma_k^2 = \operatorname{Var}_\psi(P_k) = 1 - \langle \psi | P_k | \psi \rangle^2 \le 1",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Optimización de Cauchy-Schwarz / Lagrange bajo presupuesto fijo N_tot", en="Step 3 · Lagrange / Cauchy-Schwarz minimization under fixed total shots N_tot"),
                                explanation=BiText(
                                    es="Queremos minimizar ∑ c_k² σ_k² / N_k sujeto a ∑ N_k = N_tot. Igualando las derivadas parciales de L = ∑ (c_k² σ_k² / N_k) + λ(∑ N_k − N_tot) a cero obtenemos N_k ∝ |c_k| σ_k, reduciendo la cota peor-caso con σ_k ≤ 1 al cuadrado de la norma L1.",
                                    en="Minimizing L = ∑ (c_k² σ_k² / N_k) + λ(∑ N_k − N_tot) with respect to N_k gives N_k ∝ |c_k| σ_k. Setting upper bound σ_k ≤ 1 yields optimal worst-case shot complexity quadratic in the L1 Pauli norm.",
                                ),
                                equation=r"N_k^* = N_{\text{tot}} \frac{|c_k|\sigma_k}{\sum_j |c_j|\sigma_j} \implies N_{\text{tot}} \le \frac{1}{\varepsilon^2}\left(\sum_{k=1}^{M} |c_k|\right)^2",
                            ),
                        ],
                        takeaway=BiText(
                            es="La distribución proporcional |c_k| evita gastar shots preciosos midiendo términos pequeños del Hamiltoniano mientras garantiza una desviación estándar controlada por debajo de ε.",
                            en="Weight-proportional shot allocation (N_k ∝ |c_k|) avoids wasting shots on tiny Hamiltonian terms while bounding estimator standard error below ε.",
                        ),
                    ),
                    code_example=(
                        "from qiskit import QuantumCircuit, transpile, qasm3\n"
                        "from qiskit.circuit import Parameter\n"
                        "from qiskit.primitives import StatevectorSampler, StatevectorEstimator\n"
                        "from qiskit.quantum_info import SparsePauliOp\n"
                        "from quanta_hw import build_qpu_coupling_map, get_qpu_profile\n\n"
                        "theta = Parameter('theta')\n"
                        "qc = QuantumCircuit(2)\n"
                        "qc.ry(theta, 0)\n"
                        "qc.cx(0, 1)\n\n"
                        "prof = get_qpu_profile('heron_heavy_hex_12q')\n"
                        "cm = build_qpu_coupling_map('heron_heavy_hex_12q')\n"
                        "isa_qc = transpile(qc, coupling_map=cm, basis_gates=prof['basis_gates'], optimization_level=2, seed_transpiler=42)\n"
                        "H_isa = SparsePauliOp.from_list([('ZZ', 1.0), ('XX', 0.5)]).apply_layout(isa_qc.layout)\n\n"
                        "evs = StatevectorEstimator().run([(isa_qc, H_isa, [[0.0], [1.5708], [3.1416]])]).result()[0].data.evs\n"
                        "print('Broadcast Estimator EVs:', [round(float(v), 4) for v in evs])\n\n"
                        "qc_m = qc.copy()\n"
                        "qc_m.measure_all()\n"
                        "counts = StatevectorSampler(seed=7).run([(qc_m, [1.5708])], shots=512).result()[0].data.meas.get_counts()\n"
                        "print('Sampler Bell counts:', counts)\n"
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Resuelto: Barrido Variacional con PUBs, Apply-Layout en Heron y OpenQASM 3",
                        en="3. Worked Example: Variational PUB Sweep, Heron Layout Alignment & OpenQASM 3",
                    ),
                    body=BiText(
                        es=(
                            "Construyamos de punta a punta un flujo realista de Qiskit 2.x que combina circuito parametrizado, compilación sobre un chip Heavy-Hex real de `quanta_hw`, alineación del observable con `apply_layout`, evaluación simultánea de múltiples ángulos en `StatevectorEstimator` y comparación frente a `StatevectorSampler`.\n\n"
                            "Considera el ansatz de 2 qubits $|\\psi(\\theta)\\rangle = \\text{CNOT}_{0\\to 1}(R_y(\\theta)|0\\rangle \\otimes |0\\rangle) = \\cos(\\theta/2)|00\\rangle + \\sin(\\theta/2)|11\\rangle$, y el observable $H = 0.8\\,Z\\otimes Z + 0.5\\,X\\otimes X$. Analíticamente:\n"
                            "* Para cualquier $\\theta$, como solo sobreviven $|00\\rangle$ y $|11\\rangle$, siempre se cumple $\\langle Z\\otimes Z \\rangle = \\cos^2(\\theta/2)(+1) + \\sin^2(\\theta/2)(+1) = +1.0$ con varianza cuántica nula $\\operatorname{Var}(ZZ) = 0$.\n"
                            "* En cambio, $\\langle X\\otimes X \\rangle = 2\\cos(\\theta/2)\\sin(\\theta/2) = \\sin(\\theta)$, por lo que la varianza intrínseca de medición es $\\operatorname{Var}(XX) = 1 - \\sin^2(\\theta) = \\cos^2(\\theta)$, alcanzando máximo ruido estadístico en $\\theta = 0, \\pi$ y cero varianza en los estados de Bell $\\theta = \\pi/2, 3\\pi/2$.\n"
                            "* Por tanto, $\\langle H(\\theta) \\rangle = 0.8 + 0.5\\sin(\\theta)$, alcanzando su máximo $+1.30$ en $\\theta = \\pi/2$ (estado de Bell $|\\Phi^+\\rangle$) y su mínimo $+0.30$ en $\\theta = 3\\pi/2$ (estado $|\\Phi^-\\rangle$). Al pasar `precision=0.01` en `EstimatorV2`, la primitiva asigna $N \\approx (\\Lambda/\\varepsilon)^2$ shots suficientes para garantizar incertidumbre estándar inferior a `0.01` en toda la curva.\n\n"
                            "El aspecto de ingeniería crítico al transpilar este ansatz sobre la topología física `heron_heavy_hex_12q` (que usa puertas nativas `['rz', 'sx', 'x', 'cz']` en 12 qubits) es inspeccionar `isa_qc.layout`. El objeto `TranspileLayout` registra tanto `initial_layout` (mapeo inicial lógico-a-físico antes de enrutar) como `routing_permutation` (permutaciones introducidas por eventuales `SWAP` de SABRE). Al invocar `H.apply_layout(isa_qc.layout)`, Qiskit expande el `SparsePauliOp` de 2 qubits al espacio completo de 12 qubits físicos rellenando los 10 qubits espectadores con identidades `I` y colocando los operadores `Z` y `X` exactamente sobre `isa_qc.layout.final_index_layout()`, evitando discrepancias silenciosas cuando el circuito se serializa luego a OpenQASM 3."
                        ),
                        en=(
                            "Let us walk end to end through a realistic Qiskit 2.x pipeline combining a parameterized ansatz, compilation onto a real `quanta_hw` Heavy-Hex QPU profile, observable layout alignment, batched parameter sweeping via `StatevectorEstimator`, and cross-checking against `StatevectorSampler`.\n\n"
                            "Consider the 2-qubit ansatz $|\\psi(\\theta)\\rangle = \\text{CNOT}_{0\\to 1}(R_y(\\theta)|0\\rangle \\otimes |0\\rangle) = \\cos(\\theta/2)|00\\rangle + \\sin(\\theta/2)|11\\rangle$ and observable $H = 0.8\\,Z\\otimes Z + 0.5\\,X\\otimes X$. Analytically:\n"
                            "* For every angle $\\theta$, only $|00\\rangle$ and $|11\\rangle$ carry nonzero amplitude, so $\\langle Z\\otimes Z \\rangle = +1.0$ identically with zero intrinsic quantum variance $\\operatorname{Var}(ZZ) = 0$.\n"
                            "* Meanwhile $\\langle X\\otimes X \\rangle = 2\\cos(\\theta/2)\\sin(\\theta/2) = \\sin(\\theta)$, yielding single-shot variance $\\operatorname{Var}(XX) = 1 - \\sin^2(\\theta) = \\cos^2(\\theta)$, which peaks at $\\theta = 0, \\pi$ and vanishes completely at the Bell eigenstates $\\theta = \\pi/2, 3\\pi/2$.\n"
                            "* Hence $\\langle H(\\theta) \\rangle = 0.8 + 0.5\\sin(\\theta)$, peaking at $+1.30$ for Bell state $|\\Phi^+\\rangle$ ($\\theta = \\pi/2$) and dipping to $+0.30$ at $|\\Phi^-\\rangle$ ($\\theta = 3\\pi/2$). Specifying a target `precision=0.01` in `EstimatorV2` automatically schedules enough shots ($N \\propto (\\Lambda/\\varepsilon)^2$) to bound statistical standard error across the entire parameter sweep.\n\n"
                            "When transpiling onto `heron_heavy_hex_12q` (`basis_gates=['rz', 'sx', 'x', 'cz']`, 12 physical qubits), inspecting `isa_qc.layout` reveals the exact compiler bookkeeping. The `TranspileLayout` object tracks both `initial_layout` (the logical-to-physical qubit assignment chosen before routing) and any `routing_permutation` induced by SABRE `SWAP` gates inserted to satisfy heavy-hex connectivity. Calling `H.apply_layout(isa_qc.layout)` automatically lifts the 2-qubit `SparsePauliOp` onto the full 12-qubit physical ISA Hilbert space by padding all 10 unused spectator wires with identity `I` operators and mapping `Z` and `X` terms strictly onto `isa_qc.layout.final_index_layout()`, ensuring `EstimatorV2` and downstream OpenQASM 3 circuit exports remain consistent with physical hardware readout registers. Finally, running `StatevectorSampler` in parallel on measured copies lets us independently reconstruct $\\langle ZZ \\rangle$ from computational counts and $\\langle XX \\rangle$ after appending pre-measurement Hadamard gates."
                        ),
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Compilación Heavy-Hex ISA, Apply-Layout y Barrido EstimatorV2",
                            en="Worked Example · Heavy-Hex ISA Transpilation, Apply-Layout & EstimatorV2 Sweep",
                        ),
                        problem=BiText(
                            es="Compila el ansatz paramétrico $R_y(\\theta)_0 \\to \\text{CX}_{0,1}$ al perfil físico `heron_heavy_hex_12q`, adapta $H = 0.8 ZZ + 0.5 XX$ con `apply_layout`, evalúa el PUB en $\\theta \\in \\{0, \\pi/2, 3\\pi/2\\}$ y verifica la concordancia analítica $0.8 + 0.5\\sin(\\theta)$.",
                            en="Compile the parametric ansatz $R_y(\\theta)_0 \\to \\text{CX}_{0,1}$ onto `heron_heavy_hex_12q`, align $H = 0.8 ZZ + 0.5 XX$ with `apply_layout`, evaluate the PUB at $\\theta \\in \\{0, \\pi/2, 3\\pi/2\\}$, and verify exact match with $0.8 + 0.5\\sin(\\theta)$.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Circuito parametrizado e ISA Transpilation", en="Step 1 · Parameterized circuit & ISA Transpilation"),
                                explanation=BiText(
                                    es="Declaramos `Parameter('theta')`, construimos el circuito abstracto de 2 qubits sin mediciones y transpilamos con optimization_level=3 sobre `heron_heavy_hex_12q`.",
                                    en="Declare `Parameter('theta')`, build the unmeasured 2-qubit circuit, and transpile at optimization_level=3 onto `heron_heavy_hex_12q`.",
                                ),
                                equation=r"U_{\text{ISA}}(\theta) = \text{transpile}\big(\text{CNOT}_{0,1}(R_y(\theta)\otimes I),\; \text{Heron 12Q}\big)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Alineación de SparsePauliOp con apply_layout", en="Step 2 · SparsePauliOp alignment via apply_layout"),
                                explanation=BiText(
                                    es="`isa_qc` tiene ancho 12 qubits. Aplicamos `H.apply_layout(isa_qc.layout)` para proyectar ZZ y XX exactamente sobre los índices físicos asignados.",
                                    en="`isa_qc` spans 12 physical qubits. Calling `H.apply_layout(isa_qc.layout)` embeds ZZ and XX cleanly onto the assigned physical indices.",
                                ),
                                equation=r"H_{\text{ISA}} = \mathcal{L}_{\text{layout}}(0.8\,Z_0 Z_1 + 0.5\,X_0 X_1) \in \mathcal{B}\big((\mathbb{C}^2)^{\otimes 12}\big)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Evaluación vectorial PUB en StatevectorEstimator", en="Step 3 · Vectorized PUB evaluation in StatevectorEstimator"),
                                explanation=BiText(
                                    es="Pasamos `[(isa_qc, H_isa, [[0.0], [pi/2], [3*pi/2]])]`: obtenemos `[0.80, 1.30, 0.30]` y comprobamos coincidencia exacta frente a 0.8 + 0.5*sin(theta).",
                                    en="Submit `[(isa_qc, H_isa, [[0.0], [pi/2], [3*pi/2]])]`, retrieving `[0.80, 1.30, 0.30]` matching 0.8 + 0.5*sin(theta) exactly.",
                                ),
                                equation=r"\langle H(\theta) \rangle = 0.8 + 0.5\sin(\theta) \implies \{0.80,\; 1.30,\; 0.30\}",
                            ),
                        ],
                        result=BiText(
                            es="La alineación `apply_layout` preserva con precisión de máquina el valor esperado incluso cuando el transpilador mapea el circuito sobre 12 qubits físicos Heavy-Hex.",
                            en="`apply_layout` preserves machine-precision expectation values even after the transpiler embeds the 2-qubit logic onto 12 physical Heavy-Hex wires.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit, transpile, qasm3\n"
                            "from qiskit.circuit import Parameter\n"
                            "from qiskit.primitives import StatevectorEstimator, StatevectorSampler\n"
                            "from qiskit.quantum_info import SparsePauliOp\n"
                            "from quanta_hw import build_qpu_coupling_map, get_qpu_profile\n\n"
                            "theta = Parameter('theta')\n"
                            "qc = QuantumCircuit(2)\n"
                            "qc.ry(theta, 0)\n"
                            "qc.cx(0, 1)\n\n"
                            "prof = get_qpu_profile('heron_heavy_hex_12q')\n"
                            "cm = build_qpu_coupling_map('heron_heavy_hex_12q')\n"
                            "isa_qc = transpile(qc, coupling_map=cm, basis_gates=prof['basis_gates'], optimization_level=3, seed_transpiler=42)\n"
                            "H = SparsePauliOp.from_list([('ZZ', 0.8), ('XX', 0.5)])\n"
                            "H_isa = H.apply_layout(isa_qc.layout)\n\n"
                            "angles = [0.0, math.pi / 2.0, 1.5 * math.pi]\n"
                            "est_res = StatevectorEstimator().run([(isa_qc, H_isa, [[a] for a in angles])]).result()[0].data.evs\n"
                            "theory = np.array([0.8 + 0.5 * math.sin(a) for a in angles])\n"
                            "print('ISA vs theory match:', np.allclose(est_res, theory, atol=1e-7))\n"
                            "print('EVs:', [round(float(x), 4) for x in est_res])\n"
                            "qc_meas = qc.copy()\n"
                            "qc_meas.measure_all()\n"
                            "cnt = StatevectorSampler(seed=9).run([(qc_meas, [math.pi / 2.0])], shots=256).result()[0].data.meas.get_counts()\n"
                            "print('Sampler at pi/2:', cnt)\n"
                            "print('OpenQASM3 lines:', len(qasm3.dumps(isa_qc.assign_parameters({theta: 0.5})).splitlines()))\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Errores Típicos en Producción y Buenas Prácticas de Compilación",
                        en="4. Common Production Pitfalls & Compilation Best Practices",
                    ),
                    body=BiText(
                        es=(
                            "Antes de pasar a circuitos dinámicos con medición intermedia, verifica estas trampas clásicas de ingeniería en Qiskit 2.x:\n"
                            "* **Pasar mediciones a `EstimatorV2`**: si olvidas conservar una copia del circuito sin `measure_all()`, `StatevectorEstimator` y los backends V2 rechazan el PUB o invalidan la rotación de bases de Pauli; mantén siempre el circuito unitario puro para `EstimatorV2` y una copia medida aparte para `SamplerV2`.\n"
                            "* **Omitir `seed_transpiler` en benchmarks**: el algoritmo de enrutamiento SABRE utiliza recorridos bidireccionales estocásticos; sin `seed_transpiler` fijo, dos compilaciones sucesivas del mismo circuito producen distinto número de puertas `CZ`/`CX` y profundidades dispares, contaminando experimentos de ablación.\n"
                            "* **Ignorar la agrupación QWC y enlazar parámetros antes de tiempo**: evaluar 64 términos no conmutantes exige ~8 a 15 circuitos distintos tras agrupar QWC; medir uno por uno desperdicia hasta el 90% del presupuesto experimental. Del mismo modo, evita llamar `assign_parameters()` dentro de un bucle de Python antes de `transpile`: compila el circuito simbólico una sola vez a ISA y pasa todos los vectores vía broadcasting en el PUB.\n"
                            "* **Confundir `precision` en Estimator con `shots` enteros en Sampler y abusar de ZNE**: `EstimatorV2` recibe una tolerancia estadística objetivo `precision` (por ejemplo `0.01`, escalando shots como $O(1/\\varepsilon^2)$), mientras `SamplerV2` recibe un entero explícito `shots`. Además, si activas ZNE polinomial de alto grado sin aumentar `shots` proporcionalmente, la amplificación de varianza por los coeficientes de extrapolación puede destruir la ganancia en sesgo."
                        ),
                        en=(
                            "Before moving into dynamic mid-circuit control flow, keep these critical Qiskit 2.x engineering pitfalls in check:\n"
                            "* **Passing measured circuits to `EstimatorV2`**: always separate measured circuit copies for `SamplerV2` from unmeasured unitary circuits for `EstimatorV2`, since terminal measurements block Estimator's automatic Pauli basis-rotation pass.\n"
                            "* **Omitting `seed_transpiler` in reproducible benchmarks**: SABRE layout and bidirectional routing are randomized; fixing `seed_transpiler` guarantees deterministic 2-qubit gate counts and circuit depths across ablation runs.\n"
                            "* **Skipping QWC grouping or binding parameters prematurely**: partitioning a `SparsePauliOp` into QWC cliques measures dozens of commuting observables per circuit batch rather than running one circuit per term. Likewise, never call `assign_parameters()` inside a Python loop prior to `transpile`; compile the symbolic `ParameterVector` circuit to ISA once and broadcast the entire parameter array through a single PUB.\n"
                            "* **Confusing `precision` vs. `shots` and under-budgeting ZNE variance**: `EstimatorV2` accepts a target statistical error `precision` ($N \\propto (\\Lambda/\\varepsilon)^2$), whereas `SamplerV2` takes an integer `shots` budget. Furthermore, enabling high-order polynomial ZNE without scaling shot counts to absorb extrapolation weight amplification can inflate variance worse than the raw hardware bias; monitor `stds` carefully and match `num_randomizations` and `shots_per_randomization` when enabling Pauli twirling."
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-q2-qwc-group",
                        prompt=BiText(
                            es="¿Cuál de los siguientes pares de cadenas de Pauli es Qubit-Wise Commuting (QWC) y puede medirse en un solo circuito compartiendo rotaciones locales de 1 qubit?",
                            en="Which pair of Pauli strings is Qubit-Wise Commuting (QWC) and measurable inside a single circuit via local 1-qubit rotations?",
                        ),
                        options=[
                            BiText(es="XZ y ZX, porque ambos operadores intercambian X y Z en qubits opuestos para conmutar globalmente", en="XZ and ZX, because swapping X and Z across wires lets the two-qubit strings commute globally"),
                            BiText(es="XX y YY, porque el producto de dos pares ortogonales mantiene paridad conmutativa", en="XX and YY, because pairs of orthogonal Paulis keep overall commutative sign parity"),
                            BiText(es="XI y XZ, porque en el qubit izquierdo solo aparece X/X y en el derecho coinciden I/Z", en="XI and XZ, because qubit 1 shares X/X and qubit 0 holds I/Z (matching or identity on every wire)"),
                            BiText(es="XY y YX, porque tienen idéntica traza nula en el espacio compuesto de 2 qubits", en="XY and YX, because both carry identical zero trace across the 2-qubit space"),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="En QWC cada posición qubit a qubit debe coincidir o contener I. Note que XZ y ZX conmutan globalmente (2 pares anticonmutantes), pero NO son QWC: no se miden sin puerta entrelazante extra!",
                            en="QWC demands matching non-I Paulis on every single wire. Although XZ and ZX commute globally, they are NOT QWC and cannot share local 1-qubit measurement bases!",
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="sandbox",
                preset_id="qiskit2_primitives_v2",
                title=BiText(
                    es="Sandbox Qiskit 2.x: Primitivas StatevectorSampler y StatevectorEstimator",
                    en="Qiskit 2.x Sandbox: StatevectorSampler & StatevectorEstimator Primitives",
                ),
                instructions=BiText(
                    es="Ejecuta el template `qiskit2_primitives_v2` en el Sandbox para verificar empíricamente el resultado de Estimator (`⟨0.8 ZZ + 0.5 XX⟩`), Sampler y el código OpenQASM 3 generado.",
                    en="Run the `qiskit2_primitives_v2` template in the Sandbox to empirically verify both Estimator (`⟨0.8 ZZ + 0.5 XX⟩`), Sampler bitstrings, and generated OpenQASM 3.",
                ),
                missions=[
                    LabMission(
                        id="mission-qiskit2-v2",
                        title=BiText(
                            es="Misión Empírica · Verifica EstimatorV2 y SamplerV2 en Bell",
                            en="Empirical Mission · Verify EstimatorV2 & SamplerV2 on Bell",
                        ),
                        poe_predict_prompt=BiText(
                            es="Sobre el par de Bell |Φ+⟩ = (|00⟩+|11⟩)/√2, ejecutas `StatevectorEstimator` con el observable 0.8·(Z⊗Z) + 0.5·(X⊗X). ¿Qué valor esperado reporta `data.evs`?",
                            en="On Bell state |Φ+⟩ = (|00⟩+|11⟩)/√2, you run `StatevectorEstimator` with observable 0.8·(Z⊗Z) + 0.5·(X⊗X). What expectation value does `data.evs` report?",
                        ),
                        poe_predict_options=[
                            BiText(es="0.0 porque P(00)=P(11)=0.5 se anulan simétricamente en los dos términos de Pauli", en="0.0 because P(00)=P(11)=0.5 cancel out across both Pauli operators"),
                            BiText(es="−0.3 porque ⟨ZZ⟩ = −1.0 y ⟨XX⟩ = +1.0 tras aplicar H y CNOT", en="−0.3 because ⟨ZZ⟩ = −1.0 and ⟨XX⟩ = +1.0 after H and CNOT"),
                            BiText(es="+1.3 porque |Φ+⟩ es autoestado +1 simultáneo tanto de Z⊗Z como de X⊗X", en="+1.3 because |Φ+⟩ is a simultaneous +1 eigenstate of both Z⊗Z and X⊗X"),
                            BiText(es="Un diccionario {'00': 512, '11': 512} con las frecuencias muestreadas", en="A sampled bitstring histogram dict {'00': 512, '11': 512}"),
                        ],
                        poe_predict_correct=2,
                        goal=BiText(
                            es="Ejecuta `qiskit2_primitives_v2` en el Sandbox y confirma en la salida la línea `Estimator` (+1.3) junto con los conteos de `Sampler` (la misión se valida automáticamente al ejecutar).",
                            en="Execute `qiskit2_primitives_v2` in the Sandbox and confirm both `Estimator` (+1.3) and `Sampler` counts in stdout (auto-verifies cleanly upon run).",
                        ),
                        verify_kind="sandbox_run",
                        verify_params={"stdout_contains": "Estimator", "min_qubits": 2},
                        explain_prompt=BiText(
                            es="Explica cuándo usar SamplerV2 (distribuciones de bitstrings, Grover, QPE) frente a EstimatorV2 (energías esperadas de SparsePauliOp, VQE, gradientes).",
                            en="Explain when to use SamplerV2 (bitstring distributions, Grover, QPE) versus EstimatorV2 (SparsePauliOp expectation values, VQE, gradients).",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-qiskit2-primitives",
                    prompt=BiText(
                        es="¿Qué primitiva de Qiskit 2.x debes usar para evaluar ⟨ψ(θ)|H|ψ(θ)⟩ dado un Hamiltoniano molecularescrito como SparsePauliOp?",
                        en="Which Qiskit 2.x primitive computes expectation values ⟨ψ(θ)|H|ψ(θ)⟩ given a molecular Hamiltonian encoded as a SparsePauliOp?",
                    ),
                    options=[
                        BiText(es="La función clásica qiskit.execute(qc, BasicAer.get_backend('statevector_simulator')) directamente sin PUBs", en="Legacy qiskit.execute(qc, BasicAer.get_backend('statevector_simulator')) directly without PUBs"),
                        BiText(es="SamplerV2 agregando measure_all() al circuito parametrizado y promediando las amplitudes complejas", en="SamplerV2 with measure_all() on the parameterized circuit while averaging raw complex amplitudes"),
                        BiText(es="EstimatorV2 (como StatevectorEstimator) pasando circuitos sin mediciones", en="EstimatorV2 (such as StatevectorEstimator) passing unmeasured circuits"),
                        BiText(es="Únicamente transpile(qc, optimization_level=3) sobre un backend simulado", en="Solely transpile(qc, optimization_level=3) on a target coupling map"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="EstimatorV2 recibe PUBs (circuito sin mediciones, SparsePauliOp, parámetros) y devuelve los valores esperados en `.data.evs`.",
                        en="EstimatorV2 takes PUBs (unmeasured circuit, SparsePauliOp, parameters) and returns expectation values in `.data.evs`.",
                    ),
                ),
                QuizQuestion(
                    id="q2-qiskit2-api",
                    prompt=BiText(
                        es="¿Cuál de los siguientes fragmentos usa exclusivamente APIs vigentes y válidas de Qiskit 2.x?",
                        en="Which snippet uses strictly current, valid Qiskit 2.x APIs?",
                    ),
                    options=[
                        BiText(es="from qiskit_aer import AerSimulator; qc.cx(0, 1); qasm3.dumps(qc)", en="from qiskit_aer import AerSimulator; qc.cx(0, 1); qasm3.dumps(qc)"),
                        BiText(es="from qiskit import Aer, execute; qc.cnot(0, 1); print(qc.qasm()) si usamos OpenQASM 2", en="from qiskit import Aer, execute; qc.cnot(0, 1); print(qc.qasm()) in OpenQASM 2"),
                        BiText(es="qc.u3(1.5, 0.2, 0.4, 0); qc.measure_all().c_if(creg, 1) dentro de PassManager", en="qc.u3(1.5, 0.2, 0.4, 0); qc.measure_all().c_if(creg, 1) inside PassManager"),
                        BiText(es="from qiskit.providers.basicaer import BasicAer; sim = BasicAer.get_backend('qasm_simulator')", en="from qiskit.providers.basicaer import BasicAer; sim = BasicAer.get_backend('qasm_simulator')"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="En Qiskit 2.x `AerSimulator` viene de `qiskit_aer`, las puertas usan `cx`/`p`/`u` y la serialización moderna es `qasm3.dumps`.",
                        en="In Qiskit 2.x `AerSimulator` lives in `qiskit_aer`, gates use `cx`/`p`/`u`, and serialization uses `qasm3.dumps`.",
                    ),
                ),
                QuizQuestion(
                    id="q3-qiskit2-apply-layout",
                    prompt=BiText(
                        es="Tras transpilar un circuito de 2 qubits a una QPU de 12 qubits Heavy-Hex (`isa_qc`), ¿qué sucede si envías a EstimatorV2 el `SparsePauliOp('ZZ')` original de 2 qubits sin llamar `apply_layout`?",
                        en="After transpiling a 2-qubit circuit onto a 12-qubit Heavy-Hex QPU (`isa_qc`), what happens if you submit the original 2-qubit `SparsePauliOp('ZZ')` without calling `apply_layout`?",
                    ),
                    options=[
                        BiText(es="EstimatorV2 inserta automáticamente puertos SWAP dentro del observable para corregir la diferencia", en="EstimatorV2 automatically appends virtual SWAP gates inside the observable to align qubit counts"),
                        BiText(es="Falla por desajuste de ancho (2 vs 12) o mide los qubits físicos incorrectos tras el routing", en="It fails on width mismatch (2 vs 12) or probes the wrong physical wires after routing"),
                        BiText(es="Funciona exactamente igual porque la energía es invariante bajo cualquier permutación del chip", en="It produces exact identical results because energy is invariant under hardware permutation"),
                        BiText(es="Duplica automáticamente la precisión estadística al descartar los 10 qubits ancilla libres", en="It automatically doubles statistical precision by discarding all 10 unused wires"),
                    ],
                    correct_index=1,
                    misconception_tag="little-endian",
                    explanation=BiText(
                        es="Un circuito transpilado tiene la dimensión del chip (12 qubits) y qubits lógicos reordenados por Layout/SABRE; `H.apply_layout(isa_qc.layout)` es obligatorio.",
                        en="A transpiled ISA circuit matches hardware width (12 qubits) with permuted wires, making `H.apply_layout(isa_qc.layout)` mandatory.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si el transpilador mapea el qubit lógico 0 al qubit físico 5 y el lógico 1 al físico 7 en un registro de 12 qubits, ¿qué hace `SparsePauliOp('ZZ').apply_layout(isa_qc.layout)`?",
                        en="Tier 2 · If layout assigns logical qubit 0 to physical qubit 5 and logical qubit 1 to physical qubit 7 across 12 qubits, what does `SparsePauliOp('ZZ').apply_layout(isa_qc.layout)` construct?",
                    ),
                    tier2_options=[
                        BiText(es="Construye una cadena Pauli de 12 qubits con identidad I en todos salvo Z en las posiciones físicas 5 y 7", en="A 12-qubit Pauli string with identity I everywhere except Z on physical positions 5 and 7"),
                        BiText(es="Reduce el circuito `isa_qc` de 12 qubits de vuelta a un circuito compacto de 2 qubits", en="It compresses the 12-qubit `isa_qc` circuit back down into a 2-qubit circuit"),
                        BiText(es="Reemplaza ambos operadores Z por Hadamards físicos en el mapa de acoplamiento completo", en="It replaces both Z factors with physical Hadamard gates across the entire coupling map"),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="`apply_layout` rellena con `I` los qubits físicos inactivos y posiciona `Z` exactamente en los cables donde reside la información lógica final.",
                        en="`apply_layout` pads unused wires with `I` and places `Z` at the exact final physical wires carrying the logical states.",
                    ),
                ),
                QuizQuestion(
                    id="q4-qiskit2-shot-budget",
                    prompt=BiText(
                        es="Por asignación óptima de Lagrange en EstimatorV2, quieres reducir la tolerancia objetivo de error estadístico ε a la mitad (ε → ε/2) para un Hamiltoniano fijo. ¿Cómo cambia el número total de shots requerido?",
                        en="Under optimal Lagrange shot allocation in EstimatorV2, you tighten target statistical error tolerance ε by half (ε → ε/2) for a fixed Hamiltonian. How does the required shot budget scale?",
                    ),
                    options=[
                        BiText(es="Se duplica (2× más shots) por linealidad directa de los promedios muestrales", en="Doubles (2× shots) by direct linearity of empirical averages"),
                        BiText(es="Permanece constante si se habilita agrupación QWC previa sobre los términos Pauli", en="Remains unchanged whenever QWC Pauli grouping is enabled"),
                        BiText(es="Crece a la mitad porque menos incertidumbre implica muestras más rápidas", en="Drops by half because tighter tolerances shorten sampling runs"),
                        BiText(es="Se cuadruplica (4× más shots) porque el presupuesto escala como (∑|c_k|)² / ε²", en="Quadruples (4× shots) because total shots scale as (∑|c_k|)² / ε²"),
                    ],
                    correct_index=3,
                    misconception_tag="shot-noise",
                    explanation=BiText(
                        es="Como la desviación estándar cae con 1/√N, reducir ε a la mitad obliga a multiplicar N por 2² = 4.",
                        en="Because standard error scales as 1/√N, halving ε requires multiplying total shots by 2² = 4.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si un Hamiltoniano es H = 2.0·ZZ + 0.2·XX y dispones de 10.000 shots totales (asumiendo varianzas iguales σ_k ≈ 1), ¿qué fracción aproximada conviene asignar al término 2.0·ZZ?",
                        en="Tier 2 · For H = 2.0·ZZ + 0.2·XX with 10,000 total shots (assuming equal σ_k ≈ 1), roughly what share of shots is optimal for the 2.0·ZZ term?",
                    ),
                    tier2_options=[
                        BiText(es="50% cada uno (5.000 y 5.000) por simetría geométrica de las matrices de Pauli", en="50% each (5,000 and 5,000) by symmetry of Pauli operators"),
                        BiText(es="90.9% al término ZZ (|2.0| / (2.0 + 0.2)) y 9.1% al término XX para minimizar Var(H)", en="90.9% on ZZ (|2.0| / (2.0 + 0.2)) and 9.1% on XX to minimize Var(H)"),
                        BiText(es="90.9% al término XX más pequeño para compensar su menor amplitud absoluta", en="90.9% on the smaller XX term to boost its tiny absolute amplitude"),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="La solución de Cauchy-Schwarz da N_k proporcional a |c_k|σ_k: 2.0 / 2.2 ≈ 90.9% minimiza la varianza conjunta.",
                        en="Cauchy-Schwarz yields N_k proportional to |c_k|σ_k: 2.0 / 2.2 ≈ 90.9% minimizes overall variance.",
                    ),
                ),
                QuizQuestion(
                    id="q5-qiskit2-sabre-seed",
                    prompt=BiText(
                        es="¿Por qué conviene fijar `seed_transpiler` al ejecutar experimentos comparativos o pipelines de CI sobre topologías Heavy-Hex?",
                        en="Why is fixing `seed_transpiler` best practice in benchmarks and CI pipelines targeting Heavy-Hex topologies?",
                    ),
                    options=[
                        BiText(es="Porque SABRE es estocástico al explorar rutas SWAP y sin semilla cambia el conteo de 2Q en cada corrida", en="Because SABRE routing is randomized and without a seed the 2Q gate count varies per run"),
                        BiText(es="Porque sin semilla fija Qiskit desactiva las puertas nativas de microondas y usa puertas clásicas", en="Because without a fixed seed Qiskit disables native basis gates and falls back to classical gates"),
                        BiText(es="Porque solo con `seed_transpiler` es posible exportar un circuito válido a formato OpenQASM 3", en="Because `seed_transpiler` is syntactically required by `qasm3.dumps` to compile"),
                        BiText(es="Porque el optimizador congela físicamente los tiempos T1 y T2 reales del procesador IBM", en="Because setting the seed locks physical T1 and T2 drift inside the dilution refrigerator"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Los pases estocásticos de Layout y SABRE Routing usan muestreo aleatorio para romper empates y evaluar SWAPs; fijar `seed_transpiler` garantiza reproducibilidad.",
                        en="Stochastic layout and SABRE routing break ties randomly; fixing `seed_transpiler` ensures deterministic depth and gate counts.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-prog-shot-budget",
                    prompt=BiText(
                        es="Un Hamiltoniano tiene pesos Pauli con norma L1 $\\Lambda = \\sum_k |c_k| = {lam}$ y deseas estimar $\\langle H \\rangle$ con cota peor-caso de varianza $\\Lambda^2 / N \\le \\varepsilon^2$ para $\\varepsilon = {eps}$. ¿Cuántos shots totales $N$ requiere la fórmula $(\\Lambda / \\varepsilon)^2$?",
                        en="A Hamiltonian has Pauli L1 norm $\\Lambda = \\sum_k |c_k| = {lam}$ and you bound estimator variance via $\\Lambda^2 / N \\le \\varepsilon^2$ at tolerance $\\varepsilon = {eps}$. How many total shots $N = (\\Lambda / \\varepsilon)^2$ are needed?",
                    ),
                    unit="shots",
                    numeric_answer=40000.0,
                    tolerance=1.0,
                    formula_hint=BiText(
                        es="$N = (\\Lambda / \\varepsilon)^2$",
                        en="$N = (\\Lambda / \\varepsilon)^2$",
                    ),
                    explanation=BiText(
                        es="Con asignación óptima de shots $N \\approx (\\sum |c_k|)^2 / \\varepsilon^2$.",
                        en="Under optimal shot allocation, $N \\approx (\\sum |c_k|)^2 / \\varepsilon^2$.",
                    ),
                    misconception_tag="shot-noise",
                    variants=[
                        NumericVariant(params={"lam": 2.0, "eps": 0.01}, numeric_answer=40000.0),
                        NumericVariant(params={"lam": 3.0, "eps": 0.02}, numeric_answer=22500.0),
                        NumericVariant(params={"lam": 1.5, "eps": 0.01}, numeric_answer=22500.0),
                    ],
                ),
                NumericQuestion(
                    id="num-prog-pub-points",
                    prompt=BiText(
                        es="En un experimento con `StatevectorEstimator` envías $B = {b}$ circuitos distintos (PUBs), y cada PUB barre un arreglo de $K = {k}$ vectores de parámetros para un `SparsePauliOp` agrupado en $G = {g}$ grupos QWC. ¿Cuántos circuitos físicos totales (puntos $\\times$ grupos QWC) se ejecutan en la QPU?",
                        en="In a `StatevectorEstimator` job you submit $B = {b}$ PUBs, each sweeping $K = {k}$ parameter vectors over a `SparsePauliOp` partitioned into $G = {g}$ QWC cliques. How many total QPU measurement circuits ($B \\cdot K \\cdot G$) execute?",
                    ),
                    unit="circuits",
                    numeric_answer=240.0,
                    tolerance=0.1,
                    formula_hint=BiText(
                        es="$N_{{\\text{{circ}}}} = B \\cdot K \\cdot G$",
                        en="$N_{{\\text{{circ}}}} = B \\cdot K \\cdot G$",
                    ),
                    explanation=BiText(
                        es="Cada combinación (circuito, punto paramétrico, grupo QWC) requiere una ejecución en base rotada.",
                        en="Each (ansatz, parameter point, QWC clique) triple maps to one basis-rotated execution.",
                    ),
                    variants=[
                        NumericVariant(params={"b": 2, "k": 20, "g": 6}, numeric_answer=240.0),
                        NumericVariant(params={"b": 3, "k": 15, "g": 4}, numeric_answer=180.0),
                        NumericVariant(params={"b": 4, "k": 25, "g": 5}, numeric_answer=500.0),
                    ],
                ),
                NumericQuestion(
                    id="num-prog-optimal-weight-shots",
                    prompt=BiText(
                        es="Dispones de $N_{{tot}} = {ntot}$ shots repartidos óptimamente entre dos términos de igual varianza unitaria ($\\sigma_1=\\sigma_2=1$) con coeficientes $|c_1| = {c1}$ y $|c_2| = {c2}$. ¿Cuántos shots asigna la fórmula $N_1 = N_{{tot}} \\frac{{|c_1|}}{{|c_1| + |c_2|}}$ al primer término?",
                        en="You have $N_{{tot}} = {ntot}$ total shots split optimally between two unit-variance Pauli terms ($\\sigma_1=\\sigma_2=1$) with coefficients $|c_1| = {c1}$ and $|c_2| = {c2}$. How many shots $N_1 = N_{{tot}} \\frac{{|c_1|}}{{|c_1| + |c_2|}}$ go to term 1?",
                    ),
                    unit="shots",
                    numeric_answer=8000.0,
                    tolerance=1.0,
                    formula_hint=BiText(
                        es="$N_1 = N_{{\\text{{tot}}}} \\cdot |c_1| / (|c_1| + |c_2|)$",
                        en="$N_1 = N_{{\\text{{tot}}}} \\cdot |c_1| / (|c_1| + |c_2|)$",
                    ),
                    explanation=BiText(
                        es="La asignación proporcional a $|c_1|$ optimiza el error estándar de la suma ponderada.",
                        en="Proportional shot weighting minimizes overall variance of the weighted sum.",
                    ),
                    variants=[
                        NumericVariant(params={"ntot": 10000, "c1": 4.0, "c2": 1.0}, numeric_answer=8000.0),
                        NumericVariant(params={"ntot": 12000, "c1": 3.0, "c2": 1.0}, numeric_answer=9000.0),
                        NumericVariant(params={"ntot": 8000, "c1": 3.0, "c2": 5.0}, numeric_answer=3000.0),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Qiskit 2.x Migration & Primitives Guide",
                    authors_or_org="IBM Quantum",
                    year=2026,
                    url="https://docs.quantum.ibm.com/guides",
                ),
                Reference(
                    title="Qiskit API Reference: qiskit.primitives (Sampler & Estimator V2)",
                    authors_or_org="IBM Quantum / Qiskit",
                    year=2026,
                    url="https://docs.quantum.ibm.com/api/qiskit/primitives",
                ),
            ],
            tags=["qiskit2", "primitives", "openqasm3", "transpile", "qwc"],
        ),
        Lesson(
            id="prog-dynamic-aer",
            track_id="core-programming",
            order=2,
            title=BiText(
                es="Circuitos Dinámicos (if_test, Mid-Circuit Measurement) y Ruido en Aer",
                en="Dynamic Circuits (if_test, Mid-Circuit Measurement) & Aer Noise Models",
            ),
            summary=BiText(
                es="Control de flujo clásico en tiempo real dentro del tiempo de coherencia T2, principios de medición diferida y Repeat-Until-Success, métodos especializados de Aer y mitigación de errores de lectura.",
                en="Real-time classical feedback within T2 coherence windows, deferred measurement and Repeat-Until-Success protocols, specialized Aer backends, and readout error mitigation.",
            ),
            difficulty="intermediate",
            estimated_minutes=55,
            prerequisites=["prog-qiskit2-primitives"],
            learning_objectives=[
                BiText(
                    es="Escribir bloques condicionales modernos `with qc.if_test((creg, val)):`, resets activos y bucles en Qiskit 2.x / OpenQASM 3.",
                    en="Author modern `with qc.if_test((creg, val)):` conditional feedback, active resets, and loops in Qiskit 2.x / OpenQASM 3.",
                ),
                BiText(
                    es="Elegir el método correcto de Qiskit Aer (statevector, density_matrix, stabilizer, matrix_product_state) según su complejidad espacial.",
                    en="Select the right Qiskit Aer backend method (statevector, density_matrix, stabilizer, matrix_product_state) by memory/runtime complexity.",
                ),
                BiText(
                    es="Construir un `NoiseModel` con relajación térmica T1/T2 + `ReadoutError` y aplicar mitigación clásica por inversión de matriz de confusión.",
                    en="Construct a realistic `NoiseModel` combining T1/T2 thermal relaxation + `ReadoutError` and apply confusion-matrix readout mitigation.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Medición Intermedia, Feed-Forward FPGA y Principio de Medición Diferida",
                        en="1. Mid-Circuit Measurement, FPGA Feed-Forward & Deferred Measurement",
                    ),
                    body=BiText(
                        es=(
                            "Durante la primera década de la computación cuántica experimental, los chips ejecutaban exclusivamente **circuitos estáticos**: todas las compuertas corrían de corrido y la única medición ocurría al final del programa antes de apagar el pulso. Los procesadores actuales soportan **circuitos dinámicos**, abriendo un bucle de retroalimentación clásica en tiempo real mientras los demás qubits siguen manteniendo su superposición coherente.\n\n"
                            "En Qiskit 2.x y OpenQASM 3 dispones de tres primitivos dinámicos nativos:\n"
                            "* **Medición intermedia y reset activo (`qc.measure(q, c)` / `qc.reset(q)`)**: permite medir una ancilla a mitad del circuito y reutilizar ese mismo qubit físico decenas de veces (por ejemplo en ciclos sucesivos de extracción de síndrome QEC o Estimación Iterativa de Fase, IPE). En electrodinámica cuántica de circuitos (cQED), la lectura dispersiva acopla el qubit a un resonador de microondas cuya cavidad tarda unos pocos $\\kappa^{-1}$ en poblarse y vaciarse de fotones tras el pulso de lectura. El reset activo rápido discrimina el estado y, si detecta `1`, dispara un pulso `X` condicional en menos de un microsegundo en lugar de esperar pasivamente $5 T_1$ de relajación térmica.\n"
                            "* **Ramificación condicional en tiempo real (`with qc.if_test((cbit, 1)) as else_:`)**: un controlador FPGA demodula en fase y cuadratura (I/Q) la señal analógica del resonador, aplica un clasificador lineal, distribuye el bit clásico por la red de sincronización de reloj del chasis y decide si aplicar correcciones Pauli (`X`, `Z`) antes de que la coherencia decaiga. Esto implementa la fase final de **Teletransportación Cuántica**, fusión adaptativa de estados *cluster* en computación basada en mediciones (MBQC) y protocolos **Repeat-Until-Success (RUS)**.\n"
                            "* **Bucles dinámicos y ramificación múltiple (`with qc.while_loop((creg, 0)):`, `qc.switch`)**: repiten un subcircuito probabilístico hasta que una ancilla marque éxito, logrando síntesis de rotaciones arbitrarias con menor conteo promedio de puertas $T$ que las secuencias deterministas de Solovay-Kitaev.\n\n"
                            "**Presupuesto físico de latencia ($t_{\\text{clásico}} / T_2$) y Desacoplamiento Dinámico:** el feed-forward no es gratis en hardware real. Mientras el resonador se vacía y la FPGA enruta la decisión clásica ($t_{\\text{lat}}$ típicamente de $400\\text{ ns}$ a $1.5\\,\\mu\\text{s}$ en superconductores), todos los qubits espectadores en espera sufren relajación longitudinal $T_1$ y desfasamiento transversal $T_2$. La supervivencia aproximada de coherencia es $\\exp(-t_{\\text{lat}}/T_2)$, lo que induce un error por qubit espectador $P_{\\text{idle}} \\approx 1 - e^{-t_{\\text{lat}}/T_2}$. En circuitos con $n_{\\text{spec}}$ espectadores, el error conjunto escala aproximadamente como $1 - \\exp(-n_{\\text{spec}} t_{\\text{lat}}/T_2)$, por lo que insertar secuencias de eco (`CPMG` o `XY4`) mediante bloques `delay` durante la ventana de lectura suprime el ruido de baja frecuencia $1/f$ y la diafonía estática $ZZ$.\n\n"
                            "**Principio de Medición Diferida frente a Ventaja Dinámica:** teóricamente, toda medición intermedia seguida de puertas condicionadas clásicamente puede diferirse moviendo las mediciones al final y sustituyendo los `if_test` por puertas cuánticas controladas (*CNOT/CZ*). Sin embargo, en procesadores con conectividad limitada como `heavy-hex`, acoplar dos qubits separados por distancia $d$ exige insertar $O(d)$ puertas `SWAP` (cada una compuesta por $3$ puertas de 2 qubits de error $\\epsilon_{\\text{2q}}$). El enlace clásico FPGA cruza el chip completo a velocidad electrónica sin tocar los qubits intermedios, superando a la versión unitaria diferida siempre que $t_{\\text{lat}}/T_2 \\ll 3 d \\epsilon_{\\text{2q}}$."
                        ),
                        en=(
                            "During the first decade of experimental QPUs, processors ran exclusively **static circuits**: every unitary gate ran sequentially and readout occurred solely once at the very end. Modern hardware executes **dynamic circuits**, running a real-time classical control loop mid-circuit while spectator qubits preserve coherent superposition.\n\n"
                            "Qiskit 2.x and OpenQASM 3 expose three native dynamic building blocks:\n"
                            "* **Mid-circuit readout and active reset (`qc.measure` / `qc.reset`)**: enables measuring an ancilla halfway through execution and reusing the same physical wire across QEC syndrome cycles or Iterative Phase Estimation (IPE). In circuit QED, dispersive readout couples the transmon to a microwave resonator whose cavity requires several inverse-linewidth times $\\kappa^{-1}$ for photon ring-up and ring-down. Fast active reset discriminates the IQ signal and conditionally triggers an `X` pulse in under a microsecond instead of waiting passively for $5 T_1$ thermal decay.\n"
                            "* **Real-time conditional branching (`with qc.if_test((cbit, 1)) as else_:`)**: low-latency control FPGAs perform I/Q demodulation, classify `0` vs. `1`, broadcast the classical syndrome over chassis-level distribution links, and dispatch feed-forward Pauli corrections before spectator qubits decohere, enabling real-time quantum teleportation, adaptive measurement-based cluster fusion (MBQC), and **Repeat-Until-Success (RUS)** synthesis.\n"
                            "* **Dynamic loops and multi-way branching (`with qc.while_loop((creg, 0)):`, `qc.switch`)**: repeat a probabilistic gadget until an ancilla flags success, often achieving substantially lower expected $T$-gate count than deterministic Solovay-Kitaev approximations.\n\n"
                            "**Physical latency budget ($t_{\\text{fpga}} / T_2$) & Dynamical Decoupling:** classical feed-forward incurs an idle wait window $t_{\\text{lat}}$ (typically $400\\text{ ns}$ to $1.5\\,\\mu\\text{s}$ on superconducting electronics covering resonator photon depletion, analog-to-digital integration, I/Q state discrimination, and classical FPGA distribution across the control rack). During $t_{\\text{lat}}$, every idling spectator qubit suffers longitudinal $T_1$ energy relaxation and transverse $T_2$ dephasing, keeping remaining coherence approximately $\\exp(-t_{\\text{lat}}/T_2)$ and incurring single-qubit idle error $P_{\\text{idle}} \\approx 1 - e^{-t_{\\text{lat}}/T_2}$. Across $n_{\\text{spec}}$ coherent spectator qubits, joint idle infidelity grows approximately as $1 - \\exp(-n_{\\text{spec}} t_{\\text{lat}} / T_2)$, making active dynamical decoupling (`CPMG` or `XY4` echo pulse sequences scheduled inside explicit `delay` blocks) essential to refocus low-frequency flux noise and suppress residual always-on $ZZ$ crosstalk.\n\n"
                            "**Deferred Measurement Principle vs. Dynamic Hardware Advantage:** while any mid-circuit classical control can theoretically be deferred to coherent CNOT/CZ gates with terminal measurements at the end of the circuit, connecting two distant qubits separated by graph distance $d$ on a sparse `heavy-hex` lattice requires inserting $O(d)$ `SWAP` gates ($3 d$ noisy two-qubit entangling gates, each carrying error rate $\\epsilon_{\\text{2q}}$). Real-time FPGA feed-forward replaces that deep `SWAP` routing chain with high-speed classical electronic routing across the chip without touching intermediate qubits, winning in total circuit fidelity whenever $t_{\\text{lat}}/T_2 \\ll 3 d \\epsilon_{\\text{2q}}$."
                        ),
                    ),
                    equations=[
                        r"\text{Deferred Measurement: } \mathcal{M}_0 \to \text{if } c_0=1: U_1 \quad \Longleftrightarrow \quad \text{Ctrl-}U_{0\to 1} \to \mathcal{M}_0",
                        r"P_{\text{idle\_err}}(t_{\text{fpga}}) \approx 1 - \exp\!\left(-\frac{t_{\text{fpga}}}{T_2}\right)",
                    ],
                    callout=BiText(
                        es="Matiz clave entre correlación clásica y entrelazamiento: el circuito `H(0); measure(0,0); if_test((0,1)): x(1)` reproduce las probabilidades 50% `00` / 50% `11` idénticas en base Z a un par de Bell, pero NO contiene entrelazamiento porque la medición destruyó la coherencia antes del feedback.",
                        en="Critical distinction between classical correlation and entanglement: `H(0); measure(0,0); if_test((0,1)): x(1)` produces 50% `00` / 50% `11` in the Z basis just like a Bell pair, yet holds ZERO entanglement because mid-circuit measurement collapsed coherence prior to feed-forward.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-dyn-corr-vs-bell",
                        prompt=BiText(
                            es="Comparas (A) un par de Bell `h(0); cx(0,1)` frente a (B) el circuito dinámico `h(0); measure(0,0); if_test((0,1)): x(1)`. ¿Cómo los distingues experimentalmente?",
                            en="You compare (A) Bell pair `h(0); cx(0,1)` against (B) dynamic `h(0); measure(0,0); if_test((0,1)): x(1)`. How do you distinguish them experimentally?",
                        ),
                        options=[
                            BiText(es="En base Z directa (A) entrega 50% `00` y 50% `11`, mientras (B) entrega 100% `00` únicamente", en="In direct Z readout (A) yields 50% `00` and 50% `11`, whereas (B) yields strictly 100% `00`"),
                            BiText(es="Aplicando Hadamard H en ambos qubits antes de medir: (A) da solo `00`/`11`, mientras (B) da 25% uniforme", en="By applying Hadamard H to both qubits before readout: (A) gives only `00`/`11`, whereas (B) gives uniform 25%"),
                            BiText(es="Ambos circuitos preparan exactamente la misma matriz densidad de 2 qubits sin forma física de distinguirlos", en="Both circuits prepare the exact same 2-qubit density matrix with no physical measurement able to separate them"),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="En base Z ambos coinciden (50/50 en `00` y `11`), pero `(A)` es puro entrelazado `(H⊗H)|Φ+⟩ = |Φ+⟩` dando solo `00`/`11` en base X, mientras `(B)` es la mezcla clásica `( |00⟩⟨00| + |11⟩⟨11| )/2` cuya rotación X reparte 25% por bitstring.",
                            en="Both give 50/50 `00`/`11` in Z, yet `(A)` is coherent `(H⊗H)|Φ+⟩ = |Φ+⟩` returning only `00`/`11` in X, while `(B)` is a classical mixture yielding 25% across all four pairs in X.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Motores de Simulación en Qiskit Aer, NoiseModel T1/T2 y Mitigación de Lectura",
                        en="2. Qiskit Aer Simulation Methods, T1/T2 NoiseModels & Readout Mitigation",
                    ),
                    body=BiText(
                        es=(
                            "Antes de reservar hardware cuántico costoso, Qiskit Aer permite simular con fidelidad física seleccionando entre cuatro motores especializados según la estructura algebraica y el entrelazamiento de tu circuito:\n"
                            "* `method='statevector'`: almacena $2^n$ amplitudes complejas (`16 * 2^n` bytes en doble precisión `complex128`, u `8 * 2^n` con `precision='single'`). A 30 qubits consume $16\\text{ GiB}$ de RAM; a 34 qubits supera $256\\text{ GiB}$. En circuitos sin ruido ni colapsos intermedios evalúa una sola pasada y muestrea bitstrings de $|\\psi|^2$; con ruido o `if_test`, ejecuta **trayectorias cuánticas de Monte Carlo** shot a shot.\n"
                            "* `method='density_matrix'`: propaga explícitamente el operador densidad $\\rho$ de $2^n \\times 2^n$ (`16 * 4^n` bytes) mediante mapas completamente positivos y preservadores de traza (CPTP) en representación de operadores de Kraus $\\mathcal{E}(\\rho) = \\sum_k K_k \\rho K_k^\\dagger$. Escala únicamente hasta ~14-16 qubits ($16 \\cdot 4^{14} \\approx 4\\text{ GiB}$), pero entrega probabilidades exactas libres de varianza estocástica de trayectorias.\n"
                            "* `method='stabilizer'`: implementa el **Teorema de Gottesman-Knill** representando el estado mediante un *tableau* simpléctico binario de tamaño $2n \\times (2n+1)$ sobre $\\mathbb{F}_2$ para circuitos compuestos por puertas Clifford (`H, S, X, Y, Z, CX, CZ`) y mediciones/resets en base Z. Cada puerta actualiza el tableau en $O(n)$ y cada medición proyectiva toma $O(n^2)$ operaciones de bits, simulando 1.000+ qubits de códigos Surface QEC en milisegundos.\n"
                            "* `method='matrix_product_state'` (MPS): factoriza $|\\psi\\rangle$ en una cadena de $n$ tensores locales unidos por índices virtuales de dimensión de enlace $\\chi$ (*bond dimension*) mediante descomposiciones SVD truncadas. La memoria escala como $O(n d \\chi^2)$ y las puertas de 2 qubits como $O(\\chi^3)$ ($d=2$), permitiendo simular 100+ qubits cuando el entrelazamiento obedece la ley de área 1D, aunque $\\chi$ crece exponencialmente ($\\chi \\sim 2^{n/2}$) en circuitos aleatorios profundos con entrelazamiento de ley de volumen.\n\n"
                            "**Física de `NoiseModel` (Kraus, Relajación Térmica $T_1/T_2$ y Despolarización):** un `NoiseModel` realista combina canales de Kraus de despolarización $p$-paramétrica con `thermal_relaxation_error(t1, t2, time, excited_state_population=p1_eq)`. La relajación de amplitud decae la población excitada con probabilidad $\\gamma = 1 - e^{-t/T_1}$, mientras el desfasamiento puro $T_\\phi$ atenúa las coherencias fuera de la diagonal según $\\lambda = e^{-t/T_\\phi}$, ligados por la identidad fundamental $\\frac{1}{T_2} = \\frac{1}{2T_1} + \\frac{1}{T_\\phi}$. Como $T_\\phi \\ge 0$, la física cuántica impone la restricción estricta $T_2 \\le 2 T_1$. En simuladores reales también se modela la población térmica residual $p_1^{\\text{eq}} > 0$ debida a la temperatura finita del criostato.\n\n"
                            "**Mitigación de Lectura Escalable (Inversión $M^{-1}$, M3 y TREX) y Condicionamiento:** un detector imperfecto sufre tasas de error asimétricas $e_{0\\to 1} = P(\\text{medir } 1 \\mid 0)$ y $e_{1\\to 0} = P(\\text{medir } 0 \\mid 1)$ (habitualmente mayor por relajación $|1\\rangle \\to |0\\rangle$ durante la integración del pulso). Para 1 qubit, la matriz de confusión $M$ tiene determinante (visibilidad) $V = 1 - e_{01} - e_{10}$; invertir $M^{-1}$ elimina el sesgo sistemático pero infla la varianza estadística por un factor $V^{-2}$ y escala el número de condición $\\kappa(M) \\approx (1 - e_{01} - e_{10})^{-1}$. En $n$ qubits, la matriz completa $M^{\\otimes n}$ tiene tamaño $2^n \\times 2^n$ cuyo número de condición crece exponencialmente como $\\kappa^n$ y cuya calibración total es intratable. Para escalar, **M3 (*Matrix-Free Measurement Mitigation*)** restringe el sistema lineal únicamente al subespacio disperso de los $K_{\\text{obs}}$ bitstrings observados (donde $K_{\\text{obs}} \\le \\text{shots} \\ll 2^n$) y resuelve $M_{\\text{sub}} \\vec{p}_{\\text{mit}} = \\vec{p}_{\\text{meas}}$ mediante métodos iterativos libres de matriz (*GMRES*/*BiCGSTAB*) seguidos de proyección al simplex. Por su parte, **TREX** (*Twirled Readout Error Extinction*) aplica aleatorización de bits $X$ antes de medir para diagonalizar el canal de lectura en la base de Walsh-Hadamard, logrando mitigación multiplicativa exacta $\\langle Z^{\\otimes w} \\rangle_{\\text{mit}} = \\langle Z^{\\otimes w} \\rangle_{\\text{meas}} / \\prod_{i \\in w} (1 - e_{01}^{(i)} - e_{10}^{(i)})$ sin construir jamás matrices exponenciales."
                        ),
                        en=(
                            "Before booking expensive QPU hardware, Qiskit Aer profiles circuits across four specialized simulation engines tailored to circuit algebra and entanglement structure:\n"
                            "* `method='statevector'`: stores $2^n$ complex amplitudes (`16 * 2^n` bytes in `complex128`, or `8 * 2^n` with `precision='single'`), consuming $16\\text{ GiB}$ RAM at 30 qubits and overflowing workstation RAM past ~34 qubits. For unitary static circuits it evaluates one pass and samples bitstrings from $|\\psi|^2$; under noise or mid-circuit `if_test`, it executes shot-by-shot **Monte Carlo quantum trajectories**.\n"
                            "* `method='density_matrix'`: propagates the full $2^n \\times 2^n$ density operator $\\rho$ (`16 * 4^n` bytes) through Completely Positive Trace-Preserving (CPTP) Kraus maps $\\mathcal{E}(\\rho) = \\sum_k K_k \\rho K_k^\\dagger$. It scales cleanly up to ~14-16 qubits ($16 \\cdot 4^{14} \\approx 4\\text{ GiB}$), delivering exact expectation statistics free of trajectory Monte Carlo variance.\n"
                            "* `method='stabilizer'`: exploits the **Gottesman-Knill theorem** using a binary symplectic tableau of size $2n \\times (2n+1)$ over $\\mathbb{F}_2$ for pure Clifford circuits (`H, S, X, Y, Z, CX, CZ`) plus Z-basis measurements/resets. Each gate updates the tableau in $O(n)$ and each projective readout takes $O(n^2)$ bit operations, simulating 1,000+ QEC qubits in milliseconds.\n"
                            "* `method='matrix_product_state'` (MPS): factorizes $|\\psi\\rangle$ into a 1D tensor train of bond dimension $\\chi$ via truncated SVD decompositions, scaling as $O(n d \\chi^2)$ memory and $O(\\chi^3)$ two-qubit contraction cost. It simulates 100+ qubits cleanly whenever entanglement obeys a 1D area law, whereas volume-law scrambling drives exponential $\\chi \\sim 2^{n/2}$ blow-up.\n\n"
                            "**`NoiseModel` Physics (Kraus Channels, $T_1/T_2$ Thermal Relaxation & Depolarization):** realistic Aer noise models combine single- and two-qubit depolarizing Kraus channels with `thermal_relaxation_error(t1, t2, time, excited_state_population=p1_eq)` parameterized by calibrated gate durations. Amplitude damping relaxes $|1\\rangle \\to |0\\rangle$ with probability $\\gamma = 1 - e^{-t/T_1}$, while pure dephasing $T_\\phi$ suppresses off-diagonal density-matrix coherence via $\\lambda = e^{-t/T_\\phi}$, linked by the fundamental relaxation identity $\\frac{1}{T_2} = \\frac{1}{2T_1} + \\frac{1}{T_\\phi}$. Positivity of the dephasing rate ($T_\\phi \\ge 0$) enforces the strict physical bound $T_2 \\le 2T_1$, while finite dilution-fridge base temperature introduces a nonzero steady-state thermal population $p_1^{\\text{eq}} > 0$ that must be included for accurate readout and reset benchmarks.\n\n"
                            "**Scalable Readout Mitigation ($M^{-1}$ Conditioning, M3 & TREX):** physical superconducting detectors suffer asymmetric readout errors $e_{0\\to 1} = P(\\text{read } 1 \\mid 0)$ and $e_{1\\to 0} = P(\\text{read } 0 \\mid 1)$ (typically larger due to $|1\\rangle \\to |0\\rangle$ energy relaxation during resonator integration). On 1 qubit, the $2\\times 2$ confusion matrix $M$ has visibility determinant $V = \\det(M) = 1 - e_{01} - e_{10}$; inverting $M^{-1}$ removes systematic bias at the cost of $V^{-2}$ sampling variance inflation and matrix condition number $\\kappa(M) \\approx (1 - e_{01} - e_{10})^{-1}$. Across $n$ qubits, the full tensor confusion matrix $M^{\\otimes n}$ has dimension $2^n \\times 2^n$, suffering both intractable $2^n$ calibration overhead and exponential conditioning $\\kappa^n$. Scalable mitigation resolves this bottleneck in two complementary ways: **M3 (*Matrix-Free Measurement Mitigation*)** restricts linear inversion strictly to the sparse subspace of $K_{\\text{obs}} \\le \\text{shots} \\ll 2^n$ observed bitstrings using preconditioned Krylov iterative solvers (`GMRES`/`BiCGSTAB`) followed by simplex projection, while **TREX** (*Twirled Readout Error Extinction*) inserts random Pauli-$X$ bit-flips before measurement to diagonalize the readout confusion channel in the Walsh-Hadamard basis, yielding exact multiplicative mitigation $\\langle Z^{\\otimes w} \\rangle_{\\text{mit}} = \\langle Z^{\\otimes w} \\rangle_{\\text{meas}} / \\prod_{i \\in w} (1 - e_{01}^{(i)} - e_{10}^{(i)})$ without ever instantiating exponential calibration matrices."
                        ),
                    ),
                    equations=[
                        r"M = \begin{pmatrix} 1 - e_{0\to 1} & e_{1\to 0} \\ e_{0\to 1} & 1 - e_{1\to 0} \end{pmatrix}, \qquad \vec{p}_{\text{meas}} = M \vec{p}_{\text{true}}",
                        r"\text{RAM}_{\text{sv}}(n) = 16 \cdot 2^n\;\text{B}, \qquad \text{RAM}_{\text{dm}}(n) = 16 \cdot 4^n\;\text{B}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Matriz de Confusión de Lectura, Sesgo en ⟨Z⟩ e Inflación de Varianza",
                            en="Formal Derivation · Readout Confusion Matrix, Bias in ⟨Z⟩ & Variance Inflation",
                        ),
                        summary=BiText(
                            es="Cálculo exacto de cómo la asimetría (e01, e10) distorsiona ⟨Z⟩ y cuánto amplifica la varianza estadística al invertir M.",
                            en="Exact derivation of how asymmetric readout error (e01, e10) biases ⟨Z⟩ and inflates sampling variance under M^{-1} mitigation.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Relación lineal entre probabilidades medidas y reales", en="Step 1 · Linear relation between measured and true probabilities"),
                                explanation=BiText(
                                    es="Sea p_0 la probabilidad verdadera de |0⟩ (con p_1 = 1 − p_0). Tras pasar por el canal de lectura clásico M, obtenemos q_0 = (1 − e_{01})p_0 + e_{10}(1 − p_0) y q_1 = 1 − q_0.",
                                    en="Let p_0 be true probability of |0⟩ (with p_1 = 1 − p_0). Passing through confusion matrix M yields q_0 = (1 − e_{01})p_0 + e_{10}(1 − p_0) and q_1 = 1 − q_0.",
                                ),
                                equation=r"q_0 - q_1 = (1 - e_{01} - e_{10})(p_0 - p_1) + (e_{10} - e_{01})",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Sesgo y atenuación de ⟨Z⟩_meas", en="Step 2 · Bias and attenuation factor of ⟨Z⟩_meas"),
                                explanation=BiText(
                                    es="Como ⟨Z⟩_true = p_0 − p_1 y ⟨Z⟩_meas = q_0 − q_1, definimos la visibilidad de lectura V = det(M) = 1 − e_{01} − e_{10} y el desplazamiento δ = e_{10} − e_{01}. Despejando obtenemos el estimador insesgado exacto.",
                                    en="Since ⟨Z⟩_true = p_0 − p_1 and ⟨Z⟩_meas = q_0 − q_1, let visibility V = det(M) = 1 − e_{01} − e_{10} and bias offset δ = e_{10} − e_{01}. Solving yields the exact unbiased mitigated estimator.",
                                ),
                                equation=r"\langle Z \rangle_{\text{mit}} = \frac{\langle Z \rangle_{\text{meas}} - (e_{10} - e_{01})}{1 - e_{01} - e_{10}} = \frac{1}{V}\big(\langle Z \rangle_{\text{meas}} - \delta\big)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Conservación de sesgo nulo a costa de varianza 1/V²", en="Step 3 · Zero bias trade-off: variance inflation by 1/V²"),
                                explanation=BiText(
                                    es="Todo post-procesamiento lineal por 1/V multiplica la desviación estándar de shot noise por 1/V, es decir que la varianza crece como 1/V² y requiere V⁻² veces más shots para mantener la misma precisión estadística.",
                                    en="Rescaling any stochastic sample by 1/V multiplies shot-noise standard deviation by 1/V, inflating sampling variance by 1/V² (requiring V⁻² times more shots for equal precision).",
                                ),
                                equation=r"\operatorname{Var}(\langle \hat{Z} \rangle_{\text{mit}}) = \frac{\operatorname{Var}(\langle \hat{Z} \rangle_{\text{meas}})}{(1 - e_{01} - e_{10})^2}",
                            ),
                        ],
                        takeaway=BiText(
                            es="La mitigación de errores (como inversión M⁻¹ o TREX) elimina sesgo sistemático pero nunca es gratuita: amplifica el ruido estadístico en (1 − e01 − e10)⁻², motivo por el que en n qubits crece exponencialmente si no factorizamos tensorialmente o muestreamos TREX.",
                            en="Readout error mitigation removes systematic bias yet increases sampling variance by (1 − e01 − e10)⁻² (the fundamental bias-variance trade-off behind scalable TREX and M3 methods).",
                        ),
                    ),
                    code_example=(
                        "import numpy as np\n"
                        "from qiskit import QuantumCircuit, transpile\n"
                        "from qiskit_aer import AerSimulator\n"
                        "from qiskit_aer.noise import NoiseModel, ReadoutError\n\n"
                        "e01, e10 = 0.04, 0.12\n"
                        "ro = ReadoutError([[1.0 - e01, e01], [e10, 1.0 - e10]])\n"
                        "nm = NoiseModel()\n"
                        "nm.add_all_qubit_readout_error(ro)\n\n"
                        "qc = QuantumCircuit(1, 1)\n"
                        "qc.x(0)\n"
                        "qc.measure(0, 0)\n"
                        "sim = AerSimulator(noise_model=nm)\n"
                        "counts = sim.run(transpile(qc, sim), shots=4000, seed_simulator=42).result().get_counts()\n"
                        "z_meas = (counts.get('0', 0) - counts.get('1', 0)) / 4000.0\n"
                        "z_mit = (z_meas - (e10 - e01)) / (1.0 - e01 - e10)\n"
                        "print(f'Raw noisy <Z> on |1> = {z_meas:+.4f} | Mitigated <Z> = {z_mit:+.4f} (ideal -1.0)')\n"
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Resuelto: Circuito Dinámico + Aer NoiseModel + Inversión M⁻¹ en NumPy",
                        en="3. Worked Example: Dynamic Circuit + Aer NoiseModel + NumPy M⁻¹ Mitigation",
                    ),
                    body=BiText(
                        es=(
                            "Combinemos los dos pilares de esta lección en un experimento completo reproducible dentro de Qiskit Aer:\n"
                            "1. Construimos un circuito dinámico de 2 qubits donde `q0` entra en superposición desequilibrada con `Ry(pi/3)` ($P(0)=\\cos^2(\\pi/6)=0.75$, $P(1)=0.25$), medimos `q0` a mitad del circuito en el bit `c0` y usamos `with qc.if_test((0, 1)): qc.x(1)` para sincronizar clásicamente `q1`. A diferencia de una puerta `CNOT` coherente, la medición intermedia proyecta el estado y produce la mezcla clásica separable $\\rho_{\\text{dyn}} = 0.75 |00\\rangle\\langle 00| + 0.25 |11\\rangle\\langle 11|$ con coherencias fuera de la diagonal exactamente nulas ($\\rho_{00,11} = 0$), algo verificable midiendo posteriormente en base $X$.\n"
                            "2. Simulamos dos escenarios sobre `AerSimulator`: (a) caso ideal (`shots=4096`) comprobando que únicamente emergen `'00'` (~75%) y `'11'` (~25%), verificando que $\\langle Z_1 \\rangle_{\\text{ideal}} = 0.75 - 0.25 = +0.50$; y (b) caso ruidoso con `NoiseModel` combinando `thermal_relaxation_error` y error asimétrico de lectura `e01=0.03, e10=0.09` sobre una sonda de población `P(0)=0.25, P(1)=0.75` ($\\langle Z \\rangle_{\\text{ideal}} = -0.50$), donde la relajación $|1\\rangle \\to |0\\rangle$ introduce un sesgo positivo fuerte en $\\langle Z \\rangle_{\\text{meas}}$.\n"
                            "3. Por último, medimos las cuentas brutas y aplicamos exactamente la matriz inversa $M^{-1}$ en NumPy (`np.linalg.inv(M) @ p_meas`). La visibilidad es $V = \\det(M) = 1 - 0.03 - 0.09 = 0.88$, lo que implica una inflación de varianza de $V^{-2} \\approx 1.29\\times$ y error estándar mitigado $\\sigma_{\\text{mit}} = \\frac{1}{V}\\sqrt{(1 - \\langle Z \\rangle_{\\text{meas}}^2)/N}$, recuperando las probabilidades corregidas y el valor esperado teórico dentro de los límites estadísticos esperados."
                        ),
                        en=(
                            "Let us unite both pillars of this chapter into a complete end-to-end Qiskit Aer simulation experiment:\n"
                            "1. Build a 2-qubit dynamic circuit where `q0` undergoes `Ry(pi/3)` ($P(0)=\\cos^2(\\pi/6)=0.75$, $P(1)=0.25$), undergoes mid-circuit readout into classical bit `0`, and drives conditional feed-forward `with qc.if_test((0, 1)): qc.x(1)` onto `q1`. Unlike a coherent `CNOT` gate, mid-circuit projective measurement collapses off-diagonal coherence terms ($\\rho_{00,11} = 0$), yielding the separable classical mixture $\\rho_{\\text{dyn}} = 0.75 |00\\rangle\\langle 00| + 0.25 |11\\rangle\\langle 11|$, a physical signature directly verifiable by rotating both qubits into the $X$ basis prior to terminal readout.\n"
                            "2. Simulate two complementary regimes in `AerSimulator`: (a) noiseless reference (`shots=4096`), confirming only `'00'` (~75%) and `'11'` (~25%) appear with zero `'01'`/`'10'` leakage so $\\langle Z_1 \\rangle_{\\text{ideal}} = +0.50$; and (b) noisy execution pairing `ReadoutError` (`e01=0.03, e10=0.09`) with gate and thermal relaxation noise on a calibration probe state `P(0)=0.25, P(1)=0.75` ($\\langle Z \\rangle_{\\text{ideal}} = -0.50$), where dominant $|1\\rangle \\to |0\\rangle$ decay systematically pulls raw $\\langle Z \\rangle_{\\text{meas}}$ upward toward zero.\n"
                            "3. Finally, invert the calibrated confusion matrix $M$ via `np.linalg.inv(M) @ p_meas` in NumPy. With visibility $V = \\det(M) = 1 - 0.03 - 0.09 = 0.88$, finite-shot sampling variance inflates by $V^{-2} \\approx 1.29\\times$ and the mitigated standard error obeys $\\sigma_{\\text{mit}} = \\frac{1}{V}\\sqrt{(1 - \\langle Z \\rangle_{\\text{meas}}^2)/N}$, stripping away systematic readout bias and recovering the theoretical expectation value within statistical uncertainty."
                        ),
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Feed-Forward if_test bajo Ruido de Lectura Asimétrico y Mitigación M⁻¹",
                            en="Worked Example · Dynamic if_test Under Asymmetric Readout Noise & M⁻¹ Mitigation",
                        ),
                        problem=BiText(
                            es="Ejecuta un circuito dinámico `Ry(pi/3) -> measure(0,0) -> if_test((0,1)): x(1)` en `AerSimulator` con error de lectura asimétrico `e01=0.03, e10=0.09` sobre un solo qubit de comprobación y verifica que `np.linalg.inv(M) @ p_meas` reduce el error respecto a `P_true = [0.75, 0.25]`.",
                            en="Run a dynamic `Ry(pi/3) -> measure(0,0) -> if_test((0,1)): x(1)` circuit on `AerSimulator` and calibrate asymmetric `ReadoutError` (`e01=0.03, e10=0.09`), verifying `np.linalg.inv(M) @ p_meas` brings measured frequencies back toward `P_true = [0.75, 0.25]`.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Circuito dinámico ideal y correlación 75/25", en="Step 1 · Ideal dynamic circuit & 75/25 correlation"),
                                explanation=BiText(
                                    es="Ejecutamos el circuito con if_test en AerSimulator sin ruido y comprobamos que no aparecen ni '01' ni '10'.",
                                    en="Run the if_test circuit on noiseless AerSimulator and verify strictly zero '01' or '10' leakage.",
                                ),
                                equation=r"P(00) = \cos^2(\pi/6) = 0.75, \qquad P(11) = \sin^2(\pi/6) = 0.25",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Contaminación con ReadoutError asimétrico", en="Step 2 · Asymmetric ReadoutError noise simulation"),
                                explanation=BiText(
                                    es="Aplicamos ReadoutError([[0.97, 0.03], [0.09, 0.91]]) a un circuito calibrado que prepara el mismo estado marginal [0.75, 0.25], observando cómo el sesgo e10 infla falsamente '0'.",
                                    en="Apply ReadoutError([[0.97, 0.03], [0.09, 0.91]]) to a test state matching [0.75, 0.25], observing how asymmetric e10=0.09 biases raw counts toward '0'.",
                                ),
                                equation=r"q_0 = 0.97(0.75) + 0.09(0.25) = 0.750,\; \text{y en } |1\rangle \text{ puro } q_1 = 0.91 \text{ (sesgo } +0.09\text{)}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Inversión matricial M⁻¹ en NumPy", en="Step 3 · Classical M⁻¹ inversion in NumPy"),
                                explanation=BiText(
                                    es="Invertimos M = [[1 - e01, e10], [e01, 1 - e10]] sobre el vector de cuentas normalizado para un estado con P_true = [0.25, 0.75] (donde el sesgo asimétrico es máximo) y recuperamos ⟨Z⟩_mit ≈ −0.50.",
                                    en="Invert M = [[1 - e01, e10], [e01, 1 - e10]] on a state with P_true = [0.25, 0.75] (where asymmetric e10 bias strongly skews ⟨Z⟩) and recover ⟨Z⟩_mit ≈ −0.50.",
                                ),
                                equation=r"\vec{p}_{\text{mit}} = M^{-1}\vec{p}_{\text{meas}}, \qquad \langle Z \rangle_{\text{mit}} = p_{\text{mit}, 0} - p_{\text{mit}, 1} \approx -0.50",
                            ),
                        ],
                        result=BiText(
                            es="La mitigación por matriz de confusión corrige exactamente el sesgo sistemático asimétrico de lectura en post-procesamiento, dejando intacto únicamente el error estadístico escalado por 1/V.",
                            en="Confusion-matrix mitigation cleanly removes systematic asymmetric readout bias in post-processing, leaving only 1/V-scaled sampling variance.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit, transpile\n"
                            "from qiskit_aer import AerSimulator\n"
                            "from qiskit_aer.noise import NoiseModel, ReadoutError\n\n"
                            "dyn = QuantumCircuit(2, 2)\n"
                            "dyn.ry(math.pi / 3.0, 0)\n"
                            "dyn.measure(0, 0)\n"
                            "with dyn.if_test((0, 1)):\n"
                            "    dyn.x(1)\n"
                            "dyn.measure(1, 1)\n"
                            "ideal_sim = AerSimulator()\n"
                            "dyn_counts = ideal_sim.run(transpile(dyn, ideal_sim), shots=2000, seed_simulator=7).result().get_counts()\n"
                            "print('Dynamic correlated counts (expect only 00 & 11):', dyn_counts)\n\n"
                            "e01, e10 = 0.03, 0.09\n"
                            "M = np.array([[1.0 - e01, e10], [e01, 1.0 - e10]], dtype=float)\n"
                            "nm = NoiseModel()\n"
                            "nm.add_all_qubit_readout_error(ReadoutError([[1.0 - e01, e01], [e10, 1.0 - e10]]))\n"
                            "probe = QuantumCircuit(1, 1)\n"
                            "probe.ry(2.0 * math.pi / 3.0, 0)  # P(0)=0.25, P(1)=0.75, ideal <Z>=-0.50\n"
                            "probe.measure(0, 0)\n"
                            "noisy_sim = AerSimulator(noise_model=nm)\n"
                            "rc = noisy_sim.run(transpile(probe, noisy_sim), shots=8000, seed_simulator=11).result().get_counts()\n"
                            "p_meas = np.array([rc.get('0', 0), rc.get('1', 0)], dtype=float) / 8000.0\n"
                            "p_mit = np.linalg.inv(M) @ p_meas\n"
                            "z_raw = float(p_meas[0] - p_meas[1])\n"
                            "z_mit = float(p_mit[0] - p_mit[1])\n"
                            "print(f'Ideal <Z>=-0.5000 | Noisy <Z>={z_raw:+.4f} | Mitigated <Z>={z_mit:+.4f}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Errores Frecuentes en Circuitos Dinámicos y Simulación Aer",
                        en="4. Common Pitfalls in Dynamic Circuits & Aer Simulation",
                    ),
                    body=BiText(
                        es=(
                            "Al llevar circuitos dinámicos y simulaciones ruidosas a producción, vigila estos cinco modos de fallo críticos:\n"
                            "* **Desajuste de unidades y límite físico en `thermal_relaxation_error(t1, t2, time)`**: si mezclas microsegundos (`80`) con nanosegundos (`500`), Qiskit Aer asume unidades homogéneas y produce tasas de decaimiento erróneas en tres órdenes de magnitud, o lanza excepción de validación si pasas un valor no físico $T_2 > 2 T_1$.\n"
                            "* **Intentar correr circuitos no-Clifford en `method='stabilizer'`**: `AerSimulator(method='stabilizer')` rechaza puertas `T`, `Ry(0.3)` o rotaciones continuas; únicamente el fragmento Clifford puro disfruta escalado polinomial $O(n^2)$ (para circuitos Clifford+T con pocos `T` existe `extended_stabilizer`).\n"
                            "* **Truncamiento silencioso de dimensión de enlace en `matrix_product_state`**: fijar un límite demasiado bajo en `matrix_product_state_max_bond_dimension` recorta valores singulares significativos durante circuitos de entrelazamiento bidimensional, produciendo una pérdida silenciosa de fidelidad.\n"
                            "* **Post-procesar `p_mit = inv(M) @ p_meas` sin proyección al simplex**: por fluctuación binomial finita, componentes cercanas a 0 pueden volverse ligeramente negativas tras aplicar $M^{-1}$; en estimación de distribuciones debes proyectar el vector al simplex probabilístico $\\Delta^{2^n-1}$ ($p_i \\ge 0, \\sum p_i = 1$) como hacen M3 y los métodos de verosimilitud restringida.\n"
                            "* **Mezclar sintaxis `.c_if(...)` heredada con `if_test` o ignorar el soporte del `Target`**: Qiskit 2.x eliminó `.c_if(...)`; emplea siempre gestores de contexto (`with qc.if_test((creg, val)):`) y verifica que el `Target` del backend soporte instrucciones de flujo de control antes de transpilar."
                        ),
                        en=(
                            "Watch out for five subtle failure modes when engineering dynamic circuits and noisy Aer benchmarks:\n"
                            "* **Unit mismatch and physical bounds in `thermal_relaxation_error(t1, t2, time)`**: mixing microseconds and nanoseconds silently distorts decay rates by three orders of magnitude, and passing unphysical $T_2 > 2 T_1$ triggers CPTP validation errors.\n"
                            "* **Running non-Clifford gates in `method='stabilizer'`**: gates such as `T` or arbitrary `Ry(theta)` exceed the Gottesman-Knill Clifford fragment and fail on the stabilizer backend (for Clifford circuits with sparse `T` gates, use `extended_stabilizer` instead).\n"
                            "* **Silent bond-dimension truncation in `matrix_product_state`**: setting `matrix_product_state_max_bond_dimension` too low under 2D or volume-law entanglement discards large Schmidt singular values, silently degrading state fidelity without raising an exception.\n"
                            "* **Unclipped `inv(M) @ p_meas` quasi-probabilities on finite shots**: shot noise frequently drives near-zero entries slightly negative after $M^{-1}$, requiring Euclidean simplex projection onto $\\Delta^{2^n-1}$ ($p_i \\ge 0, \\sum p_i = 1$) as implemented in M3 whenever valid probability distributions are required.\n"
                            "* **Mixing legacy `.c_if(...)` inside `if_test` migrations or skipping `Target` checks**: Qiskit 2.x removed `.c_if(...)`; use context managers (`with qc.if_test((creg, val)):`) consistently and confirm backend `Target` control-flow support prior to compilation, verifying with `qasm3.dumps` that every conditional block lowers into valid OpenQASM 3 statements."
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-dyn-aer-method",
                        prompt=BiText(
                            es="Necesitas simular un circuito QEC del Código de Superficie de 250 qubits compuesto únicamente por compuertas `H`, `CX`, `measure` y `if_test` con `x`/`z`. ¿Qué método de Qiskit Aer logra simularlo en milisegundos?",
                            en="You need to simulate a 250-qubit Surface Code QEC circuit built strictly from `H`, `CX`, `measure`, and classical conditional `x`/`z` feedback. Which Qiskit Aer method simulates it in milliseconds?",
                        ),
                        options=[
                            BiText(es="method='statevector', asignando un vector denso de 2^250 amplitudes complejas en memoria distribuida", en="method='statevector', allocating a dense 2^250 complex statevector across distributed GPU memory"),
                            BiText(es="method='density_matrix', porque las mediciones intermedias siempre exigen una matriz completa", en="method='density_matrix', because mid-circuit measurements always require the full matrix"),
                            BiText(es="method='stabilizer', porque todas las compuertas y mediciones pertenecen al grupo de Clifford (Gottesman-Knill)", en="method='stabilizer', because all operations remain inside the Clifford stabilizer fragment (Gottesman-Knill)"),
                            BiText(es="Ninguno en computadora clásica: cualquier circuito dinámico por encima de 50 qubits es imposible de simular", en="None on classical hardware: any dynamic circuit above 50 qubits is fundamentally impossible to simulate"),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="Por el teorema de Gottesman-Knill, el subconjunto Clifford + mediciones Z + feed-forward Pauli se simula en tiempo polinomial O(n²) mediante `method='stabilizer'` (y aún más rápido en Stim).",
                            en="By Gottesman-Knill, Clifford gates + Z measurements + Pauli feed-forward simulate in polynomial time O(n²) with `method='stabilizer'` (or Stim).",
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="sandbox",
                preset_id="dynamic_if_test",
                title=BiText(
                    es="Ejecutar Circuito Dinámico if_test en Sandbox",
                    en="Run Dynamic if_test Circuit in Sandbox",
                ),
                instructions=BiText(
                    es="Ejecuta el template `dynamic_if_test` en el Sandbox y comprueba empíricamente cómo las cuentas se concentran estrictamente en `00` y `11` gracias al control clásico condicional en tiempo real.",
                    en="Run the `dynamic_if_test` template in the Sandbox and verify empirically that measurement counts land strictly on `00` and `11` via real-time classical feed-forward.",
                ),
                missions=[
                    LabMission(
                        id="mission-dynamic-iftest",
                        title=BiText(
                            es="Misión Empírica · Verifica Feed-Forward if_test en Sandbox",
                            en="Empirical Mission · Verify if_test Feed-Forward in Sandbox",
                        ),
                        poe_predict_prompt=BiText(
                            es="En `dynamic_if_test`, q0 pasa por H y se mide en bit 0; luego `with qc.if_test((0, 1)): qc.x(1)` y se mide q1 en bit 1. ¿Qué bitstrings aparecerán?",
                            en="In `dynamic_if_test`, q0 passes through H and measures into bit 0; then `with qc.if_test((0, 1)): qc.x(1)` runs before measuring q1 into bit 1. Which bitstrings will appear?",
                        ),
                        poe_predict_options=[
                            BiText(es="Distribución pareja de 25% sobre los cuatro pares '00', '01', '10' y '11'", en="Even 25% spread across all four pairs '00', '01', '10', and '11'"),
                            BiText(es="Solo '00' y '11' (~50%/50%) porque q1 copia clásicamente el resultado de q0", en="Only '00' and '11' (~50%/50%) since q1 classically mirrors q0's readout"),
                            BiText(es="Solo '01' y '10' (~50%/50%) por invertir simétricamente el segundo registro clásico", en="Only '01' and '10' (~50%/50%) by symmetrically flipping the second classical register"),
                            BiText(es="Únicamente '00' al 100% porque medir a mitad de circuito reinicia ambos qubits a cero", en="Strictly 100% '00' because mid-circuit measurement automatically resets both wires"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Ejecuta `dynamic_if_test` en el Sandbox y verifica en stdout la línea `Dynamic conditional counts` mostrando únicamente `00` y `11` (~50/50).",
                            en="Run `dynamic_if_test` in the Sandbox and verify stdout prints `Dynamic conditional counts` with strictly `00` and `11` (~50/50).",
                        ),
                        verify_kind="sandbox_run",
                        verify_params={"stdout_contains": "Dynamic conditional counts", "min_qubits": 2},
                        explain_prompt=BiText(
                            es="Explica la diferencia física entre la correlación clásica producida aquí y un verdadero par de Bell |Φ+⟩ al medir en la base X.",
                            en="Explain the physical difference between the classical correlation prepared here and a true Bell state |Φ+⟩ when measured in the X basis.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-dynamic-qiskit",
                    prompt=BiText(
                        es="¿Cuál es la sintaxis oficial en Qiskit 2.x para aplicar `qc.x(1)` solo si el bit clásico `c` midió 1 a mitad de circuito?",
                        en="What is the official Qiskit 2.x syntax to apply `qc.x(1)` conditionally when classical bit `c` measured 1 mid-circuit?",
                    ),
                    options=[
                        BiText(es="Encadenando el modificador clásico qc.x(1).c_if(c, 1) directamente sobre la compuerta", en="Chaining the classical modifier qc.x(1).c_if(c, 1) directly on the gate call"),
                        BiText(es="Usando un bloque if ordinario de Python sobre el entero que retorna qc.measure(0, c)", en="Using a plain Python if branch over the integer returned by qc.measure(0, c)"),
                        BiText(es="Llamando a qc.cond_x(0, 1) dentro de la etapa de enrutamiento del PassManager ISA", en="Invoking qc.cond_x(0, 1) inside the ISA PassManager routing stage"),
                        BiText(es="Con gestor de contexto dinámico: with qc.if_test((c, 1)): qc.x(1)", en="Using a dynamic control-flow context: with qc.if_test((c, 1)): qc.x(1)"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="`.c_if(...)` fue eliminado en Qiskit 2.0 y sustituido por el gestor de contexto `with qc.if_test((c, 1)):` compatible con OpenQASM 3.",
                        en="`.c_if(...)` was removed in Qiskit 2.0 and replaced by `with qc.if_test((c, 1)):`, matching OpenQASM 3.",
                    ),
                ),
                QuizQuestion(
                    id="q2-dynamic-why",
                    prompt=BiText(
                        es="¿Por qué los circuitos dinámicos son indispensables para implementar Corrección de Errores Cuánticos (QEC) real?",
                        en="Why are dynamic circuits indispensable for practical Quantum Error Correction (QEC)?",
                    ),
                    options=[
                        BiText(es="Porque eliminan por completo la fase de transpilación, el enrutamiento SABRE y la calibración de pulsos en hardware", en="Because they completely eliminate hardware transpilation, SABRE routing, and microwave pulse calibration"),
                        BiText(es="Porque permiten medir síndromes intermedios, resetear ancillas y corregir en tiempo real", en="Because they enable mid-circuit syndrome readout, ancilla reset, and real-time feed-forward"),
                        BiText(es="Porque reducen físicamente T1 a cero nanosegundos en todo criostato de dilución", en="Because they physically drive T1 energy decay down to zero nanoseconds in cryostats"),
                        BiText(es="Porque protegen el estado lógico ejecutando únicamente unitarias estáticas sin medir ancillas", en="Because they stabilize logical qubits using strictly unitary gates without ever measuring ancillas"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="QEC mide estabilizadores repetidamente en ancillas sin colapsar los qubits lógicos, las resetea activamente y retroalimenta correcciones.",
                        en="QEC repeatedly measures stabilizer syndromes on ancillas without collapsing data qubits, actively resets ancillas, and feeds corrections forward.",
                    ),
                ),
                QuizQuestion(
                    id="q3-readout-mitigation-bias",
                    prompt=BiText(
                        es="Un qubit tiene errores de lectura asimétricos e_{01}=0.02 y e_{10}=0.10. Cuando su estado verdadero tiene ⟨Z⟩_true = −1.0 (estado |1⟩ puro), ¿qué valor esperado sesgado reportará la medición directa sin mitigar?",
                        en="A qubit suffers asymmetric readout errors e_{01}=0.02 and e_{10}=0.10. When prepared purely in |1⟩ (⟨Z⟩_true = −1.0), what biased raw expectation ⟨Z⟩_meas does unmitigated readout report?",
                    ),
                    options=[
                        BiText(es="−0.80, porque el 10% de las lecturas |1⟩ colapsan erróneamente a '0' (+1) desplazando el promedio +0.20", en="−0.80, because 10% of |1⟩ shots misclassify as '0' (+1), shifting the average up by +0.20"),
                        BiText(es="−1.00 exacto, ya que el error simétrico de matriz de confusión nunca altera autoestados base como |1⟩", en="−1.00 identically, because confusion-matrix errors leave pure basis eigenstates like |1⟩ unbiased"),
                        BiText(es="−0.96, porque solo contribuye el parámetro de fuga e_{01}=0.02 multiplicado por dos", en="−0.96, because only false-positive leakage e_{01}=0.02 contributes by twice its rate"),
                        BiText(es="+0.80, ya que la matriz inversa intercambia por defecto los significados de |0⟩ y |1⟩ al medir", en="+0.80, because measurement defaults to swapping the labels of |0⟩ and |1⟩"),
                    ],
                    correct_index=0,
                    misconception_tag="shot-noise",
                    explanation=BiText(
                        es="Con |1⟩ verdadero, P_meas(0) = e_{10} = 0.10 y P_meas(1) = 0.90, luego ⟨Z⟩_meas = 0.10 - 0.90 = −0.80 (o con la fórmula V(−1) + δ = 0.88(−1) + 0.08 = −0.80).",
                        en="For true |1⟩, P_meas(0) = e_{10} = 0.10 and P_meas(1) = 0.90, yielding ⟨Z⟩_meas = 0.10 − 0.90 = −0.80.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Al aplicar mitigación por inversión de matriz M⁻¹ cuando la visibilidad V = 1 − e_{01} − e_{10} = 0.80, ¿qué precio pagamos sobre la precisión estadística?",
                        en="Tier 2 · When applying M⁻¹ matrix-inversion mitigation at visibility V = 1 − e_{01} − e_{10} = 0.80, what statistical cost do we pay?",
                    ),
                    tier2_options=[
                        BiText(es="La varianza muestral se multiplica por 1/V² ≈ 1.56× (exige ~56% más shots para igual desviación estándar)", en="Sampling variance inflates by 1/V² ≈ 1.56× (requiring ~56% more shots for equal standard error)"),
                        BiText(es="La varianza cae por un factor V² = 0.64× porque la limpieza clásica filtra ruido térmico", en="Sampling variance drops by V² = 0.64× because classical inversion filters out thermal noise"),
                        BiText(es="El sesgo desaparece sin aumentar jamás la varianza ni requerir más ejecuciones en Aer", en="Bias vanishes completely with zero variance penalty or extra sampling overhead"),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Multiplicar un estimador por 1/V amplifica su varianza por 1/V²: la mitigación cambia sesgo sistemático por varianza.",
                        en="Rescaling an estimator by 1/V amplifies variance by 1/V²: mitigation trades systematic bias for statistical variance.",
                    ),
                ),
                QuizQuestion(
                    id="q4-aer-ram-scaling",
                    prompt=BiText(
                        es="Un simulador calcula en `complex128` (16 bytes por entrada). ¿Cuál es el máximo tamaño aproximado de circuito que cabe holgadamente en 16 GiB de RAM usando `method='density_matrix'` (16 · 4ⁿ bytes)?",
                        en="A simulator operates in `complex128` (16 bytes per entry). Roughly how many qubits comfortably fit within 16 GiB of RAM using `method='density_matrix'` (16 · 4ⁿ bytes)?",
                    ),
                    options=[
                        BiText(es="Alrededor de 30 qubits, exactamente igual que en `method='statevector'` tras compresión", en="Around 30 qubits, matching `method='statevector'` limits identically via diagonal compression"),
                        BiText(es="Más de 100 qubits en memoria densa completa sin usar descomposición en tensores MPS", en="Over 100 qubits in dense explicit storage without invoking MPS bond compression"),
                        BiText(es="Alrededor de 15 qubits (16 · 4¹⁵ = 16 GiB), la mitad de qubits que el vector de estado", en="Around 15 qubits (16 · 4¹⁵ = 16 GiB), roughly half as many qubits as statevector"),
                        BiText(es="Alrededor de 8 qubits como máximo absoluto, aunque el estado no tenga ruido ambiental", en="At most 8 qubits maximum even when simulating pure noiseless dynamics"),
                    ],
                    correct_index=2,
                    misconception_tag="tensor-dimension-2n",
                    explanation=BiText(
                        es="Mientras el vector de estado guarda 2ⁿ amplitudes (n=30 ⇒ 16 GiB), la matriz densidad guarda 2ⁿ × 2ⁿ = 4ⁿ entradas, reduciendo a la mitad el tope de qubits (n=15 ⇒ 16 GiB).",
                        en="Whereas a statevector stores 2ⁿ entries (n=30 ⇒ 16 GiB), a density matrix stores 4ⁿ entries, halving maximum qubit count (n=15 ⇒ 16 GiB).",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si necesitas simular 24 qubits CON ruido depolarizante T1/T2 sin caer en desbordamiento de memoria de 4²⁴ entradas, ¿qué estrategia usa Qiskit Aer?",
                        en="Tier 2 · If you must simulate 24 qubits WITH T1/T2 noise without overflowing memory on 4²⁴ density entries, which strategy does Qiskit Aer use?",
                    ),
                    tier2_options=[
                        BiText(es="Muestreo Monte Carlo de trayectorias cuánticas sobre `method='statevector'` aplicando saltos Kraus por shot", en="Quantum trajectory Monte Carlo sampling on `method='statevector'`, applying stochastic Kraus jumps per shot"),
                        BiText(es="Forzar a NumPy a guardar cada amplitud en bits individuales binarios de 1 bit por entrada", en="Casting all complex matrix entries into 1-bit boolean flags inside dense NumPy arrays"),
                        BiText(es="Ignorar la traza parcial de todos los qubits pares reduciendo el sistema a 12 qubits puros", en="Dropping every even-indexed qubit so the system contracts automatically to 12 pure qubits"),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="El método de trayectorias cuánticas evoluciona vectores puros de tamaño 2ⁿ aplicando errores estocásticos según las probabilidades de Kraus, evitando almacenar 4ⁿ entradas.",
                        en="Quantum trajectories evolve pure 2ⁿ statevectors while stochastically applying Kraus jumps per shot, avoiding explicit 4ⁿ density matrices.",
                    ),
                ),
                QuizQuestion(
                    id="q5-dynamic-latency",
                    prompt=BiText(
                        es="En un procesador superconductor real, ¿cuál es el riesgo físico dominante mientras los qubits espectadores esperan durante el tiempo clásico $t_{\\text{fpga}}$ de medición intermedia y `if_test`?",
                        en="On real superconducting hardware, what is the primary physical hazard to idling spectator qubits during classical `if_test` feed-forward latency $t_{\\text{fpga}}$?",
                    ),
                    options=[
                        BiText(es="Aumento espontáneo de la conectividad física del chip que acopla qubits lejanos", en="Spontaneous expansion of physical chip connectivity coupling distant wires"),
                        BiText(es="Relajación energética T1 y desfasamiento T2 acumulados en los qubits que permanecen en espera", en="Accumulated T1 energy relaxation and T2 dephasing on idling spectator qubits"),
                        BiText(es="Conversión irreversible del circuito OpenQASM 3 al lenguaje ensamblador clásico x86", en="Irreversible lowering of the OpenQASM 3 circuit into classical x86 assembly"),
                        BiText(es="Violación del teorema de no-clonación al copiar la medición hacia la memoria FPGA", en="Violation of the No-Cloning Theorem when latching classical bits into FPGA memory"),
                    ],
                    correct_index=1,
                    misconception_tag="t1-t2-decoherence",
                    explanation=BiText(
                        es="Durante los cientos de nanosegundos de lectura y feed-forward clásico, los qubits no medidos siguen expuestos a decoherencia T1/T2.",
                        en="Throughout hundreds of nanoseconds of mid-circuit readout and classical routing, idling qubits continue accumulating T1/T2 decoherence.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-dyn-readout-mit",
                    prompt=BiText(
                        es="Un detector presenta errores asimétricos $e_{{0\\to 1}} = {e01}$ y $e_{{1\\to 0}} = {e10}$. Al medir un circuito obtienes $\\langle Z \\rangle_{{\\text{{meas}}}} = {zmeas}$. Calcula el valor mitigado exacto $\\langle Z \\rangle_{{\\text{{mit}}}} = \\frac{{\\langle Z \\rangle_{{\\text{{meas}}}} - (e_{{10}} - e_{{01}})}}{{1 - e_{{01}} - e_{{10}}}}$.",
                        en="A detector exhibits asymmetric readout errors $e_{{0\\to 1}} = {e01}$ and $e_{{1\\to 0}} = {e10}$. Raw execution gives $\\langle Z \\rangle_{{\\text{{meas}}}} = {zmeas}$. Compute the exact mitigated value $\\langle Z \\rangle_{{\\text{{mit}}}} = \\frac{{\\langle Z \\rangle_{{\\text{{meas}}}} - (e_{{10}} - e_{{01}})}}{{1 - e_{{01}} - e_{{10}}}}$.",
                    ),
                    unit="",
                    numeric_answer=0.5,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$\\langle Z \\rangle_{{\\text{{mit}}}} = (\\langle Z \\rangle_{{\\text{{meas}}}} - (e_{{10}} - e_{{01}})) / (1 - e_{{01}} - e_{{10}})$",
                        en="$\\langle Z \\rangle_{{\\text{{mit}}}} = (\\langle Z \\rangle_{{\\text{{meas}}}} - (e_{{10}} - e_{{01}})) / (1 - e_{{01}} - e_{{10}})$",
                    ),
                    explanation=BiText(
                        es="Invertir la matriz de confusión 2x2 corrige tanto la visibilidad $V = 1 - e_{{01}} - e_{{10}}$ como el desplazamiento asimétrico $\\delta = e_{{10}} - e_{{01}}$.",
                        en="Inverting the 2x2 confusion matrix removes both attenuation $V = 1 - e_{{01}} - e_{{10}}$ and asymmetric offset $\\delta = e_{{10}} - e_{{01}}$.",
                    ),
                    variants=[
                        NumericVariant(params={"e01": 0.04, "e10": 0.16, "zmeas": 0.52}, numeric_answer=0.50),
                        NumericVariant(params={"e01": 0.05, "e10": 0.15, "zmeas": -0.30}, numeric_answer=-0.50),
                        NumericVariant(params={"e01": 0.02, "e10": 0.08, "zmeas": 0.69}, numeric_answer=0.70),
                    ],
                ),
                NumericQuestion(
                    id="num-dyn-variance-inflation",
                    prompt=BiText(
                        es="Si la tasa simétrica de error de lectura en 1 qubit es $e_{{01}} = e_{{10}} = {e}$ (visibilidad $V = 1 - 2e$), ¿por qué factor $V^{{-2}}$ aumenta el número de shots necesario para conservar la misma desviación estándar tras mitigar con $M^{{-1}}$?",
                        en="Given symmetric single-qubit readout error $e_{{01}} = e_{{10}} = {e}$ (visibility $V = 1 - 2e$), by what factor $V^{{-2}}$ does required shot count inflate to maintain equal standard error after applying $M^{{-1}}$ mitigation?",
                    ),
                    unit="x",
                    numeric_answer=1.5625,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$\\text{{Factor}} = 1 / (1 - 2e)^2$",
                        en="$\\text{{Factor}} = 1 / (1 - 2e)^2$",
                    ),
                    explanation=BiText(
                        es="Escalar el estimador por $1/V$ multiplica la varianza por $1/V^2 = (1 - 2e)^{{-2}}$.",
                        en="Rescaling the estimator by $1/V$ multiplies sampling variance by $1/V^2 = (1 - 2e)^{{-2}}$.",
                    ),
                    misconception_tag="shot-noise",
                    variants=[
                        NumericVariant(params={"e": 0.10}, numeric_answer=1.5625),
                        NumericVariant(params={"e": 0.05}, numeric_answer=1.0 / 0.81),
                        NumericVariant(params={"e": 0.25}, numeric_answer=4.0),
                    ],
                ),
                NumericQuestion(
                    id="num-dyn-fpga-survival",
                    prompt=BiText(
                        es="Un qubit espectador tiene tiempo de coherencia $T_2 = {t2}\\,\\mu\\text{{s}}$ y espera durante una ventana de lectura intermedia más feedback FPGA de $t_{{\\text{{lat}}}} = {tlat}\\,\\mu\\text{{s}}$. Estima la coherencia restante aproximada $\\exp(-t_{{\\text{{lat}}}} / T_2)$ (valor entre 0 y 1).",
                        en="A spectator qubit has coherence time $T_2 = {t2}\\,\\mu\\text{{s}}$ and idles across a mid-circuit measurement plus FPGA feed-forward delay of $t_{{\\text{{lat}}}} = {tlat}\\,\\mu\\text{{s}}$. Estimate remaining coherence $\\exp(-t_{{\\text{{lat}}}} / T_2)$ (between 0 and 1).",
                    ),
                    unit="",
                    numeric_answer=0.9802,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$\\exp(-t_{{\\text{{lat}}}} / T_2)$",
                        en="$\\exp(-t_{{\\text{{lat}}}} / T_2)$",
                    ),
                    explanation=BiText(
                        es="La coherencia transversal decae exponencialmente a tasa $1/T_2$ durante el tiempo muerto clásico.",
                        en="Transverse coherence decays exponentially at rate $1/T_2$ across classical idle latency.",
                    ),
                    misconception_tag="t1-t2-decoherence",
                    variants=[
                        NumericVariant(params={"t2": 100.0, "tlat": 2.0}, numeric_answer=0.9802),
                        NumericVariant(params={"t2": 50.0, "tlat": 5.0}, numeric_answer=0.9048),
                        NumericVariant(params={"t2": 80.0, "tlat": 4.0}, numeric_answer=0.9512),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Dynamic Circuits & OpenQASM 3 Control Flow in Qiskit",
                    authors_or_org="IBM Quantum Documentation",
                    year=2026,
                    url="https://docs.quantum.ibm.com/guides/classical-feedforward-and-control-flow",
                ),
                Reference(
                    title="Qiskit Aer: Building Realistic Hardware Noise Models",
                    authors_or_org="IBM Quantum / Qiskit Aer",
                    year=2026,
                    url="https://qiskit.github.io/qiskit-aer/tutorials/3_building_noise_models.html",
                ),
            ],
            tags=["dynamic-circuits", "if-test", "feed-forward", "aer-noise", "readout-mitigation"],
        ),
    ],
)
