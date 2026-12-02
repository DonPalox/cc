"""32 bilingual SM-2 spaced repetition flashcards spanning Core Phases 0-2 and all 7 Specializations."""

from __future__ import annotations

from app.curriculum.schema import BiText
from app.practice.schema import FlashcardItem

FLASHCARDS: list[FlashcardItem] = [
    # Core Phase 0: Linear Algebra & Complexity (5 cards)
    FlashcardItem(
        id="fc-braket-inner",
        track_id="core-math",
        lesson_id="math-complex-braket",
        tags=["dirac", "linear-algebra"],
        front=BiText(
            es="¿Cómo se define el producto interno ⟨ψ|φ⟩ en ℂⁿ y qué mide |⟨ψ|φ⟩|²?",
            en="How is the Dirac inner product ⟨ψ|φ⟩ defined in ℂⁿ and what does |⟨ψ|φ⟩|² measure?",
        ),
        front_tex=r"\langle \psi | \phi \rangle = \; ?",
        back=BiText(
            es="Conjuga y transpone el vector izquierdo (bra) antes de multiplicar por el ket derecho. |⟨ψ|φ⟩|² es la probabilidad de transición/medición entre ambos estados normalizados.",
            en="Conjugate-transpose the left vector (bra) then dot with the right ket. |⟨ψ|φ⟩|² gives measurement/transition probability between normalized states.",
        ),
        back_tex=r"\langle \psi | \phi \rangle = \sum_k \psi_k^* \phi_k, \quad P(\psi \to \phi) = |\langle \psi | \phi \rangle|^2",
    ),
    FlashcardItem(
        id="fc-unitary-def",
        track_id="core-math",
        lesson_id="math-operators-eigen",
        tags=["unitary", "gates"],
        front=BiText(
            es="¿Qué condición algebraica define a un operador unitario U y por qué toda puerta cuántica la cumple?",
            en="What algebraic equation defines a unitary operator U and why must every closed quantum gate satisfy it?",
        ),
        front_tex=r"U^\dagger U = \; ?",
        back=BiText(
            es="U†U = UU† = I (inversa igual a adjunta). Garantiza evolución reversible que preserva el 100% de la norma/probabilidad.",
            en="U†U = UU† = I (inverse equals conjugate transpose). Guarantees reversible evolution preserving total probability 1.",
        ),
        back_tex=r"U^\dagger U = U U^\dagger = I \implies \|U|\psi\rangle\|^2 = \langle \psi | \psi \rangle = 1",
    ),
    FlashcardItem(
        id="fc-hermitian-spectral",
        track_id="core-math",
        lesson_id="math-operators-eigen",
        tags=["hermitian", "observables"],
        front=BiText(
            es="¿Por qué los observables físicos (energía, espín, Pauli) se representan con matrices hermíticas?",
            en="Why are physical observables (energy, spin, Paulis) represented by Hermitian operators?",
        ),
        front_tex=r"A = A^\dagger \implies \text{Autovalores} \in \; ?",
        back=BiText(
            es="Por el teorema espectral, toda matriz hermítica (A† = A) tiene autovalores reales (resultados medibles) y una base ortonormal completa de autovectores.",
            en="By the spectral theorem, Hermitian operators (A† = A) guarantee strictly real eigenvalues (measurement outcomes) and an orthonormal eigenbasis.",
        ),
        back_tex=r"A = \sum_k \lambda_k |v_k\rangle\langle v_k|, \quad \lambda_k \in \mathbb{R}",
    ),
    FlashcardItem(
        id="fc-tensor-separable",
        track_id="core-math",
        lesson_id="math-tensor-products",
        tags=["tensor", "entanglement"],
        front=BiText(
            es="¿Cuál es la prueba exacta en 2 qubits para saber si c₀₀|00⟩ + c₀₁|01⟩ + c₁₀|10⟩ + c₁₁|11⟩ es separable?",
            en="What exact algebraic criterion decides whether c₀₀|00⟩ + c₀₁|01⟩ + c₁₀|10⟩ + c₁₁|11⟩ is separable?",
        ),
        back=BiText(
            es="Es separable si y solo si el determinante de coeficientes c₀₀·c₁₁ − c₀₁·c₁₀ = 0. Para el estado de Bell da 1/2 ≠ 0 (entrelazado).",
            en="It is separable iff c₀₀·c₁₁ − c₀₁·c₁₀ = 0. For the Bell state this equals 1/2 ≠ 0, proving entanglement.",
        ),
        back_tex=r"c_{00}c_{11} = c_{01}c_{10} \iff |\Psi\rangle = |\psi\rangle_A \otimes |\phi\rangle_B",
    ),
    FlashcardItem(
        id="fc-bqp-np",
        track_id="core-math",
        lesson_id="math-prob-complexity",
        tags=["complexity", "bqp"],
        front=BiText(
            es="¿Cómo se relaciona la clase BQP con P, BPP, NP y PSPACE?",
            en="How does complexity class BQP relate to P, BPP, NP, and PSPACE?",
        ),
        back=BiText(
            es="Se sabe que P ⊆ BPP ⊆ BQP ⊆ PSPACE, pero se conjetura que NP ⊈ BQP (los cuánticos explotan interferencia estructurada, no fuerza bruta NP).",
            en="Proven: P ⊆ BPP ⊆ BQP ⊆ PSPACE. Conjectured: NP ⊈ BQP (quantum computers leverage structured interference, not brute-force NP search).",
        ),
        back_tex=r"P \subseteq BPP \subseteq BQP \subseteq PSPACE",
    ),

    # Core Phase 1: Quantum Mechanics (5 cards)
    FlashcardItem(
        id="fc-bloch-param",
        track_id="core-qm",
        lesson_id="qm-postulates-bloch",
        tags=["bloch", "qubit"],
        front=BiText(
            es="¿Cuál es la parametrización general de un qubit puro en la Esfera de Bloch y por qué aparece θ/2?",
            en="What is the general Bloch Sphere parameterization of a pure qubit and why does θ/2 appear?",
        ),
        back=BiText(
            es="cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩. El factor θ/2 coloca estados ortogonales (|0⟩ y |1⟩, |+⟩ y |−⟩) en polos opuestos a 180° en 3D.",
            en="cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩. The θ/2 factor places orthogonal states (|0⟩/|1⟩, |+⟩/|−⟩) 180° apart at opposite poles.",
        ),
        back_tex=r"|\psi\rangle = \cos\!\left(\frac{\theta}{2}\right)|0\rangle + e^{i\phi}\sin\!\left(\frac{\theta}{2}\right)|1\rangle",
    ),
    FlashcardItem(
        id="fc-hzh-identity",
        track_id="core-qm",
        lesson_id="qm-single-qubit-gates",
        tags=["hadamard", "pauli"],
        front=BiText(
            es="¿Qué identidades de conjugación cumplen Hadamard con X y Z?",
            en="What conjugation identities hold between Hadamard (H) and Pauli X, Z?",
        ),
        front_tex=r"H Z H = \; ? \qquad H X H = \; ?",
        back=BiText(
            es="HZH = X y HXH = Z. Convierte cambios de fase en base X en inversiones de bit medibles en base Z.",
            en="HZH = X and HXH = Z. Converts phase flips into measurable computational bit flips.",
        ),
        back_tex=r"H Z H = X, \quad H X H = Z, \quad H Y H = -Y",
    ),
    FlashcardItem(
        id="fc-bell-chsh",
        track_id="core-qm",
        lesson_id="qm-entanglement-teleport",
        tags=["chsh", "entanglement"],
        front=BiText(
            es="¿Cuál es el límite clásico de Bell/CHSH frente al límite máximo cuántico (cota de Tsirelson)?",
            en="What is the classical Bell/CHSH bound vs. the maximum quantum value (Tsirelson's bound)?",
        ),
        back=BiText(
            es="Cualquier teoría de variables ocultas locales cumple |S| ≤ 2; con un par de Bell entrelazado la mecánica cuántica alcanza 2√2 ≈ 2.828.",
            en="Local hidden-variable theories obey |S| ≤ 2; shared Bell entanglement reaches 2√2 ≈ 2.828.",
        ),
        back_tex=r"|S_{\text{clásico}}| \le 2 < 2\sqrt{2} \approx 2.828",
    ),
    FlashcardItem(
        id="fc-purity-entropy",
        track_id="core-qm",
        lesson_id="qm-density-noise",
        tags=["density-matrix", "entanglement"],
        front=BiText(
            es="¿Cuánto vale la pureza Tr(ρ²) para un estado puro vs. un qubit individual de un par de Bell?",
            en="What is the purity Tr(ρ²) for a pure state vs. one reduced qubit of a Bell pair?",
        ),
        back=BiText(
            es="Tr(ρ²) = 1 en estados puros; en la mezcla máxima local ρ₀ = I/2 de un par de Bell cae a Tr(ρ₀²) = 0.5 (entropía S = 1 bit).",
            en="Tr(ρ²) = 1 for pure states; for one qubit of a Bell pair ρ₀ = I/2, purity drops to 0.5 (entropy S = 1 bit).",
        ),
        back_tex=r"\operatorname{Tr}(\rho_{\text{puro}}^2) = 1, \quad \operatorname{Tr}((I/2)^2) = \frac{1}{2}",
    ),
    FlashcardItem(
        id="fc-t1-t2-bound",
        track_id="core-qm",
        lesson_id="qm-density-noise",
        tags=["t1", "t2", "decoherence"],
        front=BiText(
            es="¿Qué relación física une el tiempo de relajación energética T₁ y el tiempo de coherencia T₂?",
            en="What physical relation links energy relaxation time T₁ and coherence time T₂?",
        ),
        back=BiText(
            es="T₂ ≤ 2T₁ siempre, ya que la relajación longitudinal contribuye con 1/(2T₁) a la tasa total de pérdida de fase.",
            en="T₂ ≤ 2T₁ always holds, because amplitude relaxation contributes 1/(2T₁) to total dephasing rate.",
        ),
        back_tex=r"\frac{1}{T_2} = \frac{1}{2T_1} + \frac{1}{T_\phi} \implies T_2 \le 2T_1",
    ),

    # Core Phase 2: Modern Qiskit 2.x (3 cards)
    FlashcardItem(
        id="fc-qiskit2-primitives",
        track_id="core-programming",
        lesson_id="prog-qiskit2-primitives",
        tags=["qiskit2", "primitives"],
        front=BiText(
            es="¿Qué diferencia a SamplerV2 de EstimatorV2 en Qiskit 2.x?",
            en="What distinguishes SamplerV2 from EstimatorV2 in Qiskit 2.x?",
        ),
        back=BiText(
            es="SamplerV2 devuelve muestras de bitstrings/cuentas de circuitos medidos; EstimatorV2 calcula valores esperados ⟨ψ|H|ψ⟩ de observables SparsePauliOp.",
            en="SamplerV2 samples bitstring counts from measured circuits; EstimatorV2 computes expectation values ⟨ψ|H|ψ⟩ of SparsePauliOp observables.",
        ),
    ),
    FlashcardItem(
        id="fc-qiskit2-iftest",
        track_id="core-programming",
        lesson_id="prog-dynamic-aer",
        tags=["qiskit2", "dynamic-circuits"],
        front=BiText(
            es="¿Cómo se escribe en Qiskit 2.x un control condicional en tiempo real tras medir un qubit?",
            en="How do you write real-time mid-circuit conditional logic in Qiskit 2.x?",
        ),
        back=BiText(
            es="Mediante el bloque de contexto `with qc.if_test((clbit_o_creg, valor)):` (el antiguo `.c_if()` fue eliminado en Qiskit 2.0).",
            en="Using the context manager `with qc.if_test((clbit_or_creg, value)):` (legacy `.c_if()` was removed in Qiskit 2.0).",
        ),
    ),
    FlashcardItem(
        id="fc-openqasm3-role",
        track_id="core-programming",
        lesson_id="prog-qiskit2-primitives",
        tags=["openqasm3"],
        front=BiText(
            es="¿Qué aporta OpenQASM 3 frente a OpenQASM 2?",
            en="What does OpenQASM 3 add over OpenQASM 2?",
        ),
        back=BiText(
            es="Soporta control de flujo dinámico (if/while), variables clásicas en tiempo real y temporización de pulsos dentro de la coherencia del hardware.",
            en="Adds dynamic control flow (if/while), real-time classical types, and pulse-level timing within hardware coherence windows.",
        ),
    ),

    # Spec 1: Algorithms (3 cards)
    FlashcardItem(
        id="fc-qft-gates",
        track_id="spec-algorithms",
        lesson_id="algo-oracles-qft-shor",
        tags=["qft", "shor"],
        front=BiText(
            es="¿Cuántas puertas requiere la QFT exacta en n qubits y para qué la usa Shor?",
            en="How many gates does exact n-qubit QFT take and what does Shor use it for?",
        ),
        back=BiText(
            es="O(n²) puertas elementales (H + rotaciones de fase controlada). En QPE/Shor extrae el período r de f(x) = aˣ mod N.",
            en="O(n²) elementary gates (H + controlled phase rotations). Inside QPE/Shor it extracts the period r of f(x) = aˣ mod N.",
        ),
        back_tex=r"\text{QFT}|x\rangle = \frac{1}{\sqrt{2^n}}\sum_{k=0}^{2^n-1} e^{2\pi i xk / 2^n}|k\rangle",
    ),
    FlashcardItem(
        id="fc-grover-iters",
        track_id="spec-algorithms",
        lesson_id="algo-grover-amplitude",
        tags=["grover"],
        front=BiText(
            es="¿Cuántas iteraciones óptimas necesita Grover para M soluciones entre N elementos y qué pasa si te pasas?",
            en="How many iterations does Grover require for M solutions out of N items and what happens if you over-iterate?",
        ),
        back=BiText(
            es="R ≈ (π/4)√(N/M). Si aplicas demasiadas iteraciones, el vector sigue rotando más allá de |w⟩ y la probabilidad cae de nuevo.",
            en="R ≈ (π/4)√(N/M). Over-iterating rotates the state past |w⟩, causing success probability to oscillate back down.",
        ),
        back_tex=r"R \approx \left\lfloor \frac{\pi}{4}\sqrt{\frac{N}{M}} \right\rfloor",
    ),
    FlashcardItem(
        id="fc-qsvt-concept",
        track_id="spec-algorithms",
        lesson_id="algo-qsvt-frontier",
        tags=["qsvt", "block-encoding"],
        front=BiText(
            es="¿Qué dos ingredientes combinan QSP y QSVT para aplicar polinomios P(A) sobre matrices no unitarias?",
            en="Which two ingredients combine in QSP/QSVT to apply matrix polynomials P(A) to non-unitary matrices?",
        ),
        back=BiText(
            es="1) Block-encoding de A/α en el bloque superior de una unitaria U_A; 2) Secuencia de rotaciones de fase e^{iφ_k Z} en un qubit auxiliar.",
            en="1) Block-encoding A/α inside a larger unitary U_A; 2) Programmable phase rotations e^{iφ_k Z} on a single ancilla qubit.",
        ),
    ),

    # Spec 2: Hardware (3 cards)
    FlashcardItem(
        id="fc-transmon-anharm",
        track_id="spec-hardware",
        lesson_id="hw-superconducting",
        tags=["superconducting", "josephson"],
        front=BiText(
            es="¿Por qué es indispensable la unión Josephson en un qubit superconductor transmon?",
            en="Why is a Josephson junction indispensable in a superconducting transmon qubit?",
        ),
        back=BiText(
            es="Proporciona inductancia no lineal (cos φ) generando anarmonicidad ω₀₁ ≠ ω₁₂ para controlar |0⟩↔|1⟩ sin excitar |2⟩.",
            en="Provides nonlinear inductance (-E_J cos φ) yielding anharmonic spacing ω₀₁ ≠ ω₁₂ so pulses address |0⟩↔|1⟩ selectively.",
        ),
    ),
    FlashcardItem(
        id="fc-rydberg-qccd",
        track_id="spec-hardware",
        lesson_id="hw-ions-atoms-frontier",
        tags=["neutral-atoms", "trapped-ions"],
        front=BiText(
            es="¿Qué ventaja estructural comparten átomos neutros (pinzas ópticas) e iones atrapados (QCCD) para QEC?",
            en="What structural advantage do neutral atoms (tweezers) and trapped ions (QCCD) share for QEC?",
        ),
        back=BiText(
            es="Conectividad dinámica no local por transporte físico coherente de átomos/iones, ideal para códigos qLDPC y puertas transversales.",
            en="Dynamic non-local connectivity via coherent physical shuttling, ideal for qLDPC parity checks and transversal logical gates.",
        ),
    ),
    FlashcardItem(
        id="fc-silicon-photonics",
        track_id="spec-hardware",
        lesson_id="hw-ions-atoms-frontier",
        tags=["silicon-spin", "photonics"],
        front=BiText(
            es="¿Cuál es el cuello de botella dominante en computación cuántica fotónica frente a espines en silicio?",
            en="What is the dominant bottleneck in photonic QC vs. silicon spin qubits?",
        ),
        back=BiText(
            es="Fotónica: pérdida óptica de fotones y multiplexación de fusión probabilística. Silicio: desorden atómico de valles y cableado denso a ~100 nm.",
            en="Photonics: photon insertion loss and fusion multiplexing overhead. Silicon spins: atomic valley splitting disorder and ~100 nm fan-out wiring.",
        ),
    ),

    # Spec 3: QEC & FTQC (4 cards)
    FlashcardItem(
        id="fc-qec-distance",
        track_id="spec-qec",
        lesson_id="qec-stabilizers-basics",
        tags=["qec", "stabilizers"],
        front=BiText(
            es="En un código cuántico [[n, k, d]], ¿qué significa cada parámetro y cuántos errores corrige?",
            en="In an [[n, k, d]] quantum code, what does each integer mean and how many errors can it correct?",
        ),
        back=BiText(
            es="n qubits físicos codifican k qubits lógicos con distancia d, garantizando corregir hasta t = ⌊(d−1)/2⌋ errores arbitrarios de un qubit.",
            en="n physical qubits encode k logical qubits at distance d, deterministically correcting up to t = ⌊(d−1)/2⌋ single-qubit errors.",
        ),
        back_tex=r"t = \left\lfloor \frac{d - 1}{2} \right\rfloor",
    ),
    FlashcardItem(
        id="fc-surface-threshold",
        track_id="spec-qec",
        lesson_id="qec-surface-threshold",
        tags=["surface-code", "threshold"],
        front=BiText(
            es="¿Qué demostró el procesador Willow en el régimen below-threshold del Surface Code?",
            en="What did Google's Willow demonstrate in the below-threshold Surface Code regime?",
        ),
        back=BiText(
            es="Cuando p < p_th, incrementar la distancia d=3→5→7 redujo el error lógico por ciclo exponencialmente por un factor Λ ≈ 2.14 en cada salto.",
            en="With physical noise below threshold (p < p_th), scaling d=3→5→7 exponentially suppressed logical error per cycle by Λ ≈ 2.14 per step.",
        ),
        back_tex=r"\varepsilon_L \propto \Lambda^{-d/2}, \quad \Lambda \approx 2.14 > 1",
    ),
    FlashcardItem(
        id="fc-qldpc-gross",
        track_id="spec-qec",
        lesson_id="qec-qldpc-frontier",
        tags=["qldpc", "gross-code"],
        front=BiText(
            es="¿Por qué el código qLDPC Gross Code [[144, 12, 12]] supera en eficiencia al Surface Code?",
            en="Why does the qLDPC Gross Code [[144, 12, 12]] beat Surface Code qubit overhead?",
        ),
        back=BiText(
            es="Codifica 12 qubits lógicos con distancia 12 usando 288 qubits físicos totales (datos + chequeos), logrando ~10× menos sobrecarga que parches de Surface Code.",
            en="Stores 12 distance-12 logical qubits in 288 total physical qubits (data + checks), cutting physical qubit overhead by roughly 10×.",
        ),
    ),
    FlashcardItem(
        id="fc-eastin-knill",
        track_id="spec-qec",
        lesson_id="qec-qldpc-frontier",
        tags=["magic-states", "eastin-knill"],
        front=BiText(
            es="¿Qué prohíbe el Teorema Eastin–Knill y cómo se supera con Magic State Cultivation?",
            en="What does the Eastin–Knill Theorem forbid and how does Magic State Cultivation solve it?",
        ),
        back=BiText(
            es="Prohíbe que un código QEC tenga un conjunto universal de puertas todas transversales. Se inyectan estados mágicos |T⟩ cultivados a bajo costo para ejecutar puertas no-Clifford T.",
            en="Forbids any QEC code from having a universal all-transversal gate set. Low-overhead cultivated magic states |T⟩ inject non-Clifford T gates.",
        ),
    ),

    # Spec 4: Software & Error Mitigation (3 cards)
    FlashcardItem(
        id="fc-gottesman-knill",
        track_id="spec-software",
        lesson_id="sw-compilation-routing",
        tags=["clifford", "gottesman-knill"],
        front=BiText(
            es="¿Qué establece el Teorema de Gottesman–Knill sobre los circuitos con solo puertas Clifford?",
            en="What does the Gottesman–Knill Theorem state about Clifford-only quantum circuits?",
        ),
        back=BiText(
            es="Cualquier circuito preparado en base computacional usando solo {H, S, CNOT} y mediciones de Pauli es simulable clásicamente en tiempo polinomial (como hace Stim).",
            en="Any circuit starting in computational basis with {H, S, CNOT} and Pauli measurements is classically simulable in polynomial time (powering Stim).",
        ),
    ),
    FlashcardItem(
        id="fc-swap-cost",
        track_id="spec-software",
        lesson_id="sw-compilation-routing",
        tags=["routing", "sabre"],
        front=BiText(
            es="¿Cuántas puertas CNOT cuesta una puerta SWAP lógica insertada por el enrutador SABRE?",
            en="How many CNOT gates does one logical SWAP inserted by SABRE cost?",
        ),
        back=BiText(
            es="Exactamente 3 puertas CNOT alternadas, por lo que minimizar SWAPs en chips de conectividad limitada (heavy-hex) es vital.",
            en="Exactly 3 alternating CNOT gates, making qubit layout & SWAP minimization crucial on constrained topologies.",
        ),
    ),
    FlashcardItem(
        id="fc-zne-pec",
        track_id="spec-software",
        lesson_id="sw-mitigation-hpc",
        tags=["zne", "pec", "mitigation"],
        front=BiText(
            es="¿En qué se diferencian ZNE (Zero-Noise Extrapolation) y PEC (Probabilistic Error Cancellation)?",
            en="How do ZNE (Zero-Noise Extrapolation) and PEC (Probabilistic Error Cancellation) differ?",
        ),
        back=BiText(
            es="ZNE escala el ruido (plegado G·G†·G) y extrapola a λ→0 (más barato, puede tener sesgo residual). PEC muestrea el inverso exacto del ruido aprendido (sin sesgo, costo γ^{2N}).",
            en="ZNE scales noise via gate folding and extrapolates to λ→0 (low cost, residual bias). PEC samples the learned inverse noise channel (unbiased, γ^{2N} shot cost).",
        ),
    ),

    # Spec 5: Chemistry & Simulation (2 cards)
    FlashcardItem(
        id="fc-jw-vs-bk",
        track_id="spec-chemistry",
        lesson_id="chem-fermion-mappings",
        tags=["chemistry", "jordan-wigner", "bravyi-kitaev"],
        front=BiText(
            es="Compara la localidad de operadores Pauli entre Jordan–Wigner y Bravyi–Kitaev para N orbitales.",
            en="Compare Pauli operator locality between Jordan–Wigner and Bravyi–Kitaev across N orbitals.",
        ),
        back=BiText(
            es="Jordan–Wigner almacena ocupación local y paridad no local: peso O(N). Bravyi–Kitaev balancea ambos en un árbol binario: peso O(log N).",
            en="Jordan–Wigner stores occupation locally and parity non-locally: O(N) weight. Bravyi–Kitaev balances both in a binary tree: O(log N) weight.",
        ),
    ),
    FlashcardItem(
        id="fc-sqd-chemistry",
        track_id="spec-chemistry",
        lesson_id="chem-vqe-sqd",
        tags=["sqd", "vqe", "hpc"],
        front=BiText(
            es="¿Cómo resuelve SQD (Sample-Based Quantum Diagonalization) el cuello de botella de medición de VQE?",
            en="How does Sample-Based Quantum Diagonalization (SQD) bypass VQE's measurement bottleneck?",
        ),
        back=BiText(
            es="Muestrea configuraciones electrónicas en la base Z desde la QPU, recupera simetrías de partículas y diagonaliza el subespacio exacto en supercomputadores HPC.",
            en="Samples electronic configurations purely in the computational Z-basis on QPU, recovers particle symmetries, and diagonalizes the subspace on HPC.",
        ),
    ),

    # Spec 6: Crypto, PQC & Networks (2 cards)
    FlashcardItem(
        id="fc-bb84-qber",
        track_id="spec-crypto",
        lesson_id="crypto-threat-qkd",
        tags=["bb84", "qkd"],
        front=BiText(
            es="¿Qué QBER introducirá un espía (Eve) que intercepte y reenvíe todos los fotones en BB84 ideal?",
            en="What QBER does an intercept-and-resend eavesdropper (Eve) introduce in ideal BB84?",
        ),
        back=BiText(
            es="25%: Eve elige base equivocada el 50% de veces, aleatorizando el bit leído por Bob en el 50% de esos casos (0.5 × 0.5 = 0.25).",
            en="25%: Eve picks the wrong basis 50% of the time, causing a 50% bit flip upon Bob's matching readout (0.5 × 0.5 = 0.25).",
        ),
    ),
    FlashcardItem(
        id="fc-nist-pqc",
        track_id="spec-crypto",
        lesson_id="crypto-nist-pqc-networks",
        tags=["nist", "pqc"],
        front=BiText(
            es="Nombra los 3 estándares principales NIST PQC (FIPS 203, 204, 205) y sus usos.",
            en="Name the 3 core NIST PQC standards (FIPS 203, 204, 205) and their roles.",
        ),
        back=BiText(
            es="FIPS 203 ML-KEM (encapsulación de claves, retículos), FIPS 204 ML-DSA (firmas digitales, retículos) y FIPS 205 SLH-DSA (firmas sin estado basadas en hash).",
            en="FIPS 203 ML-KEM (lattice key encapsulation), FIPS 204 ML-DSA (lattice signatures), and FIPS 205 SLH-DSA (stateless hash-based signatures).",
        ),
    ),

    # Spec 7: QML & Optimization (2 cards)
    FlashcardItem(
        id="fc-param-shift",
        track_id="spec-qml",
        lesson_id="qml-pqc-kernels-shift",
        tags=["qml", "parameter-shift"],
        front=BiText(
            es="Escribe la fórmula exacta de la regla Parameter-Shift para puertas generadas por Pauli e^{-i θ P / 2}.",
            en="State the exact Parameter-Shift Rule formula for Pauli-generated gates e^{-i θ P / 2}.",
        ),
        back=BiText(
            es="Se evalúa el mismo circuito desplazado en ±π/2 y se toma la mitad de la diferencia, evitando amplificar ruido de disparo con pasos Δθ diminutos.",
            en="Evaluate the same circuit at θ ± π/2 and take half the difference, avoiding shot-noise blow-up from tiny finite differences.",
        ),
        back_tex=r"\frac{\partial \langle H \rangle}{\partial \theta} = \frac{1}{2}\left[\langle H \rangle_{\theta + \pi/2} - \langle H \rangle_{\theta - \pi/2}\right]",
    ),
    FlashcardItem(
        id="fc-barren-plateaus",
        track_id="spec-qml",
        lesson_id="qml-barren-qaoa",
        tags=["barren-plateaus", "qml"],
        front=BiText(
            es="¿Qué causa los Barren Plateaus y cuál es su escalado en el número de qubits n?",
            en="What causes Barren Plateaus and how do gradients scale with qubit count n?",
        ),
        back=BiText(
            es="Ansätze demasiado expresivos (2-diseños), observables globales, exceso de entrelazamiento o ruido hacen que la varianza del gradiente caiga como O(2⁻ⁿ).",
            en="Overly expressive ansätze, global observables, excess entanglement, or noise collapse gradient variance exponentially as O(2⁻ⁿ).",
        ),
        back_tex=r"\operatorname{Var}\!\left[\frac{\partial C}{\partial \theta_k}\right] \in O(2^{-n})",
    ),
]

from app.practice.flashcards_extended import EXTENDED_FLASHCARDS  # noqa: E402

FLASHCARDS.extend(EXTENDED_FLASHCARDS)
