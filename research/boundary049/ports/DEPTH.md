# Arbitrarily many children with four through nine exits at the parent

Let $Q$ be finite, simple, cubic, 3-connected with every
three-edge cut isolating a vertex. Let $U$ be a connected
induced region having $b$ outgoing edges. Partition $U$
into at least two connected children covering every site.
Let $s$ be the number of singleton children. The child
quotient $H$ keeps edges between children, including
parallel edges, and drops all other edges.

For the primary result suppose

* $b+s\le9$,
* each child has at most **seven** outgoing edges in $Q$,
* every child can join any nonempty even selection of its
  outlets with any prescribed outside matching into one
  circuit by disjoint simple visits. The visits must
  collectively meet all designated descendants in the child.

At leaves the last condition is characterized by the
[two, four and six incidence tests](README.md), including
the [six-port exception](ASSEMBLY.md). A singleton child
automatically qualifies. The bounds on children and the
partition rule can be used repeatedly to arbitrary depth.

## The routing theorem

Prescribe any even subset of the $b$ outlets of $U$ and
a perfect matching $M$ of the selected outlets. There is
no pairing prescribed **inside**. A solution consists of
disjoint simple visits in $U$ whose pairs and $M$ form
one circuit. They must collectively meet every child and
all its designated descendants. For the empty prescription
ask for one actual simple cycle inside $U$ meeting them all.

Under the above assumptions, **if $H$ is bridgeless and
$b+s\le7$, there is always a solution**. This already handles
arbitrary branching, subject to full coverage by the children.
In particular it permits a prescribed pair at a root of
degree seven. Below is an exact test through $b+s=9$,
also when bridges occur.

Contract the maximal collapsible subgraphs of $H$ to obtain
the reduced graph $R$. A graph is collapsible if for every
even subset of its vertices it has a spanning connected
subgraph with precisely that subset as the set of odd-degree
vertices. The contraction ignores the matching. Afterwards
regard $M$ as additional labelled edges at the corresponding
vertices of $R$, retaining even loops. Write $p(v)$ for the
parity of the number of selected incidences there, counting
both ends of every loop.

Only the following cases are possible.

1. $R=K_1$. There is always a solution.
2. $R=K_2$ or $K_{2,1}$. For each tree edge keep it if
   the sum of $p(v)$ on one side of its cut is odd.
   There is a solution exactly when these retained edges
   **together with $M$** connect all of $R$.
