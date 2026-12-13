# Multiple links between pairs of pieces

Use the same [A/B hypotheses and notation](../small/README.md).
An ordinary piece O is an $F_0$ face. A theta piece T is the union
of two $F_1$ faces sharing their wide run. These pieces have disjoint
face sets. If only $F_0,F_1$ occur they partition all faces, since
each $F_1$ face has precisely one wide partner. The local result
below also allows other faces outside the two pieces under study.

Each piece has **marks**, which are the one-edge intervals where
it can meet another piece.

* O is a ten-cycle with five alternating marks.
* T has paths of lengths 3, 7 and 7 between two common endpoints.
  Mark 0 is the middle edge on the short path. Take the long paths
  in the direction opposite to the short path. On each long path
  mark edges 2, 4 and 6 in that order, numbering the three marks
  1,2,3 on one path and 4,5,6 on the other. Orient each mark along
  its path.

Indeed, the third face on a wide run meets it only at its central
edge. Every other run is a singleton. Within a piece marks have
disjoint endpoints. Between pieces a link can be an isolated double
or a theta's central mark meeting another piece's singleton at a
triple. In the latter case both wide faces already belong to that
theta. Two singleton runs cannot share a triple, since there is
only one narrow face. Thus a shared mark determines both pieces
and no other vertex intersections are possible away from marks.

## Classification

**Computer-assisted conclusion.** If two pieces have multiple
links, they are both T and have exactly two links. Up to exchanging
the pieces, swapping the long paths of either, and reversing all
paths of either together, there are two remaining forms. Each
identification reverses the specified mark directions.

| Form | First identification | Second identification |
|---|---|---|
| Balanced | 1 with 1 | 6 with 6 |
| Unbalanced | 0 with 2 | 2 with 5 |

For this terminology color each T alternately along its paths.
Every peripheral mark starts in the same color and mark 0 starts
in the other. Colors on the pieces can be made consistent across
both links exactly in the balanced form, which gives the balanced
square of the [small-circuit classification](../small/README.md).
The unbalanced form uses two of $\{0,2,5\}$ on each piece, so
the unbalanced double links form a matching. Balanced doubles use
one of the disjoint pairs $\{1,6\},\{3,4\}$ on each piece, giving
degree at most two in the graph of balanced doubles.

## Reproduction and coverage

Run `python3 -B research/boundary029/pieces/pairs.py` from the
repository root. The script imports the single-face extension
test from [small/check.py](../small/check.py).

A pair of constituent faces can share only one contact. Hence O
cannot have two links with O, and the bounds on links are two
for OT and four for TT. For each possible count $k\ge2$ choose
a subset of $k$ marks on the first piece, an ordered selection of
$k$ distinct marks on the second, and two possible orientations
per identification. Reject center-center matches. For each
identification take the Cartesian product of the sets of incident
faces in the two pieces. These products must be disjoint by the
one-contact rule. This includes both faces on a central mark.

For TT keep the least tuple of sorted triples (first mark, second
mark, orientation) under the symmetries stated above. A reversal
on one piece reverses the order of the three peripheral marks
on each long path and negates every orientation. Swapping the
pieces inverts the correspondence without changing its signs.
These symmetries preserve the marked pieces and all test conditions.
The script uses no symmetry filtering for OT.

Identify the endpoints as specified and leave every other vertex
distinct. Reject any further common edges, since all contacts
between the pieces were prescribed. Traverse every simple cycle
on this unit graph from its least vertex in both directions.
Reject lengths below ten, lengths 16 or 32, or extra ten-cycles.
As in the small-circuit check, every ten-cycle inside a union of
faces must use a private edge and so is already a selected face.

At each remaining mark seek one more face. At a free central mark
this is a required narrow face meeting both constituents. At a
free peripheral mark, try a singleton partner or one wide partner.
The second choice relaxes the full requirement of two wide
partners. For the additional face, all intersections with the
given pieces are among these same available marks. Choose their
cyclic order, directions and intervening distances with the
[full single-face test](../small/README.md#coverage-of-the-finite-check).
A new face may meet several marks, provided their sets of old
owners are disjoint. Reject the assignment if even one necessary
extension is impossible. No joint compatibility of different
extensions is assumed.

| Pieces | Links | Assignments | Core passes | Extension passes |
|---|---:|---:|---:|---:|
| OT | 2 | 720 | 0 | 0 |
| TT | 2 | 90 | 7 | 2 |
| TT | 3 | 507 | 0 | 0 |
| TT | 4 | 717 | 0 | 0 |

The checker asserts the exact surviving representatives as well
as the counts. They allow arbitrarily large local neighborhoods.
Both unit graphs have girth ten and no cycle of length divisible
by eight. All degree-three vertices have type A or B, and all
degree-two vertices are paired by the remaining marks, with one
or two faces through each according to its role. The checker
verifies these conditions. Adding a fresh nine-edge path across
each free mark makes its endpoints type A at a peripheral mark
or B at a central mark. The new faces are $F_0$ once their other
marks are completed by continuing the construction. The same
[iteration argument](../small/README.md#what-local-tests-cannot-exclude)
keeps all cycles away from multiples of eight. This gives infinite
models and finite portions with degree-two boundary, without
establishing a finite cubic realization of either form.
