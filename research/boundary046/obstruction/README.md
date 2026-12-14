# The rooted obstruction and a seven-region reduction

The [proposed universal rooted test](../../boundary045/branching/FOUR.md)
is false. The exception has a useful feature. Its paths between
**every** pair of ports are rich enough to use the whole region
as a site in the next test. The same idea handles two exceptions
with vertices of degree four.

Write $P_0=\{4,8,16,32\}$, let $P$ be any set of powers of two
at least four containing $P_0$, and put
$D(G)=\sum_u(3-\deg_G(u))_+$. All graphs here are finite and simple.
A high vertex has degree at least four.

**Theorem.** Suppose $G$ is nonempty, $D(G)\le2$, and $G$ has
no simple cycle of length in $P$. Then there is a 3-connected
graph $Q$ with every three-edge cut isolating a vertex, and a
cubic root $v$ with three cubic neighbors, with the following
properties.

1. The high vertices of $Q$ are independent. If $Q$ is cubic,
   its order is at least **20**. Otherwise its order is at least
   **15**. If $64\in P$ and $Q$ is cubic, $Q$ is nonplanar.
2. $G$ contains a subgraph $F$ obtained from $Q-v$ by replacing
   each cubic site by one of the seven regions below with arbitrary
   assignment of its incidences. Each high site stays a singleton.
   Exactly the three incidences facing $v$ are unused. Every simple
   cycle of $Q-v$ misses $P$ over its entire summed interval of
   vertex counts with the actual incidence assignment.
3. Every nonempty proper subset of $V(F)$ induces a graph of
   deficit at least three, with equality only for a region on
   the list. In particular equality entails order at most 15.
4. **If $D(G)\le1$, $Q$ is a topological minor of $G$.** The
   construction provides an actual exterior tree to the three
   ports of $F$. The lifted intervals in item 2 use the seven
   regions, independently of the lengths in this subdivision.

Thus, for example, a graph of minimum degree three with no such
large rooted topological minor has a cycle of length in $P_0$.
There is no restriction on the order or maximum degree of $G$.
With $P=P_0\cup\{64\}$ one need only exclude the **nonplanar**
members of the cubic part of this minor test, alongside the
irregular part. The separate [planar theorem](../gaps/README.md)
uses a different choice of $F$.

## What failed

Delete one vertex of $K_{3,3}$ to get $K_{2,3}$, and expand
**one** of its two degree-three poles to a triangle, attaching
the three old edges at distinct vertices. Call the result $K$.
Every cycle outside the triangle uses the two poles and exactly
two of the other sites. A cycle crossing a three-edge boundary
uses precisely two crossing edges, so there are no other
possibilities. The cycle lengths are exactly **3, 5 and 6**.

Even the proper tight subset condition in the
[four-piece version](../irregular/README.md) allows this
example. Its cubic completion has three edges leaving any
deficit-three subset away from the root. On a proper nonempty
subset of $K$ equality requires odd order. Order three forces
a triangle, and order five would have a complementary triangle
containing the root, whose neighbors are independent. Order
one gives the singleton. The lower deficit bound follows from
3-edge-connectivity of the completion, obtained by a triangle
expansion of $K_{3,3}$.

