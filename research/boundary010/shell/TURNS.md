# Many terminal pairs require a long detour

A turn is an unordered pair of incident edges. Say it is covered
if a simple hexagon uses both. A vertex is full if all its turns
are covered.

**Theorem.** Let a finite nonempty cubic simple graph on $n$ vertices
have girth at least six and no simple cycle of length eight or sixteen.
If it has $f$ full vertices then
$$
 3f\le n,\qquad
 \#\{\text{uncovered turns}\}\ge n+f/3 .
$$
No partition, connectedness or minimality is required.

**Consequence for the [one-exception minimum](../../../docs/TERMINAL_SELECTION.md).**
In C, if triangles and pentagons are absent, at least $n+f/3$
choices of a root $r$ and an unordered pair $x,y$ of its neighbors
force a simple $x,y$ path of dyadic length at least eight **avoiding
$r$**. Indeed for each uncovered turn delete $r$ and identify $x,y$.
The vertices are nonadjacent with no remaining common neighbor.
The merged vertex has degree four and the third neighbor of $r$
is the sole degree-two vertex. A dyadic cycle forced by minimality
must open to a simple $x,y$ path of the same length in the deletion,
since otherwise that cycle occurs in the original graph. Length
four would cover the turn. Thus each indicated turn belongs to
a cycle of length $P+2\ge10$ with $P$ dyadic. The paths are indexed
by their turns, and one cycle may serve many of them.

## The two patterns at a full vertex

Let $r$ be full. Its ball through distance two is the cubic tree
of depth two by girth. Call the three neighbors arms and the six
vertices at distance two leaves. A hexagon through $r$ uses two
arms, a leaf of each and a common neighbor of the leaves at level
three. Call that neighbor a join. If one join serves all three arms
we have a theta of three length-three paths between $r$ and that
join.

Otherwise choose one join for each pair of arms. These are distinct.
In any one arm the two chosen routes must use different leaves.
Otherwise join the leaves of the other two arms by the tree path
of length four and the two routes of length two through their
joins to the shared leaf. This gives an eight-cycle. Thus we see
the following graph, up to relabeling. There is a rim
$0,1,\ldots,11,0$ and the root 12 is joined to $0,4,8$. The leaves
are the odd labels. The graph displayed need only be a subgraph.

## Local check

We use the small exhaustive [path checker](local.py). It tests
specified simple paths in a partially known graph of maximum degree
three. At each step it tries every unused known vertex and one
fresh vertex, except that the specified end must appear exactly
on the final step. A missing edge can be added if both endpoints
have capacity and no existing simple path of lengths $2,3,4,7,15$
joins them. Those lengths would give a forbidden cycle. Unspecified
edges of the actual graph may be ignored. Every path in a possible
graph occurs in this check by numbering new vertices in order of
first appearance. The checker retains added edges for the duration
of each nested test. This is a bounded local argument, independent
of the order of the ambient graph.

In the theta label $r=0$, the join 7 and the three routes
$0,i,i+3,7$ for $i=1,2,3$. A hexagon covering the third edge at
1 together with the edge to 0 would require a four-edge path from 1 to
2 or 3, avoiding 0 and not starting via 4. Neither test has any
solution. By the symmetries interchanging paths and poles, every
internal vertex of this theta has at least two uncovered turns.
Three of the six leaves of the full root are internal to that theta.
For each remaining leaf its edge to its arm is on no hexagon, since
both turns using that edge at the arm have just been excluded.
The two turns using it at the leaf are therefore also uncovered.

In the rim, at leaf 1 the turn using its third edge and the edge
to 0 is called near, and with the edge to 2 it is called far.
Use the same definition at each leaf relative to its arm and its
join. A covering of the far turn requires a five-edge path from
1 to 2 avoiding 0. Indeed a hexagon has no chord by girth, so
the unused neighbor of 1 cannot occur elsewhere. The only path
in the check is
$$
 1,13,6,7,14,2.
$$
With it installed, there are no near coverings at any leaf and
no far coverings except at 1 and 7. The checks use the same
five-edge test with the other neighbor excluded.

Thus if any far turn is covered, no leaf is full and at least four
leaves have two uncovered turns. If none is covered, no leaf is
full either. We have proved in all cases that no two full vertices
are at distance two. In particular every vertex has at most one
full neighbor by girth, giving $3f\le n$.

To finish the case without far coverings, a covered near turn
necessarily makes its arm full. Indeed the path check from 1 to 0 excluding 2 has the unique
answer $1,13,14,15,11,0$, so the turn at 0 between the two
leaves is covered. Its other two turns are already covered by the
original rim pattern. At most one of the three arms can be full.
Hence at least four leaves have two uncovered turns here too.

Finally let $p$ count vertices with at least two uncovered turns.
Each full vertex has at least four such vertices at distance two.
Conversely from any vertex there are at most three full vertices
at distance two, at most one through each neighbor. Thus $3p\ge4f$.
The number of uncovered turns is at least $n-f+p\ge n+f/3$.

Run `python3 research/boundary010/shell/local.py` for the path checks.
The required terminal path for the full conjecture has length
$P-2$. The lower bound above concerns paths of length $P$.
