# Cutting the bipartite core at its three terminals

Use [the one-edge hypotheses and names](README.md). Thus $H=B-e$ is
bipartite, the terminals $T=\{x,y,z\}$ lie in one part $A$, and each
pair has distance at least four. Other degrees need no upper bound.
The conclusions below are written proofs.

## A bound without bipartiteness or a partition

For this section alone take the minimum $B$ of the
[terminal formulation](../../../docs/TERMINAL_SELECTION.md) without
assuming any bipartizing edge. For any nonempty $C$ with some vertex
outside its closed neighborhood, let $k$ be the number of degree-two
vertices in $C$. At least $2-k$ outside vertices have **exactly one
or two neighbors** in $C$. Indeed adjoin all outside vertices with
at least two neighbors in $C$. Each with exactly two costs at most
one deficit and each with more costs none. The vertices originally
in $C$ cost at most $k$ plus one per outside vertex with exactly one
neighbor in $C$. The resulting proper subgraph must have deficit
at least two.

Consequently every two-vertex cut $a,b$ leaves **at most three
components**. Each component avoiding the exception sees each pole
once or twice. Four or more components would allow taking three
avoiding the exception together as $C$, giving at least three
neighbors at both poles. For three components, take any two avoiding
the exception as $C$. Each pole now has exactly two neighbors in
$C$, so each of these two components attaches just once at each
pole. The poles cannot be adjacent, since adjoining both to $C$
would give minimum degree three. At least one pole is cubic. Indeed
if the third component had two or more contacts at both poles,
taking it together with one of the first two as $C$ would violate
the bound even with $k=1$. Thus at least two of the components in the
three-component case are separated by two-edge cuts. If either is a
singleton then that vertex has degree two, impossible since both
avoid the exception. Hence the
[bipartite cut inequality](../../boundary006/rooted/README.md)
forces two vertex-disjoint odd cycles, one in each such component.

## A stronger separator bound in the bipartite case

Return now to $H=B-e$.

Let $C$ be a set of at least two vertices with some vertex outside
its closed neighborhood. Write $k=|C\cap T|$. Then **at least $4-k$
outside vertices have exactly one or two neighbors in $C$**.

Indeed adjoin every outside vertex having at least two neighbors
in $C$ to get $X$. The original vertices in $C$ contribute at most
$k$ plus one deficit per outside vertex with just one neighbor in
$C$. Each vertex adjoined with two neighbors costs at most one
deficit. The remaining vertices adjoined cost none. Now $D(H[X])\ge4$
by the [smaller bipartite graph bound](../../boundary006/rooted/README.md),
as $X$ is proper by hypothesis.

In particular **every two-vertex cut isolates a single terminal**.
If two components after the cut had at least two vertices each, both
would have to contain at least two terminals by the bound. A singleton
component must be a terminal. This also disposes of the degree-four
pole configuration left by packet 006. In that configuration a component
with one terminal has one contact at one pole and two at the other.
Adjoining just the second pole leaves deficit at most three.

Suppress all three terminals, replacing each length-two passage by
one marked edge. The resulting graph is simple. Each marked edge
stays inside the part opposite $A$, and the three form a matching by
terminal distance. The graph is **3-connected**. Indeed $H$ is
2-connected by packet 006, and deleting two nonterminals cannot
separate two remaining nonterminals by the bound just proved.
Suppressing surviving passages preserves these connections. The
suppressed graph has at least six vertices by the distinct terminal
neighbors.

It contains **no cycles of length three, four or seven**. A cycle of
length $n$ uses $m$ marked edges with $n-m$ even. It lifts to a simple
cycle of length $n+m$ containing $m$ terminals. For $n=3$ only $m=1$
is possible by the matching, giving length four. For $n=4$ either
$m=0$, giving length four, or $m=2$, giving a six-cycle with two
terminals at distance at least four, impossible. For $n=7$ either
$m=1$, giving length eight, or $m=3$, giving length ten with three
terminals requiring at least twelve edges around the cycle.

## Exact form of the core after removing the terminals

Deleting any two terminals leaves a **2-connected** graph. It is
connected by the two-vertex cut conclusion since no terminal has
two terminal neighbors. After removing one more vertex no singleton
component is possible. A remaining terminal has two nonterminal
neighbors, while a nonterminal has at least three neighbors and sees
at most one terminal. Each nonsingleton component would need to
contain at least one of the terminals by the separator bound, and
only one terminal remains.

Consequently $L=H-T$ is connected. Its minimum degree is at least
two. There are exactly three possibilities.

1. $L$ is 2-connected.
2. $L$ consists of two disjoint 2-connected graphs joined by one
   bridge.
3. $L$ consists of two 2-connected graphs meeting only at one
   degree-four vertex, of degree two within each graph.

In either split case **each terminal joins the two sides** and sees
no cut vertex of $L$.

To see this, suppose $u$ is a cut vertex of $L$. Every component
of $L-u$ has at least two vertices by the minimum degree. Its only
possible outside neighbors in $H$ are $u$ and the three terminals.
The separator bound requires all four to have one or two neighbors
in that component. Thus there are exactly two components, each terminal
has one neighbor in each, and $u$ has one or two in each. No terminal
sees $u$.

