La metrología cuántica estudia cómo explotar la coherencia y el entrelazamiento para medir parámetros físicos continuos $\theta$ (campos magnéticos en magnetómetros NV, frecuencias en relojes atómicos ópticos o desplazamientos de fase en interferometría) con precisión superior al límite estadístico clásico. Supongamos que un parámetro desconocido $\theta$ se imprime sobre un registro de $N$ sondas cuánticas mediante la evolución unitaria $U(\theta) = \exp(-i\theta H)$, donde el generador total aditivo sobre los $N$ sensores viene dado por $H = \frac{1}{2}\sum_{i=1}^N Z_i$.

Tras preparar el estado sonda $|\psi\rangle$, evolucionarlo a $|\psi_\theta\rangle = U(\theta)|\psi\rangle$, medir un POVM óptimo y repetir el experimento $\nu$ veces independientes, cualquier estimador insesgado $\hat{\theta}$ obedece la **Cota Cuántica de Cramér–Rao (QCRB)**, el teorema fundamental que acota inferiormente la desviación estándar alcanzable en términos de la **Información Cuántica de Fisher (QFI)** $F_Q(\rho_\theta)$:

$$\Delta\theta \ge \frac{1}{\sqrt{\nu \, F_Q(\rho_\theta)}}$$

Para un estado puro inicial $|\psi\rangle$ evolucionado bajo un generador hermítico independiente de $\theta$, la QFI adquiere una forma geométrica notablemente simple igual a cuatro veces la varianza cuántica del generador $H$:

$$F_Q(|\psi\rangle, H) = 4\,\operatorname{Var}_{|\psi\rangle}(H) = 4\left(\langle\psi| H^2 |\psi\rangle - \langle\psi| H |\psi\rangle^2\right)$$

Comparemos ahora dos estrategias físicas concretas usando esta fórmula exacta:

* **Sondas separables no entrelazadas ($|\psi_{\text{sep}}\rangle = |+\rangle^{\otimes N}$)**: Como cada sensor evoluciona independientemente bajo $\frac{1}{2}Z_i$ con $\langle Z_i \rangle = 0$ y $\operatorname{Var}(\frac{1}{2}Z_i) = \frac{1}{4}$, y las varianzas de observables en subsistemas independientes se suman linealmente ($\operatorname{Cov}(Z_i, Z_j)=0$ para $i\neq j$), obtenemos $\operatorname{Var}(H) = N/4$ y por tanto **$F_Q = N$**. Al sustituir en la QCRB resulta el **Límite Cuántico Estándar (SQL)**:

$$\Delta\theta_{\text{SQL}} = \frac{1}{\sqrt{\nu \, N}}$$

* **Estado máximamente entrelazado GHZ ($|\text{GHZ}_N\rangle = \frac{1}{\sqrt{2}}(|0\rangle^{\otimes N} + |1\rangle^{\otimes N})$)**: Bajo $U(\theta)$, las dos ramas extremas acumulan fases opuestas $+N\theta/2$ y $-N\theta/2$, generando una fase relativa $N\theta$ (estado de Schrödinger efectivo $|0\rangle^{\otimes N} + e^{iN\theta}|1\rangle^{\otimes N}$). Como los autovalores de $H$ sobre esas ramas son exactamente $\pm N/2$ con peso $1/2$, resulta $\langle H \rangle = 0$ y $\langle H^2 \rangle = N^2/4$. Por tanto **$F_Q(|\text{GHZ}_N\rangle, H) = N^2$**, saturando el **Límite de Heisenberg**:

$$\Delta\theta_{\text{Heis}} = \frac{1}{\sqrt{\nu}\, N}$$

Pasar de $1/\sqrt{N}$ a $1/N$ representa una ganancia cuadrática: con $N = 100$ átomos entrelazados, $\Delta\theta$ mejora un factor $10\times$, lo que reduce el tiempo total de integración requerido $\nu$ para alcanzar la misma precisión en un factor **100×**.
