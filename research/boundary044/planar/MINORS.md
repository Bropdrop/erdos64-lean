# Completions excluding one complete bipartite minor

Fix $t\ge3$ and $\epsilon>0$. There are integers $L,N$ and
a constant $\delta>0$ such that the following holds. Let $G$
be a finite simple graph of order $n\ge N$ obtained from a
3-connected $K_{3,t}$-minor-free graph $J$ by deleting at
most $\delta n$ edges. If disjoint simple paths of length at
least $L$ cover at least $\epsilon n$ vertices of $G$, then
$G$ contains a simple cycle of length $2^k$, $k\ge2$.

Degrees are unrestricted. The [planar proof](CORE.md)
additionally allows the **added** edges to violate planarity.
Here the minor restriction is on the completion itself.

## Splitting and edge counts

Otherwise take a violating sequence with $n,L\to\infty$ and
$o(n)$ deletions. Apply the [path theorem](../speed/HUBS.md).
The separator theorem of Alon, Seymour and Thomas,
[A separator theorem for nonplanar graphs](https://doi.org/10.1090/S0894-0347-1990-1065053-0),
JAMS **3** (1990), 801–808, gives a balanced separator of
order $O_t(\sqrt m)$ at order $m$ since these graphs exclude
$K_{t+3}$ as a minor. As in the [planar case](CORE.md#reducing-to-a-count-of-small-sides)
this gives uniform hyperfiniteness.

We will also use that every simple minor of $J$ has a vertex
ordering with at most $O_t(1)$ later neighbors per vertex.
For completeness a simple graph excluding $K_s$ as a minor
has at most $d_s n$ edges where $d_2=0$ and $d_s=2d_{s-1}+1$.
Induct on $s$. In an order-minimal violation, contracting
any edge and suppressing duplicates loses more than $d_s$
edges. Thus adjacent vertices have at least $d_s$ common
neighbors. The neighborhood of any nonisolated vertex has
minimum degree at least $d_s>2d_{s-1}$ and therefore has a
$K_{s-1}$ minor by induction. The vertex supplies the last
branch set, a contradiction. Repeated minimum-degree removal
proves the ordering assertion. Consequently there are also
$O_t(n)$ triangles, by counting at the earliest vertex.

## Counting small sides

After the degree truncation take $Y$ and $R=G-Y$ as in the
path theorem. As in the planar argument choose a maximal
collection of connected sets $U$ of order at most a fixed $b$
with at most one external neighbor in $R$, their closed
neighborhoods in $R$ pairwise disjoint. Discard the $o(n)$
members touching endpoints of missing edges. Each remaining
$U$ has at least three external neighbors in $J$ and at least
two in $Y$.

For a member with at least three such neighbors in $Y$ choose
one triple. Greedily process these members, recording one new
pair from its triple if possible, and otherwise setting the
member aside. The graph of recorded pairs is a simple minor
of $J$ on $Y$, since the interiors realizing different pairs
are disjoint. Its edges and triangles number $O_t(|Y|)$.
Each member set aside has its triple among these triangles.
At most $t-1$ members can use any one triple since their
disjoint connected sets and the three neighbors would give
the forbidden minor.

The distinct pairs from members with exactly two neighbors
in $Y$ likewise number $O_t(|Y|)$. For one pair $x,y$,
each of its members has just one neighbor in $J-x-y$
outside itself. Deleting those members from $J-x-y$
leaves a nonempty connected graph. Their respective outside
neighbors there survive by the disjointness rule, and no
simple path joining surviving vertices needs to enter
any of these members. Contracting the remainder to a
third vertex bounds the multiplicity by $t-1$ as well.

The maximal family thus has size $o(n)$. Its closed
neighborhoods together have order $o(n)$ and their
radius-$(b+1)$ enlargement in $R$ still has order $o(n)$
by uniform integrability. By maximality that enlargement
covers all the small sides in question. This verifies
the final hypothesis of the path theorem and proves the
claim.
