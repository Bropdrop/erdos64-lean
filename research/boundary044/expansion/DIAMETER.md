# Volume along any layered interval

Let $G$ be a connected finite simple graph with no simple dyadic cycle.
Suppose it is a subgraph of a 3-connected graph $J$. Call a vertex of
$G$ exceptional if it has an incident edge in $J$ absent from $G$.
No dyadic hypothesis is imposed on $J$. Partition $V(G)$ into
nonempty layers in linear order, with edges joining vertices at most one
layer apart. For **any** interval of $D$ consecutive layers containing
no exceptional vertices, its total number of vertices satisfies
$$
                      N=\Omega(D\log\log\log D)                 \tag{1}
$$
as $D$ tends to infinity, with absolute constants.
For $h$ exceptional vertices anywhere in the interval, we have
$$
                N=\Omega(D\log\log\log(D/(h+1)))                 \tag{1a}
$$
as $D/(h+1)$ tends to infinity. Delete the at most $h$ exceptional
layers. The remaining intervals of length at least $D/(4(h+1))$ account
for at least half the layers, so (1) proves (1a). In particular for
$G=J$ or $J-e$ we have (1) on all intervals of occupied distance layers,
including radius $D-1$ balls with eccentricity at least $D-1$.
Taking all layers gives diameter $O(n/\log\log\log n)$ on $n$ vertices
by considering diameters below and above $\sqrt n$ separately.

## From repeated rank to a chain

To prove (1), trim two layers at each end of the given interval.
For large $D$ a consecutive interval
$I_0$ of length at least $D/5$ remains. Every interval $I\subseteq I_0$
of length $L\ge2$ has rank $r(I)$ defined by the maximum number of
vertex-disjoint paths joining its first and last layers in the induced
graph. By Menger this is the least size of a vertex set in $I$ separating
these layers there, allowing deletions in either layer. It is at least one
since $G$ is connected and any path from an earlier layer to a later
one contains a crossing in $I$. Rank cannot decrease on restriction to
subintervals, by taking such crossings. It is at most the mean layer size
$N_I/L$, where $N_I$ counts vertices in $I$.

Suppose $t\ge2$ disjoint subintervals in $I$, separated by at least three
intervening layers, all have rank $r=r(I)$. Choose a minimum separator
$S_j$ in each, in order, and $r$ disjoint paths crossing $I$. Every path
meets every $S_j$ exactly once. The visits are in order since reaching
the last layer of a subinterval already requires a visit to its separator.

Let $A_j$ consist of all vertices reachable in $G-S_j$ from layers strictly
earlier than the $j$th subinterval. It includes all earlier layers and no
strictly later ones. Thus $A_j\cup S_j\subseteq A_{j+1}$. Between
consecutive separators take the induced piece on
$$
             S_j\cup S_{j+1}\cup W_j,\qquad
             W_j=A_{j+1}\setminus(A_j\cup S_j).
$$
All interior vertices are in $I$ and have no neighbors outside the piece,
even in $J$, by the reachability boundaries and absence of exceptional
vertices. Every nonempty interior subset has at least three external
neighbors by 3-connectivity, as at least four vertices lie outside $I$.
Rank one is thus impossible when $t\ge2$, since $W_1$ includes the
intervening layers and would have at most two external neighbors.
The crossing paths give $r$ disjoint rail segments here, each of length
at least three. Indeed after leaving $S_j$ a segment avoids $A_j$ since
it can reach strictly later layers without $S_j$, and before $S_{j+1}$
it belongs to $A_{j+1}$ by reachability from earlier layers.
The pieces overlap exactly at consecutive separators. Thus the
[rail theorem](README.md) applies with total order at most $2N_I$.
For total order below $\sqrt L$ use the trivial count instead. In either
case, for an absolute $a>0$,
$$
           t=O\big(1+\sqrt L+r^2 N_I e^{-a\sqrt{\log L}}\big).   \tag{2}
$$
The bound also holds for $t<2$.

## Repeated restriction

Put $f=N/D\ge1$. Assume for contradiction
$f\le 10^{-3}\log\log\log D$ for arbitrarily large $D$, with natural logs.
Set $K=\lceil20f\rceil$. Starting with $I_0$, repeat the following
restriction $K$ times. At each stage write $I$ for the current interval,
$L$ for its length. Its mean layer size will stay at most $10f$.

Divide $I$ into consecutive blocks of lengths between $q$ and $2q$, where
$q=\lfloor\exp((a/4)\sqrt{\log L})\rfloor$. Among blocks of rank $r(I)$
take every second one in their order to apply (2), losing at most a factor
of two and one block. All such blocks together have total length at most
$$
                  O\big(q(1+\sqrt L+f^3 L e^{-a\sqrt{\log L}})\big).
$$
This is less than $L/(4K)$ uniformly throughout the procedure. Indeed
each restriction to one block gives
$\log\log L_{\rm new}\ge \tfrac12\log\log L-O(1)$.
Consequently all lengths through step $K$ satisfy
$\log\log L\ge 2^{-K}\log\log(D/5)-O(1)\ge\sqrt{\log\log D}$
for sufficiently large $D$. This justifies the estimate as well as
$q\ge3$ and the division into blocks at every step.

Some remaining block has mean at most the previous mean divided by
$1-1/(4K)$. Restrict to such a block. Since the initial mean is at most
$5f$, the promised bound follows from $(1-1/(4K))^{-K}<2$.
But each restriction raises rank by at least one, contradicting the
mean bound after $K$ steps. This proves (1).

The estimate excludes uniformly sparse long corridors even when the
separator size may vary. It does not force bounded mean travel along
a positive-density family of compatible operations in arbitrary graphs.

## Geodesic tubes

This also quantifies the [geodesic growth theorem](../../boundary041/corridor/GROWTH.md).
Let $G$ be connected and dyadic-free, becoming 3-connected by adding
at most $h$ edges. For any geodesic of length $d$ and radius $b\ge1$,
let $N$ be the number of vertices within distance $b$ of it. With
$R=\min(b,d/(h+1))$,
$$
                       N=\Omega(d\log\log\log R)
$$
as $R$ tends to infinity. We can assume $N\le d\sqrt R$, since otherwise
the claim holds immediately. Choose an integer radius $s$ from $1$
through $\lfloor b\rfloor$ at whose exact distance from the geodesic
there are at most $2N/b$ vertices, by averaging. The induced graph on
the closed radius-$s$ neighborhood is connected, still dyadic-free and
has at most $2N/b+2h$ exceptional vertices relative to the augmented graph.
Partition it by distances in $G$ from the first endpoint. The first
$d+1$ layers are occupied because of the geodesic, and the ratio in
(1a) is at least a constant times $\sqrt R$. This proves the bound
even if the last frontier is empty.
