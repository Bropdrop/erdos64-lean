# A separator bound and its use with three contacts

Use the notation of the [expansion theorem](README.md). Assume
the realization is dyadic-free. Write $s=\sqrt{\log n}$.

**Theorem.** For all sufficiently large $n$, if
$$
       L\le e^{.05s},\qquad \operatorname{tw}(U)\le e^{.02s},
$$
then
$$
                       \operatorname{tw}(Q)\le n e^{-.02s}.
$$
More generally one can delete $p$ vertices first so that
the bounds on $L$ and $\operatorname{tw}(U)$ hold on what
remains, with the same parameters based on the original $n$.
In this case add $p$ to the conclusion. This allows a small
number of arbitrarily expensive passages or exceptions to
the local conditions. The surviving graph needs only its own
realization, using the surviving incidences.

## Proof

Set $b=\lfloor e^{.06s}\rfloor$. After the initial deletions,
cut the remaining unmarked graph into components of order at
most $b$ by removing a further
$$
                 O(n(1+e^{.02s})\log n/b)
$$
vertices. Indeed, every component of order greater than $b$
has a bag of size at most $1+e^{.02s}$ whose deletion halves
the maximum component order. Assign each vertex to one bag
containing it, weight the decomposition tree accordingly and
take a weighted centroid. Such a node exists by moving toward
a branch of more than half the weight while one exists, never
backtracking. Each remaining graph component uses bags on
only one side of the centroid by the tree decomposition
axioms. Restrict bags to the surviving vertices and recurse.
At each depth fewer than $n/b$ components require a cut, and
the depth is $O(\log n)$.

Now **every** induced subgraph on $m\ge\sqrt n$ remaining
vertices has expansion less than $\delta=e^{-.07s}$ by
case 2 of the theorem. Indeed both $b,L$ are at most
$\exp(.1\sqrt{\log m})$, the unmarked components cannot
grow by restriction and $\exp(-.1\sqrt{\log m})\le\delta$.
Take a nonempty set $A$ of size at most $m/2$ with fewer
than $\delta |A|$ external neighbors $S$. Delete $S$ and
recurse on $A$ and on the other side. At order below $\sqrt n$
use one bag. To combine two decompositions, add $S$ to every
bag of both and connect their trees by an edge. The two
sides are nonempty for large $n$ and there are no edges
between them. Whichever side is followed, the order decreases
by at least $|A|$. Hence the bag sizes are bounded by
$\sqrt n+\delta n$ before restoring deleted vertices.
Restore all earlier deletions in every bag, using an empty
bag first if needed. The resulting maximum bag size is
at most $p+n e^{-.02s}$ for large $n$, as claimed.

## Arbitrary ordering of three-port components

In the [selected region](../../boundary039/pairs/REDUCTION.md)
$K$ or in $H$, take any simple cycle $P$ on at least four
vertices. Keep any collection of components off $P$ avoiding
both ends of the missing edge, each of order at least two
and joined by exactly three edges to three distinct positions
on $P$. Form $Q$ from $P$ by adjoining **one vertex per
component**, adjacent to its three positions. Arbitrarily
many components may use the same position. No matching
or ordering of the triples is required.

Mark all the component vertices. Their regions have the
fixed-port spacing property by the
[passage proof](../../boundary039/pairs/RUN.md#route-choices-at-fixed-ends).
Use the actual three edges, one singleton per cycle position,
and the actual cycle edges. This is a realization. The
unmarked graph is the host cycle, of treewidth at most two.
Thus with $n=|Q|$, for sufficiently large $n$,
$$
 \operatorname{tw}(Q)\le n e^{-.02s}
        +\#\{C:|C|>e^{.05s}\}.
$$
Indeed a region of order $r$ has a spanning tree of diameter
at most $r-1$ and every simple path there has length at most
$r-1$. A smaller bound on the lengths needed for the tree
and the three pairs works as well. For example, if the
sum of the component orders is at most $n e^{.02s}$, the
error term is at most $n e^{-.03s}$.

One may instead take only one pair per component, retaining
any set of different nonconsecutive pairs, as marked edges
on $P$. Price the chosen port paths with both attachment
edges included. In this form the bound is relative to the
order of $P$ alone, with one endpoint deletion per oversized
passage if needed. More generally it applies to any paths
with independent alternatives obeying the model. The
conclusion concerns the actual realizing graph. In $K$
it is a restriction from dyadic exclusion there, even
when the construction of $K$ used a synthetic vertex.

This rules out sufficiently expanding arrangements with
controlled costs. Large components without suitably short
choices, singleton components without changes, and
arrangements having small separators remain potential
obstructions. A bound on the number of available changes
alone does not imply the expansion hypothesis.
