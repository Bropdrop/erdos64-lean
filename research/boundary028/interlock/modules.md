# Allowing a single edge between two rail thetas

Keep the hypotheses of the [four-edge exclusion](README.md)
and assume there is no dyadic cycle. Thus only contacts of
lengths one or five occur. Form units consisting of a whole
rail theta (three internally disjoint paths of length five
between common terminals) or an ordinary face belonging to no
such theta.

**Claim.** Distinct units are disjoint or meet in a single
edge with its endpoints. Their intersection graph is simple
of degree five at ordinary faces and six at rail thetas. The
five contacts at an ordinary face alternate. On a rail theta
they are the edges $12,34$ on each rail in order from one
terminal to the other. This allows adjacent theta vertices
in the intersection graph.

## Distinct units

A face exterior to a rail theta $T$ that meets $T$ shares an
edge with it by cubicity. As in the
[rail argument](../theta/README.md), each excursion off $T$
has length at least five because $T$ has diameter five.
There is just one excursion. Its complementary path on $T$
is shortest by girth, with endpoints internal to rails.
On one rail their distance is at most three, forcing a
single-edge contact. On two rails the shortest path must
use one terminal with positive lengths $p,q$ on the two
rails. Its intersections with the three constituent faces
have lengths $p,q,p+q$. These cannot all belong to $\{1,5\}$.

A face cannot belong to two different rail thetas. Any
other constituent face of the second theta would meet it
in five edges, hence must already be in the first theta.
Any two vertices of a rail theta lie on some constituent
face together. If two distinct rail thetas meet, fix one
shared edge. For any further shared vertex, on the second
theta take a face containing the shared edge and that vertex.
This contradicts the exterior-face property just proved.
Ordinary faces meeting one another in five edges would also
belong to a rail theta, so the claimed intersection property
holds for every pair of units.

At any edge used by one theta, two exterior faces through
it use the third edges at both ends. They therefore share
at least three edges and hence exactly five, so belong to
the same external unit. At an edge without a theta, three
ordinary faces through that edge would force two to share
a turn, again giving a theta. Thus every shared edge
represents exactly two units.

## Counting the contacts

Coverage forces the contacts $12,34$ on each rail by considering
the third edges at 1 and 4. Terminal edges cannot be contacts
since all three incident edges at a terminal are in the theta.
The six exterior units are distinct by the intersection property.
For each contact choose one representative face in that unit
using the contact. The [six-detour bound](../theta/README.md)
applies to these choices. Any two chosen representatives meet
only in a single edge if at all, even if both are in rail thetas,
since their units differ.

If the edge $23$ is also a contact, take one representative
through it from its own seventh unit. Now the
[argument excluding $23$](../rails/README.md#contacts-at-a-theta)
applies word for word to these representatives. It uses only the
single-edge pair intersections, the bound of one meeting among
the six and disjointness for the two on one rail. Three chosen
representatives cannot use one edge, as this would force a
repeated turn between different units.

Finally the [ordinary triple argument](../rails/README.md#ordinary-faces-cannot-have-a-triple-meeting)
still applies. A theta meeting that triple would have to meet
two of its faces on one rail. Those two ordinary faces are
among the six representatives and must be disjoint. Thus every
face meeting a triple would be ordinary, and the rim lemma
excludes it. The [alternation argument](../rails/README.md#alternation)
then gives exactly five contacts at an ordinary face. The [block argument](../rails/README.md) and its short cases provide the lift.
