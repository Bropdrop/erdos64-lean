# Contacts dispersed over many other paths

This finishes [the path-packing theorem](PATHS.md). We
work first in its stationary law rooted at a marked vertex
$x_0$ of a ray $X$. Retained contacts are disjoint paths
of length at most $r$ with no marked interior. We know
that with positive probability $x_0$ is in a contact to
a **different** ray. We also know by the [paired argument](PAIR.md)
that for any fixed other ray the contacts to it have zero
upper density in both directions on $X$.

The construction below uses long sections as adjustable
paths between much shorter sections. At any fixed scale
we transfer finite witnesses to the finite graphs before
using an average degree theorem. The number of available
scales is important. We do not seek a finite dense
subgraph just by examining degrees in an infinite graph.

## Positive frequency and many destinations

Let $P$ tend to infinity through powers of two. In the
$4P$ positions $-2P,\ldots,2P-1$ let $m_Y$ count the
external contacts to another marked ray $Y$. Then
$$
                   \mathbb E\sum_{Y\ne X}m_Y^2=o(P^2).         \tag{1}
$$
In fact the left side counts in expectation ordered pairs
of positions having the same external target ray. For
each first position, shift it to the origin. If it has an
external contact, the fraction of positions in $[-4P,4P]$
having the same target tends to zero almost surely.
Apply bounded convergence and sum over first positions.
In particular $\max_Y m_Y/P\to0$ in probability. The
maximum here can change with $P$.

