# The terminal example can be subcubic

For any nonnegative integers k,R and any power of two P ≥ 1024·49^(k+1),
all conclusions of
[the terminal obstruction](TERMINAL_DROPS.md) hold with maximum degree
**three** in the entire graph, replacing its degree-four choices. Every
vertex within distance R of Q except the terminals x,y is cubic.
The terminal power-path union is exactly the twelve-cycle, both
distances to z are five, and no x,z path avoiding y has length three
or seven. The minimum number of vertices of the (P−1)-edge path Q
omitted by a P-edge path is exactly k+1, even with both ends free.

These finite simple 2-connected graphs have girth six and no dyadic
cycle. They still have degree-two vertices far from Q. In particular
they do not satisfy the global minimum-degree or two-deficit hypotheses.

## Two cycles with prescribed wires

Use [the amplification lemma](DROPS.md) with the following starting
graphs. On the left take the twelve-cycle L in order 0 through 11,
and on the right the ten-cycle D in order 0 through 9, with separate
labels and roots. Set x=L0, y=L4, z=D2. The wires are

    L    r-3   1-5   6-8   7-10   9-11
    D    r-3   1-6   2-7   4-9    5-8 .

Use the following rooted paths, missing just y in L and nothing in D.

    L    r 3 2 1 5 6 8 7 10 9 11 0
    D    r 3 4 9 0 1 6 5 8 7 2

On D the path r,3,2,7,6,1,0,9,8,5,4 followed by the tail towards
9 on the wire 4-9 is an escape of cost zero. On L the even and odd
classes have six sites each, but three and six wire incidences
respectively. As ordinary edges contribute equally, this imbalance
of three excludes both a full traversal and a zero-cost escape.
Indeed the former has only one final site of degree one, and the
latter removes one wire incidence with all used degrees two.

No rooted path taking all five wires can end at L2 or D0 on its
respective side, even if it omits some sites. To see this, encode
the selected cycle edges by a word with bit i for edge i to i+1
modulo the cycle order. At every wired site and at the proposed final
site exactly one incident cycle edge must be used. At x and y either
both are used or neither. Choose the first bit and propagate around
the cycle, changing the bit at the former sites and keeping it at x,y.
This gives only the following possibilities.

| Side | Word | Used sites disconnected from r |
|---|---|---|
| L | 010110101010 | 6,7,8,9,10,11 |
| L | 101001010101 | 0,1,5,6,7,8,9,10,11 |
| D | 0101010101 | 1,2,5,6,7,8 |
| D | 1010101010 | 4,5,8,9 |

The last column follows by tracing the wires and selected edges.
Each set in that column contains mandatory wires, but no wire leaves
the set. A path using all wires must use a cycle edge across each such
cut. [RigidCuts.lean](RigidCuts.lean) verifies the inconsistency of those
two cut inequalities with the degree equations on each side. The
encoding of the graph by those equations is the written step above.
Run `lean RigidCuts.lean` with Lean 4.35.0 in this directory.
Thus no row gives one path. Independently, enumerating all simple
paths from r and recording every prefix using all wires gives
the endpoint sets 0,6,7,8,9,10,11 on L and 2,4,6,7,8 on D.

## The amplified graph

Apply t=k+1 amplifications separately to both sides and join the two
root wires into a central wire as in [the preceding construction](TERMINAL_DROPS.md).
Add the short ordinary edge L2-D0. In **every new theta**, delete
the ordinary edge A-q. The lifted paths and the lifted right escape
are preserved. Indeed each new prefix uses A-c-f-B-d-a-b and the
other visits to q use its connector and wire. No new escapes result
from edge deletion. Thus the right minimum escape cost is t and
the left minimum is at least t+1. The left imbalance of three persists,
since a new theta has four sites in each class and its seven wire
incidences miss B, which has color opposite to the old incidence v
at the other end of the connector qv. No full left traversal exists.
The deletions lower both A and q from degree four to three. All
original sites other than x,y also have degree three after adding
L2-D0.

Here the combined site count N, wire count W and ordinary edge count E
including the short edge are

    N = 24·7^t−2       W = 9·7^t       E = 27·7^t−4 .

Initially there are 18 nonroot wire incidences. Each step multiplies
that count by seven and adds eight sites and nine ordinary edges per
old incidence. Use the least power M ≥ 27·7^t for every noncentral
wire and C = P+2−N−(W−1)(M−1) for the central one. Then C > P/2 by
M < 54·7^t and the stated bound on P, and every wire has more than
k+1 interior vertices. The core has P+1 vertices. The displayed
lifted paths give a path Q on all except y.

