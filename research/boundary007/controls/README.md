# How far can the intersection and matching tests go?

The examples below **contain degree-two vertices**. They all avoid simple
power-of-two cycles of length at least four. In particular every pair
of simple paths between the same distinct ends whose lengths sum to
such a power must intersect internally. Otherwise following the first
path and reversing the second gives the forbidden simple cycle.

The examples separate this intersection condition from stronger claims.
They also test the [matching obstruction](../../boundary006/global/README.md)
in graphs which genuinely avoid **all** forbidden lengths. They do not
disprove any implication assuming minimum degree at least three.
These are written arguments and small explicit path certificates.

## The girth threshold can miss by one

Fix a power $P\ge4$ of two. Between vertices $x,y$ take three internally
disjoint paths of lengths $1,P-2,P$ and no other edges. This simple
2-connected graph has maximum degree three. Its three cycle lengths
are exactly $P-1,P+1,2P-2$, none a power of two. Every edge lies on
an odd cycle.

Let $a,b$ be the midpoints of the two even paths. The two simple paths
from $a$ to $b$ using the edge $xy$ in opposite directions both have
length
$$
 (P/2-1)+1+P/2=P.
$$
They intersect internally at $x,y$ but have different first edges and
different last edges. Thus the common first or last edge conclusion for
equal-length paths at girth at least $P$ can fail at girth $P-1$.
The total length exceeds twice the girth by exactly two.

## Pairwise intersection does not imply a common vertex

Use the [seven-vertex gadget](../../boundary004/gadgets/interval_certificate.py)
$H_7$ on the two triangles $vac$ and $wbd$, joined by $ab$ and
the path $cud$. Its degree-two vertices are $u,v,w$. The only cycles
besides the triangles use both joins and have lengths 5, 6 or 7.
Consider the three simple paths
$$
 wbacv,\qquad wdbav,\qquad wducv.
$$
They have length four and the three pairwise intersections of their
interiors are $\{a,b\},\{c\},\{d\}$. There is no vertex common to all
three interiors. This also gives examples at every dyadic path length
at least four by subdividing each edge into an equal power-of-two number
of edges. The old cycle lengths are multiplied by that factor, since
every simple cycle traverses each used subdivision path completely.
No new vertex lies on all three interiors since no edge was on all
three original paths.

## Simultaneous examples with unboundedly many cut rows

A *bead* below is a fresh copy of $H_7$. Its entry and exit are $v,w$.
A simple path between them has length from 3 to 6. All four lengths
are realized, for example by $vabw,vcabw,vcudbw,vacudbw$. The upper
bound is the number of vertices minus one. There is no path of length
one or two since the port neighborhoods are disjoint and the ports
are nonadjacent.

Use either of the following constructions.

* In $H_{15}$ take two beads $A,B$ and the connectors $Av$ to $Bv$
  by one edge and $Aw$ to $Bw$ by a two-edge path via $Z$. This is
  the [earlier gadget](../../boundary004/gadgets/interval_certificate.py).
  Exactly $Au,Bu,Z$ have degree two. All other vertices have degree
  three.
* For $d\ge3$, form $F_d$ with two poles $X,Y$ and $d$ arms numbered
  $0,\ldots,d-1$. Each arm has beads 0 and 1 in series. Join $w$ of
  the first bead to $v$ of the second, then $w$ of the second to $Y$.
  In arm 0 identify $v$ of the first bead with $X$. In every other
  arm add an edge from $X$ to $v$ of its first bead. Edges added
  between beads or to poles are called connectors. The graph has
  $14d+1$ vertices. The poles have degrees $d+1,d$ respectively.
  Apart from the poles and the $2d$ vertices labeled $u$, every
  degree is three. The vertices labeled $u$ have degree two.