If $u$ is the only cut vertex it must have two neighbors on each
side, since a unique neighbor on a side would also be a cut vertex.
Each side with $u$ adjoined is 2-connected. Any further cut inside
that side would also disconnect $L$.

If $u,v$ are distinct cut vertices, let $X$ be the component of $L-u$
away from $v$, and $Y$ the component of $L-v$ away from $u$. These
sets are disjoint since $X$ is connected to $u$ without using $v$.
They account for all six terminal neighbors. Every remaining vertex
other than $u,v$ could therefore connect to the rest only via $u,v$,
since $X,Y$ have no other exits within $L$. Such vertices cannot exist
by the two-vertex cut conclusion for $H$. Hence $uv$ is a bridge.
This argument applies to any pair of cut vertices. There cannot be
three since three pairwise adjacent vertices cannot form three
bridges. Thus $X\cup\{u\}$ and $Y\cup\{v\}$ give the stated
2-connected graphs.

## A simultaneous restriction on both sides of a split

Write $U,V$ for the two 2-connected graphs in either split case,
using separate copies of their common vertex in case 3. For each
terminal $i$ let $u_i,v_i$ be its neighbors on the respective sides.
The fourth connection between the sides has endpoints $u_0,v_0$.
It is the bridge in case 2. In case 3 it identifies the two copies
of the common vertex. These endpoints are distinct from the three
terminal neighbors. Inside each side the four endpoints have degree
two and all other degrees are at least three. For the bridge case
this follows from the deficit bound. Each side has at most four
deficits from losing the three terminal edges and the bridge, so
losing the bridge must contribute one. For the shared vertex case
the assertion follows from the degree split.

**Both split cases require high-degree vertices on both sides.**
Indeed each side has four degree-two vertices, at least three in
the same part. If all its other degrees were three, equality of the
degree sums would force the counts of degree-two vertices in the
two parts to be equal modulo three. Neither a $3+1$ nor a $4+0$
split allows this. Thus case 2 needs at least two distinct vertices
of degree at least four in $H$, and case 3 needs at least three
including the shared vertex. In particular **in the subcubic case
the core is 2-connected**.

Fix **any** two terminals $i,j$. The following joint conditions hold.

* Each side has a simple path between its two indicated ports of
  length $P-2$ avoiding the third terminal port. The sets of powers
  $P$ available on the two sides are disjoint in case 2, even without
  the avoidance condition. In case 3 a common power requires all
  corresponding paths on both sides to use the shared vertex.
* There are simple paths joining the same port pairs on the respective
  sides with lengths $a,b$ satisfying $a+b=P-2$. In case 2 this
  gives a simple $P+2$ cycle through **exactly** $i,j$ among the
  terminals, avoiding the bridge. In case 3 such a simple cycle
  exists for at least one terminal pair.
* Each side also has a simple path of length $P$ between its two
  indicated ports. In the sum $a+b=P-2$, exactly one length is
  divisible by four.

For the first assertion use test 2 of packet 006 on either side.
The three terminal neighbors lie in one part and the fourth endpoint
has degree two. Adding edges from the two chosen ports to the third
forces a dyadic cycle using both new edges. If powers match across
the sides, the two paths and the two length-two terminal connections
have total length $2P$. In case 2 this is a forbidden simple cycle.
In case 3 the same is true unless both paths pass through the shared
vertex. This proves the stated restriction on common powers.

For the second assertion keep only the two indicated terminal
connections, replacing each by a single edge. Reverse the bipartition
on one side. In case 2 replace the bridge by a path of length two.
In case 3 join the two copies of the shared vertex by one edge.
Either way the fourth connection is one edge longer than before, and
all connections now respect the bipartition. The graph is smaller
than $H$, is simple, and has deficit at most three. The omitted
terminal connection leaves two deficits. Only the possible new
subdivision vertex costs another. A forced dyadic simple cycle crosses
between the sides exactly twice since each side is dyadic-free and
only three connections remain. Using the fourth connection would
already give a dyadic cycle in $H$, since shortening it by one and
restoring the other terminal passage cancel. Thus it uses the two
chosen terminal edges, giving $a+b=P-2$. In case 2 restoring both
passages now gives the stated simple cycle.

For the third assertion identify the two indicated ports within a
single side. They have at most one common neighbor by absence of
4-cycles. The identification saves two deficits and simplification
costs at most one, so a dyadic cycle is forced by the smaller
bipartite graph bound. It opens to a simple path at the identification.
Indeed if both edges at the merged vertex had representatives from
the same original port the cycle would already exist in $H$.
The parity claim follows because both lengths are even and their
sum is two modulo four.

In case 3 a cycle through both copies could repeat the shared vertex
on lifting. To guarantee simplicity for at least one pair, take the
same reversed bipartition and all three terminal links as single
edges. Omit the fourth connection and delete one copy of the shared
vertex. The other copy costs one deficit and at most two neighbors of
the deleted copy lose a degree, so the total is at most three. The
graph is smaller and bipartite. A forced dyadic cycle uses exactly
two terminal links. Restoring both terminal passages gives a simple
cycle of length $P+2$ in $H$, with no repeated shared vertex. This
argument does not guarantee avoidance of the shared vertex itself.
