Quantum metrology investigates how superposition and entanglement surpass classical statistical sampling limits when estimating continuous physical parameters $\theta$, such as magnetic fields in NV-center magnetometers, clock transitions in optical lattices, or interferometric phase shifts. Consider $N$ quantum probes acquiring an unknown phase $\theta$ under unitary evolution $U(\theta) = \exp(-i\theta H)$, governed by the collective additive generator $H = \frac{1}{2}\sum_{i=1}^N Z_i$.

Preparing probe state $|\psi\rangle$, evolving to $|\psi_\theta\rangle = U(\theta)|\psi\rangle$, performing an optimal POVM readout, and averaging over $\nu$ independent trials yields an unbiased estimator $\hat{\theta}$ whose precision is lower-bounded by the **Quantum Cramér–Rao Bound (QCRB)** in terms of the **Quantum Fisher Information (QFI)** $F_Q(\rho_\theta)$:

$$\Delta\theta \ge \frac{1}{\sqrt{\nu \, F_Q(\rho_\theta)}}$$

Whenever the probe state $|\psi\rangle$ is pure and generator $H$ is $\theta$-independent, $F_Q$ simplifies directly to four times the variance of $H$:

$$F_Q(|\psi\rangle, H) = 4\,\operatorname{Var}_{|\psi\rangle}(H) = 4\left(\langle\psi| H^2 |\psi\rangle - \langle\psi| H |\psi\rangle^2\right)$$

Evaluating this identity immediately separates classical-like scaling from true entanglement-enhanced sensing:

* **Uncorrelated Product Probes ($|\psi_{\text{sep}}\rangle = |+\rangle^{\otimes N}$)**: Each sensor experiences local variance $\operatorname{Var}(\frac{1}{2}Z_i) = \frac{1}{4}$ with zero cross-covariance ($\operatorname{Cov}(Z_i, Z_j) = 0$ for $i \neq j$). Variances add linearly across probes, giving $\operatorname{Var}(H) = N/4$ and **$F_Q = N$**. Substituting into QCRB recovers the **Standard Quantum Limit (SQL)**:

$$\Delta\theta_{\text{SQL}} = \frac{1}{\sqrt{\nu \, N}}$$

* **Maximally Entangled GHZ Probe ($|\text{GHZ}_N\rangle = \frac{1}{\sqrt{2}}(|0\rangle^{\otimes N} + |1\rangle^{\otimes N})$)**: Coherent branches $|0\rangle^{\otimes N}$ and $|1\rangle^{\otimes N}$ correspond to extremal eigenvalues $\pm N/2$ of $H$, accumulating a collective relative phase $N\theta$. With $\langle H \rangle = 0$ and $\langle H^2 \rangle = N^2 / 4$, variance scales quadratically as $\operatorname{Var}(H) = N^2/4$, reaching **$F_Q = N^2$** and saturating the **Heisenberg Limit**:

$$\Delta\theta_{\text{Heis}} = \frac{1}{\sqrt{\nu}\, N}$$

Across $N = 100$ probes, upgrading from $1/\sqrt{N}$ to $1/N$ sharpens phase uncertainty $\Delta\theta$ by $10\times$, slashing the number of experimental shots $\nu$ needed for fixed precision by **100×**. Physically, this quadratic enhancement emerges because all $N$ sensors interfere as a single coherent multiparticle interferometer, whereas separable sensors act as $N$ independent coins whose statistical variance shrinks only by standard central-limit averaging over trials.
