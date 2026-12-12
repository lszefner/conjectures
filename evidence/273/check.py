"""Exact finite avoidance check. Run python3 -IBS check.py from this directory."""
import argparse
import hashlib
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import lcm, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("stage", nargs="?", default="all",
                    choices=("all", "ordinary", "masks", "extension"))
stage = parser.parse_args().stage

def read(name):
    return json.loads(Path(__file__).with_name(name).read_bytes())

def fractions(table):
    return {int(q): F(v) for q, v in table.items()}

def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(',',':')).encode()).hexdigest()

def retained(n):
    # Mark prime successors, then scan live multiples directly in descending order.
    primes = bytearray([1])*(n+1)
    for p in range(2,math.isqrt(n)+1):
        if primes[p]:
            primes[p*p::p] = bytes((n-p*p)//p+1)
    live = primes[1:]
    live[:4] = bytes(4)
    for p in range(n//2,1,-1):
        if not primes[p]:
            continue
        d = p
        while d*p<n:
            d *= p
        while d>1:
            if live[d::d].count(1)>=p:
                break
            live[d::d] = bytes((n-1)//d)
            d //= p
    rows = {}
    for m,flag in enumerate(live):
        if flag:
            x=m
            f=rows[m]={}
            p=2
            while x>1:
                if p*p>x:
                    p=x
                while x%p==0:
                    f[p]=p*f.get(p,1)
                    x//=p
                p+=1
            assert math.prod(f.values())==m
    return rows


base = read("base.json")
live = retained(700000)
assert len(live) == 13938 and {4,6,12,16,18,36,256} <= live.keys()
assert digest(live) == "20530f9d46b0bfb462632107e173a0e6276e8fbc642dec0e672a99e1de0a6fee"
T = fractions(base["T"])
terms = fractions(base["ordinary"])
selected = {int(q): ids for q, ids in base["selected"].items()}
three_cost = fractions(base["triple"])
five_cost = fractions(base["five"])
assert T[2] == T[3] == 0 and all(0 <= t <= q-1 for q,t in T.items())
assert set(T) == set(terms) == set().union(*live.values()) == {max(f) for f in live.values()}
assert set(selected) == {5,7,11,13,17,19,23}
assert set(three_cost) == set(selected)-{7}
assert set(five_cost) == set(selected)-{5,7}
for q,ids in selected.items():
    assert len(set(ids)) == len(ids)
    assert all(max(live[m]) == q and m%4 == 2 and m%3 for m in ids)
initial = 1 - sum(terms.values()) + min(map(F, base["credits"]))
assert initial == F(base["slack"]) > 0
print("700000 retained", len(live), "stage", stage, flush=True)

# Ordinary integrals and the two families of prefix bounds.
def require(test):
    if not test:
        raise ArithmeticError("invalid integral")

def weighted(q,rows,T,overrides):
    # A test at each earlier prime gives a separate upper endpoint in [0,1].
    # Exceptions change a binary or ternary test, never a modulus or weight.
    Q=max(fs[q] for fs in rows.values())
    weights=defaultdict(int)
    tests=defaultdict(dict)
    for j,(m,fs) in enumerate(rows.items()):
        weights[100*(Q//fs[q])]|=1<<j
        for r,v in fs.items():
            if r!=q:tests[r][j]=F(r,v)/(r-T[r])
        if m in overrides:
            r,threshold=overrides[m]
            tests[r][j]=threshold
    def weight(bits):return sum(u*(bits&mask).bit_count() for u,mask in weights.items())
    # Only track terms still waiting for a test and the sum of finished terms.
    allbits=(1<<len(rows))-1
    hurdle=100*Q*T[q]/q
    require(hurdle.denominator==1)
    threshold=int(hurdle)
    lost=0
    total=1
    masses={(allbits,0):1}
    coords=sorted(tests)
    for i,r in enumerate(coords):
        thresholds=tests[r]
        cuts=sorted({F(0),F(1),*thresholds.values()})
        require(cuts[0]==0 and cuts[-1]==1)
        unit=lcm(*(c.denominator for c in cuts))
        total*=unit
        lost*=unit
        pending=sum(1<<j for j in {j for t in coords[i+1:] for j in tests[t]})
        updated=defaultdict(int)
        for a,b in zip(cuts,cuts[1:]):
            n=int((b-a)*unit)
            ok=allbits-sum(1<<j for j,x in thresholds.items() if x<b)
            for (bits,done),count in masses.items():
                hit=bits&ok
                updated[hit&pending,done+weight(hit&~pending)]+=n*count
        masses={}
        # No later test can revive a failed earlier test or raise the remaining total.
        for key,z in updated.items():
            bits,done=key
            if done+weight(bits)<=threshold:lost+=z
            else:masses[key]=z
        if not masses:
            require(lost==total)
            return F(0)
    require(lost+sum(masses.values())==total)
    return F(sum(n*max(0,done+weight(bits)-threshold) for (bits,done),n in masses.items()),
             total*(100*Q-threshold))


def integrate(q,rows,T,overrides):
    if any(fs[q]!=q for fs in rows.values()) or overrides:
        return weighted(q,rows,T,overrides)
    tests=defaultdict(dict)
    for j,f in enumerate(rows.values()):
        for r,v in f.items():
            if r!=q:
                t=F(r,v)/(r-T[r])
                require(0<t<=1)
                if t<1:tests[r][j]=t
    allbits=(1<<len(rows))-1
    levels=[]
    pending=0
    for r in sorted(tests,reverse=True):
        cuts=sorted({F(0),F(1),*tests[r].values()})
        unit=lcm(*(x.denominator for x in cuts))
        masks=[(allbits-sum(1<<j for j,t in tests[r].items() if t<b),int((b-a)*unit))for a,b in zip(cuts,cuts[1:])]
        levels.append((pending,unit,masks))
        pending|=sum(1<<j for j in tests[r])
    denom=prod(unit for _,unit,_ in levels)
    d=denom.bit_length()
    # coefficient of z^k at z=2**d counts paths having k successes already
    # assured. Each coefficient is bounded by the full denominator.
    mass={pending:1<<(d*(allbits^pending).bit_count())}
    target=int(T[q])
    for rest,unit,masks in reversed(levels):
        combined=defaultdict(int)
        for mask,n in masks:
            for live,poly in mass.items():
                hit=live&mask
                combined[hit&rest]+=(poly*n)<<(d*(hit&~rest).bit_count())
        mass={bits:x for bits,x in combined.items()if bits.bit_count()+(x.bit_length()-1)//d>target}
        if not mass:return F(0)
    require(set(mass)=={0} or not levels)
    digits=mass[0]
    h=T[q]*100
    require(h.denominator==1)
    excess=0
    for k in range(len(rows)+1):
        excess+=(digits&((1<<d)-1))*max(100*k-int(h),0)
        digits>>=d
    require(digits==0)
    return F(excess,denom*(100*q-int(h)))

def check_ordinary():
    by = defaultdict(dict)
    for m,f in live.items():
        by[max(f)][m] = f
    for q,g in sorted(by.items()):
        assert integrate(q,g,T,{}) == terms[q], q
        if q not in three_cost:
            continue
        ids = selected[q]
        def part(s):
            return {m:{k:v for k,v in fs.items() if k != 3}
                    for m,fs in g.items() if fs.get(3,1) <= s}
        g3,g1 = part(3),part(1)
        triple, five = [], []
        for flags in product((0,1), repeat=len(ids)):
            changes = {m: (2,F(1,4)) if bit else (3,F(5,9))
                       for m,bit in zip(ids,flags)}
            triple.append(integrate(q,g,T,changes))
            if q not in five_cost:
                continue
            def cost(group,t):
                return integrate(q,group,T,{m:(2,F(3,16) if b else t)
                                          for m,b in zip(ids,flags)})
            # Replace the opposite-parity endpoint above U3 = 2/9.
            L,H = F(1,4),F(1,2)
            v = cost(g,H)
            if not all(flags):
                v -= (cost(g3,H)-cost(g3,L)+6*cost(g1,H)-2*cost(g1,L)-4*cost(g1,F(0)))/9
            five.append(v)
        assert max(triple) == three_cost[q], q
        if five:
            assert max(five) == five_cost[q], q
    print("Ordinary and prefix integrals verified", len(terms), len(three_cost), len(five_cost))

if stage in ("all","ordinary"):
    check_ordinary()

# Residue masks on the 16 by 9 grid.
def cls(m,r):
    return set(range(r,144,m))

def shapes(block,mask,axis,mass):
    # Enumerate residues modulo each d directly, including empty masks.
    pool=set()
    for residues in product(*(range(d)for d in block)):
        table=[[0]*9 for _ in range(16)]
        for d,r in zip(block,residues):
            for j in cls(d,r)-mask:table[j%16][j%9]+=mass[d]
        for a in (axis,6//axis):
            if a==2:
                table=list(zip(*(sorted(v,reverse=True) for v in zip(*table))))
            else:table=[sorted(v,reverse=True)for v in table]
        pool.add(tuple(x for row in table for x in row))
    return [v for v in pool if not any(w!=v and all(a<=b for a,b in zip(v,w)) for w in pool)]

# Orbit witnesses preserve the three fixed classes and every even cylinder shape.
triple = cls(4, 0) | cls(6, 3) | cls(18, 1)
def mask(t):
    a, b, c = t
    return triple | cls(16, c) | {j for j in range(144) if j%4 == a and j%3 == b}

def orbit(t):
    a, b, c = t
    return {(a ^ (swap if a%2 else 0), b if a%2 else (b+s)%3,
             c ^ (swap if c%2 else 0) ^ k)
            for swap, s, k in product((0, 2), range(3), range(0, 16, 4))}

tight = (2, 0, 2)
alts = [(1, 1, 2), (1, 2, 3), (2, 0, 1)]

loss = {t: 89-len(mask(t)) for t in product(range(4), range(3), range(16))}
print("Early losses /144", sorted(Counter(loss.values()).items()))
assert not {1, 2} & set(loss.values())
assert orbit((1,2,2)) == {t for t in loss if loss[t] == 0}
assert orbit(tight) == {t for t in loss if loss[t] == 3}
assert set.union(*map(orbit, alts)) == {t for t in loss if loss[t] == 4}
assert sum(len(orbit(t)) for t in alts) == 40
assert min(sum(j%144 in mask(tight) for j in range(z, 2304, 256)) for z in range(256)) == 3


masks = {t: mask(t) for t in alts + [tight]}
masks["triple"] = triple
masks["third"] = cls(4,0) | cls(6,3) | cls(18,10)
five = triple | cls(12,5) | cls(16,2)
assert len(five) == 89 and five == mask((1,2,2))
masks["meet"] = five
disjoint = [a for a in range(36) if not cls(36,a) & five]
assert len(disjoint) == 7
for a in disjoint:
    masks[a] = five | cls(36,a)

@lru_cache(maxsize=256)
def options(t, order, block, weights):
    return shapes(block, masks[t], order, Counter(dict(zip(block, weights))))

def slabs(rows, q):
    # Intersect sets of row indices passing midpoint tests. Integer lengths
    # share one denominator per axis. Merge identical surviving index sets.
    counts = {frozenset(range(len(rows))): 1}
    denominator = 1
    for p in sorted(set().union(*rows) - {2, 3, q}):
        ends = [F(p, f[p])/(p-T[p]) if p in f else F(1) for f in rows]
        unit = math.lcm(*(e.denominator for e in ends))
        edges = sorted({0, unit, *(int(e*unit) for e in ends)})
        updated = Counter()
        for a, b in zip(edges, edges[1:]):
            passed = frozenset(i for i, e in enumerate(ends) if 2*unit*e > a+b)
            for ids, w in counts.items():
                updated[ids & passed] += (b-a)*w
        counts = updated
        denominator *= unit
    assert sum(counts.values()) == denominator
    return counts, denominator

def axis(powers, coarse):
    length = math.lcm(coarse, *powers)
    edges = sorted(set(range(0, length+1, length//coarse)) | {length//a for a in powers})
    bins = [(b-a, (a+b)*coarse//(2*length)) for a,b in zip(edges, edges[1:])]
    return length, bins, {d: edges.index(length//d)-1 for d in powers}

def costs(q, tests):
    rows = [f for f in live.values() if max(f) == q]
    counts, volume = slabs(rows, q)
    unit = math.lcm(T[q].denominator, *(f[q]//q for f in rows))
    hurdle = int(T[q]*unit)
    items = [(f[2]*f.get(3, 1), unit*q//f[q]) for f in rows]
    X, xs, xi = axis({f[2] for f in rows}, 16)
    Y, ys, yi = axis({f.get(3, 1) for f in rows}, 9)
    ends = {d: (xi[d & -d], yi[d//(d & -d)]) for d, w in items}
    cells = [(i,j,9*u+v,a*b) for i,(a,u) in enumerate(xs) for j,(b,v) in enumerate(ys)]
    totals = Counter()
    for ids, size in counts.items():
        mass = Counter()
        for i in ids:
            d, w = items[i]
            mass[d] += w
        if sum(mass.values()) <= hurdle:
            continue
        for t, order, groups in [(None, 3, ())] + tests:
            rest = mass.copy()
            choices = [options(t, order, block, tuple(rest.pop(d, 0) for d in block))
                       for block in groups]
            # Accumulate rectangles by their last included cell, then suffix sums.
            grid = [[0]*(len(ys)+1) for _ in range(len(xs)+1)]
            for d, w in rest.items():
                i, j = ends[d]
                grid[i][j] += w
            for i in reversed(range(len(xs))):
                row, below = grid[i], grid[i+1]
                for j in reversed(range(len(ys))):
                    row[j] += below[j] + row[j+1] - below[j+1]
            cap = sum(mass.values())-sum(rest.values())
            active = [(k, grid[i][j]-hurdle, a) for i,j,k,a in cells if grid[i][j]+cap > hurdle]
            best = 0
            for choice in product(*choices):
                add = list(map(sum, zip(*choice))) if choice else [0]*144
                best = max(best, sum((add[k]+e)*a for k,e,a in active if add[k]+e > 0))
            totals[t] += best*size
    result = {k: F(v, volume*X*Y*(unit*q-hurdle)) for k,v in totals.items()}
    assert result.pop(None) == terms[q]
    print(q, len(counts), "states", {str(t):str(v) for t,v in result.items()})
    return result


def check_masks():
    common = ((2,4,8),(6,12),(16,))
    tests = [(t,3,common) for t in alts + ["third"]]
    c5 = costs(5, tests + [(tight,2,((2,16),(4,8)))] +
               [(t,3,((2,6),(12,))) for t in ["meet"] + disjoint])
    c7 = costs(7, tests + [(t,3,common) for t in [tight,"triple","meet"]])
    third = F(1,36) + F(1,144) + terms[5]-c5["third"] + terms[7]-c7["third"]

    def fourth(early,changes):
        expenses = {**three_cost, **changes}
        assert expenses.keys() == selected.keys()
        return early + sum(terms[q]-v for q,v in expenses.items())

    high = fourth(F(5,144), {7:c7["triple"]})
    middle = [fourth(F(4,144), {5:c5[t],7:c7[t]}) for t in alts]
    refined = {5:c5[tight],7:c7[tight]}
    for q in (11,13,17,19):
        refined[q] = costs(q, [(tight,3,common)])[tight]
    low = fourth(F(17,768), refined)
    assert low < min(high,*middle)
    fifth = min([F(1,144) + terms[5]-c5["meet"]] +
                [terms[5]-c5[a] for a in disjoint])
    fifth += terms[7]-c7["meet"] + sum(terms[q]-v for q,v in five_cost.items())
    credits = [F(1,12),F(1,18),third,low,fifth]
    assert credits == list(map(F,base["credits"])) and min(credits) == low
    print("Five credits verified. 700000 slack", initial, float(initial*10**6), "ppm")

if stage in ("all","masks"):
    check_masks()

if stage not in ("all","extension"):
    raise SystemExit(0)

tail = read("extension.json")
new = retained(750000)
assert len(new) == 14773
assert digest(new) == "a7d3667d5a6180203c8c81e50c331ebf255ee18461f7cebc24425257dc950f13"
assert all(new.get(m) == f for m,f in live.items())
extra = new.keys()-live.keys()
assert len(extra) == 835 and set().union(*new.values())-T.keys() == {229}
T[229] = F(228)
groups=defaultdict(list)
caps={}
for m in sorted(new):
    f=new[m]
    groups[max(f)].append(f)
    for p,d in f.items():
        caps[p,d]=F(p,d)/(p-T[p])
        assert 0<caps[p,d]<=1

def replay(q,term,width):
    rows=groups[q]
    cuts=defaultdict(dict)
    for j,f in enumerate(rows):
        for p,d in f.items():
            if p==q:
                continue
            u=caps[p,d]/caps[p,term[p]] if p in term else caps[p,d]
            if u<1:
                cuts[p][j]=u
    order=sorted(cuts,key=lambda p:(-sum(1-u for u in cuts[p].values()),-p))
    limit=len(rows)-math.floor(T[q])
    if limit<=0:
        return F(),F(),0
    # Retire a row after the last nontrivial test it participates in.
    last={j:p for p in order for j in cuts[p]}
    retire=defaultdict(int)
    for j,p in last.items():
        retire[p]|=1<<j
    masses={(0,0):1}
    den=1
    paid=impossible=used=0
    for p in order:
        if not masses:
            break
        points=sorted({F(0),F(1),*cuts[p].values()})
        used+=(len(points)-1)*len(masses)
        unit=math.lcm(*(u.denominator for u in points))
        den*=unit
        paid*=unit
        impossible*=unit
        nxt=defaultdict(int)
        done=retire[p]
        keep=~done
        for a,b in zip(points,points[1:]):
            bad=sum(1<<j for j,u in cuts[p].items() if u<b)
            count=(b-a)*unit
            assert count.denominator==1 and count>0
            w=count.numerator
            for (fixed,prev),v in masses.items():
                failed=bad|prev
                if fixed+failed.bit_count()>=limit:
                    impossible+=w*v
                else:
                    nxt[fixed+(failed&done).bit_count(),failed&keep]+=w*v
        if len(nxt)>width:
            # Fewer settled failures first, then smaller unresolved failure mask.
            ranked=sorted(sorted(nxt),key=nxt.get,reverse=True)
            for state in ranked[width:]:
                paid+=nxt.pop(state)
        masses=nxt
        assert len(masses)<=width and impossible+paid+sum(masses.values())==den
    assert all(prev==0 for fixed,prev in masses)
    return 1-F(impossible,den),F(paid,den),used

by=defaultdict(list)
low=F()
for m in sorted(extra):
    f=new[m]
    q=max(f)
    price=math.prod(caps[p,d] for p,d in f.items())
    if q<=23: low+=price
    else: by[q].append((f,price))

assert sum(map(len,by.values())) == 777 and len(by) == 39
assert set(by) == set(map(int,tail["width"])) == set(map(int,tail["charge"]))
offset = initial-low
slack = offset
pruning = F()
ops = 0
for q in sorted(by):
    width = tail["width"][str(q)]
    assert width in (32,128,512,1536)
    charge = F()
    for f,price in by[q]:
        rate,paid,used = replay(q,f,width)
        assert 0 <= paid <= rate <= 1
        ops += used
        charge += price*rate
        pruning += price*paid
    assert charge == F(tail["charge"][str(q)]), q
    slack -= charge
assert slack == F(tail["slack"]) > 0 and ops == 13279974
print("750000 retained", len(new), "transitions", ops)
for label,x in [("Direct",low),("Conditional",offset-slack),("Included pruning",pruning),("Slack",slack)]:
    print(label,x,float(x*10**6),"ppm")
