# Model and resources

## Endpoint hypotheses and observation window

Set the target time to zero and write $`s\ge 0`$ for the age of a past instant. A known rotating frame places the two endpoint hypotheses at $`\omega(0)=\pm\delta/2`$, where $`\delta\ge 0`$ is the known gap in angular-frequency units. Under either hypothesis, the deterministic trajectory satisfies

```math
|\omega(s)-\omega(u)|\le L|s-u|\qquad(0\le s,u\le\ell+T).
```

The Lipschitz bound $`L\ge 0`$, window length $`T>0`$, and delay $`\ell\ge 0`$ are given. Signal access consists of evolution under $`H(s)=\omega(s)Z/2`$ on a single probe for ages in $`[\ell,\ell+T]`$. The interval from the last available interrogation to the target has length $`\ell`$. The trajectory can differ between the two hypotheses.

## Admissible protocols and error

A protocol begins with a trajectory-independent state. It can use ideal controls, ancillas that do not couple to the signal, measurements, resets, and feedback determined by its own earlier outcomes. Each active probe couples to the signal at unit strength. Known controls may depend on the problem parameters and the clock. There is one traversal of the accessible interval. Operations before and after that traversal supply no additional trajectory information.

The protocol returns one endpoint label. Let $`\mathcal W_\pm`$ be the two sets of admissible trajectories. The minimax success probability is

```math
P_\star=\sup_\Pi\ \min_{h\in\{+,-\}}\ \inf_{\omega\in\mathcal W_h}
\Pr_\Pi(\widehat h=h\mid\omega).
```

The probability includes measurement outcomes and any classical randomness used by the protocol. The same protocol must work for every admissible trajectory. At $`\delta=0`$ the hypotheses coincide, so a fair guess attains the optimal success probability of $`1/2`$.

## Parallel probes and ideal timing

The parallel theorem uses $`\ell=0`$ and one common deterministic trajectory on all $`n`$ probes. A fixed partition splits the probes into groups of at most $`k`$ active probes, each with private ancillas. The initial state is a product across groups, or a classical mixture of such preparations. During signal access each group controls its own probes and ancillas using local records and any randomness shared before the shot. There are no intergroup messages or feedforward during this interval. The groups can combine their systems for any final measurement after signal access ends.

Preparation, control, and readout are ideal. The construction counts the signal exposure time, active probes, gates, and readouts. Gates and readout take zero elapsed time in the model. The parameter $`\ell`$ can represent a delay after interrogation, when no new signal information is available. Effects of finite-duration gates, decoherence, and readout errors fall outside the guarantees proved here.
