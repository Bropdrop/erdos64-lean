# Cut vertices and losses at an arbitrary boundary

Use the least-order graph $K=J-e$ of the
[private-contact reduction](../../boundary039/pairs/REDUCTION.md)
inside the hypothetical one-deficit minimum $B$. Let $F$ be
an induced subgraph of $K$ avoiding the two ends of $e$, and
write $N=|V(F)|$. Let $X$ be any set of $t\ge4$ vertices
in $V(K)\setminus V(F)$ containing every outside neighbor
of $F$ in $K$.
All other vertices outside $F$ may be ignored. In particular
$N$ need not be close to $|K|$.

Suppose $F$ has vertex expansion at least $\beta$ with
$0<\beta\le1$ and $\beta N>8$. We prove two bounds.

* The cut vertices of $F$, together with all vertices on the
  small sides of their cuts, number at most
  $$
        (1+\lfloor 1/\beta\rfloor)(2t-3)
                  \lfloor\log_2(N+2)\rfloor .                 \tag{1}
  $$
  A small side means any component after the cut other than
  the unique component larger than $N/2$.
* Call a vertex of $F$ a loss vertex if it has a neighbor in
  $X$. There is a set $W$ of at most $4(2t-3)$ vertices in
  $F$ containing every vertex with at least two neighbors in
  $X$ and meeting every two-edge path in $F$ whose ends are
  loss vertices. Outside $W$ every vertex has degree at least
  two **in $F$**, and each of degree two is a loss vertex.
  No two of these degree-two vertices have a common neighbor
  outside $W$ in $F$.

The bounds use the boundary size, with no maximum degree
assumption. For example, if $D=\exp(10^{-6}\sqrt{\log N})$,
$\beta=1/(64D)$ and $t\le N/D^{50}$, the union of the two
exceptional sets has order $O(N/D^{48})$ for sufficiently
large $N$, using $\log N\le D$.

## A deleted set in place of a path

The reduction works in the following form. Let $A$ be any
set of at least four vertices of $K$ and $v\in A$ a vertex
other than either end of $e$. Let $C$ be a component of
$K-A$ avoiding both ends of $e$ and having a neighbor at
$v$. There is a simple path of length $2^j$, $j\ge1$, between
distinct members of $A\setminus\{v\}$ with interior in
$C\cup\{v\}$. If just one edge goes from $C$ to $v$, the
interior can be required to lie in $C$.

Here are the details of replacing the host. Every edge at
$C$ in $J$ is present in $K$, and at least three distinct
vertices of $A$ touch $C$, since two deletions in $J$ cannot
isolate $C$ from the rest of $A$. In the
[forcing argument](../../boundary039/pairs/REDUCTION.md#forcing-or-descending)
use $A$ in place of the host vertex set, $v$ as its private
position and $A\setminus\{v\}$ as the contacts. The region
$U$ is $C$ for one incidence to $v$ and $C\cup\{v\}$ for
more. With at least three other incidences the same
[collapse theorem](../../../Erdos64/CollapseContacts.lean)
applies. With exactly two, equal inner ends already give
length two. Otherwise $U$ is entirely real because $C$ and $v$
avoid the completion terminals. This replaces
the use of an incident host edge to exclude the synthetic
vertex. The deficit argument still gives exactly three
distinct ports, since the region omits at least $|A|-1$
vertices and all other vertices of $C$ retain all incidences.
The [completion and exterior tree](../../boundary039/pairs/REDUCTION.md#the-new-completion-and-its-real-exterior)
use only the three ports, the full neighborhoods away from
them, and 3-connectivity of $J$. They give the same descent
if the path is absent, now to order at most $|K|-|A|+2$.
No order or adjacency on $A$ is required.

## Disjoint witnesses for the outermost cuts

The graph $F$ is connected by expansion. For a cut vertex
$v$, let $L_v$ be the component of $F-v$ larger than $N/2$.
Such a component exists, since otherwise a union of components
of order between $N/4$ and $N/2$ has at most one outside
neighbor. Take one component in that range or accumulate
smaller ones. The union of all components other than $L_v$
has at most $1/\beta$ vertices by expansion. Put
$$
                      A_v=V(F)\setminus V(L_v),
$$
including $v$ itself.

These sets can nest. If another cut vertex $w$ belongs to
$A_v$, then $L_v$ survives in $F-w$ and is still joined to
$v$. Thus $L_w$ contains $L_v$ and $v$, so $A_w$ is a
proper subset of $A_v$. If neither cut vertex belongs to
the other's set, the sets are disjoint. Otherwise a common
vertex can reach $v$ within $A_v$, avoiding $w$, and hence
belongs to $L_w$ since $v$ does. Consequently the
inclusion-maximal $A_v$ are pairwise disjoint and cover
the entire set to be counted.

For each such maximal set choose one small component $C$
of $F-v$. It has a neighbor at $v$. Since $F$ is induced
and all its outside neighbors belong to $X$, this $C$ is
a whole component of $K-(X\cup\{v\})$. Apply the deleted-set
argument to $A=X\cup\{v\}$. We obtain one simple path with
ends in $X$ and interior in $A_v$, of power length at most
$N+2$. The interiors are disjoint, including any cut vertices
actually used.

For each length there are at most $2t-3$ such paths by the
[equal-length test](../../boundary039/pairs/PACKING.md#counting-private-positions).
Indeed equal unordered ends would give a dyadic cycle. The
simple graph on $X$ of the end pairs has no nonempty subgraph
of minimum degree at least three, since it is smaller than $B$
and a forced dyadic cycle would lift by the common power factor
to a simple dyadic cycle in $K$. Peeling vertices of degree at
most two gives the bound. Summing over exponents and using
$|A_v|\le1+\lfloor1/\beta\rfloor$ proves (1).

## Two local losses

Each vertex in $F$ seeing two members of $X$ provides a two-edge
path between distinct members. Choose just one such path per vertex.
The same test bounds their number by $2t-3$. Next take a
maximal vertex-disjoint family of two-edge paths in $F$
between distinct loss vertices. Extend both ends to $X$.
Coincident ends there would give a four-cycle, so the resulting
paths have length four and distinct ends. Their interiors are
disjoint and avoid $X$. Again there are at most $2t-3$ paths.
Take $W$ to contain the first list of vertices and all three
vertices of each path in the second family. Maximality gives
the stated hitting property. Every vertex of $F$ has degree
at least three in $K$, so the remaining degree assertions
follow from the number of incidences lost to $X$.
