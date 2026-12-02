To characterize a full noisy operation $\mathcal{E}(\rho) = \sum_k K_k \rho K_k^\dagger$, **Quantum Process Tomography (QPT)** prepares an informationally complete input ensemble (e.g., product eigenstates $\{|0\rangle, |1\rangle, |+\rangle, |+i\rangle\}^{\otimes n}$), applies the gate, and performs QST on every output state. While Kraus operators $\{K_k\}$ or the complex $\chi$-matrix represent $\mathcal{E}$ over $SU(d)$, control engineers prefer the real-valued **Pauli Transfer Matrix (PTM)** $R \in \mathbb{R}^{4^n \times 4^n}$:

$$R_{ij} = \frac{1}{d}\operatorname{Tr}\!\left(P_i\,\mathcal{E}(P_j)\right), \qquad d = 2^n, \quad P_i, P_j \in \{I, X, Y, Z\}^{\otimes n}$$

Ordering $P_0 = I^{\otimes n}$ first, Hermiticity ensures every entry $R_{ij}$ is real. Acting on generalized Bloch vectors $r_j = \operatorname{Tr}(P_j \rho)$, channel evolution becomes linear multiplication $\vec{r}_{\text{out}} = R\,\vec{r}_{\text{in}}$, and sequential gate composition becomes ordinary matrix multiplication:

$$R(\mathcal{E}_2 \circ \mathcal{E}_1) = R(\mathcal{E}_2)\, R(\mathcal{E}_1)$$

Physical properties are immediately readable from the border entries of $R$. Trace preservation (**TP**, $\operatorname{Tr}(\mathcal{E}(P_j)) = \operatorname{Tr}(P_j)$) locks the **first row** to $R_{0,j} = \delta_{0,j} = [1, 0, \dots, 0]$. A **unital** channel ($\mathcal{E}(I) = I$, including depolarizing, dephasing, and Pauli errors) locks the **first column** to $R_{i,0} = \delta_{i,0} = [1, 0, \dots, 0]^T$, leaving the maximally mixed state fixed. Conversely, non-unital **amplitude damping** ($T_1$ relaxation at rate $\gamma$) drifts populations toward $|0\rangle$, producing a non-zero $R_{3,0} = +\gamma$ entry ($\mathcal{E}(I) = I + \gamma Z$).

Finally, verifying **complete positivity (CP)** (guaranteeing $\mathcal{E} \otimes I$ yields physical density matrices even on entangled ancilla inputs) requires mapping $R$ to its **Choi–Jamiołkowski matrix** $J(\mathcal{E}) = \frac{1}{d}\sum_{i,j} R_{ij}\, P_j^T \otimes P_i$ and enforcing $J(\mathcal{E}) \succeq 0$. Practical QPT therefore solves constrained MLE or SDP optimization directly over positive semidefinite trace-preserving Choi operators.


For control engineers debugging two-qubit gates, reading off the diagonal and off-diagonal blocks of $R$ directly distinguishes coherent over-rotation (which mixes Pauli axes asymmetrically via $SO(3)$ terms) from incoherent dephasing or amplitude decay shrinking the Bloch sphere uniformly toward zero or $|0\rangle$.
