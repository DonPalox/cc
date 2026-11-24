"""Specialization 6: Quantum Cryptography, Post-Quantum Cryptography (PQC) & Quantum Networks."""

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
                es="Por qué Shor rompe RSA/ECDSA mientras AES-256 solo necesita duplicar clave frente a Grover, y cómo BB84 detecta espías usando no-clonación.",
                en="Why Shor breaks RSA/ECDSA while Grover only halves symmetric bit security, and how BB84 detects eavesdroppers via no-cloning.",
            ),
            difficulty="intermediate",
            estimated_minutes=45,
            prerequisites=["qm-entanglement-teleport"],
            learning_objectives=[
                BiText(
                    es="Cuantificar el impacto de Shor (criptografía asimétrica) vs. Grover (criptografía simétrica/hash).",
                    en="Quantify Shor's impact on public-key crypto vs. Grover's quadratic impact on symmetric/hash primitives.",
                ),
                BiText(
                    es="Simular el intercambio BB84 con y sin interceptor (Eve) midiendo la tasa de error QBER.",
                    en="Simulate BB84 key exchange with and without an eavesdropper (Eve) measuring QBER.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Shor vs. Grover y Seguridad por Leyes Físicas (BB84)",
                        en="1. Shor vs. Grover & Physical Security (BB84)",
                    ),
                    body=BiText(
                        es="La criptografía asimétrica actual (**RSA, Diffie-Hellman, ECC/ECDSA**) descansa en la dificultad de factorizar o hallar logaritmos discretos: un computador cuántico tolerante a fallos con algoritmo de Shor los rompe en tiempo polinomial. Incluso antes de que exista tal máquina, el riesgo **'Harvest Now, Decrypt Later' (HNDL)** exige migrar hoy datos con confidencialidad de 10–30 años. En cambio, **AES-256** o **SHA-3** solo sufren la aceleración cuadrática de Grover ($2^{256} \\to 2^{128}$), manteniéndose seguros.\n\nPor otro lado, **BB84** (Bennett y Brassard, 1984) envía qubits individuales en bases conjugadas aleatoria $\\{Z, X\\}$. Si una espía (Eve) intercepta y mide en la base equivocada (50% de probabilidad), altera irreversiblemente el estado enviando un error del **25% en QBER** sobre los bits tamizados, revelando su presencia.",
                        en="Current public-key cryptography (**RSA, DH, ECC/ECDSA**) relies on factoring and discrete log hardness, both broken polynomially by Shor's algorithm—driving urgency today against **'Harvest Now, Decrypt Later' (HNDL)** interception. Symmetric primitives (**AES-256, SHA-3**) face only Grover's quadratic speedup ($2^{256} \\to 2^{128}$) and stay strong.\n\nIn **BB84** (Bennett & Brassard, 1984), Alice encodes key bits in random conjugate $\\{Z, X\\}$ bases. An eavesdropper (Eve) guessing the wrong basis on half the photons corrupts sifted key bits at **25% QBER**, exposing intrusion via no-cloning.",
                    ),
                    equations=[
                        r"\text{RSA/ECC: Rota por Shor } O((\log N)^3), \quad \text{AES-256: } 2^{256} \xrightarrow{\text{Grover}} 2^{128} \text{ (Seguro)}",
                    ],
                ),
                LessonSection(
                    title=BiText(
                        es="2. E91 (Entrelazamiento), Amplificación de Privacidad y Riesgo HNDL",
                        en="2. E91 Entanglement QKD, Privacy Amplification & HNDL Risk",
                    ),
                    body=BiText(
                        es="El protocolo **E91** (Ekert) sustituye el envío de estados preparados por pares entrelazados de Bell compartidos, verificando la seguridad mediante la violación de la desigualdad CHSH ($S > 2$). En cualquier sistema QKD real tras la reconciliación de errores viene la **amplificación de privacidad** (hashing universal) para reducir a casi cero la información residual que Eve pudiera haber obtenido.",
                        en="**E91** (Ekert) replaces single-photon preparation with shared entangled Bell pairs, certifying link integrity dynamically via CHSH Bell-inequality violation ($S > 2$). Every practical QKD pipeline follows error reconciliation with **privacy amplification** (2-universal hashing) to compress any residual eavesdropper knowledge down to negligible probability.",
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
                    en="Transmit individual photons from Alice to Bob across Z (+) and X (×) bases. Toggle Eve ON/OFF to verify how eavesdropping injects ~25% QBER (well above the 11% Shor–Preskill bound).",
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
                            es="Apaga luego a Eve y re-simula: QBER vuelve a ~0% en canal ideal. Recuerda el límite teórico de Shor–Preskill: por encima del 11% QBER se aborta la clave.",
                            en="Next switch Eve OFF and re-run: QBER collapses back to ~0%. Under Shor–Preskill bounds, real QKD aborts whenever sifted QBER reaches ~11%.",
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
                        BiText(es="AES-128, pues la complejidad cuadrática deja 128 bits intactos", en="AES-128, since quadratic search leaves 128 security bits untouched"),
                        BiText(es="AES-64, duplicando rondas clásicas para bloquear QFT inversa", en="AES-64, simply doubling classical round count to defeat inverse QFT"),
                        BiText(es="AES-256, pues Grover reduce √(2²⁵⁶) a ~128 bits de seguridad", en="AES-256, because Grover leaves √(2²⁵⁶) ≈ 128 bits of security"),
                        BiText(es="Ningún AES sirve, pues Shor factoriza todas las claves simétricas", en="No AES works, because Shor factors all symmetric block ciphers"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Grover reduce la seguridad efectiva aproximadamente a la mitad del exponente: AES-256 conserva ~128 bits de seguridad cuántica.",
                        en="Grover halves effective brute-force bit strength, leaving AES-256 with ~128-bit quantum security.",
                    ),
                ),
                QuizQuestion(
                    id="q2-bb84-qber",
                    prompt=BiText(
                        es="En BB84 ideal, si Eve intercepta y reenvía cada fotón midiendo al azar en base Z o X, ¿qué tasa de error (QBER) observarán Alice y Bob al comparar las bases coincidentes?",
                        en="In ideal BB84, if Eve intercepts-and-resends every photon guessing Z or X randomly, what QBER will Alice and Bob detect on sifted bits?",
                    ),
                    options=[
                        BiText(es="25% (Eve erra la base 50% y Bob lee opuesto 50% de esas veces)", en="25% (Eve guesses wrong basis 50% × Bob flips outcome 50%)"),
                        BiText(es="0% (si Eve reenvía el mismo fotón colapsado no se nota nada)", en="0% (retransmitting the collapsed state leaves zero error)"),
                        BiText(es="75% (la superposición X e Z invierte tres de cada cuatro bits)", en="75% (conjugate X and Z interference flips three quarters)"),
                        BiText(es="100% (todos los bits tamizados llegan invertidos por no-clonación)", en="100% (no-cloning flips every single sifted bit deterministically)"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Eve acierta la base el 50% de veces (0% error) y falla el otro 50%, donde Bob luego obtiene el bit opuesto el 50% de veces: 0.5 × 0.5 = 25% QBER.",
                        en="Eve guesses the wrong basis 50% of the time, introducing a 50% flip upon Bob's matching-basis readout: 0.5 × 0.5 = 25% QBER.",
                    ),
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
                es="Matemática clásica resistente a computadores cuánticos basada en retículos (ML-KEM, ML-DSA), hashes (SLH-DSA), códigos (HQC), PQC vs. QKD y repetidores cuánticos.",
                en="Quantum-resistant classical math on structured lattices (ML-KEM, ML-DSA), hashes (SLH-DSA), error codes (HQC), PQC vs. QKD, and quantum repeaters.",
            ),
            difficulty="advanced",
            estimated_minutes=50,
            prerequisites=["crypto-threat-qkd"],
            learning_objectives=[
                BiText(
                    es="Distinguir claramente entre Criptografía Cuántica (QKD, fibra/satélite físico) y Criptografía Post-Cuántica (PQC, software clásico desplegable hoy).",
                    en="Clearly distinguish Quantum Cryptography (QKD, physical channels) from Post-Quantum Cryptography (PQC, classical math deployable today).",
                ),
                BiText(
                    es="Identificar los estándares oficiales NIST (FIPS 203 ML-KEM, FIPS 204 ML-DSA, FIPS 205 SLH-DSA, HQC) y cómo funcionan los repetidores cuánticos.",
                    en="Identify official NIST PQC standards (FIPS 203 ML-KEM, FIPS 204 ML-DSA, FIPS 205 SLH-DSA, HQC) and quantum repeater swapping.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Estándares NIST PQC 2024–2026: Retículos, Hashes y Códigos",
                        en="1. NIST PQC Standards 2024–2026: Lattices, Hashes & Codes",
                    ),
                    body=BiText(
                        es="A diferencia de **QKD** (que exige canales cuánticos físicos de fibra oscura o enlaces ópticos satelitales y sigue acotado por distancia), la **Criptografía Post-Cuántica (PQC)** consiste en algoritmos puramente **clásicos** que corren hoy mismo en CPUs, navegadores TLS 1.3 y chips móviles usando problemas matemáticos difíciles **incluso para un computador cuántico**:\n* **FIPS 203 — ML-KEM (antes Kyber)**: encapsulación de claves basada en *Module Learning With Errors* (retículos algebraicos).\n* **FIPS 204 — ML-DSA (antes Dilithium)** y **FN-DSA (Falcon)**: firmas digitales basadas en retículos.\n* **FIPS 205 — SLH-DSA (antes SPHINCS+)**: firma sin estado basada únicamente en funciones hash seguras.\n* **HQC**: estándar de respaldo basado en códigos correctores de errores (seleccionado por NIST en 2025 para diversidad no-reticular).",
                        en="Unlike **QKD** (which demands dedicated physical optical fiber or satellite quantum links), **Post-Quantum Cryptography (PQC)** runs pure **classical** software algorithms across today's CPUs, TLS 1.3 web browsers, and mobile hardware using hard problems believed intractable **even for BQP quantum machines**:\n* **FIPS 203 — ML-KEM (Kyber)**: key encapsulation built on Module Learning With Errors (structured lattices).\n* **FIPS 204 — ML-DSA (Dilithium)** & **FN-DSA (Falcon)**: lattice digital signatures.\n* **FIPS 205 — SLH-DSA (SPHINCS+)**: stateless hash-based signatures.\n* **HQC**: code-based KEM selected by NIST in 2025 for non-lattice algorithmic diversity.",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Repetidores Cuánticos e Internet Cuántico",
                        en="2. Quantum Repeaters & the Quantum Internet",
                    ),
                    body=BiText(
                        es="Un amplificador clásico copia fotones, algo prohibido en enlaces cuánticos por No-Clonación. Para enlazar ciudades por fibra a cientos de kilómetros, los **repetidores cuánticos** dividen la distancia en tramos cortos, crean entrelazamiento en memorias atómicas/NV-center y ejecutan **entanglement swapping** (medición de Bell intermedia) + destilación de entrelazamiento.",
                        en="Classical telecom amplifiers copy signals—strictly forbidden by no-cloning. **Quantum repeaters** bridge metropolitan and continental distances by establishing short-range heralded entanglement across quantum memories and stitching links via **entanglement swapping** (Bell measurement) and purification.",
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
                        BiText(es="BB84 cuántico ejecutado directamente en fibra oscura dedicada", en="Physical BB84 key exchange deployed over dedicated optical fiber"),
                        BiText(es="Surface Code rotado implementado sobre procesadores 2D planares", en="Rotated Surface Code stabilizers protecting 2D logical qubits"),
                        BiText(es="Función hash heredada SHA-1 ampliada a múltiples rondas HMAC", en="Legacy SHA-1 hashing strengthened through extended HMAC rounds"),
                        BiText(es="ML-KEM (basado en retículos algebraicos / Module-LWE)", en="ML-KEM (structured algebraic lattices / Module-LWE)"),
                    ],
                    correct_index=3,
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
                        BiText(es="Porque la fibra óptica de sílice bloquea todo estado cuántico tras 1 metro", en="Because silica glass optical fibers destroy photon states after 1 meter"),
                        BiText(es="Porque amplificar o reenviar viola No-Clonación y destruye coherencias", en="Because cloning or measuring-and-resending breaks No-Cloning & entanglement"),
                        BiText(es="Porque los repetidores cuánticos clásicos no emplean ninguna memoria", en="Because quantum repeater nodes operate without memory elements"),
                        BiText(es="Porque la velocidad de la luz cambia dentro de enlaces polarizados", en="Because the speed of light drifts inside polarization-encoded fibers"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Un amplificador óptico introduce ruido de emisión espontánea o colapsa la superposición; se requiere entanglement swapping con memorias cuánticas.",
                        en="Optical amplifiers add spontaneous noise and destroy quantum coherence; entanglement swapping via quantum memories is required.",
                    ),
                ),
                QuizQuestion(
                    id="q3-pqc-vs-qkd",
                    prompt=BiText(
                        es="Tu empresa necesita proteger hoy tráfico HTTPS/TLS entre clientes web móviles y servidores cloud frente al riesgo futuro de Shor. ¿Qué tecnología despliegas sin cambiar la infraestructura física de fibra?",
                        en="Your company must protect web/mobile HTTPS/TLS traffic today against Shor's algorithm without deploying new physical optical hardware. What do you deploy?",
                    ),
                    options=[
                        BiText(es="QKD satelital en cada teléfono móvil para medir fotones aislados", en="Direct satellite QKD receivers built into mobile phones for photon shifts"),
                        BiText(es="Repetidores de entanglement swapping dentro del kernel TLS estándar", en="Entanglement-swapping quantum repeaters compiled inside TLS kernels"),
                        BiText(es="PQC (ML-KEM + ML-DSA): algoritmos clásicos desplegables en software", en="PQC (ML-KEM + ML-DSA): classical math drop-ins deployed via software"),
                        BiText(es="Duplicar claves RSA de 2048 a 4096 bits para vencer exponencialmente a Shor", en="Doubling RSA modulus size from 2048 to 4096 to block Shor exponentially"),
                    ],
                    correct_index=2,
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
                            es="QKD basa su seguridad en leyes físicas enviando qubits sobre canales cuánticos físicos (acotado por pérdida óptica y sin autenticación integrada), mientras PQC es software clásico basado en dureza matemática (retículos/hashes) que corre en internet actual.",
                            en="QKD derives security from physics over dedicated quantum channels (requiring hardware repeaters at distance + separate authentication), whereas PQC runs purely in classical software on mathematical hardness (lattices/hashes) over today's internet.",
                        ),
                        BiText(
                            es="PQC exige un chip cuántico de 1000 qubits en cada servidor HTTPS para calcular firmas ML-DSA, mientras QKD funciona como una actualización pura de OpenSSL en CPUs.",
                            en="PQC requires a 1000-qubit quantum processor on every web server to run ML-DSA, whereas QKD runs as a pure OpenSSL CPU update.",
                        ),
                        BiText(
                            es="Ambos requieren fotones entrelazados entre navegador y servidor, pero PQC usa fibra multimodo estándar y QKD requiere satélites criogénicos a 15 mK.",
                            en="Both transmit entangled photons end-to-end, differing only in that PQC uses multimode fiber while QKD requires 15 mK satellites.",
                        ),
                        BiText(
                            es="PQC ofrece secreto perfecto incondicional contra cualquier cómputo futuro infinito, mientras QKD cae fácilmente frente a computadores clásicos de supercómputo.",
                            en="PQC guarantees information-theoretic security even against infinite computational power, whereas QKD falls to classical GPUs.",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="PQC (software matemático clásico resistente a BQP) reemplaza directamente RSA/ECC en redes existentes; QKD intercambia estados cuánticos físicos y además sigue requiriendo firmas (p. ej. ML-DSA) para autenticar el canal clásico contra hombre-en-el-medio.",
                        en="PQC swaps right into software stacks to replace RSA/ECC; QKD handles physical link key generation and still needs classical authentication (e.g., ML-DSA) against man-in-the-middle attacks.",
                    ),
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
