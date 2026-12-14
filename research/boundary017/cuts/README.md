# Two deficits through 24 and one through 25

Write $D(G)=\sum_v(3-\deg_G v)_+$. The graphs are nonempty,
finite and simple, with no upper degree restriction.

**Computer-assisted theorem.** There is a simple cycle of length
4, 8 or 16 whenever either
$$
          D(G)\le2,\quad |G|\le24
       \qquad\text{or}\qquad
          D(G)\le1,\quad |G|\le25 .
$$
In particular a graph of minimum degree three through order 24
has such a cycle avoiding any one specified edge, by deleting
that edge.

## Search coverage and replay

The search for $D\le2$ uses the
[completion argument of packet 016](../../boundary016/finite/README.md)
with cap 24. We describe the scope of that argument at this cap.

* A minimum failure, minimizing order then size, is connected, has
  exactly two nonadjacent degree-two terminals, and has only cubic
  neighbors of terminals. The terminals can share at most one
  neighbor by square exclusion. Thus the same two seeds cover the
  possibilities, including unknown extra incidences at other vertices.
* Two vertices of degree at least four cannot be adjacent, by edge
  minimality. Such a vertex of degree $d$ has $d$ cubic neighbors.
  Their other $2d$ incidences lead to distinct vertices other than
  the center by square exclusion. Thus $2d\le23$, still giving
  $d\le11$. A cubic vertex cannot have three neighbors among the
  terminals and high vertices, since deleting it together with its
  adjacent terminals leaves a smaller nonempty graph of deficit
  at most two.
* The partial graph is a subgraph of a putative completion. The
  first vertex still needing incidences is brought up to degree
  three by an unordered batch of eligible existing targets and
  fresh targets. Unlocked full vertices can still receive later
  edges. The only skipped equivalent existing targets are twins
  under a transposition fixing the partial graph and its source,
  as in the linked proof. No bound on the number of high vertices
  is used. Adding an old edge is forbidden if the current graph
  has a simple path between its ends of length 3, 7 or 15.
  These still account for every possible dyadic cycle since
  $24<32$. All other high-degree and lock tests are unchanged.
* Each batch fills another vertex. The 32-bit masks allow 24
  vertices, and the depth array has 50 entries. A completed graph
  would trigger the candidate exit whether or not more edges were
  intended. It would already satisfy the deficit bound.

From the repository root run

    python3 research/boundary017/cuts/check.py

This wrapper uses the original [driver](../../boundary016/finite/check.py)
and [C++17 program](../../boundary016/finite/search.cpp), changing
only the cap and the path to the [frontier profiles](frontier24.txt).
It regenerates the depth-six prefixes and reruns all subtrees,
comparing every result line including the node counts by step.
The separate generation also tests branches exhausted before
depth six. Optional local checkpoints can be used for resumption
with the original driver's flags. The default replay uses no cache.

| Shared neighbor | Subtrees | Reported nodes | Dead ends |
|---|---:|---:|---:|
| No | 754 | 77,487,460 | 37,966,526 |
| Yes | 98 | 2,517,193 | 1,288,697 |
| Total | 852 | 80,004,653 | 39,255,223 |

The totals include replay of the prefixes in each subtree.
All 852 subtrees returned successfully. The profiles are
reproducibility checks. The theorem relies on the complete traversal
and the written coverage argument. It has no Lean verification.
The independent reference checker from packet 016 still covers
only orders through 14.

## The additional order

At order 25, a graph with deficit exactly one has a single
degree-two vertex. Delete it. Only its two neighbors lose an
edge, giving deficit at most two on 24 vertices. This yields a
cycle in the original graph.

If the initial deficit is zero, delete edges while preserving
minimum degree at least three until no more such deletions
are possible. A cubic graph has even order, so a high vertex
remains. All its neighbors are now cubic. Deleting one edge
incident to it gives deficit exactly one, reducing to the
previous case.

## Consequences for ordinary counterexamples

Suppose $G$ has minimum degree at least three and is dyadic-free.

* Every nonempty shore of a cut of size at most two has order
  at least 25, since its deficit is at most two. For cuts of
  size at most one replace 25 by 26. Thus through order 49
  the graph is 3-edge-connected.
