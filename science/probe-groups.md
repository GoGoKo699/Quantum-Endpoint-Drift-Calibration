# Parallel probe groups

## Constant-error resolution

Use the [fixed-group model](model.md#parallel-probes-and-ideal-timing) with zero latency, $`n\ge 1`$ identical active probes, and groups of size at most $`1\le k\le n`$. For a fixed error target of $`1/3`$, the smallest endpoint gap permitting that error uniformly is of order

```math
\Theta\!\left(\max\left\{\sqrt L\,(nk)^{-1/4},\ \frac{1}{T\sqrt{nk}}\right\}\right).
```

The constants are independent of $`L,T,n,k`$. The lower bound applies to arbitrary controls within fixed groups, including a collective measurement of all groups. The upper bound uses independent GHZ groups and classical voting.

## Converse for arbitrary within-group controls

Take the [least distinguishable trajectories](minimax.md#least-distinguishable-trajectories) at $`\ell=0`$ and write $`A`$ for their integrated separation. For group $`j`$ of size $`m_j`$, the relative Hamiltonian is a conjugate of the trajectory difference times $`\sum_{i=1}^{m_j}Z_i/2`$. Its norm is $`m_j|\omega_+-\omega_-|/2`$. The angle bound for that group is $`m_j A/2`$.

Condition first on a classical preparation label, so the groups can be purified separately. Let $`D_j`$ denote the trace distance between the resulting pure output states of group $`j`$. The angle bound gives $`D_j\le m_j A/2`$, using $`D_j\le 1`$ when the angle bound exceeds one. The global pure outputs are products, so their trace distance $`D`$ satisfies

```math
D^2=1-\prod_j(1-D_j^2)\le\sum_jD_j^2
\le\frac{A^2}{4}\sum_jm_j^2\le\frac{A^2nk}{4}.
```

This upper bound and trace-distance convexity also apply to classical mixtures of product preparations. Tracing out purification systems and using a collective final measurement cannot increase distinguishability. Error at most $`1/3`$ on both least distinguishable trajectories requires $`D\ge 1/3`$, and hence $`A\ge 2/(3\sqrt{nk})`$.

## GHZ construction and voting

Set $`q=\lfloor n/k\rfloor`$ and use $`q`$ groups of size $`k`$, leaving any remaining probes in $`|0\rangle`$. Set the target phase separation per probe to

```math
a=\min\{\pi/4,2/\sqrt q\},\qquad A_*=2a/k.
```

For any supplied endpoint gap with $`A(\delta)\ge A_*`$, choose an exposure $`h\in[0,\tau(\delta)]`$ solving $`\delta h-Lh^2=A_*`$. The left-hand side is continuous and nondecreasing on this interval, with endpoints $`0`$ and $`A(\delta)`$. The duration can be computed by bisection on the interval, or directly as $`2A_*/(\delta+\sqrt{\delta^2-4LA_*})`$. This formula also gives $`A_*/\delta`$ at zero drift. If $`A(\delta)=A_*`$, use $`h=\tau(\delta)`$.

In each used group, prepare

```math
|\mathrm{GHZ}_k\rangle
=\frac{|0\rangle^{\otimes k}+|1\rangle^{\otimes k}}{\sqrt 2}
```

at the start of the most recent $`h`$ of the observable interval. This is a Hadamard on the first qubit followed by $`k-1`$ CNOTs to the other qubits. All groups interrogate the common detuning for the same $`h`$. Undo the CNOTs after interrogation and measure $`Y`$ on the first qubit. The group acts as a Ramsey probe with phase $`k\phi`$. It votes for the positive label on a positive result. Each group uses $`2(k-1)`$ CNOTs, one Hadamard for preparation, one binary $`Y`$ measurement, and $`k`$ active probes. Each readout can use $`S^\dagger`$ and a Hadamard followed by a computational-basis measurement. Group preparations, interrogations and readouts can run in parallel. The total classical postprocessing is linear in the number of group votes.

The group phase condition holds for this duration. For $`L\gt 0`$, $`h\le\delta/(2L)`$ implies $`\delta h\le 2A_*`$. For $`L=0`$, $`\delta h=A_*`$. In either case $`k\delta h\le 4a\le\pi`$. The [Ramsey phase argument](minimax.md#ramsey-construction-and-phase-condition) gives correct-vote probability at least $`(1+\sin a)/2`$ for each group. Conditioned on the trajectory, the group outcomes are independent.

If $`q\le 6`$, one group already has success above $`0.85`$. If $`q\ge 7`$, take a majority of the votes, breaking ties fairly. Concavity of sine on $`[0,\pi/4]`$ gives an advantage per group of at least $`c/\sqrt q`$, where $`c=\sin(\pi/4)/(\pi/4)`$. The probability that at most half the votes are correct is at most $`\exp(-2c^2)\lt 0.2`$ by Hoeffding's inequality. This achieves the target at $`A_*=\Theta((nk)^{-1/2})`$ because $`qk\le n\lt(q+1)k\le 2qk`$.

## Finite-horizon crossover

For $`L>0`$, the accumulated separation is

```math
A(\delta)=\begin{cases}
\delta T-LT^2,&T\lt\delta/(2L),\\
\delta^2/(4L),&T\ge\delta/(2L).
\end{cases}
```

It lies between one half of $`\min\{\delta T,\delta^2/(4L)\}`$ and that minimum. It is continuous and strictly increasing in $`\delta`$. Solving for $`A(\delta)=\Theta((nk)^{-1/2})`$ gives the resolution stated above. At $`L=0`$, $`A=\delta T`$ and only the finite-window term remains. When $`T`$ is large enough for the drift term to dominate, increasing $`T`$ gives no further order improvement. The gap scales as $`n^{-1/4}`$ for separate probes and $`n^{-1/2}`$ for a fully coherent group at fixed $`L>0`$ and sufficiently long $`T`$.
