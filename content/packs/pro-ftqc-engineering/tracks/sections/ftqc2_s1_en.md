In utility-scale quantum algorithms such as Shor's factoring, Grover search, and qubitized chemistry, over ninety percent of the non-Clifford gate budget stems from **reversible arithmetic subroutines**: adders, modular multipliers, comparators, and classical data loaders. Unlike CMOS logic gates, where irreversible `NAND` operations erase input bits and dissipate Landauer heat, every unitary quantum subroutine $U_f$ must preserve bijective reversibility.

Evaluating a Boolean function $f(x)$ through reversible logic (`X`, `CNOT`, `CCX`/Toffoli) routinely stores intermediate carries and partial products inside scratch registers (**ancillas**). Leaving those ancillas in an input-dependent state $|g(x)\rangle$ turns a superposition into:

$$\sum_x \alpha_x |x\rangle |0\rangle_{\text{anc}} |0\rangle_{\text{out}} \;\longmapsto\; \sum_x \alpha_x |x\rangle |g(x)\rangle_{\text{anc}} |f(x)\rangle_{\text{out}}$$

This leftover $|g(x)\rangle$ register is **quantum garbage**. Because computational branches $x_1 \neq x_2$ with $g(x_1) \neq g(x_2)$ become entangled with orthogonal ancilla states, subsequent Hadamard interference, QFT transforms, or Grover diffusers fail to recombine amplitudes across branches, destroying the very interference mechanism driving quantum speedups.

**Charles Bennett's (1973)** canonical garbage-free construction eliminates this corruption via the universal three-stage **Compute–Copy–Uncompute** template:

1. **Compute ($U_f$)**: Evaluate $f(x)$ alongside intermediate scratch ancillas $|g(x)\rangle$.
2. **Copy**: Fan out only the final result onto a clean output register using bitwise `CNOT` gates ($|0\rangle_{\text{out}} \mapsto |f(x)\rangle_{\text{out}}$).
3. **Uncompute ($U_f^\dagger$)**: Run the exact Hermitian adjoint of $U_f$ (gates in reverse order with inverse phases) over the input and scratch registers, restoring every intermediate ancilla cleanly to a tensor-product $|0\rangle_{\text{anc}}$ state.

Under fault-tolerant **Clifford+$T$** compilation, the fundamental building block of reversible integer arithmetic is the three-qubit **Toffoli (`CCX`)** gate, mapping $|a, b, c\rangle \mapsto |a, b, c \oplus (a \land b)\rangle$. An exact standalone Toffoli decomposition without extra ancillas requires at least **7 $T$ gates** at **$T$-depth 3** (reducible to **4 $T$ gates** up to relative phase when a temporary ancilla pair will later uncompute). A naive Bennett compute-plus-uncompute cycle therefore costs $7 + 7 = 14$ $T$ gates per temporary AND bit. Fortunately, measurement-based FTQC primitives cut this combined compute-uncompute cost all the way down to just **4 $T$ gates** total.
