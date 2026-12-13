# Eleven-cycle factors at girth eleven

**Theorem.** If a finite nonempty simple graph has girth at least
eleven, a spanning eleven-cycle factor and total deficit
$\sum_v(3-\deg v)_+\le1$, then it has a simple cycle of length
$2^a$ for some $a\ge2$. Degrees can be arbitrarily high.

In fact we only need a finite collection of disjoint eleven-cycles
with an edge to a different block at every corner except on one
starting block where a single such link suffices. The collection
must be nonempty and the host graph must have girth at least
eleven. In the spanning case use the block with the possible
exceptional vertex as start. Girth excludes chords.

## Rules and large suffixes

We use the [pivot argument](../../boundary015/pivot/README.md)
and its [parallel-link extension](../../boundary015/pivot/GIRTH9.md),
with the following changes. A turn at distance $d>0$ gives either
$1+d$ or $12-d$, including one link. A coincident turn gives
just 1. A ring of distinct blocks, including two blocks joined
by different parallel links, lifts to a simple cycle for each
such choice because arcs used in different blocks are disjoint.
A turn of length zero joins two incident links without an internal
edge. In a failure every such sum is at least eleven and none
is dyadic. In particular two parallel links have contact distances
summing to at least nine, so both distances are at least four.
At most two links join any pair, since three pairwise distances
of at least four do not fit around an eleven-cycle.

Choose a longest path of distinct blocks starting at the designated
block. Use the following periodic turn schedule, read **backwards**.
$$
          \{1\},\quad \{1,2\},\quad \{5\},\quad \{3,4\}.
$$
Use the first set at the first internal turn and then move one
place left cyclically. There is a path with two links since a
distance-one departure cannot return to the first block. The
schedule applies at internal positions and also to a proposed
extension at the terminal position.

A ring with $r\ge32$ consecutive prescribed turns and one arbitrary
turn always gives a dyadic cycle. For the shortest and longest
sums $L,U$, a positive turn contributes $10-3d$ to $U-2L$.
Every complete period contributes at least four. At most three
remaining prescribed turns and the arbitrary turn together cost
at most twenty, since even a coincident turn contributes $-1$.
Hence $U\ge2L$. Also at least eight complete periods supply eight
increments of one from distance five. These fill $[0,8]$.
Every other increment is at most nine, so adding each extends
the filled interval without a gap. Thus every integer in $[L,U]$
occurs. For $11\le r\le31$ the function `long_runs` in the
[checker](eleven.py) verifies all phases and all multisets of
permitted turns with one extra turn of distance zero through
five. It builds attainable sums by independent addition of the
one or two weights at each turn. No ring survives.

## Short return coverage

The pivot is the penultimate block. Take the terminal allowed
set $T$ and the pivot set from consecutive positions of a rotation
of the backwards period. Set the pivot arrival at zero and orient
its labels to make the actual departure positive. For each phase
use the list starting with this actual departure. All other listed
corners lie in the allowed set up to sign.

| Phase | $T$ | Pivot distances | Signed pivot lists |
|---:|---|---|---|
| 0 | 1 | 1, 2 | $(1,-1,2,-2)$ or $(2,1,-1)$ |
| 1 | 1, 2 | 5 | $(5)$ |
| 2 | 5 | 3, 4 | $(3,-3,4,-4)$ or $(4,3,-3,-4)$ |
| 3 | 3, 4 | 1 | $(1,-1)$ |

For clarity the following describes the exact inputs to the
comparison test. Earlier positions have indices $x=1,2,\ldots$
back from the pivot. Put the forward contact at zero, the
backward at the actual turn $p_x$ whenever present. A previous
target $(x,i)$ means its contact has label $i$ modulo eleven.
Use $|z|_{11}$ for the shorter distance from zero.

* A departure at $c$ can return directly to $(x,i)$ with
  $x\ge1$, or reach a child outside the prefix. The first must
  use the actual child. For a direct return the ring has turns
  $|c|,p_1,\ldots,p_{x-1},|i|_{11}$.
* A child gives another longest path with the same pivot.
  Choose a link at every signed corner $f$ of absolute distance
  in $T$ from its arrival. Each returns to the prefix or the
  pivot by maximality. A positive target gives the preceding
  turn word with $|f|$ added. A return to the pivot at corner $i$
  is labeled $(0,i)$ and uses turns $|f|,|i-c|_{11}$.
* For positive targets $x<y$ with labels $i,j$ the intervening
  turns are $|i-p_x|_{11},p_{x+1},\ldots,p_{y-1},|j|_{11}$.
  If $x=0<y$ replace the first by $|i|_{11}$. For equal targets
  use just $|i-j|_{11}$. A comparison within one child adds
  the turn $|f-g|_{11}$ for its two exits.
* Between groups using different children or direct links compare
  all routes to positive targets. Each route leaves its pivot
  corner and takes its child turn, if any. Also allow the reverse
  of any pivot return from that same child as an alternative
  entry, measuring the child turn from this entry. Add the
  intervening target turns, the distance between the pivot
  departure corners and each child turn used. The result is a
  simple ring since the prefix and different children are disjoint.

Two pivot departures $c,d$ can reach the same child only in
phases 0 and 2. Use a common orientation there, and let the
second arrival have signed offset $s$ from the first. Try
$s\in\{-5,-4,4,5\}$ with $|s|+|c-d|_{11}\ge9$.
If $|s|\in T$, select the other pivot link as the departure
at the other arrival in each group. Thus the first group has
a return $(0,d)$ at $s$ and the second a return $(0,c)$ at
$-s$, using corner labels modulo eleven. When $|s|\notin T$
there are no such returns. There is no third parallel link,
so these prescriptions are simultaneous for every shared child.
The two groups have exits at offsets $\pm1$ or $\pm5$, whose
pairwise differences cannot equal $s$ modulo eleven. For each
pair of positive-target exits add just the shared child turn
$|f-g-s|_{11}$ to the intervening turns. This ring omits the
pivot. The distinct-group test or a successful shared-child
test suffices for compatibility, so ignoring global consistency
of child identities only enlarges the search.

The long-run result leaves $x\le10$ for direct and $x\le9$ for
child returns. Thus all tests use only $p_1,\ldots,p_9$.
The checker enumerates all assignments to these positions,
padding a shorter prefix if necessary, all target labels and
all allowed return groups, rejecting each forbidden ring.
Within a child all sibling pairs are tested. Every newly added
group must pass against every earlier group. All actual choices
in a failure are represented.

    python3 research/boundary016/uniform/eleven.py

| Phase | Prefix assignments per list | Joint nodes in list order |
|---:|---:|---|
| 0 | 16 | 1652, 256 |
| 1 | 32 | 32 |
| 2 | 16 | 1950, 2016 |
| 3 | 32 | 112 |

There are no complete survivors. This computer-assisted argument
does not require any earlier graph census or smaller-order bound.
