# Simultaneous constraints on a minimum counterexample

These are written deductions. They require no classification, finite
enumeration or priority claim. They do **not** establish a contradiction.
The [two-terminal argument](TERMINALS.md) gives a different obstruction
at small edge cuts.

Let $G$ be a finite nonempty simple graph with minimum degree at least
three and no simple cycle of length $2^k$ for $k\ge2$. Suppose it has
the least order $n$ of any such graph. The comparison includes irregular
graphs. The graph is connected by minimality. Call a matching $M$
admissible if none of its edges lies in a triangle. Write $m=|M|>0$.

## What counts as a witness

Contract any nonempty $S\subseteq M$. No two edges between distinct
contracted parts become parallel. Two sharing an endpoint would use
an edge of $S$ in a triangle. Two with disjoint endpoints would give
a 4-cycle. Thus singleton degrees are unchanged and a contracted pair
has degree at least four. The quotient has $n-|S|$ vertices, so it
contains a simple cycle of some length $P=2^k$, $k\ge2$.

Lift it by inserting a contracted edge at exactly the quotient vertices
where the two incident edges use different endpoints. Each quotient
part occurs at most once before return, so the lift is a simple cycle
$C$. Let $A_C=M\cap E(C)$ and let $B_C$ consist of the chords of $C$
in $M$, meaning matching edges off the cycle with **both** endpoints
on it. Writing $L=|C|$, the lifted cycle satisfies

$$
 P=2^{\lfloor\log_2 L\rfloor},\qquad
 r_C=L-P=|S\cap A_C|>0,\qquad S\cap B_C=\varnothing .
$$

Indeed $L=P+|S\cap A_C|$ and $|S\cap A_C|\le L/2$ by matching, with
$L=P$ and $L=2P$ excluded by hypothesis. Conversely these conditions
with $P\ge4$ imply a simple $P$-cycle in the quotient. Identifying
consecutive matched pairs on the cycle removes one vertex per pair,
and the chord condition prevents any other identification. Call such
a $C$ a **witness for $S$**. Merely matching the gap count can retain
spurious candidates.

## Distinct witnesses simultaneously at every size

Partition $M$ into $d$ nonempty blocks $M_i$ in any way. Use one binary
variable $x_i$ per block, selecting the union $S(x)$ of the blocks with
$x_i=1$. For an original cycle $C$ that witnesses any such choice define
its vector
$$
 u_C=\left(\frac{|M_i\cap A_C|}{r_C}\right)_{i=1}^d.
$$
This vector is fixed by $C$ and the partition, independent of which
selection it witnesses. A witness obeys $u_C\cdot x=1$.

**Layer theorem.** One can simultaneously choose $d$ distinct vectors
and corresponding distinct simple cycles $C_1,\dots,C_d$ so that
$C_s$ witnesses some selection of exactly $s$ blocks, for every
$s=1,\ldots,d$. If every block is an edge cut, all these cycles have
even length. The selected sets need not be nested.

To prove this, take **any** subset $J$ of the positive layer indices
$1,\dots,d$. Let $U_J$ contain just the distinct vectors of witnesses
seen on some layer in $J$. Over the rationals form
$$
 F(x)=\prod_{u\in U_J}(1-u\cdot x).
$$
It is 1 at zero. At each binary point of weight in $J$ there is a
witness by minimality, so $F$ vanishes at that point. Replace every
positive power of a variable by its first power, preserving all binary
values and never increasing degree. The average of a squarefree monomial
of degree $j$ over weight-$s$ binary points equals
$\binom{s}{j}/\binom{d}{j}$, by counting the choices containing its
support. Hence the average of $F$ is a univariate polynomial in $s$
of degree at most $|U_J|$, equal to 1 at 0 and vanishing at every
index in $J$. Thus $|U_J|\ge|J|$. Hall's marriage theorem now gives
distinct representatives for **all** layers. A cycle cannot supply
different vectors. For cut blocks, every cycle uses an even number of
edges from each block, so $r_C$ and $L$ are both even.

**Consequences for ordinary matchings.** For singleton blocks,
$a_C=|A_C|$ and $b_C=|B_C|$, the representative for layer $s$ satisfies
$$
 r_C\le s,\qquad P\le n-s,\qquad a_C+b_C-r_C\le m-s.
