# A four-piece reduction for every cubic graph

The following is a sufficient target for the full **cubic**
case. There is no order threshold. It also yields an
unconditional planar theorem using the [marked wheel
certificate](../inflate/README.md).

Use $P=\{4,8,16,32\}$, or any larger set of powers of two.
Call a finite simple cubic graph primitive here if it is
3-connected and every cut of three edges isolates one vertex.
The four pieces are named for their orders $1,3,7,15$. Every
one has three available incidences. In piece 1 they all
belong to the same vertex. Otherwise they belong to three
distinct ports, each of degree two. Count **vertices** on
passages between pairs of incidences.

| Piece | Guaranteed passage counts for every pair |
| --- | --- |
| 1, a single vertex | $1$ |
| 3, a triangle | $2,3$ |
| 7, two triangles and a vertex joined cyclically | $4,\ldots,7$ |
| 15, two pieces of order seven and a vertex joined cyclically as below | $6,\ldots,15$ |

A cyclic join uses a single edge between each two of the
three pieces, using two different incidences of each piece
and retaining the third as a new port. The two triangles
in piece 7 have a direct edge between them and another link
of length two via the singleton. In piece 15 the two
incidences used on **each** piece 7 must be those on the
two triangles.

**Reduction.** If a nonempty finite simple subcubic graph
of total deficit at most one has no cycle with length in
$P$, it contains the following as a subgraph.

* Take a primitive cubic graph $Q\ne K_4$ and delete a vertex
  $v$. Replace each remaining vertex by any one of the four
  pieces, assigning the incidences bijectively. Retain one
  edge per surviving core edge. The three incidences formerly
  facing $v$ do not add edges.
* For **each** simple cycle of $Q-v$, the sum of the passage
  intervals on its turns misses $P$. Even the smaller
  intervals common to all turns in the table have this property.
* If the initial graph is planar, $Q$ can be taken planar
  and at least one piece is 7 or 15.

In particular **every nonempty simple finite planar cubic
graph without a copy of piece 7 as a subgraph contains a
simple cycle of length 4, 8, 16 or 32**. For example, this
holds if no edge joins two vertex-disjoint triangles.
No connectivity is required. The piece exclusion applies
to subgraphs, including those with extra exterior contacts.

## Getting a rooted cubic graph

For the planar result use a plane embedding and minimize
order over subgraphs of total deficit at most two with
all deficient vertices on a common face. For the general
reduction use only the deficit bound. Both choices are
nonempty families by the hypothesis. Minimize over
**nonempty** subgraphs, and call the result $H$. It has
at least four vertices by simplicity. A leaf could be
deleted at a net saving, and no vertex is isolated.
Deleting a degree-two vertex if there is just one increases
the deficit by one and exposes one common face. In the
zero-deficit case delete any edge, keeping the order,
so that its ends become cofacial. Thus we may take $H$
with two degree-two terminals $x,y$, all other vertices
cubic. The terminals are not adjacent. Deleting both in
that case retains deficit at most two, with all new
deficiencies on the exposed face.

Add $xy$ to obtain a simple cubic graph $J$, planar in
the planar case. It has no proper nonempty shore of cut
size at most two. Indeed if such a cut existed, take the
shore $U$ not containing $x$, and restore to $U$ all
components of the other side not containing $x$. The cut
size can only decrease. Now the complement is connected.
If $y$ is in the enlarged shore then $xy$ crosses, and
otherwise neither terminal is in the shore. Thus the
induced graph on the shore in $H$ has deficit at most
two and its deficiencies all face the connected complement
in the embedding of $J$. This contradicts minimality.

In a cubic graph with every cut of size at least three,
deleting one vertex cannot disconnect, by counting edges
to the resulting components. For a separating pair there
would have to be exactly two components, with three edges
to each, and the deleted vertices could not be adjacent.
One deleted vertex sends at least two edges to the first
component. Including it there gives a cut of size at most
two. Thus $J$ is 3-connected.

## Splitting at three edges

Regard $J$ as rooted at $x$. For a nontrivial cut of size
three each shore is connected, or its components would
require at least six edges. The three ends on either side
are distinct, since deleting a repeated end from its shore
would leave a nonempty cut of size at most two. Contract
each shore in turn, discarding loops, obtaining two smaller
simple cubic graphs. Both have the same lower cut bound by
lifting shores and are therefore 3-connected. Planarity is
preserved. Root the graph retaining $x$ at $x$ and the other
at the contracted vertex. The inverse operation substitutes
the second graph minus its root at the contracted site
of the first, with the original incidence matching.

Inductively this expresses $J-x$ using rooted primitive
cores minus their roots, with the same substitution rule at
any nonroot vertex. In this recursion an unsubstituted vertex
is a singleton. To see the inverse operation also after the
first graph has been decomposed, locate the singleton for
its contracted site and substitute there. Its edge towards
a deleted root, if any, is simply an available incidence.
The graphs at all nodes after deleting their roots and
making the descendant substitutions are subgraphs of $H$.
In particular none can contain a cycle with length in $P$.

## The complete calculation at a tetrahedron

