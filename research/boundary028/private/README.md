# What a private edge cannot force locally

A **face** is a selected simple ten-cycle. A private edge belongs to
exactly one face. At a cubic endpoint of a private edge, the two other
incident edges must be used together by at least one face if the
family covers all edges. Can this opposite turn be used twice?

**Local counterexample.** For every radius $r$ there is a finite
simple graph of maximum degree three and girth ten with the following
properties.

* All vertices at distance at most $r$ from a distinguished face
  $A$ are cubic.
* The family of **all** ten-cycles covers every edge. Every member
  has a private edge, so this cover is both irredundant and unique
  among ten-cycle edge covers.
* On $A$ five edges are private, alternating with five edges of
  multiplicity three. At **both ends of every private edge** of
  $A$ the opposite turn occurs exactly twice.
* Every simple cycle has length $10+8t$ or $14+8t$ for a nonnegative
  integer $t$. Thus there is no dyadic cycle.

In particular, even propagating the edge-cover condition for any
fixed number of layers around a private edge does not exclude a
repeated turn there. The finite examples have vertices of degree
two beyond the prescribed neighborhood.

## Construction

Start with $A$. For each of its five alternating edges $uv$ take
new vertices $x,y$ and insert $xu,vy$. Join $x$ to $y$ by two
internally disjoint seven-edge paths. All new vertices are distinct,
also between different attachments. This is stage zero.

At this stage the six interior vertices of every seven-edge path
have degree two. Pair them consecutively along that path. At each
paired edge add a fresh nine-edge path between its ends, with eight
new internal vertices. This gives one more ten-cycle. For the next
stage pair the eight fresh vertices consecutively along each new
path and repeat. Each operation gives its two old endpoints degree
three and leaves their other incidences intact.

At stage $s$ there are exactly $60\cdot4^s$ vertices of degree two.
Every other vertex is cubic. At stage zero the nearest vertex of
degree two is at distance two from $A$. Each later stage moves the
nearest one at least one step farther out, since new paths have
both ends at the previous boundary and cannot shorten distances
between old vertices. Thus stage $r$ suffices.

## Cycles and multiplicities

At stage zero consider the subgraph consisting of $uv$ and its
attachment. It is a theta with three $xy$ paths of lengths
$3,7,7$. Its cycles have lengths $10,10,14$. A simple cycle
leaving this subgraph and using its interior must traverse from
$u$ to $v$ through a single seven-edge path and the edges $ux,yv$.
Indeed only $u,v$ attach to the rest, and a simple cycle cannot
visit either twice. Hence every cycle not confined to one such
subgraph goes around $A$ with some edges replaced by nine-edge
paths. Its length is $10+8t$ for some $t\ge0$.

In every later stage, a cycle using a new path either closes with
its paired edge or contracts to a simple cycle of the preceding
stage by replacing that path with its paired edge. The new paths
can be contracted simultaneously since the pairs are disjoint.
This accounts for all cycle lengths and shows inductively that
the only ten-cycles are $A$, the two short cycles in each theta,
and the faces explicitly added in the later stages.

On $A$ each alternating attachment edge $uv$ belongs to $A$ and
both short theta cycles. The opposite turn at $u$ uses $ux,uv$,
and exactly those two theta cycles contain it. The same argument
applies at $v$. No other edge of $A$ is shared. Each seven-edge
path keeps four edges private even after pairing, and each new
nine-edge path keeps five. Every edge is covered and no selected
cycle can be dropped.

The increasing union over all stages is an **infinite** cubic
graph with the same cycle restrictions. Every finite cycle is
already present at a finite stage. This explains the role of
finiteness in any attempted propagation. It does not produce a
finite counterexample to Erdős #64.

The [global counting argument](forced.md) gives the complementary
finite obstruction. In every ten-cycle edge cover of a finite cubic
graph of girth ten without dyadic cycles, linearly many vertices
either have a private incident edge and a repeated opposite turn,
or are incident to an edge covered at least four times.
