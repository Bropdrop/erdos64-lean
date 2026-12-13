# Triangles through a block E

Use the [marked pieces](../pieces.py) O, T, P, B, U, R, S, V,
W, X, Q, the thirty types D and the 150 types E. Work in a
finite simple cubic graph of girth ten under the A/B hypotheses,
counting all ten-cycles. Assume it has no simple dyadic cycle.
The block intersections are the identified marks including their
ends, each mark paired once. Every ten-cycle belongs to a block.
Within a block each mark has degree-two ends disjoint from those
of the other marks, and lies on a constituent ten-cycle.

**Conclusion (finite checks).** In a simple graph of such blocks
there is no triangle through E. The all-E case is the
[separate triangle test](../all_e/). In particular the argument
applies in the first simple graph before grouping the short O/T
circuits and again in the final simple graph.

We also exclude a triangle E, A, O with two links between A and
O and just one each between E and the other two, where A is any
of R, S, V, W, X. This last assertion does not require simplicity
of the entire block graph or the all-E case.

Run from the repository root

~~~sh
python3 -B research/boundary031/flexible/check.py
~~~

## Path matrices

For a mixed triangle choose the direction and starting position
so its order is E, H, K with H of a type other than E. For each
block choose ordered distinct incoming and outgoing marks. The
[generator](rows.py) lists every pair with each of the two
possible outgoing link twists. Number the ends 0 and 1 as in the
constructor. The matrix entry at $(a,b)$ records every possible
length of a simple path from end $a$ of the incoming mark to end
$b$ of the outgoing mark, with the outgoing index flipped when
the outgoing identification reverses order. Avoid the other end
of each mark. In `travel` forbid both starting ends after the
initial vertex. Record a path at the **first** visit to either
end of each potential terminal mark, continuing the search for
other terminal marks. A spare mark visited en route is traversed
in full by degree two. At each mark `walk` also records all
return lengths, from its first end to its second avoiding the
edge itself. Both traversals use vertex masks for simplicity.

The row contains the type letter, incoming and outgoing return
sets and the four path sets. Restore the full block indices,
marks and twists of all realizations when needed. There are
62,775 distinct rows from 67,292 choices.

## Testing the first two positions

Two return lengths across a single link sum to the length of a
simple cycle. Discard a link if a sum is at most ten or equal
to 16, 32 or 64. In fact each return has length at least nine.
Take a path at each position and at each join use a common end
if possible, otherwise traverse the link edge. The three paths
and joins form a simple cycle in the original graph because the
three blocks have no other meetings. This also holds if there
is an extra link avoided on at least one side. Length ten is
impossible since each ten-cycle belongs to one block whereas the
paths include edges exclusive to different blocks. Indeed the
first step between marks must leave the starting mark by an
edge internal to that block.

Write $J$ for the two by two matrix with length zero on the
diagonal and one elsewhere. Multiply matrices by adding lengths
and taking unions over the intervening index. This permits every
join, with the twist already supplied by the preceding path.
For every pair of rows $X,Y$ at E and H passing the single-link
test at their common edge, [triangles.cpp](triangles.cpp) uses
$$
                          Q=JXJYJ .
$$
This includes all three joins, so length $p$ in entry $(a,b)$
combines with every length $q$ in entry $(b,a)$ of K. Each bit
mask uses bit $d$ for length $d$. The computation may discard
partial lengths at least 64 since K contributes a positive length.

The generator checks there is a path of length 1 through 11
at every ordered pair of marks. Thus if all four entries can
each complete every cost 1 through 11 to 16, 32 or 64, the pair
is impossible. To test this, for each mask $p$ take the union
with its translations by 32 and 48. Check bits 53 through 63,
corresponding to costs 11 through 1. Of 8,775,194 pairs, the
993,204 with H of type R, S, V, W or X **all** pass this
universal length test. This already proves the doubled-side
assertion. Use either of the two A to O links. Inside O the two
paths around the decagon between the scheduled marks have
lengths from one to seven, and at least one avoids the extra
mark. So this test supplies the two other paths with no collision.

For the remaining pairs form the transpose of the complementary
length sets for all targets at most ten or equal to 16, 32 or
64. First use the intersection of all four sets. It suffices
that this intersection meets the set of all path lengths in every
row for K, forgetting the ends. Keep only minimal such sets by
inclusion. The routine `minimal` considers the masks in increasing
order, since a proper subset has smaller integer mask. There are
218 retained sets. For each of 7,368 pairs failing both tests,
try every row for K with its actual ends and return restrictions
at both remaining single links. The only surviving ordered types
are EPP, EPT, ETP and ETT. This stage uses no assumption about
other triangles.

## Using the outside edges

The [driver](check.py) expands the 7,168 surviving row triples
into 32,400 placements. It enumerates the individual paths again,
keeping the spare marks visited. For paths of lengths $d,e,f$
with end pairs $(a,x),(b,y),(c,z)$ including outgoing twists, the
length after joining is
$$
            d+e+f+(x\oplus b)+(y\oplus c)+(z\oplus a).
$$
The routine `other_two` charges all three joins to the last two
paths, recording every pair of their spare-mark counts for each
length and each presentation $(a,x)$ from E.

For any lift of length 24 or 56, count the spare marks traversed
on each of the three blocks. If one count exceeds the sum of
the other two, the corresponding exterior neighbors are distinct
by simplicity and one of them meets the lift on its own mark
alone. Indeed each additional meeting with the lift consumes one
of the other traversed marks. In that exterior neighbor the rest
of a ten-cycle through the mark gives a nine-edge path with
fresh interior. Replacing the mark by this path gives a simple
cycle of length 32 or 64. The check `imbalance` leaves 17,952
placements.

Now for each E type draw a graph on its marks, joining a pair
if some remaining placement uses them as the two scheduled
marks of E. In total there are 35 edges across these graphs.
Every actual adjacency between two neighbors of this E block
gives a triangle and hence such an edge. Here we use the separate
exclusion of all-E triangles. The graph includes all orientations
and mark choices, so we can keep the labeling of this E block
fixed.

In a remaining placement forbid on E every spare mark adjacent
in this graph to **either** scheduled mark. Each other spare mark
leads to an outside block meeting neither H nor K. For a path
at E take a largest independent set among the unforbidden marks
it traverses. The exact recursion `independent` branches on
excluding the least mark or taking it and removing its neighbors.
The corresponding exterior blocks are pairwise disjoint, meeting
the triangle only along their own marks. If the independent set
has size $n$, the nine-edge replacements therefore give every
increase $8t$ with $0\le t\le n$, always preserving simplicity.
For every remaining placement `simultaneous` finds paths and
such an increase attaining 32 or 64. This excludes all mixed
triangles and proves the conclusion.
