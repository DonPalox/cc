La eficiencia muestral y facilidad de ejecución en hardware dependen directamente de la distribución unitaria $\mathcal{U}$ seleccionada, dando origen a dos familias canónicas complementarias:

* **Random Pauli Shadows (rotaciones locales de 1 qubit)**: Cada qubit $j \in \{1,\dots,n\}$ recibe una rotación aleatoria independiente hacia la base $X, Y$ o $Z$ ($U = U_1 \otimes \cdots \otimes U_n$ con $U_j \in \{H, HS^\dagger, I\}$). Como la distribución factoriza por qubit, el canal global es el producto tensorial $\mathcal{M} = \mathcal{M}_1^{\otimes n}$, donde en 1 qubit el canal depolariza la parte sin traza a $1/3$: $\mathcal{M}_1(\sigma) = \frac{\sigma + \operatorname{Tr}(\sigma)I}{3}$. Invertir cada factor resulta inmediato: $\mathcal{M}_1^{-1}(X) = 3X - \operatorname{Tr}(X)I$, produciendo sombras clásicas completamente factorizadas como producto tensorial de matrices $2\times 2$:

$$\hat{\rho} = \bigotimes_{j=1}^n \left(3 U_j^\dagger |\hat{b}_j\rangle\langle \hat{b}_j| U_j - I\right)$$

Para cualquier observable de Pauli $P$ de soporte no trivial (peso) $k$, si alguna base medida en su soporte no coincide con $P_j$, la contribución es cero; si todas coinciden (probabilidad $3^{-k}$), el estimador toma el valor $\pm 3^k$, lo que implica varianza $\le 3^k$ (y $\le 4^k \|O\|_\infty^2$ para observables $k$-locales generales vía norma sombra $\|O\|_{\text{shadow}}^2$). Así, predecir $M$ observables $k$-locales hasta error $\epsilon$ cuesta solo $N = O\!\left(\frac{4^k \log M}{\epsilon^2}\right)$ disparos, **¡totalmente independiente del número total de qubits $n$!** Además no emplea ni una compuerta de 2 qubits.

* **Random Clifford Shadows (unitarias globales $U \in \mathcal{C}_n$)**: En el extremo opuesto, muestrear $U$ uniformemente del grupo de Clifford de $n$ qubits aprovecha que $\mathcal{C}_n$ es un **3-diseño unitario** exacto. El canal $\mathcal{M}$ corresponde a depolarización global con factor $1/(2^n + 1)$, cuya inversa produce una sombra tipo estabilizador:

$$\hat{\rho} = (2^n + 1)\, U^\dagger |\hat{b}\rangle\langle \hat{b}| U - I, \qquad \operatorname{Var}(\operatorname{Tr}(O\hat{\rho})) \le 3\operatorname{Tr}(O^2)$$

Su varianza depende únicamente de la norma de Hilbert–Schmidt $\operatorname{Tr}(O^2)$ e ignora el peso $k$! Esto hace a Clifford Shadows exponencialmente superior para **fidelidades globales de estados puros** ($O = |\psi\rangle\langle\psi| \implies \operatorname{Tr}(O^2) = 1$, requiriendo $O(\log M / \epsilon^2)$ muestras), donde Pauli Shadows exigiría $3^n$ disparos exponenciales.


Gracias al teorema de Gottesman–Knill, aunque las unitarias globales $U_i$ de Clifford Shadows entrelazan todos los $n$ qubits, evaluar $\operatorname{Tr}(O\,\hat{\rho}_i)$ para observables estabilizadores o fidelidades contra estados Clifford/estabilizadores se reduce a cálculo binario en $\mathbb{F}_2$ de tiempo polinomial $O(n^2)$ sin reconstruir jamás matrices de tamaño $2^n \times 2^n$ en memoria.
