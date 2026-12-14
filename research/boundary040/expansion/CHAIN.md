# Choosing the interval and its return together

Use the $m$ disjoint subgraphs from [production](PRODUCTION.md)
and the [parameters](README.md) of the expansion theorem.
In particular $G$ has vertex expansion at least $1/D$.
Write $h=\lceil D^{35}\rceil$. All bounds below are for
sufficiently large $n$.

## A series of short choices

Begin at any one of the subgraphs. Orient its pair of trees
as entry and exit arbitrarily. Grow a sequence one member
at a time. From the outset forbid the single vertex where
the first arm meets the first entry tree. Also forbid every
core, even of an unused member, and every vertex used on
the connections already made. These connections include the portions used inside
trees, but not the as yet untouched current exit tree. The
forbidden set has size at most $mh$, as follows inductively.

The current exit tree and every tree of every unused member
are intact. In the graph with the forbidden vertices removed,
connect the current exit tree to the **union of all trees of
unused members** by a shortest path. Such a path has length
at most $D^4$. Indeed a set starting with $t$ vertices and
of size at most $n/2$ grows in a step by at least a fraction
$1/(2D)$, since $mh\le t/(2D)$. Balls from the two sets
therefore meet in at most $O(D\log n)$ steps. Take the
reached member next, with the reached tree as its entry.
Shortestness makes the connecting path meet neither the
starting tree again nor any unused tree internally, in
particular not the new exit tree. Use the unique paths in
the two trees from the landing vertices to the ends of
the specified arms. Each connection including these two
portions uses fewer than $D^7$ vertices. Together with the
core bound $D^{30}$ this justifies the induction. Repetition
gives a sequence using all members. Unused portions of trees
do not need to be protected after their connection is made.

Use the shorter arc on each cycle for a base path, starting
and ending at the arm ends in the very first and very last
trees. Retain both arcs as options. Write $Z$ for the vertices
of this entire union of paths, including the longer arcs
but excluding the unused portions of the trees. The connections
are disjoint from each other and from the cores. Thus **any**
choice of arcs gives a simple path. We have
$$
                         m\le |Z|\le mh .
$$
Partition $Z$ in order into $m$ groups. Give each core the
following connecting path through the two trees, including
its endpoints. Give the initial vertex of the base path to
the first group and its last vertex to the last group.
Equivalently, group $i$ from its first core vertex goes up
to but excludes the next core. The groups are connected of
size at most $h$, with just one path edge between successive
groups in this construction. Other edges of $G$ are ignored.
Let $z_i$ be the distance along the base path to the first
vertex of group $i$ on that path. They are strictly increasing
integers, with $z_{i+1}-z_i\le h$.

## Actual simple cycles over many different spans

Prune at $Z$ in $G$. This costs $o(n)$ vertices, since
$mhD=o(n)$. At least $m/(D+1)$ vertices of $Z$ have a
neighbor in the common remaining graph $R$, of expansion
at least $1/(8D)$. Take a breadth-first tree in $R$,
of diameter at most $D^5$. Choose one such contact in each
group having one, and one edge from it to that tree.

Inside $Z$ take the tree formed by the base path and each
longer arc with its last edge deleted. This spans every
group and induces a tree on it. Color the selected contacts
by the sum modulo two of their depth in this tree and the
depth of their chosen neighbor in the tree of $R$. Keep
a larger color class. The set $X$ of corresponding $z_i$
has size at least
$$
                 |X|\ge m/(2h(D+1))\ge m/D^{38}.             \tag{1}
$$

For two retained groups $i<j$, the tree path in $Z$ between
their contacts and the path through $R$ give a simple cycle.
The two attachment edges are different. Even if the neighbors
in $R$ coincide, the latter path is simple. The parity of
tree distance is the sum of the depth parities, so this
cycle has even length $B$. Put $d=z_j-z_i$. We have
$$
                        |B-d|\le 5h.                          \tag{2}
$$
Indeed only the two end groups can change their contribution
to the tree path from that in the base segment. Each costs
at most $h$, and the return costs at most $D^5+2$.

All $j-i-1\ge d/h-1$ strictly intervening groups use their
shorter arcs and can change independently. Pair the one-edge
increases, leaving at most one unused. Together with the
two-edge increases this realizes **every even increase**
from zero through at least $d/h-2$ (meaning every even integer
at most this bound). The path in $R$ and the end groups do
not change. These are actual cycles in $G$.

## A simultaneous choice of span and length

Suppose no such cycle has power-of-two length. Let $q$ be
the least power of two at least $128h$. Consider any
half-open interval of dyadic integer length $V\ge16qh$.
Subdivide it into $q$ equal bins numbered from zero.
Pair bins $i$ and $i+q/2-2$ for $2\le i<q/2$.
They are disjoint pairs. If both contained points of $X$,
the corresponding difference would satisfy
$$
                  V/2-3V/q<d<V/2-V/q .
$$
By (2), $B<V/2$ and
$$
                V/2-B<4V/q\le V/(32h)<d/h-2 .
$$
Since $V/2$ and $B$ are even, the changes above give a
simple cycle of length $V/2$, impossible. Consequently at
most $q/2+2\le3q/4$ bins can contain points. This uses
only the difference interval actually supplied by the two
end groups. No lower bound on variation relative to the
entire graph order is required.

Start with $[0,V_0)$, where $V_0$ is the least power of two
greater than $mh$. Recurse on the occupied bins down to
length below $16qh$, counting integer positions there.
Each subdivision loses a factor of at least $4/3$ in the
ratio of available positions to the original length. With
$\theta=\log(4/3)/\log q$ we get
$$
          |X|\le V_0(16qh/V_0)^\theta .
$$
All subdivisions use integer endpoints. This contradicts
(1). Explicitly $V_0\le2mh$ gives
$\log(V_0/|X|)\le75\log D$ for large $n$.
On the other hand $\log q\le36\log D$ and
$\log(V_0/(16qh))\ge(\gamma/11)\log n$, so
$$
  75\log D\ \ge\
        \frac{\log(4/3)}{36\log D}\frac{\gamma}{11}\log n .
$$
With $\log D=\sqrt{\gamma\log n}/1000$ this is impossible.
This completes the [expansion theorem](README.md).

The use of two trees per member is needed only for constructing
a long sequence. The eventual cycle may start and end inside
different members, with intervening members adjusted after the
positions have been chosen. This accounts for both the
absolute fixed cost and the ordering of the changes.
