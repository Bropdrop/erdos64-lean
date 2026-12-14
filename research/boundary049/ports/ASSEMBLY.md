# When a six-port shore cannot be used three times

Throughout let $Q$ be finite, simple, cubic and 3-connected
with every three-edge cut isolating a vertex. For an induced
region on $U$ write $b(U)$ for the number of outgoing edges.
Their incidences in $U$ are the outlets. A visit is a simple
path in the region between used outlets, possibly a singleton
if they are at one vertex. For an even nonzero set of used
outlets and a prescribed outside matching, we want disjoint
visits whose internal pairs and the outside pairs together
form one circuit. Only the pairs in the outside matching
are prescribed. See the [general six-incidence test](README.md).

## Exactly six outlets

**Theorem.** Suppose $F=Q[U]$ is connected with exactly
six outlets at distinct vertices. For two or four used outlets
in bridgeless $F$ one can route every outside matching. For
all six, even allowing bridges, the **only** failures are
the two shapes below with the specified pairing.

1. Two vertices $x,y$ themselves have outlets matched to
   each other. The rest of $F$ consists of two connected pieces.
   Each has one edge to $x$, one to $y$, and two outlets
   matched to each other.
2. Two vertices $x,y$ have no outlets. The rest of $F$
   consists of **three** connected pieces. Each has one
   edge to $x$, one to $y$, and two outlets matched to
   each other.

In both shapes there are no other edges between the indicated
parts, in particular none between $x$ and $y$. A piece of order
two in this description is allowed.

Indeed a bridge would split the outlets $3+3$. Each side has
at least two vertices since $F$ has minimum degree two, so
needs at least four edges back in $Q$, of which only one
is the bridge. Thus six used outlets would give a successful
$3+3$ split. In the bridgeless case the [central theorem](CENTRAL.md)
applies. Both $A$ and $B$ there have exactly three outgoing
edges in $Q$, one for each incident pocket and one for each
uncovered outlet. Their complements are nonsingletons. Thus
both are singletons and each has at most one outlet. This
forces precisely the two shapes. Conversely the partition
obstruction proves failure in each shape for the given matching.

For four used outlets a bridge of $F$ **can** give a $2+2$
split if two unused outlets lie on opposite sides of the
bridge. In that case the two same-side pairs are forced inside
and cannot be matched that way outside. The precise statement
even with repeated outlet vertices is the bridge test of the
[general result](README.md).

### A genuine obstruction to the local claim

Take $F$ to be a six-cycle in order $1,2,3,4,5,6$ and the
outside pairing $(12)(45)(36)$. With all six outlets used
each vertex must use exactly one inside edge. The two
alternating perfect matchings each share a pair with the
outside pairing and therefore fail. This is the first shape
with $x=3,y=6$. The example occurs with an actual outside
linkage in a primitive cubic graph. Use another six-cycle
in order $1',2',4',5',3',6'$ and join each $i$ to $i'$.
The three indicated outside pairs use disjoint edges of
that other cycle and their links. After any two deletions
either each ring still connects its survivors with a link
remaining between rings, or one ring is intact and every
survivor on the other meets it. A cut splitting both rings
costs at least four edges. Splitting just one ring costs at
least two ring edges and one link per vertex on the side
away from the intact ring, so size three requires a singleton.
The cut separating the entire rings has size six. This
example has a square. It refutes the unrestricted routing
claim only, and places no bound on other cycles of the graph.

## More outlets, still allowing three visits

Suppose now that $F$ is connected and bridgeless with $d\ge6$
outlets. This implies that the outlet vertices are distinct.
Call it sufficient for a given application to permit every
even nonempty choice of **at most six** outlets with every
outside matching.

**Corollary.** Failure of this property forces a connected
proper set $D\subset U$ containing exactly two of the six used
outlet vertices and satisfying
$$
                   4\le b(D)\le\lfloor(d+2)/2\rfloor .
$$
The other four used outlets are outside $D$.
In particular $d=7$ requires a four-edge cut, $d=8,9$ require
at most five edges, and $d=10,11$ at most six. Thus
excluding **just these small cuts with the indicated outlet
distribution** is sufficient, even though the size and internal
treewidth of $F$ are unrestricted.

For a proof, two or four used outlets work by bridgelessness.
In the [central obstruction](CENTRAL.md), the counts of unused
outlets in $S_i,A,B$ contribute additively to the respective
boundary sizes $4,3,3$. They sum to $d-6$ over the whole
partition. For $h=1$, each part has two used outlets and
their boundary sizes sum to $d+4$, so one is at most
$\lfloor(d+4)/3\rfloor$. For $h=2$ the two pockets together
have boundary sum at most $d+2$. For $h=3$ the three pockets
together have boundary sum at most $d+6$. All three bounds
give the claimed estimate since $d\ge6$. The lower bound
uses primitivity.

For example, if $d=8$ and no pair of outlets can occur
in a set of boundary four with four other used outlets
outside, then failure requires **two** pockets of boundary
five. Each has two used outlets and one unused outlet.
Indeed $h=1$ would need at least fifteen total boundary
edges among three parts with sum twelve. The case $h=3$
would likewise require fifteen where the sum is at most
fourteen. For $h=2$ the pocket boundaries exhaust their
bound of ten, leaving $A,B$ with boundary three each,
hence singletons. The six used outlets then consist of
these two singletons and two of the three outlets in
each pocket. The singletons must be paired together outside.

Use these properties at the leaves of the [nested routing
theorem](DEPTH.md). They do not by themselves guarantee that
a higher-degree piece will be entered at most three times.
