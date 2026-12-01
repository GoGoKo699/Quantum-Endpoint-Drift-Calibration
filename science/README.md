# Endpoint detuning under drift

The time available for a calibration shot and the rate at which detuning can change both constrain the correction that the shot can inform. We study a binary decision about a qubit's detuning at a target time when the last available interrogation ends a fixed delay earlier.

1. [Model and resources](model.md) defines the hypotheses, the accessible past interval, and the permitted quantum operations.
2. [One-probe minimax theorem](minimax.md) proves an exact success probability and gives a Ramsey sequence that attains it. It also identifies the endpoint gaps that become indistinguishable at a given delay.
3. [Beyond phase wrapping](phase-wrap.md) gives matching error exponents for one active probe at a positive fraction of the drift delay.
4. [Parallel probe groups](probe-groups.md) proves the constant-error resolution for a fixed entanglement depth and a finite observation window, with an explicit circuit and readout.

The key quantity is the minimum integrated difference between two admissible past trajectories with opposite endpoint labels. A bound on that difference limits any quantum protocol, while a Ramsey interrogation over the newest useful portion of the window attains the bound in the stated phase range. The drift-limited gap for $`n`$ parallel probes in groups of size at most $`k`$ scales as $`\sqrt L(nk)^{-1/4}`$, where $`L`$ is the drift-rate bound.

For high precision outside the one-shot phase range, repeated short exposures give a logarithmic error of order $`\delta\min\{T,\delta/L\}`$ in the stated delay regime. A family of histories with shared temporal shape limits the response of any allowed probe controller and explains why the error exponent saturates with the observation horizon.

## Relation to prior work

Tsang and Nair bound waveform detection error for a specified waveform or a stochastic waveform model. Song and Cai use quantum speed limits and entangled probes to bound interrogation times for parametric signals. Here each endpoint label permits a family of adversarial trajectories, and the trajectory pair that is hardest to distinguish yields a matching Ramsey protocol. [Tsang and Nair](https://doi.org/10.1103/PhysRevA.86.042115) · [Song and Cai](https://doi.org/10.1140/epjqt/s40507-025-00377-8)

Hyllus et al. bound phase information for states with limited entanglement depth. Kura and Ueda analyze spatial function estimation under smoothness constraints. The group theorem here concerns binary inference of one future endpoint from a common time-integrated signal. [Hyllus et al.](https://doi.org/10.1103/PhysRevA.85.022321) · [Kura and Ueda](https://doi.org/10.1103/PhysRevLett.124.010507)
