"""Orthogonality and deletion checks for the integer ray pools. Python 3.10+."""
import json
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path


def check(ok):
    if not ok:
        raise ArithmeticError("invalid contextuality certificate")


def orient(v):
    return v if next(x for x in v if x) > 0 else tuple(-x for x in v)


def pool(h):
    return sorted({orient(v) for v in product(range(-h, h + 1), repeat=3) if gcd(*v) == 1})


def orth(a, b):
    return sum(x*y for x, y in zip(a, b)) == 0


def constraints(rays):
    edges = [(i, j) for i, j in combinations(range(len(rays)), 2) if orth(rays[i], rays[j])]
    neighbors = [set() for _ in rays]
    for i, j in edges:
        neighbors[i].add(j)
        neighbors[j].add(i)
    triples = [(i, j, k) for i, j in edges for k in neighbors[i] & neighbors[j] if k > j]
    return edges, triples


def verify_coloring(rays, ones):
    check(set(ones) <= set(range(len(rays))))
    edges, triples = constraints(rays)
    check(all(i not in ones or j not in ones for i, j in edges))
    check(all(sum(i in ones for i in t) == 1 for t in triples))


def coloring(rays):
    # Literal +/- (i+1) means that ray i is selected / not selected.
    edges, triples = constraints(rays)
    clauses = [(-i-1, -j-1) for i, j in edges] + [tuple(i+1 for i in t) for t in triples]

    def visit(assignment):
        while True:
            choice = None
            for clause in clauses:
                if any(x in assignment for x in clause):
                    continue
                free = [x for x in clause if -x not in assignment]
                if not free:
                    return None
                if len(free) == 1:
                    assignment.add(free[0])
                    break
                if clause[0] > 0:
                    choice = free[0]
            else:
                if choice is None:
                    return {x-1 for x in assignment if x > 0}
                answer = visit(assignment | {choice})
                if answer is not None:
                    return answer
                assignment.add(-choice)

    result = visit(set())
    if result is not None:
        verify_coloring(rays, result)
    return result


def separation(rays):
    # A rotation about the vertical axis preserves squared slope.
    check(all(0 < x*x + y*y <= 20 for x, y, z in rays))
    for (x, y, z), (a, b, c) in combinations(rays, 2):
        u, v = x*x + y*y, a*a + b*b
        if z*z*v != c*c*u:
            continue
        dot = x*a + y*b
        oriented = abs(dot) if z == 0 else (dot if z*c > 0 else -dot)
        check(oriented <= 0 or 25*oriented**2 <= 16*u*v)


def orbit(rays):
    for p in permutations(range(3)):
        for s in product((1, -1), repeat=3):
            yield frozenset(orient(tuple(v[i]*sign for i, sign in zip(p, s))) for v in rays)


if __name__ == "__main__":
    small, large = pool(3), pool(4)
    check(len(small) == 145 and len(large) == 289 and small[0] == large[0] == (0, 0, 1))
    check(coloring(small[1:]) is not None)
    indices = json.loads(Path(__file__).with_name("rays.json").read_text())
    check(indices == sorted(set(indices)) and all(type(i) is int and 1 <= i < len(large) for i in indices))
    rays = [large[i] for i in indices]
    check(coloring(rays) is None)
    separation(rays)
    copies = set(orbit(rays))
    essential = set.intersection(*(set(copy) for copy in copies))
    check(len(rays) == 47 and tuple(map(len, constraints(rays))) == (109, 26))
    check(len(copies) == 12 and not essential)
    check(coloring([v for v in large if v not in ((0, 0, 1), (0, 1, 0))]) is not None)
    print("Witness size", len(rays), "orthogonal pairs and triples", tuple(map(len, constraints(rays))))
    print("Distinct images", len(copies), "common rays", len(essential))
    print("Smallest height surviving every one-ray deletion: 4")
    robust = json.loads(Path(__file__).with_name("robust.json").read_text())
    check(len(robust) == 73 and robust == sorted(set(robust)))
    check(all(type(i) is int and 0 <= i < len(large) for i in robust))
    for lost in robust:
        check(coloring([large[i] for i in robust if i != lost]) is None)
    print("All 73 single deletions from the smaller robust witness checked")
