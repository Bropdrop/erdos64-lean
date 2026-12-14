# Planar graphs with unbounded degrees

Use property (P) of [the planar application](CLASSES.md). Disjoint
paths with minimum length tending to infinity must cover a vanishing
fraction of the vertices.

**Theorem.** Let $G$ range over a sequence of finite simple planar
dyadic-free graphs of order $n$ tending to infinity. Suppose adding
$o(n)$ edges makes each $G$ 3-connected. Then (P) holds without a
degree bound. The completion need not be planar or dyadic-free.

In particular [the three-cut conclusion](CLASSES.md) now applies to
arbitrary 3-connected planar graphs with no simple dyadic cycle,
even when $o(n)$ edges have to be removed to avoid those cycles.
For every fixed $s\ge2$, sufficiently large 3-connected planar
graphs in which each three-cut has a component of order below $s$
therefore contain a simple dyadic cycle. The application below also
works for a planar region whose three ports are not on one face.

## Reducing to a count of small sides

Apply the [path theorem with exceptional vertices](../speed/HUBS.md).
Planar graphs have average degree below six and are uniformly
hyperfinite for vertex deletions by the planar separator theorem
of [Lipton and Tarjan](https://doi.org/10.1137/0136016).
Indeed recursively deleting $O(\sqrt m)$ vertices at pieces of order
$m$ until all pieces have order at most $L$ costs $O(n/\sqrt L)$.
Charge each vertex $O(1/\sqrt m)$ at every split of its containing
piece and sum the geometric series along the decreasing sizes.

For clarity, the needed local count is proved here. For any set
$Y$ of $o(n)$ vertices write $R=G-Y$. Suppose degrees of $R$ are
uniformly integrable, meaning that the degree sum above cutoff $d$,
divided by $n$, tends to zero as $d$ tends to infinity, taking the
upper limit along the sequence first. Such a deletion can be arranged
along a subsequence by the [degree truncation argument](../../boundary042/ordered/LIMIT.md#degree-truncation-and-local-limits).
For each fixed $b$ only $o(n)$ vertices of $R$ belong to connected
sets $U$ of size at most $b$ with at most one external neighbor in
$R$. In fact we first bound the number of disjoint witnesses with
their external neighbors, for arbitrary $Y$.

Let $J$ be a 3-connected completion with $q=o(n)$ added edges. Choose
a maximal collection of the sets $U$ with their closed neighborhoods
in $R$ pairwise disjoint. At most $2q$ chosen sets contain an endpoint
of an added edge. Disregard them, so that all incidences of each
remaining $U$ agree in $G$ and $J$. Each has at least three distinct
external neighbors in $J$. The number with at least three contacts
in $Y$ is at most $2|Y|$. Contract each such $U$ to one vertex and
keep just its contacts to $Y$, suppressing parallel edges. The resulting
simple bipartite planar graph with $k$ contracted vertices has at least
$3k$ edges and at most $2(k+|Y|)$.

It remains to count the sets with exactly two contacts $x,y$ in $Y$
and a single external neighbor $v$ in $R$. The distinct pairs $xy$
form a simple planar graph on $Y$, by contracting one representative
path per pair. Thus there are at most $3|Y|$ pairs.

## When the completion is planar

At most two chosen sets have the same pair $x,y$. Indeed $J-x-y$
is connected. Delete all the chosen sets for this particular pair.
The nonempty remainder stays connected because each deleted set
could be entered or left only through its one neighbor $v$, which
was retained. Contract the remainder to a third vertex. Together
with $x,y$ and three contracted sets this would give a $K_{3,3}$
minor if there were at least three. This settles the count for
planar completions.

## Allowing nonplanar added edges

For each remaining chosen set contract it to one vertex $z$ in $G$
and keep just one edge each to $x,y,v$. These are all its neighbors,
and no added edge has an endpoint in the contracted set. In the plane
drawing, use the two-edge paths $xzy$ as edges of a plane multigraph
$M$ on $Y$. Include all vertices of $Y$ and all endpoints of added
edges as marked points. There are at most $|Y|+2q$ such points,
including the vertices of $M$. Endpoints not in $Y$ lie off the
drawn multigraph. Temporarily ignore all other vertices and edges.

A face bounded by two distinct parallel edges and containing no marked
point in its interior cannot receive the edge $zv$ from either boundary
edge. To see this, the two paths form a Jordan curve. In $J-x-y$,
after the same contractions, vertices strictly inside cannot reach
vertices strictly outside except via the two boundary vertices of
type $z$. Indeed the original edges are plane and no added edge
has an endpoint in the open face. Both $z$ vertices have only one
remaining neighbor each, so neither can be used to pass through.
If $zv$ entered the face, $v$ would lie strictly inside. With a vertex
strictly outside this contradicts connectivity. If there is no vertex
strictly outside, a third parallel edge is impossible. We can therefore
omit all pairs of multiplicity at most two at the outset of this
multigraph argument, at a cost of at most $6|Y|$ sets.

For the count, insert all marked points as vertices if necessary
and connect the components of the resulting plane multigraph by
auxiliary bridges drawn in faces. This is always possible by joining
distinct boundary components of the same face until the drawing is
connected. These bridges need avoid only the multigraph and marked
points. They are used solely for counting and have no endpoint in
the interior of an edge $xzy$. Assume some pair of multiplicity at
least three survives, since otherwise we are done. Every face of
the augmented multigraph then has boundary length at least two,
and a face of length two consists of two distinct parallel original
edges. Indeed a bridge traversed twice alone as the whole boundary
would require both its ends to have degree one. Such a digon has no
marked point in its interior and is bounded by an actual Jordan
curve of the original drawing. On the side of each $xzy$ where
$zv$ starts, the incident face must therefore have length at least
three, whatever auxiliary bridges were drawn elsewhere. By Euler's
formula the sum of face lengths minus two per face equals $2p-4$
where $p\le |Y|+2q$ is the number of vertices. Each length at least
three is at most three times its excess over two. Thus there are
at most $6p$ original edges, as required.

Thus the maximal collection has size $O(|Y|+q)$. Every other witness
meets its closed neighborhoods within distance one, by maximality.
All vertices in witnesses are within distance $b+1$ in $R$ of the
chosen closed neighborhoods. These start with $o(n)$ vertices and
each fixed enlargement still has size $o(n)$ by uniform integrability.
This proves the local count. Together with hyperfiniteness and degree
truncation it gives the hypotheses of the path theorem, as in
[the local limit argument](../../boundary042/ordered/LIMIT.md).
This proves (P).

## The three-port region has bounded order if planar

Consider the actual [minimal region $F$](../../boundary041/repairs/CORE.md)
from the one-deficit reduction. If $F$ is planar its order is bounded
by an absolute constant, without requiring planarity of any larger
graph. The bound here is non-effective.

Indeed $F$ is 2-connected since adding a center joined to the three
ports gives a 3-connected graph. By [Sanders's Tutte path theorem](CLASSES.md#recursive-use-of-tutte-paths)
prescribe two ports as endpoints and an edge from the third port to
one of its neighbors. The three ports are independent, so this path
has order $p\ge4$. Each component $U$ left by deleting the path
has at most three external neighbors and contains no port. It has
at least three external neighbors by 3-connectivity after adding
the center. Retain $U$ together with those external neighbors having
at least two neighbors in $U$. The induced subgraph of $F$ has
total deficit from degree three at most three. Each omitted neighbor
costs at most one incidence, each retained one at most one deficit,
and all vertices of $U$ had degree at least three. At least one path
vertex was omitted. By the proper-subgraph condition of the minimal
region this forces $|U|\le3$. Contracting the components gives at most
$2p$ of them by the bipartite planar edge bound. Thus $|F|\le7p$.

If orders were unbounded, take these planar dyadic-free graphs $F$
with an isolated center adjoined. Three added edges give the required
3-connectivity. The displayed paths violate (P), proving the claim.
No cycle is inferred from a walk using a new center edge.

## An application inside any planar graph

There are absolute $M,W$ with the following property. Any
nonempty finite simple planar graph of minimum degree three
either has a simple dyadic cycle of length at most $W$, or
contains a subgraph $F$ of order between four and $M$ of
total deficit three. In the second case every proper
vertex subset of $F$ of order at least four induces deficit
at least four, and all three deficient vertices of $F$ have
degree two. In particular the target subgraph is connected.

To see this, minimize order and then edge count among
subgraphs of order at least four and deficit at most three,
starting with the whole graph. Order four would require
at least five edges, giving a four-cycle. At larger orders,
a leaf or an isolated vertex could be deleted. For deficit
one or two, deleting any degree-two vertex raises the
deficit by at most one, still allowed. At deficit zero
there is a cubic vertex by edge minimality, and deleting
it is allowed. Hence we have exactly three degree-two
vertices. Every nonempty subgraph has deficit at least
three, since this also holds on at most three vertices
by simplicity. Thus $F$ is connected. The [completion
proof](../../boundary041/powers/SELECTION.md#the-completion-is-automatic)
uses just this last lower bound and gives 3-connectivity
on adjoining the center. At orders at least six, adjacent
ports could be deleted together, losing just two further
incidences and retaining deficit at most three, impossible.

Now at orders at least six apply the preceding Tutte path
argument in $F$ itself. Adjoin the isolated center and
apply the [uniform cutoff](SHORT.md) at coverage $1/8$
whenever the order is sufficiently large. Indeed
$p\ge |F|/7$ eventually meets the coverage and length
requirements, and the three added edges suffice. A
witness in the graph with the isolated center already
lies in $F$. Increasing $W$ to at least four and $M$ to
cover the remaining orders proves the assertion.
Finding a small region of deficit three does not settle
the lengths of its paths together with exterior returns.
