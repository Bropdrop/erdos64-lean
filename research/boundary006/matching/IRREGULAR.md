# One unbounded-degree vertex still permits every matching witness

This strengthens the [cubic construction](README.md) against a possible
local selection rule. It is a written argument. For any fixed cutoff
$K$ and integer $q\ge2$ there is a simple connected graph with the
following properties simultaneously.

* One vertex has degree $3q$ and every other vertex has degree three.
* No proper nonempty subgraph has minimum degree at least three.
* There is no dyadic cycle of length at most $K$.
* Matching cuts exist. For every nonempty matching outside triangles
  there is a positive-gap witness with no selected chord. This includes
  all even witnesses required by taking unions of disjoint matching cuts.
* The graph has a genuine dyadic cycle at a larger scale.

In particular, even imposing subgraph minimality and a single exceptional
high vertex does not make a bounded list of forbidden lengths sufficient.

## Choosing distant corners

Use the iterated edge-bit construction from the cubic proof, starting
with $K_{3,3}$. Let $H$ be a base so far along the sequence that its
girth $m$ is a power of two with $2m>K$. Every edge lies on a shortest
cycle. We may also require $N=|H|$ to exceed $18q\cdot 2^m$.

Indeed a connected cubic graph of order $a$ has $a/2+1$ non-tree
edges relative to a fixed spanning tree. At one root, walks out along
the tree, across one such edge and back along the tree change linearly
independent bit vectors, as seen on the non-tree coordinates. Each lift
component thus has order at least $a2^{a/2+1}$, whereas the girth just
doubles. In particular the ratio of order to girth grows without bound,
and the next order divided by two raised to its girth tends to infinity.

Choose one endpoint of each non-tree edge of $H$. At least $N/6$
distinct candidate vertices occur. A ball of radius $m$ has at most
$1+3(2^m-1)$ vertices. Greedily choose $q$ of the candidates pairwise
at distance greater than $m$, retaining their associated non-tree
incidences.

Expand every base vertex into a triangle with its three corners assigned
to the three external edges. **Identify the $q$ chosen corners** to
one vertex $z$. Before identification the distance between any two
chosen corners is at least $2(m+1)-1$, since any shortest route has
at least $m+1$ external edges with a distinct internal step between
consecutive external edges. Thus no loops or duplicate edges result.
Any new simple cycle opens to a path between two chosen corners of
length at least $2m+1$. Every old nontriangle cycle has length at least
$2m$, attained by using direct connectors on a base $m$-cycle. Such a
cycle visits at most one chosen triangle and stays simple. Consequently
$2m$ is exactly the first dyadic length.

Deleting $z$ leaves a connected graph. Each triangle retains a connected
piece, and the spanning tree still connects them all. Every retained
vertex in a subgraph of minimum degree three, other than $z$, must
retain all its neighbors and edges. Connectivity off $z$ therefore
forces the whole graph. The three external edges of any unchosen
triangle form a matching cut, since at most one could reach $z$.

## One witness for each whole matching

Only external edges can be marked, and their preimages are distinct.
Given any nonempty admissible matching, choose a shortest base cycle
through a marked edge. Let $t\in[1,m]$ count all its marked edges.
Use a two-edge detour on exactly $t$ of the visited triangles, and
a direct connector at every other one. The result is simple, uses
exactly $t$ marked edges and has length $2m+t<4m$. Its gap is $t$.
The base cycle has no chord. A new matched chord at $z$ would need a
different chosen triangle adjacent to a base vertex on this cycle,
placing the two chosen triangles at distance at most $m/2+1\le m$.
Thus the witness also projects simply. In particular $t$ is even for
a matching cut. The argument places no upper bound on the number of
other marked edges elsewhere in the graph.

These examples have actual longer dyadic cycles. They do not satisfy
the global no-dyadic-cycle hypothesis.
