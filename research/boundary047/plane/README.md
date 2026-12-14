# Removing the mixed triangles at the price of marked edges

Use $P=\{4,8,16,32,64\}$, or a larger set of powers of two.
The [irregular reduction](../../boundary046/irregular/README.md)
applies to every nonempty finite simple graph with total
degree deficit $D=\sum_x(3-\deg(x))_+$ at most two that
avoids simple cycles of lengths in $P$. The following is a
further reduction, also preserving planarity when the starting
graph is plane with all deficient vertices on one face.
In particular no restriction on triangles at high vertices
is imposed. It yields a triangle-free core **even at the
vertices of unbounded degree**.

## The resulting graph

There is a finite simple 3-connected graph $R$ with a root
$v$ of degree three. Write $L=R-v$. Then

* $R$ is triangle-free and every three-edge cut isolates one
  vertex. The neighbors of $v$ all have degree three in $R$.
* $D(L)=3$, and $D(L[S])\ge4$ whenever
  $2\le |S|<|V(L)|$.
* The vertices of $L$ are divided into sites and hubs.
  The hubs are independent, and have degrees at least three
  in $R$. They include all vertices of degree above three.
  Every site has degree three in $R$ and a type from
  $1,3,7,15$. All three neighbors of $v$ are sites.
* Some edges of $L$ are marked. These either join a hub
  and a site or two sites. For bookkeeping subdivide each
  marked site-to-site edge by a **suppressed hub** and mark
  both halves. In this auxiliary graph every mark joins
  a site to a hub. At a site a mark specifies one port
  of its piece. Type 1 has no mark, type 3 at most one.
  The other types have at most three marks. Each hub of
  degree three has at least one marked edge.

The new omission tests appear below. On a facial cycle of
the plane core avoiding $v$ the rule is particularly simple.
Sum the same site intervals as in packet 046, including a
singleton for each actual hub, and subtract the number of
marked edges of the cycle from **both** endpoints, counting
each marked edge once before subdivision. The whole resulting
interval is realized by simple cycles in the original graph,
so it misses $P$. On general cycles the lower endpoint rule
is the same and the upper endpoint has an explicit correction.

## Maximal pieces allowing several high ports

