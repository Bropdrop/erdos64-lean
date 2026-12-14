# A polynomial number of separate exits

Take the [path or even-cycle settings](UNION.md) and write
$n=|V(P)|$ and $D=|E(P)|$. Use the whole order. Let $U_a$
consist of positions touching any long bridge of span greater
than $a$. A **long edge** means a long chord, or an edge
from $P$ to an exterior component of span greater than $a$.
The second kind records one attachment edge. The path inside
the component can be much longer.

On a terminal path add the following hypotheses **only for
the lower bounds on $|U_a|$ and their consequences**. There
is a simple return meeting $G$ only at the terminals with no
edge in $G$, of length $r\le D/10$. The union is dyadic-free,
and either $D+r$ is even or a bridge of span at most $a$
supplies a parity-changing detour.

There are absolute $b,c,K>0$ such that for sufficiently
large $n$, uniformly for integers
$$
        5\le a\le\exp(b(\log n)^{1/3}),\qquad
        m=\lfloor n^{c/\log a}\rfloor,\qquad
        M=n\exp(-K(\log a)^2),
$$
all the conclusions below hold. We can choose $b$ small
and $K$ large so that $m=o(M)$ uniformly. For fixed $a$,
$m$ grows as a positive power of $n$ and $M=\Omega_a(n)$.

1. Delete from consideration all positions incident with
   any $m$ or fewer specified long bridges. At least $M$
   positions of $U_a$ remain. In particular there are more
   than $m$ **distinct long bridges**, including long chords.
2. Given any $m$ or fewer vertices anywhere in $G$, at least
   $M$ positions of $U_a$ lie outside them and have no long
   edge to any of them. In particular the long edges contain
   a **matching** of size at least $\lfloor m/2\rfloor$.
   These edges are vertex-disjoint, even at their far ends.
3. Simultaneously, one can choose at least $\lfloor m/2\rfloor$
   long edges forming a matching **and using distinct long
   bridges**. This holds even when there is a longer odd
   cycle and even if one vertex of an exterior component is
   on every path between many pairs of nearby contacts.

The third conclusion concerns edges at the contacts. The
second contact of an exterior path could coincide with the
second contacts of many other paths. We examine this below.

## Counting the surviving positions

