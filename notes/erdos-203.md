# How much can eight primes cover?

**[Erdős problem 203](https://www.erdosproblems.com/203) · Fixed prime divisors**

Can one positive integer m coprime to 6 make 1 + m·2ᵏ·3ˡ composite for every pair of nonnegative exponents k and l?

An approachable first step is to choose primes in advance and ask how often at least one of them divides the expression. For the eight primes whose powers of 2 and 3 both repeat after 120 steps, the best possible coverage is **7,808 of 14,400 pairs**. Adding 23 and 47 raises the exact fraction to **623/1035** for that list of ten. A pair that escapes this test could still have a divisor outside the list.

## How we found it

For each prime p, choose a target h so the prime divides the expression whenever 2ᵏ·3ˡ has remainder h modulo p. The starting choice h = 1 for every prime covers 7,572 pairs. In a single local Volas run, GPT-6.3 Astra High found a choice covering **236 more pairs**. The run reached verified status in 37.263 seconds. The provider reported 9,036 input tokens including 6,912 cached, and 1,045 output tokens.

That timer covers the search and its coverage check. The exhaustive proof of optimality and the ten-prime extension were separate calculations. This was a single study with no timed comparison arm.

## Proof and reproduction

Read the [finite proof](../evidence/203/README.md) for the multipliers, the symmetry argument and the extension. The [certificate checker](../evidence/203/check.py) counts actual divisors and bounds all remaining choices. A [second search](../evidence/203/optimal.py) independently maximizes coverage by pruning on the size of the remaining sets.

## What if both signs must work?

A related problem asks for both m·2ᵏ·3ˡ + 1 and m·2ᵏ·3ˡ − 1 to have a divisor among the same eight primes, using a single value of m. The two divisors may differ. The exact maximum falls to **3,730 pairs**. The [signed proof](../evidence/203/signed.md) gives two different maximizing choices and an [exhaustive check](../evidence/203/signed-check.py).

## Earlier work on common exponents

The next construction uses a different, much larger progression. It asks for entire rows and columns of pairs.

## An explicit progression

For the following constants, take m = a + jM for any integer j ≥ 0.

- a = `235578806100967190167481133108961452783647243209441154857559301765249283192454166327583404178899968538011500987`
- M = `263016270018998151905081978482725482091383004960893489461694519241390481901838987105236104279546225927946880810`
- H = `4500328423845625049780691507972054000`

Every such m is coprime to 6. The archive establishes compositeness whenever **either exponent is divisible by H**. Here is a compact way to check the certificate. For each ordered pair (b,c) = (2,3) or (3,2), form

`D = gcd(M, b^360 − 1, (c^H mod M) − 1)`.

In each direction, for i from 0 through 359 the number `gcd(D, 1 + a·b^i)` lies strictly between 1 and a. That divisor still works when i increases by any multiple of 360, when a is replaced by m, and when the monomial is multiplied by any power of cᴴ. This proves both infinite families with 720 small modular tests.

## How large can a common set be?

Call A thick if it contains arbitrarily long runs of consecutive nonnegative integers. The archive constructs a single thick A of natural density **1/H** for which every pair in A × A works for a set of multipliers of relative density one in this progression.

The written upper bound assumes the same thickness and relative density. A finite check with 39 congruence tests leaves only residue 0 modulo H with both its entire row and its entire column covered by primes above 3 dividing M. Thickness supplies a partner in any missing residue. The argument then uses [prime-counting and second-moment estimates](https://www.renyi.hu/~p_erdos/1979-12.pdf#page=3) to show that positive upper density in such a row or column would give prime values for too many multipliers. Thus A has upper density at most 1/H. The finite check alone proves only the congruence step.

For example, gcd(M, 1+6a) = 1 leaves (1,1) outside this divisor cover. Other divisors could still work. The sharp bound for a common thick set leaves the [single-multiplier question](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf#page=23) unresolved here.
