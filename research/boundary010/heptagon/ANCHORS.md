# Forcing a spanning system of cycles with attached trees

Use $b,c,h,K,D,s,\varepsilon$ from [extraction](EXTRACTION.md), now
with $n$ equal to the order of the graph. Put
$$
 \rho=1/(2^{21}c),\qquad d=\lceil\log_2(4D)\rceil,\qquad
 L=10^5K(2d+1).
$$
Thus $L=O((\log\log n)^2)$. The constants are large. In particular
the short-cycle cutoff may exceed the order for small graphs.

**Theorem.** Let $B$ be any finite nonempty simple graph of total
degree deficit at most one without a simple cycle of length $2^k$,
$k\ge2$. Choose **any maximal collection** of vertex-disjoint simple
cycles of length at most $L$, and let $W$ be the union of their
vertex sets. Write $a(v)$ for distance to $W$. Then

* every component meets $W$,
* $|\{v:a(v)\ge i\}|\le n(1+\rho/3)^{1-i}$ for $i\ge1$,
* the maximum distance is at most $1+\log_{1+\rho/3}n$, and
  the mean distance is at most $1+3/\rho$.

Consequently there is a spanning subgraph whose components each
consist of one of these cycles with trees attached. Their mean
attachment depth over the vertices is $O(\log\log n)$ and the
maximum is $O(\log n\log\log n)$. Neither a partition nor a bound on
maximum degree nor a minimum-counterexample assumption is required.

## Why every set disjoint from the cycles loses degree

Suppose the graph exists. Necessarily $n\ge4$. For every nonempty
$U\subseteq V(B)\setminus W$ we claim
$$
             \delta(B[U])>\rho |U|,\qquad
             \delta(F)=\sum_{v\in V(F)}(3-d_F(v))_+ .             \tag{1}
$$
Suppose instead the deficit is at most $\rho |U|$. If $|U|\ge h$,
the extraction theorem applied with the original upper bound $n$
forces some $X\subseteq U$ of order at most $4D$ with
$e(X)>(1+\varepsilon)|X|+s$. Otherwise take $X=U$. Then
$$
 e(X)\ge(3-\rho)|X|/2>(1+\varepsilon)|X|.
$$
In either case choose a nonempty inclusion-minimal subset $Z$ of $X$
with $e(Z)>(1+\varepsilon)|Z|$. We have dropped the additive term
at this stage.

