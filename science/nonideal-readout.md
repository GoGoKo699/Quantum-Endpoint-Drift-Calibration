# Finite clocks, readout, and phase diffusion

One active qubit has detuning term $`f(t)Z/2`$. The observation window is $`[-T,0]`$ and the correction is due at time $`\ell\geq 0`$. The two hypotheses have endpoint frequencies $`m-\delta/2`$ and $`m+\delta/2`$, with midpoint $`m`$ and gap $`\delta>0`$ known. The rest of each trajectory is unknown and $`L`$-Lipschitz. Here the raw frequency is measured in radians per unit time. In the frame centered at the known midpoint, the coupling is $`(f(t)-m)Z/2`$.

The minimax guarantee is the least success probability over both hypotheses and all their admissible trajectories, as in the [ideal model](model.md). Its value in the fixed-duration family also equals the optimal equal-prior guarantee over pairs of trajectories.

## A latest-window Ramsey test on a clock

Choose one deterministic precession duration $`h`$ from the feasible clock multiples in $`[0,T]`$. Prepare the active qubit along the equatorial $`+X`$ direction at time $`-h`$, evolve to time zero, and read one quadrature. Zero duration may be replaced by a fair guess. Take the final exposure endpoint as time zero and include any later analysis pulse, readout, computation, or feed-forward in $`\ell`$. Preparation must finish by $`-h`$ and fit the available schedule.

Assume the state at the end of the free evolution has transverse Bloch vector $`V(h)(\cos\phi,\sin\phi)`$, where the calibrated visibility $`0\leq V(h)\leq1`$ is uniform over trajectories. A trajectory-independent longitudinal component is allowed. The terminal detector takes an ideal sign $`j\in\{-1,+1\}`$ to a reported sign $`O`$ with

```math
\Pr(O=+1\mid j)=\frac{1+b+\rho j}{2},\qquad
0\leq\rho\leq1,\quad |b|+\rho\leq1.
```

Gain $`\rho`$ and offset $`b`$ refer to a stationary calibrated binary readout. Assign the opposite report if the known raw gain is negative. The model assumes trusted preparation and analysis axes and a trajectory-independent affine detector.

The possible phases on the two hypotheses are circular arcs centered at $`\pm\delta h/2`$, each of half-width $`B_h=L(\ell h+h^2/2)`$. Put

```math
d_h=\arccos(\cos(\delta h)),\qquad
a_h=\frac{(d_h-2B_h)_+}{2}.
```

The best guaranteed success at that duration in the single-readout Ramsey family is

```math
P_{\rm Ramsey}(h)=\frac{1+\rho V(h)\sin a_h}{2}.
```

Evaluate this formula over the feasible clock durations and choose a maximizing duration. The formula includes phase wrapping, visibility, and readout contrast.

### Proof and implementation

At age $`s`$ the frequency can deviate from its endpoint value by at most $`L(\ell+s)`$. Integration over $`0\leq s\leq h`$ gives the stated half-width. Linear trajectories through the correction value with slopes in $`[-L,L]`$ attain every phase in the interval.

If the arcs overlap, a pair of trajectories can give the same phase, and the common output state limits any decision rule to a fair guess. If the arcs are disjoint, their closest points have circular separation $`2a_h`$. The corresponding states have trace distance $`V(h)\sin a_h`$. An ideal binary readout has outcome total variation at most that trace distance. The affine detector shrinks total variation between ideal binary distributions by $`\rho`$, and subsequent processing can only decrease it. This bounds the guarantee for any readout and decision at the fixed duration.

Rotate the analysis frame to the midpoint of a shortest arc joining the two centers. Choose the orientation so the plus hypothesis lies on the positive side, with centers at $`\pm d_h/2`$. The positive arc lies in $`[a_h,\pi-a_h]`$ and the negative arc is its reflection. A $`Y`$-quadrature readout has ideal mean at least $`V(h)\sin a_h`$ in the plus case and at most its negative in the minus case. Assign the hypothesis associated with the detector sign. The two terms proportional to $`b`$ cancel in equal-prior success. For the same guarantee separately on each trajectory, toss a fair coin to choose the analysis axis or its negative and undo that choice in the decoded sign. The gain is preserved and the stationary offset cancels in the average over the coin. A known phase reference shift and an equatorial analysis rotation followed by computational-basis measurement implement either axis.