* If deleting a vertex $v$ disconnects a connected $G$, take a
  remaining component $U$. Keep $v$ with $U$ if it has at least
  two neighbors there, and omit it otherwise. The result has
  deficit at most one, so $|U|\ge25$ in either case. Such a cut
  requires order at least 51.
* Now suppose $G$ is 2-connected and deleting $x,y$ disconnects
  it. For each remaining component $U$, retain with $U$ just those
  poles among $x,y$ having at least two neighbors in $U$. Let $h_U$
  be the number retained. Omitting a pole costs at most one unit
  of deficit in $U$. Keeping one costs at most one unit at that
  pole. The resulting induced graph has deficit at most two,
  giving $|U|\ge25-h_U\ge23$. Consequently through order 47
  the graph is 3-vertex-connected.

At order 48 a separating pair requires exactly two components of
23 vertices, each retaining both poles. In each resulting graph
of order 25 the deficit must be exactly two. Thus the poles are
nonadjacent, and each has exactly two neighbors in each component,
hence degree four in $G$. The two neighbors of either pole in
each component are cubic. Otherwise deleting that pole in the
25-vertex graph leaves deficit at most two on 24 vertices. Each
component has an internal vertex of degree at least four in
$G$, since two terminals of degree two and 23 cubic vertices
would have odd degree sum. These are necessary conditions only.

## Restrictions at unrestricted order

The following additional arguments use the hypothetical
[one-deficit minimum](../../../docs/TERMINAL_SELECTION.md)
$B$ of least order, which has no cut vertex. They do not assume
that an arbitrary counterexample is such a minimum.

**Two-pole rule.** Deleting any separating pair $x,y$ leaves
either two or three components. Each component must touch both
poles by the absence of a cut vertex. With four or more
components, deleting just one component would leave both poles
of degree at least three and total deficit at most one, impossible.
With three components, the poles must be nonadjacent by the same
argument. If all vertices have degree at least three, deleting any
one component forces both poles to have degree two in the
remaining graph. Consequently each pole is cubic with one
incidence to each component. If a component contains the possible
degree-two exception, deleting that component forces one incidence
from each pole to each of the other two components.

For **any** such separation and any component $U$ not containing
the possible exception, form $H$ by keeping the poles with at
least two neighbors in $U$, as above. Minimality forces
$D(H)=2$, so every pole has just one or two neighbors in $U$.
Indeed a pole with more would cost nothing, and each other pole
costs at most one. If both are kept they cannot be adjacent.
The graph $H$ has two distinct degree-two terminals and every
other degree at least three. To see this, the only alternative
with deficit two is a leaf. Deleting that leaf would yield a
smaller nonempty graph of deficit at most one.

**Local cycles through a terminal.** More generally, let $H$ be
any proper subgraph of smaller order in $B$ with two degree-two
terminals and all other degrees at least three. Take either
terminal $a$, with neighbors $v,w$. There is an odd simple cycle
through $a$ of length $P+1$ for a power of two $P\ge2$.
If $v,w$ are adjacent use the triangle. Otherwise suppress $a$,
replacing it by edge $vw$. The resulting smaller graph has
deficit one, so it has a simple dyadic cycle. That cycle must use
the new edge since $H$ was dyadic-free. Restoring $v,a,w$ gives
the assertion.

If $v,w$ are nonadjacent there is also a simple cycle through
$a$ of length $P'+2$ with $P'$ a power of two at least four.
Delete $a$ and identify $v,w$. There is no other common neighbor
by square exclusion, so the merged vertex has degree at least
three even if one of $v,w$ was the other terminal. The remaining
deficit is at most one. The forced dyadic cycle must pass through
the merged vertex using an edge from each of its two originals.
Otherwise it already existed in $H$. Opening it and restoring
$v,a,w$ gives the claimed simple cycle.

At the order-48 separating pair described above these two local
conclusions hold in **each** retained graph, even without
minimality of $G$ and even when $v,w$ are adjacent. Suppression
or the triangle proves the odd assertion using the finite theorem.
For the other assertion, identify the two cubic neighbors after
deleting the pole, discarding their possible mutual edge. The
merged degree is at least two, so the resulting graph has deficit
at most two on 23 vertices. Apply the finite theorem and lift
as above. In particular every pole lies on a simple cycle of
length 6, 10 or 18 on each side, as well as one of length
3, 5, 9 or 17.

No result here excludes all separating pairs at arbitrary order
or proves the unrestricted conjecture.
