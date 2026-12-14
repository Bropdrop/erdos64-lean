# The minor restriction need only hold before completion

Let $G$ be a finite simple graph with a 3-connected completion $J$
on the same vertex set, obtained by adding $q$ edges. There is no
restriction on the embedding or minors of $J$. No degree bound
is imposed. The following consequences use the
[local splitting theorem](../local/README.md) or the
[bounded cutoff argument](../../boundary044/planar/SHORT.md).

* Given $t\ge3$ and $\epsilon>0$, there exist $N,L,W$ and
  $\delta,\eta>0$ such that, if $G$ excludes $K_{3,t}$ as a minor,
  $n=|G|\ge N$, $q\le\delta n$ and vertex-disjoint paths of length
  at least $L$ cover at least $\epsilon n$ vertices of $G$, there
  are at least $\eta n$ **edge-disjoint simple dyadic cycles of
  lengths at most $W$** in $G$. This removes the minor restriction
  on the added edges from packet 044.
* The **same conclusion** holds, with constants depending only
  on $\epsilon$, when $G$ has Euler genus at most $\delta n$
  instead of a minor restriction. The completion may have a
  different genus.
* For sequences with $q=o(n)$, excluding all dyadic lengths and
  either excluding a fixed $K_{3,t}$ minor or having Euler genus
  $o(n)$, one also has uniform hyperfiniteness. In particular
  every $o(n)$ vertex-disjoint paths cover $o(n)$ vertices.

Here dyadic means a power of two at least four. All assertions
hold even if $G$ is disconnected.

## Counting all pieces at once

For an arbitrary vertex set $Y$ put $R=G-Y$. Take any collection of
nonempty connected sets $U$ of order at most $n-3$ in $R$ with
at most one outside neighbor in $R$ and pairwise disjoint closed
neighborhoods there. We prove the bounds
$$
  \#\{U\}\le
  \begin{cases}
    O_t(1+|Y|+q) & G\text{ excludes }K_{3,t}\text{ as a minor},\\
    O(1+|Y|+q+g) & G\text{ has Euler genus }g .
  \end{cases}                                                    \tag{1}
$$
No cycle exclusion is needed.

We use a simple bipartite minor with two sides, a base of order
$w$ and $k$ additional vertices each seeing at least three
distinct base vertices.

