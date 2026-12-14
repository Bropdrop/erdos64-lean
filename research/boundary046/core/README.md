# Negative edges and the cost of changing parities

Use the [four-piece reduction](../../boundary045/branching/FOUR.md)
on a finite simple 3-connected cubic graph $Q$. We allow either
$H=Q$, or $H=Q-v$ for a prescribed vertex $v$ when each three-edge
cut of $Q$ isolates a vertex. Put $n=|V(H)|$, $m=|E(H)|$. Every
site of $H$ is replaced by a piece of order 1, 3, 7 or 15. Unused
incidences toward the missing vertex add no edges.

**Theorem.** There are absolute constants $\delta>0$ and $n_0$
such that for $n\ge n_0$, any such replacement with $r$ sites of
order 7 and $w$ sites of order 15 contains a simple dyadic cycle if
$$
                       3r+17w\ge(3/2-\delta)n.                  \tag{1}
$$
All placement and incidence choices are allowed. For example,
replacing half the sites by pieces 7, or a fraction $3/34$ by
pieces 15, suffices at large order. The earlier
[interval criterion](../../boundary004/gadgets/interval_theorem.txt)
on full bridgeless cubic graphs suffices at fractions $3/4$ and
$3/20$, respectively. Here we require 3-connectivity.

There is also a finite bound, with no order threshold, and a
refinement using the actual incidence choices. In both versions
the cycle belongs to the replacement of $H$, avoiding the deleted
vertex entirely. The constants in (1) are non-effective.

## An exact count with no asymptotics