Both graphs are simple and 2-connected. Indeed replace each bead by
its spanning cycle $vabwducv$. Deleting a vertex
inside a bead leaves that bead connected. Deleting a port can interrupt
one arm or one connector of the ring, but both sides remain joined via
the other arm or connector. Deleting a pole leaves all the arms attached
to the other pole. This gives connectivity after each one-vertex deletion.
All degree-two vertices form an independent set with only cubic neighbors.

A simple cycle either lies in one bead or crosses the ring or two
distinct arms. Each traversed bead must connect its two ports without
repetition, and a pole cannot be revisited before return. In $H_{15}$
the crossing lengths are exactly $[9,15]$. In $F_d$ arm 0 has path
lengths $[8,14]$ and the others $[9,15]$. Here and below intervals of
lengths include every integer by independent choices of bead paths.
Thus the crossing lengths are $[17,29]$ or $[18,30]$. There is no
dyadic cycle, and every edge lies on an odd cycle.

### Every admissible matching has a clean witness

Take any nonempty matching $M$ whose edges lie on no triangle. We
produce a simple cycle of length $P+t$ where $P\ge4$ is a power of
two and $0<t<P$ is the number of its edges in $M$. No edge in $M$
is a chord of this cycle.

1. If a bead contains a marked edge, its marks lie among $ab,cu,ud$.
   Their number $t$ is 1 or 2. Use both joins in this bead, making
   $t-1$ detours through triangle tips in place of direct triangle edges.
   This gives length $4+t$ and uses all its marks. No edge outside
   the bead has both endpoints in it.
2. Otherwise all marks are connectors. In $H_{15}$ the ring uses all
   connectors, with $1\le t\le2$ marks. Choose length $8+t$.
   In $F_d$ take arm 0 and an ordinary arm so the two arms include
   a mark. They contain five connectors in total. With $1\le t\le5$
   marks choose length $16+t$. All connectors in the two arms are used.
   Connectors on an omitted arm have at least one endpoint outside the
   cycle, so no marked chord occurs.

In particular this covers **every** matching cut and every nonempty
union of edge-disjoint cuts supported on a matching. There are at least
$d$ simultaneously usable cuts in $F_d$. For each arm take the three
edges leaving the triangle $vac$ of its second bead. These are $ab,cu$
and the middle connector in that arm. Their union over all arms is a
matching. The 6-cycle from case 1 in bead 1 of arm $i$ gives a row
of gap 2 with counts $2$ in position $i$ and zero elsewhere.
For any nonempty selection of arms one can use the row of any selected
arm. In particular selecting the first $s$ arms and using the last
of these gives **distinct normalized rows** simultaneously for all
$s=1,\ldots,d$. This explicitly realizes the layer constraints.
In $H_{15}$ two such cuts can be taken at the triangles containing
$Av$ and $Bw$, respectively.

### Vertex and pair tests

Every vertex lies on a simple cycle of length $P+2$ meeting its open
neighborhood in just its two cycle neighbors. In a bead use a 6-cycle
with one detour. For a tip $v$ or $w$ take the detour there. For
$a,b,c,d$ take it in the opposite triangle. Either detour works for
$u$. This also handles $X$ in arm 0. For $Z$ in $H_{15}$ take a
crossing cycle of length 10. For $Y$ in $F_d$ take a crossing cycle
of length 18 on arm 0 and one other arm.

Every pair of distinct vertices has a simple dyadic path, allowing
length two. Unless they have a common cubic neighbor, the length can
be taken among 4, 8 and 16. This includes the prescribed dyadic paths
between arbitrary pairs of neighbors of a high-degree vertex, since
two common neighbors would give a 4-cycle.

Here is a finite check for this last claim. The [certificate](paths.txt)
gives one path for each unordered pair in $H_{15}$ and $F_3$.
The [checker](verify.py) constructs the graphs separately, checks the
degree sequences, complete pair coverage, simplicity and adjacency,
and verifies that every path of length two goes through a bead vertex
$a$ or $b$ of degree three. To deduce the result for $F_d$, retain
arm 0 and two ordinary arms so the pair lies in the retained subgraph.
This subgraph is $F_3$. Its vertices labeled $a,b$ stay cubic in
$F_d$, so the two-edge exceptions remain legitimate.

