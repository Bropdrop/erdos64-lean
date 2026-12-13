# No cluster with all degree-two vertices regular

In the [size lemma](../size/README.md) additionally exclude simple
16-cycles. Then **every** cluster has an exception, so the bound
$|V(G)|\le3385k$ holds even at $k=0$. Here a cluster is finite,
simple and 2-connected, has no two vertex-disjoint cycles and has
no 4- or 8-cycle. The two path restrictions and the definition of
$k$ are exactly as in that lemma.

It suffices to exclude $k=0$. In this case every degree-two vertex
has a letter in the following alphabet of possible arm lengths.
$$
 D=\{1\},\quad E=\{2,3\},\quad P=\{3,4\},\quad T=\{2,5,6,7\}.
$$
For every simple path of length $d$ joining two distinct letters
$A,B$, no $d+a+b$ with $a\in A$, $b\in B$ belongs to $\{4,8,16\}$.
This tests all paths, including those longer than the shortest route.

## Why seven subgraphs suffice

A cluster that is a cycle is already excluded by the size lemma's
argument on runs and triangles. Suppress the degree-two runs as
there. The multigraph $J$ has no loop, has minimum degree three
and has no two disjoint cycles, counting a parallel pair as a
cycle. We claim it contains one of the following as a subgraph.

* Three parallel edges, two double edges sharing an end, or a
  triangle with one edge doubled.
* A $K_4$, a path on four vertices with an additional vertex
  adjacent to all four (a fan), a $K_{2,4}$ or a $K_{3,3}$ minus
  an edge.

In the presence of a double edge $uv$, deleting $u,v$ leaves
a forest. If empty, minimum degree forces a triple. Otherwise a
vertex of forest degree at most one has at least two edges to
the deleted pair. This gives another double or a triangle at $uv$.

Now suppose $J$ simple. A shortest cycle $F$ has length three
or four by the size lemma. Its complement is a nonempty forest,
since $F$ is chordless and the minimum degree is three.

For a square $abcd$, each forest leaf must touch an opposite
pair and an isolate is impossible by triangle exclusion. Two
leaves touching the same pair give a $K_{2,4}$ with the other
two vertices on the square. If $x$ touches $a,c$ and $y$ touches
$b,d$, the parts $\{a,c,y\}$ and $\{b,d,x\}$ give a $K_{3,3}$
missing at most $xy$.

For a triangle $abc$, an isolate or a leaf touching all three
would give a $K_4$. If leaves $x,y$ touch different pairs, say
$ab$ and $bc$, then $x,a,c,y$ is a path with hub $b$. Thus all
leaves touch the same pair $a,b$. Let $z$ be the forest neighbor
of a leaf $x$. It cannot touch $a$, since $c,b,x,z$ would form
a fan with hub $a$. Likewise it cannot touch $b$, so it is not
another leaf. Choose a different leaf $y$. If $z$ touches $c$
or is also the neighbor of $y$, the parts $\{a,b,z\}$ and
$\{x,c,y\}$ give a $K_{3,3}$ minus at most one edge. Hence the
forest neighbors of all leaves are distinct, and each has degree
at least three in the forest. Every nontrivial tree has at least
two more leaves than vertices of degree at least three, impossible.

## Replaying every expansion

Run from the repository root with

    python3 research/boundary017/cores/check.py

[The checker](check.py) first verifies the arm choices from
[the forest units](../../boundary014/forest/check.py). It then
generates every word on a straight run of zero to five letters
passing the path test along the run. Only the following survive,
so longer words are impossible by their first five positions.

    empty
    D E P T
    DD DP EE PD PT TP
    DDP PDD
    PDDP

The listed subgraph need not be induced. Expand each of its
edges in a fixed orientation using any of these 14 words, with
a fresh vertex for each letter. Branch vertices remain unlabelled,
even if their degree inside the subgraph is only two. No direction
or multiplicity is factored out. Reject duplicated direct edges
by simplicity. After every edge, from each vertex enumerate
simple paths by tracking the full visited set. Test returns to
the start at lengths 4, 8 and 16, and the endpoint restriction
for every pair of letters. A search to depth 16 suffices since
the arms are positive. A rejected prefix contains a permanent
obstruction, independent of later edges. These are the surviving
prefix counts in the edge order of the checker.

| Subgraph | Counts starting at the empty prefix |
|---|---|
| Triple | 1, 14, 10, 0 |
| Two doubles | 1, 14, 10, 14, 0 |
| Double on triangle | 1, 14, 10, 14, 0 |
| Complete on four | 1, 14, 51, 22, 43, 4, 0 |
| Fan | 1, 14, 51, 22, 43, 4, 6, 0 |
| Complete bipartite 2 by 4 | 1, 14, 51, 143, 72, 108, 30, 30, 0 |
| Complete bipartite 3 by 3 minus one edge | 1, 14, 51, 143, 72, 108, 30, 32, 0 |

Every occurrence in $J$ would have supplied a surviving expansion
inside the original cluster. This finishes the exclusion. This is
a finite check of local subgraphs with a written coverage proof.
