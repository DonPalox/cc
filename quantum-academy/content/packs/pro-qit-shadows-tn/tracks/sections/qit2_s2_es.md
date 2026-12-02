¿Cómo cuantificamos rigurosamente la cercanía entre dos estados cuánticos $\rho$ y $\sigma$? Existen dos métricas fundamentales con significados complementarios, algebraicos y operacionales distintos:

La **Distancia de Traza** se define mediante la norma de traza $L_1$ (suma de valores singulares $\|A\|_1 = \operatorname{Tr}\sqrt{A^\dagger A}$):

$$D(\rho, \sigma) = \frac{1}{2}\|\rho - \sigma\|_1 = \frac{1}{2}\sum_i |\mu_i| \in [0, 1]$$

donde $\{\mu_i\}$ son los autovalores reales de la matriz hermítica $\rho - \sigma$. Su significado operacional resulta inmediato gracias al principio variacional sobre mediciones: $D(\rho, \sigma) = \max_{0 \le M \le I} |\operatorname{Tr}(M(\rho - \sigma))|$. Es exactamente la mayor ventaja de probabilidad que cualquier experimento POVM concebible puede observar entre $\rho$ y $\sigma$, por lo que es contractiva bajo todo canal CPTP ($D(\mathcal{E}(\rho), \mathcal{E}(\sigma)) \le D(\rho, \sigma)$) y encadena errores acumulados mediante desigualdad triangular en algoritmos profundos. Para estados de 1 qubit con vectores de Bloch $\vec{r}$ y $\vec{s}$, coincide con la mitad de la distancia euclidiana $D = \frac{1}{2}\|\vec{r} - \vec{s}\|_2$.

La **Fidelidad de Uhlmann–Jozsa** generaliza el solapamiento puro $|\langle\psi|\phi\rangle|^2$ a operadores densidad arbitrarios:

$$F(\rho, \sigma) = \left(\operatorname{Tr}\sqrt{\sqrt{\rho}\,\sigma\,\sqrt{\rho}}\right)^2 \in [0, 1]$$

Aunque no es una métrica directa (pero $\arccos\sqrt{F}$ sí induce la métrica angular de Bures), $F(\rho, \sigma)$ posee la propiedad geométrica notable del **Teorema de Uhlmann**: equivale al máximo solapamiento puro $|\langle\psi_\rho|\psi_\sigma\rangle|^2$ sobre todas las purificaciones posibles de $\rho$ y $\sigma$. En QCVV debe tenerse cuidado porque algunos autores definen la raíz $\sqrt{F}$ como fidelidad mientras otros usan $F$ cuadrática; aquí y en Qiskit se emplea $F(\rho, \sigma) \in [0, 1]$ igual a $|\langle\psi|\phi\rangle|^2$ para estados puros.

Ambas cantidades quedan ligadas universalmente para cualquier par de estados por las **desigualdades de Fuchs–van de Graaf**:

$$1 - \sqrt{F(\rho, \sigma)} \le D(\rho, \sigma) \le \sqrt{1 - F(\rho, \sigma)}$$

Cuando $\rho$ y $\sigma$ son ambos estados puros, la cota superior se satura exactamente como igualdad: $D(|\psi\rangle, |\phi\rangle) = \sqrt{1 - |\langle\psi|\phi\rangle|^2}$. Además, estas cotas aseguran que dos estados con alta fidelidad $F = 1 - \delta$ jamás difieran en probabilidades observables en más de $\sqrt{\delta}$, base directa para certificar precisión en compilación y simulación variacional.


En flujos de compilación aproximada (*approximate quantum compilation*), las desigualdades de Fuchs–van de Graaf justifican el estándar práctico de optimización: garantizar una fidelidad objetivo $F \ge 1 - 10^{-4}$ acota automáticamente cualquier desviación de probabilidad medible en circuito final por debajo de $D \le 10^{-2}$, mientras que la aditividad cuadrática de ángulos de Bures controla la propagación de errores coherentes cuando se encadenan decenas de bloques compilados.
