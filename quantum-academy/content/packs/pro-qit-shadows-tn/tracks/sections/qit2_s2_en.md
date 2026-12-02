Quantifying how close two quantum states $\rho$ and $\sigma$ sit in Hilbert space centers on two fundamental measures with complementary operational and geometric roles:

**Trace Distance** uses the Schatten 1-norm (sum of singular values $\|A\|_1 = \operatorname{Tr}\sqrt{A^\dagger A}$):

$$D(\rho, \sigma) = \frac{1}{2}\|\rho - \sigma\|_1 = \frac{1}{2}\sum_i |\mu_i| \in [0, 1]$$

where $\{\mu_i\}$ are the eigenvalues of Hermitian traceless difference $\rho - \sigma$. Operationally, $D(\rho, \sigma) = \max_{0 \le M \le I} |\operatorname{Tr}(M(\rho - \sigma))|$ equals the absolute largest measurement probability difference attainable by any POVM. Consequently, trace distance contracts monotonically under every CPTP channel ($D(\mathcal{E}(\rho), \mathcal{E}(\sigma)) \le D(\rho, \sigma)$) and obeys the triangle inequality cleanly across multi-gate circuit error budgets. For single qubits with Bloch vectors $\vec{r}$ and $\vec{s}$, it simplifies geometrically to half their Euclidean distance $\frac{1}{2}\|\vec{r}-\vec{s}\|_2$.

**Uhlmann–Jozsa Fidelity** generalizes pure-state overlap $|\langle\psi|\phi\rangle|^2$ to arbitrary mixed states:

$$F(\rho, \sigma) = \left(\operatorname{Tr}\sqrt{\sqrt{\rho}\,\sigma\,\sqrt{\rho}}\right)^2 \in [0, 1]$$

Although $F$ itself is not a triangle-inequality metric (whereas Bures angle $\arccos\sqrt{F}$ is), **Uhlmann's theorem** identifies $F(\rho, \sigma)$ with the maximal pure-state overlap $|\langle\psi_\rho|\psi_\sigma\rangle|^2$ across all purifications of $\rho$ and $\sigma$. Caution is needed across literature because some textbooks denote $\sqrt{F}$ as fidelity; here (matching Qiskit and standard engineering references) we adopt the squared convention $F(|\psi\rangle, |\phi\rangle) = |\langle\psi|\phi\rangle|^2$.

Trace distance and Uhlmann fidelity are universally interlocked by the **Fuchs–van de Graaf inequalities**:

$$1 - \sqrt{F(\rho, \sigma)} \le D(\rho, \sigma) \le \sqrt{1 - F(\rho, \sigma)}$$

For two pure states, the upper bound turns into an exact identity: $D(|\psi\rangle, |\phi\rangle) = \sqrt{1 - |\langle\psi|\phi\rangle|^2}$. Crucially, whenever circuit verification guarantees $F \ge 1 - \delta$, any downstream observable discrepancy is bounded strictly by $\sqrt{\delta}$, justifying approximate state compilation and tensor-network compression.


In approximate quantum compilation workflows, Fuchs–van de Graaf translates gate synthesis tolerances directly into observable error guarantees: certifying target fidelity $F \ge 1 - 10^{-4}$ caps worst-case POVM measurement shifts across all possible bases strictly below $D \le 10^{-2}$. Meanwhile, the Bures metric $\sqrt{2(1 - \sqrt{F})}$ provides a true triangle-inequality distance when accumulating approximate compiler errors across multi-qubit circuit layers.
