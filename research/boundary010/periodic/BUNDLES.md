# Pentagons with arbitrary degrees and triangles

**Theorem.** In a finite simple graph take at least two disjoint blocks,
each a pentagon except that one distinguished block may instead be a
single vertex. A link is an edge joining two of these blocks. Suppose
that in every block other than the distinguished one **each corner is
incident with a link**. Then the graph has a simple cycle of length
$2^k$ for some $k\ge2$.

In particular the conclusion holds in each of the following settings.

* A nonempty graph partitioned into pentagons has minimum degree three,
  or even total positive deficit from degree three at most one.
* A graph of minimum degree three has a partition into pentagons and
  one leftover vertex.
* A graph has a collection of at least two disjoint pentagons with
  all but one having full link coverage within the collection. There
  can be other vertices elsewhere in the graph.

Indeed in a graph without a dyadic cycle no pentagon has a chord,
since the chord and the longer arc give length four. A vertex of
degree at least three in a pentagon partition therefore has a link
in the first two settings. A partition with just one pentagon and
total deficit at most one necessarily has a chord.

This is a written proof extending the [triangle-free argument](IRREGULAR.md).
It uses neither a smaller-order assumption nor an upper degree bound.

## Links and turns

Suppose there is no dyadic cycle. Two links between a pair of blocks
cannot have distinct endpoints in both. In that case both blocks are
pentagons. Connecting the two endpoints in each by an arc, the numbers
of vertices contributed are either $2,5$ for adjacent contacts or
$3,4$ for nonadjacent contacts. Use $2+2=4$, $5+3=8$ or $4+4=8$,
respectively, for two adjacent pairs, mixed pairs or two nonadjacent
pairs.

Consequently multiple links between two blocks share one endpoint.
Indeed any edge meeting both of two such links must contain their
shared endpoint. On the other side the contacts must be pairwise
adjacent, or two links together with a two-edge arc give a square.
There are at most two such contacts. We allow this double link, which
forms a triangle with one pentagon side.

Use a path of distinct blocks $v_0,\ldots,v_t$, with a specified link
at every step. Start in the distinguished block if it has a link,
otherwise anywhere with a link. There is a first edge, and the
distinguished block can never occur after the start. At every internal
position $i$ require distinct contacts, **far** (nonadjacent) if
$3\mid i$ and **near** (adjacent) otherwise. Choose a longest path
subject to this rule, with $t\ge1$.

We first record two facts that also apply to shorter paths with the
same rule. An exit at the last position uses the prescribed near or
far turn there. If it returns to $v_s$ with $s\le t-2$, it gives a
ring of $n=t-s+1$ distinct blocks. Every block except $v_s$ has its
prescribed turn. The contacts at $v_s$ may coincide, in which case
that block contributes just one vertex. This always happens if it is
a singleton. Adding the arc sizes counts the lifted cycle exactly
since one link leaves each block. The lifted cycle is simple because
different blocks are disjoint and each arc is simple.

1. By the [period-three calculation](IRREGULAR.md#the-schedule-and-its-exceptional-lengths)
   the only possible returns in the absence of a dyadic cycle are
   $n=3,5$. For $n=5$ there must be no coincident turn and exactly
   one far turn. For $n=3$ there are either three near turns, or a
   coincident turn at the return block and exactly one far turn.
   The calculation uses just the chosen links of the ring.
2. **Two returns to different blocks from different last corners
   are impossible.** Here the incoming link at $v_t$ may be chosen
   separately for the two exits, provided its contact at $v_{t-1}$
   is unchanged. Indeed the return lengths must be five and three,
   with respective targets $x=v_{t-4}$ and $z=v_{t-2}$. Put
   $y=v_{t-3}$. The square $x,y,z,v_t,x$ uses neither version of
   the incoming link to $v_t$. At $x$ the length-five failure gives
   distinct contacts. In particular $x$ cannot be a singleton.
   At $y$ the path gives distinct contacts, and at $v_t$ we chose
   different exit corners. At $z$ a coincident length-three return
   uses the forward contact, different from the backward one.
   Otherwise all three turns of that return are near. Hence $t-1,t$
   are both nonmultiples of three, and $3\mid t-2$. The backward
   contact at $z$ is therefore far from its forward contact, while
   the contact for $v_t$ is near that forward contact. Again the two
   square contacts differ. Such a square lifts to length eight when
   all turns are near and sixteen otherwise. With one far turn use
   $4+5+5+2$, and with at least two the interval of attainable
   lengths in the cited calculation includes sixteen.

## What a longest path forces

Write $T=v_t$ and $Y=v_{t-1}$. Number the corners of $T$ cyclically
from $0$ to $4$ with the incoming link at $0$.

If a second link to $Y$ uses a different corner of $T$, it shares
its $Y$ contact with the first. Orient the numbering to make its
$T$ contact $1$. For a near turn use exits at $4,2$ with arrivals
at $0,1$ respectively. These exit corners are nonadjacent, so their
targets differ. For a far turn the possible exit corners include
$2,3,4$, using arrival $0$ for $2,3$ and $1$ for $4$. There are
at least two different targets among them as no block has links to
three different corners of $T$. None of these exits leads to $Y$.
All must return to earlier blocks by maximality. In either case
this contradicts fact 2.

Thus $0$ is the only contact of $T$ for $Y$. A near turn still
provides two distinct targets at $1,4$, impossible as above.
Consequently $3\mid t$ and the far exits at $2,3$ must lead to
the same earlier block. A length-five return would have two far
positions $t-3,t$, impossible by fact 1. Thus the common target
is $C=v_{t-2}$. The length-three return contains the far turn at $T$,
so its contacts at $C$ coincide. **Both links from $T$ to $C$ meet
the very corner of $C$ used by the link to $Y$.**

## Change the last two steps

Replace $C,Y,T$ by $C,T$, keeping the path through $C$ intact.
The turn at $C$ is unchanged. Now $T$ is at position $t-1$ and calls
for a near turn. Use the link arriving at $2$ for an exit at $1$,
and the link arriving at $3$ for an exit at $4$. The targets are
distinct. Neither is $C$, which already has links at $2,3$, or $Y$,
which only meets $T$ at $0$. By fact 2 at least one target $X$ lies
outside the original path.

This gives another longest path, ending in $C,T,X$. Apply the forced
configuration above to this path. There is a link from a far corner
of $X$ relative to its arrival from $T$ back to the contact of $C$
for $T$. This is still the contact of $C$ for $Y$. Consider the
four distinct blocks
$$
   C,\ Y,\ T,\ X,\ C.
$$
At $C$ the contacts coincide. At $Y$ the original turn is near.
At $T$ the contact $0$ for $Y$ is adjacent to the chosen contact
$1$ or $4$ for $X$. At $X$ the turn is far. Taking the shortest
arcs gives a simple cycle of length $1+2+2+3=8$, a contradiction.

## Consequence for a partial packing

In a dyadic-free graph, **every** collection of two or more disjoint
pentagons contains at least two different pentagons each having a
corner with no link to the rest of that collection. At minimum
degree three both corners must then have a neighbor outside the
collection. This restriction alone does not imply the existence of
a spanning or almost spanning packing.
