# Separation of diamond exits

Use the hypotheses and notation of [the small subgraph theorem](../clusters/SMALL.md).
In particular $H$ has minimum degree at least three, and the slots of
each ten-cycle are alternating. Assume the union of these ten-cycles
avoids simple cycles of lengths $4,8,16,32,64$. A diamond in $H$ is
a square with exactly one chord. Its **tips** are the nonadjacent
vertices. A vertex of $H$ outside all diamonds is **ordinary**.

**Theorem.** No two diamonds touch by an edge. Each tip has exactly one
neighbor outside its diamond, an ordinary vertex. Mark each such incidence
at its ordinary endpoint. In the subgraph on ordinary vertices, distinct
marks have distance at least **five**, allowing infinite distance.
In particular they cannot lie at one vertex. In the whole graph $H$
the distance is at least four.

This statement requires no girth bound in the host graph. It limits how
close the vertices losing degree can be when deleting all diamonds.

## Paths in one diamond

By [the small subgraph theorem](../clusters/SMALL.md), diamonds are
vertex-disjoint and isolated from all other triangles. Each has just
two exits, one from each tip, going to distinct outside vertices.
The slot of an exit on its tip face is called a port. Each diamond
has one of the 18 normalized placements in that theorem.

In each placement the following lengths are attainable by simple
paths in the union of the four faces, between the ends of **either**
port. A path of length greater than one necessarily avoids its own
port edge.

* Without further restrictions the lengths include
  $9,11,13,17,19,21,25,29$.
* Even after deleting **both ends of the other port**, the lengths
  include $9,11,17,21$. In particular the given port lies on a
  10-cycle and an 18-cycle completely avoiding the other port.

The [checker](check.py) regenerates the 18 cases by the enumeration in
the small subgraph theorem. It uses that enumeration's names $a,b$
for the chord endpoints and $c,d$ for the tips. For an internal shared
slot make its endpoints the ordered face-pair name with bits 0 and 1.
Traverse them in that order at the alphabetically first face and in
the order given by the sign at the other face. Every remaining slot
has its own endpoints named by the face and position with bits 0 and 1.
Each face contributes the ten cyclic edges on this list of ten vertices.
The two ports are at position one on $c,d$, numbering from zero.
Depth-first search takes all neighbors not blocked or visited until
reaching the target, thus computing actual simple path lengths.

If an edge joins two diamonds it must join tips. There is at most one
further contact, necessarily through their other ports. Use lengths
11 and 21 on opposite sides of the first shared edge, avoiding both
ends of the other port on each side. The two paths meet exactly at
their ends and yield a simple 32-cycle. This includes the case
of two simultaneous contacts. Thus all exits lead to ordinary vertices.

## Two distinct marks

Suppose two distinct marks can be connected by a path of at most five
ordinary vertices, counting the endpoints, with one vertex allowed when
the two marks coincide in location. Choose such a pair and path with
the fewest ordinary vertices $s$. The path is induced. If $s>1$,
no further exit can meet this path, since it would give a shorter
connection with one of its ends. If $s=1$ the chosen diamonds must
be different and the vertex can meet only one tip of each. Hence
among the chosen diamonds and the ordinary path, all intersections
of faces are exactly those specified.

### Different diamonds

Choose lengths $x,y$ between the port ends in the two diamonds.
The chain of $s$ ordinary faces gives a simple cycle of length
$x+y+8s$. Indeed, start with the left port and its complementary
path of length $x$. Replace the port by the other nine edges of
the first ordinary face, gaining eight. At every subsequent step
the new face meets the cycle precisely at the corresponding shared
slot, which is available because it differs from the previous
attachment. The nine-edge replacement has fresh interior, so the
cycle stays simple. Finally replace the last port edge by the
length-$y$ path. The choices below suffice.

| $s$ | $x$ | $y$ | Total |
|---:|---:|---:|---:|
| 1 | 11 | 13 | 32 |
| 2 | 19 | 29 | 64 |
| 3 | 11 | 29 | 64 |
| 4 | 11 | 21 | 64 |
| 5 | 11 | 13 | 64 |

### Returning to one diamond

Here $2\le s\le5$ since the two outside neighbors are distinct.
For each pair of bits $a,b$ take all simple paths between endpoint
$a$ on the first port and endpoint $b$ on the second in the diamond
union, deleting the other two port vertices. The checker computes
the resulting length sets $X_{ab}$ by the same depth-first search.

On each ordinary face, removal of the incoming and outgoing slots
leaves two disjoint arcs of lengths $d,8-d$ with $d=1$ or 3.
Order their starting endpoints and their final endpoints short first.
Choose one arc on each face. At each join, including the two ports,
use the shared edge exactly when the two chosen ends differ. This
gives a simple path between the two specified port endpoints, using
no vertices of the diamond except possibly endpoints of the ports.
There are no extra intersections along the chain. The deleted vertices
in the computation of $X_{ab}$ ensure the return path meets this one
only at its two prescribed ends. The sum of the lengths gives the
length of a simple cycle.

Here are the exact length computations in `returns`. A bit set
at index $j$ encodes attainability of length $j$. For each starting
endpoint $a$ keep two sets for the two current ends. Initially only
endpoint $a$ is possible at length zero. At a new face let $r$ be the
current end coinciding with the start of the short arc. Call the
sets at $r,1-r$ respectively $U,V$. After the face the two sets are

$$
 ((U\cup(V+1))+d,\quad (V\cup(U+1))+(8-d)).
$$

At the final port allow either identification of the current ends
with its endpoints. For each target $b$ take the lengths ending there
and the lengths ending at the opposite end plus one. Add each length
from $X_{ab}$ and test the union over $a,b$ for a forbidden length.
Trying both choices of $r$ and $d$ independently at every step and
either final identification covers all joins regardless of signs.
The $18\cdot 2\cdot 4^s$ cases for each $s$ all give a witness.

This excludes every path of the stated size. A shortest path in
$H$ using a diamond must enter and leave via the two different tips,
which are nonadjacent, and so has length at least four. This proves
the last distance claim.

## Reproduction

Run from the repository root after the checks in
[the small subgraph theorem](../clusters/SMALL.md).

~~~sh
python3 research/boundary027/ports/check.py
~~~

Expected output

~~~text
diamond placements 18
port lengths [9, 11, 13, 17, 19, 21, 25, 29] avoiding other port [9, 11, 17, 21]
return patterns {2: 576, 3: 2304, 4: 9216, 5: 36864}
~~~
