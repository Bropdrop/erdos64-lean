# A terminal gap forces a large cycle and many outside contacts

All path and cycle lengths count edges. All paths and cycles are
simple. The first result applies without minimality and allows
vertices of arbitrarily large degree.

## A gap in a terminal spectrum

Let $J$ be a finite simple graph without a four-cycle and with
distinct terminals $x,y$. Write $n=|V(J)|$, and let $\epsilon$
count vertices **other than** $x,y$ of degree below three. There
is no degree condition at the terminals. Let $s<t$ be consecutive
members of the set of lengths of $x$–$y$ paths and write $g=t-s$.

**Gap theorem.** There is a chordless cycle $C$ of length at
least $g+2$. More precisely, the two arcs of $C$ between certain
$u,v$ can be used interchangeably between two disjoint fixed
paths $x\leadsto u$ and $v\leadsto y$, called the stems.
The stems meet $C$ only at their indicated ends, and may have
length zero. On deleting the stem vertices outside $C$, the
cycle is isometric, meaning that distances between its vertices
equal their distances measured along the shorter arc of $C$.
Moreover
$$
                      2n\ \ge\ 3g+s+3-\epsilon.              \tag{1}
$$
If $\nu$ is the maximum number of vertex-disjoint triangles in
$J$, then also
$$
                       n\ \ge\ 2g+2-\epsilon-\nu.             \tag{2}
$$
In particular, a triangle-free shore cannot skip a length interval
of width comparable to its own order. The proof gives a terminal
path interpretation of the triangles charged in (2).

### An exchange of minimum circumference

Call an $x$–$y$ path low if its length is at most $s$, and high
if its length is at least $t$. These are the only possibilities.
Between any two terminal paths one can pass by exchanges, each
replacing a single segment by an internally disjoint route and
leaving a simple path. To do this, keep the longest initial
subpath agreeing with the destination path. Follow the latter
from the end of this prefix to the next vertex of the current
path, which exists since $y$ is common. This vertex must be
after the prefix. Replace the intervening segment and repeat.
The common prefix increases strictly.

Thus some exchange goes from low to high. Choose one minimizing
the length of the cycle formed by the two exchanged segments.
Denote this cycle by $C$, the two segments by $A,B$, their
lengths by $a,b$, and the two common stem lengths by $h_1,h_2$.
Then
$$
 p=h_1+a+h_2\le s<t\le h_1+b+h_2=q.
$$
In particular $b-a\ge g$ and $a+b\ge g+2$.

Suppose a path off the stems joins two cycle vertices and has
interior disjoint from $C$, with length less than **both**
arcs between its ends. If both ends lie on the same segment,
substitute this path for the intervening part of that segment.
The new terminal path is simple. Relative to either original
path the exchange cycle is now shorter than $C$, since one of
the two arcs between the ends has been replaced by the shorter
path. If instead the ends are internal to different segments,
take the first segment up to its end of the shortcut, traverse
the shortcut, and finish along the other segment. Again each
comparison uses just one shorter exchange cycle. One comparison
must cross from low to high, a contradiction. This proves the
isometry assertion since any shorter route could be split into
excursions between successive visits to $C$, one of which would
beat the cycle distance. In particular $C$ has no chord.

### Contacts with the common part of the two paths

Number the internal vertices of the long arc $B$ by
$j=1,\ldots,b-1$ from $u$ towards $v$. If position $j$ touches
a vertex on the first stem at distance $i\ge1$ along the stem
from $u$, the resulting terminal shortcut has length
$q-i-j+1$. Thus **every** contact with the first stem is
excluded at positions
$$
                    q-t+1\ \le j\ \le q-s-h_1 .
$$
Indeed for $1\le i\le h_1$ the shortcut length would be strictly
between $s$ and $t$. Both bounds lie within the arc whenever
the interval is nonempty, by $p\le s<t\le q$. There are at
least $g-h_1$ forbidden positions, also valid for $h_1=0$ since
then there is no first stem outside $C$. Likewise at least
$g-h_2$ positions forbid contacts with the second stem.
The intersection has size at least
$$
                     2g-h_1-h_2-(b-1)=2g-q+1 .
$$

Consequently at least $2g-q+1-\epsilon$ internal positions need a
neighbor outside the entire union of the two paths, using absence
of chords. Select one such neighbor per position requiring one.
It can serve at most two positions. Two positions sharing a
neighbor are at cycle distance at most two by isometry. Distance
two would give a four-cycle, so they are consecutive. Three
pairwise consecutive positions are impossible even when $C$ is
a triangle, since then $B$ has only one internal vertex.
Each shared choice therefore gives a triangle and all those
triangles are vertex-disjoint. The union already has $q+a$
vertices. Hence
$$
 n\ge q+a+\frac{2g-q+1-\epsilon}{2},\qquad
 n\ge q+a+2g-q+1-\epsilon-\nu .
$$
Using $q\ge t=s+g$ and $a\ge1$ gives (1) and (2). The
inequalities remain valid for a negative contact count.

