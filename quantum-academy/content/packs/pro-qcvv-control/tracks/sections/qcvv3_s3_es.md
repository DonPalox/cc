Reportar únicamente fidelidades de pares aislados de 2 qubits oculta problemas de conectividad, *crosstalk* paralelo y latencia electrónica clásica. Por ello, los laboratorios y estándares de computación cuántica evalúan todo procesador mediante métricas holísticas ortogonales de **Calidad, Escala y Velocidad**:

* **Quantum Volume (QV)**: Definido originalmente por Cross et al. (2019), QV mide la capacidad computacional conjunta de fidelidad, conectividad, compilador y *crosstalk* ejecutando circuitos aleatorios cuadrados de anchura $m$ qubits y profundidad $m$ capas de unitarias aleatorias Haar $SU(4)$ emparejadas. Para cada instancia aleatoria se identifican clásicamente las cadenas de salida *pesadas* (**heavy outputs**, aquellas cuya probabilidad ideal excede la mediana $p_{\text{med}}$; idealmente $\approx 85\%$ vs. $50\%$ uniforme). Un procesador supera el nivel $m$ si la probabilidad pesada experimental media $h_m > 2/3$ con intervalo de confianza unilateral $>2\sigma$, reportando:

$$\text{QV} = 2^{m_{\max}}$$

Subir un solo qubit de $m=7$ ($\text{QV}=128$) a $m=8$ ($\text{QV}=256$) exige reducir el error efectivo por puerta aproximadamente a la mitad al duplicar el volumen espacio-temporal $m^2$. Sin embargo, al depender de simulaciones clásicas exactas de $2^m$ amplitudes, QV choca contra un muro computacional más allá de $m \approx 20\text{--}30$.

* **CLOPS (*Circuit Layer Operations Per Second*)**: Un procesador con QV alto puede resultar inútil para algoritmos variacionales o corrección de errores si tarda segundos entre disparos por compilación remota o reinicio térmico lento. **CLOPS** cronometra el rendimiento real de extremo a extremo ejecutando plantillas parametrizadas de circuitos QV actualizadas dinámicamente, contabilizando tiempo de transpilación, descarga al FPGA, tiempo de pulso, medición, latencia de *feedback* clásico y **reset activo** hasta iniciar el siguiente disparo.

* **Layer Fidelity (LF) y EPLG (*Error Per Layered Gate*)**: Para auditar chips de $n \ge 100$ qubits simultáneamente (escala *utility*), IBM propuso **Layer Fidelity** (McKay et al., 2023). Se elige una cadena unidimensional continua de $n$ qubits sobre el grafo de acoplamiento y se dividen sus $n-1$ aristas en dos capas paralelas disjuntas (pares par-impar e impar-par). En cada capa se ejecuta **Direct RB simultáneo** sobre todos los pares de 2 qubits en paralelo, capturando así todo el *crosstalk* espectral y clásico real durante operación densa. Multiplicando las fidelidades de proceso de las capas se obtiene la fidelidad de capa total $\text{LF}$ (por ejemplo $\text{LF} = 0.42$ en una cadena de $100$ qubits) y el error promedio geométrico por compuerta en capa:

$$\text{EPLG} = 1 - \text{LF}^{\frac{1}{n - 1}}$$

A diferencia del promedio de pares aislados, EPLG penaliza inmediatamente pares defectuosos (*bottlenecks*) y colisiones de vecinos en operación paralela real.
