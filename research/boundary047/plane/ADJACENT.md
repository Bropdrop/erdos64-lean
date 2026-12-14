# Two neighboring faces have no additional exterior loss

Use the [normalized graph](README.md) on the sphere.
In this note a face means a **primal** face of $R$.
Only use faces that avoid $v$. On each face $A$ write
$[L_A,U_A]$ for the interval from the facial rule, using
the lower endpoints common to all port pairs:
$$
 \ell(1)=1,\qquad\ell(3)=2,\qquad
 \ell(7)=4,\qquad\ell(15)=6 .
$$
Thus if the sites around the face have orders $n_x$,
with hubs counted as $n_x=1$, and $k_A$ of its edges
are marked, $L_A=\sum_x\ell(n_x)-k_A$ and
$U_A=\sum_x n_x-k_A$.

**Pair test.** If faces $A,B$ share edge $e=ij$ and
$m_e$ is its mark bit, every integer in the interval
$$
 \left[
 L_A+L_B-\ell(n_i)-\ell(n_j)+2m_e,\quad
 U_A+U_B-n_i-n_j+m_e
 \right]                                                   \tag{1}
$$
is a simple cycle length in the original graph. The
different coefficients of $m_e$ are intentional.

## A small square test

There is no facial four-cycle avoiding $v$ with two
marked edges incident to the same hub. If the four
vertices in order are the hub, a site of order $p$,
a vertex of order $x$, and a site of order $q$, then
$p,q\in\{3,7,15\}$. There are $2+j$ marks, with
$0\le j\le [p>3]+[q>3]$ since a triangle site allows
just one. The corresponding lower and upper endpoints
are
$$
      \ell(p)+\ell(q)+\ell(x)-1-j,\qquad p+q+x-1-j.
$$
For clarity, the following exhaustive check only uses
these three variables and the number of remaining marks.

~~~python
ell = {1:1, 3:2, 7:4, 15:6}
for p in [3,7,15]:
    for q in [3,7,15]:
        for x in ell:
            for j in range(1+(p>3)+(q>3)):
                assert any(ell[p]+ell[q]+ell[x]-1-j <= k <= p+q+x-1-j
                           for k in [4,8,16,32,64])
~~~

## A chord or shared hub would isolate a single vertex

Let $C$ be the boundary of the union of $A,B$. It is a
simple cycle by polyhedral face intersection. Two claims
about its vertices will suffice.

1. The only chord is $e$.
2. A hub outside $C$ cannot have marked edges to two
   vertices of $C$.

For the first claim any other chord would have to join
$p\in A-B$ to $q\in B-A$ by facial inducedness. For
the second, if the hub is $z$, its two contacts likewise
have the form $p,q$ by the [single-face result](README.md#facial-lengths).
In the second case $p,q$ are cubic sites.

Use this exterior path $pq$ or $pzq$ and close through
the two face interiors across the interior of $e$. We
obtain a simple closed curve meeting the graph along the
path and once across $e$. Each side strictly contains
one of $i,j$, both different from $v$, so the side away
from $v$ has a nonempty set $X$ of vertices and the
opposite side contains a nonroot vertex as well. No
edges out of $X$ are possible except $e$ and contacts
with vertices of the exterior path.

For a chord, restore with $X$ any of $p,q$ having at
least two neighbors in $X$. Their combined deficit
cost is at most two whether restored or omitted. The
crossing of $e$ adds at most one. Hence (2) of the
normalization forces $X$ to be a singleton. Its vertex
has at least three neighbors, so must see both $p,q$,
giving a triangle.

For the two marked edges, each of $p,q$ has one
neighbor strictly on each side, since it is cubic
and the curve enters through its face between the
two boundary edges there. If $z$ has any neighbor
in $X$, restore all of $p,q,z$. Then $p,q$ have
degree at least two and $z$ has degree at least
three. This again gives deficit at most three,
impossible for this proper nonsingleton. Otherwise
omit all three. Again $X$ must be a singleton,
say $x$, adjacent to $p,q$ and incident with $e$.
The cycle $pzqx$ bounds a face. Indeed the only
neighbor of $x$ besides $p,q$ is across $e$, on
the side of this cycle containing the closing arc.
At $p,q$ the unused edges are on the other side of
the original curve, and at $z$ no edge goes into
the chosen side. Thus no edge enters the region
between $pzq$ and $pxq$ on that side. This is the
forbidden square above, proving the second claim.

## Using the claims

In the [general interval](README.md#counting-the-actual-lifts)
for $C$, every request is granted except for a loss
of exactly $m_e$ at $e$. Indeed, if $e$ is a marked
hub-to-site edge, the site requests its already visited
hub. If $e$ has a suppressed hub, the two requests
there compete and one is denied. All further denials
would require a second chord or an exterior hub with
two requests. The cycle has $k_A+k_B-2m_e$ marks.
Summing and subtracting now gives (1).

## What can be reserved on a larger patch

More generally suppose a set $\mathcal X$ of faces
has cut boundary a single simple cycle $C$ avoiding
$v$. Here the boundary consists of the edges with
exactly one face in $\mathcal X$. Call edges with
both faces in $\mathcal X$ internal, those with
neither exterior. Fix one face or two adjacent faces
of $\mathcal X$, and call the vertices of $C$ on
them covered. To use the general interval (3) of
the normalization, the following is an upper bound
on $\rho$:

* charge one per marked internal edge,
* plus one per **uncovered vertex of the cycle**
  incident to at least one marked exterior edge.

For a visited hub, an unused marked edge to it is
internal or exterior. An unvisited hub lies wholly
on one side, since a change of side in the cyclic
list of its incident faces would put it on the cycle.
Thus its requests are all internal or all exterior.
The internal contribution is bounded as claimed,
including at a marked edge with a suppressed hub
where at most one request is lost.

For the exterior contribution, a marked edge with
a suppressed hub can cost one only when both ends
are on $C$. They cannot both be covered, since
the exterior edge would be a chord of the face or
an additional chord of the selected pair. Charge
one uncovered site. At an unvisited ordinary hub
at most one incoming request can be from a covered
site, by the claims for one or two faces. Keep
that request if present, charging all denials to
uncovered requesting sites. At a visited ordinary
hub charge its uncovered requesters in the same
way. For the remaining requests from covered sites,
the receiving hub must itself be uncovered by the
chord argument. It receives at most one such request
by the same exterior hub bound. Charge the hub for
that one. Each site makes at most one request, so
there is no double charge. This proves the bound.
