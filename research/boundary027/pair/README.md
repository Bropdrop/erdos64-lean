# Short balanced cycles with chords

Let the faces of a simple graph $G$ be selected simple ten-cycles.
Two intersecting faces meet exactly in a shared edge and its two
ends, and each such edge belongs to exactly two faces. On each face
the shared edges are a subset of five alternating edges, called slots.
Write $H$ for the simple intersection graph of the selected faces.
Color each face alternately with two colors and label every edge
of $H$ by the sum modulo two of the two colors at either end of the
shared edge. The choice of end makes no difference. A balanced
cycle has even label sum, invariant under flipping any face colors.

Each of the following conditions forces a simple cycle of length
4, 8, 16 or 32 in $G$.

* $H$ contains a balanced pentagon with exactly one chord.
* $H$ contains a $K_4$.
* $H$ contains a balanced square whose four vertices have degree at
  least four in $H$, with any number of chords.
* $H$ contains two vertex-disjoint balanced squares, each with exactly
  one chord, with exactly one edge between the two vertex sets. All
  eight vertices have degree at least three in $H$.

There is one further conclusion under **closure**. Assume the
family includes every ten-cycle whose edges are in the union of
its faces. If $H$ contains any balanced square, a simple cycle of
length 4, 8, 16 or 32 follows whenever either $G$ has girth at
least six or the four vertices of the square have degree at least
three in $H$. This applies in particular to the family of all
ten-cycles when the stated intersection and slot conditions hold.

The proof uses a finite check. The four bulleted cases have no
girth assumptions or conditions on the signs of triangles. A $K_4$ has a balanced square
because each edge occurs twice among its three squares. Also, a
shortest balanced cycle of length five has at most one chord. Indeed,
all triangles would be unbalanced and two triangles sharing an edge
would give a balanced square. Two chords of a pentagon up to symmetry
are $02,13$ or $02,03$. The triangles $012,123$ in the first case and
$012,023$ in the second have a common edge. Thus the first result
handles all chorded shortest balanced pentagons.

## Finite check and coverage

Run `python3 research/boundary027/pair/check.py` from the repository root.
Each row counts placements of a core of four or five faces. The first
filter removes cores with a dyadic cycle of length at most 32. The
last three columns give counts after a necessary test for each core
vertex to have at least the stated degree in $H$.

| Order | Chords | Placements | After first filter | ≥3 | ≥4 | ≥5 |
|---|---|---|---|---|---|---|
| 4 | 1 | 2304 | 47 | 18 | 0 | 0 |
| 4 | 0 | 128 | 8 | 8 | 0 | 0 |
| 5 | 1 | 9216 | 0 | 0 | 0 | 0 |
| 4 | 2 | 41472 | 0 | 0 | 0 | 0 |

Number the perimeter vertices of $H$ from zero, and list perimeter
edges in forward order starting at $01$, then chords $02$ and $13$
as applicable. These are all contacts within the core. On each face
start with the first incident edge in this list. Up to reversal the
two or three incidences have a unique cyclic order, so arrange them
in increasing list order. Record the cyclic gaps in slot steps. These
are positive integers summing to five. For two incidences we can orient
to put the shorter gap first, giving $(1,4)$ or $(2,3)$. For three
there are six ordered compositions.

In each face traversal let a slot start at color zero and end at one.
This is consistent because the slots alternate with the other edges.
Represent contact $j=0,1,\ldots$ by a unit edge $2j,2j+1$. The first
listed face of this pair traverses it in that order, the other in
the same or reverse order as specified by the label. Enumerate all
label words with even sum on the perimeter. For a gap of $d$ steps,
the arc joining the end of one contact to the start of the next has
length $2d-1$, with $d-1$ available slots. Compress this arc to a
weighted edge. Since every intersection within the selection was
recorded, the interiors of compressed arcs are disjoint from each
other and from the remaining vertices. Weighted simple cycles expand
to simple cycles in $G$ of exactly their weight.

