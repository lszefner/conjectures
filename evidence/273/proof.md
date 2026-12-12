# Finite avoidance argument

## Reduction and law

For cutoff N start with one row m = p−1 per prime 5 ≤ p ≤ N, with arbitrary
assigned residue. Process primes r in decreasing order, their powers r^j < N
also in decreasing order. Whenever fewer than r live rows are divisible by
r^j, delete all such rows. Stop at the first failure for each r since smaller
powers have at least as many multiples. Every row is even, so primes above
N/2 cannot divide a row.

An avoiding assignment on the reduced system lifts in reverse deletion order.
At each reversal fix the other prime coordinates and the lower j−1 digits at r.
No row present just after this deletion uses digit j. Each row restored now
forbids at most one value of it, even when it also tests higher digits. Thus
some value is safe. The Chinese remainder theorem realizes the final assignment.

Start with N = 700,000. The sieve in `retained` leaves 13,938 rows. Group them
by largest prime factor q. A factor map records the full prime power for each
dividing prime. Use [the table](base.json) of hurdles 0 ≤ T[q] ≤ q−1, with
T[2] = T[3] = 0. In increasing order of q sample a residue modulo the highest
q-power anywhere in the reduced system. Given all earlier coordinates, each
value can receive at most q/(q−T[q]) times uniform mass. Fill values avoiding
the current group first, then others as necessary. Continue even after a hit.
In particular, any specified residue modulo d = q^j, j ≥ 1, has conditional
probability at most

    c(q,d) = q / (d (q−T[q])).

For m = b q^a in group q with q not dividing b, define I_m to indicate agreement
modulo b. Put w_m = q^(1−a), S = Σ w_m I_m and H = T[q]. The forbidden uniform
fraction is at most S/q by a union bound. The safe values can accept at least
max(0,q−S)/(q−H) in capacity. Hence the conditional hit probability is bounded by

    (S−H)₊ / (q−H),        v₊ = max(v,0).

## Ordinary costs

For each earlier prime r replace all its tests at once by nested tests
U_r ≤ c(r,d), with one common uniform on [0,1] per prime, independent between
primes. Missing factors always pass. Apply replacements in descending order.
Fix the earlier history and the already substituted independent uniforms.
Write the current sum as C + Σ w_i X_i with nonnegative weights. If the
conditional probability of exceeding H is h, and test probabilities are at
most p_i, the expected positive part is at most

    (C−H)h + Σ w_i min(h,p_i).

Indeed, integrate over the exceedance event. This expression equals the
integral of the nested sum minus H on [0,h], bounded above by its full
positive-part integral. This justifies each replacement without any independence
assumption on the original tests. Denote the resulting cost, including division
by q−H, by A_q.

The checker partitions each uniform at its exact thresholds. Once replaced,
coordinates can be integrated in any order. The weighted calculation tracks
the unresolved live rows and settled successful weight, scaling by 100 Q/q
where Q is the greatest q-power in the group. Drop a state only if even all
remaining successes cannot cross H. For unit weights, the alternative packed
calculation stores integer masses by settled count as digits in base 2^d
with 2^d strictly greater than the product of interval denominators (one common
denominator per coordinate). No coefficient can carry. Shifts add successes
and the highest occupied digit gives the largest possible settled count.
These procedures compute the same integral for unit weights.

## Early union and first hits

Count groups 2 and 3 together. Their independent uniform coordinates give
A₂ + A₃ = Σ 1/m over those rows. Subtract a guaranteed overcount E from
that sum. An intersecting pair saves at least the reciprocal of its lcm.
Adding another row saves its intersection with the union already counted.
Unused early rows can always be charged in full.

At q > 3 count only a first hit. On earlier histories avoiding all previous
groups, multiplying any agreement test by avoidance of a subset of early
classes leaves it unchanged. On the other histories first-hit probability is
zero and the altered positive part is nonnegative. Thus the same integral
method bounds first hits with these masks. For costs C_q replacing ordinary
costs, use credit

    E + Σ (A_q − C_q)

over replaced groups only. For each branch use each group once. Take the
minimum credit over the exhaustive cases below. Subtract that minimum from
Σ A_q to bound the probability of any hit.

