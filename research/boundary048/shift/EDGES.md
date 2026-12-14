# Every edge must be missed at one end

Use the [global two-deficit minimum](README.md) with its edge tie,
terminals $x,y$ and completion $J=H+xy$. Write $n=|H|$. This
sharpens the [earlier density bound](../../boundary047/primitive/GENERAL.md).
All degrees above three are allowed.

**Theorem.** For every edge $uv$ of $H$ there is a simple cycle
that avoids the edge, contains at least one of $u,v$, and has
length
$$
                         P+2r,\qquad 1\le r\le4             \tag{1}
$$
for a power $P\ge4$. **Only $r=1,2$ are needed** if every
triangle of $H$ has a vertex of degree at least four. This includes
both triangle-free $H$ and primitive $J$ (every three-edge cut
isolates a vertex). In the latter case every all-cubic triangle
in $J$ would give a nontrivial three-edge cut, since $n\ge9$
by the [order bound](../../boundary012/parity/MINIMUM.md).

Take $B$ to be the union of all cycles of the indicated lengths,
using just the two shifts under the stronger hypothesis. Then
$$
               \delta(B)\ge2,\qquad |E(B)|\ge (6n+2)/5 .        \tag{2}
$$
No edge of $B$ joins two vertices of degree two in $B$. In the
cubic primitive case the two shifts alone cover at least $(7n+4)/5$
different turns, and at least $(2n+4)/5$ vertices have a **common turn**
covered by one of the two even shifts and by an odd $(Q+1)$-cycle.

## One prescribed fold stage

We use [the folding calculation](FOLD.md). In a graph of minimum
degree at least two without a square choose a particular vertex
$t$ of degree two. Fold it, deleting it and identifying its two
neighbors. If a square occurs, stop with that cycle. If the
deficit dropped, the stage ends. Otherwise immediately peel or
fold the merged vertex as in the calculation, stopping whenever
a square occurs. This costs at most two folds and drops the
deficit by at least one unless we have already stopped with a
square. If the first fold is strict the minimum degree remains
at least two, except possibly if the new vertex has degree
below two. In fact the latter cannot occur. Adjacent neighbors
of which at least one is high give degree at least $4+2-4=2$,
and nonadjacent neighbors give at least $2+2-2=2$.
In a neutral stage ending with a peel, the unique neighbor of
a peeled leaf may however drop to degree one.

Any cycle using a switch on reverse lifting through this stage
uses the prescribed $t$ in the stage's original graph. This
is immediate for a switch at the first fold. The second fold
only happens for a neutral triangle with both neighbors of $t$
cubic. The two remaining incidences of the merged vertex then
come from **different** neighbors. So a switch at the second
fold necessarily also switches at the first, where we insert
the turn through $t$ even if its neighbors were adjacent.

## The edge cases

There is no edge with both ends of degree at least four, by the
edge tie. If $u$ is a terminal then $v$ is cubic. Delete $u$,
leaving deficit three and minimum degree two. Use one stage at
$v$. If $u$ has degree at least four then $v$ is again cubic.
Delete the edge $uv$, leaving deficit three, and use one stage
at $v$. In both cases we have a square or a smaller nonempty
graph of deficit at most two. In the latter case take a dyadic
cycle there. Lifting back must use a switch since $H$ contains
no dyadic cycle. Hence $v$ is used, and one or two switches
suffice. These cases also apply with the ends exchanged.

Suppose next that both ends are cubic and $uv$ lies on a
triangle $uvh$. Let $a,b$ be the other neighbors at $u,v$
respectively. The three vertices $a,b,h$ are distinct and
independent by square exclusion. Delete $u,v$. Neither $a,h$
nor $b,h$ has a common neighbor remaining, again by square
exclusion. If $a,b$ have one, say $w$, we have the six-cycle
$$
                          a,u,h,v,b,w,a .
