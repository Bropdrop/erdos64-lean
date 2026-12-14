# Four-edge cuts give six flexible turns with positive average

A piece $F$ is a finite simple connected graph with four distinct
degree-two vertices called ports and all other vertices cubic. Assume
$$
      b(S)=3|S|-2|E(F[S])|\ge4\qquad (S\subseteq V(F),\ |S|\ge2).
$$
In particular $F$ has no triangle. It is 2-connected. Indeed a component
after deleting a cut vertex cannot be a singleton, and the sum of the
component boundaries would be at most $4+3<8$.
For the local conclusions suppose also that $F$ has no 4- or 8-cycle.

These hypotheses apply to either shore of any four-edge cut in a
simple 3-connected cubic graph whose only three-edge cuts isolate
a vertex, provided both shores have at least four vertices and the
short forbidden cycles are absent. Each shore is connected by edge
connectivity. The boundary inequality follows by applying the cut
condition in the ambient graph. No vertex can send two edges out of
the shore, since removing it would leave a nonsingleton set with
boundary at most three.

For ports $x,y$ write $d_{xy},D_{xy}$ for the minimum and maximum
edge counts of a simple $x$–$y$ path in $F$.

**Theorem.** Each of the six passage lists has gcd of differences
one or two. The sum over the six unordered pairs satisfies
$$
             \sum_{xy}\big(D_{xy}+1-2(d_{xy}+1)\big)\ge1 .
$$
No embedding, order bound or mutual separation of the four ports
is required.

We first prove the strict sum, then the gcd claim. The last section
uses both to force a dyadic simple cycle for large classes of graphs
assembled from such pieces.

## A longest path through a third port

Take any three different ports $x,y,z$, and a longest simple $x$–$y$
path $P$ through $z$. Such paths exist by the two-fan lemma.
We claim
$$
                        |E(P)|\ge d_{xz}+d_{zy}+1.                 \tag{1}
$$
We analyze also the equality case. Suppose the left side is at most
the right side. Interchange $x,y$ as needed to write the arms of $P$
as
$$
 z=X_0=Y_0,\quad X_1,\ldots,X_A=x,\quad Y_1,\ldots,Y_B=y,
 \qquad A=d_{xz},\quad B=d_{yz}+\delta,\quad \delta\in\{0,1\}.
$$
Every vertex of $P$ except $z$ has at most one unused incidence.
Each has exactly one unless it is the fourth port $w$ in the
interior of an arm. The two edges at $z$ are used.

Any simple detour with ends on one arm at indices $i<j$ and interior
off $P$, using no edge of $P$, has length between $j-i-\delta'$ and
$j-i$, where $\delta'$ is zero on $X$ and $\delta$ on $Y$. Replacing
the arm segment cannot beat the distance from $z$ or increase the
length of $P$ through $z$. Thus there is no chord on one arm, and two
contacts of a single component of $F-V(P)$ on one arm have spacing
at least three, since spacing two would give a square. For a cross
detour from $X_i$ to $Y_j$ of length $t$ we have
$$
                        i\le j+t,\qquad j\le i+t+\delta .         \tag{2}
$$

A component $C$ off $P$ has at most two contacts on either arm.
Otherwise link three contacts on that arm by a tree through $C$
with the contacts as leaves. The two consecutive tree distances
sum to at most the total index spacing. Yet their sum exceeds the
outer tree distance by at least two, whereas the latter distance
is at least the total spacing minus one. Consequently
$b(C)=\#\text{contacts}+[w\in C]\le5$, writing $b(C)$ for the
boundary of the vertex set.

### Rigidity at two contacts on a geodesic arm

If $C$ has two contacts on a geodesic arm, it is a tree.
Their neighbors $r,s$ in $C$ are distinct, since a detour of length
two cannot equal the spacing. All simple $r$–$s$ paths in $C$
have equal length.

Suppose $C$ contains a cycle. A bridge of $C$ cannot separate
two nonsingletons, since this would give $b(C)\ge4+4-2=6$.
Thus $C$ consists of a single 2-connected cyclic block $H$ and
possibly pendant leaves. Indeed distinct cyclic blocks cannot
share a vertex in a subcubic graph, and a connected bridgeless
subcubic graph with edges has no cut vertex. Removing each leaf
decreases the boundary by one, so $b(H)\le5$. Project $r,s$ to
$H$ by moving each pendant leaf to its neighbor. The projections
are distinct. Coincidence would require at least two edges in $H$
and two further edges there, counting the contacts of $r,s$ with
the arm. All paths in $H$ between the projections have equal length.

