# Intervals at the scale of their two arms

Take a finite simple graph $G$. Let $P$ be a longest simple path
joining two prescribed vertices, or a longest simple cycle of its
parity. Open a cycle at one edge for the linear order, retaining
that edge in replacements. Take $t\ge2$ disjoint nonempty connected
sets off $P$, called labels.

Use a family of $m$ pairwise vertex-disjoint intervals of $P$.
From each interval's two ends there are arms of positive lengths
$p_i,q_i$ to **different** labels. An arm is a simple path meeting
$P$ only at its initial end and the union of the labels only at
its final vertex, called its gate. The arms of the family are
mutually disjoint except for possibly shared gates. If $d_i$ is
the length of the interval in edges, suppose
$$
                              d_i\le p_i+q_i .                \tag{1}
$$

**Theorem.** If all inequalities are strict, then
$$
 m\le 5t^{3/2}\quad\text{for paths},\qquad
 m\le10t^{3/2}\quad\text{for cycles}.                        \tag{2}
$$
There is no girth, minimality, degree or cycle-exclusion hypothesis
in (2). In particular it allows arbitrarily long intervals, and
the arm lengths may vary.

For the equality cases let $G$ be any subgraph of an
[ordinary or one-deficit minimum](../../boundary035/flow/README.md),
in particular the internal graph of the
[return reduction](../../boundary034/rotations/BRIDGE.md)
when the one-deficit minimum is used. Suppose the lengths $d_i$
where equality holds range over at most $s\ge1$ different powers
of two. Then
$$
 m\le9s\,t^{3/2}\quad\text{for paths},\qquad
 m\le18s\,t^{3/2}\quad\text{for cycles}.                     \tag{3}
$$

For direct attachment edges and intervals of one or two edges,
(3) applies with $s=1$. Thus in the minimum setting the
[mixed interval bound](../hubs/DENSITY.md) can use the constants
$9,18$. The same constants apply to piercing these direct mixed
intervals by positions, using the earliest-right-endpoint rule.
For longer arms the theorem requires the stipulated simultaneous
arm disjointness. The proof uses switches on two, four and six
intervals and rules out equality by minimality at the **actual
gates**, even though the labels themselves may contain many
distinct gates.

## Making every switch strict

Fix a spanning tree in each label. For the cycle case record for
each interval the parity of $d_i+p_i+q_i$ plus the depths of both
gates in their trees, with arbitrary fixed roots. Keep a larger
bit class, losing at most a factor two. There is no such loss
for paths.

In the minimum setting, fix a length $d$ for the equality cases.
Between the actual gates we have connections of length $2d$ by
joining both arms to the interval. They have disjoint interiors
missing all gates. They give a simple graph on the gates, since
a repeated gate pair gives a simple cycle of length $4d$.
Every nonempty subgraph has a vertex of degree at most two,
as in the [equal-length test](../../boundary037/hubs/README.md).
Indeed a subgraph with minimum degree at least three would have
a dyadic cycle by order minimality, since its gate set omits
the interiors of these connections. Expansion by the uniform
power $2d$ would give a simple dyadic cycle in $G$.

Peel vertices of degree at most two, orienting each edge toward
its later end in the deletion order. Color the at most two
edges going out at a vertex differently. Each of the two color
classes is a forest, since the earliest vertex of any cycle
would have two outgoing edges of its color. Thus we can split
the equality cases into at most $2s$ forests, each at a single
length. Put the strict cases into any one class and keep a
largest class, losing at most a factor $2s$. If there are
only strict cases, use no splitting.

Now partition the $t$ labels uniformly into $r=\lfloor t/2\rfloor$
rows and $c=\lceil t/2\rceil$ columns. Some partition keeps at
least a quarter of the current list by requiring the initial
label to be a row and the final label to be a column. This uses
$rc/(t(t-1))\ge1/4$. Represent each remaining interval by
its row-column edge in the circular order along $P$, taking
the last interval to precede the first also on a path.

