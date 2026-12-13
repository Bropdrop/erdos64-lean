# Two disjoint arms to arbitrary targets, without enlargement

Use the [selected graph](../../boundary041/powers/SELECTION.md)
$K$ of order $n$. Fix $\epsilon>0$. Let $X$ be any forbidden
set of size $o(n)$ and let $T$ be **any** set of at least
$\epsilon n$ vertices outside $X$. These need not be
neighbors of $X$.

**Theorem.** For sufficiently large $n$, there are
$\Omega_\epsilon(n)$ vertex-disjoint subgraphs of bounded
order in $K-X$, each a simple even cycle and two disjoint
paths from distinct members of $T$ to distinct vertices of
the cycle. Each path meets the cycle only at its end. Either
or both paths may have length zero. Bounds on the orders
depend only on $\epsilon$. Neither enlargement of $X$ nor
passage to a subsequence is needed.

When $T$ consists of neighbors of $X$, appending one
edge at each target yields two choices of paths with ends
in $X$ or two cycles through one vertex of $X$. Their
interiors are disjoint **between** different subgraphs.
The two lengths within one subgraph can coincide when
the contacts are antipodal.

## Charging all cut positions at once

Let $C$ be the constant of (1) of the
[three-arm estimate](THREE.md#a-general-bound-for-an-arbitrary-decomposition).
Choose a sufficiently large fixed integer $s$ and take the
[recursive separation](../../boundary041/recursive/README.md)
as in that estimate. Enlarge its deletion set by $X$, all
of $\Sigma$ from the selection, and if necessary enough
vertices for a total of at least four. Call the result $Y$.
We have
$$
 |Y|\le n/D_s^{1/10}+|X|+10,\qquad
 D_s=\exp(10^{-6}\sqrt{\log s}).
$$
The components of $G=K-Y$ all have at most $s$ vertices.
Put $T'=T-Y$.

Take the maximal nonempty connected vertex sets in $G$
avoiding $T'$ and having at most one external neighbor
in $G$. They are disjoint as in the three-arm proof. Let
$A$ consist of all the vertices serving as unique external
neighbors of these sets. Sets without external neighbors
contribute none. We have
$$
                  |A|\le 2|Y|\lfloor\log_2(s+2)\rfloor .      \tag{1}
$$

Indeed for each $v\in A$ take one corresponding set $U_v$.
It is a component of $K-(Y\cup\{v\})$ with an edge to $v$.
Apply the [arbitrary-set power-path conclusion](../../boundary041/powers/SELECTION.md#an-arbitrary-set-of-deleted-vertices)
using $v$ as the private position. This supplies a simple
path of length $2^j$, $j\ge1$, between distinct members
of $Y$ with interior in $U_v\cup\{v\}$. The length is
at most $s+2$. The sets $U_v\cup\{v\}$ are disjoint
for different $v$. To check this, suppose $v\in U_w$
with $w\ne v$. Then $U_v$ and $U_w$ are adjacent, and
their union avoids $T'$ and has at most one external
neighbor (only $w$ is possible). This contradicts maximality.
The equal-power count of at most $2|Y|$ paths per length
proves (1). This argument charges positions directly.
Bounding their number by all vertices of the attached
pieces would introduce an unnecessary factor $s$.

## Using the surviving even cycles

Let $q$ count the components of $G$ containing one of
the indicated configurations. Keep the other components,
removing the maximal sets and the vertices of $A$. The
remaining set $U$ induces no even cycle. Otherwise Menger
joins $T'$ to one such cycle by two vertex-disjoint paths.
Indeed deletion of at most one vertex leaves a cycle vertex,
and if its component misses $T'$ then this component was
contained in a removed maximal set. This also treats
separators meeting the cycle or the targets. Trimming
the paths gives a configuration in a component assumed
to have none.

Every vertex of $U$ has degree at least three in $K$ and
all its external neighbors lie in $Y\cup A$. Hence
$|U|\le C(|Y|+|A|)$. Since the maximal sets miss $T'$,
$$
  \epsilon n \le |T|\le qs+(C+1)|Y|
                              (1+2\lfloor\log_2(s+2)\rfloor).
$$
Take $s$ large enough for the contribution from
$n/D_s^{1/10}$ to be below $\epsilon n/4$, possible since
$D_s^{1/10}$ eventually outgrows $\log s$. For sufficiently
large $n$ the rest of the error is at most $\epsilon n/4$.
Thus $q\ge\epsilon n/(2s)$, as required.
