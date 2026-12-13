# A wide band at unbounded degree

Use a finite simple graph $G$ of total degree deficit from three at
most one. Let $D$ be any set of vertices such that $G-D$ has girth
at least $m$. Let $b$ be the number of edges between $D$ and its
complement. Suppose $G-D$ contains a family of vertex-disjoint
cycles, called blocks, of lengths in $[m,H]$ covering $W>0$
vertices. We do not require these cycles to form a maximal packing.

**Theorem.** For integers $3\le m\le H$ and $p\ge1$, suppose
$$
 m\ge10^{12}\sqrt{H\log_2 H},\qquad
 p\le \frac{m}{10^4\log_2 H},\qquad
 b+1+2|E(G)|/p\le 0.28 W.                                    \tag{1}
$$
Then $G$ contains a simple cycle of length $2^k$, $k\ge2$.
In either minimum case the degree sum $2|E(G)|$ in (1) can be
replaced by $4|V(G)|$, by the
[minimum edge count](DEGREES.md). No excess-degree term on the
blocks is required.

The [narrow-band proof](TRANSIT.md) used the girth directly to
exclude short paths between corners of the same block. Here such
paths can exist. We bound how many **starting corners** they spoil,
then apply the [length-sensitive theorem](../scales/WEIGHTED.md)
with $j=1$.

## Few corners admit a short shortcut

On a block $C$ of length $M$, call a corner bad if in $G-D$ it
has a simple path of length at most $3p$ to a different corner of
$C$ using no edge of $C$. The interior is allowed to visit other
blocks, and the path can stop upon first reaching another corner
of $C$.

**Claim.** Fewer than $0.01M$ corners of $C$ are bad.

Suppose otherwise and choose one witness per bad corner. The union
$Y$ of the block and these witnesses has at most
$M+(3p-1)M=3pM\le4H^2$ vertices since each witness adds only
its internal vertices. It has minimum degree at least two.
Each bad corner contributes at least one to the degree sum above
two per vertex, since its witness starts on a noncycle edge. Thus
$$
          |E(Y)|\ge |V(Y)|+M/200
             > \left(1+\frac{1}{800p}\right)|V(Y)|.
$$
For completeness, put $\epsilon=1/(800p)$ and take an
inclusion-minimal nonempty induced subgraph $Z$ of $Y$ having
more than $(1+\epsilon)|V(Z)|$ edges. For every nonempty subset
$S$ of its vertices, more than $(1+\epsilon)|S|$ edges meet $S$,
by subtracting the upper bound for the complement. In particular
the minimum degree is at least two, no component is a cycle, and
each chain of degree-two vertices has fewer than $800p$ vertices.
Indeed a chain on $a$ such vertices has just $a+1$ edges meeting
them.

Suppress these chains. The resulting multigraph has minimum degree
at least three and each edge expands to a path of at most $800p$
edges, allowing a closed path for a loop. Put
$d=\lceil\log_2(4H^2)\rceil$. A loop or parallel pair gives a cycle
of length at most two. Otherwise, if there were no cycle of length
at most $2d+1$, a radius-$d$ ball would be a tree with at least
$1+3(2^d-1)>4H^2$ vertices, impossible. Expanding one of the
cycles gives a simple cycle in $Y$, since distinct chains have
disjoint interiors. Its length is at most
$$
             800p(2d+1)\le 5600p\log_2 H<m,
$$
using $d\le3\log_2 H$ from (1). This contradicts the girth
and proves the claim.

## Directed departures after peeling

Use the terminal construction of [TRANSIT](TRANSIT.md). Erase
all block edges and attach one pendant terminal to each corner
having at least one remaining incidence. Start one unit at each
terminal, take uniform nonbacktracking transitions, and absorb at
$D$ or the next terminal. As in that proof the directed mass
reaching another terminal within $p$ original steps is at least
$W-1-b-2|E(G)|/p\ge0.72W$. This bound permits passage through
other corners in the interior. The paths are simple because of
girth and $p<m$, and the weights are symmetric by reversal.
The sum leaving any corner is at most one.

Delete every full path having a bad endpoint. In both directions
together this loses at most $0.02W$ by symmetry and the claim.
There can now be no full path back to its own block, by the
definition of bad. The undirected weight between different blocks
is at least $0.35W$. Repeatedly delete a block with current
incident weight strictly below $0.35M$, removing its incident
paths by their **endpoints**. Deleting all blocks would cost less
than $0.35W$, so some remain. Every retained block has at least
$0.35M$ good corners with a surviving departure.

From each such corner take one surviving path outward and stop
at the first subsequent visit to any retained block. This exists
by the final endpoint, and cannot be on the starting block by
goodness. The resulting directed routes have length at most $p$
and their interiors avoid the retained blocks. Truncation may give
a bad **arrival** corner, but we only prescribe departures at
the selected good corners. This distinction keeps the argument
valid even at a high-degree corner with many through paths.

## Applying the return argument

Two routes starting at distinct selected corners of one block
cannot intersect internally. Splicing and shortening would give
a simple path of length at most $2p$ between them using no edge
of the block. More generally at most one such starting corner can
have a route meeting any one specified route internally. Two hits
would give a path of length at most $3p$ via the segment between
the hits. Both conclusions follow from goodness.

For two retained blocks of lengths $M,N$, take one directed route
per selected starting corner on the first block leading to the
second, whenever there is one. Distinct routes have disjoint
interiors as just proved. For any two, the shorter arcs at the two
ends and these paths give a simple cycle of length at least $m$.
A common arrival corner needs no arc. Thus the sum of circular
distances between the endpoint pairs is at least $m-2p$. By
[packing diamonds](../scales/FLOW.md#packing-the-possible-contacts)
on the product of the two circles, there are at most
$$
                    2MN/(m-2p)^2 < 8MN/m^2
$$
such starting corners. These are precisely the three requirements
of the length-sensitive theorem with $\lambda=0.35$. Its simple
dyadic cycle proves the assertion.

No short path has been contracted in the final graph. Suppression
was used solely to bound the number of bad corners. In particular
the proof allows arbitrary degrees on and between the blocks.
Condition (1) still limits the cut to the vertices removed before
the band.
