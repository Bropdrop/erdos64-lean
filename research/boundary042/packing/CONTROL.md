# A cost obstruction that survives any fixed list of short-cycle tests

Fix any integer $L\ge4$. There is a sequence of 2-connected
cubic graphs of girth greater than $L$ with a positive density
of pairwise disjoint subdivisions of $K_4$ of bounded order.
Nevertheless, for **every** fixed $s$, a simple path meeting
$k$ disjoint subdivisions of order at most $s$ costs
$\Omega_{L,s}(k^2)$ edges for large $k$. Meeting even one
vertex per member suffices for this lower bound. For one
fixed choice of $s$ there are paths through arbitrarily many
members with distinct entry and exit in each and quadratic
cost.

This is a control on the [compatible path question](CHAINS.md).
The graphs avoid all dyadic cycles **up to $L$**. No
exclusion above $L$ is asserted. They have two-edge cuts.
They therefore do not disprove a linear cost bound using
full dyadic exclusion or stronger connectivity.

## A base with distant ports

Here is an elementary construction for any fixed $L$.
Put $r=4L+12$. Take the set of all words of length at most
$r$ in three letters with neighboring letters unequal,
including the empty word. For each letter make an involution
by deleting it at the front if present there, otherwise
prepending it if there is room, and fixing the word in
the remaining case. In the finite permutation group these
three involutions generate, no nonempty reduced product
of at most $r$ of them is the identity. Acting on the
empty word produces a word of the product's length.

The Cayley graph on this group with these three generators
is finite, simple, cubic, connected and has girth greater
than $r$. A simple cycle would give a reduced product.
It is 2-connected, since left multiplication is transitive
on vertices for right-generator edges and a finite connected
graph of order at least two has noncut vertices (leaves
of a spanning tree suffice). It has a subdivision of
$K_4$. Otherwise deleting an edge gives a series-parallel
expression by the [network argument](PROFILES.md#construction-universe).
Restoring that edge in parallel gives treewidth at most two
as in [the bag construction](CHAINS.md#distinct-lengths-at-arbitrary-ports).
A graph with such a decomposition has a vertex of degree
at most two, by taking an unshared vertex in a leaf bag
after pruning leaf bags contained in the adjacent bag,
or using the single remaining bag.

Choose vertices at distance $2L+4$ by following a reduced
word of that length from the identity. A shorter path
would yield a nonempty reduced relation of length below
$r$ after cancellation. Subdivide one incident edge at
each chosen vertex once. The resulting graph $N_0$ is
2-connected, has two degree-two ports $x,y$ at distance
greater than $L$, and is otherwise cubic. Subdivision
preserves the girth lower bound and the existence of the
chosen $K_4$ subdivision. Put $b=|V(N_0)|$. Some simple
$x$–$y$ path traverses the subdivision between distinct
ports. Indeed use two disjoint paths to it by 2-connectivity
and Menger's theorem, allowing zero-length paths. Trim
to first contacts and join inside the subdivision.

## Two branches at each step

For $j\ge1$ take two disjoint copies of $N_{j-1}$ and
two new vertices $x,y$ as the ports of $N_j$. Join $x$
to both child $x$ ports, and $y$ to both child $y$ ports.
Use the graph $G_h=N_h+xy$ with the edge added only at
the top, for $h\ge1$. All vertices are now cubic.
The two parallel branches and the 2-connected bases give
2-connectivity. More explicitly, for each $j$ deleting
a new port still leaves the two children joined at the
other one. After a deletion inside a child, its remainder
is connected by induction, still touches at least one
new port and the other child joins both new ports.

Organize the vertices on the full binary tree of height
$h$. An internal node carries a pair of vertices, a leaf
carries a whole base. The height of a node is its distance
to a descendant leaf. The two edges entering a child
are its entire external boundary in edges. A simple path
between the ports of $N_j$ uses one whole child traversal,
recursively down to a base. All such traversals therefore
cost more than $L$. Any cycle within a base already has
length greater than $L$, and every other cycle must cross
one of the two-edge boundaries and traverse that child
between its ports. This proves the girth claim.
There are $2^h$ disjoint base subdivisions on
$(b+2)2^h-2$ vertices in total.

## Counting visits near the leaves

Deleting the leaf bags leaves two trees joined by the
single top edge. Consequently every subdivision of $K_4$
uses at least one leaf vertex. For a subdivision of order
at most $s$ all its vertices are in bags of height at most
$s$, since each edge changes the height by at most one.
Write $A=b+2s$.

Fix any simple path $P$. Consider the disjoint copies of
$N_j$ at height $j\le h$. Within a copy containing neither
end of $P$, any visit is necessarily a single traversal
between the ports, by the two-edge boundary. Thus such
a copy contributes at most $A$ vertices of $P$ in bags
of height at most $s$, and if visited costs at least
$2j$ edges inside it.

There are at most two copies containing ends of $P$.
Together they contribute at most $4(j+2)A$ vertices
in bags of height at most $s$. Indeed trace the downward
tree paths from these copies to the bags containing the
ends. At any height there are at most two bags on the
traces. There are at most $2(j+1)$ child subtrees hanging
from the traces, since each of the at most two descending
paths has at most one unused child per step and at most
two children at its final node, with none there if it reaches a leaf (the looser bound
$2(j+2)$ also suffices). Each such child subtree contributes
at most $A$ by the no-end traversal rule. The traces
themselves contribute at most $2A$.

If $P$ meets $k\ge\max(64A,16As)$ disjoint subdivisions of order at
most $s$, at least $k$ distinct vertices of $P$ occur in
the indicated low bags. Put $j=\lfloor k/(16A)\rfloor\ge s$, so the copies at height $j$ cover all low bags.
We have $h\ge j$, since otherwise the end-copy estimate
at height $h$ would bound these visits by less than $k$.
At height $j$ at most $k/2$ of those visits can be in the
end copies. Thus at least $k/(2A)$ other copies are
traversed, giving length at least $k^2/(32A^2)$.

For comparison there is a path ending at the top $x$
port traversing $h+1$ different base subdivisions with
length $O_b((h+1)^2)$. At height zero use the selected
base path. To end at $x$ at positive height, first finish
at $y$ in one child, pass via the new $y$ to the other
child, traverse it from $y$ to $x$ down to one selected
base path and come up to the new $x$. The construction
ending at $y$ is the reflection with port names exchanged.
No vertex repeats and the increment in length is
$O(b+h)$ at height $h$. This also shows why the lower
bound is a genuine cost obstruction.
