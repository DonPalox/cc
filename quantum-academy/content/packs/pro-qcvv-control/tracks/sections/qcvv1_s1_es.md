Una compuerta lógica como $R_X(\theta)$ no existe como objeto geométrico estático sobre el chip superconductor o la trampa de iones: físicamente se materializa como un pulso electromagnético de microondas u óptico modulado en amplitud y fase alrededor de la frecuencia de transición del qubit $\omega_{01}$. Consideremos un sistema de dos niveles $\{|0\rangle, |1\rangle\}$ con Hamiltoniano libre $H_0 = -\frac{\hbar \omega_{01}}{2} Z$ (tomando $\hbar = 1$ en unidades naturales de frecuencia angular) sometido a un campo portador clásico $V(t) = \Omega(t) \cos(\omega_d t + \phi) X$, donde $\Omega(t)$ es la envolvente lenta de Rabi, $\omega_d$ la frecuencia portadora del sintetizador (AWG/LO) y $\phi$ su desplazamiento de fase.

Para eliminar la dependencia rápida a frecuencia óptica o de microondas ($\sim 5\,\text{GHz}$), aplicamos una transformación unitaria al **marco rotante** a frecuencia $\omega_d$ mediante $U_R(t) = \exp\!\left(-i\frac{\omega_d t}{2} Z\right)$. El estado transformado $|\tilde{\psi}(t)\rangle = U_R^\dagger(t)|\psi(t)\rangle$ evoluciona bajo el Hamiltoniano efectivo $\tilde{H}(t) = U_R^\dagger H U_R - i U_R^\dagger \dot{U}_R$:

$$\tilde{H}(t) = \frac{\Delta}{2} Z + \frac{\Omega(t)}{2}\Big[\cos\phi\, X + \sin\phi\, Y + \cos(2\omega_d t + \phi) X - \sin(2\omega_d t + \phi) Y\Big]$$

donde $\Delta = \omega_{01} - \omega_d$ define la **desintonía** (*detuning*). En el régimen estándar de accionamiento débil a moderado, $\Omega \ll 2\omega_d$, los términos contrarrotantes que oscilan a $2\omega_d$ promedian prácticamente a cero durante la escala temporal del pulso. Descartar dichos términos constituye la **Aproximación de Onda Rotante (RWA)**:

$$H_{\text{RWA}}(t) = \frac{\Delta}{2} Z + \frac{\Omega_I(t)}{2} X + \frac{\Omega_Q(t)}{2} Y$$

con las componentes en cuadratura $\Omega_I(t) = \Omega(t)\cos\phi$ y $\Omega_Q(t) = -\Omega(t)\sin\phi$ (según la convención estándar de mezcladores IQ). Cuando los pulsos se vuelven ultrarrápidos y $\Omega / \omega_{01}$ deja de ser despreciable, los términos contrarrotantes introducen una perturbación de segundo orden conocida como **desplazamiento de Bloch-Siegert** $\delta\omega_{\text{BS}} \approx \frac{\Omega^2}{4\omega_{01}}$, que desplaza ligeramente la frecuencia de resonancia observada.

Bajo amplitud constante $\Omega$ y $\phi = 0$, el propagador unitario $U(t) = \exp(-i H_{\text{RWA}} t)$ describe una precesión rígida en la esfera de Bloch alrededor del vector $(\Omega, 0, \Delta)$ con **frecuencia efectiva de Rabi** $\Omega_{\text{eff}} = \sqrt{\Omega^2 + \Delta^2}$. Partiendo de $|0\rangle$, la población del estado excitado oscila según la fórmula de Rabi:

$$P(|1\rangle, t) = \frac{\Omega^2}{\Omega^2 + \Delta^2}\,\sin^2\!\left(\frac{\sqrt{\Omega^2 + \Delta^2}}{2}\,t\right)$$

Si existe desintonía ($\Delta \neq 0$), el eje de rotación queda inclinado fuera del plano ecuatorial y la inversión máxima queda acotada estrictamente por $\frac{\Omega^2}{\Omega^2 + \Delta^2} < 1$. Únicamente en resonancia exacta ($\Delta = 0$) el eje yace en el ecuador y la inversión alcanza el $100\%$ cuando el área del pulso cumple $\int_0^T \Omega(t)\,dt = \pi$ (pulso $\pi$). Barrer simultáneamente la amplitud/duración y la frecuencia $\omega_d$ produce el patrón característico de **chevron de Rabi**, primera rutina de espectroscopía en el encendido automático de procesadores cuánticos reales.
