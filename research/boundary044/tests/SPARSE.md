# Losing a fixed fraction at every level

Even for cubic 3-connected graphs of arbitrarily large **fixed**
girth, the path hypothesis of the [packing theorem](../speed/PATHS.md)
does real work. For every fixed $g$ we construct an infinite sequence
where **any** $o(n)$ vertex-disjoint simple paths cover $o(n)$ vertices.
The obstruction is the loss of a child at each of many nested cuts.

Use the Petersen graph $Q$ with two pentagons on $a_i,b_i$ for
$i\in\mathbb Z/5$, the first in steps of one and the second in
steps of two, joined by the matching $a_i b_i$. It is 3-connected.
Deleting at most one vertex per pentagon leaves two connected
parts and a surviving matching edge. Deleting two in one leaves
the other intact and every survivor on the damaged pentagon has
a matching edge to it.

A spanning cycle would use two or four matching edges, by the cut
parity and connectivity. With two, their indices must be adjacent
in both pentagons, which is impossible. With four, label the unused
index zero. On each pentagon the two edges incident to zero are
forced, as is the edge joining the remaining two vertices. This
gives two separate cycles
$$
 a_4a_0a_1b_1b_4a_4,\qquad a_2a_3b_3b_0b_2a_2 .
$$
Therefore $Q-v$ with the three neighbors of $v$ as ports admits
no spanning simple path between any two ports. Such a path would
close through $v$.

Start with $K_4$ and replace each vertex by $Q-v$, matching the
three incidences to different ports in any order. Repeat on all
current vertices for $h$ rounds. Finally replace every remaining
vertex by the same [leaf piece](README.md#leaf-piece) $F$ for
girth at least $\max(4,g)$. All these operations preserve cubicity,
simplicity and 3-connectivity by the [gluing argument](README.md#three-copies-of-the-binary-tree).
A cycle crossing a leaf boundary uses a path between distinct ports,
so the girth claim follows from their separation and the girth in
$F$. The intact $w$-cycle in each $F$ is an explicit power of two.
Thus the example only tests an attempted implication from degree,
connectivity and any fixed lower bound on girth.

For $0\le j\le h$, a cell of height $j$ consists of the descendants
of one vertex with $j$ rounds remaining. Its order is $9^j|F|$ and
it has three boundary edges. The cells of that height partition the
$n=4\cdot 9^h|F|$ vertices. Fix any packing by $p$ disjoint paths.
A cell containing no endpoint of the packing is visited by at most
one path in one contiguous passage. Indeed each visit uses two of
its three boundary edges. In a visited cell of positive height
the same applies to each child, so contracting the visited children
gives a simple path in $Q-v$ between distinct ports. It omits at
least one child. Inductively at most $8^j|F|$ vertices of such a
cell are covered.

At most $2p$ cells of height $j$ contain endpoints. For every
$j\le h$ the covered fraction is at most
$$
                 (8/9)^j + 2p\,9^j|F|/n .
$$
If $p=o(n)$ take the upper limit at each fixed $j$, then let $j$
grow. This proves the assertion, uniformly over all choices of the
paths. In particular the same conclusion holds if the minimum
path length tends to infinity, by disjointness.

The construction allows one to exclude **any fixed initial list**
of powers of two by the girth choice. It leaves open the task of
using exclusions at growing scales in the terminal paths of nested
regions.
