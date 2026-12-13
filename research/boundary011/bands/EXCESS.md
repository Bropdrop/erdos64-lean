# A quantitative restriction on nearly cubic subgraphs

For a finite simple graph $F$ put
$$
 d(F)=\sum_v (3-\deg_F v)_+,\qquad e_+(F)=\sum_v(\deg_F v-3)_+.
$$
For an order bound $n\ge4$ use the [density parameters](../DENSITY.md)
$h,K,D,\varepsilon$ and the cutoff
$$
 L_0=10^5 K\bigl(2\lceil\log_2(4D)\rceil+1\bigr).
$$
Fix any integer $r\ge e^{160}$. Neither $r$ nor $L_0$ need be at
most $n$. Set
$$
       \tau=\frac{2^{-18}}{20}\,
                \min\!\left\{1,\left(\frac{\ln r}{\ln L_0}\right)^2\right\}.
$$

**Theorem.** Suppose a graph has no simple cycle of length $2^k$
for $k\ge2$. Every nonempty subgraph $F$ of order $N\le n$ with
no cycle shorter than $r$ satisfies the following restriction.
If $F$ is subcubic, then
$$
              \frac{d(F)}{N}+\frac{6000}{r}>\tau .                 \tag{1}
$$
Without any upper degree bound we have
$$
           \frac{d(F)+e_+(F)}{N}+\frac{6000}{r}>\tau .             \tag{2}
$$
Thus a graph of minimum degree three and girth at least $r$ has a
dyadic cycle whenever its mean excess degree above three is at most
$\tau-6000/r$. This condition is useful only when the right hand
side is nonnegative. An exceptional vertex of degree two costs one
more unit in the numerator.

The subgraphs can be chosen after seeing the graph. In particular
for a graph of order $N\le n$ and girth at least $r$, let $b_3$
be the maximum number of edges one can retain with at most three
incidences at any vertex (a maximum cardinality $3$-matching).
A dyadic-free graph must have
$$
             3-2b_3/N+6000/r>\tau ,
$$
by (1) on a spanning subgraph attaining the maximum. This can
be a stronger test than (2) if the excess degrees can be removed
together. The theorem is a written consequence of the weighted
argument, with no regularity assumption on the ambient graph.

## Proof for subcubic graphs

Assume $F$ is subcubic and put $d=d(F)$. We may suppose
$d<2^{-18}N$, since otherwise (1) holds outright. Delete vertices
of current degree zero or one until the remaining graph $C$ has
minimum degree at least two. Each deletion reduces the deficit
by at least one, even accounting for the loss at a possible neighbor.
Thus $|C|\ge N-d>0$ and $d(C)\le d$. All degrees of $C$ are two
or three. Every original cycle survives this pruning.

Remove shortest cycles in $C$ greedily. Write $A(L)$ for the number
of covered vertices through length $L$ and put $W=A(L_0)$. We
first verify
$$
                         W\ge2^{-18}N .                              \tag{3}
$$
Let $U$ be the vertices left in $C$ at this cutoff and put
$\rho=2^{-16}$. If $U$ is nonempty, $d(C[U])>\rho|U|$. Indeed
otherwise, when $|U|\ge h$, the [density theorem](../DENSITY.md)
applied with the order bound $n$ gives a set $X\subseteq U$ of
order at most $4D$ with more than $(1+\varepsilon)|X|$ edges.
When $|U|<h$ the same assertion holds with $X=U$ by the degree sum.
Choosing a minimal such set and applying the
[chain and ball argument](../../boundary010/heptagon/ANCHORS.md#why-every-set-disjoint-from-the-cycles-loses-degree)
produces a cycle of length at most $L_0$ inside $U$, a contradiction.
This reasoning uses the actual deficit *of the remainder*.

On the other hand $d(C[U])\le d+W$ because every packed vertex has
at most one edge to $U$. Consequently
$$
 W\ge\frac{\rho|C|-d}{1+\rho}
   \ge\frac{\rho N}{1+\rho}-d\ge2^{-18}N ,
$$
also when $U$ is empty. This proves (3) and in particular $r\le L_0$.

## Paying for missing departures

Run the [weighted recurrence](WEIGHTED.md#consecutive-bands) on $C$,
starting at $m_0=r$. The packing has no vertices below that threshold.
At a band $[m,H]$ with earlier mass $A$ and band mass $B$, the
[flow lower bound](../scales/FLOW.md#symmetric-weights) becomes
$$
                  B-d-A-3N/p .
$$
Indeed there are at most $d$ missing departures in total.
Every internal vertex of degree two has exactly one forward choice,
so the directed-edge induction, reversal symmetry and simplicity
arguments all hold with arbitrarily many such vertices. The total
weighted step count remains at most $3N$. There is still at most one
possible incoming edge at an earlier corner and at most one outgoing
edge at a band corner. All spacing and intersection bounds are
unchanged.

Writing $A_i=A(m_i-1)$, failure of the weighted criterion therefore
gives
$$
    A_{i+1}<q_{i+1}A_i+(q_{i+1}-1)(d+3N/p_i)
$$
with the same $q_j=4+3/(10j^2-1)$. Use $p_i\ge r/2000$ and shift
by $d+6000N/r$. For the least $s$ with $m_s>L_0$, the estimates
in [the recurrence proof](WEIGHTED.md) give
$$
 \begin{aligned}
 W &\le A_s < e^{1/6}4^s(d+6000N/r)\\
   &<20\left(\frac{\ln L_0}{\ln r}\right)^2(d+6000N/r).
 \end{aligned}
$$
Here $4^s\le16(\ln L_0/\ln r)^2$ and $16e^{1/6}<20$.
Combining with (3) proves (1).

## Removing excess incidences

For general $F$ delete an edge at a vertex of current degree greater
than three until no such vertex remains. At every step $e_+$ drops
by at least one and $d$ increases by at most one, since only the
other endpoint can acquire a deficit. This gives a spanning subgraph
of maximum degree three and deficit at most $d(F)+e_+(F)$, with no
new cycles of any length. Applying (1) proves (2).