Use [the signed costs](../../boundary045/branching/FOUR.md#a-necessary-inequality-on-every-bridgeless-subgraph).
Count a penalty of one on the singleton incidence of each 7.
For each 15 count one on each of its three incidences and two
more on the singleton incidence. A missing edge earns no penalty.
Let $p_e$ be the sum of endpoint penalties, $P=\sum_e p_e$,
$c_e=1-2p_e$, and $N=\{e:p_e>0\}$. Use $|N|$ for its size.

If $H=Q-v$, let $r_0,w_0$ count sites of the respective types with
the singleton incidence toward $v$, and $w_1$ all sites of order
15 adjacent to $v$. Otherwise these counts are zero. Write $d_2$
for the number of edges with positive penalties at **both** ends.
Then
$$
             4P-|N|=3r+17w-3r_0-3w_1-8w_0+d_2.                \tag{2}
$$
Indeed a full site contributes four times its penalty minus its
number of penalized incidences, namely three or seventeen. A lost
incidence subtracts three for a unit penalty and eleven for a triple
penalty. A doubly charged edge needs one unit added back.

Let $T$ be the vertices of odd degree in the edge set $N$, and
let $t$ count those among them of degree two in $H$. Then $t\le3$.
If the replacement contains no simple dyadic cycle and $N$ is
nonempty, necessarily
$$
                         4P-|N|\le m+t-6.                     \tag{3}
$$
In particular in the full graph $3r+17w>3n/2-6$ suffices whenever
there is at least one site of order 7 or 15.

To see the key cycle constraint, each simple cycle of $H$ admits
every length in the sum of its piece intervals $[a,b]$, using
vertex counts within pieces and independent simple passages.
The sum of costs on the cycle equals $2a-b$ by the four-piece
table with its actual pairs. The least power of two at least $a$
is at most $2a-2$ since $a\ge3$. Thus in the absence of a dyadic
cycle, **every simple cycle of $H$ costs at least three**.

## A fractional parity correction

A $T$-join is a set of edges whose odd-degree vertices are exactly
$T$. We use the classical $T$-join polyhedron of Edmonds and Johnson,
[Matching, Euler tours and the Chinese postman](https://doi.org/10.1007/BF01580113),
*Mathematical Programming* **5** (1973), 88–124. A self-contained
proof of the form we use is [below](#the-parity-lemma).

Write $W_e=|c_e|$. For any nonnegative vector $x$ on the edges
with $x(\partial S)\ge1$ for every cut having $|T\cap S|$ odd,
there is a random $T$-join $J$ with edge probabilities at most
$x_e$. Use $x_e=1/3$ except that at each of the $t$ degree-two
vertices in $T$ increase the value on its unique edge outside $N$
by $1/3$. If both ends request increases, add both. This works
because every cut of size less than three in $H$ isolates a
degree-two vertex. Indeed in $Q$ all nonempty proper cuts have
size at least three. When $v$ was removed, take the shore with
at most one neighbor of $v$. If the cut in $H$ has size at most
two, restoring $v$ on the opposite shore gives a three-edge cut
of $Q$. The opposite shore now has at least two vertices, so the
chosen shore is a singleton.

The symmetric difference $C=N\mathbin{\triangle}J$ has even
degrees and is a disjoint union of simple cycles since $H$ is
subcubic. For any realization,
$$
            c(C)=W(J)-W(N)\ge3\,k(C),
$$
where $k(C)$ counts the cycles. Indeed an edge removed from $N$
has negative cost and one added to $N$ has positive cost. Hence
$$
    3\,\mathbb E k(C)
       \le \mathbb E c(C)
       \le \frac13 W(E(H))+\frac t3-W(N)
       =\frac{m+t-4P+|N|}{3}.                               \tag{4}
$$
Here every requested increase was on an edge of weight one,
and $W(N)=2P-|N|$. For any fixed edge of $N$ the probability
it is absent from $J$ is at least $2/3$. Thus
$\mathbb E k(C)\ge2/3$ if $N\ne\varnothing$, proving (3).
Also
$$
                         \mathbb E |C|\ge 2|N|/3 .              \tag{5}
$$

## Why the threshold improves by a fixed amount

In fact some absolute $\gamma>0$ satisfies
$$
                    4P-|N|\le m-\gamma n                       \tag{6}
$$
for all sufficiently large dyadic-free examples. Otherwise take
a sequence of increasing orders with $4P-|N|\ge m-o(n)$.
Since $p_e\le6$, this requires $|N|=\Omega(n)$.
Equations (4) and (5) give $\mathbb E k(C)=o(n)$ while
$\mathbb E |C|=\Omega(n)$. Select a realization with $o(n)$
cycles covering $\Omega(n)$ vertices. For example discard
outcomes with more than $\sqrt{n(1+\mathbb E k(C))}$ cycles.
Their probability is $o(1)$ and $|C|\le n$.

Lift these disjoint cycles independently using any simple passage
of the specified type at each visited site. The lifts are vertex
disjoint and cover at least as many vertices. The replacement has
order between $n$ and $15n$. It is cubic and 3-connected for $Q$,
and in the deleted case has three ports of degree two, with
3-connected completion after adding back $v$. Indeed each piece
is obtained by successive replacements of vertices with triangles.
Such a replacement preserves 3-connectivity. If the triangle
survives intact, contract it when finding connections, and if it
loses at least one vertex the outside remains connected after the
other possible deletion, with a surviving attachment to the triangle.

Apply [path packing](../../boundary044/speed/PATHS.md). In the
deleted case use the sequential version. The replacement is
2-connected by deleting one vertex from the 3-connected completed
graph. Completing its three ports to a clique, with at most three
edges, gives 3-connectivity by shortcutting excursions through
the missing vertex. Degrees are bounded.

For clarity the [hyperfinite splitting](../../boundary041/recursive/README.md)
in its bounded-degree case still works with our three degree-two
ports. In the [batch lemma](../../boundary041/recursive/BATCH.md)
include the three ports whenever present among the initially
forbidden vertices, just as is done for the deficient vertices in
case 3. Adding at most three vertices does not affect the bound
on the forbidden set. The induced graph after pruning then avoids
all of them, so the case 2 flags at every vertex losing a neighbor
still guarantee degree at least three away from flags. The common
flag count for case 2 is unchanged. It uses only 2-connectivity
of the ambient replacement and the upper degree bound. This gives
the same batch bound, hence the same recursive splitting.

Opening an edge in each lifted cycle gives
$o(n)$ disjoint paths covering a positive fraction. After
discarding short paths this contradicts the theorem.

Thus (6) holds, and it implies (1) by (2), since all losses at
the three neighbors of the missing vertex are bounded absolutely.
Take for example $\delta=\gamma/2$.

## The parity lemma

For a finite loopless multigraph with an even set $T$ of vertices,
suppose $x\ge0$ and $x(\partial S)\ge1$ on each cut with
$|S\cap T|$ odd. We prove existence of a random $T$-join whose
edge probabilities are bounded by $x$. Induct on the number of
vertices. We allow parallel edges throughout, each with a distinct
identity.

It suffices to treat vectors uniquely determined by their tight
constraints. Indeed if there is a nonzero direction preserving
all current equalities, move along it to the first new tight
constraint on each side, taking convex combinations of the two
resulting distributions. If movement is unbounded on one side,
the direction toward that side is nonnegative by the coordinate
constraints. Moving instead to the first new equality on the other
side gives a coordinatewise smaller vector, whose distribution
suffices. Both directions cannot be unbounded. Each finite step
increases the rank of the tight constraints, so this reduction
terminates.

If a tight odd cut has at least two vertices on each side,
contract each shore in turn, discarding loops and making the
contracted vertex a terminal in place of the odd number of
terminals removed. The restricted vectors are feasible by lifting
cuts. In the two smaller graphs the distributions from induction
each choose exactly one edge at the contracted vertex almost
surely, since they must choose an odd number and its expectation
is at most one. Its distribution on the cut is exactly $x$
restricted there, as the bounds sum to one. Couple the two choices
to be the same edge, sampling conditionally. Retain that edge once
and all chosen internal edges on both sides. This gives the
required distribution.

Otherwise the only equalities on positive coordinates are tight
degree sums at individual terminals. In a connected component of
the positive support having at least one edge, the number of
edges is at most the number of tight vertices there by uniqueness.
In particular it is either a tree or unicyclic. Each component
has an even number of terminals, since otherwise its cut of
weight zero is infeasible.

In a tree at most one vertex is not tight. Any tight leaf has
incident value one and its neighbor cannot be tight unless the
tree is a single edge. Consequently a larger tree is a star.
Indeed every tight leaf must be adjacent to the unique nontight
vertex, which forces all leaves to be adjacent to it by looking
at a farthest vertex from it. Thus the edges have value one and
all leaves are terminals. Parity of the number of terminals
gives the correct parity at the center too. A single edge likewise
has value one and both ends terminal. In a unicyclic component
every vertex is tight. A leaf is impossible, so it is a cycle.
An even cycle admits an alternating perturbation and an odd one
has an odd number of terminals. Both are impossible. Isolated
vertices cannot be terminals. Thus the positive support itself
is a $T$-join, completing the proof.

## Finding an actual cycle in polynomial time

For the finite inequality there is a direct search algorithm.
It works also in [the irregular version](IRREGULAR.md), and in
fact tests exactly whether **some** simple core cycle has signed
cost at most two. Such a cycle always has a dyadic lift. This
test alone need not detect an interval lying across a power
with signed cost larger than two.

Keep the same $N,T,W$. For each edge $e$ find a minimum-weight
$T$-join $J_e$ subject to differing from $N$ on $e$, skipping
an infeasible constraint. If $e\in N$ simply remove it from
the graph of the join problem. Otherwise include it, remove
it from further consideration, and toggle its two ends in $T$,
adding $W_e$ to the remaining optimum.

These nonnegative-weight join problems reduce to ordinary
minimum-weight perfect matching as in the cited Edmonds–Johnson
work. Each component must have an even number of terminals.
Match the terminals within it using shortest-path distances.
Take the symmetric difference of the matched paths to get a
join of no greater weight. Conversely, pairing the incident
edges of any join at each vertex, leaving one unpaired end at
each terminal, gives trails pairing the terminals plus closed
trails. Thus the matching optimum cannot exceed the join cost.
Shortest paths and weighted perfect matching are polynomial-time
operations.

If $W(J_e)-W(N)\le2$, decompose the nonempty even set
$N\mathbin{\triangle}J_e$ into edge-disjoint simple cycles.
At least one has cost at most two, since their costs sum to
the displayed difference. Conversely, if a cycle has cost at
most two, toggling that cycle on $N$ supplies a feasible join
of the required weight difference for any of its edges.
In particular if (3) fails with $N$ nonempty, such a cycle
must be found. Its proof by contradiction used only that
every simple core cycle costs at least three.

For the resulting cycle take the first power of two at least
its lower passage sum. Starting with minimum passages, distribute
the required increase successively over the piece intervals up
to their individual capacities. Each intermediate count has a
simple witness inside a graph of order at most fifteen, so its
passage can also be found by a constant-size exhaustive search.
