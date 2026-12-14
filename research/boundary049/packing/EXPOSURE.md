# The quotient outside any sparse set is small

Continue in the [packing theorem](README.md) with any of the
seven-region assignments. On a sequence of dyadic-free
expansions on $U$, write $m=|U|\to\infty$ and assume the
number $b$ of outgoing edges is $o(m)$.

**Theorem.** Let $X\subseteq U$ be *any* set of $o(m)$ sites
containing at least four sites and all inner ends of outgoing
edges. Contract in $Q[U]$ every inclusion-maximal four-edge
shore contained in $U-X$, discarding loops. These shores are
pairwise disjoint. The resulting multigraph has $o(m)$ vertices
in total.

Thus $o(m)$ disjoint shores avoiding the specified sites cover
all but $o(m)$ sites. We can even retain only shores of orders
tending to infinity. If there are $s$ shores, those of order
less than $\sqrt{m/\max(1,s)}$ together contain $o(m)$ sites.
The exceptional set $X$ can be chosen after seeing the graph
and assignment. There is no bound on the orders or mutual
distances of its components.

## Why the maximal shores fit together

A four-edge shore $D$ is here a set with four edges out and
at least four sites on each side. It induces a connected
graph, since two components would need at least six outgoing
edges. Each site in $D$ has internal degree at least two.
Removing a site of internal degree one would leave at least
three sites of boundary three with nonsingleton exterior,
contrary to primitivity. In particular the four inner ends
of the outgoing edges are distinct.

Suppose two such shores $A,B$ contained in $U-X$ intersect.
At a common vertex their two sets of internal edges each have
size at least two among three, hence share an edge. Thus the
intersection has order at least two, and the complement of the
union contains $X$, which has order at least four. Both intersection
and union must have at least four outgoing edges. By submodularity
the sum of these boundary sizes is at most eight. Their union
therefore also has four outgoing edges and is a shore in $U-X$.
Distinct maximal shores cannot intersect.

## Cycles surviving contraction

Call a simple cycle of $Q[U]$ exposed if no four-edge shore
contained in $U-X$ contains it. In the [packing argument](README.md)
use the family of **all exposed cycles**, a family of
2-connected subgraphs. The maximum number of disjoint connected
sets of boundary at most four containing an exposed cycle is
$o(m)$. Indeed those meeting $X$ number at most $|X|$. Any
remaining set would be a shore avoiding $X$, impossible. It has
at least four sites since a triangle would be a nontrivial
three-edge cut for these orders, and the complement contains
$X$. Therefore the packing result gives the same sublinear
bound for sets of boundary at most $d$ for **every fixed** $d$.

Write $J$ for the contracted multigraph. Its maximum degree is
at most four. The total of its degree deficits from three,
counting only positive deficits, is at most $b$. Contracted
vertices retain all four exits since $X$ absorbs all boundary
sites of $U$.

Every simple cycle of $J$, allowing a pair of parallel edges,
gives an exposed simple cycle of $Q[U]$. Keep the actual links
and use a path inside each visited shore joining the inner
ends of the two corresponding links. These ends are distinct.
The lift is simple since different shores are disjoint and
$Q$ is simple. Every link is outside the internal edges of
**all** maximal shores, and every shore avoiding $X$ is
contained in a maximal one. Hence the cycle is exposed.

Suppose on a subsequence $|J|\ge\epsilon m$, where $|J|$
counts vertices. By [uniform hyperfiniteness](../../boundary048/local/CORES.md)
delete at most $\epsilon m/20$ sites of $Q[U]$ to leave
components of order at most a fixed $L$. In $J$ delete
the image of every such site. Again the components have
order at most $L$, since every surviving contracted vertex
represents a connected set untouched by deletions and every
surviving link is still present upstairs.

After these deletions the total degree deficit from three
is at most $b+4\epsilon m/20$. A tree of order $s$ contributes
at least $s+2$ to this deficit. Thus a positive linear number
of vertices remain in cyclic components, giving a positive
linear number of disjoint cyclic components since their orders
are bounded. Each expands to a connected set of boundary at
most $4L$ in $Q$ containing an exposed cycle. Here we take
the **whole** preimage of the component, so the bound on
its boundary is independent of the lengths of the paths
used for the lift. These disjoint sets contradict the
packing bound with $d=4L$ and prove the theorem.
