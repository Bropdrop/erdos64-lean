# Repeating a bounded change on one simple cycle

Let $H$ be an infinite, locally finite, 3-connected simple
graph with one end. Assume every finite rooted ball type
occurring in $H$ occurs at infinitely many centers. In
particular any finite pattern can be repeated outside an
arbitrary finite set, including any specified information
about *all* neighbors of finitely many vertices. Enclose
the pattern and these neighbors in a ball and use local
finiteness. No transitivity is required.

**Theorem.** Fix a path $P$ consisting of one or two edges
in $H$. For every $k\ge1$ there is a family of simple cycles
through $P$ of all lengths
$$
                       a,a+2,\ldots,a+2k                     \tag{1}
$$
with $a$ even. There are $k$ independent binary choices,
each replacing paths in two disjoint copies of a single
[finite piece](PIECE.md), all copies disjoint and missing
$P$. The order of the piece can be fixed before $P$ or $k$
is chosen. Only the paths inside the two copies change.
If $H$ is nonbipartite, families of arbitrarily many
**consecutive** lengths through $P$ exist as well.

## A spare path past each chosen piece

Fix the piece $F$ of order $b$. In a nonbipartite graph
also fix a finite piece $F'$ containing an odd cycle as
in the lemma. We allow both types in what follows, using
$F'$ for parity when necessary. Choose $t$ disjoint
one-way infinite simple paths, called rays, as follows.

* If arbitrarily many disjoint rays exist, take $t$ larger
  than both piece orders and at least three.
* Otherwise let $t$ be the maximum number of disjoint rays.

We can prescribe the two or three vertices of $P$ as starts
of distinct rays. To see first that at least three rays
exist, join any three starts to large spheres by disjoint
paths. After any two deletions some start still reaches a
sphere vertex by 3-connectivity and infinitude. Trim at
the first sphere visit and apply finite Menger inside the
ball. A diagonal limit gives the three rays, since the
distance to the sphere tends to infinity and degrees are
finite.

Now fix a set of $t$ starts already admitting disjoint rays,
and add the prescribed starts to the allowed set. In each
large ball first route just the prescribed starts to its
sphere as above. Augment this flow up to $t$ using all
allowed starts. Use unit vertex capacities, with one unit
source arc per allowed start and one unit sink arc per sphere
vertex. The original $t$ rays show that the target is feasible.
Simple augmenting paths never return to the source, so every
saturated source arc stays saturated. After canceling any
circulations take the disjoint paths and pass to a diagonal
limit, first fixing the starts from the finite allowed set.
This proves the prescription.

For each piece type there are copies arbitrarily far away
missing at least one of the $t$ rays. This is immediate when
$t$ exceeds its order. If $t$ is maximal, take a ball $B$
containing more than $t$ disjoint copies. There is a finite
set $D$ of at most $t$ vertices separating the surviving
vertices of $B$ from infinity, with deletions inside $B$
allowed. Otherwise finite Menger gives $t+1$ disjoint
paths from $B$ to arbitrarily distant spheres. Their
diagonal limit contradicts maximality. More explicitly,
at a sphere where the paths fail, a separator inside that
closed ball also blocks escape in the full graph by first
arrival at the sphere.

One copy avoids $D$ and lies in a finite component $A$ of
$H-D$. Repeat the pattern of $A$ with its entire outside
neighborhood of order at most $t$. Take it far enough to
miss all ray starts and any earlier choices. Each ray
visiting this copy of $A$ must use two distinct vertices
of the outside neighborhood, entering and eventually
leaving. At most $\lfloor t/2\rfloor$ rays can do this.
The copy of the piece inside $A$ therefore has a spare
ray as claimed. This argument uses recurrence of finite
regions, without any recurrence assumption about the rays.

## Moving the two occupied rays

Use two rays at a time. A state is the unordered pair of
their indices. Keep a finite protected set $S$ including
the reserved prefixes of **all** rays, initially their
starts and $P$. After each operation extend all prefixes
past every ray visit by the construction, including all
alternatives, and protect all vertices used. The unused
tails then miss $S$. Successive operations can be joined
by following their common occupied rays across the gaps.

For an ordinary operation join one point on each unused
tail in a finite connected subgraph of $H-S$. This exists
since the tails are in the unique infinite component.
Successive visits to different rays supply connections
whose interiors miss all rays and whose graph on the $t$
indices is connected. Each such connection can move one
occupied index to a vacant one, in either direction, while
the other occupied ray continues straight. Staying put
is always possible. Reserve sections long enough to
include all visits and allow straight travel on either
side of each connection.

