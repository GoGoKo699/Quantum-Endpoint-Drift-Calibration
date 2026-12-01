# One-probe error exponent beyond phase wrapping

A long Ramsey exposure can wrap the two allowed phase intervals around the circle. The same active probe can instead make several short measurements in one traversal of the recent observation window. This gives exponentially small error at a rate set by the observation time and the drift bound. A family of admissible detunings gives a matching order for arbitrary controls.

## Error law

Use the [ideal one-probe model](model.md#admissible-protocols-and-error), including resets and feedback, with known gap $`\delta>0`$, drift bound $`L>0`$, latest accessible age $`\ell`$, and horizon $`T`$. Suppose

```math
\frac18\le\frac{L\ell}{\delta}\le\frac14,\qquad
D=\delta\min\{T,\delta/L\}.
```

Write $`\varepsilon_\star=1-P_\star`$ for the optimal worst-case error. There are absolute constants $`c,C>0`$ such that, for $`D\ge 16`$,

```math
e^{-CD}\le\varepsilon_\star\le e^{-cD}.
```

In particular, a positive finite delay in this regime precludes perfect calibration at finite $`D`$. The law covers observation windows outside the phase condition in the [exact short-window theorem](minimax.md). It gives the order of the logarithmic error, with separate finite bounds below.

## Repeated measurements in the recent window

Let $`S=\min\{T,\delta/(8L)\}`$. On the most recent $`S`$ of the accessible interval, every positive history obeys

```math
\begin{aligned}
\frac{\delta}{8}
&\le\frac{\delta}{2}-L(\ell+S)\le\omega(s),\\
\omega(s)&\le\frac{\delta}{2}+L(\ell+S)\le\frac{7\delta}{8}.
\end{aligned}
```

The corresponding negative interval is its reflection. Subdivide the recent window into $`M=\lfloor\delta S\rfloor`$ full consecutive intervals of duration $`1/\delta`$, leaving any remainder idle. Reset and prepare $`|+\rangle`$ at the start of each interval, let the native detuning act, and measure $`Y`$ at its end. Under the positive hypothesis each measured phase is between $`1/8`$ and $`7/8`$ radians. The negative interval gives the opposite sign. In both cases, the probability of a correct vote is at least $`1/2+\sin(1/8)/2`$.

The votes are independent conditional on the fixed history, since each reset prepares a fresh state. Their biases may differ. Majority vote with fair tie breaking and Hoeffding's inequality give

```math
\varepsilon_\star\le
\min\!\left\{\frac12,\exp\!\left(-\frac{M\sin^2(1/8)}{2}\right)\right\}.
```

This protocol uses one active qubit, $`M`$ fresh preparations, $`M`$ binary measurements, and total exposure $`M/\delta\le S`$. The model assigns zero elapsed time to pulses, reset and readout. Since $`S\ge\min\{T,\delta/L\}/8`$, we have $`M\ge D/16`$ when $`D\ge16`$. The upper bound follows with $`c=\sin^2(1/8)/32`$.

## A family of admissible histories

Set $`W=\delta/(2L)`$ and write $`f(u)=(1-u/W)_+`$. For either sign of $`\lambda\in[3\delta/8,\delta/2]\cup[-\delta/2,-3\delta/8]`$, use the accessible trajectory

```math
\omega_\lambda(\ell+u)=\lambda f(u),\qquad 0\le u\le T.
```

Join $`\omega_\lambda(\ell)=\lambda`$ linearly to the exact endpoint $`\omega_\lambda(0)=\mathrm{sgn}(\lambda)\delta/2`$. The change during the latency interval is at most $`\delta/8\le L\ell`$. The ramp slope has magnitude at most $`(\delta/2)/W=L`$. Both pieces therefore satisfy the drift bound, including the junction. The accessible ramp carries amplitude-time integral

```math
B=\int_0^T f(u)\,du
=\begin{cases}
T-T^2/(2W),&T\le W,\\
W/2,&T>W .
\end{cases}
```

It is comparable to $`\min\{T,\delta/L\}`$ and stops growing once the ramp reaches zero. This adversarial family limits the benefit of older observations.

## Bound the response of an arbitrary controller

Fix any allowed protocol and let $`p(\lambda)`$ be its probability of reporting the positive endpoint when the probe sees $`\lambda f(u)`$. Define the response for all real $`\lambda`$ using this accessible signal. The protocol has no access to its extension across the delay.

On the full state space of the active probe, ancillas and measurement records, the parameter-dependent part of the generator is $`\lambda f(u)\mathcal K`$, where $`\mathcal K(X)=-i[Z/2,X]`$. Its trace-norm bound on Hermitian inputs is $`\|\mathcal K(X)\|_1\le\|X\|_1`$. The intervening real-$`\lambda`$ evolutions and control instruments, with all outcomes retained as records, are trace preserving and completely positive, and contract this norm. Conditional controls and resets act on the full registers as parameter-independent operations. Controls that move the coupling to a different register keep the same one-probe generator norm.

Differentiating the controlled evolution at a fixed real $`\lambda`$ gives an ordered integral with $`m`$ insertions of $`f(u)\mathcal K`$ and a factor $`m!`$. Every intervening operation is still the full propagation at that value of $`\lambda`$. Its norm contraction bounds the ordered integral by $`B^m/m!`$. Taking the final report probability gives

```math
|p^{(m)}(\lambda)|\le B^m,\qquad m\ge1.
```

The same argument applies with continuously controlled dynamics. A limit of finite control and measurement protocols preserves the interpolation inequality used below, since it involves only finitely many evaluations of the report probability and the same uniform remainder bound. The derivation also covers a common probability mixture of protocols.

## Interpolate the two decision bands

If the protocol has worst-case error $`\varepsilon`$, its response $`q=1-p`$ is at most $`\varepsilon`$ on the positive amplitude band, and $`q(-\delta/2)\ge1-\varepsilon`$.

Take $`N=\max\{2,\lceil 2e B\delta\rceil\}`$ equally spaced interpolation nodes in $`[3\delta/8,\delta/2]`$, and let $`P`$ interpolate $`q`$ on those nodes. Put $`x=-\delta/2`$. Each numerator factor of the Lagrange weights at $`x`$ is at most $`\delta`$. The node spacing is $`\delta/[8(N-1)]`$. The sum of the absolute weights is therefore at most

```math
\frac{[16(N-1)]^{N-1}}{(N-1)!}
\le (16e)^{N-1}.
```

The real-variable interpolation remainder on the interval from $`x`$ to the largest node satisfies

```math
|q(x)-P(x)|\le
\frac{(B\delta)^N}{N!}
\le 2^{-N}.
```

Combining the two bounds yields the explicit converse

```math
\varepsilon\ \ge\
\frac{1-2^{-N}}{1+(16e)^{N-1}}.
```

Since $`B\delta\le D`$, this implies $`\varepsilon_\star\ge e^{-CD}`$ for an absolute $`C`$ in the stated range. The obstruction beyond phase wrapping uses a continuous band of histories for one label and a history with the other label. The finite error is forced by the limited response variation across amplitudes, even when a particular opposite-label pair can be separated by its accumulated phase.

## Worked values

Take $`\delta=32`$, $`L=1`$, $`\ell=6`$ and $`T=40`$ in compatible angular-frequency and time units. The short-window choice has $`\tau=10`$ and $`\delta\tau=320`$. The new protocol instead uses the latest four units of time for 128 separate exposures of duration $`1/32`$. On the least favorable positive history over those times, the finite majority error is approximately $`2.271\times10^{-3}`$. The [verifier](../verification/README.md#error-exponent-checks) computes that error directly and tests the response and ramp formulas.

[Model](model.md) · [Exact short-window law](minimax.md) · [References](../references/README.md)
