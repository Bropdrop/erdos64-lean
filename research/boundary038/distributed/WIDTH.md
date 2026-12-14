# A treewidth bound for the graph of short routes

Take $B_w$, $P$, $a$, $n$ and $W_*$ as in the
[cut theorem](CUT.md), with $n=|V(P)|$ and $1\le w\le n^{1/8}$.
There are absolute constants $C,c'>0$ such that
$$
        \operatorname{tw}(B_w)+1
            \le C\Big(\sqrt{n\,a(W_*+1)}+
                            n^{1-c'/\log a}\Big).             \tag{1}
$$
This concerns all the routes simultaneously. In particular
$B_w$ includes the entire chord diagram, regardless of where the
chords end, how often they cross or how their spans compare.
If $P$ is Hamiltonian, $B_1=G$.

A tree decomposition consists of a tree of vertex sets (bags)
covering the vertices and edges, meaning that the ends of every
edge occur together in some bag, and such that the bags containing
each vertex form a connected subtree. Treewidth is the minimum
possible maximum bag size minus one. We prove the stronger assertion
that every induced subgraph on $s$ vertices has a decomposition
with bag size at most $24\sqrt{sZ}$, where
$$
       Z=\Big\lceil C_0\big(a(W_*+1)+n^{1-\beta/4}\big)\Big\rceil
$$
for a sufficiently large absolute $C_0$ and $\beta=c/\log a$
from the [ball bound](README.md), taken at most $1/2$.

Indeed fix any induced subgraph $F$ of $B_w$, and any interval
$X$ of $P$ which in the cycle case is a proper arc. On
$F-V(X)$ use the [ball decomposition](CUT.md#decomposing-the-complementary-graph)
with $r=\lceil\sqrt n\rceil$, using $n$ as the order bound
throughout. We delete a set $T$ of size $O(\sqrt n\log n)$.
For each surviving component $U$, its neighbors in $F$ on
$X$ number at most
$$
              Ca(W_*+1)+Cn^{1-\beta}(wr+1)^\beta .
$$
The same lifting works after passing to $F$, using the full
graph $G-V(X)$ for the distances. The sum of this upper bound
and $|T|$ is at most $Z$, since $wr=O(n^{5/8})$.

Use induction on $s$. If $s\le100Z$ take one bag. Otherwise
put $q=\lceil\sqrt{sZ}\rceil$. In linear order on $P$, take
$X$ from the first to the $q$-th vertex of $F$, including
both. This interval contains exactly $q$ of its vertices and
$q<s$. Apply the preceding decomposition.

* If every surviving component has order at most $2s/3$,
  remove the separator $T\cup(V(X)\cap V(F))$. Its size is
  at most $Z+q\le3\sqrt{sZ}$.
* Otherwise let $U$ be the component of order above $2s/3$.
  Take as separator just $T$ and the neighbors of $U$ in $F$
  on $X$. Its size is at most $Z$. The separation leaves at
  least $q-Z\ge q/2$ vertices on the side opposite $U$,
  since that many vertices remain in $X$. Hence every
  remaining component has order at most $s-q/2$.

In either case make the separator a bag. For each remaining
component take its decomposition by induction, add the separator
to all its bags, and attach one of those bags to the separator
bag. This gives a tree decomposition, since no edge joins two
different remaining components. In the first case the bag
size bound follows from $3+24\sqrt{2/3}\le24$. In the second,
$$
       \sqrt{sZ}-\sqrt{(s-q/2)Z}
               \ge q\sqrt Z/(4\sqrt s)\ge Z/4 ,
$$
which pays the separator cost. Taking $s=n$ proves (1) with
$c'=c/8$.

## Close pairs at polynomially growing cutoffs

Fix $\tau>0$. If $\operatorname{tw}(B_w)+1\ge\tau n$, there
are constants $\kappa_\tau,\eta_\tau>0$ such that at all
sufficiently large orders,
$$
                   W_*(a)\ge \eta_\tau n/a
           \quad\text{simultaneously for }5\le a\le n^{\kappa_\tau}.
$$
Here $a$ is integral. Indeed choose $0<\kappa_\tau<1/2$
with $C\exp(-c'/\kappa_\tau)\le\tau/2$ in (1), and absorb
the additive one into the lower bound. There are at least
$W_*(a)/8$ disjoint close pairs, by a maximal matching in
the graph on inactive positions at distance one or two.
Every vertex counted by $W_*(a)$ is a matched endpoint or
adjacent to one, and each matched edge covers at most eight
such vertices. Both ends of every pair lack **any** incident
bridge of span at most $a$.

This applies when $B_w$ has vertex expansion bounded below
by a positive constant $\xi$ on all sets of size at most $n/2$.
Indeed a tree decomposition has a bag whose deletion leaves
components of order at most $n/2$. Assign each vertex to
one bag containing it and move in the tree toward any branch
carrying more than half the assignments until none exists.
This stops since no move can reverse. The chosen bag separates
the branches by the connected-subtree condition. If the bag
has size below $n/4$, one can group remaining components
to form a set of size between $n/4$ and $n/2$, using one
component in this range or adding smaller ones until first
reaching $n/4$. Its external neighbors lie in the bag, so the
bag has size at least $\xi n/4$. Thus one may take
$\tau=\min(1,\xi)/4$.

Conversely $W_*=o(n)$ forces sublinear treewidth at fixed
$a$. Sublinear treewidth alone does not guarantee a dyadic
cycle.
