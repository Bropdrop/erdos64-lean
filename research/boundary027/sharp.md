# Two shared slots are insufficient

For each odd $m\ge3$, take $m$ separate ten-cycles with vertices
numbered from zero through nine in cyclic order. Identify the edge
$4,5$ of each face with the edge $0,1$ of the next, cyclically.
Match the even ends to each other except at one identification,
where the even end goes to the odd end. Take the union as a simple
graph, keeping just one copy of each identified edge.

Every identification involves two disjoint slots, each used once.
The arcs between successive shared edges have lengths three and
five and private interiors. Thus no other vertices or edges are
identified, and the face intersection graph is an $m$-cycle.
Its label sum is one. There are $8m$ vertices in the union,
$2m$ of degree three and $6m$ of degree two.

Consider an arbitrary simple cycle in the union. Each arc is
traversed in full or omitted. The number of arcs used per face
has constant parity around the ring, by summing degrees at the
two ends of each shared edge. The shared edge itself contributes
an even number to that sum.

* In odd parity exactly one arc per face is used. The closed
  traversal has odd length by the label sum.
* In even parity, each face contributes both or neither arc.
  Two consecutive contributing faces have no joining edge in
  the traversal, since both endpoints already have degree two.
  At a transition between a contributing and an empty face the
  shared edge is required. Two consecutive empty faces cannot
  use it. If any face is empty, connectedness therefore forces
  a single run of $t\ge1$ contributing faces. The length is
  $8t+2$, which is two modulo four.
* With both arcs on every face and no joining edges we have
  two disjoint cycles by the [two-arc lemma](clusters/README.md),
  since $m+1$ is even. This cannot be the edge set of a single
  simple cycle.

Thus none of these unions has a dyadic cycle. This shows the
uniform threshold three in the [theorem](README.md) is sharp.
The degree-two vertices mean these examples do not refute the
Erdős–Gyárfás conjecture.
