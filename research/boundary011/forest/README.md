# Disjoint short paths through a leftover forest

Let $G$ be finite simple of minimum degree at least three, with girth
at least five. Take **any maximal collection** of vertex-disjoint
cycles, now allowing all lengths. Write $W$ for the set of cycle
vertices and call them corners. Its complement induces a forest $F$.
A link is either an unused edge between corners or a simple path
between distinct corners with all internal vertices in $F$ and
using no prescribed cycle edge.
Unused means outside the prescribed cycle edges.

**Cubic conclusion.** There is a simultaneous collection of at least
$|W|/3$ vertex-disjoint links of length at most **four**. There is
also a possibly different collection covering at least two corners
in each prescribed triple of a partition of $W$ into triples, losing
at most one corner in any leftover group of size one or two. The mean
link length in this second collection is at most three. With greedy
shortest-cycle removal and girth at least nine, every link in the
first collection goes between different cycles.

The short packing has a version with no upper degree bound below.
No minimal-counterexample hypothesis is needed. The two selections
control different things. The first gives an absolute maximum length
while the second lets us choose where the uncovered corners occur.

## Tree packing with an absolute length bound

For one component of $F$ having $a$ vertices, attach a separate leaf
for every incident edge from the component to $W$. Write $r$ for
the number of these leaves. The internal degrees $d_v$ of this
augmented tree are the original degrees, so
$$
          r=a+2+E,\qquad E=\sum_v(d_v-3).
$$
The leaf copy is labeled by its actual corner.

**Lemma.** For $a=1$ choose one pair. For $a\ge2$, and integer
$k\ge2$, a family of $P$ vertex-disjoint leaf-to-leaf paths of
length at most $2k$ exists with
$$
                 (2k-1)P\ge(k-1)(a+2)-(k-3).                 \tag{1}
$$
In particular with maximum length four there are at least
$(a+2)/3$ paths for every $a$ and at least $(a+3)/3$ for $a\ge2$.
With maximum length six the bound for $a\ge2$ is $2(a+2)/5$.

To prove this split the tree at an edge with both ends internal.
Root the two sides at the ends of this edge. Each leaf offers itself
upward. An internal vertex receives at most one offer from each
child, with a still unused path from that leaf. At most two offers
are kept for consideration, discarding all others. These preliminary
discards, in number $X$, cost at most $E$ since each internal vertex
has $d_v-1$ children.

If two offers remain and their distance through this vertex is at
most $2k$, pair them and send no offer up. If their distance is
larger, discard the more distant one, breaking ties arbitrarily,
and pass the other upward. A sole offer is passed upward. An empty
set stays empty. At the split edge join the two last offers if both
exist and their distance is at most $2k$. Discard any remaining
offers. The chosen paths are vertex-disjoint because any path used
in a settled pair is removed from consideration, and a joining
vertex never passes a leaf upward.

Let $U$ count discards other than preliminary ones. Then
$$
              a+2=r-E=2P+U+X-E\le2P+U.
$$
Count internal vertices that pass an offer upward. Each discard
from comparing two lengths costs at least $k$ such vertices along
the discarded arm, since the leaf was at distance at least $k+1$
from the comparison vertex. These costs are disjoint. A passing
vertex serves one offered leaf only, and it cannot be a joining
vertex.

* If exactly one final offer remains at the split edge, it cost
  at least one passing vertex, since both roots are internal.
  Thus $k(U-1)+1\le a-P\le P+U-2$.
* If both last offers are discarded, they cost at least $2k$
  passing vertices together, counting the two roots. If neither
  survives to the split, there is no final cost. In both cases
  $kU\le a-P\le P+U-2$.
* If both are joined across the split, only $P-1$ internal
  vertices were used as joins. Then $kU\le a-P+1\le P+U-1$.

In all cases $(k-1)U\le P+k-3$. Substitution gives (1).

## Projection and a bound for unrestricted degrees

Write $d$ for the number of unused edges with both ends in $W$,
$f=|F|$ and $c$ for the number of nonempty components of $F$.
Take all those $d$ edges and apply the lemma with $k=2$ to each
component. These paths project to genuine links. Repeated endpoint
labels on a path would give a simple cycle of length at most four,
or two copies of a single edge, impossible. The links use different
incidences at every corner and have pairwise disjoint interiors.
Their number is at least
$$
                         d+(f+2c)/3.                         \tag{2}
$$
No degree bound enters (2). The shared-corner case is permitted here.
For maximum degree $D$, each corner occurs at most $D-2$ times, and
$|W|\le2d+(D-2)f+2c$. Thus the number is at least
$|W|/[3(D-2)]$. In the cubic case corners also are disjoint, proving
the first claim. With any finite $D$, greedy selection of a link and
removal of all links touching it loses at most $2D-5$ links per
selection, including the one retained.

There is also a one-exception version of (2). If the exceptional
degree-two vertex is in $F$, add one dummy leaf there. Discard the
at most one selected path using that leaf. Thus (2) loses at most
one link. If the exception lies on a chosen cycle, only the estimate
of incidence demand $|W|$ loses one, since this corner need not have
an unused edge.

If the cycles were chosen greedily shortest-first, a path of length
$\ell$ between corners on the same cycle of length $M$ gives
$\ell\ge M/2$. Indeed that path and the shorter arc were available
at removal and together make a simple cycle. In particular the
length-four packing has no same-cycle links for girth at least nine.

## Controlling the omissions in the cubic case

Return to exact cubic degrees. Use all unused edges within $W$.
Each remaining corner corresponds to a unique leaf in one augmented
tree with $r=a+2$. For each tree of odd $r$ we may omit any **one**
specified leaf. In each tree consider all the remaining leaves,
an even set. Select the edges of the tree with an odd number of
these leaves on one side, equivalently on both sides. Every internal
vertex has even selected degree by parity, hence zero or two by
cubicity. The selected leaves have degree one, and omitted leaves
degree zero. Thus the selected edges form vertex-disjoint paths
pairing all required leaves. In each component the path count is
$\lfloor(a+2)/2\rfloor\ge a/2$. The sum of the lengths of all links
is at most their number plus $f$, hence at most three times their
number.

Partition $W$ into prescribed sets of size at most three, for example
consecutive triples and a possible shorter group on each chosen cycle.
Match every odd tree to a different group containing a corner of that
tree. Hall's condition holds since any $j$ such trees occupy at least
$3j$ distinct corners. Omit one leaf in its assigned group. This gives
one simultaneous selection with at most one omission per group.
No length-four bound on these particular paths is asserted.

These statements concern attachment and independent routing. A ring
with the right arc differences is still needed to conclude Erdős 64
in general. The [flow and return argument](../scales/FLOW.md) supplies
a different way to use paths through the complement while allowing
larger cycles in that complement.
