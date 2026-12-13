# Double links form a matching

Use the [pieces and classification](../../boundary029/pieces/README.md).
In the cubic girth-ten setting there, all ten-cycles are faces, each
edge lies on one to three faces, and each vertex has a missing turn.
Assume there is no 16- or 32-cycle. As before O is a face with no
wide run, and T consists of two faces each having just one wide run,
the same one.

**Theorem (computer-assisted).** Among the O and T pieces, the
double links taken together form a matching. Merge each linked
pair of T pieces with two links. Any two resulting blocks meet at
most once. The theorem permits faces outside these pieces.

In particular, if all faces belong to such pieces, the graph on
the blocks with the shared marks as edges is simple, with degrees
five, seven and ten. The blocks of degree ten can have either of
the two forms below.

## A lemma on marked graphs

The following version even allows two central marks to be linked.
Define four blocks, each with pairwise vertex-disjoint marked edges.

* O is a ten-cycle with five alternating marks.
* T has three paths of lengths 3, 7, 7 between common ends.
  Direct the short path one way and the long paths the other.
  Mark the middle edge of the short path as 0 and edges 2, 4, 6
  of each long path as 1, 2, 3 and 4, 5, 6 respectively. Use the
  direction of the corresponding path.
* B is two T pieces with marks $1,6$ of the first identified with
  marks $1,6$ of the second, respectively, both in reverse.
* U is two T pieces with marks $0,2$ of the first identified with
  marks $2,5$ of the second, respectively, both in reverse.

For B and U remove the identified marks from the list of marks,
keeping their edges in the block. Each block has exactly its mark
endpoints of degree two, with every other vertex of degree three.

**Lemma.** In a simple graph of girth at least ten with neither
a 16-cycle nor a 32-cycle, take two of these blocks, at least one
of which is B or U. Assume their intersection, including vertices,
is exactly a union of marks of each block, with the two lists
of shared marks matched by equality of edges. Then the blocks
share at most one mark.

To prove the theorem using the lemma, two double links incident
at a piece would give three distinct T pieces. The first two
pieces already give a B or U by the earlier classification.
Every additional meeting of this block with the third T is on
a free mark, because each mark can be shared with just one
other piece. The supposed second double link contradicts the
lemma applied to this block and the third T. This also accounts
for any links between the first and third pieces. Thus all
doubles form a matching. Now merge them. Meetings of the resulting
blocks are again exactly shared marks. For two unmerged blocks,
two links would have caused a merger, and for every other pair
apply the lemma again. If all faces are grouped, every mark must
be used exactly once by another block. This proves the degree
statement.

## Exhaustion for the lemma

Run from the repository root

~~~sh
python3 -B research/boundary030/doubles/check.py
~~~

Place the two blocks on initially disjoint vertices. In
[check.py](check.py), a link $(i,j,s)$ matches mark $i$ of the
first block with mark $j$ of the second, respecting their orders
if $s=1$ and reversing if $s=-1$. For O choose orders along the
cycle. For T use the specified directions. For B and U keep
the inherited orders of the free marks. Test all combinations,
without symmetry reduction within each row.

**Restrictions that survive additional links.** Links cannot
share a mark. Given two proposed links at distinct marks on
each side, take a simple path in the first block running between
the marks, meeting their vertices only at its ends. Do the
same in the second block. Join the corresponding ends directly
if they coincide and along the shared edge otherwise. This
gives a cyclically non-backtracking closed walk, regardless
of additional links. Indeed the two paths are simple inside
their blocks. A path edge used at a join is outside the shared
marks because distinct marks are vertex-disjoint and the path
avoids the other endpoint of its end mark. In particular the
two paths cannot use the same edge at a join. More meetings
elsewhere cannot affect this property.

Such a walk of length below twenty must be a simple cycle.
Otherwise splitting at a repeated vertex gives two nonempty
closed walks, each with no immediate reversal except possibly
at its base, and each therefore containing a simple cycle.
Their lengths must add to at least twenty.

