Writing production hybrid applications across GPU supercomputers and dynamic QPUs relies today on two convergent open-source ecosystems built around OpenQASM 3 and QIR: **NVIDIA CUDA-Q** for multi-GPU HPC workflows and **Qiskit 2.x** dynamic circuits.

**CUDA-Q** implements a single-source heterogeneous C++ and Python programming model using the `@cudaq.kernel` decorator. Inside a CUDA-Q kernel, engineers express qubit allocations (`cudaq.qvector`), gates, mid-circuit measurements (`mz`), classical `if` branches, and nested subroutine calls cleanly alongside host code. Under the hood, the CUDA-Q compiler lowers kernels through **Quake / MLIR** into **NVQIR**, emitting standard **QIR (Base or Adaptive)** for physical hardware backends (superconducting chips, trapped ions, neutral atoms) or dispatching distributed GPU acceleration via NVIDIA's **cuQuantum** libraries:

* **`cuStateVec`**: multi-GPU exact statevector simulation accelerated across NVLink and MPI ranks for high-throughput sampling and batched expectation estimation (`cudaq.observe`).
* **`cuTensorNet`**: distributed tensor-network contraction planner capable of evaluating shallow or low-treewidth circuits far exceeding single-node statevector memory limits.

Meanwhile, **Qiskit 2.x** completely retired the legacy `.c_if()` instruction modifier (which relied on OpenQASM 2 static equality hacks) in favor of structured dynamic control flow with exact parity to **OpenQASM 3** and **QIR Adaptive**:

```python
with qc.if_test((clbit, 1)):
    qc.x(target)
    qc.reset(ancilla)
```

These structured `IfElseOp`, `ForLoopOp`, and `WhileLoopOp` circuit nodes serialize cleanly through `qasm3.dumps(qc)` into native OpenQASM 3 (`if (c[0] == 1) { ... }`), traverse modern `transpile()` passes cleanly while respecting control-flow blocks, and run bit-accurately on `AerSimulator` before targeting FPGA-driven hardware execution. By aligning OpenQASM 3 dynamic semantics with MLIR/NVQIR and QIR Adaptive lowering, engineering teams can benchmark parity checks and feed-forward decoders at full scale across multi-GPU `cuStateVec` clusters first, then compile the identical hybrid kernel onto physical superconducting or trapped-ion processors with minimal platform lock-in. In addition, native CUDA-Q asynchronous execution APIs allow host nodes to stream Pauli-basis expectation batches across GPUs concurrently while awaiting QPU hardware queues, smoothing hybrid utilization across entire supercomputer partitions.
