# Triangles in the incidence projection

The first [missing-position theorem](README.md) extends to incidence
girth **six**. In particular, with a simple graph of two-edge links,
there is **no girth restriction** when each pentagon has at least
four occupied positions and any two pentagons with a missing position
are at distance at least three. This permits triangles in the graph
of links.

More precisely, keep the same block and hub assumptions and suppose
no pair of blocks has two common hubs. Assume distinct deficient
blocks have incidence distance at least six. Then there is a simple
dyadic cycle. We use the designated positions and fixed hub departures
of the [preceding proof](README.md). Assume there is no such cycle.
In this note a step between blocks consists of two incidence edges.

## Obtaining the two forks

Take a longest legal simple path $v_0,h_1,v_1,\ldots,h_t,v_t$.
We have $t\ge2$ by girth. In fact $t\ge3$. Otherwise a fork at
$v_2$ would have two exits that must both reach $v_0$, creating a
double. Neither exit can hit the hub $h_1$ or return to $v_1$
through a new hub, since either would double $v_1,v_2$. If the
arrival at $v_2$ is a nonfork, $v_2$ is deficient. Thus $v_1$
has a second exit, giving a new block other than $v_0,v_2$ by
the absence of doubles. This alternate last block is full by
separation and gives the same contradiction as a fork at $v_2$.

Take the last two forks $x,y$ in order. Both are among the last
three arrivals by separation. If they are the last two arrivals,
the [disjoint return proof](README.md#three-disjoint-returns-suffice)
applies immediately. A repeated vertex at or beyond $x$ within
two steps or a meeting off the prefix after a divergence would
require a cycle of incidence length at most four for the repeat,
or at most six for the meeting. In the latter case the divergence
can be far, and at most one more turn can be far. This is impossible
also for order three. So write
$$
                       x=v_{t-2},\quad z=v_{t-1},\quad w=v_t.
$$
The prefix ends at $x$. Use again the two routes $A,B$ going
through $y$ and splitting there, and the alternate route $C$ at
$x$. Follow each until the first repeat, at most three steps
from $x$. This repeat must be on the prefix, possibly $x$ itself,
since any repeat strictly beyond $x$ would require a shorter
cycle than girth six.

If $y=w$, the first two routes follow $x,z,w$ and use the two
exits at $w$. At most one can return to $x$ since there are no
doubles. If $y=z$, the block $w$ is deficient and one route goes
through it. The other must return immediately from $z$ to the
prefix strictly before $x$. Indeed it cannot reach $x$ through a
second hub. A new block replacing $w$ would be full by separation,
reducing to the already excluded case of two forks at the last
two arrivals. In both cases the returns after divergence at $y$
are internally disjoint. The part of $A,B$ before their targets
is a tree $T$ rooted at $x$, with just the old blocks $z,w$ beyond
$x$, including the fresh hubs on their returning steps.

## Finding an alternate route that goes far enough back

Follow $C$ until the prefix or $T$ is reached. A first hit on
$T$ away from $x$ would give a ring with a far turn at $x$ and
only the meeting turn undetermined. The meeting must therefore
be a block and the order five, since it is at most five. This
requires hitting $w$ in three steps. Returning to $x$ also takes
three steps by girth.

If every trajectory fails to reach the prefix strictly before $x$,
all end after three steps at $x$ or $w$. There is at most one
such trajectory. Indeed two distinct ones diverge at a block after
$a=1$ or $2$ common steps, since departures from hubs are fixed.
A first meeting before their targets would give a ring with one
far turn at the divergence and only the meeting turn undetermined.
A hub meeting is impossible. At a block the ring has order at most
two, also impossible. Thus the two tails can be compared directly,
using the original path $x,z,w$ if their targets differ. The order
is $2(3-a)$ for equal targets or $2(3-a)+2$ otherwise. Order two
is excluded by girth. Orders four and six are impossible since the
divergence can be far and only the two targets could also be far.
The [interval check](README.md#turns-and-available-exits) applies.

A unique trajectory would have two consecutive nonfork arrivals
inside its three steps, impossible by separation. We can therefore
choose $C$ returning strictly before $x$ and avoiding $T$ otherwise.

## Using a triangle to repair an exceptional length

If both $A,B$ also return strictly before $x$, the three comparisons
give the usual parity contradiction. Otherwise let $A$ close at
$x$ itself. This makes an order-three ring via $x,z,w$ and a new
hub between $w,x$. Compare $B$ with $C$. Both have targets strictly
before $x$, so their comparison can have exactly two far turns as
in the [preceding proof](README.md#three-disjoint-returns-suffice).
Its order $m$ satisfies $Q=3m+1=4^j$ for $j\ge2$.

Switch the portion from $x$ to $y$ across the order-three ring.

* For $y=z$ replace the step $x,z$ by $x,w,z$.
* For $y=w$ replace $x,z,w$ by the step $x,w$.

The ring remains simple. The new hub and any added block were
on $A$ off the prefix, disjoint from $C$ and the part of $B$
strictly after $y$. At $y$ the switched turn now uses the two
designated exits from $y$ and can be far. Apart from $y$ only
$x$ and the later or common comparison target might need a far
turn. Thus the new order is $m+1$ or $m-1$ with between one and
three far turns. One is impossible. With two or three at order
$m+1$ the interval contains $2Q=6m+2$, since
$3(m+1)+3\le2Q\le6(m+1)-3$. At order $m-1$ it contains $Q$,
since $3(m-1)+3\le Q\le6(m-1)-3$. This contradicts avoidance
in either case and finishes the proof.
