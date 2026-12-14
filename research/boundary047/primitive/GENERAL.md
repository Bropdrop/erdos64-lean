# The two even shifts with no degree ceiling

Use the same [global two-deficit minimum](README.md), including
its edge tie, and write $n=|H|$. In this note degrees above three
are allowed **anywhere** except as restricted by minimality. Let
$A$ be the union of cycles of length $P+2$ and let $A^+$ also
include all cycles of length $R+4$, for powers $P,R\ge4$.

1. **Always** $\delta(A)\ge2$, even with triangles.
2. If $H$ is triangle-free, then
   $|E(A^+)|\ge(6n-4)/5$. There is no cut assumption here.
3. More generally if $J=H+xy$ is primitive, i.e. every three-edge
   cut isolates a vertex, and $H$ contains $t$ triangles, then
   $$
                          |E(A^+)|\ge(6n-4-t)/5.
   $$
   Every edge of $A^+$ between two vertices of degree two in $A^+$
   either touches a terminal or lies on a triangle of $H$.

## Collapsing all neighbors

Delete one vertex $v$ and identify its $d$ neighbors into one vertex,
discarding edges between them. Those edges form a matching, since
a two-edge path among the neighbors would give a square through $v$.
No other vertex has two incidences into this set, again by square
exclusion. If $k$ of the neighbors are terminals, the degree after
identification is at least $2d-k-2\lfloor d/2\rfloor\ge d-k$.
Its deficit is thus at most $k+(3-d)_+$, covered by the original
deficits of the neighbors and $v$ itself. The result is simple,
nonempty and smaller, so has a simple dyadic cycle. As before it
must switch between two different preimages. Inserting the turn
through $v$ gives a simple cycle of length $P+2$, proving (1).

## Two adjacent groups

Suppose $uv$ is an edge of $A^+$ between two vertices of degree
two in $A^+$, neither a terminal, and suppose it lies on no triangle
in $H$. Assume either the hypothesis of (2) or that of (3). Both
ends already use $uv$ in $A$. Delete both, identifying separately
all vertices in each of the two groups
$$
             N_H(u)\setminus\{v\},\quad N_H(v)\setminus\{u\}.
$$
These groups are disjoint because the edge is on no triangle.
There are no edges between groups by square exclusion. As before
discard internal matching edges in each group. No parallel edges
are created.

A group of size $d\ge3$ with $k$ terminals gives degree at least
$d-k$ just as above. For $d=2$, if its members are nonadjacent,
the degree is at least $4-k$. Otherwise they and their common
deleted neighbor form a triangle. This only needs consideration
under hypothesis (3). At least one member has degree at least
four in $H$. Indeed otherwise all three vertices are cubic in
$J$, giving a forbidden three-edge cut. The complement has at
least two vertices by the [order bound](../../boundary012/parity/MINIMUM.md).
The extra incidence brings the degree of the merged group to at
least $2\cdot2-k-2+1=3-k$. Thus both groups preserve the required
deficit bound.

A dyadic cycle is forced. If only one identification switches
preimages, restoring its turn gives a $(P+2)$-cycle at that end
avoiding $uv$. This would give at least three incidences in $A^+$
there. With both switches restore both turns, inserting the two
different deleted vertices. This gives a simple $(R+4)$-cycle
avoiding $uv$, again impossible. With no switch the dyadic cycle
lifts unchanged, so all cases contradict the assumptions.

## A triangle costs at most one edge

Under (3) each triangle of $H$ contains at least one vertex of degree
at least four, by the same three-cut argument. Suppose $uv$ on a
triangle is an edge of $A^+$ with both ends of degree two there,
neither a terminal, and $v$ has degree at least four in $H$.
Delete only $u$, identifying $N_H(u)\setminus\{v\}$ into a single
vertex. The incidence lost at $v$ creates no deficit. The group
again has deficit at most its original contribution, by the same
single-group calculation as above. Here a group of size two has
nonadjacent members, since a second triangle at a cubic $u$ would
share an edge with the first, giving a square. No duplicated edge
to $v$ arises either, by square exclusion. Thus a forced cycle
restores to a $(P+2)$-cycle using the turn at $u$ opposite $uv$
(that is, two incidences other than $uv$), again impossible.
Consequently only the edge between two cubic members of a triangle
can contribute to the extra count after terminal edges are set aside.

## Counting

Let $Y$ consist of the degree-two vertices in $A^+$ and put
$Z=V(H)\setminus Y$. There are at most $4+t$ edges within $Y$
in $A^+$, by the four terminal incidences and the preceding argument. For (2) use $t=0$. Write
$X=\sum_{z\in Z}(d_{A^+}(z)-2)\ge |Z|$. Then
$$
 2(n-|Z|)\le8+2t+2|Z|+X,\qquad 2n-8-2t\le5X.
$$
The identity $|E(A^+)|=n+X/2$ proves the claims. These are
necessary conditions on a minimum, without a deduction that the
two length classes themselves force a dyadic cycle.
