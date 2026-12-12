# A control for the terminal and residual matching tests

This is the 15-vertex gadget from [García](https://arxiv.org/abs/2609.04686)
with the [previous labeling](../../boundary007/controls/README.md).
It meets type C of the [terminal formulation](../../../docs/TERMINAL_SELECTION.md).
It passes the matching tests by cycles alone, has positive $h$ for some
qualifying preselections, and satisfies the separate prescribed-end tests.
It **also has the desired terminal paths of length $P-2$**. This illustrates
the potential loss from using necessary conditions without continuing
to exploit the absence of all such paths in a hypothetical failure.

## Graph and terminal paths

In each of two beads $A,B$ use the triangles $vac,wbd$ and joins
$ab,cud$. Add the edge $Av$ to $Bv$ and path $Aw,Z,Bw$. This connected
simple graph has degree two at $Au,Bu,Z$ and three elsewhere. No two
terminals are adjacent or have a common neighbor. A cycle in one bead
has length 3, 5, 6 or 7. Every other cycle uses all three added edges
and one $v$ to $w$ path of length 3 to 6 per bead. Its length is 9
to 15. Hence no cycle has power-of-two length.

The table gives all possible lengths for a simple terminal path when
the first and last neighbors are specified simultaneously. Interchange
$A,B$ for the third pair. Intervals are inclusive.

| Endpoints | First neighbor | Last neighbor | Lengths |
|---|---|---|---|
| $Au,Bu$ | $Ac$ | $Bc$ | 5–7 and 10–14 |
| $Au,Bu$ | $Ac$ | $Bd$ | 7–11 |
| $Au,Bu$ | $Ad$ | $Bc$ | 7–11 |
| $Au,Bu$ | $Ad$ | $Bd$ | 6–13 |
| $Au,Z$ | $Ac$ | $Aw$ | 5–7 |
| $Au,Z$ | $Ac$ | $Bw$ | 7–11 |
| $Au,Z$ | $Ad$ | $Aw$ | 3–4 |
| $Au,Z$ | $Ad$ | $Bw$ | 9–14 |

These small enumerations are reproduced by [verify.py](verify.py).
Each terminal pair realizes lengths $P,P-1,P-2$, allowing the power
$P\ge4$ to vary. This still holds on prescribing **either** first or
last neighbor separately. For $P$ and $P-1$ one may even avoid the
third terminal while doing so. Prescribing both neighbors can fail,
as in the first row for length $P$. One explicit path of length $8-2$
is $Au,Ac,Aa,Av,Bv,Bc,Bu$. In the first bead $Ac$ joins $Aa$ and
$Aa$ joins $Av$.

## Preselection

The eligible edges are $ab,cu,ud$ in each bead and the three added
edges. Every nonempty eligible matching has a cycle witness without
selected chords. If the matching hits a bead, the number $s$ of
marks in that bead is 1 or 2. Use both joins with $s-1$ triangle
detours for length $4+s$. Otherwise there are 1 or 2 marks among
the connectors. A crossing cycle of length $8+s$ uses them all.

A qualifying preselection $R$ has at least two edges incident with
terminals. It must hit at least one of $Au,Bu$. For this bead the
local witness just described uses all the local marks. The only
eligible edge which could be added locally is $ab$ if still unmarked.
Consequently the minimum number $h$ of blocking auxiliary blocks over
the original witnesses is **at most one**, regardless of the auxiliary
partition. If $R$ is a cut, the marked $u$-edge forces $ab$ to be
marked too, by parity on the pentagon. Thus $h=0$ in the cut case.

This is sharp. Take
$$
 R=\{Ac\,Au,Bc\,Bu\}.
$$
Use singleton auxiliary blocks, in order on the edges
$Aa\,Ab$, $Ba\,Bb$, $Av\,Bv$, $Aw\,Z$.
The two local pentagons are the only $R$-witnesses. A crossing cycle
using $s$ selected edges has length at least $9+s$, since routing
through $u$ costs at least one more than the minimum three within
that bead. Each pentagon meets just one auxiliary block, giving
$q=4$ and $h=1$.

On selecting all four blocks, the normalized positive residual vectors
are exactly
$$
 (1,0,0,0),\quad (0,1,0,0),\quad
 \frac{(i,j,1,1)}{2+i+j}\quad (i,j\in\{0,1\}).
$$
The first two come from local 6-cycles. Every crossing cycle uses
one join of each bead. Write $i,j$ for the indicators that these
are the direct $ab$ joins. In either bead the used join contributes
exactly one mark. The two marked connectors give two more, so a
witness needs length 12. For either choice of join one can take a
$v$ to $w$ path of length 4 or 5 without a marked chord. For $ab$
take one or two triangle detours. For $cud$ take zero or one. Choose
lengths 4 and 5, giving the four remaining vectors. Thus killing both
original witnesses still leaves six distinct positive residual vectors
on the one required layer.

## Independent finite check

Run from this directory with Python 3.10 or newer.

```sh
python3 verify.py
```

The script extends each path by every unvisited neighbor, including
all terminal pairs from the table. Closing a path and requiring the
least vertex first and its smaller cycle neighbor second keeps one
orientation and root of each cycle. For each nonempty subset of
the nine eligible edges the checker tests pairwise disjoint endpoints.
It tests each candidate cycle by intersection size, gap, and selected
chords. A cut is recognized by even intersection with every cycle.
For sufficiency, take a spanning tree, assign side labels by path parity
from a root and apply the parity test to each fundamental cycle.

There are 215 nonempty matchings, including 26 cuts. Of the 160
qualifying ones, 20 are cuts. For each qualifying $R$, each strict
matching superset supplies a nonempty set of auxiliary edges. The code
partitions this set into unlabeled nonempty blocks by making its least
edge a singleton or inserting it in one block of a partition of the
remaining edges. Deleting that edge reverses the construction uniquely.
These cases cover every choice of auxiliary blocks up to order.

| $h$ | $q=1$ | $q=2$ | $q=3$ | $q=4$ |
|---|---:|---:|---:|---:|
| 0 | 884 | 580 | 64 | 0 |
| 1 | 144 | 488 | 244 | 24 |

Exactly 24 cases have $R$ and every block a cut, all with $h=0$.
In every case with $h=1$ the code counts the distinct normalized
vectors on the full selection by dividing numerator and denominator
together by their greatest common divisor. No comparison with other
type C graphs or general classification is intended. The graph has
three terminals, so it supplies no example for type R.
