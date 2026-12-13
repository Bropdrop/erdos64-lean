# Short routes through the remainder, including larger cycles

Let $G$ be finite simple of order $n$, cubic except for at most one
degree-two vertex. Greedily remove a shortest remaining simple cycle
until none remains, breaking ties arbitrarily. Take integers $p,m,H$
with $1\le p$, $6p<m\le H$. Classify the chosen cycles as earlier
(length below $m$), in the band (length $m$ through $H$), or later.
Write $A,W$ for the **numbers of vertices** of earlier cycles and
band cycles respectively, and $R=n-A-W$. The $R$ remaining vertices
include the later cycles and the final forest.

## The available corners

A route joins two band cycles by a simple path of length at most $p$
with interiors in the remainder of size $R$. Consider the following
sufficient condition, where $W>0$.
$$
          A+1+\frac{W+A+3R}{p}\ \le\ 0.30W.        \tag{1}
$$

**Proposition.** Under (1) there is a nonempty subfamily of the band
with a collection of routes between its distinct members, satisfying
the following conditions on each retained cycle of length $M$.

* At least $0.35M$ distinct corners have a route.
* For each other retained cycle, at most $8H/m$ corners have a
  route to that cycle. At most one corner has a route meeting the
  interior of any one previously chosen route, provided we count
  only intersections internal to both paths.

The first property follows in fact from the weaker assumption
that routes carry symmetric nonnegative weights with sum per
corner at most one and total **directed** weight at least $0.70W$.
The last property is geometric and holds for all the routes before
peeling. Interiors need not be disjoint across the whole collection.

### Symmetric weights

Start one unit of flow along each edge leading out of an earlier or
band corner, excluding both edges of its own cycle. There is one such
departure per corner except for at most one missing departure. On
the first visit to any earlier or band corner, stop. Everywhere
else choose uniformly among the edges other than the arrival edge.
For the estimates stop tracking a walk after $p$ steps.

In this construction the total mass crossing any directed edge,
summed over times $1,\ldots,p$, is at most one. Prove this by
induction on the time horizon. At a departure corner this is true
by stopping. At a remaining vertex of degree $d$, the possible
incoming directed edges other than the reverse number $d-1$.
Their total masses through the previous horizon are at most one
each and the transition probability is $1/(d-1)$. Consequently
the total step count with multiplicities weighted by the flow is at
most $W+A+3R$. The mass still unabsorbed at time $p$ is at most
$(W+A+3R)/p$. Absorption at earlier corners costs at most $A$,
again by the directed edge bound. Thus the departures from band
corners that arrive back in the band by time $p$ have total mass at
least
$$
               W-1-A-(W+A+3R)/p.                              \tag{2}
$$

Each such walk is a simple path between different cycles. A repeat
among interior vertices would give a cycle of length at most $p$ by
nonbacktracking, although after removing the earlier cycles every
cycle has length at least $m$. A return to the very same corner
also gives a short cycle. More generally, for two distinct corners
on a band cycle of length $M$, **every** simple path between them
with interior in the remainder and using no edge of the cycle has
length at least $M/2$. Indeed it and the shorter arc were available
when that cycle was greedily removed. These two paths form a simple
cycle, so their total length is at least $M$. This excludes returns
to the same cycle.

The weight of an individual directed route is the product of
$1/(d(v)-1)$ over its interior vertices. Reversal preserves this
weight. In particular all surviving weights are symmetric. This
method uses later cycles as part of the transport graph without
requiring their vertices to support turns in the band. The term $A$
in (2) pays for the earlier cycles that we avoid.

### Peeling

Keep the weights on undirected routes, counted once. Initially their
sum is at least $0.35W$. Delete any block having incident weight less
than $0.35M$, along with its routes. Repeat until stable. If all
blocks were deleted, the sum removed would be strictly less than
$0.35W$, impossible. The upper bound of one per corner now gives
the asserted availability.

## Packing the possible contacts

Two routes leaving different corners of the same block cannot meet
at an interior vertex. Splice the two initial segments, shortening
the resulting walk to a simple path of length at most $2p$ if needed.
This contradicts the $M/2$ lower bound. They also cannot end at a common corner on the other block.
That corner has at most one available edge, so the routes would
share an interior vertex unless both had length one, impossible
at distinct departure corners.

