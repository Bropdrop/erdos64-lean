# No fixed allowance for dropping old vertices

Let k and R be nonnegative integers. For every power of two
P ≥ 512·49^k there is a finite simple 2-connected graph G and
a simple path Q of length P−1 with the following properties.

* No cycle in G has length a power of two. The girth is six.
* Every vertex at distance at most R from Q has degree at least
  three. Even the maximum degree in the core on Q is at most four.
* Every simple path of length P omits at least k+1 vertices of Q.
  The new path can have arbitrary ends and use outside vertices
  in arbitrary positions. Some P-edge path misses exactly k+1 vertices.

Thus even an allowance growing as a small multiple of log P can be
insufficient for this local growth rule. G has degree-two vertices
farther out. This is a control for the unrestricted choice of path
and ends. It does not impose the two-terminal distances and special
path unions, or the global minimum degree of the conjecture.

## Skeletons

Use ordinary edges and marked edges called wires, ultimately expanded
into long paths. A rooted skeleton has a root r of degree one, incident
to a wire. A traversal starts at r, uses every vertex once and takes
every wire. An escape starts at r and takes every wire, but on one
last wire it stops just before the far end. More precisely, choose
one wire uv and omit it. Take a simple path from r to u using every
other wire and then append the interior of uv towards v as a tail.
The far vertex v may already be on the path. The cost is the number
of nonroot skeleton vertices missed. Only the skeleton vertices are
counted, even if the tail actually stops earlier inside the wire.

Start with a theta having three arms A-a-b-B, A-c-d-B, A-q-f-B
of ordinary edges. The wires are rA, ad, cf, qb. There is a traversal

    r A c f B d a b q

where the wires ad, cf and bq occur. Stopping just before q gives
an escape of cost one. This is optimal, as proved below.

## Amplifying a skeleton

For each incidence v of an old wire at a nonroot vertex add a separate
copy of the eight-vertex theta. Move that end of the wire from v to
the new q, and add the ordinary edge qv. In this copy also add the two
private wires ad and cf. Arrange all new copies in a row in arbitrary
order. The new prefix runs from r by wire to the first A, then between
successive copies by a wire from b to the next A. At the last b continue
along the old root wire, whose other end has been moved to its own q.
Thus each new copy has an input at A, an output at b, and an old wire
at q. Exactly seven vertices of each copy have one wire incidence
each, the exception being B. All nonroot degrees are three or four.

A traversal still exists. Pass through each new copy in the prefix
along A-c-f-B-d-a-b, and then follow the old traversal using the moved
wires with their qv edges. Each q occurs just once in the latter part.

**Amplification lemma.** If every old escape costs at least h, then
every new escape costs at least h+1.

In a new escape all nonroot vertices used have degree two in its trace,
counting the tail at its near end. Exactly one wire incidence is missing,
at the far end of the tail. All new copies except one have all seven
wire incidences. In each such ordinary copy parity requires qv, because
every selected ordinary edge within the copy contributes two to the
degree sum. Hence q has both its steps fixed outside the copy. The
prefix must pass from A to b within the copy, using both private wires,
since the only remaining external contacts are A and b and a disjoint
cycle is impossible. In particular these copies give no connections
between the prefix and the old traversal.

In the exceptional copy parity instead excludes qv. This copy omits
at least one vertex. To see this, join its output to its old-wire port
by a fictitious wire bq and treat the input as rA, for the following
local comparison with the starting theta. The two private wires remain.
The missing incidence cannot be at A, as that would end the path in
the prefix before reaching the old graph. If it is at b, the input
leads to q, and if at q, the input leads to b. Either way, adding the
tail on bq gives an escape in the starting theta. If a private wire
is broken, the input cannot lead to the tail, again because the prefix
cannot stop early. The input therefore leads to one of b,q and the
other leads to the tail. Joining b to q again gives an escape in the
starting theta. These prefix arguments use that the starting skeleton
and its successors have nonroot wires which must also be used.

For clarity, the base theta itself admits no escape missing zero vertices.
The bipartition of its ordinary edges has sides {A,b,d,f} and {B,a,c,q}.
A spanning trace needs equally many used wire incidences on the two
sides, so the missing incidence is on the first side. It cannot be A.
By cyclic symmetry of the three arms assume it is b, so a-b-B is forced,
as is the wire ad. Joining B to d would close a cycle. Therefore B
joins f, which uses its wire to c. Now d needs c, forcing the cycle
b-a-d-c-f-B-b. This proves both the base case
and the local assertion about the exceptional copy.

