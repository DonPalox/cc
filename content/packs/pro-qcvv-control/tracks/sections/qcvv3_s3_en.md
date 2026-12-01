Quoting best-pair isolated two-qubit fidelities hides routing overhead, parallel crosstalk, and classical control bottlenecks. Modern quantum benchmarks therefore span three orthogonal axes: **Quality, Scale, and Speed**.

* **Quantum Volume (QV)**: Introduced by Cross et al. (2019), QV probes effective gate fidelity, qubit connectivity, compiler quality, and crosstalk jointly. It runs random square circuits of width $m$ qubits and depth $m$ layers of paired Haar-random $SU(4)$ blocks. Classically simulated ideal probabilities define **heavy outputs** (bitstrings above the median probability $p_{\text{med}}$, achieving $\sim 85\%$ weight ideally vs. $50\%$ for uniform noise). A device passes width $m$ if empirical heavy-output probability exceeds $2/3$ by a $2\sigma$ one-sided statistical margin, yielding:

$$\text{QV} = 2^{m_{\max}}$$

Because space-time circuit volume grows as $m^2$, doubling QV from $128$ ($m=7$) to $256$ ($m=8$) demands sharper per-gate errors across the entire active subgrid. Yet QV's reliance on exact classical amplitude simulation limits scalability past $m \approx 20\text{--}30$.

* **CLOPS (*Circuit Layer Operations Per Second*)**: High gate fidelity alone fails variational loops and real-time QEC if shots stall behind compilation queues or millisecond thermal resets. **CLOPS** benchmarks end-to-end throughput using dynamically updated parameterized QV-style templates, wrapping transpilation, waveform streaming, gate execution, readout, classical feedback latency, and active qubit reset into one operational wall-clock rate.

* **Layer Fidelity (LF) & EPLG (*Error Per Layered Gate*)**: To benchmark 100+ qubit utility-scale processors without exponential classical overhead, **Layer Fidelity** (McKay et al., 2023) selects an unbranched 1D chain of $n$ qubits across the chip graph and partitions its $n-1$ edges into two disjoint parallel two-qubit layers. Running **simultaneous Direct RB** on every active pair within each layer exposes live parallel crosstalk and spectator coupling. Combining layer process fidelities yields total chain **Layer Fidelity** ($\text{LF}$) and the per-edge geometric error rate:

$$\text{EPLG} = 1 - \text{LF}^{\frac{1}{n - 1}}$$

Unlike cherry-picked isolated pair benchmarks, EPLG exposes weak links and parallel cross-coupling across all $100$ active qubits at once.


Tracking QV, CLOPS, and EPLG together prevents narrow hardware optimization: tuning pulses longer purely to boost single-pair fidelity lowers CLOPS throughput and raises $T_1/T_2$ idle decay, whereas greedy parallel scheduling hurts EPLG via inductive and microwave crosstalk.
