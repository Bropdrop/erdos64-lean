# Short balanced circuits on ordinary pieces and isolated pairs

Assume a finite simple cubic graph of girth ten without a 16- or
32-cycle. Count all ten-cycles as faces. Each edge belongs to one
to three faces and every vertex has a missing turn. Use the
[A/B structure](../../boundary028/triple/README.md) and the
[O/T pieces](../../boundary029/pieces/README.md).

Take **any collection** of O and T pieces such that no two pieces
in the collection share more than one mark. Use the simple graph
on these pieces whose edges are shared marks. Color each piece
alternately with bits, with the sign of a link the difference of
colors at a shared vertex. The sign is the same at the other
shared vertex. A circuit is balanced when its sign sum is even.

**Theorem (finite checks).** The following hold without assuming a
lower bound on the girth of this graph or any grouping of exterior
faces.

* Every balanced triangle uses three T pieces. It has either
  three central marks or just one, with the placements below.
* Every balanced square has pieces O,O,O,T in cyclic order and
  **exactly one chord**, between the two O pieces next to T.
  Its two triangles are unbalanced. Any face outside the square
  meets its union on at most one mark.
* **All balanced triangles and balanced squares taken together
  are pairwise vertex-disjoint.**

Run from the repository root

~~~sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic research/boundary030/short/check.cpp -o /tmp/short30
/tmp/short30
g++ -std=c++17 -O3 -Wall -Wextra -pedantic research/boundary030/short/cross.cpp -o /tmp/cross30
/tmp/cross30
~~~

## Codes for the placements

For O use the cycle on $0,\ldots,9$ with marks $(2i,2i+1)$
numbered $i=0,\ldots,4$. For T use that same cycle and one
further path from 3 via $10,\ldots,15$ to 0. The central mark
is $(2,1)$, numbered zero, and the others are $(2+2i,3+2i)$
for $1\le i\le6$. All marks are thus ordered with the even
vertex first. The two paths of length seven are called rails.

For a directed circuit the incoming and outgoing marks at each
piece have the following representatives.

| Code | Piece | Ordered pair |
|---:|:---:|:---:|
| 0 | O | 0,1 |
| 1 | O | 0,2 |
| 2 | T | 0,1 |
| 3 | T | 0,2 |
| 4 | T | 1,0 |
| 5 | T | 1,2 |
| 6 | T | 1,3 |
| 7 | T | 1,4 |
| 8 | T | 1,5 |
| 9 | T | 1,6 |
| 10 | T | 2,0 |
| 11 | T | 2,1 |
| 12 | T | 2,4 |
| 13 | T | 2,5 |

The O list follows from dihedral symmetry preserving the marks.
For T take the least ordered pair under swapping the rails and
reversing all three paths, independently. All these operations
preserve or invert the entire coloring of the piece. Retain only
a lexicographically least rotation of each word of codes, then
try all link signs afresh. Bit $i$ of $b$ is one if the outgoing
mark at position $i$ is identified in reverse order with the next
incoming mark. Test all even weight masks. Two central marks
can never be linked since each has two incident faces already.

For each triangle the remaining code words are
$$
(3,3,3),\quad(10,10,10),\quad(3,7,9),\quad(3,9,7),
\quad(7,9,10),\quad(7,10,9)
$$
with $b=0,3,5,6$. Thus a traversal using a central mark continues
through the middle mark on a rail. In the one-center case the
other two pieces connect opposite rails at two extreme marks,
at the same end in one piece and at different ends in the other.

The only square word is $(0,1,0,9)$ with $b=0$ and a reversed
link from position 0 to position 2 identifying marks $(3,2)$
or $(4,3)$, listing the two mark numbers. The reversed link
makes both constituent triangles unbalanced.

## Enumeration

The [checker](check.cpp) tries each diagonal 02 or 13 of a square
as absent or as any two vacant marks identified in either direction.
The core is the union of the pieces with all those links specified.
All remaining vertices are distinct. In `build` a pair of marks
is merged by renumbering one to the other's vertices. An edge
can have both its endpoints renumbered into the same other piece
only if it is the shared mark, by the one-link condition. This
is how a second copy of the shared edge is skipped.

Before constructing the core, `lifts` tries one simple path in
each piece between its two circuit marks. The path meets the
marks only at its ends. `Piece::search` traverses all possibilities.
Join consecutive paths by using their shared mark if the ends
are different. They form a simple cycle before chord identifications,
and the result after identification still has no immediate reversal,
even at closure. Indeed a path edge at a join cannot be the
shared mark. Two consecutive pieces meet only along that mark.