Use the [bounded piece types](README.md#the-small-pieces-on-the-path)
with their disjoint selection rule. Enlarge the ball size
test at each center to radius $2b_0+r$ for pieces of
order $b_0$, still with a finite bound $B$ by countability.
There is an event of positive probability on which
both the conditional frequency of external contacts and
the conditional frequency of **one fixed piece type**
are bounded below by one positive constant. Indeed the
first conditional frequency is positive on a positive
probability event. The union over types with positive
conditional frequency has probability one. Take a
countable choice of lower bounds.

Fix four passages of this type with signed difference two
and the integer $C$ from the speed proof. A pair of copies
with the same offsets on the path can add $C$ or $C+2$
to the path length. Take a sufficiently small fixed
$\beta>0$. Write
$$
 k=\lfloor\beta P\rfloor,\qquad w=\lfloor k/16\rfloor,\qquad
 s=P-(C+1)k .
$$
Require $|s-P|\le P/16$, $\beta<1/16$, and choose $\beta$
small enough that the central interval $[-P/4,P/4]$
can supply $8k$ disjoint pieces of this type on the above
event for all large $P$. This last choice is possible by
the uniform subinterval frequencies and bounded greedy
loss in the speed proof. Each piece meets $X$ only in
its own interval between its ports, and these intervals
are disjoint and contained in the central interval.

Use two integer windows of radius $w$ centered at
$-P/2$ and $-P/2+s$. They are on opposite sides of the
central interval. Each contains at least a fixed positive
multiple of $P$ external contacts on our event for all
large $P$. By (1), given **any fixed** integer $T$,
with probability bounded below independently of $T$ for
all sufficiently large $P$ depending on $T$, we have the
$8k$ central pieces and can select $T$ contacts from each
window to a total of $2T$ distinct other rays. Indeed,
with probability tending to one no target accounts for
as much as $1/(2T)$ of the required lower contact count
in either window. This argument does not condition (1)
on any subsequent random choice of blocks.

## A finite collection of candidate blocks

The following weaker requirements are finite ball events
at the center of a marked block of $4P$ vertices.

* The indicated block exists, with $8k$ such pieces
  avoiding its vertices outside their own port intervals.
  The pieces and intervals are pairwise disjoint. The ball
  size tests are included.
* There are the indicated $2T$ retained contacts. Each
  target vertex has at least $4P$ further marked steps
  available in both directions, and no target is within
  $4P$ marked steps of the center or of another target.
  Distances here follow marked edges in either direction.

The requirements hold in the limit with the lower
probability just proved. There is no test of whether
two vertices are on different full paths in a finite graph.
The event only tests bounded sections and finite graphs
within a bounded radius at fixed $P,T$. By convergence
and the positive probability of a marked root, there is
a constant $\theta>0$, **independent of $T$**, such that
for every fixed $T$, sufficiently large fixed $P$ and
then sufficiently large finite index, at least $\theta n$
vertices can serve as centers. We use realizations of the
contact priorities attaining the bound, which exist by
averaging. Constants can be decreased once to allow for
rounding and convergence.

Divide each marked path into consecutive blocks of $4P$
vertices using a uniform random phase on each path.
Discard incomplete end blocks. Each candidate center
becomes an actual block center with probability $1/(4P)$.
Fix phases giving at least $\theta n/(4P)$ candidate
blocks. Write $N$ for the total number of full blocks,
so there are at least $\theta N$ candidates. Each retains
one choice of its witnesses. Each target lies in a full
block by its end buffers. Its block differs from the
candidate block, and all $2T$ target blocks for that
candidate are distinct.

## Keeping disjoint adjustable passages

Let $d\ge1$ be an absolute constant such that every finite
simple dyadic-free graph of order $v$ has at most $dv$
edges. We use Liu and Montgomery, [Corollary 1.3](https://arxiv.org/abs/2010.15802v2),
as in [packet 041](../../boundary041/recursive/UNIVERSAL.md#relation-to-earlier-results).

Choose two small positive constants $c,p$ with
$$
       c+p<1,\qquad B(c+p)<1/32,\qquad
                         dp< c\theta/8 .
$$
Independently for each full block make it a connector
with probability $c$, a branch with probability $p$, and
unused otherwise. Call branches and connectors active.
In each branch partition the block into
$J=\lceil64/\beta\rceil$ consecutive cells of nearly equal
order and keep one uniformly chosen cell as the branch
path. For large $P$ it has length at most $k/4$ and every
target in the block is retained with probability $1/J$
conditional on the branch designation.

Conditional on a candidate being a connector, each window
fails to give a contact to a retained branch path with
probability $(1-p/J)^T$. Choose $T$ so that twice this
number is less than $1/8$. The choices are in the order
$\beta,\theta,B,c,p,J,T$, then $P$ and then the finite
graph, with $B$ already fixed in choosing $\beta$.

Drop a candidate's central piece if the ball of radius
$2b_0+r$ at its center touches any other active block.
Conditional on the connector designation, the probability
of this loss per piece is at most $B(c+p)$ by a union
bound. The expected number lost among $8k$ pieces is
less than $k/4$. Thus the probability of losing at least
$4k$ is less than $1/16$. These bounds require no
independence between the losses and the window tests.

Call a candidate successful if it is a connector with
both windows successful and fewer than $4k$ pieces lost.
Choose one contact per window to the retained branch
paths. They end on distinct branches. Discard pieces
meeting either of the two chosen contacts, at most
$2(r+1)$ further pieces by disjointness. For large $P$
we may still take $2k$ pieces. Use their alternatives
in $k$ pairs between the two windows, travelling straight
on the marked section elsewhere.

Here is the full disjointness check for **different**
successful connectors. Marked blocks are disjoint,
and no contact can be used in reverse by a second
connector since the target is a branch. The contacts
have globally disjoint vertex sets
with interiors off all marked paths. The retained pieces
avoid other active blocks. If two retained pieces from
different connectors met, their centers would be at
distance at most $2b_0$, ruled out by the ball test.
A retained piece meeting a contact used by another
connector would be within $b_0+r$ from its center to the
other connector's marked block, again impossible. Within
a connector, the only marked vertices of its own block
used in a changed passage belong to the corresponding
port interval. Thus a traversal gives a simple path
meeting the branch paths only at its two designated ends.
Alternative passages in one piece need not be disjoint.

## Exact lifting at the common scale

Make a multigraph on the branches with one edge per
successful connector. For an edge let $D$ be the distance
along its block between the two chosen contacts and let
$u,v$ be their lengths. Then $|D-s|\le2w$ and
$1\le u,v\le r$. The connector paths include all lengths
$$
                  D+u+v+Ck+2t,\qquad 0\le t\le k .
$$
Their midpoint differs from $P$ by at most $2w+2r\le k/4$
for large $P$. In particular all integers of their parity
in $[P-k/2,P+k/2]$ are available.

On each branch path number the vertices consecutively,
starting at zero, and add a uniformly random offset bit
to all numbers on that branch, independently across
branches. Retain a connector if its path length parity
equals the sum of its two endpoint numbers modulo two.
The retention probability is $1/2$ since its branches
are distinct. The expected number of retained edges is
at least $c\theta N/4$, by the preceding success bounds.
The expected number of branches is $pN$. Hence we may
fix an outcome in which retained edges outnumber $d$
times the number of branches. This uses linearity of
expectation on the difference, allowing arbitrary
dependence among the successful connectors.

Consider any simple cycle of $h\ge3$ retained edges, or
two parallel edges with $h=2$. Traverse each visited
branch between its two ports on its branch path. Coincident
ports would just give length zero. Let $A$ be the sum of
these lengths, at most $hk/4$. The sum of the connector
parities is $A$ modulo two, since each branch offset
occurs twice. All connector choices are independent.
Their total lengths form an interval of step two with
minimum at most $h(P-3k/4)$ and maximum at least
$h(P+3k/4)$ by the midpoint estimate. Thus for large $k$ we can choose the
exact total $hP-A$, which has the correct parity.
The resulting cycle has length $hP$ and is simple.
Each branch is visited only once and the preceding
disjointness check accounts for every internal vertex.
In particular two parallel edges would give the forbidden
power $2P$.

The [Lean theorem](../../../Erdos64/BlockCosts.lean) proves this
exact length selection with the single global parity condition.
Its graph corollary takes simple-cycle realization as a hypothesis.
The disjointness and construction above establish it on paper.

The retained graph is consequently simple. The edge
count and the cited average degree theorem supply a
simple cycle with $h$ a power of two at least four.
Its lift has length $hP$, again a power of two. This
contradiction finishes the dispersed case and the
[path-packing theorem](PATHS.md).
