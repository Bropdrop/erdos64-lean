# Simultaneous vertex deletions forcing only even witnesses

Take a nonempty simple dyadic-free $H$ of **least order** with
$D(H)=\sum_v(3-d_H(v))_+\le2$, using the minimum-edge tie. Here
and below a power means a power of two at least four. We use
[the two-deficit reduction](../../boundary007/rooted/README.md),
so $H$ has minimum degree two, its two terminals of degree two
are nonadjacent and their neighbors are cubic. The order minimum
ranges over all simple graphs. No restriction is placed on the
maximum degree. This is a written proof conditional on the
existence of this minimum.

The [two-group calculation](../../boundary047/primitive/GENERAL.md)
used adjacent centers. Here the centers can be arbitrarily far
apart, and there can be arbitrarily many. Controlling **parallel
edges between their groups** is the extra degree issue. A second
argument allows an arbitrary pair, including a pair with a shared
neighbor, and gives a prescription at distance two.

## Every open packing

Choose any nonempty set $S$ of vertices outside triangles such
that **no two have a common neighbor**. This is an open packing.
It allows edges inside $S$. Put $B_s=N_H(s)\setminus S$ for $s\in S$.
There is a simple cycle $C$ in $H$ with all of the following
properties at once.

* For $r=|V(C)\cap S|$ and some power $P$,
  $$
                       1\le r\le P,\qquad |C|=P+2r .         \tag{1}
  $$
  In particular $r\ne P/2$.
* Each $s\in S\cap V(C)$ has its two neighbors along $C$ in
  $B_s$, and these are the only two members of $B_s$ on $C$.
  In particular $C$ uses **no** edge of $H[S]$.
* For every $s\in S\setminus V(C)$ at most one member of $B_s$
  is on $C$.

Unlike a contraction of independent edges, this only admits even
witnesses. If $S$ is independent then every selected vertex on the
cycle is free of chords there. With adjacency allowed, an unused
edge between two selected vertices of $C$ can be a chord.

### Degree check

Delete $S$ and identify each $B_s$ to a separate vertex, simplifying
parallel edges. The groups are nonempty since a center has at most
one selected neighbor. They are disjoint, and each is independent.
A vertex outside the groups and $S$ has no selected neighbor. It
cannot see two vertices of one group, by square exclusion. Its
degree is unchanged.

A vertex within a group loses just its center and has no internal
group neighbor. All its remaining neighbors have **different**
images, again by square exclusion. A singleton group occurs only
at a terminal center with a selected neighbor. Any increase in the
deficit of that singleton is covered by the deleted terminal.

In a group of size at least two, any nonterminal member supplies
at least two distinct neighbors of the merged vertex. If there is
also a terminal in the group, this suffices. If all members are
terminals, at least one neighbor survives, and the original deficit
there was at least two. It remains to treat two or more nonterminal
members with a merged degree of just two.

Choose two of the members, $a,b$. Each now sees exactly the same
two targets. For each target their original neighbors must be
different, since a common one would make a square with their
center. Thus each target is itself a group, say at centers $u,w$.
The two representatives in the group at $u$ give the four-edge
path
$$
                           a,a',u,b',b .
$$
The analogous path through $w$ is internally disjoint from this
one because the groups are disjoint and the centers are different.
Together these make a forbidden eight-cycle. This rules out the
last degree loss. The resulting simple graph $F$ has $D(F)\le2$,
is nonempty, and has strictly smaller order.

### Lift and converse

Choose a simple dyadic cycle of length $P$ in $F$. For each edge
choose an original representative. At a group, if these choices
use different vertices, insert the two-edge turn joining them via
its center. Otherwise use the common vertex just once. All groups
and centers are disjoint and the cycle in $F$ never revisits a
vertex before closing, so the resulting cycle is simple. The
number of inserted turns is $r$. It cannot be zero or $P/2$
because $H$ is dyadic-free. This proves all three assertions.
Conversely any cycle satisfying them gives a simple $P$-cycle in
$F$ by collapsing exactly the specified turns. Its remaining
vertices have distinct images, and $P\ge4$ ensures simplification
of parallel edges does not destroy the cycle.

## Any prescribed pair

For any two distinct vertices $s,t$ outside triangles, at least
one of these must occur.

1. A $(P+2)$-cycle contains **exactly one** of $s,t$.
2. An $(R+4)$-cycle contains **both** of them.

The cycle can always avoid $st$ if that edge exists. If they share
a neighbor $z$, one may prescribe that the cycle avoid **either**
$sz$ or $tz$, with a possibly different outcome for the two
prescriptions. If there is no shared neighbor this is already the
open-packing result.

Otherwise $z$ is their only common neighbor by square exclusion.
To avoid $tz$, delete both centers and identify separately
$$
                   B_s=N_H(s),\qquad B_t=N_H(t)\setminus\{z\}.
$$
These are again nonempty, independent and disjoint. The only
member that loses two incidences is $z$. No vertex outside the
groups and centers loses a degree. For $B_t$ the previous count
works, including a singleton paid for by the terminal $t$. In
fact a merged degree of two with two nonterminal members is
impossible because there is only one other group available.

For $B_s$, let $b=d_H(s)-1$ and let $k$ count the terminals in
$B_s$. The $b$ ordinary members other than $z$ each supply their
degree minus one, and $z$ supplies its degree minus two. No edge
from $z$ goes to $B_t$, by triangle exclusion at $t$. The only
parallel loss is at most $b-1$, from the $b$ ordinary members
to $B_t$. Hence the merged degree is at least
$$
                      2b+1-k-(b-1)=b+2-k\ge3-k.
$$
The lift therefore works verbatim, and no restored turn can use
$tz$. Exchanging $s,t$ proves the other prescription.

In particular any pair of vertices outside triangles occurring in
exactly the same family of $(P+2)$-cycles must occur together in
some $(R+4)$-cycle. In the triangle-free case this
applies to every pair of degree-two vertices on a common chain of degree-two vertices in the union of
$(P+2)$-cycles, including an entire isolated circuit. At adjacent
vertices the pair edge must be a chord of the witness. At distance
two there is a witness missing the chosen leg of the common turn.
