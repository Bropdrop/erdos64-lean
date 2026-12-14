# Exact cost of joining the circuits and a matching exchange

Continue with [the 4-regular multigraph $K$](README.md) and
its specified pairings. The first observation applies to any
such multigraph. The remaining assertions concern a hypothetical
sequence from the construction and every permitted matching
outside its fixed flexible pieces.

## Counting the necessary changes

Take a connected nonempty even subgraph $J$ of $K$ without
isolates. Split each locked vertex of degree four in $J$ into
two degree-two vertices according to its specified pairing,
with **no** edge between them. Let $c(J)$ count the resulting
components.

* The minimum number of closed trails partitioning the edges of
  $J$ with no violation is $c(J)$.
* The minimum number of violations in a single Euler circuit of
  $J$ is $c(J)-1$.

For the first equality each component has an Euler circuit
and any trail respecting the transitions stays in one component.
For the second, altering one transition pairing can reduce the
number of circuits by at most one. In fact changing the two
transitions at one vertex affects at most two circuits in
the decomposition by transitions. Conversely, as long as
more than one component remains, two meet at a split vertex
before the splitting, by connectivity of $J$. Use the other
pairings there to join the two circuits into one. Equivalently
use the edges of a spanning tree on the components, each edge
recording a different locked vertex joining its two sides.
The argument also gives the cost $c(J)-k$ for one tour per
component if $J$ originally has $k$ components.

Thus in the hypothetical sequence, **every** connected even
subgraph meeting a fixed positive fraction of the vertices
needs a positive linear number of violations for one circuit.
Allowing a smaller support and rerouting at every flexible
vertex is already included.

## What happens on the full edge set

Undo the pair contractions in $K$ while keeping the exterior
$t$ and all the flexible shores contracted. Call the graph $G$.
It has ordinary vertices of degree three, matched by $M$,
and vertices of degree four representing $t$ and the flexible
shores. The split graph for $J=K$ is exactly
$$
                              G-M .
$$
It has $c(K)=\Omega(N)$ components, each connected and even.
For **any** choice of $o(N)$ components their total order is
$o(N)$. Indeed one compatible closed trail per selected component
visits their images in $K$, where each vertex has at most two
preimages. Apply the [trail bound](README.md). This also shows
that for any threshold tending to infinity the components above
that threshold have total order $o(N)$.

Form a multigraph $H$ on these components, keeping one edge per
matching edge joining different components. The graph is
4-edge-connected. Lift a cut to $Q$ using the actual shores,
the matched sites and the exterior for $t$. Each side has
at least two sites since a component containing neither $t$
nor a flexible vertex is a cycle of ordinary sites. The cut
size is unchanged.

**Claim.** At least $\Omega(N)$ vertices of $H$ have degree
at least seven. In fact we may additionally bound their
component orders by a fixed constant.

For a component avoiding $t$, restore all its flexible shores.
The induced subgraph of $Q[A]$ on the resulting set is
2-connected. Before restoring shores all links lie on cycles,
as the component is connected and even. Restoring connected
bridgeless shores preserves connectedness and leaves every
link on a cycle. Adding omitted internal edges also preserves
bridgelessness. This gives 2-connectivity by the subcubic
degree bound. Its outgoing edges in $Q$ are precisely the
matching edges to other components.

