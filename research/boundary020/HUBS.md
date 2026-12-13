# Pentagons joined through arbitrary outside vertices

**Theorem.** In a finite simple graph take a nonempty family of
vertex-disjoint pentagons. At each pentagon position choose one
neighbor outside the whole family. Positions on at most one
exceptional pentagon may be left unassigned. Require at least
one assignment and require every chosen outside vertex to be
chosen by at least two different pentagons. Then the graph contains a simple cycle
of length a power of two at least four.

In particular there is **no upper bound** on the number of
pentagons using an outside vertex, and two pentagons may share
several such neighbors. Neither minimality nor an ambient degree
bound is needed. One cannot simply pair off the incidences at
each outside vertex. An odd number may be present, and even
two disjoint pairs could repeat the same outside vertex in a lift.

## The incidence graph

Suppose the graph has no dyadic cycle. Call the pentagons blocks
and the chosen outside vertices hubs. Discard all edges except
the pentagon edges and the assigned incidences. Use the simple
bipartite incidence graph on blocks and hubs, with an edge when
the block assigned one or more positions to the hub. Each hub
has degree at least two. Each incidence has a nonempty class
of positions on its block. It is a singleton or two adjacent
positions, since using two positions at distance two would
give a square. The different classes on one block are disjoint.

A turn between incidences of a block is *near* if some choice
of the two positions gives adjacent positions. Otherwise it is
*far*. When needed, we can also **realize** a far turn by
choosing nonadjacent positions even if a near choice exists.
Positions at different blocks are independent, even for two
blocks using the same hub. A simple cycle of the incidence graph
is called a ring. Its order is the number of blocks, half its
edge length. For a ring of order $m\ge2$ use just one pair of
positions at each block. A near turn gives lengths 3 and 6
including the outgoing two-edge link, and a realized far turn
gives 4 and 5. Every combination lifts to a simple cycle, since
the blocks and the hubs are each visited only once.

As in the [parallel-link proof](chains/README.md), no ring
can be realized with exactly one far turn. A ring realized with
exactly two must have odd order at least five. These statements
apply to **any** choice of representatives. A ring realizable
entirely near will be called all-near.

At a fully assigned block, for each arrival class designate the
two exits corresponding to the positions immediately outside
the ends of that class around the pentagon. They are near to
the arrival, possibly using different arrival representatives.
The two exit positions are at distance two, for either possible
class size. They give different hubs and a realizable far turn
between the exits.

## Repeated pairs

Two blocks sharing two hubs form a *double*. Its order-two ring
must be near at both ends for every choice of representatives.
Thus the classes of the two hubs at each of these blocks are
singletons, since two adjacent positions have no common neighbor
on the pentagon. Three common hubs are impossible.

