# A contact count on opposite halves of a square

Use the final simple graph of blocks from the [main proof](../README.md).
This argument treats all triangles through D and all squares
through D without E. The two letters signify the thirty groups
D from [packet 030](../../boundary030/higher/) and the 150
[merged pairs E](../doubles/). Assume no simple dyadic cycle.

**Contact inequality.** Consider a chordless square $ABCF$
with no triangle in the graph of blocks through $A$. Choose a
path between the two scheduled marks at each block, using no
other endpoint of those marks. At each join include the common
edge if the endpoints differ. Write $a$ for the contribution
of $A,B$ with their two outgoing joins, $b$ for the contribution
of $C,F$ with theirs, and $u$ for the number of vertices in
$A,B$ unmarked in their respective blocks. If
$$
                    2a > (a+b)+2+u,
$$
then the simple cycle of length $a+b$ can be lengthened by
eight in the original graph.

Indeed the two paths on the first side visit at least $a$ vertices
counted within their respective blocks. At most $u$ are unmarked,
and four are endpoints of scheduled marks. All other marked
vertices are on fully traversed spare marks since their ends
have degree two. Thus at least $(a-4-u)/2$ spare marks occur.
On the second side there are at most $(b-2)/2$. Every traversed
spare mark on the first side leads to a distinct exterior block
by simplicity and the absence of a triangle through $A$. Such
a block meets the cycle elsewhere only if it also contains a
traversed spare mark on the second side. The strict inequality
leaves at least one block with no such obstruction. Replace its
shared edge by the other nine edges of a constituent ten-cycle,
preserving simplicity. This proves the claim even if that block
also meets unused parts of the square.

## Application to D

Run `python3 -B research/boundary031/higher/check.py`.
The [driver](check.py) uses the path enumeration and
[endpoint matrices](../../boundary030/regroup/README.md#path-calculations)
of packet 030. For each exterior mark it also finds all lengths
of simple paths between the endpoints other than the mark.
There are 129 distinct return sets for D and 480 for E. Each
pair contains complementary lengths for 16, 32 or 64. A single
link is the entire intersection, so joining the two returns gives
a simple cycle. This rules out every D to E link. For all other
blocks the [square checker](squares.cpp) uses the same comparison
to show that every neighbor of D must be O, T or P.

Take $A$ of type D. Test all pairs $AB$ with $B$ one of O,T,P,
excluding a hit between returns about their joining mark.
Split the family by the bit $z$ indicating a length 19 return
on the incoming mark of $A$. Use the matrix products and
entrywise subset reduction from the preceding proof, reading
the shared operations from the prefix of
[products.cpp](../../boundary030/regroup/products.cpp). All
comparisons here are unconditional since D is flexible.
Every product paired with any single O,T,P has a hit of length
at most ten or equal to 16, 32 or 64. Thus no triangle passes.
The ten-cycle exclusion uses a private edge from each block
and the fact that every ten-cycle is a constituent face.

A square through D must now be chordless. For $CF$ use any
non-E type $C$ and any O,T,P type $F$. Reject a return hit
on the link $CF$, and when $z=1$ reject a return of length 13
at the outgoing mark of $F$. This preserves all possible
squares. In addition to the direct targets, allow 56 with
$a\ge40$. Indeed D has 48 vertices and sixteen marks, and
O,T,P have respectively zero, two and four unmarked vertices.
Thus $u\le20$, and $2a\ge80>56+2+20$. The contact inequality
produces a simple cycle of length 64. All comparisons pass.

| $z$ | Reduced left products | Reduced right products | Pairs needing the detour |
|---:|---:|---:|---:|
| 0 | 5,836 | 6,482 | 0 |
| 1 | 22,086 | 5,484 | 60 |

The earlier test based only on the number of marks on the
opposite block loses information when that block is P.
Counting both halves simultaneously uses the actual paths.
