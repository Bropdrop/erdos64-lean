# A path through every leaf of a binary family of four-edge cuts

Here a primitive graph is finite, simple, cubic and 3-connected,
and every three-edge cut isolates a vertex. A **shore** is a
vertex set with exactly four edges leaving it, with at least four
vertices on each side. Its four internal ends of outgoing edges
are distinct ports, and the induced graph is 2-connected by the
[boundary argument](README.md). These facts do not require any
cycle exclusion.

Take a rooted family of shores. Each child is strictly contained
in its parent, with the children of each node disjoint. Allow
arbitrary vertices of the parent outside the children, and edges
going directly between children or skipping levels. Assume at
most two children per node. No bound is imposed on the height,
orders, distances or branching proportions.

**Routing theorem.** In the root shore the following both hold.

* For **any** pair of ports, a simple path between them can
  visit every leaf shore.
* Of the three pairings of the four ports, **at least two**
  are realizable by two vertex-disjoint simple paths which
  together visit every leaf shore.

**Dyadic consequence.** For every $\epsilon>0$ there is a finite
$N_\epsilon$ such that, if the root shore has order $n\ge N_\epsilon$
and the family has at least $\epsilon n$ nodes, the root shore
contains a simple cycle of length $2^j$ with $j\ge2$.

In particular the mean number of vertices left per node after
removing its immediate children cannot stay bounded in large
dyadic-free examples. There is no condition on what happens in
the ambient graph outside the root.

## Contraction and routing rules

At the current node contract its exterior to a vertex $t$ and
each of its children to a vertex $a$ or $b$. Keep parallel
edges distinguished and discard loops. Each contracted vertex
has degree four. All other vertices have degree three. Between
any two contracted vertices there are four edge-disjoint paths,
by Menger. Indeed a smaller separating cut would lift to such
a cut in the primitive graph with a nonsingleton on each side.
The same argument works with any disjoint contracted sets of
order at least two, whenever the displayed cut upper bound
is four.

Use the four edges at $t$ as terminal incidences. They label
four distinct ports before contraction, even if they now end
at the same child. Removing $t$ but retaining these incidences
means terminating them at distinct artificial leaves. Eventually
delete the artificial ends and edges.

Argue by induction. At a leaf the first assertion follows by
connectedness. For the second, any split of the four ports
into two pairs admits two vertex-disjoint paths from one
pair to the other by 2-connectivity. Thus no single pairing
can be the only one available, since that pairing does not
cross its own split.

At a child encountered once with two used edges, use its
first routing assertion. At a child with all four edges used,
at least two pairings are available by its second assertion.
In particular a single trail between two terminals through
the prescribed children lifts to a simple path. Indeed, at
each twice-visited child, among the three pairings just one
would join the two ends of the intervening subtrail to each
other. Either of the others keeps one trail, possibly reversing
the middle section. Fix an available such choice, successively
at each twice-visited child. A later reversal keeps previously
fixed unordered pairs. Ordinary vertices cannot repeat since
their degree is three. The paths inside the children are
disjoint and there are no other repetitions after expansion.
Each child's paths together visit all its leaves.

With just one child take the four edge-disjoint paths to it
from $t$ and delete $t$, keeping the incidences. These arms
are disjoint away from the child by degree. Any two of them
give the first assertion, and the two available pairings at
the child give the second.

## A prescribed pair with two children

Take four edge-disjoint paths between $t$ and $a$. Use the
two corresponding to the specified terminals, joining at $a$
to give a trail $P$. If it visits $b$ we are done. Otherwise
it is simple since only $a$ can have degree four on it and
$a$ occurs just once.

In the graph without $t$, with terminal incidences as above,
try to send three edge-disjoint paths from $b$ to $P$, stopped
at first contact. They may end at the same vertex. If possible,
two contacts lie on the same side of $a$ along $P$, allowing
$a$ itself on either side. Replace the section between the
contacts by the two paths through $b$. In case both contacts
are $a$, insert the closed detour at $a$. The result is a
trail through both children.

Otherwise there is a set $S$ containing $b$, missing $P$, with
at most two edges to its complement inside the node. We may
discard all artificial ends in defining $S$, counting just the
edges between actual vertices in this last bound. In the graph
with $t$ restored, at most two more edges cross, since the two
selected incidences lead to $P$. At least four must cross by
lifting. Thus the cut consists of the two unselected edges to
$t$ and two internal links.