* Any such closed walk of length at most 16 is simple. A repeated
  vertex would split it into two positive closed walks, each
  containing a cycle by absence of internal backtracking. Their
  total length would be at least twenty. So reject any length
  below ten or equal to 16. Also reject length ten since a
  ten-cycle in the core must be one of the constituent faces.
  Indeed every ten-cycle uses a private edge, hence a constituent
  face containing this edge must be the cycle itself. The chosen
  paths each use edges outside the two scheduled marks. A simple
  cycle using them cannot be a constituent face, since it uses
  a path in a neighboring piece outside the shared mark.
* At length 32 a chord must identify two vertices on the cycle.
  Every vacant mark has two degree-two ends before identifying
  chords. A path through either end uses the entire mark.
  So both chord marks must occur on the path choices. Filter
  the bit sets of chord assignments for every 32-cycle.

On the resulting graph, `Graph::cycles` checks all simple cycles
of length at most 32 from their least vertex, in both directions.
It rejects lengths below ten, 16, 32 or any additional ten-cycle.
There are 3,472 even sign patterns including the piece words for
triangles and 71,056 for squares.

| Order | Chords | Passing lift test | Passing cycle test | Passing exterior test |
|---:|---:|---:|---:|---:|
| 3 | 0 | 35 | 31 | 24 |
| 4 | 0 | 66 | 66 | 0 |
| 4 | 1 | 10,502 | 129 | 2 |
| 4 | 2 | 330,828 | 0 | 0 |

## Simultaneous exterior contacts

Every remaining mark has to be covered by another face. At a
central mark this must be a narrow face. At a peripheral mark
there can be one other singleton run on a double edge, or two
wide faces on a triple contact. Every intersection with an
exterior face is on one of these marks. In particular the two
noncentral edges in the shared three-edge run of a T piece
already have both their faces. The marks met by one new face
have disjoint sets of old face owners by linearity. A single
new face may still use marks on both rails of the same piece.

A row is one possible exterior face, with its cyclically ordered
marks, the width on the new face at each one, and the paths
between them. Start at the least mark in its fixed orientation.
Try every order and orientation of the others, and every choice
of width consistent with the mark, with at most two wide runs
on the new face. If $e_i$ is one when the new face is wide
at mark $i$ and zero otherwise, a gap between visible shared
edges $i,j$ has length
$$
                       1+e_i+e_j+2t,\qquad t\ge0.
$$
There is a private edge between runs, plus one lateral edge
for each wide end. Each intervening run and private edge cost
an even number. The interiors of the gaps are fresh and disjoint.
Function `extend` tries all such lengths making a ten-cycle.

Before adding each gap of length $d$, `Graph::insert` tests
simple old paths between its ends of length at most $32-d$.
Any new cycle uses the whole inserted path. Reject lengths below
ten, 16, 32 and any ten-cycle except the prescribed one, which
must occur on insertion of the last gap. A private edge in each
gap ensures this face is not complete earlier. The other known
faces exhaust all possibilities for ten-cycles by the private-edge
argument. Weighted edges for fresh paths are exact because their
interiors are of degree two. In particular the test also considers
cycles using several gaps.

If all free marks can be extended individually by paths of nine
edges we may stop without ruling out the pattern. Otherwise
`cover` removes a row if some other mark has no remaining row
compatible with it. A row covers all its own marks simultaneously.
The test `compatible` on two distinct rows uses the following
necessary conditions.

1. If they share an old mark both must be wide there. For such a
   shared mark the test relaxes all other conditions on the pair.
2. With disjoint sets of old marks, any further meeting must be
   a path of one or three edges strictly internal to one gap of
   each face. Indeed a meeting on an old vertex would visit the
   same old mark. Try disjoint additions or any such shared path
   in either direction. Install the first row, then test the
   second with the same path tests as above. In the overlap case
   split the gap containing the overlap into two nonempty new
   paths on either side of the common part. The new ten-cycle
   uses both new paths. No extra ten-cycle is permitted.

These deletions cannot remove the first row of a genuine completion
to be lost, since all actual exterior faces would still be present
to satisfy its demands. Thus an empty list for any mark rules the
core out. In both surviving square placements the checker further
verifies that **every** individually possible row has just one mark.

## Two triangles cannot share a piece

Suppose two distinct balanced triangles share an edge. Deleting
their common edge leaves a balanced square on four T pieces,
contradicting the square classification. Now suppose they share
just the piece $P$, with other pieces $A,B$ and $C,D$.
Flip the colorings so that the links in both triangles have sign
zero. Any extra link from $\{A,B\}$ to $\{C,D\}$ has sign one,
since otherwise it closes another balanced triangle through $P$
sharing an edge. At most one such link occurs. If two share a
piece they give a balanced triangle with the opposite side,
and if disjoint they give a balanced square with $AB$ and $CD$.

