# Large distances are forced too

Use the [connected four-ray layers](LAYERS.md) in any of
the seven-assignment limits. Write $\delta_i$ for the
intrinsic diameter of the induced graph on layer $L_i$,
measured in unexpanded edges.

**Theorem.** For an absolute $c>0$, in every such exhaustion
$$
                       \delta_i\ge c\,i^{1/3}
$$
infinitely often. In particular large layers of very small
diameter cannot alone account for the [order jumps](LAYERS.md).
We prove this by finding short realizations of **both** paths
of a transition, allowing their pairing to change.

## The cost of a free pairing

In a finite graph of maximum degree three with all component
diameters at most $D\ge1$, suppose there are $k$ disjoint
paths from a set of starts to a set of ends, with distinct
endpoints and no prescribed pairing. For fixed $k$ we can
find them using $O_k(D^k)$ vertices in total.

Use the ordinary network for vertex-disjoint paths. Split
each vertex into an entrance and exit with a unit arc
between, use unit arcs in both directions for each graph
edge (exit to entrance), and use unit arcs from a source
to each allowed entrance and from each allowed exit to
a sink. Start with one path of length at most $D$ in the
graph. After a flow of value $r<k$ using $u$ graph vertices,
take a shortest augmenting path in the residual network,
measuring the number of arcs. There are no internal visits
to the source or sink. In graph components containing no
used vertex this takes $O(D)$ arcs, if used at all.

In any other component, every unused vertex is in a ball
of radius $D$ in the **induced unused graph** centered at
an unused neighbor of a used vertex. Follow a shortest path
to the used set. There are at most $3u$ such centers. A
shortest augmenting path visits at most $O(D)$ split
vertices of any one of these balls. Indeed it passes both
halves of each unused vertex it visits in forward order,
and from its first such entrance to the last such exit
there is an unused forward route of at most $4D+1$ arcs,
via a graph path of length at most $2D$. The portion of
a shortest augmenting path between those points is no
longer. The remaining used vertices account for at most
$2u$ split vertices. Thus the augmentation uses $O(uD)$
arcs. Removing circulations cannot increase the vertex
count. Induction proves the claim.

We will also delete at most a constant $M$ vertices or edges
from a connected graph of diameter $D$ and maximum degree
three. Every remaining component has diameter $O_M(D)$.
For vertex deletion all remaining vertices are covered by
at most $3M$ balls of radius $D$ in the remaining graph,
by the same nearest-point argument. For edge deletion
use the ends of deleted edges. Within a connected component
one can pass between the covering balls by intersections
or edges, using at most the number of balls. The conclusion
also allows attaching a bounded number of pendant leaves.

## A short transition with a genuine increase

Consider a connected group of consecutive layers of diameter
$D$ and order above a fixed threshold. Add four artificial
incoming and four outgoing leaves along its boundary
incidences. The group carries four disjoint paths between
these two leaf sets. By [the passage theorem](README.md)
the group contains a $1$-flexible four-edge shore $A$ of
bounded order. All bounds here are absolute.

There exist two disjoint through paths, with input and
output pairs free, having two realizations of total
expanded cost differing by two and each $O(D^3)$. The
leaves are for incidence bookkeeping only.

First choose two disjoint through paths $P_1,P_2$ avoiding
$A$. At most two of the original four could visit $A$,
since each visiting path needs two exits. By the preceding
bounds choose the new paths to use $O(D^2)$ vertices in
total after deleting $A$. The leaf pairs these paths use
are now fixed, leaving two incoming and two outgoing
leaves unused.

There are four disjoint arms from distinct ports of $A$,
ending on their first hits of
$$
                     P_1\cup P_2\cup
                     \{\text{unused boundary leaves}\},
$$
with interiors outside $A$. To see this, first contract $A$
and send four edge-disjoint paths from the contraction to
the eight boundary leaves. A smaller separating cut would
give a finite set containing $A$ with fewer than four
exits, by putting all leaves outside and restoring the
boundary edges. Truncate on first hit. The interiors are
disjoint by cubicity and the hits on a $P_i$ are distinct,
since only one edge at each nonleaf of $P_i$ does not
belong to that path. A used leaf cannot be the first hit.

We need only **three** arms. Delete $A$ except for its four
ports, retained as separate leaves with just their exit
edges. The component diameter bound still applies. Use the
free-pairing estimate for three starts among these ports,
with the displayed target set, then truncate at first hits.
These arms use $O(D^3)$ vertices. Two of the hits always
permit inserting $A$ in a through path.

* Two on one $P_i$ allow replacing its intervening segment
  and keeping the other path.
* An unused incoming and an unused outgoing leaf allow a
  new through path, keeping either original path.
* An unused leaf and a hit on $P_i$ allow replacing the
  corresponding initial or final segment, keeping the other
  path.

Otherwise the three hits would all lie on distinct paths
among two, or all be unused leaves of just one side, which
also has only two. In every case join the two arms by the
flexible passage in $A$. Their interiors avoid both original
paths, and the latter miss $A$. Hence the result is simple
and disjoint, with the same boundary pairs in both settings.
All other expanded site counts can be fixed, each at most
15. This proves the claimed cost and increase.

## Following these choices outwards

Keep the initial parity correction and fixed pair of
[the layer proof](LAYERS.md#fixed-boundaries-for-a-selected-block).
Partition the remaining layers into equal runs of constant
length $d+10$. Each run has five leading layers, a connected
middle group of $d$ layers, then five trailing layers. Take
$d$ large enough to ensure the bounded flexible shore in
every middle group. The first five layers move the fixed
pair to the required input, the final five restore the
fixed pair. For each move the input and output pairs are
known to admit two disjoint paths by the rail argument.
Choose a shortest realization with these two pairs, allowing
either pairing. Its cost is $O((1+\delta_i)^2)$ by the
free-pairing estimate with the four specified artificial
leaves, applied in that layer. Permuting the two paths
does not affect a subsequent choice or the final closure.

Thus in run $h$ the cost of both through paths in either
setting is at most
$$
              C\big(1+\max_{i\text{ in run }h}\delta_i\big)^3 .
$$
Indeed the diameter of the middle group is at most the
sum of the individual diameters plus $d-1$, by following
one link at each interface. Each run supplies one independent
increment of two. After $h$ complete runs close the pair in
the first layer of the next run using a shortest path there.
Adjust the initial parity as in the layer proof. We have
simple expanded cycles of every length
$$
                        a_h,\ a_h+2,\ldots,a_h+2h
$$
with $a_h$ even and tending to infinity.

At the first $h$ with $a_h\ge P$ for a sufficiently large
power of two $P$, dyadic exclusion gives
$a_h-a_{h-1}>2(h-1)$. The only new costs are in runs
$h,h+1$ and the fixed initial parity correction. Thus some
layer in these runs has diameter at least a constant times
$h^{1/3}$. Its index is $(d+10)h+O(1)$, proving the theorem.

For example, there cannot be arbitrarily long such finite
chains with initial shore order bounded by a fixed constant
and layer diameters at most $f(i)$ for a fixed
$f(i)=o(i^{1/3})$. The finite-prefix extraction in
[the layer proof](LAYERS.md#a-finite-consequence) applies
since bounded degree bounds order for each fixed diameter.
