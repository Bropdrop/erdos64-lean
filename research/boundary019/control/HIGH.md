# Allowing high degrees on the control itself

**Local extension theorem without upper degree bounds (computer-assisted).**
Let a finite simple graph $G$ contain the [59-vertex control $B$](README.md)
as a subgraph. Suppose each vertex of $B$ has degree **at least** three
in $G$ and $G$ has no simple cycle of length $4,8,16,32$ or $64$.
Then at least **31 distinct ports have neighbors outside $B$**, and
at least **21 distinct outside vertices** touch $B$. In particular
$|V(G)|\ge80$. No degree restriction is made away from $B$.

The internal edges can now meet at a hub. Even a nonport can take
extra edges, so the matching proof for the cubic control does not
apply. The following counting argument retains those possibilities.

## Counting distinct covered ports

Let $F$ be the set of all edges in $G[V(B)]-E(B)$ with at least
one port endpoint. Ignore other added edges. Let $c$ be the number
of **distinct** ports incident with $F$. Every remaining port needs
an outside neighbor. Choose one such neighbor for each of the
$41-c$ remaining ports. A chosen vertex shared by $k$ ports gives
a $k$-port star, retaining only the chosen incidences. No star
touches a port covered by $F$. Distinct stars are disjoint. Write
$n_k$ for their counts.

We prove
$$
 c\le10,\qquad c+\sum_{k\ge2}(k-1)n_k\le20.
$$
The first inequality leaves at least 31 ports with a chosen neighbor.
The number of chosen vertices is $41-c-\sum_{k\ge2}(k-1)n_k$,
giving the second conclusion. Discarding edges elsewhere is safe
because the obstructions found in the retained graph are simple cycles.

## Coverage of the computation

[high.py](high.py) reuses the [star enumeration, weights and
clique bound](README.md) in [check.py](check.py), and generates a
new internal edge universe. It enumerates every unused unordered
pair of the 59 vertices touching a port, rejecting an edge if a
simple path in $B$ closes with it to a forbidden length. This leaves
154 possibilities. For each pair of added edges with distinct
endpoints, use both pairings of connectors as before. For two
edges sharing a vertex $h$, look for a path in $B-h$ between
their other endpoints closing with those two edges. In particular
the test allows arbitrary concentrations of edges at one vertex
unless it finds an actual forbidden cycle.

Enumerate every clique in this pair compatibility graph in increasing
index order, maintaining the union of its port endpoints. Each step
also intersects the possible outside stars with those avoiding the
new edge's endpoints and passing the two-route test with that edge
for every route of the star. This intersection can only lose stars
that are impossible with the current internal choices.

For each internal set, test if the stars left could raise the total
from $c$ to 21. The search in `can_save` enumerates increasing cliques
of these stars, using the weighted independent-set bound and the
seven-adjacent-detour bound from the cubic proof. The two bounds
depend only on the selected **disjoint** stars. Extra unused edges
or high degrees in $G$ do not affect the cycle with eight new
detours. The memoization key is the current total and remaining
candidate set. The search requires weight at least $21-7$ before
taking any adjacent two-port stars. This is a relaxation since it
may admit more than seven of them afterward.

Whenever $c>10$ or a star clique could reach 21, the program requires
a dyadic cycle using three or four of the internal edges and otherwise
only $B$. It stops with an error if it cannot find one. A successful
cycle test excludes every further extension of that internal set.
Even when both bounds hold at a node, the internal search examines
all its compatible children. The printed counts describe retained
sets at each coverage, which may include impossible ones.

## Connector details at repeated endpoints

The support of a path now records all visited vertices among $0$
through $52$ **and both endpoints**. Two positive-length paths
sharing a detour vertex as an endpoint of both will therefore fail
the disjointness test. If either visits the detour internally,
they already share a recorded neighbor, as in the cubic proof.
For the two-edge test at a common vertex $h\ge53$, the path
traversal separately accumulates lengths avoiding $h$ before
compressing supports.

For cycles through three or four added edges, enumerate their
orders and orientations as in [the original test](README.md).
Consecutive edges may meet directly. In that case the intervening
connector has length zero and records just their common vertex.
The search skips zero-length connectors at $53,\ldots,58$,
since a positive path visiting that vertex internally might omit it
from its compressed support. Skipping potential witnesses here only
weakens the rejection test. All retained connector supports must be
pairwise disjoint. Every edge endpoint is in one of the connectors,
with a single occurrence at the direct junction of two consecutive
edges. Thus every cycle used for rejection is simple.

## Replay

Run `python3 research/boundary019/control/high.py` from the repository
root. This computation uses the definitions from `check.py` directly.
It does not need its numerical result as an input.

```text
eligible edges 154 retained internal sets by coverage [(0, 1), (1, 84), (2, 1278), (3, 7164), (4, 21824), (5, 43939), (6, 62459), (7, 62821), (8, 44953), (9, 23241), (10, 9254)]
outgoing edges at least 31 distinct outside neighbors at least 21
```

The bound applies at any order but assumes this particular subgraph.
It does not force its occurrence in a hypothetical minimum counterexample
or prove that its outside neighbors cannot be extended further.
