"""Specialization 6: Quantum Cryptography, Post-Quantum Cryptography (PQC) & Quantum Networks."""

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

SPEC_CRYPTO_TRACK = Track(
    id="spec-crypto",
    category="specialization",
    phase_order=8,
    title=BiText(
        es="6 · Criptografía Cuántica, Post-Cuántica (PQC) y Redes",
        en="6 · Quantum Cryptography, Post-Quantum (PQC) & Networks",
    ),
    subtitle=BiText(
        es="Amenaza Q-Day (Shor/Grover), QKD (BB84/E91), estándares NIST PQC (ML-KEM/ML-DSA/SLH-DSA) e Internet Cuántico",
        en="Q-Day threat (Shor/Grover), QKD (BB84/E91), NIST PQC standards (ML-KEM/ML-DSA/SLH-DSA) & Quantum Internet",
    ),
    description=BiText(
        es="Las dos caras de la seguridad en la era cuántica: distribución física de claves (QKD), migración matemática global a estándares NIST PQC y redes de repetidores.",
        en="Both pillars of quantum-era security: physical quantum key distribution (QKD), global migration to NIST PQC standards, and quantum repeater networks.",
    ),
    badge="CRYPTO / PQC",
    color_token="sky",
    prerequisites=["core-programming"],
    lessons=[
        Lesson(
            id="crypto-threat-qkd",
            track_id="spec-crypto",
            order=1,
            title=BiText(
                es="Amenaza a RSA/ECC, Ataque 'Harvest Now, Decrypt Later' y Protocolos QKD (BB84, E91)",
                en="Threat to RSA/ECC, 'Harvest Now, Decrypt Later' & QKD Protocols (BB84, E91)",
            ),
            summary=BiText(
                es="Por qué Shor rompe RSA/ECDSA mientras AES-256 conserva 128 bits frente a Grover, y cómo BB84/E91 detectan espías y destilan clave secreta mediante la cota de Shor-Preskill.",
                en="Why Shor breaks RSA/ECDSA while AES-256 retains 128-bit security against Grover, and how BB84/E91 detect eavesdroppers and distill secret keys under the Shor-Preskill bound.",
            ),
            difficulty="intermediate",
            estimated_minutes=55,
            prerequisites=["qm-entanglement-teleport"],
            learning_objectives=[
                BiText(
                    es="Cuantificar el contraste asintótico y de recursos físicos entre el algoritmo de Shor sobre RSA/ECC, el impacto cuadrático de Grover en cifrado simétrico/hash y la desigualdad de Mosca frente al riesgo HNDL.",
                    en="Quantify the asymptotic and physical-resource contrast between Shor's algorithm on RSA/ECC, Grover's quadratic impact on symmetric/hash primitives, and Mosca's inequality for HNDL risk.",
                ),
                BiText(
                    es="Derivar la tasa de error cuántico QBER = 25% por interceptación-reenvío en BB84, el testigo de Bell CHSH en E91 y la cota asintótica de clave secreta de Shor-Preskill r(Q) = 1 - 2 h_2(Q).",
                    en="Derive the 25% intercept-resend QBER in BB84, the E91 CHSH Bell witness, and the asymptotic Shor-Preskill secret key rate r(Q) = 1 - 2 h_2(Q).",
                ),
                BiText(
                    es="Evaluar vulnerabilidades reales de enlaces QKD: ataques Photon-Number-Splitting (PNS) mitigados con Decoy-State BB84, límite PLOB de pérdida en fibra y autenticación clásica obligatoria.",
                    en="Evaluate practical QKD engineering constraints: Photon-Number-Splitting (PNS) attacks mitigated by Decoy-State BB84, the repeaterless PLOB fiber capacity limit, and mandatory classical authentication.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Amenaza Cuántica a RSA/ECC vs. Cifrado Simétrico: Shor, Grover y Teorema de Mosca",
                        en="1. Quantum Threat to RSA/ECC vs. Symmetric Crypto: Shor, Grover & Mosca's Theorem",
                    ),
                    body=BiText(
                        es=(
                            "Toda la infraestructura clásica de clave pública desplegada desde los años setenta (**RSA, Diffie-Hellman clásico y curvas elípticas ECC/ECDSA**) descansa sobre la intratabilidad computacional de dos problemas algebraicos de grupos finitos: la factorización de enteros compuestos $N = pq$ y el cálculo de logaritmos discretos sobre $\\mathbb{Z}_p^*$ o grupos de puntos racionales $E(\\mathbb{F}_q)$. El mejor algoritmo clásico conocido para factorizar módulos RSA es la criba general de cuerpos numéricos (**GNFS**), cuya complejidad es subexponencial: $L_N[1/3, (64/9)^{1/3}] \\approx \\exp((1.923 + o(1))(\\ln N)^{1/3}(\\ln\\ln N)^{2/3})$. Precisamente esa barrera subexponencial obligó a escalar RSA de 1024 a 2048 y 4096 bits.\n\n"
                            "El **algoritmo de Shor** (1994) colapsa esa barrera exponencialmente porque reduce tanto la factorización como el logaritmo discreto a la **búsqueda de orden modular**: dado $a$ coprimo con $N$, el circuito cuántico prepara una superposición uniforme de exponentes $x$ y aplica la exponenciación modular reversible $U_a|x\\rangle|1\\rangle = |x\\rangle|a^x \\bmod N\\rangle$, cuya función periódica de periodo $r$ es extraída mediante la Transformada Cuántica de Fourier (**QFT**) y fracciones continuas en tiempo polinomial $O((\\log N)^3)$. Según las estimaciones de arquitectura tolerante a fallos de **Gidney y Ekera** (2021), factorizar **RSA-2048** en ~8 horas requiere alrededor de **20 millones de qubits físicos** en código de superficie (unos **4,098 qubits lógicos** con tasa de error físico $p = 10^{-3}$ y tiempo de ciclo de 1 microsegundo). Para curvas elípticas **ECC-256** (equivalente clásico a 128 bits), los circuitos de Roetteler et al. demandan aún menos espacio lógico (~2,330 qubits lógicos), lo que vuelve a ECC igual o más vulnerable en orden cronológico de llegada que RSA-2048.\n\n"
                            "En contraste radical, las primitivas simétricas y funciones resumen carecen de la estructura de grupo abeliano periódico que explota la QFT. El **algoritmo de Grover** acelera la búsqueda no estructurada sobre una clave de $k$ bits de $O(2^k)$ a $O(2^{k/2})$ evaluaciones del cifrado en superposición. Además, la aceleración de Grover es estrictamente secuencial en profundidad de circuito: paralelizar entre $M$ procesadores cuánticos reduce la profundidad temporal solo como $O(\\sqrt{2^k / M})$, de modo que bajo límites realistas de profundidad máxima (`MAXDEPTH` del NIST), romper **AES-128** sigue exigiendo del orden de $2^{64}$ pasos cuánticos coherentes, mientras que duplicar la clave a **AES-256** restaura al menos $2^{128}$ operaciones cuánticas (Nivel 5 de seguridad NIST). De forma análoga, la búsqueda de colisiones en funciones hash de $n$ bits mediante el algoritmo cuántico BHT escala como $O(2^{n/3})$ pero requiere $O(2^{n/3})$ memoria cuántica coherente (QRAM), por lo que **SHA-256 y SHA-3-256** permanecen robustos frente a adversarios realistas.\n\n"
                            "¿Por qué entonces el **riesgo es inmediato** si en 2026 aún no existen millones de qubits físicos? La respuesta formal es el modelo de ataque **'Harvest Now, Decrypt Later' (HNDL)** y la **desigualdad de Mosca**: si tus datos requieren confidencialidad durante $X$ años (por ejemplo, secretos diplomáticos, historiales clínicos o propiedad intelectual a 15 o 30 años), la migración organizacional completa tarda $Y$ años y un computador cuántico tolerante a fallos criptográficamente relevante (**CRQC**) llega en $Z$ años, toda condición $X + Y > Z$ implica que el tráfico RSA/ECDH interceptado y archivado hoy quedará expuesto retroactivamente antes de expirar su vida útil."
                        ),
                        en=(
                            "Modern public-key infrastructure deployed since the 1970s (**RSA, classic Diffie-Hellman, and elliptic-curve cryptography ECC/ECDSA**) relies on the computational hardness of two finite-group problems: integer factorization $N = pq$ and discrete logarithms over $\\mathbb{Z}_p^*$ or elliptic-curve groups $E(\\mathbb{F}_q)$. The fastest known classical factoring method, the General Number Field Sieve (**GNFS**), runs in sub-exponential time $L_N[1/3, (64/9)^{1/3}] \\approx \\exp((1.923 + o(1))(\\ln N)^{1/3}(\\ln\\ln N)^{2/3})$, which historically justified scaling RSA keys from 1024 to 2048 or 4096 bits to preserve practical security margins.\n\n"
                            "**Shor's algorithm** (1994) shatters this classical scaling exponentially by reducing both factoring and discrete logarithms to **modular order finding**: for an integer $a$ coprime to $N$, a fault-tolerant quantum circuit prepares a uniform superposition over exponents $x$ and computes reversible modular exponentiation $U_a|x\\rangle|1\\rangle = |x\\rangle|a^x \\bmod N\\rangle$, then extracts the hidden period $r$ via the Quantum Fourier Transform (**QFT**) and classical continued fractions in polynomial time $O((\\log N)^3)$. Under the detailed fault-tolerant surface-code architecture of **Gidney and Ekera** (2021), factoring **RSA-2048** in roughly 8 hours requires around **20 million noisy physical qubits** (encoding approximately **4,098 logical qubits** assuming $p = 10^{-3}$ physical gate error rates, a 1-microsecond surface-code cycle, and magic-state distillation factories). For **ECC-256** (offering 128-bit classical security), Roetteler et al. show even fewer logical qubits (~2,330) suffice, placing elliptic curves at equal or earlier chronological risk than RSA-2048.\n\n"
                            "By stark contrast, symmetric block ciphers and cryptographic hash functions lack the hidden abelian group period exploited by the QFT. **Grover's algorithm** speeds up unstructured key search over a $k$-bit keyspace from $O(2^k)$ to $O(2^{k/2})$ oracle queries. Crucially, Grover search does not parallelize efficiently: splitting work across $M$ quantum processors reduces circuit depth only as $O(\\sqrt{2^k / M})$, paying a $\\sqrt{M}$ overhead in total work. Under realistic serial circuit-depth bounds (`NIST MAXDEPTH`, capped near $2^{40}$ to $2^{96}$ sequential gates), **AES-128** already demands around $2^{64}$ serial coherent steps, and doubling the key to **AES-256** restores at least $2^{128}$ quantum operations (NIST Security Level 5). Similarly, BHT quantum collision search on an $n$-bit hash scales as $O(2^{n/3})$ time only when paired with $O(2^{n/3})$ coherent quantum RAM (QRAM), leaving **SHA-256 and SHA-3-256** robust against realistic quantum adversaries.\n\n"
                            "Why is cryptographic migration urgent today when multi-million-qubit fault-tolerant quantum computers do not yet exist? Because of the **'Harvest Now, Decrypt Later' (HNDL)** adversary model governed by **Mosca's inequality**: if encrypted records must remain confidential for $X$ years (medical archives, diplomatic cables, long-lived intellectual property), enterprise-wide cryptographic migration takes $Y$ years, and a cryptographically relevant quantum computer (**CRQC**) arrives in $Z$ years, then whenever $X + Y > Z$, adversaries archiving RSA/ECDH ciphertexts today will decrypt them retroactively before their confidentiality horizon expires."
                        ),
                    ),
                    equations=[
                        r"\text{Shor (RSA/ECC): } O\big((\log N)^3\big) \quad \text{vs.} \quad \text{Grover (AES-}k\text{): } O\big(2^{k/2}\big)",
                        r"\text{Teorema de Mosca (HNDL): } X_{\text{confidencialidad}} + Y_{\text{migración}} > Z_{\text{CRQC}} \implies \text{Exposición retroactiva}",
                    ],
                    callout=BiText(
                        es="Falacia frecuente de migración: pasar de RSA-2048 a RSA-4096 NO detiene a Shor (solo multiplica por ~8 el costo polinomial), mientras que HNDL afecta hoy a todo intercambio de claves sin resistencia post-cuántica.",
                        en="Common migration fallacy: upgrading from RSA-2048 to RSA-4096 does NOT stop Shor (it only increases polynomial cost by ~8x), whereas HNDL threatens every non-quantum-safe key exchange recorded today.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-hndl-timeline",
                        prompt=BiText(
                            es="Comprueba antes de seguir: ¿por qué agencias como NIST, NSA y gobiernos exigen migrar hoy datos cifrados con RSA-2048 o ECC si en 2026 todavía no existe un computador cuántico que ejecute Shor de 4000 qubits lógicos?",
                            en="Quick Check: why do NIST and cybersecurity agencies mandate migrating RSA-2048/ECC today even though a 4000-logical-qubit Shor machine does not yet exist in 2026?",
                        ),
                        options=[
                            BiText(
                                es="Por 'Harvest Now, Decrypt Later': se archiva hoy para descifrar con FTQC",
                                en="Because of HNDL: encrypted traffic recorded today decays later via FTQC",
                            ),
                            BiText(
                                es="Porque Shor también rompe AES-256 en tiempo polinomial logarítmico sobre hardware NISQ",
                                en="Because Shor breaks symmetric AES-256 in polynomial time already on NISQ hardware",
                            ),
                            BiText(
                                es="Porque BB84 deja de funcionar sobre enlaces ópticos comerciales después del año 2030",
                                en="Because optical BB84 channels cease operating across commercial fibers past 2030",
                            ),
                        ],
                        correct_index=0,
                        misconception_tag="pqc-vs-qkd",
                        explanation=BiText(
                            es="Si tu secreto médico, gubernamental o propiedad intelectual debe seguir confidencial X años, X + tiempo_migración ya supera el horizonte estimado para criptografía cuántica fault-tolerant (Teorema de Mosca).",
                            en="By Mosca's theorem, whenever shelf-life + migration time > time-to-quantum, migrating today against HNDL recording is urgent.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Fundamentos Físicos de QKD: Teorema de No-Clonación, BB84 y Protocolo E91 (CHSH)",
                        en="2. Physical Foundations of QKD: No-Cloning Theorem, BB84 & E91 (CHSH) Entanglement",
                    ),
                    body=BiText(
                        es=(
                            "Frente a la seguridad computacional (condicionada a supuestos matemáticos no demostrados como la dificultad de factorizar o resolver retículos), la **Distribución Cuántica de Claves (QKD)** aspira a la **seguridad incondicional o teórico-informacional**: incluso un espía equipado con potencia de cómputo ilimitada queda limitado por las leyes de la mecánica cuántica. El pilar físico que impide copiar señales sin perturbación es el **teorema de no-clonación** (Wootters y Zurek, 1982): ninguna evolución unitaria $U$ puede clonar simultáneamente dos estados no ortogonales $\\langle \\psi_0 | \\psi_1 \\rangle \\neq 0$, porque la unitariedad preserva el producto interno y fuerza $\\langle \\psi_0 | \\psi_1 \\rangle = \\langle \\psi_0 | \\psi_1 \\rangle^2$, cuya única solución real además de $0$ es $1$.\n\n"
                            "El protocolo **BB84** (Bennett y Brassard, 1984) operacionaliza este principio mediante dos bases mutuamente insesgadas (**MUBs**): la base rectilínea $Z = \\{|0\\rangle, |1\\rangle\\}$ y la base diagonal $X = \\{|+\\rangle, |-\\rangle\\}$, donde $|\\pm\\rangle = (|0\\rangle \\pm |1\\rangle)/\\sqrt{2}$ y $|\\langle b_Z | b_X \\rangle|^2 = 1/2$. Su ejecución consta de cuatro fases estrictas:\n"
                            "1. **Transmisión cuántica**: Alice genera bits aleatorios $a_i \\in \\{0, 1\\}$ y bases aleatorias $B_A^{(i)} \\in \\{Z, X\\}$, enviando cada fotón por el canal cuántico. Bob mide cada pulso recibido en una base independiente $B_B^{(i)} \\in \\{Z, X\\}$.\n"
                            "2. **Tamizado de bases (*Sifting*)**: por un canal clásico público autenticado, Alice y Bob comparan únicamente sus bases $(B_A^{(i)}, B_B^{(i)})$ y descartan el $50\\%$ de rondas donde difieren, reteniendo una cadena tamizada de longitud esperada $N_{\\text{sift}}$.\n"
                            "3. **Estimación de parámetros (QBER)**: sacrifican una muestra aleatoria de bits tamizados para estimar la tasa de error $Q$ (**Quantum Bit Error Rate**). Cualquier intento de Eve por medir en tránsito induce perturbación observable: un ataque directo de interceptar-reenviar produce $Q_{\\text{IR}} = 25\\%$.\n"
                            "4. **Post-procesado clásico**: si $Q$ permanece por debajo de la cota crítica ($Q^* \\approx 11.00\\%$ en el análisis asintótico de **Shor y Preskill**, 2000), ejecutan **reconciliación de información** (códigos LDPC o protocolo Cascade que filtran $h_2(Q)$ bits de síndrome por bit) seguida de **amplificación de privacidad**, donde una familia de funciones hash 2-universales comprime la cadena reconciliada eliminando por el *Leftover Hash Lemma* la información mutua residual con Eve hasta $\\varepsilon_{\\text{sec}} \\le 2^{-s}$.\n\n"
                            "Como alternativa basada en entrelazamiento, el protocolo **E91** (Ekert, 1991) distribuye pares en estado singlete $|\\Psi^-\\rangle = (|01\\rangle - |10\\rangle)/\\sqrt{2}$. Alice elige ángulos $(0, \\pi/4, \\pi/2)$ y Bob $(\\pi/4, 0, -\\pi/4)$ en el plano $XZ$: las rondas de bases coincidentes generan bits anticorrelacionados para la clave, mientras las combinaciones cruzadas evalúan la desigualdad **CHSH** $S = E(A_0, B_0) + E(A_0, B_1) + E(A_1, B_0) - E(A_1, B_1)$. Cualquier modelo de variable oculta local o interceptación clásica está acotado por $|S| \\le 2$, mientras el singlete alcanza el límite cuántico de Tsirelson $|S| = 2\\sqrt{2} \\approx 2.82843$, certificando la ausencia de copia clásica en el enlace."
                        ),
                        en=(
                            "Whereas computational cryptography rests on unproven mathematical hardness assumptions such as integer factoring or lattice problems, **Quantum Key Distribution (QKD)** achieves **information-theoretic security**: even an eavesdropper equipped with unbounded classical or quantum computing power remains strictly constrained by the laws of quantum mechanics. The core physical barrier preventing silent copying of quantum signals is the **no-cloning theorem** (Wootters and Zurek, 1982): no unitary evolution $U$ can clone two non-orthogonal states satisfying $\\langle \\psi_0 | \\psi_1 \\rangle \\neq 0$, because unitarity preserves inner products and forces $\\langle \\psi_0 | \\psi_1 \\rangle = \\langle \\psi_0 | \\psi_1 \\rangle^2$, admitting only orthogonal ($0$) or identical ($1$) states.\n\n"
                            "The **BB84** protocol (Bennett and Brassard, 1984) operationalizes no-cloning using two mutually unbiased bases (**MUBs**): the rectilinear basis $Z = \\{|0\\rangle, |1\\rangle\\}$ and the diagonal basis $X = \\{|+\\rangle, |-\\rangle\\}$, where $|\\pm\\rangle = (|0\\rangle \\pm |1\\rangle)/\\sqrt{2}$ and every cross-basis overlap obeys $|\\langle b_Z | b_X \\rangle|^2 = 1/2$. Protocol execution proceeds across four well-defined phases:\n"
                            "1. **Quantum transmission**: Alice draws independent random key bits $a_i \\in \\{0, 1\\}$ and bases $B_A^{(i)} \\in \\{Z, X\\}$, transmitting single qubits to Bob, who independently selects measurement bases $B_B^{(i)} \\in \\{Z, X\\}$ without prior coordination.\n"
                            "2. **Basis sifting**: over a public authenticated classical channel, Alice and Bob announce bases $(B_A^{(i)}, B_B^{(i)})$, discarding the $50\\%$ mismatch rounds to retain a sifted string of expected length $N_{\\text{sift}}$.\n"
                            "3. **Parameter estimation (QBER)**: they sacrifice a random subset of sifted bits to measure the **Quantum Bit Error Rate** $Q$. Any active interception disturbs conjugate outcomes; a full intercept-resend attack produces $Q_{\\text{IR}} = 25\\%$.\n"
                            "4. **Classical post-processing**: provided $Q$ remains below the asymptotic **Shor-Preskill** abort bound ($Q^* \\approx 11.00\\%$), Alice and Bob run **information reconciliation** (LDPC syndromes or interactive Cascade, leaking at least $h_2(Q)$ bits per sifted bit) followed by **privacy amplification** via 2-universal hash families, invoking the Leftover Hash Lemma to compress Eve's accessible mutual information below an exponentially small security parameter $\\varepsilon_{\\text{sec}} \\le 2^{-s}$.\n\n"
                            "As an entanglement-based alternative, **E91** (Ekert, 1991) distributes Bell singlets $|\\Psi^-\\rangle = (|01\\rangle - |10\\rangle)/\\sqrt{2}$ between Alice and Bob. Alice measures along angles $(0, \\pi/4, \\pi/2)$ and Bob along $(\\pi/4, 0, -\\pi/4)$ in the $XZ$ plane: aligned bases yield anti-correlated raw key bits, while cross-angle correlations evaluate the **CHSH inequality** $S = E(A_0, B_0) + E(A_0, B_1) + E(A_1, B_0) - E(A_1, B_1)$. Every local hidden-variable model or classical intercept-resend relay obeys $|S| \\le 2$, whereas the singlet achieves Tsirelson's quantum maximum $|S| = 2\\sqrt{2} \\approx 2.82843$, directly certifying genuine quantum entanglement on the link."
                        ),
                    ),
                    equations=[
                        r"|+\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}}, \quad |-\rangle = \frac{|0\rangle - |1\rangle}{\sqrt{2}}, \quad |\langle 0 | \pm \rangle|^2 = \frac{1}{2}",
                        r"S_{\text{CHSH}} = E(A_0, B_0) + E(A_0, B_1) + E(A_1, B_0) - E(A_1, B_1), \qquad |S_{\text{clásico}}| \le 2 < |S_{\Psi^-}| = 2\sqrt{2}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Demostración Formal · No-Clonación, QBER de Interceptar-Reenviar (25%) y Cota de Shor-Preskill (11%)",
                            en="Formal Derivation · No-Cloning, Intercept-Resend QBER (25%) & Shor-Preskill Bound (11%)",
                        ),
                        summary=BiText(
                            es="Cuatro pasos que conectan la imposibilidad unitaria de clonar estados conjugados con la perturbación mínima del 25% y el límite asintótico de clave secreta del 11.00%.",
                            en="Four-step proof linking unitary no-cloning of conjugate states to the 25% intercept-resend disturbance and the 11.00% asymptotic secret-key threshold.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="Paso 1 · Imposibilidad unitaria de clonar estados conjugados BB84",
                                    en="Step 1 · Unitary no-cloning on conjugate BB84 states",
                                ),
                                explanation=BiText(
                                    es="Supongamos que existe un operador unitario U capaz de copiar |0⟩ y |+⟩ sobre un registro auxiliar |0⟩. Como U preserva el producto interno, evaluar ⟨0|+⟩ antes y después de clonar obliga a ⟨0|+⟩ = ⟨0|+⟩², lo cual exige ⟨0|+⟩ en {0, 1} y contradice ⟨0|+⟩ = 1/√2.",
                                    en="Assume a unitary U clones both |0⟩ and |+⟩ onto an ancilla |0⟩. Because U preserves inner products, comparing ⟨0|+⟩ before and after cloning forces ⟨0|+⟩ = ⟨0|+⟩², requiring ⟨0|+⟩ in {0, 1} and contradicting ⟨0|+⟩ = 1/√2.",
                                ),
                                equation=r"\langle 0 | + \rangle = \frac{1}{\sqrt{2}} \neq \left(\frac{1}{\sqrt{2}}\right)^2 = \frac{1}{2}",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 2 · Tasa de error QBER = 25% bajo ataque interceptar-reenviar",
                                    en="Step 2 · Intercept-resend QBER = 25% on sifted bits",
                                ),
                                explanation=BiText(
                                    es="Condicionados al tamizado (B_A = B_B), Eve elige B_E = B_A la mitad de las veces (0% de error) y B_E != B_A la otra mitad. En el segundo caso colapsa el fotón en la base conjugada, borrando el bit de Alice de modo que la lectura de Bob coincide o invierte el bit con probabilidad 1/2.",
                                    en="Conditioned on sifting (B_A = B_B), Eve selects B_E = B_A half the time (0% error) and B_E != B_A the other half. In the mismatch case, Eve collapses the photon onto the conjugate basis, flipping Bob's matching-basis outcome with probability 1/2.",
                                ),
                                equation=r"Q_{\text{IR}} = \frac{1}{2}(0) + \frac{1}{2}\left(\frac{1}{2}\right) = \frac{1}{4} = 25\%",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 3 · Tasa asintótica CSS de Shor-Preskill",
                                    en="Step 3 · Shor-Preskill CSS secret key rate",
                                ),
                                explanation=BiText(
                                    es="Reduciendo BB84 a destilación de entrelazamiento con códigos CSS, la reconciliación filtra h_2(e_bit) bits y la amplificación de privacidad descuenta h_2(e_phase) bits por bit tamizado. Bajo ruido despolarizante simétrico (e_bit = e_phase = Q), queda r(Q) = max(0, 1 - 2 h_2(Q)).",
                                    en="Reducing prepare-and-measure BB84 to CSS entanglement distillation, reconciliation leaks h_2(e_bit) bits and privacy amplification removes h_2(e_phase) bits per sifted bit. Under symmetric noise (e_bit = e_phase = Q), the asymptotic rate is r(Q) = max(0, 1 - 2 h_2(Q)).",
                                ),
                                equation=r"r(Q) = \max\big(0,\, 1 - 2 h_2(Q)\big), \qquad h_2(q) = -q\log_2 q - (1 - q)\log_2(1 - q)",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 4 · Umbral crítico de aborto Q* ≈ 11.00%",
                                    en="Step 4 · Critical abort threshold Q* ≈ 11.00%",
                                ),
                                explanation=BiText(
                                    es="Igualando 1 - 2 h_2(Q*) = 0 se obtiene h_2(Q*) = 0.5, cuya raíz en [0, 0.5] es Q* ≈ 0.110028 (11.00%). Como Q_IR = 25% excede holgadamente este umbral (1 - 2 h_2(0.25) = -0.6226 < 0), todo ataque completo interceptar-reenviar fuerza el aborto inmediato.",
                                    en="Setting 1 - 2 h_2(Q*) = 0 gives h_2(Q*) = 0.5, solved on [0, 0.5] at Q* ≈ 0.110028 (11.00%). Because Q_IR = 25% far exceeds this threshold (1 - 2 h_2(0.25) = -0.6226 < 0), full intercept-resend always forces session abort.",
                                ),
                                equation=r"h_2(Q^*) = \frac{1}{2} \implies Q^* \approx 0.110028 < Q_{\text{IR}} = 0.25",
                            ),
                        ],
                        takeaway=BiText(
                            es="La seguridad de BB84 no depende de que Eve acierte pocos bits sino de la cota entrópica r(Q) = 1 - 2 h_2(Q): por encima de Q* ≈ 11.00% no es posible garantizar clave secreta positiva con post-procesado unidireccional.",
                            en="BB84 security rests on the entropic bound r(Q) = 1 - 2 h_2(Q): above Q* ≈ 11.00%, one-way classical post-processing can no longer certify positive secret key rate.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Resuelto: Tasa Secreta de Shor-Preskill en BB84 y Testigo CHSH de E91",
                        en="3. Worked Example: Shor-Preskill Secret Key Rate in BB84 & E91 CHSH Witness",
                    ),
                    body=BiText(
                        es=(
                            "Analicemos un presupuesto cuantitativo completo para un enlace BB84 junto con la verificación cuántica del testigo CHSH en E91. Supongamos que Alice emite $N_{\\text{raw}} = 10^5$ pulsos de un solo fotón sobre una fibra óptica cuya transmitancia combinada con la eficiencia cuántica de los detectores es $\\eta_{\\text{tot}} = 0.08$, de manera que Bob registra $8{,}000$ detecciones válidas. Durante el tamizado de bases ($B_A = B_B$, probabilidad $1/2$), sobreviven $N_{\\text{sift}} = 4{,}000$ bits crudos.\n\n"
                            "Comparemos tres regímenes físicos sobre esa misma sesión de $4{,}000$ bits tamizados:\n"
                            "1. **Canal ruidoso benigno ($Q = 4.0\\%$)**: evaluamos la entropía binaria $h_2(0.04) = -0.04\\log_2(0.04) - 0.96\\log_2(0.96) \\approx 0.24229$. La reconciliación consume al menos $4{,}000 \\times 0.24229 \\approx 969$ bits y la amplificación de privacidad descuenta otros $969$ bits frente a un posible ataque coherente de Eve, dejando una tasa asintótica $r = 1 - 2(0.24229) = 0.51542$ y **$N_{\\text{sec}} \\approx 2{,}062$ bits de clave secreta**.\n"
                            "2. **Frontera crítica de Shor-Preskill ($Q^* = 11.0028\\%$)**: en este punto $h_2(Q^*) = 0.50000$, de modo que el costo conjunto de corregir errores y borrar la información potencial de Eve consume el $100\\%$ de la cadena tamizada ($r = 0.00000$) y el protocolo debe descartar la sesión.\n"
                            "3. **Ataque completo de Eve ($Q = 25.0\\%$)**: aquí $h_2(0.25) = 0.81128$, dando $1 - 2h_2(0.25) = -0.62256 < 0$. La clave secreta destilable es cero y Alice y Bob detectan de inmediato la intrusión.\n\n"
                            "Para contrastar con el protocolo basado en entrelazamiento **E91**, preparamos el estado singlete $|\\Psi^-\\rangle = (|01\\rangle - |10\\rangle)/\\sqrt{2}$ aplicando puertas `X` en ambos qubits seguidas de `H(0)` y `CX(0, 1)`. Al evaluar los cuatro correladores cuánticos $E(A_i, B_j) = \\langle \\Psi^- | (A_i \\otimes B_j) | \\Psi^- \\rangle = -\\cos(\\theta_A - \\theta_B)$ con $A_0 = Z$, $A_1 = X$, $B_0 = (Z + X)/\\sqrt{2}$ y $B_1 = (Z - X)/\\sqrt{2}$, las expectativas valen $-1/\\sqrt{2}$ para los tres primeros términos y $+1/\\sqrt{2}$ para el cuarto, sumando $|S| = 4 / \\sqrt{2} = 2\\sqrt{2} \\approx 2.82843 > 2$."
                        ),
                        en=(
                            "Let us trace an end-to-end throughput budget for a practical BB84 link alongside quantum verification of the E91 CHSH witness. Suppose Alice transmits $N_{\\text{raw}} = 10^5$ single-photon pulses over an optical fiber channel whose combined fiber transmittance and single-photon detector efficiency is $\\eta_{\\text{tot}} = 0.08$, yielding $8{,}000$ valid click events at Bob's receivers. Basis sifting ($B_A = B_B$, occurring with probability $1/2$) retains $N_{\\text{sift}} = 4{,}000$ raw sifted bits.\n\n"
                            "Consider three distinct physical operating regimes evaluated on those exact $4{,}000$ sifted bits:\n"
                            "1. **Benign noisy channel ($Q = 4.0\\%$)**: the binary entropy evaluates to $h_2(0.04) = -0.04\\log_2(0.04) - 0.96\\log_2(0.96) \\approx 0.24229$. Error reconciliation reveals at least $4{,}000 \\times 0.24229 \\approx 969$ parity syndrome bits and privacy amplification sacrifices another $969$ bits to eliminate potential coherent eavesdropping side information, yielding asymptotic secret key rate $r = 1 - 2(0.24229) = 0.51542$ and **$N_{\\text{sec}} \\approx 2{,}062$ secret bits**.\n"
                            "2. **Shor-Preskill critical threshold ($Q^* = 11.0028\\%$)**: at this crossover point $h_2(Q^*) = 0.50000$, so error reconciliation plus privacy amplification exhaust $100\\%$ of the sifted entropy ($r = 0.00000$) and the session immediately aborts key extraction.\n"
                            "3. **Full intercept-resend attack by Eve ($Q = 25.0\\%$)**: here $h_2(0.25) = 0.81128$, producing $1 - 2h_2(0.25) = -0.62256 < 0$. Extractable secret key rate clamps to zero and active eavesdropping is flagged immediately.\n\n"
                            "To cross-check **E91** entanglement certification, we prepare the singlet $|\\Psi^-\\rangle = (|01\\rangle - |10\\rangle)/\\sqrt{2}$ using `X(0); X(1); H(0); CX(0, 1)`. Evaluating the four quantum correlators $E(A_i, B_j) = \\langle \\Psi^- | (A_i \\otimes B_j) | \\Psi^- \\rangle = -\\cos(\\theta_A - \\theta_B)$ for measurement axes $A_0 = Z$, $A_1 = X$, $B_0 = (Z + X)/\\sqrt{2}$, and $B_1 = (Z - X)/\\sqrt{2}$ produces $-1/\\sqrt{2}$ on the first three pairs and $+1/\\sqrt{2}$ on the fourth, yielding $|S| = 4/\\sqrt{2} = 2\\sqrt{2} \\approx 2.82843 > 2$. In production QKD links, finite-key statistical fluctuations (modeled via Hoeffding or Azuma tail bounds) shrink the extractable key length below the asymptotic Shor-Preskill curve whenever $N_{\\text{sift}}$ is small, so real systems accumulate blocks of $10^6$ to $10^8$ pulses before running privacy amplification."
                        ),
                    ),
                    equations=[
                        r"N_{\text{sec}} = N_{\text{sift}} \cdot \max\big(0,\, 1 - 2 h_2(Q)\big) \approx 4000 \times 0.51542 \approx 2062\text{ bits } (Q = 4\%)",
                    ],
                    code_example=(
                        "import math\n"
                        "from qiskit import QuantumCircuit\n"
                        "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
                        "qc = QuantumCircuit(2)\n"
                        "qc.x(0); qc.x(1); qc.h(0); qc.cx(0, 1)\n"
                        "sv = Statevector.from_instruction(qc)\n"
                        "A0, A1 = SparsePauliOp('Z'), SparsePauliOp('X')\n"
                        "B0 = SparsePauliOp.from_list([('Z', math.cos(math.pi / 4)), ('X', math.sin(math.pi / 4))])\n"
                        "B1 = SparsePauliOp.from_list([('Z', math.cos(-math.pi / 4)), ('X', math.sin(-math.pi / 4))])\n"
                        "S = (\n"
                        "    sv.expectation_value(A0 ^ B0).real\n"
                        "    + sv.expectation_value(A0 ^ B1).real\n"
                        "    + sv.expectation_value(A1 ^ B0).real\n"
                        "    - sv.expectation_value(A1 ^ B1).real\n"
                        ")\n"
                        "print(f'E91 Bell CHSH witness |S| = {abs(S):.5f} (Classical <= 2.0, Quantum max = {2*math.sqrt(2):.5f})')\n"
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Balance de Clave Secreta BB84 y Certificación E91 en Qiskit",
                            en="Worked Example · BB84 Secret Key Budget & E91 CHSH Certification in Qiskit",
                        ),
                        problem=BiText(
                            es="Con N_sift = 4000 bits tamizados, calcula la tasa secreta de Shor-Preskill en Q = 4%, Q* = 11.0028% y Q = 25%, y verifica en Qiskit que el singlete E91 viola la cota clásica CHSH alcanzando |S| = 2√2.",
                            en="With N_sift = 4000 sifted bits, compute the Shor-Preskill secret key rate at Q = 4%, Q* = 11.0028%, and Q = 25%, and verify in Qiskit that the E91 singlet violates the classical CHSH bound at |S| = 2√2.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="1. Régimen operativo benigno (Q = 0.04)",
                                    en="1. Benign operating regime (Q = 0.04)",
                                ),
                                explanation=BiText(
                                    es="Calculamos h_2(0.04) = 0.24229 y obtenemos r = 1 - 2(0.24229) = 0.51542, por lo que 4000 bits tamizados producen aproximadamente 2061.7 bits secretos.",
                                    en="Evaluate h_2(0.04) = 0.24229, giving r = 1 - 2(0.24229) = 0.51542, so 4000 sifted bits yield roughly 2061.7 secret bits.",
                                ),
                                equation=r"r(0.04) = 1 - 2(0.24229) = 0.51542 \implies N_{\text{sec}} \approx 2061.7\text{ bits}",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="2. Cruce en Q* = 11.0028% y aborto en Q = 25%",
                                    en="2. Crossover at Q* = 11.0028% and abort at Q = 25%",
                                ),
                                explanation=BiText(
                                    es="En Q* = 0.110028 resulta h_2 = 0.50000 y r = 0.00000; bajo interceptación total de Eve (Q = 0.25) obtenemos h_2 = 0.81128 y una tasa acotada de 0.00000.",
                                    en="At Q* = 0.110028 we find h_2 = 0.50000 and r = 0.00000; under full intercept-resend (Q = 0.25), h_2 = 0.81128 and clamped rate equals 0.00000.",
                                ),
                                equation=r"r(0.110028) = 0, \qquad 1 - 2 h_2(0.25) = -0.62256 < 0",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="3. Construcción del singlete E91 y observables XZ",
                                    en="3. E91 singlet preparation and XZ observables",
                                ),
                                explanation=BiText(
                                    es="Construimos |Ψ⁻⟩ = (|01⟩ - |10⟩)/√2 con X(0), X(1), H(0), CX(0,1) y definimos operadores O(θ) = cos(θ)Z + sin(θ)X para A_0(0), A_1(π/2), B_0(π/4) y B_1(-π/4).",
                                    en="Prepare |Ψ⁻⟩ = (|01⟩ - |10⟩)/√2 via X(0), X(1), H(0), CX(0,1) and build observables O(θ) = cos(θ)Z + sin(θ)X for A_0(0), A_1(π/2), B_0(π/4), and B_1(-π/4).",
                                ),
                                equation=r"|\Psi^-\rangle = (\text{CX}_{0,1})(H \otimes I)(X \otimes X)|00\rangle",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="4. Evaluación exacta del testigo CHSH",
                                    en="4. Exact CHSH witness evaluation",
                                ),
                                explanation=BiText(
                                    es="Sumamos las cuatro esperanzas cuánticas ⟨A_0 B_0⟩ + ⟨A_0 B_1⟩ + ⟨A_1 B_0⟩ - ⟨A_1 B_1⟩ y confirmamos |S| = 2.828427 = 2√2 > 2.",
                                    en="Evaluate ⟨A_0 B_0⟩ + ⟨A_0 B_1⟩ + ⟨A_1 B_0⟩ - ⟨A_1 B_1⟩, confirming |S| = 2.828427 = 2√2 > 2.",
                                ),
                                equation=r"|S| = \left|-\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}}\right| = 2\sqrt{2} \approx 2.828427",
                            ),
                        ],
                        result=BiText(
                            es="Con Q = 4% sobre 4000 bits tamizados se destilan 2061.7 bits seguros; a partir de 11.0028% (y en 25%) la clave cae a 0. Simultáneamente, el singlete E91 alcanza |S| = 2.828427.",
                            en="At Q = 4% over 4000 sifted bits we distill 2061.7 secret bits; at 11.0028% and 25% the secret rate clamps to 0. Simultaneously, the E91 singlet achieves |S| = 2.828427.",
                        ),
                        verification_code=(
                            "import math\n"
                            "from qiskit import QuantumCircuit\n"
                            "from qiskit.quantum_info import SparsePauliOp, Statevector\n\n"
                            "def h2(q):\n"
                            "    if q <= 0.0 or q >= 1.0:\n"
                            "        return 0.0\n"
                            "    return -q * math.log2(q) - (1.0 - q) * math.log2(1.0 - q)\n\n"
                            "n_sift = 4000\n"
                            "for label, qber in [('Noisy channel (4%)', 0.04), ('Shor-Preskill bound (11%)', 0.110028), ('Eve intercept-resend (25%)', 0.25)]:\n"
                            "    rate = max(0.0, 1.0 - 2.0 * h2(qber))\n"
                            "    print(f'{label}: QBER={qber:.4f}, h2={h2(qber):.5f}, rate={rate:.5f}, sec_bits={n_sift * rate:.1f}')\n\n"
                            "qc = QuantumCircuit(2)\n"
                            "qc.x(0)\n"
                            "qc.x(1)\n"
                            "qc.h(0)\n"
                            "qc.cx(0, 1)\n"
                            "sv = Statevector.from_instruction(qc)\n\n"
                            "def xz_op(theta):\n"
                            "    return SparsePauliOp.from_list([('Z', math.cos(theta)), ('X', math.sin(theta))])\n\n"
                            "A0, A1 = xz_op(0.0), xz_op(math.pi / 2.0)\n"
                            "B0, B1 = xz_op(math.pi / 4.0), xz_op(-math.pi / 4.0)\n"
                            "S = (\n"
                            "    sv.expectation_value(A0 ^ B0).real\n"
                            "    + sv.expectation_value(A0 ^ B1).real\n"
                            "    + sv.expectation_value(A1 ^ B0).real\n"
                            "    - sv.expectation_value(A1 ^ B1).real\n"
                            ")\n"
                            "print(f'E91 Singlet CHSH |S| = {abs(S):.6f} (Tsirelson = {2.0 * math.sqrt(2.0):.6f})')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Ingeniería de QKD Real: Ataques PNS, Decoy-State BB84, Límite PLOB y Autenticación",
                        en="4. Real-World QKD Engineering: PNS Attacks, Decoy-State BB84, PLOB Limit & Authentication",
                    ),
                    body=BiText(
                        es=(
                            "La prueba ideal de BB84 asume emisores de un solo fotón deterministas, detectores perfectos y canales clásicos autenticados. En implementaciones reales con láseres de telecomunicaciones atenuados (*weak coherent pulses*, WCP), el número de fotones por pulso obedece una **estadística de Poisson** $P(n|\\mu) = e^{-\\mu}\\mu^n / n!$. Aunque se elija una intensidad media baja (como $\\mu = 0.5$), una fracción apreciable de pulsos no vacíos contiene $n \\ge 2$ fotones codificados en el mismo estado cuántico. Esto habilita el ataque **Photon-Number-Splitting (PNS)**: un adversario con medición cuántica no destructiva (QND) cuenta $n$ sin alterar la polarización, bloquea parte de los pulsos de $n = 1$ (simulando pérdida natural de fibra) y separa un fotón de cada pulso multifotónico $n \\ge 2$ guardándolo en una memoria cuántica hasta escuchar la base pública de Alice, obteniendo información perfecta con **cero QBER**.\n\n"
                            "La defensa estándar industrial es **Decoy-State BB84** (Hwang 2003; Lo, Ma y Chen 2005): Alice varía aleatoriamente pulso a pulso la intensidad entre señal ($\\mu \\approx 0.5$), señuelo débil ($\\nu \\approx 0.1$) y vacío ($0$). Como Eve no puede distinguir un pulso aislado de $n=1$ emitido desde la distribución $\\mu$ frente a uno emitido desde $\\nu$, cualquier intento de suprimir selectivamente pulsos de un fotón rompe las relaciones estadísticas entre las tasas de detección observadas $Q_\\mu, Q_\\nu$ y acota rigurosamente la fracción segura de clics monofotónicos $Y_1$ dentro del marco **GLLP** (*Gottesman-Lo-Lutkenhaus-Preskill*).\n\n"
                            "El segundo cuello de botella físico es la **atenuación exponencial en fibra óptica** estándar de sílice ($\\alpha \\approx 0.2\\text{ dB/km}$ a $1550\\text{ nm}$), cuya transmitancia escala como $\\eta(L) = 10^{-\\alpha L / 10}$. Como demostró el **límite PLOB** (Pirandola, Laurenza, Ottaviani y Banchi, 2017), la capacidad secreta máxima de cualquier protocolo QKD punto a punto sin repetidores cuánticos es $C_{\\text{PLOB}}(\\eta) = -\\log_2(1 - \\eta) \\approx 1.44\\,\\eta$ bits por uso de canal a larga distancia. A $100\\text{ km}$ ($20\\text{ dB}$), $\\eta = 10^{-2}$; a $500\\text{ km}$ ($100\\text{ dB}$), $\\eta = 10^{-10}$, volviendo impracticable la fibra directa más allá de ~100–200 km sin nodos confiables intermedios o enlaces satelitales en espacio libre (como el satélite Micius).\n\n"
                            "Finalmente, QKD **no resuelve la autenticación de identidades**: todo protocolo QKD requiere un canal clásico autenticado para tamizado y reconciliación. Sin un secreto previo simétrico (MAC de Wegman-Carter) o firmas digitales post-cuánticas (**ML-DSA / SLH-DSA**), Eve ejecuta un ataque clásico *Man-in-the-Middle* entablando dos sesiones QKD independientes con Alice y Bob sin generar QBER. Por ello, QKD y PQC son tecnologías complementarias: PQC autentica y protege todo el tráfico general de Internet, mientras QKD aporta expansión física de claves en enlaces críticos punto a punto."
                        ),
                        en=(
                            "Ideal BB84 proofs assume deterministic single-photon sources, lossless detectors, and authenticated classical channels. In practical optical deployments built with attenuated telecom lasers (*weak coherent pulses*, WCP), photon count per pulse follows a **Poisson distribution** $P(n|\\mu) = e^{-\\mu}\\mu^n / n!$. Even at a low mean photon number such as $\\mu = 0.5$, a non-trivial fraction of non-empty pulses carries $n \\ge 2$ identically polarized photons. This enables the **Photon-Number-Splitting (PNS)** attack: an eavesdropper performs a quantum non-demolition (QND) photon-number measurement without disturbing polarization, blocks or attenuates single-photon pulses ($n = 1$) to mimic natural fiber loss, and splits one photon off every multi-photon pulse ($n \\ge 2$) into a quantum memory until basis sifting occurs, gaining full key knowledge with **zero QBER**.\n\n"
                            "The universal industrial countermeasure is **Decoy-State BB84** (Hwang 2003; Lo, Ma, and Chen 2005): Alice randomly modulates pulse intensity pulse-by-pulse among signal ($\\mu \\approx 0.5$), weak decoy ($\\nu \\approx 0.1$), and vacuum ($0$). Because Eve cannot tell whether an isolated $n = 1$ photon originated from intensity $\\mu$ or $\\nu$, selectively suppressing single-photon yields violates the linear constraints linking observed detection gains $Q_\\mu, Q_\\nu$ and tightly lower-bounds the genuine single-photon yield $Y_1$ and error rate $e_1$ under the **GLLP** (*Gottesman-Lo-Lutkenhaus-Preskill*) security framework.\n\n"
                            "A second hard physical limit is **exponential fiber attenuation** in standard silica telecom fiber ($\\alpha \\approx 0.2\\text{ dB/km}$ at $1550\\text{ nm}$), giving channel transmittance $\\eta(L) = 10^{-\\alpha L / 10}$. As proved by the **PLOB bound** (Pirandola, Laurenza, Ottaviani, and Banchi, 2017), the fundamental secret-key capacity of any repeaterless point-to-point QKD protocol obeys $C_{\\text{PLOB}}(\\eta) = -\\log_2(1 - \\eta) \\approx 1.44\\,\\eta$ bits per channel use at high loss. At $100\\text{ km}$ ($20\\text{ dB}$), $\\eta = 10^{-2}$; at $500\\text{ km}$ ($100\\text{ dB}$), $\\eta = 10^{-10}$, capping repeaterless fiber links near ~100–200 km unless trusted intermediate relays or free-space satellites (such as the Micius orbital link) are introduced.\n\n"
                            "Finally, QKD **does not authenticate endpoint identities**: every QKD session requires an authenticated classical channel for basis sifting and error reconciliation. Without a pre-shared symmetric MAC (Wegman-Carter) or post-quantum signatures (**ML-DSA / SLH-DSA**), Eve executes a classical Man-in-the-Middle attack running two independent QKD links with Alice and Bob at zero QBER. Consequently, QKD and PQC are architectural complements: PQC authenticates endpoints and secures general internet traffic, whereas QKD provides physical point-to-point key expansion on dedicated links."
                        ),
                    ),
                    equations=[
                        r"P(n \mid \mu) = e^{-\mu}\frac{\mu^n}{n!}, \qquad C_{\text{PLOB}}(\eta) = -\log_2(1 - \eta), \quad \eta = 10^{-\alpha L / 10}",
                    ],
                    callout=BiText(
                        es="QKD es un protocolo de expansión de claves entre extremos ya autenticados, nunca de autenticación inicial: sin MAC Wegman-Carter o firma PQC en el canal clásico, el ataque Man-in-the-Middle pasa completamente desapercibido.",
                        en="QKD is strictly a key-expansion primitive between already-authenticated parties, never an identity authenticator: without a Wegman-Carter MAC or PQC signature on the classical channel, Man-in-the-Middle succeeds at zero QBER.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-qkd-auth",
                        prompt=BiText(
                            es="Si Alice y Bob ejecutan BB84 sobre una fibra cuántica perfecta, pero olvidan autenticar el canal clásico donde anuncian sus bases (y no tienen firma PQC ni secreto previo), ¿sigue siendo seguro el protocolo?",
                            en="If Alice and Bob run BB84 over an ideal quantum fiber yet leave their classical basis-reconciliation channel completely unauthenticated, is the protocol still secure?",
                        ),
                        options=[
                            BiText(
                                es="Sí: BB84 prescinde por diseño de toda autenticación clásica previa en el canal",
                                en="Yes: BB84 structurally needs zero classical authentication steps on any channel",
                            ),
                            BiText(
                                es="No: Eve hace Man-in-the-Middle con ambos extremos sin generar QBER",
                                en="No: Eve runs Man-in-the-Middle keys with both sides showing zero QBER",
                            ),
                            BiText(
                                es="Sí: la ley física de no-clonación autentica automáticamente identidades digitales",
                                en="Yes: physical no-cloning inherently authenticates remote sender identities",
                            ),
                        ],
                        correct_index=1,
                        misconception_tag="pqc-vs-qkd",
                        explanation=BiText(
                            es="QKD distribuye/expande claves secretas entre dos partes YA autenticadas; por eso en seguridad real se combina PQC (autenticación) + QKD.",
                            en="QKD is key expansion, not identity authentication; real deployments authenticate the public classical channel with PQC or pre-shared symmetric MACs.",
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="bb84",
                preset_id="eve_on",
                title=BiText(
                    es="Visualizador Paso a Paso del Protocolo BB84 y Detección de Eve",
                    en="Step-by-Step BB84 QKD & Eavesdropper (Eve) Visualizer",
                ),
                instructions=BiText(
                    es="Envía fotones individuales de Alice a Bob alternando bases Z (+) y X (×). Enciende a Eve para comprobar cómo la intercepción inyecta ~25% de QBER (muy por encima del umbral crítico de 11%).",
                    en="Transmit individual photons from Alice to Bob across Z (+) and X (×) bases. Toggle Eve ON/OFF to verify how eavesdropping injects ~25% QBER (well above the 11% Shor-Preskill bound).",
                ),
                missions=[
                    LabMission(
                        id="mission-bb84-eve",
                        title=BiText(
                            es="Misión POE: Detecta la espía Eve mediante el salto de QBER (>15%)",
                            en="POE Mission: Expose Eavesdropper Eve via QBER Jump (>15%)",
                        ),
                        poe_predict_prompt=BiText(
                            es="Si Eve aplica un ataque interceptar-y-reenviar midiendo al azar en Z o X cada fotón de Alice en BB84, ¿qué porcentaje aproximado de error (QBER) medirán Alice y Bob sobre los bits donde coinciden sus bases?",
                            en="If Eve intercepts and resends every photon measuring randomly in Z or X during BB84, roughly what QBER percentage will Alice and Bob detect across their matching bases?",
                        ),
                        poe_predict_options=[
                            BiText(es="0%, porque medir y reenviar conserva intacta la fase cuando Alice reenvía", en="0%, because intercept-and-resend preserves original bases after retransmission"),
                            BiText(es="50%, porque cada fotón queda totalmente aleatorizado en toda base", en="50%, because intercepting randomizes photons across every single round"),
                            BiText(es="25%, pues Eve erra la base el 50% y altera la lectura de Bob la mitad", en="25%, since Eve misses the basis 50% of runs and flips Bob's readout half of those"),
                            BiText(es="100%, porque la violación CHSH invierte cada bit clásico tamizado", en="100%, because CHSH detection inverts every sifted classical key bit"),
                        ],
                        poe_predict_correct=2,
                        goal=BiText(
                            es="Activa a Eve en el Visualizador BB84, transmite un lote de fotones y verifica que el QBER medido supere el umbral de alerta (QBER ≥ 15%).",
                            en="Enable Eve in the BB84 Visualizer, run a photon batch transmission, and verify observed QBER rises cleanly above alert threshold (QBER ≥ 15%).",
                        ),
                        verify_kind="bb84_eve",
                        verify_params={"min_qber_eve": 0.15},
                        explain_prompt=BiText(
                            es="Apaga luego a Eve y re-simula: QBER vuelve a ~0% en canal ideal. Recuerda el límite teórico de Shor-Preskill: por encima del 11% QBER se aborta la clave.",
                            en="Next switch Eve OFF and re-run: QBER collapses back to ~0%. Under Shor-Preskill bounds, real QKD aborts whenever sifted QBER reaches ~11%.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-aes-grover",
                    prompt=BiText(
                        es="Para mantener al menos 128 bits de seguridad efectiva frente a un atacante con un computador cuántico ejecutando Grover, ¿qué tamaño de clave AES se recomienda?",
                        en="To retain at least 128 bits of effective security against a quantum attacker running Grover, which AES key size is recommended?",
                    ),
                    options=[
                        BiText(es="AES-128, pues la complejidad cuadrática deja 128 bits intactos sin costo", en="AES-128, since quadratic search leaves 128 security bits untouched"),
                        BiText(es="AES-64, duplicando rondas clásicas para bloquear la QFT inversa modular", en="AES-64, simply doubling classical round count to defeat inverse QFT"),
                        BiText(es="AES-256, pues Grover reduce √(2²⁵⁶) a ~128 bits de seguridad", en="AES-256, because Grover leaves √(2²⁵⁶) ≈ 128 bits of security"),
                        BiText(es="Ningún AES sirve, pues Shor factoriza todas las claves simétricas del bloque", en="No AES works, because Shor factors all symmetric block ciphers cleanly"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Grover reduce la seguridad efectiva aproximadamente a la mitad del exponente: AES-256 conserva ~128 bits de seguridad cuántica.",
                        en="Grover halves effective brute-force bit strength, leaving AES-256 with ~128-bit quantum security.",
                    ),
                    misconception_tag="pqc-vs-qkd",
                    tier2_prompt=BiText(
                        es="Compara el impacto de Shor vs. Grover en la arquitectura práctica de migración criptográfica PQC vs. AES:",
                        en="Contrast Shor vs. Grover's practical impact on symmetric AES keys vs. asymmetric PQC migration:",
                    ),
                    tier2_options=[
                        BiText(
                            es="Grover rompe AES-128 en tiempo polinómico logarítmico, forzando a usar BB84 cuántico para reemplazar todo cifrado simétrico en Internet actual y futura",
                            en="Grover breaks AES-128 in polynomial time, forcing full replacement of symmetric encryption with BB84 QKD across today's Internet",
                        ),
                        BiText(
                            es="Shor rompe RSA/ECC exponencialmente (requiere migrar a ML-KEM/ML-DSA); Grover solo logra ganancia cuadrática √N, mitigada duplicando AES-128 a AES-256",
                            en="Shor breaks RSA/ECC exponentially (requiring ML-KEM/ML-DSA migration); Grover gives only quadratic √N speedup, mitigated by doubling AES keys to 256 bits",
                        ),
                        BiText(
                            es="Ni Shor ni Grover afectan claves reales porque los chips cuánticos carecen de memoria clásica RAM",
                            en="Neither Shor nor Grover threatens deployed keys without infinite coherence time",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="RSA/ECDH caen ante O((log N)³) de Shor (exige algoritmos basados en retículos ML-KEM/ML-DSA), mientras AES-256 mantiene √(2²⁵⁶) = 2¹²⁸ consultas oracle-costosas.",
                        en="RSA/ECC fall to polynomial Shor (requiring PQC migration to lattices/hashes), whereas doubling symmetric keys to AES-256 preserves 128-bit security.",
                    ),
                ),
                QuizQuestion(
                    id="q2-bb84-qber",
                    prompt=BiText(
                        es="En BB84 ideal, si Eve intercepta y reenvía cada fotón midiendo al azar en base Z o X, ¿qué tasa de error (QBER) observarán Alice y Bob al comparar las bases coincidentes?",
                        en="In ideal BB84, if Eve intercepts-and-resends every photon guessing Z or X randomly, what QBER will Alice and Bob detect on sifted bits?",
                    ),
                    options=[
                        BiText(es="0% (si Eve reenvía el mismo fotón colapsado no se altera la lectura final)", en="0% (retransmitting the collapsed state leaves zero error on Bob)"),
                        BiText(es="75% (la interferencia conjugada entre X y Z invierte tres de cuatro bits)", en="75% (conjugate X and Z interference flips three quarters of bits)"),
                        BiText(es="100% (todos los bits tamizados llegan invertidos por la regla de no-clonación)", en="100% (no-cloning flips every single sifted bit deterministically)"),
                        BiText(es="25% (Eve erra la base 50% y Bob lee opuesto 50% de esas veces)", en="25% (Eve guesses wrong basis 50% and Bob flips outcome 50%)"),
                    ],
                    correct_index=3,
                    misconception_tag="measurement-reversible",
                    explanation=BiText(
                        es="Eve acierta la base el 50% de veces (0% error) y falla el otro 50%, donde Bob luego obtiene el bit opuesto el 50% de veces: 0.5 × 0.5 = 25% QBER.",
                        en="Eve guesses the wrong basis 50% of the time, introducing a 50% flip upon Bob's matching-basis readout: 0.5 × 0.5 = 25% QBER.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Por qué Eve no puede simplemente medir el fotón en la base Z, anotar el resultado y restaurar el estado previo antes de reenviarlo a Bob?",
                        en="Tier 2 (Reasoning): Why can Eve not simply measure each photon in the Z basis, record the outcome, and restore the prior state before forwarding it to Bob?",
                    ),
                    tier2_options=[
                        BiText(
                            es="La medición proyectiva colapsa |+⟩ o |−⟩ hacia |0⟩ o |1⟩ borrando irreversiblemente en cuál estado conjugado venía preparado, y la no-clonación impide copiar antes de medir",
                            en="Projective measurement collapses |+⟩ or |−⟩ to |0⟩ or |1⟩, irreversibly erasing which conjugate state arrived, while no-cloning forbids copying before measuring",
                        ),
                        BiText(
                            es="Porque medir en la base Z atenúa la frecuencia óptica del láser por debajo del umbral de detección de los fotodiodos semiconductores comerciales de Bob en telecomunicaciones",
                            en="Because measuring in Z redshifts the optical laser frequency below the sensitivity cutoff of Bob's commercial telecom avalanche photodiodes",
                        ),
                        BiText(
                            es="Porque toda compuerta cuántica es irreversible y carece de inversa unitaria en física óptica lineal, lo que obliga a descartar cada pulso en el receptor",
                            en="Because all quantum gates are irreversible without unitary inverses in linear optics, forcing the receiver to discard every incoming pulse",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="La medición en Z proyecta estados X a eigenestados de Z perdiendo la coherencia de fase que distinguía |+⟩ de |−⟩; sin conocer la base de Alice ni poder clonar el fotón, Eve no puede reconstruir el estado original.",
                        en="A Z-basis measurement projects X-basis states onto Z eigenstates, destroying the phase coherence distinguishing |+⟩ from |−⟩; without Alice's basis or cloning, Eve cannot reconstruct the original state.",
                    ),
                ),
                QuizQuestion(
                    id="q3-shor-preskill-11",
                    prompt=BiText(
                        es="En BB84 ideal, ¿cuál es aproximadamente la cota máxima de QBER (Shor-Preskill) por encima de la cual ya NO se puede extraer ninguna clave segura positiva mediante reconciliación y amplificación de privacidad?",
                        en="In ideal BB84, roughly above which Shor-Preskill QBER bound is it impossible to distill a positive secret key rate?",
                    ),
                    options=[
                        BiText(es="~50% equivalente al azar puro cuando las bases ortogonales se mezclan", en="~50% corresponding to unbiased random guesses across orthogonal bases"),
                        BiText(es="~11% (donde la tasa asintótica 1 - 2·h₂(Q) cae a cero)", en="~11% (where asymptotic key capacity 1 - 2·h₂(Q) hits zero)"),
                        BiText(es="~0.01% tolerable solo dentro de cavidades criogénicas ópticas ultra-estables", en="~0.01% sustainable solely inside stabilized cryogenic optical cavities"),
                        BiText(es="~25% coincidente con la perturbación exacta de interceptación y reenvío completo", en="~25% matching the exact disturbance of a full intercept-resend attack"),
                    ],
                    correct_index=1,
                    misconception_tag="classical-hidden-variable",
                    explanation=BiText(
                        es="Por debajo de h₂(QBER) < 0.5 (entropía binaria -> QBER ≈ 11%), la tasa asintótica 1 - 2·h₂(Q) > 0 garantiza clave secreta tras amplificación de privacidad.",
                        en="Secret key capacity 1 - 2·h₂(Q) drops below 0 near Q ≈ 11%, defining the fundamental abort threshold.",
                    ),
                ),
                QuizQuestion(
                    id="q4-privacy-amplification",
                    prompt=BiText(
                        es="¿Qué hacen exactamente la 'Reconciliación de Información' y la 'Amplificación de Privacidad' al final de BB84 cuando hay un QBER pequeño (ej. 3% por ruido óptico)?",
                        en="What do 'Information Reconciliation' and 'Privacy Amplification' accomplish at the end of BB84 when optical noise leaves a small ~3% QBER?",
                    ),
                    options=[
                        BiText(es="Reenvían los fotones al pasado para corregir el canal óptico", en="Resend photons backward along time to erase noise losses"),
                        BiText(es="Factorizan claves públicas RSA con QFT para validar bases", en="Factor public RSA moduli via QFT to authenticate basis announcements"),
                        BiText(es="Corrigen discrepancias por síndrome y comprimen con hash 2-universal vs Eve", en="Fix errors classically via syndromes and hash 2-universally to zero out Eve"),
                        BiText(es="Duplican la tasa de bombeo láser aumentando la intensidad media", en="Double laser pulse intensity to boost raw transmission distance"),
                    ],
                    correct_index=2,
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
                        BiText(es="Photon-Number-Splitting (PNS), detectando robo con intensidades variables", en="Photon-Number-Splitting (PNS), catching split photons via variable intensity"),
                        BiText(es="Ataque cuántico cuadrático de Grover contra claves simétricas AES-128 en bloque", en="Quadratic Grover search attacking symmetric AES-128 block ciphertexts"),
                        BiText(es="Desbordamiento de precisión en coma flotante al tabular bases clásicas en red", en="Floating-point truncation rounding during software basis reconciliation"),
                        BiText(es="Correlación térmica en detectores superconductores que ignora estadísticas Poisson", en="Thermal correlation across superconducting detectors ignoring Poisson stats"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Al mezclar señales con intensidades 'señuelo' (decoy), Alice y Bob miden por separado la transmitancia de pulsos de 1 fotón, bloqueando ataques PNS.",
                        en="Randomizing decoy pulse intensities lets Alice & Bob tightly bound single-photon channel yield and defeat PNS eavesdropping.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-crypto-bb84-partial-eve",
                    prompt=BiText(
                        es="En un enlace BB84 con tasa de error intrínseca $Q_0 = {q0}\\%$ y un ataque parcial donde Eve intercepta y reenvía una fracción $f = {f}$ de los fotones midiendo al azar en $\\{{Z, X\\}}$, la tasa total observada es $Q = (1 - f) Q_0 + 25 f$ (en porcentaje). Calcula el QBER total esperado en $\\%$.",
                        en="In a BB84 link with intrinsic baseline error $Q_0 = {q0}\\%$ and a partial intercept-resend attack on a fraction $f = {f}$ of photons in random $\\{{Z, X\\}}$ bases, the observed error rate follows $Q = (1 - f) Q_0 + 25 f$ (in percent). Compute the total expected QBER in $\\%$.",
                    ),
                    unit="%",
                    numeric_answer=11.2,
                    tolerance=0.1,
                    formula_hint=BiText(
                        es="$Q(\\%) = (1 - f) Q_0 + 25 f$",
                        en="$Q(\\%) = (1 - f) Q_0 + 25 f$",
                    ),
                    explanation=BiText(
                        es="Los pulsos no interceptados conservan $Q_0 = {q0}\\%$, mientras la fracción $f = {f}$ intervenida por Eve aporta $25\\%$ de error.",
                        en="Unintercepted pulses retain baseline error $Q_0 = {q0}\\%$, while the intercepted fraction $f = {f}$ contributes $25\\%$ error.",
                    ),
                    misconception_tag="measurement-reversible",
                    variants=[
                        NumericVariant(params={"f": 0.40, "q0": 2.0}, numeric_answer=11.2),
                        NumericVariant(params={"f": 0.60, "q0": 1.5}, numeric_answer=15.6),
                        NumericVariant(params={"f": 0.20, "q0": 3.0}, numeric_answer=7.4),
                    ],
                ),
                NumericQuestion(
                    id="num-crypto-shor-preskill-rate",
                    prompt=BiText(
                        es="Tras el tamizado de bases en BB84 quedan $N_{{\\text{{sift}}}} = {nsift}$ bits con un QBER medido $Q = {q}$ (donde la entropía binaria vale $h_2({q}) = {h2}$). Aplicando la cota asintótica de Shor-Preskill $N_{{\\text{{sec}}}} = N_{{\\text{{sift}}}} \\cdot (1 - 2 h_2(Q))$, ¿cuántos bits de clave secreta pueden destilarse?",
                        en="After BB84 basis sifting, $N_{{\\text{{sift}}}} = {nsift}$ bits remain with measured QBER $Q = {q}$ (binary entropy $h_2({q}) = {h2}$). Using the asymptotic Shor-Preskill rate $N_{{\\text{{sec}}}} = N_{{\\text{{sift}}}} \\cdot (1 - 2 h_2(Q))$, how many secret key bits can be distilled?",
                    ),
                    unit="bits",
                    numeric_answer=7171.18,
                    tolerance=5.0,
                    formula_hint=BiText(
                        es="$N_{{\\text{{sec}}}} = N_{{\\text{{sift}}}} \\cdot (1 - 2 h_2(Q))$",
                        en="$N_{{\\text{{sec}}}} = N_{{\\text{{sift}}}} \\cdot (1 - 2 h_2(Q))$",
                    ),
                    explanation=BiText(
                        es="Cada bit tamizado pierde $h_2({q}) = {h2}$ bits por reconciliación de errores y otros $h_2({q})$ bits por amplificación de privacidad.",
                        en="Each sifted bit loses $h_2({q}) = {h2}$ bits to error reconciliation and another $h_2({q})$ bits to privacy amplification.",
                    ),
                    misconception_tag="pqc-vs-qkd",
                    variants=[
                        NumericVariant(params={"nsift": 10000, "q": 0.02, "h2": 0.141441}, numeric_answer=7171.18),
                        NumericVariant(params={"nsift": 8000, "q": 0.05, "h2": 0.286397}, numeric_answer=3417.65),
                        NumericVariant(params={"nsift": 12000, "q": 0.08, "h2": 0.402179}, numeric_answer=2347.70),
                    ],
                ),
                NumericQuestion(
                    id="num-crypto-plob-capacity",
                    prompt=BiText(
                        es="Un enlace de fibra óptica sin repetidores de longitud $L = {L}\\text{{ km}}$ presenta atenuación $\\alpha = {alpha}\\text{{ dB/km}}$, por lo que su transmitancia vale $\\eta = 10^{{-\\alpha L / 10}}$. Calcula la cota superior de capacidad secreta PLOB por pulso $C_{{\\text{{PLOB}}}} = -\\log_2(1 - \\eta)$ (en bits/uso).",
                        en="A repeaterless optical fiber link of length $L = {L}\\text{{ km}}$ has attenuation $\\alpha = {alpha}\\text{{ dB/km}}$, giving transmittance $\\eta = 10^{{-\\alpha L / 10}}$. Compute the PLOB upper bound on secret-key capacity per channel use $C_{{\\text{{PLOB}}}} = -\\log_2(1 - \\eta)$ (in bits/use).",
                    ),
                    unit="bits/use",
                    numeric_answer=1.00343,
                    tolerance=0.002,
                    formula_hint=BiText(
                        es="$C_{{\\text{{PLOB}}}} = -\\log_2(1 - 10^{{-\\alpha L / 10}})$",
                        en="$C_{{\\text{{PLOB}}}} = -\\log_2(1 - 10^{{-\\alpha L / 10}})$",
                    ),
                    explanation=BiText(
                        es="Con $\\alpha L = {L} \\times {alpha}$ dB se obtiene $\\eta = 10^{{-\\alpha L / 10}}$ y la cota PLOB $-\\log_2(1 - \\eta)$.",
                        en="With $\\alpha L = {L} \\times {alpha}$ dB, we evaluate $\\eta = 10^{{-\\alpha L / 10}}$ and the PLOB bound $-\\log_2(1 - \\eta)$.",
                    ),
                    variants=[
                        NumericVariant(params={"L": 15, "alpha": 0.2}, numeric_answer=1.00343),
                        NumericVariant(params={"L": 30, "alpha": 0.2}, numeric_answer=0.41733),
                        NumericVariant(params={"L": 50, "alpha": 0.2}, numeric_answer=0.15200),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Quantum Cryptography: Public Key Distribution and Coin Tossing (BB84)",
                    authors_or_org="C. H. Bennett & G. Brassard (IEEE / Theoretical Computer Science)",
                    year=1984,
                    url="https://www.sciencedirect.com/science/article/pii/S0304397514004241",
                ),
                Reference(
                    title="Simple Proof of Security of the BB84 Quantum Key Distribution Protocol",
                    authors_or_org="P. W. Shor & J. Preskill (PRL)",
                    year=2000,
                    url="https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.85.441",
                ),
                Reference(
                    title="Quantum Cryptography Based on Bell's Theorem (E91)",
                    authors_or_org="A. K. Ekert (Physical Review Letters)",
                    year=1991,
                    url="https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.67.661",
                ),
                Reference(
                    title="How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits",
                    authors_or_org="C. Gidney & M. Ekera (Quantum)",
                    year=2021,
                    url="https://quantum-journal.org/papers/q-2021-04-15-433/",
                ),
            ],
            tags=["qkd", "bb84", "shor-threat", "hndl"],
        ),
        Lesson(
            id="crypto-nist-pqc-networks",
            track_id="spec-crypto",
            order=2,
            title=BiText(
                es="Criptografía Post-Cuántica (Estándares NIST FIPS 203/204/205) e Internet Cuántico",
                en="Post-Quantum Cryptography (NIST FIPS 203/204/205) & Quantum Internet",
            ),
            summary=BiText(
                es="Matemática clásica resistente a computadores cuánticos basada en retículos Module-LWE (ML-KEM, ML-DSA), hashes (SLH-DSA), códigos (HQC), modo híbrido y física de repetidores cuánticos.",
                en="Quantum-resistant classical math on Module-LWE lattices (ML-KEM, ML-DSA), hashes (SLH-DSA), error codes (HQC), hybrid deployment, and quantum repeater physics.",
            ),
            difficulty="advanced",
            estimated_minutes=55,
            prerequisites=["crypto-threat-qkd"],
            learning_objectives=[
                BiText(
                    es="Analizar los estándares oficiales NIST PQC (FIPS 203 ML-KEM, FIPS 204 ML-DSA, FIPS 205 SLH-DSA y HQC), sus estructuras algebraicas y compromisos entre tamaño de clave y supuestos de dureza.",
                    en="Analyze official NIST PQC standards (FIPS 203 ML-KEM, FIPS 204 ML-DSA, FIPS 205 SLH-DSA, and HQC), their algebraic structures, and tradeoffs between wire size and hardness assumptions.",
                ),
                BiText(
                    es="Derivar la condición exacta de descifrado correcto |r^T e| < q/4 en Learning With Errors (LWE) y relacionar la dureza de retículos con el algoritmo BKZ.",
                    en="Derive the exact decryption correctness margin |r^T e| < q/4 in Learning With Errors (LWE) and relate lattice security to BKZ blocksize scaling.",
                ),
                BiText(
                    es="Calcular la degradación de fidelidad de estados de Werner bajo entanglement swapping multi-salto y distinguir las tres generaciones de repetidores en un Internet Cuántico.",
                    en="Compute Werner-state fidelity decay under multi-hop entanglement swapping and distinguish the three generations of quantum repeaters in a Quantum Internet.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Estándares NIST PQC (FIPS 203, 204, 205 y HQC): Retículos Module-LWE, Hashes y Códigos",
                        en="1. NIST PQC Standards (FIPS 203, 204, 205 & HQC): Module-LWE Lattices, Hashes & Codes",
                    ),
                    body=BiText(
                        es=(
                            "A diferencia de **QKD** (que exige canales ópticos cuánticos dedicados y queda limitado por pérdida física en fibra), la **Criptografía Post-Cuántica (PQC)** comprende algoritmos puramente **clásicos** ejecutables en CPUs, navegadores TLS 1.3, chips móviles y módulos hardware (HSM), apoyados en problemas matemáticos conjeturados intratables incluso para la clase **BQP**. En agosto de 2024 y marzo de 2025, el NIST consolidó el nuevo ecosistema de estándares:\n\n"
                            "* **FIPS 203 (ML-KEM, antes CRYSTALS-Kyber)**: mecanismo de encapsulación de claves (**KEM**) basado en **Module-LWE** sobre el anillo cociente polinomial $R_q = \\mathbb{Z}_q[X]/(X^n + 1)$ con $n = 256$ y primo pequeño $q = 3329$. Cada secreto y error proviene de una distribución binomial centrada $\\psi_\\eta$ de peso acotado, mientras las multiplicaciones polinomiales se aceleran en $O(n \\log n)$ mediante la Transformada Teórica de Números (**NTT**, análogo finito de la FFT sobre $\\mathbb{Z}_q$). Para pasar de un esquema CPA a seguridad **IND-CCA2** frente a textos cifrados manipulados, ML-KEM aplica la **transformada de Fujisaki-Okamoto**, re-cifrando determinísticamente el secreto recuperado durante el desencapsulado para verificar su integridad. Sus tres conjuntos de parámetros (**ML-KEM-512, ML-KEM-768 y ML-KEM-1024**, con rango modular $k \\in \\{2, 3, 4\\}$) cubren los niveles de seguridad NIST 1, 3 y 5 (equivalentes a AES-128, AES-192 y AES-256) manteniendo tamaños comprimidos de texto cifrado ($768\\text{ B}$, $1{,}088\\text{ B}$ y $1{,}568\\text{ B}$).\n"
                            "* **FIPS 204 (ML-DSA, antes CRYSTALS-Dilithium)** y **FN-DSA (Falcon)**: firmas digitales basadas en **Module-LWE / Module-SIS** sobre $R_q$ con módulo $q = 8{,}380{,}417$ y paradigma *Fiat-Shamir with Aborts* (muestreo por rechazo que repite el intento cuando el vector candidato revelaría información estadística sobre la clave privada). **FN-DSA** emplea retículos **NTRU** para lograr firmas más compactas ($\\sim 666\\text{ B}$ en Nivel 1) a costa de aritmética en coma flotante de alta precisión más compleja de proteger contra canales laterales.\n"
                            "* **FIPS 205 (SLH-DSA, antes SPHINCS+)**: firma digital **sin estado** basada exclusivamente en primitivas hash simétricas (firmas de un solo uso WOTS+, árboles FORS de pocos usos e hiperárbol Merkle XMSS), sin ninguna suposición algebraica de retículos ni necesidad de sincronizar contadores mutables de estado.\n"
                            "* **HQC (Hamming Quasi-Cyclic)**: elegido por NIST en marzo de 2025 como KEM de respaldo basado en **códigos correctores de errores** lineales cuasi-cíclicos (problema de decodificación de síndromes). Su misión estratégica es garantizar **diversidad criptográfica**: si un avance futuro debilitara la geometría de retículos estructurados, las organizaciones dispondrán de un estándar no reticular ya auditado."
                        ),
                        en=(
                            "Unlike **QKD** (which requires dedicated quantum photonic links constrained by fiber attenuation), **Post-Quantum Cryptography (PQC)** consists of purely **classical** algorithms deployed on standard CPUs, TLS 1.3 web browsers, mobile devices, and hardware security modules, built on problems conjectured intractable even for **BQP** quantum computers. Between August 2024 and March 2025, NIST finalized the core PQC standards suite:\n\n"
                            "* **FIPS 203 (ML-KEM, formerly CRYSTALS-Kyber)**: a key encapsulation mechanism (**KEM**) built over **Module-LWE** in the quotient polynomial ring $R_q = \\mathbb{Z}_q[X]/(X^n + 1)$ with $n = 256$ and prime modulus $q = 3329$. Secret and noise coefficients are drawn from a narrow centered binomial distribution $\\psi_\\eta$, while polynomial convolutions run in $O(n \\log n)$ via the Number Theoretic Transform (**NTT**, the finite-field counterpart of the FFT over $\\mathbb{Z}_q$). To upgrade passive CPA security to active **IND-CCA2** security against chosen-ciphertext attacks, ML-KEM employs the **Fujisaki-Okamoto transform**, deterministically re-encrypting the recovered seed during decapsulation to reject any tampered ciphertext. Parameter sets **ML-KEM-512, ML-KEM-768, and ML-KEM-1024** (module rank $k \\in \\{2, 3, 4\\}$) target NIST security levels 1, 3, and 5 (comparable to AES-128, AES-192, and AES-256) with compact ciphertexts of $768\\text{ B}$, $1{,}088\\text{ B}$, and $1{,}568\\text{ B}$.\n"
                            "* **FIPS 204 (ML-DSA, formerly CRYSTALS-Dilithium)** and **FN-DSA (Falcon)**: lattice digital signatures grounded in **Module-LWE / Module-SIS** over $R_q$ ($q = 8{,}380{,}417$) via *Fiat-Shamir with Aborts* rejection sampling so emitted signatures leak zero bias about the secret signing key. **FN-DSA** uses **NTRU** lattices to shrink signatures ($\\sim 666\\text{ B}$ at Level 1) at the expense of delicate floating-point Gaussian sampling that is harder to harden against side-channel attacks.\n"
                            "* **FIPS 205 (SLH-DSA, formerly SPHINCS+)**: a **stateless hash-based** signature built solely from symmetric hash primitives (WOTS+ one-time signatures, FORS few-time trees, and XMSS Merkle hypertrees) with zero lattice assumptions and no mutable state counters to track.\n"
                            "* **HQC (Hamming Quasi-Cyclic)**: selected by NIST in March 2025 as a **code-based KEM** backup relying on quasi-cyclic syndrome decoding. Keeping HQC alongside ML-KEM guarantees non-lattice **cryptographic diversity** should structured lattice hardness ever face unexpected cryptanalytic breakthroughs."
                        ),
                    ),
                    equations=[
                        r"R_q = \frac{\mathbb{Z}_q[X]}{(X^{256} + 1)}, \qquad q_{\text{ML-KEM}} = 3329, \quad q_{\text{ML-DSA}} = 8380417",
                        r"\mathbf{b} = \mathbf{A}\mathbf{s} + \mathbf{e} \in R_q^k, \qquad \mathbf{A} \xleftarrow{\$} R_q^{k \times k},\ \mathbf{s},\mathbf{e} \sim \psi_\eta^k",
                    ],
                    callout=BiText(
                        es="¿Por qué NIST estandarizó SLH-DSA y HQC además de ML-KEM y ML-DSA? Por resiliencia de cartera: SLH-DSA depende solo de hashes conservadores (ideal para raíces CA y firmware) y HQC ofrece un KEM basado en códigos independiente de retículos.",
                        en="Why did NIST standardize SLH-DSA and HQC alongside ML-KEM and ML-DSA? Portfolio resilience: SLH-DSA relies solely on conservative hashes (ideal for root CAs and firmware) while HQC provides a lattice-independent code-based KEM.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-lwe-noise",
                        prompt=BiText(
                            es="Comprueba antes de seguir: en criptografía de retículos (ML-KEM / LWE), si elimináramos por completo el término pequeño de error 'e' dejando simplemente b = A·s (mod q), ¿seguiría siendo seguro frente a un computador clásico?",
                            en="Quick Check: in lattice cryptography (LWE / ML-KEM), if we removed the small error term 'e' leaving pure noiseless b = A·s (mod q), would it remain secure even classically?",
                        ),
                        options=[
                            BiText(
                                es="Sí: la aritmética modular clásica sobre primos mantendría intacta la dureza LWE",
                                en="Yes: prime modular arithmetic retains identical worst-case LWE hardness",
                            ),
                            BiText(
                                es="No: sin error e, b = A·s mod q cae por eliminación gaussiana",
                                en="No: without noise e, b = A·s mod q falls to Gaussian elimination",
                            ),
                            BiText(
                                es="Únicamente un algoritmo cuántico de Grover podría invertir sistemas modulares en √q",
                                en="Only a quantum Grover attacker could invert exact modular systems in √q",
                            ),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="El pequeño ruido secreto 'e' en b = As + e mod q convierte un sistema lineal trivial en un problema duro de retículos (SVP/BDD) resistente tanto a computadores clásicos como cuánticos.",
                            en="That tiny secret error vector 'e' transforms trivial Gaussian elimination into hard worst-case lattice geometry resistant to Shor and Grover alike.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Fundamentos Matemáticos de Module-LWE y Seguridad en Retículos (SVP / BKZ)",
                        en="2. Mathematical Foundations of Module-LWE & Lattice Hardness (SVP / BKZ)",
                    ),
                    body=BiText(
                        es=(
                            "La confianza teórica en **Learning With Errors (LWE)** proviene de la reducción **peor caso a caso promedio** demostrada por **Oded Regev** (2005/2009): resolver LWE para muestras aleatorias $(A, b = As + e \\bmod q)$ es al menos tan difícil (por reducción cuántica) como aproximar los problemas geométricos de retículos **GapSVP** y **SIVP** dentro de factores polinomiales para *cualquier* retículo entero de dimensión $n$. Un retículo discreto generado por una base $B \\in \\mathbb{R}^{m \\times d}$ es el conjunto $\\mathcal{L}(B) = \\{B z : z \\in \\mathbb{Z}^d\\}$, cuya norma mínima no nula $\\lambda_1(\\mathcal{L})$ viene estimada genéricamente por la **heurística gaussiana**: $\\lambda_1(\\mathcal{L}) \\approx \\sqrt{m / (2\\pi e)}\\,(\\det \\mathcal{L})^{1/m}$.\n\n"
                            "¿Por qué el ruido pequeño $e$ impide resolver $b = A s + e \\bmod q$ mediante álgebra lineal? Sin error, $A s \\equiv b \\pmod q$ se invierte en tiempo $O(m^3)$ con eliminación gaussiana porque las combinaciones lineales arbitrarias mod $q$ amplifican ecuaciones exactas. Con error acotado $\\|e\\|_\\infty \\le B_e$, cualquier combinación lineal con coeficientes grandes mezcla y amplifica el ruido hasta hacerlo indistinguible de uniforme en $\\mathbb{Z}_q$, obligando al atacante a encontrar combinaciones enteras *cortas* o vectores cercanos en el retículo $q$-ario $\\Lambda_q^\\perp(A)$ (**Bounded Distance Decoding**, BDD). En concreto, el **ataque primal uSVP** embebe el vector de error $e$ como el vector excepcional más corto de un retículo de Kannan construido a partir de $(A, b)$, mientras el **ataque dual** busca vectores cortos $y$ en el retículo dual tales que $y^T A \\equiv 0 \\pmod q$ para distinguir $y^T b = y^T e$ de ruido uniforme.\n\n"
                            "La mejor familia de algoritmos de criptoanálisis contra retículos de alta dimensión es la reducción de bloques **BKZ** (*Block Korkine-Zolotarev*) de tamaño de bloque $\\beta$, cuyo núcleo invoca repetidamente un resolvedor exacto de **SVP** en dimensión $\\beta$. Según el modelo conservador **Core-SVP**, el costo del cribado (*sieving*) escala exponencialmente con el tamaño de bloque como $\\approx 2^{0.292\\beta}$ operaciones clásicas y $\\approx 2^{0.265\\beta}$ con aceleración cuántica de Grover sobre pares cercanos; por ejemplo, **ML-KEM-768** exige un bloque $\\beta > 620$ (superando ampliamente la barrera de $2^{180}$ operaciones clásicas y $2^{164}$ cuánticas).\n\n"
                            "Al parametrizar LWE y Module-LWE aparece una tensión fundamental de ingeniería entre **seguridad** y **tasa de fallo de descifrado (DFR)**: aumentar el ruido $\\eta$ endurece el problema del retículo frente a BKZ, pero incrementa la probabilidad de que el ruido acumulado supere el margen $\\pm q/4$ produciendo errores de bit. En **ML-KEM**, los parámetros están calibrados para mantener $\\text{DFR} < 2^{-138}$ (y $< 2^{-174}$ en ML-KEM-1024), bloqueando ataques de oráculo de descifrado (*reaction attacks*) incluso tras trillones de encapsulaciones."
                        ),
                        en=(
                            "Theoretical confidence in **Learning With Errors (LWE)** rests on **Oded Regev's worst-case-to-average-case reduction** (2005/2009): solving LWE on random instances $(A, b = As + e \\bmod q)$ is at least as hard (via a quantum reduction) as approximating the geometric lattice problems **GapSVP** and **SIVP** within polynomial factors on *every* $n$-dimensional lattice. A discrete lattice generated by basis $B \\in \\mathbb{R}^{m \\times d}$ is $\\mathcal{L}(B) = \\{B z : z \\in \\mathbb{Z}^d\\}$, whose shortest nonzero vector length $\\lambda_1(\\mathcal{L})$ is governed generically by the **Gaussian heuristic**: $\\lambda_1(\\mathcal{L}) \\approx \\sqrt{m / (2\\pi e)}\\,(\\det \\mathcal{L})^{1/m}$.\n\n"
                            "Why does tiny noise $e$ defeat linear algebra on $b = A s + e \\bmod q$? Without error, $A s \\equiv b \\pmod q$ collapses in $O(m^3)$ via Gaussian elimination because arbitrary modulo-$q$ row operations preserve exactness. Once bounded noise $\\|e\\|_\\infty \\le B_e$ is present, large-coefficient linear combinations blow up the noise modulo $q$ into uniform wrap-around values. Attackers are forced to search for *short* integer combinations or closest vectors inside the $q$-ary lattice $\\Lambda_q^\\perp(A)$ via **Bounded Distance Decoding (BDD)**. Specifically, the **primal uSVP attack** embeds the error vector $e$ as a uniquely short vector inside a Kannan embedding lattice built from $(A, b)$, whereas the **dual attack** searches for short vectors $y$ satisfying $y^T A \\equiv 0 \\pmod q$ to distinguish $y^T b = y^T e$ from uniform.\n\n"
                            "The strongest known cryptanalytic family against high-dimensional lattices is **BKZ** (*Block Korkine-Zolotarev*) block-reduction with blocksize $\\beta$, which repeatedly calls an exact **SVP** oracle on $\\beta$-dimensional sublattices. Under the conservative **Core-SVP** cost model, lattice sieving scales exponentially as $\\approx 2^{0.292\\beta}$ classically and $\\approx 2^{0.265\\beta}$ with Grover-accelerated quantum sieving over nearest-neighbor vector pairs. Parameter sets such as **ML-KEM-768** drive required blocksize past $\\beta > 620$ (exceeding $2^{180}$ classical and $2^{164}$ quantum operations), well beyond any feasible classical or quantum attacker budgets.\n\n"
                            "Tuning LWE parameters balances **security** against the **decryption failure rate (DFR)**: wider noise $\\eta$ strengthens lattice hardness against BKZ, yet raises the chance that accumulated decryption noise crosses the $\\pm q/4$ boundary. In **ML-KEM**, parameters are calibrated so $\\text{DFR} < 2^{-138}$ (and $< 2^{-174}$ for ML-KEM-1024), preventing failure-oracle reaction attacks even across trillions of encapsulated sessions."
                        ),
                    ),
                    equations=[
                        r"\lambda_1(\mathcal{L}) \approx \sqrt{\frac{m}{2\pi e}}(\det \mathcal{L})^{1/m}, \qquad T_{\text{BKZ-clásico}}(\beta) \approx 2^{0.292\beta},\quad T_{\text{BKZ-cuántico}}(\beta) \approx 2^{0.265\beta}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Descifrado Correcto en LWE y Cota de Ruido q/4",
                            en="Formal Derivation · LWE Decryption Correctness & q/4 Noise Margin",
                        ),
                        summary=BiText(
                            es="Cuatro pasos exactos que explican cómo el producto secreto r^T A s se cancela módulo q dejando solamente el ruido residual r^T e dentro de la banda segura |r^T e| < q/4.",
                            en="Four exact steps showing how the secret product r^T A s cancels modulo q, leaving only the small noise residual r^T e inside the deterministic margin |r^T e| < q/4.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="Paso 1 · Generación de clave LWE sobre Z_q",
                                    en="Step 1 · LWE key generation over Z_q",
                                ),
                                explanation=BiText(
                                    es="Se elige un secreto s en Z_q^n, una matriz pública uniforme A en Z_q^{m x n} y un vector de error acotado ||e||_inf <= B_e, publicando (A, b = As + e mod q).",
                                    en="Sample secret s in Z_q^n, uniform public matrix A in Z_q^{m x n}, and bounded error ||e||_inf <= B_e, publishing (A, b = As + e mod q).",
                                ),
                                equation=r"b \equiv A s + e \pmod q, \qquad \|e\|_\infty \le B_e",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 2 · Cifrado de un bit mediante máscara binaria r",
                                    en="Step 2 · Bit encryption via random binary mask r",
                                ),
                                explanation=BiText(
                                    es="Para cifrar m_bit en {0, 1}, el emisor muestrea r en {0, 1}^m y suma un subconjunto aleatorio de filas de (A, b), desplazando el bit 1 hasta la mitad del módulo floor(q/2).",
                                    en="To encrypt m_bit in {0, 1}, the sender samples r in {0, 1}^m to mask random rows of (A, b), encoding bit 1 at half the modulus floor(q/2).",
                                ),
                                equation=r"u \equiv r^T A \pmod q, \qquad v \equiv r^T b + m_{\text{bit}}\left\lfloor \frac{q}{2} \right\rfloor \pmod q",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 3 · Cancelación exacta del término secreto r^T A s",
                                    en="Step 3 · Exact cancellation of the secret term r^T A s",
                                ),
                                explanation=BiText(
                                    es="El receptor evalúa d = (v - u·s) mod q. Al sustituir b = As + e y u = r^T A, el término r^T A s desaparece exactamente dejando únicamente ruido pequeño más el desplazamiento del mensaje.",
                                    en="The receiver computes d = (v - u·s) mod q. Substituting b = As + e and u = r^T A cancels r^T A s exactly, isolating small noise plus the message shift.",
                                ),
                                equation=r"d \equiv r^T(As + e) + m_{\text{bit}}\left\lfloor \frac{q}{2} \right\rfloor - (r^T A)s = r^T e + m_{\text{bit}}\left\lfloor \frac{q}{2} \right\rfloor \pmod q",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="Paso 4 · Condición determinista de descifrado |r^T e| < q/4",
                                    en="Step 4 · Deterministic q/4 decoding condition",
                                ),
                                explanation=BiText(
                                    es="Sea delta = r^T e con cota |delta| <= ||r||_1 B_e. Si d se decodifica a 0 cerca de 0 y a 1 cerca de q/2, no ocurre cruce de frontera mientras |r^T e| < q/4.",
                                    en="Let delta = r^T e bounded by |delta| <= ||r||_1 B_e. Decoding values near 0 to 0 and near q/2 to 1 succeeds deterministically whenever |r^T e| < q/4.",
                                ),
                                equation=r"|r^T e| \le \|r\|_1 B_e < \frac{q}{4} \implies \text{Dec}(u, v) = m_{\text{bit}}",
                            ),
                        ],
                        takeaway=BiText(
                            es="La elegancia de LWE radica en que el ruido es lo bastante grande para frustrar el álgebra lineal del atacante sobre A, pero menor que q/4 al combinarse con s para permitir descifrado exacto.",
                            en="LWE works because the noise is large enough to defeat linear algebra on A, yet small enough relative to q/4 when paired with s for exact message recovery.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Ejemplo Resuelto: Cifrado LWE Mod-q y Swapping de Estados de Werner en Repetidores Cuánticos",
                        en="3. Worked Example: Mod-q LWE Roundtrip & Werner-State Entanglement Swapping",
                    ),
                    body=BiText(
                        es=(
                            "Reunamos ambos pilares computacionales y físicos del módulo en una verificación integrada. En la **Parte A (LWE discreto)** tomamos $q = 97$, dimensión secreta $n = 4$ y $m = 6$ ecuaciones públicas con error acotado $e_i \\in \\{-1, 0, 1\\}$ ($B_e = 1$). Como la máscara binaria $r \\in \\{0, 1\\}^6$ satisface $\\|r\\|_1 \\le 6$, el ruido residual máximo es $|r^T e| \\le 6 < \\lfloor 97/4 \\rfloor = 24$: el margen $q/4$ se respeta determinísticamente en todo cifrado. Al calcular $d = (v - u \\cdot s) \\bmod 97$, cualquier residuo con distancia circular a cero $\\min(d, q - d) \\le 24$ recupera el bit `0`, mientras cualquier residuo cercano a $\\lfloor 97/2 \\rfloor = 48$ (distancia circular $> 24$) recupera el bit `1`. Por ejemplo, si al cifrar el bit `1` el ruido suma $-2$, se observa $d = 46$ (distancia circular $46 > 24$, decodifica `1`); si al cifrar `0` el ruido vale $+3$, se observa $d = 3$ (distancia $3 \\le 24$, decodifica `0`).\n\n"
                            "En la **Parte B (Repetidor Cuántico con estados de Werner)** modelamos dos tramos adyacentes de fibra ruidosa entre Alice–Repetidor $(0, 1)$ y Repetidor–Bob $(2, 3)$ mediante estados isotrópicos de Werner:\n"
                            "$$\\rho_W(F) = F|\\Phi^+\\rangle\\langle\\Phi^+| + \\frac{1 - F}{3}\\left(I_4 - |\\Phi^+\\rangle\\langle\\Phi^+|\\right), \\qquad w = \\frac{4F - 1}{3},$$\n"
                            "donde $F = \\langle\\Phi^+|\\rho_W|\\Phi^+\\rangle$ es la fidelidad respecto al par de Bell y $w \\in [0, 1]$ es la visibilidad despolarizante. Al proyectar los qubits centrales $(1, 2)$ del repetidor sobre el estado de Bell $|\\Phi^+\\rangle\\langle\\Phi^+|$ (**entanglement swapping**) y trazar los grados de libertad intermedios, las visibilidades se multiplican como $w_{\\text{swap}} = w_1 w_2$. Despejando $F_{\\text{swap}} = (1 + 3 w_1 w_2)/4$ se obtiene la ley exacta:\n"
                            "$$F_{\\text{swap}} = F_1 F_2 + \\frac{(1 - F_1)(1 - F_2)}{3}.$$\n"
                            "Para tramos con $F_1 = 0.90$ y $F_2 = 0.85$, el intercambio genera $F_{\\text{swap}} = 0.90 \\times 0.85 + (0.10 \\times 0.15)/3 = 0.7700$. En una cadena lineal de $N$ enlaces idénticos de visibilidad $w$, la fidelidad cae exponencialmente como $F_N = (1 + 3 w^N)/4$ (por ejemplo, tras $N = 8$ saltos con $F = 0.94$, $w = 0.92$, la fidelidad desciende a $F_8 \\approx 0.635$), lo que demuestra por qué los repetidores reales combinan swapping con **purificación de entrelazamiento** (BBPSSW/DEJMPS, elevando $F$ usando dos copias ruidosas vía puertas CNOT bilaterales y post-selección) o corrección cuántica de errores."
                        ),
                        en=(
                            "Let us combine both the classical post-quantum and physical quantum-network pillars in one quantitative verification. In **Part A (discrete LWE)** we set prime modulus $q = 97$, secret dimension $n = 4$, and $m = 6$ public equations with bounded noise $e_i \\in \\{-1, 0, 1\\}$ ($B_e = 1$). Since the binary mask $r \\in \\{0, 1\\}^6$ obeys $\\|r\\|_1 \\le 6$, the worst-case residual noise satisfies $|r^T e| \\le 6 < \\lfloor 97/4 \\rfloor = 24$, guaranteeing zero decryption failures. Computing $d = (v - u \\cdot s) \\bmod 97$, circular distance $\\min(d, q - d) \\le 24$ decodes bit `0` cleanly, whereas values near $\\lfloor 97/2 \\rfloor = 48$ (circular distance $> 24$) decode bit `1`. For instance, when encrypting bit `1` with signed noise $-2$, we observe $d = 46$ (circular distance $46 > 24$, decoding `1`); when encrypting bit `0` with noise $+3$, we observe $d = 3$ (distance $3 \\le 24$, decoding `0`).\n\n"
                            "In **Part B (Werner-state quantum repeater)** we model two noisy elementary fiber links between Alice–Repeater $(0, 1)$ and Repeater–Bob $(2, 3)$ as isotropic Werner states:\n"
                            "$$\\rho_W(F) = F|\\Phi^+\\rangle\\langle\\Phi^+| + \\frac{1 - F}{3}\\left(I_4 - |\\Phi^+\\rangle\\langle\\Phi^+|\\right), \\qquad w = \\frac{4F - 1}{3},$$\n"
                            "where $F = \\langle\\Phi^+|\\rho_W|\\Phi^+\\rangle$ is Bell fidelity and $w \\in [0, 1]$ is the depolarizing visibility parameter. Projecting the middle repeater qubits $(1, 2)$ onto $|\\Phi^+\\rangle\\langle\\Phi^+|$ (**entanglement swapping**) and tracing out the middle pair multiplies visibilities cleanly: $w_{\\text{swap}} = w_1 w_2$. Solving $F_{\\text{swap}} = (1 + 3 w_1 w_2)/4$ produces the closed-form law:\n"
                            "$$F_{\\text{swap}} = F_1 F_2 + \\frac{(1 - F_1)(1 - F_2)}{3}.$$\n"
                            "With $F_1 = 0.90$ and $F_2 = 0.85$, swapping yields $F_{\\text{swap}} = 0.90 \\times 0.85 + (0.10 \\times 0.15)/3 = 0.7700$. Across an $N$-hop linear repeater chain of identical visibility $w$, end-to-end fidelity decays exponentially as $F_N = (1 + 3 w^N)/4$ (for example, over $N = 8$ hops at $F = 0.94$, $w = 0.92$, fidelity drops to $F_8 \\approx 0.635$), explaining why real repeaters pair swapping with **entanglement purification** (BBPSSW/DEJMPS protocols consuming two noisy pairs via bilateral CNOTs and post-selection) or quantum error correction."
                        ),
                    ),
                    equations=[
                        r"F_{\text{swap}} = F_1 F_2 + \frac{(1 - F_1)(1 - F_2)}{3}, \qquad F_N = \frac{1 + 3\left(\frac{4F - 1}{3}\right)^N}{4}",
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
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Cifrado LWE Mod-97 y Swapping de Werner en Matriz Densidad Qiskit",
                            en="Worked Example · Mod-97 LWE Roundtrip & Qiskit Density-Matrix Werner Swapping",
                        ),
                        problem=BiText(
                            es="Verifica numéricamente un ciclo completo de cifrado/descifrado LWE sobre q = 97 con |r^T e| < 24 y simula con Qiskit DensityMatrix el swapping de dos enlaces de Werner (F_1 = 0.90, F_2 = 0.85) confirmando F_swap = 0.770000.",
                            en="Numerically verify a complete mod-97 LWE encryption/decryption roundtrip satisfying |r^T e| < 24 and simulate two-link Werner entanglement swapping (F_1 = 0.90, F_2 = 0.85) in Qiskit DensityMatrix confirming F_swap = 0.770000.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(
                                    es="1. Generación de instancia LWE (q = 97, n = 4, m = 6)",
                                    en="1. LWE instance generation (q = 97, n = 4, m = 6)",
                                ),
                                explanation=BiText(
                                    es="Construimos secreto s en {0,1,2}^4, matriz A mod 97 y ruido e en {-1,0,1}^6, obteniendo b = (A·s + e) mod 97 y cifrando los bits 0 y 1 con desplazamiento floor(97/2) = 48.",
                                    en="Generate secret s in {0,1,2}^4, matrix A mod 97, and noise e in {-1,0,1}^6, forming b = (A·s + e) mod 97 and encrypting bits 0 and 1 with shift floor(97/2) = 48.",
                                ),
                                equation=r"q = 97,\quad \|r\|_1 B_e \le 6 < \lfloor 97/4 \rfloor = 24",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="2. Descifrado modular y verificación del margen de ruido",
                                    en="2. Modular decryption and noise-margin verification",
                                ),
                                explanation=BiText(
                                    es="Al calcular (v - u·s) mod 97 se recupera exactamente el ruido firmado dentro de (-24, 24) y se decodifican sin error los bits 0 y 1.",
                                    en="Computing (v - u·s) mod 97 recovers the signed noise strictly inside (-24, 24) and decodes plain bits 0 and 1 cleanly.",
                                ),
                                equation=r"\text{dist}_q(d, 0) = \min(d, q - d) \le 24 \iff m_{\text{bit}} = 0",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="3. Producto tensorial de Werner y proyección Bell central",
                                    en="3. Werner tensor product and middle Bell projection",
                                ),
                                explanation=BiText(
                                    es="Construimos el estado conjunto de 4 qubits rho_W(0.90) kron rho_W(0.85) y proyectamos los qubits centrales (1, 2) sobre |Φ+⟩⟨Φ+|.",
                                    en="Construct the 4-qubit joint state rho_W(0.90) kron rho_W(0.85) and project middle repeater qubits (1, 2) onto |Φ+⟩⟨Φ+|.",
                                ),
                                equation=r"\rho_{\text{post}} = \frac{(I_2 \otimes |\Phi^+\rangle\langle\Phi^+|_{1,2} \otimes I_2)\,\rho_{01,23}\,(I_2 \otimes |\Phi^+\rangle\langle\Phi^+|_{1,2} \otimes I_2)}{\text{Tr}(\cdot)}",
                            ),
                            DerivationStep(
                                label=BiText(
                                    es="4. Traza parcial en Qiskit y comparación con F_swap teórico",
                                    en="4. Qiskit partial trace and comparison with theoretical F_swap",
                                ),
                                explanation=BiText(
                                    es="Trazamos los qubits centrales [1, 2] con partial_trace y medimos la fidelidad de los extremos (0, 3) frente a |Φ+⟩, confirmando coincidencia exacta con 0.90·0.85 + 0.10·0.15/3 = 0.770000.",
                                    en="Trace out middle qubits [1, 2] via partial_trace and compute outer-qubit (0, 3) Bell fidelity, confirming exact agreement with 0.90·0.85 + 0.10·0.15/3 = 0.770000.",
                                ),
                                equation=r"F_{\text{sim}} = \langle \Phi^+ | \operatorname{Tr}_{1,2}(\rho_{\text{post}}) | \Phi^+ \rangle = 0.770000",
                            ),
                        ],
                        result=BiText(
                            es="Ambos bits LWE se recuperan con ruido |r^T e| < 24, y el estado intercambiado entre los extremos del repetidor alcanza fidelidad simulada F_sim = 0.770000 idéntica a F_theory.",
                            en="Both LWE bits decode with |r^T e| < 24, and the swapped end-to-end repeater link reaches simulated fidelity F_sim = 0.770000 matching F_theory.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n"
                            "from qiskit.quantum_info import DensityMatrix, partial_trace\n\n"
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
                            "    signed_noise = int((diff - bit * (q // 2) + q // 2) % q - q // 2)\n"
                            "    dist_zero = min(diff, q - diff)\n"
                            "    decoded = 1 if dist_zero > q // 4 else 0\n"
                            "    print(f'LWE bit={bit}: raw_diff={diff:2d}, noise={signed_noise:+d} (<{q // 4}), decoded={decoded}')\n\n"
                            "def werner_state(F):\n"
                            "    phi_plus = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / math.sqrt(2.0)\n"
                            "    proj = np.outer(phi_plus, phi_plus.conj())\n"
                            "    return F * proj + ((1.0 - F) / 3.0) * (np.eye(4) - proj)\n\n"
                            "F1, F2 = 0.90, 0.85\n"
                            "rho_total = DensityMatrix(np.kron(werner_state(F1), werner_state(F2)))\n"
                            "phi_plus_2q = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / math.sqrt(2.0)\n"
                            "P_mid = np.kron(np.eye(2), np.kron(np.outer(phi_plus_2q, phi_plus_2q.conj()), np.eye(2)))\n"
                            "post = P_mid @ rho_total.data @ P_mid\n"
                            "prob_bell = float(np.real(np.trace(post)))\n"
                            "post_norm = DensityMatrix(post / prob_bell)\n"
                            "rho_14 = partial_trace(post_norm, [1, 2])\n"
                            "F_sim = float(np.real(phi_plus_2q.conj() @ rho_14.data @ phi_plus_2q))\n"
                            "F_theory = F1 * F2 + (1.0 - F1) * (1.0 - F2) / 3.0\n"
                            "print(f'Repeater swap F_sim={F_sim:.6f} vs F_theory={F_theory:.6f} (agree={abs(F_sim - F_theory) < 1e-9})')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Agilidad Criptográfica, Modo Híbrido (X25519+ML-KEM) y Arquitectura de Repetidores Cuánticos",
                        en="4. Crypto-Agility, Hybrid TLS (X25519+ML-KEM) & Quantum Repeater Architecture",
                    ),
                    body=BiText(
                        es=(
                            "La transición hacia criptografía resistente a computadores cuánticos exige **agilidad criptográfica**: inventariar activos mediante un **CBOM** (*Cryptographic Bill of Materials*) y desacoplar protocolos de aplicación respecto de primitivas concretas para reemplazar algoritmos sin reescribir sistemas enteros. Durante la década actual de migración, el estándar de facto en TLS 1.3 (Chrome, Cloudflare, OpenSSH, AWS KMS) es el **intercambio híbrido** `X25519MLKEM768`: los secretos compartidos de `ECDH X25519` clásico y `ML-KEM-768` se concatenan en la función derivadora de claves **HKDF**, garantizando que la clave de sesión sea al menos tan segura como el componente más fuerte frente a ataques clásicos o cuánticos.\n\n"
                            "En diseño de redes y firmware hay que dimensionar los **tamaños en cable** (*wire sizes*) y la fragmentación de arranque, pues PQC maneja objetos significativamente mayores que ECC: mientras `X25519` usa claves de $32\\text{ B}$ y `ECDSA P-256` firmas de $64\\text{ B}$, **ML-KEM-768** transmite $1{,}184\\text{ B}$ de clave pública y $1{,}088\\text{ B}$ de texto cifrado (cabiendo en la ventana inicial de congestión TCP aunque requiera evitar cortes por MTU de $1{,}500\\text{ B}$ cuando se suman cadenas de certificados). En firmas, **ML-DSA-65** emite $3{,}309\\text{ B}$ y **SLH-DSA-128s** alcanza $7{,}856\\text{ B}$, idónea para certificados raíz, actualización de firmware y calendarios regulatorios como **CNSA 2.0** donde la verificación conservadora supera la latencia de red.\n\n"
                            "Para extender comunicaciones cuánticas físicas (como QKD o computación cuántica distribuida) más allá de ~100–200 km, los amplificadores ópticos clásicos (**EDFA**) fracasan porque la emisión estimulada añade ruido espontáneo incoherente y la amplificación determinista viola el **teorema de no-clonación**. La arquitectura de **repetidores cuánticos** (Briegel et al., 1998; Kimble, 2008) resuelve el problema dividiendo la distancia en tramos cortos mediante tres generaciones evolutivas:\n"
                            "1. **Primera generación (Generación anunciada + Purificación + Swapping)**: establece entrelazamiento elemental anunciado (*heralded*) entre memorias cuánticas (centros NV en diamante, iones atrapados, átomos neutros o cristales dopados con tierras raras), exige tiempos de coherencia $T_2$ superiores al tiempo de ida y vuelta clásico $L_0/c$ (mitigado con multiplexación temporal y espectral), aplica purificación y ejecuta medición de Bell intermedia (*swapping*) + 2 bits clásicos de corrección de Pauli (respetando estrictamente causalidad $\\le c$).\n"
                            "2. **Segunda generación (Corrección cuántica CSS)**: sustituye la purificación probabilística bidireccional por códigos correctores cuánticos (**CSS / Steane**) codificados localmente en cada nodo repetidor, reduciendo la latencia de ida y vuelta clásica.\n"
                            "3. **Tercera generación (Unidireccional tolerante a pérdidas)**: transmite estados fotónicos altamente entrelazados codificados contra pérdida de fotones (*tree cluster / GKP codes*) que avanzan en un solo sentido sin esperar confirmaciones clásicas entre nodos, preparando el camino hacia el **Internet Cuántico** completo."
                        ),
                        en=(
                            "Transitioning global infrastructure to quantum-safe security requires **crypto-agility**: cataloging cryptographic dependencies via a **CBOM** (*Cryptographic Bill of Materials*) and decoupling protocol layers from fixed primitives so algorithms can be rotated without architectural rewrites. During this transition decade, the production standard in TLS 1.3 (Chrome, Cloudflare, OpenSSH, cloud KMS) is **hybrid key exchange** `X25519MLKEM768`: shared secrets from classical `X25519` and post-quantum `ML-KEM-768` are concatenated inside **HKDF**, ensuring session security is at least as strong as the stronger primitive against both classical cryptanalysis and future CRQCs.\n\n"
                            "Network engineers must also budget **wire-size tradeoffs** and handshake fragmentation, since PQC keys and signatures are substantially larger than ECC: whereas `X25519` uses $32\\text{ B}$ keys and `ECDSA P-256` uses $64\\text{ B}$ signatures, **ML-KEM-768** sends $1{,}184\\text{ B}$ public keys and $1{,}088\\text{ B}$ ciphertexts (fitting within typical TCP initial congestion windows while demanding care around $1{,}500\\text{ B}$ MTU boundaries when combined with certificate chains). For signatures, **ML-DSA-65** emits $3{,}309\\text{ B}$ and **SLH-DSA-128s** reaches $7{,}856\\text{ B}$, making SLH-DSA ideal for long-lived root CAs, firmware signing, and **CNSA 2.0** compliance milestones where conservative hash security outweighs bandwidth.\n\n"
                            "To scale physical quantum channels (QKD and distributed quantum computing) past ~100–200 km, classical optical telecom amplifiers (**EDFA**) fail completely because stimulated emission injects incoherent noise and deterministic cloning violates **no-cloning**. **Quantum repeaters** (Briegel et al., 1998; Kimble, 2008) segment long fiber spans into short links across three architectural generations:\n"
                            "1. **Generation 1 (Heralded entanglement + Purification + Swapping)**: generates heralded short-range Bell pairs across quantum memories (diamond NV centers, trapped ions, neutral atoms, or rare-earth doped crystals) whose coherence time $T_2$ must outlast classical link round-trip latency $L_0/c$ (improved via temporal and spectral multiplexing), boosts fidelity via purification, and links segments via Bell-state **entanglement swapping** plus 2 classical Pauli feed-forward bits (strictly preserving causality $\\le c$).\n"
                            "2. **Generation 2 (Two-way CSS error correction)**: replaces probabilistic purification rounds with deterministic quantum error-correcting codes (**CSS / Steane**) processed at repeater stations, suppressing classical round-trip latency.\n"
                            "3. **Generation 3 (One-way loss-tolerant QEC)**: encodes quantum information into loss-resilient multi-photon tree-cluster or GKP bosonic states sent forward in a single pass without waiting for backward classical acknowledgements, achieving communication rates governed primarily by local gate times and laying the physical foundation for a full **Quantum Internet**."
                        ),
                    ),
                    equations=[
                        r"K_{\text{sesión}} = \operatorname{HKDF}\big(K_{\text{X25519}} \,\|\, K_{\text{ML-KEM-768}},\, \text{transcript}_{\text{TLS}}\big)",
                    ],
                    callout=BiText(
                        es="Arquitectura real de seguridad cuántica: PQC protege hoy todo el tráfico web, nube y autenticación clásica; QKD y los repetidores cuánticos añaden seguridad física punto a punto y distribución de entrelazamiento donde exista infraestructura óptica dedicada.",
                        en="Real-world quantum security architecture: PQC protects web, cloud, and classical authentication today; QKD and quantum repeaters add physical point-to-point key expansion and entanglement distribution over dedicated optical infrastructure.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-pqc-hybrid-tls",
                        prompt=BiText(
                            es="¿Por qué los navegadores modernos y servidores TLS 1.3 despliegan modos híbridos como `X25519 + ML-KEM-768` durante esta década de transición?",
                            en="Why do modern browsers and TLS 1.3 servers use hybrid key exchange (`X25519 + ML-KEM-768`) during this transition decade?",
                        ),
                        options=[
                            BiText(
                                es="Para ejecutar protocolos QKD cuánticos sobre redes inalámbricas Wi-Fi comerciales",
                                en="To transmit entangled photonic QKD frames over commercial Wi-Fi routers",
                            ),
                            BiText(
                                es="Para reducir la longitud total de clave pública handshake a 8 bytes fijos",
                                en="To compress TLS handshake public keys down to 8 fixed bytes",
                            ),
                            BiText(
                                es="Para unir dureza cuántica (ML-KEM) y defensa clásica (X25519)",
                                en="To pair quantum hardness (ML-KEM) with classical defense (X25519)",
                            ),
                        ],
                        correct_index=2,
                        misconception_tag="pqc-vs-qkd",
                        explanation=BiText(
                            es="En el intercambio híbrido, la clave de sesión final mezcla ambos secretos compartidos: el atacante tendría que romper AMBOS algoritmos.",
                            en="Hybrid KEM combines both shared secrets in key derivation, forcing attackers to defeat both classical and lattice hardness simultaneously.",
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="circuit",
                preset_id="teleportation",
                title=BiText(
                    es="Base de Repetidores: Simular Entanglement Swapping / Teletransportación",
                    en="Repeater Core: Simulate Entanglement Swapping / Teleportation",
                ),
                instructions=BiText(
                    es="Recuerda que el corazón de un repetidor cuántico (entanglement swapping) usa exactamente la misma medición de Bell + corrección Pauli que la teletransportación en Circuit Studio.",
                    en="Entanglement swapping in quantum repeaters uses the exact same Bell measurement + Pauli feed-forward pattern as Teleportation in Circuit Studio.",
                ),
                missions=[
                    LabMission(
                        id="mission-repeater-swap",
                        title=BiText(
                            es="Misión POE: Verifica la transferencia sin amplificador clásico",
                            en="POE Mission: Verify Quantum Transfer Without Classical Cloning",
                        ),
                        poe_predict_prompt=BiText(
                            es="En un repetidor cuántico basado en entanglement swapping, tras medir en la base de Bell el nodo intermedio, ¿qué ocurre con el par remoto si no esperamos los bits clásicos de corrección?",
                            en="Inside an entanglement-swapping repeater node, once the intermediate Bell measurement completes, what holds true on the remote receiver before classical bits arrive?",
                        ),
                        poe_predict_options=[
                            BiText(es="El qubit remoto copia instantáneamente la señal sin ningún bit clásico", en="The remote qubit decodes the full secret faster than light cleanly"),
                            BiText(es="El estado queda mezclado I/2 hasta recibir 2 bits de corrección Pauli", en="Remote marginals stay locally I/2 until receiving 2 Pauli correction bits"),
                            BiText(es="El par remoto recupera la clave AES automáticamente vía retículos LWE", en="The remote link upgrades automatically via classical LWE lattices"),
                            BiText(es="Los dos tramos pierden todo entrelazamiento al usar memorias NV", en="Both sub-links lose all correlation inside atomic quantum memories"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Simula `teleportation` en Circuit Studio y confirma en q2 la recuperación fiel (0, +1, 0) solo al incluir las correcciones Pauli.",
                            en="Simulate `teleportation` in Circuit Studio and confirm target fidelity at q2 (0, +1, 0) relying on the feed-forward Pauli frame.",
                        ),
                        verify_kind="circuit_entangled",
                        verify_params={"bloch_qubit": 2, "target": [0.0, 1.0, 0.0], "tolerance": 0.25},
                        explain_prompt=BiText(
                            es="Distingue claramente: para proteger HTTPS/TLS empresarial hoy despliegas PQC (ML-KEM/ML-DSA por actualización de software); QKD + repetidores complementan enlaces físicos críticos a futuro.",
                            en="Highlight the architectural contrast: enterprise TLS/HTTPS migrates immediately via software PQC updates (ML-KEM/ML-DSA), whereas QKD repeaters address specialized optical links.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-nist-mlkem",
                    prompt=BiText(
                        es="¿Cuál estándar NIST (FIPS 203) reemplaza a ECDH/RSA para intercambio/encapsulación de claves en TLS y comunicaciones modernas?",
                        en="Which NIST standard (FIPS 203) replaces ECDH/RSA for key encapsulation in modern TLS and protocols?",
                    ),
                    options=[
                        BiText(es="BB84 cuántico ejecutado directamente en fibra oscura dedicada con láser", en="Physical BB84 key exchange deployed over dedicated optical laser fiber"),
                        BiText(es="Surface Code rotado implementado sobre procesadores planares 2D físicos", en="Rotated Surface Code stabilizers protecting 2D physical logical qubits"),
                        BiText(es="Función hash heredada SHA-1 ampliada a múltiples rondas HMAC clásicas", en="Legacy SHA-1 hashing strengthened through extended classical HMAC rounds"),
                        BiText(es="ML-KEM (basado en retículos algebraicos / Module-LWE)", en="ML-KEM (structured algebraic lattices / Module-LWE)"),
                    ],
                    correct_index=3,
                    misconception_tag="pqc-vs-qkd",
                    explanation=BiText(
                        es="NIST publicó FIPS 203 (ML-KEM, derivado de CRYSTALS-Kyber) como estándar principal de encapsulación post-cuántica, junto a FIPS 204 (ML-DSA) y FIPS 205 (SLH-DSA) para firmas.",
                        en="NIST standardized FIPS 203 (ML-KEM, formerly Kyber) for post-quantum key encapsulation alongside FIPS 204 (ML-DSA) and FIPS 205 (SLH-DSA).",
                    ),
                ),
                QuizQuestion(
                    id="q2-repeater-nocloning",
                    prompt=BiText(
                        es="¿Por qué los repetidores de telecomunicaciones ópticos convencionales no sirven para extender canales cuánticos a 1000 km?",
                        en="Why can conventional optical telecom amplifiers not extend quantum channels across 1000 km?",
                    ),
                    options=[
                        BiText(es="Porque la fibra óptica de sílice destruye todo estado cuántico tras un metro", en="Because silica glass optical fibers destroy photon states after 1 meter"),
                        BiText(es="Porque amplificar o medir-reenviar viola No-Clonación y destruye coherencia", en="Because cloning or measuring-resending breaks No-Cloning and coherence"),
                        BiText(es="Porque los repetidores cuánticos modernos operan sin memoria óptica ni atómica", en="Because quantum repeater nodes operate without optical or atomic memories"),
                        BiText(es="Porque la velocidad de la luz cambia dentro de enlaces polarizados en fibra", en="Because the speed of light drifts inside polarization-encoded fibers"),
                    ],
                    correct_index=1,
                    misconception_tag="entanglement-ftl",
                    explanation=BiText(
                        es="Un amplificador óptico introduce ruido de emisión espontánea o colapsa la superposición; se requiere entanglement swapping con memorias cuánticas.",
                        en="Optical amplifiers add spontaneous noise and destroy quantum coherence; entanglement swapping via quantum memories is required.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): En un repetidor cuántico de Primera Generación, ¿por qué el entanglement swapping no permite enviar mensajes más rápido que la luz entre Alice y Bob?",
                        en="Tier 2 (Reasoning): Inside a Generation-1 quantum repeater, why does entanglement swapping not enable faster-than-light communication between Alice and Bob?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque los detectores superconductores de fotón único retrasan obligatoriamente la señal óptica durante varios milisegundos por enfriamiento criogénico en cada nodo intermedio",
                            en="Because superconducting single-photon detectors forcibly delay optical signals by several milliseconds due to cryogenic reset deadtime at each node",
                        ),
                        BiText(
                            es="Porque la fibra óptica estándar reduce la velocidad de grupo de los pares de Bell entrelazados a menos del uno por ciento de c",
                            en="Because standard silica optical fiber slows the group velocity of entangled Bell pairs below one percent of c",
                        ),
                        BiText(
                            es="El resultado de Bell en el nodo intermedio es aleatorio y la matriz reducida en Bob vale I/2 hasta recibir por canal clásico (<= c) los 2 bits de corrección Pauli",
                            en="The middle Bell outcome is random and Bob's local marginal stays I/2 until the 2 classical Pauli feed-forward bits arrive at <= c",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="Antes de recibir los 2 bits clásicos del resultado de Bell en el repetidor, el par final es una mezcla uniforme de los 4 estados de Bell (reduciendo cada extremo a I/2), preservando estrictamente la causalidad relativista.",
                        en="Prior to receiving the 2 classical Bell-measurement bits from the repeater, the outer pair is an equal mixture of all 4 Bell states (marginal I/2), strictly preserving relativistic causality.",
                    ),
                ),
                QuizQuestion(
                    id="q3-pqc-vs-qkd",
                    prompt=BiText(
                        es="Tu empresa necesita proteger hoy tráfico HTTPS/TLS entre clientes web móviles y servidores cloud frente al riesgo futuro de Shor. ¿Qué tecnología despliegas sin cambiar la infraestructura física de fibra?",
                        en="Your company must protect web/mobile HTTPS/TLS traffic today against Shor's algorithm without deploying new physical optical hardware. What do you deploy?",
                    ),
                    options=[
                        BiText(es="PQC (ML-KEM + ML-DSA): algoritmos clásicos en software", en="PQC (ML-KEM + ML-DSA): classical math deployed in software"),
                        BiText(es="QKD satelital en cada teléfono móvil para medir fotones individuales", en="Direct satellite QKD receivers built into mobile phones for photons"),
                        BiText(es="Repetidores de entanglement swapping compilados dentro del kernel TLS", en="Entanglement-swapping quantum repeaters compiled inside TLS kernels"),
                        BiText(es="Duplicar claves RSA de 2048 a 4096 bits para vencer exponencialmente a Shor", en="Doubling RSA modulus size from 2048 to 4096 to block Shor exponentially"),
                    ],
                    correct_index=0,
                    misconception_tag="pqc-vs-qkd",
                    explanation=BiText(
                        es="PQC (FIPS 203/204/205) es criptografía clásica que corre en navegadores y servidores actuales; RSA-4096 sigue siendo polinomial para Shor, mientras QKD requiere enlaces cuánticos físicos dedicados.",
                        en="PQC runs purely classically on existing servers and browsers; RSA-4096 stays polynomial for Shor, while QKD needs physical quantum links.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 (Justificación): ¿Por qué muchos principiantes confunden QKD con PQC, y cuál es su diferencia fundamental de arquitectura y seguridad?",
                        en="Tier 2 (Reasoning): Why do people confuse QKD with PQC, and what fundamentally separates their deployment model and security assumptions?",
                    ),
                    tier2_options=[
                        BiText(
                            es="PQC exige un chip cuántico de 1000 qubits en cada servidor HTTPS para calcular firmas ML-DSA, mientras QKD funciona como una actualización pura de OpenSSL en CPUs sin canales ópticos dedicados",
                            en="PQC requires a 1000-qubit quantum processor on every web server to run ML-DSA, whereas QKD runs as a pure OpenSSL CPU update without optical links",
                        ),
                        BiText(
                            es="Ambos requieren fotones entrelazados entre navegador y servidor, pero PQC usa fibra multimodo estándar y QKD requiere satélites criogénicos a 15 mK",
                            en="Both transmit entangled photons end-to-end, differing only in that PQC uses multimode fiber while QKD requires 15 mK satellites",
                        ),
                        BiText(
                            es="PQC ofrece secreto perfecto incondicional contra cualquier cómputo futuro infinito, mientras QKD cae fácilmente frente a computadores clásicos",
                            en="PQC guarantees information-theoretic security even against infinite computational power, whereas QKD falls to classical GPUs",
                        ),
                        BiText(
                            es="QKD usa canales cuánticos físicos (con límite de pérdida y autenticación aparte), mientras PQC es software clásico basado en dureza matemática (retículos/hashes)",
                            en="QKD uses physical quantum channels (loss-bounded, needing separate authentication), whereas PQC is classical software based on mathematical hardness",
                        ),
                    ],
                    tier2_correct_index=3,
                    tier2_explanation=BiText(
                        es="PQC (software matemático clásico resistente a BQP) reemplaza directamente RSA/ECC en redes existentes; QKD intercambia estados cuánticos físicos y además sigue requiriendo firmas (p. ej. ML-DSA) para autenticar el canal clásico contra hombre-en-el-medio.",
                        en="PQC swaps right into software stacks to replace RSA/ECC; QKD handles physical link key generation and still needs classical authentication (e.g., ML-DSA) against man-in-the-middle attacks.",
                    ),
                ),
                QuizQuestion(
                    id="q3-entanglement-swap",
                    prompt=BiText(
                        es="En un repetidor cuántico con tres nodos Alice (A), Estación Intermedia (R) y Bob (B): A–R comparten un par de Bell y R–B otro par de Bell que nunca viajaron de extremo a extremo. ¿Qué operación realiza R para entrelazar directamente A y B a larga distancia?",
                        en="In a quantum repeater spanning Alice (A), Middle Station (R), and Bob (B) with two short-range Bell pairs A–R and R–B, how does R entangle A directly with B?",
                    ),
                    options=[
                        BiText(es="Amplificar ópticamente el fotón en un repetidor EDFA clásico", en="Optically cloning photons inside an active classical EDFA amplifier"),
                        BiText(es="Aplicar una compuerta Toffoli continua omitiendo mediciones", en="Running a unitary Toffoli step while omitting intermediate readout"),
                        BiText(es="Medir A en base Z y reenviar por radio clásico el bit resultante", en="Measuring A in Z basis and broadcasting the outcome over classical radio"),
                        BiText(es="Medición conjunta de Bell en R + 2 bits clásicos (entanglement swapping)", en="Joint Bell-basis measurement at R + 2 classical bits (entanglement swapping)"),
                    ],
                    correct_index=3,
                    misconception_tag="entanglement-ftl",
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
                        BiText(es="Funciona enteramente en comunicaciones cifradas sin publicar claves de verificación", en="Operates transparently across networks without publishing any verification key"),
                        BiText(es="Produce firmas digitales físicamente más cortas que el estándar clásico ECDSA", en="Generates digital signatures physically smaller than legacy ECDSA curves"),
                        BiText(es="Depende solo de hashes sin retículos, dando respaldo conservador", en="Relies strictly on hashes (zero lattice assumptions) as conservative backup"),
                        BiText(es="Ejecuta corrección de errores cuánticos sobre memorias ópticas en red", en="Executes quantum error correction across networked optical memories"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Las firmas basadas en hashes son la tecnología post-cuántica matemáticamente más conservadora y estudiada desde Merkle/Lamport (años 70), ideal para firmware/CA raíz.",
                        en="Hash-based signatures trace back to 1970s Merkle trees and need zero structured algebraic hardness, making them ideal for long-lived root CAs and firmware.",
                    ),
                ),
                QuizQuestion(
                    id="q5-hqc-code",
                    prompt=BiText(
                        es="¿Sobre qué familia matemática descansa el estándar complementario de encapsulación de claves HQC (elegido por NIST para diversidad fuera de retículos junto a ML-KEM)?",
                        en="Which mathematical hardness family underpins NIST's backup KEM standard HQC (selected for non-lattice diversity alongside ML-KEM)?",
                    ),
                    options=[
                        BiText(es="Decodificación de códigos lineales cuasi-cíclicos correctores de errores", en="Decoding quasi-cyclic error-correcting linear codes (Code-Based)"),
                        BiText(es="Factorización clásica de enteros primos grandes tipo RSA clásico", en="Factorization of large integer composite primes (classical RSA-style)"),
                        BiText(es="Logaritmo discreto sobre curvas elípticas estándar de Montgomery", en="Discrete logarithm computations across standard elliptic curves"),
                        BiText(es="Distribución estadística de fotones coherentes en fibras ópticas", en="Statistical photon distribution across attenuated optical fibers"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="HQC (Hamming Quasi-Cyclic) no depende de Module-LWE; si alguna vez apareciera un ataque contra retículos estructurados, HQC ofrece diversidad inmediata.",
                        en="Code-based HQC guarantees diversity: if structured lattice assumptions were ever weakened, HQC provides an independent fallback.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-crypto-lwe-noise-bound",
                    prompt=BiText(
                        es="En un esquema LWE sobre módulo entero $q$ que codifica $m_{{\\text{{bit}}}} \\in \\{{0, 1\\}}$ como $0$ o $\\lfloor q/2 \\rfloor$, el ruido de descifrado es $r^T e$ con vector binario $r$ de peso de Hamming $k = {k}$ y errores acotados $|e_i| \\le B = {b}$. ¿Cuál es el módulo mínimo $q_{{\\min}} = 4(k B + 1)$ que garantiza $|r^T e| < q/4$?",
                        en="In an integer-modulus LWE bit encryption scheme encoding $m_{{\\text{{bit}}}} \\in \\{{0, 1\\}}$ as $0$ or $\\lfloor q/2 \\rfloor$, decryption noise is $r^T e$ for a binary vector $r$ of Hamming weight $k = {k}$ and bounded errors $|e_i| \\le B = {b}$. What is the minimum modulus $q_{{\\min}} = 4(k B + 1)$ guaranteeing $|r^T e| < q/4$?",
                    ),
                    unit="",
                    numeric_answer=36.0,
                    tolerance=0.5,
                    formula_hint=BiText(
                        es="$q_{{\\min}} = 4(k \\cdot B + 1)$",
                        en="$q_{{\\min}} = 4(k \\cdot B + 1)$",
                    ),
                    explanation=BiText(
                        es="El error acumulado máximo es $k B = {k} \\cdot {b}$; exigir $k B < q/4$ implica $q \\ge 4(k B + 1)$.",
                        en="The worst-case accumulated noise is $k B = {k} \\cdot {b}$; requiring $k B < q/4$ yields $q \\ge 4(k B + 1)$.",
                    ),
                    variants=[
                        NumericVariant(params={"k": 4, "b": 2}, numeric_answer=36.0),
                        NumericVariant(params={"k": 6, "b": 3}, numeric_answer=76.0),
                        NumericVariant(params={"k": 8, "b": 2}, numeric_answer=68.0),
                    ],
                ),
                NumericQuestion(
                    id="num-crypto-werner-swap",
                    prompt=BiText(
                        es="Dos tramos de un repetidor cuántico comparten estados de Werner ruidosos con fidelidades $F_1 = {f1}$ y $F_2 = {f2}$. Tras realizar entanglement swapping sin purificación previa, calcula la fidelidad resultante $F_{{\\text{{swap}}}} = F_1 F_2 + \\frac{{(1 - F_1)(1 - F_2)}}{{3}}$.",
                        en="Two quantum repeater segments share noisy Werner states with fidelities $F_1 = {f1}$ and $F_2 = {f2}$. After entanglement swapping without prior purification, compute the resulting end-to-end Bell fidelity $F_{{\\text{{swap}}}} = F_1 F_2 + \\frac{{(1 - F_1)(1 - F_2)}}{{3}}$.",
                    ),
                    unit="",
                    numeric_answer=0.813333,
                    tolerance=0.002,
                    formula_hint=BiText(
                        es="$F_{{\\text{{swap}}}} = F_1 F_2 + (1 - F_1)(1 - F_2)/3$",
                        en="$F_{{\\text{{swap}}}} = F_1 F_2 + (1 - F_1)(1 - F_2)/3$",
                    ),
                    explanation=BiText(
                        es="Para $F_1 = {f1}$ y $F_2 = {f2}$, los parámetros de Werner $w_i = (4F_i - 1)/3$ se multiplican bajo swapping, dando $F_{{\\text{{swap}}}} = (1 + 3 w_1 w_2)/4$.",
                        en="For $F_1 = {f1}$ and $F_2 = {f2}$, Werner visibilities $w_i = (4F_i - 1)/3$ multiply under swapping, giving $F_{{\\text{{swap}}}} = (1 + 3 w_1 w_2)/4$.",
                    ),
                    misconception_tag="bloch-multi-qubit",
                    variants=[
                        NumericVariant(params={"f1": 0.90, "f2": 0.90}, numeric_answer=0.813333),
                        NumericVariant(params={"f1": 0.95, "f2": 0.85}, numeric_answer=0.810000),
                        NumericVariant(params={"f1": 0.88, "f2": 0.82}, numeric_answer=0.728800),
                    ],
                ),
                NumericQuestion(
                    id="num-crypto-multihop-werner",
                    prompt=BiText(
                        es="Una cadena lineal de repetidores cuánticos tiene $N = {n_hops}$ enlaces idénticos de estado de Werner, cada uno con fidelidad $F = {f}$ y visibilidad $w = \\frac{{4F - 1}}{{3}}$. Sin purificación, la fidelidad extremo a extremo tras $N - 1$ swappings es $F_N = \\frac{{1 + 3 w^N}}{{4}}$. Calcula $F_N$.",
                        en="A linear quantum repeater chain has $N = {n_hops}$ identical Werner-state links, each with fidelity $F = {f}$ and visibility $w = \\frac{{4F - 1}}{{3}}$. Without purification, the end-to-end fidelity after $N - 1$ swappings is $F_N = \\frac{{1 + 3 w^N}}{{4}}$. Compute $F_N$.",
                    ),
                    unit="",
                    numeric_answer=0.834016,
                    tolerance=0.002,
                    formula_hint=BiText(
                        es="$F_N = (1 + 3 ((4F - 1)/3)^N) / 4$",
                        en="$F_N = (1 + 3 ((4F - 1)/3)^N) / 4$",
                    ),
                    explanation=BiText(
                        es="Cada enlace tiene visibilidad $w = (4 \\cdot {f} - 1)/3$; tras $N = {n_hops}$ tramos la visibilidad compuesta decae exponencialmente como $w^N$.",
                        en="Each segment has visibility $w = (4 \\cdot {f} - 1)/3$; across $N = {n_hops}$ hops the composite visibility decays exponentially as $w^N$.",
                    ),
                    misconception_tag="entanglement-ftl",
                    variants=[
                        NumericVariant(params={"n_hops": 3, "f": 0.94}, numeric_answer=0.834016),
                        NumericVariant(params={"n_hops": 4, "f": 0.91}, numeric_answer=0.699772),
                        NumericVariant(params={"n_hops": 2, "f": 0.85}, numeric_answer=0.730000),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="NIST Post-Quantum Cryptography Standards (FIPS 203, 204, 205)",
                    authors_or_org="NIST",
                    year=2024,
                    url="https://csrc.nist.gov/projects/post-quantum-cryptography",
                ),
                Reference(
                    title="On Lattices, Learning with Errors, Random Linear Codes, and Cryptography",
                    authors_or_org="O. Regev (Journal of the ACM)",
                    year=2009,
                    url="https://dl.acm.org/doi/10.1145/1568318.1568324",
                ),
                Reference(
                    title="Quantum Repeaters: The Role of Imperfect Local Operations in Quantum Communication",
                    authors_or_org="H.-J. Briegel, W. Dur, J. I. Cirac & P. Zoller (PRL)",
                    year=1998,
                    url="https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.81.5932",
                ),
                Reference(
                    title="The Quantum Internet",
                    authors_or_org="H. J. Kimble (Nature)",
                    year=2008,
                    url="https://www.nature.com/articles/nature07127",
                ),
            ],
            tags=["pqc", "qkd", "nist", "ml-kem", "ml-dsa", "quantum-internet"],
        ),
    ],
)
