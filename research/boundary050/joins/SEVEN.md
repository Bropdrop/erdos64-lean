# A dyadic bound allowing seven links per cycle

Let $Q$ be a finite simple 3-connected cubic graph with only
trivial three-edge cuts. Fix any 2-factor $F$ meeting every
four-edge cut, as in [Kaiser–Škrekovski](ALL.md). For each cycle
$C$ of $F$ let $d_C$ be the number of links to **other** cycles.
A chord contributes zero. Parallel links count separately.
A link is an actual edge of $Q$.

**Family.** Suppose $d_C\le7$ everywhere. Among cycles with
$d_C\ge6$, suppose that **each connected component** of the
link multigraph has at most one cycle, counting a parallel pair
as a cycle. Then for every region $U$ of $m$ sites with $b$
edges out,
$$
       m>C_0(1+b)\quad\Longrightarrow\quad
       \text{there is a simple dyadic cycle in the expansion on }U .
$$
Here $C_0$ is absolute and non-effective. As in [packet 049](../../boundary049/packing/README.md)
we permit all seven assignments, including all singletons. No
restriction is imposed on the lengths of the factor cycles or the
number of four-edge cuts. The condition asks for **one** such
factor in the carrier. Existence of a factor meeting the cuts
alone does not give the link condition.

## A quantitative version

For the retained cycles $C\subseteq U$ define
$$
\begin{aligned}
 P &= \sum_{C\subseteq U}(d_C-7)_+,\\
 R &= \max_S\big(e(S)-|S|-2|\{C\in S:d_C=6\}|\big).
\end{aligned}
$$
Here $S$ ranges over all subsets of the retained cycles with
$d_C\ge6$, including the empty set. The quantity $e(S)$ counts
links between distinct cycles of $S$. If the expansion on $U$
is dyadic-free, then
$$
                         m\le C_0(1+b+2P+R).                    \tag{1}
$$
In particular both penalties vanish for the indicated family.

Form [the quotient $H$](EXCESS.md), grouping the nonretained
cycles together as $z$ if necessary. The degrees at the retained
vertices are exactly $d_C$. Suppose $H$ has at least two vertices.
For the minimum two-tree excess $\tau$ of that proof, we have
$$
            \tau>0\quad\Longrightarrow\quad 5\tau+10\le2P+R.   \tag{2}
$$
Indeed its witness $S$ contains only retained vertices of degree
at least six. Using $a=e(S)$, $s=|S|$ and $s_6$ the number with
degree six, its partition satisfies
$$
      2q-p\ge 3s+2+\tau-a,\qquad
      \tfrac52(2q-p)\le D-2a,\qquad D\le7s-s_6+P .
$$
Combining yields $5\tau+10\le2P+a-s-2s_6$, as required.
In particular $2P+R\le14$ already gives $\tau=0$. For the whole
graph that yields a simple cycle meeting every factor cycle,
using at most two disjoint passages per cycle. A single factor
cycle is immediate.

If (1) failed for every constant, take dyadic-free instances with
$m\to\infty$ and $b+2P+R=o(m)$. Then the [excess theorem](EXCESS.md#consequences-at-the-four-edge-boundary)
gives $|V(H)|=\Omega(m)$ and $\tau=\Omega(m)$, contradicting (2).
This proves (1). This use of the path bound is essential. A long
cycle in $Q$ alone would give no power-of-two conclusion.
