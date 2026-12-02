"""Wave B/C extended SM-2 flashcards (32 new cards -> 64 total across all 10 tracks)."""

from __future__ import annotations

from app.curriculum.schema import BiText
from app.practice.schema import FlashcardItem

EXTENDED_FLASHCARDS: list[FlashcardItem] = [
    # --- Core Phase 0 (Math) ---
    FlashcardItem(
        id="fc-ext-inner-product-phase",
        track_id="core-math",
        lesson_id="math-complex-braket",
        tags=["core-0", "hilbert"],
        front=BiText(
            es="¿Por qué las fases globales e^{iγ}|ψ⟩ son físicamente indistinguibles pero las fases relativas no?",
            en="Why are global phases e^{iγ}|ψ⟩ physically indistinguishable while relative phases are observable?",
        ),
        back=BiText(
            es="Para cualquier observable M, ⟨e^{iγ}ψ|M|e^{iγ}ψ⟩ = e^{-iγ}e^{iγ}⟨ψ|M|ψ⟩ = ⟨ψ|M|ψ⟩. Una fase relativa sí altera términos cruzados de interferencia como |0⟩ + e^{iφ}|1⟩.",
            en="For any observable M, ⟨e^{iγ}ψ|M|e^{iγ}ψ⟩ = ⟨ψ|M|ψ⟩. A relative phase alters off-diagonal interference terms such as |0⟩ + e^{iφ}|1⟩.",
        ),
        back_tex=r"|\langle \phi | e^{i\gamma}\psi \rangle|^2 = |\langle \phi | \psi \rangle|^2",
    ),
    FlashcardItem(
        id="fc-ext-unitary-norm",
        track_id="core-math",
        lesson_id="math-operators-eigen",
        tags=["core-0", "unitary"],
        front=BiText(
            es="¿Qué condición algebraica define a una compuerta cuántica U y qué garantiza sobre las probabilidades?",
            en="What algebraic condition defines a quantum gate U and what does it guarantee about probabilities?",
        ),
        back=BiText(
            es="U†U = UU† = I (unitariedad). Preserva productos internos ⟨Uφ|Uψ⟩ = ⟨φ|ψ⟩ y la norma total ∑|c_i|² = 1, asegurando reversibilidad exacta.",
            en="U†U = UU† = I (unitarity). It preserves inner products ⟨Uφ|Uψ⟩ = ⟨φ|ψ⟩ and unit norm ∑|c_i|² = 1, guaranteeing exact reversibility.",
        ),
        back_tex=r"U^\dagger U = I \implies \|U|\psi\rangle\|_2 = \||\psi\rangle\|_2 = 1",
    ),
    FlashcardItem(
        id="fc-ext-schmidt-rank",
        track_id="core-math",
        lesson_id="math-tensor-products",
        tags=["core-0", "tensor", "entanglement"],
        front=BiText(
            es="En una matriz de coeficientes M_{ij} de un estado bipartito |ψ⟩ = ∑ M_{ij}|i⟩|j⟩, ¿cuándo es separable vs. entrelazado?",
            en="Given the coefficient matrix M_{ij} of a bipartite state |ψ⟩ = ∑ M_{ij}|i⟩|j⟩, when is it separable vs. entangled?",
        ),
        back=BiText(
            es="Es separable si y solo si rango(M) = 1 (equivalentemente det(M) = 0 en 2 qubits). Si posee más de un valor singular no nulo (rango de Schmidt > 1), está entrelazado.",
            en="It is separable iff rank(M) = 1 (equivalently det(M) = 0 for 2 qubits). Having >1 nonzero singular values (Schmidt rank > 1) certifies entanglement.",
        ),
        back_tex=r"\operatorname{rank}(M) = 1 \iff |\psi\rangle = |a\rangle \otimes |b\rangle",
    ),
    FlashcardItem(
        id="fc-ext-spectral-theorem",
        track_id="core-math",
        lesson_id="math-prob-complexity",
        tags=["core-0", "spectral"],
        front=BiText(
            es="¿Qué afirma el Teorema Espectral para matrices hermíticas H = H† en mecánica cuántica?",
            en="What does the Spectral Theorem state for Hermitian matrices H = H† in quantum mechanics?",
        ),
        back=BiText(
            es="Todo operador hermítico tiene autovalores reales λ_k y autovectores ortonormales completos: H = ∑ λ_k |v_k⟩⟨v_k|. Los resultados de medida posibles son los λ_k.",
            en="Every Hermitian operator admits real eigenvalues λ_k and an orthonormal eigenbasis: H = ∑ λ_k |v_k⟩⟨v_k|. Measurement outcomes are always λ_k.",
        ),
        back_tex=r"H = \sum_k \lambda_k |v_k\rangle\langle v_k|, \quad \lambda_k \in \mathbb{R}",
    ),
    # --- Core Phase 1 (QM) ---
    FlashcardItem(
        id="fc-ext-born-projector",
        track_id="core-qm",
        lesson_id="qm-postulates-bloch",
        tags=["core-1", "measurement"],
        front=BiText(
            es="¿Cómo cambia el estado al obtener el resultado m bajo medición proyectiva con proyector Π_m?",
            en="How does a state update upon obtaining outcome m under projective measurement Π_m?",
        ),
        back=BiText(
            es="La probabilidad es p(m) = ⟨ψ|Π_m|ψ⟩ y el estado posmedición colapsa renormalizado a Π_m|ψ⟩ / √p(m).",
            en="Outcome probability is p(m) = ⟨ψ|Π_m|ψ⟩ and the post-measurement state collapses and renormalizes to Π_m|ψ⟩ / √p(m).",
        ),
        back_tex=r"|\psi'\rangle = \frac{\Pi_m |\psi\rangle}{\sqrt{\langle\psi|\Pi_m|\psi\rangle}}",
    ),
    FlashcardItem(
        id="fc-ext-bloch-vector",
        track_id="core-qm",
        lesson_id="qm-single-qubit-gates",
        tags=["core-1", "bloch"],
        front=BiText(
            es="¿Cómo se relacionan el vector de Bloch r = (⟨X⟩, ⟨Y⟩, ⟨Z⟩) y la pureza Tr(ρ²) de un qubit?",
            en="How do the Bloch vector r = (⟨X⟩, ⟨Y⟩, ⟨Z⟩) and purity Tr(ρ²) relate for a single qubit?",
        ),
        back=BiText(
            es="ρ = (I + r·σ)/2 y Tr(ρ²) = (1 + ||r||²)/2. Estados puros viven en la superficie ||r|| = 1 (Tr(ρ²)=1) y estados mixtos en el interior ||r|| < 1.",
            en="ρ = (I + r·σ)/2 and Tr(ρ²) = (1 + ||r||²)/2. Pure states lie on the sphere ||r|| = 1 (Tr(ρ²)=1); mixed states lie strictly inside ||r|| < 1.",
        ),
        back_tex=r"\operatorname{Tr}(\rho^2) = \frac{1 + \|\vec{r}\|_2^2}{2}",
    ),
    FlashcardItem(
        id="fc-ext-no-cloning",
        track_id="core-qm",
        lesson_id="qm-entanglement-teleport",
        tags=["core-1", "no-cloning"],
        front=BiText(
            es="¿Por qué la linealidad unitaria prohíbe un clonador cuántico universal U(|ψ⟩|0⟩) = |ψ⟩|ψ⟩?",
            en="Why does unitary linearity forbid a universal quantum cloner U(|ψ⟩|0⟩) = |ψ⟩|ψ⟩?",
        ),
        back=BiText(
            es="Al preservar productos internos se exige ⟨ψ|φ⟩ = (⟨ψ|φ⟩)², cuyas únicas soluciones son ⟨ψ|φ⟩ = 0 ó 1: solo estados ortogonales pueden copiarse.",
            en="Preserving inner products forces ⟨ψ|φ⟩ = (⟨ψ|φ⟩)², whose only solutions are ⟨ψ|φ⟩ ∈ {0, 1}: only orthogonal states can be cloned.",
        ),
        back_tex=r"\langle \psi | \phi \rangle = (\langle \psi | \phi \rangle)^2 \implies |\langle\psi|\phi\rangle| \in \{0, 1\}",
    ),
    FlashcardItem(
        id="fc-ext-kraus-cptp",
        track_id="core-qm",
        lesson_id="qm-density-noise",
        tags=["core-1", "kraus", "open-systems"],
        front=BiText(
            es="¿Qué condición deben cumplir los operadores de Kraus {K_i} para definir un canal físico CPTP válido?",
            en="What completeness condition must Kraus operators {K_i} satisfy for a valid CPTP quantum channel?",
        ),
        back=BiText(
            es="∑ K_i† K_i = I (preservación de traza Tr(E(ρ)) = 1), mientras la forma de suma de operadores garantiza positividad completa (CP).",
            en="∑ K_i† K_i = I (trace preservation Tr(E(ρ)) = 1), while the operator-sum form guarantees complete positivity (CP).",
        ),
        back_tex=r"\mathcal{E}(\rho) = \sum_i K_i \rho K_i^\dagger, \qquad \sum_i K_i^\dagger K_i = I",
    ),
    # --- Core Phase 2 (Programming) ---
    FlashcardItem(
        id="fc-ext-primitives-v2",
        track_id="core-programming",
        lesson_id="prog-qiskit2-primitives",
        tags=["core-2", "qiskit2"],
        front=BiText(
            es="En Qiskit 2.x, ¿cuál es la diferencia funcional y de tipo PUB entre SamplerV2 y EstimatorV2?",
            en="In Qiskit 2.x, what is the functional and PUB difference between SamplerV2 and EstimatorV2?",
        ),
        back=BiText(
            es="SamplerV2 toma (circuito, parámetros?, shots) y entrega distribuciones de bitstrings por medición; EstimatorV2 toma (circuito, observable, parámetros?, precisión) y estima valores esperados ⟨O⟩.",
            en="SamplerV2 consumes (circuit, param_vals?, shots) and returns shot bitstrings; EstimatorV2 consumes (circuit, observable, param_vals?, precision) and returns ⟨O⟩.",
        ),
    ),
    FlashcardItem(
        id="fc-ext-dynamic-qasm3",
        track_id="core-programming",
        lesson_id="prog-dynamic-aer",
        tags=["core-2", "dynamic-circuits", "qasm3"],
        front=BiText(
            es="¿Por qué OpenQASM 3 e `if_test` habilitan teleportación real frente a OpenQASM 2?",
            en="Why do OpenQASM 3 and `if_test` enable true real-time teleportation compared to OpenQASM 2?",
        ),
        back=BiText(
            es="Permiten mid-circuit measurements seguidas de bifurcaciones clásicas dentro del tiempo de coherencia del controlador (feed-forward en FPGA), sin post-selección exponencial.",
            en="They support mid-circuit measurements followed by FPGA classical branching within qubit coherence time, avoiding exponential post-selection overhead.",
        ),
    ),
    FlashcardItem(
        id="fc-ext-aer-methods",
        track_id="core-programming",
        lesson_id="prog-dynamic-aer",
        tags=["core-2", "aer"],
        front=BiText(
            es="¿Cuándo elegirías `method='stabilizer'` o `'matrix_product_state'` frente a `'statevector'` en AerSimulator?",
            en="When should you choose `method='stabilizer'` or `'matrix_product_state'` over `'statevector'` in AerSimulator?",
        ),
        back=BiText(
            es="`'stabilizer'` escala polinomialmente O(n²) para miles de qubits en circuitos Clifford (QEC); `'matrix_product_state'` escala eficientemente cuando el entrelazamiento espacial es bajo.",
            en="`'stabilizer'` scales polynomially O(n²) to thousands of qubits for Clifford/QEC circuits; `'matrix_product_state'` scales efficiently when spatial entanglement is low.",
        ),
    ),
    # --- Spec Algorithms ---
    FlashcardItem(
        id="fc-ext-bernstein-vazirani",
        track_id="spec-algorithms",
        lesson_id="algo-oracles-qft-shor",
        tags=["algorithms", "bv"],
        front=BiText(
            es="¿Cuántas consultas necesita Bernstein–Vazirani para recuperar s ∈ {0,1}ⁿ de f(x) = s·x mod 2 frente al límite clásico?",
            en="How many queries does Bernstein-Vazirani need to recover s ∈ {0,1}ⁿ from f(x) = s·x mod 2 vs. classically?",
        ),
        back=BiText(
            es="Exactamente 1 sola consulta cuántica con phase kickback + Hadamards finales, frente a n consultas clásicas deterministas.",
            en="Exactly 1 quantum query via phase kickback + final Hadamards, versus n classical queries.",
        ),
        back_tex=r"H^{\otimes n} \frac{1}{\sqrt{2^n}}\sum_x (-1)^{s \cdot x}|x\rangle = |s\rangle",
    ),
    FlashcardItem(
        id="fc-ext-qsvt-singular",
        track_id="spec-algorithms",
        lesson_id="algo-qsvt-frontier",
        tags=["algorithms", "qsvt"],
        front=BiText(
            es="¿Qué idea central convierte a QSVT en el marco unificador de Grover, QPE y HHL?",
            en="What core idea makes QSVT the unifying framework behind Grover, QPE, and HHL?",
        ),
        back=BiText(
            es="Intercalar rotaciones de fase de 1 qubit (φ_k) entre llamadas a un block-encoding U_A aplica cualquier polinomio P(σ_i) de grado d directamente sobre cada valor singular de A.",
            en="Interleaving single-qubit Z-phase rotations (φ_k) with calls to a block-encoding U_A applies an arbitrary degree-d polynomial P(σ_i) to every singular value of A.",
        ),
        back_tex=r"P^{(SV)}(A) = \sum_i P(\sigma_i) |w_i\rangle\langle v_i|",
    ),
    FlashcardItem(
        id="fc-ext-qpe-precision",
        track_id="spec-algorithms",
        lesson_id="algo-grover-amplitude",
        tags=["algorithms", "qpe"],
        front=BiText(
            es="En Estimación de Fase Cuántica (QPE), ¿cómo escala la profundidad total con la precisión ε del autovalor?",
            en="In Quantum Phase Estimation (QPE), how does total circuit depth scale with target phase precision ε?",
        ),
        back=BiText(
            es="Requiere t = O(log(1/ε)) qubits de registro de fase y hasta O(1/ε) aplicaciones de U^{2^k} (límite Heisenberg).",
            en="It needs t = O(log(1/ε)) ancilla qubits and O(1/ε) total controlled-U calls (Heisenberg limit scaling).",
        ),
        back_tex=r"N_{\text{anc}} = \lceil \log_2(1/\varepsilon)\rceil, \qquad \text{cost}(U) = O(1/\varepsilon)",
    ),
    # --- Spec Hardware ---
    FlashcardItem(
        id="fc-ext-fluxonium",
        track_id="spec-hardware",
        lesson_id="hw-superconducting",
        tags=["hardware", "fluxonium"],
        front=BiText(
            es="¿Qué ventaja espectral ofrece el qubit Fluxonium frente al Transmon tradicional?",
            en="What spectral advantage does the Fluxonium qubit offer over the standard Transmon?",
        ),
        back=BiText(
            es="Posee alta anarmonicidad (>1 GHz vs ~-200 MHz del Transmon) y una transición protegida en flujo Φ = Φ_0/2 que extiende T1 hasta milisegundos.",
            en="It has large anharmonicity (>1 GHz vs ~-200 MHz in Transmons) and a flux-sweet-spot transition at Φ = Φ_0/2 pushing T1 into milliseconds.",
        ),
    ),
    FlashcardItem(
        id="fc-ext-rydberg-blockade",
        track_id="spec-hardware",
        lesson_id="hw-ions-atoms-frontier",
        tags=["hardware", "rydberg"],
        front=BiText(
            es="¿Cómo implementa el bloqueo de Rydberg una compuerta CZ nativa y permite reconfiguración dinámica?",
            en="How does Rydberg blockade implement a native CZ gate and enable dynamic qubit transport?",
        ),
        back=BiText(
            es="La interacción dipolar V(R) ~ C_6/R⁶ impide excitar dos átomos cercanos al estado Rydberg |r⟩ a la vez (dando fase -1 al |11⟩), y pinzas ópticas mueven átomos sin ruido eléctrico.",
            en="Dipole-dipole shift V(R) ~ C_6/R⁶ blocks simultaneous excitation of two nearby atoms to |r⟩ (giving |11⟩ a -1 phase), while optical tweezers shuttle qubits flexibly.",
        ),
        back_tex=r"V_{\text{vdW}}(R) = \frac{C_6}{R^6} \gg \Omega_{\text{Rabi}}",
    ),
    FlashcardItem(
        id="fc-ext-erasure-conversion",
        track_id="spec-hardware",
        lesson_id="hw-ions-atoms-frontier",
        tags=["hardware", "erasure"],
        front=BiText(
            es="¿Por qué convertir errores de Pauli desconocidos en errores de borrado (erasure) localizados acelera enormemente el umbral QEC?",
            en="Why does converting unknown Pauli errors into flagged erasure errors dramatically raise the QEC threshold?",
        ),
        back=BiText(
            es="Porque saber QUÉ qubit falló reduce a la mitad la entropía de búsqueda del decodificador, permitiendo corregir hasta d-1 erasures (frente a (d-1)/2 errores de Pauli) y elevar el umbral al ~4-10%.",
            en="Knowing WHICH qubit failed halves decoder ambiguity: a distance-d code corrects up to d-1 located erasures (vs (d-1)/2 unknown Pauli errors), lifting thresholds above ~4-10%.",
        ),
    ),
    # --- Spec QEC ---
    FlashcardItem(
        id="fc-ext-steane-transversal",
        track_id="spec-qec",
        lesson_id="qec-stabilizers-basics",
        tags=["qec", "steane"],
        front=BiText(
            es="¿Qué hace especial al código de Steane [[7,1,3]] respecto a compuertas lógicas transversales?",
            en="What makes the [[7,1,3]] Steane code special for transversal logical gates?",
        ),
        back=BiText(
            es="Al ser CSS auto-dual con distancias y pesos múltiplos de 4, todo el grupo de Clifford (H, S, CNOT) es transversal qubit a qubit; solo T requiere destilación o code switching.",
            en="Because it is a self-dual CSS color code, the full Clifford group (H, S, CNOT) acts transversally qubit-wise; only T requires magic-state distillation or code switching.",
        ),
    ),
    FlashcardItem(
        id="fc-ext-qldpc-bb",
        track_id="spec-qec",
        lesson_id="qec-qldpc-frontier",
        tags=["qec", "qldpc"],
        front=BiText(
            es="¿En qué mejora un código Bivariate Bicycle (qLDPC) como [[144,12,12]] frente al Surface Code?",
            en="How does a Bivariate Bicycle (qLDPC) code like [[144,12,12]] outperform the Surface Code?",
        ),
        back=BiText(
            es="Al permitir paridades de peso 6 sobre un toro con acoplamientos no locales de grado acotado, codifica k=12 qubits lógicos con tasa ~10x superior (144 vs ~3450 físicos a d=12).",
            en="Using weight-6 bounded-degree checks on a discrete torus with 2 non-local couplers, it encodes k=12 logical qubits at ~10x better overhead (144 vs ~3450 physical qubits at d=12).",
        ),
    ),
    FlashcardItem(
        id="fc-ext-alphaqubit",
        track_id="spec-qec",
        lesson_id="qec-surface-threshold",
        tags=["qec", "decoding", "alphaqubit"],
        front=BiText(
            es="¿Qué diferencia a un decodificador neuronal recurrente (p. ej. AlphaQubit) frente a MWPM estándar?",
            en="What advantage does a transformer/recurrent neural decoder (e.g., AlphaQubit) have over standard MWPM?",
        ),
        back=BiText(
            es="Aprovecha lecturas analógicas soft (IQ sin umbralizar), fugas de estado (leakage) y correlaciones Y/cross-talk que MWPM pierde al reducir Y = XZ a grafos independientes.",
            en="It ingests soft analog I/Q readout, leakage indicators, and correlated Y/crosstalk errors that independent X/Z MWPM graphs discard.",
        ),
    ),
    # --- Spec Software ---
    FlashcardItem(
        id="fc-ext-kak-weyl",
        track_id="spec-software",
        lesson_id="sw-compilation-routing",
        tags=["software", "kak", "compilation"],
        front=BiText(
            es="¿Cuántas compuertas CX (o iSWAP) necesita como máximo cualquier unitaria arbitraria de 2 qubits según KAK?",
            en="At most how many CX gates are needed for any arbitrary 2-qubit unitary via Cartan/KAK decomposition?",
        ),
        back=BiText(
            es="Como máximo 3 CX (y rotaciones locales de 1 qubit) gracias a la descomposición de Weyl/Cartan SU(4) -> (SU(2)⊗SU(2))·exp(i∑c_k σ_k⊗σ_k)·(SU(2)⊗SU(2)).",
            en="At most 3 CX gates (plus local SU(2) rotations) via Cartan KAK decomposition of SU(4).",
        ),
        back_tex=r"\max_{U \in SU(4)} N_{\mathrm{CX}}(U) = 3",
    ),
    FlashcardItem(
        id="fc-ext-m3-readout",
        track_id="spec-software",
        lesson_id="sw-mitigation-hpc",
        tags=["software", "mitigation", "m3"],
        front=BiText(
            es="¿Cómo evita M3 (Matrix-free Measurement Mitigation) la matriz exponencial 2ⁿ×2ⁿ de asignación de lectura?",
            en="How does M3 (Matrix-free Measurement Mitigation) avoid building a 2ⁿ×2ⁿ readout confusion matrix?",
        ),
        back=BiText(
            es="Restringe el sistema lineal únicamente al subespacio reducido de bitstrings observados realmente en los shots (a lo sumo #shots estados, típicamente << 2ⁿ) asumiendo calibración de 1 qubit.",
            en="It restricts inversion strictly to the reduced subspace of actually observed bitstrings (bounded by shot count << 2ⁿ) using single-qubit confusion calibrations.",
        ),
    ),
    FlashcardItem(
        id="fc-ext-dd-xy4",
        track_id="spec-software",
        lesson_id="sw-mitigation-hpc",
        tags=["software", "dynamical-decoupling"],
        front=BiText(
            es="¿Por qué Dynamical Decoupling (XY4) inserta pulsos en qubits ociosos y qué ruido suprime?",
            en="Why does Dynamical Decoupling (XY4) insert pulse sequences on idle qubits and which noise does it suppress?",
        ),
        back=BiText(
            es="Promedia a cero la deriva lenta de desfase ZZ/1/f durante tiempos muertos mientras un par vecino ejecuta compuertas largas de 2 qubits.",
            en="It echoes out slow low-frequency Z-dephasing and static ZZ crosstalk during idle windows while neighbor qubits run slower two-qubit gates.",
        ),
    ),
    # --- Spec Chemistry ---
    FlashcardItem(
        id="fc-ext-jw-hopping",
        track_id="spec-chemistry",
        lesson_id="chem-fermion-mappings",
        tags=["chemistry", "jordan-wigner"],
        front=BiText(
            es="En Jordan–Wigner, ¿cómo se mapea el operador de salto fermiónico a_p† a_q + a_q† a_p (p < q)?",
            en="Under Jordan-Wigner, how does the fermionic hopping term a_p† a_q + a_q† a_p (p < q) map to Paulis?",
        ),
        back=BiText(
            es="Se transforma en 0.5 · (X_p X_q + Y_p Y_q) multiplicado por la cadena de paridad Z_{p+1}···Z_{q-1}, con peso de Pauli lineal O(q - p).",
            en="It maps to 0.5 · (X_p X_q + Y_p Y_q) multiplied by the parity string Z_{p+1}···Z_{q-1}, giving O(q - p) Pauli weight.",
        ),
        back_tex=r"a_p^\dagger a_q + a_q^\dagger a_p \mapsto \frac{1}{2}(X_p X_q + Y_p Y_q)\prod_{k=p+1}^{q-1} Z_k",
    ),
    FlashcardItem(
        id="fc-ext-qwc-grouping",
        track_id="spec-chemistry",
        lesson_id="chem-vqe-sqd",
        tags=["chemistry", "vqe", "qwc"],
        front=BiText(
            es="¿Qué es Qubit-Wise Commutativity (QWC) y por qué reduce dramáticamente los shots de un Hamiltoniano químico?",
            en="What is Qubit-Wise Commutativity (QWC) and why does it cut chemical Hamiltonian measurement cost?",
        ),
        back=BiText(
            es="Dos Paulis conmutan qubit a qubit si en cada índice sus letras son iguales o una es I. Todo grupo QWC se mide simultáneamente en una única rotación tensorial de 1 qubit.",
            en="Two Pauli strings are QWC if they match or contain I at every qubit position. An entire QWC clique can be estimated simultaneously from one tensor-product measurement basis.",
        ),
    ),
    FlashcardItem(
        id="fc-ext-strang-trotter",
        track_id="spec-chemistry",
        lesson_id="chem-trotter-qubitization",
        tags=["chemistry", "trotter"],
        front=BiText(
            es="¿Cuál es la ventaja de la fórmula simétrica de Strang (2do orden) frente a Trotter de 1er orden?",
            en="What is the scaling advantage of symmetric 2nd-order Strang splitting over 1st-order Lie-Trotter?",
        ),
        back=BiText(
            es="Al ser simétrica e^{-iAΔt/2}e^{-iBΔt}e^{-iAΔt/2}, cancela los términos conmutadores de orden O(Δt²) por paso, reduciendo el error total a O(t³/r²) en lugar de O(t²/r).",
            en="Its symmetric structure e^{-iAΔt/2}e^{-iBΔt}e^{-iAΔt/2} cancels leading O(Δt²) commutator error per step, dropping global error from O(t²/r) to O(t³/r²).",
        ),
        back_tex=r"\|e^{-i(A+B)\Delta t} - e^{-iA\Delta t/2}e^{-iB\Delta t}e^{-iA\Delta t/2}\| = O(\Delta t^3)",
    ),
    # --- Spec Crypto ---
    FlashcardItem(
        id="fc-ext-decoy-states",
        track_id="spec-crypto",
        lesson_id="crypto-threat-qkd",
        tags=["crypto", "bb84", "decoy"],
        front=BiText(
            es="¿Qué ataque físico sobre láseres atenuados (pulsos multifotón) neutralizan los Decoy States en BB84?",
            en="Which physical attack on attenuated laser pulses (multi-photon emissions) do Decoy States defeat in BB84?",
        ),
        back=BiText(
            es="Neutralizan el ataque Photon-Number Splitting (PNS), ya que variar aleatoriamente la intensidad media μ entre pulso señal y señuelo delata si Eva bloquea o drena pulsos multifotón.",
            en="They defeat Photon-Number Splitting (PNS): randomly varying mean photon intensity μ between signal and decoy pulses exposes Eve selectively suppressing single-photon signals.",
        ),
    ),
    FlashcardItem(
        id="fc-ext-lwe-regev",
        track_id="spec-crypto",
        lesson_id="crypto-nist-pqc-networks",
        tags=["crypto", "pqc", "lwe"],
        front=BiText(
            es="¿Por qué añadir un pequeño vector de error e a b = As + e (mod q) hace imposible la eliminación gaussiana?",
            en="Why does adding a small error vector e in b = As + e (mod q) defeat Gaussian elimination?",
        ),
        back=BiText(
            es="Porque combinar filas amplifica linealmente el error hasta contaminar todo módulo q; el problema LWE equivale en el peor caso a problemas duros de vectores cortos en retículos (GapSVP).",
            en="Row combinations linearly blow up the small noise until it wraps modulo q; LWE enjoys worst-case quantum/classical reductions from short lattice vector problems (GapSVP).",
        ),
        back_tex=r"b \equiv A s + e \pmod q, \qquad \|e\|_\infty \ll q",
    ),
    FlashcardItem(
        id="fc-ext-nist-pqc-suite",
        track_id="spec-crypto",
        lesson_id="crypto-nist-pqc-networks",
        tags=["crypto", "nist", "fips"],
        front=BiText(
            es="¿Qué estándares NIST PQC vigentes (2024-2025) cubren KEM y firmas digitales respectivamente?",
            en="Which finalized/selected NIST PQC standards (2024-2025) cover KEM vs. digital signatures?",
        ),
        back=BiText(
            es="FIPS 203 (ML-KEM / Kyber) y HQC (respaldo basado en códigos) cubren intercambio de claves KEM; FIPS 204 (ML-DSA / Dilithium) y FIPS 205 (SLH-DSA / SPHINCS+, basado en hash) cubren firmas.",
            en="FIPS 203 (ML-KEM / Kyber) plus code-based HQC cover KEM; FIPS 204 (ML-DSA / Dilithium) and hash-based FIPS 205 (SLH-DSA / SPHINCS+) cover signatures.",
        ),
    ),
    # --- Spec QML ---
    FlashcardItem(
        id="fc-ext-data-reuploading",
        track_id="spec-qml",
        lesson_id="qml-pqc-kernels-shift",
        tags=["qml", "reuploading", "fourier"],
        front=BiText(
            es="Según Schuld et al., ¿cómo expande el espectro de Fourier f(x) un circuito con L repeticiones de data re-uploading?",
            en="Following Schuld et al., how does L-layer data re-uploading expand the Fourier frequency spectrum of f(x)?",
        ),
        back=BiText(
            es="Cada capa de codificación S(x) aporta ±1 al espectro alcanzable, creciendo hasta {-L, ..., 0, ..., +L} incluso en un único qubit universal.",
            en="Each encoding block S(x) adds ±1 to accessible frequencies, growing the truncated Fourier series to {-L, ..., 0, ..., +L} even on a single qubit.",
        ),
        back_tex=r"f(x) = \sum_{\omega=-L}^{L} c_\omega e^{i\omega x}",
    ),
    FlashcardItem(
        id="fc-ext-kernel-concentration",
        track_id="spec-qml",
        lesson_id="qml-pqc-kernels-shift",
        tags=["qml", "kernels"],
        front=BiText(
            es="¿Qué ocurre cuando un Quantum Kernel mapea datos en un espacio de Hilbert exponencial 2ⁿ sin sesgo inductivo geométrico?",
            en="What fails when a Quantum Kernel embeds data into a generic 2ⁿ Hilbert space without geometric inductive bias?",
        ),
        back=BiText(
            es="Concentración exponencial del kernel: los productos internos K(x_i, x_j) colapsan hacia 0 (matriz ≈ I), destruyendo la generalización fuera de la muestra salvo que se use ancho de banda acotado o kernels proyectados.",
            en="Exponential kernel concentration: off-diagonal overlaps K(x_i, x_j) collapse toward 0 (gram matrix ≈ I), destroying generalization unless bandwidth-tuned or projected onto local observables.",
        ),
    ),
    FlashcardItem(
        id="fc-ext-qaoa-onehot",
        track_id="spec-qml",
        lesson_id="qml-annealing-adiabatic",
        tags=["qml", "qaoa", "qubo"],
        front=BiText(
            es="Al convertir restricciones de un-solo-activo (∑ x_i = 1) a QUBO para QAOA, ¿por qué se añade λ(∑ x_i - 1)²?",
            en="When mapping one-hot constraints (∑ x_i = 1) to QUBO for QAOA, why add λ(∑ x_i - 1)²?",
        ),
        back=BiText(
            es="Penaliza estados infactibles con +λ o más de forma cuadrática en términos Ising Z_i y Z_i Z_j, garantizando que el mínimo global pertenezca al subespacio válido si λ supera la brecha del coste.",
            en="It penalizes infeasible bitstrings quadratically via Ising Z_i and Z_i Z_j terms, keeping the ground state inside the valid subspace whenever λ exceeds cost gaps.",
        ),
        back_tex=r"H_{\text{pen}} = \lambda \left(\sum_{i=1}^n x_i - 1\right)^2, \quad x_i = \frac{1 - Z_i}{2}",
    ),
    # --- Core Pre-Phase 0 (Ramp) ---
    FlashcardItem(
        id="fc-pre0-modulus-conjugate",
        track_id="core-pre0",
        lesson_id="pre0-complex-argand",
        tags=["pre0", "complex", "born-rule"],
        front=BiText(
            es="Para una amplitud compleja z = a + bi, ¿por qué usamos |z|² = z*·z en vez de z² para calcular probabilidades?",
            en="For a complex amplitude z = a + bi, why do we use |z|² = z*·z instead of z² for Born probabilities?",
        ),
        back=BiText(
            es="z² = (a² − b²) + 2abi puede ser negativo o imaginario. Al multiplicar por el conjugado z* = a − bi obtenemos |z|² = a² + b², siempre real y mayor o igual a cero.",
            en="z² = (a² − b²) + 2abi can be negative or imaginary. Multiplying by the conjugate z* = a − bi yields |z|² = a² + b², always real and non-negative.",
        ),
        back_tex=r"|z|^2 = z^* z = (a - bi)(a + bi) = a^2 + b^2 \ge 0",
    ),
    FlashcardItem(
        id="fc-pre0-euler-formula",
        track_id="core-pre0",
        lesson_id="pre0-complex-argand",
        tags=["pre0", "euler", "phase"],
        front=BiText(
            es="Escribe la fórmula de Euler e^{iθ} y cuánto vale el módulo |e^{iθ}| para cualquier θ real.",
            en="State Euler's formula for e^{iθ} and the modulus |e^{iθ}| for any real angle θ.",
        ),
        back=BiText(
            es="e^{iθ} = cos(θ) + i·sin(θ). Como cos²(θ) + sin²(θ) = 1, todo número e^{iθ} vive sobre el círculo unitario (|e^{iθ}| = 1) y representa un giro puro de fase θ.",
            en="e^{iθ} = cos(θ) + i·sin(θ). Since cos²(θ) + sin²(θ) = 1, every e^{iθ} lies on the unit circle (|e^{iθ}| = 1) representing a pure phase rotation by angle θ.",
        ),
        back_tex=r"e^{i\theta} = \cos\theta + i\sin\theta, \qquad |e^{i\theta}| = 1",
    ),
    FlashcardItem(
        id="fc-pre0-matrix-columns",
        track_id="core-pre0",
        lesson_id="pre0-vectors-matrices",
        tags=["pre0", "matrices", "linear-algebra"],
        front=BiText(
            es="¿Cómo lees directamente en qué convierte una matriz 2×2 M a los estados base |0⟩ y |1⟩?",
            en="How can you directly read off what a 2×2 matrix M does to basis states |0⟩ and |1⟩?",
        ),
        back=BiText(
            es="La columna 0 de M es exactamente M|0⟩ (a dónde viaja |0⟩) y la columna 1 de M es M|1⟩ (a dónde viaja |1⟩). Todo estado α|0⟩ + β|1⟩ resulta α(col₀) + β(col₁).",
            en="Column 0 of M is M|0⟩ (where |0⟩ lands) and column 1 of M is M|1⟩ (where |1⟩ lands). Any superposition α|0⟩ + β|1⟩ maps linearly to α(col₀) + β(col₁).",
        ),
        back_tex=r"M = \begin{pmatrix} M|0\rangle & M|1\rangle \end{pmatrix}",
    ),
    FlashcardItem(
        id="fc-pre0-hadamard-basis",
        track_id="core-pre0",
        lesson_id="pre0-vectors-matrices",
        tags=["pre0", "hadamard", "basis-change"],
        front=BiText(
            es="¿A qué estados mapea la matriz Hadamard H los kets |0⟩, |1⟩, |+⟩ y |−⟩?",
            en="Where does the Hadamard matrix H map kets |0⟩, |1⟩, |+⟩, and |−⟩?",
        ),
        back=BiText(
            es="H intercambia ambas bases mutuamente: H|0⟩ = |+⟩, H|1⟩ = |−⟩, y como H² = I, también se cumple H|+⟩ = |0⟩ y H|−⟩ = |1⟩.",
            en="H mutually swaps Z and X bases: H|0⟩ = |+⟩, H|1⟩ = |−⟩, and because H² = I, H|+⟩ = |0⟩ and H|−⟩ = |1⟩.",
        ),
        back_tex=r"H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}, \qquad H^2 = I",
    ),
    FlashcardItem(
        id="fc-pre0-vdot-vs-dot",
        track_id="core-pre0",
        lesson_id="pre0-python-numpy-lab",
        tags=["pre0", "numpy", "dirac"],
        front=BiText(
            es="En NumPy, ¿qué diferencia crítica existe entre `np.dot(phi, psi)` y `np.vdot(phi, psi)` sobre vectores complejos?",
            en="In NumPy, what critical difference separates `np.dot(phi, psi)` from `np.vdot(phi, psi)` on complex vectors?",
        ),
        back=BiText(
            es="`np.dot` multiplica sin conjugar, rompiendo normas complejas como ⟨+i|+i⟩. `np.vdot(phi, psi)` sí conjuga el primer vector formando el bra ⟨phi| correctamente.",
            en="`np.dot` sums products without conjugation, breaking complex norms like ⟨+i|+i⟩. `np.vdot(phi, psi)` conjugates its first argument to form bra ⟨phi|.",
        ),
        back_tex=r"\langle \phi | \psi \rangle = \sum_k \phi_k^* \psi_k = \texttt{np.vdot(phi, psi)}",
    ),
    FlashcardItem(
        id="fc-pre0-kron-shape",
        track_id="core-pre0",
        lesson_id="pre0-python-numpy-lab",
        tags=["pre0", "numpy", "kronecker"],
        front=BiText(
            es="Si `a` y `b` son vectores NumPy de 1 qubit (longitud 2), ¿qué devuelve `np.kron(a, b)` en la posición índice `k`?",
            en="Given two 1-qubit NumPy vectors `a` and `b` of length 2, what sits at index `k` of `np.kron(a, b)`?",
        ),
        back=BiText(
            es="Devuelve el vector compuesto de longitud 4 con amplitudes [a₀b₀, a₀b₁, a₁b₀, a₁b₁], donde índice binario (i, j) = 2i + j corresponde a a[i]·b[j].",
            en="It outputs a 4-element array [a₀b₀, a₀b₁, a₁b₀, a₁b₁] where binary index 2i + j holds amplitude a[i]·b[j].",
        ),
        back_tex=r"(\mathbf{a} \otimes \mathbf{b})_{2i + j} = a_i b_j, \qquad i, j \in \{0, 1\}",
    ),
]
