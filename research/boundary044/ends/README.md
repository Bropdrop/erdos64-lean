# Long isometric cycles and local parity tests

Fix a degree ceiling $\Delta\ge3$. All graphs are simple.
Use the binary cycle space, consisting of finite even edge
sets with addition by symmetric difference. Write $Z_{\le r}$
for the span of simple cycles of length at most $r$. A cycle
is **isometric** if the shorter distance on it between any
two of its vertices equals their distance in the whole graph.
A dyadic cycle has length $2^j$ for $j\ge2$.

**Theorem.** Fix an integer $r\ge3$. In every sufficiently
large finite 3-connected dyadic-free graph of maximum degree
at most $\Delta$, there are $\Omega_{\Delta,r}(n)$ isometric
cycles of lengths in $(r,M]$, for a constant $M=M(\Delta,r)$.
They are vertex-disjoint and linearly independent **modulo**
$Z_{\le r}$. Each has its own test consisting of a set of
edges incident with at most two specified vertices. Counting
edges of the test modulo two gives one on this cycle, zero
on all the other selected cycles and zero on *every* cycle
of length at most $r$.

The cycles can be required to be pairwise farther apart
than any fixed distance, with a change in the packing
constant. There is also a local conclusion. For any
$\epsilon>0$ a common finite radius and length bound suffice
to find such a cycle and its test near **each** of all but
$\epsilon n$ vertices. This local assertion permits the
finite sequences of [packet 043](../../boundary043/README.md),
including their allowed additions and deletions. The cycles,
distances and tests in that case concern the remaining graph.

The [finite rank argument](RANK.md) separately bounds
$\dim(Z/Z_{\le r})$ below by $n\exp(-O_\Delta(N^2))$
in terms of the detour threshold $N$ defined next. It
turns possible dependencies among tests into chains of
two-vertex boundaries.

## A bad detour yields a test

Put $R=2\Delta r+3$. Choose an integer $N\ge 2R+10$ large
enough for [the first moment theorem](../../boundary042/route/TRANSFER.md)
with cost bound $R$. In a dyadic-free graph every geodesic
of length $N$ has a failed detour of cost greater than $R$.
This holds also in an infinite graph. Indeed if all costs
were at most $R$, keep the finite path families for these
tests, one initial bypass per position and one alternative
for every internal vertex of that bypass, together with the
paths bypassing two consecutive positions. The geodesic
remains shortest and all the tests still have cost at most
$R$ in this finite subgraph.

Explicitly, there is a subpath $P$ of length two or three
and a set $S$ of one or two vertices containing the internal
vertices of $P$ and avoiding its ends, such that after deleting
$S$ no path of length at most $R$ links the ends. In the
length-two case the optional extra deleted vertex can be
dropped if at distance greater than $R$ from the first end.
Thus $S$ is within distance $R$ of the geodesic.

Suppose for now the graph is 3-connected, finite or infinite.
There is a simple path $Q$ between the ends of $P$ avoiding
$S$. Let $I$ be the set of all edges incident to vertices
of $S$, so $|I|\le2\Delta$. Project edge vectors onto these
coordinates. The projection of $P$ lies outside the span of
the projections of all cycles of length at most $r$. Indeed
otherwise a basis of that span expresses the projection
using at most $2\Delta$ such cycles. Their symmetric difference
with $P$ has no edge at $S$, has odd degree exactly at the
two ends of $P$ and has at most $2\Delta r+3$ edges.
The ends lie in the same component by the handshake lemma.
This gives a forbidden short path.

There is therefore a subset $F\subseteq I$ such that
$f(W)=|E(W)\cap F|\bmod 2$ vanishes on $Z_{\le r}$ but
$f(P)=1$. Indeed extend a basis of the projected span by
the projection of $P$, complete to a basis and use its
corresponding coordinate functional. The simple cycle
$P\cup Q$ has test value one, since $Q$ avoids $S$.

Choose a shortest simple cycle $C$ of test value one.
It has length greater than $r$ and meets $S$. It is
isometric. If a path between two cycle vertices were
shorter than both arcs, adding that path modulo two to
each arc separately would give two even edge sets, each
of size less than $|C|$, summing to $C$. One must have
test value one. Decomposing that finite even edge set into
simple cycles gives a shorter cycle of test value one.
This proof allows the shortcut to meet $C$ many times.