| Graph | Pairs | Length 2 | Length 4 | Length 8 | Length 16 |
|---|---:|---:|---:|---:|---:|
| $H_{15}$ | 105 | 4 | 74 | 27 | 0 |
| $F_3$ | 903 | 12 | 262 | 481 | 148 |

Each row in the certificate starts with the graph name followed by a
sequence of vertex names. A prefix $A$ or $B$ specifies a bead of
$H_{15}$. In $F_3$ a two-digit prefix specifies arm then bead, and $X$
also names the entry of bead 00. The table counts the stored witnesses
only. No absence of other path lengths is asserted.

Run from this directory with Python 3 and the standard library.

```sh
python3 verify.py
python3 generate.py
python3 verify.py
```

The generator tries simple paths up to 16 edges, preferring a witness
of length at least four. The checker uses no search. These examples
show why the degree defects matter even in the presence of the full
matching test, a large cut family, the neighborhood and pair tests,
and the intersection condition for every dyadic sum.

## What happens when the defects are repaired

Let a *port* of $F_d$ mean one of its $2d$ vertices labeled $u$. Call the
two positions within an arm left (bead 0) and right (bead 1). The following
are restrictions on any larger dyadic-free graph containing $F_d$ as
a subgraph, regardless of degrees or the order of the ambient graph.

### Internal lengths and forbidden exterior paths

Within a bead the simple paths from $u$ to either tip have all the
lengths $[2,6]$. For example to $v$ use $ucv,ucav,udbav,udbacv,udwbacv$.
The last path uses six edges. Reflect the bead to
handle $w$. Between tips, even when $u$ is forbidden, paths of lengths
$[3,5]$ are available, via $ab$ and optional detours at its ends.

Here are guaranteed intervals $[a,b]$ of simple paths between ports.
For rows with one special arm, the indicated position in that arm is
listed first. These bounds work already for $d=3$.

| Locations | $[a,b]$ |
|---|---:|
| Same arm, either type | $[5,28]$ |
| Special and ordinary, both left | $[5,35]$ |
| Special and ordinary, both right | $[6,36]$ |
| Special left and ordinary right | $[9,42]$ |
| Special right and ordinary left | $[9,42]$ |
| Two ordinary, same position | $[6,35]$ |
| Two ordinary, opposite positions | $[10,42]$ |

Here is the calculation. In a single arm the middle connector gives
$[5,13]$ directly. Going around via an arm of the other type gives
$[14,28]$ using the two outside tip paths, the two arms' outer
connectors incident to the given ports' side of the route, and the
other arm. More explicitly, for ports on arm 0 this is
$[2,6]+[9,15]+1+[2,6]$, and on an ordinary arm it is
$[2,6]+1+[8,14]+1+[2,6]$.

For distinct arms let $A_X,A_Y$ and $B_X,B_Y$ be the length intervals
to the poles inside the respective arms. The four possibilities are

| Position | To $X$ | To $Y$ |
|---|---:|---:|
| Special left | $[2,6]$ | $[7,13]$ |
| Special right | $[6,13]$ | $[3,7]$ |
| Ordinary left | $[3,7]$ | $[7,14]$ |
| Ordinary right | $[7,14]$ | $[3,7]$ |

These choices avoid the other pole. In particular the special left
port can reach $Y$ without visiting $X=v$ in its bead. Use the paths
$udw,udbw,ucabw,ucabdw$ from $u$ to $w$ of lengths 2 through 5.
Add the middle connector, the whole second bead and its exit edge.

Take the union of the four interval sums
$$
 A_X+B_X,\quad A_Y+B_Y,\quad A_X+I+B_Y,\quad A_Y+I+B_X,
