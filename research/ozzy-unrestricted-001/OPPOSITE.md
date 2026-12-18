# A short odd cycle through a terminal

Use the [two-deficit minimum and terminal paths](LAYERS.md). Suppose all
power-length terminal paths, allowing length two, have length eight.
Call the family of these paths R. Two such paths are opposite if they
differ at both first and last edges.

**Claim.** An opposite pair is misaligned. If the terminal distance
is seven, at least one of the two terminals belongs to a simple cycle
of length three, five or seven. Thus at distance seven, absence of
these cycles **through the terminals** forces a power-length terminal
path of length at least sixteen. Odd cycles elsewhere are allowed.

## Forcing opposite ends

Each first edge and each last edge occurs in R by one-edge avoidance.
There is an opposite pair. Indeed take two different first edges,
and if the corresponding paths have the same last edge, any path
using the other last edge is opposite to one of them.

Suppose for contradiction all opposite pairs align. Each opposite pair
has an internal meeting, or it gives a sixteen-cycle. The first
meeting has index at least three and different from four. Index one
is excluded by the first edges, and the two prefixes at index two
or four would close a square or octagon. Reversing the paths gives
a last meeting at most five and different from four. Thus each pair
either meets only at three, meets only at five, or meets at both
three and five. In the last case the fourth vertices also coincide
by square exclusion. At any meeting we may splice either prefix to
either suffix, since alignment precludes other intersections between
the pieces. This gives four paths covering every endpoint choice.

Suppose P,Q meet only at three, at vertex z. The four incident edges
used there are distinct, so z has degree at least four. Take a path
R' with P's first edge avoiding P's edge entering z. This uses the
[simultaneous deletion rule](LAYERS.md#why-an-aligned-family-at-length-eight-forces-a-cycle),
whose degree calculation needs only that z is high. In detail, merge
the terminals, which have disjoint neighborhoods. The merged vertex
and z both have degree at least four. Delete the other first edge
and P's edge entering z. This costs at most two total deficit, so a
dyadic cycle is forced in the smaller graph. It must switch between
the original terminals and therefore opens to the required path.
The path R' cannot have z at position three since two different
two-edge routes from the same first neighbor to z would make a square.

Of the four paths obtained by splicing P,Q through z, choose the one
opposite to R'. They must meet at position five since position three
differs. Splice R' to this path there. The resulting path keeps its
first five steps and changes last edge. It is now opposite to a
different member of the four, with the other suffix from z. This
again requires equality at position five. The two suffixes have
different vertices at five, a contradiction. Reversing roles of
the terminals excludes a meeting only at five.

Thus every opposite pair agrees at positions three through five.
Splice one such pair to cover the four endpoint choices, retaining
this common segment. Every member of R is opposite to one of the
four and must contain this segment. That contradicts one-edge
avoidance, proving the opposite-pair assertion.

## Terminal locations

Write i,j for the positions of a shared interior vertex on the two
misaligned opposite paths. At terminal distance seven, combining
the shorter prefix and shorter suffix gives a walk of length
$8-|i-j|$, so $|i-j|\le1$. Write m and M for the minimum and
maximum values of $i+j$. At a minimizer the prefixes meet just
at their ends, since an earlier internal intersection would have
a smaller sum. At a maximizer the analogous fact holds for suffixes.
Consequently the two terminals lie on cycles of lengths m and
$16-M$, respectively. Neither cycle contains the other terminal.
Their lengths sum to at most sixteen. This last statement also
holds without the distance hypothesis.

Assume both lengths avoid $\{3,5,7\}$. Each is then six
or at least nine by dyadic exclusion. Some length is six, and by
reversal take $m=6$. Its meeting has indices $(3,3)$. The other
length can only be six, nine or ten. Ten would give $M=m=6$ and
no misalignment. Nine gives $M=7$, requiring indices $(3,4)$ or
$(4,3)$ although both positions three are used. Six gives $M=10$,
with indices $(5,5)$. A disagreement would then require sum seven
or nine, using one of the already occupied positions three or five.
This proves the claim.

## Local sharpness

Take the union of the edges of these four lists, with terminals 0,8.

    0 1 2 3 4 5 6 7 8
    0 9 10 4 3 11 12 13 8
    0 1 14 15 16 17 18 13 8
    7 19 20 21 22 9

This 2-connected subcubic graph has four distinct cubic terminal
neighbors, distance seven and girth seven. The terminal path lengths
are 7,8,12,13,14,15,19. Every edge can be avoided by a path of
length eight. The cycle lengths are 7,9,10,11,13,14,15,18,20.
The first two paths are opposite and traverse the edge 3–4 in
opposite directions. The deficit is seventeen, so this only tests
the local reasoning. It precludes replacing seven by five using
these path and degree conditions alone.

Run `python3 -I check_opposite.py` in this directory to check the
control and the terminal location argument on all two-path overlaps.
