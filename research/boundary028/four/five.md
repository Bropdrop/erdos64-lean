# Allowing isolated thetas with five-edge rails

Use **all** ten-cycles as faces. Let $G$ be a nonempty finite
simple cubic graph of girth ten, with every edge on a ten-cycle.
Call a theta of three paths of length five a rail theta.
Suppose there is no pair of faces meeting along three edges,
and distinct rail thetas are vertex-disjoint.

**Corollary.** If any pair of faces meets along four edges then
$G$ has a simple dyadic cycle. In particular this applies under
the same no-three-edge hypothesis if every edge has multiplicity
at most three, by [the rail theorem](../theta/README.md).
It leaves the case of one- and five-edge contacts alone open.

Assume otherwise. Any two faces that meet share a path of length
one, four or five. We first show that a face in a rail theta
cannot share four edges with any other face. An exterior face
meeting the theta meets it in a single shortest path, as in
[the rail argument](../theta/README.md). Each excursion has
length at least five by the diameter bound, and there is at
least one common edge. Endpoints of that path are internal to
rails because the terminals are saturated. If on the same rail,
the shortest path has length at most three. On different rails
it passes through a terminal with positive lengths $p,q$ along
the two rails. Each of $p,q,p+q$ is the length of the intersection
with one of the three faces of the theta. Thus the lengths must
be one, four and five. But the five-edge contact creates another
rail theta sharing vertices with this one. This proves the claim.

Now follow [the chain proof](README.md) starting with a four-edge
overlap. Neither face of this pair lies in a rail theta, so its
contacts have lengths only one and four. The same reasoning
forces the two faces $D,E$ at the middle edges of the stem.
Their common path starts at vertex 2. Length one is excluded
by the [same finite check](check.py), which explicitly permits
the additional five-edge intersections on newly requested faces.

If the common path had length five, the other two paths of
$D,E$ would together give a ten-cycle. This cycle follows $1,2,3$
and exits by the third edges at $1,3$, so meets an original face
in exactly two edges. That would yield a 16-cycle. Consequently
$D,E$ share exactly four edges. The same reasoning for every
choice of $D,E$ gives the uniqueness and successor rule as before.
All orbit faces therefore have only one- and four-edge contacts.
The remaining orbit, arm and detour arguments apply unchanged.
