# A varying modulus and the density needed to defeat it

These written arguments test the arithmetic of the
[compatible intervals](../../boundary014/WINDOWS.md) and
[theta identity](../../boundary014/THETA.md). They distinguish
the number of direct links per block from their number per
vertex of the original graph.

## Counterexample to exact length from the projection data alone

Fix integers $R\ge2$, $q\ge1$, $d\ge3$ and
$g\ge 2(R+1)d$. There is a finite simple graph with all of the
following properties.

* It has a **unique** maximum collection of vertex-disjoint simple
  cycles, consisting of $k$ blocks for a power of two $k$.
* There are $kd/2$ vertex-disjoint links of length one between
  blocks. Their simple projection $Q$ is $d$-regular, has girth
  at least $g$ and has a Hamilton cycle.
* On each block all link contacts lie in one interval of length
  at most $1/(2R+2)$ of the circumference. All distances there
  are multiples of $q$. Every simple cycle of $Q$ lifts with
  independent arc choices and the maximum lift length exceeds
  $R$ times the minimum lift length. The gcd of **all** lifted
  cycle lengths divides two.
* The entire graph contains **no** simple dyadic cycle.

Here $d$ is unbounded. In particular the ratio of links to
blocks can exceed any prescribed threshold in the interval
theorem with $R,q$ fixed. The examples contain many vertices of
degree two. The ratio of links to vertices in the graph is
small and tends to zero as the construction is scaled. They
are not counterexamples to Erdős 64 or to the degree and
minimality hypotheses.

### Building the regular projection

Take a power of two
$$
                 k>2\left(1+d\sum_{j=0}^{g-2}(d-1)^j\right)
$$
and start with a $k$-cycle. Preserve this designated cycle, maximum
degree at most $d$ and girth at least $g$. Call a vertex deficient
when its degree is less than $d$. Join any two distinct deficient
vertices at distance at least $g-1$ whenever possible.

If this is impossible and the sum of deficiencies is positive,
it is even since $k$ is even. Choose two deficient incidences at
vertices $u,v$, allowing $u=v$ only at deficiency at least two.
There is a vertex $x$ at distance at least $g$ from both, by the
ball bound in the display. It is saturated, since otherwise one
of the previous additions is possible. Choose an edge $xy$ off
the designated cycle. Now $y$ is at distance at least $g-1$
from both $u$ and $v$. Remove $xy$ and add $ux,vy$. These are
distinct new edges even when $u=v$.

A cycle using just one new edge has length at least $g$ by the
distance bounds. If both are used and $u\ne v$, removing them
leaves a pair of paths either joining $x$ to $v$ and $y$ to
$u$, or joining $x$ to $y$ and $u$ to $v$. In the former case
the old distances suffice. In the latter the $x$ to $y$ path
avoids $xy$ and hence has length at least $g-1$ by the old
girth. The same last argument works for $u=v$. Degrees at $x,y$
are unchanged. Each operation decreases total deficiency by two,
so eventually the desired $Q$ is obtained. The construction
also permits any sufficiently large choice of $k$ among powers
of two.

### Blocks, contacts and optimality

Write $e=kd/2$. Choose an integer $s\ge1$ so large that
$$
                        p=2^s+1>2kgq+e .
$$
No primality assumption on $p$ is needed. Replace every vertex
of $Q$ by a simple cycle of length $M=gqp$ with $g$ marked
positions called slots, equally spaced at distance $qp$.
Use $d$ successive slots as the contacts for the $d$ incidences,
one contact per incidence. Join corresponding contacts by a
single edge for each edge of $Q$. The resulting order is
$n=kM$. The number of links per vertex is $d/(2gqp)$.

A base block uses $g$ slots. Every simple cycle using a link
projects to a nonempty closed trail in $Q$, because it cannot
repeat a link. The trail contains a simple cycle and therefore
has at least $g$ edges. The link ends alone occupy at least
$2g$ distinct slots. The only cycles avoiding all links are the
base blocks. Since there are $kg$ slots total, no collection
of $k$ disjoint cycles can contain a link, and more than $k$
cycles are impossible. Thus the blocks are the unique maximum
collection, independently of the tie-breaking criterion.