For links $(i,j,s),(u,v,t)$ the routine `paths` uses depth-first
traversal to collect path lengths $p,q$ with endpoint indices
$x,y$ on the first side, $c,d$ on the second, each endpoint
index zero or one. The length of the walk is
$$
p+q+(x\mathbin{\rm xor}c\mathbin{\rm xor}[s=-1])
   +(y\mathbin{\rm xor}d\mathbin{\rm xor}[t=-1]).
$$
If this is less than ten or equal to sixteen, the links cannot
coexist. Keep a pair only if it passes every such test. This
filter makes no use of walks of length 32, which might have
repeated vertices.

**The complete list of links.** All links in any realization
must be pairwise compatible, forming a clique in the graph of
the retained pairs. Visit every clique of size at least two,
including nonmaximal cliques, by adjoining larger links in
lexicographic order adjacent to all those already chosen.
Regard each list as the *entire* intersection. Identify the
specified endpoints, leaving all other vertices distinct. The
resulting union must now embed in any realization with exactly
these links. The program finds one simple cycle of length 32
in every such union by a depth-first search with least vertex
first. It checks the witness length, distinctness of all vertices
and every edge including the closing edge against the original
face lists after identification.

| Pair | Individual links | Cliques of order 2 | Order 3 | Larger |
|---|---:|---:|---:|---:|
| OB | 100 | 0 | 0 | 0 |
| OU | 100 | 0 | 0 | 0 |
| TB | 140 | 404 | 0 | 0 |
| TU | 140 | 72 | 0 | 0 |
| BB | 200 | 1,708 | 96 | 0 |
| BU | 200 | 32 | 0 | 0 |
| UU | 200 | 96 | 0 | 0 |

All 2,408 cliques are excluded. This proves the lemma.

## Triangles and squares

**Further theorem.** Assume also there is no 64-cycle. Assume
all faces are grouped into O and T pieces
and merge the doubles as above. Color each O, T and B alternately
by two bits. For B this is possible since each of the two links
reverses two corresponding peripheral marks, so flipping the
coloring of one T suffices. Call a circuit balanced if it contains
a U, or otherwise if the alternating colorings can be made
consistent across all circuit links by flipping the colors on
individual blocks. A chord is a link between nonconsecutive
blocks.

A balanced triangle or balanced square cannot contain
B or U. In particular no triangle at all contains U.

Run

~~~sh
python3 -B research/boundary030/doubles/rings.py
~~~

The [checker](rings.py) uses the marked graphs and path function
from [check.py](check.py). The calculation up to the final
nine-edge extension also allows center-center links, but uses
the A/B hypotheses for ten-cycles.

### One lap and its parity

At one block take ordered distinct incoming and outgoing marks
$i,j$. Write $t=0$ if the identification with the next incoming
mark preserves endpoint order and $t=1$ otherwise. Form a two by
two matrix of sets of lengths. A simple path of length $p$ between
the marks, meeting their vertices only at its ends indexed by
$a,b$, contributes $p$ in entry $(a,b\mathbin{\rm xor} t)$ and
$p+1$ in the other column of row $a$. In the latter case traverse
the marked edge. Take the union for all paths. Multiply matrices
using addition of lengths and union of alternatives, that is
$$
              (XY)_{a,c}=\bigcup_b(X_{a,b}+Y_{b,c}).
$$
In the trace (union of the two diagonal entries) of a circuit
product, each length gives a simple cycle. The shared marks
at different links are vertex-disjoint. Only one path per block
is used, and absence of chords and multiple links ensures that
no two such paths have a further meeting. Thus lengths below ten,
16, 32 and 64 are forbidden. Ten is also forbidden. The cycle
uses at least one edge outside the links in each block so is
not a constituent face. Every ten-cycle in the union would be
a constituent face because it uses a private edge. Indeed the
nonprivate edges form disjoint paths and all ten-cycles are
counted in the A/B hypotheses.

For a segment without U, the $(0,0)$ entry has constant parity.
This is the change of color from one incoming mark's first
endpoint to the next such endpoint with the block colors matched
through the segment. The checker tests nonemptiness and constant
parity as well. A circuit split into two segments is therefore
balanced exactly when the parities match. For a segment with
U use a wildcard instead, allowing every pairing.

### Checking the matrices

