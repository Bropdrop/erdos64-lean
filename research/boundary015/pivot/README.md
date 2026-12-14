# Linked heptagons and nonagons at arbitrary degrees

**Theorem.** Fix $k=7$ or $k=9$. Consider a finite nonempty
collection of vertex-disjoint simple $k$-cycles in a simple graph.
Call them blocks and select edges between different blocks as links.
Assume at most one selected link joins any pair of blocks. On one
designated starting block require at least one link. On every other
block require a link at every vertex. Then the graph contains a
simple cycle of length $2^a$ with $a\ge2$.

A vertex may support many links. Extra chords and edges may be
ignored, and the cycles need not span the graph. The proof is
computer-assisted. The heptagon case removes the degree ceiling in
[the earlier result](../../boundary010/heptagon/README.md).

**Corollary.** Every nonempty finite graph of girth at least seven
with a spanning heptagon factor and total deficit
$\sum_v(3-\deg v)_+\le1$ contains a simple dyadic cycle.

Indeed there are no chords, and only one corner can lack a link.
Choose its block as the start if necessary. Two links between
the same blocks, including links that share one endpoint, would
give a cycle of length $2+d+e$ using the shorter distances on the
two blocks. Since $0\le d,e\le3$, this length must be seven or
eight. In the former case the distances are two and three. The
four-edge alternative for the distance three gives length eight.
Thus in a failure the simple quotient restriction holds.
For nonagons this first argument retains that restriction.
The [additional girth-nine proof](GIRTH9.md) removes it under a
girth bound, using further comparisons. For example, two parallel
links with both distances four would give lengths 10, 11 and 12
from the two arc choices and would respect girth nine.

## Turns and the periodic path

For a simple cycle of blocks count one outgoing link at each block.
When its incoming and outgoing corners have circular distance $d>0$,
the two contributions are $1+d$ and $1+k-d$. At a coincident
corner take just 1. Every sum obtained by independent choices gives
a simple cycle of this length. The two links at a coincident corner
are consecutive, and at distinct corners we use one simple arc.
Each block is visited once and the vertex sets are disjoint.

Take a longest path of distinct blocks starting at the designated
block, subject to a periodic rule on internal turns. The following
periods are read **backwards** along the path.
$$
\begin{array}{c|c}
 k & \text{successive allowed distance sets in reverse order}\\
 7 & \{1\},\{1\},\{1\},\{3\},\{2\},\{3\}\\
 9 & \{1\},\{1,2\},\{4\},\{2,3\}
\end{array}
$$
For example fix the first internal position to use the first
set and advance by one position to the left cyclically at each
subsequent block. A terminal block has no restriction until it
becomes internal. There is a path of at least two links. After
the first link any allowed turn gives a different neighbor from
the preceding block by simplicity of the quotient.

Call the penultimate block the pivot. Number its positions modulo
$k$ with its arrival at zero. Let $T$ be the set of allowed distances
at the terminal position if it were to become internal, and $D$ the
set at the pivot. These are the first two terms of a rotation of the
displayed backwards period. Index the blocks earlier than the pivot
by $x=1,2,\ldots$ in order back along the path. At each earlier
internal block let $p_x$ be its actual turn. Thus $p_1,p_2,\ldots$
use the remaining terms of the rotation.

## A complete set of departures

For each signed corner $c=\pm d$, $d\in D$, choose one link
at the pivot, including the actual path link to the terminal
block. These links lead to distinct blocks, none of them the
predecessor. There are two cases.

1. A **direct** link reaches an earlier block $x\ge2$.
2. Otherwise its target is a **child**. Replacing the last block
   by this child gives an equally long admissible path. At that
   child choose a departure link at every signed corner $f=\pm t$
   with $t\in T$, measured from its arrival at zero. None can
   return to the pivot. Each must reach an earlier block $x\ge1$
   by maximality, and all these targets are distinct for this
   child.

At least one pivot departure uses a child. Different children
may have common targets, including the same target corner.

