# Small cuts in a typical large piece

Use either of these finite dyadic-free graphs $G$ of order
$n$.

1. The [selected graph of packet 039](../../boundary039/pairs/REDUCTION.md)
   with arbitrary degrees. The [larger selection](../../boundary041/powers/SELECTION.md)
   also works.
2. A 2-connected graph of minimum degree at least three
   with a fixed maximum degree bound $\Delta$.

Take a sequence with $n\to\infty$. We will sample a uniform
vertex after discarding $o(n)$ vertices. We may start with
**any prescribed** $o(n)$ vertices to discard. A ball means
the entire graph induced by the vertices within its radius.

**Lemma.** We can pass to a subsequence and discard a total
of $o(n)$ vertices so the random rooted graphs converge on
all fixed-radius balls to a connected infinite locally finite
graph with at most two ends, almost surely. There is no
nonempty finite set with fewer than two external neighbors
in the limit. In the bounded-degree case, if adding $o(n)$
edges makes the finite graphs 3-connected, the limit has
no nonempty finite set with fewer than **three** external
neighbors. These conclusions also hold with a vertex-disjoint
collection of connected subgraphs of fixed bounded order marked in
advance, retaining all intact members.

The external neighbors of a set are the vertices outside
it having a neighbor inside. Two infinite simple rays
represent the same end if their tails are in the same
component after every finite deletion.

## Degree truncation and local limits