The function `direct` searches all simple cycles of weight at most
32, starting at the least vertex and taking the orientation whose
first neighbor precedes its last. It can stop at any weight 4, 8,
16 or 32. Otherwise it records the girth, counts cycles of weight ten and
marks each available slot lying on some cycle of weight 24. A cycle traverses a compressed
arc in full whenever it uses any of its slots.

## The degree test

A face outside the core meeting it at just one marked slot gives a
32-cycle. Replace the edge of a 24-cycle there by the other nine edges
of this face, whose interior misses the core. Therefore every marked
slot must be vacant or belong to a group of at least two slots. Each
group records **all** contacts of one outside face with the core.
This includes its contacts at unmarked slots. There is at most one
contact per core face in a group.

To test a group, expose all its unit edges. The $r$-th slot of a
gap of $d$ steps splits its arc into lengths $2r-1,1,2(d-r)-1$.
On the extra face enumerate every cyclic order starting with the
first group member, up to reversal. Use all positive gaps summing
to five, with the shorter gap first for two members. Allow both
identifications at each member independently. The function `possible`
tries the extra arcs in order. Before adding an arc of weight $w$
between $x$ and $y$, `closes` searches all simple paths from $x$ to
$y$ of weight at most $32-w$ for a dyadic total with this arc.
Every new dyadic cycle of weight at most 32 is found when its last
extra arc is added. The group is eligible if some placement escapes.

For required degree $k$, each face can have at most $5-k$ vacancies.
The recursion `fill` takes the first remaining marked slot and tries
every eligible group containing it among the remaining slots, or
pays a vacancy on its face if allowed. When no marked slot remains,
the test accepts. In a genuine configuration avoiding these cycles,
one can always follow its own vacancy or full contact group, removing
each group as a whole. The test ignores possible conflicts between
different outside faces and places no further demands on leftover
unmarked slots. Its rejection proves impossibility. Passing gives
only a necessary condition. The test is monotone in the allowed
vacancies, so failure rules out all higher degrees.

## Closure excludes the surviving squares

A fifth ten-cycle entirely within the four-face union prevents
closure. Indeed, its ten edges are covered by these four faces,
so it shares at least three edges with some one of them. It is
distinct from each, contradicting the intersection hypothesis if
it too is a face.

The checker counts each ten-cycle once by the least start and
orientation rule. All eight chordless square placements passing
the first filter have exactly five ten-cycles in the core. So do
44 of the 47 placements with one chord, including **all 18**
passing the degree-three test. The remaining three have exactly
four ten-cycles, with core girths 3, 3 and 5. In particular none
can occur when $G$ has girth at least six. The square with both
chords already fails the first filter. This proves the closure
claim, and only closure within the four-face union was needed.

## The 18 diamonds at degree three

Call a square with one chord a diamond. The 18 surviving balanced
diamond placements are exactly the following in the order above.

* The labels are $(b,b,b,b,1)$ for $b$ equal to zero or one.
* The gaps are $((1,p,4-p),(2,3),(1,q,4-q),(2,3))$ for
  $p,q$ independently in $\{1,2,3\}$.

The checker verifies the form and the count, which equals the
number of listed possibilities. The girth of the four-face union
is 7, 9 or 10 according as zero, one or two of $p,q$ equal two.
The corresponding counts are 8, 8 and 2. Thus girth at least ten
in $G$ leaves only $p=q=2$. The core alone cannot force a shorter
cycle in those two placements.

In every one of the 18 placements, the only unmarked available
slots are the single internal slots of the first gaps on faces
1 and 3. Each lies on both a 12-cycle and a 22-cycle of the core,
as checked by `direct`. For the last assertion of the theorem,
the unique contact between diamonds must therefore be at such
a slot on each side, or a marked slot gives 32 immediately.
Remove that shared edge from a 12-cycle on one side and a 22-cycle
on the other. The resulting paths have the same ends and disjoint
interiors by the unique contact hypothesis. Their union is a
simple cycle of length $11+21=32$.
