# A six-edge parent where prescribed routing fails

There is a primitive cubic graph with a six-edge parent and four
children partitioning it, each with four or six outgoing edges,
for which both of the following happen.

* A specified pair of parent ports has no simple path in the parent
  visiting all four children.
* For a specified set of four parent ports **only one** pairing
  admits two vertex-disjoint simple paths in the parent visiting
  all four children between them.

All five regions are 2-connected and have distinct inner ports.
The example tests the port prescriptions of the
[routing theorem](../hyper/README.md) if the boundary limit there
is increased to six. It contains squares and is no obstruction to
the dyadic conclusion.

## The graph

Double every edge of $K_{2,3}$, with sides $\{t,v\}$ and
$\{a,b,c\}$. Replace each vertex by a disjoint cycle of length
equal to its degree, using one vertex per incident edge. At $v$
the neighbors in cyclic order are
$$
                           a,a,c,b,b,c .
$$
Number these six positions $1,\ldots,6$. Use order $a,a,b,b,c,c$
at $t$. At each of $a,b,c$ use order $t,t,v,v$. For each doubled
edge join first occurrence to first and second to second, in the
displayed linear lists. Denote the resulting cycles by
$R_t,R_v,R_a,R_b,R_c$. The parent is everything except $R_t$.
Its children are the four remaining cycles. Its six ports are
the two vertices adjacent to $R_t$ on each of $R_a,R_b,R_c$.

This is a simple cubic graph on 24 vertices. The parent is
connected and bridgeless since each satellite cycle has two
links to the central cycle. Thus it is 2-connected by the
subcubic degree bound. The same holds for each child.

To check primitivity, the doubled quotient has edge connectivity
four. Separating $t,v$ costs six edges, and keeping them together
costs four per satellite on the other side. Any cut splitting at
least two cycles costs at least four edges. If just one cycle
splits and intact cycles occur on both sides, at least two extra
edges cross between the intact cycles, since deleting one vertex
in the doubled quotient leaves a connected graph with all edges
doubled. If the intact cycles all lie on one side, the other side
has at least two rim edges leaving it and one additional edge per
vertex. Hence every nontrivial cut costs at least four and every
three-edge cut isolates a vertex. Also deleting at most two
vertices cannot disconnect the graph. Two remaining components
would each need three edges to the deleted set, exhausting its
capacity and forcing each component to be a singleton. In a
simple cubic graph a singleton needs three distinct neighbors.

## Two ports

Prescribe the two ports on $R_a$. A path between them visiting
all children would use both links to $R_v$ at each satellite.
Indeed each satellite has only these two links in the parent,
and the path has an even number of ends there and must reach
other children. Consequently all six vertices of $R_v$ must
use exactly one rim edge each. The only possibilities are
$$
            (12)(34)(56) \qquad\text{and}\qquad (23)(45)(61).
$$
In the first choice the two links to $R_a$ are joined directly
to each other, leaving no way for the path from $R_a$ to reach
the other satellites. In the second choice the links to $R_b$
are joined directly to each other, closing a separate circuit
through $R_b$. Both are impossible.

## Four ports

Prescribe the two ports on each of $R_a,R_b$. In either pairing
across the two satellites, each of the two paths must use a link
from $R_a$ and a link to $R_b$. A visit to $R_c$ also requires
both its links. Thus the same two perfect matchings on $R_v$
are the only choices. The first joins the two links from $R_a$,
the second those from $R_b$. Either prevents an across pairing.

The within-satellite pairing does work. Join the two ports on
$R_a$ by their rim edge. From the two ports on $R_b$ follow
disjoint rim edges to the vertices linked to positions $4,5$.
Use those links and rim edges $43,56$ on $R_v$, then join
positions $3,6$ by the two links to $R_c$ and the edge between
their ends there. These two disjoint paths visit every child.

The obstruction depends on the prescription. For instance a
single path can start on $R_a$, use positions $2,3$, cross
$R_c$ to positions $6,5$, and end on $R_b$, visiting all four
children. Nor does the example rule out other hypotheses on
the six-edge children or a different choice of regions.
