# Prime differences from powers of two

**Archive note · [Problem 1142](https://www.erdosproblems.com/1142)**

Does any integer n > 105 make n − 2ᵏ prime for **every** integer k ≥ 1 with 2ᵏ < n? Are there infinitely many such n? For example, 21 qualifies because its differences are 19, 17, 13 and 5.

## Two complete blocks

The archive’s modular sieve excluded **every integer from 2¹²⁸ through 2¹³⁰ inclusive**. This calculation covers just those two blocks. It does not certify the entire range between 105 and their start.

For m = 128 or 129, write n = 2ᵐ + d with 0 < d < 2ᵐ. The allowed exponents are exactly 1 through m. Even n > 4 fail at k = 1, which also handles the endpoints. The first 1,000 offsets in each block were checked separately. For larger d every difference exceeds 1,000, so a prime divisor at most 997 always proves compositeness.

For instance, powers of two cycle through 2, 4, 3, 1 modulo 5. Unless 5 divides n, one of the first four differences has that proper divisor. Applying the same argument wherever the powers exhaust the nonzero residues forces divisibility by all 14 primes

**3, 5, 11, 13, 19, 29, 37, 53, 59, 61, 67, 83, 101, 107.**

For the remaining primes up to 997, each residue 2ᵏ is forbidden. The calculation combined allowed residues by the Chinese remainder theorem and filtered the resulting odd multiples of the 14-prime product. Neither block had a survivor.

## A separate restriction by recurrence

For sequences defined by adding the previous two terms, the archive gives complete lists of qualifying positive values. Starting from 0, 1 (Fibonacci), they are 1, 2 and 21. Starting from 2, 1 (Lucas), they are 1, 2, 4 and 7. The test is vacuous for 1 and 2. Neither classification controls arbitrary integers, and the sieve gives no exclusion beyond its upper endpoint. Neither question was settled here.

The archive cites the [original formulation](https://www.renyi.hu/~p_erdos/1977-26.pdf#page=8) and the [sequence record](https://oeis.org/A039669) for context.
