# Erdős #273 · finite avoidance through 750,000

Choose one arbitrary residue class modulo p−1 for each prime 5 ≤ p ≤ 750,000.
**Conditional on the bounds detailed below, some integer avoids all those classes.**
This includes any subfamily, since one can fill missing classes arbitrarily.
The conclusion concerns this finite cutoff only. The probability margin is under
a constructed distribution and gives no natural density estimate.

## Reproduction

Read [the proof](proof.md) and run [check.py](check.py) with Python 3.11 or later,
standard library only, assertions enabled. From this directory the full command is

    python3 -IBS check.py

An assertion failure or interrupted run leaves the calculation unverified.
The default runs the following stages in order. Each can also be run alone.

| Command | What it checks | What it assumes from earlier stages |
|---|---|---|
| `python3 -IBS check.py ordinary` | Reduction at 700,000, 47 ordinary integrals and the needed maxima over parity choices | None |
| `python3 -IBS check.py masks` | Early branches, masked integrals, five credits and starting margin | Ordinary and prefix tables, with ordinary groups 5 through 19 independently recalculated here |
| `python3 -IBS check.py extension` | Both reductions, inclusion, new coordinate, direct and conditional charges, final margin | Ordinary terms and five final credits at 700,000 |

[base.json](base.json) contains the chosen hurdles T and selected rows, followed
in the calculation by the ordinary terms, prefix maxima (triple and five),
case credits and slack. [extension.json](extension.json) gives the chosen state
widths, group charges and slack. The full check validates the numerical bounds
from the chosen parameters. It uses exact integers and fractions for decisions.
Decimal ppm values are for display. The proof of the probability inequalities
and the interpretation of the program remain subject to mathematical review.

| Checkpoint | Margin or cost in parts per million |
|---|---:|
| 700,000 after the five cases | +6482.235603 |
| 58 additional low-group classes | −488.866942 |
| 777 additional classes in 39 higher groups | −5788.402015 |
| 750,000 remaining | **+204.966647** |

The expected exact final margin is

    2933139067725937759417738321226378004739746463 / 14310323737562248060183959730808652408928862208000

This calculation proceeds directly from 700,000 to 750,000. It uses no earlier
cutoff as a lemma. The earlier finite conclusions follow by restriction if
the final bound holds. Intermediate margins at other cutoffs are neither
summed nor needed. The witnesses here are choices of numerical bounds and
finite partitions. The argument works uniformly over the assigned residues
and does not specify a single integer that works for every assignment.
