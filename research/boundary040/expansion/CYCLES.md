# A short peripheral cycle avoiding many flags

Put
$$
 D=\exp(10^{-6}\sqrt{\log n}),\qquad L=\lfloor D^{1/4}\rfloor .
$$
Let $J$ be a finite simple 3-connected graph of order $N$
with $n/D^2\le N\le n$, vertex expansion at least $1/(128D)$
and treewidth at least $n/D^{1/10}$. Suppose at most
$n/D^{3/5}$ vertices of $J$ are flagged.

**Lemma.** For sufficiently large $n$, there is an induced
cycle $Y$ in $J$ of length at most $D^2$, avoiding all flags,
such that $J-V(Y)$ is connected. Every vertex of $Y$ has a
neighbor in $J-V(Y)$.

This version of the [torso cycle argument](TORSO.md) uses
the treewidth hypothesis to avoid charging a large connected
neighborhood for every flag. All logs are natural. We use
$D^a=n^{o(1)}$ and $\log n=o(D^a)$ for any fixed $a>0$.

## A forest after a small deletion

In any simple graph on at most $n$ vertices with no cycle
of length at most $L$, deleting at most
$$
                       8n\log n/L                             \tag{1}
$$
vertices leaves a forest. In the current remaining graph
choose any vertex and let $B_i$ be the closed ball of radius
$i$ about it. Put $r=\lfloor(L-1)/2\rfloor$. For some
$0\le i<r$,
$$
       |B_{i+1}|\le n^{1/r}|B_i|,
$$
since otherwise multiplication gives $|B_r|>n$. The graph
induced on $B_i$ is a tree. Any edge outside a breadth-first
tree there would complete a simple cycle of length at most
$2i+1\le L$. Delete the shell $B_{i+1}\setminus B_i$ and
set aside $B_i$. It has no edges to vertices still under
consideration. Repeat until nothing remains. The set-aside
trees are pairwise disjoint, and their union after all shell
deletions is a forest. Since
$$
                 n^{1/r}-1\le 2\log n/r\le8\log n/L
$$
for sufficiently large $n$, the total shell cost satisfies (1).

## Short cycles and the components they separate

Take any inclusion-maximal family of vertex-disjoint cycles
of length at most $L$ in $J$. For each member $C$, let $R_C$
be the unique component of $J-V(C)$ of order exceeding $N/2$.
It exists by [expansion after deletion](README.md#deletion-and-regrowth).
Indeed $L=o(N/(128D))$, and if there were no such component,
a union of components of size between $N/4$ and $N/2$ would
have only $L$ or fewer outside neighbors. Expansion on the
union of all smaller components gives
$$
          A_C=V(J)\setminus V(R_C),\qquad
          |A_C|\le (1+128D)L\le D^2 .                         \tag{2}
$$
Each $A_C$ is connected, since every component other than
$R_C$ after deletion of $C$ touches $C$.

As in the [cut-vertex argument](PENDANT.md#disjoint-witnesses-for-the-outermost-cuts),
these sets may nest. For distinct members $C,C'$, the whole
cycle $C'$ lies in $R_C$ or in a small component of $J-V(C)$.
In the latter case $R_C$ and $C$ survive together in a connected
subgraph of $J-V(C')$ with more than $N/2$ vertices, so
$A_{C'}\subseteq A_C\setminus V(C)$. If each cycle lies in
the other's large component, then $A_C$ avoids $C'$ and is
connected to $C$ within itself, hence lies in $R_{C'}$.
Thus the inclusion-maximal $A_C$ are disjoint, and their
union contains every cycle in our family.

Suppose each maximal $A_C$ contains a flag. Delete just the
cycles defining those maximal sets, costing at most
$nL/D^{3/5}$ vertices. The remaining part of each maximal
set has no edge to its outside and has order at most $D^2$.
The graph outside the union of the maximal sets has no
cycle of length at most $L$, since such a cycle could have
been added to the family. This also covers the case of an
empty family. Apply (1) to that graph. We have deleted at most
$$
                        nL/D^{3/5}+8n\log n/L
$$
vertices altogether, leaving components of order at most $D^2$
and a forest. This gives
$$
        \operatorname{tw}(J)+1\le
                nL/D^{3/5}+8n\log n/L+D^2
                       =o(n/D^{1/10}).
$$
Indeed each small component fits in one bag and a forest
admits bags of size at most two, by rooting each tree and
using each vertex with its parent if present. Join these
decompositions into a tree and put the deleted vertices
in every bag, using one bag if the remainder is empty.
This contradicts the treewidth hypothesis.

## The peripheral cycle

Take a maximal $A_C$ free of flags. Among the cycles in
$J[A_C]$, choose $Y$ maximizing the order of the component
$R$ of $J-V(Y)$ containing $R_C$, breaking ties by shortest
length. The cycle $C$ itself is a candidate. A chord would
allow shortening $Y$ without losing any vertex of $R$.

If a further component $B$ of $J-V(Y)$ existed, it would
lie in $A_C$ and touch at least three vertices of $Y$
by 3-connectivity. Choose a vertex of $Y$ adjacent to $R$
and two attachments of $B$ distinct from it. Replace the
arc between them containing the chosen vertex internally by
a path through $B$. The resulting simple cycle lies in
$J[A_C]$ and the chosen vertex now joins $R$, impossible.
Thus $J-V(Y)$ is connected. Since $Y$ is induced and $J$
has minimum degree at least three, every position has a
neighbor outside the cycle. Equation (2) gives the length bound.
