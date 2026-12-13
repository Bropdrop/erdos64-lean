# Simultaneous matching repairs outside a cycle or a ball

Use a [one-exception minimum](../../../docs/TERMINAL_SELECTION.md)
$B$, in either case R or C. Thus $B$ has no simple dyadic cycle and
every smaller nonempty simple graph with total deficit from degree
three at most one has such a cycle. No upper degree bound, cycle
partition, bipartiteness or restriction on odd cycles is imposed.

Take a proper induced subgraph $H$ with an odd set $T$ of $t=2m+1\ge9$
vertices called ports. Require the following conditions.

* The ports have degree at least two in $H$ and all other vertices
  have degree at least three.
* Distinct ports are at distance at least three in $H$, allowing
  infinite distance.

For $1\le k\le m$ record a pairing of $2k$ distinct ports, together
with an integer $j$ between zero and $k$, if $H$ contains $k$
vertex-disjoint simple paths joining the paired endpoints with total
length $L$ satisfying
$$
                   L+j=2^a,\qquad a\ge2.
$$
Other ports may occur internally. Each pairing and shift is counted
once, regardless of how many powers or paths realize it. Write $S_k$
for the number of such records and $M=\sum_{k=2}^m S_k$.

**Theorem.** Define
$$
 w_k=\frac{2^{k-1}(k-1)!}{t(t-2)\cdots(t-2k+2)}.
$$
Then
$$
 1\ \le\ \sum_{k=1}^m\frac{w_k S_k}{k+1}
    \ \le\ \frac{S_1}{2t}+\frac{2M}{3t(t-2)}.                 \tag{1}
$$
Thus $S_1+M\ge2t+1$, and if $S_1\le t$ then
$M\ge3t(t-2)/4$. There is also a constraint from pairs that realize
**both** shifts. Let $b$ be their number. Then
$$
                        1\le b/t+w_m M.                     \tag{2}
$$
In particular if $H$ is bipartite then $M\ge 1/w_m$, which is
$(2m+1)!!/(2^{m-1}(m-1)!)$. The same bound holds without a coloring
if there is no pair admitting both a dyadic path and a path one
short of a possibly different dyadic length.

## Why the same choice must avoid all records

Pair all but one port arbitrarily. For each pair independently
specify either identification (bit 0) or adding an edge (bit 1).
The resulting graph is simple. There were no edges between ports,
and no vertex was adjacent to two ports. Each identification merges
two vertices of degree at least two without losing any neighboring
incidences. Thus the only possible degree deficit is at the omitted
port. The graph is nonempty and has fewer vertices than $B$.

A forced dyadic cycle uses an added edge or switches at an
identification. A switch means the incoming and outgoing edges
originally touched different ports. Without either change, lifting
each visited merged vertex to the one port used there would give a
dyadic cycle in $H$. Cut at **all** changes by deleting the added
edges used and separating both sides of each switch. Every visited
identification without a switch lifts to just one original port.

If there are $k$ changes, this gives $k$ vertex-disjoint simple paths
with $2k$ distinct endpoints. Indeed the cycle was simple and each
matched pair was used for at most one change. No two cuts can leave
a zero-length fragment since added edges form a matching disjoint
from all merged vertices. Their total length is the cycle length
minus the number $j$ of added edges used. Their endpoint pairing and
the $k$ repair pairs together form one alternating circuit, allowing
two copies of one pair when $k=1$.

In particular **one choice** of matching and bits that avoids all
these records at once contradicts minimality. Compatibility here
means that the repair matching pairs the recorded endpoints among
themselves into a single alternating circuit with the recorded
pairing, with exactly $j$ ones on those $k$ repair pairs. This is
a necessary test. A compatible record alone need not lift back to a
simple cycle after further identifications of internal vertices.

## Counting compatibility with complete repairs

Choose a uniformly random matching leaving one port out. Equivalently
add a dummy and take a uniform perfect matching. Each prescribed set
of $k$ disjoint pairs occurs with probability
$1/[t(t-2)\cdots(t-2k+2)]$. There are $2^{k-1}(k-1)!$ ways to pair
the record endpoints into a single alternating circuit. Fix one
oriented record pair, order the other pairs as encountered and orient
them independently. This determines exactly the intervening repair
pairs and is reversible. The corresponding events are disjoint,
giving probability $w_k$.

For (1) choose a single uniform real $p$ in $[0,1]$ and conditional
on it choose all bits independently with probability $p$ of one.
On **each** fixed set of $k$ pairs the count of ones is uniform on
$0,\ldots,k$. Indeed give the pairs independent uniform real numbers
and put one exactly at numbers below $p$. The rank of $p$ among the
$k+1$ numbers is uniform. Therefore each record has compatibility
probability $w_k/(k+1)$. Every complete repair needs some record, so
the expected number of compatible records is at least one.

For $k\ge2$ the maximum of $w_k/(k+1)$ is at an endpoint, since
successive ratios $2k(k+1)/[(t-2k)(k+2)]$ are increasing.
The value at $m$ multiplied by $t(t-2)$ is
$$
 R_m=\frac{2^{m-1}(m-1)!}{(m+1)(2m-3)!!}.
$$
Here $R_4=16/25<2/3$ and
$R_{m+1}/R_m=2m(m+1)/[(m+2)(2m-1)]\le1$.
This proves (1). Equality with $S_1+M=2t$ would require $M=0$
and exactly one compatible single record at every repair, since
every repair has positive probability. Two recorded disjoint pairs
would then be impossible, since both can be included with their
specified bits. Pairwise intersecting pairs are a star or lie in
a triangle, giving at most $2(t-1)$ single records, a contradiction.