$$
Otherwise identify all three of $a,b,h$ to one vertex. No
parallel edges arise, and its degree is
$d_H(a)+d_H(b)+d_H(h)-4\ge3$ since at most two are terminals.
There is a forced dyadic cycle and it must switch at this
vertex. For a switch involving $h$ restore the two-edge path
through $u$ or $v$ as appropriate. For a switch between $a,b$
restore $a,u,h,v,b$. This is simple because $h$ was included
in the identification. All outcomes avoid the edge $uv$.

It remains that $u,v$ are cubic and $uv$ is on no triangle.
Delete $uv$, leaving deficit four and minimum degree two. Run
one stage at $u$. If no square has occurred, $v$ is still a
separate vertex of degree two. Indeed it is neither a neighbor
of $u$ nor adjacent to a neighbor of $u$ after deleting $uv$.
The first merged vertex is therefore not adjacent to $v$.
A follow-up peel does not affect $v$, and a follow-up fold
cannot merge $v$ or reduce its degree. A duplicated incidence
would have required a square before that fold.

If needed peel any new leaves or isolates while the deficit
is above two. There was at most three deficit after the first
stage, so one peel suffices, without needing to process $v$ in
that case. Otherwise, if the deficit is still above two, run a
second stage at $v$. Thus we have a square or a nonempty smaller
graph of deficit at most two. Nonemptiness is automatic as each
of the two stages removes at most four vertices and $n\ge9$.
Lift a dyadic cycle back, reversing any extra peel unchanged.
There must have been a switch. A switch in the first stage uses
$u$. A switch in the second uses $v$, which persists unchanged
under reversal of the first stage. This proves (1).

If every triangle has a high vertex, the first fold at $u$ in
this last case is strict. A triangle there would have a neighbor
of degree at least four, unaffected by edge deletion. Nor did
this first fold change the two neighbors of $v$, their degrees,
or adjacency between them, since neither was merged. Thus the
fold at $v$, if needed, is strict too. This verifies the
stronger bound.

## Counting

Every vertex lies on a $(P+2)$-cycle by
[one-center identification](../../boundary047/primitive/GENERAL.md).
If an edge of $B$ joined two vertices of degree two in $B$,
(1) would give a third incidence at one of them. Write $Z$ for
the vertices of degree at least three in $B$ and
$X=\sum_{z\in Z}(d_B(z)-2)\ge|Z|$. Then
with $d=|E(B[Z])|$ the number of direct edges between these
vertices, counting their incidences gives
$$
                   2(n-|Z|)=2|Z|+X-2d,
                   \qquad 2n+2d\le5X .
$$

In fact $d\ge2$. If $Z$ contains every vertex then
$d\ge3n/2$ and $n\ge9$. Otherwise, for each vertex outside
$Z$ join its two neighbors in $Z$ by a single edge in a new
graph $L$ with vertex set $Z$. This set is nonempty since
each such vertex has two distinct neighbors, both in $Z$.
There are no repeated pairs by square exclusion. Use only these
new edges in $L$, omitting all direct edges. Each vertex in $Z$
retains its degree in $B$ less its direct incidences. Therefore
$D(L)\le2d$. If $d\le1$ then $L$ has a simple dyadic cycle by
strictly smaller order. Its edges lift via their distinct
intermediate vertices outside $Z$ to a simple cycle in $H$ of
twice that power, impossible.

This gives (2) by $|E(B)|=n+X/2$. In the cubic primitive case
$|Z|=X\ge(2n+4)/5$, and at least $n+X$ turns occur in $B$'s
generating cycles. At each vertex of $Z$ at least two turns
also occur on odd $(Q+1)$-cycles by
[the single-edge contraction argument](../../boundary047/primitive/README.md#uniform-density-with-two-even-shifts).
The two families among three turns intersect.

These are necessary conditions. The omission at an endpoint
is simultaneous with the bound on its cycle length, but the
powers can vary from one tested edge to the next.
