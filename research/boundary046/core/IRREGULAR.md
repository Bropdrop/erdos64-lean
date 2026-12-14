# Parity correction with arbitrary degrees

Use the [irregular four-piece construction](../irregular/README.md).
Take any finite simple 3-connected graph $Q$ in which every
three-edge cut isolates one vertex, and a degree-three root $v$
whose three neighbors also have degree three. Put $H=Q-v$,
$n=|V(H)|$, $m=|E(H)|$. Replace each cubic site by any of the four
pieces with arbitrary incidence assignment and leave each site
of higher degree unchanged, obtaining $F$. Unless stated otherwise
we need no further subset or minimality hypothesis. The three unused
incidences give degree-two ports in $F$ and the graph obtained by
adding a center there is 3-connected by triangle replacement.
Suppose $F$ has no simple dyadic cycle. Use $P,N,t,c$ and the site
counts from the [cubic calculation](README.md). Each higher-degree
vertex is a singleton and contributes no penalty.

**Finite bound.** Without any degree ceiling, for $N\ne\varnothing$,
$$
        3r+17w-3r_0-3w_1-8w_0+d_2=4P-|N|\le m+t-6 .           \tag{1}
$$
The proof through (4) in the cubic calculation is unchanged.
Two-edge cuts in $H$ still isolate one degree-two vertex.
The even set $C=N\mathbin{\triangle}J$ now decomposes into
edge-disjoint simple cycles, possibly sharing vertices. The bound
$c(C)\ge3k(C)$ holds for **every** such decomposition by summing
the cycle bounds. In particular (1) follows from the probability
of a nonempty $C$ just as before.

**Uniform gap.** There are absolute $\gamma>0$ and $n_0$ for which
$$
                       4P-|N|\le m-\gamma n                    \tag{2}
$$
when $n\ge n_0$ under either of the following additional hypotheses.

1. The graphs $F$ are planar.
2. They have the deleted-set property below and every nonempty
   proper induced subgraph of $F$ has deficit at least three, with
   equality possible only at order at most 15.

There is also a version for **any fixed degree bound** on $Q$ with
neither extra hypothesis, with constants allowed to depend on that
bound. The statement concerns growing graphs satisfying these
conditions, without supposing that minimum counterexamples exist
in unbounded orders.

## Why the second hypothesis applies in a global minimum

The deleted-set property means that for every vertex set $A$ of
$F$ with at least four vertices, every component $U$ of $F-A$
avoiding the three ports, and each neighbor $z\in A$ of $U$, there
exists a simple path of power-of-two length at least two between
distinct vertices of $A-\{z\}$, with interior in $U\cup\{z\}$.

