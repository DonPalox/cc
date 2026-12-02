Sample complexity and hardware circuit overhead depend directly on the chosen unitary ensemble $\mathcal{U}$, creating two canonical shadow families trading gate depth for observable structure:

* **Random Pauli Shadows (Single-Qubit Basis Rotations)**: Every qubit $j \in \{1,\dots,n\}$ independently receives a uniform basis rotation into $X, Y$, or $Z$ ($U = \bigotimes_{j=1}^n U_j$ with $U_j \in \{H, HS^\dagger, I\}$). Because measurements factorize across qubits, the channel decomposes as $\mathcal{M} = \mathcal{M}_1^{\otimes n}$, where the single-qubit map acts depolarizingly as $\mathcal{M}_1(\sigma) = \frac{\sigma + \operatorname{Tr}(\sigma)I}{3}$. Its exact inverse $\mathcal{M}_1^{-1}(X) = 3X - \operatorname{Tr}(X)I$ yields a compact product-form classical shadow requiring zero two-qubit entangling gates:

$$\hat{\rho} = \bigotimes_{j=1}^n \left(3 U_j^\dagger |\hat{b}_j\rangle\langle \hat{b}_j| U_j - I\right)$$

For a weight-$k$ Pauli string $P$, the snapshot returns $0$ unless every support qubit matched $P$'s basis (probability $3^{-k}$), in which case it returns $\pm 3^k$, capping variance at $3^k$ (and $\le 4^k \|O\|_\infty^2$ for arbitrary $k$-local operators). Estimating $M$ local observables within precision $\epsilon$ therefore needs just $N = O(4^k \log M / \epsilon^2)$ shots, **completely independent of system size $n$**.

* **Random Clifford Shadows (Global $n$-Qubit Ensemble $U \in \mathcal{C}_n$)**: Drawing $U$ globally from the $n$-qubit Clifford group leverages the fact that $\mathcal{C}_n$ is an exact **unitary 3-design**. The channel depolarizes globally by $1/(2^n + 1)$, giving the stabilizer-trackable shadow:

$$\hat{\rho} = (2^n + 1)\, U^\dagger |\hat{b}\rangle\langle \hat{b}| U - I, \qquad \operatorname{Var}(\operatorname{Tr}(O\hat{\rho})) \le 3\operatorname{Tr}(O^2)$$

Crucially, variance is governed strictly by Hilbert–Schmidt norm $\operatorname{Tr}(O^2)$ regardless of Pauli weight $k$! Global Clifford shadows therefore measure pure-state fidelities $O = |\psi\rangle\langle\psi|$ ($\operatorname{Tr}(O^2)=1$) in $O(\log M/\epsilon^2)$ shots, where local Pauli shadows fail exponentially with $3^n$ variance.


Crucially, Gottesman–Knill stabilizer simulation ensures that even though global Clifford shadows act across all $n$ qubits, computing overlaps $\operatorname{Tr}(|\psi\rangle\langle\psi|\,\hat{\rho}_i)$ against stabilizer or low-rank target states executes in polynomial classical time $O(n^2)$ using binary tableau arithmetic, never instantiating $2^n \times 2^n$ matrices in memory.
