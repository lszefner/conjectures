"""Exact upper and lower bounds for the period-120 fixed-divisor problem.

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
            choices.append((h, masks[h]))
        if seen != set(masks):
            raise ArithmeticError("missing phase")
        yield choices
        stabilizer &= masks[1]


def optimum(primes):
    options = list(representatives(primes))
    upper = [0] * (len(options)+1)
    for i in reversed(range(len(options))):
        upper[i] = upper[i+1] + max(bits.bit_count() for _, bits in options[i])
    best, witness = -1, ()
    def visit(i, covered, phases):
        nonlocal best, witness
        n = covered.bit_count()
        if n + upper[i] <= best:
            return
        if i == len(options):
            best, witness = n, phases
            return
        for phase, mask in options[i]:
            visit(i+1, covered | mask, phases + (phase,))
    visit(0, 0, ())
    return best, witness, [len(row) for row in options]


if __name__ == '__main__':
    value = gcd(2**N - 1, 3**N - 1)
    for p in PRIMES:
        if value % p or any(p % d == 0 for d in range(2, p)):
            raise ValueError("invalid prime list")
        while value % p == 0:
            value //= p
    if value != 1:
        raise ValueError("missing prime")
    best, witness, sizes = optimum(PRIMES)
    print("Choices by depth", sizes)
    print("One maximizer", witness)
    print("Maximum", best, "of", N*N)
