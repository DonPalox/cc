Modern quantum information theory rests on a directional distinguishability measure between states $\rho$ and $\sigma$ called **quantum relative entropy** (Umegaki divergence):

$$D(\rho\|\sigma) = \operatorname{Tr}\!\left[\rho\left(\log_2\rho - \log_2\sigma\right)\right]$$

which is finite whenever $\operatorname{supp}(\rho) \subseteq \operatorname{supp}(\sigma)$ (and $+\infty$ otherwise). **Klein's inequality** proves $D(\rho\|\sigma) \ge 0$, vanishing if and only if $\rho = \sigma$. Although non-symmetric, $D(\rho\|\sigma)$ governs the optimal asymptotic hypothesis-testing error exponent via the Quantum Stein Lemma and unifies standard entropies: noting $I(A:B) = D(\rho_{AB} \| \rho_A \otimes \rho_B) \ge 0$ instantly establishes subadditivity $S(AB) \le S(A) + S(B)$.

The central theorem built atop relative entropy is **monotonicity under quantum operations**, universally called the **Data Processing Inequality (DPI)** (Lindblad, 1975): for every completely positive trace-preserving (**CPTP**) channel $\mathcal{E}$,

$$D\big(\mathcal{E}(\rho)\,\|\,\mathcal{E}(\sigma)\big) \le D(\rho\|\sigma)$$

No physically admissible transformation (including noise, measurements, classical post-processing, or discarding subsystems) can ever make two quantum states more distinguishable. Applying DPI directly with partial-trace channels to a tripartite state $\rho_{ABC}$ and $\sigma_{ABC} = \rho_A \otimes \rho_{BC}$ yields the celebrated **Strong Subadditivity (SSA)** inequality first proven by Lieb and Ruskai (1973):

$$S(ABC) + S(B) \le S(AB) + S(BC) \iff I(A:C|B) = S(AB) + S(BC) - S(B) - S(ABC) \ge 0$$

Equivalently, quantum conditional mutual information $I(A:C|B)$ is non-negative and conditioning on extra registers never raises conditional entropy ($S(A|BC) \le S(A|B)$). Moreover, whenever SSA is nearly saturated ($I(A:C|B) \approx 0$), a **Petz recovery channel** acting solely on $B$ approximately reconstructs the full tripartite state from its marginals, providing a key mathematical engine in quantum thermodynamics, decay-of-correlations proofs for tensor networks, and bulk-boundary reconstruction in holographic quantum error correction.
