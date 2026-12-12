# Adjacent intervals with product one modulo a prime

**Archive note · [Problem 1056](https://www.erdosproblems.com/1056)**

For every k ≥ 2, can we find a prime p and k nonempty intervals of consecutive positive integers, abutting without gaps or overlaps, whose products are all 1 modulo p?

No interval can contain a multiple of p. Translate the whole chain by a multiple of p into [1, p−1]. The product from a+1 through b equals b! divided by a! modulo p. So **k intervals require k+1 distinct cuts with the same nonzero factorial residue**. Allowing cut 0 admits the singleton {1} as a first interval. For instance, cuts 0, 1, 3 work modulo 5.

## Four separated cuts

Fix 0 < c < 1/6. The archive gives a written argument that for every sufficiently large odd n, some prime p dividing n!−1 gives four positive cuts of residue 1 with each successive gap greater than c log n.

Indeed p > n. Pairing the last j factors of (p−1)! with their negatives gives j!(p−1−j)! ≡ (−1)^(j+1) modulo p. Apply this at j = 1 and n. The candidate cuts are 1, n, p−1−n and p−2. After sorting, their smallest gap is

`min(n−1, p−n−2, |p−1−2n|)`.

If p ≥ 3n the gap is n−1. Otherwise, when all prime factors are below 3n, the argument uses a [2-adic logarithm bound](https://arxiv.org/pdf/1704.00432#page=4) on (n!−1)²−1 to obtain at least (1−o(1)) log n / log log n distinct prime factors. Bad primes lie within c log n above n+2 or within c log n of 2n+1. A [short-interval prime bound](https://doi.org/10.1112/S0025579300004708) puts at most (6c+o(1)) log n / log log n primes there. This leaves a good divisor.

## What the counts establish

Four cuts give three intervals. Separately, the archive gives two adjacent intervals of any prescribed common even length ≥ 4. Its census allowing cut 0 reaches 13 intervals and finds 52,163 as the least prime for 12. It also checked the [16-interval example](https://github.com/Paulee314/erdos1056/blob/7f2091f6e9a5cd9e2ff42ca52fbe782283898efc/README.md) at p = 169,916,011, with 17 positive cuts of residue 140,320,727. That check establishes existence only. Neither growing gaps nor a finite example proves unbounded multiplicity.