This forces $H$ bipartite and planar. For bipartiteness, link the
two projections disjointly to distinct vertices on any odd cycle,
using 2-connectivity and Menger's theorem. Stop the links on first
arrival, allowing trivial links. The two arcs give different parities.
The same linking argument excludes a subdivision of $K_4$ in $H$,
because between any two distinct points of such a subdivision
there are two simple paths of different lengths, as follows.
Name the branch vertices $a,b,c,d$ and write $ab$ also for the
positive length of the corresponding branch path.

* If the points lie on a common branch path $ab$, go out through
  opposite ends. Between $a,b$ the routes via $c,d$ separately
  have smaller combined length than the two routes using $cd$
  in opposite directions.
* If the points are on $ab,ac$ away from $a$, compare going out
  through $b,c$ directly or via $d$. Equality would give
  $bc=bd+dc$. Going out through $a,c$ via $d$ or via $d,b$
  would give $dc=db+bc$, impossible. This also covers a point
  at a branch vertex off the other point's branch path.
* For points internal to $ab,cd$, equality between all routes
  would give both $ac=ad+db+bc$ and $bd=bc+ca+ad$.

Now use Kuratowski's theorem. A subdivision of $K_5$ is impossible
by degree, and $K_{3,3}$ contains a subdivision of $K_4$ by keeping
two vertices of each part as branches. Thus $H$ is planar.
Its girth is at least six, so Euler's formula gives
$|E(H)|\le 3|V(H)|/2-3$, contradicting $b(H)\le5$.
This proves the rigidity assertion.

### Possible components away from the fourth port

Suppose $w\notin C$. A singleton must have three contacts, two
on the same arm. These two have spacing exactly three on $Y$
with $\delta=1$, and the remaining contact is on $X$.
Call this a claw. A nonsingleton has four contacts, two on each
arm. By rigidity it is a tree, hence has two vertices since a
tree has boundary its order plus two. Each vertex sees one
contact on each arm, since the $X$ neighbors are distinct.
The $X$ spacing is three and the $Y$ spacing is three or four.

### Proof of (1)

Suppose both arms are geodesic. At $X_1,Y_1$ no cross chord is
possible by (2) and girth at least five. Nor can a component
without $w$ meet either position. Indeed such a component would
have contacts $X_i,X_{i+3},Y_j,Y_{j+3}$. The pairs sharing
neighbors cannot be in reverse order, which would require
$|i-j-3|,|i+3-j|\le2$. In the same order the two cross detours of
length three give $i=j$ by (2), and $i=j=1$ gives a square via $z$.

If $w$ lies on $P$ at least one of $X_1,Y_1$ still requires an
unused incidence, a contradiction. Otherwise both must touch the
component containing $w$. If it is a singleton we have a square.
Otherwise there are at least three contacts, hence two on one
geodesic arm. Rigidity gives a tree of order two or three.

For order two take the three contacts as $X_1,X_4,Y_1$ up to
symmetry. The neighbor of $Y_1$ cannot also see $X_1$ by the
square exclusion or $X_4$ by (2). For order three there are two
contacts per arm. The two neighbors in the component for each arm
are distinct and adjacent, since distance two between them gives
a length-four detour and therefore an 8-cycle. Each pair includes
the middle vertex of the three-vertex tree, forcing degree at
least four. This contradiction proves (1).

## Why the sum is strict

By (1), for each of the twelve choices of an unordered pair $xy$
and a third port $z$,
$$
                        D_{xy}-d_{xz}-d_{yz}\ge1.
$$
Summing gives $2\sum D-4\sum d\ge12$. We exclude simultaneous
equality. Suppose all twelve inequalities are equalities.
Then opposite distances agree, by comparing
$d_{xz}+d_{yz}=d_{xw}+d_{yw}$ and
$d_{zx}+d_{wx}=d_{zy}+d_{wy}$.
Write $a\le b\le c$ for the three distances on opposite pairs.
We have $b\ge2$ since two perfect matchings of edges make a square.

