Para programar aplicaciones híbridas en supercomputadores reales combinando código clásico acelerado por GPU con núcleos cuánticos dinámicos, dos pilas industriales convergen hoy sobre OpenQASM 3 y QIR: **NVIDIA CUDA-Q** en entornos HPC C++/Python multi-GPU y **Qiskit 2.x** con circuitos dinámicos nativos.

**CUDA-Q** adopta un modelo de programación de fuente única (*single-source*) en C++ o Python mediante el decorador `@cudaq.kernel`. Dentro de un kernel CUDA-Q, el desarrollador escribe asignación de registros (`cudaq.qvector`), compuertas cuánticas, mediciones intermedias (`mz`), sentencias condicionales clásicas `if` y llamadas a otros subkernels cuánticos. Al compilar, el frontend reduce el kernel a una representación intermedia **Quake / MLIR** dentro de **NVQIR** (*NVIDIA Quantum Intermediate Representation*), desde donde puede emitir binarios **QIR (Base o Adaptive)** hacia hardware físico superconductor, de iones atrapados o átomos neutros, o bien ejecutar simulación masiva distribuida sobre clústeres de GPUs NVIDIA mediante las bibliotecas **cuQuantum**:

* **`cuStateVec`**: simulación exacta de vectores de estado acelerada en múltiples GPUs mediante NVLink y MPI, capaz de simular decenas de qubits con alta tasa de muestreo y cálculo de valores esperados (`cudaq.observe`).
* **`cuTensorNet`**: contracción óptima de redes tensoriales distribuidas para circuitos profundos de bajo entrelazamiento o baja anchura de árbol, escalando más allá de la barrera de memoria exponencial del vector de estado puro.

En paralelo, el ecosistema **Qiskit 2.x** ha migrado por completo desde el obsoleto modificador `.c_if()` (limitado a igualdad simple de registros enteros en OpenQASM 2 y eliminado en versiones modernas) hacia flujo de control estructurado compatible uno-a-uno con **OpenQASM 3** y **QIR Adaptive**:

```python
with qc.if_test((clbit, 1)):
    qc.x(target)
    qc.reset(ancilla)
```

Estas instrucciones `IfElseOp`, `WhileLoopOp` y `ForLoopOp` exportan directamente mediante `qasm3.dumps(qc)` a sintaxis estándar OpenQASM 3 (`if (c[0] == 1) { ... }`), permiten optimización local en `transpile()` respetando barreras dinámicas, y se ejecutan con fidelidad bit-exacta en `AerSimulator` antes de enviarse a controladores hardware FPGA compatibles con circuitos dinámicos. Gracias a esta convergencia entre OpenQASM 3, MLIR/Quake y QIR Adaptive, el desarrollador valida primero la corrección lógica del lazo realimentado en simuladores locales o nodos GPU multi-nodo con `cuStateVec` y despliega después exactamente la misma semántica adaptativa sobre hardware físico superconductor o de iones atrapados sin reescribir la lógica de control.
