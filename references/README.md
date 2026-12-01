# Related work

## Qubit calibration

[Berritta et al.](https://doi.org/10.1103/77qg-p68k) adapt Ramsey probes to a frequency posterior and demonstrate real-time compensation on a qubit. [Magann et al.](https://doi.org/10.1103/7jn4-syv4) develop lightweight feedback updates and test calibration under drift, including numerically using error-correction syndromes. [Majumder et al.](https://doi.org/10.1038/s41534-020-0251-y) use spectator qubits to learn drifting calibration parameters under a quasi-static approximation within a measurement slot. These models motivate the time between an observation and the application of a correction. The [calibration theorem](../science/minimax.md) specifies two classes of waveforms that may vary during an interrogation and solves their worst-case single-shot discrimination problem.

## Waveform sensing and discrimination

[Magesan et al.](https://doi.org/10.1103/PhysRevA.88.032107) use controlled qubit phase integrals as coefficients for temporal waveform reconstruction. That detector model is the [learning anchor](../learning/anchor.md). [Tsang and Nair](https://doi.org/10.1103/PhysRevA.86.042115) derive information limits for discriminating hypotheses about time-varying forces, including deterministic and stochastic signals. [Pang and Jordan](https://doi.org/10.1038/ncomms14695) bound the local information gained under time-dependent Hamiltonians by integrated spectral widths. The present [converse](../science/minimax.md) uses the integrated Hamiltonian difference of a least-favorable pair of Lipschitz trajectories and a finite trace-distance bound. The theorem additionally proves that one Ramsey measurement attains the bound uniformly over both waveform classes in its phase range.

[Low, Yoder and Chuang](https://doi.org/10.1103/PhysRevX.6.041067), especially Sec. III, characterize parameter-dependent responses of finite equiangular composite gates by trigonometric polynomials. The [long-window theorem](../science/phase-wrap.md) uses bounded derivatives of the decision probability across continuous amplitude bands. Its bound permits arbitrary pulse times, resets, ancillas and conditional operations under one active probe, and derives the error order for Lipschitz histories constrained by their future endpoint.

## Group size and physically imperfect probes

[Song and Cai](https://doi.org/10.1140/epjqt/s40507-025-00377-8) apply speed limits and entangled probes to dynamical sensing with specified time-dependent signals. [Hyllus et al.](https://doi.org/10.1103/PhysRevA.85.022321) characterize the phase-information resource allowed by entanglement depth. The [probe-group theorem](../science/probe-groups.md) combines the group-size resource with a causal drift model in which the worst-case phase separation grows quadratically in the detuning gap after the observation horizon saturates.

[Hecht et al.](https://doi.org/10.1038/s41467-025-58947-4) demonstrate that deterministic qubit driving can outperform Ramsey sensing in a dissipative regime. The [nonideal observation model](../science/nonideal-readout.md) identifies the fixed-window Ramsey family to which its circuit optimum applies and states separate bounds for more general controls under an explicit classical phase-noise model.

See [the bibliography](references.bib) for reusable source records.
