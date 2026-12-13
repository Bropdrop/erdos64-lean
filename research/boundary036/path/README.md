# A uniform bound for chains of separating pairs

Let $H$ be finite and simple. Take subgraphs $G_1,\ldots,G_m$
in order with pairwise disjoint two-vertex boundaries
$S_0,\ldots,S_m$. Piece $i$ has left pair $S_{i-1}$ and right
pair $S_i$. Consecutive pieces intersect in the two common
vertices, and nonconsecutive pieces are vertex-disjoint.
Require in each piece that

* at least four vertices lie outside the two boundary pairs,
* adding all missing edges among the four boundary vertices
  makes it 3-vertex-connected, and
* two vertex-disjoint simple paths join the left pair to the
  right pair, in either permutation.

Call such a pair of paths a linkage. Let $A_i$ be the set of
their possible **total** lengths, and put
$$
                          M=\sum_i\max A_i .
$$

**Theorem.** If $H$ has no simple dyadic cycle, then for some
absolute $c>0$,
$$
                       m=O(M\exp(-c\sqrt{\log M})).           \tag{1}
$$
In particular, chains with bounded average linkage length
have bounded size. Orders and degrees can be arbitrarily large.
The cycles constructed in the proof lie **inside the chain**.
No exterior return or assumption on the residues is needed.

A chain between ordered disjoint separating pairs of $J-xy$ in
the [return reduction](../../boundary034/rotations/BRIDGE.md)
satisfies these conditions with $M\le2D$ for longest terminal
length $D$. See the [application to cuts](../poles/COUNT.md).

## Which residues can be reached

The four-interior-vertex condition costs only a constant factor
in the ambient application. Use every third separating pair.
The two skipped pairs provide four interior vertices, and
3-connectivity after completing the four boundary vertices
follows by shortcutting outside excursions in the ambient
graph. The order condition is needed in the abstract statement.
Two disjoint bare edges in every piece would satisfy the other
two hypotheses without giving even one cycle.

Work in a piece $G$ with total set $A$, $a=\min A$ and
$g=\gcd\{u-a:u\in A\}$. By the
[two-path theorem](../double/EIGHT.md),
$$
                          g\in\{1,2,3,4,6\}.
$$
A left cap is a simple path in $G$ between its two left vertices.
Define a right cap similarly. They will be used in **different**
pieces. We can choose lengths $l,r$ for these caps with
$$
               l+r-a \equiv 2^k \pmod g                      \tag{2}
$$
for **every odd** $k\ge3$, and $l,r\le \max A+2$.

For $g=4$ take a linkage with a connection of length two between
its paths, given by the [modular theorem](../double/MODULAR.md).
For other $g$ use a linkage with a single edge between its paths.
To see one always exists, note that $G$ is connected. Otherwise a
component with interior has at most two boundary vertices by the
linkage condition and connectivity after completion, contradicting
3-connectivity on deleting them. If no linkage admits such an
edge, freeze one rail $Q$ and form the union $F$ of possible
opposite paths as in the
[frozen rail proof](../double/MODULAR.md#freezing-one-rail).
There is no edge from $F$ to $Q$. A component outside $F,Q$
touching $F$ attaches to $F$ at a unique $z$. From a neighbor
of $z$ in this component use the two-fan after deleting $z$
to reroute $Q$ through that neighbor. Now the other path can
use $z$, giving the required edge. Excluding this would leave
$F$ with no neighbor outside, impossible.

Join both initial segments of the linkage by the connection
to get a left cap, and both final segments for a right cap.
Thus $l+r$ equals a linkage total plus four for $g=4$ and
plus two otherwise. This proves (2).

## Repeated choices give actual intervals

It suffices to prove (1) for large $M$. Put
$b=\lfloor M^{1/4}\rfloor$. At most $M/b$ pieces have
maximum total above $b$. In the rest keep a largest class with
the same $g$, then keep a largest residue class modulo $g$ of
their marks
$$
                         z_i=\sum_{j<i}a_j ,
$$
where $a_j$ is the minimum total of piece $j$. This loses a
factor at most thirty. The marks strictly increase and have
span at most $M$. We must also align the cap residues across
copies. Keep a largest class of the retained marks with
$l_i\equiv l_j\bmod g$, losing another factor at most six.
For starting piece $i$ and ending piece $j>i$, the baseline
cycle length is
$$
                     D+C,\quad D=z_j-z_i,\quad
                     C=r_i+l_j-a_i .
$$
Here $|C|\le 2b+4$, and $D+C\equiv 2^k\bmod g$ for odd $k\ge3$.

Indeed use the right cap in $i$, the left cap in $j$, and two
through paths across each intervening piece. We only use pairs
with at least one intervening piece. Each through path uses
just one vertex of each boundary and the two use different
vertices. The caps are disjoint from each other and meet the
two paths only at the prescribed endpoints. This gives one
simple cycle. Path permutations are immaterial. Starting from
minimum totals, we can independently increase by any element
of $A_h-a_h$ in each intervening piece $h$.

Let $d$ be the rank difference between the two marks in the
retained list. For each of the $d-1$ intervening retained pieces
the choices $(A_h-a_h)/g$ contain zero, lie in $[0,b]$ and have
gcd one. Reserve the first $b$ such groups when $d-1\ge b$.
The [sumset theorem](../../boundary035/sumset/README.md)
gives $b+1$ consecutive integer sums in $[0,b^2]$. Each
remaining set extends the upper end by at least one, since
its maximum belongs to $[1,b]$. Thus the sums include every
integer from $b^2$ through $d-1$, whenever this interval is
nonempty. In particular for any odd $k\ge3$, writing $R=2^k$,
we cannot have
$$
                   gb^2 \le R-D-C \le g(d-1).              \tag{3}
$$
Such an equality of lengths would hold in the actual graph.

## Counting at the allowed scales

Use the [density argument](../long/DENSITY.md) with lengths
$L$ that are powers of four, so $R=L/2$ is a power of two
with odd exponent. Suppose an integer interval of length $L$
contains $n\ge 10^5 b^2$ retained marks. Use half-open intervals.
If some quarter has fewer than $n/8$ marks, another quarter
has density at least $7/6$ times the original.

Otherwise take the largest power of four $B\le n/64$ and
divide into bins of length $B$, so $B>n/256$. Pair each bin
in each of the first two quarters, except the first two bins
of each quarter, to its shift by $R-2B$. The paired bins
are disjoint and a full quarter lies between the two bins in
each pair. If both were occupied we would have
$$
          R-3B<D<R-B,\qquad d\ge n/8 .
$$
Since $|C|\le2b+4$ and $g\le6$, these give (3), impossible.
At most $L/(2B)+4$ bins are occupied, of combined length at
most $9L/16$. Thus some bin improves density by at least $16/9$.

Either way density increases by at least $7/6$ and the new
length is an allowed length at least $n/256$. Starting with
the smallest power of four $L_0>M$, take an interval covering
all $n_0$ retained marks and put $\rho=L_0/n_0$ (the empty
case is immediate). There can be at most $\log_{7/6}\rho$
steps, since density cannot exceed one. Each step reduces
the count by a factor at most $256\rho$. Consequently
$$
                  n_0\le 10^5 b^2(256\rho)^{\log_{7/6}\rho}.
$$
If $n_0<M^{3/4}$ the result follows already. Otherwise
$\log M=O((1+\log\rho)^2)$, so $\rho\ge\exp(c\sqrt{\log M})$
for some absolute $c>0$ and all sufficiently large $M$.
Since $L_0\le4M$ and $m\le180n_0+M/b$, (1) follows.