Start with the actual three-port subgraph $F$ in the
[irregular reduction](../../boundary046/irregular/README.md#minimality-outside-the-four-pieces).
Thus $D(F)=3$, with three distinct degree-two ports, and
every nonempty induced subgraph has deficit at least three.
Every proper induced subgraph attaining three is an individual
piece of order $1,3,7$ or $15$, whereas $F$ itself is not
an individual piece. Vertices of degree above three in $F$
are called high. They are independent. The original three
ports are cofacial in the plane case.

Consider all nonempty proper vertex subsets inducing deficit
three in which every high vertex present has degree two in
the induced subgraph. Call these sets admissible. Take **all**
inclusion-maximal admissible sets. Each is an individual
piece and each non-high vertex belongs to at least one by
starting with its singleton. No singleton high vertex is
admissible.

Two different maximal sets can intersect only in one high
vertex, with no incident edge in common. To see this, take
two intersecting sets $A,B$. Use their induced graphs and
write $I=A\cap B$. For the moment take their union as an
edge union, adding no further edges. In this union the only
degrees above three arise at shared high vertices with no
common incident edge, and they are four. Let $p$ count
these vertices, which are isolated in $F[I]$. Summing
degrees gives
$$
           D(\text{edge union})=6-D(F[I])+p .
$$
Indeed both original graphs and their intersection are
subcubic. The left side is at least three. If $p>0$,
the $p$ isolated vertices cost $3p$ and any nonempty
remainder costs at least another three. Hence $p=1$ and
the intersection is exactly that vertex.

If $p=0$, the edge union is subcubic and has deficit
three. It is induced: an extra edge would have to join
two degree-three vertices to avoid reducing the deficit,
making both high in $F$, impossible. If this union
is proper in $F$, it is an individual piece. By the
[ternary tree property](../../boundary046/irregular/README.md#minimality-outside-the-four-pieces)
both $A$ and $B$ are entire nodes of its join tree.
Intersecting nodes are nested. If the union were $F$,
it would be subcubic, so no vertex could be high.
In that case all three ports of $F$ have degree two.
The same argument using deficits at the intersection
and union still gives $D(F[I])=3$. We exclude this
last possibility just below.

In fact in the subcubic case complete $F$ by adjoining
the center $v$ to its ports, obtaining a cubic 3-connected
graph as in the preceding packet. For any nonempty subset
of $F$ its deficit is its cut size in the completion.
Two overlapping nonnested sets $A,B$ of cut size three
cannot have a common exterior vertex, here $v$. For
completeness let $M=A-B$, $N=B-A$, and let $O$ be the
exterior of their union. The cuts of $I$ and $O$ each
have size at least three, and their sum plus twice the
number of $M$–$N$ edges is six. The cuts of $M$ and $N$
give the analogous identity with $I$–$O$ edges. Thus both
diagonal pairs have no edges, and each of the four cuts
has size three. The three edges leaving $A$ now consist
of the $I$–$N$ and $M$–$O$ edges, which occur in equal
numbers by those four cut equations, a contradiction.
This completes the intersection proof.

## The compression

Keep every high vertex as a hub. For each maximal set
replace its non-high vertices by a site $t$. Its ordinary
ports carry their original exterior edges, with an unused
incidence at each original port of $F$. For a singleton
keep all its incidences. For each high port $z$ of the
piece replace the two internal edges there by a single
marked edge $tz$. Thus an original hub of degree $d$
occurring in $k$ maximal sets now has degree $d-k$,
where $2k\le d$. No incidences are ambiguous because
the pieces share no edges. Each site has an actual
nonempty set of non-high vertices.

This operation preserves planarity. The non-high vertices
of a piece induce a connected graph. In a triangle we
remove at most one vertex. In a 7 its three outer ports
are the singleton and one port from each triangle.
Removing any subset still leaves the two surviving
triangle remainders joined directly, and a surviving
singleton connected to them. In a 15 the outer ports
are the top singleton and the singleton in each child 7.
The two linking ports of each child survive and stay
connected by the same reasoning. Thus we may contract
connected sets and discard parallel copies of the
internal links to high ports. In the plane case we can
start with the center drawn to the ports and keep these
three incidences throughout.

Suppress every hub now of degree two. Such a vertex had
$d=4,k=2$ and joins two distinct sites by marked edges.
Replace that path by one marked edge. No hub has smaller
degree. Denote the resulting graph without the center
by $L$. For now allow multiple edges, counting them
individually in degrees. There are no loops. Edges
joining two sites by ordinary incidences arise from
different sets since each piece was induced. We have
$D(L)=3$ by the three unused incidences.

## Why a tight set cannot survive

For any nonempty $W\subseteq V(L)$ take all original
vertices of its selected pieces, **including** their
high ports, together with its selected hubs. Call this
set $W^*$. We have
$$
                   D(F[W^*])\le D(L[W]).                 \tag{1}
$$
We spell out the accounting.

* The deficit at each site in $L[W]$ counts its unused
  or missing incidences. Ordinary ones cover any lost
  ordinary incidences in the original piece. Its internal
  non-high vertices have no extra neighbors in $F$.
* A selected hub in $L$ keeps at least its degree in
  $L[W]$ on expansion. Each marked edge to a selected
  site gives an additional neighbor.
* An unselected hub included by one selected piece has
  at least two neighbors there, so costs at most one,
  paid by the missing marked incidence. If included by
  several selected pieces it already has at least four
  neighbors. The same rule applies at a suppressed hub:
  for one selected end the edge is missing and pays one,
  while for both selected ends it is present and the
  hub has degree four on expansion.

This proves (1). Suppose $W$ is proper and equality holds
with deficit three. Then $W^*$ is proper as well. Indeed
if it contained every vertex of $F$, the only omitted
vertices of $L$ could be hubs. Each such omitted hub
of $W$ would have full degree at least four in $F$ but
would be included by at least one marked incidence, so
the associated charge would be wasted. Thus $F[W^*]$
is an individual piece. For the rest of the argument
assume $|W|\ge2$, so this piece is not a singleton.

Every high vertex in this individual piece is an outer
port. For omitted or suppressed hubs this follows from
the preceding accounting and subcubicity. If a selected
hub has a marked edge to a selected site, it gains at
least one neighbor on expansion. This either saves a
deficit unit or gives degree at least four, both
impossible. A selected hub of degree three within the
expanded piece is also impossible. Every internal vertex
of each of the four pieces belongs to a base triangle,
as seen directly in the join description. A triangle
through a high vertex is admissible, since its two
neighbors there are not high. It belongs to one of
the maximal sets, whose site is necessarily selected
because those two ordinary vertices are in $W^*$.
This gives the forbidden selected marked edge.

There must be a selected site since hubs
are independent. Then $W^*$ is admissible and contains
this site's entire maximal set. Equality with that set
would allow no second site, and any selected hub in
it would have a marked edge to the site. This is
impossible, proving
$$
           2\le |W|<|V(L)|\quad\Longrightarrow\quad
                              D(L[W])\ge4.                \tag{2}
$$
In particular this rules out larger tight sets even when
several high ports of a piece participate in different
contractions.

## Counting the actual lifts

Consider a simple cycle $C$ of $L$ with at least three
vertices. For a visited site of order $n$ let $\ell$ be
the usual lower endpoint for the two incidences used.
These are the intervals **before** allowing for shared
ports.

| Site order | Between two nondistinguished incidences | Using the distinguished incidence |
| --- | --- | --- |
| 1 | $[1,1]$ | $[1,1]$ |
| 3 | $[2,3]$ | $[2,3]$ |
| 7 | $[4,7]$ | $[3,7]$ |
| 15 | $[6,15]$ | $[4,15]$ |

For 7 and 15 the distinguished incidence is at the outer
singleton. At a visited unsuppressed hub use $[1,1]$.
Let $a,b$ be the sums of these lower and upper endpoints
and let $k$ be the number of marked edges of $C$, before
restoring suppressed hubs.

We need the additional fact that in a nonsingleton piece
the whole range $[\ell,n-1]$ is available while avoiding
the **third port**. For a triangle use its direct edge.
In a 7, to avoid the singleton go directly between the
two triangles, giving $[4,6]$. When the omitted port
is on a triangle, go from the singleton directly into
the destination triangle for $[3,4]$, or via the other
triangle for $[5,6]$, using its direct edge. In a 15
avoid the singleton by taking a direct link between
the two children of order seven. Each supplies $[3,7]$,
giving $[6,14]$. Starting instead at the singleton
go directly into the destination child for $[4,8]$,
or via the other child for $[8,14]$. In this latter
route the other child avoids its singleton with
$[4,6]$ and the destination contributes $[3,7]$.
Allowing all three ports gives the original full
intervals by the [join calculation](../../boundary045/branching/FOUR.md#the-complete-calculation-at-a-tetrahedron).

Temporarily reinsert the suppressed hubs along their
edges. Call an unused marked incidence at a visited
site a request at the corresponding hub. For each hub
$z$, let $m_z$ count requests there and put
$$
      \rho=\sum_{z\text{ on the cycle}}m_z+
            \sum_{z\text{ off the cycle}}(m_z-1)_+ .
$$
Then every integer of
$$
                        [a-k,\ b-k-\rho]                 \tag{3}
$$
is the length of a simple cycle in $F$. Indeed each
request concerns the third port of just one visited
piece. Deny all requests at visited hubs and grant
one, if requested, at every unvisited hub. At a denied
request use the interval avoiding that port. This costs
one from the upper endpoint and nothing from the lower.
All choices now assemble independently into a simple
cycle. Pieces meet only at hubs, and a hub on the
cycle is shared exactly as prescribed by its two
incidences there. No other hub is used twice. The links
along ordinary edges are single actual edges, and a
marked incidence identifies the piece endpoint with
the hub. No passage before identification has repeated
vertices. Counting vertices therefore deducts one for
each used marked incidence. A marked site-to-site edge
added a hub and two such incidences, again a net
deduction of one. This proves (3) including simplicity.

## The size and connectivity checks

The graph $L$ has more than one vertex. A single site
would have to account for all of $F$, since each high
vertex is either retained or belongs to a selected
piece, and a high vertex cannot be suppressed using
only one site. A single hub cannot account for the
three original ports. Two vertices are impossible as
well: two sites give an even deficit by degree sum,
and a site with a hub must be joined by at least
three edges, leaving no deficit. Thus (2) on pairs
excludes parallel edges since they give deficit at
most two. A vertex of degree at most one could now
be removed, saving more deficit than it costs, which
contradicts (1). So $L$ is simple with three distinct
degree-two sites. These are the only deficiencies.

If $|V(L)|=3$ it is a triangle of sites. If unmarked,
the original graph $F$ is the cyclic join of their
three pieces and is an individual piece by the join
calculation, impossible. Otherwise every marked edge
is a suppressed link. On the triangle $\rho=0$ since
there is no unused arm toward a hub. For clarity,
the following finite check excludes all possibilities
using only the larger of the two lower endpoints at
each site. Let $n_1\le n_2\le n_3$ be their orders,
and use $\ell(1)=1,\ell(3)=2,\ell(7)=4,\ell(15)=6$.
For one marked edge $n_2\ge3$ is necessary. For
two, $n_1\ge3$ and $n_3\ge7$ are necessary. For
three, $n_1\ge7$ is necessary. The entire test is
reproducible by these few lines.

~~~python
from itertools import combinations_with_replacement
low = {1: 1, 3: 2, 7: 4, 15: 6}
for x, y, z in combinations_with_replacement(low, 3):
    for k, possible in enumerate((y >= 3, x >= 3 and z >= 7, x >= 7), 1):
        if possible:
            assert any(low[x]+low[y]+low[z]-k <= p <= x+y+z-k
                       for p in (4, 8, 16, 32, 64))
~~~

Thus $L$ has order at least four. Complete it by
the root $v$ at its three ports. As in the
[three-port argument](../../boundary046/irregular/README.md#completion-and-contraction),
(1) implies that this graph $R$ is 3-connected, and
the drawing is planar in the plane case. A nontrivial
three-edge cut would give a proper nonsingleton set
away from the root with deficit at most three,
contradicting (2). A triangle away from the root is
likewise impossible by (2). If two ports were adjacent,
deleting both would save two and cost at most two,
also impossible by (2). Thus $R$ is triangle-free.

## Facial lengths

Consider a facial cycle $C$ of plane $R$ avoiding $v$.
It has no chord by 3-connectivity. Hence an unused
marked incidence of a visited site cannot belong to
a visited hub, or to a suppressed hub with another
request. We claim that no exterior hub can have two
neighbors on $C$.

Indeed let $z$ have two such neighbors $x,y$.
They are nonconsecutive by triangle-freeness. Close
the path $xzy$ by an arc through the face, making a
simple closed curve. Each side contains an interior
vertex of an $x$–$y$ arc of $C$. Take the set $X$
strictly on the side away from $v$. With $X$ retain
each of $x,y,z$ having at least two neighbors in
$X$. This gives a subset of $L$ of deficit at most
three: each retained vertex costs at most one, each
omitted vertex loses at most one incidence from $X$.
It is proper, since the other side has a vertex of
$C$ and $C$ avoids $v$. By (2), $X$ must therefore
be a singleton. Its vertex has at least three neighbors
in $\{x,y,z\}$, giving a triangle with $xz$. This
contradiction proves the claim. Consequently $\rho=0$
on every such face and (3) gives the stated facial rule.

The reduction does not say that the intervals on
general cycles have zero correction, or that a
triangle-free core has the required power after
adjusting all its lengths. The new target is to force
a cycle for which the corrected interval (3) meets
$P$.
