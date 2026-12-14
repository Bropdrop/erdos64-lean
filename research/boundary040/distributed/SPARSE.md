# Keeping expansion with few edges

Here is a self-contained auxiliary lemma to remove the edge
count condition from [the quantitative result](UPGRADE.md).
It uses matching averages and scalar projections in the spirit
of the cut-matching game. We use it as a tool, with no claim
of priority for graph sparsification.

**Lemma.** A simple graph $J$ of order $m\ge2$ and vertex
expansion at least $\alpha$, with $0<\alpha\le1$, has a
spanning subgraph of maximum degree at most
$$
               T=O(\alpha^{-2}\log^2(2m))
$$
and vertex expansion at least $1/(4T)$. Edges are selected
from $J$ itself. No contractions or routing through
intermediate vertices are needed.

## Choosing a matching for scalar differences

Put real values $y_i$ at the vertices, translated so that
zero is a median. Greedily choose a matching in order of
nonincreasing $|y_i-y_j|$ on edges. At each matched vertex
put $a_i$ equal to the chosen gap there and put $a_i=0$ at
every unmatched vertex. Every edge satisfies
$|y_i-y_j|\le a_i+a_j$ by the greedy rule.

For each $t\ge0$ the vertices with $y_i-a_i>t$ are at
most half the graph. They and all their external neighbors
satisfy $y_j+a_j>t$. By expansion and integration against
$2t\,dt$ this gives
$$
       (1+\alpha)\|(y-a)_+\|_2^2\le \|(y+a)_+\|_2^2 .
$$
The positive part is coordinatewise and is 1-Lipschitz.
Taking square roots and applying the triangle inequality
gives
$$
           \|y_+\|_2\le
          \frac{\sqrt{1+\alpha}+1}{\sqrt{1+\alpha}-1}
                     \|a\|_2\le (6/\alpha)\|a\|_2 .
$$
Apply this also to $-y$ with the same matching. As
$\sum_i a_i^2$ is twice the matching energy, and centering
at the mean only reduces squared norm from the median, we
obtain a matching $M$ with
$$
   \sum_{ij\in M}(y_i-y_j)^2\ge
            \frac{\alpha^2}{144}\sum_i(y_i-\bar y)^2.         \tag{1}
$$

## Mixing by averaging disjoint pairs

Start with one unit coordinate row vector at each vertex,
the rows of the identity matrix. At each step average the
two rows on each edge of a matching, assigning the average
to both ends. Write $v_i$ for the current row minus the
uniform row $(1/m,\ldots,1/m)$ and
$E=\sum_i\|v_i\|_2^2$. The mean of the $v_i$ stays zero.

For $E>0$ there exists a sign vector $g$ such that the
projections $y_i=\langle v_i,g\rangle$ satisfy
$$
   \sum_i y_i^2\ge E/2,\qquad
   (y_i-y_j)^2\le 20\log(2m)\|v_i-v_j\|_2^2
                                    \quad\text{for all }i,j.
$$
Indeed choose independent fair signs. For a fixed vector $v$
the scalar product has second moment $\|v\|_2^2$ and fourth
moment at most $3\|v\|_2^4$ by expansion of the powers. Thus
$Z=\sum_i y_i^2$ has expectation $E$ and second moment at
most $3E^2$ by Cauchy-Schwarz. The event $Z\ge E/2$ has
probability at least $1/12$ by Cauchy-Schwarz on that event.
Also
$\mathbb E\exp(u\langle v,g\rangle)\le\exp(u^2\|v\|_2^2/2)$
by $\cosh t\le\exp(t^2/2)$. Applying this bound for both
signs with $u=\sqrt{20\log(2m)}/\|v\|_2$ for nonzero $v$
gives failure probability at most $2(2m)^{-10}$ for each
difference. The union bound suffices.

Apply (1) to those projections. The decrease in $E$ on
averaging is exactly half the sum of squared vector
differences on the matching, hence at least
$\alpha^2 E/(11520\log(2m))$. Since the initial energy is
$m-1$, within $T=O(\alpha^{-2}\log^2(2m))$ steps we obtain
$E\le1/16$.

Take the union of these matchings. Its maximum degree is
at most $T$. For any set $S$ of at most $m/2$ vertices
track the mass in the coordinates indexed by $S$ in the
rows indexed by $S$. It starts at $|S|$. At the end it is
at most
$$
                     |S|^2/m+|S|\sqrt E\le 3|S|/4
$$
by Cauchy-Schwarz on the $|S|^2$ entries. In one step each
crossing matching edge moves at most one unit, since each
row is a probability vector. There are at most as many
crossing edges in one step as external neighbors of $S$
in the union. This proves the lemma.

## Application without degree or edge bounds

Use the [realization model](README.md) in a dyadic-free
graph with every even cycle of length $O(n)$, where $n$ is
the order of $Q$. Allow arbitrary costs. Assume the unmarked
vertices are singletons, the unmarked edges have unit length,
the marked regions are 2-connected and
$\operatorname{tw}(U)\le\log n$. Then for all sufficiently
large $n$,
$$
        \operatorname{tw}(Q)\le n/y,\qquad
                 y=\exp(10^{-8}\sqrt{\log n}).
$$
In particular **no bound** is needed on the number of marked
edges. Each requires its own alternative paths, disjoint in
their interiors from all other edges as before.

Otherwise, as in [the block step](UPGRADE.md#a-block-retaining-expansion),
the separator recursion yields a subgraph $J$ of order at
least $n/y^2$ and expansion at least $1/y^2$, this time
without any degree pruning. The lemma gives a spanning
subgraph of $J$ of maximum degree at most $y^5$ and
expansion at least $1/y^6$. Its centroid block $F$ as
in that step has order
$$
           N\ge n/(y^2(1+y^6))\ge n/y^9
$$
and expansion at least $1/y^7$. In particular it is
2-connected. It keeps the chosen marks and realizations
on all surviving vertices and edges.

Use the proof of [the two-interval argument](UPGRADE.md#two-separated-intervals-of-expensive-changes)
on this $F$ with $x=y^{10}$. To specify the substitutions,
$N\ge n/x^5$, $\Delta(F)\le x^2$ and expansion is at least
$1/x^3$ as required there. If at least $N/x^6$ heavy objects
remain at threshold $x^{1300}$, that argument produces a
simple even cycle of length at least
$(N/x^{1236}-1)x^{1300}/2$, exceeding the cap. Otherwise
delete fewer than $N/x^6$ vertices as there. The remaining
cost $x^{2600}$ is at most $e^{.05\sqrt{\log N}}$, and the
unmarked treewidth at most $\log n\le e^{.02\sqrt{\log N}}$.
The [width estimate](WIDTH.md) again contradicts expansion
of $F$. This uses only the proof on the block, which needs
no global edge count.
