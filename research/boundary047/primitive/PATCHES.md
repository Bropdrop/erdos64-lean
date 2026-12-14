# Local restrictions in primitive cubic graphs

Let $Q$ be a finite simple 3-connected cubic graph with every
three-edge cut isolating one vertex. No bound on its genus,
order or treewidth is assumed. For any set $U\subseteq V(Q)$
write $b(U)$ for the number of edges with just one end in $U$.

**Local theorem.** There are absolute constants $C,W$ such that if
$Q[U]$ is planar **or** has treewidth at most five, then
$$
 |U|>C b(U) \ \Longrightarrow\
 Q[U]\text{ contains a simple dyadic cycle of length at most } W.
$$
Here dyadic means a power of two at least four. In particular for
$|U|>2C b(U)$ there are at least $|U|/(2W(1+3C))$ vertex-disjoint
such cycles. Indeed delete one witness at a time, losing at most
$W$ vertices and increasing the boundary by at most $3W$ per step.
Both alternatives on $Q[U]$ are hereditary.

The constants are non-effective. We also prove a version of the
planar assertion for the seven regions below.

**Consequence for the all-singleton case.** Suppose $Q$ or $Q-v$
is dyadic-free. For every $\epsilon>0$ and integer $h\ge1$ there are constants $M,N$
such that when $|Q|\ge N$, at least $(1-\epsilon)|Q|$ vertices
belong to a union of disjoint connected induced subgraphs,
each of order at most $M$, **each nonplanar and of treewidth
at least six**. They can all avoid $v$. For this
$h$ we can require every one of them to have order greater than $h$
and $b(U)<|U|/h$. In particular a fixed-radius neighborhood of
almost every vertex must exhibit both obstructions together, with
radius depending on the permitted exceptional fraction.

## What a sequence violating the local theorem would give

A countersequence could be taken with $m=|U|\to\infty$, $b(U)=o(m)$
and the excluded cutoff going to infinity. Indeed the case $b(U)=0$
already follows with a fixed cutoff from the [cubic planar
theorem](../../boundary046/wheel/README.md) or the
[width-five theorem](../tree/README.md). For the latter $Q$ is
triangle-free except possibly $K_4$, since a triangle gives a
three-edge cut. The exceptional graph has a square. With positive
boundary, a growing ratio forces growing order. Pass to one of
the two classes.

We will use just the following property of $F=Q[U]$.

> (P) A packing of $o(m)$ vertex-disjoint simple paths in $F$
> covers $o(m)$ vertices, including paths of order one.

To see this, complete $F$ to a 3-connected graph by adding
$O(b(U))$ edges. On the vertices of $U$ with external neighbors
add a clique if there are at most four, and otherwise the square
of a cyclic ordering. After at most two deletions the surviving
boundary vertices remain connected if any survive. For the square,
only two consecutive deletions can open a gap across which the
next two survivors cannot be joined directly, and there is at
most one such gap. A path in $Q$ between survivors can now be
shortened past every excursion outside $U$.

For planar $F$ use the [uniform path theorem](../../boundary044/planar/SHORT.md).
Among $p=o(m)$ paths with $p>0$, dropping paths shorter in order
than $\sqrt{m/p}$ costs at most $\sqrt{mp}=o(m)$ vertices.
The remaining paths would trigger that theorem at any positive
limiting coverage.

For treewidth at most five we spell out the same increasing-cutoff
argument. The [sequential path proof](../../boundary044/speed/PATHS.md)
requires uniform hyperfiniteness, uniformly integrable degrees and
the $o(m)$-edge completion. Degrees are at most three. A bag of
size at most six splits the graph into components of order at most
half by assigning each vertex to one bag and using a weighted
centroid of the tree. Recursing to order $s$ costs $O(m/s)$
deleted vertices by summing charges of six divided by the current
order along the halving chains. Every simple minor on $a$ vertices
has at most $5a$ edges. Indeed contracting an edge merges intersecting
subtrees in the decomposition and deleting an edge or vertex preserves
the bound. Taking a leaf bag with a vertex absent from its neighbor
after removing redundant leaves gives a vertex of degree at most
five in every nonempty subgraph.

