# One graph bound, many inequalities

**Spectral graph theory · 248 comparisons and 799 follow-up deductions**

The [Duhamel–Cazenave catalogue](https://arxiv.org/abs/2611.03879) lists computer-generated inequalities for connected simple graphs. A single bound on the Randić index, followed by exact polynomial comparisons, verifies **248 entries** marked open in the 5 December 2026 archive. Several are equivalent or weaker forms of the same statement. The count measures catalogue coverage. It makes no claim to 248 distinct theorems or to priority.

## The common argument

Take a connected simple graph on at least two vertices. Let $A$ be its adjacency matrix, $D$ its diagonal degree matrix, $r$ the rank of $A$ and $s$ its largest eigenvalue. Write
$$
R=\sum_{\{i,j\}\in E}\frac{1}{\sqrt{d_i d_j}}.
$$
The key inequality $2R\le rs$ was already proved as [Theorem 34 in Cazenave’s report](https://arxiv.org/pdf/2611.03879#page=26), including a Lean verification. The status field of the catalogue can lag the accompanying report. For example, catalogue entry 87042 asks for precisely this after dividing by two. The bound also follows from the [graph energy inequality of Arizmendi and Arizmendi](https://www.sciencedirect.com/science/article/pii/S002437952030447X).

For a direct proof set $B=D^{-1/2}AD^{-1/2}$. The trace of $AB$ counts each edge twice with its Randić weight. Every unit vector $v$ satisfies $|v^TBv|\le1$, by applying $2|ab|\le a^2+b^2$ to the normalized coordinates at each edge and summing. The eigenvalues of $A$ have absolute value at most $s$, since replacing a vector by its entrywise absolute value can only increase the absolute Rayleigh quotient to at least its original value. In an orthonormal eigenbasis of $A$, only $r$ terms contribute to the trace. Each is at most $s$.

## How the remaining comparisons work

The maximum degree is at least $s$ by the eigenvector equation at an entry of largest magnitude. The largest Laplacian eigenvalue is at least one plus the maximum degree. Indeed, the star centered at a vertex of maximum degree has that eigenvalue, and adding edges adds positive semidefinite matrices. Radius and diameter are at least one. For a maximum over vertices, evaluate the expression at a vertex of maximum degree.

The checker works directly from the original prefix expressions. It lowers the right side using these bounds and checks it is at least $rs/2$. Here is an example of a power comparison. Since $r\ge2$ by the two-by-two submatrix on an edge, and $s\ge1$,
$$
r^s=r\exp((s-1)\log r)\ge r(1+(s-1)/2)\ge rs/2.
$$
This proves entry 2305.

For the general calculation, handle the single edge separately. Otherwise $s\ge\sqrt2$ by the Rayleigh quotient on a three-vertex path, allowing an extra edge. Put $\sqrt s=1.18+y$ with $y\ge0$. Check integer ranks 2 through 9 separately, then write $\sqrt r=3.16+x$ with $x\ge0$ for all larger ranks. Square roots of fixed integers are rounded down to hundredths when needed. The checker uses rational arithmetic throughout.

For a power with polynomial lower bounds $b,e$ on its base and exponent, require nonnegative coefficients and constant base term $b_0\ge1$. Choose an integer $k$ between zero and the constant term of $e$. With $z=(b_0-1)/(b_0+1)$ the first four terms of the inverse hyperbolic tangent series give
$$
c=2(z+z^3/3+z^5/5+z^7/7)\le\log b_0.
$$
A valid lower polynomial is $b^k\sum_{j=0}^4(c(e-k))^j/j!$. Discard terms of degree above two in either variable only in polynomials with nonnegative coefficients. Finally compare coefficients against the exact polynomial $rs/2$, which has degree at most two in each variable.

## A separate check in the other direction

After the Volas study ended, we reused the five exponent choices to test a different set of formulas. The [additional list](../evidence/spectral/further.txt) contains 799 comparisons in which the Randić index appears on the right. These are deductions from published theorems. They include direct restatements such as entry 643, even though its status field still says open. They are separate from the 248 comparisons above.

Write $n$ and $m$ for the vertex and edge counts. We use four results as inputs from [Cazenave’s report](https://arxiv.org/pdf/2611.03879). The Python program checks the algebraic consequences and assumes these theorems.

- Theorem 2, due to Favaron, Mahéo and Saclé, gives $m\le sR$.
- Corollary 5 gives $\sqrt{n-1}\le R\le n/2$, including the Bollobás–Erdős lower bound.
- Lemma 16, due to Yang and Lu, gives $R\ge \mathrm{diam}/2+\sqrt2-1$.
- Theorem 31, due to Maskrey, gives $\lambda_2<R-1$ for the second largest adjacency eigenvalue.

At a largest coordinate of a nonnegative eigenvector for $s$, the degree is at least $s$. Applying $A$ twice there gives $s^2$ at most the sum of neighboring degrees, at most $2m-s$. Thus $s+1\le2R$. The Laplacian has rank $n-1$ by connectivity, trace $2m$, and largest eigenvalue at most $n$ by comparison with the complete graph.

| Quantity on the left | Upper polynomial used | Entries |
|---|---|---|
| Second adjacency eigenvalue | $R-1$ | 561 |
| Largest adjacency eigenvalue | $2R-1$ | 70 |
| Laplacian rank | $R^2$ | 69 |
| Adjacency rank or largest Laplacian eigenvalue | $R^2+1$ | 74 |
| Diameter or radius | $2R-0.82$ | 24 |
| Laplacian trace | $2R(2R-1)$ | 1 |

For the eigenvalues of $A$ and the two distances, put $\sqrt R=1+y$. Otherwise put $R=1+y$. All six targets have degree at most two in their respective variable, and $y\ge0$. Bound the right side below as before. Use $2R-1$ as a lower bound for Laplacian rank, two for adjacency rank and the largest Laplacian eigenvalue, and one for the other positive graph quantities. For example, entry 3191 follows immediately from $n-1\le R^2\le R^r$.

## Replay and correction

We supplied the graph bound and the polynomial method. Volas proposed five choices for the exponent calculation. The first automated check scored 252 rows. An independent checker reading the original formulas found that the initial conversion had wrongly substituted a lower bound for radius in a denominator or a subtracted term. Entries 2399883, 2399895, 2399896 and 2405044 are excluded. This does not decide their truth.

Download the [authors’ ZIP](https://www.lamsade.dauphine.fr/~cazenave/papers/preuves_spectrales.zip) and save the [checker](../evidence/spectral/check.py) beside the [original entry IDs and anchor parameters](../evidence/spectral/certificates.txt) and the [follow-up file](../evidence/spectral/further.txt). Run `python3 -IBS check.py preuves_spectrales.zip` with Python 3.10 or later. Each anchor caps $k$ at that value or the floor of the constant exponent term, whichever is smaller. The checker requires the exact archive SHA-256 printed in its source. A newer archive may change the formulas or their status.
