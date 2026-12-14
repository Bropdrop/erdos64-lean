# Four paths leaving a finite region

**Lemma.** Let $H$ be a connected infinite locally finite
simple cubic graph with one end. Suppose each
finite connected set of at least two vertices has at least
four external neighbors. Suppose $H$ has no $K_{3,t}$ minor
for some finite $t$. Then outside a fixed finite set the
following holds for every finite vertex set $W$.

There exist four vertex-disjoint rays in $H$ whose deletion
makes $H[W]$ planar. The rays may depend on $W$.

One end means that after any finite vertex deletion there is
just one infinite component. Ray means a one-way infinite
simple path. All minor witnesses used here are finite.

## The recurring connections

There exist four disjoint rays. From a fixed connected set of
at least eight vertices one can send four disjoint paths to
arbitrarily large spheres. Indeed after any three deletions at
most three original vertices in the set have been removed,
and finite remaining components are singletons. At most three
such singletons are possible, by counting their three incident
edges into the deleted set. Thus a surviving vertex reaches
infinity. Apply finite Menger up to the first sphere encounter,
then take a diagonal limit of paths, using local finiteness.

For any four disjoint rays form a simple graph $R$ on their
indices. Join two indices when arbitrarily far away there is
a path between the rays internally disjoint from all four.
Here arbitrarily far means avoiding any prescribed finite set,
including prescribed initial portions of the rays. The graph
$R$ is connected. After deleting a sufficiently large finite
set, nonedges have no such connection, while the four tails
are in the same component. Split paths between them at
successive visits to the rays.

No vertex of $R$ has degree three. Otherwise take successive
disjoint finite portions of its ray, each with connections to
all three other rays, protecting earlier portions and all
paths already chosen before each new connection. The portion
and the interiors of its three connections form a connected
branch set. With the three other rays trimmed to finite
segments as the three long branch sets this gives $K_{3,t}$.
Hence $R$ is a path or four-cycle. Choose a ray family
maximizing $|E(R)|$.

Discard a finite set $B$ including a nonempty initial segment
of each ray, meeting each ray only in an initial segment.
In $G=H-B$ call the remaining rays tracks, with fixed starts
$p_i$. A change of tracks is allowed to use any four disjoint
rays in $G$ from these starts eventually agreeing with the
original respective tails. By enlarging $B$ initially we
have both properties below.

* For every such change, **no** path between tracks with
  indices nonadjacent in $R$ has interior off the tracks.
* No finite change can interchange two adjacent tails,
  starting at the same four starts and keeping the other
  two tails assigned as before.

For the first assertion, if possible arbitrarily far out,
one fixed new pair is possible arbitrarily far out. Concatenate
successive instances separated on the original rays. More
precisely, after each instance protect its changed portions
and connection and all original prefixes through the last
visits involved. Before the next instance retain an ordinary
connection for each edge of $R$ on untouched portions, extending
the protected set each time. We can always enlarge a finite
protected set to meet each original ray in just an initial
segment. Use only the finite changed portions up to their
resumption of the original tails, extending beyond every
contact used. Following the original rails in the gaps gives
four disjoint rays witnessing a larger $R$.

For the second assertion, a transposition of adjacent vertices
of a path on four vertices or a four-cycle does not preserve
its edge set. If such interchanges were possible arbitrarily
far away, do two successive interchanges of the same pair.
Keep between them a regular connection whose indices after
the first interchange are a nonedge. This violates the first
assertion. In particular, for any changed tracks, a disjoint
pair of paths interchanging the ends of two adjacent tracks
on finite segments while avoiding the other tracks and the
unchanged portions is impossible.

## Finite fans away from the starts

There is a fixed finite exceptional set such that for every
$S\subseteq V(G)$ with $|S|\le3$, every finite component
of $G-S$ of order at least two is within that set. Here is
the compactness argument. For any fixed finite deletion $B'$
from $H$ consider finite components after also deleting at
most $j\le3$ further vertices. We prove their union, omitting
singletons, is finite by induction on $j$. At $j=0$ this
follows from local finiteness and connectedness. A nontrivial
finite component after the further deletion must touch $B'$
by the four-neighbor hypothesis. The finite components of
$H-B'$ already form a finite set. For each neighbor of $B'$
in its infinite component fix a finite connected subgraph
joining it to starts of four disjoint tails there. If the
further deletion misses this subgraph, that neighbor reaches
infinity via an untouched tail. Otherwise absorb one of the
deleted vertices of this fixed subgraph into $B'$ and apply
induction, a finite union of possibilities.

