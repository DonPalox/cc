¿Por qué el muestreo con sombras clásicas logra depender solo **logarítmicamente** del número enorme de observables $M$ (por ejemplo $M = 10^6$ términos hamiltonianos) cuando la desigualdad elemental de Chebyshev aplicada a la media aritmética ordinaria exige complejidad polinomial $O(M)$? La clave estadística es el estimador robusto **Mediana de Medias (*Median-of-Means*, MoM)**.

Para un presupuesto total de $N = K \cdot B$ snapshots independientes, particionamos aleatoriamente las sombras en $K$ bloques disjuntos de tamaño $B = N/K$. Dentro de cada bloque $k \in \{1,\dots,K\}$ calculamos el promedio muestral lineal $\bar{o}_k = \frac{1}{B}\sum_{i \in \text{bloque }k} \operatorname{Tr}(O \hat{\rho}_i)$, cuya varianza se reduce por $B$: $\operatorname{Var}(\bar{o}_k) \le \|O\|_{\text{shadow}}^2 / B$. Tomando después la mediana sobre los $K$ promedios de bloque:

$$\hat{o}_{\text{MoM}} = \operatorname{median}\!\left(\bar{o}_1, \bar{o}_2, \dots, \bar{o}_K\right)$$

Aunque $\operatorname{Tr}(O\hat{\rho}_i)$ puede presentar valores atípicos extremos (saltos de $\pm 3^k$), la mediana falla por más de $\epsilon$ únicamente si al menos la mitad ($K/2$) de los bloques fallan simultáneamente. Si $B \ge 4 \|O\|_{\text{shadow}}^2 / \epsilon^2$, Chebyshev asegura que cada bloque falla con probabilidad $\le 1/4$, y la cota de Chernoff binomial acota la probabilidad de fallo de la mediana exponencialmente como $\le e^{-K/8}$! Por *union bound* sobre los $M$ observables simultáneos, basta tomar $K = O(\log(M/\delta))$ bloques para garantizar simultáneamente error $\le \epsilon$ en los $M$ observables con probabilidad $\ge 1 - \delta$.

Más aún, Classical Shadows permite extraer propiedades **no lineales** de entrelazamiento, como la **pureza de Rényi-2** $\operatorname{Tr}(\rho_A^2)$ y la entropía de Rényi $S_2(\rho_A) = -\log_2 \operatorname{Tr}(\rho_A^2)$ de cualquier subsistema arbitrario $A \subset \{1,\dots,n\}$ elegido *después* de medir. Basta trazar $A^c$ en las sombras individuales ($\hat{\rho}_i^{(A)} = \operatorname{Tr}_{A^c}(\hat{\rho}_i)$) y evaluar una **U-estadística simétrica de segundo orden** promediando exclusivamente pares de disparos **distintos** $i < j$:

$$\widehat{\operatorname{Tr}(\rho_A^2)} = \frac{2}{N(N-1)}\sum_{1 \le i < j \le N} \operatorname{Tr}\!\left(\hat{\rho}_i^{(A)} \hat{\rho}_j^{(A)}\right)$$

Al ser $i \neq j$ muestras estadísticamente independientes, $\mathbb{E}[\operatorname{Tr}(\hat{\rho}_i^{(A)}\hat{\rho}_j^{(A)})] = \operatorname{Tr}(\mathbb{E}[\hat{\rho}_i^{(A)}]\mathbb{E}[\hat{\rho}_j^{(A)}]) = \operatorname{Tr}(\rho_A^2)$ sin sesgo alguno, convirtiendo las mediciones aleatorias locales en un termómetro experimental directo de entrelazamiento multi-qubit.


Esta arquitectura de sombras también alimenta algoritmos modernos de aprendizaje máquina cuántico-clásico (**Shadow Machine Learning**, Huang et al., *Science* 2022): dado un conjunto reducido de sombras experimentales de un estado desconocido $\rho(x)$ parametrizado por variables físicas $x$, regresión kernel o redes neuronales clásicas predicen fases topológicas y observables no lineales futuros con garantía teórica de muestra polinomial.