There is an additional simultaneous constraint when $J$ has no
dyadic cycle. Let $r$ count just the shared choices in this proof
and let $D$ be the maximum terminal path length. Then
$$
 2g+2-\epsilon-n\le r\le \min\{\nu,D-q,\pi(|C|)-1-|C|\},
$$
where $\pi(k)$ denotes the least power of two **strictly**
above $k$. Indeed replace the edge between the two consecutive
positions by the other two edges of the triangle. The $r$
detours are vertex-disjoint, with their new vertices off both
stems and $C$. Thus all lengths $q$ through $q+r$ occur for
terminal paths, and all lengths $|C|$ through $|C|+r$ for cycles.
This uses actual simultaneous choices in the same graph.

### A stronger bound for an early gap at large girth

For any positive integer $k$ such that $J$ has girth greater
than $4k$, one also has
$$
       n\ \ge\ t+1+(g-s+1-\epsilon)_+(2^k-1).             \tag{3}
$$
Here $z_+=\max(z,0)$. This uses **any** terminal path of the
exact length $t$, without requiring it to be the high path of
the preceding exchange. Number this path $v_0,\ldots,v_t$.

Call $v_i$ central when $s=t-g\le i\le g$. These positions
are internal. A path of length $1\le l\le 2k$ from a central
vertex $v_i$ to another $v_j$, with interior off the terminal
path and using no edge of it, is impossible. Indeed
$|i-j|\le g$. If $|i-j|>l$ the replacement shortens the
terminal path by between one and $g-1$, landing in the gap.
Otherwise the resulting cycle has length at most $2l\le4k$.

From each central vertex of degree at least three choose one
edge off the terminal path. Extend that edge by all
nonbacktracking walks up to depth $k$ counted from its root.
There is no return to the terminal path by the preceding
argument and the girth bound. There are no repeats within a
walk or mergers after a divergence, since either would give
a cycle of length at most $2k$. Two distinct roots cannot meet,
by the same replacement argument applied to their paths to a
first meeting. Thus these trees are disjoint, even outside the
terminal path. At most $\epsilon$ roots in total have either a
missing first edge or a tree containing a deficient vertex.
Every other tree contributes at least $1+2+\cdots+2^{k-1}$
vertices outside the terminal path. This proves (3).

## Application at arbitrary separating pairs and two-edge cuts

Use the [one-deficit minimum](../../../docs/TERMINAL_SELECTION.md).
Suppose a counterexample exists and choose a nonempty graph $G$
of minimum order and then size with no dyadic cycle and
$\sum_v (3-\deg v)_+\le1$. Then $G$ is 2-connected.
We use either of the following separations.

* For a separating pair $x,y$, group the components of
  $G-\{x,y\}$ into two nonempty classes and adjoin the two
  poles to each class. Assign the edge $xy$, if present, to
  just one side. Set $c=0$.
* For a two-edge cut with both shores nonsingletons, take the
  shores with their attachment vertices as terminals. The
  attachments on either shore are distinct by 2-connectivity.
  Set $c=2$.

In either case write $S,T$ for the two simple terminal spectra.
The terminals are linked on both sides, since each component at
a separating pair sees both poles, and deleting two edges in a
bridgeless graph can produce at most two components. Every length
in $S+T+c$ occurs as a simple cycle in $G$ by disjoint interiors.
For $c=0$ the two one-edge paths cannot both be present.
Each side has at most one low-degree **interior** vertex, and
at least one side has none.

**Interval obstruction.** Suppose $[a,a+w]\cap\mathbb Z\subseteq S$,
where $w\ge0$ is an integer, and put $d=\min T$, $D=\max T$.
Suppose a power of two $P\ge4$ lies in
$$
                   [a+d+c,\ a+w+D+c].                        \tag{4}
$$
Then the $T$ side contains a cycle as in the gap theorem of
length at least $w+4$. Its order $n$, low-degree count $\epsilon$
and triangle packing number $\nu$ satisfy
$$
 \begin{aligned}
          2n &\ge P-a-c+2w+8-\epsilon,\\
          2n &\ge 3w+d+9-\epsilon,\\
           n &\ge 2w+6-\epsilon-\nu .
 \end{aligned}                                                \tag{5}
$$
In particular the separation is impossible if **any** one of
these bounds fails. One can use the largest power in (4).
Neither a full spectrum on the $T$ side nor an assumption that
the shore orders are bounded is needed.

Indeed $T$ misses every integer from $P-a-w-c$ through
$P-a-c$. By (4) this interval lies inside $[d,D]$ and can
touch neither end. Take the consecutive attainable lengths
bracketing it. Then $g\ge w+2$, $s\ge d$ and
$t\ge P-a-c+1$. Apply the gap theorem, using
$3g+s=2g+t$ for the first line.

At girth greater than $4k$ on the $T$ side, substituting
$s\le P-a-w-c-1$ in (3) gives in addition
$$
 n\ge P-a-c+2+(2w+a+c+4-P-\epsilon)_+(2^k-1).
$$
The extra term is most effective for the first power in (4).

