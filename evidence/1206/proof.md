# An upper bound for the logarithmic density of cube roots

If the cubes of the positive integers in $A$ have distinct unordered pair sums, then
$$
\limsup_{X\to\infty}\frac{1}{\log X}\sum_{\substack{n\le X\\n\in A}}\frac1n
\le \frac{756633227769846687763}{829429147503711661500}<0.912234.
$$

This sharpens the earlier bound of 0.914056 in these notes. It leaves open whether a positive lower density is possible.

## A finite packing

Let $P=\{2,3,5,11,17,41\}$ and $Q=\prod_{p\in P}p$. Take the 661 positive integers up to 20,000 whose prime factors all belong to $P$, including 1. Among pairs of distinct roots there are 872 collisions $a^3+d^3=b^3+c^3$ with $a<b<c<d$. Call each such four-element set an edge. At least one root of each edge must be absent from $A$. Ignoring other possible collisions only weakens the bound.

Give each root $u$ capacity $1/u$. In the [specified order](order.json), give each edge a weight equal to the smallest remaining capacity of its four members and subtract it from each of them. The order uses zero-based positions after sorting by largest root, then lexicographically by all four roots. Write $W$ for the sum of the edge weights.

For each edge charge its weight to any missing root on it. No root receives more than its capacity, so the sum of reciprocal weights of missing roots is at least $W$. The same argument applies after multiplying every root by $m$, since every equality scales by $m^3$. The reciprocal weight omitted in the scaled set is then at least $W/m$.

## Passing to all positive integers

Use every $m\le X/20000$ coprime to $Q$. The scaled sets are disjoint because each integer has a unique factorization into its part supported on $P$ and its part coprime to $Q$. Inclusion-exclusion over these six primes gives
$$
\sum_{\substack{m\le X/20000\\(m,Q)=1}}\frac1m
=\left(\prod_{p\in P}(1-1/p)\right)\log X+O(1).
$$
Subtracting the guaranteed omitted weight from the harmonic sum through $X$ proves the bound with constant $1-W\prod_{p\in P}(1-1/p)$.

The Volas wildcard proposed the order. The [standalone checker](check.py) regenerates the collisions by sorting pair sums, scales capacities to integers using their least common multiple, and checks the original and revised bounds exactly. Run `python3 -IBS check.py` beside the order file. No optimality or priority claim is made.

## If the set can change with the cutoff

Write $F(N)$ for the largest size of an admissible subset of $\{1,\ldots,N\}$. A separate Volas search selected [122 pairwise disjoint edges](finite.json) using the same index convention. For an edge $e$ with largest root $d_e$, use all multiples by $m\le N/d_e$ coprime to $Q$. Each forces at least one root to be absent. All these four-element sets are disjoint, even across edges. Unique factorization recovers $m$, and the selected edges for that $m$ share no roots.

For each edge, inclusion-exclusion counts $\rho N/d_e+O(1)$ allowed multipliers, where $\rho=\prod_{p\in P}(1-1/p)$. Summing over the fixed list gives
$$
\limsup_{N\to\infty} F(N)/N\le 1-\rho\sum_e 1/d_e < 0.939007.
$$
This improves the previous 0.939264 in these notes. It applies to a different quantity from the logarithmic bound. The same checker verifies disjointness and the rational sum. Keep both JSON files beside it.