## Distribution along geodesics, with no limit argument

Let $U$ be the union of the vertices of the cycles of
length greater than $r$ in **any** binary cycle basis.
Each $N$-edge geodesic comes within $R$ of $U$. Indeed the
test just obtained cannot vanish on the entire basis.
The same conclusion holds taking $U$ to be the union of
all isometric cycles outside $Z_{\le r}$, by the shortest
cycle argument. These conclusions apply in any 3-connected
dyadic-free graph, including infinite ones at bounded degree.

For clarity set $b_j=1+\Delta+\cdots+\Delta^j$ and
$D=N+R$. On a geodesic of length $h$ one gets at least
$\lfloor h/(N+2R+1)\rfloor$ **distinct** vertices of $U$
within distance $R$ by using $N$-edge subpaths separated
by more than $2R$. Whenever the graph has more than $b_N$
vertices every vertex starts such a geodesic. Hence for
every vertex set $A$ one has
$$
        |U\cap A|\ \ge\
        \frac{|\{v:B(v,D)\subseteq A\}|}{b_D}
$$
when the right side is finite. Thus long basis cycles cannot
be confined near a sparse exceptional set. This estimate
uses the detour threshold $N$ and does not require an
upper bound on any of the long cycle lengths.

## Bounded witnesses at almost every vertex

Use the [local limit conclusion of packet 043](../../boundary043/README.md#transfer-from-a-typical-vertex).
Every subsequential limit in the finite settings of the
theorem is almost surely infinite, connected, locally
finite, 3-connected, of maximum degree at most $\Delta$,
and dyadic-free. At its root choose a geodesic of length
$N$. The preceding proof gives a test within radius $D+1$
and a finite isometric cycle of test value one.

For each integer $M$ consider the event that there exist
$S,F,C$ with $|S|\le2$, $S\subseteq B(o,D)$, $F$ supported
on edges incident with $S$, vanishing on every cycle of
length at most $r$, and $C$ an isometric cycle of length
at most $M$ with test value one. This can be checked in
the induced ball of radius $D+2M+r+2$. Every short cycle
relevant to the test meets $S$. So does $C$, and any
shortcut violating isometry has length less than $M$.
All such paths are recorded, even if they leave the cycle.

These increasing ball events exhaust probability one
under every limit law. Compactness gives a uniform $M$
for the asserted error $\epsilon$. Otherwise choose
remaining graphs with orders tending to infinity, added
and deleted fractions tending to zero as applicable,
and at least $\epsilon n$ failures at bounds tending to
infinity. In any subsequential limit each fixed bound
still fails with probability at least $\epsilon$, impossible.
All hypotheses on the sequences here are those in the
bounded-degree statement of packet 043.

Take $\epsilon=1/2$ and set $L=D+2M+r+2$. Greedily choose
successful centers at pairwise distances greater than
$2L+s$ for any fixed nonnegative integer $s$. Each choice
discards at most $b_{2L+s}$ centers. All the resulting
cycles and tests in different balls are separated by more
than $s$. The tests give the identity matrix on the cycles,
so their classes are independent in the quotient. The same
witnesses survive deletion of any $o(n)$ more vertices
except in $o(n)$ chosen balls. Isometry is preserved upon
deleting vertices outside an intact cycle.

## Independent length ranges

For any fixed number of ranges and any prescribed lower
threshold, the ranges can be chosen successively, taking
each new $r$ larger than the entire preceding range by
any desired fixed factor. Use the local theorem with the
error divided by the number of ranges. Almost every root,
up to the chosen total error, has witnesses in **all**
these ranges within a common bounded ball. The tests on
those cycles form a triangular matrix with diagonal one,
since each new test kills all earlier cycles. At separated
roots these matrices combine block diagonally. In particular
the cycles may overlap at one root without losing linear
independence. The same proof gives infinitely many independent
classes in each infinite limit graph.

No bound here controls the ratio $M/r$. This prevents using
the cycles directly as short closures at a prescribed scale
of the ordered passage construction.