Take $d_{xy}=b$ and either third port $z$. By (1) and equality
the path $P$ above has length $A+B=a+c+1=D_{xy}$, with
$\delta=1$ and $\{A,B-1\}=\{a,c\}$ as multisets. Neither endpoint
can touch a component containing $w$. Indeed extending $P$ at $x$
through such a component to $w$ gives a $w$–$y$ path of length
at least $A+B+d_{xw}=A+2B-1>D_{wy}=b+B$ since $a+c>b$.
Extending at $y$ similarly gives at least $2A+B>D_{wx}=A+b+1$.

Any simple $x$–$y$ suffix avoiding $X$ except at $x$ has length
$b$ or $b+1$, by prepending $X$ and using $D_{zy}=A+b+1$.
A $y$–$x$ suffix avoiding $Y$ except at $y$ has length exactly
$b$, using $D_{zx}=B+b$. Thus $x$ cannot touch any component
off $P$. In the two shapes above the two $Y$ contacts would give
suffixes differing by at least two, since their spacings are at
least three and the cross detours differ by at most one. Likewise
$y$ cannot touch a two-vertex component. Hence there is a chord
$xY_j$ with $1\le j<B$, since $d_{xy}\ge2$. We have
$$
                  j\ge A-1,\qquad b\le1+B-j\le b+1 .
$$

If $y$ has a chord to $X_i$, then $B-2\le i\le A-1$ and
$b=1+A-i$. Thus $A\le B\le A+1$. When $A=B$, necessarily
$j=A-1$, giving $b=2$, $i=A-1$ and a square through $x,y$.
When $B=A+1$, we get $i=A-1$, $b=2$ and $a=b=c=2$.
Now $j=A$ makes a square through $x,y$ and $j=A-1=1$ makes
a square through $z$.

The remaining possibility is a claw with contacts
$y,Y_{B-3},X_i$. Here $i<A$ since $x$ has its chord. By (2)
and the suffix through the claw,
$$
      i\ge B-3,\qquad b=2+A-i\ge3,\qquad
      b+B-A\le5,\qquad b\le B-A+2 .
$$
In particular $B\ge A+1$. If $j<B-3$ then $1+B-j\ge5$, so
$b\ge4$ and $B\ge A+3$, impossible. Equality $j=B-3$ is
excluded by degree. Thus $j>B-3$, forcing $b=3$, $j=B-2$.
Go from $z$ along $Y$ to $Y_{B-3}$, through the claw to $X_i$,
along $X$ to $x$, across the chord and then to $y$ along $Y$.
The disjoint index ranges make this path simple. Its length
$B-3+b+b$ is at most $D_{zy}=A+b+1$, giving $B\le A+1$.
Hence $B=A+1$ and $a=b=c=3$. The claw gives a two-edge path
between $X_2,Y_4$, forming an 8-cycle through $z$. This last
contradiction proves the strict sum by integrality.

## The gcd for six lists

Fix the poles $x,y$. If the remaining two ports have no common
neighbor, apply the [marked terminal lemma](../../boundary040/minimum/MARKED.md)
directly. The piece is 2-connected, so it cannot consist of a path.

Suppose instead that the other two ports share a neighbor. They
cannot be adjacent, by triangle exclusion. Suppress both, representing
their two-edge passages by two edges of weight two with a common end.
The resulting graph $S$ is simple. Indeed a parallel edge would give
a triangle or a square before suppression. All other edges have
weight one, every vertex off $x,y$ is cubic, and $S+xy$ is
2-connected by projection after deletion of each retained vertex.
There is a vertex off $x,y$, since a four-vertex piece would be a
square. Every simple $x$–$y$ path in $S$ lifts with its indicated
weight to a simple path in $F$.

