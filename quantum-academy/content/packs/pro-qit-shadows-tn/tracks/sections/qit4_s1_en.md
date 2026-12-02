A generic $n$-qubit quantum state $|\psi\rangle = \sum_{s_1,\dots,s_n=0}^{1} c_{s_1 s_2 \dots s_n} |s_1 s_2 \dots s_n\rangle$ is a rank-$n$ tensor carrying $2^n$ complex amplitudes. By $n = 45$ qubits, double-precision storage exceeds $500\,\text{TB}$, hitting an insurmountable classical memory wall for exact statevector simulation. Fortunately, ground states of local physical Hamiltonians and shallow quantum circuits populate only an exponentially tiny, structured manifold inside Hilbert space.

**Tensor networks** visualize and manipulate this structure through **Penrose graphical notation**: each tensor is drawn as a node with open legs representing indices, and joining two legs denotes index contraction (generalized matrix multiplication). The foundational one-dimensional ansatz is the **Matrix Product State (MPS)**, also known in numerical linear algebra as the *Tensor Train*, which factors the monolithic $2^n$-entry coefficient tensor into a 1D chain of $n$ rank-3 local tensors:

$$c_{s_1 s_2 \dots s_n} = \sum_{\alpha_1=1}^{\chi_1}\cdots\sum_{\alpha_{n-1}=1}^{\chi_{n-1}} A^{[1]\,s_1}_{1,\alpha_1} \, A^{[2]\,s_2}_{\alpha_1,\alpha_2} \cdots A^{[n]\,s_n}_{\alpha_{n-1},1}$$

Here physical leg $s_q \in \{0,\dots,d-1\}$ ($d = 2$ for qubits) indexes local Hilbert basis states, while virtual indices $\alpha_q \in \{1,\dots,\chi_q\}$ link neighbors across **bonds** of maximum **bond dimension** $\chi = \max_q \chi_q$. Under open boundary conditions the end bonds carry dimension $1$, so interior tensors hold at most $(\chi, d, \chi)$ entries, compressing storage from $O(d^n)$ down to:

$$\text{Mem}_{\text{MPS}} \le n \cdot d \cdot \chi^2 = O(n\,d\,\chi^2)$$

At $\chi = 1$, MPS reproduces every separable product state identically. At $\chi = 2$, it encodes $1000$-qubit GHZ superpositions $(|0^{\otimes n}\rangle + |1^{\otimes n}\rangle)/\sqrt{2}$, W states, and 1D cluster resource states **without approximation**. Whenever $\chi$ stays bounded, norm inner products $\langle\psi|\psi\rangle$, local expectation values $\langle O_j\rangle$, and exact bitstring sampling execute classically in $O(n\,\chi^3)$ time.


Additionally, MPS decompositions bridge directly back into quantum circuit compilation: any canonical MPS with bond dimension $\chi$ maps sequentially into a linear staircase of unitary blocks acting on $\lceil \log_2 \chi \rceil + 1$ contiguous qubits, enabling hardware teams to load DMRG ground states onto real quantum processors before executing non-equilibrium quenches beyond classical reach.
