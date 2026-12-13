# Simple circuits of large maximum length

We now allow multiple common pentagons in the [switching theorem](README.md).
Retain the hypothesis that each paired circuit visits distinct
pentagons. Assume the maximum circuit length $s$ is at least nine.
We prove the dyadic conclusion. The [small case](SMALL.md) treats
$s\le8$.

Assume failure. The intersection multigraph $K$ has no loops and
the [two-contact theorem](DOUBLE.md) bounds each edge multiplicity
by two. Each doubled edge joins even degrees with sum 10 modulo
16. Hence the simple graph of doubled edges is bipartite, partitioned
by whether the half-degree is odd.

For a connected set of $r$ vertices of $K$ with degree sum $N$ and
$e$ internal edges counted with multiplicity, the
[switching formula](REPEATS.md#counting-internal-pentagons) realizes
$$
              3N+r-1+3k,\qquad 0\le k\le N-2e.               \tag{1}
$$
Here the possible second edge between two circuits is counted
in $e$, even when the first is used for a switch.

## A common range

Use a center of degree $s$. For a neighbor of degree $u$ put $t=s+u$.
Let $4^a$ be the largest power of four strictly below $3t+1$ and
$L=(4^a-1)/3$. For this pair, $6(t-e)+1$ must be below $4^{a+1}$,
by (1) and its residue. So $L+1\le t\le2L+e$. If $e=2$ we cannot
have $t=2L+2$, since $L\ge5$ is 5 modulo 16 and $t$ would have
to be 10 modulo 16. Hence
$$
                       L+1\le s+u\le2L+1.                    \tag{2}
$$
Use the $L$ from the smallest sum. Since $s+3\le2L+1$, the largest
sum is at most $2s\le4L-4$, below the next possible range. Thus
(2) holds throughout with the same $L$. The assumption $s\ge9$
forces $L\ge21$.

For the center and any two distinct neighbors the number of
internal edges is at most five, since the doubled edges are
bipartite. The degree sum $N\ge L+4$ is at least $L+e$.
Indeed if $e=5$ then two edges are doubled and all three degrees
are even, so the last neighbor adds at least four to a pair sum.
If $N\le2L$, (1) gives $6L+2=2\cdot4^a$. Therefore
$$
                  s+u+v\ge2L+1                              \tag{3}
$$
for any two neighbors, giving $3s\ge2L+1$. In particular there
are $n\ge\lceil s/2\rceil\ge8$ distinct neighbors.

## Averaging the internal edge count

Choose $j$ distinct neighbors uniformly, always including the center
as well. Write $u_i$ for the degree of neighbor $i$, $m_i$ for its
multiplicity at the center, and $g_i=u_i-m_i\ge2$. In fact $m_i=2$
requires $u_i$ even, hence at least four. With $S$ the random
neighbor set, the expected number of edges internal to $S$ is at most
$$
              \frac{j-1}{2(n-1)}\,\mathbb E\sum_{i\in S}g_i.
$$
Conditional on choosing $i$, each other neighbor has probability
$(j-1)/(n-1)$ of selection. Count each internal edge twice. Subtract
also the spokes of the center to obtain
$$
  \mathbb E(N-e)\ge s+\left(1-\frac{j-1}{2(n-1)}\right)
                                 \mathbb E\sum_{i\in S}g_i.   \tag{4}
$$

## Four neighbors

The objective for $r=5$ is $N-e\ge2L$ and $N\le4L$, which gives
$12L+4=4^{a+1}$ in (1). Put $w=2L-s$. If $w\le12$, then every
neighbor has degree at most $w+1$, so $N\le2L+3w+4\le4L$ for
every selection. Also $s\ge30$, so $n\ge15$.
By applying (3) twice, every choice of four neighbors satisfies
$$
                 \sum_{i\in S}g_i\ge\max(8,2w-6).
$$
Since $(7/8)\max(8,2w-6)\ge w$ and the factor in (4) exceeds
$7/8$, some selection hits the objective. This is impossible.

So $w\ge13$. Now $N\ge2L+w+2$ by two applications of (3).
The five vertices have at most $10+6=16$ internal edges, counting
at most six doubled edges by bipartiteness. When $w=13$, the
center has odd degree and at most four of the edges can be doubled.
Therefore $N-e\ge2L$ always. We deduce
$$
          N\ge4L+1\quad\text{for every four neighbors},
          \qquad s\le(4L+3)/3,                               \tag{5}
$$
where the second inequality follows from $N\le s+4(2L+1-s)$.

## Five neighbors

For $r=6$ the target is $N-e\ge4L+1$ and $N\le8L+1$, giving
$24L+8=2\cdot4^{a+1}$. By (2) and (3),
$$
           N\le10L+5-4s\le8L+1.
$$
Averaging (5) over the five ways to omit one neighbor yields
$$
                    N\ge(5(4L+1)-s)/4\ge14L/3+1.
$$
Since $e\le15+9=24$, this proves the result for $L\ge85$.

It remains to take $L=21$, with $15\le s\le29$. A doubled
neighbor must have $s+u=26$ or 42 by (2) and the residue condition.

* There can be at most one of sum 26. Even one requires $s\ge20$
  by (5), since $26+3s\ge85$. Two would give a five-set with
  $N\le s+2(26-s)+2s=52+s<85$. None is possible for $s>22$
  since $u\ge4$.
* Five doubled neighbors of sum 42 would have identical degrees
  $42-s$. None of their mutual edges can be doubled by the
  half-degree parity rule. Also $85\le s+4(42-s)$ gives
  $s\le27$, hence $s\le26$ by evenness. The six-set has
  $N=210-4s\ge106$ and $e\le10+10=20$, sufficient.

Thus $n\ge s-b_s$, where $b_s$ is zero for odd $s$ or $s<20$,
one for 20, five for 22, and four for the larger even values.
The expected sum of the five multiplicities is $5s/n$. Using
(4) gives
$$
        \mathbb E(N-e)\ge s+\left(1-\frac{2}{n-1}\right)
               \left(\frac{5(85-s)}4-\frac{5s}{n}\right)>85 .
$$
For clarity, the product on the right increases with $n$, both
factors being positive. At $n=s-b_s$ the floors of the entire
right side starting with $s+$, in order for $s=15,\ldots,29$, are
$$
        85,86,87,87,87,87,88,85,88,86,89,87,89,87,89.
$$
Only the weak bound 85 is needed. These small rational comparisons
are also in [check.py](check.py). Some five neighbors now suffice,
which is the last contradiction.
