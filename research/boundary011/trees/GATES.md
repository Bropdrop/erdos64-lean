# What varying every shortest-path parent can change

Take a finite simple graph $G$ and a nonempty root set $W$ meeting
each component, as in the [anchor construction](../../boundary010/heptagon/ANCHORS.md).
Write $a(v)=d_G(v,W)$ and direct each potential parent edge toward
the endpoint with depth one less. Choose one parent at every nonroot.
A route means a directed path of potential parent edges. All its
subpaths are geodesics because each edge changes depth by one.
The statements below allow arbitrary degrees unless specified.

## Exact extremes at one root

Fix a root $r\in W$ and two distinct vertices $x,y$ each admitting
a route to $r$. Allow the root itself as an endpoint, with the empty
route. Use only vertices admitting routes to $r$. We ask where the two
parent paths can first meet as we vary all choices making these
endpoints reach $r$.

For a pair $u,v$ with a route from $u$ to $v$, a **gate** means a
vertex on *every* such route, including $u,v$. The gates occur in
decreasing depth order. They are exactly the singleton levels in
the union of all these routes. Write $s=a(x)+a(y)$.

**Theorem.** The minimum and maximum attainable tree distances are
$$
                     s-2h_+,\qquad s-2h_- ,
$$
where

* $h_+$ is the greatest depth of a vertex reachable from both $x$
  and $y$ by routes and itself admitting a route to $r$,
* $h_-$ is the greatest depth of a vertex that is a gate both for
  $x$ to $r$ and for $y$ to $r$.

In particular these extrema describe all parent choices for this
one pair, with no assumption on whether either root path branches.

At a common reachable vertex $z$ of depth $h_+$, any routes to it
from the two endpoints meet only at $z$ by maximality. Append a
common route to $r$. For the other extreme, let $w$ be the gate at
depth $h_-$. All first meetings have depth at least $h_-$. Attach
a new source with arcs to $x,y$ in the directed graph of routes to
$w$. If $w$ is an endpoint the first meeting is forced there.
Otherwise there are two internally vertex-disjoint source-to-$w$
paths. Indeed a one-vertex separator would belong to every route
from both endpoints to $w$, making it a deeper common gate on their
routes to $r$, impossible. Apply directed vertex Menger. The paths
must use different initial arcs. Append any common route from $w$
to $r$. Both constructions prescribe at most one parent per vertex
and all other choices can be made arbitrarily.

More generally a particular common reachable $z$ can be the first
meeting precisely when the two route families to $z$ have no common
gate strictly above $z$ in depth. The same proof applies. If one
endpoint equals $z$ the condition holds automatically. This gives
a finite test at every depth, including any gaps between the extrema.

## Gate gaps and the dyadic obstruction

Assume $G$ has no cycle of power-of-two length at least four.
Let $g$ be its girth, taking $g=\infty$ in a forest. Put $b$ equal
to the least integer at least $g/2$ that is not a power of two,
or infinity if $g=\infty$. In particular $b\ge3$.

**Gap lemma.** Two consecutive gates in any route interval differ
in depth by one or by a nonpower at least $b$.

Indeed if the difference $d$ is at least two, there is no
one-vertex separator between the gates in their route interval.
Every route between the gates extends to a route between the
original endpoints by the strict depth order. Directed vertex
Menger gives two internally disjoint routes of length $d$, a
simple $2d$-cycle. Conversely any such pair with $d$ dyadic
immediately supplies the desired cycle. In maximum degree three
two nontrivial gaps cannot be consecutive, since at the intervening
gate they would require two incoming and two outgoing edges.

For an ordinary single-root breadth-first search this applies with
arbitrary root. In particular **every pair of vertices at dyadic
distance at least two has an internal vertex on all geodesics**.
Indeed choose one endpoint as root. More strongly every dyadic
subinterval on every geodesic has its own internal gate relative
to its endpoints.

This is precisely the all-parent obstruction to dyadic fundamental
cycles in shortest-path trees. A nontree edge can close an even
fundamental cycle only between successive levels. In a cycle of
length $2d$, the deeper end then has two disjoint ascending routes
of length $d$ to the common ancestor, one starting with the edge.
Conversely two internally disjoint routes of equal length $d\ge2$
can be installed except for the first edge of one route, leaving
it as the closing edge. This works also with several roots, since
the common ancestor admits a continuation to a root. We allow all
shortest-path trees, without restricting to a particular queue rule
for breaking breadth-first ties. For depth-first search, unrestricted
choice of root and neighbor orders can already realize *any* simple
cycle this way, by following all but its last edge first.

