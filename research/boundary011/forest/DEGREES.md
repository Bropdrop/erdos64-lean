# Transport without an upper degree bound

Use the greedy band in [FLOW](../scales/FLOW.md) with the same
$6p<m\le H$. Write $A$ and $W$ for the counts of earlier vertices
and band vertices. Assume only total deficit at most one and write
$$
   e_* = \sum_{v\text{ on earlier or band cycles}} (d_G(v)-3)_+.
$$
The availability and steering conclusions of FLOW hold with the
following replacement for its sufficient condition, allowing
coincident corners at the unrestricted ends of a ring.
$$
                A+1+e_*+\frac{2|E(G)|}{p}\le 0.30W,\qquad W>0.
$$
In either [minimum case](../../../docs/TERMINAL_SELECTION.md) one
may replace $2|E(G)|$ by $4n$. Thus excess degrees on vertices
**after** the band do not need to be controlled separately.

## Weights and peeling

Start one unit at every unused incidence on earlier or band cycles,
that is, every incidence except the two edges in its assigned cycle.
The directed edge estimate in FLOW uses $1/(d-1)$ on each allowed
transition at an interior vertex, and remains unchanged. An edge
directly joining two departure vertices is one step in each
direction. Stop on first arrival at any departure cycle, as before.
The total expected number of steps through time $p$, summed over
starts, is at most $2|E(G)|$. Write $e_A,e_W$ for the two terms of
$e_*$. There are at least $W+e_W-1$ band departures. Absorption on
earlier cycles costs at most $A+e_A$. No short return to the same
band cycle is possible, including a return to the same corner, since
the girth after the earlier removals is at least $m$ and the
shorter-arc argument still applies.

The surviving directed mass is therefore at least
$$
              W+e_W-1-A-e_A-2|E(G)|/p.
$$
Reversal preserves weights, but a corner with several departures
could now carry weight greater than one. At each such corner with
current total $x>1$, divide its incident path weights by $x$ in
**both** directions. The directed loss $2(x-1)$ is at most twice
the original excess degree there. After doing this at most once
per corner the surviving mass is at least
$W-1-A-e_*-2|E(G)|/p$, sufficient for the same peeling proof.

For the minimum case, every nonempty proper induced subgraph has a
vertex of degree at most two. Otherwise it contradicts the choice
of order. Remove one minimum-degree vertex first, of degree at most
three by the minimum structure, then peel vertices of degree at
most two. Counting edges at removal gives $|E(G)|\le2n$.

## Spacing and returns

The splice bound for two routes from distinct corners of one cycle
continues to forbid an interior intersection or two hits on the
same earlier path interior. There is a change for the **terminal**
corners. In the torus argument the other endpoints may coincide.
Even then both routes and the shorter arc between the two distinct
departure corners form a simple cycle, using just one vertex on the
other block. Both blocks were present when the earlier was removed,
so the inequality
$$
                  d_M(x_i,x_j)+d_N(y_i,y_j)\ge M-2p
$$
still holds with one distance zero. Thus the same bound $8H/m$
holds on the number of departure corners for a specified target
block. It is unnecessary to treat the paths as a matching at
their far ends.

Consequently the steering argument still supplies the same return
indices. For the third ring, if the direct return through $B_u$
uses the incoming contact there, join the two paths directly at
that vertex instead of taking an arc. They are distinct paths,
since the blocks $B_t$ and $B_{u-1}$ differ and their interiors
are disjoint. This is a single-vertex turn at an unrestricted end.
It preserves simplicity and the parity rule for the three rings.
The same convention works for any coincident contact on closure.

This result controls the geometry of the returns. Arithmetic for
any application must permit the stated unrestricted turns and meet
its own bounds on block and link lengths.
