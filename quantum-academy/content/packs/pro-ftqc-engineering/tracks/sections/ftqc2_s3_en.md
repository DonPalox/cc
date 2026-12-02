Built atop Gidney adders are the macroscopic arithmetic engines powering flagship FTQC algorithms. In Shor's algorithm targeting **RSA-2048**, runtime is dominated by modular exponentiation $x \mapsto a^x \bmod N$, implemented via chains of controlled modular multiplications. **Gidney and Ekerå (2021)** slashed earlier billion-qubit estimates down to roughly 20 million physical qubits in 8 hours (before subsequent cultivation and qLDPC advances) by combining 4-$T$ logical-AND adders with **windowed arithmetic**: grouping $c_e$ exponent bits and $c_m$ multiplicand bits per step and looking up precomputed classical products. Windowing alone compresses modular multiplication $T$-counts by $3\times$ to $5\times$.

Looking up classically precomputed tables in quantum superposition introduces the second pillar of FTQC arithmetic: **Quantum Read-Only Memory (QROM and QROAM)**. Given $N$ classical $b$-bit words $\{D_0, \dots, D_{N-1}\}$, we seek the coherent lookup operation:

$$\sum_{i=0}^{N-1} \alpha_i |i\rangle |0\rangle^{\otimes b} \;\longmapsto\; \sum_{i=0}^{N-1} \alpha_i |i\rangle |D_i\rangle$$

QROM dominates the non-Clifford gate budget inside chemistry **Linear Combination of Unitaries (LCU)** block-encodings, qubitization walk operators, and financial payoff distribution loading:

* **Unary-Iteration QROM (Babbush et al., 2018)**: Traverses a binary prefix tree over the $\lceil \log_2 N \rceil$ address bits using just $\lceil \log_2 N \rceil$ clean scratch ancillas to maintain a single active leaf flag per index $i$, fanning out `CNOT` targets wherever $D_{i,j} = 1$. Its Toffoli count is exactly **$N - 1$** ($\approx 4N$ $T$-gates with measurement-based uncomputation), independent of output width $b$.
* **QROAM / SelectSwap (Low, Kliuchnikov & Schaeffer, 2018)**: Whenever spare logical workspace is available (remarkably including **dirty ancillas** borrowed temporarily from idle algorithmic registers holding unknown entangled states), we can trade qubit space for a quadratic drop in Toffoli count. SelectSwap partitions the table into $\lceil N / \lambda \rceil$ super-rows of width $\lambda b$, loads $\lambda$ words simultaneously using a smaller QROM of size $\lceil N / \lambda \rceil$, and multiplexes the desired $b$-bit word onto the output bus via controlled-`SWAP` (**Fredkin**) trees controlled by the $\log_2 \lambda$ least significant address bits. The resulting Toffoli budget is:

$$C_{\text{Toffoli}}(\lambda) = \left\lceil \frac{N}{\lambda} \right\rceil - 1 + b(\lambda - 1)$$

Choosing the optimal replication width $\lambda \approx \sqrt{N / b}$ drops non-Clifford cost from $O(N)$ down to **$O(\sqrt{N b})$**, delivering $10\times$ to $100\times$ speedups on large molecular LCU lookup tables.
