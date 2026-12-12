# Can shifted primes cover every integer?

**[Erdős problem 273](https://www.erdosproblems.com/273) · Finite bound under review**

For each prime p ≥ 5, you can choose one remainder modulo p−1. Can finitely many of these choices cover all integers?

Our calculation gives the following conditional bound. **If every prime used is at most 750,000, there is always an integer that escapes.** The escaping integer can depend on the chosen remainders. This leaves the question with larger primes unresolved.

## How the bound works

Throw away moduli that can be handled later by choosing a single digit in a prime base. Of the original moduli, 14,773 survive. The proof constructs a probability distribution on integers modulo their least common multiple. At each prime, it favors residues avoiding the next group of classes, with a cap on how much probability it may assign to one residue.

We need the probability of hitting any class to be strictly below one, for every assignment. Counting each hit individually overcharges the same integers. Splitting into five cases and bounding overlaps reduces the charge. The final calculation starts at 700,000 and includes 835 further moduli.

| Step | Remaining margin in parts per million |
|---|---:|
| Five cases at 700,000 | 6,482.235603 |
| After 58 additional low-group classes | 5,993.368661 |
| After 777 further classes | **204.966647** |

This positive margin is for the constructed distribution. It gives no estimate of the fraction of all integers that escape. The conclusion depends on the probability argument in the [proof](../evidence/273/proof.md). The [replay guide](../evidence/273/README.md) and [checker](../evidence/273/check.py) cover the numerical steps, including the earlier estimates.

## What changed during the search

At 175,000 a restricted search over numerical parameters could not reach a positive margin. Allowing different proof steps let us take credit for forced overlaps. Later versions worked through 250,000, 300,000, 500,000, 600,000 and 640,000. These intermediate checkpoints are subsumed by the final calculation.

The timed work reached 700,000. Both timed attempts at 740,000 fell short. Subsequent analysis tightened the count of unresolved cases and improved the most restrictive branch, passing 740,000 and then 750,000. These extensions are follow-up calculations. They receive no credit in the timed comparison.