For example, suppose $`L>0`$, $`\Delta=\delta-2L\ell>0`$, and $`\tau=\Delta/(2L)`$ fits in the observation window with $`\delta\tau\leq\pi`$. For $`0\leq h\leq\tau`$, the phase separation is $`\Delta h-Lh^2`$. Rounding $`\tau`$ down to a tick of pitch $`h_0`$ reduces it by at most $`Lh_0^2`$. If detector contrast and visibility are constant over those durations, the success loss is at most $`\rho V Lh_0^2/4`$. For time-dependent visibility, optimize the exact formula with the measured $`V(h)`$.

The exact optimum here covers a single deterministic free-precession interval and one detector use. Continuous drives, repeated reads, and adaptive interrogation lengths define larger protocol classes.

## Adaptive control under Markovian phase diffusion

Suppose dephasing is independent white phase noise on the same port as the detuning. Phase increments on the active wire obey

```math
d\varphi(t)=f(t)\,dt+\sqrt{2\Gamma}\,dW(t),\qquad \Gamma>0.
```

Free Ramsey evolution then gives $`V(h)=e^{-\Gamma h}`$. General controls may use ancillary systems, reset, reprepare, or measure with feedback, with one signal-coupled wire at any time. Control operations and independent noise sources have no explicit access to the trajectory. The environment carrying the phase-noise realization is inaccessible.

Define the separation of an admissible closest pair on the observed past by

```math
g(s)=(\delta-2L(\ell+s))_+,\qquad 0\leq s\leq T.
```

The pair $`f_\pm(-s)=m\pm g(s)/2`$, extended by the same formula to $`s=-\ell`$, lies in the two hypotheses. Write $`\Phi`$ for the standard normal cumulative distribution function. Any adaptive protocol in this model satisfies

```math
P_{\rm succ}\leq
\min\left\{
  \Phi\!\left(\frac{\|g\|_{L^2(0,T)}}{2\sqrt{2\Gamma}}\right),\
  \frac{1+\sin\!\left(\frac12\min\{\|g\|_{L^1(0,T)},\pi\}\right)}2
\right\}.
```

For the first bound, condition on the complete signal-bearing phase path. On a time grid, each increment supplies a unitary $`e^{-iZ\,d\varphi/2}`$ interleaved with the gates and instruments. At a fixed path the controls and outcome probabilities are independent of the hypothesis. The same representation applies to continuous Hamiltonian controls by time slicing. The output experiment is therefore stochastic processing of the phase path. Given the whole path, subtract the midpoint drift and use the statistic $`\int_{-T}^0g(-t)\,[d\varphi(t)-m\,dt]`$. It has means $`\pm\|g\|_2^2/2`$ and variance $`2\Gamma\|g\|_2^2`$. The Gaussian shift formula makes this statistic sufficient for the likelihood ratio between the two laws. Its optimal success is the first term. Data processing gives the upper bound for the physical readout.

For the second bound, couple the two hypotheses to the same realization of the independent phase noise. Purify ancillary preparation, measurements, and feedback at fixed noise realization. The interaction-picture Hamiltonian difference has spectral diameter at most $`g(s)`$ at age $`s`$. In a discretization, each signal increment contributes at most half its difference to the angle between the joint pure states. The triangle inequality, followed by the time-slice limit, bounds the total angle by half the integrated diameter, capped at $`\pi/2`$. The pure-state trace distance is the sine of that angle. Convexity over the phase noise and data processing to the actual record yield the second term.

If $`\delta\leq 2L\ell`$, then $`g=0`$ on the whole observed window. The pair has identical observed pasts, so the optimal guarantee is exactly $`1/2`$, regardless of the observation duration.

## Short Ramsey shots attain the dephasing order

Suppose $`\Delta=(\delta-2L\ell)_+>0`$ and let

```math
\tau=\min\{T,\Delta/(2L)\},
```

using $`\Delta/(2L)=+\infty`$ for $`L=0`$. Then $`\|g\|_2^2`$ is between $`\Delta^2\tau/3`$ and $`\Delta^2\tau`$. Assume $`\Gamma\geq\delta`$. Pick an allowed duration $`h\in[1/(2\Gamma),1/\Gamma]`$. A grid of pitch at most $`1/(2\Gamma)`$ suffices. In the last $`\tau/2`$ of the window, schedule

```math
M=\left\lfloor\frac{\tau}{2(h+t_{\rm ov})}\right\rfloor
```

Ramsey shots. The overhead $`t_{\rm ov}`$ charges reset, preparation, analysis, and detector time per shot. Fit all operations in the window and charge any additional time after the window to $`\ell`$. Use an odd number $`n\leq M`$ of shots, omitting the earliest if necessary. Use a fair guess when $`M=0`$.