### Two ways to compute replacement costs

**Prefix costs.** Use either the disjoint triple 4,6,18 or the disjoint five
4,6,18,12,16, naming classes by modulus. Mask only the rows listed in
`selected`, each divisible by 2 exactly once and coprime to 3. Assign each a
bit indicating whether its parity matches class 4. Replace ternary tests
conditional on binary history and then binary tests conditional on U₃ = u.

* For the triple, equal parity leaves binary mass 1/4. The opposite parity
  leaves mass 1/2 for u ≤ 5/9 and zero thereafter, since 6 and 18 remove
  disjoint thirds and ninths in that parity.
* For the five, 16 lies in the other quarter of the parity of 4. Class 12
  occupies one opposite quarter with a low ternary digit different from both
  6 and 18. Equal parity therefore leaves 3/16. The two opposite quarters
  allow ternary fractions 2/9 and 5/9. Their combined binary endpoint is
  1/2 through 2/9, then 1/4 through 5/9, then zero.

For the latter calculation begin at endpoint 1/2 for opposite parity.
On (2/9,1/3] ordinary ternary powers at most 3 survive. On (1/3,5/9] and
(5/9,1] only rows without a ternary power survive among ordinary tests.
Recompute the cost difference on those strips with the corrected endpoint,
using lengths 1/9, 2/9 and 4/9. Maximize separately over all bit strings per
group. Incompatible worst choices between groups can only enlarge the bound.

**Block costs.** Keep the actual binary and ternary coordinates x,y. Mask
all rows of the selected shapes below. First replace earlier primes above 3
as in the ordinary argument. Within each product of uniform intervals the
surviving rows are fixed. The remaining shape of a row is d = 2^i 3^j, its
binary and ternary part. For each selected d combine its active weights into
one test placed at a single residue modulo d outside the mask in the sense
that the mask is subtracted from its support. Indeed the original contribution
is a convex combination of such full-weight tests, with coefficients proportional
to the individual weights. Convexity of the positive part permits taking the
maximum over these placements, successively for each shape. Choosing different
maxima on different interval products is conservative.

Enumerate placements for each block on the grid x mod 16, y mod 9. Each
selected d divides 144. Sum within the block before rearranging. Along one
axis, fixing the other, sort each block and each unselected individual test
in decreasing order. This can only increase the positive-part integral by
the preceding nested-test argument applied to the level indicators of each
function (write each as a sum of nonnegative increments times indicators).
Repeat along the other axis. Each unselected test becomes a rectangle with
side lengths 1/2^i and 1/3^j, including finer powers. The sorted blocks remain
constant on the coarse cells. Discard entrywise dominated arrays, then take
the maximum integral over the product of remaining block choices. The checker
splits at coarse boundaries and rectangle endpoints, integrates by exact areas,
and averages with the interval volumes. It also reproduces A_q without masks.

Use blocks (2,4,8), (6,12), (16) with ternary sort first unless specified.
Two exceptions at q = 5 are given below.

## Exhaustive credits at 700,000

Take the first applicable case. Relabel digits in the low-digit trees as
needed, permuting children of a common parent. All moduli are even, so ternary
digits can be relabeled separately on each binary parity. These bijections
preserve uniform measure and send each residue cylinder to one of the same
shape. Higher digits can be retained. This normalization concerns the uniform
pair after replacement of later coordinates.

1. **4 meets 6.** Use E = 1/12 alone.
2. **6 meets 18.** Use E = 1/18 alone.
3. **4 meets 18.** Save 1/36. Class 6 has the other parity, so 16 meets
   either 6 or 18. Add at least 1/144, counting 16 after these three.
   Normalize the three to residues 0,3,10 modulo 4,6,18 respectively.
   Use this three-class block mask at 5 and 7 only.

Otherwise 4,6,18 are disjoint. Both 6 and 18 have parity opposite to 4
and distinct low ternary digits. Normalize their three residues to 0,3,1.
Parameterize 12 by x = a mod 4, y = b mod 3 and 16 by x = c mod 16.
The five individual sizes total 89 of 144 grid cells. Compute the loss
89 minus union size over all 192 triples (a,b,c). The checker verifies the
orbits below by exchanging odd quarters, translating ternary digits on even
parity and applying a common XOR to the two high bits of x mod 16.
Each transformation preserves the normalized triple.

