# Can a composite number’s totient divide its predecessor?

**Archive note · [Original question](https://doi.org/10.1090/S0002-9904-1932-05521-5)**

Let φ(N) count the integers from 1 through N coprime to N. Can a composite N satisfy φ(N) ∣ N−1? Such an N must be odd because φ(N) is even for N > 2. It must also be squarefree, since p² ∣ N would force p to divide both φ(N) and N.

Without any smoothness assumption, the archive bounds N in terms of the number b of its distinct prime divisors that are **not** of the form `2^(2^j) + 1` for integers j ≥ 0. Its written bound is b ≥ 1 and `N < (2^34 · b)^(3^b − 1)`.

## When every prime divisor of φ(N) is at most 37

Under this extra hypothesis, the archive reduces H = N−1 to **a ninth power or a 33rd power**. It obtains H = 2φ(N) with prime divisors exactly 2, 3, 11, 23, 29, 31 and 37. When H = x³³ is outside the ninth powers, both 13 and 139 must divide x²−x+1.

Write H = yᵍ with g maximal. The reduction gives odd g. To see why its prime factors are restricted, take a prime r dividing g and write H = zʳ. Then z is divisible by every prime in H. The integer

`F = (z^r + 1)/(z + 1)`

exceeds r since z ≥ 6 and F ≥ z^(r−2)(z−1)+1. As F divides squarefree N, it has a prime divisor p different from r. The order of z modulo p divides 2r and cannot divide r. Order two would give z ≡ −1 modulo p and hence F ≡ r modulo p by the alternating polynomial expansion. Thus the order is 2r. It follows that r ∣ p−1 ∣ φ(N), leaving only **3, 11, 23, 29, 31 and 37**.

## A count for each base

Using 603 prime witnesses across the 15 pairs of these primes, the archive’s arithmetic checks exclude two distinct primes each occurring in g with multiplicity at least 35. Sharper pairwise bounds give at most **58,870,798 possible positive exponents m per fixed integer u > 1** for composite solutions N = uᵐ + 1 with 37-smooth totient.

Indeed m divides g. Fix a prime of largest multiplicity in m and the other five multiplicities. The remaining choices form a divisibility chain with odd quotients, so the corresponding N also divide one another. Along strict divisibility between squarefree candidates, N/φ(N) increases as new prime factors enter. Yet 2 + 1/φ(N) decreases. Equality permits at most one solution per chain.

Each entry k below excludes (qr)ᵏ dividing g for the row and column primes q and r. For a chosen prime of largest multiplicity, each other multiplicity must be below its entry k. Multiplying the five bounds in each row and adding the six products gives the stated count, breaking ties in a fixed order.

| Prime | 3 | 11 | 23 | 29 | 31 | 37 |
|---|---:|---:|---:|---:|---:|---:|
| 3 | — | 19 | 22 | 29 | 34 | 35 |
| 11 | 19 | — | 19 | 27 | 19 | 18 |
| 23 | 22 | 19 | — | 23 | 27 | 20 |
| 29 | 29 | 27 | 23 | — | 28 | 30 |
| 31 | 34 | 19 | 27 | 28 | — | 24 |
| 37 | 35 | 18 | 20 | 30 | 24 | — |

Two arithmetic replays agreed. Lean checked a group-order step only. The count gives no upper cutoff on m. Both power cases and the unrestricted question remain unresolved in this archive.
