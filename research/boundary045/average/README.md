# Doubling averaged over the three pairs of ports

Let $F$ be a finite simple graph with three distinct degree-two
ports. Assume adding a new vertex adjacent to exactly the three
ports gives a 3-connected graph. Assume also that **in $F$**
there are no simple cycles of lengths four or eight. No upper
degree bound is imposed. For each unordered pair of ports $p,q$,
write $d_{pq}$ and $D_{pq}$ for the shortest and longest lengths
of simple $p$–$q$ paths in $F$.

**Theorem.** Unless $F$ is the bare triangle,
$$
             \sum_{pq}(D_{pq}+1)\ \ge\ 2\sum_{pq}(d_{pq}+1).
$$
Thus doubling holds on average, charging one extra edge per
passage. No simultaneous disjointness of the three paths inside
one copy is claimed.

For an individual pair it can fail. Use the
[order-seven type 2](../../boundary041/repairs/CORE.md#the-smallest-possible-patterns).
Take two triangles $A12$ and $C34$, join $1$ to $4$ by an edge,
and join $2$ to $3$ by a path through $B$ of length two. The
ports are $A,B,C$. Adding the center gives the graph obtained
from $K_4$ by expanding two vertices into triangles, attaching
the old edges at distinct vertices of each. This preserves
3-connectivity. In one expansion, if the new triangle
survives intact contract it. If at least one of its vertices
is lost, the rest of the old graph stays connected by
3-connectivity and at least one surviving attachment to that
graph remains. Cycles in $F$ have lengths three or five through
seven. The pair $A,C$ has minimum three and maximum six, with
six-edge path $A,1,2,B,3,4,C$. Thus $7<2\cdot4$.

## A zero surplus pair

Write $e_{pq}=D_{pq}-d_{pr}-d_{qr}$ where $r$ is the remaining
port. All three surpluses are nonnegative. The graph $F$ is
2-connected and so admits a simple $p$–$q$ path through $r$
by two disjoint arms. We need $\sum e_{pq}\ge3$.

We recall precisely the [second-edge argument](../../boundary040/minimum/README.md#the-two-branches-of-a-longest-passage).
Consider a longest path **through** the third port, and write
$d$ for the distance between its ends. If its two branches
from the third port are geodesic of length $a$ and of length
$B'$ at most one above geodesic, respectively, and
$a+d-B'>2$, the end $x$ of the geodesic branch has its
second edge in the following configuration:
$$
                 x-r-s-q,\qquad rw,sw .
$$
Here $r,s$ are outside the path, $q$ is on the first branch
three steps from $x$, and $w$ is on the second branch at a
position $j$ measured from the third port, with
$$
                         a-2\le j\le B'+2-d.                 \tag{1}
$$
The two vertices $r,s$ form a whole component outside the
path with exactly these contacts. In particular $a+d-B'\le4$.
This last inequality holds also when the second-edge argument
is unnecessary because $a+d-B'\le2$. The earlier proof uses
exclusion of 4-cycles and applies whenever the two branch
lengths sum to at most one above the sum of the two distances.

Suppose $\sum e_{pq}\le2$. Choose a pair $x,y$ of zero
surplus and denote the third port by $z$. Put
$$
 d=d_{xy},\qquad A=d_{zx},\qquad B=d_{zy},\qquad A\ge B
$$
by naming the ends appropriately. On a longest $x$–$y$ path
through $z$ the two branches $X,Y$ from $z$ to $x,y$ must
both be geodesic, of lengths $A,B$. Use indices starting at
$z=X_0=Y_0$. We have
$$
                           d+A-B\le4.                         \tag{2}
$$
More generally **any** zero-surplus pair satisfies the same
inequality with the corresponding labels, since we can take
the longer geodesic first.

Whenever $A+B-d\ge5$ the other two surpluses must each be
one. Indeed for either such pair the left side of its version
of (2) is at least $A+B-d$, so neither is zero. The assumed
sum now gives
$$
                    D_{zy}=A+d+1,\qquad D_{zx}=B+d+1.         \tag{3}
$$

An additional observation when $A+B-d\ge6$ will be useful.
Every simple $x$–$y$ suffix avoiding $X$ except at $x$ has
length **exactly** $d$. If it has length more than $d$, then
by (3) it has length $d+1$. Prepending $X$ produces a
longest $z$–$y$ path through $x$. Its branch from $x$ to
$z$ is geodesic of length $A$ and the other branch has
length $d+1$. By (1) we would have $A+B-(d+1)\le4$, a
contradiction. Interchanging $x,y$ gives the corresponding
assertion for suffixes avoiding $Y$.

## When the second edge is forced

Suppose $d+A-B>2$. Apply the configuration above at $x$
with $a=A,B'=B$. We have $A\ge4$ since $q$ cannot be $z$,
whose two edges are already used. If $A\ge5$, (2) gives
$A+B-d\ge 2A-4\ge6$. From $x$ go to $w$ via $r$ or via
$r,s$, then follow $Y$ to $y$. The two resulting suffixes
differ by one and avoid $X$ except at $x$, contradicting the
additional observation.

Thus $A=4$ and $2\le j\le B+2-d$. At $j=2$ the path
$x,r,w$ and the two branch segments to $z$ close a simple
8-cycle. Also $w\ne y$ by degree two, so $j\le B-1\le3$.
This leaves $j=3$ and $B=4$, forcing $d=3$ by the upper
bound on $j$ and $d+A-B>2$. The same configuration holds
at $y$ with attachment at $X_3$. The two outside components
are distinct as the first does not touch $y$. Join $x$ to
$Y_3$ and $y$ to $X_3$ by the three-edge routes through
these components. With $xX_3$ and $yY_3$ this gives a
simple 8-cycle.

## The two remaining distances

Now $d+A-B\le2$. Thus $d=1$, or $d=2$ and $A=B$.
Two ports cannot both be adjacent to a third unless $F$
is the bare triangle. Otherwise deleting the first two
would separate the third and the added center from the rest.

There is no chord on either individual branch by geodesicity.
Every component away from $X\cup Y$ has at least three
distinct contacts on the two branches, by 3-connectivity
after adding the center. No component touches $z$. Two
contacts on the same branch must be at least three steps
apart, since a path through the component has length at
least two and must equal their spacing. Indeed it cannot
be shorter by geodesicity or longer by maximality through
$z$. Equality at two gives a 4-cycle. In particular no
component is possible if $A\le3$.

If $A+B-d\ge5$, (3) applies. A link of length $c$ between
$X_i$ and $Y_j$, with $i,j>0$ and interior off both branches,
satisfies
$$
                c+|(A-i)-(B-j)|\le d+1\le3.                 \tag{4}
$$
To see this use the link in either direction from $z$ to
one port along one branch and then the other. A component
must contact both branches. Indeed three contacts in order
on one branch would be leaves of a tree through the component.
The sum of its first-to-middle and middle-to-last lengths
exceeds the outer length by twice the positive middle arm,
impossible since all three lengths equal their spacings.
Of three contacts take two on one branch and one on the
other. The two cross links through the component have
$c\ge2$, so (4) places the two same-branch contacts at
spacing at most two, impossible. Thus there are no components
in this case either. This covers every case, since $A\ge4$
implies $A+B-d\ge2A-2\ge6$.

Consequently all additional edges are chords across the
two branches. We finish directly.

* Let $d=1$. The edge $xy$ uses the second edge at both
  ends, and $B\ge2$. If $A+B-1\ge5$, any other chord
  $X_iY_j$ satisfies $i=j$. In fact use it from the
  $X$ prefix to the $Y$ suffix and then the edge $yx$,
  obtaining $i+1+B-j+1\le B+2$ by (3). The reverse switch
  gives $j\le i$ as well. Now $X_1,X_2$ need the two
  aligned chords to $Y_1,Y_2$ by the degree bound, giving
  a 4-cycle. In the smaller cases $(A,B)=(2,2),(3,2)$,
  in the first case the mandatory chord $X_1Y_1$ gives
  a 4-cycle through $x,y$. In the second $X_2$ needs
  the chord to $Y_1$, giving a 4-cycle through $z$.
* Let $d=2$, $A=B$. For $A\ge4$ each end's second edge
  must reach the penultimate vertex of the other branch
  by the exact suffix observation. These two chords give
  a 4-cycle with the two terminal edges of the branches.
  The case $A=1$ was already excluded by the adjacency
  of both ports to $z$. For $A=2$ a chord from $x$ to
  $Y_1$ gives a 4-cycle through $z$. For $A=3$ a common
  neighbor of $x,y$ forces, up to symmetry, the chord
  $xY_2$. The chord $yX_2$ gives the same 4-cycle as
  in the large case, so $y$ must use $yX_1$. Now $X_2$
  needs a chord. Going to $Y_1$ creates a 4-cycle
  through $z$ and going to $Y_2$ creates the 4-cycle
  $X_2,Y_2,y,X_1,X_2$. The vertex $y$ is already full.

This exhausts the possibilities, proving the theorem.

## Selecting a circuit with sufficient total range

Let $Q$ be a finite nonempty bridgeless cubic loopless multigraph.
At each vertex put a separate copy of a graph satisfying the theorem,
excluding the bare triangle. The graphs and the bijections between
their three ports and the incident edges may vary. For each edge of
$Q$ join the corresponding ports by a single edge.

There is a simple circuit of $Q$, allowing two parallel edges, such
that among its simple cycle lifts the maximum length is at least
twice the minimum. Indeed assign each turn at a vertex the weight
$$
                         D_{pq}+1-2(d_{pq}+1)
$$
for the two corresponding ports. Sample a uniformly random even
edge set from the binary cycle space of $Q$. At each vertex its
restriction is uniform on the four even incident subsets. The
restriction map is linear, and every pair occurs. In fact deleting
the vertex leaves its original component connected, since each
resulting component would need at least two edges to it by absence
of bridges. Join the other ends of the two edges by a simple path
there, taking a trivial path for parallel edges. This realizes the
pair on a circuit. The empty restriction also occurs, so all four
fibres have equal size.

An even edge set is a disjoint union of circuits by cubicity.
Its expected sum of turn weights is nonnegative by the theorem
applied at each vertex. Since a nonempty even set has positive
probability, some nonempty set has nonnegative weight, hence one
of its circuits does too. In the lifted graph each visited copy
supplies a single simple path between prescribed ports independently
of every other visited copy. Each circuit edge adds one to the
length, so the extremal lift lengths are precisely the sums of
$d_{pq}+1$ and $D_{pq}+1$ over its turns. This proves the claim.
It gives no general bound on gaps between attainable lengths.