4. **Positive loss.** Use the following three subcases.
   * For loss at least five (132 placements), use E = 5/144. Use triple
     prefix costs at 5,11,13,17,19,23 and the triple block mask at 7.
   * For loss four (40 placements), use E = 4/144. Representatives are
     (1,1,2), (1,2,3) and (2,0,1). For each, use its full five-class block
     mask at 5 and 7 and triple prefix costs at 11,13,17,19,23.
   * For loss three (12 placements), use (2,0,2). Every residue modulo
     256 meets the five-class union in at least 3 of 2304 cells modulo
     lcm(144,256), checked by enumeration. Thus E = 3/144 + 1/768 = 17/768.
     Mask only the five. At 5 use blocks (2,16), (4,8) with binary sort
     first. At 7,11,13,17,19 use the usual blocks. At 23 use the triple
     prefix cost. This is the limiting branch. No losses of one or two occur.

5. **Zero loss.** The eight placements form one orbit represented by
   (1,2,2), giving residues 5 mod 12 and 2 mod 16. Use five-class prefix
   costs at 11,13,17,19,23 and the five-class block mask at 7.
   At 5 use blocks (2,6), (12) with ternary sort first. If 36 meets the
   five, use E = 1/144 (each relevant lcm is at most 144) and mask the
   five at 5. Otherwise use E = 0 and mask all six at 5, checking all seven
   possible disjoint residues modulo 36. Take the least resulting credit.

All other groups retain ordinary costs. With the verified credits the margin
1 − Σ A_q + min credit is approximately 6482.235603 ppm at 700,000.

## Direct extension to 750,000

Repeat the reduction, checking all 13,938 old rows occur unchanged among
14,773. Include newly retained rows even if their primes were below 700,000.
The sole new coordinate is 229 with T[229] = 228. Through q = 23 keep the
old sampling law, extending higher digits independently and uniformly. Old
low-group estimates still bound the union of old low hits. Charge each of
the 58 additional low rows separately by the product of c(r,d) over its
prime powers, valid by conditioning in coordinate order.

Above 23 use the safe-first distribution on the enlarged groups. The caps
still hold and all old costs here were ordinary. Compare the old and enlarged
**integrals** on the same independent uniforms. With S the enlarged sum,
Z its new portion, H = T[q], the positive part is increasing and 1-Lipschitz,
so

    (S−H)₊ − (S−Z−H)₊ ≤ Z 1{S>H}.

For each new row its weight divided by q−H times its probability of passing
the earlier tests equals its full product of caps. Multiply this by an upper
bound on the conditional probability of S > H given those earlier tests.
The conditioning truncates each earlier uniform independently. For a test
at r with endpoint u, if the new row has endpoint v there (1 if absent),
the conditional endpoint is min(1,u/v). All rows still share the same
uniform at each prime.

Since every weight is at most one, S > H requires more than floor(H)
successful rows. For this necessary count event, track settled failures
by count and unresolved failures by a bit mask. Retire a row after its last
nontrivial test. The settled set at each layer is fixed, and remaining
uniforms are independent of past outcomes. Equal states therefore have the
same count law for every continuation. Settled identities could matter for
the weighted event, which is why this step uses the count bound.

Process coordinates by decreasing expected failures, then decreasing prime.
Split at all conditional endpoints. Discard as impossible only states with
at most floor(H) rows still possible. Keep up to the specified width in
descending mass order, breaking ties by fewer settled failures then smaller
failure mask (bits in increasing modulus order). Charge the entire probability
of every state removed by this width limit. Charge every surviving terminal
state as well. At each layer impossible, paid and retained masses sum to one.
Thus one minus impossible mass bounds the desired conditional probability.

The 777 conditional charges span 39 groups. The [extension table](extension.json)
records group sums including all pruning charges. Subtract these and the direct
charges once from the starting margin. The resulting positive fraction in
[the README](README.md) implies positive avoidance probability on the reduced
system. Reverse deletion and CRT give the asserted integer.