**Restriction on all higher meetings.** A possible first meeting
$z$ of depth $h>h_-$ must lie strictly inside a nontrivial gate
gap of at least one of the intervals $x$ to $w$ or $y$ to $w$,
where $w$ is the common gate at $h_-$. Indeed it lies on both
realized routes to $w$, but cannot be mandatory in both. Thus
if both $a(x)-h_-$ and $a(y)-h_-$ are below $b$, the tree
distance is independent of every parent choice at this root.

There is a second, joint restriction. For distinct attainable
depths $i,j$, the corresponding two $x,y$ paths have different
lengths, so their union contains a cycle. It follows that
$$
                      i+j\le s-\lceil g/2\rceil .
$$
When both depths are positive, replace $g$ by the girth $g_0$
of $G-W$, since both paths then avoid $W$. The same conclusion
holds for distinct meeting vertices at the same positive depth,
since the minimum-depth vertex on the resulting path is unique.

## The shallow case of the actual anchor construction

Let $G-W$ have girth greater than $L$. Take any $R$ with $4R\le L$
and endpoints of depth at most $R$. The radii $R,p$ in the
[anchor proof](../../boundary010/heptagon/ANCHORS.md) satisfy this
condition by its constants. Then there is **at most one positive
meeting vertex over all possible roots and parent choices**.
Indeed any two different internal routes in $G-W$ between the
endpoints, each of length at most $2R$, would give a cycle there.

Thus every attainable tree distance for these endpoints is either
$s$, from a meeting at a root, or a single smaller value $s-2h$,
from an exterior meeting. This includes comparison across different
roots. A shorter value is possible precisely when some positive-depth
vertex is reachable from both endpoints, by choosing a deepest one
and appending a common continuation. The value $s$ is possible
precisely when at least one common root has $h_-=0$.

If each root has at most one possible child, the choice between
these two values disappears for nonroot endpoints. This is the
subcubic setting when each root is on a chosen cycle. In that case
a meeting must precede the root. Even the *entire connecting path*
between any such endpoints that can share a tree is then fixed,
however the parents and the common root vary.

In the irregular case, if both values are possible for one fixed
root $r$, then there is a simple cycle through $r$ of length $2d$
with $d\le R$, internally outside $W$. Indeed the nontrivial gap
found above gives a cycle of that length, which would contradict
the exterior girth unless its lower gate is $r$. For a shortest-first
packing, the chosen cycle at $r$ therefore has length at most $2R$.
The competing cycle was available at the time of that choice.
In particular every fixed root on a longer chosen cycle gives a
unique internal distance for any pair that can share its tree.

These are statements about one pair. Distinct pairs can prescribe
incompatible parents. The distance alternatives by themselves cannot
be summed independently along a circuit.

## Sharpness of the gate threshold

For any nonpower $b\ge3$ take a cycle of length $2b$ with opposite
vertices $x,w$. Root at $w$ and let $y$ be a leaf attached to the
vertex immediately after $x$ on one of its two shortest routes.
Both endpoints have depth $b$, with common gate $w$ at depth zero.
The meeting can be at depth $b-1$ or zero, giving tree distances
two and $2b$. Thus the whole possible variation can occur already
at the first nonpower gap, even in maximum degree three. This
local example has degree-one and degree-two vertices.

In contrast, at depths below $b$ the preceding restriction applies
in any graph of girth $2b$ with no dyadic cycle, even without an
upper degree bound. Neither phenomenon alone forces a suitable
circuit.

## Exact possibilities at the first nonpower gap

For the fixed root $r$, suppose
$a(x)-h_-\le b$, $a(y)-h_-\le b$ with $b$ finite and neither
endpoint equal to $w$. Call the penultimate vertex of a route
to $w$ its arm. Distinct routes of one endpoint to $w$ have
disjoint interiors. Indeed a divergence and next reconvergence
give a cycle of twice the intervening depth difference. That
difference must be at least $b$, exhausting the whole route.
In particular an endpoint with multiple choices has budget
exactly $b$, and there is at most one route per arm per endpoint.