Use a common coordinate system at each earlier block. Place the
forward link towards the pivot at zero, and choose the direction
of numbering so that the backward link is at $p_x$ when present.
At a starting block only the forward link is needed. Write a
return as $(x,i)$ where $i$ is its contact in this numbering.
Let $|i|_k$ denote circular distance from zero.

The single return closes a simple ring through the pivot with turns
$$
 |c|,\quad p_1,\ldots,p_{x-1},\quad |i|_k,
$$
and also $|f|$ if via a child. All but the last target turn form
a run of prescribed turns in the backwards period, starting with
the child turn if present. The number $r$ of prescribed turns is
$x$ for a direct link and $x+1$ for a child return.

## Long runs always work

For $r\ge48$ take as many complete periods of prescribed turns
as fit. At a positive turn the increment between long and short
contributions is $k-2d$. For $k=7$ each period supplies two
increments of one and one of three. After the ones the range
$[0,2]$ extends without gaps using a three and then any fives.
For $k=9$ there is at least one increment of one per period,
hence at least twelve ones in total. Every other increment is
at most seven. Thus in both cases the attainable sums fill the
whole interval from the shortest $L$ to the longest $U$, including
the arbitrary target turn. This uses that an increment at most
one more than the current interval width preserves full coverage.

A prescribed turn contributes $k-1-3d$ to $U-2L$. A complete
period contributes at least 3 for $k=7$ and at least 2 for $k=9$.
There are at least eight or twelve complete periods respectively.
The remaining prescribed turns and the target turn cost at most
$6\cdot3$ or $4\cdot4$ respectively, since a coincident turn costs
only one. Therefore $U\ge2L$, forcing a dyadic sum.

For $8\le r<48$ the [checker](check.py) tries every rotation
and every multiset of prescribed turns from the consecutive sets,
inserting one arbitrary target turn including zero. The recurrence
starts with the set $\{0\}$ and adds either contribution at each
turn, using only 1 if the turn is zero. Every case gives a dyadic
sum. It is valid to discard order at this step since the arithmetic
is a sum of independent choices. Consequently every return in a
failure has $r\le7$.

## Comparing the remaining returns

Two returns to targets $(x,i),(y,j)$ give a second simple ring.
If $x<y$, the part in the earlier blocks has turns
$$
             |i-p_x|_k,\quad p_{x+1},\ldots,p_{y-1},\quad |j|_k .
$$
Indeed the nearer target uses its **backward** edge and the farther
target its forward edge. Interchange the events for $x>y$.
For $x=y$ there is just the turn $|i-j|_k$.

For returns via the same child add only the child turn $|f-g|_k$
between the departures. For different pivot departures $c,e$ add
$|c-e|_k$ and one arrival-to-departure turn for each child used.
These are simple rings. The intervening prefix segment is disjoint
from the pivot and its children. A common target is used just once.
The two targets cannot coincide for siblings, nor for two direct
links, by the simple quotient assumption. Therefore even the
shortest comparison has at least three blocks.

For completeness the checker tries every phase and all choices of
$p_1,\ldots,p_6$. A shorter prefix can be padded by arbitrary
permitted turns since no test on actual returns needs a missing
turn. All direct and child returns are listed using every eligible
target up to the bound on $r$ and all $k$ possible contact labels,
rejecting any single return whose ring lifts to a dyadic cycle.
For a child the checker combines a return at every requested corner
and checks target distinctness and every sibling comparison.
Finally it takes one direct return or one complete child group
at each required pivot corner, checking all cross comparisons.
At least one group must be a child. This allows additional
configurations that might be unrealizable by one graph. Every
actual maximal path without a dyadic cycle would survive.

Run the following from the repository root.

    python3 research/boundary015/pivot/check.py

| $k$ | Prefix assignments per phase | Visited joint search nodes by phase | Complete survivors using a child |
|---|---:|---|---:|
| 7 | 1 | 33, 25, 9, 9, 14, 17 | 0 |
| 9 | 8 | 366, 164, 592, 141 | 0 |

No simultaneous set of departures survives, proving the theorem.
