"""Exact replay from the authors' index. Python 3.10+ and their ZIP, no network."""
import csv
import hashlib
import io
import sys
import zipfile
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt
from pathlib import Path

DIGEST = "1864d70eaeee99c98a1cc59a5253ab2406cf78a5155387ea29debe76488b2e76"


def require(condition):
    if not condition:
        raise ValueError("certificate check failed")


# Coefficient of x^i y^j lives at i + 3*j. Terms with i>2 or j>2 are dropped.
def scalar(c):
    return (Q(c),) + (0,) * 8


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def times(a, b):
    out = [0] * 9
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y and i % 3 + j % 3 <= 2 and i // 3 + j // 3 <= 2:
                    out[i+j] += x*y
    return tuple(out)


def power(a, k):
    out = scalar(1)
    for _ in range(k):
        out = times(out, a)
    return out


def parse(prefix):
    tokens = prefix.split()[::-1]

    def read():
        op = tokens.pop()
        if op in ("1", "2"):
            return int(op)
        if op in ("rank", "large", "large-2", "sum", "degree", "rad", "dia", "IndRand", "eigen", "laplac", "sqrt"):
            return op, read()
        if op in ("Adj", "v"):
            return op
        if op in ("+", "-", "*", "/", "^", "max-v"):
            return op, read(), read()
        raise ValueError("unsupported operation")

    require(tokens.pop() == "<=")
    lhs = read()
    rhs = read()
    require(not tokens)
    return lhs, rhs


def case(rank, tail=False, k2=False):
    rt = list(scalar(Q(isqrt(10000*rank), 100)))
    if tail:
        rt[1] = 1
    rt = tuple(rt)
    r = times(rt, rt) if tail else scalar(rank)
    st = scalar(1) if k2 else (Q(59, 50), 0, 0, 1, 0, 0, 0, 0, 0)
    s = times(st, st)
    mu = plus(s, scalar(1))
    target = times(r, s)
    degree = ("degree", "v")
    rank_a = ("rank", "Adj")
    rho = ("large", ("eigen", "Adj"))
    lap = ("large", ("eigen", ("laplac", "Adj")))
    values = {rank_a:r, rho:s, lap:mu, degree:s, ("rad","Adj"):scalar(1), ("dia","Adj"):scalar(1)}
    roots = {1:scalar(1), 2:scalar(Q(141,100)), rank_a:rt, rho:st, degree:st, lap:st}

    return comparison(values, roots, target)


def comparison(values, roots, target):
    degree = ("degree", "v")
    @lru_cache(None)
    def lower(node, anchor):
        if type(node) is int:
            return scalar(node)
        if node in values:
            return values[node]
        op = node[0]
        if op == "max-v":
            require(node[1] == "Adj")
            return lower(node[2], anchor)
        if op == "sqrt":
            arg = node[1]
            if arg == ("max-v", "Adj", degree):
                arg = degree
            return roots[arg]
        a = lower(node[1], anchor)
        b = node[2]
        if op == "/":
            if type(b) is int:
                return times(a, scalar(Q(1,b)))
            require(b[0] == "/" and type(b[1]) is int)
            factor = lower(b[2], anchor)
            require(factor[0] > 0)
            return times(times(a, factor), scalar(Q(1,b[1])))
        if op == "-":
            require(type(b) is int)
            result = plus(a, scalar(-b))
            require(min(result) >= 0)
            return result
        b = lower(b, anchor)
        if op == "+":
            return plus(a,b)
        if op == "*":
            return times(a,b)
        require(op == "^" and a[0] >= 1)
        k = min(anchor, int(b[0]))
        z = Q(a[0]-1, a[0]+1)
        c = sum(2 * z**i / i for i in (1,3,5,7))
        y = times(plus(b, scalar(-k)), scalar(c))
        series = scalar(0)
        for i in range(5):
            series = plus(series, times(power(y,i), scalar(Q(1,factorial(i)))))
        return times(power(a,k), series)

    def verify(node, anchor):
        bound = lower(node, anchor)
        return all(2*x >= y for x,y in zip(bound, target))

    return verify


# Follow-up deductions. Keep these separate from the original 248 certificates.
RANDIC = ("IndRand", "Adj")
LAP = ("laplac", "Adj")
FIRST = ("large", ("eigen", "Adj"))
SECOND = ("large-2", ("eigen", "Adj"))
UPPER = {
    FIRST: "first", SECOND: "second",
    ("rank", "Adj"): "order", ("large", ("eigen", LAP)): "order",
    ("rank", LAP): "span", ("rad", "Adj"): "distance", ("dia", "Adj"): "distance",
    ("sum", ("eigen", LAP)): "trace",
}


def followup(kind):
    # For first, second and distance let sqrt(R)=1+y. Otherwise let R=1+y.
    unit = scalar(1)
    u = (1, 0, 0, 1, 0, 0, 0, 0, 0)
    root = u if kind in ("first", "second", "distance") else unit
    R = times(u, u) if kind in ("first", "second", "distance") else u
    first = plus(times(scalar(2), R), scalar(-1))
    square = times(R, R)
    target = {"first": first, "second": plus(R, scalar(-1)), "span": square,
              "distance": plus(first, scalar(Q(9,50))),
              "order": plus(square, unit), "trace": times(plus(R,R), first)}[kind]
    values = {RANDIC:R, FIRST:unit, ("rank","Adj"):scalar(2),
              ("degree","v"):unit, ("rad","Adj"):unit, ("dia","Adj"):unit,
              ("large",("eigen",LAP)):scalar(2), ("rank",LAP):first}
    roots = {k:unit for k in values}
    roots.update({RANDIC:root, 1:unit, 2:scalar(Q(141,100)), ("rank","Adj"):scalar(Q(141,100))})
    return comparison(values, roots, times(scalar(2),target))


def main():
    archive = Path(sys.argv[1]).read_bytes()
    require(hashlib.sha256(archive).hexdigest() == DIGEST)
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        data = z.read("preuves_spectrales/index_conjectures.csv").decode("utf-8-sig")
    rows = {int(row["id"]):row for row in csv.DictReader(io.StringIO(data))}
    cert = Path(__file__).with_name("certificates.txt").read_text().splitlines()
    cases = [case(2,k2=True)] + [case(r) for r in range(2,10)] + [case(10,tail=True)]
    seen = set()
    for line in cert:
        idx, anchor = map(int,line.split())
        require(idx not in seen and anchor in (0,1,2,3,6))
        seen.add(idx)
        row = rows[idx]
        require(row["statut"] == "ouverte")
        lhs, rhs = parse(row["formule_prefixe"])
        require(lhs == RANDIC)
        require(all(check(rhs, anchor) for check in cases))
    require(len(seen) == 248)
    print("Verified", len(seen), "entries from the first calculation")
    checks = {kind:followup(kind) for kind in set(UPPER.values())}
    extra = Path(__file__).with_name("further.txt").read_text().splitlines()
    for line in extra:
        idx, anchor = map(int,line.split())
        require(idx not in seen and anchor in (0,1,2,3,6))
        seen.add(idx)
        row = rows[idx]
        require(row["statut"] == "ouverte")
        lhs, rhs = parse(row["formule_prefixe"])
        require(checks[UPPER[lhs]](rhs, anchor))
    require(len(extra) == 799)
    print("Verified", len(extra), "additional comparisons using cited theorems")


if __name__ == "__main__":
    main()
