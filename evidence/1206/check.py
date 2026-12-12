"""Check a rational packing of equal sums of two cubes. Python 3.10+."""
import hashlib
import json
from itertools import combinations
from math import lcm, prod
from fractions import Fraction
from pathlib import Path

P = (2, 3, 5, 11, 17, 41)


def check(test):
    if not test:
        raise ArithmeticError("invalid packing certificate")


def smooth(n):
    for p in P:
        while n % p == 0:
            n //= p
    return n == 1


def collisions():
    roots = [n for n in range(1, 20001) if smooth(n)]
    check(len(roots) == 661)
    pairs = sorted((a**3 + b**3, a, b) for a, b in combinations(roots, 2))
    edges = []
    for i, (s, a, b) in enumerate(pairs):
        j = i + 1
        while j < len(pairs) and pairs[j][0] == s:
            _, c, d = pairs[j]
            edge = sorted((a, b, c, d))
            check(len(set(edge)) == 4)
            x, y, z, w = edge
            check(x**3 + w**3 == y**3 + z**3)
            edges.append(edge)
            j += 1
    check(len(edges) == 872)
    return sorted(edges, key=lambda e: (e[-1], e))


def bound(order, edges):
    check(all(type(i) is int for i in order) and sorted(order) == list(range(len(edges))))
    scale = lcm(*(x for e in edges for x in e))
    load = {}
    total = 0
    for i in order:
        e = edges[i]
        amount = min(scale // x - load.get(x, 0) for x in e)
        check(amount >= 0)
        for x in e:
            load[x] = load.get(x, 0) + amount
        total += amount
    check(sum(load.values()) == 4 * total)
    check(all(x * value <= scale for x, value in load.items()))
    return 1 - Fraction(total, scale) * prod(Fraction(p - 1, p) for p in P)


if __name__ == "__main__":
    raw = Path(__file__).with_name("order.json").read_bytes()
    check(hashlib.sha256(raw).hexdigest() == "7853e83d84aacccd692d4f08b1d1cfdc7a1e9655f66761e1b474d010b4b209e2")
    edges = collisions()
    before = bound(range(len(edges)), edges)
    after = bound(json.loads(raw), edges)
    check(after < Fraction(912234, 1000000) < before)
    print("Original bound", before, float(before))
    print("Reordered bound", after, float(after))

    chosen = json.loads(Path(__file__).with_name("finite.json").read_text())
    check(len(chosen) == 122 and all(type(i) is int and 0 <= i < len(edges) for i in chosen))
    check(len({x for i in chosen for x in edges[i]}) == 4 * len(chosen))
    price = sum(Fraction(1, edges[i][-1]) for i in chosen)
    finite = 1 - price * prod(Fraction(p - 1, p) for p in P)
    check(finite < Fraction(939007, 1000000))
    print("Finite limsup bound", finite, float(finite))
