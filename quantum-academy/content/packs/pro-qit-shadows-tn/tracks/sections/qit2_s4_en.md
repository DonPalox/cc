Suppose an optical link or quantum memory prepares one of two known candidate states $\rho_0$ (with prior $p_0$) or $\rho_1$ (with prior $p_1 = 1 - p_0$), and a receiver wants to guess the identity in a single shot using an arbitrary binary POVM $\{M_0, M_1 = I - M_0\}$. The average success probability expands directly as:

$$P_{\text{succ}} = p_0 \operatorname{Tr}(M_0 \rho_0) + p_1 \operatorname{Tr}((I - M_0)\rho_1) = p_1 + \operatorname{Tr}\!\left(M_0\,(p_0 \rho_0 - p_1 \rho_1)\right)$$

Define the weighted Hermitian difference operator $\Lambda = p_0 \rho_0 - p_1 \rho_1$ with spectral projectors $\Pi_+$ onto positive eigenvalues ($\lambda_i > 0$) and $\Pi_- = I - \Pi_+$ onto negative eigenvalues. Maximizing $\operatorname{Tr}(M_0 \Lambda)$ over $0 \le M_0 \le I$ selects $M_0^* = \Pi_+$ (**Helstrom's optimal projective measurement**). Combining $\operatorname{Tr}(\Lambda) = p_0 - p_1$ and $\operatorname{Tr}((\Pi_+ - \Pi_-)\Lambda) = \|\Lambda\|_1$ establishes the **Helstrom Bound** (Helstrom, 1976), the ultimate physical limit of single-shot binary state discrimination:

$$P_{\text{succ}}^{\max} = \frac{1}{2}\left(1 + \|p_0 \rho_0 - p_1 \rho_1\|_1\right)$$

For equal priors ($p_0 = p_1 = 1/2$), Helstrom's bound simplifies directly to $P_{\text{succ}}^{\max} = \frac{1}{2}\big(1 + D(\rho_0, \rho_1)\big)$. Moreover, for two equiprobable pure states $|\psi_0\rangle$ and $|\psi_1\rangle$, substituting exact pure-state trace distance gives:

$$P_{\text{succ}}^{\max} = \frac{1}{2}\left(1 + \sqrt{1 - |\langle\psi_0|\psi_1\rangle|^2}\right)$$

For the canonical pair $|0\rangle$ and $|+\rangle$ ($|\langle 0|+\rangle|^2 = 0.5$), no measurement device allowed by quantum mechanics can exceed $\frac{1}{2}(1 + 1/\sqrt{2}) \approx 85.36\%$ single-shot accuracy. In optical quantum engineering, classical homodyne detection falls short of Helstrom for weak coherent states, whereas real-time displacement-plus-photon-counting feedback (**Dolinar receiver**) saturates Helstrom exactly, setting benchmarks for deep-space optical communications and eavesdropping bounds in QKD.


Helstrom minimum-error discrimination contrasts cleanly with **unambiguous state discrimination** (the Ivanovic–Dieks–Peres limit): by adding a third inconclusive outcome, a three-element POVM eliminates misidentification errors completely at the price of declaring an inconclusive result with minimum probability $|\langle\psi_0|\psi_1\rangle|$ for equal-prior pure states, providing an operational primitive in optical key distribution and covert quantum sensing.
 Balancing trace distance, Uhlmann fidelity, diamond-norm worst-case sensitivity, and Helstrom limits ensures engineering specifications capture coherent hardware imperfections accurately before full logical fault tolerance is engaged.
