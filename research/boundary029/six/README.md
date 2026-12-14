# Simultaneous outside faces at the six-face circuit

Assume the [A/B contact structure](../../boundary028/triple/README.md)
and that a shortest balanced incidence circuit $C$ has six face
positions. Use indices $0,\ldots,5$, with join $i$ from face $i$
to face $i+1$ modulo six. Suppose there are no other meetings
between these six faces. Write $w_i$ for the actual width of the
join and $d_i$ for the shorter remaining arc on face $i$ when
its two joins are deleted. Consider the pattern
$$
                w=(1,3,1,1,1,3),\qquad d=(1,1,1,4,4,1).
$$

**Lemma (finite check).** In the absence of simple cycles of
length 16 or 32, at least one width-three join has **both**
ends of type $F_1$, meaning one wide run on each face.

## Forced wide contacts

At each of the four positions $0,1,2,5$ the short arc of length
one meets a width-three join and a width-one join. The first
is a full wide run. The edge of the short arc must be private
since the run is maximal. Hence the width-one join is itself a
one-edge run on this face. The other arc has length five with
private first and last edges. If the face has type $F_2$ (two
wide runs), the middle three edges of this arc are exactly the
other wide run. They have a second wide face, necessarily
outside $C$. By the A/B reduction $F_1,F_2$ are the only
possibilities here.

Suppose neither width-three join has both ends of type $F_1$.
Choose one $F_2$ end of each, giving one position in $\{0,5\}$
and one in $\{1,2\}$. We test the two required outside faces
**together**.

## Why each outside face has at most two sites

A site is the intersection along a single contact with the
union of the six faces (the core). The incidence circuit has
length twelve. After switching labels on $C$ to zero, every
path with distinct ends on $C$, interior off $C$ and length
at most four using no circuit edges has sum one. Otherwise
the shorter closing arc gives a balanced circuit of length
at most ten.

For each contact of an outside face meeting the core, trace
a leg to $C$. It has length one if the contact is on $C$ and
two otherwise, through that contact to a core face. Three
different contacts would give three such legs with disjoint
interiors and distinct ends. Equality of two face ends violates
linearity. All three pair sums would be one, impossible.

Each site is a path of one or three edges by the contact
structure. The central edge alone is possible when at least
one side only uses it. At a contact meeting multiple core faces
take the union of their intersections with the outside face.
This is still one such path. All common vertices are accounted
for since meeting faces share a contact. Different contacts are
vertex-disjoint. Both ends of a site have degree two in the
core, since the outside face uses one further edge there and
the host is cubic.

## Verification

Run from the repository root

~~~sh
python3 research/boundary029/six/check.py
~~~

In [check.py](check.py), number the vertices of the six joins
first in order, with each join numbered along its path. Arc
zero on each face has length $d_i$, arc one length
$10-w_{i-1}-w_i-d_i$. The outgoing ends in this order are
the first and last vertices of join $i$. At the incoming ends
use this order or its reverse according to bit $i-1$ of $b$.
This covers every placement by choosing the numbering of each
join from the outgoing arcs. The all-zero lift has length
$12+\sum_i w_i b_i$ and must be even by balance. Thus we
test all 32 even-parity masks.

Number the fresh arc interiors consecutively, processing arc zero
then one for each face. The four potential second wide runs
start at $16,40$ for faces $0,5$, and $20,24$ for faces $1,2$.
For each required run the outside face may return along a single
new seven-edge path. Otherwise enumerate every other site of
one or three edges in the core disjoint from that run, with both
ends of degree two. Join the two pairs of ends in either order
by two positive lengths making ten in total. Their interiors
are fresh and disjoint. We need not enforce the full contact
rules on these trials.

Every graph test rejects loops, duplicate edges and degree
above three. A depth-first traversal checks all simple cycles
up to length 32 by starting at their least vertex, adding only
unvisited larger vertices before closing. Lengths below ten,
16 and 32 are forbidden.

For both outside faces individually to be possible, the only
remaining triples of mask and starting vertices are

~~~
(34,16,20) (39,40,24) (43,40,24) (46,16,20)
(51,40,24) (54,16,20) (58,16,20) (63,40,24)
~~~

In each case both placements are individually unique. Their
second sites have endpoints $28,31$ and $36,39$ respectively,
and each uses new paths of lengths one and three. These outside
faces must be different since the sets of sites differ. Their
intersections with the core have disjoint vertex sets. Each
has only two new vertices, the interior of its new three-edge
path. If the faces meet, they must share an edge by cubicity,
so these two vertices and their edge coincide, in either order.
The program tests both identifications and the disjoint case.
All 24 simultaneous placements fail, proving the lemma.

## The other width pattern

The same checker also treats the case without extra meetings
with $w=(1,1,3,1,1,3)$ and $d=(1,4,1,1,4,1)$. Here **all four**
faces at the two width-three joins must be of type $F_1$.
The same private-edge argument on the length-one arcs applies
at positions $0,5,2,3$, with potential second wide runs starting
at $16,40,26,30$ respectively. Again the sum of the short arc
lengths is twelve. Of the 32 even masks, twelve pass the core
test and none permits even one required outside wide face.