3. $R=K_{2,r}$ with $2\le r\le4$. Failure occurs exactly
   when there is a choice of the size-two side $\{P,Q'\}$
   such that every vertex on the opposite side meets only
   loops of $M$ or no edge of $M$, and
   $$
                         p(P)\ne r\bmod2.
   $$
   The same mismatch then holds at $Q'$. When $r=2$
   check both choices of the size-two side.

In particular, under the input assumptions, if $b+s\le5$
the answer is always positive. At $b+s\le7$ only cases
1 and $K_2$ are possible.

## Why the test is exact

First look for a subset of ordinary edges of $H$ whose
union with **all** edges of $M$ forms a connected spanning
even multigraph on the children. Every actual solution
gives such a graph by contracting its visits. Conversely
take an Euler circuit of such a graph. Its degree at each
child is a positive even number bounded by seven, counting
both ends of any matching loop. Thus at most six incidences
are used at each child.

At one child cut the tour at all its visits. The remaining
trails induce an outside pairing on its used incidence
labels. Apply the child property to rejoin these in a single
circuit, using actual disjoint visits covering the designated
descendants. Other visits already realized are not broken,
although a segment can reverse. Continue until all children
are processed. The result uses each actual vertex at most
once before closing, since paths in each child are disjoint
and the children are disjoint. For nonempty $M$, open at
the matching edges to read the requested paths. For empty
$M$, all edges are actual edges of the simple graph, so the
single circuit is a simple cycle. Its length is exactly the
number of edges used between children plus the sum of the
actual path lengths inside the children. No length assertion
uses a contraction as a length-preserving operation.

The existence of the connected spanning even selection with
the prescribed extra edges is unchanged on passing to $R$.
One direction follows by contraction. For the converse, in
each contracted set count incidences of the selected ordinary
edges entering it and of all prescribed matching edges at
their original vertices. The total is even. Use collapsibility
to take a connected spanning subgraph in the set with just
the currently odd vertices odd. The union has even degrees
and is connected. This works also when all ordinary edges
of $H$ are contracted, since the original $H$ has at least
two vertices.

## Bounding the reduction

Use Catlin's decomposition into disjoint maximal collapsible
subgraphs and Theorem E(b,c) as stated in
[W.-G. Chen, Z.-H. Chen and M. Lu, *Properties of Catlin's
reduced graphs and supereulerian graphs*, pp. 4–5](https://arxiv.org/pdf/1601.01365).
These apply to finite loopless multigraphs. The small-deficiency
classification there is credited to Catlin, Han and Lai,
*Graphs without spanning eulerian trails*, Discrete Mathematics
160 (1996), 81–91. Here the deficiency is the minimum number
of edges to add for two edge-disjoint spanning trees.

If $R$ has $v\ge2$ vertices and $e$ edges, each vertex represents
a proper set of sites. Its boundary cost in $Q$ consists of
its degree in $R$ plus its outlets leaving $U$. This is
at least four unless the set or its complement in $Q$ is
a singleton. For the estimate below we must take care of the
second exception too.

If the complement is a singleton and the set has at least
two vertices, all the other sites of $Q$ are on that side.
Thus $U=V(Q)$, the opposite vertex of $R$ is that singleton,
and $R$ consists of two vertices with three parallel edges.
That is impossible for a reduced graph, since even just two
parallel edges form a collapsible graph. So the exceptions
cost at most $s$ in total. We obtain
$$
       2e+b\ge4v-s,\qquad
       F(R)=2v-e-2\le\lfloor(b+s)/2\rfloor-2\le2 .
$$
The cited classification gives $K_2$ or $K_{2,r}$.
The deficiencies of these graphs are one and two respectively.
For $r\ge2$ each of the $r$ degree-two vertices opposite
the size-two side needs at least two outlets or singleton
allowances in the degree count. Thus $2r\le b+s\le9$.
A bridge of a reduction lifts to a bridge before contraction.
This proves all the structural bounds used in the test.

## Checking the few possible shapes

The one-vertex case is immediate by parity. In a tree each
edge's membership is forced by summing parities on one side,
and these decisions give exactly the correct degree parities,
as seen by working from the leaves. Only connectivity needs
checking.

In $K_{2,r}$ write $P,Q'$ for the top two vertices and call
the other vertices low. If $M$ has no nonloop at any low
vertex, connectedness and parity require both ordinary edges
at every low vertex. The top degrees contributed are $r$
each, proving the stated obstruction. Conversely suppose
first that every low parity is even. Use all ordinary edges
if $p(P)=r\bmod2$. If it differs and some low vertex has a
nonloop edge of $M$, omit the two ordinary edges there alone.
The other $r-1$ low vertices still connect the top vertices,
and the omitted low vertex is joined by its prescribed edge.
Parity is correct at both top vertices because the total is even.

If both even and odd low vertices occur, use both ordinary
edges at each even low vertex and one at each odd low vertex.
There is already connectivity and the last odd low vertex
can correct the top parities by its choice of edge.

Finally suppose all low vertices are odd. Use one ordinary
edge at each, choosing their top ends to meet the top parity
condition. If an edge of $M$ joins the top two, this suffices.
If an edge of $M$ goes from a low vertex to a top vertex, send
that low vertex to the opposite top and correct the parity at
another low vertex. In the remaining case there is a prescribed
edge between two low vertices. Send these two to different
tops and use a third low vertex for parity if $r\ge3$. If
$r=2$, sending the two to different tops already works when
$p(P)=1$. If $p(P)=0$ the original tops meet only loops of
$M$ or no edges there. Interchanging the two sides gives exactly
the stated obstruction. This completes the proof.

## Consequence for actual power-of-two cycles

Start with a root admitting any successful prescription, and
iterate the test at its nonsingleton children, requiring success
for every nonempty even prescription there. A node is either
a leaf or partitioned into at least two children. There is no
limit on the number of children, or on the orders of cells.
For example use bridgeless child quotients and $b+s\le7$
throughout, with leaves passing the local test. The resulting
linkage through all leaves consists of at most four paths
at the root, or a cycle which can be opened to one path.

For any $\epsilon>0$ a sufficiently large root of order $m$
with at least $\epsilon m$ nodes in such a tree must contain
a simple dyadic cycle. Indeed there are at least $\epsilon m/2$
leaves because each internal node has at least two children.
Their disjointness gives at least that many vertices covered
by the path packing. The
[local path bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage)
gives $m\le C_{\epsilon/2}(1+b+4)$ in a dyadic-free root,
impossible for large $m$ since $b\le9$. The same conclusion
holds when seeking a dyadic cycle in any of the seven-region
expansions there, using the path bound **on the carrier**.
The route itself need not have dyadic length.

This uses an actual partition at each internal node. An
arbitrary collection of many nested cuts can leave uncovered
singleton sites, which count in $s$. There is no unrestricted
bound on that loss in this argument.
