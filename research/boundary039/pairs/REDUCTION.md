# Removing the shared pair by passing to a smaller region

Assume a counterexample to Erdős 64. Use the one-deficit
minimum $B$ and its [subgraph with an actual return](../../boundary034/rotations/BRIDGE.md)
$H$. Every nonempty graph of order below $|B|$ with total degree
deficit at most one has a dyadic cycle. Also, every nonempty
subgraph of $H$ with fewer vertices than $H$ has [deficit at
least three](../minimum/README.md#subgraph-minimality-while-keeping-the-return).
Here deficit means the sum of the shortfalls from degree three.
A dyadic cycle is simple of length $2^j$ with $j\ge2$.

We prove a structural reduction. Its point is that **the same
choice works for every path, cycle and contact set**. It does
not require a bound on the maximum degree.

## The choice

There is a dyadic-free graph $K=J-e$ with $J$ simple and
3-vertex-connected, of order at most $|H|$, of one of these forms.

* $K=H$, with its original return and $e$ the completion edge.
* $K$ consists of an induced subgraph $F$ of $H$ and one new
  vertex $z$ adjacent to $a,b$ in $F$. The vertices $a,b,w$
  are distinct, of degree two in $F$, and all other vertices
  of $F$ have degree at least three and keep **all** their
  neighbors in $H$. Here $e=zw$. In $B$ there is a tree with
  leaves $a,b,w$ and all its other vertices outside $F$.
  We take this tree minimal for joining the three leaves,
  so it is a subdivision of a three-edge star.

In each case the ends of $e$ have degree two in $K$. The tree
in the second case gives an actual exterior route for each pair
of ports. For $i,j\in\{a,b,w\}$ distinct, let $L_{ij}$ be the
simple path lengths in $F$ and $T_{ij}$ the lengths of simple
$i$–$j$ returns in $B$ with no edge and no internal vertex in
$F$. Every $L_{ij}+T_{ij}$ consists of simple cycle lengths
in $B$. In particular the three tree costs, each a sum of two
arm lengths, are available **with their own respective pairs**.

Take a graph of least order among these choices, allowing
either form. The first makes this a nonempty finite minimization
up to names of vertices. We will prove the following property.

**Theorem.** Let $P$ be any simple path or cycle in $K$ on at
least four vertices. Let $T$ be any set of positions on $P$.
Take a component $C$ of $K-V(P)$ avoiding both ends of $e$.
Suppose that precisely one contact $x$ of $C$ on $P$ lies
outside $T$. Then there are distinct $u,v\in T$ and a simple
$u$–$v$ path of length $2^j$, $j\ge1$, with interior in
$C\cup\{x\}$. If only one edge joins $x$ to $C$, the
interior can be required to lie in $C$ alone.

Allowing $x$ in the interior is essential to this argument.
The [packing proof](PACKING.md) uses the theorem to bound
collisions. The paths it ultimately packs meet $P$ only at
their two ends.

## Forcing or descending

All incidences of $C$ in $J$ are present in $K$. There must
be at least three distinct contacts on $P$, since otherwise
removing at most two positions would separate $C$ from the
surviving part of $P$ in $J$. Let $m$ be the number of edges
from $C$ to $x$.

Assume the claimed path does not exist, including the
stronger restriction on its interior when $m=1$. No vertex of $C$ has
two neighbors in $T$, since that gives length two. If there
are at least three edges from $C$ to $T$, take the region
$U=C$ when $m=1$, and $U=C\cup\{x\}$ otherwise. Counting the
edges inside $U$ and from it to $T$, the total shortfall in
$U$ is at most one. Only the unique neighbor of $x$ in $C$
can lose a unit in the first case. In the second only $x$
can be short, and has at least two neighbors in $C$. There
are at least two vertices outside $U$. Apply
[`collapse_contacts`](../../../Erdos64/CollapseContacts.lean)
in $K$. Its smaller-order hypothesis holds since $|K|\le|B|$.
This gives the very path assumed absent.

Hence exactly two edges go to $T$, with distinct ends $u,v$
there and distinct ends $p,q$ in $C$. The region $U$ above
lies entirely inside $H$. Indeed in the second form of $K$,
$z$ is excluded from $C$ and cannot be an $x$ with $m\ge2$,
since a vertex on $P$ already uses at least one edge of $P$.
Write $F'=K[U]=H[U]$. It has fewer vertices than $H$ and at
least two. If $m\ge3$ its deficit is at most two, impossible.
Thus $m=1$ or $2$. Write $r$ for the neighbor of $x$ in $C$
if $m=1$, and for $x$ itself if $m=2$. The deficit of $F'$
is at most three, hence exactly three. No leaf is possible,
since peeling it lowers deficit by at least one while leaving
a nonempty graph. Therefore $p,q,r$ are distinct, of degree
two, and all other vertices have degree at least three.

All edges in $J$ leaving $F'$ have their inner end among
$p,q,r$. Further, every other vertex of $F'$ keeps all its
neighbors in $H$. To see the latter assertion in the second
form, the old port $w$ is excluded from $C$. An old port
$a$ or $b$ in $C$ has an edge to $z$ outside $C$, hence
is an endpoint of a lost incidence and one of the new ports.
The only possible added vertex $x$ of $F'$ is itself $r$.
This verifies the neighborhood condition also after repeated
applications of the argument.

## The new completion and its real exterior

Form $J'$ by adjoining $z'$ to $p,q,r$ in $F'$ and put
$K'=J'-z'r$, where just the edge is deleted. Then $K'$ is
dyadic-free. A cycle through $z'$ would, on replacing its
two incident edges by $up$ and $qv$, open to a simple path
between distinct contacts of the same length through $U$.
A dyadic length is excluded by assumption. A cycle avoiding
$z'$ already lies in $K$.

Here is a verification of 3-connectivity. Upon deleting at
most two vertices of $F'$, paths between the surviving inside
vertices in $J$ can be turned into walks in $J'$ by replacing
outside excursions by passages through $z'$ or omitting them
if they return to the same port. At least one port survives,
so $z'$ is connected too. If $z'$ is deleted, $F'$ is
connected by construction. Upon deleting also $y\in F'$,
each component of $F'-y$ must contain at least two of $p,q,r$.
With no port, it would be separated in $J-y$. With just one
port $d$, it cannot consist of $d$ alone by minimum degree
two in $F'$. Deleting $y,d$ in $J$ would separate its remaining
vertices from the nonempty outside. There are only three
ports, so at most one component is possible. This proves the
claim, including $|J'|\ge4$.

Every component of $J-U$ has neighbors at all three ports.
Otherwise deleting at most two ports disconnects it from a
surviving vertex of $F'$ in $J$. A tree in one such component
with one edge to each port, pruned to those three leaves,
gives the required exterior tree in $J$. To realize it in $B$,
expand any use of the old completion edge of $H$ by its actual
return in the first case. In the second case replace the old
$z$ and its used incidences by the corresponding part of
its exterior star subdivision, keeping just the arms used.
The inserted interiors avoid the entire old real region.
In particular the resulting tree still meets $F'$ only at
its leaves. This verifies the realization without asserting
preservation of lengths by contraction.

Finally $|K'|\le |K|-|V(P)|+2<|K|$. This contradicts the
single minimum chosen above and proves the theorem.

## Which scale survives

The order argument in [packet 037](../../boundary037/metric/ORDER.md)
also works for this $K$. For any nonempty set $S$ of $s$
vertices,
$$
                    \#\mathrm{components}(K-S)\le3s+13.       \tag{1}
$$
For $K=H$ use the earlier $3s$ bound. Otherwise remove the
three real ports as well as $S\cap F$ from $H$. Every remaining
component inside $F$ is an entire component of the resulting
graph by the neighborhood condition. There are at most
$3(s+3)$ such components. Restoring up to three ports and $z$
in $K-S$ adds at most four. In the depth-first tree argument
of packet 037, (1) bounds the number of subtrees branching off
any root-to-leaf path of length at most $\ell$ by
$3(\ell+1)+13$. Giving equal probabilities to children still
gives each leaf probability at least $2^{-3(\ell+1)-13}$.
Thus $\log |K|=O(\ell)$ for the longest simple path length
$\ell$. With $D$ the longest even cycle length in $K$, the
other bounds of that proof give
$$
             \ell\le 10^4D^4,\qquad
             D=\Omega((\log |K|)^{1/4}).
$$
These are bounds in terms of the selected region. The
reduction supplies no growing lower bound for $|K|$ in terms
of $|B|$ or $|H|$.
