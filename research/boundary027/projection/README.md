# Four pairwise intersecting ten-cycles

Use the alternating shared edges of [packet 026](../../boundary026/README.md),
allowing arbitrary triangles in the intersection graph $H$. There
is no girth assumption on the ambient simple graph $G$.

**Theorem.** If $H$ contains a $K_4$, the union of the four
corresponding ten-cycles contains a simple cycle of length 4, 8
or 16. This is a finite computer-assisted result, independent of
the labels and of all other faces.

The proof uses only that each pair of the four faces shares exactly
one edge and its endpoints, with the six shared edges disjoint,
and that the three shared edges on each face belong to the same
alternating set of five positions. Under the packet assumptions
the shared edges are disjoint. Indeed a vertex on a face lies on
a unique shared edge there, and only two faces contain that edge.
Any third face through the vertex would meet the first along the
same edge, impossible.

## Projection and completeness

Label the four faces $0,1,2,3$ and their six shared edges by
the lexicographic order of unordered pairs. In each face fix the
first of its three shared edges as the starting edge and choose
the cyclic direction in which the other two occur in increasing
order. This works independently at each face. The three gaps in
the alternating positions are positive integers $a,b,c$ summing
to five. There are six possibilities. The portions of the face
strictly between the shared edges have lengths
$$
                          2a-1,\quad 2b-1,\quad 2c-1 .
$$
They connect the terminal vertex of one shared edge to the initial
vertex of the next. Their interiors are disjoint from one another
and from all shared edges by the pairwise intersection assumption.
Edges shared with faces outside this four-face family are kept
inside the corresponding portions.

Keep the twelve endpoints, retain each common edge once with
length one and replace these twelve portions by edges carrying
their lengths. At shared edge $j$ use vertices $2j,2j+1$ in
traversal order on the lower-indexed face. The other face uses
them either in the same order or in reverse. These six independent
bits exhaust all identifications after the choices of directions.
Thus $2^6\cdot6^4=82{,}944$ assignments suffice. Isomorphic
duplicates cause no problem.

For each bit pattern [check.py](check.py) builds the twelve-vertex
graph and enumerates simple cycles by extending a path from its
least vertex, allowing the return edge only in one orientation.
For every gap assignment it finds a witness and checks its vertices,
adjacency including closure, and sum of edge lengths. Expanding that
witness gives a simple cycle in $G$ of exactly that length since
the twelve paths have disjoint interiors away from the retained
vertices. The check exhausts every assignment and exits on any
failure. Run from the repository root

~~~sh
python3 research/boundary027/projection/check.py
~~~

The first witnesses have lengths 4, 8 and 16 in respectively
511, 6,725 and 75,708 assignments. This counts the chosen witnesses
in traversal order, without claiming that a witness is shortest.

## Consequence for exterior contacts

In a failure every triangle of $H$ has an exterior neighbor
adjacent to just one of its corners. The three corners send nine
edges outside the triangle by 5-regularity. Each outside vertex
receives at most two of these by the theorem. As nine is odd,
some outside vertex receives exactly one. Thus any 24-cycle
on the triangle union using all nine exterior shared edges can
be extended to a simple 32-cycle. Replace the edge belonging to
that single neighbor by the remaining nine edges of its face.
The neighbor meets the union only along the replaced edge.
