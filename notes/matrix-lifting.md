# Lifting three commuting binary matrices modulo four

**Archive note · [Problem statement](https://arxiv.org/html/2611.30952v1#S1)**

Given three pairwise commuting n × n matrices over the two-element field, can one choose matrices of the same size modulo 4 that commute pairwise and reduce to the given matrices modulo 2?

## An exact test for one triple

Write [A,B] = AB − BA. Choose integer representatives A, B, C with entries 0 and 1. Their commutators have even entries, so form E(A,B) by dividing [A,B] by 2 over the integers and reducing modulo 2. Define the other two errors cyclically.

Every possible lift has the form A + 2X, B + 2Y, C + 2Z with binary corrections. Expanding the first commutator modulo 4 eliminates 4[X,Y]. After dividing by 2, the entire problem becomes three simultaneous linear equations over the binary field.

- [X,B] + [A,Y] = E(A,B)
- [Y,C] + [B,Z] = E(B,C)
- [Z,A] + [C,X] = E(C,A)

The sign disappears in characteristic two. A solution gives the lifts directly. Conversely, a selection of scalar equations whose left sides sum to zero and whose right sides sum to one certifies impossibility. Row reduction supplies such a selection whenever the system is inconsistent. The archive records a Lean check of the lifting criterion.

## Which triples are covered?

The written arguments cover **all sizes n ≤ 9**. They also cover arbitrary sizes when an invertible binary change of the three generators makes two of them square to zero. Their product may be nonzero.

Another argument applies to a direct sum of grades 0 through L. Suppose the three matrices send grade j into grades j+a, j+b and j+c respectively, with positive integer shifts and zero spaces outside the range. If **L < a+b+c**, the lifts can preserve those shifts. The proof uses [projective-space cohomology](https://stacks.math.columbia.edu/tag/01XS). Direct multiplication verified 120 corrected examples of sizes up to 89. These examples sample the graded result and give no general dimension bound beyond nine.

A separate search examined triples derived from a four-matrix example. It stopped partway through case 2,788. The archive supplies neither an inconsistent system for a commuting triple nor a proof that every system is consistent.
