Because inserting any invertible matrix pair $G G^{-1}$ across an internal bond leaves the global MPS wavefunction unchanged, MPS tensors enjoy gauge freedom. Bringing an MPS into **mixed-canonical form** centered at site $q_0$ imposes left-isometric constraints ($\sum_s A^{[q]s\dagger} A^{[q]s} = I$) for $q < q_0$ and right-isometric constraints ($\sum_s B^{[q]s} B^{[q]s\dagger} = I$) for $q > q_0$ via sequential QR/SVD sweeps. When centered in mixed-canonical gauge, environment contractions collapse to exact identities, allowing the **Eckart–Young theorem** to guarantee that retaining only the $\chi$ largest Schmidt singular values at the active bond yields the provably optimal $L_2$ compression globally:

$$\min_{\operatorname{rank}\le \chi} \left\|\,|\psi\rangle - |\psi_\chi\rangle\,\right\|_2^2 = \sum_{\alpha > \chi} \lambda_\alpha^2$$

Two workhorse algorithms harness mixed-canonical forms across physics and quantum circuit emulation:

* **TEBD (*Time-Evolving Block Decimation*, Vidal 2004)**: To simulate 1D quantum circuits or real-time Hamiltonian evolution $e^{-iHt}$ with nearest-neighbor terms, TEBD decomposes dynamics via **Suzuki–Trotter** steps into brickwall layers of 2-qubit gates $U_{q,q+1}$. At each gate, adjacent tensors $(A^{[q]}, B^{[q+1]})$ are contracted with $U_{q,q+1}$ into a 2-site tensor, decomposed via SVD, truncated back to $\chi$ keeping exact discarded weight telemetry, and swept across the chain at cost $O(d^3 \chi^3)$ per gate.

* **DMRG (*Density Matrix Renormalization Group*)**: For static ground states of local 1D or narrow-cylinder Hamiltonians to $10^{-10}$ accuracy, DMRG represents $H$ cleanly as a compact **Matrix Product Operator (MPO)** of rank-4 tensors, then sweeps left and right optimizing two adjacent sites at a time via local Lanczos/Davidson eigensolvers over the effective environment Hamiltonian.


When simulating quantum circuits containing non-nearest-neighbor gates via 1D TEBD, compilers weave dynamic chains of logical `SWAP` contractions into the canonical sweep, bringing distant sites adjacent temporarily before swapping indices back. Tracking cumulative discarded singular weight across every `SWAP` and entangling SVD furnishes a rigorous lower bound on simulation fidelity.