The [chain argument](CORES.md#proving-the-bounds) works unchanged with
additive term zero. Indeed for each nonempty $A\subseteq Z$ the
number of edges in $B[Z]$ meeting $A$ exceeds
$(1+\varepsilon)|A|$ by subtracting the inequality for $Z\setminus A$.
Thus each component of $B[Z]$ has a multigraph of minimum degree at
least three obtained by suppressing chains, each of at most $10^5K$
edges. In this multigraph a loop or a parallel pair already gives a
cycle with at most two edges. In the simple case, if there were no
cycle of length at most $2d+1$, the ball of radius $d$ around a
vertex would be a tree on at least $1+3(2^d-1)>4D$ vertices,
impossible. Expand the cycle by the actual chains. This gives a
simple cycle in $B[Z]$ of length at most $L$, contradicting maximality
of the collection. This proves (1). No claim about the power of two
property of the short cycle is made.

Every component of $B$ has order at least three. For order at least
$h$ it has deficit at most one, hence at most $\rho$ times its
order. For smaller order $m$ it has at least $(3m-1)/2$ edges,
which is greater than $(1+\varepsilon)m$. The same two cases show
that it contains a cycle of length at most $L$. Thus it meets $W$.

## Attachment distances

Let $A_i=\{v:a(v)\ge i\}$. For $i\ge2$ with $A_i$ nonempty, write
$S=N_B(A_i)$ for the external boundary. It is nonempty and lies
at distance $i-1$. Put $U=A_i\cup S$, disjoint from $W$. All
neighbors of each vertex of $A_i$ lie in $U$. Each added vertex
has at least one neighbor there. Thus (1) gives
$$
 \rho |A_i|<\delta(B[U])\le1+2|S|\le3|S|.
$$
Hence $|A_{i-1}|\ge(1+\rho/3)|A_i|$. Starting with $|A_1|\le n$
gives the tail and maximum bounds, and summing the tails gives the
mean bound. Give every vertex outside $W$ one parent at the preceding
distance. The parent edges form disjoint trees, each containing exactly
one corner in $W$. Adding the chosen cycles gives the asserted
spanning subgraph. In maximum degree three, applying (1) to $A_1$
when nonempty (and using $W=V(B)$ otherwise) also gives $|W|>(\rho n-1)/(3+\rho)$, since loss to $W$ costs at
most $3|W|$.

## Many short links and their exact lifting rule

Here is a further conclusion for maximum degree three and $n\ge12$.
Call the unique vertex of $W$ in each tree its root. There are
**at least $n/3$ unused edges** joining distinct trees whose endpoints
both have depth at most $R=24(1+3/\rho)$. Count edges individually
even if they join the same roots. Each gives a path of length at
most $2R+1=O(\log\log n)$ between distinct corners, possibly on
the same chosen cycle.

Indeed the spanning subgraph has $n$ edges, leaving at least
$(n-1)/2$ other edges. By the mean bound at most $n/24$ vertices
are deeper than $R$, touching at most $n/8$ edges. The remaining
unused edges join distinct trees. Otherwise the tree path and such
an edge give a simple cycle of length at most $2R+1\le L$ outside
$W$. To check the last point, a nontrivial tree's root has only
one child and no unused incidence, since it already uses two cycle
edges. A path between nonroot vertices in that tree therefore
avoids the root. The numerical inequality follows from
$K\ge2400c$ and $d\ge 2$.

For **arbitrary degrees**, form a multigraph on the roots by
retaining all edges between distinct trees, with the actual endpoint
in each tree recorded. This includes the chosen cycle edges. On
a simple cyclic list of distinct roots, possibly two with different
parallel edges, join each incoming endpoint to the outgoing endpoint
by the unique tree path. Equal endpoints contribute zero internal
edges. This is a simple cycle in $B$ because trees on the list are
disjoint and every internal path is simple. For two roots at least
one internal distance is positive by simplicity of $B$. With $m$
chosen edges the exact length is
$$
              m+\sum_{i=1}^m d_{T_i}(x_i,y_i).                  \tag{2}
$$
Equivalently the summand is the sum of the two depths minus twice
the depth of their last common ancestor. Adding both full depths
without that subtraction could repeat vertices and change the length.

## The remaining proposition

A sufficient next step is to force a circuit satisfying (2) equal
to a power of two in the actual construction, or a dyadic cycle
inside one tree with its unused internal edges. For the terminal
application take $B$ with the root restored. If $B-r$ is dyadic-free
then any such cycle passes through $r$ and opens to the required
simple path between distinct terminals. In a graph avoiding that
path, all the constraints of (2) have to hold simultaneously for
every maximal collection and every choice of parents.

The multigraph may have many parallel edges. The number of short
links by itself does not guarantee the spread of contacts in
[the interval argument](SCATTERED.md). A simple cycle in the original
graph may also visit a tree more than once, so (2) gives a sufficient
test without claiming that it lists all original cycles.

## One simultaneous selection of short links

There is extra structure in the subcubic case. Put
$$
 p=\lceil\log_2(100/\rho)\rceil,\qquad q=1+3n/2^p .
$$
Thus $p=O(\log\log\log n)$ asymptotically. Call an unused edge short
if both ends have depth at most $p$. Since $p\le R$, short edges
join distinct trees. Consider the graph $J$ on $W$ given by these
links. For a set $S$ let $N_J^*(S)$ denote the union of its members'
neighbor sets, possibly including members of $S$.

**Bound.** For every $S\subseteq W$,
$$
                 |S|-q\le2|N_J^*(S)| .                            \tag{3}
$$
Consequently one can simultaneously select one outgoing short link
per corner except at most $\lceil q\rceil$ corners, with each corner
receiving at most two selected links. Also there is a matching of
at least $(|W|-q)/6$ short links. These give pairwise vertex-disjoint
paths of length at most $2p+1$ between corners, with all internal
vertices outside $W$. For sufficiently large $n$ this is a constant
fraction of $|W|$, by the lower bound on $|W|$ and $q\le1+3\rho n/100$.

To prove (3), give an unused incidence at depth $i$ weight $2^{-i}$.
In each tree the total weight is one unless it contains the possible
degree-two vertex, when the weight is between zero and one. Indeed
start with capacity one at the root, two at every other vertex.
Subtract one per child and one at the possible deficient vertex.
The result is exactly the unused incidence count. The weighted
child subtractions cancel the weighted nonroot capacities since
$2\cdot2^{-i}=2^{-(i-1)}$.

Adjacent vertices have depths differing by at most one. Incidences of
edges that are not short thus have weight at most $2^{-p}$, losing
at most $3n/2^p$ total. For every remaining incidence its weight is
at most twice that of its mate. Compare all outgoing weights of $S$
with the total capacity of the destination trees to get (3).
For the simultaneous choice take two copies of every possible target
and $\lceil q\rceil$ additional dummy targets available to all
sources. Inequality (3) gives Hall's condition. The directed selection
may use an edge in both directions. For the separate matching bound
take any maximal undirected matching of size $z$. The remaining
$|W|-2z$ vertices are independent and have neighbors among the $2z$
matched vertices. By (3), $|W|-2z-q\le4z$. Each selected path
uses only its two trees and the joining edge, proving disjointness.

There is a useful alternative for the same-cycle issue. Choose the
packing greedily by always removing a shortest remaining cycle, until
the remaining girth exceeds $L$. If a short link joins two corners
of the same cycle of length $M$, its path plus the shorter arc gives
a simple cycle of length at most $2p+1+M/2$. It was available at the
time of removal, since its interior avoids every chosen cycle.
Thus $M\le4p+2$. In particular either there is already a cycle of
length at most $4p+2$, or the short selections just constructed all
connect **different cycles**.

In the latter case the two ends of short links between two selected
cycles also obey a spacing restriction. Suppose the earlier cycle
has length $M$, the later one $N$, and there are three such links
with pairwise distinct corners on each side. For each pair use the
two short paths and the shorter arcs on both cycles. The paths are
disjoint by their distinct trees, so each resulting cycle had length
at least $M$ when the earlier cycle was removed. The three pairwise
shorter distances among three points on a circle sum to at most
its circumference. Summing the three bounds gives
$$
                    3M\le M+N+6(2p+1).
$$
In particular when $N<2M-6(2p+1)$ a root matching can use at most
two such links between the cycles. This still permits links that
are concentrated between cycles of very different lengths.
