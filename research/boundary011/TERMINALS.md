# Prescribed even length between marked vertices

The calculation in [HUBS](HUBS.md#a-return-estimate) gives a
path criterion on its own. It works with two specified lengths
and arbitrary degrees. The threshold below is sufficient and large.

**Theorem.** Let $C$ be a finite simple graph of minimum degree two
with $E>0$ edges. Split its degree-two vertices into a marked set
$X$ of size $x$ and an unmarked set $Y$ of size $y$. Suppose no two
distinct marked vertices have a common neighbor. For any integer
$t\ge1$ with $2t$ strictly below the girth, the total weight of
oriented simple paths of length $2t$ between marks is at least
$$
                 2x^2/E-3\cdot10^6(2x/t+y).                     \tag{1}
$$
A path has weight $\prod_v 1/(d_C(v)-1)$ over its internal vertices.
If the right hand side is positive, some such path exists.
When all degree-two vertices are marked, $x>3\cdot10^6 E/t$
suffices. The restriction on common neighbors can be omitted if
the desired conclusion permits a path of length two as well.

Indeed the proof of (2) through (5) of HUBS uses precisely this
local neighbor restriction and minimum degree two. In (5) the
calculation holds for every integer $t\ge1$, since the smallest
time for the $V_3$ estimates is $t-1\ge0$. The midpoint formula
and Cauchy–Schwarz give (1), without assuming that the mass
vanishes. Strictly below girth the nonbacktracking paths counted
there are simple, including at the two endpoints.

**Simultaneous version.** For any set $Z$ hitting every such path,
the right side of (1) is at most
$(2t+1)\sum_{v\in Z}d_C(v)$. Indeed the initial mass per outgoing
directed edge is at most one. This remains so at each step, and
discarding paths without a marked final vertex only decreases it.
Charge visits to $Z$ at each of the $2t+1$ possible times. Thus
with maximum degree $D$ a maximal packing of vertex-disjoint such
paths has size at least the right hand side divided by
$D(2t+1)^2$, since its vertex union hits all paths.

For a root attached to every mark, take $t=2^{k-1}-1$, $k\ge2$.
A common neighbor already gives a simple four-cycle through the
root. Otherwise a positive bound gives a simple cycle of length
$2^k$ through it. The two- and three-terminal reductions have far
too few marks for the numerical inequality in large graphs. The
calculation instead helps when one chooses many possible
attachments at once, as in the high-vertex argument.
