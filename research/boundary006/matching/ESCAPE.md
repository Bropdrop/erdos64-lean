# A single cut escaping all witnesses in an irregular graph

This is a test of simultaneous selection. It gives a graph in which **every
singleton edge and every nonempty matching cut of size at most three**
has a positive-gap witness, but two individually blocked cuts together
defeat every witness. The graph has C16s and articulation points. It
demonstrates the distinction between choices of matching, and gives no
contradiction to the full conjecture.

Take an 18-cycle on vertices 0 through 17 in order. Add the two paths
$0,18,3$ and $9,19,12$. At each of its sixteen degree-two vertices
attach a fresh copy of the [34-vertex certified graph](README.md)
by identifying vertex zero of that copy with the vertex. The result has
548 vertices, of degrees three and five. Every simple cycle stays in one
block, since using edges from two blocks would revisit an articulation
point. The graph has no C3, C4 or C8.

Consider the following two matching cuts in the core. Use the sides
$\{1,2\}$ and $\{10,11\}$, including their attached blocks.
Each is blocked by the 18-cycle. Their union is one matching cut

$$
 M=\{\{0,1\},\{2,3\},\{9,10\},\{11,12\}\}.
$$

The only cycles meeting $M$ are the two local pentagons and three of
the four cycles around the core. Indeed a route around the core picks
one path in each of the two alternative pairs. The full check is as
follows.

| Cycle | Length | Matched edges | Gap |
|---|---:|---:|---:|
| Either local pentagon | 5 | 2 | 1 |
| Both short alternatives | 16 | 0 | 0 |
| One short alternative | 17 | 2 | 1 |
| Original ring | 18 | 4 | 2 |

No row realizes a **positive** gap. The C16 and all cycles in the
attached blocks have no selected edge. This proves simultaneous escape
even without invoking the matching-chord restriction. In particular,
parity alone would have left the 18-cycle to check.

For minimality among nonempty matching cuts, a matching selecting any
edge in an attached copy already has a witness by the certificate for
that copy. Other selected edges cannot be chords of that cycle, because
the rest of the graph has only one attachment vertex there. Otherwise
the matching is in the core. A cut in the full graph restricts to a cut
on the core, and every core cut extends by constant labels on each
copy. The [checker](escape.py) lists all simple cycles of the core by
an exhaustive traversal of distinct vertices. It checks every singleton
and all two- and three-edge matchings that are cuts using binary labels,
including the absence of selected chords for the witnesses. It also
replays the attached-block certificate. Run `python3 escape.py`.