The sum of degrees is $O(n)$, directly in case 2 and by
the [average degree bound](../../boundary041/recursive/UNIVERSAL.md#relation-to-earlier-results)
in general. In case 1 take a subsequence on which for each
$d$ the fractions of vertices of degree $d$ tend to $p_d$.
Then $\sum d p_d<\infty$ by bounding finite partial sums.
Choose thresholds $M_n$ tending to infinity so slowly
that the sum up to $M_n$ of $d$ times the absolute
errors in these fractions tends to zero. This is possible
by convergence at each fixed finite cutoff. Remove all
vertices of degree above $M_n$, at cost $o(n)$. Include
the completion terminals and, in the larger selection,
the protected set $\Sigma$. Pad the discarded set to at
least four vertices. Denote the full discarded set by
$Y$ and the remaining induced graph by $F$.

The degrees in $F$ are uniformly integrable along the
sequence. Indeed for any fixed cutoff $D$ the upper
limit of the sum of degrees above $D$, divided by $n$,
is at most $\sum_{d>D}d p_d$ in case 1 and vanishes
for $D>\Delta$ in case 2. Consequently the incident edge
count of any $o(n)$ vertices of $F$ is $o(n)$, by counting
at most $D$ edges per vertex below the cutoff and using
the tail bound above it. So every fixed-radius neighborhood
of $o(n)$ vertices in $F$ still has order $o(n)$.

For each fixed $r$ the orders of balls of radius $r$ about
a uniform vertex of $F$ are tight. Otherwise along some
subsequence a positive fraction of vertices could reach
vertices of degree tending to infinity within radius $r$,
contradicting the preceding neighborhood estimate. This
uses the elementary bound on ball sizes when all encountered
degrees are bounded. There are finitely many rooted ball
types at each bounded size, including any marks from a
finite alphabet on vertices and edges. For disjoint connected
subgraphs we mark their vertices and their internal chosen
edges so that their marked-edge components identify them.

Pass to a diagonal subsequence with all type probabilities
convergent. Tightness makes the limits sum to one and gives
consistent restrictions as in [the layer argument](../../boundary041/corridor/LIMIT.md#sampling-the-layers).
A random nested sequence of balls defines the rooted
connected locally finite limit $H$. Finite witnesses
to a forbidden cycle would already occur in $F$, so $H$
is dyadic-free.

## No small finite sides

For each fixed $b$ only $o(n)$ vertices of $F$ can belong
to connected sets of order at most $b$ with at most one
external neighbor in $F$. In case 2 such a set must meet
the neighbors of $Y$, since $G$ is 2-connected and $n>b+1$.
When adding $o(n)$ edges gives 3-connectivity, the same
argument in bounded degree handles sets with at most
two external neighbors. Include as exceptional the $o(n)$
endpoints of added edges as well as the original neighbors
of $Y$. Take the radius-$b$ neighborhood of these exceptional
vertices in $F$.

In case 1 each component of $F$ has at least one vertex
and the number of components is $O(|Y|)$ by the
[component count](../../boundary039/pairs/REDUCTION.md#which-scale-survives)
or its larger-selection version. This handles sets with
no external neighbor. For the remaining sets $U$ let $v$
be their only external neighbor in $F$. Choose an
inclusion-maximal family with the $U\cup\{v\}$ pairwise
disjoint. Each $U$ is an entire component after deleting
$Y\cup\{v\}$ in $G$. The [private-position theorem for an arbitrary set](../../boundary040/expansion/PENDANT.md#a-deleted-set-in-place-of-a-path)
or [its larger-selection version](../../boundary041/powers/SELECTION.md#an-arbitrary-set-of-deleted-vertices)
gives a simple path of power length at least two with
distinct ends in $Y$ and interior in $U\cup\{v\}$. Its
length is at most $b+2$. At each length the end pairs
form a simple dyadic-free graph by [uniform lifting](../../../Erdos64/BoundaryLift.lean),
since repeated pairs would give a dyadic cycle too.
Thus the family has order $O_b(|Y|)$ by the same average
degree bound. By maximality all other sets are in the
radius-$(b+1)$ neighborhood in $F$ of these chosen sets
and their $v$ vertices, of total order $o(n)$.

The assertions transfer to the limit at the root by
inspecting radius $b+1$. They hold throughout $H$, since
any fixed-radius neighborhood of those exceptional vertices
also has vanishing fraction, and we can take all integer
radii and sizes. A disconnected witness set could be replaced
by any of its components. In particular $H$ is infinite.

## Three infinite branches have zero probability

The families in the statement are uniformly hyperfinite
by [the splitting proof](../../boundary041/recursive/README.md).
For the larger selection the same argument uses its
arbitrary-set path conclusion in [the common charge](../../boundary041/recursive/BATCH.md#a-common-charge-for-flags),
forbidding all of $\Sigma$ instead of just the two terminals.
All other inputs are unchanged. Restricting a splitting to $F$
can only decrease component sizes. Thus for each $\delta>0$
one can delete at most $\delta n$ vertices of $F$ leaving
components of order at most a fixed $s$. Moreover the cost
in incident edges and in vertices within any prescribed
fixed radius of the deleted set can be made arbitrarily
small compared with $n$ by first choosing $\delta$ small.
This follows by the same uniform integrability argument,
or by contradiction along a sequence with $\delta\to0$.

Suppose with positive probability deleting the radius-$r$
ball around the root of $H$ gives three infinite components.
If there are three ends with positive probability this
happens for some $r$, by enclosing a separating set and
using local finiteness. Fix $p>0$ and $B$ so that with
probability greater than $2p$ this occurs and the radius-$2r$
ball has at most $B$ vertices.

Choose the splitting so that in $F$ fewer than $pn/2$
vertices are within radius $r$ of the deleted set and it
has fewer than $pn/(3B)$ incident edges for all large $n$.
Now $s$ is fixed. In $F$ at least $pn$ centers have
radius-$2r$ ball size at most $B$ and the following local
property. Inside radius $r+s+2$, deletion of the radius-$r$
ball leaves three distinct components each touching that
ball and reaching distance $r+s+1$. This is a ball event
satisfied in the limit whenever the three infinite components
exist. Greedily keep centers away from the deletion whose
radius-$r$ balls are disjoint. At least $pn/(2B)$ are kept,
since choosing one eliminates at most $B$ candidates.

Consider a remaining component $A$ of the splitting. Each
kept ball inside it separates at least three of its external
neighbors from one another in the graph on $A$ and its
external neighbors. Indeed this graph lies within the
tested radius, since $A$ has at most $s$ vertices. The
three arms must each have left $A$ and their first exits
are distinct and remain separated there. Contract all
kept balls of $A$ separately. The other contractions
cannot reconnect the sides of a deleted ball since the
balls are connected and disjoint. In a tree connecting
all external neighbors pruned to have leaves only there,
each contracted vertex is required and has degree at
least three. Hence there are at most as many kept balls
as external neighbors, by the tree degree sum. Summing
over $A$ bounds the number kept by the incident edge
count of the deleted set. This contradicts the choices
of $p,B$. The end assertion follows.
