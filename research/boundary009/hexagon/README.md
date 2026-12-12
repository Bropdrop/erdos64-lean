# Testing a hexagon by smaller replacements

These are hand proofs for the cubic branch of the
[minimum in the terminal formulation](../../../docs/TERMINAL_SELECTION.md).
Suppose $B$ is cubic, has no simple dyadic cycle and has girth six.
Every nonempty graph of strictly smaller order with total positive
deficit from degree three at most one must contain a simple cycle of
length $P=2^k$, $k\ge2$. The power may vary between tests.

Fix any hexagon $v_0\ldots v_5$ in cyclic order. There is no chord and
the six outside neighbors $z_i$ are distinct. Otherwise an arc of at most
three edges gives a cycle of length at most five. Write $X$ for the graph
after deleting all six $v_i$. Its six degree-two vertices $z_i$ are the
ports. All other vertices are cubic. A pair of ports at circular distance
$d$ has routes through the hexagon of lengths $2+d$ and $8-d$,
including both spokes.

## A bipartite component with four ports

Any bipartite component $H$ of $X$ contains at least four ports by the
[bipartite deficit bound](../../boundary006/rooted/README.md). The
minimum is 2-connected, so no component has just one port. In the
four-port case the other two ports belong to one nonbipartite component.
Counting degrees in the two parts of $H$ gives $3n_0-t_0=3n_1-t_1$,
where $t_i$ counts ports in a part of size $n_i$. Thus four ports split
two against two. Call the colors A and B.

**Restrictions.** No three consecutive occupied slots alternate colors.
If the two vacant slots are opposite, the colors on the four occupied
slots cannot be those inherited from a proper coloring of the hexagon.

For both proofs, discard everything except $H$ and add a small graph
joined to each port by exactly one edge. A forced dyadic cycle cannot
stay in $H$ or in the added graph. Its routes through the added graph
use either two or four spokes, since each crossing changes sides. With
two spokes its route length must be odd between opposite colors and
even between equal colors. With four spokes there are two disjoint
routes, and the total length of those routes must be even. Indeed the
two remaining paths in $H$ have even total length by the two-against-two
split. Replacing the routes by internally disjoint hexagon routes with
the same pairing and the same **total** length gives a simple cycle
in $B$. The interiors lie outside $H$, and the incidences still form
one cycle since the pairing is unchanged.

* Suppose $b,c,d$ occupy consecutive slots with colors B,A,B. Let $a$
  be the other A. Add a path $x,y,z$ on three fresh vertices.
  Join $a,b$ to $x$, $c$ to $y$ and $d$ to $z$. Only $z$ has degree
  two. In the one-route case the lengths for $ab,ac,ad$ are $2,3,4$,
  all of the wrong parity. The other three lengths $bc,cd,bd$ are
  $3,3,4$, realized exactly by the original consecutive slots. Two
  disjoint routes could only pair $ab$ with $cd$, of odd total
  $2+3$. Thus the forced cycle gives a contradiction.
* Rotate so that slots 0 and 3 are vacant. Write $a,b,c,d$ for the
  ports at 1,2,4,5. The inherited colors are A,B,B,A up to exchange.
  Add a fresh triangle $y,u,w$ and a fourth vertex $x$ joined to $y$.
  Join $a,b$ to $x$, $c$ to $u$ and $d$ to $w$. All degrees are
  three. A single $ab$ route has wrong parity. For $cd$ the routes
  have lengths 3 and 4, of which only 3 works. From $a$ or $b$ to
  $c$ or $d$ the lengths are 4 and 5. Parity selects 5 for $ac,bd$
  and 4 for $ad,bc$. These are exactly the required lengths through
  the hexagon. Two disjoint routes can only pair $ab$ with $cd$.
  The even option totals $2+4=6$. Replace it by the two disjoint
  routes on slots $1,2$ and $4,5$ of lengths $3+3=6$, again
  a contradiction.

Both added graphs have fewer than six vertices. These arguments need
no assumption on lengths in the other component.

## When the entire exterior is bipartite

In this case $X$ is connected by the same deficit bound. The degree
count gives either a single color on all ports or three of each.
A fully alternating coloring is impossible since it extends over the
hexagon and $B$ cannot be bipartite. Indeed removing a vertex of a
bipartite cubic $B$ leaves a bipartite proper subgraph of deficit three.

A system below means an unordered pair of vertex-disjoint simple paths
in $X$ between four distinct ports, with no orientations specified.
Other ports may appear inside a path. The following counts concern
distinct systems, without requiring disjointness between systems.
In either color split
we force **at least eight systems on at least five endpoint sets**,
of total length in $\{P-2,P-1,P\}$.

**One test for all fifteen perfect matchings.** Fix any perfect
matching of the six ports. Join each equal-color pair by an edge,
and identify each opposite-color pair, dropping loops.

There is at most one original edge among the ports. Indeed girth six
forces any such edge to join slots opposite each other. Two such edges
together with four spokes and two disjoint single edges of the hexagon
would give a cycle of length eight. Hence at most one loop is dropped
and no two distinct merged vertices have parallel edges. No other
vertex is a common neighbor of a pair being merged because its members
have opposite colors. Added edges are new and touch only unmerged ports.
Thus a merged degree is four, or two for the possible adjacent pair.
All remaining degrees are three. This smaller simple graph has deficit
at most one.

In a forced dyadic cycle count each new edge used and each **switch**,
meaning a visit to a merged vertex where the two incidences use
different original ports. The count is positive since otherwise the
cycle lifts unchanged to $X$. It is even. Traversing the cycle in
original colors, ordinary edges change color, new edges preserve color,
and a switch changes color without consuming an edge. The cycle length
is even, so the number of new edges plus switches is even. Each matched
pair contributes at most one by simplicity. Thus exactly two contribute.

Cut at these two places, deleting used new edges and splitting the
switches. Any merged vertex visited without a switch lifts to a single
representative. The result is a system of total length $P-j$, where
$j$ is the number of new edges used. Its paths are vertex-disjoint
by simplicity, with four distinct endpoints from the two contributing
pairs. Each path joins one of those pairs to the other.

The omitted endpoint pair of any fixed system must be the third edge
of the matching. It belongs to only three perfect matchings. Thus
covering all fifteen requires at least five endpoint sets. For a
fixed system only two of those three matchings are possible, since
pairing the two ends of each path together would disconnect the
cycle. This proves the eight-system bound.

**Refinements by color.**

* If all ports have one color then every system obtained has total
  length $P-2$.
* With three of each color, the six perfect matchings entirely across
  colors give systems of total length $P$ on at least three endpoint
  sets. Each omitted pair belongs to at most two such matchings.
* The other nine perfect matchings in that split give at least five
  systems of total length $P-1$ or $P-2$. For every choice of one port
  from each part as the unique mixed pair, either the other four are
  endpoints of a system of total length $P-2$ with both paths joining
  opposite colors, or the chosen two and both remaining ports of one
  color are endpoints of a system of total length $P-1$ with the chosen
  two on different paths. The alternatives correspond to omitting the
  mixed pair or switching there.

These conditions on the exterior do not exclude an arbitrary nonbipartite
six-port component. Nor do the counts by themselves force a dyadic cycle.