Finally contract the ordinary copies' prefix passages and suppress
their q vertices on the moved wires. The only missing old incidence
is at the v whose connector qv was excluded. If it belonged to the
old root wire, the remaining old graph would be detached from the
prefix altogether, which is impossible. Otherwise the exceptional
copy links its three ports and the tail in one of two ways. It
either passes the prefix through and leads from its old wire to the
tail, or joins the incoming prefix to its old wire and the outgoing
prefix to the tail. This description also covers a broken output or
old-wire port by allowing the tail on that port's external side.
In the first case follow the old graph from the old prefix towards
the broken incidence at v. In the second case follow the old graph
backwards from its old prefix towards that same incidence. Both give
an old escape, with exactly the old vertices used in the new escape.
The loss of a vertex in the exceptional copy is additional, proving
the lemma.

The bound is exact. Lift a minimum-cost old escape as in the traversal
construction. On its final wire stop just before the new q at the
far end, omitting that q and exactly the previously omitted old sites.
Thus each amplification increases the minimum cost by exactly one.

## Realizing exact lengths

After k amplifications there are n = 4(7^(k+1)−1)/3 nonroot vertices
and m = (7^(k+1)+1)/2 wires. Indeed a step adds 2m−1 copies, eight
vertices and three additional wires per copy. The ordinary graph is
a tree of thetas joined by single edges, so its only cycle length
is six. The wires form a matching including the root incidence.

Take two copies, delete their roots and combine their root wires into
one central wire. Give all other wires length M, the least power of
two strictly larger than 3n. Give the central wire length

    P−1 − 2(n−m) − (2m−2)M .

This is greater than k+2 since n < 10·7^k, M ≤ 6n < 56·7^k, and
2m−1 = 7·7^k. The other wires also have more than k interior vertices.
The two traversals now give a single spanning path Q of length P−1.
The central wire is a bridge. Every cycle using other wires has length
tM+s with t ≥ 1 and 0 < s < M, since wires are a matching and there
are fewer than 3n ordinary edges altogether. This cannot be a power
of two.

At each wire interior vertex attach a fresh binary tree by one edge.
Use depth greater than both R+1 and k+2. Join every bottom leaf to one new common
hub by a private path of length L, where L is a power of two exceeding
the number of vertices before adding the hub and its paths. New cycles
use two hub paths and have length strictly between 2L and 3L. Degrees
are now as asserted. Removing the hub leaves a connected graph.
Removing a tree vertex or a vertex along a hub path preserves connection
by the other hub paths. After any single core deletion each remaining
component contains a wire interior vertex. Indeed the surviving part
of any theta is connected and has at least seven disjoint routes
before deletion to wire interiors, one from each originally wired site,
following the successive qv replacements until the first wire step.
Different sites of that theta have disjoint such routes, and opposite
ends of the same wire lead to distinct interior vertices. At least one
survives. Thus the hub also connects all components after a core deletion.

If a P-edge path missed at most k old vertices, it would use between
one and k+1 outside vertices. It cannot reach the hub or move between
old vertices through a tree. Its old portion is a single path, visiting
both halves and traversing the central wire. At least one end of this
old portion is a wire interior vertex, since only these have outside
incidences. On that half orient away from the central wire. Every wire
must be visited since its interior is too long to omit. Every one
except the final wire must be traversed completely, as its interiors
have degree two in the core. This gives an escape at cost at most k,
contradicting the amplification lemma.

Conversely follow a traversal backwards in the first half, cross the
central wire and follow a minimum-cost escape in the second, stopping
one edge before the far end of its last wire. The resulting path
omits exactly k+1 core vertices. Continue k+2 edges into the attached
tree. This gives the claimed P-edge path with the exact loss.

The argument is written. Run `python3 -I check_drops.py` for the local
path tests, the first full amplified escape search and numerical checks.
For each possible oriented last wire the program searches from the root,
traversing any required wire immediately upon reaching an unused end.
It discards disconnected residual targets. At levels zero and one it
checks every cost through one and two respectively. The minimum-cost
counts are 9 and 5,184, from 129 and 2,063,853 cached states respectively.
It checks the traversal and size formulas through level four.
