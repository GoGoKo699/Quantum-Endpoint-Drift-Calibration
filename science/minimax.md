# One-probe minimax theorem

## Exact success probability

For $`L>0`$, set

```math
\Delta=(\delta-2L\ell)_+,\qquad
\tau=\min\{T,\Delta/(2L)\},\qquad
A=\Delta\tau-L\tau^2,
```

where $`x_+=\max\{x,0\}`$. For $`L=0`$, take $`\tau=T`$ and $`A=\delta T`$. Under the phase condition $`\delta\tau\le\pi`$, the optimum in the [one-probe model](model.md) is

```math
P_\star=\frac{1+\sin(A/2)}{2}.
```

An ideal Ramsey interrogation over the newest $`\tau`$ of the accessible interval attains the optimum. If $`\delta\le 2L\ell`$, the optimal success is $`1/2`$ for every $`T`$.

## Least distinguishable trajectories

The two Lipschitz trajectories

```math
\omega_\pm(s)=\pm(\delta/2-Ls)_+
```

have opposite endpoints and integrated accessible separation

```math
\int_\ell^{\ell+T}|\omega_+(s)-\omega_-(s)|\,ds
=\int_\ell^{\ell+T}(\delta-2Ls)_+\,ds=A.
```

Every admissible pair obeys the same pointwise lower bound on the separation, since each trajectory can change by at most $`Ls`$ by age $`s`$. When $`A=0`$, this pair agrees on the entire accessible interval and rules out any improvement over guessing.

## Converse with arbitrary control

Purify the initial state and retain the systems that record intermediate outcomes, so that feedback can be implemented as a common controlled operation. The two purified evolutions differ only in the signal term. In the relative evolution, conjugation by one of the evolutions preserves the operator norm of the difference generator. Its norm at age $`s`$ is $`|\omega_+(s)-\omega_-(s)|/2`$, since $`\|Z\|=1`$. Common control operations have zero contribution to the relative angle.

The Fubini–Study angle between the two final pure states is at most the integrated generator norm, $`A/2`$. This follows by bounding the instantaneous angle speed by the generator's standard deviation, which is bounded by its norm. The trace distance between pure states is the sine of their Fubini–Study angle. Partial trace cannot increase it. Since $`0\le A\le\delta\tau\le\pi`$, the two output states therefore have trace distance at most $`\sin(A/2)`$.

For this admissible pair, the optimal equal-prior success probability is one half of one plus the trace distance. Any protocol's worst-case success is bounded by its equal-prior success on this pair. This gives the upper bound.

## Ramsey construction and phase condition

If $`\tau>0`$, prepare $`|+\rangle`$ at age $`\ell+\tau`$. Let it evolve to age $`\ell`$ and measure $`Y`$. A positive outcome reports the positive endpoint. This uses one probe, one state preparation, $`\tau`$ of signal exposure, and one binary readout. The sequence can leave the probe in $`|0\rangle`$ before preparation, when the detuning imparts only a global phase.

Write $`\phi=\int_\ell^{\ell+\tau}\omega(s)\,ds`$. The outcome has expectation $`\sin\phi`$. The Lipschitz bound confines the positive and negative phases to $`[a,b]`$ and $`[-b,-a]`$, respectively, with

```math
a=\frac{\delta\tau-2L\ell\tau-L\tau^2}{2}=\frac A2,\qquad
b=\frac{\delta\tau+2L\ell\tau+L\tau^2}{2}.
```

For $`\tau>0`$, the chosen interval ensures $`a\ge 0`$. The phase condition gives $`a+b=\delta\tau\le\pi`$, so $`[a,b]\subseteq[a,\pi-a]`$. The correct outcome probability is at least $`(1+\sin a)/2`$ for every admissible trajectory. The hard pair attains the bound. When $`\tau=0`$, a fair guess attains the theorem's value.

## Observation length and latency

If $`0\lt T\lt\Delta/(2L)`$, the whole accessible interval contributes and $`A=\Delta T-LT^2`$. If $`T\ge\Delta/(2L)`$, the separation saturates at $`A=\Delta^2/(4L)`$. Older history then gives no extra worst-case information under the phase condition. In particular, $`\delta\le 2L\ell`$ allows opposite endpoints with identical accessible histories. At $`L=0`$ there is no latency penalty, and the theorem reduces to discrimination of two constant detunings using the full window. The matching converse and Ramsey value above cover $`\delta\tau\le\pi`$.

For the single-probe error order beyond this phase condition at a positive fraction of the drift delay, see [the repeated-Ramsey theorem](phase-wrap.md).
