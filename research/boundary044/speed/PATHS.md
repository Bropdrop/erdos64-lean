# A linear number of vertices on long paths forces a power

Fix $\Delta<\infty$ and $\epsilon>0$. There are finite
integers $L,N$ and a $\delta>0$ with the following property.
Let $G$ be a finite simple 2-connected graph of order
$n\ge N$ with degrees between three and $\Delta$. Suppose
it can be made 3-connected by adding at most $\delta n$
edges. If a collection of vertex-disjoint simple paths
of at least $L$ edges each covers at least $\epsilon n$
vertices, $G$ contains a simple cycle of length $2^j$
for some $j\ge2$.

In particular the longest simple path in dyadic-free
3-connected graphs of bounded degree has length $o(n)$.
So does the maximum order covered by any $o(n)$ disjoint
paths. Indeed from $p=o(n)$ paths with $p>0$, discard
those of order less than $\sqrt{n/p}$. The loss is at
most $\sqrt{np}=o(n)$ vertices. Taking a single spanning
path, the theorem covers all sufficiently large Hamiltonian
3-connected graphs at bounded degree.

There is a more general sequential version. Take **any**
uniformly hyperfinite sequence of simple finite dyadic-free
graphs with uniformly integrable degrees becoming 3-connected
upon adding $o(n)$ edges, as in
[packet 043](../../boundary043/README.md#allowing-some-unbounded-degrees).
Then every packing by disjoint paths of growing minimum
length covers $o(n)$ vertices. This version includes
the selected graphs $K$ when their degrees are uniformly
integrable. Uniform hyperfiniteness here means that an
arbitrarily small fraction of vertices can be deleted to
leave components of bounded order. Uniform integrability
bounds the normalized sum of degrees above $D$ by a
function tending to zero with $D$.

## The limiting path system

Otherwise take a sequence with $n\to\infty$, a packing
covering at least $\epsilon n$ vertices, path lengths
tending uniformly to infinity and $o(n)$ edges needed
for 3-connectivity. In the bounded-degree setting this
sequence is uniformly hyperfinite by the
[splitting theorem](../../boundary041/recursive/README.md).
In both settings apply the [local limit and one-end
argument](../../boundary043/README.md#transfer-from-a-typical-vertex),
including its uniformly integrable version. Use a uniform
vertex as root, retaining the paths as marked oriented
edges, oriented arbitrarily in the finite graphs. These
are finite labels and the arguments are unaffected.
No deletions are needed in the limit argument here.
Almost surely the limit $H$ is locally finite, infinite,
one-ended, 3-connected and dyadic-free. The limit with
marks satisfies the mass transport identity
$$
                 \mathbb E\sum_y f(H,o,y)
                      =\mathbb E\sum_x f(H,x,o)
$$
for nonnegative invariant transports. Fixed-radius balls
have tight orders. In particular any property true almost
surely at the root holds almost surely at every vertex,
by sending from a bounded distance to violations and
taking all radii.

No marked endpoint occurs in $H$. Their number in the
finite graph is $o(n)$ and each fixed-radius neighborhood
of them has order $o(n)$ by uniform integrability. There
are no finite marked cycles by local convergence. Thus
the marked components with edges are disjoint oriented
double rays. The probability the root lies on one is at
least $\epsilon$. Conditional on this event, call that
ray $X$ and write $x_0=o$. The law is stationary along
$X$. Send the value of a nonnegative test at the successor
from each marked vertex to that successor. It receives
exactly its own test value and we can divide by the root
mark probability. The same proof applies with any further
finite edge or path decorations with consistent limits.

By the [speed theorem](README.md), almost surely on each
marked ray distances between positions in a window of
radius $n$ are at least a positive constant times their
index separation whenever that separation is a fixed
positive fraction of $n$, for large $n$. The speed
at either end exists and is the same positive number
on a given ray. The assertions hold simultaneously by
the mass transport observation.

## A single marked ray is impossible

If there is positive probability of exactly one marked ray,
condition first on that invariant event in the uniform-root
limit. Assign every vertex to a nearest vertex of the ray,
breaking ties by the first in its orientation. Every vertex
sends one unit. Thus conditional on the root being on the
ray its assigned set has finite expected size, the reciprocal
of the marked-root probability. That probability is positive
by the mass transport identity. The assignment cells are
connected. Along a shortest path to the assigned vertex
any closer choice or earlier tie would already improve
the original assignment.

In the stationary ray law let $a_i$ count the vertices
assigned to $x_i$. Finite expectation gives
$a_i=o(|i|)$ almost surely in both directions. For every
rational $\eta>0$ the sum of the probabilities
$\Pr(a_i\ge\eta |i|)$ over $i\ne0$ is finite by stationarity
and the tail sum bound. All cells are finite, and each has
radius at most $a_i$ about its designated vertex.

If an edge joins cells $i\le0<j$, then
$d(x_i,x_j)\le a_i+a_j+1$. For $j-i$ tending to infinity
this is $o(j-i)$, impossible by the speed theorem. Thus
only bounded indices participate in such edges. Removing
the corresponding finite set of cells separates the two
tails of the ray, contradicting the one end.

## Contacts between two different rays

With positive probability there are at least two marked
rays. A finite path between them, split at successive
marked vertices, gives a path between different marked rays
whose interior is unmarked. By countability and mass
transport there is a fixed $r$ for which with positive
probability the root is the end of such a path of length
at most $r$.

We may retain a collection of disjoint contacts with this
same positive probability assertion, using the same local
rule on the finite graphs. A candidate is any unoriented
simple path of length one through $r$ between two distinct
marked vertices with interior unmarked, allowing ends on
the same ray. Give candidates independent continuous
priorities and keep a candidate precisely when it has
least priority among all candidates meeting it, counting
itself. This defines vertex-disjoint paths. The rule for
each local event uses only bounded-radius neighborhoods
and finitely many random variables on each such neighborhood.
Its local distributions converge, by tightness of ball
sizes. Every candidate has positive conditional probability
of retention. In the limit call a retained contact
**external** at either end when the ends are on different
marked rays. This last distinction is used in the limit,
not as a required finite-graph test.

There are two alternatives.

* If on some marked ray a positive upper density of positions
  in the forward direction have retained contacts to one
  other fixed ray, the [repeated-contact argument](PAIR.md)
  forces simultaneous short closings and cheap travel on
  arbitrarily long runs, a contradiction.
* Otherwise, a positive frequency of external contacts on
  a typical marked ray must spread over many other rays.
  [Grouping contacts](BLOCKS.md) constructs in the finite
  graphs a graph of arbitrarily large average degree.
  Each of its simple cycles of dyadic length lifts to an
  actual simple cycle of dyadic length in the original graph.
  The high average degree theorem of Liu and Montgomery
  gives the final contradiction. This step does not assume
  that the contracted graph itself satisfies any planarity
  or other minor restriction.

This proves the sequential assertion, and the first
statement follows by taking counterexamples with
$L,N\to\infty$ and $\delta\to0$ if no such constants exist.
The proof uses classical probability and the cited external
graph theorem. It is a written proof, without a practical
value for the threshold.
