# Long power paths in the irregular minimum

Use the [one-exception minimum](../../../docs/TERMINAL_SELECTION.md) $B$
of girth $g$. Write $q$ for the largest power of two strictly below $g$,
allowing $q=2$. A dyadic path has length $2^k$ with $k\ge2$. We count
vertices reached by **simple** dyadic paths longer than $g$ from the same
root. The exponent and the path can vary with the target. These are
written proofs.

**Theorem.** In R let $r$ be the degree-two vertex and let $V_*$
consist of the vertices at distance at least two from $r$. There is no
upper bound on other degrees. The set $L\subseteq V_*$ of vertices reached
as above satisfies all the applicable bounds in the table.

| Condition | Lower bound for $\lvert L\rvert/\lvert V_*\rvert$ |
|---|---:|
| All R | $17/33$ |
| $g\ne9$ | $7/13$ |
| $g\ge q+3$ | $2/3$ |
| $g>3q/2$ | $1$ |

In C take **any** $r$ and use distance at least three instead. Then
the fraction is at least $4/5$. In fact the possible exceptional
fraction is $O(2^{-q/2})$ as $q$ grows. This conclusion and the
$g=9$ case in R use the existing spectral bound. The other R
bounds require no spectral estimate.

Neither statement presumes that the cubic case is sufficient or
that two paths can be concatenated without overlaps.

## Restricting a shortest path by two simultaneous deletions

Write $A=V_*\setminus L$. By the
[turn and distance theorem](../../boundary009/blocks/README.md),
each $z\in A$ has a unique shortest path, of power length $p$ with
$$
 g-q\le p\le q/2.
$$
Every other power path from $r$ to $z$ has length $q$, and all such
paths have a common first edge or a common last edge. At least one
such path differs from the shortest path at **both** ends. These facts
give the last row of the table and dispose of $q=2$.

**Predecessor lemma.** In R if $z\in A$ and $p\ge4$, the predecessor
of $z$ on its shortest path is cubic. Also any common first or last
edge of the length-$q$ paths has a cubic endpoint away from $r,z$.

Indeed identify $r,z$ to a single vertex $h$. There is no loop or
repeated edge, since the distance is at least four. The degree at $h$
is at least five. Delete **both** the image of the last edge of the
shortest path and the image of one common first or last edge of the
length-$q$ paths. They are distinct, with different endpoints away
from $h$. Those endpoints have degree at least three before deletion.
If either had degree above three, total deficit after deletion would
be at most one. By minimality there would be a dyadic cycle in the
result. It must visit $h$ and use edges from different preimages, or
it would already occur in $B$. Opening it gives a dyadic $r,z$ path
avoiding both deletions. This is impossible since the two edges hit
the entire family of possible paths.

In particular each predecessor at distance $p-1$ accounts for at
most two such $z$, since it uses one incidence toward $r$. The
predecessors belong to $L$, as $p-1$ is odd and at least three.

## The last two levels in R

Let $d=q/2\ge2$ and write $S_j$ for vertices at distance $j$ from $r$.
Every vertex up to level $d$ has a unique shortest path, since two
different ones would give a cycle of length at most $2d<g$. These
paths form a rooted tree with at least two children at each nonfinal
vertex. Indeed a non-root vertex has degree at least three and
an edge on one level below $d$ would give a cycle of length at most
$2d-1$. Call the classes by first step **arms**, and their subclasses
by second step **halves**. There are exactly two arms and four halves
because the neighbors of $r$ are cubic. Every half has at least
$2^{d-2}$ vertices in $S_d$.

Put $N=|S_d|$, let $M$ be the larger arm size on $S_d$ and $H$ the
largest half size there. Let $I$ be the number of edges between $S_d$
and $S_{d+1}$ and put $c=|S_{d+1}|+|S_{d+2}|$. Those last two
levels are contained in $L$.

Edges within $S_d$ form a matching across the arms. Edges in one
arm would close a cycle of length at most $2d-1$ in the tree, and
two edges at one vertex give a two-step path between vertices of
the other arm, closing a cycle of length at most $2d$. Thus each
vertex in $S_d$ has at least one child, and
$$
 I\ge2N-2(N-M)=2M\ge N.
$$
If $g\ge q+2$ there are no edges within the level and $I\ge2N$.
No child can have two predecessors in the same arm, again by the
$2d$ bound. We claim that
$$
 c\ge\max\{\lceil 2I/3\rceil, N-H\}.                       \tag{1}
$$

For a child with two predecessors record the two halves of those
predecessors, one in each arm. No two such records can differ in
both positions. Otherwise the two tree paths within the arms each
have length $2d-2$, use disjoint vertices, and join the corresponding
predecessors of the two children. The two length-two routes through
the children close a simple cycle of length $4d$, a power of two.
Thus the records all agree on a fixed half in one arm. Indeed if
two first coordinates differ, their second coordinates agree and
every other record must have that same second coordinate. If there
are no records one may choose any half. All vertices outside that
half in $S_d$ therefore have mutually distinct children, giving
$c\ge N-H$.

Now two children with two predecessors each are neither adjacent
nor joined by a two-edge path **outside** $S_d$ with middle vertex
on level $d+1$ or $d+2$. Their predecessors in the fixed half are
at tree distance at most $2d-4$. Together with the two incidences
to the children, the proposed connection would close a simple
cycle of length at most $2d<g$. This includes the case when the
two predecessors coincide, using the zero-length tree path.
Every such child has at least one further neighbor on level $d+1$
or $d+2$. The further neighbors chosen for different children are
therefore distinct and none is itself a child with two predecessors.