This is [the first order-seven pattern](../../boundary041/repairs/CORE.md#the-smallest-possible-patterns)
already seen in this project. Its role here is to refute the
stronger proposed **rooted** claim. It has three degree-two
vertices. It gives no counterexample to Erdős 64. Indeed between
any pair of these vertices we can take 3 vertices via the ordinary
pole, 4 or 5 via the triangle, and 6 or 7 using both poles and
the third terminal. Closing through a new common neighbor
gives both 4 and 8.

## Seven exact regions

Keep the [four original pieces](../../boundary045/branching/FOUR.md)
$1,3,7,15$. Add $K$ above and the following two graphs $A,B$.
Use vertices numbered from 1. The ports in these displays are
$1,2,3$. A word $ij$ denotes one edge.

* For $A$ use six vertices and edges
  $14,15,24,25,34,36,46,56$, then expand vertex 5 to a triangle.
* For $B$ use eight vertices and edges
  $14,15,26,27,36,38,45,47,48,56,78$.

Each nonsingleton has three distinct degree-two ports and all
other degrees at least three. Here are the exact numbers of
vertices in a simple path between any given two ports, including
the ends. At a singleton the two incident edges simply meet.

| Region | Counts |
|---|---|
| 1 | $[1,1]$ |
| 3 | $[2,3]$ |
| 7 | $[3,7]$ using its singleton port, $[4,7]$ otherwise |
| 15 | $[4,15]$ using its singleton port, $[6,15]$ otherwise |
| $K$ | $[3,7]$ |
| $A$ | $[3,8]$ |
| $B$ | $[3,8]$ for pair $2,3$, $[4,8]$ otherwise |

The [original table](../../boundary045/branching/FOUR.md#the-complete-calculation-at-a-tetrahedron)
and [direct enumeration](regions.py) prove the entries.
In particular $A$ and $B$ have internal cycle lengths exactly
$3,5,6,7$. Assign $K,A,B$ the common label 7 when using the
four smaller intervals $[1,1],[2,3],[4,7],[6,15]$.

## The choice of the graph with two terminals

For $D(G)\le2$ take $H$ as in the
[irregular construction](../irregular/README.md#creating-three-ports)
without the planarity condition. We need two nonadjacent
terminals $x,y$ of degree two, all other degrees at least three,
independent high vertices, and deficit at least three on every
nonempty vertex-proper subgraph.

For $D(G)\le1$ we can keep these requirements **and** a simple
$x$–$y$ path in $G$ using no edge and no internal vertex of $H$.
Here is the local form of the [return argument](../../boundary034/rotations/BRIDGE.md).
Take a nonempty subgraph $L$ of $G$ minimizing order, then edges,
subject to $D(L)\le1$. High vertices are independent by edge
minimality. Every nonempty vertex-proper subgraph has deficit
at least two. At equality it has two degree-two vertices, since
peeling a leaf decreases deficit.

If $L$ is cubic, deleting one edge provides two terminals and
a return. If $D(L)=0$ and there is a high vertex, deleting an
incident edge contradicts edge minimality. In the remaining
case remove the unique degree-two vertex. Both neighbors were
cubic by order minimality and the two-edge path is a return.
Choose a smallest-order subgraph $H$ of $L$ with two terminals,
all other degrees at least three, and such a return in $L$.
Put $J=H+xy$. To justify the proper-subgraph bound even before
proving nonadjacency, regard $xy$ as a separate added edge.

Suppose a proper induced subgraph has deficit two with ports
$p,q$. If it contains $x,y$, the old return works. Otherwise
each port has a neighbor in the complement in $J$. A component
there touching both gives a return, replacing the artificial
edge if needed. If there is no such component, some component
touching a port contains neither $x$ nor $y$, as the missing
terminals are together. Add that whole component. Its vertices
regain full degrees and one port gains an edge, violating the
minimality of $L$ since another component is still omitted.
This is the [proper-subgraph argument](../../boundary039/minimum/README.md#subgraph-minimality-while-keeping-the-return).
Now adjacency of $x,y$ is impossible since deleting both would
leave a nonempty graph of deficit at most two.

## Selecting the first region outside the list

In either construction $F_0=H-x$ has deficit exactly three.
Its three ports are $y$ and the two neighbors of $x$. It is
too large to be a singleton, and every other listed region
has a passage between those two neighbors with vertex count
3, 7 or 15. Closing through $x$ is forbidden. Thus $F_0$ is
outside the list.

Take a least-order induced subgraph $F$ of $F_0$ with deficit
three outside the list. Every proper nonempty subset has the
property in item 3. All subgraphs have deficit at least three.
The [completion and contraction proof](../irregular/README.md#completion-and-contraction)
through its construction of $Q$ applies unchanged. In detail,
$F$ has three distinct ports since peeling a leaf or an
isolated vertex would decrease deficit. Adding a root $v$
adjacent to the ports gives a 3-connected graph by the
deficit bound. Contract shores of nontrivial three-edge cuts
away from $v$ until none remain. Every contracted vertex
expands back to a proper subset of $F$ of deficit exactly
three. Thus it represents one listed region, with one cut
edge at each port. Nothing requires the internal degrees of
a contracted region to be at most three. Each uncontracted
vertex retains its old degree and the surviving high vertices
are independent. Root neighbors stay cubic. A cycle avoiding
$v$ uses disjoint regions once each, and concatenating simple
passages with the connecting edges realizes every integer
between the sums of the two endpoints as a simple cycle length.

When the return is available, each port except possibly $y$
has a neighbor outside $F$ in $H$. Each component there
touching a port contains $x$ or $y$. Otherwise adding it to
$F$ reduces deficit and still omits $x$. Join the components
containing the missing terminals by the return, or use it to
reach $y$ itself when $y$ lies in $F$. Attach the other ports
by one edge each, using the same component if necessary.
A minimal tree connecting the three ports has precisely those
leaves and no internal vertex in $F$. This is the
[exterior tree argument](../../boundary041/repairs/CORE.md#an-exterior-tree-from-the-omitted-terminal).
Its branch vertex realizes $v$. Inside each nonsingleton site
choose a minimal tree connecting its own three ports. The
median of the three ports can itself be a port, giving a
zero-length local arm there. Joining these arms along the
distinct linking edges realizes a subdivision of $Q$ in $G$.
This proves item 4.

## Why no small core remains

For $Q=K_4$ the cyclic join of the three regions has to use
labels $111,133$ or $177$ by the [three-term calculation](regions.py).
The first two produce regions 3 and 7. In $177$, either 7-label
having upper endpoint 8 would give $1+7+8=16$. A lower endpoint
3 at either would give $1+3+4=8$. So both are original 7s
using their nondistinguished pair, giving region 15.
All cases contradict the choice of $F$.

Every other $Q$ has no all-cubic triangle by the cut property.
In order six the cubic case is $K_{3,3}$. The
[four-term calculation](../small/README.md#why-the-lower-bound-matters)
leaves only two assignments up to symmetry. One gives region
$K$. The other has poles labeled 1 and 7, and terminals all
labeled 3. At least one pair at the 7-label admits count 3,
even for region $B$. All three pairs occur on cycles and
$1+3+2+2=8$. Cubic orders 8 through 18 are excluded by the
[small core theorem](../small/README.md), whose improvement to
32 needs only the true turns at the 15s. The [wheel theorem](../wheel/README.md)
excludes all planar cubic cores when $64\in P$.

In the irregular case through order 14 the
[exhaustive test](#irregular-coverage) leaves only the two
assignments producing $A,B$. Neither contains even a site
labeled 7 or 15, so there is no further substitution ambiguity.
This finishes the proof.

## Irregular coverage

[check.cpp](check.cpp) handles a superset of the required
graphs, dropping even connectivity. Number the root 0, its
three cubic neighbors $1,2,3$, the other cubic vertices
$4,\ldots,k-1$ and the high vertices $k,\ldots,n-1$.
Use every $5\le n\le14$ and $4\le k<n$. The only conditions
besides these degrees are independence of high vertices
and absence of triangles with three cubic ends.

Process rows of cubic vertices successively. All earlier rows
are fixed. Choose the remaining neighbors of the current
vertex in increasing order from later vertices. Pairs among
$1,2,3$ are forbidden by the root triangle. A future cubic
vertex cannot be full or already share an earlier neighbor
with the current vertex. All processed vertices are cubic,
so such a shared neighbor gives a forbidden triangle. A high
vertex needs at least four neighbors, all cubic. Its remaining
need cannot exceed the number of unfinished cubic rows, and
their total available degree must cover all such needs.
When those rows are finished the entire graph is determined.

To verify both ordering tests at once, take the lexicographically
least list of adjacency masks over permutations preserving the
numbering classes. Bit $i$ has value $2^i$. The three terminal
rows must be nondecreasing since interchanging two terminals
preserves the root row and they have no edges among them.
Within each later class, vertices with identical earlier
neighborhoods must be chosen in an initial segment at the
current row. Otherwise interchanging a selected vertex with
an earlier skipped one would lower this row and preserve
every earlier row. The recursive `choose` enforces this by
skipping the rest of an equal group only on the branch
omitting its first available member. A least numbering is
therefore represented. Some duplicates are harmless.

For each graph `walk` starts at every nonroot vertex,
extending simple paths using no smaller vertex. On at least
three vertices with a closing edge it stores the vertex set.
Continue past possible closures. First use only cycles of
order at most six. If any assignment survives, start over
with **all** cycles and **all** assignments. The masks
`used` record the sites already assigned to each label,
including all high vertices at label 1. In a greedy ordering
of the remaining sites, `last` stores each cycle at its last
site. Every cycle has a cubic site since the high sites are
independent. For each count vector of the earlier labels the
table `allowed` gives exactly the choices for this last site
whose summed interval misses $P_0$. Intersecting these masks
and trying each remaining bit discards no surviving assignment.

All vertex masks use at most fourteen bits. Table indices
count already assigned sites of a cycle in $Q-v$. The
64-bit counters cover the recorded totals. [counts.txt](counts.txt)
gives all nonroot rows and label indices for every surviving
numbering, in label order $1,3,7,15$. [regions.py](regions.py)
checks these rows by explicit port and nonport permutations,
including the expanded triangle site. It then enumerates all
simple paths and cycle closures on the three exceptional
regions and all common three- and four-term multisets.
[regions.txt](regions.txt) records that output.

Run `python3 evidence/replay_boundary046.py` from the
repository root to compile and regenerate both graph checks,
the exceptional regions and the two plane certificates.
The [exterior constraints](EXTERIOR.md) give a further
restriction for a globally minimum graph.