For example, at a two-edge cut, if one shore supplies an
interval of width $w$ and (4) holds, then a triangle-free
opposite shore needs at least $2w+6$ vertices when it avoids
the degree-two exception and $2w+5$ otherwise. Even with
triangles, a smaller shore must pay for the shortfall in
vertex-disjoint triangles **along one long arc of one
exchange cycle**.

### The power in the range is itself constrained

At the two-edge cut both $S+T$ and $S+T+1$ must contain
powers of two at least four. To see this contract both cut
edges or just one. The resulting graph is smaller and still
has deficit at most one. With one contraction a merged vertex
has degree at least three, since at most one endpoint had
degree two. With two contractions there is no common neighbor
loss away from the two new vertices. Two copies of an edge
between the merged vertices would give a four-cycle in $G$,
so there is no such duplication. A forced dyadic cycle must
use both interfaces since a cycle confined to a shore would
already exist. It therefore uses a simple terminal path in
each, with the indicated number of remaining cut edges.

In particular if **no** power lies between the extreme crossing
lengths, those extremes must lie strictly between $P$ and $2P$
for a single power $P\ge4$. The minimum is exactly $P+1$ and
$P+2$ is also attained. Indeed the two contractions force
lengths $Q+1,R+2$ for powers $Q,R\ge4$. Both lie in the
same open dyadic interval, which forces $Q=R=P$.
Consequently one shore permits increasing its shortest path
length by exactly one. Moreover if the port distances are
$d_1,d_2$ and the maxima are $D_1,D_2$, then
$$
          (D_1-2d_1-1)+(D_2-2d_2-1)\le-3.
$$
This follows by substituting $d_1+d_2+2=P+1$ and
$D_1+D_2+2\le2P-1$. Thus at least one shore is below the
[repetition threshold](../../boundary008/routes/RINGS.md).
For a shore with both ports of internal degree two and all
other degrees at least three, $D_i\le2d_i$ implies
$(4d_i+2)|V_i|\ge |V(G)|$ by that argument. A shore containing
the exception need not have these degrees.

## Which matching witnesses have to stay on one side

There is a local constraint even when the crossing range contains
no power. Let $L,U$ be its extreme lengths, for either kind of
separation. For example a sufficient criterion for the range to
contain no power is that $S$ is **exactly** an integer interval
of width $w$ and one of the following holds on the $T$ side.

* It has no chordless cycle of length at least $w+4$.
* $2n<3w+d+9-\epsilon$.
* $n<2w+6-\epsilon-\nu$.

This follows immediately from (4) and (5).

**Local matching conclusion.** Suppose $[L,U]$ contains no power
of two at least four. On either chosen side take any one nonempty
matching $M$ of edges lying in no triangle of $G$. Assume
contracting these edges preserves that side's terminal distance.
Then this side contains a simple cycle of length $P+j$, for a
power $P\ge4$ and $1\le j<P$, with exactly $j$ matching edges
and no matching chord. The conclusion applies simultaneously to
the entire selection, without a restriction on the number of edges
or the degrees at the terminals.

A direct test for the distance condition is to label vertices by
integers with adjacent values differing by at most one and
terminal difference equal to the terminal distance. Choose the
matching among edges of zero difference. Indeed the labels then
descend to the quotient and give the old lower bound. Conversely
if distance is preserved one may use distances from the first
terminal in the quotient, pulled back.

To prove the conclusion contract $M$ in $G$. No pair of matched
classes can have two connecting edges, since this would give a
triangle on a selected edge or a four-cycle. No singleton loses
a neighbor by the triangle restriction. The merged degree is the
sum of the original degrees minus two, so total deficit cannot
increase. The smaller graph therefore has a simple dyadic cycle.
The chosen terminals remain distinct by the distance assumption,
so the same separation still applies. A simple terminal path
in the quotient of the chosen side lifts to one there, possibly
longer, by expanding the matched pairs internally as needed and
choosing the incident representative at either endpoint.
Consequently its maximum length cannot increase. Its minimum
length is unchanged. Thus any crossing cycle still has length in
$[L,U]$, impossible for the forced cycle. The unchanged side
has no dyadic cycle either. Lifting the cycle of length $P$ in
the contracted side now gives the asserted witness by
[simultaneous contraction](../../../docs/CONTRACTION.md).
Zero or $P$ expansions would give an original dyadic cycle.

In particular **every edge of the chosen side outside all
shortest terminal paths** lies on an odd cycle of length $P+1$
there, allowing $P=2$ for a triangle contained in that side.
For the separating-pair version exclude from this last assertion
edges on triangles that cross the separation. For a single
edge outside triangles the distance condition holds because
a shorter quotient path could only lift to an original shortest
path using that edge. At a two-edge cut no crossing triangle is
possible since both shores have distinct terminals. In that
case the resulting odd cycles cover an edge of **every** odd
cycle on the shore. Indeed edges on shortest paths always join
consecutive distance levels, which form a bipartite subgraph.

These restrictions leave the case with sufficient room for
the missing intervals and the narrow-band case with enough
internal witnesses. An arbitrary minimum need not have
a two-edge cut or a separating pair. All arguments here are
written proofs.
