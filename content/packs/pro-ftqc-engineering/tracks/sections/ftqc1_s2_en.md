Once an algorithm's logical qubit count $N_{\text{algo}}$ and total logical cycle count $C_L$ are determined, the next QRE stage computes the minimum code distance $d$ needed to suppress hardware noise across the entire runtime. In the standard **rotated Surface Code** $[[d^2, 1, d]]$, each logical patch comprises a $d\times d$ grid of physical data qubits plus $d^2 - 1$ ancilla qubits measuring $X$- and $Z$-type stabilizer parity checks concurrently. For architectural budgeting, one isolated logical patch consumes:

$$Q_{\text{patch}}(d) = 2d^2 - 1 \approx 2d^2 \text{ physical qubits}$$

Algorithmic patches cannot operate in isolation; two-qubit logical interactions (`CNOT`, joint $XX$ or $ZZ$ parity measurements) execute via **Lattice Surgery**, merging and splitting patch boundaries across dedicated routing buses. Depending on floorplan density versus parallel instruction throughput, routing corridors typically add a $1.5\times$ to $2\times$ spatial multiplier over raw patch area, giving a baseline algorithmic footprint of $Q_{\text{algo}} \approx 1.5 \, N_{\text{algo}} \cdot 2d^2 = 3 \, N_{\text{algo}} d^2$.

To solve for the smallest odd distance $d$, engineers quantify the total **logical spacetime volume** $V_{\text{ST}} = N_L \cdot C_L$, measuring how many logical patch-cycles must execute error-free. Given the QEC failure budget $\varepsilon_{\text{QEC}}$, the per-unit logical failure probability must satisfy:

$$\varepsilon_L(d) \le \frac{\varepsilon_{\text{QEC}}}{V_{\text{ST}}} = \frac{\varepsilon_{\text{QEC}}}{N_L \cdot C_L}$$

Under standard circuit-level depolarizing noise with physical two-qubit gate error rate $p_{\text{phys}}$ and effective surface-code threshold $p_{\text{th}} \approx 10^{-2}$ (~1%), numerical Monte Carlo simulations establish the exponential suppression law:

$$\varepsilon_L(d) \approx 0.1 \left(\frac{p_{\text{phys}}}{p_{\text{th}}}\right)^{\frac{d+1}{2}}$$

Crucially, because $d$ sits inside the exponent, code distance grows only logarithmically with total spacetime volume $V_{\text{ST}}$. At $p_{\text{phys}} = 10^{-3}$ (a factor of $10\times$ below threshold), increasing $d$ by $+2$ suppresses logical error by another order of magnitude. Consequently, utility-scale workloads with $V_{\text{ST}} \sim 10^{12}$ typically converge to odd distances between $d = 21$ and $d = 29$.

Temporal fault tolerance enforces an equally critical clock-rate penalty. Because physical syndrome readout is itself noisy, a single measurement round cannot separate data faults from ancilla readout errors. Preserving full distance $d$ along the time axis requires **$d$ consecutive syndrome extraction rounds per logical Lattice Surgery step**:

$$t_{\text{logical}} = d \cdot t_{\text{cycle}}$$

For a superconducting architecture operating at a $t_{\text{cycle}} \approx 1\,\mu\text{s}$ syndrome cycle and code distance $d = 25$, each logical clock tick takes $t_{\text{logical}} = 25\,\mu\text{s}$, corresponding to an effective logical clock speed of just **40 kHz** compared to gigahertz classical silicon.
