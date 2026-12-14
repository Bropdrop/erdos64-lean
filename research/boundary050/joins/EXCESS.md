# A linear obstruction on a five-edge-connected quotient

Let $Q$ be simple cubic and 3-connected with only trivial three-edge
cuts. Fix **any** spanning 2-factor hitting every cut of size four.
[Such a factor exists](ALL.md). Take a set $U$ of $m$ sites with
$b$ outgoing edges. Retain the factor cycles wholly in $U$ and
contract each to one vertex. If any sites of $Q$ remain, put
**all** of them in one further group $z$. Keep parallel links and
drop loops. Call the resulting multigraph $H$. Every group is a union
of whole factor cycles. Thus **every nontrivial cut of $H$ has size
at least five**. It lifts with the same size, has no factor edge
and has at least three sites on each side.

## A finite routing test with no bound on the cycle sizes

Suppose $H$ has at least two vertices. For a spanning union $B$ of
two edge-disjoint spanning trees charge
$$
                  E(B)=\sum_{v\ne z}(d_B(v)-5)_+ .
$$
Omit references to $z$ if absent, with $d_H(z)=0$ in bounds. Such
tree pairs exist by the tree packing theorem since a partition
into $q\ge2$ parts has at least $5q/2$ crossing edges.

There are at most $1+d_H(z)+6E(B)$ vertex-disjoint simple paths
in $Q[U]$ meeting at least $|V(H)|-1-E(B)$ of the retained cycles.
Indeed keep the first tree and correct its parity using edges of
the second, by selecting the edges cutting off an odd number of
odd sites. The result is connected and even. At every vertex other
than $z$ with $d_B\le5$ the selected degree is two or four. In an
Euler circuit replace visits at each such vertex by disjoint paths
along its original factor cycle. For four incidences there are
two ways to pair consecutive ends in cyclic order. At most one
agrees with the pairing of the outside segments, so one can keep
a single circuit. Process one vertex at a time, allowing reversals.
No chord of the factor cycle is needed.

Open at all visits to $z$ and the vertices over budget, keeping
the other vertices expanded. The latter exceptional vertices number
at most $E(B)$ and have total tree degree at most $6E(B)$. Discard
empty segments. When there are no openings break the resulting
simple cycle at one edge. Each retained path is simple, since
incidences have different endpoints in each factor cycle by
cubicity, and visits used disjoint paths. This proves the test.
It counts actual vertices visited. No length is assigned to a
contracted step.

## A simultaneous cut and degree inequality

For $S\subseteq V(H)$ write $s=|S|$, $a=e_H(S)$ for the number of
internal edges and $D=\sum_{v\in S}d_H(v)$. For a partition of
$V(H)-S$ into $q$ nonempty parts let $p$ count edges **between**
those parts, excluding edges to $S$. Put $\tau=\min_B E(B)$.

**Theorem.** If $\tau>0$, some nonempty $S$ of retained vertices of degree at least six in
$H$ and some
such partition satisfy
$$
  2q-p \ \ge\ s+4+\tau+(2s-2-a)_+ ,                         \tag{1}
$$
$$
  D\ \ge\ \tfrac{13}{2}s+6+\tfrac52\tau
               +\tfrac12(2s-2-a)_+ +2(a-2s+2)_+ .           \tag{2}
$$
Thus (1) with a small additive allowance is also a sufficient
test for low-cost routing. If $\tau=0$ and $z$ is absent, we get
one actual simple cycle meeting every factor cycle.

Use [Hasanvand, *Packing spanning partition-connected subgraphs
with small degrees*, Theorem 3.1](https://arxiv.org/pdf/1806.00135)
with $\ell$ equal to two on nonempty sets and zero on the empty
set. This is intersecting supermodular and element-subadditive.
The $\ell$-partition-connected graphs are exactly those with
two disjoint spanning trees by Nash-Williams and Tutte. Minimal
spanning ones are unions of two such trees. Set the target degree
to five on retained vertices of degree at least six and to
$d_H(v)+1$ elsewhere, including at $z$. This leaves $E(B)$ unchanged.

For a minimizing $B$, that theorem gives $S$ containing every
overloaded vertex and consisting of vertices of tree-union degree
at least their target. Thus $S$ consists only of retained vertices
of degree at least six in $H$. Moreover the
maximum of $2q-p$ on $H-S$ is the same as on $B-S$. For $B-S$
singletons maximize it since a set of $j$ vertices induces at most
$2(j-1)$ edges. Its value is
$$
 \begin{aligned}
 2(|V(H)|-s)-|E(B-S)|
 &=2-2s+\sum_{v\in S} d_B(v)-e_B(S)\\
 &=3s+2+\tau-e_B(S).
 \end{aligned}
$$
Use $e_B(S)\le\min(a,2s-2)$ and a maximizing partition for
$H-S$ to obtain (1). The right side is positive, so $q>0$.
Summing boundaries of the parts and using $p\ge0$ gives
$$
 D-2a\ge 5q-2p=q+2(2q-p)\ge \tfrac52(2q-p).
$$
Substitution, separating $a\le 2s-2$ and $a\ge 2s-2$, yields (2).

## Consequences at the four-edge boundary

Now suppose $m\to\infty$, $b=o(m)$ and the expansion on $U$ has
no dyadic cycle, with any of the seven assignments. By [the path
bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage),
the portions in $U$ of cycles leaving $U$ cover $o(m)$ sites,
since they form at most $b$ disjoint paths. Hence $d_H(z)=o(m)$.
Opening any $o(m)$ retained cycles at one edge shows that they
too cover $o(m)$ sites and have total degree $o(m)$ in $H$.
Consequently $|V(H)|=\Omega(m)$.

The finite routing test forces $\tau=\Omega(m)$, since along
any subsequence with $\tau=o(m)$ it would contradict the same
path bound. This holds **uniformly over the choice of factor**.
Now (2) forces $s=\Omega(m)$ and a positive linear number of
cycles in $S$ with at least seven links to other groups. Indeed
any sublinear collection contributes only sublinear total degree.
We may insist these cycles have bounded order, by discarding
the cycles above a sufficiently large fixed constant.

Furthermore $q=\Omega(m)$ and the sum over the $q$ parts of
four minus their numbers of links to other parts outside $S$
is $4q-2p\ge2s+8+2\tau$. Therefore linearly many parts have
at most three such links. Each of them has at least two links
to $S$ by the cut bound. All but one avoid $z$, and we may
retain linearly many containing only boundedly many original
sites in total **per part**, since those sets are disjoint.
A maximizing partition has connected parts because otherwise
splitting a part increases $2q-p$. Each part thus represents
a connected union of cycles with actual links.

This is a necessary obstruction even to routing on a quotient
with no four-edge cut. Many cycles can have seven or more links,
and several low-degree parts can reach the same cycles of $S$.
The estimates alone do not contradict (1). A useful next step
would be to exploit the cyclic order of those attachments to
route through a positive fraction of the parts, permitting
more than two visits when their disjointness can be proved.
