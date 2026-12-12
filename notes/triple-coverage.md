# How many triples can 80 tests cover?

Choose 80 tests, each a set of nine distinct features from 36. A triple is covered if some test contains all three features. Of the 7,140 possible triples, **at least 5,520 can be covered and at most 6,434 can be covered**. The exact maximum remains undetermined here. No priority claim is made.

## Two constructions

| Construction | Distinct triples | Fewest remaining after losing one test |
|---|---:|---:|
| [Standalone](../evidence/coverage/standalone.json) | 5,520 | 5,457 |
| [Volas](../evidence/coverage/volas.json) | 5,518 | 5,451 |

Each JSON file lists features numbered 0 through 35 in increasing order within each test. The [standard-library checker](../evidence/coverage/check.py) recomputes both unions and tries every single-test deletion. Run `python3 -IBS check.py` beside the two files. These constructions establish what is possible in this instance. Two individual searches cannot establish a general advantage for either method.

## Why the naive count cannot be attained

There are $80\binom93=6720$ triple occurrences, counting repetitions. Write $m_T$ for the number of tests containing triple $T$, and $r_P$ for the number containing feature pair $P$. The number of excess occurrences is
$$
D=\sum_{T:m_T>0}(m_T-1).
$$
For positive $j$ put $w(j)=\min(1,6/j)$ and take $w(0)=1$. Sum the weighted repeated triples over all unordered pairs of test positions to obtain
$$
W=\sum_T\binom{m_T}{2} w(m_T)\le 3D.
$$
Indeed, for each positive multiplicity $m$ the contribution is $(m-1)\min(m,6)/2$, at most $3(m-1)$. The cap keeps this estimate valid even if many tests share one triple.

Consider two tests intersecting in $k$ features. Let $S$ be the sum of $w(r_P)$ over feature pairs in that intersection. Every shared triple belongs to at most as many tests as each of its three constituent pairs. Its weight is therefore at least the average of their weights. Each pair occurs in $k-2$ shared triples when $k\ge 2$. The total triple weight of this intersection is at least $(k-2)S/3$, which is at least $(S-1)/2$. For $k\le2$ the latter bound holds because $S\le1$. For $k=3$ use $S\le3$, and for $k\ge4$ use $(k-2)/3\ge1/2$.

Sum over the pairs of tests. Each feature pair $P$ contributes to $S$ exactly $\binom{r_P}{2}$ times. Consequently
$$
6D\ge2W\ge\sum_P\binom{r_P}{2}w(r_P)-\binom{80}{2}.
$$
For integers $0\le r\le80$ we can use a linear lower bound.
$$
\binom r2 w(r)\ge 3r-6+3(r-4)/76.
$$
Through $r=6$, subtracting the right side from the left gives $(r-4)((r-3)/2-3/76)$, nonnegative at these integers. From six through 80 the difference is $3(80-r)/76$.

There are 630 feature pairs and their counts sum to $80\binom92=2880$. Hence $6D\ge1700+1080/76$, so $D\ge286$. Subtracting these unavoidable repetitions from 6,720 gives the stated upper bound. The upper bound was derived after the searches and is independent of their outputs. The gap does not demonstrate that a particular improvement over either witness is attainable.