Take an auxiliary simple cycle of even length $l$, allowing
also two parallel edges as a cycle of length two. Remove the
selected intervals and join each pair of starts having the same
row via their arms and the tree path between their gates. Do
the same for ends having the same column. Each label is used
once, the tree path may have length zero, and all routes are
disjoint off $P$. The total number of added edges is at least
$\sum(p_i+q_i)$ over the selected intervals. Equality with
the removed length would force every selected interval to
satisfy equality in (1), and the two gates at every repeated
label to coincide. The cycle would therefore appear on the
gates in the selected forest, impossible. Thus the increase
is strict. On a cycle of $G$ it is even because its parity
is the sum of an even number of equal bits.

## The order test

Whenever the resulting traversal is connected it gives a
strictly longer simple path or cycle of the required kind.
For testing connectivity on a path add a temporary link
between its terminals and remove it afterwards. If $\sigma$
is the circular successor on just the selected edges, $R$
pairs equal rows and $Q$ pairs equal columns, the test is
that
$$
                            R,\quad\sigma Q\sigma^{-1}
$$
form one connected union on the selected edges. Indeed the
retained segment after an interval leads from its end to the
start of the next interval. Contracting those segments gives
exactly this pair of matchings on the starts, as in the
[general switching calculation](../hubs/DENSITY.md#when-does-a-switch-give-one-path-or-cycle).
All vertices before expansion have degree two and the expanded
paths have disjoint interiors. Connectivity therefore suffices.

For parallel edges the test always succeeds, so the bipartite
graph is simple. On four edges the cyclic shift interchanges
the two nonalternating perfect matchings and preserves the
alternating one. As $R,Q$ are different, only the two
nonalternating matchings can prevent connectedness. Every
rectangle must occur in its cycle order.

Consequently given two rows $A,B$ we may number their $k$
common columns so that their edges occur in the order
$$
                         A_1,\dots,A_k,B_k,\dots,B_1,        \tag{4}
$$
where a subscript is the column number. Indeed for any column
$i$ the two edges in another column must lie on the same
side of the pair $A_i,B_i$ on the circle. On the arc from
$A_i$ to $B_i$ their order has $A$ first, and on the other
arc $B$ first. All such pairs on one arc are nested by the
rectangle rule. This proves (4), and the same rule holds
after exchanging rows and columns.

## Six edges force an extreme or neighboring pair

Suppose a third row $C$ meets two of these common columns
$v<u$. We claim
$$
                  v=1\quad\text{or}\quad u=k
                              \quad\text{or}\quad u=v+1.     \tag{5}
$$
Otherwise keep five columns in (4), with $v,u$ in positions
two and four, and renumber these columns from one to five.
Restrict first to the edges in columns two and four on the
three rows. By (4) with rows and columns exchanged, the
column-two edges come in a group followed by the column-four
edges in reverse row order. In this listing row $B$ precedes
row $A$ in column two, since the four edges of these rows
are in order $A_2,A_4,B_4,B_2$. Inserting row $C$ into this
row list gives exactly three possibilities.

In the table, the second column lists six edges in their
actual circular order, starting wherever convenient. In rows
one and two use the additional column one or five respectively,
whose two edges are consecutive in the restricted list by (4).
In row three use column three, whose edges lie between $A_2,A_4$
and $B_4,B_2$ respectively. The six edges form a simple
bipartite cycle. The last column follows alternately $R$ and
$\sigma Q\sigma^{-1}$ on them, returning to the start.

| Restricted order | Six selected edges | Alternating tour |
|---|---|---|
| $A_2 C_2 C_4 A_4 B_4 B_2$ | $C_2 C_4 A_4 B_2 B_1 A_1$ | $C_2 C_4 B_1 B_2 A_4 A_1 C_2$ |
| $A_2 A_4 B_4 C_4 C_2 B_2$ | $A_4 A_5 B_5 C_4 C_2 B_2$ | $A_4 A_5 C_2 C_4 B_5 B_2 A_4$ |
| $A_2 A_4 C_4 B_4 B_2 C_2$ | $A_3 A_4 C_4 B_3 B_2 C_2$ | $A_3 A_4 B_2 B_3 C_4 C_2 A_3$ |

In each case the switch is connected, a contradiction.
This proves (5) without an assumption on the order of any
other edges.

## Counting

Let $M$ count the retained edges. Let $k$ range over
common-column counts of row pairs, and let
$B=\sum k$, $T=\sum\binom{k}{2}$. For each row pair at
most $3k$ column pairs satisfy (5). Every rectangle whose
columns share at least three rows must be of this kind.
The remaining rectangles contribute at most one per
unordered column pair. Hence
$$
 \begin{aligned}
 T&\le3B+\binom c2,\\
 B^2&\le\binom r2(2T+B)\le (r^2/2)(7B+c^2),\\
 B&\le (7/2)r^2+rc/\sqrt2.
 \end{aligned}
$$
The sum of squared column degrees is $2B+M$, so
$$
 M^2\le c(2B+M),\qquad
 M\le c+\sqrt{rc(7r+\sqrt2\,c)}
       \le c+1.03t^{3/2}.
$$
For the last step use $rc\le t^2/4$ and
$7r+\sqrt2\,c\le(7+\sqrt2)t/2$. For $t\ge36$ we have
$8(c+1.03t^{3/2})\le9t^{3/2}$. Restoring the factors of
four for the partition, possibly two for parity and at
most $2s$ for the forests proves (2) and (3) in this range.

For $2\le t<36$ we may skip the forest selection. Split
the equality cases only by length, assigning the strict
ones to any class. After the possible parity restriction
no ordered label pair occurs twice in a class. Indeed use
the parallel-edge switch with that pair as row and column,
before requiring a global bipartition. A strict increase is
impossible, and equality would give two connections of
length $2d$ between the same actual gates, again impossible.
Thus each class contributes at most $t(t-1)$ intervals before
restoring parity. This suffices for (3). For (2), the same
count without a length split suffices when $t\le25$. For
$26\le t<36$ use $4(c+1.03t^{3/2})\le5t^{3/2}$ as in the
large case.

## A cost for all arms together

Keep the same $t$ labels and write $D$ for the length of $P$.
At any set of distinct positions take one arm per position
as above, requiring the arms mutually disjoint except for
possibly shared gates. There is no pairing assumption here.
Write $p_i$ for the length of the arm at index $i$.

* For a longest terminal path we can omit at most
  $15t^{3/2}+2$ positions so that the remaining arms satisfy
  $\sum p_i\le D/2$.
* For a longest cycle of its parity we can omit at most
  $50t^{3/2}+4$ positions so that $\sum p_i\le D$.

Indeed consider every interval with endpoints at two of
the positions with **different** labels and spacing less
than the sum of their arm lengths. A largest disjoint family
satisfies (2). Mark at most $5t^{3/2}$ positions on the path,
or $10t^{3/2}$ on the cycle, meeting all such intervals.
For this, mark the first right endpoint of a remaining interval
and discard all intervals hit by it, repeatedly. The intervals
supplying the marks are disjoint.

In each remaining unmarked run, different labels thus give
spacing at least the sum of the two arm lengths. The same
is true for one label on the path by maximality, joining the
gates in its tree. On a cycle split into two classes by parity
of index plus arm length plus gate depth. The same-label
comparison works within each class since it preserves parity.
Thus in any one run, within each relevant class, the intervals
of radii $p_i$ centered at the indices $i$ have disjoint
interiors. Omit the first and last such index in that class
and all remaining intervals of radii $p_i$ lie within the run.
With $z$ marks there are at most $z+1$ runs in the linear
listing. Omitting the marked positions too gives the stated
budgets, and summing the disjoint lengths $2p_i$ proves
the assertions.

In the minimum setting, suppose every arm has length at
least $h$, where $h\ge1$ is a power of two. The number of
positions with these arms, before any omissions, is at most
$$
 \begin{cases}
    D/(2h+1)+18t^{3/2}+1 &\text{on the path},\\
    2D/(2h+1)+54t^{3/2}+2 &\text{on the cycle}.
 \end{cases}
$$
Indeed use (3) with $s=1$ to hit all mixed intervals of
spacing **at most** $2h$, since equality in (1) can now
occur only at $2h$. For same-label comparisons as above,
equality of spacing and route length at $2h$ would close
a simple cycle of length $4h$, impossible. Thus the remaining
spacing in a run is at least $2h+1$, within each class
on the cycle. A class in a run of length $L$ has at most
$1+L/(2h+1)$ positions. Sum over the runs and include the
marked positions to get the bounds.

These conclusions include arms ending at individual vertices
of high degree, taken as singleton labels. Routes that merge
before reaching their labels may fail the required arm
disjointness.
