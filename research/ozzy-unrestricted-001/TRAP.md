# Shifted paths that cannot be extended by rotating

For every power P ≥ 64 there is a finite simple 2-connected
dyadic-free graph with degree-two x,y at distance four, disjoint
terminal neighborhoods and cubic neighbors of both terminals.
Its entire power x,y path union is the twelve-cycle of CHAINS.md.
There is a simple path Q of length P−1 from x to z avoiding y with

    dist(x,z) = dist(y,z) = 5,

and no x,z path of length three or seven avoiding y. Nevertheless
no reordering of Q into a path on the same vertices starting at x
permits appending an outside edge. In particular no sequence of
Pósa rotations fixing x does so. The rotation endpoints induce a
theta, and two pivots have three neighbors among the endpoints.

Every vertex of Q other than x can be required to have degree at
least three. This can also be required out to any prescribed finite
distance from Q, except at y. The graph has degree-two vertices
farther away. It does not meet the global minimum hypotheses and
does not rule out extension by other methods.

## The 16-site calculation

Start with the path 0 through 15 and add

    (15,9), (15,2), (3,1), (4,10), (14,5).

The script check_rotation.py lists paths by extending at the last
vertex to each unused neighbor. To count each cycle once it takes
the least vertex as start and chooses the smaller incident neighbor
first. The complete cycle length set is

    3,6,7,9,10,11,12,14,15.

The lengths from 0 to 15 are 3,4,6,7,9,10,11,12,14,15.
All twelve Hamilton paths starting at 0 are reachable by rotations
of the indicated path. The checker separately closes under suffix
reversals after every allowable pivot. The endpoint set is

    E = {2,3,4,5,9,10,14,15}.

Each member has degree three. The three arms in E are
4-3-2-15, 4-10-9-15 and 4-5-14-15. Thus 4 and 15 each have
three neighbors in E. Both occur as rotation pivots.

## Attaching the exceptional union

With all other labels fresh, attach the twelve-cycle

    x a 0 b y d v5 v4 v3 v2 v1 c x

at its single shared vertex 0. Add a path T from c to a of
length P−18 with fresh interior. Q now goes from x to c, through
T to a, then to 0 and along the original path to z = 15.
The only new cycle lengths are 12, P−16 and P−8, all nonpowers.
Indeed a simple cycle cannot use both sides of the cut at 0.
The only new x,y path lengths beyond four and eight are P−14
and P−10. Thus exactly the original twelve-cycle is used by the
power x,y paths.

Avoiding y, the x,0 lengths are two and P−16. The 0,15 list
proves the shifted path and distance statements, with y also
two steps from 0. On the vertices of Q, every Hamilton path from
x must visit 0 only after using the whole prefix. That prefix
is forced since using xa first would strand the interior of T.
Consequently its last vertex belongs to E. Each of the original
twelve Hamilton paths extends via this prefix and all remain
reachable by rotations, so E is exact.

## Raising the local degrees

In this core attach a fresh binary tree to each degree-two vertex
except x,y by one new edge from that vertex to the tree root.
Use depth greater than the desired radius plus one. Connect every
bottom leaf by a private path of length M to a single common hub.
Take M a power of two above the total number of vertices before
these hub paths are attached. A new simple cycle, or new simple
path between core sites, uses two hub paths and has length strictly
between 2M and 3M. There are no new power cycles, no new power
terminal paths and no new short terminal paths. No vertex of E
gains an edge. The only remaining degree-two vertices besides
x,y are on the long paths and at the leaves.

Deleting the hub leaves a connected graph. Deleting one internal
vertex of a hub path preserves connection through the other paths.
Deleting a tree vertex leaves each separated descendant component
connected to the hub. In the core the only cut vertex is 0, and
both components after deleting 0 have attached trees. Hence after
any single core deletion the remaining graph is connected as well.

Run `python3 -I check_rotation.py` to check the 16-site calculation
and the core construction for P = 64,128,256. The argument for all
larger powers and the tree attachments is written.

## Sharp rotation counts

The [bounds on trapped endpoints](ROTATION.md) cannot be raised under
the hypotheses of that rotation test. The examples in this section
use a single fixed root. The marked labels and added chords are

    E = 1 4 7 10
    0-7 0-10 1-5 3-10 4-8

    E = 1 2 5 8 11 14 17
    0-8 0-17 1-3 2-6 4-14 5-12 7-11 13-17

