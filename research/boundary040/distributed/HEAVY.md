# Removing the length bound by separating scales

For a longest even cycle the [treewidth restriction](WIDTH.md)
extends to arbitrarily large three-port components. The loss
in the bound is larger. Expansion bounded away from zero is
still excluded. No order assumption on the contacts, and no
degree bound, is needed.

**Theorem.** Use the [realization model](README.md) in a
dyadic-free graph $G$. Remove the upper bound on costs.
Suppose

* every unmarked vertex is a singleton region and every
  unmarked edge has length one,
* every marked vertex is represented by a 2-connected
  region, retaining the two close choices for each port
  pair, and there are $O(n)$ marked edges,
* the graph $U$ of unmarked vertices and unmarked edges
  between them has treewidth at most $\log n$,
* every simple **even** cycle of $G$ has length $O(n)$,
  where $n=|V(Q)|$.

Then, as $n$ grows,
$$
             \operatorname{tw}(Q)=O(n/\log\log\log n).         \tag{1}
$$
The constants may depend on the two constants in the hypotheses.
There is no requirement of opposite parity choices on a marked
edge or at the ports of a marked region.

In particular take a longest even cycle $P$ in the
[region $K$ or $H$](../../boundary039/pairs/REDUCTION.md),
and form $Q$ from $P$ and **all** its eligible three-port
components as in [the three-contact application](WIDTH.md#arbitrary-ordering-of-three-port-components).
The marked regions are 2-connected by the
[port argument](../../boundary039/pairs/RUN.md#route-choices-at-fixed-ends).
There are no marked edges in this model, and the even length
cap is $|P|\le n$. Hence (1) holds, regardless of the sizes
of the exterior components or the number of components using
one position. In fact $n=O(|P|)$ there, by the component
count for deletion of $V(P)$ in [the reduction](../../boundary039/pairs/REDUCTION.md#which-scale-survives)
or [the original return region](../../boundary037/metric/ORDER.md#counting-branches-by-minimality).
The same theorem applies to a matching of independent
switchable passages priced as marked edges, with no size or
parity constraint on their alternatives.

## Two elementary controls

Assign a marked region the weight of its circumference $c$.
Every simple path in it has length at most $c^2$, by the
[overlapping detours bound](../../boundary036/contacts/ORDER.md#relating-a-long-path-to-the-two-target-lengths)
for 2-connected graphs. This also bounds the diameter of a
spanning tree. Conversely every pair of distinct ports admits
a simple path of length at least $c/2$. Link them disjointly to
distinct vertices of a longest cycle, by 2-connectivity and
Menger's theorem, allowing zero-length links, and take the
longer arc. In a nonbipartite region the same argument with
an odd cycle gives both parities, without a length guarantee.
Give each marked edge the weight of the longer of one fixed
pair of close choices.

We also need a treewidth observation. Let $F$ be a finite
simple graph with edge labels modulo two. Suppose every simple
cycle of label sum zero has at most $D$ edges, where $D\ge1$.
Then
$$
                         \operatorname{tw}(F)\le 2D+2.        \tag{2}
$$
Run depth-first search. At each vertex $v$ take a bag with
$v$ and all its strict ancestors having an edge to its rooted
subtree, including possible edges directly to $v$. This covers
every edge since every edge joins comparable vertices. Each
ancestor's bags are connected, as membership below it persists
upward to itself. Connect the decomposition trees of different
components arbitrarily.

For each such ancestor $u$ choose an edge $uw$ with $w$ in
the subtree at $v$. Color $u$ by the sum of the label of $uw$
and the root-to-$u$ and root-to-$w$ tree labels. Two ancestors
of the same color give a simple cycle of label sum zero. Join
them by their ancestor segment and their chosen ends by the
tree path in the subtree, using both chosen edges. The two
tree paths are disjoint, and equal chosen ends are allowed.
The extreme ancestors of either color therefore span at most
$D$ tree edges. Each color has at most $D+1$ members. This
proves (2).

## Finding a gap in costs

For sufficiently large $n$, take
$$
 r=\left\lfloor\frac{\log\log\log n}{2\log 2}\right\rfloor,
 \qquad t_0=\log n,\qquad
 b_i=\left\lceil\exp(10^4(\log t_i)^2)\right\rceil,\qquad
 t_{i+1}=b_i^2\quad(0\le i<r).
$$
All $b_i=n^{o(1)}$ uniformly. Indeed
$\log\log t_{i+1}\le2\log\log t_i+O(1)$ and
$2^r\le\sqrt{\log\log n}$, so
$\log\log t_r=O(\sqrt{\log\log n}\,(1+\log\log\log n))
=o(\log\log n)$.

There are $O(n)$ weighted objects. Choose $i<r$ with only
$O(n/r)$ objects in $[t_i,t_{i+1})$. Delete those vertices
and one endpoint of each such edge, retaining marks on
surviving objects. Call objects of weight at least $t_{i+1}$
heavy. Temporarily omit all heavy vertices and heavy edges.
The remaining graph $Q_0$ has a realization with $L=t_i^2$.

For every induced subgraph of $Q_0$ of order $m\ge b_i$ we
have $L\le e^{.05\sqrt{\log m}}$ and
$\operatorname{tw}(U)\le\log n\le e^{.02\sqrt{\log m}}$
on restriction. By [the width theorem](WIDTH.md), its
treewidth is at most
$$
               m e^{-.02\sqrt{\log m}}\le m/(\log n)^2 .
$$
Use balanced bags as in that proof to split $Q_0$ into
components of order at most $b_i$. This costs $O(n/\log n)$
further vertex deletions. At each level of the recursion
a component of order $m>b_i$ costs at most $2m/(\log n)^2$
vertices, the orders sum to at most $n$, and the number
of levels is $O(\log n)$.

## Paying for every large-scale cycle

Restore the heavy vertices and edges except those incident
to deletions. Contract each surviving light component to a
single vertex, keeping each heavy vertex separate. Discard
loops and keep one representative per parallel class to obtain
a simple graph $F$. Every remaining edge is heavy or incident
to a heavy vertex. A simple cycle of $q$ edges in $F$ visits
at least $q/2$ heavy objects, counting edges and vertices
together.

For each contracted vertex, in the actual realization take
a tree through the ports needed for its remaining incidences.
Such a tree exists in the union of its regions and the light
connecting paths inside its component. Different contracted
vertices have disjoint trees. For heavy vertices take spanning
trees in their regions. Label each edge of $F$ by the parity
of its path length plus the depth parities of its two ports
in these trees. Use the longer fixed choice on every heavy
edge. Thus on a cycle with zero label sum the tree routes
would give an even total length.

For such a cycle, in every heavy vertex choose instead a
port-to-port path of length at least $t_{i+1}/2$. If this
makes the total odd, one of the changed routes reversed
parity. In that region use its tree route, losing the long
guarantee at just one vertex. Each heavy edge already costs
at least $t_{i+1}$. The realized cycle is simple. One visit
to each contracted component uses just one tree path there,
and all edges traversed between components or heavy regions
have private interiors outside these paths. Thus for a
constant $C$ bounding even lengths by $Cn$,
$$
                 (q/2-1)t_{i+1}/2\le Cn .
$$
By (2), $\operatorname{tw}(F)=O(1+n/t_{i+1})$.

Replace every contracted vertex in every bag by its whole
light component. This covers the discarded loops and parallel
edges too, and multiplies bag size by at most $b_i$. Restoring
all deleted vertices in every bag now bounds treewidth by
$$
 O\left(b_i+n/b_i+n/\log n+n/r\right)=O(n/r),
$$
which proves (1). Finally, a balanced bag of size $o(n)$
implies expansion $o(1)$. Some union of remaining components
has size between $n/4$ and $n/2$, by choosing a single one
in that range or accumulating smaller ones until reaching
$n/4$. Its external neighbors are in the bag.

No assertion here forces a minimal counterexample to supply
a high-treewidth arrangement of these passages. Sparse
separations on the host and returns without a switch are
still possible in the reduction.

A [stronger quantitative estimate](UPGRADE.md) applies when
$Q$ has at most $n\log n$ edges, including the three-contact
application.
