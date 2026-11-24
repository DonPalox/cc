"""Core Phase 2: Modern Quantum Programming with Qiskit 2.x, OpenQASM 3, and Dynamic Circuits."""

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
        es="Aprende el estándar profesional de programación cuántica en Qiskit 2.x: sin APIs obsoletas de 0.x, con primitivas V2 reales, circuitos dinámicos if_test y modelos de ruido en Aer.",
        en="Master modern Qiskit 2.x quantum engineering standards: zero legacy 0.x APIs, native V2 Primitives, real-time if_test dynamic circuits, and calibrated Aer noise models.",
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
                es="El flujo profesional moderno: construir circuitos abstractos, transpilar al ISA del hardware y ejecutar vía StatevectorSampler, StatevectorEstimator u Aer.",
                en="Modern production workflow: build abstract circuits, transpile to backend ISA constraints, and execute via StatevectorSampler, StatevectorEstimator, or Aer.",
            ),
            difficulty="intermediate",
            estimated_minutes=45,
            prerequisites=["qm-density-noise"],
            learning_objectives=[
                BiText(
                    es="Distinguir las APIs actuales de Qiskit 2.x frente a tutoriales obsoletos de Qiskit <1.0.",
                    en="Distinguish modern Qiskit 2.x APIs from broken pre-1.0 tutorial idioms.",
                ),
                BiText(
                    es="Diferenciar las primitivas SamplerV2 (muestreo de bitstrings) y EstimatorV2 (valores esperados ⟨ψ|H|ψ⟩).",
                    en="Differentiate SamplerV2 (bitstring sampling) from EstimatorV2 (observable expectation values ⟨ψ|H|ψ⟩).",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. La Revolución Arquitectónica de Qiskit 1.0 → 2.x y Primitivas V2",
                        en="1. The Qiskit 1.0 → 2.x Architectural Shift & V2 Primitives",
                    ),
                    body=BiText(
                        es="Desde Qiskit 1.0 y 2.x, utilidades legacy como `qiskit.execute()` y `qc.cnot()` desaparecieron por completo. El flujo profesional hoy separa tres responsabilidades claras: **1)** Construir un circuito lógico abstracto (`QuantumCircuit`), **2)** Transpilarlo explícitamente a las puertas nativas (ISA) y mapa de acoplamiento del chip (`transpile(qc, backend)` o `PassManager`), y **3)** Ejecutar mediante **Primitivas V2**: `StatevectorSampler` (o `BackendSamplerV2`) toma circuitos con mediciones para muestrear distribuciones de bits (`data.meas.get_counts()`), mientras `StatevectorEstimator` toma circuitos **sin** mediciones y observables `SparsePauliOp` para estimar valores esperados $\\langle\\psi|H|\\psi\\rangle$ (`data.evs`).",
                        en="Since Qiskit 1.0 and 2.x, legacy helpers such as `qiskit.execute()` and `qc.cnot()` have been removed. Today's production workflow enforces three explicit stages: **1)** Author an abstract logical `QuantumCircuit`, **2)** Transpile explicitly onto target ISA basis gates and coupling topology (`transpile(qc, backend)` or a custom `PassManager`), and **3)** Execute through **V2 Primitives**: `StatevectorSampler` (or `BackendSamplerV2`) runs measured circuits to sample bitstring statistics (`data.meas.get_counts()`), whereas `StatevectorEstimator` pairs **unmeasured** circuits with `SparsePauliOp` observables to evaluate expectation values $\\langle\\psi|H|\\psi\\rangle$ (`data.evs`).",
                    ),
                    code_example=(
                        "from qiskit import QuantumCircuit, transpile, qasm3\n"
                        "from qiskit.primitives import StatevectorSampler, StatevectorEstimator\n"
                        "from qiskit.quantum_info import SparsePauliOp\n"
                        "from qiskit_aer import AerSimulator\n\n"
                        "bell = QuantumCircuit(2)\n"
                        "bell.h(0)\n"
                        "bell.cx(0, 1)\n\n"
                        "# 1) EstimatorV2 evaluates ⟨ZZ⟩ without terminal measurements\n"
                        "H_zz = SparsePauliOp.from_list([('ZZ', 1.0)])\n"
                        "exp_val = StatevectorEstimator().run([(bell, H_zz)]).result()[0].data.evs\n"
                        "print('Estimator <ZZ>:', round(float(exp_val), 4))\n\n"
                        "# 2) SamplerV2 requires explicit measurements\n"
                        "bell_meas = bell.copy()\n"
                        "bell_meas.measure_all()\n"
                        "isa_qc = transpile(bell_meas, AerSimulator(), optimization_level=2)\n"
                        "counts = StatevectorSampler().run([isa_qc], shots=1024).result()[0].data.meas.get_counts()\n"
                        "print('Sampler counts:', counts)\n"
                        "print(qasm3.dumps(isa_qc))\n"
                    ),
                    callout=BiText(
                        es="Trampa típica de Qiskit 2.x: EstimatorV2 exige circuitos SIN mediciones ni barreras finales redundantes; SamplerV2 exige `measure_all()` o registros clásicos explícitos.",
                        en="Common Qiskit 2.x pitfall: EstimatorV2 expects UNMEASURED circuits paired with Pauli operators, whereas SamplerV2 requires explicit measurements.",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. OpenQASM 3: El Lenguaje Intermedio Estándar",
                        en="2. OpenQASM 3: The Standard Intermediate Representation",
                    ),
                    body=BiText(
                        es="A diferencia de OpenQASM 2 (puramente estático y lineal), **OpenQASM 3** introduce variables clásicas en tiempo real, bucles `for`/`while`, ramificación condicional de baja latencia `if`, tipos de ángulo con precisión fija y temporización a nivel de pulso (`delay`, `stretch`), sirviendo como representación intermedia común entre Qiskit, Amazon Braket, Cirq y compiladores MLIR/QIR para centros de supercómputo.",
                        en="Unlike static OpenQASM 2, **OpenQASM 3** natively supports real-time classical variables, structured `for`/`while` loops, low-latency `if` branching, fixed-point angle types, and hardware timing primitives (`delay`, `stretch`)—serving as the shared intermediate representation connecting Qiskit, Braket, Cirq, and MLIR/QIR HPC stacks.",
                    ),
                ),
            ],
            lab=LabPreset(
                kind="sandbox",
                preset_id="qiskit2_primitives_v2",
                title=BiText(
                    es="Sandbox Qiskit 2.x: Primitivas StatevectorSampler & StatevectorEstimator",
                    en="Qiskit 2.x Sandbox: StatevectorSampler & StatevectorEstimator Primitives",
                ),
                instructions=BiText(
                    es="Ejecuta el template `qiskit2_primitives_v2` en el Sandbox y comprueba ambos flujos V2 sobre un par de Bell junto con la salida OpenQASM 3.",
                    en="Run the `qiskit2_primitives_v2` template in the Sandbox and inspect both V2 primitive outputs on a Bell circuit alongside its OpenQASM 3 code.",
                ),
                missions=[
                    LabMission(
                        id="mission-qiskit2-v2",
                        title=BiText(
                            es="Misión POE: Predice qué devuelve cada primitiva V2 en un par de Bell",
                            en="POE Mission: Predict What Each V2 Primitive Returns on a Bell Pair",
                        ),
                        poe_predict_prompt=BiText(
                            es="Sobre el par de Bell |Φ+⟩ = (|00⟩+|11⟩)/√2, ejecutas `StatevectorEstimator` con el observable Z⊗Z. ¿Qué valor esperado reporta `data.evs`?",
                            en="On the Bell pair |Φ+⟩ = (|00⟩+|11⟩)/√2, you run `StatevectorEstimator` with observable Z⊗Z. What expectation value does `data.evs` return?",
                        ),
                        poe_predict_options=[
                            BiText(es="0.0 porque P(00)=P(11)=0.5 se cancelan entre sí", en="0.0 because P(00)=P(11)=0.5 cancel each other out"),
                            BiText(es="−1.0 porque ambos qubits apuntan siempre en direcciones opuestas", en="−1.0 because the two qubits always point opposite ways"),
                            BiText(es="+1.0 porque en |00⟩ y |11⟩ el producto de signos z₀·z₁ vale (+1)(+1) y (−1)(−1)", en="+1.0 because both |00⟩ and |11⟩ yield product (+1)(+1) = (−1)(−1) = +1"),
                            BiText(es="Un diccionario {'00': 512, '11': 512} de cuentas muestreadas", en="A sampled bitstring histogram dict {'00': 512, '11': 512}"),
                        ],
                        poe_predict_correct=2,
                        goal=BiText(
                            es="Ejecuta el template `qiskit2_primitives_v2` en el Sandbox y confirma en consola `Sampler` (bitstrings '00'/'11') frente a `Estimator` (`⟨ZZ⟩ = +1.0`).",
                            en="Execute the `qiskit2_primitives_v2` template in the Sandbox and verify both `Sampler` counts ('00'/'11') and `Estimator` (`⟨ZZ⟩ = +1.0`) in stdout.",
                        ),
                        verify_kind="manual_poe",
                        verify_params={"template": "qiskit2_primitives_v2"},
                        explain_prompt=BiText(
                            es="Resume cuándo elegir SamplerV2 (histogramas, Grover, Shor, muestreo) frente a EstimatorV2 (Hamiltonianos, VQE, QAOA, gradientes).",
                            en="Summarize when to choose SamplerV2 (bitstring sampling, Grover, Shor) versus EstimatorV2 (Hamiltonian energies in VQE, QAOA, gradients).",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-qiskit2-primitives",
                    prompt=BiText(
                        es="¿Qué primitiva usarías en Qiskit 2.x para calcular el valor esperado de energía ⟨ψ(θ)|H|ψ(θ)⟩ en química cuántica o VQE?",
                        en="Which Qiskit 2.x primitive computes an energy expectation value ⟨ψ(θ)|H|ψ(θ)⟩ in quantum chemistry or VQE?",
                    ),
                    options=[
                        BiText(es="La función legacy qiskit.execute() ejecutada directamente sobre un backend BasicAer clásico", en="Legacy qiskit.execute() helper running directly on a classical BasicAer backend"),
                        BiText(es="SamplerV2 midiendo registros sin construir ningún observable", en="SamplerV2 measuring registers directly without any observable"),
                        BiText(es="Estimator (EstimatorV2 / StatevectorEstimator) con SparsePauliOp", en="Estimator (EstimatorV2 / StatevectorEstimator) with SparsePauliOp"),
                        BiText(es="Únicamente transpile(qc, backend) en nivel de optimización 3", en="Pure transpile(qc, backend) invoked at optimization level 3"),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="EstimatorV2 calcula valores esperados de observables (SparsePauliOp) en circuitos parametrizados; SamplerV2 devuelve cuentas/bitstrings.",
                        en="EstimatorV2 evaluates Pauli observable expectation values; SamplerV2 samples measurement bitstrings.",
                    ),
                ),
                QuizQuestion(
                    id="q2-qiskit2-api",
                    prompt=BiText(
                        es="¿Cuál de estas líneas usa exclusivamente sintaxis válida y moderna en Qiskit 2.x?",
                        en="Which line uses strictly valid, modern Qiskit 2.x syntax?",
                    ),
                    options=[
                        BiText(es="from qiskit_aer import AerSimulator; qc.cx(0, 1); qasm3.dumps(qc)", en="from qiskit_aer import AerSimulator; qc.cx(0, 1); qasm3.dumps(qc)"),
                        BiText(es="from qiskit import Aer, execute; qc.cnot(0, 1); print(qc.qasm())", en="from qiskit import Aer, execute; qc.cnot(0, 1); print(qc.qasm())"),
                        BiText(es="qc.u1(1.5, 0); res = qiskit.execute(qc, backend, shots=1024, memory=True)", en="qc.u1(1.5, 0); res = qiskit.execute(qc, backend, shots=1024, memory=True)"),
                        BiText(es="qc.u3(1.5, 0.2, 0.4, 0); qc.measure_all().c_if(creg, 1)", en="qc.u3(1.5, 0.2, 0.4, 0); qc.measure_all().c_if(creg, 1)"),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="En Qiskit 2.x Aer vive en `qiskit_aer` (`AerSimulator`) y las puertas usan `cx`, `p`, `u`, `qasm3.dumps` (no `.cnot`, `.u1`, `.u3`, `.qasm()`, `execute` ni `.c_if`).",
                        en="In Qiskit 2.x Aer lives in `qiskit_aer` (`AerSimulator`) and gates use `cx`, `p`, `u`, `qasm3.dumps` (not `.cnot`, `.u1`, `.u3`, `.qasm()`, `execute`, or `.c_if`).",
                    ),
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
                    title="Qiskit API Reference — qiskit.primitives (Sampler & Estimator V2)",
                    authors_or_org="IBM Quantum / Qiskit",
                    year=2026,
                    url="https://docs.quantum.ibm.com/api/qiskit/primitives",
                ),
            ],
            tags=["qiskit2", "primitives", "openqasm3", "transpile"],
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
                es="Control de flujo clásico en tiempo real dentro del tiempo de coherencia del qubit: la base hardware para QEC, reset activo y teletransportación física.",
                en="Real-time classical feedback within qubit coherence times: the hardware foundation for active QEC, fast qubit reset, and physical teleportation.",
            ),
            difficulty="intermediate",
            estimated_minutes=45,
            prerequisites=["prog-qiskit2-primitives"],
            learning_objectives=[
                BiText(
                    es="Escribir bloques condicionales modernos `with qc.if_test((creg, val)):` en Qiskit 2.x.",
                    en="Write modern `with qc.if_test((creg, val)):` dynamic control flow in Qiskit 2.x.",
                ),
                BiText(
                    es="Construir un `NoiseModel` realista en Qiskit Aer combinando depolarización, relajación térmica y error de lectura.",
                    en="Construct a realistic Qiskit Aer `NoiseModel` combining depolarizing, thermal relaxation, and readout errors.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Medición Intermedia y Feed-Forward en Tiempo Real",
                        en="1. Mid-Circuit Measurement & Real-Time Feed-Forward",
                    ),
                    body=BiText(
                        es="En los circuitos estáticos de la era temprana solo se medía al final. Hoy los procesadores modernos ejecutan **circuitos dinámicos**: miden un qubit ancilla a mitad del circuito, decodifican el bit clásico en FPGA/controladores en pocos cientos de nanosegundos y aplican una puerta condicional `with qc.if_test((cbit, 1)):` mientras el resto de los qubits conserva su coherencia. Sin esta latencia clásica ultracorta, ni la teletransportación activa ni la corrección de errores cuánticos en tiempo real serían posibles.",
                        en="Early circuits only measured at the end. Modern QPUs support **dynamic circuits**: mid-circuit ancilla measurements are decoded by real-time control FPGAs within hundreds of nanoseconds to trigger conditional `with qc.if_test((cbit, 1)):` operations before data qubits decohere. Without this tight classical-quantum feedback loop, active teleportation, ancilla reuse, and live QEC stabilization would be impossible.",
                    ),
                    code_example=(
                        "from qiskit import QuantumCircuit, transpile\n"
                        "from qiskit_aer import AerSimulator\n\n"
                        "qc = QuantumCircuit(2, 2)\n"
                        "qc.h(0)\n"
                        "qc.measure(0, 0)\n"
                        "with qc.if_test((0, 1)):\n"
                        "    qc.x(1)  # Feed-forward correction\n"
                        "qc.measure(1, 1)\n"
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Modelos de Ruido Realistas en Qiskit Aer",
                        en="2. Realistic Noise Models in Qiskit Aer",
                    ),
                    body=BiText(
                        es="Antes de gastar presupuesto en una QPU física, calibramos los algoritmos construyendo un `NoiseModel` de Qiskit Aer que combina `depolarizing_error` (errores de compuerta 1Q y 2Q), `thermal_relaxation_error` (tiempos físicos $T_1, T_2$ y duración de pulso) y `ReadoutError` (matriz de confusión al medir `0`/`1`). Esto permite perfilar de antemano cómo cae la fidelidad de tus resultados al crecer la profundidad del circuito.",
                        en="Before booking real QPU time, engineers benchmark algorithms using `qiskit_aer.noise.NoiseModel` to compose `depolarizing_error` (1Q/2Q gate infidelities), `thermal_relaxation_error(t1, t2, gate_time)` (physical energy decay and dephasing), and `ReadoutError` (assignment confusion matrix)—quantifying circuit depth limits upfront.",
                    ),
                    code_example=(
                        "from qiskit_aer.noise import NoiseModel, depolarizing_error, ReadoutError\n"
                        "noise = NoiseModel()\n"
                        "noise.add_all_qubit_quantum_error(depolarizing_error(0.015, 2), ['cx'])\n"
                        "noise.add_all_qubit_readout_error(ReadoutError([[0.98, 0.02], [0.02, 0.98]]))\n"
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
                    es="Ejecuta el template `dynamic_if_test` y comprueba cómo los resultados se correlacionan estrictamente en `00` y `11` gracias al feedback condicional en tiempo real.",
                    en="Run the `dynamic_if_test` template and verify measurement outcomes correlate strictly into `00` and `11` via real-time classical feed-forward.",
                ),
                missions=[
                    LabMission(
                        id="mission-dynamic-iftest",
                        title=BiText(
                            es="Misión POE: Reemplaza una CNOT por medición intermedia + if_test",
                            en="POE Mission: Correlate Qubits via Mid-Circuit Measure + if_test",
                        ),
                        poe_predict_prompt=BiText(
                            es="En `dynamic_if_test`, q0 pasa por H y se mide en bit 0; luego `if bit0 == 1: qc.x(1)` y se mide q1 en bit 1. ¿Qué bitstrings esperarías ver?",
                            en="In `dynamic_if_test`, q0 gets H and measures into bit 0; then `if bit0 == 1: qc.x(1)` runs before measuring q1 into bit 1. Which bitstrings will appear?",
                        ),
                        poe_predict_options=[
                            BiText(es="Distribución pareja de los 4 pares '00', '01', '10' y '11'", en="Even 25% spread across all four pairs '00', '01', '10', '11'"),
                            BiText(es="Solo '00' y '11' (~50%/50%) porque q1 copia clásicamente el resultado de q0", en="Only '00' and '11' (~50%/50%) since q1 classically mirrors q0's readout"),
                            BiText(es="Solo '01' y '10' (~50%/50%) por invertir siempre el segundo registro", en="Only '01' and '10' (~50%/50%) by always inverting the second bit"),
                            BiText(es="Solo '00' al 100% porque medir en medio reinicia ambos qubits a cero", en="Strictly 100% '00' because mid-circuit measurement resets both qubits"),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Ejecuta `dynamic_if_test` en el Sandbox y verifica en stdout que las cuentas corresponden únicamente a `00` y `11` (~50/50).",
                            en="Run `dynamic_if_test` in the Sandbox and verify stdout counts show strictly `00` and `11` (~50/50).",
                        ),
                        verify_kind="manual_poe",
                        verify_params={"template": "dynamic_if_test"},
                        explain_prompt=BiText(
                            es="Nota clave: el feed-forward clásico reproduce correlación clásica (`00`/`11`) sin necesidad de CNOT, aunque por sí solo no preserva superposición coherente entre |00⟩ y |11⟩.",
                            en="Key nuance: classical feed-forward copies classical correlations (`00`/`11`) without a CNOT, though unlike CNOT it leaves no coherent entanglement unless combined with Bell pairs.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-dynamic-qiskit",
                    prompt=BiText(
                        es="¿Cómo se implementa un condicional clásico sobre una medición intermedia en Qiskit 2.x?",
                        en="How do you express a classical conditional on a mid-circuit measurement in Qiskit 2.x?",
                    ),
                    options=[
                        BiText(es="Encadenando el método legado qc.x(1).c_if(c, 1)", en="Chaining the deprecated method qc.x(1).c_if(c, 1)"),
                        BiText(es="Usando un bloque if directo de Python sobre qc.measure(0)", en="Using a plain Python if statement around qc.measure(0)"),
                        BiText(es="Aplicando qc.cond_x(0, 1) dentro de PassManager únicamente", en="Calling qc.cond_x(0, 1) solely inside PassManager"),
                        BiText(es="Con gestor de contexto: with qc.if_test((c, 1)): qc.x(1)", en="Using context manager: with qc.if_test((c, 1)): qc.x(1)"),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="`.c_if(...)` fue eliminado en Qiskit 2.0; se reemplaza por el gestor de contexto `with qc.if_test(...):` compatible con OpenQASM 3.",
                        en="`.c_if(...)` was removed in Qiskit 2.0 and replaced by `with qc.if_test(...):`, matching OpenQASM 3 control flow.",
                    ),
                ),
                QuizQuestion(
                    id="q2-dynamic-why",
                    prompt=BiText(
                        es="¿Por qué los circuitos dinámicos son indispensables en Corrección de Errores Cuánticos (QEC)?",
                        en="Why are dynamic circuits indispensable for Quantum Error Correction (QEC)?",
                    ),
                    options=[
                        BiText(es="Porque eliminan por completo la fase de transpilación, el enrutamiento SABRE y la calibración de pulsos en hardware", en="Because they completely eliminate the hardware transpilation, SABRE routing, and pulse calibration pipeline"),
                        BiText(es="Porque permiten medir síndromes intermedios, resetear ancillas y corregir en tiempo real", en="Because they enable mid-circuit syndrome extraction, ancilla reset, and real-time feed-forward"),
                        BiText(es="Porque reducen físicamente T1 a cero nanosegundos en todo criostato", en="Because they physically drop T1 decay down to zero nanoseconds"),
                        BiText(es="Porque ejecutan todo el código lógico sin realizar ninguna medición", en="Because they protect logical qubits without performing any measurements"),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Los ciclos QEC requieren medir repetidamente estabilizadores en ancillas sin destruir los qubits lógicos y alimentar correcciones al controlador clásico.",
                        en="QEC cycles repeatedly measure stabilizer syndromes on ancillas, reset them, and decode/apply logical corrections on the fly.",
                    ),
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
                    title="Qiskit Aer — Building Realistic Hardware Noise Models",
                    authors_or_org="IBM Quantum / Qiskit Aer",
                    year=2026,
                    url="https://qiskit.github.io/qiskit-aer/tutorials/3_building_noise_models.html",
                ),
            ],
            tags=["dynamic-circuits", "if-test", "feed-forward", "aer-noise"],
        ),
    ],
)