Consequently **besides $w$ there is exactly one possible meeting
vertex for each arm available to both endpoints**. For any such
arm the two unique routes using it meet, then coincide to $w$.
Otherwise one could change the suffix on one route while retaining
the arm, contradicting uniqueness. Conversely any meeting strictly
before $w$ uses the same arm for both endpoints. Distinct arms
cannot give the same meeting, since then that meeting would admit
two routes to $w$ of length less than $b$.

In maximum degree three this gives at most two additional meetings
if $w$ is not the root, since one incidence goes toward $r$.
When $r$ is an anchor corner it already uses two cycle edges and
can support at most one arm. With two or more common arms in any
degree, write $h_i$ for their meeting depths **relative to $w$**.
Then for every distinct pair
$$
                 h_i+h_j\le b,\qquad
                 2b-h_i-h_j\text{ is not a power of two}.
$$
Indeed both budgets equal $b$. The two paths joining $x$ to $y$
via these meetings are internally disjoint. An internal intersection
would give two routes from it to $w$ with different arms and length
below $b$. Thus they form a cycle of length $2(2b-h_i-h_j)$.
The bound follows from the definition of $b$.

Three distinct meeting depths are attainable in maximum degree
three with a nonroot common gate. Take $b=5$ and two vertices
$z_1,z_2$. Join them by three internally disjoint paths of
lengths $3,7,7$. Put $w$ on the first at distances one and two
from the respective endpoints. Put $x,y$ on the other paths,
each at distances four and three from the respective endpoints.
Attach a new root by an edge to $w$. The only cycles have lengths
10 and 14. The three possible meetings are $w,z_1,z_2$, with
relative depths $0,1,2$. This is a local sharpness example,
without a minimum degree claim.

## Comparing different roots without summing the wrong depths

Return to $4R\le L$ and depths at most $R$. Suppose the shorter
value $s-2h$ and the value $s$ both occur, possibly at different
roots. Write $P$ for the unique exterior path of the shorter
realization. For **each** depth-zero realization through a root
$r$, let $\alpha,\beta$ be the lengths of common initial segments
with $P$ when walking from $x$ and from $y$ respectively.
Then there is a simple cycle through $r$, otherwise outside $W$,
of exact length
$$
                     2(s-h-\alpha-\beta).                 \tag{1}
$$
Indeed the union of the two paths after removing $r$ is acyclic,
as it lies in $G-W$ and has at most $4R$ edges. Thus each leg
to $r$ intersects $P$ only in the corresponding initial segment.
The legs are disjoint away from $r$. Delete both common segments
from both paths and take what remains. This is one simple cycle
and gives (1).

In particular $s-h-\alpha-\beta$ must be a nonpower at least $b$.
With a shortest-first packing, the anchor cycle containing $r$
has length at most $2(s-h-\alpha-\beta)\le4R-2$, because (1)
was present at its removal. This comparison applies even if no
fixed root admits both values. Also, if $s-h$ is a power of two,
every depth-zero realization must share a first or last edge
with $P$.

There is a separate obstruction when only the depth-zero value
is possible and $s$ is a power of two at least two. Suppose
**at least two roots** admit realizations. Then all realizations
over all roots use a common first edge or a common last edge.

Indeed consider two different roots and suppose their realizations
differ at both ends. The two legs from $x$ cannot intersect
internally since the exterior girth forbids rejoining after
splitting. Likewise at $y$. A leg from $x$ and one from $y$ cannot
have a vertex outside $W$ in common, since that would be a positive
common reachable vertex. This gives a forbidden simple $2s$-cycle.

At a single root the set of first and last edge pairs is a full
Cartesian product, again because the legs from opposite ends never
meet outside $W$. If there were two choices in both coordinates,
we could differ in both from any realization at a second root.
Thus at the same root too every two marks agree in at least one
coordinate. The entire table must consequently share one row or
one column. Indeed two different rows would force their two marks
into the same column and every other mark into that column too.

With only one common root, suppose $x,y$ are both outside $W$
and admit multiple choices at both ends. Differing initial edges force
a cycle of length $2a(x)$ at the root, and differing final edges
force one of length $2a(y)$. In particular neither depth can be
a power of two.
