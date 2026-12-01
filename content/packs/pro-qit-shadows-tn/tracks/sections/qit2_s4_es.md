Imaginemos que un transmisor óptico o un procesador cuántico prepara uno de dos estados candidatos conocidos $\rho_0$ (con probabilidad a priori $p_0$) o $\rho_1$ (con probabilidad $p_1 = 1 - p_0$), y debemos decidir cuál fue enviado realizando una sola medición cuántica general descrita por un POVM binario $\{M_0, M_1 = I - M_0\}$. La probabilidad total de acierto es:

$$P_{\text{succ}} = p_0 \operatorname{Tr}(M_0 \rho_0) + p_1 \operatorname{Tr}((I - M_0)\rho_1) = p_1 + \operatorname{Tr}\!\left(M_0\,(p_0 \rho_0 - p_1 \rho_1)\right)$$

Definamos el operador hermítico ponderado $\Lambda = p_0 \rho_0 - p_1 \rho_1$ con descomposición espectral $\Lambda = \sum_i \lambda_i |\phi_i\rangle\langle\phi_i|$. Para maximizar $\operatorname{Tr}(M_0 \Lambda)$ sujeto a $0 \le M_0 \le I$, es obvio que debemos asignar peso $1$ exactamente a todos los autoestados de autovalor positivo ($\Pi_+ = \sum_{\lambda_i > 0}|\phi_i\rangle\langle\phi_i|$) y peso $0$ a los negativos ($\Pi_- = I - \Pi_+$). Como $\operatorname{Tr}(\Pi_+ \Lambda) - \operatorname{Tr}(\Pi_- \Lambda) = \|\Lambda\|_1$ y $\operatorname{Tr}(\Lambda) = p_0 - p_1$, obtenemos la **Cota de Helstrom** (Helstrom, 1976), el límite fundamental absoluto impuesto por las leyes de la mecánica cuántica:

$$P_{\text{succ}}^{\max} = \frac{1}{2}\left(1 + \|p_0 \rho_0 - p_1 \rho_1\|_1\right)$$

Cuando los estados son equiprobables ($p_0 = p_1 = 1/2$), la cota se reduce limpiamente a $P_{\text{succ}}^{\max} = \frac{1}{2}\big(1 + D(\rho_0, \rho_1)\big)$. Más aún, si ambos estados son puros ($|\psi_0\rangle$ y $|\psi_1\rangle$) con solapamiento $|\langle\psi_0|\psi_1\rangle|$, evaluando $D(|\psi_0\rangle, |\psi_1\rangle) = \sqrt{1 - |\langle\psi_0|\psi_1\rangle|^2}$ resulta:

$$P_{\text{succ}}^{\max} = \frac{1}{2}\left(1 + \sqrt{1 - |\langle\psi_0|\psi_1\rangle|^2}\right)$$

Para los estados $|0\rangle$ y $|+\rangle$ ($|\langle 0|+\rangle|^2 = 0.5$), ningún detector cuántico jamás construido puede superar $\frac{1}{2}(1 + 1/\sqrt{2}) \approx 85.36\%$ en un solo disparo, un hecho crucial en comunicaciones ópticas de espacio profundo (*Dolinar receiver*, que alcanza exactamente la cota de Helstrom con retroalimentación óptica adaptativa) y en cotas de seguridad para distribución cuántica de claves (B92/BB84).


Conviene contrastar la discriminación de error mínimo de Helstrom con la **discriminación inequívoca** (*unambiguous state discrimination*, límite de Ivanovic–Dieks–Peres): en esa variante de tres resultados, el detector jamás comete un error de clasificación falso positivo, aceptando a cambio un resultado inconcluso con probabilidad mínima $|\langle\psi_0|\psi_1\rangle|$ para estados puros equiprobables, útil en protocolos criptográficos donde un falso acierto compromete la seguridad.
