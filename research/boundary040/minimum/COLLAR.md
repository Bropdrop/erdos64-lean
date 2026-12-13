# A second completion test at all three pairs simultaneously

Start with the [one-deficit minimum and return region](../../boundary034/rotations/BRIDGE.md)
$B,H$ under a hypothetical failure of Erdős 64. We strengthen
the [single-region reduction](../../boundary039/pairs/REDUCTION.md)
while keeping a graph of the form $K=J-e$ with $J$ simple and
3-connected. No upper degree bound is required. A power length
can be two for an open path. A dyadic cycle always has length
at least four.

**Theorem.** There is one dyadic-free $K$ with
$|K|\le |H|$ and two degree-two terminals, of the forms below,
with the following property. Let $P$ be any simple path or
cycle in $K$ on at least four vertices. Omit at most two
components off $P$ as specified below. Suppose a remaining
component $C$ has at least two vertices, and exactly three
edges to $P$ at distinct positions. For **each** pair of
positions let $A$ be the lengths of simple paths between them
with interior in $C$, using the two indicated edges. Then,
with powers $Q,R,S$ allowed to vary,
$$
            Q\in A,\qquad R+1\in A,\qquad
               \{S-1,S-2\}\cap A\ne\varnothing .             \tag{1}
$$
Here $Q,S\ge4$ and $R\ge2$. When the corresponding two
inner ends are nonadjacent, $A$ additionally contains $T+2$
for a power $T\ge2$. The choice of $K$ works before selecting
$P$, the component, or the pair. The costs are actual
passage lengths including both attachment edges.

In particular (1) gives a choice just below some power at
the **same** pair where a power and a choice just above some
power occur. The powers need not agree. For example, if all
lengths of $A$ lie in $[q-2,q+1]$ for a power $q\ge8$, then
$q,q+1$ and at least one of $q-1,q-2$ occur. If $q\ge16$ and the two
inner ends are nonadjacent, even this narrow placement is
impossible by the $T+2$ assertion.

## The choice of region

Include $H$ with its completion edge and actual return as
one candidate. For the others, take an induced subgraph
$F$ of **$H$** with three distinct degree-two vertices
$a,b,w$. Every other vertex has degree at least three in
$F$ and keeps every neighbor it had in $H$. Require

* adjoining a new vertex adjacent to exactly $a,b,w$ gives
  a 3-connected graph $J_0$,
* there is a tree in $B$ with leaves exactly $a,b,w$ and all
  other vertices outside $F$.

Consider either of two additions to $F$.

1. Add a vertex $z$ joined to $a,b$.
2. Add a triangle on new vertices $u,v,z$ with edges $au,bv$
   to $F$.

In both cases the two terminals are $w,z$ and the removed
completion edge is $wz$. In the second case the completion
is obtained by replacing the degree-three center of $J_0$
by a triangle with a different old neighbor on each vertex.
This preserves 3-connectivity. If no triangle vertex is
deleted, use connectivity after deleting the same vertices
in $J_0$ and expand the center. If at least one triangle
vertex is deleted, at most one old vertex is deleted, so
the remaining old graph is connected by deleting the center
and that old vertex in $J_0$. The remaining triangle part
is connected with at least one surviving attachment.

Keep only dyadic-free candidates $K$, and choose one of
least order among all three forms. A triangle $F$ itself
**cannot** qualify. The first addition closes its two-edge
path between $a,b$ to a 4-cycle, and the second closes the
single edge to a 4-cycle. The argument only requires
minimality within this stated family.

For $K=H$ omit the components containing either terminal.
Otherwise omit the component containing $w$ if present and
any component meeting the new vertex or triangle. There is
at most one of the latter since the added vertices induce
a clique.

## Descent with actual exterior trees