For any connected graph on the indices these moves connect
the graph of two-element states. Indeed edge transpositions
on a spanning tree generate all permutations, and exchanges
of two occupied or two vacant positions leave the subset
unchanged. Thus however the connected graph varies between
operations, each ordinary operation increases the reachable
set by at least one until all states are reached. After at
most $\binom t2-1$ operations every state is available from
the given start. One can reserve these operations **before**
choosing the next piece and then select the needed moves.

## Passing through a copy

Take a distant copy missing a ray, avoiding $S$. In the
following construction just one occupied path traverses
the piece between distinct vertices. A second travels
straight without meeting the piece or the joining paths.

* If the piece meets two or more rays, enter at its first
  contact on one and leave at its last contact on another.
  Take the second occupied ray to be one missing the piece.
  Other rays touched by the piece are vacant during the
  change. The two occupied states before and after can differ.
* If only one ray meets the piece, at two or more vertices,
  use its first and last visits, keeping another ray straight.
* If there is just one vertex of contact, take a trivial arm
  there and one further arm avoiding that vertex. If there
  is no contact take two disjoint arms. These join distinct
  vertices of the piece to distinct vertices of the union
  of the unused tails. Their interiors miss the piece and
  all rays. When both ray ends are on the same ray, use
  them in forward order. Otherwise enter on one ray and
  leave on the other. A ray other than these at most two
  is available to travel straight.

Here are details for the arms with $S$ already protected.
Let $U$ be the infinite component of $H-S$. Take a finite
connected subgraph $W$ of $U$ containing all its neighbors
of $S$ on the $U$ side, and a point of an unused tail.
Take the copy in the infinite component of $U-W$, possible
by the spare-ray argument and local finiteness. Indeed the
complement of that component in $H$ is finite by the one
end. After deleting any vertex of $W$ the copy can still
reach the tails there. For a deletion in $U-W$, the component
of $U$ minus that vertex containing $W$ meets a tail.
Any other component would have at most one outside neighbor
in $H$, impossible by 3-connectivity. Thus a surviving
vertex of the copy can reach the tails after any one
deletion. If the original contact is unique delete it to
find the extra arm. With no contact use finite Menger on
one joining path together with a joining path avoiding each
of its vertices in turn. Trim all arms between last departure
and first arrival.

In every case **any** simple passage within the copy works.
The incoming ray up to entry and outgoing ray from exit
meet the passage only at their specified ends. All other
contacts with the rays are contained in the newly reserved
sections. Thus both paths stay simple and disjoint, also
when several operations are concatenated. The ordinary
operations allow the required state before each copy.
To close at the far end, reserve enough ordinary operations
to reach any pair, then choose a connection between two
unused tails. Use its ends to specify the final pair,
and join them by that connection. The initial cap is $P$,
with its middle vertex, if present, on an initially vacant
ray. The two disjoint paths joined by these two caps form
**one simple cycle**. A permutation of occupied ends cannot
split it into two cycles.

## Actual changes and the parity of the base

Use as many copies of $F$ as needed. The ordered pair of
landing vertices has at most $b(b-1)$ types after choosing
an isomorphism to $F$ in each copy. With more than
$(2k-1)b(b-1)$ copies one type occurs at least $2k$ times.
Fix the passage in all other copies. For each of $k$ pairs
of that type, write the [identity](PIECE.md) as
$p+q-r-s=2$. Choose paths of lengths $r,s$ in the two
copies or paths of lengths $p,q$. This increases the total
by exactly two. No joining path, ordinary move or cap changes. In particular
the order of the two copies on the traversal and the
length of the intervening paths do not matter. This is
an actual choice on a single cycle at each of $k$ positions.

In the bipartite case the starting cycle is even.
Otherwise include one more operation through $F'$ before
closing. Either parity is possible within it by the piece
lemma. Fix the choice making the lower length even, giving
(1). For the consecutive-length assertion use only $F'$,
repeating one landing type sufficiently often. Its finite
set of length differences has gcd one. Express one as an
integer linear combination of differences, reversing the
pair for negative signs and repeating terms according to
their multiplicities. This gives two assignments in a
finite group of copies with total lengths differing by
one. The maximum group size needed over the finitely
many landing types is finite. Repeat on disjoint groups.

The proof uses no upper bound on the lengths of the fixed
connecting paths. In particular the two copies implementing
one increase can be very far apart.
