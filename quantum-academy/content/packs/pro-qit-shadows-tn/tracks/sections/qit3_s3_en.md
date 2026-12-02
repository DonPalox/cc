Why does Classical Shadows achieve **logarithmic** scaling $O(\log M)$ across $M = 10^6$ observables simultaneously when applying Chebyshev's inequality directly to an ordinary empirical mean yields linear $O(M)$ overhead? The statistical ingredient guaranteeing exponential tail concentration without boundedness assumptions is the **Median-of-Means (MoM)** estimator.

Partition the $N = K \cdot B$ collected snapshots into $K$ independent equal-size chunks of $B = N/K$ shots each. Compute the arithmetic average inside each batch $k \in \{1,\dots,K\}$, $\bar{o}_k = \frac{1}{B}\sum_{i \in \text{batch }k} \operatorname{Tr}(O \hat{\rho}_i)$, reducing variance to $\operatorname{Var}(\bar{o}_k) \le \|O\|_{\text{shadow}}^2 / B$, and return their median:

$$\hat{o}_{\text{MoM}} = \operatorname{median}\!\left(\bar{o}_1, \bar{o}_2, \dots, \bar{o}_K\right)$$

Even though heavy-tailed estimators like $\pm 3^k$ exhibit large single-shot outliers, the median errs by more than $\epsilon$ only if at least half ($K/2$) of the batches exceed $\epsilon$ simultaneously. Choosing $B \ge 4\|O\|_{\text{shadow}}^2/\epsilon^2$ limits each batch failure probability to $\le 1/4$ via Chebyshev, so a binomial Chernoff bound forces the median failure rate below $e^{-K/8}$. Union bounding across all $M$ target observables needs only $K = O(\log(M/\delta))$ chunks to certify all $M$ predictions jointly within $\pm\epsilon$.

Equally powerful, shadows estimate **nonlinear entanglement functionals** such as subsystem Rényi-2 purity $\operatorname{Tr}(\rho_A^2)$ and second Rényi entropy $S_2(\rho_A) = -\log_2\operatorname{Tr}(\rho_A^2)$ for *any* subsystem $A$ selected post-experiment. Tracing $A^c$ on each snapshot yields $\hat{\rho}_i^{(A)}$, and averaging strictly over **distinct** snapshot pairs $i < j$ forms an unbiased **order-2 U-statistic**:

$$\widehat{\operatorname{Tr}(\rho_A^2)} = \frac{2}{N(N-1)}\sum_{1 \le i < j \le N} \operatorname{Tr}\!\left(\hat{\rho}_i^{(A)} \hat{\rho}_j^{(A)}\right)$$

Statistical independence for $i \neq j$ guarantees $\mathbb{E}[\operatorname{Tr}(\hat{\rho}_i^{(A)}\hat{\rho}_j^{(A)})] = \operatorname{Tr}(\rho_A^2)$ without systematic bias, turning local randomized bases into a versatile probe of subsystem entanglement across large quantum simulators.


This classical shadow representation also powers provable hybrid learning pipelines (Huang et al., *Science* 2022): once a quantum processor prepares parameterized ground states $\rho(x)$ and records compact Pauli shadow datasets, classical kernel regressors predict unseen properties and distinguish topological quantum phases with rigorous sample-complexity guarantees over uncharacterized Hamiltonians.
