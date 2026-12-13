# Complementary exchanges on a longest even cycle

Let $J$ be a finite simple 3-vertex-connected graph. Take $H=J$
or $H=J-e$ for one edge $e$ and suppose $H$ has no cycle of
length four or eight. Let $C$ be a longest even cycle in $H$,
of length $D$, and $Z$ any one component of $H-V(C)$. Its
contacts are the distinct vertices of $C$ adjacent to $Z$.
Use the [local conventions](LOCAL.md), with the span on
$C$ taken as the length of a shortest arc containing all
attachments. Choose any spanning tree of $Z$ and adjoin
one leaf copy per contact by one selected edge to $Z$.
Let $\Delta$ bound the maximum degree of this augmented tree.

**Theorem.** Let $a\ge5$ be an integer, $D\ge40a$, and
open the cycle order at any edge. One can mark at most
$$
                          4a+7+3\Delta
$$
vertices, or at most $2a+3+3\Delta$ for $H=J$, with the
following property. Take any unmarked interval $I$ of
$20a$ edges in this order. Suppose every position at least
$a$ along $I$ from both ends attaches either to $Z$ or
to another bridge of span at most $a$.

Use just $I$ and bridges other than $Z$ with span at most
$a$ and all attachments in $I$. The savings from $20a$
of simple paths between the ends of $I$ are nonnegative,
include zero and have gcd one or two. Choices are independent
between vertex-disjoint intervals. Neither the length nor
the number of attachments of $Z$ is bounded in this statement.

## Separating close contacts

Take any family of pairwise vertex-disjoint intervals of one
or two edges whose endpoints are contacts of $Z$. For each
interval the tree path between the corresponding leaves gives
a detour of length at least two. For a two-edge interval the
detour cannot have length two by four-cycle exclusion. Thus
each detour would lengthen the cycle, so it has parity
opposite to the length of its interval.

Any two such tree paths must intersect. Otherwise making
both replacements gives a longer simple even cycle. The paths
therefore all have a common vertex $v$ of $Z$. For example,
root the tree and take the deepest among the vertices nearest
the root on the respective paths. On each path meeting the
one that supplied this vertex, the route from its own nearest
vertex to an intersection passes through the chosen vertex.
For a single interval choose any internal vertex of its tree
path, and the empty family needs no argument.

We claim the starting leaves of the intervals lie in
**different** branches of the tree minus $v$. Suppose two
intervals have endpoints $i<j<k<l$ and the leaves of $i,k$
lie in one branch. The leaves of $j,l$ lie outside that
branch. Then the tree paths $i$ to $k$ and $j$ to $l$ are
disjoint. Their total length has the same parity as that
of the original two tree paths, by the bipartition of
the tree. Remove both short arcs $[i,j],[k,l]$ and use
these two new paths. This gives a single simple even cycle.
Indeed traverse $i$ to $k$, back along the cycle to $j$,
through the tree to $l$ and forward on the cycle to $i$.

The new paths add at least four edges, and the removed
arcs cost at most four. A strict gain is impossible.
Equality requires all four lengths to be two. But the
two new paths together with the two removed arcs would
then give an eight-cycle. This proves the claim. Reversing
the order gives the same conclusion about ending leaves.

In particular there are at most $\Delta$ intervals in the
family. Fix a maximal disjoint family and mark all its
vertices, at cost at most $3\Delta$. No unmarked interval
has two contacts of $Z$ at distance one or two within it.

## The other marks

Mark the first and last $a+1$ positions to handle short
bridges crossing the opening. Any bridge of span at most
$a$ touching an unmarked position now has attachment indices
in a linear interval of length at most $a$.

In the deleted-edge case mark every endpoint of $e$ on $C$.
For each endpoint off $C$ in a component of span at most
$a$, mark all its attachments, costing at most $2(a+1)$
additional positions in total. As a result **every** exterior
component used in any of our unmarked intervals has all
its original incidences in $J$ retained in $H$. It has
at least three attachments by 3-connectivity. The same
degree and connectivity reasoning inside such a component
is available as in the path case.

Finally consider every interval of $20a$ edges admitting a
simple path longer than $20a$ between its ends, using only
the specified bridges and the interval itself. Such a path
must change parity. Two disjoint such intervals cannot exist,
as their independent choices would lengthen the even cycle.
These intervals meet pairwise in the linear order, so one
more marked vertex hits them all. This gives the stated
costs.

## Applying the local proof

For the interval $I$ in the theorem every bridge in the
hypothesis other than $Z$ of span at most $a$ touching the
inner positions has all its attachments in $I$, by the
opening marks. All traversals under consideration have length
at most $20a$ by the last mark. In particular every detour
through these available bridges has length at most its
spacing, since a longer one would already lengthen the
whole segment. Positions with no available bridge in the
inner range are spaced at least three apart by the close
contact marks.

These are the maximality and spacing inputs of the
[local proof](LOCAL.md#starting-and-ending-positions).
Its two uses of connectivity concern only available
components. Inside such a component every vertex still has
degree at least three, and the absence of any attachment
from a nontrivial side beyond a cut edge would separate it
in $J$ as well, since the component avoids the deleted edge.
All the local arguments therefore apply, giving the theorem.

## A single high vertex when the close intervals are numerous

The exceptional configuration has an extra restriction.
For **any fixed family of at least five disjoint close
intervals as above**, there is a single vertex $v$ in $Z$
which every detour in $Z$ between the ends of each such
interval must use. Each component of $Z-v$ is adjacent to
at most one start and at most one end of these intervals.

Indeed the common vertex of any three of the tree paths
is unique. Each branch at $v$ contains at most one start
and at most one end, so at most two of the paths can
enter that branch. Changing one leaf attachment leaves
at least three paths unchanged. A single exchange of a
spanning tree edge of $Z$ also leaves at least three
unchanged. Removing the old edge detaches a subtree away
from $v$ lying in one branch, containing at most two
of the selected leaves. Paths with both ends on the $v$
side remain unchanged. Thus these operations preserve $v$.
They connect all choices of spanning tree and attachment
edges, since adding a target tree edge permits removing a
non-target edge on the resulting cycle.

Any particular detour with interior in $Z$ can be included
in some such choice, by extending its interior path to a
spanning tree. This proves the mandatory use of $v$. Likewise
no two starts or two ends have a path avoiding $v$ with
interior in $Z$, since this would put them in one branch
of some augmented tree.