**Two doubles meeting at one block must use exactly the same
two hubs.** Suppose $A,B$ and $B,C$ are doubles with distinct
$A,B,C$.
If the four hubs are distinct, the length-16 construction in
[the parallel proof](chains/README.md#rings-and-a-16-cycle) applies.
It joins the four positions on $B$ by disjoint cross paths of
total length three, takes arcs of lengths one and four on $A,C$
and uses the four two-edge links. If one hub is common to the
two doubles, use it between $A,C$ and the other two hubs
between $A,B$ and $B,C$. This is a ring of order three, near
at $A,C$ and far at $B$, since the two other hubs occupy the
two neighbors of the common position. Both cases contradict
the assumption. In particular if a double has a hub meeting only
its two blocks, neither block can be in any other double.
We do not exclude three blocks sharing the same two hubs here.

An all-near ring of order at least three containing the step
$B,h,A$ of a double can switch to its other hub **if that hub
is absent from the ring**. Such a switch changes exactly those
two turns from near to far. The original near representatives
at either block and the partner position are two different
neighbors of the position used there. Thus the original order
was odd and at least five. The absence condition will be
verified where we use this observation.

## Comparing routes that can return to a hub

Choose a starting block $v_0$ with an incidence, taking the
exceptional block if it is nonisolated. Ignore isolated blocks.
Among simple paths of the form
$$
                 v_0,h_1,v_1,\ldots,h_t,v_t
$$
with $v_i$ blocks, $h_i$ hubs and each internal block using
one of its two designated exits, choose one of maximum length.
The path has at least one step through a hub.

From the final block of a prefix consider a route returning to a
strictly earlier vertex of the prefix, internally outside it.
A route must start with a designated exit and use designated
exits at its internal blocks. Its first incidence is different
from the incoming incidence of the prefix. The route and the
segment back along the prefix must form a simple ring. The
target may be a block **or a hub**. All block turns apart from a
possible target block can be near. The target too must permit
the near turn, since otherwise just one turn is far.

Two such routes starting by the two designated exits and
internally disjoint give a comparison ring by using the prefix
between their targets. Their starting turn can be made far.
With distinct targets the earlier one, if a block, can be near
by its individual closure. Therefore the later target must be
a block, and its turn must be far. For coincident targets the
same reasoning forces the common target to be a block and far.
The cycles are simple because the two routes meet only at their
start and possibly a common target. In particular two one-edge
routes to the same hub are excluded by distinct exits.

**The two individual closure orders have opposite parity.**
Indeed the comparison has two far turns and odd order. Its
edge length is the sum of the individual closure lengths minus
twice the length along the prefix from the later target to the
start of the routes. That prefix length is even since both its
ends are blocks. Thus division by two preserves the claimed
parity relation. This is why returns to hubs do not invalidate
the comparison.

## The last step is forced to have a private parallel return

Write $x=v_t$, $y=v_{t-1}$. For each designated exit at $x$,
if the hub is old, stop at that hub. It must be strictly before
$y$, since it differs from $h_t$. At a new hub choose any
other incident block. All such choices are on the path by
maximality. Prefer a block strictly before $y$ if available.
Only a new hub meeting just $x,y$ can force us to stop at $y$.

Suppose both targets can be taken strictly before $y$.
Their closures have opposite parity by comparison at $x$.
We can regard these same closures as routes from $y$ through
$h_t,x$. We have $t\ge2$, so there is another designated
exit at $y$. It gives a third route as follows.

* If its hub is already on the prefix through $y$, stop there.
  Otherwise the hub cannot meet $x$, since it is far from
  $h_t$ at $y$ for the designated positions and would give a
  double with a far turn.
* If it reaches an earlier block, stop there. Otherwise go to
  a new block $u$. Replacing $h_t,x$ by this hub and $u$ gives
  another longest path. At $u$ at most one designated exit
  can be forced to return to $y$, since the two exit hubs
  cannot both be parallel to the incoming hub. Use the other
  to return strictly before $y$.

The third route avoids $x,h_t$ and the interiors of the first
two routes. Indeed a fresh hub used internally in either route
out of $x$ cannot meet $u$, by maximality of the original path.
Likewise a fresh exit hub out of $u$ cannot meet $x$, by
maximality of the replacement path. Comparing at $y$ would
make the third closure opposite in parity to both original
closures, impossible.

Consequently **every longest path** has a new exit hub joining
only $x,y$ in the incidence graph. The other exit yields a
closure $A$ of order at least three through $h_t$. Its target
is a block strictly before $y$ or a hub strictly before $y$.
Order two in the latter case could only arise by returning
to $h_{t-1}$, which would be a third common hub of $x,y$.
Switching $h_t$ to the absent new exit hub proves $A$ has
odd order at least five. In particular $t\ge4$.

## Returning one step earlier

The alternate designated exit at $y$ cannot reach $x$ by
the far-turn argument above. If it can lead through a fresh
hub to a new block $u$, that replacement is another longest
path. Its last pair $y,u$ must also be doubled, contrary to
the private hub at $x,y$. It therefore gives a route returning
in one or two incidence edges to the prefix before $y$.
Call its closure $C$. Comparing at $y$ with the route through
$x$ giving $A$ shows that $C$ is even. It cannot have order
two, which would use a second double at $y$. Thus $C$ has
order at least four.

Put $z=v_{t-2}$. The targets for $A,C$ are both strictly
before $z$ by their orders. Regard both as routes out of $z$
beginning with $h_{t-1},y$. We seek a third route out of $z$,
starting with its alternate designated exit.

If this exit hub belongs to the prefix through $z$, stop there.
It cannot be $h_t$, since that would double $z,y$. A fresh hub
cannot meet $y$ or $x$, since the route to that block together
with the original suffix gives a ring of order two or three,
far at $z$ and near except possibly at the target. If possible
stop at a block earlier than $z$. Otherwise continue to a new
block $u$.

At $u$ the two designated exits cannot hit either suffix hub
$h_{t-1},h_t$. The resulting ring would have just one far
turn, at $z$. Nor can a fresh exit hub lead to $y$ or $x$,
since this makes a ring of order three or four with one or
two far turns. If an exit extends through a fresh hub to a
fresh block $w$, replacing the two steps after $z$ gives a
longest path ending at $w$. The penultimate-block argument
just proved provides an immediate return at $u$ closing a
ring of order at least four, thus reaching strictly before
$z$. Otherwise choose a return strictly before $z$ directly,
since as before at most one exit is forced back to $z$.

This route avoids the two suffix blocks and hubs. It also
avoids any fresh hubs used internally in the returns from
$x,y$, because such a hub meets $x$ or $y$, which was excluded
for the new route. Comparison at $z$ now forces its closure to
be opposite in parity to both $A$ and $C$. This contradiction
proves the theorem.
