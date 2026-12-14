# A quantitative obstruction to every selection

Let $G$ be a finite simple cubic graph of girth ten on $n$ vertices
with no dyadic cycle. Select any family of distinct ten-cycles
in which no two use the same turn (a pair of incident edges).
Call its members faces. Then **at least $n/148$ edges lie on no
selected face**. This is a bound on edges, distinct from the
[earlier bound](../../boundary025/README.md) on missing turns.
No assumption is made about ten-cycles outside the selection.

## The local count

Two faces meet in at most one edge and its endpoints by the
[girth argument](README.md#reduction-to-three-faces-meeting-at-a-vertex)
and the ban on repeating a turn. Each edge is used by at most two
faces because only two turns at either endpoint contain that edge.
Let $O,Z,B,Y$ count the vertices on zero, one, two and three
faces respectively. Call a vertex on three faces a hub.

Every hub has a vertex on just one face somewhere on one of
its own three faces. Indeed the [rim proof](README.md) only needs
the 21 requests to be met. If each of those rim vertices were
on another face, that face would use its third edge and meet
the request. This is impossible, so at least one of those
vertices is on just one face.

No two hubs on a face are three steps apart along it.
Place the first at the center of its rim diagram. The other
would be at rim position 2 after rotating and possibly reversing
the diagram. It requires outside faces using rim edges 1 and 2,
respectively. These faces are distinct since both edges are on
the same initial face. None of the placements using edge 1
is compatible with one using edge 2, as tested by [check.py](check.py).
The placements and pair tests are valid without global coverage.

Write a cyclic binary word $x$ on each face, marking by one the
edges shared with another face. A vertex between two ones is
a hub, since two other faces are required. Two zeros characterize
a vertex on only this face. Let $y,z$ count these two types on
the face, and $b$ the number of isolated ones (both neighbors
zero). A face with $y=z=0$ has alternating word. Let $C$ count
the alternating faces, $F$ all faces, and $\mathcal E$ the
nonalternating ones.

The 1,024 possible words, after excluding alternating words
and hub pairs three steps apart, leave 646. Direct integer
evaluation in `weights` gives
$$
 1+b\le2y\quad(z=0),\qquad
 10(1+b)+39y\le147z\quad(z>0)
$$
on these words. These bounds are on individual faces.

## Counting the alternating faces

An alternating face has five distinct neighbors. The intersection
graph induced by the alternating faces is 2-degenerate by
[the three-contact theorem](../README.md). Indeed retaining
a subfamily cannot create any new shared position. It has at
most $2C$ edges. Thus at least $5C-4C=C$ incidences from
alternating faces lead to nonalternating ones. Each such
incidence is at an isolated one on the nonalternating face,
since neither endpoint can be a hub. Consequently
$$
 F\le\sum_{\mathcal E}(1+b).
$$
We have $\sum_{\mathcal E}y=3Y$ and $\sum_{\mathcal E}z=Z$.
Each hub lies on a face with $z>0$ by the rim argument, so
$Y\le\sum_{z>0}y$. Also $10F=Z+2B+3Y$. Substituting the
local bounds gives
$$
\begin{aligned}
2(n-O)&=10F+Z-Y\\
 &\le 59Y+Z+\sum_{z>0}(10(1+b)-20y)\\
 &\le Z+\sum_{z>0}(10(1+b)+39y)\\
 &\le 148Z .
\end{aligned}
$$
The number of uncovered edges is $(3O+Z)/2$, proving the claim.

## Allowing arbitrary multiplicity

For **any** selection, even with repeated turns, let $U$ count
the uncovered edges and let $E=\sum_e\max(0,m_e-2)$ for the
selected multiplicities $m_e$. Then
$$
                         n\le2516(U+9E).
$$
Indeed while some edge has multiplicity at least three remove
a face covering it. Each removal reduces $E$ by at least one
and uncovers at most nine edges. Once the multiplicities are
at most two, every repeated turn has an uncovered third edge
at its center. A face covering that third edge would give
multiplicity at least three on one of the turn edges. There
is at most one repeated turn per such center. Hence there are
at most $2(U+9E)$ repeated turns. Delete one participating
face from each still repeated turn. Each such deletion uncovers
at most eight edges because both edges of the turn stay covered.
No new repeated turn can arise by deletion. The resulting
selection leaves at most $17(U+9E)$ edges uncovered. Apply
the preceding theorem.

This applies in particular to the selection of **all** ten-cycles.
The estimate makes no optimality claim.