## Excluding the short connection in a near-spanning path

Consider a path or cycle in the core with no endpoint in one specified
half, using that half's central incidence, its short edge and every
noncentral wire of that half fully. It would give a path in that half
from the central incidence to the short edge, as these are the only
two cut edges. In each new copy all seven wire incidences force qv
by parity. The two steps at q go outside its theta, so the other part
of the copy links its input to its output independently of q. There
can be no disjoint cycle inside this path. Suppressing the prefix
passages and the moved wire endpoints projects to an old rooted path
using all old wires and still ending at the site of the short edge.
Iterating reaches a starting path ending at L2 or D0, excluded above.

It follows by the same cut parity argument that a core path meeting
every wire interior avoids the short edge. Otherwise each half with
both boundary edges used would need two endpoints, since zero is
excluded by the projection. A half with only the short edge used
would need one. Both halves must then have exactly one endpoint,
disconnecting the central interior from the path.

The rest of the length argument can now be applied directly. Ordinary
cycles have lengths six, ten or twelve. The reduced theta contains the
six-cycle A-a-b-B-d-c-A with a pendant path B-f-q. Noncentral wires
without the central one give lengths jM+s, j ≥ 1, 0 < s < M for
cycles or terminal paths using them. Positivity follows from the
matching of wires, with x,y incident only to ordinary edges. The
central wire can contribute a power only at P, when all wires have
to be traversed fully. A cycle or an x,y path using that wire must
also use the short edge. The right half alone excludes this. The
only power terminal paths are therefore the rim arcs. Without wires, the
possible lengths from either terminal to z are 5, 11, 13 and 19
by the two independent arc choices, and all wires are longer.
In particular, no path of length three or seven reaches z from
either terminal. All odd cycles have length above sixteen, since
the ordinary part is bipartite and any wire is longer than sixteen.

## Remote degree-two vertices

Use the attached binary trees at wire interiors as before, of depth
greater than both R+1 and k+2. Instead of a hub take a separate binary
tree with as many leaves as there are bottom leaves of the attached
trees in total. Pair these two leaf sets bijectively and join each
pair by a private path of length J, a power of two larger than the
combined order before joining. All degrees are now at most three.
Any new cycle or terminal path using these joining paths has length
jJ+s with j ≥ 2 and 0 < s < J. Indeed its ends are old sites in
the terminal case, the long paths are disjoint and their endpoints
distinct, and removing them leaves a forest of segments on fewer
than J available vertices. None gives a new power or short route.

After a single core deletion, every remaining component still meets
a wire interior. In a reduced theta each site other than B has
a route to a wire interior by following the successive connector
replacements from its original incidence. For sites of a single
theta these routes are disjoint and leave it immediately. If the
deletion is outside it, at least one such route survives and the
theta is connected. If inside it, each remaining piece contains
a site different from B since B had three distinct neighbors. That
site's route survives, including when deletion of f isolates q
inside the theta. The original cycles have the same property by
connectivity after one deletion and multiple wired sites. Each
remaining core component therefore reaches the remote tree. After
deleting a vertex of the remote tree each surviving piece has a
leaf connection back to the core. A deletion in an attached tree
leaves each descendant piece connected to the remote tree, which
also reaches the core through another attached tree. Deleting a
vertex of one joining path leaves the other connections intact.
This proves 2-connectivity.

Finally a P-edge path missing at most k vertices of Q has at most
k+1 outside it, so its core portion is one path meeting every wire
interior. It avoids L2-D0 and crosses the central wire. Either core
endpoint in a wire interior gives an escape of cost at most k on
the right or k+1 on the left, both impossible. Otherwise it uses no
outside vertex except possibly y, thus spans the core with all wires
fully used, contrary to the left imbalance. Conversely follow the
left half of Q, the central wire and the lifted right escape stopping
one edge before its far end. Continue t+1 edges into the attached
tree. This misses exactly t old vertices and gives length P.

Run `python3 -I check_rigid.py` for the finite starting path enumeration
and an independent test of every cycle-edge subset. The starting left
and right sides admit three and two minimum-cost escapes respectively.
The checker tests the lifted witnesses through t=4 with 57,622 sites
and 21,609 wires. The general proof is written.
