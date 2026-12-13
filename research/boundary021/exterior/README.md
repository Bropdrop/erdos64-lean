# A two-step extension of the 17-link control

Let $B$ be the [92-vertex control](../../boundary020/four/WORDS.md#why-a-single-circuit-cannot-force-more)
built by [seventeen.py](../../boundary020/four/seventeen.py), with the same vertex
labels. Its 58 degree-two vertices are called ports. Let a finite simple
graph $G$ contain $B$ as a subgraph and have no simple cycles of lengths
4, 8, 16, 32 or 64. In particular $B$ need not be induced.

**Local extension theorem (computer-assisted).** If the vertices of $B$
all have degree at least three in $G$, the first two bounds in the
following table hold. For the third require degree at least three also
at the outside neighbors of $B$.

| Degrees on $B$ in $G$ | Ports with outside neighbors | Distinct outside neighbors | Vertices of $G$ counted through distance two from $B$ |
|---|---:|---:|---:|
| At least three | $\ge51$ | $\ge50$ | $\ge229$ |
| Exactly three | $\ge52$ | $\ge51$ | $\ge234$ |

There is no degree ceiling outside $B$ in either row. The corresponding
first row with one degree-two exception has bounds $50,49,226$.
In the last column all counted vertices outside $B$ use just one
first pick per port that needs one, then at most two more neighbors
per distinct first pick. The first picks there use the simultaneous
choice below. The second column of bounds on **distinct** neighbors
works for every choice of one neighbor per port needing one.

This is a restriction on an extension of this particular control.
It does not force the control to appear, or exclude all extensions.

## Single routes

A route of length $d$ between two distinct vertices of $B$ has all
internal vertices and all edges outside $B$. This includes an extra
edge for $d=1$. A route is eligible if no simple path in $B$
between its endpoints closes with it to one of the five forbidden
lengths. The [checker](check.py) finds the following.

* There are 88 eligible extra edges touching a port.
* There are 99 eligible unordered vertex pairs for $d=2$ in the
  whole control. Their graph is triangle-free. Thus **every**
  outside vertex has at most two neighbors in $B$.
* For port pairs the eligible counts at lengths 2, 3, 4 are
  respectively 37, 37, 36. At length four they contain no clique
  of size four.
* For a length-two eligible port pair $x,y$, there is no other
  port at eligible length four from both. There is at most one
  other port $z$ at eligible length three from both. The only
  triples $(x,y,z)$ of the latter kind are $(18,78,22)$ and
  $(23,78,19)$. Call these two pairs exceptional.

These facts involve paths with actual vertex distinctness. In
particular the absence of a common eligible endpoint is a
restriction even when other parts of the graph have high degrees.

## Choosing the contacts

Take every port incident to an extra edge in $G[V(B)]$ and
assign it to one such edge. Let $c$ count these assigned ports.
Use an item of type $E$ for each edge receiving at least one
assignment, recording the nonempty subset assigned to it. Two such
edges may meet even at a port. Every unassigned port needs an
outside neighbor.

Among the unassigned ports form a maximal matching of pairs
admitting a common outside neighbor. For each matched pair take
one such vertex as its first pick, and use an item $P$ of that
pair. Distinct pairs have distinct picks by the two-contact bound.
Let $p$ count these pairs. For every remaining port $x$, called
active, pick one outside neighbor $h_x$. By maximality these
single picks are all different and none is adjacent to any other
active port. They are distinct from the paired picks by the
two-contact bound. This counts $58-c-p$ first picks.

For the bound on first picks alone, one can instead choose the
neighbors arbitrarily and take as pairs just the repeated choices.
They are disjoint by the two-contact bound and the tests on $E,P$
below apply unchanged. We use maximality only in going farther.

## Counting the second picks

A nonexceptional paired pick has no adjacency to any other first
pick. Otherwise extending that adjacency back to the ports would
give a third port at eligible length three from both members of
the pair. Choose one further neighbor of each nonexceptional paired
pick. It lies outside $B$ by the two-contact bound, is not a first
pick, and is not shared with any other first pick. Sharing would
give eligible length four from both its ports to another port.
We omit exceptional paired picks altogether from the count, even
from the count of first picks. In particular this omission allows
us to count one later if it also appears as a second pick.

At each active port $x$ take two distinct neighbors of $h_x$
other than $x$. We record the following events.

* $B$ as an item type means a choice in the control, say $y$.
  This gives the route $x,h_x,y$. There is at most one such
  item per $x$ and its target cannot be an active port.
* $A$ records a pair of adjacent single picks when either uses
  the other as a choice. Charge two endpoints even if only one
  chose the other. This supplies the route $x,h_x,h_y,y$.
* $S$ records each pair of active ports whose single picks chose
  a common further vertex $z$ outside the control and different
  from all single picks. This gives $x,h_x,z,h_y,y$. The same
  pair cannot share two such vertices by square exclusion. A
  vertex shared by $k$ picks costs $k-1$ coincidences, at most
  the number of items $\binom k2$. No $S$ interior vertex $z$
  is a paired pick, since a paired pick can touch the single
  pick of at most one other port by the length-three test.

Thus we can start from $92+3\cdot58=266$ vertices, charging
the following savings to obtain a lower bound. For an $E$ item
let $u$ be its number of assigned ports.

| Item | Internal coverage | First-pick savings | Savings through the second picks |
|---|---:|---:|---:|
| $E$ | $u$ | $u$ | $3u$ |
| $P$ ordinary | 0 | 1 | 4 |
| $P$ exceptional | 0 | 1 | 6 |
| $A$ | 0 | 0 | 2 |
| $B$ | 0 | 0 | 1 |
| $S$ | 0 | 0 | 1 |

Indeed each nonexceptional pair supplies two vertices in place
of six, and an exceptional pair is charged the whole six. Each
active port starts with its single pick and two second choices.
The last three rows pay for every possible loss among them.

A single degree-two exception at an unassigned port can leave it
without a first pick, losing at most three vertices. Match and
choose on the ports still having outside neighbors in that case.
If the exception is a first pick, at worst one second choice is
lost. The route tests on the remaining choices are unchanged.
When the vertices of $B$ are exactly cubic, no $B$-type item is
possible, since every vertex of the control other than an active
port already has its three incidences accounted for by the
control, internal edges or paired choices. Each extra edge in
this case uses two ports assigned to it.

## Testing two items simultaneously

Build the graph of pairwise compatibility of the items in the
table. Its vertices include a separate $E$ item for each possible
assignment subset. Call the assigned ports of $E$ and the two
ports of $P$ removed. Each $A,S$ names two active ports, and
$B$ names its active source. Distinct items cannot remove the
same port or remove another item's active port. Do not allow
two copies of the same internal edge or a $B$ target that is
active in another item.

If two items do not share a named active port, their routes
have disjoint interiors in any realization. For two $S$ items
on four distinct ports, sharing $z$ would make a four-clique
at eligible length four, excluded above. All other cases follow
from distinct picks, the exclusion of paired picks as $z$, and
the exclusion of single picks as $z$. Endpoints in $B$ may still
coincide. Test both ways of joining endpoints across the two
routes by paths in $B$, allowing a trivial path at a common
endpoint. Reject a pair when two connectors with disjoint
vertex sets realize a forbidden total with the two routes.
All route endpoints belong to the connectors, so this makes
a simple cycle.

If the items share just one active port $x$, exclude two
$B$-type choices there. For the others take their routes
and omit the common end edge $x h_x$ from each. Concatenating
the remainders gives a simple route between their other endpoints
of length $d_1+d_2-2$. This is necessary unless both are $S$
items with the same $z$, when the two other endpoints have a
route of length four through $z$. In this case allow either
eligible length. In particular the test does not insist on
an invalid path going twice through $z$. With both active ports
shared we retain the combination $A,S$ without a further test.

## Coverage of the computation

For the path table, use the 13 unshared pentagons of the control.
For each endpoint pair omit the three interior vertices of the
four-edge detour between positions 1 and 2 on any such pentagon
whose detour interior contains neither endpoint. The three vertices
have no other edges in $B$. Any path using the detour must use it
in full and can shorten it to the direct edge. Enumerate every
simple path in this reduced graph by depth-first extension to
unvisited neighbors. Whenever the direct edge is used, add the
independent option of three more edges. This is exact for single
paths. The support recorded contains **all** the optional detour
vertices, even when the direct edge is used. Requiring two such
supports to be disjoint may miss a forbidden cycle, but every
rejection has disjoint paths for every choice of lengths.
For equal endpoints use only the trivial path. Bit $j$ in a length
set represents $j$ edges. Shifts add fixed lengths, and the mask
in `closing` selects precisely the compatible complementary lengths
for a forbidden total.

Every actual simultaneous set of items gives a clique. Maximize
the sum of each weight column independently in the necessary-condition
graph, ignoring zero-weight items. This is a relaxation. No
realization of extremal cliques is claimed. To see coverage in
`maximum`, keep a list ordered by nonincreasing weight. Include
each possible first member in turn, retaining later neighbors.
The pruning rule greedily partitions remaining vertices into
independent sets. A clique has at most one member of each such set
and the first member has maximum weight in it. Sum these weights
for an upper bound. An early exit while forming this bound only
requests further search. Stop a branch only if the resulting
upper bound cannot improve the best known weight. In the cubic
case discard the two impossible item types specified above.

## Reproduction

Run `python3 research/boundary021/exterior/check.py` from the root.
This takes only Python's standard library. The finite cases are
small enough for complete replay without checkpoint files.

```text
internal edges touching ports 88 admissible hub pairs 99
port pairs by route length [(2, 37), (3, 37), (4, 36)]
paired hubs with possible third port at length three [(18, 78, 22), (23, 78, 19)]
items [('A', 37), ('B', 118), ('E', 112), ('P', 37), ('S', 36)]
compatible pairs 21981
general stage 0 bound 7 nodes 23
general stage 1 bound 8 nodes 31
general stage 2 bound 37 nodes 5626
ports leaving 51 neighbors 50 order 229
cubic stage 0 bound 6 nodes 4
cubic stage 1 bound 7 nodes 8
cubic stage 2 bound 32 nodes 64
ports leaving 52 neighbors 51 order 234
```

## Adjacent attachments

With the [second leaf at block 1](../reduce/adjacent.py) the same
proof and item tests apply. Use `python3 research/boundary021/exterior/check.py --adjacent`.
The detour reductions now skip blocks 0 and 1. There are 98
eligible two-edge pairs in the entire control and 36, 45, 33
eligible port pairs at lengths two, three and four respectively.
The exceptional triples are $(13,77,17),(18,77,14),(18,78,22)$
and $(23,78,19)$. All four are charged six each if used.
The three maxima are $6,7,37$ in general and $4,5,28$ for cubic
degrees on the control. The two-step counts become 229 and 238.
The [disjoint-ball estimate](../reduce/README.md) adds 126 and
154 further vertices, respectively.