If only $o(N)$ components had degree above six, discard them
and the one containing $t$. By the total order observation,
and the fixed order bound $L$ on each flexible shore, they
cost $o(m)$ sites inside $A$. There remain $\Omega(m)$ disjoint
2-connected pieces of boundary at most six, missing $o(m)$
sites of $A$. This contradicts the
[unrooted packing bound](../../boundary049/routing/README.md#no-bound-on-the-exterior-when-the-ends-are-free)
since $A$ has boundary four and its expansion is dyadic-free.
Finally large components have small count by the order sum,
proving the strengthened claim.

In particular there must be many interaction vertices where
an argument restricted to at most six matching links could
fail. More generally any $o(N)$ disjoint paths in $H$ meet
only $o(N)$ vertices. Open or split them at the component of
$t$, then use a simple passage within each remaining connected
set of sites and apply (P).

## A simultaneous alternating exchange

Among perfect matchings on the ordinary vertices of $G$ take
$M$ minimizing the number of components of $G-M$. The flexible
vertices and the graph $G$ are fixed throughout this choice.
Label each incidence of $H$ by the ordinary vertex where its
matching edge ends.

**There is no cycle in $H$ on which, at every vertex, the
two labels used are adjacent by an edge of $G-M$.** This
includes cycles of two parallel edges. The vertices of the
cycle are distinct up to the final return.

Indeed, in each component on that cycle select the edge between
the two labels. Together with the cycle's matching edges these
give an alternating simple cycle of $G$. Flip the matching
along it. In the complement each affected component loses
just one edge, so stays connected by evenness. The newly
available edges join all these components into one, contrary
to minimality. This is an obstruction to a simultaneous flip,
independent of the lengths of the intervening passages.

## Multiple visits and a density obstruction

Take any nonempty edge set $B$ of $H$ for which, in each
affected component, its incident labels from $B$ can all be
paired by edges of that component. Write $v(B)$ for the
number of incident vertices in $H$ and $g(B)$ for the girth
of the graph with edge set $B$, counting parallel pairs as
cycles of length two. This girth exists since the graph is
even and nonempty.

**Claim.** One must have
$$
                         |B|\ \ge\ g(B)v(B).
$$
No connectivity assumption after removing the pairing edges
is needed. In particular some affected component has at least
$2g(B)$ incident links from $B$.

Indeed the chosen links and pairing edges form a disjoint
union of alternating cycles in $G$, since all labels are
distinct. Flip on all of them. In every affected old component,
each piece left after deleting the pairing edges contains
at least one end of a deleted edge, by connectivity before
deleting. Thus every new component replacing the affected
ones uses at least one link of $B$. The links used by each
new component form an even subgraph of $B$, by summing the
even degrees of that component over the sites of each old
component. They therefore number at least $g(B)$. As there
must be at least $v(B)$ new components by minimality, this
proves the claim.

For example if every affected component is used at most twice,
all are used exactly twice, and each new component must use
two parallel links. Thus $B$ decomposes into parallel pairs.
Also, in **every** simultaneous exchange some old component
must be disconnected by deleting its pairing edges. Otherwise
the flip would decrease the number of components by the forest
rank of $B$ in $H$.

## Unique perfect matchings on large edge sets

Let $D$ be any nonempty edge set of $H$ partitionable into
two forests. This includes the union of **any two edge-disjoint
spanning trees**, which exist by 4-edge-connectivity and
[tree packing](../../boundary049/routing/README.md#a-quota-calculation).
Form a graph $R_D$ on the actual labels of the ends of edges
in $D$, putting in those matching edges and all nonmatching
edges of $G$ between these labels.

Then **$D$ is the unique perfect matching of $R_D$**. Otherwise
take as $B$ the edges of $D$ absent from a different perfect
matching. The new partners pair their labels inside the old
components. But $|B|\le2v(B)-2$, contradicting the claim.
The same reasoning permits $k$ forests when the graph of
$D$ has girth at least $k$.

By [Kotzig's theorem, in Nenashev, Theorem 1](https://arxiv.org/pdf/1402.0949),
each component of $R_D$ has a bridge belonging to $D$.
Consequently, if $D$ is bridgeless on its incident vertices
in $H$, in some affected old component its incident labels
**do not** induce a connected graph of nonmatching edges.
Indeed otherwise the components of each such local graph
could be treated as one vertex, and every edge of $D$ on a
cycle in $H$ would still have a detour avoiding it in $R_D$.
This applies in particular to every union of two edge-disjoint
spanning trees. Only **edges between the chosen labels** count
in this test. A path between them through unchosen sites does
not supply an edge for the matching exchange.

The matching can have internal edges in a component, and the
two labels needed by a prospective exchange can lie far apart.
The argument does not guarantee the required local adjacencies.

## A five-edge-connected version with a cut test

There is also an exchange test for the **different** quotient in
[the excess bound](../joins/EXCESS.md). Take a spanning 2-factor
$F$ in $Q$ meeting every four-edge cut, as supplied by the
[simultaneous theorem](../joins/ALL.md). Among such factors
minimize the number of cycles. Contract its cycles, drop loops
and keep all remaining matching links. This quotient is
5-edge-connected when it has at least two vertices.

There is again no simple cycle of links with the two labels
at each visit adjacent along the corresponding factor cycle.
The alternating flip merges the old cycles involved into one
new cycle, so the component partition only coarsens. Any cut
met by the old factor is still met by the new one. This
contradicts the constrained minimality. The same test works
away from the exceptional group $z$ if cycles meeting the
exterior are combined there.

For multiple visits, let $B$ be any nonempty set of links
away from $z$ (if present), admitting a pairing by factor
edges as above. If
$|B|<g(B)v(B)$, **some** old factor cycle must lose at least
two edges of a single four-edge cut in the flip. Indeed the
component count strictly decreases by the density argument.
Thus the new factor must miss some four-edge cut. The old
factor crosses it, and any old cycle doing so crosses at least
twice, entirely on deleted edges. In particular the unique
perfect matching test for two forests remains valid if one
restricts the allowed nonmatching edges in each old cycle
so that no two disjoint allowed edges belong to the same
four-edge cut. This last restriction is local to a cycle.
It does not require coordination of choices on different
cycles.
