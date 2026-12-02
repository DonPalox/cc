Si preparamos un qubit en $|0\rangle$, ejecutamos una compuerta `X` y medimos $|1\rangle$ con un $98\%$ de acierto, ese número aislado es engañoso: resulta imposible distinguir si el error de $2\%$ proviene de la compuerta `X` o de la preparación inicial y lectura del resonador (**SPAM**, *State Preparation and Measurement*, típicamente entre $1\%$ y $3\%$ en chips superconductores y atómicos). Además, si simplemente repetimos `X` cien veces, errores coherentes sistemáticos de rotación ($\pi + \epsilon$) o de eje pueden amplificarse o cancelarse artificialmente sin reflejar el desempeño promedio sobre algoritmos arbitrarios.

**Randomized Benchmarking (RB)** resuelve simultáneamente el sesgo SPAM y la dependencia de estado ejecutando secuencias aleatorias de longitud variable $m$. En cada secuencia, se muestrean uniformemente e independientemente $m$ compuertas $C_1, C_2, \dots, C_m$ del **grupo de Clifford de $n$ qubits** $\mathcal{C}_n$ (generado por `H`, `S` y `CNOT`; $|\mathcal{C}_1| = 24$ y $|\mathcal{C}_2| = 11\,520$ salvo fase global), seguidas por la única compuerta inversa exacta $C_{m+1} = (C_m \cdots C_2 C_1)^{-1} \in \mathcal{C}_n$ calculada eficientemente en tiempo polinomial gracias al teorema de Gottesman-Knill. Idealmente, el circuito completo equivale exactamente a la identidad $I$ y devuelve siempre el estado inicial $|0^{\otimes n}\rangle$.

¿Por qué elegir precisamente el grupo de Clifford? Porque $\mathcal{C}_n$ forma un **2-diseño unitario** exacto sobre $U(2^n)$: los dos primeros momentos estadísticos del promedio discreto sobre $C \in \mathcal{C}_n$ coinciden con la medida uniforme continua de Haar sobre todo el grupo unitario. Por el **lema de Schur** aplicado a la representación conjugada $C^\dagger \mathcal{E}(C \rho C^\dagger) C$ (técnica conocida como *twirling*), promediar un canal de error arbitrario $\mathcal{E}$ (ya sea coherente, de amplitud o de desfasaje) sobre $\mathcal{C}_n$ borra toda dirección privilegiada y lo proyecta exactamente en un **canal depolarizante isotrópico** de un solo parámetro escalar $p \in [0, 1]$:

$$\mathcal{E}_{\text{twirled}}(\rho) = p\,\rho + (1 - p)\frac{I}{d}, \qquad d = 2^n$$

Al encadenar $m$ capas bajo ruido Markoviano e independiente de la compuerta, el canal se eleva a la potencia $m$: $\mathcal{E}_{\text{twirled}}^m(\rho_0) = p^m \rho_0 + (1 - p^m)\frac{I}{d}$. Incorporando las imperfecciones arbitrarias de preparación $\rho_0 \approx |0\rangle\langle 0|$ y POVM de medición $E_0 \approx |0\rangle\langle 0|$, la **probabilidad promedio de supervivencia** obedece un decaimiento exponencial limpio:

$$F(m) = A\,p^m + B$$

donde los errores SPAM quedan completamente absorbidos en las constantes de ordenada $A = \operatorname{Tr}[E_0 \mathcal{E}_{\text{SPAM}}(\rho_0 - I/d)]$ y $B = \operatorname{Tr}[E_0 (I/d)] \approx 1/d$. La pendiente en escala semilogarítmica aísla sin sesgo SPAM la tasa depolarizante $p$, de la cual se obtiene el **Error Por Clifford (EPC)** estándar:

$$r_{\text{EPC}} = \frac{d - 1}{d}(1 - p) = 1 - F_{\text{avg}}(\mathcal{E}_{\text{twirled}})$$

Para 1 qubit ($d = 2$), $r_{\text{EPC}} = \frac{1-p}{2}$; para 2 qubits ($d = 4$), $r_{\text{EPC}} = \frac{3}{4}(1-p)$. Como cada Clifford de 1 qubit se compila en promedio con $\sim 1.5$ pulsos `SX`, suele reportarse además el error por compuerta primitiva dividiendo por el número medio de pulsos físicos.
