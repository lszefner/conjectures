"""Exact upper and lower bounds for the signed period-120 fixed-divisor problem.

Python 3.10+ standard library. The output is independent of the Volas search.
"""
from math import gcd

N = 120
PRIMES = (5, 7, 11, 13, 31, 41, 61, 241)


def phase_masks(p):
    rows = {}
    for k in range(N):
        value = pow(2, k, p)
        for ell in range(N):
            rows[value] = rows.get(value, 0) | 1 << (N * k + ell)
            value = (3 * value) % p
    if sum(x.bit_count() for x in rows.values()) != N*N:
        raise ArithmeticError("incomplete partition")
    return rows


def representatives(primes):
    # The remaining translations fix every phase chosen in earlier rows.
    stabilizer = (1 << (N*N)) - 1
    for p in primes:
        masks = phase_masks(p)
        factors = [h for h, bits in masks.items() if bits & stabilizer]
        seen = set()
        choices = []
        for h in sorted(masks):
            if h in seen:
                continue
            orbit = {h*f % p for f in factors}
            if seen & orbit or h not in orbit:
                raise ArithmeticError("bad orbit")
            seen.update(orbit)
            choices.append((h, masks[h], masks.get(p-h,0)))
        if seen != set(masks):
            raise ArithmeticError("missing phase")
        yield choices
        stabilizer &= masks[1]


def optimum():
    from itertools import product

    rows = list(representatives(PRIMES))
    sizes = [len(row) for row in rows]
    print("Choices by depth", sizes)
    ys, zs = rows[-2:]
    cross = max(((a & d) | (b & c)).bit_count()
                for _, a, b in ys for _, c, d in zs)
    print("Maximum cross term", cross)
    best = -1
    for prefix in product(*rows[:-2]):
        u = v = 0
        for _, a, b in prefix:
            u |= a
            v |= b
        base = (u & v).bit_count()
        extra = max(((u | c) & (v | d)).bit_count() for _, c, d in zs) - base
        for h, a, b in ys:
            x, y = u | a, v | b
            # A new hit from Z alone or a pair of opposite signs from Y and Z.
            if (x & y).bit_count() + extra + cross <= best:
                continue
            for k, c, d in zs:
                n = ((x | c) & (y | d)).bit_count()
                if n > best:
                    best = n
                    witness = [t[0] for t in prefix] + [h, k]
    return best, witness


def check(ok):
    if not ok:
        raise ArithmeticError("signed certificate check failed")


def verify(phases, m, expected):
    from math import prod

    check(len(phases) == len(PRIMES) and m % 6 == 1 and m - 1 > max(PRIMES))
    for p, h in zip(PRIMES, phases):
        check(h in phase_masks(p) and (m * h + 1) % p == 0)
    q = prod(PRIMES)
    check(6 * q == 561109679130)
    terms = (m * 2**k * 3**ell for k in range(N) for ell in range(N))
    n = sum(gcd(x + 1, q) > 1 and gcd(x - 1, q) > 1 for x in terms)
    check(n == expected)
    print(phases, m, n)


if __name__ == "__main__":
    for p in PRIMES:
        check(all(p % d for d in range(2, p)))
        check(p - 1 in phase_masks(p))
        check(pow(2, N, p) == pow(3, N, p) == 1)
    verify([1] * 8, 935182798549, 3481)
    verify([1, 2, 1, 1, 30, 3, 1, 1], 785713321249, 3730)
    verify([1, 3, 10, 1, 1, 6, 1, 6], 1071441450949, 3730)
    best, witness = optimum()
    check(best == 3730)
    print("Maximum", best, "of", N*N, "with representative", witness)