We detail why the same selection still has the full
[private-contact conclusion](../../boundary039/pairs/REDUCTION.md#forcing-or-descending).
Suppose a nonomitted component $C$ has exactly one contact
$x$ outside a set $U$ of positions of $P$. It must have
at least three contacts, by 3-connectivity of the completion.
We seek a power-length path between distinct positions of
$U$, interior in $C\cup\{x\}$, or in $C$ alone if only
one edge from $C$ reaches $x$.

Write $m$ for the number of edges from $C$ to $x$. Use
$D=C$ for $m=1$ and the induced subgraph on $C\cup\{x\}$
otherwise. If at least three edges from $C$ reach $U$,
the [contact comparison](../../../Erdos64/CollapseContacts.lean)
applies unchanged. In detail, two distinct positions of
$U$ joined to one vertex give length two. Otherwise add
one vertex to $D$ joined to the neighbors of $U$ in $C$.
It has degree at least three. Only the sole neighbor of
$x$ when $m=1$, or $x$ itself when $m\ge2$, can be short
by one degree. This graph has fewer vertices than $B$.
The forced dyadic cycle passes through the new vertex
and splitting it back gives the desired path, since equal
ends would give a dyadic cycle in $K$.

Thus suppose exactly two edges to $U$ have distinct contacts,
with distinct inner ends $p,q$. We check that $D$ belongs
to the real part. In both added forms, $C$ avoids the new
vertices and $w$. In the first form the added vertex has
degree two, so if on $P$ it has at most one neighbor
outside $P$. In the second form each new vertex has at
most one neighbor in the real part. Hence $x$ cannot be
new if $m\ge2$. In all cases $D$ is induced in $H$ and smaller
than $H$. For $m\ge3$ it would have deficit at most two,
contradicting [subgraph minimality](../../boundary039/minimum/README.md#subgraph-minimality-while-keeping-the-return).
Thus $m=1$ or two. The deficit is at most three and hence
exactly three. There is no leaf since peeling it would lower
deficit while leaving a nonempty subgraph. Consequently
$p,q$ and the sole neighbor of $x$ if $m=1$, or $x$ itself
if $m=2$, are distinct vertices of degree two. Write $r$
for the third. Every other vertex keeps all its neighbors
in $H$. Indeed when there is an old real part $F$, an old
port $a$ or $b$ in $C$ loses its edge to the new vertex or
triangle, so is one of the new ports by equality of the
deficit bound. The old $w$ was excluded from $C$.

All edges from $D$ to its outside in $J$ have their inner
ends among $p,q,r$. Adjoining a center at these ports gives
a 3-connected graph. After deletion of at most two vertices
of $D$ replace outside excursions in $J$ by walks through
the center. The center has a surviving neighbor. On deleting
the center use connectedness of $D$. If also deleting a
vertex $s$ of $D$, each remaining component must contain
two of the ports. Otherwise it is separated in $J-s$, or
it has a single port whose further deletion separates the
remaining part from the outside. It cannot consist of that
port alone by minimum degree two in $D$. Since there are
just three ports, this proves connectivity.

Every component outside $D$ in $J$ touches all three ports,
since otherwise deleting at most two vertices separates it
from a surviving vertex of $D$. Use one such component
to join the three ports by a tree with just these three
leaves. This is done by taking one edge to each port and
pruning the connecting tree inside the component. For
$K=H$ expand any use of the completion edge by the actual
return. In either added form, consider the part of the tree
on new vertices together with its edges to $F$. If nonempty
it is connected. Otherwise each of two nonempty parts would
need at least two edges to $F$, since no new vertex is a
leaf of the whole tree. There are only three such edges in
$J$. Replace this part by the subtree of the old exterior
tree joining precisely its two or three used old ports.
The inserted interior avoids all of $F$, so this still gives
a tree in $B$ meeting $D$ only at the three leaves. This
argument preserves the tree property without asserting
unchanged lengths.

In particular $D$ satisfies **both** real-region requirements.
The first addition at $p,q$ would have order at most
$|K|-|V(P)|+2<|K|$. It must contain a dyadic cycle,
necessarily using both its new edges. Replacing these by
the two original edges from $U$ to $p,q$ gives the required
power-length path, including the stronger interior condition
for $m=1$.

## Pricing the triangle

Return to the three single attachment edges in the theorem.
Their inner ends are distinct. If $|C|=2$, three edges
to $P$ cannot supply minimum degree three on both vertices.
For larger $C$ deleting at most two inner ends could not
separate a remaining vertex from $P$ in $J$. Thus in the
preceding argument we have $m=1$ and $D=C$, for **any**
choice of which contact to designate as $x$.

The first addition gave $Q\in A$. The second addition has
order $|C|+3\le |K|-|V(P)|+3<|K|$. It too has a dyadic
cycle. The cycle is neither in $C$ nor in the new triangle,
so uses both joining edges and one or two triangle edges.
Its portion in $C$ therefore has length $S-3$ or $S-4$.
Adding the two actual attachment costs proves the last
part of (1).

If $p,q$ are adjacent their edge gives $R+1=3$. Otherwise
add the edge to $C$. Only the third port has a deficit.
A forced dyadic cycle gives a $p$–$q$ path of length $R-1$
in $C$, proving $R+1\in A$. For nonadjacent $p,q$ a common
neighbor gives $T=2$. Otherwise identify $p,q$ in $C$,
preserving all other degrees and leaving only the third
deficit. The forced cycle opens to a path of power length
$T$ in $C$, since a cycle lifting to one end alone is
impossible there. This proves the remaining assertion.

## Using the selected graph

The [component estimate](../../boundary039/pairs/REDUCTION.md#which-scale-survives)
$\#\mathrm{components}(K-S)\le3|S|+13$ for nonempty $S$
is unchanged. In the added forms delete also the three real
ports in $H$ along with $S\cap F$ and apply the estimate
for $H$. Restoring the three ports creates at most three
additional components, and the surviving added clique at
most one. Thus the same depth-first bound on order applies.
The [simultaneous assignment](../../boundary039/pairs/PACKING.md)
and its long-bridge packing proof in $K$ use precisely this
estimate, the private-contact conclusion, the two omitted
components and 3-connectivity of $J$.

A cycle wholly in the real region is already in $B$. A
cycle in the triangle form using both joining edges may
be transferred by substituting the actual $a$–$b$ exterior
tree path for the section through the triangle. Its cost
must be recomputed. A triangle consisting entirely of the
three new vertices is not transferred. No assertion about
arbitrary costs in $B$ follows solely from minimality of
this selected $K$.
