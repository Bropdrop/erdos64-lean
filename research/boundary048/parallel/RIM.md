# A new rim preserves primitivity and controls genus

Call a finite simple cubic graph primitive if it is 3-connected
and every three-edge cut isolates a single vertex. Let $Q$ be
primitive and $U$ any subset of its vertices. Write $b(U)$ for
the number of edges with just one end in $U$, and $g(U)$ for the
Euler genus of $Q[U]$. There is no assumption on the embedding
of the rest of $Q$.

**Theorem.** There are absolute $C,W<\infty$ and $\eta>0$ such
that if
$$
                   |U|>C(1+b(U)+g(U)),
$$
then $Q[U]$ has at least $\eta|U|$ vertex-disjoint simple cycles
of dyadic lengths at most $W$. The same conclusion holds in any
expansion of $Q[U]$ by the
[seven regions or their generalization](../../boundary047/surface/SEVEN.md),
counting size, boundary and genus in the **unexpanded** graph.
Here dyadic lengths are powers of two at least four. There is no
path-packing hypothesis.

The proof uses [the whole-core surface theorem](../../boundary047/surface/README.md).
The new step is a primitive completion inside a controlled surface.
In particular it gives a local genus inequality with a uniform
length cutoff and linear packing even when the initial assignment
is only on $U$.

## The completion

First suppose $Q[U]$ is connected and $|U|\ge4$. We construct
a primitive graph $Q'$ containing it as an induced subgraph,
with at most $b=b(U)$ additional vertices and Euler genus at
most $g(U)+2b$. For $U=V(Q)$ take $Q$ itself. If just one vertex
is omitted restore it and its three edges. One can place a new
vertex in a free disk and add an edge at the cost of at most
one handle by using small disks in sectors at the two ends.
Thus the genus bound holds in this case too.

Otherwise the complement has at least two vertices, so $b\ge4$.
Regard outgoing edge incidences in $U$ as $b$ distinct stubs.
Attach a new simple cycle of order $b$, joining each new vertex
to exactly one stub and using each stub once. The graph is
simple and cubic even if some stubs are at the same old vertex.
Embed the cycle in a free disk and add its $b$ links using at
most one handle each, giving the claimed Euler genus bound.

It suffices to choose the cyclic order of stubs so that **no
bridge of $Q[U]$ separates two cyclic intervals of stubs**.
Indeed consider a nonempty proper vertex set giving a cut of
size at most three in the new graph.

* If the new cycle lies on one side, the other side is entirely
  old. Its cut size is unchanged from $Q$, and at least two
  vertices of $Q$ lie outside it. Thus this side is a singleton.
* If the cycle is split, at least two rim edges cross. When the
  old vertices all lie on one side, every rim vertex on the
  other side contributes another crossing link. Only a singleton
  is possible. Otherwise at least one old edge crosses by
  connectivity. Exactly two rim edges, one old edge and no links
  must cross. The old edge is therefore a bridge, and its two
  sides have precisely the stubs of the two rim intervals.

These properties also imply 3-connectivity. Removing one
vertex cannot disconnect the graph since each remaining component
would need at least three edges back. After deleting two vertices
the corresponding budget is at most six. If disconnected there
would be exactly two components with three edges back each,
and hence each a singleton, impossible in a simple cubic graph
with only two deleted vertices.

## An order avoiding all bridge intervals simultaneously

Choose a rooted spanning tree in $Q[U]$. Number the stubs
$0,\ldots,b-1$ in a depth-first traversal, listing the stubs at
each vertex on first arrival. A bridge belongs to the tree,
and one side of it is a rooted subtree. Its stubs are consecutive
in this first order, so both sides are cyclic intervals.
Each side has at least two stubs, since together with the bridge
they form its whole cut in $Q$. If a side is nonsingleton it
has at least three stubs, by primitivity. Thus for $b=4$
there is no bridge, as $|U|\ge4$.

For $b\ge5$ we give a new cyclic order in which no old cyclic
interval of size from two through $\lfloor b/2\rfloor$ is a
cyclic interval. This suffices by taking the smaller stub side.

* For odd $b$, take successive steps of two modulo $b$. A run
  of at most $\lfloor b/2\rfloor$ terms contains no two old
  consecutive terms. Indeed the differences between distinct
  terms in run order, reduced modulo $b$, range from two to
  at most $b-3$.
* For $b=2k$ put the even terms together, beginning with 0
  and ending with 2. Follow with the odd terms beginning
  with $s+2$ and ending with $s$, where $s=k$ for odd $k$
  and $s=k-1$ for even $k$. For even $k\ge4$ also put
  $2k-4$ immediately after 0 and $2k-2$ immediately before 2.
  Fill any unused positions of each parity arbitrarily.

In the even case a run of at most $k$ terms confined to one
parity cannot be a nontrivial old interval. A run crossing
a parity change crosses just one. Its two terms at that change
have old cyclic distance $s$. For odd $k$ no old interval
of at most $k$ vertices can contain them. For even $k$ the
only possibilities are exactly the old intervals $[2,k+1]$
at the first change or $[0,k-1]$ at the wrap. Each contains
at least two even terms. At the first change this forces
$2k-2$ into the run, outside $[2,k+1]$ since $k\ge4$.
At the wrap it forces $2k-4$ into the run, outside $[0,k-1]$.
This proves the ordering assertion and completes the construction.

## Counting the surviving cycles

Let $N_0,W,\eta_0,\delta_0$ be the constants from the
[seven-region surface theorem](../../boundary047/surface/SEVEN.md).
For any connected component on sites $S$ of $Q[U]$ put $m=|S|$.
Suppose $m\ge N_* = \max(4,N_0)$ and
$$
              b(S)+g(S)\le\alpha m,\qquad
              \alpha=\min(\delta_0/2,\eta_0/2).
$$
Use the completion just constructed on $S$, keeping the assigned
regions and giving the new vertices singleton regions. Its order
is at least $m$ and its Euler genus at most $2\alpha m$.
The whole-core theorem gives at least $\eta_0m$ disjoint
bounded dyadic cycles. Discard those visiting any new vertex,
at most $b(S)$. All the other cycles use only edges of the
expansion on $S$ and number at least $\eta_0m/2$.

The edge boundaries of the components sum to $b(U)$. Their
Euler genera sum to at most $g(U)$ by taking disjoint regular
neighborhoods in a minimum-genus embedding and capping boundary
circles, as in the [genus argument](../local/CORES.md#local-genus-and-disjoint-obstructions).
There are at most $1+b(U)$ components since every proper
component has a positive boundary in $Q$. Thus the components
excluded by order or by boundary and genus have total size
at most
$$
              N_*(1+b(U))+(b(U)+g(U))/\alpha .
$$
Taking $C=2(N_*+1/\alpha)$ and $\eta=\eta_0/4$ proves the
theorem. The contributions from different components are
vertex-disjoint. All new vertices and edges were used only
for the intermediate application to a complete primitive core.
