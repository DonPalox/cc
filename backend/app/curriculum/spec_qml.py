"""Specialization 7: Quantum Machine Learning (QML) & Combinatorial Optimization."""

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

SPEC_QML_TRACK = Track(
    id="spec-qml",
    category="specialization",
    phase_order=9,
    title=BiText(
        es="7 · Quantum Machine Learning (QML) y Optimización",
        en="7 · Quantum Machine Learning (QML) & Optimization",
    ),
    subtitle=BiText(
        es="Circuitos parametrizados (PQC), Regla Parameter-Shift, Kernels Cuánticos, Barren Plateaus y QAOA",
        en="Parameterized Circuits (PQC), Parameter-Shift Rule, Quantum Kernels, Barren Plateaus & QAOA",
    ),
    description=BiText(
        es="Rigor científico en QML y optimización combinatoria: cómo entrenar circuitos, calcular gradientes exactos en hardware, evitar mesetas estériles (barren plateaus) y resolver MaxCut con QAOA.",
        en="Scientific rigor in QML and combinatorial optimization: training variational circuits, exact parameter-shift gradients, diagnosing barren plateaus, and running QAOA.",
    ),
    badge="QML / OPT",
    color_token="indigo",
    prerequisites=["core-programming"],
    lessons=[
        Lesson(
            id="qml-pqc-kernels-shift",
            track_id="spec-qml",
            order=1,
            title=BiText(
                es="Circuitos Parametrizados, Data Re-Uploading, Kernels Cuánticos y Parameter-Shift",
                en="Parameterized Circuits, Data Re-Uploading, Quantum Kernels & Parameter-Shift",
            ),
            summary=BiText(
                es="Capítulo universitario: descomposición unitaria de PQCs, derivación exacta de la regla Parameter-Shift, teorema espectral de Fourier por data re-uploading, teoría RKHS de kernels cuánticos, concentración exponencial y QCBMs.",
                en="University chapter: unitary PQC decomposition, exact Parameter-Shift derivation, Fourier spectral theorem via data re-uploading, RKHS quantum kernel theory, exponential concentration, and QCBMs.",
            ),
            difficulty="intermediate",
            estimated_minutes=60,
            prerequisites=["prog-qiskit2-primitives"],
            learning_objectives=[
                BiText(
                    es="Derivar analíticamente la regla Parameter-Shift ∂f/∂θ = (f(θ+π/2) − f(θ−π/2))/2 y compararla en varianza de shots frente a diferencias finitas.",
                    en="Derive the exact Parameter-Shift Rule ∂f/∂θ = (f(θ+π/2) − f(θ−π/2))/2 and compare its shot variance against finite differences.",
                ),
                BiText(
                    es="Caracterizar el espectro de frecuencias de Fourier accesible en modelos de data re-uploading en función de la profundidad L y el espectro del generador.",
                    en="Characterize the accessible Fourier frequency spectrum of data re-uploading models in terms of layer depth L and generator eigenvalues.",
                ),
                BiText(
                    es="Formular kernels cuánticos de fidelidad y proyectados en espacios RKHS, diagnosticando la concentración exponencial O(2^{-n}).",
                    en="Formulate fidelity and projected quantum kernels in RKHS settings while diagnosing O(2^{-n}) exponential concentration.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Arquitectura de PQCs, Codificación de Datos y Regla Parameter-Shift",
                        en="1. PQC Architecture, Feature Encodings & the Parameter-Shift Rule",
                    ),
                    body=BiText(
                        es=(
                            "Un **Circuito Cuántico Parametrizado (PQC)** define un modelo predictivo cuántico-clásico evaluando el valor esperado de un observable hermítico $M$ sobre un estado dependiente de datos $\\vec{x} \\in \\mathbb{R}^d$ y pesos entrenables $\\vec{\\theta} \\in \\mathbb{R}^M$:\n\n"
                            "$$f_{\\vec{\\theta}}(\\vec{x}) = \\langle 0|^{\\otimes n} U^\\dagger(\\vec{x}, \\vec{\\theta}) M U(\\vec{x}, \\vec{\\theta}) |0\\rangle^{\\otimes n}, \\qquad U(\\vec{x}, \\vec{\\theta}) = W_{L+1}(\\vec{\\theta}_{L+1}) \\prod_{l=1}^{L} S_l(\\vec{x}) W_l(\\vec{\\theta}_l)$$\n\n"
                            "En esta descomposición alternan bloques variacionales $W_l(\\vec{\\theta}_l)$ (rotaciones locales $R_x, R_y, R_z$ y entrelazadores fijos CNOT o CZ) y operadores de codificación $S_l(\\vec{x})$. La elección del mapa de características determina tanto la capacidad inductiva como el costo en circuito:\n"
                            "* **Codificación angular (*angle encoding*)**: aplica rotaciones paralelas $R_\\alpha(x_j)$ sobre $n = d$ qubits en profundidad $O(1)$, preservando circuitos superficiales compatibles con hardware ruidoso NISQ y produciendo estados producto separables antes de los bloques entrelazadores.\n"
                            "* **Mapas entrelazados tipo Pauli (`ZZFeatureMap`)**: incorporan términos bilineales $\\exp(i(\\pi - x_i)(\\pi - x_j) Z_i Z_j)$ junto con rotaciones diagonales de un qubit en circuitos IQP (*Instantaneous Quantum Polynomial*), generando correlaciones de orden superior cuya estimación de amplitudes se conjetura difícil de simular clásicamente cuando se iteran varias capas.\n"
                            "* **Codificación en amplitudes (*amplitude encoding*)**: empaqueta $2^n$ entradas normalizadas en $n$ qubits, logrando compresión logarítmica en espacio, pero la preparación genérica mediante árboles de rotaciones controladas exige profundidad exponencial $O(2^n)$ salvo datos altamente estructurados.\n\n"
                            "**Por qué falla la retropropagación clásica en una QPU:** en aprendizaje profundo clásico, *reverse-mode automatic differentiation* guarda activaciones intermedias en memoria RAM para evaluar el gradiente completo en $O(1)$ pasadas hacia atrás. En un procesador cuántico físico, el teorema de no-clonación prohíbe duplicar estados coherentes intermedios sin perturbarlos y cualquier medición intermedia colapsa la superposición. Aunque existen circuitos auxiliares basados en interferometría (como el *Hadamard test* con $n+1$ qubits y versiones controladas de cada puerta del circuito), su sobrecarga en profundidad de compuertas de dos qubits multiplica las tasas de error en dispositivos NISQ.\n\n"
                            "**Solución nativa de hardware: la regla Parameter-Shift.** Cuando un parámetro $\\theta_j$ entra únicamente mediante una puerta generada por un operador hermítico involutivo $G_j$ con dos autovalores $\\pm 1$ ($G_j^2 = I$, caso de cualquier cadena de Pauli), es decir $U_j(\\theta_j) = \\exp(-i \\frac{\\theta_j}{2} G_j)$, la función $f(\\theta_j)$ es exactamente un armónico trigonométrico de grado 1. Evaluando el mismo circuito sin ancillas adicionales en $\\theta_j \\pm \\frac{\\pi}{2}$, obtenemos el gradiente analítico exacto:\n\n"
                            "$$\\frac{\\partial f}{\\partial \\theta_j} = \\frac{1}{2}\\left[f\\left(\\theta_j + \\frac{\\pi}{2}\\right) - f\\left(\\theta_j - \\frac{\\pi}{2}\\right)\\right]$$\n\n"
                            "Frente a diferencias finitas centradas $[f(\\theta+\\delta)-f(\\theta-\\delta)]/(2\\delta)$ con $\\delta \\ll 1$, donde la varianza de muestreo por $N$ *shots* explota como $\\frac{\\sigma_+^2 + \\sigma_-^2}{4\\delta^2 N}$, el desplazamiento macroscópico $\\delta = \\pi/2$ elimina simultáneamente el sesgo de truncamiento de Taylor y la amplificación $1/\\delta^2$ del ruido estadístico de *shots*."
                        ),
                        en=(
                            "A **Parameterized Quantum Circuit (PQC)** defines a hybrid predictive model by evaluating the expectation value of a Hermitian observable $M$ on a state parameterized by input features $\\vec{x} \\in \\mathbb{R}^d$ and trainable weights $\\vec{\\theta} \\in \\mathbb{R}^M$:\n\n"
                            "$$f_{\\vec{\\theta}}(\\vec{x}) = \\langle 0|^{\\otimes n} U^\\dagger(\\vec{x}, \\vec{\\theta}) M U(\\vec{x}, \\vec{\\theta}) |0\\rangle^{\\otimes n}, \\qquad U(\\vec{x}, \\vec{\\theta}) = W_{L+1}(\\vec{\\theta}_{L+1}) \\prod_{l=1}^{L} S_l(\\vec{x}) W_l(\\vec{\\theta}_l)$$\n\n"
                            "This layered structure alternates trainable variational blocks $W_l(\\vec{\\theta}_l)$ (single-qubit rotations $R_x, R_y, R_z$ plus fixed CNOT or CZ entanglers) with data-encoding unitaries $S_l(\\vec{x})$. Choosing the feature encoding governs both inductive bias and circuit depth:\n"
                            "* **Angle encoding**: applies parallel single-qubit rotations $R_\\alpha(x_j)$ across $n = d$ qubits at $O(1)$ gate depth, producing separable product states prior to entangling layers while keeping circuits shallow for NISQ processors.\n"
                            "* **Entangled Pauli feature maps (`ZZFeatureMap`)**: insert two-qubit phase couplings $\\exp(i(\\pi - x_i)(\\pi - x_j) Z_i Z_j)$ alongside single-qubit diagonal phases in IQP-style circuits, generating higher-order feature correlations conjectured to resist efficient classical simulation across multiple repetitions.\n"
                            "* **Amplitude encoding**: packs $2^n$ normalized entries into $n$ qubits for exponential register compression, yet arbitrary state preparation via uniformly controlled rotations demands $O(2^n)$ two-qubit gates unless the data exhibits strong structure.\n\n"
                            "**Why classical backpropagation fails on physical QPUs:** standard reverse-mode automatic differentiation caches intermediate activations in memory to evaluate all parameter derivatives in $O(1)$ backward passes. On a physical quantum processor, the no-cloning theorem forbids copying coherent intermediate states, and projective readout collapses superposition. While interferometric gradient circuits such as the Hadamard test exist, they require an extra coherent ancilla and controlled versions of every circuit gate, inflating transpiled depth and two-qubit error rates.\n\n"
                            "**Hardware-native solution: the Parameter-Shift Rule.** Whenever parameter $\\theta_j$ enters through a unitary generated by an involutory Hermitian operator $G_j$ with two eigenvalues $\\pm 1$ ($G_j^2 = I$, covering every single- or multi-qubit Pauli string), $U_j(\\theta_j) = \\exp(-i \\frac{\\theta_j}{2} G_j)$, the expectation $f(\\theta_j)$ is strictly a first-harmonic trigonometric polynomial. Evaluating the unmodified circuit without ancillas at $\\theta_j \\pm \\frac{\\pi}{2}$ yields the exact analytical derivative:\n\n"
                            "$$\\frac{\\partial f}{\\partial \\theta_j} = \\frac{1}{2}\\left[f\\left(\\theta_j + \\frac{\\pi}{2}\\right) - f\\left(\\theta_j - \\frac{\\pi}{2}\\right)\\right]$$\n\n"
                            "Compared with centered finite differences $[f(\\theta+\\delta)-f(\\theta-\\delta)]/(2\\delta)$ at small $\\delta \\ll 1$, whose finite-shot sampling variance blows up as $\\frac{\\sigma_+^2 + \\sigma_-^2}{4\\delta^2 N}$, the macroscopic shift $\\delta = \\pi/2$ eliminates both Taylor truncation bias and the $1/\\delta^2$ shot-noise amplification."
                        ),
                    ),
                    equations=[
                        r"\frac{\partial \langle H \rangle}{\partial \theta} = \frac{1}{2}\left[\langle H \rangle_{\theta + \pi/2} - \langle H \rangle_{\theta - \pi/2}\right], \quad \kappa(x, x') = |\langle 0 | U_\phi^\dagger(x) U_\phi(x') | 0 \rangle|^2",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Regla Parameter-Shift de 2 Puntos y Extensión Multi-Espectral",
                            en="Formal Proof · Exact 2-Point Parameter-Shift Rule & Multi-Eigenvalue Extension",
                        ),
                        summary=BiText(
                            es="Derivación algebraica desde la exponencial de un generador de Pauli G²=I hasta el espectro generalizado de frecuencias.",
                            en="Algebraic derivation from Pauli-generator exponentials G²=I to generalized multi-gap shift spectra.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="Paso 1 · Descomposición trigonométrica del generador involutivo",
                                    en="Step 1 · Trigonometric expansion of an involutory generator",
                                ),
                                explanation=BiText(
                                    es="Sea U(θ) = exp(-i θ G / 2) con G hermítico y G² = I. Al expandir la serie de Taylor y agrupar potencias pares (G^{2k}=I) e impares (G^{2k+1}=G), la unitaria se vuelve exacta en dos términos.",
                                    en="Let U(θ) = exp(-i θ G / 2) with Hermitian G obeying G² = I. Grouping even powers (G^{2k}=I) and odd powers (G^{2k+1}=G) in the Taylor series yields an exact two-term form.",
                                ),
                                equation=r"U(\theta) = \cos\left(\frac{\theta}{2}\right) I - i \sin\left(\frac{\theta}{2}\right) G",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 2 · Estructura de primer armónico del valor esperado",
                                    en="Step 2 · First-harmonic structure of the expectation value",
                                ),
                                explanation=BiText(
                                    es="Absorbiendo las unitarias anteriores y posteriores en |ψ₀⟩ y en el observable efectivo M_eff, evaluamos f(θ) = ⟨ψ₀| U†(θ) M_eff U(θ) |ψ₀⟩ y aplicamos las identidades cos²(θ/2)=(1+cos θ)/2, sin²(θ/2)=(1-cos θ)/2 y 2 sin(θ/2)cos(θ/2)=sin θ.",
                                    en="Absorbing preceding and trailing gates into |ψ₀⟩ and effective observable M_eff, expand f(θ) = ⟨ψ₀| U†(θ) M_eff U(θ) |ψ₀⟩ using half-angle identities to isolate pure harmonics.",
                                ),
                                equation=r"f(\theta) = A + B\cos\theta + C\sin\theta, \quad A = \frac{\langle M_{\text{eff}}\rangle + \langle G M_{\text{eff}} G\rangle}{2},\; B = \frac{\langle M_{\text{eff}}\rangle - \langle G M_{\text{eff}} G\rangle}{2},\; C = \frac{i\langle [G, M_{\text{eff}}]\rangle}{2}",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 3 · Cancelación exacta mediante desplazamientos ±π/2",
                                    en="Step 3 · Exact cancellation via symmetric ±π/2 shifts",
                                ),
                                explanation=BiText(
                                    es="Derivando f(θ) obtenemos f'(θ) = -B sin θ + C cos θ. Al evaluar f(θ ± π/2) usamos cos(θ ± π/2) = ∓sin θ y sin(θ ± π/2) = ±cos θ, de modo que la constante A se cancela y emerge exactamente f'(θ).",
                                    en="Differentiating gives f'(θ) = -B sin θ + C cos θ. Evaluating f(θ ± π/2) with cos(θ ± π/2) = ∓sin θ and sin(θ ± π/2) = ±cos θ cancels A and recovers f'(θ) identically.",
                                ),
                                equation=r"\frac{f(\theta + \pi/2) - f(\theta - \pi/2)}{2} = \frac{(-2B\sin\theta + 2C\cos\theta)}{2} = -B\sin\theta + C\cos\theta = f'(\theta)",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 4 · Regla generalizada multi-frecuencia y ventaja en varianza",
                                    en="Step 4 · Generalized multi-frequency shift & shot-variance advantage",
                                ),
                                explanation=BiText(
                                    es="Si G posee R diferencias espectrales positivas {Ω_k} distintas (ej. generadores de Ising o parámetro compartido en K puertas), f(θ) contiene K armónicos y requiere una regla generalizada de 2K desplazamientos (Wierichs et al., 2022). En ambos casos la varianza con N shots escala como O(1/N) sin el factor 1/(4 δ²) de diferencias finitas.",
                                    en="If G has R distinct positive spectral gaps {Ω_k} (e.g., Ising generators or shared weights across K gates), f(θ) spans K harmonics and requires a 2K-point generalized shift rule (Wierichs et al., 2022). Shot variance remains O(1/N) without the 1/(4 δ²) finite-difference blowup.",
                                ),
                                equation=r"\operatorname{Var}(\hat{g}_{\text{PS}}) = \frac{\sigma_+^2 + \sigma_-^2}{4 N} \ll \frac{\sigma_+^2 + \sigma_-^2}{4 \delta^2 N} = \operatorname{Var}(\hat{g}_{\text{FD}})",
                            ),
                        ],
                        takeaway=BiText(
                            es="La regla Parameter-Shift no es una aproximación numérica sino una identidad trigonométrica exacta sobre el espectro del generador, manteniendo varianza mínima O(1/N) en hardware.",
                            en="Parameter-Shift is not a finite-step approximation but an exact trigonometric identity over generator eigenvalues, preserving minimal O(1/N) shot variance on hardware.",
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-ps-identity",
                        prompt=BiText(
                            es="Comprueba antes de seguir: aplicamos Ry(θ) sobre |0⟩ y medimos Z = |0⟩⟨0| − |1⟩⟨1|, cuyo valor esperado exacto es ⟨Z⟩(θ) = cos(θ). Si evalúas la regla Parameter-Shift ½[cos(θ+π/2) − cos(θ−π/2)], ¿qué derivada exacta obtienes?",
                            en="Quick Check: apply Ry(θ) to |0⟩ and measure ⟨Z⟩(θ) = cos(θ). What exact derivative does the Parameter-Shift formula ½[cos(θ+π/2) − cos(θ−π/2)] return?",
                        ),
                        options=[
                            BiText(
                                es="+cos(θ) invariante como autoestado periódico simétrico tras rotación completa",
                                en="+cos(θ) unchanged as a periodic symmetric eigenstate under full rotation",
                            ),
                            BiText(
                                es="0 siempre al cancelarse desplazamientos opuestos simétricos alrededor de θ",
                                en="0 identically as symmetric opposing step shifts cancel around angle θ",
                            ),
                            BiText(
                                es="−sin(θ) exacto para todo θ sin aproximación de paso",
                                en="−sin(θ) identically exact for all θ without step limits",
                            ),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="cos(θ + π/2) = −sin(θ) y cos(θ − π/2) = +sin(θ). Luego ½(−sin(θ) − sin(θ)) = −sin(θ) = d/dθ cos(θ) idénticamente.",
                            en="By trig identities ½(−sin(θ) − sin(θ)) = −sin(θ) = d/dθ cos(θ) identically without taking Δθ → 0.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Modelos Cuánticos de Fourier y Aproximación Universal por Data Re-Uploading",
                        en="2. Quantum Fourier Models & Universal Approximation via Data Re-Uploading",
                    ),
                    body=BiText(
                        es=(
                            "Una perspectiva unificadora debida a Schuld, Sweke y Meyer (2021) demuestra que todo modelo variacional lineal en una característica escalar $x$ codificada mediante generadores diagonales $S(x) = \\exp(-i x H_{\\text{enc}})$ se expresa exactamente como una **serie trigonométrica truncada de Fourier**:\n\n"
                            "$$f_{\\vec{\\theta}}(x) = \\sum_{\\omega \\in \\Omega} c_\\omega(\\vec{\\theta}) e^{i \\omega x}, \\qquad \\Omega = \\left\\{\\Lambda_{\\mathbf{j}} - \\Lambda_{\\mathbf{k}} \\;:\\; \\mathbf{j}, \\mathbf{k} \\in \\text{espectro conjunto}\\right\\}$$\n\n"
                            "Aquí $\\Omega$ depende exclusivamente de las diferencias entre autovalores de la suma de generadores de codificación $H_{\\text{enc}}$ a lo largo de todo el circuito, mientras que los coeficientes complejos cumplen la simetría hermítica $c_\\omega(\\vec{\\theta}) = c_{-\\omega}^*(\\vec{\\theta})$ (garantizando valores esperados reales) y quedan determinados por los bloques variacionales $W_l(\\vec{\\theta}_l)$ y el observable final $M$. Para entradas vectoriales $\\vec{x} \\in \\mathbb{R}^d$, el modelo se generaliza directamente a una serie de Fourier multidimensional $f_{\\vec{\\theta}}(\\vec{x}) = \\sum_{\\vec{\\omega} \\in \\Omega} c_{\\vec{\\omega}}(\\vec{\\theta}) e^{i \\vec{\\omega} \\cdot \\vec{x}}$.\n\n"
                            "**Consecuencia para arquitecturas de 1 y pocos qubits:**\n"
                            "* Si codificamos $x$ una sola vez mediante $R_z(x) = \\exp(-i \\frac{x}{2} Z)$ (autovalores $\\pm 1/2$), las diferencias posibles son únicamente $\\{-1, 0, +1\\}$: el modelo solo puede representar funciones de la forma $a_0 + a_1 \\cos(x) + b_1 \\sin(x)$, sin importar cuán profundas sean las capas entrenables antes o después.\n"
                            "* Al repetir la puerta de codificación $L$ veces intercalando unitarias entrenables $W_l(\\vec{\\theta}_l)$ (**data re-uploading**, Pérez-Salinas et al., 2020), las fases se suman en las trayectorias de interferencia de forma equivalente a disponer $L$ generadores en paralelo. El espectro accesible se expande linealmente a $\\Omega = \\{-L, -(L-1), \\dots, 0, \\dots, +L\\}$, dando exactamente $2L + 1$ frecuencias distintas.\n"
                            "* De forma dual, utilizar $n$ qubits en paralelo con codificación $R_z(x)^{\\otimes n}$ también alcanza $\\Omega = \\{-n, \\dots, +n\\}$, mostrando que el *data re-uploading* intercambia directamente ancho espacial en qubits por profundidad temporal en un único registro coherente.\n\n"
                            "**Capacidad frente a ancho de banda y alias de Nyquist:** generar un espectro amplio $\\Omega$ es condición necesaria, pero no suficiente, para aproximar cualquier función continua periódica. Se requiere además que el ansatz variacional $W_l(\\vec{\\theta}_l)$ sea suficientemente expresivo para modular de manera independiente todos los coeficientes $c_\\omega(\\vec{\\theta})$ sin colapsar en redundancias algebraicas. Por último, dado que el modelo es estrictamente $2\\pi$-periódico cuando los generadores tienen separación unitaria, en datos reales no periódicos conviene reescalar $x$ al intervalo $[0, \\pi]$ o $[-1, 1]$ para evitar efectos de *aliasing* y envoltura en los bordes."
                        ),
                        en=(
                            "A unifying theorem by Schuld, Sweke, and Meyer (2021) proves that any variational quantum model encoding a scalar feature $x$ via Hermitian generators $S(x) = \\exp(-i x H_{\\text{enc}})$ computes an exact **truncated Fourier series**:\n\n"
                            "$$f_{\\vec{\\theta}}(x) = \\sum_{\\omega \\in \\Omega} c_\\omega(\\vec{\\theta}) e^{i \\omega x}, \\qquad \\Omega = \\left\\{\\Lambda_{\\mathbf{j}} - \\Lambda_{\\mathbf{k}} \\;:\\; \\mathbf{j}, \\mathbf{k} \\in \\text{joint spectrum}\\right\\}$$\n\n"
                            "Crucially, the accessible frequency spectrum $\\Omega$ is governed solely by pairwise eigenvalue differences of the summed encoding generators across the circuit, whereas the trainable blocks $W_l(\\vec{\\theta}_l)$ and observable $M$ control the complex Fourier coefficients subject to Hermitian symmetry $c_\\omega(\\vec{\\theta}) = c_{-\\omega}^*(\\vec{\\theta})$ (ensuring real-valued expectations). For multi-dimensional inputs $\\vec{x} \\in \\mathbb{R}^d$, this generalizes directly to a multivariate Fourier expansion $f_{\\vec{\\theta}}(\\vec{x}) = \\sum_{\\vec{\\omega} \\in \\Omega} c_{\\vec{\\omega}}(\\vec{\\theta}) e^{i \\vec{\\omega} \\cdot \\vec{x}}$.\n\n"
                            "**Implications for single- and few-qubit architectures:**\n"
                            "* Encoding $x$ once through $R_z(x) = \\exp(-i \\frac{x}{2} Z)$ (eigenvalues $\\pm 1/2$) yields differences $\\{-1, 0, +1\\}$ only: no matter how deep or expressive the trainable post-processing circuit is, the learned predictor remains strictly restricted to $a_0 + a_1 \\cos(x) + b_1 \\sin(x)$.\n"
                            "* Interleaving $L$ data-encoding rotations with trainable unitaries $W_l(\\vec{\\theta}_l)$ (**data re-uploading**, Pérez-Salinas et al., 2020) accumulates phases coherently across interfering trajectories, expanding the accessible spectrum linearly to $\\Omega = \\{-L, -(L-1), \\dots, 0, \\dots, +L\\}$ ($2L+1$ distinct frequencies).\n"
                            "* Equivalently, encoding $x$ across $n$ parallel qubits via $R_z(x)^{\\otimes n}$ achieves the identical bandwidth $\\Omega = \\{-n, \\dots, +n\\}$, establishing a direct space-time trade-off between physical qubit count and circuit depth.\n\n"
                            "**Coefficient expressivity vs. Nyquist aliasing:** generating a large frequency support $\\Omega$ is necessary yet insufficient for universal approximation unless the variational layers $W_l(\\vec{\\theta}_l)$ can independently modulate all Fourier coefficients $c_\\omega(\\vec{\\theta})$ without algebraic redundancies or barren plateaus. Furthermore, because unit-gap Pauli encodings yield strictly $2\\pi$-periodic predictors, practitioners working with non-periodic tabular or continuous regression data must rescale features carefully into $[0, \\pi]$ or $[-1, 1]$ so boundary wrap-around and Nyquist aliasing do not corrupt predictions outside the training interval. In multi-qubit circuits, combining parallel data-encoding wires with sequential re-uploading layers systematically expands both total harmonic count and the richness of Fourier cross-terms."
                        ),
                    ),
                    equations=[
                        r"f_{\vec{\theta}}(x) = \sum_{\omega \in \Omega} c_\omega(\vec{\theta}) e^{i \omega x}, \qquad |\Omega_{\text{1-qubit, } L \text{ capas}}| = 2L + 1 \text{ con } \omega \in \{-L, \dots, 0, \dots, +L\}",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="3. Kernels Cuánticos, Teorema del Representante y Verificación en Qiskit",
                        en="3. Quantum Kernels, Representer Theorem & Qiskit Verification",
                    ),
                    body=BiText(
                        es=(
                            "En lugar de optimizar directamente los pesos $\\vec{\\theta}$ sobre un paisaje variacional potencialmente no convexo, los **métodos de kernel cuánticos** delegan la no linealidad al mapa de características $x \\mapsto \\rho(x) = |\\Phi(x)\\rangle\\langle\\Phi(x)|$ en el espacio de operadores hermíticos $\\mathcal{B}(\\mathcal{H})$ de dimensión $4^n$ y entrenan una máquina de vectores de soporte (SVM) o regresión *ridge* clásica.\n\n"
                            "El **kernel cuántico de fidelidad** se define mediante el producto interno de Hilbert-Schmidt:\n\n"
                            "$$\\kappa(x, x') = \\operatorname{Tr}[\\rho(x)\\rho(x')] = |\\langle\\Phi(x)|\\Phi(x')\\rangle|^2 = \\left|\\langle 0|^{\\otimes n} U_\\phi^\\dagger(x) U_\\phi(x') |0\\rangle^{\\otimes n}\\right|^2$$\n\n"
                            "A diferencia del test SWAP (que requiere dos copias paralelas del registro, $2n+1$ qubits y puertas Fredkin controladas de gran profundidad), el método **compute-uncompute** prepara $U_\\phi(x')|0\\rangle^{\\otimes n}$, aplica inmediatamente $U_\\phi^\\dagger(x)$ y mide la frecuencia empírica del bitstring `'0'*n`. Así utiliza exactamente $n$ qubits y solo duplica la profundidad del mapa de características. La varianza binomial de cada estimación empírica vale $\\operatorname{Var}(\\hat{\\kappa}) = \\kappa(1 - \\kappa)/N_{\\text{shots}}$. Para $N_{\\text{data}}$ muestras, debido a que $K_{ii} = 1$ y $K_{ij} = K_{ji}$, basta evaluar los $N_{\\text{data}}(N_{\\text{data}} - 1)/2$ pares del triángulo superior estricto.\n\n"
                            "**Garantía de optimalidad global por el Teorema del Representante:** dado que $\\kappa(x, x')$ es un kernel simétrico y semidefinido positivo ($K \\succeq 0$ por el teorema de Mercer), define un Espacio de Hilbert Reproductor de Kernel (RKHS) $\\mathcal{H}_\\kappa$. Para cualquier función de pérdida convexa regularizada sobre los datos, el Teorema del Representante garantiza que el minimizador global tiene la forma exacta $f^*(x) = \\sum_{i=1}^{N_{\\text{data}}} \\alpha_i \\kappa(x_i, x)$, obtenido resolviendo un problema cuadrático convexo sin mínimos locales espurios. En la práctica, debido al ruido de muestreo finito, la matriz estimada $\\hat{K}$ puede presentar pequeños autovalores negativos; la proyección espectral o la regularización tipo *ridge* $\\hat{K} + \\lambda I$ restaura su estabilidad numérica."
                        ),
                        en=(
                            "Rather than optimizing $\\vec{\\theta}$ over a non-convex variational landscape, **quantum kernel methods** offload feature nonlinearity into the quantum embedding $x \\mapsto \\rho(x) = |\\Phi(x)\\rangle\\langle\\Phi(x)|$ inside the $4^n$-dimensional Hermitian operator space $\\mathcal{B}(\\mathcal{H})$ and train a convex classical SVM or kernel ridge regressor.\n\n"
                            "The **fidelity quantum kernel** is defined by the Hilbert-Schmidt inner product:\n\n"
                            "$$\\kappa(x, x') = \\operatorname{Tr}[\\rho(x)\\rho(x')] = |\\langle\\Phi(x)|\\Phi(x')\\rangle|^2 = \\left|\\langle 0|^{\\otimes n} U_\\phi^\\dagger(x) U_\\phi(x') |0\\rangle^{\\otimes n}\\right|^2$$\n\n"
                            "Unlike the SWAP test (which consumes $2n+1$ qubits and deep controlled-SWAP gates), the **compute-uncompute** circuit applies $U_\\phi(x')$ followed by $U_\\phi^\\dagger(x)$ on the same $n$-qubit register and estimates the return probability of bitstring `'0'*n`. Each empirical entry carries binomial sampling variance $\\operatorname{Var}(\\hat{\\kappa}) = \\kappa(1 - \\kappa)/N_{\\text{shots}}$. Because $K_{ii} = 1$ and $K_{ij} = K_{ji}$, filling an $N_{\\text{data}} \\times N_{\\text{data}}$ training Gram matrix requires only $N_{\\text{data}}(N_{\\text{data}} - 1)/2$ distinct circuits on the strict upper triangle.\n\n"
                            "**Global optimality via the Representer Theorem:** since $\\kappa(x, x')$ is symmetric and positive semidefinite ($K \\succeq 0$ by Mercer's theorem), it induces a valid Reproducing Kernel Hilbert Space (RKHS) $\\mathcal{H}_\\kappa$ in which nonlinear decision boundaries in input space correspond to linear separating hyperplanes in Hilbert operator space. For any convex regularized empirical risk functional, the Representer Theorem guarantees that the global optimum takes the linear expansion $f^*(x) = \\sum_{i=1}^{N_{\\text{data}}} \\alpha_i \\kappa(x_i, x)$, avoiding variational local traps and non-convex saddle points altogether. On noisy hardware, finite-shot perturbations can introduce tiny negative eigenvalues in $\\hat{K}$; spectral clipping (setting negative eigenvalues to zero) or ridge regularization $\\hat{K} + \\lambda I$ restores strict positive semidefiniteness and numerical conditioning for convex classical solvers."
                        ),
                    ),
                    equations=[
                        r"f^*(x) = \sum_{i=1}^{N_{\text{data}}} \alpha_i \kappa(x_i, x), \qquad K_{ij} = |\langle\Phi(x_i)|\Phi(x_j)\rangle|^2 \succeq 0",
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
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Verificación de Parameter-Shift, Espectro Fourier L=2 y Matriz Gram PSD",
                            en="Worked Example · Parameter-Shift Exactness, L=2 Fourier Spectrum & PSD Kernel Verification",
                        ),
                        problem=BiText(
                            es="Verifica numéricamente en Qiskit 2.x: (1) coincidencia exacta entre Parameter-Shift y referencia numérica en un PQC de 2 qubits, (2) aparición del armónico k=2 y nulidad de k>=3 en un modelo de 1 qubit con L=2 capas de data re-uploading, y (3) semidefinitud positiva de una matriz de Gram 4x4.",
                            en="Numerically verify in Qiskit 2.x: (1) exact match between Parameter-Shift and numerical reference on a 2-qubit PQC, (2) presence of harmonic k=2 and vanishing k>=3 in an L=2 data re-uploading 1-qubit circuit, and (3) positive semidefiniteness of a 4x4 Quantum Kernel Gram matrix.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="Paso 1 · Evaluar el gradiente Parameter-Shift en un PQC entrelazado",
                                    en="Step 1 · Evaluate Parameter-Shift gradient on an entangled PQC",
                                ),
                                explanation=BiText(
                                    es="Construimos un circuito de 2 qubits con ry(theta, 0), rz(phi, 0), cx(0, 1) y ry(0.7, 1) midiendo H = ZZ + 0.4 XI. Comparamos 0.5*(f(theta+pi/2) - f(theta-pi/2)) frente a diferencias finitas centradas con eps = 1e-6.",
                                    en="Build a 2-qubit circuit with ry(theta, 0), rz(phi, 0), cx(0, 1), and ry(0.7, 1) measuring H = ZZ + 0.4 XI. Compare 0.5*(f(theta+pi/2) - f(theta-pi/2)) against centered finite differences at eps = 1e-6.",
                                ),
                                equation=r"\hat{g}_{\text{PS}} = \frac{f(\theta_0 + \pi/2) - f(\theta_0 - \pi/2)}{2} \approx \frac{f(\theta_0 + \epsilon) - f(\theta_0 - \epsilon)}{2\epsilon}",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 2 · Extraer el espectro discreto de Fourier mediante FFT para L=2",
                                    en="Step 2 · Extract the discrete Fourier spectrum via FFT for L=2",
                                ),
                                explanation=BiText(
                                    es="Muestreamos f(x) en N=16 puntos equidistantes sobre [0, 2*pi) para 2 capas intercaladas de ry(theta_l) seguido de rz(x). La transformada rfft debe mostrar |c_2| > 0 y |c_k| = 0 para todo k >= 3.",
                                    en="Sample f(x) on N=16 equidistant points over [0, 2*pi) for L=2 interleaved ry(theta_l) and rz(x) layers. The rfft magnitude must confirm |c_2| > 0 and |c_k| = 0 for all k >= 3.",
                                ),
                                equation=r"L = 2 \implies \Omega = \{-2, -1, 0, +1, +2\}, \quad |c_k| = 0 \;\;\forall k \ge 3",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 3 · Validar la matriz de Gram K_{ij} = |⟨Φ(x_i)|Φ(x_j)⟩|²",
                                    en="Step 3 · Validate the 4x4 Kernel Gram matrix K_{ij} = |⟨Φ(x_i)|Φ(x_j)⟩|²",
                                ),
                                explanation=BiText(
                                    es="Calculamos los 4 estados de características en [0.1, 0.7, 1.4, 2.2] y verificamos que la traza vale 4.0 (diagonal unitaria) y que el autovalor mínimo λ_min(K) >= 0.",
                                    en="Compute feature states at [0.1, 0.7, 1.4, 2.2], verifying trace equals 4.0 (unit diagonal) and minimum eigenvalue satisfies λ_min(K) >= 0.",
                                ),
                                equation=r"\operatorname{Tr}(K) = 4.0, \qquad \lambda_{\min}(K) \ge 0 \implies K \succeq 0",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 4 · Interpretar la estabilidad numérica y el costo cuadrático en QPU",
                                    en="Step 4 · Interpret numerical conditioning and quadratic QPU circuit scaling",
                                ),
                                explanation=BiText(
                                    es="Confirmamos que los tres invariantes numéricos pasan con tolerancia de máquina y observamos que para N=4 muestras bastan N(N-1)/2 = 6 circuitos compute-uncompute fuera de la diagonal.",
                                    en="Confirm all three invariants hold to machine precision and note that N=4 samples require only N(N-1)/2 = 6 off-diagonal compute-uncompute circuits.",
                                ),
                                equation=r"N_{\text{circ}} = \frac{4(4-1)}{2} = 6, \qquad |\hat{g}_{\text{PS}} - \hat{g}_{\text{FD}}| < 10^{-7}",
                            ),
                        ],
                        result=BiText(
                            es="La verificación en Qiskit confirma coincidencia Parameter-Shift (< 10^-7 frente a referencia FD), truncamiento exacto de Fourier en k=2 para L=2 y positividad espectral de la matriz de Gram.",
                            en="Qiskit verification confirms Parameter-Shift agreement (< 1e-7 vs FD reference), exact Fourier cutoff at k=2 for L=2, and PSD Gram spectrum.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
                            "def eval_pqc(theta: float, phi: float) -> float:\n"
                            "    qc = QuantumCircuit(2)\n"
                            "    qc.ry(theta, 0)\n"
                            "    qc.rz(phi, 0)\n"
                            "    qc.cx(0, 1)\n"
                            "    qc.ry(0.7, 1)\n"
                            "    sv = Statevector.from_instruction(qc)\n"
                            "    obs = SparsePauliOp.from_list([('ZZ', 1.0), ('XI', 0.4)])\n"
                            "    return float(np.real(sv.expectation_value(obs)))\n\n"
                            "theta0, phi0 = 0.9, 0.5\n"
                            "eps = 1e-6\n"
                            "grad_ps = 0.5 * (eval_pqc(theta0 + math.pi / 2.0, phi0) - eval_pqc(theta0 - math.pi / 2.0, phi0))\n"
                            "grad_fd = (eval_pqc(theta0 + eps, phi0) - eval_pqc(theta0 - eps, phi0)) / (2.0 * eps)\n"
                            "assert abs(grad_ps - grad_fd) < 1e-7\n"
                            "print(f'Param-Shift grad={grad_ps:.8f}, FD ref={grad_fd:.8f}, diff={abs(grad_ps - grad_fd):.2e}')\n\n"
                            "def reupload_f(x: float, layers: int = 2) -> float:\n"
                            "    qc = QuantumCircuit(1)\n"
                            "    for idx in range(layers):\n"
                            "        qc.ry(0.4 + 0.3 * idx, 0)\n"
                            "        qc.rz(x, 0)\n"
                            "    qc.ry(0.8, 0)\n"
                            "    sv = Statevector.from_instruction(qc)\n"
                            "    return float(np.real(sv.expectation_value(SparsePauliOp('Z'))))\n\n"
                            "n_pts = 16\n"
                            "xs = np.linspace(0.0, 2.0 * math.pi, n_pts, endpoint=False)\n"
                            "vals = np.array([reupload_f(float(x), layers=2) for x in xs])\n"
                            "coeffs = np.abs(np.fft.rfft(vals)) / n_pts\n"
                            "print('Re-uploading L=2 Fourier |c_k| (k=0..4):', np.round(coeffs[:5], 5))\n"
                            "assert coeffs[2] > 1e-3 and np.max(coeffs[3:]) < 1e-12\n\n"
                            "def phi_state(x: float) -> np.ndarray:\n"
                            "    qc = QuantumCircuit(2)\n"
                            "    qc.ry(x, 0)\n"
                            "    qc.ry(2.0 * x, 1)\n"
                            "    qc.cx(0, 1)\n"
                            "    qc.rz(x * x, 1)\n"
                            "    return Statevector.from_instruction(qc).data\n\n"
                            "x_data = [0.1, 0.7, 1.4, 2.2]\n"
                            "states = [phi_state(x) for x in x_data]\n"
                            "K = np.array([[abs(np.vdot(a, b)) ** 2 for b in states] for a in states])\n"
                            "eig_min = float(np.min(np.linalg.eigvalsh(K)))\n"
                            "assert abs(np.trace(K) - len(x_data)) < 1e-12 and eig_min >= -1e-12\n"
                            "print(f'Kernel Gram diag=1.0, min_eig={eig_min:.6e}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Concentración Exponencial de Kernels, Kernels Proyectados y Costo en Shots",
                        en="4. Exponential Kernel Concentration, Projected Kernels & Shot Complexity",
                    ),
                    body=BiText(
                        es=(
                            "Aunque un kernel cuántico evita los mínimos locales del entrenamiento variacional, **no es inmune al problema de escalado exponencial**. Thanasilp et al. (Nature Communications, 2024) demostraron que los kernels de fidelidad sufren **concentración exponencial de kernel** análoga a los Barren Plateaus bajo cuatro causas principales: excesiva expresividad del mapa de características (que aproxima un 2-diseño), alto entrelazamiento de volumen entre subregistros, mediciones globales sobre todos los qubits y ruido depolarizante en hardware.\n\n"
                            "Matemáticamente, la varianza sobre pares de datos $(x, x')$ se colapsa exponencialmente con el número de qubits $n$ hacia un valor constante:\n\n"
                            "$$\\operatorname{Var}_{x, x'}\\big[\\kappa(x, x')\\big] \\le G(n) \\in O(2^{-n}) \\implies K \\approx I + O(2^{-n})$$\n\n"
                            "Cuando las entradas fuera de la diagonal caen por debajo de la precisión estadística $1/\\sqrt{N_{\\text{shots}}}$, la matriz de Gram estimada resulta indistinguible de la matriz identidad más ruido gaussiano: el clasificador memoriza únicamente los puntos exactos de entrenamiento y falla por completo al generalizar sobre datos nuevos.\n\n"
                            "**Mitigación: Kernels Cuánticos Proyectados (PQK).** En lugar de medir el solapamiento global sobre los $n$ qubits, Huang et al. (2021) propusieron proyectar el estado $\\rho(x)$ sobre sus matrices densidad reducidas locales de 1 o $k$ cuerpos $\\rho_k(x) = \\operatorname{Tr}_{\\bar{k}}[|\\Phi(x)\\rangle\\langle\\Phi(x)|]$:\n\n"
                            "$$\\kappa^{\\text{PQK}}(x, x') = \\exp\\left(-\\gamma \\sum_{k=1}^{n} \\left\\|\\rho_k(x) - \\rho_k(x')\\right\\|_F^2\\right)$$\n\n"
                            "Al depender exclusivamente de tomografías locales de bajo peso, $\\kappa^{\\text{PQK}}$ evita la concentración exponencial por medición global y solo requiere estimar $3n$ observables locales de Pauli en paralelo, calibrando el hiperparámetro de ancho de banda $\\gamma > 0$ mediante validación cruzada clásica.\n\n"
                            "**Presupuesto de circuitos en entrenamiento variacional:** para un PQC con $M$ parámetros independientes generados por Paulis y $S$ *shots* por circuito desplazado, cada paso de descenso de gradiente exige ejecutar $2 M$ circuitos distintos y $2 M S$ disparos totales en QPU. Si $M = 100$ y $S = 4096$, una sola época de 50 *mini-batches* supera $4 \\times 10^7$ *shots*, motivando optimizadores estocásticos como SPSA (que estima una dirección de gradiente con solo 2 circuitos por paso independiente de $M$)."
                        ),
                        en=(
                            "Although quantum kernels bypass non-convex variational optimization, they are **not immune to exponential scaling failures**. Thanasilp et al. (Nature Communications, 2024) proved that fidelity quantum kernels undergo **exponential kernel concentration** (the kernel analogue of barren plateaus) driven by four mechanisms: excessive feature-map expressivity approaching a 2-design, volume-law subsystem entanglement, global fidelity readout across all qubits, and hardware depolarizing noise.\n\n"
                            "Specifically, kernel variance across input pairs $(x, x')$ concentrates exponentially toward a constant baseline as qubit count $n$ grows:\n\n"
                            "$$\\operatorname{Var}_{x, x'}\\big[\\kappa(x, x')\\big] \\le G(n) \\in O(2^{-n}) \\implies K \\approx I + O(2^{-n})$$\n\n"
                            "Once off-diagonal entries drop below the finite-shot noise floor $1/\\sqrt{N_{\\text{shots}}}$, the hardware Gram matrix becomes indistinguishable from the identity matrix plus sampling noise: the SVM memorizes training points only and generalizes no better than random guessing on unseen inputs.\n\n"
                            "**Mitigation: Projected Quantum Kernels (PQKs).** Instead of measuring global $n$-qubit overlaps, Huang et al. (2021) project the embedded state onto local 1- or $k$-body reduced density matrices $\\rho_k(x) = \\operatorname{Tr}_{\\bar{k}}[|\\Phi(x)\\rangle\\langle\\Phi(x)|]$:\n\n"
                            "$$\\kappa^{\\text{PQK}}(x, x') = \\exp\\left(-\\gamma \\sum_{k=1}^{n} \\left\\|\\rho_k(x) - \\rho_k(x')\\right\\|_F^2\\right)$$\n\n"
                            "Because $\\kappa^{\\text{PQK}}$ depends solely on low-weight local observables, it avoids global measurement concentration and can be reconstructed using $3n$ local Pauli expectations in parallel, tuning the RBF bandwidth hyperparameter $\\gamma > 0$ purely classically via cross-validation.\n\n"
                            "**Circuit and shot budgeting in variational training:** for a PQC with $M$ independent Pauli-generated parameters and $S$ shots per shifted evaluation, a single exact Parameter-Shift gradient vector consumes $2M$ distinct quantum circuits ($2MS$ total QPU shots). At $M = 100$ parameters and $S = 4096$ shots, just 50 mini-batch iterations already exceed $4 \\times 10^7$ total shots. Consequently, practical workflows frequently combine stochastic simultaneous perturbation estimators such as SPSA (requiring only 2 circuit evaluations per step regardless of $M$) during early coarse optimization, switching to exact Parameter-Shift or Quantum Natural Gradient updates using the Fubini-Study metric tensor only near convergence."
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-kernel-concentration",
                        prompt=BiText(
                            es="En un algoritmo de Quantum Kernel SVM sobre 40 qubits, notas que todas las entradas fuera de la diagonal de la matriz K_ij = |⟨Φ(x_i)|Φ(x_j)⟩|² valen ~10⁻¹² indistinguibles del ruido de shots (K ≈ I). ¿Qué ocurre?",
                            en="In a 40-qubit Quantum Kernel SVM, every off-diagonal Gram entry K_ij = |⟨Φ(x_i)|Φ(x_j)⟩|² shrinks to ~10⁻¹² (K ≈ I), drowned in shot noise. What happened?",
                        ),
                        options=[
                            BiText(
                                es="El clasificador SVM alcanzó el 100% de generalización perfecta sobre datos nuevos",
                                en="The classifier reached optimal 100% out-of-sample accuracy on unseen test inputs",
                            ),
                            BiText(
                                es="Concentración exponencial de kernel: casi todo dato es ortogonal",
                                en="Exponential kernel concentration: distinct points map near-orthogonally",
                            ),
                            BiText(
                                es="Apareció un error sistemático en las rotaciones de Pauli X iniciales",
                                en="A systematic Pauli X gate error wiped training Gram rows completely",
                            ),
                        ],
                        correct_index=1,
                        misconception_tag="barren-plateau",
                        explanation=BiText(
                            es="Si K ≈ I, el clasificador solo memoriza ejemplos exactos de entrenamiento y predice azar sobre cualquier punto nuevo; reducir el ancho efectivo o usar kernels proyectados corrige el colapso.",
                            en="When K ≈ I within shot noise, kernel learners memorize training points purely and fail to generalize; projected quantum kernels or structured symmetries mitigate this collapse.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="5. Modelos Generativos: Quantum Circuit Born Machines (QCBM) y Sesgo Inductivo",
                        en="5. Generative QML: Quantum Circuit Born Machines (QCBMs) & Inductive Bias",
                    ),
                    body=BiText(
                        es=(
                            "Más allá de clasificación y regresión con `EstimatorV2`, la computación cuántica ofrece un modelo generativo implícito nativo mediante la regla de Born: una **Quantum Circuit Born Machine (QCBM)** codifica una distribución discreta sobre $x \\in \\{0, 1\\}^n$ preparando un estado $|\\psi(\\vec{\\theta})\\rangle = U(\\vec{\\theta})|0\\rangle^{\\otimes n}$ y muestreando directamente con `SamplerV2`:\n\n"
                            "$$p_{\\vec{\\theta}}(x) = |\\langle x | \\psi(\\vec{\\theta}) \\rangle|^2$$\n\n"
                            "A diferencia de modelos explícitos autoregresivos o máquinas de Boltzmann clásicas, en una QCBM no es necesario calcular la función de partición intratable $Z$, pues las muestras siguen automáticamente la distribución normalizada por unitariedad. Sin embargo, entrenar la divergencia KL exacta resulta inviable en QPU cuando muchas cadenas binarias del conjunto objetivo tienen probabilidad empírica nula o no se observan en muestras finitas.\n\n"
                            "**Entrenamiento diferenciable por Discrepancia Media Máxima (MMD):** para evitar estimar histogramas completos de tamaño $2^n$, la función de pérdida MMD al cuadrado compara muestras del circuito $x \\sim p_{\\vec{\\theta}}$ y del conjunto objetivo $y \\sim \\pi$ a través de un kernel clásico (por ejemplo RBF gaussiano $k_\\sigma(x,y) = \\exp(-\\|x-y\\|^2/(2\\sigma^2))$ con mezcla multiescala de $\\sigma$):\n\n"
                            "$$\\mathcal{L}_{\\text{MMD}}(\\vec{\\theta}) = \\mathbb{E}_{x,x'\\sim p_{\\vec{\\theta}}}[k_\\sigma(x,x')] - 2\\,\\mathbb{E}_{x\\sim p_{\\vec{\\theta}},\\,y\\sim\\pi}[k_\\sigma(x,y)] + \\mathbb{E}_{y,y'\\sim\\pi}[k_\\sigma(y,y')]$$\n\n"
                            "Dado que cada término dependiente de $\\vec{\\theta}$ es una esperanza lineal bajo $p_{\\vec{\\theta}}(x)$, el gradiente $\\partial_{\\theta_j}\\mathcal{L}_{\\text{MMD}}$ vuelve a ser exacto aplicando la **regla Parameter-Shift**: basta extraer muestras independientes en los circuitos desplazados $\\theta_j \\pm \\frac{\\pi}{2}$ y combinar los testigos del kernel $\\mathbb{E}_{x\\sim p_{\\theta+}}[k_\\sigma(x,y)] - \\mathbb{E}_{x\\sim p_{\\theta-}}[k_\\sigma(x,y)]$ mediante el estimador U insesgado.\n\n"
                            "**Sesgo inductivo geométrico y diseño práctico:** tanto en QCBMs como en clasificadores PQC, los circuitos genéricos *hardware-efficient* ignoran la estructura del dominio y sufren problemas de entrenabilidad al escalar. Introducir simetrías conocidas del problema (equivariancia bajo permutación de grafos, conservación de número de partículas o paridad en química cuántica) restringe la dinámica a subespacios relevantes y mejora simultáneamente la generalización y la eficiencia muestral."
                        ),
                        en=(
                            "Beyond classification and regression with `EstimatorV2`, quantum circuits provide a native implicit generative model via the Born rule: a **Quantum Circuit Born Machine (QCBM)** parameterizes a discrete distribution over bitstrings $x \\in \\{0, 1\\}^n$ by preparing $|\\psi(\\vec{\\theta})\\rangle = U(\\vec{\\theta})|0\\rangle^{\\otimes n}$ and drawing samples directly via `SamplerV2`:\n\n"
                            "$$p_{\\vec{\\theta}}(x) = |\\langle x | \\psi(\\vec{\\theta}) \\rangle|^2$$\n\n"
                            "Unlike classical energy-based Boltzmann machines or autoregressive models, a QCBM requires no intractable partition function $Z$, as circuit unitarity guarantees exact normalization automatically. Nevertheless, optimizing exact KL divergence on hardware stalls whenever empirical target bins receive zero finite samples.\n\n"
                            "**Differentiable training via Maximum Mean Discrepancy (MMD):** to avoid reconstructing $2^n$-bin histograms, the squared MMD loss compares circuit samples $x \\sim p_{\\vec{\\theta}}$ against target samples $y \\sim \\pi$ using a classical kernel witness $k_\\sigma(x, y)$ (such as a multi-bandwidth Gaussian RBF kernel $\\exp(-\\|x-y\\|^2/(2\\sigma^2))$):\n\n"
                            "$$\\mathcal{L}_{\\text{MMD}}(\\vec{\\theta}) = \\mathbb{E}_{x,x'\\sim p_{\\vec{\\theta}}}[k_\\sigma(x,x')] - 2\\,\\mathbb{E}_{x\\sim p_{\\vec{\\theta}},\\,y\\sim\\pi}[k_\\sigma(x,y)] + \\mathbb{E}_{y,y'\\sim\\pi}[k_\\sigma(y,y')]$$\n\n"
                            "Because every $\\vec{\\theta}$-dependent expectation is linear in $p_{\\vec{\\theta}}$, the exact gradient $\\partial_{\\theta_j}\\mathcal{L}_{\\text{MMD}}$ again obeys the **Parameter-Shift Rule**: one draws independent samples at shifted circuits $\\theta_j \\pm \\frac{\\pi}{2}$ and evaluates pairwise classical kernel differences via unbiased U-statistics.\n\n"
                            "**Geometric inductive bias in practice:** across both QCBMs and discriminative PQCs, generic hardware-efficient ansätze ignore domain structure and routinely encounter trainability bottlenecks and poor generalization at scale. Embedding known problem symmetries directly into circuit generators (such as graph permutation equivariance for combinatorial graphs, particle-number conservation in quantum chemistry, or spatial translation invariance on lattices) restricts variational dynamics to physically relevant symmetry sectors, drastically shrinking the effective parameter space while simultaneously improving sample efficiency and out-of-sample generalization."
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="sandbox",
                preset_id="pqc_parameter_shift",
                title=BiText(
                    es="Sandbox QML: Gradiente Analítico Parameter-Shift (±π/2)",
                    en="QML Sandbox: Analytical Parameter-Shift Gradient (±π/2)",
                ),
                instructions=BiText(
                    es="Ejecuta el template `pqc_parameter_shift` en el Sandbox para verificar en un PQC entrelazado que `(f(θ+π/2) − f(θ−π/2))/2` iguala el gradiente analítico exacto y supera ampliamente a diferencias finitas ruidosas.",
                    en="Run the `pqc_parameter_shift` Sandbox template to confirm across a parameterized circuit that `(f(θ+π/2) − f(θ−π/2))/2` hits the exact analytical derivative without small-δ shot blowup.",
                ),
                missions=[
                    LabMission(
                        id="mission-pqc-shift",
                        title=BiText(
                            es="Misión POE: Verifica exactitud de la derivada Parameter-Shift",
                            en="POE Mission: Verify Analytical Parameter-Shift Accuracy",
                        ),
                        poe_predict_prompt=BiText(
                            es="Para un ansatz de 1 qubit con `ry(θ, 0)`, el valor esperado es f(θ) = ⟨0|R_y†(θ) Z R_y(θ)|0⟩ = cos(θ). ¿Qué entrega la fórmula Parameter-Shift (cos(θ+π/2) − cos(θ−π/2)) / 2?",
                            en="For a 1-qubit `ry(θ, 0)` circuit giving expectation f(θ) = ⟨Z⟩ = cos(θ), what does the Parameter-Shift formula (cos(θ+π/2) − cos(θ−π/2)) / 2 return?",
                        ),
                        poe_predict_options=[
                            BiText(es="Aproximación de primer orden con error cuadrático O((π/2)²)", en="A rough first-order approximation carrying O((π/2)²) truncation error"),
                            BiText(es="Exactamente −sin(θ) para cualquier θ gracias a la identidad trigonométrica", en="Identically −sin(θ) for every θ by exact trigonometric identities"),
                            BiText(es="Siempre cero porque +π/2 y −π/2 producen amplitudes opuestas", en="Identically zero since +π/2 and −π/2 give opposite amplitudes"),
                            BiText(es="La segunda derivada cos(θ) multiplicada por la fase global del circuito", en="The second derivative cos(θ) scaled by global phase factor"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Ejecuta `pqc_parameter_shift` en el Sandbox y comprueba que la diferencia |grad_shift − grad_exact| es ~0 (orden 10⁻¹⁵ sin shots).",
                            en="Run `pqc_parameter_shift` in the Sandbox and verify |grad_shift − grad_exact| matches exact zero (~1e-15).",
                        ),
                        verify_kind="sandbox_run",
                        verify_params={"stdout_contains": "Exact d<Z>/dtheta"},
                        explain_prompt=BiText(
                            es="Comprende la magia práctica: aunque el paso es enorme (δ = π/2 ≈ 1.57 rad), funciona de forma exacta porque los observables cuánticos respecto a puertas de Pauli tienen espectro puramente sinusoidal de frecuencia 1.",
                            en="Appreciate why macro step size δ = π/2 works: Pauli-generated expectations vary purely as first-harmonic sinusoids in each parameter.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-parameter-shift",
                    prompt=BiText(
                        es="¿Por qué se utiliza la regla Parameter-Shift (±π/2) en lugar de diferencias finitas pequeñas (θ + 10⁻⁶) para entrenar PQCs en hardware real?",
                        en="Why is the Parameter-Shift rule (±π/2) used instead of tiny finite differences (θ + 10⁻⁶) on real quantum hardware?",
                    ),
                    options=[
                        BiText(es="Porque las puertas físicas del hardware prohíben rotar ángulos menores a 0.1 rad", en="Because physical QPU pulse synthesizers prohibit angles below 0.1 rad"),
                        BiText(es="Porque el ruido de shots explota al dividir por 10⁻⁶; ±π/2 es exacto y estable", en="Because shot noise blows up when dividing by 10⁻⁶; ±π/2 is exact and stable"),
                        BiText(es="Porque reduce automáticamente el circuito a la mitad de qubits al derivar", en="Because evaluating shifts halves the physical register count required"),
                        BiText(es="Porque permite obtener gradientes analíticos sin realizar ninguna medición", en="Because it yields gradients classically without running circuit measurements"),
                    ],
                    correct_index=1,
                    misconception_tag="shot-noise",
                    explanation=BiText(
                        es="En un dispositivo con muestreo finito (shots), dividir dos estimaciones ruidosas por Δθ=10⁻⁶ amplifica la varianza por 10¹²; Parameter-Shift da el gradiente exacto sin dividir por un δ diminuto.",
                        en="With finite measurement shots, dividing noisy differences by 10⁻⁶ blows up variance; Parameter-Shift is exact with O(1) shift.",
                    ),
                    tier2_prompt=BiText(
                        es="¿Por qué funciona la regla ±π/2 exactamente incluso para funciones trigonométricas curvas donde un paso finito grande debería introducir error de truncamiento?",
                        en="Why is the wide ±π/2 Parameter-Shift exact without Taylor truncation error for generators with eigenvalues ±1/2?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque para compuertas tipo e^{-iθP/2}, E(θ) es estrictamente a + b cos(θ) + c sin(θ), cuya derivada es exactamente [E(θ+π/2)-E(θ-π/2)]/2",
                            en="Because e^{-iθP/2} makes E(θ) pure harmonic a + b cos(θ) + c sin(θ), whose exact derivative equals [E(θ+π/2) - E(θ-π/2)]/2",
                        ),
                        BiText(
                            es="Porque el ruido de lectura cancela exactamente el término cuadrático de Taylor alrededor de θ = 0",
                            en="Because symmetric shot noise cancels out higher-order Taylor terms around θ = 0",
                        ),
                        BiText(
                            es="Porque es una aproximación numérica válida solo cuando el circuito tiene profundidad máxima igual a 1",
                            en="Because it is a first-order approximation valid only for depth-1 circuits",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Identidad exacta (sin(θ+π/2)-sin(θ-π/2))/2 = cos(θ): al aprovechar un desplazamiento grande π/2 se evita dividir ruido 1/√N_shots por un h = 10⁻⁶ minúsculo.",
                        en="Since f(θ) is a single-frequency sinusoid, (sin(θ+π/2) - sin(θ-π/2))/2 = cos(θ) is algebraically exact and noise-resilient.",
                    ),
                ),
                QuizQuestion(
                    id="q2-quantum-kernel",
                    prompt=BiText(
                        es="Un kernel cuántico clásico-híbrido κ(x, x') = |⟨Φ(x)|Φ(x')⟩|² mide:",
                        en="A quantum kernel κ(x, x') = |⟨Φ(x)|Φ(x')⟩|² measures:",
                    ),
                    options=[
                        BiText(es="El tiempo de relajación energética T1 promedio durante la codificación", en="The mean physical T1 relaxation lifetime during state preparation"),
                        BiText(es="La profundidad total del circuito tras optimización SABRE nivel 3", en="The transpiled circuit depth output by SABRE routing passes"),
                        BiText(es="La entropía de Shannon clásica de las características de entrada x", en="The classical discrete Shannon entropy of dataset features x"),
                        BiText(es="El solapamiento (fidelidad) en Hilbert entre los estados de x y x'", en="The Hilbert-space state fidelity overlap between encodings of x and x'"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Los métodos de kernel evalúan similitudes |⟨Φ(x)|Φ(x')⟩|² en el computador cuántico y pasan la matriz de Gram resultante a una SVM clásica.",
                        en="Quantum kernel estimation measures |⟨Φ(x)|Φ(x')⟩|² on the QPU and feeds the Gram matrix into a classical SVM/ridge learner.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Implementación): ¿Por qué en hardware NISQ se prefiere el circuito compute-uncompute ⟨0|U†(x)U(x')|0⟩ frente al SWAP test para estimar κ(x, x')?",
                        en="Tier 2 (Engineering): Why is the compute-uncompute circuit ⟨0|U†(x)U(x')|0⟩ preferred over the SWAP test on NISQ hardware to estimate κ(x, x')?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque el SWAP test requiere solo 1 qubit adicional mientras que compute-uncompute necesita 2n qubits paralelos",
                            en="Because the SWAP test uses fewer qubits while compute-uncompute requires 2n parallel registers",
                        ),
                        BiText(
                            es="Porque compute-uncompute elimina por completo el ruido de shots permitiendo estimar la fidelidad con un único disparo",
                            en="Because compute-uncompute eliminates shot noise completely and yields exact overlap in a single shot",
                        ),
                        BiText(
                            es="Porque compute-uncompute usa exactamente n qubits y evita puertas Fredkin controladas de gran profundidad",
                            en="Because compute-uncompute uses strictly n qubits and avoids deep controlled-SWAP (Fredkin) gates",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="El SWAP test exige 2n+1 qubits y n puertas CSWAP (muy costosas al transpilar); compute-uncompute ejecuta U(x') seguido de U†(x) en n qubits y mide la probabilidad de |0…0⟩.",
                        en="A SWAP test needs 2n+1 qubits and n deep CSWAP gates; compute-uncompute runs U(x') then U†(x) on n qubits and reads out P(0…0).",
                    ),
                ),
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
                        es="Si el generador tiene >= 3 autovalores distintos (ej. suma de Paulis sin descomponer), la regla se generaliza a desplazamiento multipunto de 4+ términos.",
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
                        BiText(es="Cada repetición amplía las frecuencias ω en la serie f(x)", en="Each repeat widens frequencies ω in Fourier series f(x)"),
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
                QuizQuestion(
                    id="q6-projected-kernel",
                    prompt=BiText(
                        es="¿Cómo mitigan los Kernels Cuánticos Proyectados (PQK) el problema de concentración exponencial O(2⁻ⁿ) que afecta a los kernels de fidelidad en muchos qubits?",
                        en="How do Projected Quantum Kernels (PQKs) mitigate the O(2⁻ⁿ) exponential concentration failure of global fidelity kernels at scale?",
                    ),
                    options=[
                        BiText(
                            es="Duplicando la profundidad del circuito ZZFeatureMap hasta alcanzar un 2-diseño de Haar completo",
                            en="Doubling ZZFeatureMap circuit depth until the embedding forms a full global Haar 2-design",
                        ),
                        BiText(
                            es="Reemplazando la máquina clásica SVM por un regresor polinomial de grado infinito sin regularización",
                            en="Replacing the classical SVM solver with an unregularized infinite-degree polynomial regressor",
                        ),
                        BiText(
                            es="Midiendo exclusivamente la fase global del estado |Φ(x)⟩ mediante interferometría sin observables locales",
                            en="Measuring exclusively the global phase of |Φ(x)⟩ via interferometry without local observables",
                        ),
                        BiText(
                            es="Proyectando |Φ(x)⟩ sobre matrices densidad reducidas locales ρ_k(x)",
                            en="Projecting |Φ(x)⟩ onto local few-qubit reduced density matrices ρ_k(x)",
                        ),
                    ],
                    correct_index=3,
                    misconception_tag="barren-plateau",
                    explanation=BiText(
                        es="Al comparar matrices densidad reducidas locales de 1 o pocos qubits mediante distancia de Frobenius dentro de un núcleo RBF, los PQKs evitan medir solapamientos globales exponencialmente pequeños.",
                        en="Comparing 1- or few-qubit reduced density matrices via Frobenius distances inside an RBF kernel avoids measuring exponentially vanishing global overlaps.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-qml-ps-circuits",
                    prompt=BiText(
                        es="Un circuito PQC tiene $M = {m_params}$ parámetros independientes generados por operadores de Pauli ($G^2 = I$). Si cada circuito desplazado se evalúa con $S = {s_shots}$ shots, ¿cuántos shots totales consume calcular el vector gradiente completo mediante la regla Parameter-Shift?",
                        en="A PQC has $M = {m_params}$ independent Pauli-generated parameters ($G^2 = I$). If each shifted circuit runs for $S = {s_shots}$ shots, how many total shots are required to evaluate the full gradient vector via the Parameter-Shift rule?",
                    ),
                    unit="shots",
                    numeric_answer=24000.0,
                    tolerance=1.0,
                    formula_hint=BiText(
                        es="$N_{{\\text{{total}}}} = 2 \\cdot M \\cdot S$ (con $M = {m_params}$, $S = {s_shots}$)",
                        en="$N_{{\\text{{total}}}} = 2 \\cdot M \\cdot S$ (with $M = {m_params}$, $S = {s_shots}$)",
                    ),
                    explanation=BiText(
                        es="Cada parámetro requiere 2 evaluaciones desplazadas ($\\theta_j \\pm \\pi/2$), por lo que el gradiente completo de $M = {m_params}$ parámetros consume $2 \\cdot {m_params} \\cdot {s_shots}$ shots totales.",
                        en="Each parameter requires 2 shifted evaluations ($\\theta_j \\pm \\pi/2$), so the full gradient over $M = {m_params}$ parameters consumes $2 \\cdot {m_params} \\cdot {s_shots}$ total shots.",
                    ),
                    misconception_tag="shot-noise",
                    variants=[
                        NumericVariant(params={"m_params": 12, "s_shots": 1000}, numeric_answer=24000.0),
                        NumericVariant(params={"m_params": 25, "s_shots": 400}, numeric_answer=20000.0),
                        NumericVariant(params={"m_params": 8, "s_shots": 2000}, numeric_answer=32000.0),
                    ],
                ),
                NumericQuestion(
                    id="num-qml-fourier-freq",
                    prompt=BiText(
                        es="Un modelo variacional de 1 qubit intercala $L = {l_layers}$ capas de data re-uploading con rotaciones de codificación $R_z(x) = \\exp(-i x Z / 2)$. ¿Cuántas frecuencias de Fourier distintas $|\\Omega|$ (incluyendo $\\omega = 0$ y frecuencias positivas y negativas) puede expresar el modelo?",
                        en="A 1-qubit variational model interleaves $L = {l_layers}$ data re-uploading layers using encoding rotations $R_z(x) = \\exp(-i x Z / 2)$. How many distinct Fourier frequencies $|\\Omega|$ (including $\\omega = 0$, positive, and negative harmonics) can the model represent?",
                    ),
                    unit="frequencies",
                    numeric_answer=7.0,
                    tolerance=0.1,
                    formula_hint=BiText(
                        es="$|\\Omega| = 2 \\cdot L + 1$ (frecuencias $\\omega \\in \\{{-{l_layers}, \\dots, 0, \\dots, +{l_layers}\\}}$)",
                        en="$|\\Omega| = 2 \\cdot L + 1$ (frequencies $\\omega \\in \\{{-{l_layers}, \\dots, 0, \\dots, +{l_layers}\\}}$)",
                    ),
                    explanation=BiText(
                        es="Por el teorema de Schuld, Sweke y Meyer, $L = {l_layers}$ capas de generador con autovalores $\\pm 1/2$ producen $\\Omega = \\{{-{l_layers}, \\dots, +{l_layers}\\}}$, es decir $2({l_layers}) + 1$ frecuencias distintas.",
                        en="By Schuld, Sweke, and Meyer, $L = {l_layers}$ layers with generator eigenvalues $\\pm 1/2$ yield $\\Omega = \\{{-{l_layers}, \\dots, +{l_layers}\\}}$, giving $2({l_layers}) + 1$ distinct frequencies.",
                    ),
                    variants=[
                        NumericVariant(params={"l_layers": 3}, numeric_answer=7.0),
                        NumericVariant(params={"l_layers": 6}, numeric_answer=13.0),
                        NumericVariant(params={"l_layers": 10}, numeric_answer=21.0),
                    ],
                ),
                NumericQuestion(
                    id="num-qml-kernel-gram",
                    prompt=BiText(
                        es="Quieres construir la matriz de Gram simétrica $K_{{ij}} = |\\langle\\Phi(x_i)|\\Phi(x_j)\\rangle|^2$ de un kernel cuántico para $N = {n_samples}$ muestras de entrenamiento mediante el circuito compute-uncompute. Aprovechando que $K_{{ii}} = 1$ y $K_{{ij}} = K_{{ji}}$, ¿cuántos circuitos distintos debes ejecutar?",
                        en="You are building the symmetric quantum kernel Gram matrix $K_{{ij}} = |\\langle\\Phi(x_i)|\\Phi(x_j)\\rangle|^2$ for $N = {n_samples}$ training points via compute-uncompute. Exploiting $K_{{ii}} = 1$ and $K_{{ij}} = K_{{ji}}$, how many distinct circuits must be evaluated?",
                    ),
                    unit="circuits",
                    numeric_answer=45.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$N_{{\\text{{circ}}}} = \\frac{{N(N - 1)}}{{2}}$ con $N = {n_samples}$",
                        en="$N_{{\\text{{circ}}}} = \\frac{{N(N - 1)}}{{2}}$ with $N = {n_samples}$",
                    ),
                    explanation=BiText(
                        es="Solo se evalúa el triángulo superior estricto $i < j$: ${n_samples} \\cdot ({n_samples} - 1) / 2$ circuitos compute-uncompute distintos.",
                        en="Only the strict upper triangle $i < j$ needs QPU evaluation: ${n_samples} \\cdot ({n_samples} - 1) / 2$ distinct compute-uncompute circuits.",
                    ),
                    variants=[
                        NumericVariant(params={"n_samples": 10}, numeric_answer=45.0),
                        NumericVariant(params={"n_samples": 20}, numeric_answer=190.0),
                        NumericVariant(params={"n_samples": 32}, numeric_answer=496.0),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Supervised learning with quantum-enhanced feature spaces",
                    authors_or_org="V. Havlíček et al. / IBM Quantum (Nature)",
                    year=2019,
                    url="https://www.nature.com/articles/s41586-019-0980-2",
                ),
                Reference(
                    title="Evaluating analytic gradients on quantum hardware (Parameter-Shift)",
                    authors_or_org="M. Schuld, V. Bergholm, C. Gogolin, J. Izaac, N. Killoran (PRA)",
                    year=2019,
                    url="https://journals.aps.org/pra/abstract/10.1103/PhysRevA.99.032331",
                ),
                Reference(
                    title="Effect of data encoding on the expressive power of variational quantum machine learning models",
                    authors_or_org="M. Schuld, R. Sweke, J. J. Meyer (Phys. Rev. A)",
                    year=2021,
                    url="https://journals.aps.org/pra/abstract/10.1103/PhysRevA.103.032430",
                ),
                Reference(
                    title="Exponential concentration in quantum kernel methods",
                    authors_or_org="S. Thanasilp, S. Wang, M. Cerezo, Z. Holmes (Nature Communications)",
                    year=2024,
                    url="https://www.nature.com/articles/s41467-024-49287-w",
                ),
            ],
            tags=["qml", "parameter-shift", "quantum-kernels", "pqc"],
        ),
        Lesson(
            id="qml-barren-qaoa",
            track_id="spec-qml",
            order=2,
            title=BiText(
                es="Barren Plateaus (Mesetas Estériles), QAOA para MaxCut y Límites Científicos de QML",
                en="Barren Plateaus, QAOA for MaxCut & Scientific Limits of QML",
            ),
            summary=BiText(
                es="Capítulo universitario de frontera: teorema de 2-diseño de Haar para Barren Plateaus, costos locales vs globales, NIBPs por ruido depolarizante, álgebras de Lie dinámicas (DLA), QAOA MaxCut, warm-starts y cota de Goemans-Williamson.",
                en="Frontier university chapter: Haar 2-design Barren Plateau theorem, local vs global costs, noise-induced barren plateaus, Dynamical Lie Algebras (DLA), QAOA MaxCut, warm-starts, and Goemans-Williamson benchmarks.",
            ),
            difficulty="frontier",
            estimated_minutes=65,
            prerequisites=["qml-pqc-kernels-shift"],
            learning_objectives=[
                BiText(
                    es="Derivar el colapso exponencial de varianza Var(∂_k C) ∈ O(2^{-n}) mediante integración de 2-diseño de Haar y traducirlo a complejidad de shots.",
                    en="Derive exponential gradient variance collapse Var(∂_k C) ∈ O(2^{-n}) via Haar 2-design integration and translate it into shot complexity.",
                ),
                BiText(
                    es="Analizar los cuatro mecanismos físicos de Barren Plateaus (expresividad, observable global, entrelazamiento excesivo y ruido) junto a la tensión entre entrenabilidad y simulabilidad clásica.",
                    en="Analyze the four physical mechanisms of Barren Plateaus (expressivity, global observables, excessive entanglement, and noise) alongside the trainability-vs-simulability tension.",
                ),
                BiText(
                    es="Formular e implementar QAOA para MaxCut, interpretando su espectro energético, concentración de parámetros y variantes warm-start.",
                    en="Formulate and implement QAOA for MaxCut, interpreting energy spectra, parameter concentration, and warm-start variants.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. El Teorema de Mesetas Estériles (Barren Plateaus) y sus Cuatro Mecanismos",
                        en="1. The Barren Plateau Theorem & Its Four Physical Mechanisms",
                    ),
                    body=BiText(
                        es=(
                            "Al entrenar un circuito variacional minimizando una función de costo $C(\\vec{\\theta}) = \\operatorname{Tr}[H U(\\vec{\\theta}) \\rho_0 U^\\dagger(\\vec{\\theta})]$, el descenso de gradiente requiere que las derivadas parciales $\\partial_k C$ superen estadísticamente el ruido de muestreo finito $O(1/\\sqrt{N_{\\text{shots}}})$. McClean et al. (2018) demostraron que, si el *ansatz* es suficientemente profundo y aleatorio como para aproximar un **2-diseño unitario de Haar** sobre $\\mathcal{U}(2^n)$, la esperanza del gradiente es exactamente cero y su varianza se colapsa **exponencialmente** con el número de qubits $n$:\n\n"
                            "$$\\mathbb{E}_{\\vec{\\theta}}[\\partial_k C] = 0, \\qquad \\operatorname{Var}_{\\vec{\\theta}}[\\partial_k C] \\le F(n) \\in O(2^{-n})$$\n\n"
                            "Por la desigualdad de Chebyshev, $P(|\\partial_k C| \\ge \\epsilon) \\le \\operatorname{Var}(\\partial_k C)/\\epsilon^2$: la fracción del espacio de parámetros con pendiente detectable decrece exponencialmente, exigiendo $N_{\\text{shots}} \\in \\Omega(2^n / \\epsilon^2)$ y anulando cualquier ventaja polinomial frente a algoritmos clásicos.\n\n"
                            "Investigaciones posteriores unificaron **cuatro mecanismos independientes** capaces de disparar un Barren Plateau incluso si los otros tres están ausentes:\n"
                            "1. **Expresividad global (profundidad excesiva)**: circuitos *hardware-efficient* genéricos con profundidad $L \\in \\Omega(\\operatorname{poly}(n))$ exploran uniformemente el grupo unitario $SU(2^n)$, sufriendo concentración de medida en espacios de Hilbert de dimensión $2^n$ donde casi todos los estados aleatorios concentran los valores esperados en torno a $\\operatorname{Tr}(H)/2^n$.\n"
                            "2. **Función de costo global**: Cerezo et al. (2021) probaron que, incluso con profundidad constante $O(1)$, medir un proyector global como $H = I - |0\\dots 0\\rangle\\langle 0\\dots 0|$ produce varianza $O(2^{-n})$ porque la probabilidad inicial de coincidir simultáneamente en $n$ qubits cae como $2^{-n}$. En cambio, sumas de operadores locales $H_L = \\sum_i c_i (I - Z_i)/2$ mantienen varianza $\\Omega(1/\\operatorname{poly}(n))$ hasta profundidades $L \\in O(\\log n)$.\n"
                            "3. **Exceso de entrelazamiento (ley de volumen)**: si un subregistro de entrenamiento queda máximamente entrelazado con el resto del sistema siguiendo la curva de Page (entropía de von Neumann lineal en $n_A$), su estado reducido converge a $\\rho_A \\approx I/2^{n_A}$, aplanando exponencialmente toda derivada respecto a parámetros locales.\n"
                            "4. **Ruido depolarizante del hardware (NIBP)**: Wang et al. (2021) demostraron que el ruido por capa contrae la matriz densidad hacia el estado máximamente mixto $I/2^n$, induciendo un colapso exponencial en la profundidad $L$ incluso con observables locales de peso uno.\n\n"
                            "En consecuencia, diagnosticar si una arquitectura variacional evade las mesetas estériles exige verificar simultáneamente que el circuito no alcance un 2-diseño, que la función de costo se descomponga en observables locales de bajo peso y que la profundidad física permanezca acotada frente a la tasa de ruido por puerta."
                        ),
                        en=(
                            "Training a variational quantum circuit to minimize $C(\\vec{\\theta}) = \\operatorname{Tr}[H U(\\vec{\\theta}) \\rho_0 U^\\dagger(\\vec{\\theta})]$ requires partial derivatives $\\partial_k C$ to stand clearly above finite-shot sampling noise $O(1/\\sqrt{N_{\\text{shots}}})$. McClean et al. (2018) proved that whenever an ansatz becomes expressive enough to approximate a **unitary 2-design** over $\\mathcal{U}(2^n)$, gradients have zero mean and exponentially vanishing variance in qubit count $n$:\n\n"
                            "$$\\mathbb{E}_{\\vec{\\theta}}[\\partial_k C] = 0, \\qquad \\operatorname{Var}_{\\vec{\\theta}}[\\partial_k C] \\le F(n) \\in O(2^{-n})$$\n\n"
                            "By Chebyshev's inequality, $P(|\\partial_k C| \\ge \\epsilon) \\le \\operatorname{Var}(\\partial_k C)/\\epsilon^2$: the fraction of parameter space exhibiting gradient magnitude $\\ge \\epsilon$ shrinks exponentially, forcing $N_{\\text{shots}} \\in \\Omega(2^n / \\epsilon^2)$ and destroying any polynomial quantum speedup over classical solvers.\n\n"
                            "Subsequent theory identified **four distinct physical drivers** of barren plateaus, any one of which suffices to flatten the optimization landscape:\n"
                            "1. **High global expressivity**: deep generic hardware-efficient circuits ($L \\in \\Omega(\\operatorname{poly}(n))$) approach the Haar measure over $SU(2^n)$, triggering concentration of measure across the $2^n$-dimensional Hilbert space so random expectations concentrate tightly around $\\operatorname{Tr}(H)/2^n$.\n"
                            "2. **Global cost observables**: Cerezo et al. (2021) proved that even at constant $O(1)$ circuit depth, measuring a global projector $H = I - |0\\dots 0\\rangle\\langle 0\\dots 0|$ induces $O(2^{-n})$ variance because matching all $n$ qubits simultaneously occurs with probability $2^{-n}$. Replacing $H$ with local Pauli sums $H_L = \\sum_i c_i (I - Z_i)/2$ restores $\\Omega(1/\\operatorname{poly}(n))$ variance up to $O(\\log n)$ depth.\n"
                            "3. **Excessive subsystem entanglement (volume law)**: when visible qubits obey Page-curve volume-law entanglement with hidden qubits, the reduced density matrix approaches $\\rho_A \\approx I/2^{n_A}$, exponentially erasing sensitivity to local parameter variations.\n"
                            "4. **Hardware depolarizing noise (NIBPs)**: Wang et al. (2021) showed that per-layer noise contracts states exponentially toward $I/2^n$ with circuit depth $L$, flattening gradients regardless of weight-one cost locality.\n\n"
                            "Consequently, certifying that a variational architecture avoids barren plateaus requires verifying jointly that the ansatz avoids forming a global 2-design, that the objective decomposes into low-weight local observables, and that physical depth remains bounded relative to per-gate hardware noise."
                        ),
                    ),
                    equations=[
                        r"\operatorname{Var}\!\left[\frac{\partial C(\vec{\theta})}{\partial \theta_k}\right] \le F(n) \in O(2^{-n}) \text{ (Barren Plateau)}",
                        r"|\psi(\vec{\gamma}, \vec{\beta})\rangle = \prod_{l=1}^{p} e^{-i \beta_l H_M} e^{-i \gamma_l H_C} |+\rangle^{\otimes n} \text{ (QAOA)}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Integración 2-Diseño de Haar y Complejidad de Shots en Barren Plateaus",
                            en="Formal Proof · Haar 2-Design Integration & Chebyshev Shot Complexity in Barren Plateaus",
                        ),
                        summary=BiText(
                            es="Cómo la estructura de 2-diseño unitario anula la media del gradiente y fuerza varianza O(2^-n) en observables globales.",
                            en="How unitary 2-design identities force zero mean gradient and O(2^-n) variance scaling.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="Paso 1 · Factorización del circuito alrededor del parámetro θ_k",
                                    en="Step 1 · Bipartite splitting of the circuit around θ_k",
                                ),
                                explanation=BiText(
                                    es="Escribimos U(θ) = U_+ exp(-i θ_k V_k / 2) U_- donde V_k es un operador hermítico de Pauli. Derivando respecto a θ_k surge directamente el conmutador [V_k, U_+† H U_+].",
                                    en="Factorize U(θ) = U_+ exp(-i θ_k V_k / 2) U_- where V_k is a Pauli generator. Differentiating with respect to θ_k yields the commutator [V_k, U_+† H U_+].",
                                ),
                                equation=r"\partial_k C = \frac{i}{2} \operatorname{Tr}\!\left(\rho_0\, U_-^\dagger \left[V_k,\, U_+^\dagger H U_+\right] U_-\right)",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 2 · Media nula bajo integración 1-diseño sobre U_+ o U_-",
                                    en="Step 2 · Vanishing mean gradient via 1-design integration",
                                ),
                                explanation=BiText(
                                    es="Si U_- (o U_+) forma al menos un 1-diseño unitario sobre el grupo unitario de dimensión D = 2^n, la integral de Haar ∫ dU U† X U = (Tr(X)/D) I anula el conmutador porque la traza de cualquier conmutador es idénticamente cero.",
                                    en="If U_- (or U_+) forms at least a unitary 1-design in dimension D = 2^n, the Haar identity ∫ dU U† X U = (Tr(X)/D) I annihilates the commutator because Tr([A, B]) = 0 identically.",
                                ),
                                equation=r"\mathbb{E}_{U_-}[\partial_k C] = \frac{i}{2 D} \operatorname{Tr}(\rho_0)\operatorname{Tr}\!\left(\left[V_k, U_+^\dagger H U_+\right]\right) = 0",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 3 · Cálculo del segundo momento mediante identidad de Weingarten",
                                    en="Step 3 · Second moment evaluation via Weingarten 2-design calculus",
                                ),
                                explanation=BiText(
                                    es="Suponiendo que U_+ y U_- son 2-diseños independientes de dimensión D = 2^n, aplicamos la fórmula de Weingarten ∫ dU Tr(U† A U B) Tr(U† C U D). Para un proyector global H = |0…0⟩⟨0…0|, Tr(H²) = 1 y los denominadores introducen D² - 1 = 2^{2n} - 1, produciendo decaimiento exponencial en n.",
                                    en="Assuming independent 2-designs for U_+ and U_- in dimension D = 2^n, apply the Weingarten formula for ∫ dU Tr(U† A U B) Tr(U† C U D). For global projector H = |0…0⟩⟨0…0|, Tr(H²) = 1 while denominators scale as D² - 1 = 2^{2n} - 1, giving exponential decay.",
                                ),
                                equation=r"\operatorname{Var}(\partial_k C) = \mathbb{E}\big[(\partial_k C)^2\big] \le \frac{\operatorname{Tr}(H^2) \operatorname{Tr}(\rho_0^2)}{2^{2n} - 1} \cdot \text{poly}(n) \in O(2^{-n})",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 4 · Cota de Chebyshev y costo exponencial en shots",
                                    en="Step 4 · Chebyshev bound and exponential shot complexity",
                                ),
                                explanation=BiText(
                                    es="Para resolver una pendiente de magnitud objetivo ε con precisión estadística σ_shot ~ 1/√N_shots, necesitamos N_shots >= 1/ε². Cuando Var(∂_k C) ~ 2^-n, la probabilidad de inicializar en una región con |∂_k C| >= 2^{-n/4} cae exponencialmente y el entrenamiento estocástico colapsa.",
                                    en="Resolving a target gradient magnitude ε above shot noise σ_shot ~ 1/√N_shots demands N_shots >= 1/ε². When Var(∂_k C) ~ 2^-n, resolving gradients with non-vanishing probability forces exponentially scaling shot budgets.",
                                ),
                                equation=r"P\big(|\partial_k C| \ge \epsilon\big) \le \frac{\operatorname{Var}(\partial_k C)}{\epsilon^2} \implies N_{\text{shots}} \in \Omega\!\left(\frac{2^n}{\epsilon^2}\right)",
                            ),
                        ],
                        takeaway=BiText(
                            es="La concentración de medida en dimensión 2^n convierte cualquier paisaje variacional de 2-diseño en una meseta exponencialmente plana donde la optimización por gradiente requiere recursos exponenciales.",
                            en="Measure concentration in 2^n dimensions turns any 2-design variational landscape into an exponentially flat plateau where gradient optimization requires exponential resources.",
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-bp-local-vs-global",
                        prompt=BiText(
                            es="Comprueba antes de seguir: incluso con circuitos de poca profundidad O(1), Cerezo et al. (Nature Comm. 2021) demostraron que elegir una función de costo GLOBAL |0…0⟩⟨0…0| en lugar de una LOCAL (1−Z_i)/2 induce Barren Plateaus. ¿Por qué?",
                            en="Quick Check: even at shallow O(1) circuit depth, choosing a GLOBAL cost projector |0…0⟩⟨0…0| triggers Barren Plateaus whereas local Pauli sums Z_i do not. Why?",
                        ),
                        options=[
                            BiText(
                                es="Porque la probabilidad inicial de coincidir en n bits cae como 1/2ⁿ",
                                en="Because matching all n bits simultaneously decays as ~1/2ⁿ",
                            ),
                            BiText(
                                es="Porque los observables Pauli locales dejan de ser hermíticos válidos en profundidad O(1)",
                                en="Because local single-qubit Pauli Z sums cease to stay Hermitian observables at O(1) depth",
                            ),
                            BiText(
                                es="Porque la compuerta Hadamard pierde unitariedad en profundidades constantes sobre QPU",
                                en="Because Hadamard layers lose exact unitarity at O(1) constant circuit depth on QPU",
                            ),
                        ],
                        correct_index=0,
                        misconception_tag="barren-plateau",
                        explanation=BiText(
                            es="El objetivo global |0…0⟩⟨0…0| forma una 'aguja en un pajar' exponencial de área 2⁻ⁿ incluso con 1 capa; costos locales ∑ (I − Z_i)/2 mantienen varianza polinomial en profundidad O(log n).",
                            en="Global projectors form an exponentially tiny needle-in-a-haystack target (width ~2⁻ⁿ); replacing them with local cost sums preserves trainability at shallow depth.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Formulación de QAOA para MaxCut y Optimización Combinatoria en Grafos",
                        en="2. QAOA Formulation for MaxCut & Combinatorial Graph Optimization",
                    ),
                    body=BiText(
                        es=(
                            "El **Algoritmo Cuántico de Optimización Aproximada (QAOA)**, introducido por Farhi, Goldstone y Gutmann (2014), evita los *ansätze* genéricos sin estructura construyendo un circuito inspirado en la trotterización de una evolución adiabática sobre un grafo $G = (V, E)$ con pesos $w_{ij} > 0$.\n\n"
                            "El problema **MaxCut** busca particionar los vértices $V$ en dos conjuntos $S$ y $\\bar{S}$ ($z_i \\in \\{+1, -1\\}$) maximizando la suma de pesos de las aristas que cruzan la partición. Asignando el operador de Pauli $Z_i$ a cada vértice, una arista $(i, j)$ está cortada si y solo si $Z_i Z_j = -1$, por lo que el Hamiltoniano de costo y el mezclador transversal valen:\n\n"
                            "$$H_C = \\sum_{(i, j) \\in E} \\frac{w_{ij}}{2}(I - Z_i Z_j), \\qquad H_M = \\sum_{j=1}^{n} X_j$$\n\n"
                            "Partiendo de la superposición uniforme $|+\\rangle^{\\otimes n}$ (estado base de $-H_M$), QAOA alterna $p$ capas del separador de fase $U_C(\\gamma_l) = e^{-i \\gamma_l H_C}$ y del mezclador transversal $U_M(\\beta_l) = e^{-i \\beta_l H_M}$, con únicamente $2p$ ángulos variacionales en total:\n"
                            "* **Compilación exacta de $U_C(\\gamma_l)$**: puesto que todos los términos $Z_i Z_j$ conmutan entre sí en la base computacional, $e^{-i \\gamma_l H_C}$ se factoriza exactamente sin error de Trotter en puertas de dos qubits `Rzz(-w_ij * gamma_l)` (equivalente a `CX(i,j) - Rz(-w_ij * gamma_l) - CX(i,j)`), totalizando $p |E|$ puertas entrelazantes de dos qubits.\n"
                            "* **Compilación paralela de $U_M(\\beta_l)$**: $e^{-i \\beta_l \\sum X_j}$ se descompone en rotaciones locales paralelas `Rx(2 * beta_l)` de profundidad uno sobre cada vértice del grafo.\n\n"
                            "**Análisis exacto para $p = 1$, localidad de grafo y concentración de parámetros:** en grafos $d$-regulares sin triángulos con $p=1$, el valor esperado de cada arista admite una fórmula analítica cerrada independiente de $|V|$ (Farhi et al., 2014). En el grafo triángulo $K_3$ ($|V|=3$, $|E|=3$, corte máximo $C_{\\max} = 2$), el estado inicial $|+++\\rangle$ ya asigna $6/8 = 75\\%$ de probabilidad a cortes óptimos. Con una sola capa $p=1$ en los ángulos $(\\gamma^*, \\beta^*) \\approx (0.6545, 1.2763)$, la interferencia constructiva eleva la probabilidad de corte óptimo a $P_{\\text{cut}} \\approx 99.89\\%$. Más aún, en grafos aleatorios $d$-regulares de un mismo ensemble, los ángulos óptimos $(\\vec{\\gamma}^*, \\vec{\\beta}^*)$ exhiben **concentración de parámetros**, permitiendo transferir ángulos preentrenados desde instancias pequeñas sin reoptimizar desde cero."
                        ),
                        en=(
                            "The **Quantum Approximate Optimization Algorithm (QAOA)**, introduced by Farhi, Goldstone, and Gutmann (2014), replaces unstructured generic ansätze with a problem-tailored circuit inspired by Trotterized adiabatic evolution on a weighted graph $G = (V, E)$ with edge weights $w_{ij} > 0$.\n\n"
                            "The **MaxCut** objective partitions vertices $V$ into two subsets ($z_i \\in \\{+1, -1\\}$) to maximize total weight across cut edges. Mapping vertex $i$ to Pauli $Z_i$, edge $(i, j)$ is cut if and only if $Z_i Z_j = -1$, yielding the diagonal cost Hamiltonian and non-commuting transverse mixer:\n\n"
                            "$$H_C = \\sum_{(i, j) \\in E} \\frac{w_{ij}}{2}(I - Z_i Z_j), \\qquad H_M = \\sum_{j=1}^{n} X_j$$\n\n"
                            "Starting from the uniform superposition $|+\\rangle^{\\otimes n}$ (ground state of $-H_M$), QAOA applies $p$ alternating layers of cost phase separation $U_C(\\gamma_l) = e^{-i \\gamma_l H_C}$ and mixing $U_M(\\beta_l) = e^{-i \\beta_l H_M}$, requiring only $2p$ variational parameters total:\n"
                            "* **Exact compilation of $U_C(\\gamma_l)$**: because every $Z_i Z_j$ pair commutes mutually in the computational basis, $e^{-i \\gamma_l H_C}$ factorizes with zero Trotter error into native `Rzz(-w_ij * gamma_l)` gates (equivalently `CX(i,j) - Rz(-w_ij * gamma_l) - CX(i,j)`), totaling $p |E|$ two-qubit entangling gates.\n"
                            "* **Parallel compilation of $U_M(\\beta_l)$**: $e^{-i \\beta_l \\sum X_j}$ executes in depth-one parallel single-qubit `Rx(2 * beta_l)` rotations across all vertices.\n\n"
                            "**Exact $p = 1$ behavior, graph locality, and parameter concentration:** on triangle-free $d$-regular graphs at $p=1$, the expected cut value admits a closed-form analytical expression independent of graph size $|V|$ (Farhi et al., 2014). On the 3-node triangle $K_3$ ($|V|=3$, $|E|=3$, optimal cut $C_{\\max} = 2$), uniform $|+++\\rangle$ already places $6/8 = 75\\%$ probability mass on optimal cuts. At $p=1$ optimal angles $(\\gamma^*, \\beta^*) \\approx (0.6545, 1.2763)$, constructive phase interference amplifies optimal cut probability to $P_{\\text{cut}} \\approx 99.89\\%$. Moreover, across random $d$-regular graphs from the same ensemble, optimal $(\\vec{\\gamma}^*, \\vec{\\beta}^*)$ vectors exhibit **parameter concentration**, enabling zero-shot angle transfer from small training instances."
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Diagnóstico Experimental: Paisajes Global vs. Local y Verificación QAOA en K₃",
                        en="3. Experimental Diagnostics: Global vs. Local Landscapes & K₃ QAOA Verification",
                    ),
                    body=BiText(
                        es=(
                            "Para observar en laboratorio numérico la diferencia práctica entre los dos regímenes de Barren Plateaus, medimos mediante Parameter-Shift exacto la varianza empírica de $\\partial_{\\theta_0} C(\\vec{\\theta})$ sobre un *ansatz* aleatorio `ry + cz` con profundidad lineal $L = 2n$ al variar $n \\in \\{2, 4, 6\\}$ qubits. Antes de las capas variacionales aplicamos una rotación inicial $R_y(\\pi/4)^{\\otimes n}$ para romper la simetría trivial alrededor del estado base $|0\\dots 0\\rangle$ y evitar gradientes artificialmente nulos en el origen:\n\n"
                            "* **Costo global** $H_{\\text{global}} = |0\\dots 0\\rangle\\langle 0\\dots 0|$: en $n = 2$, la varianza es manejable ($\\sim 10^{-2}$), por lo que un optimizador con $N = 10^3$ *shots* (desviación estándar estadística $\\sigma_{\\text{shot}} \\approx 0.03$) distingue la pendiente sin dificultad. Al subir a $n = 6$ ($2^6 = 64$), la varianza del gradiente cae bruscamente en órdenes de magnitud por debajo del piso de muestreo finito, paralizando el descenso de gradiente.\n"
                            "* **Costo local** $H_{\\text{local}} = Z_{n-1}$: en el mismo circuito de profundidad $L = 2n$, la varianza también decae conforme $L$ crece hacia un 2-diseño unitario, pero se mantiene varios órdenes de magnitud por encima del proyector global en la zona intermedia, confirmando que la localidad del observable atenúa el colapso temprano.\n\n"
                            "En paralelo, comprobamos directamente en Qiskit 2.x la amplificación de QAOA $p=1$ sobre el triángulo $K_3$: aplicando `h([0,1,2])`, `rzz(gamma, i, j)` sobre las 3 aristas y `rx(2*beta, q)`, verificamos que $(\\gamma, \\beta) = (0.6545, 1.27627)$ concentra el $99.89\\%$ de probabilidad en los 6 bitstrings de corte válido fuera de `000` y `111`, demostrando cómo un *ansatz* estructurado concentra masa de probabilidad con solo dos parámetros. Este contraste numérico ilustra la regla práctica fundamental de QML: no es el número bruto de parámetros lo que bloquea el entrenamiento, sino la ausencia de estructura inductiva y la desalineación entre el generador del circuito y el observable medido."
                        ),
                        en=(
                            "To observe the practical difference between both barren-plateau regimes directly in simulation, we evaluate exact Parameter-Shift gradient variance $\\operatorname{Var}(\\partial_{\\theta_0} C)$ on a random `ry + cz` ansatz of linear depth $L = 2n$ across $n \\in \\{2, 4, 6\\}$ qubits. Prior to the variational blocks we apply an initial $R_y(\\pi/4)^{\\otimes n}$ layer to break trivial symmetries around $|0\\dots 0\\rangle$ and prevent artificially zeroed derivatives at initialization:\n\n"
                            "* **Global projector cost** $H_{\\text{global}} = |0\\dots 0\\rangle\\langle 0\\dots 0|$: at $n = 2$, gradient variance sits near $\\sim 10^{-2}$, easily resolved above the $N = 10^3$-shot statistical floor ($\\sigma_{\\text{shot}} \\approx 0.03$). Yet by $n = 6$ ($2^6 = 64$), gradient variance plunges orders of magnitude beneath finite-shot noise, stalling stochastic gradient descent completely unless shot counts scale exponentially.\n"
                            "* **Local Pauli cost** $H_{\\text{local}} = Z_{n-1}$: on the exact same circuit, variance still decays once $L = 2n$ approaches a full 2-design, yet remains orders of magnitude larger than the global projector at shallow-to-moderate depth, confirming that observable locality substantially delays early variance collapse.\n\n"
                            "In parallel, we verify $p=1$ QAOA amplification on triangle graph $K_3$ in Qiskit 2.x: applying `h([0,1,2])`, edge `rzz(gamma, i, j)` gates, and `rx(2*beta, q)` mixers at $(\\gamma, \\beta) = (0.6545, 1.27627)$ concentrates $99.89\\%$ of probability mass onto the 6 valid MaxCut bitstrings excluding `000` and `111`, illustrating how problem-structured circuits achieve high fidelity with just two parameters. This numerical contrast underscores a central design principle in QML: trainability is governed not merely by raw parameter count, but by whether circuit generators align structurally with the measured problem Hamiltonian."
                        ),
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
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Colapso Global vs. Local (n=2,4,6) y Amplificación QAOA K₃ > 99.5%",
                            en="Worked Example · Global vs. Local Variance Collapse (n=2,4,6) & K₃ QAOA > 99.5%",
                        ),
                        problem=BiText(
                            es="Mide con Parameter-Shift la varianza del gradiente en un circuito ry+cz de L=2n capas comparando el proyector global |0…0⟩⟨0…0| frente al observable local Z_{n-1} para n=2, 4, 6, y verifica después que QAOA p=1 en K₃ supera P_cut > 0.995.",
                            en="Measure Parameter-Shift gradient variance on an L=2n ry+cz circuit comparing global |0…0⟩⟨0…0| against local Z_{n-1} across n=2, 4, 6, then verify K₃ p=1 QAOA reaches P_cut > 0.995.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="Paso 1 · Construir el ansatz ry+cz parametrizado con L=2n capas",
                                    en="Step 1 · Construct the parameterized ry+cz ansatz of depth L=2n",
                                ),
                                explanation=BiText(
                                    es="Inicializamos cada qubit con ry(pi/4) seguido de 2n capas de rotaciones ry(theta) y entrelazadores cz en cadena lineal, evitando simetrías triviales en |0…0⟩.",
                                    en="Initialize each qubit with ry(pi/4) followed by 2n layers of ry(theta) rotations and linear-chain cz entanglers to avoid trivial |0…0⟩ symmetries.",
                                ),
                                equation=r"U(\vec{\theta}) = \prod_{l=1}^{2n}\left(\prod_{q=0}^{n-2} \text{CZ}_{q,q+1}\right)\left(\prod_{q=0}^{n-1} R_y(\theta_{l,q})\right) R_y^{\otimes n}(\pi/4)",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 2 · Evaluar ∂_0 C para el costo global y el costo local",
                                    en="Step 2 · Compute ∂_0 C for both global and local observables",
                                ),
                                explanation=BiText(
                                    es="Muestreamos 25 puntos aleatorios uniformes en [0, 2*pi) y evaluamos el gradiente exacto ±pi/2 sobre probabilities()[0] (global) y sobre I^{⊗(n-1)} Z (local), comparando las varianzas al crecer n.",
                                    en="Sample 25 random parameter vectors in [0, 2*pi) and evaluate exact ±pi/2 gradients for probabilities()[0] (global) and I^{⊗(n-1)} Z (local) as n increases.",
                                ),
                                equation=r"\partial_0 C = \frac{C(\theta_0 + \pi/2) - C(\theta_0 - \pi/2)}{2}",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 3 · Ejecutar el circuito QAOA p=1 sobre el triángulo K₃",
                                    en="Step 3 · Execute p=1 QAOA circuit on triangle graph K₃",
                                ),
                                explanation=BiText(
                                    es="Aplicamos Hadamard en 3 qubits, tres puertas rzz(0.6545) sobre las aristas (0,1), (1,2), (0,2) y mezcladores rx(2 * 1.27627). Sumamos las probabilidades de los 6 bitstrings de corte válido excluyendo '000' y '111'.",
                                    en="Apply Hadamards on 3 qubits, three edge gates rzz(0.6545) on (0,1), (1,2), (0,2), and mixers rx(2 * 1.27627). Sum probabilities across the 6 cut bitstrings excluding '000' and '111'.",
                                ),
                                equation=r"P_{\text{cut}}(0.6545, 1.27627) = 1 - P(000) - P(111) > 0.995",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 4 · Contrastar presupuesto de shots frente a la varianza medida",
                                    en="Step 4 · Contrast shot budget requirements against measured variance",
                                ),
                                explanation=BiText(
                                    es="A partir de las varianzas impresas para n=2, 4, 6 y del éxito P_cut > 0.995 en K₃, comparamos el requisito N_shots ~ 1/Var frente al tamaño constante de 2 parámetros en QAOA p=1.",
                                    en="From the printed variances at n=2, 4, 6 and P_cut > 0.995 on K₃, contrast N_shots ~ 1/Var scaling against the constant 2-parameter footprint of p=1 QAOA.",
                                ),
                                equation=r"N_{\text{shots}}^{\text{HEA}}(n=6) \gg N_{\text{shots}}^{\text{HEA}}(n=2), \qquad P_{\text{cut}}^{K_3}(p=1) \approx 0.9989",
                            ),
                        ],
                        result=BiText(
                            es="La varianza global colapsa rápidamente desde n=2 a n=6 mientras el paisaje K₃ de QAOA p=1 amplifica los cortes válidos hasta P_cut ≈ 0.998860.",
                            en="Global variance collapses sharply from n=2 to n=6 while p=1 QAOA on K₃ amplifies valid cuts to P_cut ≈ 0.998860.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
                            "def hea_circuit(n: int, params: np.ndarray, layers: int) -> Statevector:\n"
                            "    qc = QuantumCircuit(n)\n"
                            "    for q in range(n):\n"
                            "        qc.ry(math.pi / 4.0, q)\n"
                            "    idx = 0\n"
                            "    for _ in range(layers):\n"
                            "        for q in range(n):\n"
                            "            qc.ry(float(params[idx]), q)\n"
                            "            idx += 1\n"
                            "        for q in range(n - 1):\n"
                            "            qc.cz(q, q + 1)\n"
                            "    return Statevector.from_instruction(qc)\n\n"
                            "rng = np.random.default_rng(7)\n"
                            "for n in (2, 4, 6):\n"
                            "    layers = 2 * n\n"
                            "    g_global, g_local = [], []\n"
                            "    local_op = SparsePauliOp.from_list([('I' * (n - 1) + 'Z', 1.0)])\n"
                            "    for _ in range(25):\n"
                            "        p = rng.uniform(0.0, 2.0 * math.pi, size=layers * n)\n"
                            "        pp, pm = p.copy(), p.copy()\n"
                            "        pp[0] += math.pi / 2.0\n"
                            "        pm[0] -= math.pi / 2.0\n"
                            "        svp = hea_circuit(n, pp, layers)\n"
                            "        svm = hea_circuit(n, pm, layers)\n"
                            "        g_global.append(0.5 * (float(svp.probabilities()[0]) - float(svm.probabilities()[0])))\n"
                            "        ep = float(np.real(svp.expectation_value(local_op)))\n"
                            "        em = float(np.real(svm.expectation_value(local_op)))\n"
                            "        g_local.append(0.5 * (ep - em))\n"
                            "    print(f'n={n}, L={layers}: Var(global)={np.var(g_global):.6e}, Var(local)={np.var(g_local):.6e}')\n\n"
                            "gamma, beta = 0.6545, 1.27627\n"
                            "qc = QuantumCircuit(3)\n"
                            "qc.h([0, 1, 2])\n"
                            "for i, j in ((0, 1), (1, 2), (0, 2)):\n"
                            "    qc.rzz(gamma, i, j)\n"
                            "for q in range(3):\n"
                            "    qc.rx(2.0 * beta, q)\n"
                            "probs = Statevector.from_instruction(qc).probabilities_dict()\n"
                            "p_cut = sum(v for k, v in probs.items() if k not in ('000', '111'))\n"
                            "print(f'K3 QAOA p=1 P_cut(gamma={gamma}, beta={beta}) = {p_cut:.6f}')\n"
                            "assert p_cut > 0.995\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. La Tensión Entrenabilidad-Simulabilidad y Álgebras de Lie Dinámicas (DLA)",
                        en="4. The Trainability-Simulability Tension & Dynamical Lie Algebras (DLA)",
                    ),
                    body=BiText(
                        es=(
                            "Durante años, gran parte de la literatura intentó diseñar *ansätze* variacionales con **ausencia demostrable de Barren Plateaus** mediante restricciones simétricas o arquitecturas locales. Sin embargo, Cerezo et al. (Nature Communications, 2025) unificaron estos resultados mediante la teoría de representaciones del **Álgebra de Lie Dinámica (DLA)** $\\mathfrak{g} = \\langle i H_1, \\dots, i H_K \\rangle_{\\text{Lie}}$ generada por los generadores de las compuertas del circuito bajo conmutadores anidados $[i H_a, i H_b]$.\n\n"
                            "El teorema central establece que, bajo inicialización aleatoria y profundidad suficiente para mezclar uniformemente en el subgrupo generado $e^{\\mathfrak{g}}$, la varianza del gradiente escala inversamente con la dimensión del álgebra de Lie:\n\n"
                            "$$\\operatorname{Var}_{\\vec{\\theta}}[\\partial_k C] \\propto \\frac{1}{\\dim(\\mathfrak{g})}$$\n\n"
                            "**Ejemplos concretos y paradoja de simulabilidad clásica:** en circuitos *hardware-efficient* universales sin simetría, $\\mathfrak{g} \\cong \\mathfrak{su}(2^n)$ tiene dimensión $\\dim(\\mathfrak{g}) = 4^n - 1 \\in O(4^n)$, por lo que el circuito resiste simulación clásica directa pero sufre irremediablemente un Barren Plateau. En cambio, en circuitos de *matchgates* o el modelo de Ising transverso 1D (TFIM), $\\dim(\\mathfrak{g}) = O(n^2)$ es polinomial: los gradientes permanecen entrenables, pero **esa misma dimensión polinomial permite simular el circuito clásicamente** mediante algoritmos $\\mathfrak{g}$-sim o propagación de operadores de Pauli en el espacio adjunto de dimensión $\\dim(\\mathfrak{g})$.\n\n"
                            "**¿Dónde reside entonces la frontera genuina de QML?** Este resultado descarta el entrenamiento aleatorio desde cero sobre arquitecturas universales genéricas, orientando la investigación hacia tres salidas fuera del supuesto de 2-diseño aleatorio:\n"
                            "1. **Inicialización informada (*warm-start*)**: arrancar dentro de un valle prometedor obtenido por relajación clásica o redes tensoriales, de modo que nunca se muestrea uniformemente el paisaje global.\n"
                            "2. **QML geométrico con simetrías físicas**: restringir $\\mathfrak{g}$ a sectores conservados donde la simulación clásica aún resulte costosa en grado polinomial alto o para observables fuera del álgebra.\n"
                            "3. **Datos nativamente cuánticos**: procesar directamente estados coherentes procedentes de sensores cuánticos o simulación química sin cuello de botella de codificación clásica."
                        ),
                        en=(
                            "For several years, QML research sought variational ansätze with **provable absence of barren plateaus** via symmetry constraints or restricted circuit topologies. Cerezo et al. (Nature Communications, 2025) unified these results through the representation theory of the **Dynamical Lie Algebra (DLA)** $\\mathfrak{g} = \\langle i H_1, \\dots, i H_K \\rangle_{\\text{Lie}}$ generated by nested commutators $[i H_a, i H_b]$ of the circuit gate generators.\n\n"
                            "Under random initialization deep enough to mix uniformly over the generated Lie group $e^{\\mathfrak{g}}$, gradient variance scales inversely with the DLA dimension:\n\n"
                            "$$\\operatorname{Var}_{\\vec{\\theta}}[\\partial_k C] \\propto \\frac{1}{\\dim(\\mathfrak{g})}$$\n\n"
                            "**Concrete examples and the classical simulability paradox:** for generic universal hardware-efficient ansätze lacking symmetries, $\\mathfrak{g} \\cong \\mathfrak{su}(2^n)$ has dimension $\\dim(\\mathfrak{g}) = 4^n - 1 \\in O(4^n)$, avoiding trivial classical simulation yet inevitably hitting a barren plateau. Conversely, for matchgate circuits or 1D transverse-field Ising models (TFIM), $\\dim(\\mathfrak{g}) = O(n^2)$ scales polynomially: gradients stay trainable, yet **that same polynomial dimension enables efficient classical simulation** via $\\mathfrak{g}$-sim or Pauli propagation inside the $\\dim(\\mathfrak{g})$-dimensional adjoint representation.\n\n"
                            "**Where does genuine QML advantage remain?** This theorem rules out unstructured random initialization on universal circuits and steers frontier research toward regimes violating the random 2-design assumption:\n"
                            "1. **Informed warm-starts**: initializing parameters inside a promising local basin derived from classical SDP relaxations or tensor-network pre-training, bypassing uniform global exploration over the entire Lie group.\n"
                            "2. **Geometric equivariant QML**: aligning circuit generators with physical conservation laws and permutation symmetries to compress effective Hilbert subspaces without exposing cheap classical adjoint simulation across all observables.\n"
                            "3. **Genuine quantum data**: feeding coherent quantum states directly from quantum sensors, transducers, or many-body quantum chemistry simulations without classical input-encoding bottlenecks."
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-dla-simulability",
                        prompt=BiText(
                            es="¿Por qué sorprendió al campo el resultado de Cerezo et al. sobre la 'paradoja entre ausencia de Barren Plateaus y simulabilidad clásica'?",
                            en="Why did Cerezo et al.'s theorem linking 'provable absence of Barren Plateaus' to 'classical simulability' reshape QML research?",
                        ),
                        options=[
                            BiText(
                                es="Porque demostró que ningún par de qubits puede sostener entrelazamiento coherente",
                                en="Because it proved multi-qubit gates cannot generate true coherent entanglement",
                            ),
                            BiText(
                                es="Porque prohibió ejecutar heurísticas QAOA sobre grafos combinatorios reales",
                                en="Because it ruled out variational QAOA circuits on real combinatorial graphs",
                            ),
                            BiText(
                                es="Porque diseños entrenables se confinan a un DLA simulable",
                                en="Because trainable designs collapse to simulable DLAs",
                            ),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="Evitar explorar el espacio exponencial completo evita el desvanecimiento O(2⁻ⁿ), pero si el subespacio resultante es pequeño también lo es la complejidad clásica, empujando hacia warm-starts fuera del régimen aleatorio.",
                            en="Escaping O(2⁻ⁿ) variance at random initialization often compresses the effective Lie algebra to polynomial size, pointing research toward informed warm-starts and genuine quantum data.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="5. Barren Plateaus por Ruido, Warm-Start QAOA y Cota de Goemans-Williamson",
                        en="5. Noise-Induced Barren Plateaus, Warm-Start QAOA & Goemans-Williamson",
                    ),
                    body=BiText(
                        es=(
                            "Incluso cuando diseñamos un observable estrictamente local y un circuito poco entrelazado, el hardware cuántico real impone un techo duro conocido como **Noise-Induced Barren Plateau (NIBP)** (Wang et al., 2021). Si cada capa $l$ de un circuito de profundidad $L$ sufre un canal depolarizante local de tasa $q \\in (0, 1)$, la pureza del estado se contrae exponencialmente hacia el estado máximamente mixto $I/2^n$ y el gradiente queda acotado exponencialmente en la **profundidad** $L$:\n\n"
                            "$$\\left|\\frac{\\partial C(\\vec{\\theta})}{\\partial \\theta_k}\\right| \\le G(n) \\cdot e^{-\\alpha q L} \\implies N_{\\text{shots}} \\in \\Omega\\left(e^{2 \\alpha q L}\\right)$$\n\n"
                            "A diferencia del Barren Plateau libre de ruido, ni cambiar a costos locales ni elegir inicializaciones cuidadosas evita el NIBP si $L$ crece linealmente con $n$ sin corrección de errores cuánticos (QEC). En dispositivos NISQ, esto limita la profundidad variacional útil a unas pocas decenas de capas de dos qubits antes de que la relación señal-ruido caiga bajo el piso estadístico.\n\n"
                            "**Ingeniería práctica de QAOA frente a Goemans-Williamson:** para MaxCut en grafos arbitrarios, el algoritmo clásico de programación semidefinida (SDP) de Goemans-Williamson garantiza en tiempo polinomial una razón de aproximación $\\alpha_{\\text{GW}} \\approx 0.87856$. En contraste, QAOA estándar con $p = 1$ es un algoritmo puramente local de radio 1 sobre el grafo y en instancias duras queda por debajo de $0.878$, requiriendo profundidades $p$ mayores donde el ruido físico ya atenúa la fidelidad.\n\n"
                            "**Warm-Start QAOA y QAOA Recursivo (RQAOA):** para superar el techo de $p = 1$, Egger et al. (2021) propusieron **Warm-Start QAOA**: se resuelve primero la relajación continua SDP/QP clásica obteniendo ángulos sesgados $\\theta_i^* \\in [0, \\pi]$ para preparar el estado producto $\\bigotimes_i R_y(\\theta_i^*)|0\\rangle$, y **se adapta el mezclador** $H_M^{\\text{ws}} = \\sum_i (\\cos\\theta_i^* Z_i + \\sin\\theta_i^* X_i)$ de modo que el estado inicial sesgado siga siendo su estado base exacto. De forma complementaria, **RQAOA** evalúa las correlaciones $\\langle Z_i Z_j \\rangle$ de baja profundidad, fija el par con mayor magnitud $|\\langle Z_i Z_j \\rangle|$ sustituyendo $Z_j \\leftarrow \\operatorname{sgn}(\\langle Z_i Z_j \\rangle) Z_i$, y reduce recursivamente el grafo hasta resolverlo exactamente en clásico."
                        ),
                        en=(
                            "Even when using strictly local observables and shallow entanglement, real hardware introduces a hard depth ceiling known as a **Noise-Induced Barren Plateau (NIBP)** (Wang et al., 2021). Under local depolarizing noise of rate $q \\in (0, 1)$ per layer across circuit depth $L$, state purity contracts exponentially toward the maximally mixed state $I/2^n$, bounding gradient magnitudes exponentially in **depth** $L$:\n\n"
                            "$$\\left|\\frac{\\partial C(\\vec{\\theta})}{\\partial \\theta_k}\\right| \\le G(n) \\cdot e^{-\\alpha q L} \\implies N_{\\text{shots}} \\in \\Omega\\left(e^{2 \\alpha q L}\\right)$$\n\n"
                            "Unlike noise-free barren plateaus, neither local cost functions nor clever parameter initializations can rescue NIBP once $L$ scales linearly with $n$ without fault-tolerant error correction, capping noisy NISQ variational depths at a few dozen two-qubit layers before signal falls beneath the shot-noise floor. Furthermore, standard error mitigation techniques such as zero-noise extrapolation cannot bypass this exponential shot overhead, because rescaling a vanishingly noisy expectation still amplifies variance exponentially with circuit depth.\n\n"
                            "**Benchmarking QAOA against Goemans-Williamson:** on general MaxCut graphs, the classical Goemans-Williamson semidefinite programming (SDP) relaxation runs in polynomial time with a worst-case approximation ratio guarantee of $\\alpha_{\\text{GW}} \\approx 0.87856$. Standard $p=1$ QAOA sees only radius-1 graph neighborhoods around each edge and generally trails $0.878$ on large regular graphs unless depth $p$ grows high enough that hardware noise degrades state fidelity.\n\n"
                            "**Warm-Start QAOA and Recursive QAOA (RQAOA):** to boost shallow-depth performance, Egger et al. (2021) introduced **Warm-Start QAOA**: one solves a classical SDP/QP relaxation first to obtain biased product angles $\\theta_i^* \\in [0, \\pi]$, prepares $\\bigotimes_i R_y(\\theta_i^*)|0\\rangle$ instead of uniform $|+\\rangle^{\\otimes n}$, and **adapts the mixer Hamiltonian** to $H_M^{\\text{ws}} = \\sum_i (\\cos\\theta_i^* Z_i + \\sin\\theta_i^* X_i)$ so the warm-started product state remains its exact ground eigenstate and preserves adiabatic continuity as $p \\to \\infty$. Complementarily, **RQAOA** inspects low-depth two-point correlations $\\langle Z_i Z_j \\rangle$, eliminates the highest-magnitude pair via $Z_j \\leftarrow \\operatorname{sgn}(\\langle Z_i Z_j \\rangle) Z_i$, and reduces the graph recursively until the residual instance becomes classically exact."
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="variational",
                preset_id="qaoa_k3",
                title=BiText(
                    es="Mapa de Calor 2D QAOA MaxCut en Grafo Triángulo K₃",
                    en="2D QAOA MaxCut Heatmap Explorer on Triangle Graph K₃",
                ),
                instructions=BiText(
                    es="Haz clic sobre el paisaje P_cut(γ, β) de QAOA p=1 para inspeccionar en vivo cómo los ángulos óptimos amplifican la probabilidad de corte de 75% (azar uniforme) a 99.9%.",
                    en="Click across the 2D p=1 QAOA P_cut(γ, β) heatmap to inspect how optimal mixing and cost angles amplify MaxCut probability from 75% to 99.9%.",
                ),
                missions=[
                    LabMission(
                        id="mission-qaoa-heatmap",
                        title=BiText(
                            es="Misión POE: Encuentra el máximo periódico en el paisaje QAOA K₃",
                            en="POE Mission: Locate the Periodic Peak in QAOA K₃ Landscape",
                        ),
                        poe_predict_prompt=BiText(
                            es="En QAOA p=1 sobre el triángulo K₃ (3 vértices, corte máximo = 2 de 3 aristas), al inicializar al azar (γ=0, β=0) sobre |+++⟩, ¿qué probabilidad de obtener un bitstring de corte máximo (excluyendo '000' y '111') tienes antes de optimizar?",
                            en="In p=1 QAOA on triangle K₃ (3 nodes, max cut = 2 of 3 edges), at initial angles (γ=0, β=0) on |+++⟩, what probability hits a max-cut bitstring (anything except '000' and '111') before optimizing?",
                        ),
                        poe_predict_options=[
                            BiText(es="0%, porque |+++⟩ no contiene ningún término válido de corte", en="0%, since uniform |+++⟩ holds zero weight on max-cut strings"),
                            BiText(es="50%, pues la mitad de los 8 bitstrings cortan exactamente 2 aristas", en="50%, since half of the 8 bitstrings cut cleanly across 2 edges"),
                            BiText(es="75% (6 de los 8 estados base cortan 2 aristas; luego QAOA lo sube a ~99.9%)", en="75% (6 of 8 bitstrings cut 2 edges; QAOA then amplifies it toward ~99.9%)"),
                            BiText(es="100% ya desde el inicio sin necesidad de ajustar ningún parámetro", en="100% immediately from initialization with no parameter tuning needed"),
                        ],
                        poe_predict_correct=2,
                        goal=BiText(
                            es="Explora el mapa de calor 2D `qaoa_k3` seleccionando zonas brillantes hasta observar cómo la probabilidad de corte supera el 95%.",
                            en="Inspect the 2D `qaoa_k3` heatmap by clicking peak zones to observe cut probability rising cleanly past 95%.",
                        ),
                        verify_kind="vqe_accurate",
                        verify_params={"preset": "qaoa_k3", "min_cut_prob": 0.9},
                        explain_prompt=BiText(
                            es="Observa también los valles oscuros: elegir mal los ángulos en paisajes variacionales puede incluso empeorar al propio azar uniforme (75%).",
                            en="Also inspect the dark valleys: poor angles drop well below uniform guessing (75%), underscoring why structured initializations matter for deep QAOA.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-barren-plateau",
                    prompt=BiText(
                        es="¿Qué significa que un circuito variacional QML sufra un Barren Plateau?",
                        en="What does it mean when a variational QML circuit suffers from a Barren Plateau?",
                    ),
                    options=[
                        BiText(
                            es="La varianza del gradiente cae O(2⁻ⁿ), exigiendo shots exponenciales",
                            en="Gradient variance decays O(2⁻ⁿ), requiring exponential shots",
                        ),
                        BiText(
                            es="El optimizador clásico converge prematuramente al mínimo global exacto en dos pasos",
                            en="The classical optimizer converges too rapidly to the exact global minimum in two steps",
                        ),
                        BiText(
                            es="El ansatz usa exclusivamente puertas Clifford y se vuelve clásicamente integrable",
                            en="The ansatz uses solely Clifford primitives and trains via closed-form lookup tables",
                        ),
                        BiText(
                            es="El ruido de lectura física fuerza al estado hacia |0⟩ provocando gradiente infinito",
                            en="Physical readout noise relaxes the circuit to |0⟩ yielding infinite gradients",
                        ),
                    ],
                    correct_index=0,
                    misconception_tag="barren-plateau",
                    explanation=BiText(
                        es="En un Barren Plateau casi todo punto aleatorio tiene gradiente exponencialmente cercano a cero, indistinguible del ruido estadístico de los shots.",
                        en="In a barren plateau almost every initial parameter region is exponentially flat, drowned out by finite-shot sampling noise.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Cuál es la causa geométrica de fondo que produce los Barren Plateaus cuando un ansatz profundo se vuelve altamente expresivo (2-diseño de Haar)?",
                        en="Tier 2 (Reasoning): What underlying geometry triggers Barren Plateaus when deep ansätze approach high expressivity (Haar 2-designs)?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Concentración de medida en espacios de Hilbert de dimensión N = 2ⁿ: vectores aleatorios son casi ortogonales entre sí, haciendo que los valores esperados concentren exponencialmente en su media.",
                            en="Concentration of measure in exponentially large Hilbert space (dim 2ⁿ): nearly all random unitaries map expectations tightly around a constant mean, flattening gradients as O(2⁻ⁿ).",
                        ),
                        BiText(
                            es="El optimizador clásico Adam se queda atascado en mínimos locales agudos muy profundos donde la segunda derivada es inmensa.",
                            en="Classical optimizers like Adam get trapped inside extremely narrow sharp local minima with huge positive Hessian curvature.",
                        ),
                        BiText(
                            es="La regla Parameter-Shift pierde su factor 1/2 cada vez que encadenamos más de tres capas entrelazantes CNOT.",
                            en="The Parameter-Shift rule loses its analytical exactness whenever more than three entangling CNOT layers are composed.",
                        ),
                        BiText(
                            es="Los algoritmos variacionales violan la regla de Born cuando superan 10 qubits y provocan sobreajuste clásico por exceso de datos.",
                            en="Variational circuits violate the Born rule above 10 qubits and fail simply from classical training-set overfitting.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="No es sobreajuste ni mínimos estrechos: es un paisaje gigantescamente plano causado por concentración de medida en ℂ^{2^n}, que también pueden provocar el exceso de ruido o observables globales.",
                        en="Barren plateaus stem from measure concentration across ℂ^{2^n} (as well as global cost functions or hardware noise), rather than tiny narrow minima.",
                    ),
                ),
                QuizQuestion(
                    id="q2-qaoa-layers",
                    prompt=BiText(
                        es="En QAOA, ¿cuáles son los dos operadores alternados por capa p?",
                        en="In QAOA, what are the two alternating operators applied per layer p?",
                    ),
                    options=[
                        BiText(
                            es="Transformada de Fourier QFT directa seguida de QFT⁻¹ inversa en cada iteración",
                            en="Forward QFT followed by inverse QFT⁻¹ at every single variational loop step",
                        ),
                        BiText(
                            es="Medición proyectiva intermedia y reinicio completo a cero de ancillas auxiliares",
                            en="Mid-circuit projective readout followed by unconditional reset of auxiliary qubits",
                        ),
                        BiText(
                            es="Costo e^{-iγH_C} y mezclador transversal e^{-iβ∑X_j}",
                            en="Cost phase e^{-iγH_C} and transverse mixer e^{-iβ∑X_j}",
                        ),
                        BiText(
                            es="Dos capas consecutivas idénticas de Hadamard H sobre todo el registro cuántico",
                            en="Two consecutive identical layers of global Hadamard gates across all qubits",
                        ),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="QAOA discretiza una evolución adiabática alternando fases de costo H_C (diagonal en Z) y rotaciones mezcladoras X.",
                        en="QAOA alternates cost phases H_C (diagonal in Z) with non-commuting X mixer rotations.",
                    ),
                ),
                QuizQuestion(
                    id="q3-bp-noise",
                    prompt=BiText(
                        es="¿Qué ocurre con el paisaje variacional de un circuito profundo incluso si usamos un observable local cuando el hardware tiene ruido depolarizante por capa?",
                        en="Even if we pick a local cost observable, what happens to the variational landscape as circuit depth grows under hardware depolarizing noise?",
                    ),
                    options=[
                        BiText(
                            es="El ruido aleatorio acelera la convergencia global al suavizar mínimos falsos locales",
                            en="Depolarizing noise speeds gradient convergence by smoothing fake local traps",
                        ),
                        BiText(
                            es="NIBP: el ruido contrae hacia I/2ⁿ y aplana los gradientes",
                            en="NIBP: states contract toward I/2ⁿ flattening gradients",
                        ),
                        BiText(
                            es="Las pendientes obtenidas por Parameter-Shift divergen hacia infinito positivo",
                            en="Parameter-Shift expectation slopes diverge unboundedly toward positive infinity",
                        ),
                    ],
                    correct_index=1,
                    misconception_tag="purity-vs-trace",
                    explanation=BiText(
                        es="A diferencia del BP libre de ruido (evitable con costos locales), el BP inducido por ruido aplana el paisaje independientemente del ansatz si la profundidad escala linealmente sin QEC.",
                        en="Hardware noise flattens gradients exponentially in depth regardless of observable locality, capping noisy NISQ variational depth.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Mecanismo): ¿Por qué un observable local como Z_0 NO protege a un circuito ruidoso de profundidad lineal L = O(n) frente a un Noise-Induced Barren Plateau?",
                        en="Tier 2 (Mechanism): Why does a local observable like Z_0 fail to protect a noisy circuit of linear depth L = O(n) from a Noise-Induced Barren Plateau?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque los observables locales conmutan con todo canal depolarizante y anulan las mediciones antes de la última capa",
                            en="Because local observables commute with every depolarizing channel and cancel measurements before the final layer",
                        ),
                        BiText(
                            es="Porque la contracción exponencial de pureza hacia I/2ⁿ atenúa todo operador de Pauli no identidad como q^L",
                            en="Because exponential purity contraction toward I/2ⁿ damps every non-identity Pauli observable by factor q^L",
                        ),
                        BiText(
                            es="Porque la regla Parameter-Shift deja de conservar la traza Tr(ρ) = 1 cuando existen más de dos puertas de ruido",
                            en="Because the Parameter-Shift rule violates Tr(ρ) = 1 whenever more than two noisy layers are stacked",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Cada capa depolarizante multiplica las componentes de Bloch y Pauli no triviales por un factor contracción q < 1, de modo que ⟨Z_0⟩ decae como q^L sin importar que el observable sea local de peso 1.",
                        en="Each depolarizing layer scales non-identity Pauli components by contraction factor q < 1, damping ⟨Z_0⟩ exponentially as q^L despite weight-1 locality.",
                    ),
                ),
                QuizQuestion(
                    id="q4-qaoa-maxcut-weight",
                    prompt=BiText(
                        es="En MaxCut sobre un grafo no ponderado, cada arista (i, j) contribuye (1 − Z_i Z_j)/2 al costo de corte. ¿Cuánto aporta esa fórmula si los dos vértices están en lados OPUESTOS (ej. q_i=0, q_j=1)?",
                        en="In MaxCut, each edge (i, j) contributes (1 − Z_i Z_j)/2 to the cut value. What value does this term return when vertices i and j lie in OPPOSITE partitions (e.g., 0 and 1)?",
                    ),
                    options=[
                        BiText(
                            es="(1 − (+1)(−1))/2 = +1 (arista cortada)",
                            en="(1 − (+1)(−1))/2 = +1 (cut edge)",
                        ),
                        BiText(
                            es="0 porque los signos opuestos anulan el producto dentro del paréntesis",
                            en="0 because opposing spin eigenvalues cancel out inside the bracket",
                        ),
                        BiText(
                            es="−1 penalizando los vértices situados en particiones alternas opuestas",
                            en="−1 penalizing vertices placed across opposite graph clusters",
                        ),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Z|0⟩ = +1|0⟩ y Z|1⟩ = −1|1⟩, por lo que Z_i Z_j = −1 cuando difieren (arista cortada = 1) y +1 cuando coinciden (arista no cortada = 0).",
                        en="Opposite bits give Z_i Z_j = −1 -> (1−(−1))/2 = +1, while equal bits give Z_i Z_j = +1 -> 0.",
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
                QuizQuestion(
                    id="q6-qaoa-warm-start",
                    prompt=BiText(
                        es="En Warm-Start QAOA (Egger et al., 2021), si inicializamos los qubits con un estado producto sesgado obtenido de una relajación SDP clásica en lugar de |+⟩^⊗n, ¿qué ajuste crítico debe hacerse en el mezclador H_M?",
                        en="In Warm-Start QAOA (Egger et al., 2021), when initializing qubits in a biased product state from a classical SDP relaxation instead of |+⟩^⊗n, what critical change must be made to the mixer H_M?",
                    ),
                    options=[
                        BiText(
                            es="Eliminar el Hamiltoniano de costo H_C completamente durante las primeras capas de optimización",
                            en="Remove the cost Hamiltonian H_C completely during all early variational optimization layers",
                        ),
                        BiText(
                            es="Sustituir el mezclador por una cascada fija de puertas CNOT sin parámetros β entrenables",
                            en="Replace the mixer with a fixed CNOT cascade carrying zero trainable β rotation parameters",
                        ),
                        BiText(
                            es="Forzar siempre β_l = 0 en todas las capas para evitar que el estado inicial pierda coherencia",
                            en="Fix β_l = 0 across all layers so the biased initial state never loses amplitude coherence",
                        ),
                        BiText(
                            es="Adaptar H_M para que el estado sesgado sea su autoestado base",
                            en="Adapt H_M so the biased state remains its exact ground eigenstate",
                        ),
                    ],
                    correct_index=3,
                    misconception_tag="barren-plateau",
                    explanation=BiText(
                        es="Si mantuviéramos el mezclador estándar ∑ X_j, el estado sesgado de la relajación SDP no sería un autoestado del mezclador y perdería el principio adiabático en el límite p → ∞; adaptando H_M cada qubit rota alrededor de su eje inicial.",
                        en="Keeping the standard ∑ X_j mixer means the biased SDP state is not an eigenstate of the mixer, breaking adiabatic continuity; adapting H_M aligns each mixer axis with its biased initial state.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-qml-nibp-shots",
                    prompt=BiText(
                        es="En un circuito variacional ruidoso, un modelo ideal sin ruido requiere $N_{{\\text{{base}}}} = {n_base}$ shots para resolver el gradiente. Debido a un Noise-Induced Barren Plateau, la amplitud del gradiente cae por un factor de amortiguamiento $r_{{\\text{{damp}}}} = {r_damp}$ (reduciendo la varianza en $r_{{\\text{{damp}}}}^2$). ¿Cuántos shots $N_{{\\text{{req}}}}$ se necesitan para conservar la misma relación señal-ruido?",
                        en="On a noisy variational circuit, an ideal noiseless run requires $N_{{\\text{{base}}}} = {n_base}$ shots to resolve the gradient. Under a Noise-Induced Barren Plateau, gradient amplitude is damped by factor $r_{{\\text{{damp}}}} = {r_damp}$ (shrinking gradient variance by $r_{{\\text{{damp}}}}^2$). How many shots $N_{{\\text{{req}}}}$ are needed to preserve the same signal-to-noise ratio?",
                    ),
                    unit="shots",
                    numeric_answer=4000.0,
                    tolerance=1.0,
                    formula_hint=BiText(
                        es="$N_{{\\text{{req}}}} = \\frac{{N_{{\\text{{base}}}}}}{{r_{{\\text{{damp}}}}^2}}$ con $N_{{\\text{{base}}}} = {n_base}$ y $r_{{\\text{{damp}}}} = {r_damp}$",
                        en="$N_{{\\text{{req}}}} = \\frac{{N_{{\\text{{base}}}}}}{{r_{{\\text{{damp}}}}^2}}$ with $N_{{\\text{{base}}}} = {n_base}$ and $r_{{\\text{{damp}}}} = {r_damp}$",
                    ),
                    explanation=BiText(
                        es="Como el error estadístico de muestreo escala como $1/\\sqrt{{N}}$, compensar una atenuación de señal por factor $r_{{\\text{{damp}}}} = {r_damp}$ exige multiplicar los shots por $1/{r_damp}^2$, dando ${n_base} / ({r_damp}^2)$ shots.",
                        en="Since statistical sampling error scales as $1/\\sqrt{{N}}$, compensating signal damping by factor $r_{{\\text{{damp}}}} = {r_damp}$ requires scaling shots by $1/{r_damp}^2$, yielding ${n_base} / ({r_damp}^2)$ shots.",
                    ),
                    misconception_tag="barren-plateau",
                    variants=[
                        NumericVariant(params={"n_base": 1000, "r_damp": 0.5}, numeric_answer=4000.0),
                        NumericVariant(params={"n_base": 500, "r_damp": 0.25}, numeric_answer=8000.0),
                        NumericVariant(params={"n_base": 200, "r_damp": 0.2}, numeric_answer=5000.0),
                    ],
                ),
                NumericQuestion(
                    id="num-qml-qaoa-params",
                    prompt=BiText(
                        es="Implementas QAOA de profundidad $p = {p_layers}$ capas para MaxCut sobre un grafo con $|E| = {e_edges}$ aristas usando una puerta nativa `Rzz` por cada arista en cada capa separadora de costo. ¿Cuántas puertas `Rzz` de dos qubits contiene el circuito completo?",
                        en="You compile a $p = {p_layers}$-layer QAOA circuit for MaxCut on a graph with $|E| = {e_edges}$ edges using one native `Rzz` gate per edge in each cost phase-separator layer. How many two-qubit `Rzz` gates appear in the full circuit?",
                    ),
                    unit="gates",
                    numeric_answer=60.0,
                    tolerance=0.1,
                    formula_hint=BiText(
                        es="$N_{{\\text{{RZZ}}}} = p \\cdot |E|$ con $p = {p_layers}$ y $|E| = {e_edges}$",
                        en="$N_{{\\text{{RZZ}}}} = p \\cdot |E|$ with $p = {p_layers}$ and $|E| = {e_edges}$",
                    ),
                    explanation=BiText(
                        es="Cada una de las $p = {p_layers}$ capas aplica el operador $\\exp(-i \\gamma_l H_C)$ con $|E| = {e_edges}$ términos $Z_i Z_j$, generando exactamente ${p_layers} \\cdot {e_edges}$ puertas `Rzz`.",
                        en="Each of the $p = {p_layers}$ layers executes $\\exp(-i \\gamma_l H_C)$ across $|E| = {e_edges}$ pairwise $Z_i Z_j$ terms, yielding ${p_layers} \\cdot {e_edges}$ `Rzz` gates.",
                    ),
                    variants=[
                        NumericVariant(params={"p_layers": 4, "e_edges": 15}, numeric_answer=60.0),
                        NumericVariant(params={"p_layers": 6, "e_edges": 12}, numeric_answer=72.0),
                        NumericVariant(params={"p_layers": 5, "e_edges": 18}, numeric_answer=90.0),
                    ],
                ),
                NumericQuestion(
                    id="num-qml-maxcut-ratio",
                    prompt=BiText(
                        es="Sobre un grafo cuyo corte máximo óptimo exacto vale $C_{{\\max}} = {c_max}$, un circuito QAOA entrenado alcanza una energía de corte esperada $\\langle H_C \\rangle = {exp_cut}$. Calcula la razón de aproximación $\\alpha = \\langle H_C \\rangle / C_{{\\max}}$.",
                        en="On a graph whose exact optimal MaxCut value is $C_{{\\max}} = {c_max}$, a trained QAOA circuit achieves expected cut value $\\langle H_C \\rangle = {exp_cut}$. Compute the approximation ratio $\\alpha = \\langle H_C \\rangle / C_{{\\max}}$.",
                    ),
                    unit="",
                    numeric_answer=0.875,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$\\alpha = \\frac{{\\langle H_C \\rangle}}{{C_{{\\max}}}}$ con $\\langle H_C \\rangle = {exp_cut}$ y $C_{{\\max}} = {c_max}$",
                        en="$\\alpha = \\frac{{\\langle H_C \\rangle}}{{C_{{\\max}}}}$ with $\\langle H_C \\rangle = {exp_cut}$ and $C_{{\\max}} = {c_max}$",
                    ),
                    explanation=BiText(
                        es="La razón de aproximación divide la esperanza muestreada $\\langle H_C \\rangle = {exp_cut}$ entre el óptimo exacto $C_{{\\max}} = {c_max}$, permitiendo comparar directamente frente a la cota clásica $0.87856$ de Goemans-Williamson.",
                        en="The approximation ratio divides expected cut $\\langle H_C \\rangle = {exp_cut}$ by the exact optimum $C_{{\\max}} = {c_max}$, benchmarking QAOA against the classical $0.87856$ Goemans-Williamson threshold.",
                    ),
                    variants=[
                        NumericVariant(params={"exp_cut": 10.5, "c_max": 12}, numeric_answer=0.875),
                        NumericVariant(params={"exp_cut": 7.2, "c_max": 8}, numeric_answer=0.90),
                        NumericVariant(params={"exp_cut": 13.6, "c_max": 16}, numeric_answer=0.85),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Does provable absence of barren plateaus imply classical simulability?",
                    authors_or_org="M. Cerezo et al. / Los Alamos National Lab (Nature Communications)",
                    year=2025,
                    url="https://arxiv.org/abs/2312.09121",
                ),
                Reference(
                    title="Barren plateaus in quantum neural network training landscapes",
                    authors_or_org="J. R. McClean, S. Boixo, V. N. Smelyanskiy, R. Babbush, H. Neven (Nature Communications)",
                    year=2018,
                    url="https://www.nature.com/articles/s41467-018-07090-4",
                ),
                Reference(
                    title="Cost function dependent barren plateaus in shallow parametrized quantum circuits",
                    authors_or_org="M. Cerezo, A. Sone, T. Volkoff, L. Cincio, P. J. Coles (Nature Communications)",
                    year=2021,
                    url="https://www.nature.com/articles/s41467-021-21728-w",
                ),
                Reference(
                    title="Noise-induced barren plateaus in variational quantum algorithms",
                    authors_or_org="S. Wang, E. Fontana, M. Cerezo, K. Sharma, A. Sone, L. Cincio, P. J. Coles (Nature Communications)",
                    year=2021,
                    url="https://www.nature.com/articles/s41467-021-27045-6",
                ),
            ],
            tags=["barren-plateaus", "qaoa", "maxcut", "qml-limits"],
        ),
        Lesson(
            id="qml-annealing-adiabatic",
            track_id="spec-qml",
            order=3,
            title=BiText(
                es="Teorema Adiabático, Quantum Annealing y Problemas QUBO Industriales",
                en="Adiabatic Theorem, Quantum Annealing & Industrial QUBO Problems",
            ),
            summary=BiText(
                es="Capítulo universitario: derivación del Teorema Adiabático y transiciones Landau-Zener, álgebra QUBO y artefactos de restricciones de Lucas, conversión QUBO-Ising, minor-embedding, rango dinámico DAC y drivers no estocásticos.",
                en="University chapter: Adiabatic Theorem derivation and Landau-Zener transitions, QUBO algebra and Lucas constraint gadgets, QUBO-to-Ising conversion, minor-embedding, DAC dynamic range, and non-stoquastic drivers.",
            ),
            difficulty="advanced",
            estimated_minutes=60,
            prerequisites=["qml-barren-qaoa"],
            learning_objectives=[
                BiText(
                    es="Derivar la condición adiabática T ≫ ||dH/ds|| / Δ_min² y analizar el cierre de brecha espectral en transiciones de fase de primer orden.",
                    en="Derive the adiabatic condition T ≫ ||dH/ds|| / Δ_min² and analyze spectral gap closure at first-order phase transitions.",
                ),
                BiText(
                    es="Transformar problemas combinatorios con restricciones duras en matrices QUBO cuadráticas y hamiltonianos de Ising mediante x_i = (1 − Z_i)/2.",
                    en="Convert constrained combinatorial problems into quadratic QUBO matrices and Ising Hamiltonians via x_i = (1 − Z_i)/2.",
                ),
                BiText(
                    es="Evaluar limitaciones físicas de annealers analógicos (minor-embedding, ruptura de cadenas, precisión DAC de 5 a 8 bits y excitaciones térmicas).",
                    en="Evaluate analog quantum annealer hardware constraints (minor-embedding, chain breaks, 5-to-8 bit DAC precision, and thermal excitations).",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Teorema Adiabático Cuántico, Transiciones Landau-Zener y Brechas Espectrales",
                        en="1. Quantum Adiabatic Theorem, Landau-Zener Transitions & Spectral Gaps",
                    ),
                    body=BiText(
                        es=(
                            "Mientras los circuitos digitales como QAOA discretizan la evolución en capas de compuertas lógicas, la **Computación Cuántica Adiabática (AQC)** y el **Quantum Annealing** interpolan de forma continua en un tiempo total $T$ entre un Hamiltoniano inicial $H_0$ cuyo estado fundamental $|\\phi_0(0)\\rangle$ es trivial de preparar y un Hamiltoniano problema $H_P$ cuyo estado base codifica la solución óptima:\n\n"
                            "$$H(s) = A(s)\\,H_0 + B(s)\\,H_P \\quad (\\text{lineal: } (1-s)H_0 + s H_P), \\qquad s = \\frac{t}{T} \\in [0, 1]$$\n\n"
                            "El caso estándar emplea el campo transverso $H_0 = -\\sum_{i=1}^n X_i$, cuyo estado base único es la superposición uniforme $|+\\rangle^{\\otimes n}$. A medida que $s$ avanza de $0$ a $1$, los niveles energéticos instantáneos $E_0(s) < E_1(s) \\le \\dots$ varían continuamente. La separación crítica $\\Delta(s) = E_1(s) - E_0(s)$ suele alcanzar un **cruce evitado** con brecha mínima $\\Delta_{\\min} = \\min_{s\\in[0,1]} \\Delta(s)$.\n\n"
                            "**Condición de adiabaticidad y fórmula de Landau-Zener:** para suprimir las transiciones diabáticas del estado fundamental $|\\phi_0(s)\\rangle$ hacia el primer excitado $|\\phi_1(s)\\rangle$, el tiempo total de recocido $T$ debe crecer inversamente al cuadrado de la brecha mínima:\n\n"
                            "$$T \\gg \\max_{s \\in [0, 1]} \\frac{\\left|\\langle \\phi_1(s) | \\frac{dH}{ds} | \\phi_0(s) \\rangle\\right|}{\\Delta(s)^2}, \\qquad P_{\\text{LZ}} = \\exp\\left(-\\frac{\\pi \\Delta_{\\min}^2}{2\\hbar |\\alpha|}\\right)$$\n\n"
                            "En el modelo de dos niveles de Landau-Zener con velocidad de barrido $|\\alpha| \\propto 1/T$, cualquier intento de acelerar el recocido por debajo de $1/\\Delta_{\\min}^2$ induce transiciones diabáticas exponenciales fuera del estado fundamental. Esto explica la frontera entre problemas tratables y difíciles: las transiciones de fase cuánticas de segundo orden suelen presentar brechas polinomiales $\\Delta_{\\min} \\in \\Omega(1/\\operatorname{poly}(n))$, mientras que las instancias NP-duras con **transiciones de fase de primer orden** exhiben cruces evitados exponencialmente estrechos donde $\\Delta_{\\min} \\in O(e^{-c n})$. Asimismo, modular localmente la velocidad de barrido $ds/dt \\propto \\Delta(s)^2$ (como demostraron Roland y Cerf en la búsqueda adiabática de Grover) permite recuperar aceleraciones cuadráticas $O(\\sqrt{N})$ frente al tiempo lineal $O(N)$ de una rampa uniforme, aunque exige conocer de antemano la localización del cruce evitado."
                        ),
                        en=(
                            "While gate-model algorithms such as QAOA discretize dynamics into unitary gate sequences, **Adiabatic Quantum Computation (AQC)** and **Quantum Annealing** continuously interpolate over total duration $T$ from a simple initial Hamiltonian $H_0$ with easily prepared ground state $|\\phi_0(0)\\rangle$ to a problem Hamiltonian $H_P$ encoding the optimal solution:\n\n"
                            "$$H(s) = A(s)\\,H_0 + B(s)\\,H_P \\quad (\\text{linear: } (1-s)H_0 + s H_P), \\qquad s = \\frac{t}{T} \\in [0, 1]$$\n\n"
                            "The standard transverse-field driver $H_0 = -\\sum_{i=1}^n X_i$ initializes the register in the uniform superposition $|+\\rangle^{\\otimes n}$. As $s$ sweeps from $0$ to $1$, instantaneous eigenvalues $E_0(s) < E_1(s) \\le \\dots$ evolve continuously and typically encounter an **avoided level crossing** of minimum spectral gap $\\Delta_{\\min} = \\min_{s\\in[0,1]} (E_1(s) - E_0(s))$.\n\n"
                            "**Adiabatic condition and Landau-Zener formula:** to suppress diabatic leakage from the ground state $|\\phi_0(s)\\rangle$ into the first excited state $|\\phi_1(s)\\rangle$, total anneal time $T$ must scale inversely with the squared minimum gap:\n\n"
                            "$$T \\gg \\max_{s \\in [0, 1]} \\frac{\\left|\\langle \\phi_1(s) | \\frac{dH}{ds} | \\phi_0(s) \\rangle\\right|}{\\Delta(s)^2}, \\qquad P_{\\text{LZ}} = \\exp\\left(-\\frac{\\pi \\Delta_{\\min}^2}{2\\hbar |\\alpha|}\\right)$$\n\n"
                            "In the two-level Landau-Zener model with sweep velocity $|\\alpha| \\propto 1/T$, sweeping faster than $1/\\Delta_{\\min}^2$ triggers diabatic excitations out of the ground state. This spectral geometry separates tractable and hard optimization landscapes: second-order quantum phase transitions typically maintain polynomial gaps $\\Delta_{\\min} \\in \\Omega(1/\\operatorname{poly}(n))$, whereas hard combinatorial instances exhibiting **first-order phase transitions** develop exponentially closing gaps $\\Delta_{\\min} \\in O(e^{-c n})$. Furthermore, locally modulating the instantaneous sweep speed $ds/dt \\propto \\Delta(s)^2$ (as shown by Roland and Cerf for adiabatic Grover search) recovers the quadratic $O(\\sqrt{N})$ speedup over the $O(N)$ runtime of a uniform linear ramp, provided the avoided-crossing location is known."
                        ),
                    ),
                    equations=[
                        r"H(s) = (1 - s)H_0 + s H_P, \quad s = \frac{t}{T} \in [0, 1], \quad T \gg \frac{\|\frac{dH}{ds}\|}{\Delta_{\min}^2}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · Teorema Adiabático y Cota Perturbativa T ~ 1/Δ_min²",
                            en="Formal Proof · Quantum Adiabatic Theorem & Perturbative Bound T ~ 1/Δ_min²",
                        ),
                        summary=BiText(
                            es="Derivación desde la ecuación de Schrödinger dependiente del tiempo hasta la dependencia cuadrática inversa en Δ_min.",
                            en="Derivation from the time-dependent Schrödinger equation to the inverse-square scaling in Δ_min.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="Paso 1 · Expansión en la base propia instantánea de H(s)",
                                    en="Step 1 · Expansion in the instantaneous eigenbasis of H(s)",
                                ),
                                explanation=BiText(
                                    es="Reescribimos la ecuación de Schrödinger i d|ψ⟩/ds = T H(s)|ψ⟩ usando s = t/T (ħ=1) y expandimos |ψ(s)⟩ en los autoestados instantáneos |φ_k(s)⟩ separando la fase dinámica θ_k(s) = -T ∫_0^s E_k(u) du.",
                                    en="Rewrite Schrödinger's equation i d|ψ⟩/ds = T H(s)|ψ⟩ in dimensionless time s = t/T (ħ=1) and expand |ψ(s)⟩ in instantaneous eigenstates |φ_k(s)⟩, factoring out dynamical phase θ_k(s) = -T ∫_0^s E_k(u) du.",
                                ),
                                equation=r"|\psi(s)\rangle = \sum_{k} c_k(s)\, e^{-i T \int_0^s E_k(u)\,du}\, |\phi_k(s)\rangle",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 2 · Acoplamiento no adiabático mediante la derivada de H(s)",
                                    en="Step 2 · Off-diagonal coupling via Hellmann-Feynman differentiation",
                                ),
                                explanation=BiText(
                                    es="Derivando H(s)|φ_0(s)⟩ = E_0(s)|φ_0(s)⟩ respecto a s y proyectando sobre ⟨φ_m(s)| (m != 0), expresamos el término de acoplamiento geométrico ⟨φ_m|φ̇_0⟩ directamente en función de dH/ds y la brecha espectral.",
                                    en="Differentiating H(s)|φ_0(s)⟩ = E_0(s)|φ_0(s)⟩ with respect to s and projecting onto ⟨φ_m(s)| (m != 0) isolates the geometric coupling ⟨φ_m|φ̇_0⟩ in terms of dH/ds and the energy gap.",
                                ),
                                equation=r"\langle \phi_m(s) | \dot{\phi}_0(s) \rangle = \frac{\langle \phi_m(s) | \dot{H}(s) | \phi_0(s) \rangle}{E_0(s) - E_m(s)}, \qquad (m \neq 0)",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 3 · Integración por partes de la fase oscilatoria rápida",
                                    en="Step 3 · Integration by parts of the rapidly oscillating phase",
                                ),
                                explanation=BiText(
                                    es="Partiendo de c_0(0)=1 y aproximando c_0(s)≈1 al primer orden, la amplitud excitada c_m(1) es la integral de -⟨φ_m|φ̇_0⟩ exp(i T ∫ (E_m - E_0) du). Integrar por partes extrae un factor adicional 1/[T(E_m - E_0)], elevando el denominador al cuadrado.",
                                    en="With c_0(0)=1 and c_0(s)≈1 to leading order, excited amplitude c_m(1) integrates -⟨φ_m|φ̇_0⟩ exp(i T ∫ (E_m - E_0) du). Integration by parts pulls down a second factor 1/[T(E_m - E_0)], squaring the gap in the denominator.",
                                ),
                                equation=r"|c_1(1)| \le O\!\left(\frac{\max_s |\langle \phi_1 | \dot{H} | \phi_0 \rangle|}{T \, \Delta_{\min}^2}\right)",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 4 · Condición de error ε y puente de Trotter con QAOA",
                                    en="Step 4 · Error threshold ε and Trotter bridge to QAOA",
                                ),
                                explanation=BiText(
                                    es="Exigiendo probabilidad de excitación |c_1(1)|² <= ε se deduce la escala T >= ||dH/ds|| / (√ε Δ_min²). Al discretizar exp(-i ∫ H(t) dt) en p pasos de Trotter Δt = T/p se recuperan las capas alternadas de QAOA con ángulos proporcionales a Δt.",
                                    en="Requiring excitation probability |c_1(1)|² <= ε yields T >= ||dH/ds|| / (√ε Δ_min²). Discretizing exp(-i ∫ H(t) dt) into p Trotter steps Δt = T/p directly recovers alternating QAOA layers with angles scaling with Δt.",
                                ),
                                equation=r"P_{\text{err}} = |c_1(1)|^2 \le \epsilon \implies T \in \Omega\!\left(\frac{\|\dot{H}\|}{\sqrt{\epsilon}\,\Delta_{\min}^2}\right)",
                            ),
                        ],
                        takeaway=BiText(
                            es="La brecha espectral mínima Δ_min entra al cuadrado en el tiempo adiabático porque controla tanto el acoplamiento instantáneo como la frecuencia de oscilación de la fase relativa.",
                            en="The minimum spectral gap Δ_min enters squared in the adiabatic runtime because it governs both instantaneous eigenstate coupling and relative dynamical phase cancellation.",
                        ),
                    ),
                    checkpoint=QuizQuestion(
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
                            es="Para x_i ∈ {0, 1}, el producto x₁·x₂ es 1 únicamente en el caso prohibido (1,1). Sumar +λ x₁x₂ convierte restricciones lógicas duras en paisaje energético QUBO.",
                            en="For binary variables, x₁·x₂ equals 1 exclusively when both are active; adding +λ x₁x₂ encodes mutual exclusion directly into the energy matrix Q.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Álgebra QUBO, Gadgets de Restricciones y Transformación Exacta a Ising",
                        en="2. QUBO Algebra, Constraint Gadgets & Exact Ising Mapping",
                    ),
                    body=BiText(
                        es=(
                            "Un problema **QUBO** (*Quadratic Unconstrained Binary Optimization*) se formula sobre variables binarias $x \\in \\{0, 1\\}^n$ como la minimización de una forma cuadrática sin restricciones explícitas:\n\n"
                            "$$\\min_{x \\in \\{0,1\\}^n} f(x) = x^T Q x = \\sum_{i=1}^n Q_{ii} x_i + \\sum_{i < j} (Q_{ij} + Q_{ji}) x_i x_j$$\n\n"
                            "Gracias a la **idempotencia binaria** $x_i^2 = x_i$ sobre $\\{0, 1\\}$, todo término lineal $c_i x_i$ se absorbe en la diagonal $Q_{ii}$, y toda expresión polinomial cuadrática queda representada de forma única por una matriz triangular superior $Q$. Cuando un modelo original contiene términos cúbicos o de orden superior (PUBO, como $x_i x_j x_k$), se **cuadratiza** introduciendo variables ancilla $w_{ij}$ y penalizaciones de Rosenberg $+M(3 w_{ij} + x_i x_j - 2 x_i w_{ij} - 2 x_j w_{ij})$ que fuerzan $w_{ij} = x_i x_j$ en el mínimo.\n\n"
                            "**Catálogo de restricciones (Lucas, 2014):** para convertir problemas industriales de logística, horarios o carteras con restricciones duras en QUBO, se añaden términos de penalización cuadrática $\\lambda P(x) \\ge 0$ tales que $P(x) = 0$ si y solo si la restricción se satisface, eligiendo $\\lambda$ estrictamente mayor que la máxima ganancia posible en el objetivo original al violar una restricción:\n"
                            "* **Exclusión mutua** ($x_i + x_j \\le 1$): penalización $+\\lambda x_i x_j$.\n"
                            "* **Codificación One-Hot** ($\\sum_{i=1}^k x_i = 1$): penalización $+\\lambda (\\sum_{i=1}^k x_i - 1)^2$, que al expandir con $x_i^2 = x_i$ da $\\lambda(1 - \\sum x_i + 2\\sum_{i<j} x_i x_j)$.\n"
                            "* **Desigualdades lineales** ($\\sum a_i x_i \\le B$): se introduce un entero auxiliar $s = \\sum_{b=0}^{K-1} 2^b y_b$ con bits de holgura binarios para convertir la desigualdad en igualdad $(\\sum a_i x_i + s - B)^2$.\n\n"
                            "**Mapeo exacto al Hamiltoniano de Ising:** sustituyendo $x_i = \\frac{1 - Z_i}{2}$ (donde $|0\\rangle$ tiene $Z_i = +1 \\implies x_i = 0$, y $|1\\rangle$ tiene $Z_i = -1 \\implies x_i = 1$), cada término cuadrático $c_{ij} x_i x_j$ se expande exactamente:\n\n"
                            "$$c_{ij} x_i x_j = \\frac{c_{ij}}{4}(I - Z_i - Z_j + Z_i Z_j) \\implies H_P = c_0 I + \\sum_{i} h_i Z_i + \\sum_{i<j} J_{ij} Z_i Z_j$$\n\n"
                            "En el plano teórico, Aharonov et al. (2007) demostraron que la computación adiabática universal (con interacciones locales no necesariamente diagonales) es polinomialmente equivalente al modelo de circuitos cuánticos. No obstante, los procesadores comerciales de recocido actuales implementan únicamente hamiltonianos de Ising estocásticos sin corrección de errores universal."
                        ),
                        en=(
                            "A **Quadratic Unconstrained Binary Optimization (QUBO)** problem minimizes an unconstrained quadratic polynomial over binary variables $x \\in \\{0, 1\\}^n$:\n\n"
                            "$$\\min_{x \\in \\{0,1\\}^n} f(x) = x^T Q x = \\sum_{i=1}^n Q_{ii} x_i + \\sum_{i < j} (Q_{ij} + Q_{ji}) x_i x_j$$\n\n"
                            "By **binary idempotency** $x_i^2 = x_i$ on $\\{0, 1\\}$, every linear term $c_i x_i$ folds directly onto the matrix diagonal $Q_{ii}$, allowing any quadratic objective to be stored cleanly in upper-triangular form. Whenever an industrial formulation involves cubic or higher-order products (PUBO, such as $x_i x_j x_k$), **quadratization** introduces an ancilla bit $w_{ij}$ with Rosenberg penalty $+M(3 w_{ij} + x_i x_j - 2 x_i w_{ij} - 2 x_j w_{ij})$ enforcing $w_{ij} = x_i x_j$ at low energy.\n\n"
                            "**Lucas (2014) constraint penalty gadgets:** industrial scheduling, routing, and portfolio problems encode hard feasibility constraints by adding non-negative penalty polynomials $\\lambda P(x) \\ge 0$ such that $P(x) = 0$ if and only if the constraint holds, calibrating $\\lambda$ strictly above the worst-case objective gain achievable by violating feasibility:\n"
                            "* **Mutual exclusion** ($x_i + x_j \\le 1$): add $+\\lambda x_i x_j$.\n"
                            "* **One-Hot selection** ($\\sum_{i=1}^k x_i = 1$): add $+\\lambda (\\sum_{i=1}^k x_i - 1)^2$, which expands via $x_i^2 = x_i$ into $\\lambda(1 - \\sum x_i + 2\\sum_{i<j} x_i x_j)$.\n"
                            "* **Linear inequalities** ($\\sum a_i x_i \\le B$): introduce binary slack bits representing $s = \\sum_{b=0}^{K-1} 2^b y_b$ to convert the inequality into an exact squared equality $(\\sum a_i x_i + s - B)^2$.\n\n"
                            "**Exact algebraic map to an Ising spin Hamiltonian:** substituting $x_i = \\frac{1 - Z_i}{2}$ ($|0\\rangle \\mapsto Z_i=+1 \\implies x_i=0$; $|1\\rangle \\mapsto Z_i=-1 \\implies x_i=1$) expands every pairwise term into Ising couplings and local longitudinal fields:\n\n"
                            "$$c_{ij} x_i x_j = \\frac{c_{ij}}{4}(I - Z_i - Z_j + Z_i Z_j) \\implies H_P = c_0 I + \\sum_{i} h_i Z_i + \\sum_{i<j} J_{ij} Z_i Z_j$$\n\n"
                            "Theoretically, Aharonov et al. (2007) proved that universal adiabatic computation (with non-commuting local terms) is polynomially equivalent to the gate-based circuit model, whereas commercial quantum annealers implement fixed-architecture stoquastic Ising drivers without full fault tolerance."
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Resuelto: Conversión QUBO One-Hot a Ising SparsePauliOp y Brecha Δ_min",
                        en="3. Worked Example: One-Hot QUBO to Ising SparsePauliOp & Spectral Gap Scan",
                    ),
                    body=BiText(
                        es=(
                            "Analicemos paso a paso un problema de selección restringida de 3 variables con penalización **One-Hot** ($\\lambda = 6$), verificando tanto los estados factibles como los penalizados:\n\n"
                            "$$f(x_0, x_1, x_2) = -2 x_0 - 3 x_1 - 4 x_2 + 6(x_0 + x_1 + x_2 - 1)^2$$\n\n"
                            "1. **Expansión algebraica en QUBO y espectro de energías**: usando $x_i^2 = x_i$, $(x_0 + x_1 + x_2 - 1)^2 = 1 - x_0 - x_1 - x_2 + 2(x_0 x_1 + x_1 x_2 + x_0 x_2)$, por lo que $f(x) = 6 - 8 x_0 - 9 x_1 - 10 x_2 + 12(x_0 x_1 + x_1 x_2 + x_0 x_2)$. Los tres estados factibles de peso Hamming 1 alcanzan energías $-2, -3, -4$, teniendo como único mínimo global $x = (0, 0, 1)$ con energía $-4$. Los estados infactibles sufren penalización severa: $f(0,0,0) = +6$, los pares activos superan $+0$ y $f(1,1,1) = +15$.\n"
                            "2. **Sustitución a Ising $x_i = (1 - Z_i)/2$**: cada término $12 x_i x_j$ aporta $3(I - Z_i - Z_j + Z_i Z_j)$, mientras que $-8 x_0 = -4 + 4 Z_0$, $-9 x_1 = -4.5 + 4.5 Z_1$ y $-10 x_2 = -5 + 5 Z_2$. Agrupando coeficientes:\n"
                            "$$H_P = 1.5\\,I - 2.0\\,Z_0 - 1.5\\,Z_1 - 1.0\\,Z_2 + 3.0(Z_0 Z_1 + Z_1 Z_2 + Z_0 Z_2)$$\n"
                            "3. **Convención little-endian en Qiskit y barrido de brecha**: en `SparsePauliOp`, la cadena `'IIZ'` actúa con $Z$ sobre $q_0$ (bit menos significativo a la derecha), `'IZI'` sobre $q_1$ y `'ZII'` sobre $q_2$. Comprobaremos en código que todos los $2^3 = 8$ estados de la diagonal coinciden con $f(x_0, x_1, x_2)$ y extraeremos la brecha espectral mínima $\\Delta_{\\min}$ y su escala adiabática $1/\\Delta_{\\min}^2$ a lo largo de $H(s) = (1-s)H_0 + s H_P$, verificando además que $\\lambda = 6$ separa el óptimo factible ($-4$) por al menos $+3$ unidades respecto a cualquier configuración infactible."
                        ),
                        en=(
                            "Let us work step-by-step through a 3-variable constrained selection QUBO with a **One-Hot** penalty ($\\lambda = 6$), inspecting both feasible and penalized bitstrings:\n\n"
                            "$$f(x_0, x_1, x_2) = -2 x_0 - 3 x_1 - 4 x_2 + 6(x_0 + x_1 + x_2 - 1)^2$$\n\n"
                            "1. **QUBO algebraic expansion and energy spectrum**: applying idempotency $x_i^2 = x_i$ gives $(x_0 + x_1 + x_2 - 1)^2 = 1 - x_0 - x_1 - x_2 + 2(x_0 x_1 + x_1 x_2 + x_0 x_2)$, so $f(x) = 6 - 8 x_0 - 9 x_1 - 10 x_2 + 12(x_0 x_1 + x_1 x_2 + x_0 x_2)$. The three Hamming-weight-1 feasible strings attain energies $-2, -3, -4$, giving unique global optimum $x = (0, 0, 1)$ at $-4$. Violating strings incur heavy penalties: $f(0,0,0) = +6$, weight-2 strings $(1,1,0), (1,0,1), (0,1,1)$ rise to $+1, 0, -1$, and $(1,1,1)$ jumps to $+15$.\n"
                            "2. **Ising substitution $x_i = (1 - Z_i)/2$**: each $12 x_i x_j$ expands to $3(I - Z_i - Z_j + Z_i Z_j)$, while $-8 x_0 = -4 + 4 Z_0$, $-9 x_1 = -4.5 + 4.5 Z_1$, and $-10 x_2 = -5 + 5 Z_2$. Collecting like Pauli terms yields:\n"
                            "$$H_P = 1.5\\,I - 2.0\\,Z_0 - 1.5\\,Z_1 - 1.0\\,Z_2 + 3.0(Z_0 Z_1 + Z_1 Z_2 + Z_0 Z_2)$$\n"
                            "3. **Qiskit little-endian ordering and gap sweep**: in `SparsePauliOp`, `'IIZ'` places $Z$ on qubit $q_0$ (rightmost bit), `'IZI'` on $q_1$, and `'ZII'` on $q_2$. Below we verify all $2^3 = 8$ diagonal eigenvalues match $f(x_0, x_1, x_2)$ identically, confirm that $\\lambda = 6$ separates the feasible minimum ($-4$) by at least $+3$ units from all infeasible states, and extract $\\Delta_{\\min}$ plus adiabatic scale $1/\\Delta_{\\min}^2$ across $H(s) = (1-s)H_0 + s H_P$."
                        ),
                    ),
                    equations=[
                        r"x_i = \frac{1 - Z_i}{2} \implies H_P = 1.5 I - 2.0 Z_0 - 1.5 Z_1 - 1.0 Z_2 + 3.0(Z_0 Z_1 + Z_1 Z_2 + Z_0 Z_2)",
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
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Verificación Espectral Completa de 8 Estados QUBO-Ising y Δ_min",
                            en="Worked Example · Full 8-State QUBO-to-Ising Verification & Adiabatic Gap Scan",
                        ),
                        problem=BiText(
                            es="Verifica en los 8 bitstrings de 3 variables que el Hamiltoniano H_P construido en SparsePauliOp reproduce exactamente f(x_0,x_1,x_2) = -2x_0 - 3x_1 - 4x_2 + 6(x_0+x_1+x_2-1)^2, localiza la energía mínima -4.0 y calcula Δ_min a lo largo del barrido s in [0, 1].",
                            en="Verify across all 8 bitstrings of 3 variables that SparsePauliOp H_P matches f(x_0,x_1,x_2) = -2x_0 - 3x_1 - 4x_2 + 6(x_0+x_1+x_2-1)^2 identically, locate ground energy -4.0, and compute Δ_min along s in [0, 1].",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="Paso 1 · Expandir el polinomio QUBO con idempotencia x_i² = x_i",
                                    en="Step 1 · Expand the QUBO polynomial using idempotency x_i² = x_i",
                                ),
                                explanation=BiText(
                                    es="Multiplicamos (x_0 + x_1 + x_2 - 1)^2 sustituyendo x_i^2 por x_i para reducir el objetivo a términos lineales y bilineales puros.",
                                    en="Expand (x_0 + x_1 + x_2 - 1)^2 replacing x_i^2 with x_i to reduce the objective strictly to linear and pairwise couplings.",
                                ),
                                equation=r"f(x) = 6 - 8x_0 - 9x_1 - 10x_2 + 12(x_0 x_1 + x_1 x_2 + x_0 x_2)",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 2 · Transformar a Pauli Z en orden little-endian de Qiskit",
                                    en="Step 2 · Map to Pauli Z operators in Qiskit little-endian order",
                                ),
                                explanation=BiText(
                                    es="Aplicamos x_i = (1 - Z_i)/2 asignando el qubit 0 al carácter más a la derecha de cada etiqueta Pauli ('IIZ' para Z_0, 'IZI' para Z_1, 'ZII' para Z_2).",
                                    en="Substitute x_i = (1 - Z_i)/2 mapping qubit 0 to the rightmost character of each Pauli string ('IIZ' for Z_0, 'IZI' for Z_1, 'ZII' for Z_2).",
                                ),
                                equation=r"H_P = 1.5 I - 2.0 Z_0 - 1.5 Z_1 - 1.0 Z_2 + 3.0(Z_0 Z_1 + Z_1 Z_2 + Z_0 Z_2)",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 3 · Contrastar la diagonal completa de H_P y escanear Δ(s)",
                                    en="Step 3 · Verify all 8 diagonal energies of H_P and scan Δ(s)",
                                ),
                                explanation=BiText(
                                    es="Comparamos diag(H_P)[idx] contra f(idx & 1, (idx>>1)&1, (idx>>2)&1) para idx=0..7 y diagonalizamos (1-s)H_0 + s H_P en 101 puntos para extraer Δ_min y 1/Δ_min².",
                                    en="Compare diag(H_P)[idx] against f(idx & 1, (idx>>1)&1, (idx>>2)&1) for idx=0..7 and diagonalize (1-s)H_0 + s H_P across 101 points to extract Δ_min and 1/Δ_min².",
                                ),
                                equation=r"E_0 = \min_x f(x) = -4.0, \qquad T_{\text{scale}} = \frac{1}{\Delta_{\min}^2}",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 4 · Evaluar separación energética factible vs. infactible",
                                    en="Step 4 · Verify feasible-vs-infeasible energy separation",
                                ),
                                explanation=BiText(
                                    es="Comprobamos que λ=6 separa el óptimo factible (-4.0) por al menos +3 unidades respecto al mejor estado infactible (-1.0 en x=(0,1,1)), preservando margen frente al ruido analógico.",
                                    en="Confirm λ=6 separates the feasible optimum (-4.0) by at least +3 energy units below the lowest infeasible string (-1.0 at x=(0,1,1)), preserving analog noise margin.",
                                ),
                                equation=r"E(0,0,1) = -4.0 < E(0,1,1) = -1.0 \quad (\Delta_{\text{feas}} = 3.0)",
                            ),
                        ],
                        result=BiText(
                            es="Los 8 bitstrings coinciden con precisión de máquina (< 10^-10), el mínimo global vale -4.0 en x=(0,0,1) y se determina numéricamente la brecha espectral mínima Δ_min.",
                            en="All 8 bitstrings agree to machine precision (< 1e-10), ground energy hits -4.0 at x=(0,0,1), and the minimum spectral gap Δ_min is extracted.",
                        ),
                        verification_code=(
                            "import numpy as np\n"
                            "from qiskit.quantum_info import SparsePauliOp\n\n"
                            "def qubo_val(x0: int, x1: int, x2: int) -> float:\n"
                            "    return -2.0 * x0 - 3.0 * x1 - 4.0 * x2 + 6.0 * (x0 + x1 + x2 - 1) ** 2\n\n"
                            "hp = SparsePauliOp.from_list([\n"
                            "    ('III', 1.5),\n"
                            "    ('IIZ', -2.0), ('IZI', -1.5), ('ZII', -1.0),\n"
                            "    ('IZZ', 3.0), ('ZZI', 3.0), ('ZIZ', 3.0),\n"
                            "])\n"
                            "h0 = SparsePauliOp.from_list([('IIX', -1.0), ('IXI', -1.0), ('XII', -1.0)])\n\n"
                            "diag_hp = np.real(np.diag(hp.to_matrix()))\n"
                            "for idx in range(8):\n"
                            "    x2 = (idx >> 2) & 1\n"
                            "    x1 = (idx >> 1) & 1\n"
                            "    x0 = idx & 1\n"
                            "    q_val = qubo_val(x0, x1, x2)\n"
                            "    assert abs(diag_hp[idx] - q_val) < 1e-10\n"
                            "print('All 8 bitstrings QUBO == Ising HP verified! Ground energy:', float(np.min(diag_hp)))\n\n"
                            "m0, mp = h0.to_matrix(), hp.to_matrix()\n"
                            "min_gap = 1e9\n"
                            "s_min = 0.0\n"
                            "for s in np.linspace(0.0, 1.0, 101):\n"
                            "    evals = np.linalg.eigvalsh((1.0 - s) * m0 + s * mp)\n"
                            "    gap = float(evals[1] - evals[0])\n"
                            "    if gap < min_gap:\n"
                            "        min_gap = gap\n"
                            "        s_min = float(s)\n"
                            "print(f'Min spectral gap Delta_min = {min_gap:.4f} at s = {s_min:.2f}, adiabatic scale 1/Delta^2 = {1.0/(min_gap**2):.2f}')\n"
                            "assert min_gap > 0.0\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Ingeniería de Hardware Analógico: Minor-Embedding, Cadenas y Precisión DAC",
                        en="4. Analog Hardware Engineering: Minor-Embedding, Chains & DAC Precision",
                    ),
                    body=BiText(
                        es=(
                            "Traducir un QUBO algebraico limpio a un procesador superconductor analógico (como las topologías Chimera de grado 6, Pegasus de grado 15 o Zephyr de grado 20) enfrenta tres restricciones físicas severas que determinan el éxito industrial:\n\n"
                            "1. **Minor-Embedding y longitud de cadenas:** un problema QUBO denso (por ejemplo una cartera con covarianzas entre $N$ activos) requiere acoplamientos todos-con-todos $K_N$. Dado que los acopladores físicos en el chip son escasos y locales, cada variable lógica $x_i$ debe mapearse a un subgrafo conexo o **cadena ferromagnética** de $O(N)$ qubits físicos unidos por acoplamientos fuertes $J_{\\text{chain}} < 0$ que fuerzan a todos los espines de la cadena a alinear su signo.\n"
                            "2. **Ruptura térmica de cadenas (*chain breaks*):** los recocedores operan en criostatos alrededor de $T_{\\text{cryo}} \\approx 15\\text{ mK}$ ($k_B T_{\\text{cryo}}/h \\approx 0.3\\text{ GHz}$). Si $|J_{\\text{chain}}|$ es demasiado débil frente a los acoplamientos del problema $J_{ij}$ o al ruido térmico, distintos qubits de una misma cadena colapsan con signos opuestos, obligando a heurísticas de voto mayoritario (*unembedding*) que degradan la calidad de la solución. Por el contrario, un $|J_{\\text{chain}}|$ excesivo congela prematuramente las cadenas durante el recocido.\n"
                            "3. **Compresión de rango dinámico en DACs (5–8 bits):** todo el Hamiltoniano de Ising se normaliza internamente al rango acotado del hardware ($h_i \\in [-4, +4]$, $J_{ij} \\in [-1, +1]$). Si un usuario fija un peso de penalización exagerado $\\lambda = 1000$ frente a diferencias de costo objetivo de orden $\\delta_{\\text{cost}} \\approx 1$, el escalado automático comprime los saltos útiles entre soluciones factibles a $\\delta_{\\text{cost}}/\\lambda = 10^{-3}$, exigiendo más de $\\log_2(1000) \\approx 10$ bits efectivos y cayendo por debajo de la precisión de 5 a 8 bits de los convertidores digital-analógicos (DACs) y del ruido $1/f$ de flujo.\n\n"
                            "Por ello, una formulación QUBO de ingeniería calibra $\\lambda$ justo por encima de la máxima ganancia posible por violar una restricción y ajusta $J_{\\text{chain}}$ empíricamente alrededor del rango de $|J_{ij}|$ del grafo embebido para maximizar simultáneamente la integridad de cadenas y la relación señal-ruido física del chip."
                        ),
                        en=(
                            "Mapping a clean algebraic QUBO onto an analog superconducting quantum annealer (such as sparse degree-6 Chimera, degree-15 Pegasus, or degree-20 Zephyr hardware topologies) encounters three hard physical bottlenecks that govern industrial performance:\n\n"
                            "1. **Minor-Embedding and chain overhead:** dense QUBOs (for instance, all-to-all asset covariance matrices across $N$ portfolio variables) exceed native coupler connectivity. Consequently, each logical variable $x_i$ must be embedded via graph minor algorithms as a connected **ferromagnetic chain** of $O(N)$ physical qubits linked by strong negative couplings $J_{\\text{chain}} < 0$ favoring aligned spins, multiplying total physical qubit count quadratically as $O(N^2)$ for complete graphs.\n"
                            "2. **Thermal chain breaks:** annealers operate in dilution refrigerators near $T_{\\text{cryo}} \\approx 15\\text{ mK}$ ($k_B T_{\\text{cryo}}/h \\approx 0.3\\text{ GHz}$). When $|J_{\\text{chain}}|$ is too weak relative to problem couplings $J_{ij}$ or thermal excitations, physical qubits within the same logical chain disagree upon readout, forcing majority-vote or energy-minimizing unembedding heuristics that degrade solution quality. Conversely, overly large $|J_{\\text{chain}}|$ freezes chains prematurely before global exploration finishes.\n"
                            "3. **Analog DAC dynamic-range compression (5–8 bits):** before execution, the Ising Hamiltonian is rescaled into fixed hardware bounds ($h_i \\in [-4, +4]$, $J_{ij} \\in [-1, +1]$). Choosing an unnecessarily huge constraint penalty $\\lambda = 1000$ against objective gaps $\\delta_{\\text{cost}} \\approx 1$ compresses meaningful energy differences down to $\\delta_{\\text{cost}}/\\lambda = 10^{-3}$, demanding over $\\log_2(1000) \\approx 10$ effective bits and burying feasible optima beneath 5-to-8 bit analog DAC quantization and $1/f$ flux noise.\n\n"
                            "Production QUBO engineering therefore calibrates $\\lambda$ just above the worst-case constraint violation benefit and tunes $|J_{\\text{chain}}|$ carefully near the embedded coupling scale to balance chain integrity against maximum physical signal-to-noise ratio."
                        ),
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
                LessonSection(
                    title=BiText(
                        es="5. Tunelamiento Cuántico vs. Annealing Clásico, Drivers No Estocásticos y Reverse Annealing",
                        en="5. Quantum Tunneling vs. Simulated Annealing, Non-Stoquastic Drivers & Reverse Annealing",
                    ),
                    body=BiText(
                        es=(
                            "Un debate central en optimización física compara el **Quantum Annealing (QA)** con el **Simulated Annealing (SA)** clásico térmico. En SA, el sistema escapa de mínimos locales saltando *por encima* de barreras de energía de altura $\\Delta E$ con probabilidad de Boltzmann $\\exp(-\\Delta E / k_B T)$. En contraste, el campo transverso $-\\Gamma(s)\\sum_i X_i$ en QA acopla estados separados en distancia de Hamming permitiendo **tunelamiento cuántico coherente** *a través* de barreras altas siempre que su ancho $w$ en espacio de Hamming sea estrecho (ya que la tasa de túnel escala exponencialmente con el ancho $w$, no con la altura $\\Delta E$, otorgando ventaja frente a SA en potenciales con picos altos y delgados).\n\n"
                            "**Límites de los Hamiltonianos estocásticos:** cuando todos los elementos fuera de la diagonal de $H(s)$ en la base computacional son reales no positivos (como ocurre en $-\\Gamma \\sum X_i + H_P$), $H(s)$ es **estocástico** (*stoquastic*). Por ello carece de problema de signo y sus propiedades térmicas en equilibrio pueden simularse frecuentemente mediante *Path-Integral Quantum Monte Carlo* (QMC). Para romper esta simulabilidad y habilitar computación adiabática universal (o ensanchar cruces evitados en ciertas instancias), se investigan catalizadores **no estocásticos** con acoplamientos transversos $XX$ o $YY$ de signo positivo.\n\n"
                            "**Protocolos avanzados de control: *Pause-and-Quench* y *Reverse Annealing*.** Como las transiciones diabáticas ocurren alrededor de la brecha mínima $s^*$, pausar el barrido durante un intervalo $t_{\\text{pause}}$ cerca de $s^*$ facilita la relajación térmica asistida hacia el estado base cuando $\\Delta(s^*) \\sim k_B T$, seguido de un *quench* rápido para congelar el resultado antes de que fluctúe. De manera complementaria, el **Reverse Annealing** inicializa el chip en un candidato clásico prometedor a $s = 1$, retrocede hasta un punto de inversión $s_{\\text{inv}} \\in [0.3, 0.6]$ para reintroducir fluctuaciones cuánticas locales mediante tunelamiento y vuelve a $s = 1$, actuando como un refinador cuántico local alrededor de *warm-starts* clásicos obtenidos por algoritmos heurísticos."
                        ),
                        en=(
                            "A central question in physical optimization contrasts **Quantum Annealing (QA)** against classical thermal **Simulated Annealing (SA)**. Thermal SA escapes local minima by climbing *over* energy barriers of height $\\Delta E$ with Boltzmann rate $\\exp(-\\Delta E / k_B T)$. By contrast, the transverse field $-\\Gamma(s)\\sum_i X_i$ in QA couples states across Hamming distance, enabling **coherent quantum tunneling** *through* tall energy barriers whenever barrier width $w$ in Hamming space is thin (tunneling rates decay exponentially with barrier width $w$ rather than height $\\Delta E$, giving QA a natural edge over SA on tall, narrow spikes, though wide barriers still suppress tunneling).\n\n"
                            "**Limits of stoquastic Hamiltonians:** whenever all off-diagonal entries of $H(s)$ in the computational basis are real and non-positive (as in $-\\Gamma \\sum X_i + H_P$), $H(s)$ is **stoquastic**. Stoquastic Hamiltonians avoid the Monte Carlo sign problem, allowing equilibrium distributions to be sampled classically via Path-Integral Quantum Monte Carlo (QMC) in many settings. Breaking stoquasticity with positive-sign $XX$ or $YY$ transverse catalysts prevents sign-problem-free QMC, unlocks universal AQC power, and can widen avoided level crossings.\n\n"
                            "**Advanced schedule engineering: Pause-and-Quench and Reverse Annealing.** Because diabatic transitions concentrate around the minimum gap $s^*$, pausing the anneal for duration $t_{\\text{pause}}$ near $s^*$ lets thermal relaxation repopulate the ground state when $\\Delta(s^*) \\sim k_B T$, followed by a rapid quench to freeze the spin configuration before decoherence spreads. Complementarily, **Reverse Annealing** initializes the annealer in a classical candidate bitstring at $s = 1$, sweeps backward to an inversion point $s_{\\text{inv}} \\in [0.3, 0.6]$ to inject local quantum tunneling fluctuations, and anneals forward back to $s = 1$ as a warm-started local refinement loop."
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="qaoa_maxcut",
                title=BiText(
                    es="Comparar QAOA Discreto (Trotterización del Recocido)",
                    en="Explore Discrete QAOA (Trotterized Adiabatic Annealing)",
                ),
                instructions=BiText(
                    es="QAOA es la versión digital trotterizada de la evolución adiabática. Experimenta con `qaoa_maxcut` en Circuit Studio y observa cómo suprime |000⟩ y |111⟩ frente a cortes válidos.",
                    en="QAOA is the gate-model Trotterization of adiabatic annealing. Simulate `qaoa_maxcut` in Circuit Studio and watch cut probabilities suppress trivial all-zero |000⟩ and |111⟩ states.",
                ),
                missions=[
                    LabMission(
                        id="mission-annealing-qaoa",
                        title=BiText(
                            es="Misión POE: Conecta el mínimo de Ising con MaxCut QAOA",
                            en="POE Mission: Connect Ising Ground State to QAOA MaxCut",
                        ),
                        poe_predict_prompt=BiText(
                            es="En el mapeo x_i = (1 − Z_i)/2 de MaxCut sobre 3 nodos, ¿por qué los estados '000' y '111' tienen el PEOR costo energético posible en H_P?",
                            en="Under the MaxCut Ising mapping x_i = (1 − Z_i)/2 across 3 nodes, why do uniform bitstrings '000' and '111' receive the WORST possible cost eigenvalue?",
                        ),
                        poe_predict_options=[
                            BiText(es="Porque tienen la paridad impar bloqueada por el mezclador X", en="Because odd parity states are blocked by transverse mixer X"),
                            BiText(es="Porque todos los espines coinciden (Z_i·Z_j = +1), cortando 0 aristas", en="Because all adjacent spins match (Z_i·Z_j = +1), cutting zero edges"),
                            BiText(es="Porque la brecha espectral Δ_min diverge al infinito en '000' y '111'", en="Because minimum spectral gap Δ_min diverges to infinity on uniform strings"),
                            BiText(es="Porque el ruido térmico los convierte en mezcla máxima antes de medir", en="Because thermal noise relaxes uniform strings into I/8 before measurement"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Simula `qaoa_maxcut` en Circuit Studio y confirma que la probabilidad combinada de los bitstrings de corte válido supera ampliamente la de |000⟩ y |111⟩.",
                            en="Simulate `qaoa_maxcut` in Circuit Studio and confirm valid cut bitstrings strongly dominate trivial |000⟩ and |111⟩.",
                        ),
                        verify_kind="circuit_state",
                        verify_params={
                            "expected_outcomes": ["001", "010", "011", "100", "101", "110"],
                            "min_combined_prob": 0.85,
                        },
                        explain_prompt=BiText(
                            es="Compara brevemente cuándo preferir QAOA digital (flexible, compatible con QEC futura) vs. recocido cuántico analógico (miles de espines hoy con acoplamiento restringido tipo Zephyr).",
                            en="Contrast when to choose digital QAOA (universal gate-model, FTQC-compatible) vs. analog quantum annealing (thousands of physical spins on connectivity graphs like Zephyr).",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-adiabatic-gap",
                    prompt=BiText(
                        es="En computación adiabática / quantum annealing, ¿qué magnitud física impone el cuello de botella de velocidad al cruzar una transición de fase?",
                        en="In adiabatic quantum computation / annealing, what physical quantity sets the runtime bottleneck across a phase transition?",
                    ),
                    options=[
                        BiText(
                            es="El número total de puertas T no-Clifford obtenidas tras compilar con Gridsynth",
                            en="The total non-Clifford T-gate count produced by Gridsynth compiling passes",
                        ),
                        BiText(
                            es="La brecha espectral mínima Δ_min entre estado base y primer excitado",
                            en="The minimum gap Δ_min between ground state and first excited state",
                        ),
                        BiText(
                            es="La longitud de onda del haz láser de lectura en trampas ópticas de iones",
                            en="The readout optical laser wavelength used in ion trap diagnostics suites",
                        ),
                        BiText(
                            es="La velocidad de parseo sintáctico del archivo intermedio OpenQASM 3 estándar",
                            en="The syntactic parsing throughput of serialized OpenQASM 3 circuit files",
                        ),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Si Δ_min se cierra exponencialmente en instancias difíciles, el tiempo necesario T ∝ 1/Δ_min² también crece exponencialmente para evitar transiciones Landau-Zener.",
                        en="When Δ_min closes exponentially on hard instances, T ∝ 1/Δ_min² grows exponentially to avoid diabatic Landau–Zener excitations.",
                    ),
                    tier2_prompt=BiText(
                        es="Justifica según el teorema adiabático cómo depende el tiempo total T del gap mínimo Δ_min = min_s (E₁(s) - E₀(s)):",
                        en="State how the adiabatic theorem links total sweep duration T to minimum spectral gap Δ_min = min_s (E₁(s) - E₀(s)):",
                    ),
                    tier2_options=[
                        BiText(
                            es="Para evitar transiciones de Landau-Zener hacia estados excitados, el tiempo escala inversamente como T >> ħ ||dH/ds|| / Δ_min²",
                            en="To suppress Landau-Zener transitions out of the ground state, runtime must scale as T >> ||dH/ds|| / Δ_min²",
                        ),
                        BiText(
                            es="Mientras menor sea Δ_min más rápido se completa la evolución adiabática sin error térmico",
                            en="Smaller Δ_min gaps allow quadratically faster adiabatic sweeps with zero excitation",
                        ),
                        BiText(
                            es="El tiempo T solo depende del número de qubits n y es independiente de los cruces evitados del espectro",
                            en="Sweep duration T depends solely on qubit count n regardless of avoided level crossings",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Cuando Δ_min se vuelve exponencialmente pequeño en transiciones de fase difíciles, T crece como 1/Δ_min², limitando la escalabilidad cuántica adiabática.",
                        en="Exponentially closing gaps at hard first-order phase transitions drive T ~ 1/Δ_min² exponentially high.",
                    ),
                ),
                QuizQuestion(
                    id="q2-qubo-mapping",
                    prompt=BiText(
                        es="¿Cómo se transforman variables binarias x_i ∈ {0, 1} de un QUBO a operadores de espín Z_i ∈ {+1, −1} de un Hamiltoniano de Ising?",
                        en="How are binary QUBO variables x_i ∈ {0, 1} mapped to Ising spin eigenvalues Z_i ∈ {+1, −1}?",
                    ),
                    options=[
                        BiText(es="x_i = Z_i² (siempre constante unitario +1 en la base Z)", en="x_i = Z_i² (always constant identity +1 in the Z basis)"),
                        BiText(es="x_i = X_i + Y_i (combinación transversal no conmutativa)", en="x_i = X_i + Y_i (non-commuting transverse spin combination)"),
                        BiText(es="x_i = log(Z_i) (escala logarítmica sobre autovalores reales)", en="x_i = log(Z_i) (logarithmic scaling across real spin signs)"),
                        BiText(es="x_i = (1 − Z_i) / 2 (mapeando +1 → 0 y −1 → 1 exactamente)", en="x_i = (1 − Z_i) / 2 (mapping +1 → 0 and −1 → 1 cleanly)"),
                    ],
                    correct_index=3,
                    misconception_tag="little-endian",
                    explanation=BiText(
                        es="Cuando Z_i = +1 (|0⟩), x_i = 0; cuando Z_i = −1 (|1⟩), x_i = 1. Esto mapea directamente cualquier QUBO a interacciones Pauli ZZ y campos Z.",
                        en="When Z_i = +1 (|0⟩), x_i = 0; when Z_i = −1 (|1⟩), x_i = 1, mapping QUBO polynomials directly into Ising Z and ZZ terms.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Álgebra de Ising): ¿Por qué un único término cuadrático puro c · x_i · x_j del QUBO genera tanto acoplamiento J_{ij} Z_i Z_j como campos locales h_i Z_i y h_j Z_j al pasarlo a Ising?",
                        en="Tier 2 (Ising Algebra): Why does a pure quadratic QUBO term c · x_i · x_j generate both a coupling J_{ij} Z_i Z_j AND local longitudinal fields h_i Z_i, h_j Z_j in Ising form?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque los operadores Z_i y Z_j no conmutan entre sí y añaden un término lineal de conmutación en H_P",
                            en="Because Pauli operators Z_i and Z_j fail to commute and introduce linear commutator terms into H_P",
                        ),
                        BiText(
                            es="Porque (1 - Z_i)(1 - Z_j)/4 = (1 - Z_i - Z_j + Z_i Z_j)/4 produce términos lineales -Z_i/4 y -Z_j/4 además de Z_i Z_j/4",
                            en="Because (1 - Z_i)(1 - Z_j)/4 = (1 - Z_i - Z_j + Z_i Z_j)/4 produces linear -Z_i/4 and -Z_j/4 terms alongside Z_i Z_j/4",
                        ),
                        BiText(
                            es="Porque la convención little-endian de Qiskit invierte el orden de bits y duplica cada término lineal diagonal",
                            en="Because Qiskit little-endian bit ordering reverses bit indices and doubles every diagonal linear term",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Al sustituir x_i = (1 - Z_i)/2 en c x_i x_j, el producto binomial (1 - Z_i)(1 - Z_j) genera desplazamiento constante c/4, campos locales -c/4 Z_i - c/4 Z_j y acoplamiento +c/4 Z_i Z_j.",
                        en="Substituting x_i = (1 - Z_i)/2 into c x_i x_j expands (1 - Z_i)(1 - Z_j) into constant shift c/4, local fields -c/4 Z_i - c/4 Z_j, and coupling +c/4 Z_i Z_j.",
                    ),
                ),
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
                        es="Al ser cuadrado de enteros, (∑ x_i − 1)² >= 0 siempre y vale 0 exactamente cuando ∑ x_i = 1; al expandir usando x_i² = x_i queda estrictamente cuadrático.",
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
                        BiText(
                            es="Clonar sin medir copias exactas del estado de mínima energía local durante el barrido",
                            en="Copying ground-state bitstrings repeatedly without projective measurement noise",
                        ),
                        BiText(
                            es="Tunelamiento coherente a través de barreras altas y estrechas",
                            en="Coherent quantum tunneling across tall, narrow energy barriers",
                        ),
                        BiText(
                            es="Aplicar la Transformada de Fourier QFT sobre todo el campo transverso de control",
                            en="Executing Quantum Fourier period sampling across all transverse control couplers",
                        ),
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
                QuizQuestion(
                    id="q6-minor-embedding",
                    prompt=BiText(
                        es="Al mapear un QUBO denso sobre la topología física escasa de un quantum annealer (Pegasus o Zephyr) mediante minor-embedding, ¿qué función cumple el parámetro J_chain < 0?",
                        en="When embedding a dense QUBO onto a sparse quantum annealer topology (Pegasus or Zephyr) via minor-embedding, what role does the parameter J_chain < 0 play?",
                    ),
                    options=[
                        BiText(
                            es="Alinear ferromagnéticamente qubits físicos en una cadena lógica",
                            en="Ferromagnetically align physical qubits into one logical variable",
                        ),
                        BiText(
                            es="Cancelar el campo transverso inicial −Γ∑X_i para convertir el circuito en evolución puramente clásica",
                            en="Cancel the initial transverse field −Γ∑X_i to turn the hardware sweep into purely classical search",
                        ),
                        BiText(
                            es="Incrementar deliberadamente la temperatura del criostato por encima de 1 K para acelerar el recocido térmico",
                            en="Deliberately raise dilution refrigerator temperature past 1 K to accelerate classical thermal annealing",
                        ),
                        BiText(
                            es="Transformar cada variable binaria en tres estados ortogonales de qutrit dentro del acoplador superconductor",
                            en="Convert each binary variable into three orthogonal qutrit levels inside the superconducting coupler",
                        ),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Como cada qubit físico tiene grado de conectividad limitado, una variable lógica se replica en varios qubits conectados por un acoplamiento ferromagnético fuerte J_chain < 0 para evitar que la cadena se rompa.",
                        en="Because each physical qubit has bounded degree, logical variables span multiple connected physical qubits bound by strong ferromagnetic coupling J_chain < 0 to prevent chain breaks.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-qml-adiabatic-time",
                    prompt=BiText(
                        es="Un problema de recocido adiabático con brecha mínima $\\Delta_1 = {d_gap1}$ requiere un tiempo de barrido seguro $T_1 = {t_init}\\,\\mu\\text{{s}}$. En una instancia más grande (manteniendo $\\|\\dot{{H}}\\|$ constante), la brecha mínima se reduce a $\\Delta_2 = {d_gap2}$. Según la escala $T \\propto 1/\\Delta_{{\\min}}^2$, ¿qué tiempo de recocido $T_2$ (en $\\mu\\text{{s}}$) se necesita?",
                        en="An adiabatic annealing instance with minimum gap $\\Delta_1 = {d_gap1}$ requires a safe sweep duration $T_1 = {t_init}\\,\\mu\\text{{s}}$. On a harder instance (holding $\\|\\dot{{H}}\\|$ constant), the minimum spectral gap shrinks to $\\Delta_2 = {d_gap2}$. According to $T \\propto 1/\\Delta_{{\\min}}^2$ scaling, what anneal time $T_2$ (in $\\mu\\text{{s}}$) is required?",
                    ),
                    unit="us",
                    numeric_answer=160.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$T_2 = T_1 \\cdot \\left(\\frac{{\\Delta_1}}{{\\Delta_2}}\\right)^2$ con $T_1 = {t_init}$, $\\Delta_1 = {d_gap1}$, $\\Delta_2 = {d_gap2}$",
                        en="$T_2 = T_1 \\cdot \\left(\\frac{{\\Delta_1}}{{\\Delta_2}}\\right)^2$ with $T_1 = {t_init}$, $\\Delta_1 = {d_gap1}$, $\\Delta_2 = {d_gap2}$",
                    ),
                    explanation=BiText(
                        es="Por el Teorema Adiabático, reducir la brecha por factor $\\Delta_1 / \\Delta_2 = {d_gap1} / {d_gap2}$ multiplica el tiempo mínimo por $({d_gap1} / {d_gap2})^2$, resultando $T_2 = {t_init} \\cdot ({d_gap1} / {d_gap2})^2\\,\\mu\\text{{s}}$.",
                        en="By the Adiabatic Theorem, shrinking the gap by ratio $\\Delta_1 / \\Delta_2 = {d_gap1} / {d_gap2}$ multiplies runtime by $({d_gap1} / {d_gap2})^2$, giving $T_2 = {t_init} \\cdot ({d_gap1} / {d_gap2})^2\\,\\mu\\text{{s}}$.",
                    ),
                    variants=[
                        NumericVariant(params={"t_init": 10.0, "d_gap1": 0.4, "d_gap2": 0.1}, numeric_answer=160.0),
                        NumericVariant(params={"t_init": 5.0, "d_gap1": 0.6, "d_gap2": 0.2}, numeric_answer=45.0),
                        NumericVariant(params={"t_init": 8.0, "d_gap1": 0.5, "d_gap2": 0.1}, numeric_answer=200.0),
                    ],
                ),
                NumericQuestion(
                    id="num-qml-qubo-ising-coupling",
                    prompt=BiText(
                        es="Al convertir el término cuadrático QUBO $c_{{\\text{{qubo}}}} \\, x_0 x_1$ con coeficiente $c_{{\\text{{qubo}}}} = {c_qubo}$ al modelo de Ising $H_P$ mediante la sustitución $x_i = (1 - Z_i)/2$, ¿qué coeficiente de acoplamiento $J_{{01}}$ multiplica exactamente al operador $Z_0 Z_1$?",
                        en="When converting the QUBO quadratic term $c_{{\\text{{qubo}}}} \\, x_0 x_1$ with $c_{{\\text{{qubo}}}} = {c_qubo}$ into Ising Hamiltonian $H_P$ via $x_i = (1 - Z_i)/2$, what coupling coefficient $J_{{01}}$ multiplies the operator $Z_0 Z_1$?",
                    ),
                    unit="",
                    numeric_answer=3.0,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$J_{{01}} = \\frac{{c_{{\\text{{qubo}}}}}}{{4}}$ con $c_{{\\text{{qubo}}}} = {c_qubo}$",
                        en="$J_{{01}} = \\frac{{c_{{\\text{{qubo}}}}}}{{4}}$ with $c_{{\\text{{qubo}}}} = {c_qubo}$",
                    ),
                    explanation=BiText(
                        es="Expandiendo $c_{{\\text{{qubo}}}} \\frac{{(1 - Z_0)(1 - Z_1)}}{{4}} = \\frac{{c_{{\\text{{qubo}}}}}}{{4}}(1 - Z_0 - Z_1 + Z_0 Z_1)$, el coeficiente de $Z_0 Z_1$ vale exactamente ${c_qubo} / 4$.",
                        en="Expanding $c_{{\\text{{qubo}}}} \\frac{{(1 - Z_0)(1 - Z_1)}}{{4}} = \\frac{{c_{{\\text{{qubo}}}}}}{{4}}(1 - Z_0 - Z_1 + Z_0 Z_1)$, the $Z_0 Z_1$ coupling coefficient equals ${c_qubo} / 4$.",
                    ),
                    variants=[
                        NumericVariant(params={"c_qubo": 12.0}, numeric_answer=3.0),
                        NumericVariant(params={"c_qubo": -8.0}, numeric_answer=-2.0),
                        NumericVariant(params={"c_qubo": 20.0}, numeric_answer=5.0),
                    ],
                ),
                NumericQuestion(
                    id="num-qml-qubo-dac-dynamic",
                    prompt=BiText(
                        es="En un quantum annealer analógico, el peso máximo de penalización de un QUBO vale $\\lambda_{{\\text{{pen}}}} = {lam_pen}$ mientras que la diferencia mínima relevante del costo objetivo vale $\\delta_{{\\text{{cost}}}} = {delta_cost}$. Calcula el paso normalizado $\\delta_{{\\text{{norm}}}} = \\delta_{{\\text{{cost}}}} / \\lambda_{{\\text{{pen}}}}$ tras reescalar la escala de energías del chip a la unidad.",
                        en="On an analog quantum annealer, the maximum QUBO penalty weight is $\\lambda_{{\\text{{pen}}}} = {lam_pen}$ while the smallest meaningful objective difference is $\\delta_{{\\text{{cost}}}} = {delta_cost}$. Compute the normalized energy step $\\delta_{{\\text{{norm}}}} = \\delta_{{\\text{{cost}}}} / \\lambda_{{\\text{{pen}}}}$ after rescaling chip couplings to unity.",
                    ),
                    unit="",
                    numeric_answer=0.005,
                    tolerance=0.0002,
                    formula_hint=BiText(
                        es="$\\delta_{{\\text{{norm}}}} = \\frac{{\\delta_{{\\text{{cost}}}}}}{{\\lambda_{{\\text{{pen}}}}}}$ con $\\delta_{{\\text{{cost}}}} = {delta_cost}$ y $\\lambda_{{\\text{{pen}}}} = {lam_pen}$",
                        en="$\\delta_{{\\text{{norm}}}} = \\frac{{\\delta_{{\\text{{cost}}}}}}{{\\lambda_{{\\text{{pen}}}}}}$ with $\\delta_{{\\text{{cost}}}} = {delta_cost}$ and $\\lambda_{{\\text{{pen}}}} = {lam_pen}$",
                    ),
                    explanation=BiText(
                        es="Al normalizar el mayor acoplamiento a $1$, el salto objetivo se reduce a ${delta_cost} / {lam_pen}$; si cae por debajo de $\\sim 2^{{-6}} \\approx 0.0156$, queda ahogado por la resolución DAC de 5 a 8 bits del hardware.",
                        en="Normalizing the largest coupling to $1$ compresses the objective step to ${delta_cost} / {lam_pen}$; falling below $\\sim 2^{{-6}} \\approx 0.0156$ risks loss below 5-to-8 bit analog DAC precision.",
                    ),
                    variants=[
                        NumericVariant(params={"delta_cost": 1.0, "lam_pen": 200.0}, numeric_answer=0.005),
                        NumericVariant(params={"delta_cost": 2.0, "lam_pen": 500.0}, numeric_answer=0.004),
                        NumericVariant(params={"delta_cost": 3.0, "lam_pen": 1000.0}, numeric_answer=0.003),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Adiabatic Quantum Computation",
                    authors_or_org="T. Albash & D. A. Lidar (Rev. Mod. Phys.)",
                    year=2018,
                    url="https://journals.aps.org/rmp/abstract/10.1103/RevModPhys.90.015002",
                ),
                Reference(
                    title="Ising formulations of many NP problems",
                    authors_or_org="Andrew Lucas (Frontiers in Physics)",
                    year=2014,
                    url="https://arxiv.org/abs/1302.5843",
                ),
                Reference(
                    title="Warm-starting quantum optimization",
                    authors_or_org="D. J. Egger, J. Mareček, S. Woerner (Quantum)",
                    year=2021,
                    url="https://quantum-journal.org/papers/q-2021-06-17-479/",
                ),
            ],
            tags=["quantum-annealing", "adiabatic", "qubo", "ising"],
        ),
    ],
)