Likewise, fix one route of length at most $p$ and suppose routes
from two distinct corners both meet its interior. The two initial
segments and the portion between their meeting points have length
at most $3p<m/2$. They give a walk with all intermediate vertices
in the remainder, again impossible. This argument also applies
to returns meeting the same interior point.

Now take a pair of blocks, with the earlier of length $M$ and the
later of length $N$. Take one route to the other block per active
corner at either chosen side, counting only corners with such a route.
The paths are internally disjoint and have distinct corners at both
ends. Let $(x_i,y_i)$ be the resulting ordered pairs of cyclic
coordinates. For $i\ne j$ the shorter circular distances satisfy
$$
         d_M(x_i,x_j)+d_N(y_i,y_j)\ge M-2p.
$$
Indeed the two routes and two shorter arcs form a simple cycle
available when the earlier block was removed. On the product of the
two real circles with these circumferences, use the sum metric.
Open balls of radius $(M-2p)/2$ about the pairs are disjoint.
This radius is below half either circumference, so each ball is a
diamond of area $(M-2p)^2/2$. Their total area is at most $MN$.
Hence the number of corners on either chosen side is at most
$$
         \frac{2MN}{(M-2p)^2}<\frac{8H}{m}.
$$

## Steering a return despite occupied interiors

Use a simple path of distinct retained blocks $B_0,\ldots,B_t$ and
specified routes $P_i$ from $B_i$ to $B_{i+1}$, internally disjoint.
An extension rule may depend on the path so far and on the new
departure contact. Suppose the path has maximum length under this
rule. In particular **every** allowed departure along a route with
fresh interior to a fresh block would extend the path. The steering
argument concerns any collection of active departure corners at
$B_t$ for which this holds, excluding the incoming corner if there
is one. Take one allowed route per such corner.

To each departure assign a target index $s$.

* With no intersection with a previous route interior, its endpoint
  lies on a previous block $B_s$ by maximality. Use that route as
  the return.
* Otherwise stop at the first intersection $z$ with a route
  $P_{s-1}$. Follow that route from $z$ toward $B_s$. This gives
  a simple return of length at most $2p$. We will discard $s=t$.
  The return avoids all interiors of the suffix routes starting
  at $B_s$, so together with the suffix it gives a ring that can
  actually be lifted. In particular at $B_s$ one arrives at the
  original incoming contact, independently of the departure rule
  at that block.

At most $C=8H/m+1$ departures can have a given index, by the two
geometric bounds. Consequently if there are more than $KC$ such
corners there is a return with $t-s\ge K$ for any positive integer
$K$. If there are more than $(2K+2)C$ corners, choose returns with
$s<u$, $t-u\ge K$ and $u-s\ge K+2$. Indeed excluding the last
$K$ indices leaves more than $K+2$ distinct indices. Take the first
and last of them.

There is also a third ring using the two returns and an interval of
the path. If the return assigned $u$ goes directly to $B_u$, use
$B_s,\ldots,B_u,B_t,B_s$. If it first met $P_{u-1}$ at $z$, instead
use $B_s,\ldots,B_{u-1},B_t,B_s$, following $P_{u-1}$ up to $z$ and
reversing the fresh return prefix from there to $B_t$. In either case
there are at least $K$ ordinary interior turns strictly between the
two end blocks of the interval, and every joining path has length
at most $2p$. The two fresh prefixes have distinct departure corners
and cannot meet internally by the splice bound. Each avoids the old
routes until its first hit and the two hits, if present, involve
different routes. In the direct case, the terminal corner at $B_u$
cannot coincide with its contact for $P_{u-1}$, by the unique
available edge and disjointness from its interior. These facts
ensure the required interior disjointness on all three rings.

In a parity argument the common tail of $P_{u-1}$ in the second
case is used by both suffix rings and cancels modulo two. In
particular the relevant paths have their **actual** lengths,
including any truncation. One cannot use the full lengths of both
routes at an intersection.
