# Which integer directions survive a missing measurement?

**Quantum contextuality · An exact threshold for a finite family**

Imagine assigning yes or no to every measurement direction before choosing which measurements to perform. Orthogonal directions cannot both say yes. Every mutually orthogonal triple must contain exactly one yes. A Kochen–Specker obstruction is a collection of directions for which no such assignment exists.

For integer directions in three dimensions, **height four is the first height at which the whole pool remains an obstruction after deleting any one direction**. At height four, deleting two particular directions is enough to allow an assignment.

## What height means

Use all nonzero integer triples with coordinates from $-h$ through $h$. Divide by the greatest common divisor and choose the sign so the first nonzero coordinate is positive. Each resulting triple represents one ray. At height three this gives 145 rays, and at height four it gives 289.

## The two sides of the threshold

At height three, deleting the vertical ray $(0,0,1)$ allows a valid assignment. The checker constructs one and tests it on every remaining orthogonal pair and triple. Restricting that assignment also works for the smaller pools after the same deletion.

At height four the Volas wildcard found a 49-ray obstruction avoiding the vertical axis. A second Volas role reduced the count to 47. The [47-ray witness](../evidence/ks/rays.json) lists zero-based indices in lexicographic order in the 289-ray pool. It has 109 orthogonal pairs and 26 orthogonal triples.

Apply every coordinate permutation and independent sign change to these 47 rays. These transformations preserve orthogonality. After identifying opposite signs there are 12 distinct copies of the obstruction. Their common intersection is empty. Consequently for every ray there is a copy missing it, which proves that deleting any single ray leaves an obstruction. Removing $(0,0,1)$ and $(0,1,0)$ together allows a coloring of the remaining pool.

A second Volas search found a [73-ray subset](../evidence/ks/robust.json) that already survives every single deletion, improving the 97-ray starting construction. The checker exhausts the coloring possibilities for each of the 73 remaining sets of size 72. The minimum size for this stronger property remains undetermined here.

## A growing number of losses

For every positive integer $m$, the pool of height $166m^2$ survives **any $m^2$ deletions**. This follows by packing disjoint rotated copies of the 47-ray witness. Thus at height $h$ the guaranteed number of losses grows at least linearly in $h$, by using $m=\lfloor\sqrt{h/166}\rfloor$ when $h\ge166$.

Every witness ray $(x,y,z)$ has $0<x^2+y^2\le20$. For two different witness rays $(x,y,z)$ and $(a,b,c)$ that could coincide under a rotation about the vertical axis, the slopes must satisfy $z^2(a^2+b^2)=c^2(x^2+y^2)$. On these pairs, orient the vectors to have positive last coordinate when possible. The checker verifies that the cosine between their horizontal projections is at most $4/5$, taking the absolute value when both are horizontal. Thus a relative rotation through an angle strictly between zero and $\arccos(4/5)$ cannot map any witness ray to another, or to itself.

Take coprime integers $1\le p\le m$ and $1\le t\le3m$. Put $q=3p+t$. Rotate about the vertical axis through $2\arctan(p/q)$, an angle strictly between zero and $2\arctan(1/3)=\arccos(4/5)$. Distinct pairs give distinct reduced fractions, so all these copies are disjoint by the separation just proved.

Clearing the denominator $D=q^2+p^2$ gives the integer vector
$$
((q^2-p^2)x-2pqy,\ 2pqx+(q^2-p^2)y,\ Dz).
$$
Its largest coordinate in absolute value is at most $D\sqrt{20}\le37m^2\sqrt{20}<166m^2$. Reducing to a primitive vector preserves the direction.

Of the $3m^2$ pairs, the number with a common factor is bounded above by
$$
3m^2\sum_{k=2}^\infty k^{-2}<2m^2,
$$
by counting pairs of multiples of each $k$. Indeed the sum through six plus the integral from six to infinity is less than $2/3$. This leaves more than $m^2$ disjoint obstructions. Any $m^2$ deletions miss at least one of them.

## Verification and limits

The [independent checker](../evidence/ks/check.py) converts pairs and triples into Boolean clauses, propagates forced values and branches on both values when necessary. It checks every returned assignment directly. Run `python3 -IBS check.py` with Python 3.10 or later beside both JSON files.

This concerns ideal orthogonality and removal of entire rays. It gives no tolerance to angular error or detector noise. It does not settle the [minimum number of rays in three dimensions](https://arxiv.org/abs/2306.13319). The [earlier integer-pool work](https://github.com/0thernes/0thernes-research-archive) studies minimum cardinality in specified pools. Here the question is how the entire pool changes under deletion. No priority claim is made.