Every infinite component after at most three deletions from
$G$ contains a surviving start, since one entire track is
untouched and there is only one infinite component. It follows
that for every edge $xy$ sufficiently far away there are four
paths from $\{x,y\}$ to the four starts, disjoint except for
the allowed common sources. Indeed no set of at most three
vertices disjoint from $x,y$ can separate that pair from all
surviving starts. Similarly for each distant vertex there
are three paths from it to any three specified starts,
disjoint apart from their common source. A separator of size at
most two cannot even leave the vertex isolated, since we also
exclude neighbors of $B$. These finite fan assertions use
Menger with infinite capacity at the sources and unit capacity
elsewhere, allowing terminal deletions. Equivalently, augment
a finite collection of paths in the vertex-split network.
If no finite augmenting path exists, the reachable vertices
give a cut of capacity at most the current flow value, since
all saturated arcs have positive flow and the flow has finite
support.

## Ensuring that components meet two tracks

Take $W$ outside the exceptional sets just described and
away from the starts. For each vertex of $W$ choose all
four three-path fans just proved, one per omitted start.
Write $M$ for the finite union of their vertices.
For a track system call a component off the tracks stable
if it has contacts on at least two tracks. By the first
property of $B$, it can then meet just two, adjacent in
$R$. On a track call a vertex a contact if it touches a
stable component or has a direct edge to a different track.
Every track vertex has at most one nontrack incidence,
including the starts because an initial edge was removed
there.

Over all allowed changes maximize the number of vertices
of $M$ in stable components. At this maximum, consider a
component touching just one track $i$, or a chord on that
track. No interval between two of its attachments has
**both** a contact and a vertex of $M$ strictly inside it.
Indeed bypass the interval along a path through the component
or along the chord. The old open interval is now in a
component touching track $i$ and also a different track
by the contact. All previously stable vertices remain
stable. In fact their components are untouched internally,
and any lost attachment to $i$ is restored through the old
interval and its end edges. Thus the bypass would increase
the maximum.

Components off the tracks meeting $W$ have an attachment by
the existence of the fans. Suppose a component touching
just track $i$ contains a
vertex of $W$. It has at least three distinct attachments
in $M$ by the fan to the other three starts. All attachments
lie in one gap of track $i$ between contacts, allowing the
initial or final gap. Otherwise two attachments enclosing
a contact could be chosen also enclosing the middle of three
attachments in $M$, and no attachment is itself a contact.
Follow the three fan paths up to their first contacts on
track $i$. Each starts its track visits within this gap and
must eventually reach a contact to get to another track.
Each must visit the first or last vertex of $M$ on the
track in this gap. Indeed consecutive visits either follow
the track, or jump by a chord or a one-track component.
A jump out of the gap cannot land at a contact, so would
strictly enclose a contact. It cannot skip an extreme
vertex of $M$ in the gap, by the bypass observation. This
leaves only two possible exits for three disjoint paths.
Thus **every component off the tracks touching $W$ is stable**.

## The two-path theorem