All contacts on a block are in a segment of length
$(d-1)qp<M/(2R+2)$. Each turn of a simple projected cycle
has shorter distance $a$ between $qp$ and $(d-1)qp$.
The two paths through that block give lengths $1+a$ and
$1+M-a$ when charged with one link. Their difference after
multiplying the shorter by $R$ is
$$
        M-(R+1)a-(R-1)>M/2-(R-1)>0 .
$$
Arbitrary choices are compatible since the blocks visited are
distinct and the links are disjoint. The Hamilton cycle uses a
power of two many links. The [theta construction](../../boundary014/THETA.md#proof)
applies to $Q$ since its minimum degree is at least three. The
two cycles using a given central link and the third cycle omitting
it have lengths satisfying $x+y-z=2$. In particular the gcd
assertion holds. In the argument of that construction the other
two routes are on opposite sides of a middle neighbor on a
longest path, so each of the three projected cycles is simple.

### Why all powers are missed

Every simple cycle, even one revisiting projected blocks, has
length
$$
                      wp+t,\qquad w\ge1,\quad 0\le t\le e ,
$$
where $t$ counts links. Indeed each segment of a block between
contacts has length divisible by $p$, and the links alone form
a matching. Powers up to $2^s$ are too small. For any higher
power $2^{s+j}\le n$ one has
$$
           0<2^j\le kgq\,p/(p-1)\le2kgq<p-e .
$$
But $2^{s+j}\equiv-2^j\pmod p$, whose least nonnegative
representative exceeds $e$. Thus no such power can occur.
The obstruction uses a modulus growing with the projection,
even though the gcd of the lifted lengths is at most two.

## A density bound for a common modulus of the increments

Now take **any** simple projection $Q$ on at most $b$ blocks.
Suppose the contacts on each block of length $M_i$ have distinct
integer offsets in a common interval shorter than a semicircle.
For an incident pair let $a$ be the absolute difference of their
offsets, so changing that turn from the shorter arc to the longer
one adds $\Delta=M_i-2a$. Write $n$ for the number of vertices
of the host, so $\sum M_i\le n$.

**Theorem.** If a positive integer $p$ divides every increment
at every turn of every simple cycle of $Q$, then
$$
               |E(Q)|\le 2b+\frac{\gcd(2,p)}p\,n .             \tag{1}
$$
In particular, if $|E(Q)|-2b\ge\delta n$ with $\delta>0$,
then $p/\gcd(2,p)\le1/\delta$. This tests divisibility of
increments. The lift lengths themselves need not share a divisor.

For the proof first work within a single 2-connected component
in the block decomposition of $Q$. At a vertex $v$ in this
component any pair of its incident edges within the component
belongs to a common simple cycle, since their other ends can
be joined after deleting $v$. If the degree there is at least
three, order any three contacts as $x<y<z$. Then
$$
       2(y-x)\equiv2(z-y)\equiv2(z-x)\equiv M_v\pmod p .
$$
Adding the first two expressions shows $M_v\equiv0\pmod p$.
Consequently every pair of offsets at $v$ within the component
agrees modulo $p/\gcd(2,p)$. Their number is at most
$1+M_v\gcd(2,p)/p$.

For clarity one must not charge $M_v$ repeatedly at a cut vertex.
In each connected component of $Q$ root the usual incidence tree
of its vertices and its maximal 2-connected pieces, including
bridges as two-vertex pieces. This is the block-cut tree with
non-cut vertices retained as leaves. Each piece has just one
parent vertex. Charge each edge of the piece to either endpoint
other than that parent, choosing arbitrarily if both are available.
A vertex is charged in at most one piece, its parent piece.
A vertex of degree at most two in that piece receives at most
two charges, including the bridge case. Every other vertex obeys
the offset bound just proved. Summing gives (1).

The bound does not control a different modulus for every ring
or establish that subset sums fill the gap between successive
powers. The counterexample above shows why the link density
relative to the host matters, even for direct links.