For (2) choose each bit to avoid any single record on its pair
whenever possible. This is possible except on the $b$ pairs.
The probability that any such pair appears is at most $b/t$.
Each remaining record of size $k\ge2$ still requires its alternating
circuit, of probability $w_k$. The successive ratios of the $w_k$
are $2k/(t-2k)$, increasing, and $w_m\ge w_2$ since
$t(t-2)w_m=(m+1)R_m$ starts above two at $m=4$ and increases by
a factor $2m/(2m-1)$ at each step. This proves (2).
In a bipartite graph a fixed pair has only one possible path parity,
so $b=0$. More generally each doubly recorded pair lies in a component
containing an odd cycle, since its paths have different parities.

## A stronger alternative when all repairs have single witnesses

If every matching and bit assignment admits a compatible single
record, then
$$
                  b\ge 2t-3,\qquad S_1\ge4t-6.
$$
In particular this is necessary if $M=0$. Conversely if $b<2t-3$,
one fixed choice eliminates **every** single witness and forces
at least two disjoint paths on the actual dyadic cycle.

Indeed the graph on $T$ consisting of pairs missing at least one
shift would otherwise have a matching of size $m$, whose bits we
could choose to avoid all single witnesses. To check the bound,
suppose it has no such matching. Add edges if necessary to obtain
maximum matching size exactly $m-1$. A single added edge raises
the maximum size by at most one. It suffices to count missing edges
in this enlarged graph.

Fix a maximum matching and let $U$ be the three unmatched vertices.
They are independent. Each matched pair sends at most three edges to
$U$, since edges from opposite endpoints to distinct members of $U$
would augment the matching. Call a pair full if it sends three.
Then one endpoint sends all three and its mate sends none. Write
$z$ for the number of full pairs. The missing edges within $U$ and
from $U$ to matched vertices total at least
$3+3z+4(m-1-z)=4m-1-z$.

If $z=0$ this suffices. If some pair sends at most one edge to $U$,
we gain at least one additional missing edge in that count. Also
there are always at least $\binom z2$ missing edges between full
pairs. The two mates sending no edges to $U$ cannot be adjacent,
since the two other endpoints can be matched into distinct members
of $U$, increasing the matching size. These bounds suffice unless
$z=1$ or $2$ and every nonfull pair sends exactly two edges to $U$.
In that case some nonfull pair exists since $m\ge4$. Take a member
of this pair adjacent to $U$. Its mate cannot be adjacent to the
empty endpoint of a full pair, by the same augmentation using two
distinct members of $U$. This supplies the final missing edge,
giving at least $4m-1=2t-3$ in all cases.

## Two applications that require no partition

**Exterior of a shortest odd cycle when the girth is odd.** In case C
take any shortest cycle of odd girth $g\ge9$ and delete its vertices.
Here $g$ is the ordinary girth. There are $t=g$ ports at the outside
ends of its spokes. There is no chord, and two spokes meeting off the
cycle would give a cycle of length at most $2+\lfloor g/2\rfloor<g$.
Any path between ports in the exterior has length at least
$g-2-\lfloor g/2\rfloor\ge3$ by closing along the shorter arc.
Both inequalities therefore apply. In particular the exterior must
supply many disjoint path systems unless many port pairs have paths
of **both** required parities and lengths. Different systems need
not be disjoint from one another.

**Ball exteriors in either minimum for every $g\ge10$.** Choose
any $h\ge3$ with $2h+4\le g$, for example
$h=\lfloor(g-4)/2\rfloor$.
Around the exceptional degree-two vertex in R, or
an arbitrary vertex in C, take the ball through distance $h$.
It is an induced tree, since $2h+1<g$. Its last layer has at least
$2^h$ vertices by branching. Delete the vertices at distance less
than $h$, initially using that last layer as ports. Every port has
lost just its parent edge and has remaining degree at least two.

If the port count is even and there is a cubic vertex of $B$
in this layer, delete one such vertex and replace it by its two
children as ports. The count increases by one. If the count is
even but no such cubic vertex exists, first delete any one port
and replace it by all its children. The net gain is at least two.
If the new count is still even, omit one of the original surviving
ports from $T$ but keep the vertex in the exterior. It had degree
at least four in $B$. In either expansion, children are distinct
and adjacent to no other vertex in the original ball, since
$2h+2<g$. Thus all remaining ports have degree at least two in
the exterior, and nonports have degree at least three.
The final odd count is at least $2^h+1\ge9$.

The tree path between any two final ports uses only deleted vertices
internally and has length at most $2h+1$. Any simple path between
them in the exterior therefore has length at least
$g-2h-1\ge3$. Both matching inequalities apply.

In particular let $q$ be the greatest power of two below $g$.
If $g-q\ge8$, take $h=\lfloor(g-q-2)/2\rfloor$. The exterior
distance bound is now at least $q+1$, so all powers in the
records of (1) and (2) are at least $2q>g$. For instance, if there are fewer than $t$
pairs realizing both shifts, (2) forces multiple-path records, with
each constituent path longer than $q$. These are long paths in the
same exterior, simultaneously disjoint within each record.

This is a written argument. The bounds do not show compatibility
is impossible for all exteriors. The missing step is to rule out
simultaneous coverage of all matching and bit choices, including
repairs with several changes on a cycle.
