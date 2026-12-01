# Learning map

The first ten milestones establish the timing model, Ramsey readout, and the meaning of a worst-case guarantee. The remaining twenty follow the exact one-probe result into parallel interrogation and then ask how timing, phase wrapping and noise change what a circuit can achieve. Start with the [Ramsey phase and control bridge](anchor.md) for the connection to time-varying field measurements.

## Background and preliminaries

### 1. What does the calibration need to decide?

Identify the unknown as the detuning at the target time. Distinguish the two possible endpoint values, separated by a known gap, from the histories consistent with those values.

**Source** [Model](../science/model.md)

### 2. How does detuning act on a qubit?

Connect the longitudinal Hamiltonian to opposite dynamical phases on the computational basis states. Recognize that a known shift of the frequency reference can center the two hypotheses.

**Builds on** 1 · [Model](../science/model.md) · [Ramsey bridge](anchor.md)

### 3. What does free evolution measure about a history?

Express the accumulated relative phase as the integral of detuning over the exposure interval. Explain why a phase measurement can give the same result for histories with different endpoints.

**Builds on** 1–2 · [Ramsey bridge](anchor.md)

### 4. How does a Ramsey pulse turn that phase into a binary report?

Follow preparation of an equatorial state, free evolution, and a quadrature measurement. Identify the sine response and the sign convention that assigns a report to a hypothesis.

**Builds on** 2–3 · [Ramsey bridge](anchor.md) · [One-probe proof](../science/minimax.md)

### 5. Which times can the probe access?

Draw the target time, the latest accessible time, and the accessible window of length $`T`$. Explain why only the part of a history inside that window can affect the output of a causal protocol.

**Builds on** 1, 3 · [Model](../science/model.md)

### 6. What does a Lipschitz drift bound say near the endpoint?

Bound the detuning at an earlier time by the endpoint value plus or minus the drift rate times the elapsed time. Distinguish this deterministic bound from a stochastic model of the unknown drift.

**Builds on** 1, 5 · [Model](../science/model.md)

### 7. Which resources can a control protocol use?

Separate active probes that couple to detuning from private ancillas and known controls. Explain how an earlier report can guide a later operation without providing advance access to the unknown history.

**Builds on** 2, 5–6 · [Model](../science/model.md)

### 8. What makes success a minimax guarantee?

State the success requirement over every allowed history in each hypothesis class. Relate it to the equal-prior success for any chosen pair of allowed histories.

**Builds on** 1, 6–7 · [Model](../science/model.md) · [One-probe proof](../science/minimax.md)

### 9. What limits a binary decision even with an optimized measurement?

Connect the separation of two final quantum states to the best equal-prior discrimination probability. Recognize why bounding their distinguishability also bounds what any later readout can learn.

**Builds on** 7–8 · [One-probe proof](../science/minimax.md)

### 10. How does a group of probes acquire phase coherently?

Follow the relative phase between the two components of a GHZ state driven by the same history. Connect the group size to phase accumulation and a single binary measurement after the preparation is reversed.

**Builds on** 2–4, 7 · [Probe groups](../science/probe-groups.md)

## Narrative and innovation

### 11. When can the lag hide the two endpoint values completely?

Construct two histories that agree throughout the accessible window and change after it closes. Relate this construction to the latency floor $`2L\ell`$ for gap $`\delta`$.

**Builds on** 5–8 · [One-probe proof](../science/minimax.md)

### 12. Which two histories are hardest to tell apart above the floor?

Move the two endpoint histories toward each other at the maximum allowed slope and join them once they meet. Recognize the resulting ramp in the accessible difference and the region in which that difference vanishes.

**Builds on** 6, 8, 11 · [One-probe proof](../science/minimax.md)

### 13. What area does the hardest pair leave in the accessible window?

Compute the positive area under the difference ramp using the smaller of the window length and the ramp duration. Interpret the excess gap $`\Delta=(\delta-2L\ell)_+`$ and the area $`A=\Delta\tau-L\tau^2`$.

**Builds on** 5, 12 · [One-probe proof](../science/minimax.md)

### 14. Why does the area limit every allowed one-probe strategy?

Track the Hamiltonian difference under shared controls and use its integrated spectral range to bound how far the output states can separate. Apply the bound to the hardest pair to obtain a minimax converse.

**Builds on** 7, 9, 12–13 · [One-probe proof](../science/minimax.md)

### 15. Why should a Ramsey shot use the latest accessible interval?

Place the exposure where the two Lipschitz envelopes force the largest separation. Reconcile the duration chosen by the circuit with the same $`\tau`$ that determines the hardest-pair area.

**Builds on** 3, 5–6, 13 · [One-probe proof](../science/minimax.md)

### 16. How can the same quadrature distinguish every allowed history?

Bound the accumulated phase from both sides under each hypothesis. Connect those bounds to the no-alias condition $`\delta\tau\le\pi`$ and the guaranteed sine bias of the quadrature measurement.

