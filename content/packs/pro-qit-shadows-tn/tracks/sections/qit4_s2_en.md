What physical invariant determines whether an arbitrary many-body quantum state admits accurate MPS compression at tractable bond dimension $\chi$? Factorizing $|\psi\rangle$ left-to-right across consecutive cuts $q \in \{1,\dots,n-1\}$ via **Singular Value Decomposition (SVD)** exposes the exact algebraic link. Reshaping $|\psi\rangle$ between left subsystem $L = \{1,\dots,q\}$ and right subsystem $R = \{q+1,\dots,n\}$ as a $2^q \times 2^{n-q}$ matrix $\Psi = U \Sigma V^\dagger$ yields the **Schmidt decomposition**:

$$|\psi\rangle = \sum_{\alpha=1}^{r_q} \lambda_\alpha \, |\phi_\alpha^L\rangle \otimes |\phi_\alpha^R\rangle, \qquad \sum_{\alpha=1}^{r_q} \lambda_\alpha^2 = 1$$

Here $\{\lambda_\alpha > 0\}$ are the nonzero singular values and $\{|\phi_\alpha^L\rangle\}, \{|\phi_\alpha^R\rangle\}$ form orthonormal subsystem bases. The minimal exact MPS bond dimension across cut $q$ equals the **Schmidt rank** $r_q$. Because reduced state $\rho_L = \operatorname{Tr}_R(|\psi\rangle\langle\psi|)$ inherits eigenvalues $p_\alpha = \lambda_\alpha^2$, bipartite von Neumann entanglement entropy is strictly upper-bounded by $\chi$:

$$S(\rho_L) = -\sum_{\alpha=1}^{r_q} \lambda_\alpha^2 \log_2(\lambda_\alpha^2) \le \log_2 \chi$$

This single inequality separates classically easy quantum states from classically intractable dynamics via two competing scaling laws:

* **Area Law**: For local lattice Hamiltonians in spatial dimension $D$, ground states separated by a finite spectral gap (*gapped phases*) possess short-range correlations whose bipartition entropy grows strictly with the **boundary** size $|\partial L|$ rather than subsystem volume. In 1D chains, any cut boundary is a single link ($|\partial L| = O(1)$): **Hastings' Area-Law Theorem** (2007) rigorously proves $S(\rho_L) \le O(1)$ independent of chain length $n$, ensuring rapidly decaying Schmidt tails and polynomial MPS size $\chi = O(\text{poly}(1/\epsilon))$.
* **Volume Law**: Conversely, Haar-random wavefunctions, post-quench chaotic thermalization, Shor modular exponentiation, and deep 2D random circuits accumulate extensive entanglement proportional to subsystem **volume** ($S(\rho_L) \approx n/2$ bits across the center cut). Reaching $S \sim n/2$ forces exponential bond dimension $\chi \ge 2^{n/2}$, shattering MPS compression and delineating the entanglement engine required for beyond-classical quantum computation.


An instructive boundary case arises at **1D gapless quantum critical points** governed by conformal field theory (such as the critical transverse-field Ising chain at $h = J$), where entanglement entropy picks up a mild logarithmic correction $S(\rho_L) \approx \frac{c}{3}\log_2 \ell$ proportional to central charge $c$. Because required bond rank $\chi \sim \ell^{c/3}$ grows only polynomially with block length $\ell$, both finite-scaling MPS/DMRG and hierarchical **MERA** networks remain classically tractable right at criticality.