$$
where $I=[8,14]$ for two ordinary arms and $I=[9,15]$ otherwise.
These are paths through one pole, or through a third arm between
the poles. The pieces have disjoint interiors and the interval sums
overlap or abut to give the stated rows. For example two opposite
ordinary ports give $[10,21],[10,21],[14,28],[22,42]$ in one ordering.

An exterior path of length $t$ between ports uses no other vertices
of $F_d$, and its edges lie outside $F_d$. It cannot have
$$
 t\in\bigcup_{k\ge2}[2^k-b,2^k-a].
$$
Otherwise it closes with a corresponding internal path. The resulting
cycle is simple by disjointness. In particular **every exterior path
between any two ports has length at least 27**. For opposite positions
in distinct arms the minimum is at least 55. These follow already
from powers 8, 16, 32 and 64 and the displayed intervals.

Nor can simultaneous identifications help. For every pair there are
paths of lengths $P-1,P$ avoiding every other port, for the same power
$P$. Take $P=8$ within an arm or between equal positions, using the
middle connector or the nearer common pole. Take $P=16$ for opposite
positions on distinct arms, going via $X$. The latter route uses
two endpoint tip paths, one whole intervening bead avoiding its $u$,
the middle connector on its arm and one or two connectors at $X$.
The resulting interval is $[9,20]$ or $[10,21]$ before the exclusion
of the intervening $u$, with upper endpoint reduced by one after
the exclusion. Thus 15 and 16 still occur. Identifying any two ports,
even in a larger partition of ports, closes the $P$-path without
repeating any internal vertex. Simplifying duplicate edges does not
remove the resulting simple cycle. If there are no identifications,
any single added edge between ports closes the $(P-1)$-path.

### Joint restrictions across multiple components

Consider a collection of internally disjoint exterior paths that together
match some ports. Include the direct join between the two ports of
each arm as a *formal* edge. Any alternating cycle of $h$ exterior
paths and $h$ such joins forces every length in
$$
 [T+5h,T+13h],
$$
where $T$ is the sum of the exterior lengths. Allow a two-edge alternating
cycle here when an exterior path joins the ports of one arm. Indeed the
formal joins expand independently along the middle connectors. Only
the join within arm 0 can use $X$ and none uses $Y$. All other
internal vertices used by different joins lie in different arms. Thus the entire interval must miss every power of two.
If components attach in pairs to cover every port exactly once, the
resulting two matchings necessarily split into such alternating cycles.

A separate constraint applies under **ordinary global order minimality**.
Consider distinct connected components $K$ outside $F_d$, each attached
to the rest of the graph by exactly two edges to distinct ports. For each
$K$ consider all exterior lengths $t$ through it, including the two
attachment edges. At most one such component can have
$$
 [t+5,t+14]\text{ free of powers of two for every such }t.
$$

To see this, take two components with that property. For each, retain
the component and connect its two attachment edges to $Au,Bu$ of a
fresh $H_{15}$ in place of the old ports. These two new terminals admit
exactly the lengths $[5,14]$, by the one-edge and two-edge joins of
the beads. A cycle using both attachment edges now has length in a
power-free interval by the assumed property. All cycles internal to a piece already avoid
powers. Each new graph has every degree at least three except at $Z$.
Identify the two exceptional vertices, one from each graph. The result
has minimum degree at least three and no simple cycle can traverse both
pieces across a single shared vertex. This contradicts minimality, since
the order is $29+|K_1|+|K_2|$, less than $14d+1+|K_1|+|K_2|$.

Combining the restrictions, **all but at most one** of these components
must supply a path of length $t=2^k-s$ with $5\le s<a$, where $a$
comes from its row of the port table. In particular, there cannot be
two such components of types having $a=5$. Under the separate
one-exception minimum of [the rooted argument](../../boundary006/rooted/README.md)
the same single-component replacement works without doubling when
the exterior component contains no exception.

These are necessary conditions on long attachments. They leave open
the existence of an arbitrary outside network satisfying them.