If $j$ children have one predecessor and $k$ have two then
$I=j+2k$ and $c\ge k+\max(j,k)\ge 2I/3$. This proves (1).

## Counting the exceptional vertices in R

For any possible distance $p<d$ of members of $A$, these members
have at least two children each, all distinct and lying in $L$ on
the odd level $p+1$. Every power $p$ here is at least two.

If $g\ge q+3$, this applies also to $p=d$, since even two different
shortest paths of length $d+1$ would give a cycle of length at most
$q+2$. Distinct distances $p$ contribute children on distinct levels,
so $|L|\ge 2|A|$.

For $g\in\{q+1,q+2\}$ and $d\ge8$, write $a=|A\cap S_d|$. The
predecessor lemma and (1) give at least
$$
 a/2+2N/3\ge7a/6
$$
members of $L$ on levels $d-1,d+1,d+2$. The earlier exceptional
levels have $p\le d/2$, hence $p+1<d-1$. Counting their children
separately gives $|L|\ge7|A|/6$.

### The overlap at $d=4$

Levels two and four can now both use level three. Put
$a=|A\cap S_4|$ and note $|A|\le a+4$, since $|S_2|=4$. Without
counting any vertex twice we have
$$
 |L|\ge \lceil a/2\rceil + (N-a) + c, \qquad N\ge16.
$$
For $g=10$ we have $c\ge4N/3$, which gives $|L|\ge7|A|/6$
already at the worst choice $a=N$.

For $g=9$ we strengthen (1) using the positions of matched
siblings. Let $h$ count edges inside $S_4$. Use the fixed half in
the proof of (1), write $Y$ for the size of the other half of
its arm and $X$ for the size of the entire opposite arm, always
on $S_4$. Thus $X\ge h$. At most $X/2$ matching edges end in the
fixed half. Indeed two siblings from the opposite arm cannot be
matched into that half, since the tree distances two and at most
four together with the two edges would give a cycle of length at
most eight. There are at most $X/2$ parents of these siblings by
the minimum branching. Thus $Y\ge h-X/2$. There are at least
$2X-h$ incidences to children from the opposite arm and at least
$Y$ from the other half of the first arm. All these children are
distinct by the fixed-half property. Consequently
$$
 c\ge 2X-h+Y\ge 3X/2\ge3h/2,\qquad
 c\ge2I/3\ge4(N-h)/3,
$$
which gives $c\ge12N/17$ by eliminating $h$.

Now identify the two copies of $r$ in two disjoint copies of $B$.
The resulting graph of order $2|V(B)|-1$ has minimum degree at
least three and all its cycles are in single copies. It has girth
nine and no 16-cycle. The [normalized trace bound](../../boundary005/bipartite/SPECTRUM.md)
at $k=8$ implies $2|V(B)|-1>129$, so $|V_*|\ge63$.

We claim $|L|\ge17|A|/16$. For $N\le26$ use $|A|\le30$ and
$|L|\ge33$. For $N\ge30$ use
$$
 |L|\ge(1/2+12/17)N\ge 17(N+4)/16.
$$
For $N=27,28,29$ the integer bound
$\lceil N/2\rceil+\lceil12N/17\rceil$ is respectively $34,34,36$,
sufficient in each case.

### Small girth at $d=2$

All exceptional vertices are on level two, so $|A|\le4$.
For $g=6$ we have $c\ge4N/3$ with $N=4$. For $g=5$ we prove
$|V(B)|\ge12$ directly, giving $|L|\ge12-3-4=5$ as required.

On a pentagon choose one external port at every vertex other than
the possible degree-two vertex $r$. The ports are distinct, each
adjacent to exactly one pentagon vertex, by girth five. Two ports
at consecutive positions can neither be adjacent (a square) nor
share an exterior neighbor (an eight-cycle using the four-edge
pentagon arc). Hence the edges among the ports form a matching.
Indeed two neighbors of one port would occupy consecutive positions
since both are nonconsecutive to it. Every other exterior vertex
sees at most two ports.

If there are five ports they need at least nine incidences outside
the pentagon. At order at most eleven, at most four are supplied
by the matching and at most two by the one remaining vertex.
If there are four ports they need at least eight, requiring equality
with two matching edges and two remaining vertices adjacent to
two ports each. On the four occupied positions only three unordered
pairs are nonconsecutive. Two are used by matching edges and cannot
have a common neighbor without a triangle. The remaining pair
cannot have two common neighbors without a square. This contradiction
proves the bound and completes the R analysis.

## The cubic count

Here $V_*$ means distance at least three in C, as in the
[previous half bound](../../boundary009/blocks/HALF.md). If $q<8$
there is no exceptional distance at least three. Otherwise $g\ge9$,
so $|V_*|=|V(B)|-10$. The [normalized trace bound](../../boundary005/bipartite/SPECTRUM.md)
at $k=q$ gives $|V(B)|>1+2^{q-1}$, since the girth exceeds $q$ and
there is no cycle of length $2q$. Meanwhile
$$
 |A|\le \sum_{4\le j\le q/2} 3\cdot 2^{j-1}=3(2^{q/2}-8).
$$
This overcounts even by allowing all distances instead of just powers.
Thus
$$
 \frac{|A|}{|V_*|}\le\frac{3(2^{q/2}-8)}{2^{q-1}-8}\le\frac15.
$$
The last inequality is equality as an arithmetic bound at $q=8$,
and holds thereafter by factoring
$(2^{q/2}-16)(2^{q/2}-14)\ge0$. This proves the C conclusion.

All bounds concern possible minima. Having many long power paths
does not guarantee that two of equal length between the same endpoints
have disjoint interiors. The argument leaves that obstruction open.
