# How small can a bipartite graph with impossible color lists be?

**Archive note · [Problem 629](https://www.erdosproblems.com/629)**

Give each vertex a list of k distinct colors. A proper coloring picks one color per vertex and gives adjacent vertices different colors. What is the smallest number n(k) of vertices in a bipartite graph for which some lists make this impossible?

The completed computations in this archive give **35 ≤ n(4) ≤ 40**. They exclude every split into two parts through 34 vertices. For complete bipartite graphs with one part fixed at six or seven vertices, the smallest opposing part that admits a bad assignment has 122 or 91 vertices respectively.

## A 40-vertex certificate

In a complete bipartite graph, mark the colors reserved for the left side red and the rest blue. A coloring exists exactly when every left list meets red and every right list meets blue.

Take four disjoint pairs of colors, with entries labeled 0 and 1 in each pair, and three extra colors. On each side put all 12 lists consisting of a full pair and two extras. Of the 16 lists choosing one entry from each pair, put the eight with even label sum on the left and the eight with odd sum on the right.

If two extras are red, every pair must contain blue to satisfy the right lists. A fully blue pair would let us choose an all-blue transversal of even parity, defeating the left side. If two extras are blue, the symmetric argument rules out a fully red pair using odd parity. In either case every pair must split. The all-blue and all-red transversals then have the same parity because four bits change. Even parity defeats the left side and odd parity defeats the right. This proves the [40-vertex upper bound](https://combinatorialpress.com/article/ars/Volume%20044/volume-44-paper-14.pdf#page=9).

## Why the lower bound stops at 35

Complete all cross edges of a smallest bad example and minimize its palette. Any two colors must share a list, since otherwise merging them preserves list sizes and any coloring pulls back. Each color therefore occurs at least ⌈(q−1)/3⌉ times for q colors. At 35 vertices there are 140 slots, so q ≤ 20.

A proposed exclusion of order 35 would raise the lower bound to 36. The standalone replay checked the construction above and all 17 splits for palettes of sizes 4 through 17. A later replay of the archived program excluded all 17 splits at sizes 18, 19 and 20 as well. A separate review of the inherited counting bounds and certificate logic is still needed before raising the lower bound here. At order 36 a possible frequency pattern for a 15 + 21 split survived preliminary tests. No bad lists realizing it were established.

## A near miss at 39 vertices

In a separate search on 39 vertices and 12 colors, the [best Volas candidate](../evidence/629/lists.json) blocked 4,077 of the 4,096 red subsets. An [exhaustive check](../evidence/629/check.py) confirms that the 19 remaining subsets give valid colorings, so it provides no counterexample.

The [general question](https://www.renyi.hu/~p_erdos/1980-07.pdf#page=4) and the exact value at four remain undecided here.
