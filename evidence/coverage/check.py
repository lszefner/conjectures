"""Finite witness and counting bound for 80 tests of size 9 on 36 features."""
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import ceil, comb
from pathlib import Path


def require(condition):
    if not condition:
        raise ArithmeticError("certificate check failed")


def weight(r):
    return min(1, Fraction(6, r)) if r else 1


def line(r):
    return 3*r - 6 + Fraction(3*(r-4), 76)


def ceiling():
    for r in range(81):
        require(comb(r, 2) * weight(r) >= line(r))
    # For an intersection of size k>=3 the bound is affine in the sum of
    # pair weights S. Check its endpoints on [0, C(k,2)].
    for k in range(10):
        for s in (0, comb(k, 2)):
            require(2*(k-2)*s >= 3*(s-1))
    pairs = comb(36, 2)
    total = 80 * comb(9, 2)
    excess = ceil((pairs * line(Fraction(total, pairs)) - comb(80, 2)) / 6)
    require(excess == 286)
    return 80 * comb(9, 3) - excess


def verify(name, expected):
    tests = json.loads(Path(__file__).with_name(name + ".json").read_text())
    require(type(tests) is list and len(tests) == 80)
    for row in tests:
        require(type(row) is list and len(row) == 9)
        require(all(type(v) is int and 0 <= v < 36 for v in row))
        require(row == sorted(set(row)))
    triples = [set(combinations(row, 3)) for row in tests]
    counts = Counter(t for group in triples for t in group)
    covered = len(counts)
    # Rebuild the union after each possible single deletion.
    worst = min(len(set().union(*(triples[:i] + triples[i+1:]))) for i in range(80))
    require((covered, worst) == expected)
    repeated = sum(n-1 for n in counts.values())
    require(repeated + covered == 6720)
    pairs = Counter(p for row in tests for p in combinations(row, 2))
    lower = sum(comb(n, 2) * weight(n) for n in pairs.values()) - comb(80, 2)
    overlap = sum(comb(n, 2) * weight(n) for n in counts.values())
    require(lower <= 2*overlap <= 6*repeated)
    print(name, "covered", covered, "worst after one loss", worst)


if __name__ == "__main__":
    verify("volas", (5518, 5451))
    verify("standalone", (5520, 5457))
    print("Maximum coverage is between 5520 and", ceiling(), "inclusive")