If the gcd fails the claim, all terminal paths agree in length
modulo some $g$ equal to four or an odd prime. Apply the
[minimal region argument](../../boundary040/minimum/MARKED.md#a-minimal-region-with-two-boundary-vertices)
to $S$. This part uses no matching condition on the edges with
weight greater than one. It gives a nonempty interior set $D$
with two outside neighbors $p,q$, such that the induced graph on
$D\cup\{p,q\}$ with $pq$ included is simple and 3-connected.
Omitting $pq$, all $p$–$q$ paths agree in weight modulo $g$.
By the [reversible-edge argument](../../boundary034/rotations/README.md)
each interior vertex lies on a reversible edge $e$, both ends of
which are interior, with $2\ell(e)=0\pmod g$ for its weight
$\ell(e)$. Hence $g=4$ and each reversible edge has weight two.

These two available edges share an end, so $2\le|D|\le3$.
For two interior vertices the completed graph is $K_4$. Their
joining edge has weight two and at least one of $p,q$ sees both
by unit edges, giving a square upon expansion. For three interior
vertices both edges of weight two are interior. Since their
three vertices have degree three and the completed graph has
minimum degree three, the two pole degrees are three and four
by parity. The degree-four pole sees all interior vertices by
unit edges, again giving a square. This completes the gcd proof.

## A uniform application to four-edge cuts

Let $Q$ be a nonempty finite simple 4-regular graph. Replace its
vertices by disjoint pieces as above of order at most $M$, matching
the four incident edges arbitrarily to the four ports at each
vertex and joining the corresponding ports by single edges.
A piece with a 4- or 8-cycle is also allowed, settling the conclusion
immediately.

**Corollary.** Set $K=2M$, $\eta=1/6$, and choose positive integers
$F_0,L$ with
$$
     2^{-F_0}\le\eta/(16K),\qquad L\ge64K(F_0+1)/\eta .
$$
If $Q$ has girth at least
$$
                  \max\{160KL/\eta,\ 224M^2/\eta\},
$$
the resulting graph has a simple cycle of length $2^j$, $j\ge2$.
This is an $O(M^2\log M)$ sufficient girth bound with the smallest
permitted parameters.

Use the [positive average theorem](../../boundary045/average/WEIGHTED.md)
with turn weights $D_{xy}+1-2(d_{xy}+1)$ at the corresponding
ports. Their absolute values are at most $K$ and their means
at least $\eta$ by the strict sum. Color each bipartite piece
properly with bits and assign arbitrary bits to the other ports.
Give each quotient edge the bit one plus both port bits modulo
two. We obtain a balanced simple cycle of length $h$ with total
weight at least $\eta h/16\ge14M^2$. It admits a choice of
passages of even total vertex count. Indeed if all pieces on
it are bipartite this follows by the edge bits. Otherwise in
a nonbipartite piece we may choose either parity via the disjoint
links to an odd cycle used above.

Each passage contributes its vertex count to the lifted length,
accounting for the single following link. All choices yield actual
simple cycles by disjointness and simplicity of the quotient cycle.
Their lists have gcd of differences one or two and $h\ge4M^2$.
The [finite lifting lemma](../../boundary045/average/LIFT.md)
now gives the required power of two.

More generally take a loopless multigraph $Q$ of minimum degree
at least three. Use these pieces at some degree-four vertices
and leave all others unchanged, assuming a simple final graph.
For $p$ the fraction of total degree at replaced vertices, suppose
$p>6/7$. Put $\eta=7p/6-1$ and choose $K,F_0,L$ as above for
this $\eta$. Set
$$
      R=\max\{160KL/\eta,\ 224M^2/\eta,\ 64M^3/\eta\}.
$$
In a dyadic-free result, every set hitting all quotient cycles of
length below $R$, including parallel pairs, has fraction of total
degree greater than $\eta/(4K(L+1))$. Indeed the unchanged vertices
have singleton list $\{1\}$ and weight $-1$, giving overall degree
weighted mean at least $p/6-(1-p)=\eta$. Assign all incidences
at an unchanged vertex the same bit. Then the
[sparse short cycle argument](../../boundary045/average/WEIGHTED.md#removing-the-girth-assumption-when-short-cycles-are-sparse)
would otherwise give a balanced cycle of length at least $R$,
with total weight at least $\eta R/16$. At least $4M^2$ turns
have positive weight, since each contributes at most $M$.
Thus the same lifting proof works, carrying the singleton lists
as constant costs.

These statements apply in particular to partitions into disjoint
four-edge shores, with any remaining vertices kept as singletons.
They do not force such a partition or control arbitrary nested
shores of unbounded size.
