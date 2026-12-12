# How many cubes can have distinct pair sums?

**[Erdős problem 1206](https://www.erdosproblems.com/1206) · Bounds for sets of cubes**

Call a set of positive roots A admissible if all sums x³ + y³ with x, y in A and x ≤ y are distinct. Can we keep at least cN roots from 1 through N for some fixed c > 0 and every sufficiently large N? Can one infinite admissible set have positive lower natural density?

Every infinite admissible set has **upper logarithmic density below 0.912234**. This density weights each root n ≤ X by 1/n and divides the total by log X before taking the limsup. The bound still allows a positive density.

## What forces roots out?

The identity 1³ + 12³ = 9³ + 10³ forces at least one of these four roots out. Multiplying all four by the same positive integer gives another obstruction. When obstructions overlap, a single missing root can account for several of them.

We gave each root a budget equal to its reciprocal. Each collision used part of the budget of all four roots. Volas found a better order for processing 872 collisions, improving the earlier bound of 0.914056. The [proof and exact calculation](../evidence/1206/proof.md) explain how the finite list yields a bound for infinite sets.

Even when we can choose a fresh set for each N, the limsup of the largest fraction we can keep is **below 0.939007**. A separate Volas search found 122 disjoint collisions, improving the earlier bound of 0.939264. In the other direction the archive constructs one infinite set with at least `X^(8/9−o(1))` roots through X for all sufficiently large X, using [estimates for counting solutions](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf).

## Adding one smaller root costs at most a third

Let B be a finite admissible set entirely above a prescribed positive root a. One can add a while retaining **at least two thirds** of B, even by total nonnegative weight.

By [the absence of three distinct positive cubes in arithmetic progression](https://www.math.mcgill.ca/darmon/pub/Articles/Research/18.Merel/paper.pdf), a new collision must have the form a³ + z³ = x³ + y³ with three distinct roots in B and z largest. Join x and y to their parent z. Each z has at most one child pair by admissibility. A child x cannot have two parents either. A second equation a³ + v³ = x³ + u³ implies y³ + v³ = z³ + u³, forcing y = u and v = z.

The resulting graph is a forest since the smallest vertex on a cycle would have two parents. Starting at the top of each tree, give each sibling pair the two colors different from its parent’s color, using three colors in all. Removing the lightest color destroys every conflict. The bound is sharp even for a = 1, since 1³ + 12³ = 9³ + 10³ forces a deletion from {9, 10, 12}. For infinite B the archive gives a separate probabilistic argument retaining a fraction tending to two thirds by count.

## Unfinished reduction

For a³ + d³ = b³ + c³ with a < b < c < d, put h = b−a and k = d−c. A draft argues that for fixed 0 < ε < 1/3 one can remove all collisions with `hk ≤ d^(1−ε)` or `h−k ≤ d^(1/3−ε)` by deleting largest roots with finite reciprocal sum. The Lean check of the underlying norm and gap lemma was interrupted. Collisions exceeding both thresholds still need control. Neither [density question](https://users.renyi.hu/~p_erdos/1980-03.pdf#page=21) was settled here.
