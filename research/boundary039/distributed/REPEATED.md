# When actual paths through one used component must be numerous

Let $P$ be a path or cycle in a finite simple graph $G$,
with $n$ positions. Call bridges long and short at a fixed
integer cutoff $a\ge2$ as in the [packing argument](README.md).
Here any number of disjoint full returns may use the same
long bridge. All interior and endpoint vertices must still
be disjoint. No degree or minimality assumption is needed.

Let $p$ be the maximum number of these full returns. If
$4p+2a+1\le n/4$, there is a set of at most $4p+2a+1$
vertices of $G$ whose deletion leaves two mutually separated
sets, each containing at least $n/5$ positions, for $n\ge20$.
Thus if every such separator has size at least $d$ with
$d\le n/4$, then $p\ge(d-2a-1)/4$. These assertions concern
separators of the actual graph. The component vertices of
the [treewidth test](CUT.md) are unnecessary here.

## A hitting set by a forest argument

We give an elementary form of the packing and covering
principle for paths with ends in a given vertex set.
Keep just the long bridges and $P$'s vertices, deleting all
edges of $P$. Choose a forest of maximum number of leaves
whose components are trees with at least two vertices,
each vertex has degree at most three, the leaves are positions
and all other vertices lie outside $P$. Allow the empty forest.
Write $l$ for its number of leaves.

Its leaves and its vertices of degree three meet every full
return through a long bridge. Otherwise a missed path disjoint
from the forest could be added. If it meets the forest, its
first contact from one end is an internal vertex of degree
two. Attaching the prefix adds a new leaf and makes this
vertex trivalent, again impossible. There are at most $2l$
vertices in the hitting set by the degree sum in each tree.

Every such tree with $q$ leaves supplies $\lfloor q/2\rfloor$
vertex-disjoint paths between leaves. Root at one leaf.
At each vertex other than the root pass at most one unused
leaf path upward. A leaf passes its own vertex. A vertex
receiving two paths joins them through itself and passes
none, keeping the resulting path, and with one it passes
the extended path up. At the root use the root leaf if a
path arrives. This pairs all but at most one leaf and
all retained paths are disjoint since no vertex receives
more than two paths. Each resulting path uses a single long
bridge as its interior has no position.
Thus $p\ge l/3$. More precisely if there are $j$ trees
their total number of degree-three vertices is $l-2j$,
and $p\ge(l-j)/2$. Hence the hitting set has size at most
$2l-2j\le4p$.

## A separator on the positions

After deleting the hitting set every remaining connected
piece of any long exterior component meets at most one
surviving position by an edge. No long chord survives.
Split the linear list of positions into consecutive halves
of sizes $\lfloor n/2\rfloor,\lceil n/2\rceil$. Delete the
first $a$ positions of the second half and, for a cycle,
the first $a$ positions of the first half. No short bridge
can touch both surviving halves because its contacts fit
in a segment of at most $a$ edges. The same holds for
the surviving pieces of long bridges, so no path connects
the halves. The remaining count on each side is at least
$\lfloor n/2\rfloor-4p-2a\ge n/5$ under the displayed
hypothesis. This proves the separator bound.

Finally, take a maximal packing of $k$ returns through
**distinct** long bridges. At most $2k$ members of the
larger packing of size $p$ can meet the $2k$ positions of
this maximal packing. Every other member must use one
of the $k$ used exterior components, since an unused bridge
would extend the packing and a used chord already has both
ends occupied. Thus for $p>2k$ some single component has
at least $(p-2k)/k$ completely vertex-disjoint returns,
all avoiding the designated positions. This localizes the
failure of bridge distinctness to a large collection of
actual disjoint paths in one component.
