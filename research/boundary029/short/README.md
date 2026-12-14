# Short unbalanced circuits in the A/B case

Use the [linear contact structure](../../boundary028/triple/README.md#linear-contacts-when-no-switch-remains)
for a cubic graph of girth ten with no dyadic simple cycle.
The faces are all ten-cycles. Each edge is on one to three faces
and at every vertex at least one turn is missing. Each face
alternates private edges and runs in distinct contacts. An
isolated double edge is a contact of two faces. A three-edge
contact $dtd$ has two wide faces using the whole path and a
narrow face using the central edge. Write $F_2$ for the type
of face with runs of lengths $3,3,1$.

Suppose there is **no balanced incidence circuit of length below
18**. The order of an incidence circuit counts its face vertices,
half its length. Take a circuit of order $m=3$ or $4$, necessarily
unbalanced. Count its contacts as follows.

* $s$ are isolated double edges.
* $c$ are mixed. The circuit uses one wide face and the narrow
  face of the contact.
* $w$ use both wide faces.

Then $s+c+w=m$. The following lists contain every possible triple.
They give necessary conditions only.

| Order | $(s,c,w)$ |
|---|---|
| 3 | $(3,0,0),(1,2,0),(1,1,1)$ |
| 4 | $(3,1,0),(2,1,1),(1,1,2),(1,3,0),(0,3,1),(3,0,1),(1,0,3),(1,2,1)$ |

**Additional restriction.** When $m+c$ is even, no circuit face
can have a wide run at an unused contact. In particular a triangle
with a wide-wide contact cannot have a face of type $F_2$ opposite
that contact. Its only possible row is $(1,1,1)$ and the opposite
face uses an isolated double and a mixed contact, leaving at least
one of its two wide runs unused. If all contacts are $dtd$, there
is no triangle and every square must use three mixed contacts
and one wide-wide contact.

## Disjointness

No path of length at most six, with distinct ends on this incidence
circuit and otherwise disjoint from it, can use only edges outside
it. The two circuit arcs and this path would form a theta with
at most $8+6=14$ edges. Some two of its three paths have equal
label sums, giving a forbidden short balanced circuit.

Thus the only meetings among the circuit faces are the scheduled
ones. An extra incidence to a circuit contact would have length
one, and an outside contact joining two circuit faces would give
a path of length two. Every circuit face has at least one unused
contact. At such a contact choose a neighboring face. It lies off
the circuit and has no other contact with any circuit face, since
that would give a return path of length at most four or contradict
linearity for the same face. Neighbors chosen at unused contacts
of two different circuit faces are distinct and disjoint. Equality
or a further contact would give a path of length at most six.
If their meeting were via a circuit contact or one of the chosen
contacts, stop at the earlier forbidden return instead.

## Using both arcs of each face

At each scheduled contact delete just the actual common path of
the two circuit faces. Its length is three for a wide-wide contact
and one otherwise. Use **both** remaining arcs of every face.
At each contact join at both common ends with no edge added.
The disjointness above makes this a union of simple cycles. Each
contact is traversed at its two different ends, with no internal
vertices of the deleted path. Its total length is
$$
                      L=10m-2(m+2w)=8m-4w.
$$

On each face the two arcs have the same parity. Between the
two full scheduled runs an arc has odd length, since it begins
and ends with private edges alternating with odd runs. At each
mixed contact the wide face retains one extra edge at either
end of the deleted path. Thus the sum of the arc parities, one
per face, is $m+c$ modulo two.

Follow one strand for one lap. Its color change is $m+c+1$
modulo two, including the odd sum of circuit labels at the joins.
The two ends of a contact have opposite colors. Thus if $m+c$
is odd, each strand closes in one lap, giving two odd cycles.
Each has length at least eleven, so $L\ge22$. This gives
$w=0$ at order three and $w\le2$ at order four.

If $m+c$ is even, the ends interchange and we obtain one simple
cycle of length $L$. Each unused contact of a circuit face lies
on it in full as used by that face. There is a neighboring face
meeting the cycle in one edge, allowing replacement by nine
edges for an increase of eight. For a wide run use the narrow
neighbor for this. Alternatively on a wide run, using the other
wide face replaces three edges by seven, an increase of four.
Two such choices on different circuit faces are compatible by
the disjointness already proved.

For even $w$, $L$ is 16, 24 or 32, and at 24 one increase of
eight suffices. For odd $w$, $L$ is 20 or 28. A spare wide
run gives an increase of four, with a further increase of
eight on a different face if starting at 20. All these cases
force 16 or 32. This proves the table and additional restriction.

## Why the all-$dtd$ square survives locally

Here is an infinite extension showing a limit of local arguments.
Use four disjoint paths $a_i b_i c_i d_i$ indexed modulo four.
Face $i$ takes the whole preceding path. For $i=0,1,2$ it takes
the middle edge of path $i$, joining $a_{i-1}$ to $c_i$ by one
edge and $d_{i-1}$ to $b_i$ by a fresh five-edge path. Face 3
takes the whole path 3, joining $a_2$ to $d_3$ by one edge and
$d_2$ to $a_3$ by a fresh three-edge path. Complete the first
three contacts by adding fresh seven-edge paths from $a_i$ to
$d_i$. Complete contact 3 by a fresh nine-edge path from $b_3$
to $c_3$.

Run `python3 research/boundary029/short/control.py` to check this
56-vertex union. Depth-first enumeration with least starting
vertex and smaller first than last neighbor counts 247 simple
cycles. There are exactly the eight designated ten-cycles,
none shorter, and no length divisible by four. The incidence
square is unbalanced. For instance, joining the two scheduled
contacts through the shorter arc on each face switches the
contact ends at every step, so this gives a one-lap cycle,
of odd length $1+2+2+2$ **plus the four joins** if taking
the shared edge at every join.

Partition the free portions of these eight faces into private
edges alternating with the unscheduled runs needed for type
$F_2$. The length-five portions have one wide run and the
length-three portion one narrow run. Each seven-edge portion
has a wide and a narrow run, and the nine-edge portion two wide
runs. Keep one private edge before, after and between those runs.

Complete all such fresh runs recursively with new interior
vertices. At a wide run add the complementary seven-edge path
for its wide partner, then the nine-edge path for its narrow
partner. The seven-edge path gives a ten-cycle or increases an
old cycle length by four, since the original run still had
degree-two internal vertices. The nine-edge path gives a ten-cycle
or increases an old length by eight. At a narrow run $bc$, add
edges $ab,cd$ with new ends and two internally disjoint fresh
seven-edge paths from $a$ to $d$. The cycles internal to the
attachment have lengths ten and fourteen. Any other new cycle
uses a nine-edge path instead of $bc$, increasing length by eight.
Subdivide the new faces into runs as above and repeat.

No length divisible by four arises, and all ten-cycles are those
prescribed. In the infinite union each vertex is cubic of type
A or B and all contacts are $dtd$. The only incidence circuit
is the original square, since each addition branches into fresh
faces. Every finite stage still has vertices of degree two.
This control therefore leaves the finite graph question open.
