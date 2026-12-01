Standard Process Tomography suffers from fatal circularity: characterizing gate $G$ assumes ideal preparation of $\{|0\rangle, |1\rangle, |+\rangle, |+i\rangle\}$ and noise-free Pauli basis rotations, yet those very preparations and measurements rely on imperfect native hardware gates. QPT consequently mixes SPAM errors directly into reconstructed gate matrices.

**Gate Set Tomography (GST)** (Blume-Kohout, Nielsen et al., Sandia) eliminates SPAM assumptions completely by **jointly and self-consistently reconstructing the entire gate set** from scratch: the superoperator initial state $|\rho_0\rangle\rangle$, measurement effect $\langle\langle E|$, and every PTM matrix $\{G_1, \dots, G_K\}$ in a native generating set (e.g., `{idle, Gx90, Gy90}`). Every experiment measures probabilities of linear superoperator chains:

$$p_{i,j,k}(L) = \langle\langle E_j \,|\, G_{f_{\text{meas}}, j} \, G_{\text{germ}, k}^L \, G_{f_{\text{prep}}, i} \,|\, \rho_0 \rangle\rangle$$

Two circuit constructs give GST extraordinary diagnostic precision against tiny coherent errors ($\sim 10^{-4}$) buried beneath shot noise:
* **Fiducials**: short preparation and measurement gate sequences forming an informationally complete set of probe states and observables without ever assuming they are ideal.
* **$L$-repeated Germs**: specially chosen short gate sequences $g_k$ repeated $L = 1, 2, 4, 8, \dots, 64$ times so every error direction (over-rotation, axis tilt, detuning) is **coherently amplified** linearly with depth $L$, achieving **Heisenberg-like $O(1/L)$ sensitivity** above the SPAM floor.

A central conceptual subtlety of GST is **gauge freedom**. Applying any invertible similarity transform $M$ simultaneously as $G_k \mapsto M^{-1} G_k M$, $|\rho_0\rangle\rangle \mapsto M^{-1}|\rho_0\rangle\rangle$, and $\langle\langle E| \mapsto \langle\langle E| M$ cancels every adjacent $M M^{-1} = I$ inside traces, leaving **all measurable probabilities identically unchanged**. Observable frequencies only specify a gate set up to similarity gauge; before reporting gate fidelity or axis errors relative to target unitaries $\{G_k^{\text{ideal}}\}$, GST runs **gauge optimization** to choose the transformation $M$ bringing the entire gate set closest to ideal targets without changing any predicted probabilities.


Because GST separates coherent Hamiltonian errors (axis misalignment, $ZZ$ coupling) from stochastic Pauli decoherence across increasing germ depths $L$, engineers use open-source toolchains such as `pyGSTi` to diagnose subtle phase-drift bugs that single-parameter Randomized Benchmarking averages away completely.