Start with a B or U and split the circuit after the second block.
Generate all 304 distinct matrices counted separately by block
type. Take products in both possible segment lengths, keeping
the parity flag or wildcard. There are 41,210 two-block rows
including 34,852 attainable starting on B or U. For the right
segment index the rows by integers. For each matrix entry and
each length store a bitset of rows containing that length.
For a left row start with every right row of matching parity,
allowing wildcards. For every length $p$ at entry $(a,b)$ of
the left row, exclude all right rows with length $q$ at $(b,a)$
for any forbidden $p+q$. This checks every circuit since neither
the starting block nor the split discards any needed choice.

There are zero surviving pairs for squares. For triangles
there are 88 pairs of rows, all UO followed by O, as checked by
keeping every generating sequence of block types.

### The last free mark of U

Use the numbering of free marks in the code, starting at zero
and listing those from the first T and then the second T in
increasing original order. The last free mark 9 is originally
mark 6 on the second T. For UOO direct the circuit so the
incoming mark on U has index below the outgoing mark. Rotate
each O to use mark zero on entry. These choices leave 45 pairs
of U marks, four choices of outgoing mark on each O and eight
link orientations. Of these 5,760 placements, 92 pass the
matrix test. In all of them the U marks are below 9 and there
is a simple 24-cycle through mark 9. The checker constructs
the exact union with all three prescribed identifications
and finds a simple path of length 23 between the endpoints
of that edge, stopping at the first visit to its destination.

The block attached at mark 9 is different from both O blocks
by simplicity of the block graph. It cannot meet either of
them, since this would give another triangle on U using mark
9. Thus a constituent face in that block through mark 9 meets
the 24-cycle in exactly that edge and its endpoints. Replacing
the edge by the other nine edges of the face therefore gives a
simple 32-cycle, a contradiction.

### Protecting both diagonals

A chorded square containing U would have a triangle through U.
It remains to consider a square containing B with all four blocks
bipartite. Write its cyclic order as $X,Y,Z,W$ with $X$ of type B.
This calculation covers a single diagonal and both diagonals
simultaneously. The script above compiles [chords.cpp](chords.cpp)
and sends it the following matrices.

The unmodified one-lap test still excludes lengths at most ten and
length 16. Indeed any such lap gives a cyclically non-backtracking
walk, for the same reason as in the double-link lemma. It is simple
by girth. It cannot be a face. Along each block it goes between
two distinct contacts, which requires a private edge of that
block. Distinct blocks share no constituent face.

For length 32, at each block designate the mark used by its
diagonal or an arbitrary spare mark if the diagonal is absent.
In addition to the full matrix at each position form the reduced
matrix obtained by forbidding both vertices of the designated
mark. If at least one end block of each diagonal uses its reduced
matrix, every lifted path system counted in the trace gives a
simple cycle. The only potential extra meetings are on the
diagonals themselves and these have been avoided. There are four
ways to use exactly two reduced matrices. With the split $XY,ZW$,
reduce

* both $X,Y$ and neither $Z,W$,
* both $Z,W$ and neither $X,Y$,
* just $X,W$ or just $Y,Z$.

For each block type and fixed full matrix the Python code groups
all reduced matrices for all ordered marks, orientations and spare
marks giving that full matrix. Keep the minimal reduced matrices
under entrywise inclusion of sets of lengths. Every actual choice
contains one of these and only existence of a length is used.
The C++ code forms products on each side of the split, keeping
the full matrix and, for each choice of reductions in both
positions, the three products reducing the first position, the
second, or both. Each block has at most 28 vertices so its path
plus join has length at most 28 and each product length fits as
a bit in a 64-bit word. To test a trace against target lengths,
transpose the matrix from one side and replace every length by
its positive complements in the targets. A hit is a nonempty
entrywise intersection with the opposite side.

Of 188,942,000 quadruples of full matrices, 94,471,000 have matching
parities on the two halves. Of these, 37,989,192 pass the test for
lengths at most ten and 16. For every one of these and every
choice of reduced matrices at the four positions, at least one
of the four tests above finds length 32. Thus the conclusion also
holds with chords.
