# Shortest cycles without a prescribed partition

These results need no pentagons or chosen decomposition. They
concern finite simple graphs. A turn is a pair of distinct incident
edges. A covered turn is used by a shortest cycle. Write $g$ for
the girth and $P$ for the largest power of two strictly below $g$.
A graph with no dyadic cycle and minimum degree three has finite
girth and $P<g<2P$.

* [Forced continuations](general/README.md) work at **every**
  such girth without an upper degree bound, assuming the absence
  of a $2P$-cycle. On every shortest cycle there is a path of
  length $g-P+1$ for which each of its overlapping segments of
  length $g-P$ forces the other on all shortest cycles.
* If $g=P+1$ and $P\ge4$, a cubic graph in which every edge
  belongs to a shortest cycle contains a $2P$-cycle. Without
  coverage the same proof gives explicit lower bounds on the
  numbers of uncovered turns and edges. In a cubic one-deficit
  minimum, every uncovered turn must lie on a simple cycle of
  length $Q+1$ for some power of two $Q\ge2P$.
* For $g=P+2$ with $P\ge8$, the [exact coverage test](general/FACES.md)
  applies even in an irregular graph. For any choice of shortest
  cycles some vertex within distance $g-1$ of each vertex is
  noncubic or has a turn covered zero or multiple times, unless
  there is a $4P$-cycle.
* The [local contact argument](general/CONTACTS.md) allows turns to
  occur repeatedly. In a cubic graph of girth $P+2$ as above,
  suppose there is neither a $2P$- nor a $4P$-cycle. Then a vertex
  with every turn covered throughout its radius-three ball belongs
  to a simple cycle of length $g+1$. In particular a **bipartite**
  cubic graph of this girth with every turn covered has a simple
  $2P$- or $4P$-cycle. The order is unrestricted.
* [Two triples on one face](general/FIVE.md) give a further local
  obstruction even in the presence of $(g+1)$-cycles. It checks
  [25 weighted cycles](general/five.py) by exact addition of
  integer coefficients, valid for all $h=g/2\ge5$.

## A consequence for minima with missing turns

Consider the [one-deficit minimum](../../docs/TERMINAL_SELECTION.md)
in the cubic case and suppose $g=P+2$ with $P\ge8$. Let $b$
be the number of vertices outside all $(g+1)$-cycles. At least
$\lceil b/22\rceil$ vertices have a turn **requiring both a long
even cycle and a long odd cycle**, with the following precise meaning.

The local argument gives that many vertices with uncovered turns.
Take any such turn $x,v,y$. Delete $v$ and identify $x,y$.
They were nonadjacent and have no remaining common neighbor by
girth. The merged vertex has degree four, and the third neighbor
of $v$ is the only degree-two vertex. By minimality a dyadic cycle
exists and must switch representatives at the merged vertex. It
opens to a simple $x,y$ path outside $v$ of length $Q$ a power of
two. Adding the turn gives a simple $(Q+2)$-cycle. Girth and
noncoverage force $Q\ge2P$. Deleting $v$ and adding the edge
$xy$ instead gives a smaller graph of deficit one. Its forced
cycle must use this edge. Expanding it to the turn gives a
simple $(R+1)$-cycle with $R$ a power of two, $R\ge2P$ by girth.
These cycles are through the very same turn. There is no claim
that $Q=R$ or that the paths are internally disjoint.

In the irregular case both constructions still work at a cubic
$v$ if its third neighbor has degree at least four. Indeed the
third neighbor incurs no deficit, adding $xy$ restores both its
endpoints to their former degrees, and the identification gives
degree at least three even if one of $x,y$ had degree two.
If one of $x,y$ has degree two and the third neighbor is cubic,
identification alone still works, transferring the one deficit
to that third neighbor.

These are written proofs. The formal [path fan](../../Erdos64/PathFan.lean)
underlies the continuation argument. For the additional finite
calculation run `python3 research/boundary022/general/five.py`.
The unresolved issue is to force compatible intersections or
an exact total in graphs with missing turns, or to exclude the
other configurations allowed by the local restrictions.
