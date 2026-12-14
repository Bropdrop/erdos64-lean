# Missing positions with arbitrary outside degrees

This written proof uses the last two branching turns of a longest
path. They need not be consecutive or include the endpoint.
The number of blocks missing an exit can be arbitrarily large.

In a finite simple graph choose a nonempty family of disjoint
pentagons, called blocks. At **at least four positions per block**
choose one neighbor outside the union. Each chosen outside vertex,
called a hub, must be chosen by at least two different blocks. The
incidence graph $I$ is the simple bipartite graph of blocks and hubs,
recording just one incidence if several positions on a block choose
the same hub. A block with four assigned positions is deficient.
A simple path in $I$ is near if at each internal block the incident
hubs admit representatives at adjacent positions on the block.

**Theorem.** The original graph contains a simple cycle of length
a power of two at least four under **any** of these conditions.

1. $I$ has girth at least eight and distinct deficient blocks are
   at distance at least six in $I$.
2. $I$ has girth at least ten and no two deficient blocks share a
   hub.
3. For an integer $k\ge0$, the girth of $I$ is at least $8k+8$,
   and no near path has $k+1$ consecutive deficient blocks in its
   list of block vertices.

The [triangle switch](TRIANGLES.md) weakens condition 1 to girth
six, keeping the same separation of deficient blocks. The third
condition allows adjacent deficient blocks. In the
special case where each hub joins exactly two blocks and each
incidence is a singleton, these translate to girth at least
four, five and $4k+4$ respectively on the graph of links.
Condition 1 then requires distance at least three between deficient
blocks and condition 2 requires their independence. All conditions
refer only to the chosen incidences. Additional edges are unrestricted.
The [full occupancy proof](../HUBS.md) allows an exception on one
block with no girth assumption.

## Turns and available exits

Assume there is no simple dyadic cycle. As in the
[incidence argument](../HUBS.md), the class of positions using
one hub is a singleton or an adjacent pair, since positions at
distance two would give a square. A turn at a block can be realized
as near or far according as the representatives are adjacent or
nonadjacent. In a simple cycle of $I$ (a ring), choices are
independent between blocks. Its order $m$ is its number of blocks,
half its incidence edge length. Each near turn contributes 3 or 6
and each far turn 4 or 5, including the outgoing two-edge link.
Every such sum is a simple cycle length in the original graph.

For any fixed realization with $f$ far turns the
[ring calculation](../../boundary019/plain/README.md) excludes
$f=1$ and requires $m=5,21,85,\ldots$ if $f=2$. Also, for
$2\le f\le4$ the entire interval $[3m+f,6m-f]$ occurs. Thus at
orders four and six **any** positive number of far turns up to four
is impossible. The respective intervals contain 16 and 32.

For an arrival at a block, designate the exits at the positions just
outside the two ends of the arrival class, whenever assigned. There
is at least one. Each designated exit permits a near turn with the
arrival. If both exist, they are at distance two, so they use distinct
hubs and permit a far turn between them. Call such an arrival a fork.
A nonfork arrival is necessarily at a deficient block. At each hub
fix once and for all one outgoing block per possible incoming block,
different from the incoming one. Thus any divergence of routes
following these rules is at a block, even at high hub degrees.

## The last two forks

Choose a longest simple path
$$
             v_0,h_1,v_1,\ldots,h_t,v_t
$$
using these rules at all internal vertices, starting and ending
at blocks. Here the $h_i$ are hubs and the $v_i$ blocks. There
is a first step since each hub has at least two neighbors.
Continuing from $v_t$ must repeat a vertex within two incidence
edges. As there is no immediate reversal this gives a cycle and
$2t+2$ is at least the girth.

Count the arrival at $v_t$ as well. Let $x=v_s$ and $y=v_b$ be
the **last two forks**, $s<b$, and put $d=t-s$. Under condition 1
the last three arrivals contain at least two forks, so $d\le2$.
Under condition 2 the same holds in the last four arrivals, giving
$d\le3$. Under condition 3 the last two groups of $k+1$ arrivals
each have a fork, giving $d\le2k+1$. In each case these many
arrivals exist and the girth exceeds $2d+2$.

Use the path through $x$ as prefix. Consider three routes from $x$.

* Follow the old path to $y$, then use either designated exit
  there. Call these routes $A,B$.
* Use the other designated exit at $x$, different from its old
  continuation. Call this route $C$.

Keep following the rules. Stop on returning to the prefix, whether
at a hub or a block. Every such continuation returns within $2d+2$
incidence edges from $x$ and ends **strictly before** $x$. Indeed
until the first repeat we still have a simple path from $v_0$, so
the first repeat must occur by then. Repeating any vertex at or
after $x$ would give a cycle of length at most $2d+2$, impossible.

## Three disjoint returns suffice

Suppose we can choose the routes so that after divergence they
have no common vertex off the prefix. The initial path $x$ to $y$
is shared by $A,B$, and targets may coincide. Each route separately
closes with the forward prefix segment from its target to $x$.
The ring can be realized all near, since only a target block turn
was undetermined and one far turn is impossible.

