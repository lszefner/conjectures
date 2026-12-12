# Simultaneous fixed divisors for both signs

For one multiplier progression, the exact maximum is **3,730 out of 14,400 exponent pairs** (25.903%) for the eight primes below. At every counted pair, each of the two numbers has a proper prime divisor from the list. The primes for the two signs can differ.

## Finite problem and witnesses

Let $T=(\mathbb Z/120\mathbb Z)^2$ and $P=(5,7,11,13,31,41,61,241)$. For $t=(k,\ell)$ put $f_p(t)=2^k3^\ell\bmod p$. Both bases have order dividing 120 at each listed prime. Choose one phase $h_p$ in the image of each $f_p$, in the order shown. Use the Chinese remainder theorem to impose
$$
m\equiv1\pmod6,\qquad m h_p\equiv-1\pmod p.
$$
We count cells where both $m2^k3^\ell+1$ and $m2^k3^\ell-1$ have a divisor in $P$. Equivalently, a cell must belong to the union of the $h_p$ fibres and also to the union of the $-h_p$ fibres. These two unions must use the same phase vector.

| Source | Phases | Starting multiplier | Count |
|---|---|---:|---:|
| All-one reference | 1, 1, 1, 1, 1, 1, 1, 1 | 935182798549 | 3481 |
| Standalone, matched trial | 1, 2, 1, 1, 30, 3, 1, 1 | 785713321249 | 3730 |
| Volas wildcard, separate exploration | 1, 3, 10, 1, 1, 6, 1, 6 | 1071441450949 | 3730 |

Add any nonnegative multiple of $6\prod_{p\in P}p=561109679130$ to a displayed multiplier. Even at $k=\ell=0$ the smaller term is larger than every listed prime. The certificates thus give proper divisors throughout the corresponding periodic subset of the nonnegative quadrant.

## Why the search is exhaustive

For each listed prime, $-1$ is in the image of $f_p$, as the checker verifies. Hence if a nonzero phase is unreachable, so is its negative. A prime dividing the multiplier contributes neither sign. In either case we can choose a reachable phase for this prime without losing any hits. It suffices to search reachable phases.

A translation by $u\in T$ multiplies the two target residues at prime $p$ by the **same** unit $f_p(u)$. It takes the two fibres to the fibres of $h_p f_p(u)$ and $-h_p f_p(u)$. The intersection of the unions translates as a whole and keeps its size.

Initially allow every shift in $H=T$. At each prime in the displayed order, keep one phase per coset of $f_p(H)$ in $f_p(T)$, then replace $H$ by $H\cap\ker f_p$. These shifts preserve all earlier choices for both signs. Later phases are free, so every vector can be translated to a retained vector. The numbers of choices are $1,1,2,2,6,20,60,60$, giving 480 prefixes of length six.

For a fixed prefix let $F(S)$ be the number of simultaneous hits after adding the signed fibre pairs in $S$. Write $Y=(Y_+,Y_-)$ for a choice at 61 and $Z=(Z_+,Z_-)$ for one at 241. Compute
$$
b=\max_Z(F(\{Z\})-F(\varnothing)),\qquad
c=\max_{Y,Z}|(Y_+\cap Z_-)\cup(Y_-\cap Z_+)|=4.
$$
Then $F(\{Y,Z\})\le F(\{Y\})+b+c$. Indeed, a cell gained by adding $Z$ after $Y$ either would have been gained with $Z$ alone or needs one sign from each new prime. The latter cells belong to the cross intersections counted by $c$. This allows skipping a branch only when its upper bound cannot improve the best count already seen. The checker exhausts the remaining branches and also checks all displayed witnesses directly by gcd.

Download [signed-check.py](signed-check.py) and run `python3 -IBS signed-check.py` with Python 3.10 or later. No inputs or third-party packages are needed.

## Scope of the evidence

In a single matched High-effort trial, standalone returned a verified witness and Volas timed out during proposal without a verified candidate. A separate Medium-effort Volas wildcard found a different maximizer. The subsequent simplifier produced no change. The exploratory result cannot replace the missing matched result. The exact proof was computed after the trials. The standalone control already reached the ceiling, so no positive quality margin over that control was attainable.

The maximum concerns only the specified primes, one simultaneous progression and this finite coverage criterion. A missed cell may still give two composite numbers. This does not resolve Erdős problem 203 or establish a general comparison between research systems.