By [the fixed-cutoff estimate](../../boundary036/path/LOCAL.md#a-bound-simultaneous-in-the-span-cutoff),
for some absolute $K_0$ we have
$|U_a|\ge L=n\exp(-K_0(\log a)^2)$ in this range. Adjust
$K_0$ to allow counting vertices instead of edges.

For (1) reserve the specified long exterior components and
put $u=|U_a\setminus R|$ with $R$ as in [the union bound](UNION.md).
Since the reserved components are long, every short bridge
is available. Every position lacking a short bridge has some
long bridge except possibly at the two terminals or the ends
of a deleted edge. Hence $|W|\le u+2$ in that bound. We get
$$
           L\le |U_a|\le |R|+u\le (1+Ca)u+E.                 \tag{1}
$$
If there is no reserved component the estimate is immediate.
The specified chords later cost at most $2m$ more positions.

For (2) use [the vertex bound](MATCHING.md) with $h\le m$
and $t=0$. Vertices outside $P$ and outside all long components
may simply be ignored. Again $W\le u+2$ and $q=0$. This gives
(1), with the cost of subsequently deleting the specified
positions themselves at most $m$. If a maximal matching of
long edges had at most $m/2$ edges, its endpoints would cover
all long edges, contradicting the surviving positions.

For (3) we have a stronger covering estimate. Specify any
$h$ vertices **on** $P$ and $t$ long exterior components
with $h+t\le m$. Cover positions adjacent to the specified
components or joined by long chords to the specified
vertices. Use [the endpoint corrections](ENDPOINTS.md#reducing-the-dependence-on-the-number-of-labels)
on an even cycle, and [the path estimate](MATCHING.md)
with $q=0$ on a terminal path. Thus (1) holds with the
same meaning of $u$ for this combined coverage. In
particular at least $M$ positions in $U_a$ remain both
uncovered and outside the specified vertices.

Now take a maximal matching subject to distinct bridges.
Specify its endpoints on $P$ and all its used exterior
components. Each matching edge costs exactly two choices.
If this fits the budget, take a surviving position. Any
long chord there avoids both ends of every selected chord
and all selected positions on $P$. A long exterior edge
there goes into an unused component. Either kind could
be added to the matching, which is impossible.

Here in all three applications we may take
$$
       E=C_1 a(a+2+m^2)+C_1 a^2(1+m)^3 n^{1-c_1/\log a}
$$
for absolute $C_1,c_1>0$. Choose $c$ small enough that
$3c<c_1/2$ and $2c/\log 5<1/2$. Choose $b$ small enough
that $K_0(\log a)^3\le(c_1/4)\log n$ over the indicated
range. Then $E=o(L)$ uniformly. In particular the factor
$a^2$ is absorbed since $\log a=O((\log n)^{1/3})$.
After increasing $K$, (1) leaves at least $M$ positions
even after the stated deletions. This proves all three
claims.

## A local form with independent choices in each interval

At a fixed cutoff all three conclusions can also be
localized. For any fixed $\epsilon>0$, any $N$-position
interval with at least $\epsilon N$ members of $U_a$
has the same conclusions with $m=\lfloor N^{c/\log a}\rfloor$
and $M=\Omega_{a,\epsilon}(N)$ for large $N$. The proof of
(1) uses just the lower bound on $|U_a|$ in the tested
interval. No return hypothesis is needed with this local
density assumption. The matching conclusion uses only long
edges with an end in the interval. When forming a maximal
matching on such edges, also specify any matched chord ends
outside the interval.

For a partition into consecutive $N$-position intervals,
with $N$ sufficiently large and $N=o(n)$, a positive fraction
of the full intervals meet the local density assumption for
some $\epsilon=\epsilon(a)>0$. This follows by averaging from
the global lower bound, since the leftover has fewer than
$N$ vertices. One may forbid a different list of vertices
or bridges in each interval. These local choices make no
claim that the resulting matchings in different intervals
are disjoint from one another.

## Extending to full paths

There is a further alternative on the full $P$. In the
same range of cutoffs put $s=\lfloor m^{1/4}\rfloor$.
For sufficiently large $n$ we have at least one of the
following.

* There are $s$ pairwise vertex-disjoint simple paths
  joining two positions of $P$ each, through distinct
  long bridges. Each path is a chord or has interior in
  its exterior component.
* There are two distinct positions $u,v$ and at least $s$
  different long components, each adjacent to $u,v$ and
  also to a private third position $x_i$. All the $x_i$
  are distinct. There is a set $T$ of at most $2s$ positions
  containing $u,v$ such that each of these components has
  **no** contacts outside $T$ except its $x_i$.

Indeed, take a maximal packing as in the first alternative.
If it has fewer than $s$ members, take $T$ to be its endpoints
and forbid the used exterior components. The remaining
components each have at most one contact outside $T$, and
all long chords meet $T$. Use the matching of (3). Omit
its edges with a position in $T$, those in used components
and those in components containing an end of the deleted
edge, losing at most $3s+2$ edges. The remaining edges
go from distinct $x_i$ outside $T$ into distinct long
components. Each has at least three contacts, since all
its incidences in $J$ are present and deleting at most
two positions cannot separate it from the rest of $P$.
Hence each has a pair of contacts inside $T$. Some pair
is used at least
$$
                 (\lfloor m/2\rfloor-3s-2)/\binom{2s}{2}
$$
times, exceeding $s$ for large $m$.

The second case yields a family of internally disjoint
simple $u$–$v$ paths with additional arms to distinct $x_i$.
Use a tree inside each component with three attached leaf
edges, and take the three arms to their median. All arms
in different components are disjoint except at $u,v$.
For any power of two $Q\ge2$, at most one component can
supply a $u$–$v$ path of length $Q$ with interior in the
component. Two such paths give a simple cycle of length
$2Q$. This does not force the lengths of those paths.

In the first case either at least $\lfloor\sqrt{s}\rfloor$
of the corresponding closed intervals on the linear order
are disjoint, or some position belongs to at least that
many intervals, by greedy piercing. In the first subcase
each interval and path give a simple cycle, independently
of the others. In the second, omit the at most one interval
having the shared position as an endpoint. Order the rest
by first endpoint and take a monotone subsequence of last
endpoints of size at least the square root of the remaining
count. Indeed the lengths of the longest increasing and
decreasing subsequences ending at each term give distinct
pairs. Pair successive members of this subsequence. For
each pair, the two segments between first endpoints and
between last endpoints are disjoint and the two exterior
paths join them into a simple cycle. The cycles from
different pairs are vertex-disjoint by monotonicity.
Consequently the first case supplies $\Omega(s^{1/4})$
vertex-disjoint cycles. Their lengths are not prescribed,
and the selected endpoints of a long component need not
realize its full span.