Compare each pair of routes. Remove the common initial segment,
then use the two remaining paths and the prefix segment between
their targets. These are simple cycles, including for coincident
targets since the exits at divergence are distinct. Use the far
turn at the fork and near turns elsewhere except possibly at the
later or common target. The earlier target uses the forward prefix
edge as in its individual closure. Thus the later or common target
must be a block and its turn must be far. The comparison has odd
order. Its incidence edge length is the sum of the two individual
closure lengths minus twice the path length from the later target
to the fork. This path has even length since both ends are blocks.
Hence the two individual closure **orders** have opposite parity.
This is impossible for all three pairs.

Under condition 3 the routes are automatically disjoint as required.
A meeting off the prefix after divergence would give a cycle of
length at most $4d+2\le8k+6$ by taking the first intersection of
one tail with the other and omitting at least the final incidence
of each route. This proves that case.

## How dense must the missing positions be?

In fact let $2h$ be the incidence girth, and let $K$ be the first
number $5,21,85,\ldots$ of the form $(4^a-1)/3$ that is at least
$h$. For any positive integer $D$ satisfying
$$
                        D+1<h,\qquad 2D<K,
$$
absence of dyadic cycles forces **at least $D$ nonfork arrivals**
among the last $D+1$ block arrivals of any longest legal path.
Each such arrival requires a different deficient block. For example,
incidence girth at least 24 forces at least ten missing positions
on eleven consecutive blocks. This conclusion assumes only four
or more assigned positions per block and the hub multiplicity
condition, without restrictions on where the omissions lie.

Indeed the path has at least $h-1$ block arrivals. With two forks
in that suffix we would have $d\le D$, so returns would still have
to hit the prefix strictly before $x$. A meeting off the prefix
after divergence would give a simple ring with one far turn at the
divergence and only the meeting turn undetermined. Thus it would
have to meet at a block and have order at least $K$. Each route to
the meeting would use at most $D$ block steps, since its next
incidence is still needed to reach the prefix. This is impossible,
so the same three disjoint comparisons would suffice.

## Resolving intersections at small girth

For conditions 1 and 2 we have $d\le3$. Choose $A$ to continue
along the old path to $v_t$ and take a designated exit there. If
$y=v_t$, use its two exits for $A,B$. Otherwise $y=v_{t-1}$ since
nonfork arrivals cannot be consecutive. Both branches beyond $y$
then have at most four incidence edges. They cannot meet off the
prefix after divergence. Such a meeting would give a cycle of
length at most six by omitting at least the final incidence of
each branch. Let $T$ be the tree of vertices on $A,B$ strictly
before their final targets, rooted at $x$. Depth of a block in
$T$ is half its incidence distance from $x$, at most $d$.

Try all continuations for $C$ until hitting the prefix or $T$.
Suppose all of them hit $T$ away from $x$. Each first hit must
be at a block, since the cycle out along $C$ and back in $T$
can have a far turn at $x$ and all others near except possibly
at the meeting. It has exactly two far turns. If the hit occurs
after $2l$ incidence edges at depth $j$, its order is
$l+j\le2d+1\le7$, so necessarily
$$
                              l+j=5.
$$

There can be only **one** trajectory to such a first hit. Suppose
two differ. They share the first hub and its prescribed departure.
If their paths after divergence meet again before reaching $T$,
the two parts to a first meeting give a simple ring. The divergence
turn can be far and only the meeting turn can also be far. Thus
they must meet at a block. Its order is at most four, impossible.
Indeed each trajectory takes at most four block steps, they share
at least one, and each has at least one further block step from
the meeting to its hit on $T$.

Otherwise the two paths after divergence together with the tree
path between their hits give a simple ring, including when the
hits coincide. Its order is $10-2a-2b'$, where $a\ge1$ is the
common initial length before divergence and $b'\ge1$ the common
initial length in $T$ from $x$ to the hits, both measured in block
steps. These common parts end at blocks, since departures from a
hub are fixed. The lower bound on $b'$ holds since both paths in
$T$ start toward $y$. The ring has even order at most six. Its
divergence turn can be far. Besides that turn, only the two hits
and possibly the fork at $y$ can be far. This contradicts the
order-four and order-six exclusions.

Every internal block arrival of the unique $C$ trajectory is
therefore a nonfork, since any second exit would give a different
trajectory. Nonfork arrivals are not consecutive, so $l\le2$.
We must have $l=2,j=3$ and $d=3$. This case requires condition 2.
Here $y=v_{t-1}$, and a depth-three block of $T$ is either $v_t$,
a nonfork, or the alternate last block reached from $y$. If that
alternate arrival is a fork, replace the final step via $h_t$ by
this alternative. It gives another longest path with both last
arrivals forks, reducing to $d=1$ where a hit with $l+j=5$ is
impossible. Otherwise the depth-three block is deficient. It shares
a hub with the nonfork internal block on $C$, contradicting
condition 2. This finishes both cases.

Two missing positions can leave an occupied position with no near
exit. Even with one missing position per block, consecutive nonfork
arrivals can delay a second fork. These cases are not resolved by
this argument.
