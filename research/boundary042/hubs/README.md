# Many neighbors of a small set force disjoint cycles near those neighbors

Use the [selected graph](../../boundary041/powers/SELECTION.md)
$K$ in the one-deficit reduction, of order $n$. The argument
also works for any finite simple dyadic-free graph $K$ of minimum
degree at least three. A dyadic cycle has length $2^j$, $j\ge2$.
No degree ceiling is imposed.

Take **any** set $X$ of vertices and let $T=N_K(X)\setminus X$
be its external neighborhood. For every fixed $\epsilon>0$,
if $|T|\ge\epsilon n$ and $|X|=o(n)$, then in $K-X$ there
are $\Omega_\epsilon(n)$ vertex-disjoint subgraphs each
consisting of

* a simple cycle of bounded length, and
* a simple path from a vertex of $T$ to the cycle, meeting
  it just at the last vertex, of bounded length possibly zero.

The length bounds depend only on $\epsilon$. In particular
the paths start at **different original neighbors** of $X$.
After appending one edge to $X$ at each start they are still
disjoint outside $X$. The theorem does not require that the
ends in $X$ be distinct.

For the arbitrary-graph version the constants may also use
the [known absolute average-degree bound](#the-inputs).
In particular, if deleting $o(n)$ vertices leaves girth
tending to infinity, every set of $o(n)$ vertices has
$o(n)$ neighbors in these settings.

The [even-cycle version](EVEN.md) gives an absolute cycle
length bound and works for any target set. The argument
here uses only the edge and path counts below, independently
of the earlier even-cycle packing theorem.

For stronger conclusions see [two arms](TWO.md), the
[three-arm alternative](THREE.md), [subdivisions of
$K_4$](SUBDIVISIONS.md), and [retaining two prescribed
targets among three starts](MIXED.md). These additional
results use the hypotheses and external inputs stated
in those files.

## The inputs

We use a constant $c\ge2$ with the following properties.

1. The graph has at most $cn$ edges, and outside a set
   $S$ of at most two vertices the minimum degree is three.
2. For any $Y\subseteq V(K)$ and any single power $P\ge2$,
   at most $c|Y|$ paths can be chosen between distinct
   vertices of $Y$, of length $P$, with disjoint interiors
   avoiding $Y$.

For the selected graph one can take $c=2$ and $S$ the two
terminals. Every vertex-proper subgraph is 2-degenerate by
the one-deficit minimum, and deleting one terminal leaves
such a subgraph. For the second input use the
[equal-power argument](../../boundary039/pairs/PACKING.md#counting-private-positions).
Parallel paths would form a dyadic cycle and a cycle on the
end pairs lifts to a simple cycle of $P$ times its length.
The graph on end pairs is 2-degenerate by the same smaller-order
implication, since for a nonempty family an interior vertex
was omitted.

For the arbitrary-graph version take $S=\varnothing$ and
use [Liu and Montgomery’s degree bound](../../boundary041/recursive/UNIVERSAL.md#relation-to-earlier-results) for graphs without
dyadic cycles, both in $K$ and on the end pairs. The lift
just given proves that the latter graph is simple and has
no dyadic cycle either. This is the only external density
input for that extension.

## An explicit inequality

Fix integers $m,h\ge1$ and put
$$
 r_j=2^j-1\quad(2\le j\le m+1),\qquad R=r_{m+1},\quad
 L=R+2,\quad C=1+c\left(4+\sum_{j=2}^{m+1}(2r_j+1)\right).
$$
Suppose $Z$ hits every object above with cycle length at most
$2R$ and path length at most $R$ in $K-X$. We claim
$$
 |T|\ \le\ C^h(|X|+|S|+|Z|)
            + cn\left((7/8)^m+\frac{L+1}{h}\right).          \tag{1}
$$
For the stated result choose $m$ and then $h$ so the last
term is at most $\epsilon n/2$. The union of the vertices of
any maximal disjoint family is an eligible $Z$. Each object
uses at most $3R$ vertices. Thus at least
$\epsilon n/(12RC^h)$ disjoint objects are required for
large $n$ if $|X|=o(n)$. If there is a deletion set of
size $o(n)$ leaving girth tending to infinity, that set
itself is an eligible $Z$ for every fixed $m$ and large $n$.

## Growing the deleted set while controlling degree sum

Begin with $Y_0=X\cup S\cup Z$. In $G_i=K-Y_i$ mark the
vertices adjacent in $K$ to $Y_i$. The marks include all
surviving members of $T$. Make an exceptional set $W_i$
as follows.

* Include every vertex having at least two neighbors in
  $Y_i$. Each gives a length-two path, so there are at
  most $c|Y_i|$ such vertices.
* For each $j=2,\ldots,m+1$ separately take a maximal
  vertex-disjoint collection of simple paths in $G_i$ of
  length $2r_j$ between marks. Include all their vertices.
  Indeed extending any such path at both ends by one edge
  into $Y_i$ gives length $2^{j+1}$. The new ends must
  differ, or we have a dyadic cycle already. The paths at
  this one length therefore number at most $c|Y_i|$.
* Also take and include a maximal disjoint collection of
  length-two paths between marks in $G_i$. These extend
  to length four by the same argument.

Set $Y_{i+1}=Y_i\cup W_i$, for $i=0,\ldots,h-1$. The
last collection above uses at most $3c|Y_i|$ additional
vertices. This is included in $C$. Then $|Y_h|\le C^h|Y_0|$. The $W_i$
are pairwise disjoint. At some index $i$ the sum of degrees
in $K$ over $W_i$ is at most $2cn/h$. Freeze that index and
write $G=G_i$, $W=W_i$. Outside $W$ in $G$ all vertices have
degree at least two in $G$, and unmarked ones at least three.
In $G-W$ no two marks have a common neighbor, and no simple
path of any length $2r_j$ joins two marks.

## Guessing a direction at each scale

Start with a uniform directed edge $(v_{-1},v_0)$ of $G$.
At each vertex of degree at least two choose the next edge
uniformly among those not reversing the preceding one. At a
leaf reverse the edge. The directed edge stays uniform at
each time: the degrees into and out of each transition
block agree and the transition matrix is doubly stochastic.
If $G$ has no edge, every vertex of $G$ is in $W$, and (1)
already follows.

Consider success, defined as avoiding $W$ at all times
$0,\ldots,L$ and ending at a vertex of $T$. For each
$r=r_j$, at time $s=L-r$ there is at most **one** next
neighbor from which a successful continuation is possible.
Indeed the entire remaining $r$-edge route avoids $W$ and
does not backtrack. A repetition would contain a simple
cycle of length at most $r$ and a path from the final
vertex of $T$ to it of length at most $r$, contradicting
the deletion of $Z$. To see this, take a shortest closed
subwalk between repeated occurrences and trim the reversed
terminal portion at its first contact with that cycle.
A nonbacktracking walk in a simple graph cannot give a
closed subwalk of length one or two.

If two possible routes start with different neighbors
and meet again, they give a simple cycle of length at most
$2r$ in their union, with a path of length at most $r$ from
a terminal in $T$ to the cycle. This is excluded in exactly
the same way. Otherwise their union is a simple path of
length $2r$ between distinct marks avoiding $W$, also
impossible.

To handle degree-two vertices use the two steps just before
each guessing time $s$. Given any surviving history through
time $s-2$, the probability of either hitting $W$ by $s$
or being at an unmarked vertex at $s$ is at least $1/4$.
Starting unmarked, at each of the two steps the chance
of moving to $W$ or remaining unmarked is at least $1/2$,
since there is at most one available marked neighbor outside
$W$ and at least two forward choices. Starting marked, if
the next vertex is marked outside $W$ then every forward
choice from it is unmarked or in $W$, by the common-neighbor
exclusion and nonbacktracking. If the next vertex is
unmarked the one-step estimate applies instead.

At an unmarked vertex at $s$ there are at least two forward
choices and at most one of them is eligible for success.
Thus in these three transitions at least $1/8$ probability
is lost, even conditioned on earlier history. Formally keep
only prefixes which have avoided $W$ and have taken an
eligible direction at every guessing time so far. Success
requires all these tests. The blocks of three transitions
are disjoint since the $r_j$ differ by at least four, and
the first starts at time zero. Multiplying gives success
probability at most $(7/8)^m$.

## Returning to the original neighbors

By stationarity the probability of being in $W$ at any
one prescribed time is at most $(2cn/h)/(2|E(G)|)$.
Every vertex of $T-Y_{i+1}$ has degree at least two in
$G$. Hence
$$
  2|T-Y_{i+1}|
    \le 2|E(G)|(7/8)^m + (L+1)2cn/h .
$$
Using $|E(G)|\le cn$ and $|Y_{i+1}|\le C^h|Y_0|$ gives
(1). The averaging over successive disjoint exceptions is
what allows a few vertices of unbounded degree without a
large uncontrolled error from visits to them.