On this recent interval the rotating-frame frequency always has the sign of its hypothesis, with magnitude between $`\Delta/4`$ and $`\delta`$. In each shot the quadrature phase has that sign, with magnitude between $`\Delta h/4`$ and $`\delta h\leq 1`$. Phase diffusion multiplies the ideal quadrature by $`e^{-\Gamma h}`$. Take one binary detector report per shot. To remove the offset, put $`p_0=(1+b)/2`$ and $`u=(1+|b|)^{-1}`$. Output a new sign $`+1`$ with probability $`1/2+u(1-p_0)`$ after report $`+1`$, and with probability $`1/2-up_0`$ after report $`-1`$. These probabilities are in $`[0,1]`$. The new sign mean is $`u\rho`$ times the ideal quadrature. When $`b=0`$, keep the report unchanged. Every signed mean in the correct direction is at least

```math
\mu=u\rho e^{-\Gamma h}\sin(\Delta h/4).
```

Brownian increments on disjoint shots are independent. Assume independent detector errors and independent private relabeling across shots. For every fixed admissible trajectory, the frequency may vary across shots but each sign still obeys the same bound. Stochastic domination by identically biased coins gives

```math
P_{\rm maj}\geq
\Pr\!\left\{
  \operatorname{Bin}\left(n,\frac{1+\mu}{2}\right)\geq\frac{n+1}{2}
\right\}.
```

Compute the majority by classical counting. This uses no coherent memory between shots.

If $`t_{\rm ov}=O(1/\Gamma)`$, $`\Gamma\tau`$ is larger than a fixed constant sufficient to fit the shots, and $`\rho`$ is bounded away from zero, then $`n=\Theta(\Gamma\tau)`$ and $`\mu=\Theta(\Delta/\Gamma)`$. The advantage of majority over a fair guess is at least a constant times $`\min\{1,\Delta\sqrt{\tau/\Gamma}\}`$. For the small-advantage bound, the odd binomial majority tail at success parameter $`p`$ has derivative
$`n\binom{n-1}{(n-1)/2}[p(1-p)]^{(n-1)/2}`$,
of order $`\sqrt n`$ on an interval of width a constant times $`1/\sqrt n`$ around $`1/2`$. Monotonicity gives the bound beyond that interval. The Gaussian path-test converse gives the same advantage order in the small-advantage range. For $`\Delta^2\tau/\Gamma\geq 1`$, Hoeffding's inequality bounds receiver error by $`\exp[-c\Delta^2\tau/\Gamma]`$. The Gaussian path-test converse gives error at least $`\exp[-C\Delta^2\tau/\Gamma]`$ for a suitable fixed constant $`C`$. Thus the error exponent matches up to constants in this regime.

This receiver uses one active qubit, $`n`$ preparations, $`n`$ detector uses, and at most $`n`$ resets. Total exposure is $`nh`$, and the schedule uses $`n(h+t_{\rm ov})`$. The visibility, detector parameters, clock schedule, and a bound on the drift are supplied calibration data. Their acquisition costs are outside the model. The white-noise result presumes an inaccessible same-port phase disturbance and independent increments. Relaxation, colored noise, correlated readout, and finite-duration controls that change the detuning coupling require a different model.

## Relation to processor and metrology experiments

Hecht and coauthors showed that a continuous deterministic drive can improve sensitivity over free Ramsey under relaxation and dephasing for small static detuning. This motivates scoping the exact single-readout formula to the Ramsey family. The adaptive bounds above compare time-varying detuning trajectories under same-port phase diffusion. The repeated Ramsey construction attains order bounds in its stated regime. [Hecht et al., *Nature Communications* **16**, 3754 (2025)](https://doi.org/10.1038/s41467-025-58947-4)

Berritta and coauthors used Bayesian adaptive Ramsey probing and feed-forward to stabilize transmon frequency. The Lipschitz results here give worst-trajectory guarantees at a decision deadline with a known endpoint separation. [Berritta et al., *PRX Quantum* **6**, 030335 (2025)](https://doi.org/10.1103/77qg-p68k)

Simulation of the outcome experiment by a complete phase path is related to classical simulation bounds in noisy metrology. The unitary comparison uses the integrated spectral width of controlled time-dependent metrology. [Demkowicz-Dobrzański, Kołodyński, and Guţă, *Nature Communications* **3**, 1063 (2012)](https://doi.org/10.1038/ncomms2067) · [Pang and Jordan, *Nature Communications* **8**, 14695 (2017)](https://doi.org/10.1038/ncomms14695)
