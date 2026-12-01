# Reproduce the finite checks

Run these commands from the repository root with Python 3.10 or later. The script uses only the standard library.

```bash
python3 -B verification/check_endpoint.py
python3 -B verification/check_phase_wrap.py
```

The checks numerically integrate the clipped trajectory pair, including cases with a finite observation window, a blind delay, and vanishing drift. They compare the Ramsey success probability with the closest pair's trace distance and check the attainable phase interval using additional Lipschitz paths. A small state-vector simulation implements the GHZ preparation, local $R_Z$ gates, inverse CNOTs, and readout. The suite also evaluates the product-group trace distance and the finite binomial vote. For gaps above the sufficient threshold, it checks that shortening the exposure reaches the target phase without aliasing.

The nonideal-readout checks cover separated and overlapping circular phase arcs, the squared Gaussian drift separation, and the change in readout gain from randomized offset removal.

Use the single-probe calculator within the theorem's phase range $`\delta\tau\le\pi`$.

```bash
python3 -B verification/check_endpoint.py single \
  --gap 2 --slope 1 --horizon 1.4 --delay 0.2
```

This gives an exposure of $0.8$, an action of $0.64$, a positive phase interval of $[0.32,1.28]$, and a worst-pair success probability of about $0.6573$.

Use the grouped calculator for zero delay and fixed groups of at most the stated size.

```bash
python3 -B verification/check_endpoint.py grouped \
  --probes 32 --group-size 4 --slope 1 --horizon 1
```

This uses eight four-probe groups and designs a gap of about $1.1892$. The minimum binomial-vote success at that gap is about $0.9790$. The design selects a convenient sufficient gap for the target confidence.

## Error exponent checks

`check_phase_wrap.py` checks admissibility and action of the hard ramps in finite and saturated horizons. Exact rational weights reproduce polynomials up to the stated interpolation degree. A driven two-window Bloch simulation checks the response of noncommuting control and the derivative bound in that instance. The script also computes a Poisson-binomial majority error over distinct shot biases. The worked case uses 128 resets of the same active probe and has worst-case error $`0.002271032295`$ for that vote.

The general error law follows from [short Ramsey votes and the all-control interpolation bound](../science/phase-wrap.md).

The general guarantees follow from the [single-probe proof](../science/minimax.md), the [fixed-group proof](../science/probe-groups.md), and the [nonideal-readout analysis](../science/nonideal-readout.md).
