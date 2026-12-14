# Contacts forced among the bounded cycles

Use the [local theorem](LOCAL.md), with $M$ increased if necessary
so $M>10^{17}$. Increasing $M$ preserves its proof. Let
$t=10^{11}$. Fix **any** maximal packing of cycles shorter than
$M$, with vertex set $W$, and **any** rooted forest on $W$
satisfying (3) there. We call its trees the root trees, one per
vertex of $W$. Thus a cycle of length $k$ has $k$ root trees.

An edge between distinct root trees, other than a chosen cycle
edge, will be called an extra edge. Its two root paths and the
edge form a simple link between roots with all its interior
outside $W$. The roots may be on the same cycle.

## A contact at almost every root

At most one root tree can have no incident extra edge. Indeed
consider a tree avoiding the possible degree-two exception.
If it consists only of its root then the degree bound supplies
an extra edge. Otherwise the root has some neighbor within its
tree. If no extra edge leaves the tree, all nonroots have degree
at least three within the induced graph on the tree vertices.
If the root has at least two neighbors there, this smaller graph
has total deficit at most one. If it has just one, delete the
root as well. Only one remaining vertex can lose a degree.
Both cases violate minimality. The tree is proper because the
other roots on its cycle lie outside it.

Independently of degrees, the forest estimate and Jensen's
inequality give the following bound simultaneously for every
nonempty set $X$ of roots, with $\tau=1/(8\cdot9001^2)$.
$$
       \sum_{x\in X}|T_x|\le
          \frac{|X|}{\tau}\log\frac{2n}{|X|}.
$$
In particular a vanishing fraction of roots cannot hold a
positive fraction of the vertices in their attached trees.

## Many simultaneous contacts

Call a tree small when it has at most $t$ vertices. Let $J$ consist
of the extra edges with both ends in small trees. The following
two conclusions concern different matchings.

* Any maximal matching in $J$ on the original vertices has at
  least $n/33000$ edges.
* Any maximal matching **on the roots** represented by $J$ has
  at least $n/(33000t)$ edges. Consequently there are that many
  mutually vertex-disjoint links of lengths at most $2t-1$
  between roots. For one length there are at least
  $n/(66000t^2)$ such links.

To prove both, put all vertices of nonsmall trees into $S$.
This costs at most
$$
                 (4n/\tau)e^{-\tau t/2}<n/20000
$$
by the local theorem. For the first matching put each endpoint
of its $p$ edges in $S$. For the second put the entire two trees
of each of its $p$ root pairs in $S$. In either case every extra
edge meets $S$.

