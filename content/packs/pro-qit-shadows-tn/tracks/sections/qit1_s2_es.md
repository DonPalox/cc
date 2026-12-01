La arquitectura moderna de la teoría de información cuántica descansa sobre una métrica direccional entre dos estados $\rho$ y $\sigma$ conocida como **entropía relativa cuántica** (divergencia de Umegaki):

$$D(\rho\|\sigma) = \operatorname{Tr}\!\left[\rho\left(\log_2\rho - \log_2\sigma\right)\right]$$

definida finita cuando el soporte de $\rho$ está contenido en el soporte de $\sigma$ (y $+\infty$ en caso contrario). Por la **desigualdad de Klein**, $D(\rho\|\sigma) \ge 0$, anulándose si y solo si $\rho = \sigma$. Aunque no es simétrica ni satisface la desigualdad triangular, $D(\rho\|\sigma)$ cuantifica operacionalmente la tasa exponencial de error al distinguir hipótesis $\rho^{\otimes n}$ frente a $\sigma^{\otimes n}$ (Lema de Stein cuántico) y unifica prácticamente todas las medidas de entrelazamiento y entropía: por ejemplo, $I(A:B) = D(\rho_{AB} \| \rho_A \otimes \rho_B) \ge 0$ demuestra al instante la subaditividad $S(AB) \le S(A) + S(B)$.

El teorema maestro del área es la **monotonía de la entropía relativa**, más conocida como la **Desigualdad de Procesamiento de Datos (DPI)** (Lindblad, 1975): para todo mapa completamente positivo y preservador de traza (**CPTP**) $\mathcal{E}$, se cumple:

$$D\big(\mathcal{E}(\rho)\,\|\,\mathcal{E}(\sigma)\big) \le D(\rho\|\sigma)$$

Ningún procesamiento físico permitido (medición seguida de preparación, canal ruidoso o descarte de un subsistema) puede incrementar la distinguibilidad estadística entre $\rho$ y $\sigma$. Aplicando la DPI al canal de traza parcial sobre un sistema tripartito $\rho_{ABC}$ respecto a $\sigma_{ABC} = \rho_A \otimes \rho_{BC}$ se obtiene de manera elegante la famosa **Desigualdad de Subaditividad Fuerte (SSA)** de Lieb y Ruskai (1973):

$$S(ABC) + S(B) \le S(AB) + S(BC) \iff I(A:C|B) = S(AB) + S(BC) - S(B) - S(ABC) \ge 0$$

La SSA equivale a que la información mutua condicional $I(A:C|B)$ nunca sea negativa (y también a que añadir un sistema condicionado jamás aumenta la entropía condicional: $S(A|BC) \le S(A|B)$). Cuando la SSA casi se satura ($I(A:C|B) \approx 0$), el **mapa de recuperación de Petz** reconstruye $\rho_{ABC}$ aproximadamente a partir de $\rho_{AB}$ y $\rho_{BC}$, formando la columna vertebral de la termodinámica cuántica de no equilibrio, la longitud de correlación en redes tensoriales y la reconstrucción holográfica de códigos de corrección de errores (*holographic QEC*).