At a $K_4$ node the deleted-root graph is a cyclic join.
Induct up through any subtree consisting of $K_4$ nodes.
If its three children have the listed types, a cycle
around the join realizes every sum from the sum of the
three lower endpoints through the sum of the three upper
endpoints. Each child contributes one simple passage, and
the three linking edges make the total vertex count the
length. Of the twenty unordered triples the only ones
whose guaranteed interval misses $P$ are
$$
             (1,1,1),\qquad(1,3,3),\qquad(1,7,7).
$$
Here are the intervals for direct inspection. Each row
fixes the two smallest orders and lists the possible third
orders in increasing order starting from the second.

| Two smallest | Intervals |
| --- | --- |
| 1,1 | $[3,3], [4,5], [6,9], [8,17]$ |
| 1,3 | $[5,7], [7,11], [9,19]$ |
| 1,7 | $[9,15], [11,23]$ |
| 1,15 | $[13,31]$ |
| 3,3 | $[6,9], [8,13], [10,21]$ |
| 3,7 | $[10,17], [12,25]$ |
| 3,15 | $[14,33]$ |
| 7,7 | $[12,21], [14,29]$ |
| 7,15 | $[16,37]$ |
| 15,15 | $[18,45]$ |

The first surviving join is a triangle. In the second,
between the ports on the two triangles one can pass
directly or via the singleton, giving $[4,6]$ and
$[5,7]$. From either of these ports to the singleton
one obtains $[3,4]$ and $[5,7]$. These intervals give
the exact counts, since a simple passage with two
exterior incidences cannot traverse any child twice.
Thus in the third join both pieces 7 must use their
two triangle ports, since a lower endpoint three on
either would permit a cycle of length eight. From the
remaining port of one piece 7 to that of the other,
direct and indirect passages give $[6,14]$ and $[7,15]$.
To the singleton they give $[4,8]$ and $[8,15]$.
This proves the table for every surviving substitution.

If the whole expression used only $K_4$ nodes, $J-x$
would be of type 3, 7 or 15. The two surviving edges
from $x$ in $H$ close a passage of vertex count 3, 7 or
15, respectively, giving 4, 8 or 16. Hence there is a
deepest non-$K_4$ core. Its children have exactly the
types considered, proving the first two assertions.
In the planar case if all pieces there have orders one
and three the [inflation theorem](../inflate/README.md)
gives the forbidden cycle avoiding the root. This proves
the final assertion.

## A concrete remaining target

For a simple core cycle count the numbers $s,t,r,w$ of
the four orders in order. The smaller interval is
$$
     [s+2t+4r+6w,\ s+3t+7r+15w] .
$$
It suffices to force a cycle avoiding the root whose
interval hits a power of two, or to use the actual
port-dependent lower endpoints. This target allows
arbitrary placements. Its necessity for a reduction
does not imply that every counterexample to the interval
test could be completed to a graph of minimum degree three.

## A necessary inequality on every bridgeless subgraph

Now take $P$ to be **all** powers of two at least four.
In $H_0=Q-v$ assign each edge initial cost one. At every
piece 7 distinguish its singleton incidence and subtract two
from the cost of its edge if present. At every piece 15
subtract two from each incident edge and a further four from
the edge of the singleton incidence if present. A distinguished
incidence towards $v$ has no edge in $H_0$. Costs are additive
at the two ends. Write $c(e)$ for the resulting signed costs.

**Every simple cycle has total cost at least three.** In fact
if the interval of its attainable lengths is $[a,b]$, its cost
is exactly $2a-b$. A singleton and a triangle each contribute
one. A piece 7 contributes one or minus one according as the
distinguished edge is missed or used. A piece 15 contributes
minus three or minus seven, respectively. This proves the
identity, since the number of vertices on the core cycle
equals its edge count. The first power of two at least $a$
is at most $2a-2$ since $a\ge3$ is an integer. Thus avoiding
every power implies $b\le2a-3$.

Consequently the negative edges form a forest. Whenever two
of its vertices are joined in that forest by a nonempty
path of cost $-d$, **every** other path between them internally
disjoint from it must have at least $d+3$ edges. Their union
is a simple cycle and each edge costs at most one.

More generally let $Z$ be any connected bridgeless subgraph
of $H_0$ with cycle rank $j=|E(Z)|-|V(Z)|+1$. Then
$$
               \sum_{e\in E(Z)} c(e)\ge6(1-2^{-j}).
$$
Indeed of the $2^j$ even edge sets of $Z$ each edge occurs in
half, by toggling any cycle containing it. The count follows
also by prescribing the non-tree edges arbitrarily and then
fixing the tree edges uniquely from the leaves up. Every
nonempty even set splits into simple cycles, giving total
cost at least three. For $j\ge3$ the integral bound is at
least six.

For instance $H_0$ itself is 2-connected by 3-connectivity
of $Q$. Let $r,w$ count its pieces 7 and 15, and let
$r_0,w_0$ count those with distinguished incidence towards
$v$. Let $w_1$ count all pieces 15 adjacent to $v$.
For $n=|V(H_0)|\ge7$ the bound gives
$$
     2(r-r_0)+10w-2w_1-4w_0+6\ \le\ (3n-3)/2 ,
$$
because $j=(n-1)/2$. This controls even mixtures with
many of the expensive turns in piece 7. The bound depends
on actual port positions. It is only necessary, since
knowing $2a-b$ does not locate $a$ between powers.
