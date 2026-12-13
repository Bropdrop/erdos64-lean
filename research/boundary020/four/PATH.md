# No third contact with a ring

In the [four-position system](README.md), assume the host has no
simple dyadic cycle. Work in the simple graph of links $J$. A path
or ring is near if every turn it takes joins two adjacent positions
on the corresponding pentagon. Endpoints of a path take no turns.

**Theorem.** A simple near path edge-disjoint from a simple near ring
meets it in at most two vertices. The path can be part of a circuit
that repeats vertices elsewhere. Neither object needs to follow
the prescribed pairing.

Suppose there are three consecutive contacts $u,w,v$ on the path.
Call the two intervening subpaths gaps. At each end of a gap,
the link of the gap is adjacent to at most one of the two ring
positions, since these are adjacent on a pentagon. Call this
incidence active if such an adjacency exists.

Close a gap with either arc of the ring. The resulting ring is
simple since the interior of the gap misses the original ring.
Only its two ends could turn far. If just one incidence is active,
take the closing arc that turns near there. This gives one far
turn, impossible by the [length calculation](../chains/README.md).
Thus the two ends of a gap are either both active or both inactive.

At $w$ the two near pairs are disjoint and use all four positions.
They must be $12$ and $34$, so precisely one of the gap incidences
there is active. Hence one gap has both ends inactive. Closing it
with either arc gives exactly two far turns, forcing odd order
both times. Adding those orders shows the original ring is even.

For the active gap choose the closing arc turning far at its
first end. It must turn far at the other end too. Thus each gap
has length of parity opposite to the distance between its ends
on the even ring. These distances add modulo two. Close the two
gaps together with the arc from $v$ to $u$ avoiding $w$. This is
a simple even ring, near at $w$, far at the outer end of the
inactive gap, and possibly far at the other outer end. Both one
and two far turns are impossible at even order.

## Interlaced returns

Write a straight circuit in cyclic order. Call an interval between
two occurrences of a pentagon minimal if the only repeated vertex
in the interval is the coinciding pair of ends. It closes to a simple
near ring. Its interior turns are straight and the closing turn must
be $23$, since a lone far turn is impossible.

Suppose two minimal intervals have ends in order $x,y,x,y$ and
are the intervals from the first to the second occurrence of each.
Let $A,B,C$ be the three successive paths between these four
occurrences. Paths $A$ and $C$ have disjoint interiors. Indeed,
$A$ is a simple near path edge-disjoint from the near ring $B+C$
and already meets it at $x,y$. Thus the union consists of three
internally disjoint paths. At $x$ and $y$ the turns between $A,C$
are far. At each, one position is used by a closing $23$ and the
other is the unused member of the opposite straight pair. Thus
$|A|+|C|=(4^a-1)/3$ for some $a\ge2$. In particular the two minimal
rings have opposite parities.

Consequently **three minimal intervals cannot have ends in order**
$x,y,z,x,y,z$ with all three first occurrences starting their respective
intervals. Applying the preceding argument to $x,z$ would put $y$
in the interiors of both $A$ and $C$. This exclusion does not require
any assumption on the relative order of the other visits.
