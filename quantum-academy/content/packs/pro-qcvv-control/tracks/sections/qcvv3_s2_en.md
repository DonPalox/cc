Standard RB isolates the average error of an entire Clifford element (which on 2 qubits compiles to multiple `CNOT`/`CZ` and `SX` pulses), yet engineers also need error rates for a *single* native gate $G \in \mathcal{C}_n$ (such as `CZ`) or non-Clifford parameterized gates (`fSim`, `RZZ`). Two complementary protocols fill this gap:

1. **Interleaved Randomized Benchmarking (IRB, Magesan et al., 2012)**: One first measures a reference Clifford decay $p_{\text{ref}}$, then runs a second suite interleaving target gate $G$ immediately after every random Clifford $C_k$, measuring a steeper decay $p_{\text{int}} \le p_{\text{ref}}$. Dividing out the reference channel rate isolates $G$'s error estimate:

$$r_{\text{IRB}}(G) = \frac{d - 1}{d}\left(1 - \frac{p_{\text{int}}}{p_{\text{ref}}}\right)$$

IRB remains simple and SPAM-free, though coherent errors inside $G$ can interfere constructively or destructively with Clifford twirls, widening worst-case rigorous confidence intervals unless $p_{\text{ref}}$ is well below $1$. Scalable variants such as **Direct RB** (sampling native circuit layers directly instead of compiled Cliffords) and **Cycle Benchmarking** (Pauli-twirling entire parallel clock cycles) avoid deep global inverses on wider registers.

2. **Linear Cross-Entropy Benchmarking (XEB)**: To benchmark non-Clifford gates ($\sqrt{W}$, `fSim`) or multi-qubit random circuits without global Clifford inversion overhead, **Linear XEB** executes universal random circuits of width $n$ and depth $D$, collects hardware bitstring samples $\{x_i\}$, and evaluates their exact noiseless probabilities $P_{\text{ideal}}(x_i)$ classically:

$$\mathcal{F}_{\text{XEB}} = 2^n \langle P_{\text{ideal}}(x_i) \rangle_i - 1$$

Deep chaotic quantum circuits scramble states into the **Porter–Thomas speckle distribution**, characterized by exponential probability fluctuations whose second moment satisfies $\sum_x P_{\text{ideal}}(x)^2 \approx 2/2^n$. Under ideal hardware sampling ($q(x) = P_{\text{ideal}}(x)$), $\mathbb{E}[2^n P_{\text{ideal}}(x_i)] = 2^n \sum P_{\text{ideal}}^2 \approx 2$, yielding $\mathcal{F}_{\text{XEB}} \approx 1$. Conversely, complete depolarization drives outputs toward uniform noise $I/2^n$, where $\langle P_{\text{ideal}}(x_i)\rangle = 1/2^n$ and $\mathcal{F}_{\text{XEB}} \to 0$. Plotting $\mathcal{F}_{\text{XEB}}(D)$ vs. depth $D$ yields the per-cycle error rate directly for non-Clifford gate sets.


When interpreting Linear XEB on real processors, sampling noise variance scales inversely with the square root of shot count, meaning deep low-fidelity regimes around $\mathcal{F}_{\text{XEB}} \approx 10^{-3}$ require millions of shots to verify statistical separation above zero noise floor.