The checker takes each ordered pair of surviving triangle patterns,
chooses each possible position of $P$ in each pattern, and applies
all four symmetries of the marked T to align the second copy of
$P$ with the first. In `together` reversing all three paths also
flips the two incident signs, and exchanging the rails preserves
them. The four scheduled marks at $P$ must be distinct. This
leaves 11,264 labeled placements.

Before a possible extra link, run `Graph::support`. It intersects
the available mark endpoints across all 32-cycles, storing just
one endpoint per mark since its two vertices have degree two.
If none remain, a 32-cycle exists and no single link can destroy
all of them. Otherwise check the graph without the extra link
and require that no possible pair of free marks for the extra link
lies in this intersection. As in the lift test, any 32-cycle
not visiting both marks survives. All 11,264 placements fail.

## A square cannot share a piece with another short balanced circuit

Compare any two distinct balanced circuits of orders three or four,
with the first a square. If the second is a triangle only the T
can be shared. For two squares their three O vertices on each
form a triangle because of the chord. Recall that a face outside
a square can visit only one of its marks. In particular an outside
O cannot meet two pieces of the square. Thus the numbers of O
vertices shared can only be zero, one or three. Sharing exactly
two would make the third O of one square meet both of them.

If only one O were shared and also the T, at least one of the
other two O pieces of the second square would meet both the
shared T and the shared O. This is again impossible. If all
four vertices are shared then so is the square, since the
induced graph is a four-cycle with just one chord and has only
one Hamilton cycle.

The [second checker](cross.cpp) tests all remaining nonempty
intersections in the following table. This uses the shape list
and the exterior-face restriction proved by `check.cpp`.

| Shared pieces | Second circuit | Alignments | Recursive calls | Survivors |
|---|---|---:|---:|---:|
| one O | square | 360 | 864 | 0 |
| one T | square | 16 | 16 | 0 |
| all three O | square | 8 | 8 | 0 |
| one T | triangle | 576 | 12,048 | 0 |

Take both possible placements of the first square. For each
placement of the second circuit, choose the shared vertices
and identify each shared piece using all automorphisms that
preserve its set of marks. For O these act by $j\mapsto s\pm j$
modulo five, changing the endpoint order when the sign is
negative. For T use the four automorphisms given above.
Adjust the signs on incident links by the corresponding flips.
Where links lie on two shared pieces the two specifications
must agree, including the sign. The table counts alignments
after that requirement and before checking mark availability.

The recursion `visit` constructs the graph with all specified
links. Reject repeated use of a mark, a second link between
pieces or a link between two central marks. For each square,
record which faces of each outside piece use a marked edge
of the square. Reject any such face using a second mark in
the square. The function `rail` gives the incident face mask
on a piece, with both bits set for a central mark.

Any further identifications can only be links between pieces
belonging exclusively to different circuits. Indeed the graphs
on each of the two constituent vertex sets were specified in
full. A simple cycle of length below ten or equal to 16 remains
a cyclically non-backtracking walk even after any additional
links. To see this, two different incident edges could collapse
only if they now lie in the same two pieces meeting at their
common vertex and the other endpoints are subsequently
identified. This would be a second link between those pieces.
Within a piece no two vertices are identified. Thus such short
cycles are forbidden even before all links have been added.

For length 32 a collision is necessary. Save one such cycle
from the depth-first search. Some additional link must match
two free marks both on that cycle, since each still has
degree-two ends. Try all such links in both orientations. The
order of adding identifications is immaterial, so any genuine
completion is represented at each step by at least one of the
branches. The number of available marks decreases. There is
no branch free of the short obstructions and 32-cycles.

Together the two tests show that **the balanced triangles and
balanced squares form a vertex-disjoint collection**.

## Limits of the test

Each individual triangle or square placement in the final list
has no cycle of length divisible by eight, checked by the
unbounded enumeration `Graph::divisible`. Adding fresh nine-edge
paths at free marks therefore gives the same arbitrarily deep
extensions as the [earlier short models](../../boundary029/small/README.md#what-local-tests-cannot-exclude).
This does not establish finite cubic realizations.

## Representatives for merging

Run `python3 -B research/boundary030/short/iso.py` from the root.
For each surviving placement the [checker](iso.py) records its
links with indices of pieces, marks and signs. Choose the least
sorted list under all permutations of pieces preserving their
types and all independent marked-piece symmetries from the
alignment test. A common list supplies an explicit marked
isomorphism. Six representatives suffice.

| Name | Word | Mask | Chord | Rows |
|---|---|---:|---|---:|
| R | 3,3,3 | 0 | none | 8 |
| S | 3,7,9 | 0 | none | 4 |
| V | 3,7,9 | 3 | none | 4 |
| W | 3,9,7 | 0 | none | 4 |
| X | 3,9,7 | 3 | none | 4 |
| Q | 0,1,0,9 | 0 | 3 with 2 reversed | 2 |
