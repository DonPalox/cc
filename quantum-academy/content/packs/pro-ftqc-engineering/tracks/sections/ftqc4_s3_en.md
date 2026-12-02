In quantitative finance and portfolio risk management, pricing path-dependent exotic derivatives (Asian, barrier, or multi-asset basket options) and quantifying extreme tail risk via **Value-at-Risk ($\text{VaR}_\alpha$)** and **Conditional Value-at-Risk ($\text{CVaR}_\alpha$)** rely classically on **Monte Carlo simulation**. By the Central Limit Theorem, averaging $M$ simulated price paths converges slowly as $\epsilon \propto 1/\sqrt{M}$, requiring $M = O(1/\epsilon^2)$ samples.

**Quantum Amplitude Estimation (QAE)** transfers the quadratic Heisenberg advantage into stochastic integration. First, a state-preparation and arithmetic payoff oracle $\mathcal{A}$ encodes the discretized asset distribution $\{p_i\}$ and normalized payoff function $f_i \in [0, 1]$ (for instance, European Call payoff $\max(S_T^{(i)} - K, 0)/\text{max}$) across $n$ distribution qubits and one payoff ancilla:

$$\mathcal{A}|0\rangle^{\otimes n}|0\rangle = \sum_{i=0}^{2^n - 1} \sqrt{p_i}\, |i\rangle \left(\sqrt{1 - f_i}|0\rangle + \sqrt{f_i}|1\rangle\right) = \sqrt{1 - a}\,|\Psi_0\rangle|0\rangle + \sqrt{a}\,|\Psi_1\rangle|1\rangle$$

Crucially, the ancilla-$|1\rangle$ probability equals the exact normalized expected payoff:

$$a = \sum_i p_i f_i = \mathbb{E}[f(S_T)] = \sin^2(\theta_a)$$

Applying the Grover amplification operator $\mathcal{Q} = -\mathcal{A} S_0 \mathcal{A}^\dagger S_\chi$ rotates the state cleanly inside the 2D subspace spanned by $|\Psi_0\rangle|0\rangle$ and $|\Psi_1\rangle|1\rangle$ by angle $2\theta_a$ per step, giving exact amplification probability after $k$ applications:

$$P(\text{anc}=1 \mid \mathcal{Q}^k \mathcal{A}|0\rangle) = \sin^2\!\big((2k + 1)\theta_a\big)$$

Whereas **Brassard et al.'s (2002)** textbook QAE used $m$ extra phase-estimation ancillas plus an expensive controlled inverse QFT, modern financial QAE stacks (**Woerner & Egger; Grinko et al., Iterative QAE (IQAE) and Maximum-Likelihood QAE**) strip away QPE ancillas entirely. By executing adaptively chosen powers $\mathcal{Q}^{k_j}$, reading out only the single payoff ancilla, and updating Clopper–Pearson confidence intervals or likelihood posteriors on the host CPU, IQAE preserves full quadratic **$O(1/\epsilon)$ query complexity** at drastically lower depth and $T$-count. Likewise, $\text{VaR}_\alpha$ pairs classical bisection over loss threshold $L$ with a reversible integer comparator flagging $|\text{loss} \le L\rangle$ so IQAE resolves $\text{CDF}(L) \approx \alpha$, while $\text{CVaR}_\alpha$ integrates the conditional tail expectation above that quantile using an affine piecewise payoff oracle.
