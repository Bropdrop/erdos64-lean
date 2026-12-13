# Using short intervals of the source cycle

The [direct band argument](DIRECT.md) needs one girth estimate
for many short exterior contacts from a **single** cycle. We use
disjointness of edges in the auxiliary construction below. The
auxiliary paths can share vertices. We use them only to contradict
a girth bound by producing a short closed trail. The final dyadic
cycle still uses the simple routes and disjoint arcs of the direct
argument.

Define $\Phi(x)=x^2/\log_2(2x)$ for $x\ge1$. This is increasing,
as $2\ln(2x)>1$ there. Also $\Phi(l)\ge l$ for positive integers
$l$, since $2^l\ge2l$.

**Theorem.** In [the statement of DIRECT](DIRECT.md#statement)
replace the lower bound on the girth by
$$
                         g\ge10^{24}\Phi(l).                 \tag{1}
$$
Thus, for a finite simple graph of total deficit at most one,
take a nonempty family of disjoint cycles of lengths in $[m,H]$,
$H=2m$, covering $W$ vertices. Put $l=\lceil\log_2 H\rceil$,
$p=\lfloor\min(g,m)/1000\rfloor$ and let $E$ count all edges.
Under (1), if $1+2E/p\le0.15W$ then there is a simple dyadic cycle.
In particular in a dyadic-free graph, (1) implies $W<30000E/g$.

## The short-contact bound

Write $r=20l$ and take $K$ as in DIRECT, so $K\le2\cdot10^9l$.
Fix a source cycle $C$ of length $M$ in the family. Choose **any**
set of at most $40000K$ other cycles in the family, possibly none.
An exterior path uses no edge of the prescribed cycles. We claim
that fewer than $M/100$ vertices of $C$ can reach another vertex of
$C$ or a vertex of one of the chosen cycles along an exterior path
of length at most $3r$.

Suppose otherwise. Mark all these vertices of $C$. Take one
witness path per mark, and let $Y$ be their union with $C$ and
the chosen cycles. We have $g\le H$, $l\ge2$ and
$M\ge m\ge g/2\ge5\cdot10^{23}l$. As in DIRECT,
$$
       |V(Y)|\le M+40000K\cdot 2M+3rM\le2\cdot10^{14}lM .
$$

### Pairing the marks while saving edges

Delete the edges of $C$ from $Y$, keeping its vertices.
A component containing just one mark must contain a chosen target
cycle. Indeed its mark has a witness. If this ends at another vertex
of $C$, that vertex would itself be marked by the reversed witness.
Otherwise the component contains the whole target cycle. Thus at
most $40000K\le M/1000$ marks lie in such components.

Take a spanning tree of each component with at least two marks.
In each tree keep an even number of marks by omitting one when
necessary. Select precisely the tree edges for which cutting the
edge leaves an odd number of kept marks on either side. The degree
in the selected forest is odd exactly at the kept marks, by summing
the mark counts on the branches at a vertex. Pair incident selected
edges arbitrarily at every vertex, leaving one incidence unpaired
at each odd vertex. Following the pairs gives edge-disjoint paths
joining distinct kept marks, since in a forest no trail can return
to a vertex. A tree with $h\ge2$ marks thus contributes
$\lfloor h/2\rfloor\ge h/3$ paths. The paths need not be
internally disjoint from each other or from $C$.

There are at least $(M/100-M/1000)/3$ paths, and their total length
is at most $|V(Y)|$ since the selected edges form a forest.
At most $M/1000$ paths can have length exceeding $2\cdot10^{17}l$.
In particular we have at least $M/800$ paths between vertices of
$C$, of length at most $2\cdot10^{17}l$ each, pairwise edge-disjoint
and avoiding all edges of $C$.

### A graph on intervals of the source cycle

Partition the vertices of $C$ in cyclic order into consecutive
intervals of $10^4l$ vertices each, with the last possibly shorter.
There are at most $2M/(10^4l)$ intervals. Form a multigraph on
the intervals, with one edge for each of the retained short paths
between the intervals of its ends. A loop or a parallel pair gives
a cycle using at most two edges.

Otherwise this is a simple graph with strictly more than $l$ times
as many edges as vertices, by the $M/800$ lower bound. Repeatedly
delete vertices of degree at most $l$. Some graph remains, since
removing all vertices would remove at most $l$ edges per vertex.
It has minimum degree at least $l+1$. Put
$d=\lceil l/\log_2 l\rceil$. If there were no cycle of length at
most $2d+1$, a ball of radius $d$ would be a tree with at least
$1+l^d>2^l\ge H$ vertices. This exceeds even the order of $C$.

In all cases follow this cycle of intervals, traversing the
corresponding paths and joining each incoming endpoint to the next
outgoing endpoint along the **inside of its interval** on $C$.
This works for a loop, using the single interval once, and for
two parallel edges. Different intervals have disjoint vertices,
so these joining arcs have no common edge. The retained paths
are edge-disjoint and avoid the joining edges. The result is a
nonempty closed trail in the original graph. Taking a shortest
positive segment of this trail with equal endpoints gives a
simple cycle, since no edge repeats and the graph is simple.
Its length is at most
$$
 (2d+1)(2\cdot10^{17}l+10^4l)
 \le 3\cdot10^{18}\frac{l^2}{\log_2(2l)}<g .
$$
Here $2d+1\le5l/\log_2 l\le10l/\log_2(2l)$. The contradiction
proves the short-contact bound.

## Applying the direct argument

For the empty target set the bound gives the same fewer than
$M/100$ bad corners on each cycle. For arbitrary target sets it
gives the same bound on corners lost to routes shorter than $r$.
These are the two applications of the short-contact estimate in
[DIRECT](DIRECT.md#retaining-weights-after-the-first-hit).
All other numerical requirements there still hold. In particular
$m\ge5\cdot10^{23}l\ge10^8 K\cdot 2$ and $80000K<0.01m$.
The segment rejection uses $6p<g$ and the estimates with
$2^{-r}\le H^{-20}$ remain unchanged. Thus the same adaptive
exclusion argument gives the dyadic cycle. In its absence,
$0.15W<1+2E/p$ and $p\ge g/2100$, $E\ge g$ give the asserted
upper bound on $W$.

## Consequences for both minima

For $L\ge g$ put $a=\lceil\log_2(2L)\rceil$. In a dyadic-free
graph satisfying $g\ge10^{24}\Phi(a)$, any family of disjoint
cycles of lengths at most $L$ covers fewer than $30000a E/g$
vertices. Indeed use the half-open bands $[m,2m)$ for powers of
two $m\le L$. There are at most $a$ bands, each with $l\le a$,
so (1) holds in every nonempty band.

For either the [one-exception minimum](../HUBS.md) or the
[minimum under uniform subdivisions](../ODD_PART.md), write $N$
for the order. We have $E\le2N$. At sufficiently large girth
the [positive packing fraction](../HUBS.md#what-this-forces-in-the-packing)
gives an absolute $c>0$ such that every maximal packing up to
$L=L_0(N)$ covers at least $cN$ vertices. This implies $L\ge g$.
If $g\ge10^{24}\Phi(a)$ then $g<60000a/c$. Otherwise
$g<10^{24}\Phi(a)$ directly. Hence $g=O(\Phi(a))$.
The [density cutoff](../DENSITY.md#uniform-consequences-for-every-choice-of-anchors)
gives $a=O(\ln\ln\ln N)$, so monotonicity yields
$$
              g=O\!\left(
                 \frac{(\ln\ln\ln N)^2}{\ln\ln\ln\ln N}
                       \right)
$$
in both minima, absorbing bounded girths into the constant.
Consequently [expanding a shortest cycle](../ODD_PART.md#lifting-the-conclusion)
in the second minimum gives the same bound with $n$ in place of $N$
for the odd part of some simple cycle length in every sufficiently
large $n$-vertex graph of minimum degree at least three.
