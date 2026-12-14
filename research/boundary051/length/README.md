# Five paths between different cycles

Work in the finite primitive cubic carrier $Q$ of
[packet 050](../../boundary050/README.md). Let $U$ have
$m$ sites and $b$ outgoing edges, and suppose its expansion
with any of the seven assignments has no simple dyadic cycle.
The paths and cycles used in the tests below are in the
carrier, allowed to run outside $U$.

Take **any family of pairwise disjoint simple cycles**
$C_v$ of $Q$. For each member let $B(v)$ consist of $v$
and the other members $w$ for which there are **five
vertex-disjoint paths** between $C_v$ and $C_w$, with
distinct endpoints on each. The paths may use any other
cycles. Disjointness between different tests is not required.

**Theorem.** For every $\epsilon>0$ there are constants
$K_\epsilon,A_\epsilon$ independent of the family such that
$$
 \sum_{v:\ |B(v)|>K_\epsilon}|V(C_v)\cap U|
                 \le \epsilon m+A_\epsilon(1+b).             \tag{1}
$$
In particular a spanning 2-factor in which every pair
passes this test forces $m\le C(1+b)$ for an absolute $C$.
The same local bound holds if some fixed positive fraction
of the $m$ sites lie on cycles with more than a sufficiently
large constant number of partners, with constants depending
only on that fraction. They need not all be in one group of
mutually linked cycles.

## A proof using the original paths

Suppose $m\to\infty$, $b=o(m)$ along a surviving sequence.
By the [disjoint packing theorem](../../boundary049/packing/README.md)
we can take pairwise disjoint four-edge shores inside $U$
of orders between $a_m$ and $M_m$ covering $m-o(m)$ sites,
where $a_m$ tends to infinity as slowly as needed. More
precisely, if any threshold $K_m\to\infty$ is given, we may
impose $M_m\le K_m$ as well. For each fixed $j$ first
request lower order at least $j$ and uncovered fraction
at most $1/j$. These conclusions with their fixed upper
order bound hold eventually with that bound below $K_m$.
Increase $j$ by diagonal choice.

A cycle $C_v$ wholly inside a packed shore $D$ cannot have
a partner disjoint from $D$. Each of the five disjoint
paths would have to use a different exit. Thus
$|B(v)|\le |D|\le K_m$, since all its partners meet $D$
and the cycles are disjoint.

Every other cycle meeting $D$ crosses its boundary. Taken
together their portions in $D$ form at most two disjoint
paths, counting isolated vertices. Each portion needs
two of the four exits. The number of shores is at most
$m/a_m=o(m)$, so all these portions in all shores are
covered by $o(m)$ disjoint paths. They have $o(m)$ sites
in total by the [local path bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage).
This proves the sequential version of (1). If the constants
failed, taking $K_\epsilon=A_\epsilon\to\infty$ in failing
examples would contradict it.

For a spanning 2-factor along such a sequence the sites
of $U$ on cycles leaving $U$ are covered by at most $b$
paths and so also total $o(m)$. The number of whole cycles
inside $U$ is $\Omega(m)$, by opening one edge on each and
using the path bound again. This proves the asserted absolute
bound for the all-pairs case by contradiction.

## A test using only the sparse links

For a spanning factor contract its cycles to vertices of
$H$, dropping loops and keeping all links between different
cycles. The following sufficient criterion uses the whole
quotient, with no prescribed transitions and no bound on
the number of intermediate cycles.

For vertices $v,w$, ask that **every** separation of $v,w$
by deleting vertices other than $v,w$ and deleting edges
have cost at least five. Charge two per deleted vertex
and one per deleted edge. Equivalently there are five
edge-disjoint $v$–$w$ paths with at most two passages
through any one intermediate vertex **among all five**.
Indeed use vertex splitting with capacity two and unit
capacity links in both directions. On simple flow paths,
opposite uses of the same link can occur only between
internal vertices. Cancel such uses together with equal
flow on the two associated internal arcs and remove
circulation. An arc cut of
cost below five in this network deletes vertices and links
of at most that cost in $H$, and conversely such a deletion
blocks all paths for the same capacity cost.

This test implies $w\in B(v)$. Orient the five quotient
paths toward $w$. At any twice-visited cycle the four
contacts permit two matchings of consecutive ends in cyclic
order, using disjoint arcs. At most one pairs the two inputs
together, so choose a matching from inputs to outputs.
At each singly visited cycle use either simple arc. The
links have distinct contact sites by cubicity. The directed
paths from the five initial links now end at the five final
ones, possibly permuted, since all interior sites in use
have exactly one predecessor and one successor. Discard
any separate directed cycles. This gives the five required
simple paths in $Q$. In particular no quotient distance
was substituted for the length of an actual path.

Consequently (1) also bounds the union of the sites on
vertices in **all** large mutually inseparable sets for
this cost, allowing arbitrary overlaps. One sufficient
example of such a set $W$ is the vertex set of a graph
satisfying the same cut test whose edges are represented
in $H$ by paths with mutually disjoint interiors wholly outside $W$
and distinct links. Expand the five paths in that graph
before applying the cycle argument.

## Connectivity consequences

Use a factor hitting every four-edge cut, whose existence
is [known](../../boundary050/joins/ALL.md). Then every
nontrivial edge cut of $H$ costs at least five. Therefore
the all-pairs condition holds whenever $H$ is 3-vertex-connected
and deleting any one vertex leaves a 3-edge-connected graph.
Indeed the remaining possible cheap deletions are two
vertices, or one vertex and at most two links. In particular
**4-vertex-connectivity of the quotient suffices** since
deleting a vertex then leaves a 3-vertex-connected graph.
For arbitrary factors 5-vertex-connectivity suffices by
the same argument.

A 3-vertex-connected quotient alone still allows the mixed
deletion of a vertex and two links. The [necessary structure
in that case](MIXED.md) also uses the cyclic orders.


One can also [prescribe all four exits](PRESCRIBE.md) at a
chosen cut while hitting every other four-edge cut, or at
many disjoint shores in one unrestricted factor. This gives
additional conclusions for quotients with two-vertex
separations.
