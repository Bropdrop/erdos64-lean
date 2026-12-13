# Combining adjacent power levels on a separator

Suppose $X$ has $n\ge2$ vertices and $M$ is a finite loopless
multigraph on $X$ with edge weights $2^i$, $1\le i\le L$,
where $L\ge1$. A cycle here is simple and may include a
digon on two parallel edges. Assume

* no cycle has total weight a power of two,
* every nonempty **ordinary simple graph** on at most $n$ vertices
  with minimum degree at least three has a simple cycle of length
  a power of two.

The second assumption is available in the
[smaller-order comparison](../../boundary039/pairs/PACKING.md#counting-private-positions).
There $X$ is a set of positions strictly smaller than the one-deficit
minimum, and each edge is an actual path between distinct positions
with interior disjoint from $X$ and from all other such interiors.
Thus a weighted cycle would lift to an actual simple cycle of that
length. In particular a digon lifts to a cycle of length at least four.

**Theorem.** The number $m$ of edges satisfies
$$
   m\le \min\left\{(2n-3)L,\
              \left(\frac{59}{30}L+\frac{13}{40}\right)n\right\}.
$$
In particular the second term can replace the old count of distinct
private positions whenever it is smaller. This is a written argument.
The linear dependence on $L$ cannot be removed using just these weighted
cycle and uniform projection tests, even for simple, highly connected
graphs, as shown below.

## A parity inequality for two consecutive levels

Let $G_i$ be the graph of edges of weight $2^i$. Parallel edges
at one level would give a forbidden digon, so $G_i$ is simple.
It is 2-degenerate, since a subgraph of minimum degree three would
have an ordinary dyadic cycle and multiplying by $2^i$ would give
a forbidden weight. Peeling gives $m_i=|E(G_i)|\le 2n-3$ and
a 3-coloring.

Fix consecutive levels $A=G_i$ and $H=G_{i+1}$. For $U\subseteq X$
write $e_H(U)$ for the number of edges induced by $U$ in $H$ and
$d_A(v,U)$ for the number of neighbors of $v$ in $U$ in $A$.
Write $d_A(v)=d_A(v,X)$ and use the same conventions for other
graphs. Put $r_+=\max(r,0)$ and $f(d)=\min(2,(d-1)_+)$.

For **every** $U$,
$$
     e_H(U)+\sum_{v\notin U} f(d_A(v,U))\le 2|U|.             \tag{1}
$$

Think of $U$ as columns. Use a row at each $v\notin U$ with at
least two neighbors in $U$ in $A$, keeping up to three of those
incidences (exactly three when possible). Introduce a binary variable
for each retained incidence and for each $H$-edge in $U$. Such an
edge is incident with two columns. Over $\mathbb F_2$ take the product
of one factor per column and one per row, respectively
$$
          1+\sum x+\sum_{x<y}xy,\qquad 1+\sum x,
$$
where each factor sees only its incident variables and $<$ is any
fixed ordering. A nonzero value requires column degrees zero or
at least three, since degrees one and two give zero. Row degrees
must be zero or two.

A nonempty selection giving value one therefore projects to a
nonempty graph of minimum degree at least three on the active
columns. Each used row represents one edge by a two-step path
of weight $2^{i+1}$, alongside the direct edges of the same
weight. Two projected parallel edges would form a forbidden
cycle since distinct rows have distinct centers outside $U$.
Thus the projection is simple. Applying the ordinary smaller-order
assumption to it and expanding the selected rows gives the same
contradiction for a longer cycle.

Consequently only the all-zero assignment contributes to the
sum of this product over the Boolean cube. Its sum equals one.
If there were more variables than $2|U|$ plus the number of rows,
every expanded monomial would omit a variable, summing to zero by
pairing the two values at that variable. This proves (1), since a
row uses $f(d_A(v,U))+1$ variables. The proof needs only that
one-level and these mixed uniform projections are simple and
2-degenerate.

## Controlling losses between levels

For a level graph $B$ put
$$
 D_B=2n-|E(B)|,\qquad Q_B=\sum_{v\in X}(2-d_B(v))_+ .
$$
With $W=\{v:d_B(v)\le2\}$ the bound on $e_B(X\setminus W)$ gives
$$
                   Q_B+ e_B(W)\le D_B.                       \tag{2}
$$
Indeed the induced edge count on the complement is
$|E(B)|-\sum_{v\in W}d_B(v)+e_B(W)$.

Put $T(a)=2+f(a)$ and $h(v)=(T(d_A(v))-d_H(v))_+$.
For every independent set $S$ of $A$ on which $h$ is positive,
apply (1) to $U=X\setminus S$. Each row sees all its neighbors.
This gives
$$
       \sum_{v\in S}h(v)+e_H(S)\le D_H,\qquad
       \sum_{v\in X}h(v)\le 3D_H,                            \tag{3}
$$
the second by restricting each of the three color classes of $A$
to positive $h$. Also, for
$Z=\{v:d_A(v)=2,\ d_H(v)\le2\}$, we have
$$
                     |Z|\le D_H+D_A-Q_A.                    \tag{4}
$$
Every such vertex has $h\ge1$. Deleting at most one vertex per
induced $A$-edge in $Z$ makes this set independent. Apply (3) to
what remains and (2) to the deleted count.

Now include each column in $U$ independently with probability
$p=5/7$. Write $g(d)=p^{-2}\mathbb E f(\mathrm{Bin}(d,p))$.
This is nondecreasing, with values $0,0,1,3-p,6-4p$ for
$d=0,1,2,3,4$ by the binomial formula. The expectation in (1) is
$$
       p^2(2n-D_H)+(1-p)p^2\sum_v g(d_A(v))\le 2pn .
$$
Set $F(d)=14(g(4)-g(d))_+$. Using $g(4)=22/7$ and
$14(g(4)-2/p)=24/5$ gives
$$
               \frac{24}{5}n\le49D_H+\sum_v F(d_A(v)).        \tag{5}
$$

The following potential $P$ obeys $P(a)=F(a)+P(T(a))$.

| $a$ | 0 | 1 | 2 | 3 | $\ge4$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $T(a)$ | 2 | 2 | 3 | 4 | 4 |
| $F(a)$ | 44 | 44 | 30 | 12 | 0 |
| $P(a)$ | 86 | 86 | 42 | 12 | 0 |

For $a=d_A(v)$ and $b=d_H(v)$ the table gives
$$
 P(b)-P(T(a))\le21 h(v)+23(2-b)_++9\mathbf1_{v\in Z}.         \tag{6}
$$
Indeed a descent from 4 to 3 costs 12, from 4 to 2 costs
$42=2\cdot21$, and from 3 to 2 alone costs $30=21+9$.
Descending further from 2 to 1 costs $44=21+23$ and 1 to 0
costs zero. An increase has nonpositive cost.

Define $\Phi_B=\sum_v P(d_B(v))$ and $\Psi_B=\Phi_B-9Q_B$.
By (3), (4), (6), and $Q_H\le D_H$,
$$
\begin{aligned}
 \sum_v F(d_A(v))
 &\le \Phi_A-\Phi_H+63D_H+23Q_H+9(D_H+D_A-Q_A)\\
 &\le \Psi_A-\Psi_H+86D_H+9D_A .
\end{aligned}
$$
Combining with (5) gives the consecutive-level estimate
$$
             \frac{24}{5}n\le135D_H+9D_A+\Psi_A-\Psi_H.       \tag{7}
$$
The table and (2) yield $0\le\Psi_B\le42n+35D_B$. Summing (7)
over all $L-1$ pairs, the missing coefficient $135D_{G_1}$ more
than absorbs the initial $35D_{G_1}$. Hence
$$
        \frac{24}{5}(L-1)n\le144\sum_i D_{G_i}+42n.
$$
This holds also at $L=1$. Substituting $\sum_i D_{G_i}=2nL-m$
proves the theorem.

## Sharp order for the projection tests

For $n\ge2L$, take the simple complete bipartite graph
$K_{L,n-L}$ with hubs $u_1,\ldots,u_L$ on the first side.
Every edge incident to $u_i$ has weight $2^i$. Every simple
cycle visits at least two distinct hubs, twice using an edge
at each, so its weight is a sum of distinct powers $2^{i+1}$
with at least two summands. This graph has $L(n-L)$ edges,
minimum degree $L$ and vertex connectivity $L$. Indeed deleting
fewer than $L$ vertices leaves both classes nonempty.

Even allowing all uniform projections of one power cost $2^j$
by simple paths with pairwise disjoint interiors avoiding
the projected vertices cannot break this construction. A path
of this weight either is a single edge at level $j$ or uses
$u_{j-1}$. Otherwise the total from all lower hubs, each
contributing at most twice its edge cost, would be at most
$2\sum_{i=1}^{j-2}2^i<2^j$. Absent indices contribute nothing.
Thus projected edges are covered by the two hubs $u_j,u_{j-1}$
when those are available as projected vertices. If $u_{j-1}$
is interior to a path, there is at most one edge outside the
star at $u_j$, so again at most two vertices cover the edges.
Parallel projected edges are impossible by the cycle test.
Every such projection is 2-degenerate.

For multigraphs one can also replace each edge of any tree on
$n$ vertices by $L$ parallel copies, one at each weight. The
only simple cycles are digons with unequal weights, giving
$(n-1)L$ edges.

These constructions concern weighted paths on a separator. Realizing
the costs by private subdivisions creates degree-two vertices. They
give no counterexample to the minimum-degree conjecture and need
not have the additional contacts of the real regions. In particular
the example does not assert the ordinary smaller-order hypothesis
at arbitrarily large orders. It satisfies the exact projection
properties used in the proof unconditionally.
