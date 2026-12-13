# Two-edge links between pentagons, including parallel links

**Theorem.** In a finite simple graph take vertex-disjoint pentagons
and a nonempty family of paths of length two between different
pentagons. The paths have pairwise disjoint interiors outside all
pentagons. Use at most one path at each pentagon vertex, and use
every vertex of every pentagon except possibly on one pentagon.
Then the graph contains a simple cycle of power-of-two length at
least four.

This is a written proof. It removes the one-link-per-pair assumption
of the [two-edge case of packet 019](../../boundary019/plain/README.md).
It uses neither order minimality nor a bound on ambient degrees.

## Rings and a 16-cycle

Form the loopless multigraph $J$ on the pentagons, with one edge
for each given path, called a link. A ring visits distinct blocks
(pentagons) in cyclic order with specified links. It can also
consist of two parallel links. A turn at a block uses distinct
positions by hypothesis. Call the turn *near* if the two positions
are adjacent on the pentagon and *far* otherwise.

Suppose there is no dyadic simple cycle in the original graph.
For a ring of $m\ge2$ blocks each near turn contributes 3 or 6
edges, counting one outgoing link, and each far turn contributes
4 or 5. All choices give actual simple cycles by disjointness
of the blocks and link interiors. Thus

* a ring cannot have just one far turn, since all integers
  strictly between $3m$ and $6m$ not divisible by three occur,
  including the least power above $3m$,
* a ring with two far turns must have $3m+1$ a power of four,
  in particular $m$ odd and at least five. Indeed the entire
  integer interval $[3m+2,6m-2]$ occurs, so the least power above
  $3m$, even and strictly below $6m$, can miss it only at
  $3m+1$. A power of two congruent to one modulo three is a power
  of four.

Consequently parallel links must be near at both ends and no
three links are parallel. Call a pair of parallel links a
*double*, and a link without a parallel partner a *single*.
Every all-near ring of at least three blocks using a member
of a double has odd order at least five. Switching to the other
member changes exactly two turns from near to far. At each end
the other link of the ring and the parallel partner occupy the
two distinct neighbors of the old position, which are far apart.

**Doubles form a matching on the blocks.** Suppose there are
doubles between $A,B$ and between $B,C$. These blocks are distinct.
At $B$ the cyclic order of the five positions, up to reversal
and renaming, is $a,a',c',c,s$, with $a,a'$ facing $A$ and
$c,c'$ facing $C$. Use the edge $a'c'$ and the two-edge path
$c,s,a$. At $A$ join the two contacts by their single edge,
and at $C$ join the two contacts by the complementary four-edge
arc. All four links together contribute eight edges. The two
disjoint paths in $B$ each go from an $A$ link to a $C$ link,
so the result is one simple cycle, of length
$$
                           8+3+1+4=16.
$$
This also works if an exceptional block is involved.

## Comparing returns

Choose a nonisolated starting block $v_0$, taking the exceptional
block if it is nonisolated. If it is isolated, it is irrelevant.
Among simple paths in $J$ from this start that turn near at every
internal vertex choose a **longest** one, $v_0,\ldots,v_t$, with
its specified links. The path has at least one edge. Every visited
block other than the start has a link in each position.

Here is a comparison used several times. On a prefix ending
at $v_b$, take two routes from $v_b$ to earlier blocks $v_d,v_l$.
Their interiors are disjoint from the prefix and each other.
Both routes turn near internally and at departure relative to
the incoming prefix link. Their departures are far from each
other. Require that each route closes with the forward prefix
from its target to $v_b$ into a ring, possibly using a parallel
pair. Then

1. Both closures are all-near, since only the target turn could
   be far.
2. The **two closure orders have opposite parity**. Combine the
   routes with the prefix segment between their targets. The
   turn at $v_b$ is far. With different targets the earlier
   target turns near by part 1, so the later one must turn far
   to avoid just one far turn. With the same target the two
   routes alone give the ring and that target must turn far.
   All these comparisons use distinct links, since the departures
   differ and the route interiors are disjoint off the prefix.
   The ring therefore has two far turns and odd order. With route
   lengths $f,g$ in links its order is $f+g+|d-l|$, of the same
   parity as the sum of the closure orders $f+b-d$ and $g+b-l$.

## Last and penultimate blocks

At $x=v_t$ the two exits near the incoming contact are far
from each other. They must hit the prefix by maximum length.
Their targets are different, since parallel links must be near.
At most one can go to the predecessor $y=v_{t-1}$.