We use the classical two disjoint paths theorem of P. D.
Seymour, *Disjoint paths in graphs*, Discrete Mathematics
**29** (1980), 293–309. We use precisely the version in
[He, Wang and Yu, Lemma 2.10 and the definition of
3-planarity on pages 3–4](https://arxiv.org/pdf/1612.07189).
If $a,b,c,d$ are distinct vertices of a finite graph and
there are no vertex-disjoint paths joining $a$ to $c$ and
$b$ to $d$, there are disjoint sets avoiding the four
terminals, with no edges between distinct sets, each having
at most three external neighbors, such that deleting the sets
and completing each of their neighborhoods to a clique gives
a planar drawing with the terminals on the outer boundary in
the indicated order, with each completed triple bounding a
face.

We detail a useful consequence. Suppose the graph contains
a nonplanar 2-connected subcubic subgraph $K$ with no two vertices sharing three neighbors.
Some connected set $D$ away from the four terminals, with
at most three neighbors, must contain **two adjacent vertices**
of $K$. Split each deleted set from the
theorem into connected components, retaining all extra
clique edges in the drawing. A component with three
external neighbors has the original facial triple.

If no resulting set contains two adjacent vertices of $K$,
the missing vertices of $K$ are independent. Reinsert each
with its two or three neighbors in $K$ on the corresponding
edge or facial triangle. Three specified neighbors cannot
occur twice by hypothesis. The two-neighbor
insertions can run close to their edge. This gives a planar
drawing of $K$, impossible. This consequence uses only
ordinary vertex-disjointness, with no restriction on the
lengths of the two paths.

## The first disk

Suppose $H[W]$ after deleting the chosen tracks is nonplanar.
Take a nonplanar 2-connected block $K$ in what remains,
using that planarity is preserved by gluing at a single
vertex. It has no two vertices sharing three neighbors,
since the five vertices would have at most three external
neighbors in $H$. It is in a single stable component $C$ of $G$ off
the tracks, meeting tracks $i,j$. These are adjacent in
$R$.

Form a strip from tracks $i,j$, all off-track components
having a nonempty set of attachment tracks contained in
$\{i,j\}$, and all their edges, including any chords and
direct connections between the two tracks. At a track
vertex any exit from this strip reaches a third track via
a direct edge or a component attached to that third track.
For each edge $xy$ of $K$, include the four fan paths from
$\{x,y\}$ to the four starts up to their first exits from
the strip, stopping **before** any exiting edge. Retain
also $K$ and a finite connected part of $C$ containing
$K$ and reaching an attachment on each of $i,j$, with
those attachment edges. Use a finite subgraph $L$ in the
strip containing this data and initial segments of the two
tracks through every visit or attachment used. Lengthen
these segments if necessary to have positive length.
Take no other vertices on the tracks in $L$.

There are no disjoint paths in $L$ interchanging the
two track starts with the two final vertices of these
segments. Continuing each on the opposite tail would be
a forbidden interchange. By the two-path theorem there
is a connected set $D$ avoiding the four terminals with
at most three neighbors in $L$, containing the ends of
some edge $xy$ of $K$.

It must meet a track. Otherwise all four initial fan
paths run out of $D$ through distinct neighbors in $L$,
since only track vertices could leave the strip. A track
meeting $D$ contributes two distinct neighbors, just
before the first and just after the last visit to $D$.
Thus exactly one track meets it, say $i$. Denote its
two neighbors so obtained by $a,b$. The chosen route
in $C$ from $x$ to $j$ must leave $D$ at a third
neighbor $z$ off $i$. In particular $D$ occupies a single
consecutive interval of $i$ between $a$ and $b$, since a
gap would cost another neighbor. The route from $z$ on
to $j$ never reenters $D$, since it is simple and avoids
$a,b$. It can be trivial if $z$ is itself on $j$.

## The second disk

In the graph induced in $L$ by $D\cup\{a,b,z\}$ add a
new vertex $q$ joined to each position of $i$ in $D$
having an exit from the strip in $G$. This graph contains
all of $K$. Indeed only $z$ among the three neighbors of
$D$ can lie in $K$, and $K$ stays connected on deleting
any one vertex.

There are no disjoint paths $a$ to $b$ and $q$ to $z$.
Otherwise reroute track $i$ between $a,b$ along the first
path. This is legal since it avoids $z,q$ and all its
internal track positions are inside the replaced interval.
The second path without $q$ starts at an exit position
on the old $i$. That exit leads to another neighbor $k$
of $i$ in $R$, different from $j$, via a direct edge
or a bridge of $i,k$ outside the strip. Extend the second
path this way and by the route from $z$ to $j$. These
extensions are disjoint and avoid the rerouted track.
They give a connection between $j,k$ with interior off
the tracks. But the two neighbors of $i$ are nonadjacent
in $R$, a contradiction.

Use the two-path theorem once more. We obtain a connected
set $D'$ in $D$, with at most three neighbors in this
second graph, containing two adjacent vertices $x',y'$
of $K$. The four initial fan paths for that edge cannot
all leave $D'$ through old vertices. At least one therefore
stops at an exit in $D'$, so $q$ is a neighbor of $D'$
and track $i$ meets it. But again the track requires two
other neighbors, and the route in $C$ from $x'$ to $j$
requires another off the track. All those neighbors are
present, since a first step out of $D$ in $L$ can only go
to $a,b,z$. This gives four neighbors, impossible. The
lemma follows.

## A version without excluding any minor

More generally, fix any $r\ge4$ for which there are $r$
disjoint rays. Choose a family with as many edges as possible
in the graph $R$ of recurring connections. **If this $R$
is triangle-free, the same conclusion holds with $r$ rays**
without any hypothesis on excluded minors.

Indeed the transposition of adjacent vertices in a connected
triangle-free graph on at least three vertices does not
preserve its edges. At least one of the transposed vertices
has a further neighbor, which cannot neighbor the other.
This is the only interchange condition needed. For the
finite fans use any four of the starts for the edge fans
and take all three-start choices for vertex fans. After
three deletions one of any four specified tracks survives
intact, and likewise one of any three after two deletions. Any
off-track component with contacts on three different
tracks would give a triangle. In the second disk, if
track $i$ has several neighbors besides $j$, the exit
used can lead to *any* of them, since each is nonadjacent
to $j$. All other arguments are identical.