In the irregular reduction the proper-subgraph condition is
[already proved](../irregular/README.md#minimality-outside-the-four-pieces).
If the initial graph of deficit at most two is chosen of minimum
order **over all** nonempty finite simple dyadic-free graphs
of that deficit bound, the deleted-set property follows too.
This extra global hypothesis matters because contraction may
give a graph outside the original graph.

Indeed $U$ has at least three distinct contacts in $A$, by
3-connectivity after adding the center. If two contacts other
than $z$ share a neighbor in $U$, take the two-edge path.
Otherwise retain $U$ and include $z$ with its edges to $U$ if
it has at least two such edges. Replace the contacts other
than $z$ by a single new vertex joined to their neighbors in
$U$. It has degree at least two. The only further possible
loss is one unit of deficit at the retained $z$ or at its
unique neighbor in $U$ if omitted. Thus this smaller graph,
of order at most $|F|-|A|+2$, has deficit at most two and
must have a dyadic cycle. The cycle uses the new vertex.
Opening it and restoring the original contacts gives the path
sought, since coincident restored ends would give a dyadic
cycle already in $F$.

## The two sequence properties used

We use vertex hyperfiniteness and the exclusion of $o(n)$
vertex-disjoint paths covering $\Omega(n)$ vertices. Here
hyperfiniteness means that deleting at most $\epsilon n$
vertices leaves components of order bounded in terms of
$\epsilon$ alone, for each fixed $\epsilon>0$.
Both properties hold for $F$ in the planar case by
[the planar result](../../boundary044/planar/CORE.md), and
for bounded degree by the argument in [the cubic proof](README.md#why-the-threshold-improves-by-a-fixed-amount).
In the latter case $F$ remains 2-connected, as required there.
In all cases completing the three ports to a clique gives
3-connectivity.

We spell out the application in case 2. Use the
[batch splitting proof](../../boundary041/recursive/BATCH.md)
in its unbounded-degree setting, with the three ports initially
forbidden. The following inputs suffice to use that proof here.

* Every subgraph has bounded average degree by the
  [Liu–Montgomery consequence](../../boundary041/recursive/UNIVERSAL.md#relation-to-earlier-results),
  so the count above the high-degree threshold is unchanged.
* The common exterior $Y$ has order at least four because
  pruning starts with at least four forbidden vertices. The
  deleted-set property with $A=Y\cup\{z\}$ supplies the paths for maximal small sides at
  cut vertices $z$. The endpoints are in $Y$, the interiors
  are disjoint and length is at most $2r+2$ at scale $r$.
  Indeed each small component at $z$ is a whole component after
  the indicated deletion because $Y$ contains all neighbors
  outside the pruned graph and avoids it. The small components
  avoid all ports by the initial exclusion.
* At any fixed power length, at most $O(|Y|)$ such paths occur.
  Coincident ends or repeated pairs give dyadic cycles directly.
  Otherwise the simple graph of pairs is itself dyadic-free by
  uniformly lifting cycles along disjoint interiors, and the
  average degree bound applies. This substitutes for the count
  by smaller-order minimality there. It also applies to the
  two loss tests of lengths two and four.

Thus the same common flag bound, batch lemma and
[recursive splitting](../../boundary041/recursive/README.md)
give hyperfiniteness. To apply [the path theorem](../../boundary044/speed/HUBS.md),
truncate the high degrees as in [the local limit proof](../../boundary042/ordered/LIMIT.md#degree-truncation-and-local-limits).
Include the ports and at least 16 vertices in the exceptional
set $Y$, of size $o(n)$. The component count needed there is
at most $3|Y|$. Select three incident edges at each $Y$ vertex,
or all if fewer. Deleting a component of $F-Y$ incident with
no selected edge preserves all capped degrees among survivors,
hence leaves deficit three, impossible at order at least 16.
For fixed-size connected sets with just one exterior neighbor
in $F-Y$ use the [same maximal disjoint collection](../../boundary042/ordered/LIMIT.md#no-small-finite-sides),
applying the deleted-set property at that neighbor and the
fixed-length count above. This verifies the path theorem's two
hypotheses after truncation, including the zero-neighbor case.

Both sequence properties transfer from $F$ to $H$. For
hyperfiniteness delete a site whenever a deleted vertex belongs
to it. The surviving sites have intact connected replacements,
and $n\le |F|\le15n$. For paths, lift through each visited site
once and truncate at the end sites, retaining at least the same
vertex count.

## Losing little rank despite potential hubs

Suppose (2) fails along an increasing sequence with
$4P-|N|\ge m-o(n)$. We have $m=O(n)$ by the average degree
bound on $F$, and $|N|=\Omega(n)$ since $p_e\le6$ and $m$
is at least $(3n-3)/2$. Equations (4) and (5) of the cubic
calculation give an even edge set $C$ on $H$ with
$$
                        |C|=\Omega(n),\qquad c(C)=o(n).
$$
Indeed every even set costs at least zero, so discard outcomes
above $\sqrt{n(1+\mathbb E c(C))}$ at a loss of $o(n)$ in
expected edge count. Every collection of edge-disjoint simple
cycles in $C$ has size $o(n)$, since removing their edges
leaves another even set with nonnegative cost.

After passage to a subsequence delete a set $Z$ of $o(n)$
vertices of highest degree in $H$ by the same degree truncation
as before. Choose thresholds tending to infinity, so every
deleted site is a higher-degree singleton and degrees
**in $H$** of vertices outside $Z$ are uniformly integrable.
This follows directly by truncating at slowly increasing
thresholds on a subsequence where the fractions of vertices
at each fixed degree converge. Thus $o(n)$ vertices outside
$Z$ have total degree $o(n)$ even counting edges to $Z$.

The graph on edges of $C$ off $Z$ has cycle rank $o(n)$.
Otherwise along some subsequence the rank is at least
$\epsilon n$. By hyperfiniteness of $H$ delete a sufficiently
small fraction of further vertices outside $Z$ so that at most
$\epsilon n/2$ edges are lost and all components have bounded
order. The edge bound follows by uniform integrability.
Rank decreases by at most the number of lost edges, so linearly
many bounded components contain cycles, impossible.

Consequently **any** collection of $o(n)$ edge-disjoint simple
paths in $C$ with interiors off $Z$ has total length $o(n)$.
Indeed remove the endpoints in $Z$ from the paths, losing
at most two edges per path. Their union off $Z$ has $o(n)$
leaves and rank $o(n)$. By the degree sum the total degree
at vertices of degree at least three is $o(n)$ as well.
Removing these branching vertices and opening any remaining
cycles leaves $o(n)$ vertex-disjoint paths with only $o(n)$
edges lost. The path exclusion for $H$ proves the claim.

## Short paths returning to hubs

Decompose $C$ into simple cycles and split each of them at
the visits to $Z$. Keep cycles with zero or one such visit
intact. These cycles, numbering $o(n)$, have total length
$o(n)$ by opening one edge at a visit if present and applying
the preceding claim. All other pieces of this decomposition
are paths with distinct ends in $Z$ and interiors outside.
The sum of their costs is at most $c(C)=o(n)$ because the
intact cycles have nonnegative cost.

A path with edges between two hubs is measured in **edges**
after expansion, keeping each endpoint as a singleton.
For a path of $l$ edges its lift lengths form the full interval
$[a,b]$ obtained by adding one to the sum of the internal
site passage intervals. Then $2a-b$ is precisely its signed
edge cost. The endpoints have no penalties. For $l\ge2$,
if this cost is at most two the interval contains a power
of two at least two, by the same integer argument as for
cycles. Paths of length one number only $O(|Z|)$ by the
average degree bound applied to $F[Z]$.

For each fixed $L$, only $o(n)$ of the paths with $l\le L$
can have cost at most two. After ignoring paths of length one,
choose an inclusion-maximal subfamily of those paths with
vertex-disjoint interiors.
Each has an actual power-length lift of length at most
$15L+1$ with disjoint interior sites. At each power length
the end-pair graph on $Z$ has $O(|Z|)$ edges and no repeated
pair, by the same uniform lift argument in $F$. Thus this
subfamily uses $o(n)$ interior vertices. All competing paths
meet these vertices, whose total degree in $H$ is $o(n)$,
and the paths are edge-disjoint. This proves the count.

By increasing $L$ sufficiently slowly along the sequence,
the count of paths of cost at most two is $o(n)$ also
without a length restriction. Indeed longer paths number
at most $m/L$. Their total length, and that of **all**
paths of cost at most two together, is $o(n)$ by the
edge-disjoint path claim. Their absolute total cost is
therefore $o(n)$ since $|c_e|\le11$. The remaining paths
each cost at least three. Their number must likewise be
$o(n)$ and hence their total length is $o(n)$. This
contradicts $|C|=\Omega(n)$ and proves (2).
