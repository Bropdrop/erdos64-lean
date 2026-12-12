# How many simultaneous cut choices are available?

This is a written theorem, independent of the finite searches. It does
not assume a graph is cubic, has high girth, or avoids any cycle length.

Let $G$ be connected and simple of order $n\ge8$ and minimum degree at
least three. Write $H$ for the vertices of degree at least four and
$s=|N[H]|$ for their number together with all their neighbors, without
multiplicity. Put
$$
 L=2\left(1+\left\lfloor\frac43\log_2 n\right\rfloor\right).
$$

**Packing theorem.** For any positive integer $j$ satisfying
$$
  10s+22L(j-1)\le 47n/252
$$
there are $j$ nonempty matching cuts with **pairwise disjoint endpoint
sets**. In particular $s\le n/54$ suffices to get started. The maximum
degree is unrestricted. Every union of these cuts is a matching and is
itself a cut by taking symmetric difference of the sides.

In a smallest counterexample this gives $j$ different rows of even cycles
by [the simultaneous theorem](../../Erdos64/Contraction.lean), one
realizable for each number of selected cuts. The forced even cycles need
not all have the same length. A shortage of rows on **any** collection of
selection sizes yields one union defeating **every** witness by
[the escape theorem](../../Erdos64/SimultaneousCuts.lean). The packing
bound by itself does not establish such a shortage.

## Protecting previous choices

Start with the vertices of $N[H]$ colored red. For each previous cut
also color red everything at distance at most two from its blue side.
The construction below chooses a blue side of size $\ell+a$, starting
with a cycle of length $\ell\le L$ and adding $a$ vertices, leaving
boundary size $b\le\ell-a$. All its vertices and all their neighbors
are cubic. Its closed radius-two neighborhood therefore has size at
most $\ell+a+3b\le4L$. Only the vertices at distance exactly two,
at most $2b$, can have a neighbor outside that neighborhood.

Thus the initial red set has size $A\le s+4L(j-1)$. Every high vertex
has all its neighbors red. Each cubic red vertex has at least one red
neighbor, since each seed set has this property. At most
$B\le s+2L(j-1)$ cubic red vertices have only one. We first make the
red set stable, meaning every red vertex has at most one neighbor
outside it.

Suppose there are now $k>0$ deficient red vertices with just one red
neighbor. Grow simultaneous binary trees from them, always using the
two edges other than the edge back toward their parent. At the roots
exclude the sole red neighbor. All newly found vertices are cubic.
Stop at the first contact with a red vertex or a vertex previously
reached. In an undirected exploration process each outgoing edge once,
ignoring the tree edge to the parent. Without a collision through depth
$d=\lfloor\log_2(1+n/k)\rfloor$, the $k$ trees would use
$k(2^{d+1}-1)>n$ vertices. At a contact with red take the path back
to its root. At a collision take the two tree paths from the roots
to that collision, allowing a shared initial segment if the roots agree.
Color their vertices red. This costs at most $2d-1$ new vertices.
Every new vertex has at least two red neighbors, including at a fork,
and at least one root gains a new red neighbor. This also works for a
return to the starting root. Simplicity and the parent-edge exclusion
prevent a spurious two-step return.

The number of deficient vertices strictly decreases. Summing the
cost by depth levels, the final number of red vertices is at most
$$
\begin{aligned}
 A+\sum_{k=1}^{B}(2\lfloor\log_2(1+n/k)\rfloor-1)
 &\le A+9B+2\sum_{q\ge6}\frac n{2^q-1}\\
 &\le 10s+22L(j-1)+4n/63\le n/4.
\end{aligned}
$$
Indeed the first five levels cost at most $9B$ after the subtraction,
and level $q$ is reached by at most $n/(2^q-1)$ indices. For $q\ge6$
use $1/(2^q-1)\le (64/63)2^{-q}$.

## Finding a short cycle away from red

All vertices outside red are cubic in $G$. At most one edge per red
vertex leaves, so the remaining induced graph has average degree at
least $3-1/3=8/3$. Peel vertices of degree at most one. This does not
lower the average and leaves a nonempty graph with $m$ vertices of
degrees two and three. At least $2m/3$ have degree three.

Here is a short proof of the length estimate. Start with a uniformly
random directed edge and continue uniformly without immediate reversal.
The current directed edge stays uniform, since each permissible predecessor
of an edge with tail of degree $a$ contributes a factor $1/(a-1)$ and
there are $a-1$ of them. Hence the probability of encountering a cubic
head is at least $3/4$. For a walk of $r=L/2$ edges let $p$ denote
the probability of that particular walk. With $D$ the number of
directed edges, $1/p$ equals $D$ times two raised to the number of
cubic heads at the first $r-1$ steps. The number of such walks is
$\mathbb E(1/p)\ge D2^{3(r-1)/4}$ by convexity. This exceeds $m^2$,
since $D\ge 8m/3$, $2^{3(r-1)/4}\ge n/2^{3/4}$ and $n\ge m$.
If there were no cycle through length $2r$, each walk would be simple
and no two would have the same ordered endpoints. This proves the
required short-cycle bound.

## Closing the new side

Start blue at such a cycle and add any vertex outside blue with at least
two blue neighbors, until none is available. Red can never be added by
stability. Each new vertex is cubic and lowers the edge boundary by at
least one. The initial boundary is at most $\ell$, giving the claimed
size and boundary estimates. Every blue vertex sees at most one outside
neighbor, and conversely, so this is a matching cut if blue is proper.
It is proper whenever red is nonempty. Previous cut endpoints are at
distance at most one from the corresponding previous blue set, so all
their neighbors were protected red. No new cut edge can touch them.

For the first step with empty red, $G$ is cubic. One can instead start
with a shortest cycle, of length $g\le L$. Since $n\ge8$ we have
$n\ge2g$. For $g\le4$ this is immediate. For $g=2a+1\ge5$, a
breadth-first tree to radius $a$ has $1+3(2^a-1)\ge2g$ vertices by
girth. For $g=2a\ge6$ the two trees to depth $a-1$ rooted on opposite
ends of an edge, excluding that edge, have $2(2^a-1)\ge2g$ vertices.
Deleting the shortest cycle leaves at least $3n/2-2g\ge n-g$ edges
on $n-g$ vertices. There is a disjoint cycle, which can never enter
the blue closure since each of its vertices has two neighbors on it.
This handles the first step and completes the induction.