* In the minor-free case $k=O_t(w)$. Choose a triple of neighbors
  for each additional vertex. Record one previously unused pair
  in the triple if available, otherwise set it aside. The graph
  of recorded pairs on the base is a simple minor, using the
  distinct additional vertices for the two-edge paths. Its edges
  and triangles number $O_t(w)$ by the
  [minor edge and ordering bounds](../../boundary044/planar/MINORS.md#splitting-and-edge-counts).
  Every triple set aside is a triangle there. At most $t-1$
  additional vertices can use any one triple.
* In the genus case $3k\le2(w+k)+2g$, so $k\le 2w+2g$.
  To see the edge bound, edges of a simple bipartite graph on
  $p$ vertices embedded on a closed connected surface of Euler
  genus $g$ number at most $2p+2g$. Peel vertices of degree at
  most one, then every remaining boundary walk has length at
  least four. With $e$ edges and $p'$ remaining vertices,
  complementary surfaces have total Euler characteristic at most
  the number of boundary walks, at most $e/2$. Euler addition
  gives $2-g\le p'-e+e/2$ when the remainder is nonempty.
  Isolated vertices and peeled edges respect the weaker claimed
  bound. Edge contraction and deletion preserve embeddability.

First bound the number of connected components of $R$. Disregard
those containing an endpoint of an added edge, at most $2q$,
and those of order above $n-3$, at most two since $n\ge4$.
Each remaining component has at least three distinct external
neighbors by 3-connectivity, and they all belong to $Y$. Contract
these components and use base $Y$ in the preceding bipartite
bound. The total number of components, including the exceptions,
is therefore bounded by the corresponding right side of (1).

Now discard members $U$ meeting endpoints of added edges, or
having no outside neighbor in $R$. The latter are components
already counted. For every other $U$ its one outside neighbor in
$R$ survives deletion of the whole remaining collection, since
the closed neighborhoods were disjoint. In each component of
$R$ the remainder stays nonempty and connected. A simple path
between surviving vertices cannot enter a deleted set, since
it could exit only via the same outside neighbor. Contract each
such remainder to **one** vertex and put those vertices together
with $Y$ in the base. Contract each remaining $U$ separately.
It sees its component's base vertex and at least two vertices
of $Y$, by 3-connectivity and absence of added edges touching it.
Deleting other edges gives the required bipartite minor of $G$.
A second use of the bound proves (1).

## Transfer to the path theorem

Take a sequence with $n\to\infty$ and $q=o(n)$. Suppose either
that $G$ excludes the fixed minor or that its Euler genus is
$o(n)$. Its average degrees are bounded by the minor edge bound
or by the standard surface edge bound $3n+3g$, proved as above
using face lengths at least three after peeling. Every subsequence
has a further subsequence with $|Y|=o(n)$ and uniformly integrable
degrees in $R$ by [degree truncation](../../boundary042/ordered/LIMIT.md#degree-truncation-and-local-limits).
For each fixed $b$ take a maximal collection as in (1) among
witnesses of order at most $b$. It has size $o(n)$, and all
witnesses are within distance $b+1$ of its closed neighborhoods
in $R$. These enlarged neighborhoods still have order $o(n)$ by
uniform integrability. Thus both hypotheses of the local splitting
theorem hold. Under full dyadic exclusion this proves uniform
hyperfiniteness and the path assertion.

## The uniform cutoff

We spell out the increasing-cutoff argument for both classes.
If no one-cycle cutoff exists for one class, take a sequence with
$N,L,W\to\infty$, $\delta\to0$ and a positive fraction of
vertices covered by disjoint paths of growing minimum length,
but no simple dyadic cycle through the current length cutoff.
First we seek just one such cycle. We follow the
[path proof allowing hubs](../../boundary044/speed/HUBS.md)
and [the earlier cutoff proof](../../boundary044/planar/SHORT.md#why-a-fixed-scale-suffices)
with the following checks.

1. Pass to $R$ with uniformly integrable degrees as above,
   keeping the surviving portions of the oriented paths.
   The deletions affect $o(n)$ vertices and leave only $o(n)$
   path fragments. Dropping short fragments leaves positive
   coverage at growing minimum length. The limiting marked
   graph is dyadic-free by exclusion of every fixed length
   eventually. By (1) and uniform integrability the limit
   has no finite nonempty set with fewer than two external
   neighbors. These facts do not use splitting.
2. The only use of hyperfiniteness in the cited path proof is
   the assertion that the limit has at most two ends. For
   the minor exclusion this holds by the
   [Alon–Seymour–Thomas separator application](../../boundary044/planar/MINORS.md#splitting-and-edge-counts)
   and [the resulting end bound](../../boundary042/ordered/LIMIT.md#three-infinite-branches-have-zero-probability),
   independently of cycle exclusion. In the surface case use
   [the three-direction proof](ENDS.md) on $R$ itself.
   That proof can ignore decorations, since ends depend only
   on the underlying graph.
3. For each fixed power $2^k$ with $k\ge2$, a packing of
   $(2^k-2)$-edge paths between distinct neighbors of $Y$
   in $R$ extends by two edges to paths between vertices
   of $Y$. Identical ends and parallel pairs are excluded
   once $W\ge 2^{k+1}$. The graph of endpoint pairs is a
   simple minor of $G$. It has $O_t(|Y|)$ edges in the
   minor case, and at most $3(|Y|+g)$ in the surface case.
   Both costs are $o(n)$. The maximal-packing argument of
   the path proof therefore excludes all these paths in
   the limit.
4. All subsequent exclusions before the final
   [block construction](../../boundary044/speed/BLOCKS.md)
   take place in the limit. In particular the stationary
   mark lemma uses the two-end bound, the mark exclusions
   and the finite-side property just checked. After the
   marks disappear on the relevant invariant event, the
   completion excludes finite sides with at most two outside
   neighbors there. This uses only the $o(n)$ added-edge
   endpoints, as in the path proof. Thus the small-cut,
   one-end, speed and repeated-contact arguments apply.
5. In the block construction choose $d$ as a fixed linear
   minor-edge bound in the minor case and $d=3$ in the
   surface case. The expectation has a strict margin. With the notation of that proof the expected edge count
   minus $d$ times the expected branch count is at least
   $c\theta N_*/8$, where $N_*$ counts full blocks.
   Choose such an outcome. The common power $P$ is fixed
   before taking the finite index large, and there are
   $N_*=\Omega(n)$ full blocks since at least
   $\theta n/(4P)$ are candidates. When $W\ge2P$ there
   cannot be a parallel pair, by the exact lift.
   Consequently the resulting graph on branches is a simple
   minor of $G$, by contracting branch paths and using
   one disjoint passage per connector. In the minor case its
   edge count is impossible. In the surface case a simple
   minor on $v$ vertices has at most $3v+3g$ edges. The
   strict margin exceeds $3g=o(n)$, again impossible.

Thus a uniform cutoff for one cycle exists. In particular
we did not invoke the splitting theorem with a finite cutoff.

To obtain the edge-disjoint form choose a one-cycle threshold
for coverage $\epsilon/2$. Start with paths of at least twice
the required length. Delete the edges of a maximal edge-disjoint
family at this cutoff. If the family has fewer than $\eta n$
members, the deletion costs at most $W\eta n$ edges. They can
be added back as part of the completion. Each deletion meeting
a path creates at most two subpaths to consider, so at most
$2W\eta n$ final subpaths can be too short. Dropping them loses
at most $2W\eta n$ times the required length in vertices. Take
$\eta,\delta$ small enough for the remaining coverage and the
new number of completion edges to meet the one-cycle thresholds.
The minor or genus condition persists under edge deletion, contradicting maximality.
