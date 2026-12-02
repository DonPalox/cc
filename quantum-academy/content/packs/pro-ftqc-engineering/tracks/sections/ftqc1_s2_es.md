Una vez conocido el número de qubits lógicos algorítmicos $N_{\text{algo}}$ y la profundidad total en ciclos lógicos $C_L$ necesarios para completar el algoritmo, el siguiente paso de QRE consiste en dimensionar la distancia de código $d$ que protege cada operación frente al ruido físico de las compuertas. Consideremos el **Surface Code rotado** estándar con parámetros $[[d^2, 1, d]]$: cada parche lógico contiene $d^2$ qubits físicos de datos dispuestos en una retícula bidimensional y $d^2 - 1$ qubits ancilla intercalados para extraer síndromes de estabilizadores $X$ y $Z$ en paralelo. Por simplicidad contable, un parche lógico individual ocupa:

$$Q_{\text{patch}}(d) = 2d^2 - 1 \approx 2d^2 \text{ qubits físicos}$$

Sin embargo, los qubits lógicos no pueden permanecer aislados en memoria: deben interactuar mediante puertas lógicas de dos qubits (`CNOT`, mediciones conjuntas $XX$ o $ZZ$) ejecutadas por **Lattice Surgery**, es decir, fusionando y dividiendo los bordes de parches adyacentes a través de canales auxiliares de enrutamiento. Dependiendo del diseño de planta (*floorplan*) de la arquitectura, entre un modelo compacto con pasillos compartidos y uno rápido paralelo, los carriles de encaminamiento añaden aproximadamente un factor $1.5\times$ a $2\times$ al área algorítmica. Un presupuesto conservador estándar toma $Q_{\text{algo}} \approx 1.5 \, N_{\text{algo}} \cdot 2d^2 = 3\, N_{\text{algo}} d^2$.

Para fijar el valor entero impar mínimo de $d$, evaluamos el **volumen espacio-temporal lógico** $V_{\text{ST}} = N_L \cdot C_L$, que contabiliza cuántas celdas unidad de parche-por-ciclo deben sobrevivir sin error lógico durante toda la ejecución. Si el presupuesto asignado a errores de QEC es $\varepsilon_{\text{QEC}}$, cada unidad espacio-temporal exige una probabilidad de fallo lógico por ciclo acotada por:

$$\varepsilon_L(d) \le \frac{\varepsilon_{\text{QEC}}}{V_{\text{ST}}} = \frac{\varepsilon_{\text{QEC}}}{N_L \cdot C_L}$$

Bajo ruido de circuito despolarizante con tasa de error físico de puerta de dos qubits $p_{\text{phys}}$ y umbral efectivo del código $p_{\text{th}} \approx 10^{-2}$ (alrededor de $1\%$ para el Surface Code rotado con decodificación MWPM), la tasa de error lógico por ronda o ciclo de distancia $d$ sigue la ley exponencial asintótica calibrada numéricamente por Fowler et al. y Beverland et al.:

$$\varepsilon_L(d) \approx 0.1 \left(\frac{p_{\text{phys}}}{p_{\text{th}}}\right)^{\frac{d+1}{2}}$$

Tomando logaritmos, obtenemos inmediatamente el escalado de la distancia necesaria con el tamaño del algoritmo: como $(d+1)/2$ aparece en el exponente y $V_{\text{ST}}$ crece como $10^{10}$–$10^{13}$, $d$ crece solo logarítmicamente con el volumen del cálculo! Para un procesador superconductor típico con $p_{\text{phys}} = 10^{-3}$ ($10\times$ por debajo del umbral), cada incremento de $+2$ en $d$ suprime el error lógico por un factor adicional de $10\times$. En aplicaciones industriales como FeMoCo ($V_{\text{ST}} \sim 10^{12}$), esto fija distancias características entre $d = 21$ y $d = 29$.

Finalmente, la protección temporal impone una restricción ineludible en la velocidad de reloj. Como las propias mediciones físicas de los qubits ancilla tienen errores de lectura, una sola ronda de extracción de síndrome no basta para distinguir un fallo de datos de un fallo de medición. Mantener distancia $d$ frente a cadenas de error en la dirección temporal exige **$d$ rondas consecutivas de síndrome por cada ciclo lógico** de Lattice Surgery:

$$t_{\text{logical}} = d \cdot t_{\text{cycle}}$$

Con ciclos de extracción física de $t_{\text{cycle}} \approx 1\,\mu\text{s}$ en qubits superconductores y $d = 25$, el tiempo de reloj lógico resulta ser $t_{\text{logical}} = 25\,\mu\text{s}$, equivalente a una frecuencia de reloj lógica de apenas **40 kHz**.