On the side containing $a$, send four edge-disjoint paths from
$a$ out by its four available boundary edges, the two selected
incidences and the two links. Formally contract $S$ together with
$t$ and apply the cut argument. On the side containing $b$ do
the same from $b$, using the complementary contraction. Each
boundary edge is used once, and paths stop on crossing it.
Join along both links, counting each link once, ignoring the
two arms from $b$ to unselected incidences. We have a trail
from the first terminal through $a$, then $b$, then $a$ again,
to the second terminal. This proves the first assertion.

## Two pairings with two children

Begin with the four arms from $t$ to $a$, keeping their terminal
incidences. If $b$ occurs on just one arm we can use it there
and keep both choices at $a$. If it occurs on two arms, at
least one available pairing at $b$ joins the two terminal ends
there to the two ends leading toward $a$. This again leaves
four separate arms to $a$, possibly permuted, and hence two
different terminal pairings.

Suppose $b$ misses the arms. Send four edge-disjoint paths from
$b$ to $a$, truncated at their first hits on the arms. These
cannot end at $a$ or $t$, since all four edges there already
belong to the arms. Every hit is at an ordinary vertex, and
all four are distinct by the degree bound. This argument uses
the original graph with $t$ restored. The truncated paths have
disjoint interiors off the arms, again by degree.

If two hits lie on one arm, replace the section between them
by a detour through $b$. Both choices at $a$ remain. Otherwise
there is one hit per arm. For **any** two terminals follow their
arms to the hits and then the truncated paths to $b$, joining
through $b$. Join the remaining two terminals directly through
$a$ on their original arms. This realizes every pairing, using
each child once. All the routings described in this section
expand to disjoint simple paths, completing the induction.

## From paths to a dyadic cycle

Suppose there is a sequence of dyadic-free root shores of order
$n\to\infty$. By the [local path theorem](../local/REDUCTION.md#uniformity-and-applications)
for bounded degree, in each such sequence any $o(n)$ disjoint
paths cover only $o(n)$ vertices. The graph is an induced region
of a 3-connected cubic graph with four exiting edges. The first
routing assertion implies that the number of leaves is $o(n)$,
since their shores are disjoint. The number of binary nodes is
one less than the number of leaves.

The unary nodes form $o(n)$ runs of consecutive parent-child
steps, since a run starts at the root or just after a binary
node. For one run write its shores and the next nonunary node
as $S_0\supsetneq S_1\supsetneq\cdots\supsetneq S_k$.
Send four edge-disjoint paths between the contraction of the
outside of $S_0$ and the contraction of $S_k$, discarding the
two contracted ends. These are at most four vertex-disjoint
paths in the difference, possibly empty or single vertices,
since every internal vertex has degree three.

Each intermediate cut, including both extreme cuts, is crossed
exactly once by each of the four routes, using all four edges.
Consequently some route visits $S_i-S_{i+1}$ at each step.
Otherwise both successive cuts have the same four edges and
there are no edges from the nonempty difference to the rest
of the graph, impossible. The differences for distinct runs
are disjoint. We get $o(n)$ disjoint paths covering at least
the number of unary nodes, so that number is also $o(n)$.
This proves the dyadic consequence by contradiction.

The argument does not address a family with many nodes of
three or more children. For those nodes the availability of
two cut pairings must be justified anew if the routing is to
pass through every child.

## Assemblies with few exits

There is also a bound without a tree assumption. In a primitive
graph take a connected induced region $U$ partitioned into $k$
disjoint shores of mean order at most $M$. Write $r$ for the
number of edges leaving $U$. If the induced graph has no simple
dyadic cycle then
$$
                        |U|\le C_M(1+r)
$$
for a constant depending only on $M$. This includes a partition
of the entire ambient graph and requires no girth bound.

Contract each shore separately. Keep the $r$ outside incidences
at individual new degree-one vertices. At each contracted
vertex choose a pairing realized by two disjoint paths inside
the shore. Following the pairs decomposes the edges into trails
between ends and closed trails. Minimize the number of closed
trails. Whenever a closed trail and another trail share a
contracted vertex, a different available pairing there merges
them. Indeed each uses one pair at that vertex, so either
alternative joins the two trails. Since the contracted graph
is connected, there are no closed trails unless the entire
decomposition is a single closed trail.

Lift using the realizing paths, deleting artificial end edges.
This gives $r/2$ disjoint simple paths when $r>0$, or a simple
cycle when $r=0$, convertible to one path by removing an edge.
Every shore contributes at least four vertices, so the paths
cover at least $4k\ge4|U|/M$ vertices. The same local path
theorem proves the estimate.
