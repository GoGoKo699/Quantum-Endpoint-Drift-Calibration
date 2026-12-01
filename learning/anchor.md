# Educational anchor

Easwar Magesan, Alexandre Cooper, Honam Yum, and Paola Cappellaro, *Reconstructing the Profile of Time-Varying Magnetic Fields with Quantum Sensors*, Physical Review A **88**, 032107 (2013). [Journal article](https://doi.org/10.1103/PhysRevA.88.032107) · [Author-hosted full text](https://web.mit.edu/pcappell/www/pubs/Magesan13.pdf) · [arXiv:1305.6604](https://arxiv.org/abs/1305.6604).

## Read these sections

| Anchor section | Concept to bring into the project | Project application |
| --- | --- | --- |
| Section II, opening and Eqs. (2.1)–(2.3) | A longitudinal field accumulates a relative qubit phase. The terminal quadrature has a sinusoidal response with a finite unambiguous range. | [Observation model](../science/model.md) and [Ramsey construction](../science/minimax.md). |
| Section II, Fig. 1 and the following pulse construction | Instantaneous flips change the sign of a longitudinal interaction, so a qubit can read a chosen time integral. | [The recent-window choice](../science/minimax.md) uses one contiguous exposure and makes its accessible times explicit. |
| Section IV, opening discussion of sensitivity | Interrogation duration, readout statistics and the error measure all matter to a resource comparison. | [Probe groups](../science/probe-groups.md) and [clocked and noisy readout](../science/nonideal-readout.md). |

## Translate the model

In the anchor’s rotating-frame Hamiltonian the coefficient of $`Z`$ is $`\gamma b(t)`$. The project writes the coefficient as $`\omega(s)/2`$, with $`s`$ denoting age before the correction time. Thus the equivalent angular detuning is $`\omega(s)=2\gamma b(t)`$ in the unmodulated interval. In the project’s convention the two computational states pick up opposite half-phases. Their **relative** phase is the integral of $`\omega`$ over the selected past interval.

The anchor reconstructs a time profile by measuring several chosen temporal coefficients. The calibration task starts with a known pair of possible endpoint detunings and a bound on how far either can drift into the past. One selected phase integral then suffices in the stated regime. To see why its duration is optimal, construct the two admissible histories that approach one another as fast as the drift bound permits. The integral of their gap bounds distinguishability for every one-probe controller. The Ramsey readout reaches this bound when the entire admissible phase arc retains the required quadrature separation. [Proof](../science/minimax.md).

When the accessible phase arc wraps, split the recent time into shorter intervals with a uniform sign and phase bias. Each separate phase integral has the same physical meaning as in the anchor. Their majority estimates one endpoint label, and an interpolation bound on the continuous response of an arbitrary controller limits the best possible error order. [Long-window theorem](../science/phase-wrap.md).

Return to the [30-milestone learning map](README.md).
