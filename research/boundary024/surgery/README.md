# Surgery at an edge used by a missing turn

Work in a cubic [one-deficit minimum](../../../docs/TERMINAL_SELECTION.md)
of girth ten. Thus the graph is finite, simple, cubic and has no
simple cycle of power-of-two length at least four. Every smaller
nonempty finite simple graph with total positive degree deficit from
three at most one has such a cycle. In particular these smaller
graphs need not be cubic. Call a turn *missing* when it lies on no
ten-cycle. All powers below are powers of two at least four, and
different letters need not have different values.

## What is forced

Fix an edge $uv$ used by at least one missing turn. Write $a,b$
for the two other neighbors of $u$, and $c,d$ for the two other
neighbors of $v$. Call a cycle *chorded by* $uv$ when it contains
both vertices and omits the edge.

At least one of the following holds.

1. A **single specified three-edge path** through $uv$, chosen from
   $auvc,auvd,buvc,buvd$, occurs both on a $(P+1)$-cycle and
   on a $(Q+2)$-cycle. Here $P\ge16$ and $Q\ge8$.
2. A cycle chorded by $uv$ has length $R+1$ or $R+2$ with
   $R\ge32$.
3. There are **vertex-disjoint cycles**, one through $u$ and one
   through $v$, with lengths adding to $R+1$ or $R+2$ with
   $R\ge32$.

In alternatives 2 and 3, deleting $u,v$ from the exhibited cycles
gives two vertex-disjoint paths pairing **all four** neighbors outside
$u,v$, of total length at least 29. The bound concerns their sum.

There is a stronger turn-specific statement. Suppose alternatives 2
and 3 both fail. For a missing turn $auv$, the [two witness
types](../../boundary022/README.md) have either a common continuation
at $v$ or the following forced pattern, up to interchanging $c,d$.
An entry means a cycle using all three edges of the displayed path.

| Path | Some $P+1$ | Some $Q+2$ |
| --- | --- | --- |
| $auvc$ | yes | no |
| $auvd$ | no | yes |
| $buvc$ | unrestricted | yes |
| $buvd$ | yes | yes |

Thus **both** continuations of the other turn $buv$ occur on
cycles of the second type, and at least one occurs also on a cycle
of the first type. The common continuation need not serve the
initial missing turn. Every second-type entry through a missing
turn has $Q\ge16$. The assertion applies at either end separately.

## Proof by repairing both pairs together

The four neighbors are distinct by girth. In $H=G-\{u,v\}$ each
has degree two, all other degrees are three. Any simple path in $H$
between two on the same side ($a,b$ or $c,d$) has at least eight
edges, by closing through their common neighbor. A path between
opposite sides has at least seven edges, by closing through $uv$.

Index the four possible cross pairs by a two-by-two array. For
each cell $ij$ let $S_{ij}$ consist of the shifts $s\in\{0,1,2\}$
for which there is a simple $i,j$ path in $H$ of length $P-s$.
Closing through $uv$ gives length $P+3-s$. Conversely any cycle
using $iuvj$ opens to just such a path when it has that length.
Every row and column has a cell with shift 1 and a cell with shift
2, possibly different. Indeed for **any** turn delete its center
and either identify its endpoints or add an edge between them.
Girth ensures simplicity and leaves just one degree-two vertex.
The forced cycle must switch representatives at the identification
or use the new edge, as otherwise it lifts unchanged. Lifting it
through the turn gives the two types. This is the argument of
[packet 022](../../boundary022/README.md) before imposing noncoverage.

Choose opposite cells $ij,i'j'$, so each of the four ports occurs
once. Suppose shifts $s,t$ are absent from the respective cells
and $(s,t)\ne(2,2)$. Repair these pairs in $H$ with the respective
costs

| Cost | Operation |
| --- | --- |
| 0 | identify the pair |
| 1 | join it by a single edge |
| 2 | insert one vertex adjacent to both |

The distance bounds ensure that identifications preserve all
incidences and no parallel edges arise. Each identification
gives degree four and all ports regain degree at least three.
At most one new degree-two vertex occurs. The order is at most
$|G|-1$, so there is a forced dyadic cycle of length $R$.

