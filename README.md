# Quantum Endpoint Drift Calibration

How accurately can a processor distinguish two possible detunings **at the time it applies a correction**? A Ramsey shot measures phase accumulated over a past interval. When the frequency can drift during that interval and during feedback, the measured phase need not represent the frequency at the correction time.

## Main results

Let $`L`$ bound the rate of drift, $`\ell`$ be the delay between the last observation and the correction, and $`\delta`$ be the gap between the two endpoint detunings.

**A delay sets a resolution floor.** If $`\delta\leq 2L\ell`$, admissible trajectories can coincide throughout the observation window. The worst-case success probability is $`1/2`$, regardless of the controller or the length of the window.

**One Ramsey shot attains the bound above the floor.** For a maximum observation time $`T`$ and $`L>0`$, use the most recent $`\tau=\min\{T,(\delta-2L\ell)_+/(2L)\}`$ of the accessible past. Define $`A=(\delta-2L\ell)_+\tau-L\tau^2`$. When $`\delta\tau\leq\pi`$, the exact single-probe minimax success is

```math
P_\star=\frac{1+\sin(A/2)}{2}.
```

For $`L=0`$, use $`\tau=T`$ and $`A=\delta T`$. See the [Ramsey construction and converse](science/minimax.md).

**Probe grouping changes the resolution.** At zero delay, $`n`$ simultaneous probes split into initially separate groups of size at most $`k`$ achieve and require the following gap order when the groups operate independently during interrogation.

```math
\max\!\left\{\sqrt{L}(nk)^{-1/4},\frac{1}{T\sqrt{nk}}\right\}
```

at constant error below $`1/3`$. Independent GHZ blocks and majority readout attain the order. In the drift-limited regime the gap scales as $`n^{-1/4}`$ for separate probes and $`n^{-1/2}`$ for one fully entangled block. See [the group-size tradeoff](science/probe-groups.md).

**Short Ramsey shots control error after phase wrapping.** With one resettable probe and $`1/8\le L\ell/\delta\le1/4`$, the logarithmic worst-case error is of order $`\delta\min\{T,\delta/L\}`$ as this scale grows. Repeated shots in the recent window attain the order. A continuum of allowed detunings bounds what any ideal controller can achieve. See the [error-exponent theorem](science/phase-wrap.md).

## Run the protocol

1. Center the control frame at the midpoint of the two candidate detunings. Compute the interrogation time from the known gap, drift bound and feedback delay.
2. Prepare one probe in $`|+\rangle`$ at the start of the selected interval. Let its native detuning accumulate phase and read out the $`Y`$ quadrature. The sign selects one of the two candidate corrections.
3. With several probes at zero delay, prepare a GHZ state in each group. Use the [grouped exposure duration](science/probe-groups.md#ghz-construction-and-voting) to keep the amplified phase in range. Undo the entangling CNOTs and read out one $`Y`$ bit per group. Use majority vote, or a single group when there are only a few groups in the prescribed construction.

4. In the [long-window regime](science/phase-wrap.md#repeated-measurements-in-the-recent-window), reset the same probe between the short exposures and take a majority of the outcomes.

One shot uses one preparation, one free-evolution interval and one binary readout. The grouped circuit charges its preparation and readout gates, active qubits and votes explicitly. Its probes experience the same deterministic drift. The exact unrestricted-control theorem uses ideal preparation, controls and readout. [Clocked and noisy readout](science/nonideal-readout.md) gives separate guarantees under stated observation models.

## Read and reproduce

| Reader goal | Start here |
| --- | --- |
| Trace the assumptions, proofs and physical costs | [Scientific account](science/README.md) |
| Work through the ideas and connect to Ramsey waveform sensing | [Learning map](learning/README.md) · [Educational anchor](learning/anchor.md) |
| Run the finite checks | [Verification](verification/README.md) |
| Compare the calibration, sensing and metrology literature | [Related work](references/README.md) |

From the repository root, run the following command.

```sh
python3 verification/check_endpoint.py
python3 verification/check_phase_wrap.py
```

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