Deleting $S\cup W$ now leaves a forest. No edges join different
remaining trees. Within one small tree any cycle avoiding its
root has length at most $t<M$ and is disjoint from $W$, contrary
to the maximal choice of the packing. Moreover there is **no**
link avoiding $S$ with distinct ends in $W$, since without a
cycle edge it would have to use an extra edge. The localized
[forest count](forest/README.md) therefore applies, with
$A=W$. Here $S$ is nonempty by the first contact argument,
since $|W|\ge3$. Just as in [the localization](LOCAL.md#the-local-argument),
the count uses only the forest after deletion, absence of
additional links of lengths $1,2,4,8$, the ambient degrees
outside $S$ and the junction test. Hence
$$
                 n\le8162|S|\le8162(n/20000+2p)
$$
in the first case and the same bound with $2tp$ in the second.
This implies the displayed matching bounds. In the second case
all root trees used are distinct, guaranteeing disjointness of
the lifted paths. Their lengths are at most $1+2(t-1)$.

## What can stay inside a single block?

Now maximize the number of cycles **shorter than $M$**, minimizing
their total length among ties. For a small-tree link internal to a
cycle of length $a$, the shorter arc and this link give a cycle
of length at most $a/2+2t-1<M$. Its length cannot be smaller than
$a$, so $a\le4t-2$.

There are at most three disjoint such links per cycle. The
[one-block exchange](../boundary014/orders/README.md#one-block)
uses at most four links and the given cycle to replace it by two
disjoint cycles. Each replacement has length at most
$a+4(2t-1)<M$, so this particular exchange respects the cutoff.

It follows that either at least $n/(198000t)$ disjoint blocks
have length at most $4t-2$, or at least $n/(66000t)$ mutually
disjoint links between **different** blocks have length at most
$2t-1$. Indeed apply the root matching result and distinguish
whether at least half its links stay on one block. These
secondary thresholds do not depend on the very large $M$.
The short-link lengths need not be powers of two. Also the
end blocks in the second case can still have lengths anywhere
below $M$.

## Opening a dyadic path through a separated component

The first alternative above can itself be handled. We use a
general separator estimate for this minimum, even when the
separator contains high-degree vertices.

For any $X\subseteq V(B)$ and integer $a\ge1$, the number of
components of $B-X$ of order at most $a$ is at most
$$
                     1+2|X|\lfloor\log_2(a+1)\rfloor .        \tag{1}
$$
If $X$ is empty use connectivity. For $|X|=1$ use the
[no-cut-vertex argument](../../docs/TERMINAL_SELECTION.md#two-cases-exactly-equivalent-together-to-the-conjecture).
For $|X|\ge2$ ignore the one possible component containing the
degree-two vertex. Let $U$ be any other component of order at
most $a$. At least two edges leave it. Otherwise its induced
graph has deficit at most one and is smaller.

If some member of $U$ has two neighbors in $X$, they have a
length-two path through $U$. Otherwise replace the exterior of
$U$ by a single new vertex adjacent to its boundary vertices
inside $U$. This gives a simple graph on $|U|+1<n$ vertices.
All old vertices have their original degrees, and the new one
has degree at least two. By minimality a simple dyadic cycle
exists. It must use the new vertex since $B[U]$ is dyadic-free.
Opening it there and restoring the two original edges to $X$
gives a path of that same length. Its endpoints in $X$ are
distinct since equality would already close a dyadic cycle in
$B$. Thus each such component provides a path between distinct
members of $X$ of length $2^j$, $1\le j\le\log_2(a+1)$, with
its whole interior in that component.

For each $j$ these interiors are disjoint. The
[junction test](../boundary013/README.md#1-a-restriction-on-every-set-of-junctions)
works verbatim at any fixed length $2^j\ge2$. Repeated endpoint
pairs give a dyadic cycle, and a simple projection of minimum
degree three on a subset of $X$ would lift a smaller dyadic cycle.
Peeling bounds the number of paths by $2|X|$ per exponent.
This proves (1). The logarithmic factor allows different
components to supply different exponents.

## Disjoint contacts between different blocks, independently of M

Let $p$ be the size of **any maximal root matching** of extra
edges between small trees rooted on **different** blocks, still
using the optimized packing shorter than $M$. Then
$$
                        n\le 10^{30}p .                        \tag{2}
$$
This yields at least $n/(2\cdot10^{41})$ vertex-disjoint links
of one common length between distinct blocks, at every order. Both the density and the link-length cap are independent
of the cutoff on block size.

If the preceding dichotomy gives $n/(66000t)$ disjoint
different-block links from the first root matching, maximality
of the new matching gives $p\ge n/(132000t)$. Each chosen root
pair hits at most two pairs of the first matching. Otherwise
take the $n/(198000t)$ or more blocks of length at most $4t-2$.

Let $X$ contain all nonsmall trees and the full trees of the
$2p$ matched roots. This time use the sharper numerical estimate
$$
                 |X|\le 10^{-22}n+2tp ,
$$
since $\tau t/2>76$ and $4/\tau<3\cdot10^9$.
All edges between trees of different blocks meet $X$. At most
$|X|$ of the indicated blocks lose any root. Each remaining such
block with its attached trees is a separate connected component
of $B-X$ of order at most $4t^2$. Applying (1) to $a=4t^2$,
using $\log_2(4t^2+1)<80$, gives
$$
      n/(198000t)\le 1+161|X|
                  \le 1+161\cdot10^{-22}n+322tp .
$$
For $t=10^{11}$ this gives $n\le 2\cdot10^{16}+7\cdot10^{29}p$.

It remains to exclude $p=0$. In this case $n\le2\cdot10^{16}$,
so there is no nonsmall tree by the sharper tail estimate.
Also $n<M$ by our choice of $M$.
The graph has two disjoint cycles. Indeed take a shortest
cycle. It has no chord, so its exterior is nonempty by the
degree condition. No exterior vertex has two neighbors on it.
For a triangle this would give a four-cycle via the longer
arc, and at girth $g\ge5$ it would give a cycle of length
at most $2+\lfloor g/2\rfloor<g$ via a shorter arc.
Thus in the exterior every degree is at least two except
possibly one of degree at least one. A nonempty forest cannot
have these degrees. Both cycles are shorter than $M$, so the
chosen maximum packing has at least two blocks. Connectivity
now gives an edge between trees on different blocks, contradicting
$p=0$. Thus $p\ge1$, giving (2). The common-length assertion
follows by division by $2t$, since the matched root paths are
vertex-disjoint. No claim of numerical optimality is intended.

## The exact remaining issue

A single extra edge may be incident with a tree far from its
root. The edge used on arrival may lead into the same branch
as the edge used on departure. For a cyclic list of distinct
root trees and connecting edges, the length of the lifted cycle
is the number of edges in that list plus the sum of the actual
tree distances between consecutive attachments. One cannot add
two depths when their paths to the root overlap.

The guaranteed links between different blocks can have a common
odd factor, and the paths through separated components can use
different powers of two. Full contact at almost every root does
not ensure two usable departure distances on each block. These
facts leave a gap between (2) and the hypotheses of the
[bounded-block argument](QUOTIENT.md).
