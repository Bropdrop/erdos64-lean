# Arbitrary order and unbounded route lengths

Let $P$ be a longest simple cycle of its parity or a longest
simple path of its parity between prescribed terminals in a
finite simple graph $G$. Write $D$ for its length. Take $m$
pairs of positions with all $2m$ ends distinct. For each pair
allow a family of simple routes between its ends with interiors
outside $P$, disjoint **between different families**. Within
one family the paths can overlap. Require two available lengths
differing by one or two and lengths of both parities.
There is no upper bound on route lengths or on the order of
$G$. For example, the
[three-edge components](../../boundary039/pairs/RUN.md#route-choices-at-fixed-ends)
provide this hypothesis at any two of their contacts in the
cycle setting of that reduction.

Make the simple graph $Q$ on $2m$ vertices with a cycle or
path in the order of the endpoints on $P$, together with the
matching joining the two ends of each pair. If a matched
pair is consecutive, keep just its matching edge. No order
hypothesis is imposed on the pairs. Use vertex expansion,
counting external neighbors of every nonempty set of size
at most half the order relative to its size.

**Theorem.** For sufficiently large $m$, if
$$
 \text{expansion of } Q\ \ge \exp(-.0001\sqrt{\log m}),
       \qquad D\le m\exp(.05\sqrt{\log m}),                   \tag{1}
$$
then $G$ has a simple cycle of length a power of two at least
four. The logarithm is natural. In particular, in a dyadic-free
family with a positive density of such pairs on $P$ the
expansion of their arrangements must tend to zero.

One may instead impose the same expansion lower bound times
five after contracting each matched pair to a single label.
Indeed let that graph have expansion at least $\epsilon\le1$,
ignoring loops and repetitions. A set of at most $m$ vertices
in $Q$ contains $r\le m/2$ whole pairs and one vertex in
each of $u$ others. It has at least $u$ external neighbors
from the matching, and at least $\epsilon r-u$ from labels
not meeting the set. Thus it has at least
$\epsilon(2r+u)/5$ external neighbors. Conversely the two
ends of every label in a set give the same expansion test in
$Q$, with at most two neighbors per external label.

## Why long detours cannot obstruct the placement

We first prove a restriction without any dyadic exclusion
or bound on $D$. Put $n=2m$, $\ell=1+\log n$. Take $R$
as in the [many-edge lemma](HEAVY.md) for $Q$, in particular
$n\ge R^{60}\ell^8$ and expansion at least $1/R$. Then
all but fewer than $n/R$ of the families have **every**
route of length at most
$$
                         4(D/n) R^{36}\ell^2 .                \tag{2}
$$
In particular at fixed positive expansion, for any fixed
$\eta>0$ all but $\eta m$ families have every route of length
$O_{\eta,\xi}((D/m)\log^2 m)$, where $\xi$ is the expansion
lower bound.

Otherwise mark at least $n/R$ matching edges admitting a
longer route. The graph $Q$ has a spanning path and maximum
degree three. By the many-edge lemma it has a simple cycle
containing at least $p=n/(R^{36}\ell^2)$ of the marked edges.

On a cycle host lift that whole cycle to the original graph.
A nonmatching edge uses the corresponding segment of $P$
with no internal contact, and each matching edge uses its
own route. Even when its two endpoints were consecutive
in the order, we always use the matching realization.
The resulting cycle is simple since the endpoints occur
just once, the segments have disjoint interiors and the
families have disjoint interiors off $P$.

On a path host take the first and last positions on $P$
among vertices of the cycle in $Q$. Use the arc of that
cycle between these positions with at least half the marked
edges, realizing it by the same rules. All its segments on
$P$ lie between the two positions, so adding the original
prefix and suffix gives a simple path with the prescribed
ends.

In either case use a long route on every marked edge in
the traversal, correcting parity to that of $P$ on at
most one of them. The remaining long routes alone exceed
$D$, since $p/2-1>p/4$. This contradicts maximality of $P$
and proves (2).

## Bounded costs after deletion

Under (1) put
$$
  R=\exp(.001\sqrt{\log m}),\qquad
  \lambda=R^{-1/10},\qquad L=\left\lceil4(D/n)R^{36}\ell^2\right\rceil .
$$
For large $m$ we have $n\ge R^{60}\ell^8$ and the expansion
is at least $\lambda\ge1/R$. Delete the endpoints of all
exceptional pairs in (2) and of all nonmatching edges whose
segments on $P$ exceed $L$. This deletes at most
$2n/R+2D/L\le3n/R$ vertices, since the segments are disjoint
in edges. This is below $\lambda^2n/100$ for large $m$.
The [pruning lemma](HEAVY.md#pruning-and-where-it-takes-place)
gives an induced subgraph of order $N\ge m$ and expansion
at least $\lambda/2$, losing at most $6n/(\lambda R)$
additional vertices.

In this subgraph mark the surviving matching edges. Its
unmarked graph has maximum degree at most two. Keeping the
original realizations and using singleton vertex regions,
every edge now costs at most $L$, including the two close
choices for each marked edge. Under (1),
$$
      \log L\le(.086+o(1))\sqrt{\log m}\le.1\sqrt{\log N},
             \qquad \lambda/2\ge\exp(-.1\sqrt{\log N})
$$
for sufficiently large $m$. The
[placement theorem](../distributed/README.md#model-and-conclusions)
therefore gives an actual simple dyadic cycle in $G$.

The proof needs the change of one or two at each surviving
matching edge, and uses both parities when controlling the
large costs. It does not apply automatically to single chords
or to unique routes. Nor does a high density of routes by
itself imply expansion of their ordered endpoints.