$$
The last inequality accounts for every unselected matching edge on
the cycle or across it. In particular, at the top layer $b_C=0$ and
$a_C=r_C$. For any power of two $Q\ge4$, at least
$$
 \max\{0,\ m-\max(0,n-2Q)\}
$$
distinct vectors occur with $P\le Q$. Indeed every layer $s>n-2Q$
forces $P<2Q$. In a hypothetical order-66 graph with an admissible
perfect matching this gives at least 31 distinct vectors at base powers
at most 32. This example illustrates the bound without assuming such
a graph exists.

For blocks with sorted sizes $w_1\le\cdots\le w_d$, one can instead
use $P\le n-\sum_{i=1}^s w_i$ at layer $s$. If the blocks are cuts,
the first permissible gap is 2, and every gap is even.

## All cuts supported on a matching, including overlapping cuts

There is a single parameterization for every such cut. Let the components
of $G-M$ be $V_0,\ldots,V_{t-1}$. Set $y_0=0$ and give the others binary
labels $y_i$. Take $S(y)$ to be the matching edges between components
of different labels. Any cut contained in $M$ arises this way because
its sides cannot split a component of $G-M$. The representation is
unique by connectivity, with the zero labeling the only empty cut.

For each $C$ let $m_{ij}(C)$ count its matching edges between distinct
components $i,j$. Then
$$
 |S(y)\cap A_C|=D_C(y)=
 \sum_{i<j} m_{ij}(C)(y_i+y_j-2y_i y_j).
$$
This number is even for a binary labeling. A cycle witnesses the cut
precisely when $P\ge4$, $D_C(y)=r_C>0$ and every matching chord of
$C$ has equal endpoint labels. Thus finding a *single* nonzero labeling
which avoids every such event would disprove minimality for the candidate
graph. The formula can be used without listing individual cuts.

For $t\ge2$, among the even witnesses there must be at least
$\lceil(t-1)/2\rceil$ distinct polynomials $D_C/r_C$ with $y_0=0$.
In fact one can assign a polynomial to each positive weight layer
$1,\dots,t-1$ of the component labels with each polynomial used at most
twice. Repeat the preceding product argument with factors
$1-D_C(y)/r_C$ of degree at most two. For each subset $J$ of layers
we get $2|U_J|\ge|J|$, so two copies of each polynomial suffice in
Hall's theorem. If the graph on components has an independent set of
size $a$ (ignoring loops), labeling only these $a$ components freely
gives $a$ disjoint nonempty cut blocks, hence $a$ distinct even
witnesses by the linear version. Here the fixed zero label can be
put outside the independent set. These bounds have no force for
$t=1$, where no nonempty matching cut is available.

## A limitation of iterating parity

In any 3-edge-connected graph, no nonempty set $S$ of edges can have
$|S\cap E(C)|$ divisible by a fixed integer $q\ge3$ for **all** simple
cycles $C$. For $e=uv\in S$, deleting $e$ leaves every $u,v$ cut
of size at least two. By the edge version of Menger's theorem choose
two edge-disjoint simple $u,v$ paths there. Each path together with
$e$ forms a cycle. Their symmetric difference is an even-degree graph,
so its edges split into simple cycles. Adding the two original intersection
counts and subtracting the counts on this decomposition gives precisely
2. Hence $q$ must divide 2. This rules out forcing divisibility by four
on every cycle as a second step after a parity cut. It leaves open
congruence restrictions on selected length classes.

## A quantitative check on all layers

For singleton blocks select each edge independently with probability
$p\in(0,1)$. The chord condition and gap count give the exact probability
of each witness event. A union bound gives
$$
 1-(1-p)^m\le
 \sum_C \binom{a_C}{r_C}p^{r_C}(1-p)^{a_C+b_C-r_C}.
$$
Here one sums over original simple cycles, once each up to orientation
and starting point, with $P\ge4$ and $1\le r_C\le a_C$. Dividing by
$p$ and integrating from 0 to 1 gives
$$
 \sum_{i=1}^m \frac1i
 \le \sum_C \frac{\binom{a_C}{r_C}}{r_C\binom{a_C+b_C}{r_C}}.
$$
The left side uses a finite geometric sum. On the right the integral
of $p^{r-1}(1-p)^{a+b-r}$ is
$1/(r\binom{a+b}{r})$ by integration by parts. This bound discounts
cycles whose matching chords obstruct contraction. The union bound
does not certify pointwise coverage, since witness events may overlap.