**Builds on** 4, 6, 15 · [One-probe proof](../science/minimax.md)

### 17. Where do the achievability and converse meet?

Explain why the hardest pair reaches the minimum success guaranteed by the Ramsey circuit and why the integrated spectral bound prevents a better one-probe protocol in the stated range.

**Builds on** 8–9, 14–16 · [One-probe proof](../science/minimax.md)

### 18. When does a longer available window stop helping?

Compare the regime in which the experiment uses the entire window with the regime in which the ramp occupies only its latest part. Recover the constant-detuning limit and identify the resource behind each regime.

**Builds on** 13, 15, 17 · [One-probe proof](../science/minimax.md)

### 19. Which assumptions change when probes run in parallel?

Specify the common deterministic history and the fixed groups with no interactions during interrogation. Separate the restriction on preparation and evolution from the permission to measure all final outputs jointly.

**Builds on** 7, 10, 17 · [Probe groups](../science/probe-groups.md)

### 20. How much can a group separate the hardest pair?

Apply the integrated spectral argument to a group of size $`g`$. Identify how the range of the collective generator grows with $`g`$ and how it bounds that group's distinguishability.

**Builds on** 10, 12–14, 19 · [Probe groups](../science/probe-groups.md)

### 21. Why does independent grouping give a square-root resource scale?

Combine the group state-overlap bounds using their product structure. Use the size cap $`k`$ to bound the sum of squared group sizes by $`nk`$, including when a joint final measurement is allowed.

**Builds on** 9, 19–20 · [Probe groups](../science/probe-groups.md)

### 22. How can GHZ groups attain the same order?

Relate the gap and latest-window exposure to the no-alias bound for each GHZ group. Connect the guaranteed group bias and independent binary outcomes to the majority vote for one common fixed history.

**Builds on** 10, 15–16, 19 · [Probe groups](../science/probe-groups.md)

### 23. Where do the two gap laws come from?

Translate the needed phase area of order $`1/\sqrt{nk}`$ into detuning gaps. Attribute the two terms to the drift-limited area and the finite interrogation window, in the zero-latency grouping theorem.

**Builds on** 13, 18, 21–22 · [Probe groups](../science/probe-groups.md)

### 24. Which circuit resources are being counted?

Track active probes, preparation and unpreparation gates, exposure time, and binary group readouts. Compare the independent and fully grouped limits while keeping total probes and maximum group size distinct.

**Builds on** 10, 19, 22–23 · [Probe groups](../science/probe-groups.md)

### 25. What changes when preparation and readout take time?

Locate pulse and readout overhead in the timing budget. Distinguish operations that reduce usable exposure from delay between the end of exposure and the target time.

**Builds on** 5, 11, 15, 24 · [Model](../science/model.md) · [Physical readout](../science/nonideal-readout.md)

### 26. What if a long shot wraps the phase?

Place the two possible phase intervals on the circle. Compare their closest separation in a fixed window with several short shots in the recent past. Derive the uniform vote bias from the two Lipschitz envelopes.

**Builds on** 4, 6, 16, 25 · [Physical readout](../science/nonideal-readout.md) · [Short-shot construction](../science/phase-wrap.md#repeated-measurements-in-the-recent-window)

### 27. How do dephasing and report errors affect the readout?

Separate the trajectory-induced range of phases from physical reductions in visibility and readout contrast. Relate the remaining worst-case quadrature bias to the achievable success of the circuit.

**Builds on** 4, 17, 26 · [Physical readout](../science/nonideal-readout.md)

### 28. Why can a noisy path bound all single-probe controls?

Relate same-port white phase diffusion to a Gaussian observation of the longitudinal field. Explain why direct access to that observation bounds the information any allowed control and readout can extract from it, and why the bound involves the integral of the squared difference ramp.

**Builds on** 7–9, 12–14, 27 · [Physical readout](../science/nonideal-readout.md)

### 29. What limits the accuracy of repeated short exposures?

Compare the exponential vote bound in the ideal time budget with the interpolation converse for every allowed controller. Identify how its hard ramp caps the response derivatives. Then check how dephasing, clocked resets and finite readout contrast enter the separate noisy-shot analysis.

**Builds on** 14–15, 25–28 · [Ideal error exponent](../science/phase-wrap.md#interpolate-the-two-decision-bands) · [Physical readout](../science/nonideal-readout.md)

### 30. Which guarantee applies to a proposed calibration?

Given the available window, latency, drift bound, probe grouping, and readout model, identify the applicable guarantee. Identify the exact short-window optimum, the long-window error exponent, the ideal group-size scaling and the bounds under specified noise. Say which time and reset costs enter the guarantee you choose.

**Builds on** 17–18, 23–29 · [Model](../science/model.md) · [One-probe proof](../science/minimax.md) · [Ideal error exponent](../science/phase-wrap.md) · [Probe groups](../science/probe-groups.md) · [Physical readout](../science/nonideal-readout.md)
