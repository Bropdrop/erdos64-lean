# Arbitrarily large complete bipartite minors are necessary

Fix an integer $t\ge3$. Let $Q$ be any finite simple
3-connected cubic graph in which every three-edge cut
isolates a vertex. For $U\subseteq V(Q)$ write $b(U)$
for its number of outgoing edges.

**Local theorem.** There are constants $C,W$ depending
only on $t$ such that if $Q[U]$ excludes $K_{3,t}$ as a
minor, then
$$
         |U|>C(1+b(U))
          \quad\Longrightarrow\quad
         Q[U]\text{ contains a simple dyadic cycle
               of length at most }W .
$$
Here dyadic means a power of two at least four. This
includes the full graph and the graph minus one vertex
at sufficiently large order. It requires neither a
treewidth bound nor a bound on the genus.

The same result holds with the cycle sought in **any
expansion** of $Q[U]$ by the
[seven regions](../../boundary046/obstruction/README.md#seven-exact-regions),
or by the more general replacements of
[packet 047](../../boundary047/surface/SEVEN.md). The minor
hypothesis is on the unexpanded graph. Even at the larger
generality, $|U|>2C(1+b(U))$ gives at least
$|U|/(2W(1+3C))$ vertex-disjoint such cycles in the expansion.
Indeed remove all sites touched by each cycle and iterate.
Each step loses at most $W$ sites and adds at most $3W$
to the boundary. The original statement is the all-singleton
case.

The constants are non-effective. We combine the
[planar patch theorem](../../boundary047/primitive/PATCHES.md)
with a [four-ray lemma](RAYS.md) using Seymour's two-path
theorem. The rest of the argument here details the
passage between finite regions and an infinite graph. No
cycle length is inferred from a minor.

## The sequence and its local limit

Otherwise take a sequence with
$m=|U|\to\infty$, $b(U)=o(m)$, the expansions avoiding
dyadic lengths up to cutoffs tending to infinity and
the carriers $F=Q[U]$ excluding $K_{3,t}$.
The following arguments also apply to any sequence of
induced subregions with orders tending to infinity and
outgoing edge counts negligible compared with those
orders.

* The carriers have uniformly bounded degrees and are
  uniformly hyperfinite for vertex deletion. The latter
  follows by the [excluded-minor separator theorem and
  recursion](../../boundary044/planar/MINORS.md), since
  $K_{3+t}$ is excluded. Deleting all vertices in the
  corresponding sites gives the same property for the
  expansions, which have order between $m$ and $15m$ and
  bounded degrees.
* The expansions also exclude a fixed complete bipartite
  minor, for example $K_{3,15(t+18)}$. Apply the
  [region contraction argument](../../boundary047/surface/SEVEN.md#passing-a-minor-through-three-edges)
  without any exceptional regions or shortcuts. Throughout
  at least $t+18$ large-side branch sets survive, enough
  to keep each small-side branch set from being internal
  to a region. The remaining model in the carrier would
  contradict the hypothesis. Consequently simple minors
  of the expansions satisfy a fixed linear edge bound by
  the [minor edge count](../../boundary044/planar/MINORS.md).
* The full expansion of $Q$ using singletons outside $U$
  is 3-connected by [the gluing proof](../../boundary047/surface/SEVEN.md#the-completion-of-each-chain).
  Adding the square of a cycle on the exposed ends,
  using a clique for at most four distinct ends, therefore
  makes the expansion of $F$ 3-connected for large $m$.
  Indeed paths after up to two deletions can be shortened
  past exterior excursions since the remaining exposed
  ends are connected. This costs $O(b(U))$ edges.

It follows that every $o(m)$ vertex-disjoint paths in
the carrier cover $o(m)$ vertices. This is exactly the
[increasing-cutoff argument](../../boundary047/primitive/PATCHES.md#what-a-sequence-violating-the-local-theorem-would-give)
of packet 047 on the expansions. For clarity, the
[sequential path proof](../../boundary044/speed/PATHS.md)
uses hyperfiniteness, degree control and the cheap completion
for its local limit. All fixed dyadic lengths are excluded
in that limit. In the finite dispersed-contact step use
the edge bound on simple minors of the expansion, choosing
the common power $P$ before taking the cutoff above $2P$.
Parallel contacts give length $2P$ directly, and otherwise
the contraction gives a minor exceeding the edge bound.
No minor bound on the completion is required. Disjoint
paths in the carrier lift to disjoint paths in the
expansion using at least the same number of vertices by
connectivity of every visited site.

The same [limit and one-end argument](../../boundary043/README.md#transfer-from-a-typical-vertex)
gives a subsequential local limit of the expansions which
is almost surely infinite and one-ended. This uses only
exclusion of each fixed dyadic length in the limit. Mark
the internal edges of each site and a single representative
vertex there. Such finite decorations are allowed by
[the local limit proof](../../boundary042/ordered/LIMIT.md).
Conditioning the uniform root to be a representative gives
a uniform site, an event with probability at least $1/15$
before conditioning. Contract the connected sites of the
limit. This gives the corresponding local limit $H$ of
the carriers, since the sites have bounded order and each
fixed ball is determined by an expanded ball of bounded
radius. It is still one-ended. Removing finitely many sites
amounts to removing a finite set in the expansion, and the
remaining components correspond with infinite components
preserved in both directions.

Almost surely $H$ is connected, simple, cubic and excludes
$K_{3,t}$. Indeed all fixed-radius neighborhoods of the
$o(m)$ deficient vertices occupy a vanishing fraction of
the finite carriers, and a minor model would have a finite
witness already present in a ball. Moreover every connected
finite set of at least two vertices has at least four
external neighbors in $H$. Otherwise in the large finite
graphs the same set with full cubic degrees would give a
forbidden cut. Absorb any external neighbor with two or
more edges to the set. Each of at most three neighbors
now costs at most one crossing edge, and the other shore
still has at least two vertices by growing order.

## Planarizing a large region

Almost surely $H$ contains finite induced regions $W_j$
of growing order with boundary ratio tending to zero.
For each $\epsilon>0$, delete at most $\epsilon^2m$
vertices in the carriers leaving components of bounded
order. At most $3\epsilon m$ vertices are in components
with boundary larger than $\epsilon$ times their order.
Thus the event of belonging to a connected set with that
fixed order bound and boundary ratio at most $\epsilon$
has limiting probability at least $1-\epsilon^2-3\epsilon$.
This is a ball event. Take $\epsilon=2^{-j}$ and sum
failure probabilities. Nonempty finite sets in the
connected infinite limit have positive boundary, so their
orders must grow.

Choose one such realization of $H$ in which every rooted
ball occurs in arbitrarily late finite carriers. This holds
almost surely by convergence and countability. Remove the
fixed finite exceptional set of [the four-ray lemma](RAYS.md)
from the $W_j$. The resulting sets still have growing
order and negligible boundary. Apply the lemma separately
to each. The four rays meet $W_j$ in at most
$4+b_H(W_j)$ disjoint finite paths, counting singletons.
Delete these path vertices to obtain a planar induced
subgraph.

Transfer each $W_j$ and these paths to a sufficiently late
finite carrier, taking a large enough rooted ball to
include all neighbors as well. Choose indices tending to
infinity. Every transferred site has full cubic degree
in the carrier, so the boundary in $Q$ agrees exactly
with that in $H$. The path assertion above on these
subregions shows that the deleted paths cost only
$o(|W_j|)$ vertices. Hence the transferred planar part
still has growing order with negligible boundary. The
[planar theorem with substitutions](../../boundary047/primitive/PATCHES.md#allowing-substitutions-in-the-planar-assertion)
forces a bounded dyadic cycle in its actual expansion,
contrary to the growing cutoffs. This proves the theorem.

## What the local result forces together

In the [disjoint regions and branching conclusion](../../boundary047/primitive/PATCHES.md#why-both-obstructions-occur-together)
for sufficiently large all-singleton $Q$ or $Q-v$ avoiding
every dyadic cycle, **every retained region can additionally
be required to contain $K_{3,t}$ as a minor**. Indeed raise
the order and inverse-boundary parameters there beyond
$2C$. The strict local inequality then holds on every
region, and the absence of dyadic cycles forces the minor.
The same applies to every node of those trees at any fixed
depth and branching number, for each fixed $t$.

There is a restriction even without any prior minor bound
on $Q$. Take a sequence of regions $U$ with orders tending
to infinity and negligible boundary, with any seven-region
assignments for which the expansions have **no** dyadic
cycles. This includes growing all-singleton examples $Q$
or $Q-v$. Consider any subsequential uniform-root limit
of the carriers. It almost surely has the one-end,
finite-side and small-boundary properties above. Indeed
[the local splitting and passage theorem](../local/CORES.md#a-uniform-bound-on-passage-coverage)
gives hyperfiniteness, and the limit proof for the expansions
and conditioning on representatives are unchanged.

For each available finite number $r\ge4$ of disjoint rays,
every maximum-edge graph of recurring connections on $r$
rays must contain a triangle. Otherwise the
[last part of the ray lemma](RAYS.md#a-version-without-excluding-any-minor)
gives a planar remainder of each $W_j$ away from its fixed
exceptional set after removing at most $r+b_H(W_j)$
disjoint paths. Transfer the regions and paths as before.
By inequality (1) of the local passage theorem, applied
**within the transferred regions** with their inherited
assignments, those paths cost a vanishing fraction of the
order. The same planar contradiction follows.

This statement does not prohibit a triangle of recurring
connections. Such a triangle and many large minors are
still compatible with the local exclusions proved here.
