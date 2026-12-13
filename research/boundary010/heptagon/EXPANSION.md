# Forcing the cycles and links by expansion

Here no cycle packing or routing is supplied. We build the cycles and the
paths linking them inside the graph. We use the [long interval
argument](SCATTERED.md) for the arithmetic and for parity.

Write $N(X)$ for the external vertex neighborhood and $e(X)$ for the
number of edges with both endpoints in $X$. Let $0<\alpha\le 1$, let
$h\ge 2^{20}$ be an integer, and put
$$
 K=2400\lceil\log_2 h\rceil,\qquad
 D=40hK/\alpha,\qquad
 T=\lceil\log_{1+\alpha/2} n\rceil.
$$

**Theorem.** Suppose a finite simple graph of order $n$ has
$\sum_v (3-d(v))_+\le3$, $n\ge 3D$ and $2T+2\le h/1000$.
The following two conditions force a simple cycle of length $2^k$
for some $k\ge 2$.

1. For $|X|\le 2D$, we have $e(X)\le |X|+h/200$.
2. For $D\le |X|\le n/2$, we have $|N(X)|\ge\alpha|X|$.

In particular a graph avoiding dyadic cycles under the numerical and
degree hypotheses must have either a set of at most $2D$ vertices
with **edge excess greater than $h/200$**, or a cut with a side of
size between $D$ and $n/2$ and external boundary smaller than
$\alpha$ times its size. This applies to the graph after deleting
the root in [either terminal case](../../../docs/TERMINAL_SELECTION.md),
since there are then only two or three units of degree deficit.
Alternatively, if the theorem applies to the graph before deleting
the root but the graph without it avoids dyadic cycles, the resulting
simple cycle passes through the root. Removing the root and its two
cycle edges gives a simple terminal path of length $2^k-2$.

For fixed $\alpha$, take $h=1000(2T+2)$. For all sufficiently large
$n$ the numerical hypotheses hold. Thus a dyadic-free
$\alpha$-vertex-expander of deficit at most three has some set of
$O_\alpha(\log n\log\log n)$ vertices with edge excess
$\Omega_\alpha(\log n)$.

## Reserving vertices

At each stage let $H$ be the graph of paths and cycles already
reserved, retaining only the edges explicitly chosen. It has at
most two components and at most $20hK$ vertices. The empty graph
is allowed. Put $R=G-V(H)$ and $s=h/200$.

For every $U\subseteq V(R)$ with $h/20\le |U|\le n/2$ we have
$$
 |N_R(U)|\ge (\alpha/2)|U|.
$$
For $|U|\ge D$ this follows from condition 2 after subtracting
$20hK$. Otherwise assume $|N_R(U)|<|U|/2$ and take
$X=V(H)\cup U\cup N_R(U)$, of size at most $2D$. As $H$ has at
least $|V(H)|-2$ edges and every edge incident with $U$ lies in
$X$, condition 1 gives
$$
 e(X)\ge |V(H)|-2+3|U|-3-e(U)
 \ge |V(H)|+2|U|-5-s>|X|+s.
$$
The last inequality uses $|U|/2\ge h/40>5+2s$. This is a
contradiction. Consequently any two sets of at least $h/20$ vertices
in $R$ have distance at most $2T$ there. Each grows in at most
$T$ steps to a ball of size greater than $n/2$.

Now let $A$ be any set of at least $h/9$ vertices of $H$ with
$\sum_{v\in A} d_H(v)\le 2|A|+4$. It has at least $h/20$
different neighbors in $R$. Indeed at most $s+2$ edges of
$G[V(H)]$ are missing from $H$. Hence there are at least
$|A|-7-2(s+2)$ edges from $A$ to $R$. If their endpoint set $Y$
in $R$ had size less than $h/20$, condition 1 on $V(H)\cup Y$
would bound their number by $|Y|+s+2$. This is impossible since
$h/9-13-3s>h/20$.

It follows that **any two disjoint such sets in $H$ can be joined
by a simple path of length at most $2T+2$ whose interior avoids
$H$**. Use the two sets of neighbors in $R$, allowing a path of
length zero there if they intersect. Each application can reserve
the new interior vertices before making the next choice.

## Producing another cycle

We can add a fresh cycle of length in $[2h,4h]$ whenever $H$
is connected or empty and has at most $20hK-3h-1$ vertices.
First find a simple path of length $3h$ in $R$. In a depth-first
search of all of $R$, stop as soon as $\lfloor n/4\rfloor$
vertices have finished. Every external neighbor in $R$ of the
finished set is on the current search stack, since no edge goes
from a finished vertex to an undiscovered one. This stack is a
simple path with at least
$(\alpha/2)\lfloor n/4\rfloor>3h+1$ vertices by the expansion
just proved.

Reserve a segment of $3h$ edges of this stack as the second
component if $H$ is nonempty. Its first and last $\lfloor h/4\rfloor$
vertices give two sets to which the joining result applies.
The joining path closes a segment of length between $2h$ and
$3h$ to a simple cycle of length at most $3h+h/1000$.
Keep the cycle, releasing the unused ends of the segment.
This construction avoided every previously reserved vertex.

## Producing the links and the two returns

Build a path of $2K+3$ disjoint cycles $B_0,\ldots,B_t$,
where $t=2K+2$, with successive links of length at most $h/1000$.
Start with a fresh cycle. At each step produce another fresh cycle,
then join the current last cycle to it. On the new cycle allow every
corner. On the first cycle choose the first link freely. On each
later cycle use as the source set the corners offered by the
[path rule](SCATTERED.md#the-path-rule) for the incoming contact.
There are at least $h/9$ such corners. Once the link is chosen use
its actual source corner to update the rule.

Finally join the offered corners of $B_t$ to $B_0$ and then to
$B_{K+1}$, using the same incoming contact and the same offered set
in the two applications. These are alternative returns after the
same prescribed prefix. All link interiors are disjoint and avoid
all cycles, by reservation. This procedure respected the size and
degree requirements throughout. There are at most $2K+3$ cycles of
length at most $4h$ and $2K+4$ links of length at most $h/1000$.
Even adding a temporary path of $3h+1$ vertices keeps the total
below $20hK$. The chosen edges contribute at most four incidences
of links at any one cycle, and the temporary path has maximum
degree two. Between successive links the reserved graph is connected,
except while constructing or attaching a fresh cycle.

The two suffixes closed by the returns have respectively $2K+2$
and $K+1$ prescribed turns. By the [short-path
corollary](SCATTERED.md#short-paths-in-place-of-links), if neither
has a dyadic lift then both have only odd lifts and all
$B_1,\ldots,B_t$ are even. The third cycle of blocks runs through
$B_0,\ldots,B_{K+1},B_t,B_0$. It has $K$ consecutive prescribed
turns and just three other turns. It has an even lift by adding
the two odd parities, as proved in the [two-return
argument](SCATTERED.md#two-returns-force-the-right-parity).
Thus it has a dyadic lift. Its arcs and links form an actual simple
cycle in the graph.

This is a written sufficient condition, with no girth hypothesis.
Minimality alone has not been shown to enforce either of its two
structural inequalities. The remaining dense sets and small
boundaries must still be handled.