In each row take the ordered path from 0 to the largest label,
replacing each edge with neither end in E by a private path of
length 32. Prepend a path with fresh vertices to reach 255 edges.
Every marked vertex has degree three. The rotation closure has 9
and 15 states respectively with the exact endpoint sets E. Degrees
outside E other than that of the root can be raised to three using
private leaves, without introducing a new rotation or cycle.

The cycles on the unit edges have lengths {6} and {3,9,10}
respectively. A cycle using long segments has length 32b+r for
b ≥ 1 and 0 < r < 32. Indeed the long segments alone form a forest
and the total number of unit edges off the pendant prefix is less
than 32. Hence this length is neither a power nor six. The second
example is hexagon-free. These statements require no conditions on
unmarked degrees far from the path. They do not assert sharpness in
a two-deficit minimum.

## Even a free choice of both ends can fail

For every power P ≥ 64 there is a different example in which
**no simple P-edge path contains all the vertices of Q**, regardless
of its ends or the position of the one new vertex. It also has the
twelve-cycle terminal union, now with x = 12, y = 13 and z = 35.
The distances to z are six from x and seven from y. A shorter shifted
path is allowed in this example.

Take two disjoint graphs A and B. Use all consecutive edges in each
listed interval and the additional edges or paths shown.

    A   0 through 12    1-7  2-11  6-12  3-13-14-15-16-9
    B  20 through 35   22-35  23-28  24-34  27-35

Join the two graphs by 5-17-21 and by a path T from 0 to 20 of
length P−28 with fresh interior. Q follows 12 down to 0, T, and
20 up to 35, for 12 + (P−28) + 15 = P−1 edges. Its vertices omit
13,14,15,16 and 17.

Neither A nor B has a dyadic cycle. A cycle using T must also use
the other connection. In the graph without T every simple path
from 0 to 20 has length between 7 and 18. Thus the new cycles have
lengths between P−21 and P−10. A simple x,y path using T leaves
two disjoint portions after cutting out T. Enumerating those portions
in either order gives total length between 9 and 17. Consequently
all such terminal lengths lie between P−19 and P−11. Both ranges
are strictly between P/2 and P. The only power x,y paths are

    12 11 2 3 13
    12 6 7 8 9 16 15 14 13

The nonterminals of degree two can be supplied with trees and a
distant hub as above, preserving all these statements and ensuring
the required degrees out to any prescribed radius. In A the
vertices 1 through 12 lie on the cycle
1-2-11-12-6-7-1 or on ears between its vertices, with 0 pendant
at 1. In B, the cycle 22-23-…-35-22 leaves just the pendant chain
22-21-20. Joining via T and 5-17-21 gives two 2-connected pieces
joined by the single edge 21-22. The larger piece adds an ear
from 1 via 0,T,20,21,17 to 5. After deleting 21 or 22 each
remaining component still has tree attachments, for example at 4
and 25. The hub therefore restores 2-connectivity. The distant
degree-two vertices still violate the global deficit condition.

Write L for A restricted to 0 through 12. On L the possible final
vertices of Hamilton paths starting at 0 are 2,7,12. On B those
starting at 20 are 23,24,27,28,34,35. Each of the nine endpoints
has all its neighbors on Q. Since the induced graph on Q is L and B
joined just by T, every Hamilton path there traverses T and has such
ends. Appending a new vertex at either end fails.

The only vertex outside Q with two or more neighbors on Q is 17.
If it is internal to a path using all of Q plus 17, both edges at
17 are used. Each of L and B must contain an endpoint of this path.
Indeed a side with no endpoint would have positive even cut usage
and so both its connections in use. Its restriction would then be
a Hamilton path between 0 and 5 or between 20 and 21, excluded by
the lists. This places one endpoint on each side, so the entire
interior of T is internal to the path as well. Now each side has
two used cut edges despite having just one endpoint, contradicting
parity. This argument allows every possible ordering.

The finite lists, length ranges and examples at P = 64,128,256
are checked by `check_rotation.py`. The obstruction concerns paths
containing all the old vertices. Paths that drop an old vertex and
use two new ones remain possible.