These are sufficient inputs for the increasing-cutoff modification
in [packet 044](../../boundary044/planar/SHORT.md#why-a-fixed-scale-suffices).
Explicitly, the limit with the packed paths marked avoids every
fixed power, so the one-end, speed and repeated-contact arguments
are unchanged. No high-degree deletions are needed. In the
dispersed-contact construction choose the branch probability
using the bound five on edges per vertex of simple minors.
After fixing the common power $P$ and transferring the finite
events, a parallel pair gives a cycle of length $2P$ within
the cutoff. Otherwise one passage per link and the disjoint
branch paths give a simple minor exceeding the edge bound.
This proves (P) also for the width-five sequence.

## Peeling paths across a sequence of separators

Here is a useful elementary implication of (P). Suppose we have
disjoint ordered lists of disjoint vertex sets, called layers.
Vertices in all the lists are distinct. Ignore edges between
different lists and work only on the induced graph of each list.
Assume the total number of connected components is $o(m)$.
Across each division into an initial and a final segment, a set
of at most a fixed $k$ vertices meets **every** path from an
initial to a final vertex. The set can use vertices on either side.

In each current connected component choose a path between a vertex
of its first occupied layer and one of its last, allowing a singleton.
Delete these paths simultaneously. By (P) the loss is $o(m)$,
and there are still only $o(m)$ components by bounded degree.
Repeat $k$ times. Every remaining component lies within one layer.
Indeed if it still crossed a division, all $k$ paths from its
successive ancestors would have met that separator in distinct
vertices, leaving none for a surviving crossing path. Consequently
if any $o(m)$ layers together have order $o(m)$, all the lists
together have order $o(m)$.

We will apply this to a forest of recursive pieces with disjoint
layers, one per node. The forest has $o(m)$ leaves, hence $o(m)$
branching nodes and $o(m)$ maximal runs of one-child nodes.
If any $o(m)$ layers cost $o(m)$ vertices, discard the leaves
and branching layers first. It suffices to apply the preceding
argument to the lists of layers along those runs. We check the
component count and the separators explicitly in each use.

## Width five

Mark every vertex touching an edge out of $U$. There are $o(m)$
marks. Each connected component has a mark since $Q$ is connected
and $U$ is proper. Take a decomposition for each component and
choose one bag per mark containing it. Keep the minimal subtree
spanning the chosen bags, rooted at a chosen bag. There are at
most as many leaves as choices. Contract redundant adjacent bags
before the choices so adjacent bags intersect in at most five
vertices.

Group all hanging branches off this subtree into the bag at which
they attach. In detail, any component of vertices appearing only
off the subtree is confined to one hanging branch. Its neighbors
outside are in the intersection at the attaching tree edge, and
all its vertices have degree three in $F$ since none is marked.
The [local width-five bound](../tree/README.md#local-version)
gives order at most nine. At any retained bag there are at most
$6\cdot3$ such components attached by connectivity and cubicity.
Thus grouping yields a tree decomposition on the retained nodes
with bags of size at most $6+18\cdot9$. Put each vertex in the
layer of its highest bag. A tree edge separates the two sets of
layers by the intersection of the adjacent bags, since every
graph edge is covered and occurrences are connected.

The discarded layers at leaves and branching nodes have bounded
size each. There may be edges between different surviving runs.
For each tree edge separating a run from a discarded node,
also discard all vertices in the intersection of its two bags.
This costs $o(m)$ vertices in total since there are $o(m)$
such edges. Now no edges join different runs. Deleting $o(m)$
vertices left only $o(m)$ components. The peeling argument with
bounded layers applies and gives $m=o(m)$, a contradiction.

## Planar regions of a graph of arbitrary genus

Supplement the boundary marks by any five vertices of $U$, so a
mark-free set misses at least five vertices of $Q$. A connected
mark-free set $D$ with at most three external neighbors in $F$
must be a singleton. Indeed all its neighbors in $Q$ are present.
Absorb each outside neighbor with at least two edges into $D$.
At most one crossing edge per neighbor remains, since each
absorbed vertex has at most one edge left and each other neighbor
has at most one into $D$. At least two vertices stay outside.
Edge connectivity and the hypothesis on three-edge cuts prove
the assertion.

In each connected component $C$ of $F$ recursively process
connected regions $D$, starting with $C$. Their outside neighbors
$S$ within $C$ number at most three, and the exterior $C-D$ is
connected when nonempty. When $|S|\ge2$ complete $S$ to a clique
in $C[D\cup S]$. This graph is planar. For two terminals shorten
an exterior path. For three take a minimal tree in the exterior
spanning them. If its branching vertex is off $S$, reduce the tree
to a star and use a plane star-to-triangle replacement. If one
terminal is the middle of a path through the three, it has exactly
one edge into $D$ by cubicity. Subdivide that edge near this
terminal, use the new point as terminal and the old one as star
center. Delete unused exterior edges, including any superfluous
old terminal edges, and proceed as before. This gives the required
plane graph up to renaming.

Choose a simple path containing $S$ and at least one vertex of
$D$ such that each remaining component attaches at at most three
path vertices. Use [Sanders's Tutte path theorem as in packet
044](../../boundary044/planar/CLASSES.md#recursive-use-of-tutte-paths)
in one 2-connected block, making the prescribed edge outer.
For three terminals take two as endpoints and prescribe an edge
from the third into $D$. For two take them as endpoints and
prescribe an edge from one into $D$. These edges are in the
clique's block because $D$ is connected and all terminals have
a neighbor in it. For one terminal choose a block containing it
and an edge into $D$, and use the terminal as an endpoint. For
no terminals choose any block. A bridge block can simply be used
as an edge and a one-vertex component as a singleton. In the
2-connected case with at most one terminal the two distinct ends
can be chosen in the block and the prescribed edge chosen there.
Parts off the chosen block attach at a single block vertex.
Consequently each component after removing the path has at most
three neighbors on it, including when off-block branches occur.

The path vertices in $D$ form at most four disjoint actual paths
after $S$ is dropped. Recurse on the components of $D$ left by
the path that have order at least two. Their exterior in $C$
is connected, since the path joins what was removed to the old
exterior, with artificial edges only between vertices of that
connected exterior. Thus the induction conditions persist.
Include all remaining singleton components in this node's
layer together with the path vertices in $D$. There are at
most three such singletons per path vertex in $D$, by connectivity
of $D$ and cubicity. By (P), any $o(m)$ layers therefore use
$o(m)$ vertices.

Every child contains a mark by the mark-free assertion. Roots
also contain marks. Hence the disjoint leaves number $o(m)$.
A one-child run from region $D_1$ down to just before region
$D_2$ has union $D_1\setminus D_2$. Every component of this
difference contains a neighbor of $D_2$ since $D_1$ is connected.
There are at most three such components. Across each division the
at most three external neighbors of the next region separate
the layers. Peeling with $k=3$ now gives the same contradiction.

## Allowing substitutions in the planar assertion

Suppose that each site in $U$ is replaced by any one of the
[seven regions](../../boundary046/obstruction/README.md#seven-exact-regions),
with arbitrary incidence assignment, and only edges of $Q[U]$
are used. If $Q[U]$ is planar, the local theorem still holds
with possibly different constants, counting $|U|$ and $b(U)$
in $Q$ and finding cycles in the expansion. Allow an additive
constant in the hypothesis, $|U|>C(1+b(U))$, to bypass small
closed cores. The packing conclusion with $2C(1+b(U))$ follows
by deleting all sites met by each witness.

Indeed if the ratio to $1+b(U)$ diverges and the cutoff tends
to infinity, apply (P) first to the expansion. It has bounded
degrees and order between $m$ and $15m$. It admits the same
linear-cost boundary completion using the exposed ports, since
the full expansion is 3-connected by the [gluing proof](../surface/SEVEN.md#the-completion-of-each-chain).
Planar separators in the carrier, deleting all vertices at
separator sites, give uniform hyperfiniteness. By the [three-edge minor argument](../surface/SEVEN.md#passing-a-minor-through-three-edges)
with no exceptional sites and no shortcuts, the expansion excludes
$K_{3,90000}$ as a minor. Thus it excludes $K_{90003}$ as a minor,
so a constant linear edge bound on its simple minors follows from
[the fixed minor edge bound](../../boundary044/planar/MINORS.md).
This last bound alone is sufficient in the increasing-cutoff
argument above. Each packing of disjoint paths in the carrier
lifts to disjoint paths in the expansion covering at least as
many vertices, by connectivity of each visited site. Hence (P)
holds in the carrier. The planar peeling proof used only (P)
and the structure of $Q$, so applies unchanged.

## Why both obstructions occur together

Use the [uniform splitting theorem](../../boundary041/recursive/README.md)
on a dyadic-free $Q$. In the omitted-vertex case use $Q-v$,
which is 2-connected, with three exceptional vertices of degree
two. Here is the minor change to case 2 of the
[batch proof](../../boundary041/recursive/BATCH.md). Forbid these
three vertices at every unit construction along with the initial
four forbidden vertices. This costs at most three additional
vertices in the $O(m^{2/5})$ allowance. Thus all unflagged vertices
still have the required degrees, and 2-connectivity still forces
an external contact at each outermost cut. The rest of the charge
and recursion are unchanged.

Delete at most $\delta |Q|$ vertices in addition to the optional
$v$ to obtain components of order at most $M(\delta)$.
The sum of their outgoing edge counts in $Q$ is at most
$3(\delta |Q|+1)$. By the local theorem the total order of
components which are planar **or** have width at most five
is at most $3C(\delta |Q|+1)$. To require order greater than $h$
and boundary ratio less than $1/h$, discard also every component
of order at most $h$ or with $|U|\le h b(U)$. For $|Q|>M$ every
component has positive boundary, so that costs at most
$3h(\delta |Q|+1)$. Choose $\delta$ sufficiently small for the
given $\epsilon,h$, then $N$ sufficiently large. This proves the
consequence. All packing statements are about actual subgraphs.
There is no cycle-length inference from a minor.

## Branching at arbitrarily many fixed scales

In fact, fix integers $h,r\ge1$, $d\ge2$ and $0<\epsilon<1$.
One can require each of the bounded subgraphs covering
$(1-\epsilon)|Q|$ vertices to be the root of a **full $d$-ary
tree of height $r$** of such subgraphs. Each child lies in its
parent with all of its neighbors, and siblings have disjoint
closed neighborhoods. At every node the induced graph is
connected, nonplanar, of treewidth at least six, of order above $h$
and has $b(U)<|U|/h$. The order bound can depend on all four
parameters.

Induct on the height, using the preceding consequence at height
zero. Write $n=|Q|$. Obtain disjoint subtrees of the previous
height whose roots have order at most $M_0$ and miss at most
$\epsilon n/8$ vertices. Next take an outer collection missing
at most $\epsilon n/4$ vertices with its size and boundary
parameter raised from $h$ to $H$. Take
$H>100(d+1)M_0^2+ h$. Both conclusions hold in the same graph
for all sufficiently large $n$.

For an outer member $U$, discard any previous root meeting $U$
without its whole closed neighborhood inside $U$. Such a root
contains an inner endpoint of a boundary edge by connectivity.
Thus at most $M_0 b(U)$ vertices of $U$ are lost to this rule.
Summed over the outer collection, the fraction of $n$ lost is
at most $M_0/H$. For the coverage estimate choose $H$ still
larger if necessary so $M_0/H<\epsilon/8$. Consequently the
outer members in which the retained roots cover less than half
have total order at most $\epsilon n/2$. Discard them. In every
remaining member there are at least $|U|/(2M_0)$ retained roots.
Each conflicts by distance at most two with at most $10M_0$
roots counting itself, since the graph is cubic and roots are
disjoint. Greedy selection gives $d$ children with the required
separation. Their descendants are already present.

This supplies many disjoint small subgraphs simultaneously at
different scales. It still allows the separating edge sets to
grow in absolute size. In particular the three-port interval
tables do not automatically apply at these boundaries.
