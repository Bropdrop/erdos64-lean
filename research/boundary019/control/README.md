# Completing the 59-vertex triangle control

Let $B$ be the [strengthened control](../../boundary018/TRIPLES.md)
for powers $8,16,32$. It consists of the outside 50-cycle numbered
$0,\dots,49$, a central triangle $50,51,52$ joined respectively to
$0,6,20$, and six detours. In increasing order of $x=0,6,20$, add
a triangle on each edge $(x+1,x+2)$ and $(x+3,x+4)$ by giving it a
new common neighbor, numbered consecutively $53,\ldots,58$.
There are 41 degree-two vertices called ports. The other 18 vertices
have degree three.

**Local extension theorem (computer-assisted).** Suppose a finite
simple graph with no simple cycle of length $4,8,16,32$ or $64$
contains $B$ as a subgraph. Suppose every vertex of $B$ has degree
three in this graph.

* At most four extra edges have both ends in $B$. Thus at least 33
  edges must leave $B$. Four is attainable for the internal matching
  alone.
* At least
  **26 distinct outside vertices** must touch $B$. Consequently a
  cubic graph containing $B$ and avoiding these lengths has order at
  least 86, by parity.

The ambient order is unrestricted. The second bound allows arbitrary
degrees away from the control.
This does not exclude an extension on more vertices, and a triangle
with the path lengths in the preceding argument need not contain $B$.
Even the existence of the six detours in those positions is an extra
hypothesis.

## Coverage

Each port has a unique unaccounted incidence. The possible attachments
are an internal edge between two nonadjacent ports, or an outside
vertex touching one or more ports. Distinct attachments have
disjoint port sets and different outside vertices. Ignore all other
edges, including any between outside vertices. Finding a simple cycle
in the retained subgraph suffices.

Write $e$ for the number of added internal edges and $n_k$ for the
number of outside vertices touching exactly $k$ ports. Counting ports
and then distinct outside neighbors gives

$$
41=2e+\sum_{k\ge1} k n_k,\qquad
\sum_{k\ge1} n_k=41-\left(2e+\sum_{k\ge1}(k-1)n_k\right).
$$

Thus an edge has weight two, a $k$-port star has weight $k-1$,
and one-port attachments can be dropped. The checker excludes
every simultaneous family of weight at least 16.

A two-port star joining consecutive vertices of the original 50-cycle
is called adjacent. There are at most seven such attachments. Otherwise
follow that cycle using all six old detours and any eight of these new
ones. The original cycle vertices remain distinct, the fourteen
inserted vertices are distinct from them and from each other, and the
length is $50+6+8=64$. No eligible adjacent pair crosses the numbering
cut at zero since zero is already cubic.

## Testing cycles

An internal edge supplies one route of length one. A star supplies a
route of length two between any two of its ports. A simple cycle using
that star selects just one such pair. A cycle using a specified set
of attachments consists of one route per attachment in cyclic order,
alternating with simple connecting paths in $B$. All endpoints of
different connectors are distinct, and the connectors must have
pairwise disjoint vertex sets, including their endpoints. These
conditions also suffice, since the only vertices on the routes other
than their endpoints are distinct and outside $B$.

The checker enumerates all simple paths from each port by extending to
unvisited neighbors. For each pair of ports it stores the possible
lengths grouped by the set of visited vertices among $0,\ldots,52$.
This compression preserves disjointness. If two connectors meet at one
of $53,\ldots,58$, at least one uses it internally because their
endpoints are distinct. That connector uses both its neighbors in $B$,
and the other uses at least one of them. The intersection is therefore
already detected on $0,\ldots,52$. All connectors here have positive
length. The length sets of disjoint connectors may be added independently.

The bit at position $d$ represents length $d$. Left shifts add a fixed
length, unions of shifts form sums of sets, and shifting the power mask
right by $d$ gives the lengths closing to one of the forbidden powers.
For one route the test uses one connector. For two routes it tries both
cross-pairings of the four endpoints. For three or more attachments,
`forbidden` fixes a first attachment and its direction up to reversal of
the cycle, then tries all remaining orders, route choices and directions.
It appends a disjoint connector before each new route and a final one
back to the first route. Vertices already used, the intended closing
endpoint and the next free endpoint cannot occur in an intermediate
connector. The final intersection test catches all earlier collisions.

## Exhaustive bounds

Every single route is tested. Every set of ports with all its pairs
surviving as length-two routes is tried as one star, by growing
cliques in increasing port order. No star with six or more contacts
survives. Two attachments are linked in the search
graph only when all combinations of their routes have disjoint endpoints
and pass the two-route test. Hence every actual simultaneous family is
a clique. The two searches then use the following stronger tests.

1. For internal matchings, append an edge in increasing index order and
   intersect the remaining candidates with its neighbors. Test every
   subset of three or more chosen edges containing that last edge.
   Earlier subsets passed at earlier stages. As the base has no forbidden
   cycle, this gives exact counts of viable matchings. The four-edge
   example $(34,53),(35,49),(38,44),(42,48)$ is also checked directly
   by the [earlier simple cycle traversal](../../boundary018/control.py).
2. For the exterior bound, use nonincreasing weights, putting
   adjacent attachments last. Enumerate increasing cliques as above.
   A family reaching weight 16 needs weight at least nine before the
   adjacent suffix, by the seven-detour bound. From weight nine onward,
   reject a family if **any** three- or four-attachment subset gives
   a forbidden cycle. These tests may retain infeasible cliques. No
   retained clique reaches weight 16. In particular no assumption that
   small subsets certify full compatibility is needed.

For pruning, `reaches` greedily partitions available candidates into
independent sets. At most one member of each may occur in an extending
clique, and the first member has greatest weight because indices are in
nonincreasing weight order. Summing those maxima gives an upper bound.
The test stops early only to allow further search. It applies both to
weight nine without adjacent attachments and weight 16 overall.

## Reproduction

Run `python3 research/boundary019/control/check.py` from the repository
root. This is a deterministic finite proof by replay with the Python
standard library. It has no search cutoff, solver dependency or
external classification input. It is separate from the Lean proofs.

```text
edges, other pairs, adjacent pairs 82 133 32
stars by contact count [(3, 173), (4, 54), (5, 1)]
internal matchings [(0, 1), (1, 82), (2, 908), (3, 813), (4, 130)]
exterior nodes 109625 maximum savings at most 15 outside neighbors at least 26
```

The remaining local question is whether the required outside neighbors
can themselves receive their remaining incidences in a finite cubic
extension avoiding every power. The present test discards those
incidences. The lower bound 26 is not asserted sharp.