**Every longest path ends with a member of a double.** Otherwise
both exits hit $v_i,v_j$ with $i<j\le t-2$, so $t\ge3$.
By comparison at $x$ the two closures have opposite parity.
Regard these same closures as coming from routes starting at
$y$ and going through $x$ to $v_i,v_j$. The other exit at $y$
near its incoming contact is far from the departure to $x$.
It either hits the prefix before $y$ directly, possibly via a
parallel return to its predecessor, or goes to a new block $u$.
In the latter case replace $x$ by $u$. The path is still longest,
so both near exits at $u$ go to the prefix ending at $y$.
At least one goes strictly before $y$, since their targets differ.
This supplies in either case a third route from $y$, internally
disjoint from each of the first two. Comparing it separately
at $y$ with each route through $x$ forces its closure order
to be opposite in parity to both of the original orders.
This is impossible.

Thus one near exit at $x$ returns along the parallel partner of
the incoming link. The other hits $v_i$ with $i\le t-2$. Its
closure $A$ is all-near and uses the double, so
$t-i+1\ge5$ is odd. In particular $t\ge4$ and $i\le t-4$.

**The alternate exit at $y$ returns immediately and gives an
even closure of order at least four.** Indeed it cannot go to
$x$ since it is far from the departure to $x$. If it goes to a
new $u$, replace $x$ by $u$ to get another longest path. Its last
link must also belong to a double, contradicting the matching
property at $y$. Hence the exit goes directly to $v_l$ before
$y$. Comparing it at $y$ with the route through $x$ to $v_i$
forces the new closure $C$ to be even. It cannot have order two,
since then $y$ would again lie on two doubles. Thus
$t-l\ge4$ and $l\le t-4$.

## One step further back

Set $z=v_{t-2}$. We now have two routes from $z$, both starting
with the link to $y$, one continuing through $x$ to $v_i$, the
other directly from $y$ to $v_l$. Their closure orders are
still the odd order of $A$ and the even order of $C$.

Take the other near exit at $z$ relative to its incoming link.
It is far from the departure toward $y$. It cannot go to $y$
since $yx$ belongs to a double and $zy$ is therefore single.
It cannot go directly to $x$, since this makes a triangle of
blocks with a far turn at $z$, a near turn at $y$ and only the
turn at $x$ undetermined. Such a ring has one or two far turns,
both impossible at order three.

If the exit reaches an earlier prefix block before $z$, we have
a third route. Otherwise it leads to a new block $u$. Consider
the two near exits at $u$.

* Neither can hit $y$ or $x$. The resulting ring using the
  suffix from $z$ to that block has order three or four, turns
  far at $z$ and near everywhere except possibly at the target.
* If either reaches a fresh block $w$, replacing $y,x$ by $u,w$
  gives another longest path. The penultimate-block result just
  proved for **every** longest path now gives an immediate return
  at $u$ to a prefix block strictly before $z$.
* Otherwise both exits lead to the prefix ending at $z$. They
  have distinct targets, so at least one reaches strictly before
  $z$.

Thus there is always a third route from $z$ of length one or
two, missing $y,x$ and internally disjoint from the prefix.
Compare it separately with the two routes through $y$. Its
closure order must have opposite parity to each of two orders
already of opposite parity. This final contradiction proves the
theorem.

## Allowing direct links as well

The theorem still holds with links of length one or two, provided
every ring of $J$, **including each parallel pair**, uses a multiple
of three direct links. Retain all other assumptions on the family.
Here is the full adjustment.

Write $m$ for ring order and $b$ for its direct link count, and put
$L=3m-b$. Subtract $b$ from every attainable length in the ring
calculation. For one far turn, every integer strictly between $L$
and $L+3m$ not divisible by three occurs. This gives a power of two
since $3\mid L$ and $2L\le L+3m$. For two far turns every integer
in $[L+2,L+3m-2]$ occurs. If $m-b$ is even then $L$ is even, so
the first power above $L$ lies between $L+2$ and $2L-2$ inclusive.
Also all cases of two far turns for orders two through four give
a power. For $b=0$ this was shown above, and for $b=3$ the intervals
at orders three and four are $[8,13]$ and $[11,19]$.

Thus in a failure every ring with two far turns has order at least
five and an odd **number of two-edge links**. A double must use two
two-edge links, so its switch preserves that parity and the
16-cycle proof is unchanged. In the comparison, count parity of
two-edge links throughout. The two closures have opposite parity
because they share precisely the prefix edges beyond the later
target, which cancel from their sum. The argument about the last
link being doubled is unchanged. For the penultimate block the
order of $A$ is at least five by the switch, and $C$ has even
two-edge count. It cannot have order two by the matching property.
Order three is now possible for $C$ when all its links are direct.
In that case $l=t-3$, still strictly before $z$. The proof one step
further back uses only $l<t-2$, and still excludes rings of orders
three and four with one or two far turns. This completes the mixed
case.
