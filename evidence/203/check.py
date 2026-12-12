"""Check the period-120 optimum and its ten-prime corollary. Python 3.10+."""
from fractions import Fraction
from itertools import product
import json
from math import gcd, isqrt, prod
from pathlib import Path

P = (5, 7, 11, 13, 31, 41, 61, 241)
N = 120
SQUARE = range(N * N)


def check(test):
    if not test:
        raise ValueError("certificate or bound failed")


def verify_witness():
    phases = json.loads(Path(__file__).with_name("certificate.json").read_text())
    check(type(phases) is list and len(phases) == len(P))
    for p in P + (23, 47):
        check(all(p % d for d in range(2, isqrt(p) + 1)))
    g = gcd(2**N - 1, 3**N - 1)
    check(g == 5 * prod(P))
    m, modulus = 194774158519, 561109679130
    check(modulus == 6 * prod(P) and m % 6 == 1 and m > max(P))
    for h, p in zip(phases, P):
        check(type(h) is int and 0 < h < p and (m*h + 1) % p == 0)
    # Test the actual terms by gcd, independently of the phase search.
    def count(a):
        return sum(gcd(1 + a * (2**k) * (3**l), g) > 1
                   for k,l in product(range(N), repeat=2))
    check(count(-1) == 7572 and count(m) == 7808)
    b, step = 56305742071519, 606559563139530
    check(b % modulus == m and step == modulus * 23 * 47)
    check(gcd(b, step) == 1)
    density = Fraction(7808, N*N)
    for p, d in ((23,11), (47,23)):
        check((b + 1) % p == 0 and gcd(N, d) == 1)
        check(next(i for i in range(1,p) if pow(2,i,p) == pow(3,i,p) == 1) == d)
        check(len({pow(2,i,p) for i in range(d)}) == d)
        density += (1 - density) / d
    check(gcd(11,23) == 1 and density == Fraction(623,1035))


def representatives():
    shifts = SQUARE
    for p in (5, 7, 11, 31, 13, 41, 61, 241):
        values = [pow(2,k,p) * pow(3,l,p) % p
                  for k,l in product(range(N), repeat=2)]
        subgroup = {values[i] for i in shifts}
        shifts = [i for i in shifts if values[i] == 1]
        phases = set(values)
        masks = []
        while phases:
            h = min(phases)
            phases -= {h*x % p for x in subgroup}
            masks.append(sum(1 << i for i,v in enumerate(values) if v == h))
        yield masks


def verify_bound():
    groups = list(representatives())
    check(list(map(len, groups)) == [1,1,2,2,6,20,60,60])
    for a,b,c,d,e,f in product(*groups[:6]):
        prefix = a | b | c | d | e | f
        # The last prime can add at most this many cells, even before 61.
        gain = max((prefix | z).bit_count() for z in groups[7]) - prefix.bit_count()
        for y in groups[6]:
            partial = prefix | y
            if partial.bit_count() + gain > 7808:
                check(all((partial | z).bit_count() <= 7808 for z in groups[7]))


if __name__ == "__main__":
    verify_witness()
    verify_bound()
    print("Verified: baseline 7572, optimum 7808/14400 = 122/225, ten-prime optimum 623/1035.")