A repair is used when the cycle uses its new path or enters and
leaves an identified vertex on different original sides. With no
used repair the cycle lifts unchanged. With just one, it opens to
the path defining the absent shift, since any unused identification
on the cycle lifts to a single original port. Both are impossible.
Cutting at the two used repairs therefore gives two vertex-disjoint
simple paths in $H$ of total length
$$
                              R-s-t .
$$
Their four ends are distinct by the matching of repairs and the
simplicity of the cycle. Their pairing cannot be the repair pairing,
since reconnecting would then give two cycles.

If the paths pair opposite sides, connect $a$ to $b$ through $u$
and $c$ to $d$ through $v$. This gives a single simple cycle
chorded by $uv$. If the paths pair the same sides, the same
reconnection gives two vertex-disjoint simple cycles joined by
$uv$. In each case the total cycle length is $R+4-s-t$.

### The scale restriction and the table

Each of the two paths has length at least seven. If $s+t=3$ then
$R\ge17$, hence $R\ge32$. For $s+t=2$, the only smaller possibility
is $R=16$ and both paths have length seven. Both join opposite
sides. Closing them separately through $uv$ gives ten-cycles
covering all four turns using $uv$, contrary to the choice of
this edge. Thus any missing pair of shifts with sum 2 or 3
gives alternative 2 or 3.

If neither alternative holds, every cell lacking shift 1 has
an opposite cell containing **both** shifts 1 and 2. Every cell
lacking shift 2 has an opposite cell containing shift 1. In a
row with no common continuation the two shifts must occur in
separate cells. These rules give exactly the compulsory entries
in the displayed table. If the row already has a common
continuation we have alternative 1 immediately. Otherwise the
other row supplies it. This proves the claims.

### Also testing identifications

For each such edge there is the following further alternative.
Either a single three-edge path through it occurs on cycles
of **all three** lengths $P+1,Q+2,T+3$, or the chorded or
disjoint configuration above occurs at total cycle length
$R+i$ with $R\ge32$ and $1\le i\le4$, or there is one of
these local configurations.

* Two vertex-disjoint ten-cycles joined by $uv$.
* Two cycles sharing just $uv$ and its endpoints, of lengths
  10 and 11, 10 and 12, or 11 and 11.

Indeed take a cell containing shift 2 and the opposite cell.
In the absence of a cell containing all three shifts, choose one
absent shift in each. The first chosen shift is at most one, so
the surgery applies. For $R=16$ we only need to consider sums
zero or one. The two path lengths must then be $7,8$ or $7,9$
or $8,8$. Same-side pairing requires $8,8$ and gives the two
disjoint ten-cycles. In a cross pairing add three to each path
length by closing separately through $uv$. Disjointness ensures
the claimed clean intersection. This proves the alternative.

## A consequence when the two ends disagree

Consider a missing turn $x,v,y$ for which neither incident edge
gives alternative 2 or 3. If there is no common continuation for
the two witness types at **either** $x$ or $y$, take any two
witnesses, one of each type. Open them outside $v$ to $x,y$ paths
of lengths $P-1,Q$ with $P,Q\ge16$. At each endpoint the two
paths use different edges, by the failure of a common continuation.

In their edge symmetric difference every degree is even and at
most three. Thus its nontrivial components are vertex-disjoint
simple cycles. Both $x,y$ have degree two there. Either one of
these cycles contains both or two disjoint ones contain $x,y$
separately, joined by the prescribed path $x,v,y$. In the latter
case [the return theorem](../../boundary017/RETURNS.md) supplies
another disjoint link between those cycles. The length sum of
all symmetric-difference cycles is $P+Q-1-2h$, where $h$ counts
the common edges of the two exterior paths. This integer is odd.
It need not be a sum over only the components containing $x,y$.

[Packet 023](../../boundary023/README.md) supplies at least $n/21$
missing turns. Each contributes to two edges and an edge receives
at most four contributions, so the edge alternative applies at
least $\lceil n/42\rceil$ times. The choices at different edges
need not be disjoint or use equal powers. This gives simultaneous
conditions within each repair but does not yet contradict their
coexistence or bound the number of missing turns from above.
