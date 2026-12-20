# Two cubic graphs with a gap in their cycle lengths

Both graphs are connected, simple, cubic and Hamiltonian. Neither
contradicts Erdős–Gyárfás. Let S = {3,5,6,7,9,10,11,12,13,14,15}.
The intervals here include **every integer** between the endpoints.

| Order | Edges | Triangles | Exact lengths of simple cycles | First power of two |
|---:|---:|---:|:---|---:|
| 636 | 954 | 168 | S ∪ [33,636] | 64 |
| 42,612 | 63,918 | 11,256 | S ∪ [65,42612] | 128 |

The [first forbidden cycles](lift_witnesses.txt) are in order of graph
size. Each line begins with the length, then distinct vertex numbers
in cyclic order. The final vertex joins the first.

## Reproduce and export

Run in this directory with Python 3.10+ and assertions enabled. The
program writes one sorted undirected edge list per graph, with vertex
numbers starting at zero. The cycle files include each power of two
present and a Hamiltonian cycle. All those cycles are checked in the
full expanded adjacency lists.

    build=$(mktemp -d)
    python3 -I check_lifts.py --export "$build"
    { head -1 "$build/636.cycles"; head -1 "$build/42612.cycles"; } | diff -u lift_witnesses.txt -
    sha256sum "$build/"*.edges
    g++ -O3 -std=c++17 -Wall -Wextra -pedantic verify636.cpp -o "$build/verify636"
    "$build/verify636" ../boundary042/tree/control.txt
    "$build/verify636" ../boundary042/tree/control.txt --negative
    python3 -I verify42612.py ../boundary042/tree/control.txt

The respective digests of 636.edges and 42612.edges are

    ef6b7cd51878bbd36ecccbc0cab3dfa5ef3e7ae2c52c5d2e7c19612b441237a1
    0d41e7e5ae49c0db150ab9b34dda36fafd7a645eea2df1dec1c6de05e0faa02e

## Starting graph and two lifts

Use the [insertion list](../boundary042/tree/control.txt) in
[packet 042](../boundary042/tree/README.md), adding the edge 0–24.
The 106 vertices split into seven copies of the
[15-vertex graph H15](../boundary007/controls/README.md), denoted F
here, and one singleton. A bead has triangles 012 and 345, edge 03
and path 164. Take two beads, numbering the second by adding seven.
Add edge 2–9 and path 5–14–12. The external ports of F are 6,13,14.
The array BLOCKS in [check_lifts.py](check_lifts.py) gives the exact
isomorphisms, verified against the input.

The quotient has vertices 0 through 7, the singleton last. Its edges
are 04, 06, 05, 16, 12, 13, 23, 25, 34, 47, 57, 67. For a cyclic
lift with q sheets, a directed edge ij with shift d connects sheet s
at i to s+d modulo q at j, with the reverse shift negated. All
unlisted shifts are zero. Every lifted quotient vertex retains its
whole internal graph. Use the original ports on each lifted edge.

* First take q=6, with shifts 23 ↦ 3, 25 ↦ 1, 34 ↦ 5, 57 ↦ 2,
  67 ↦ 4. The corresponding directed edges of the full graph are
  22→58, 19→78, 20→64, 86→3 and 93→3. Number the quotient vertices
  i+8s and the actual vertices v+106s.
* Next take q=67 on the 48-vertex quotient, with the 25 shifts
  listed in SHIFT67. Add 48t to quotient numbers and 636t to actual
  vertex numbers for second sheet t. The shifts were found by searching
  for nonzero sums on short closed walks. The replay checks the chosen
  values directly, independently of how the search found them.

## Proof of the exact spectra

By enumeration, F has internal spectrum S and four triangles. Counting
path vertices, the possible sizes between 6 and 13 are [6,15]. Between
either of these and 14 they are [4,15]. These facts are recomputed by
enumerating all simple paths in one F.

A simple cycle leaving a piece uses an even number of its three links,
hence exactly two. The portion inside the piece is a single path. The
same argument applies at a singleton. Thus every crossing cycle projects
to a simple quotient cycle. Conversely, any simple quotient cycle lifts
to simple cycles of every length in the sum of the indicated intervals,
with contribution [1,1] per singleton. Counting vertices includes one
outgoing edge per piece. The choices in distinct pieces are independent.

Give each end of a quotient edge weight 6 for port 6 or 13, 2 for port
14 and 1 at a singleton. Give the edge the sum of its end weights.
The weight around a quotient cycle is **twice** the minimum attainable
cycle length. For each edge, delete it and use Dijkstra's algorithm to
exclude a shorter alternate path that, with the deleted edge, would
produce a weight below 66 or 130 respectively. The following explicit
quotient cycles certify attainment and cover all remaining lengths.

* On 48 vertices the four words in ROUTES give [33,106], [59,196],
  [164,544] and [202,636].
* On 3,216 vertices SHORT gives [65,198]. The four previous words
  each lift in 67 laps, giving [2211,7102], [3953,13132],
  [10988,36448] and [13534,42612]. Write H for the last lifted word.
  Its subpaths with zero-based inclusive endpoints (38,73), (40,115),
  (45,206), (46,319) each close by an edge. Their intervals
  [158,484], [324,1028], [686,2150], [1156,3634] fill the gap.

The checker tests the vertices and edges of all these words. It also
builds the two physical graphs and checks connectivity and cubicity.

[verify636.cpp](verify636.cpp) independently counts all simple cycles
through 32 directly in the 636-vertex graph. It takes the least vertex
as root and orders the two neighbors to fix the orientation. Distances
back to the root are lower bounds for the remaining path length. The
negative control changes only the shift on 22→58 from three to zero.
This introduces exactly 258,198 cycles of length 32.

[verify42612.py](verify42612.py) reconstructs the physical graph from
the original joins and a cotree. Its search uses directed edges as states,
charging the minimum path order for each nonbacktracking turn. It tests
all 144 directed starting edges whose tails lie in the first 48 quotient
vertices. Translation of the last sheet preserves all costs and covers
every remaining start. Every simple circuit is among the closed walks
tested up to the cutoff. The least weight found is 65 and the attaining
circuit is simple. A separate choice of chords in H verifies the upper
intervals, with full cycles checked at both ends of every interval.

## Why increasing the cutoff alone cannot work

The construction can make the first crossing cycle arbitrarily long
while retaining **28 triangles per 106 vertices**. Nevertheless it
always gives a power of two. In any quotient cycle with f copies of F
and s singletons, s ≤ f since singletons are independent. The upper
endpoint 15f+s exceeds twice the lower endpoint, which is at most
6f+s. The least power of two above the lower endpoint therefore fits.
The same argument works for arbitrary rewiring of the external edges
by sheet permutations.

For completeness, let W be the minimum cycle weight in any of these
connected quotients, using the positive edge weights above. Consider a
nonempty cyclically nonbacktracking closed walk of weight below 3W.
Its signed edge-count vector cannot be zero. Otherwise every edge in
its support is traversed at least twice. The connected support has
minimum degree two and cannot be a single cycle, since a nonbacktracking
walk on a cycle keeps one orientation. It contains at least two distinct
simple cycles. If edge-disjoint they already weigh at least 2W together.
Otherwise their nonempty symmetric difference also contains a cycle.
The two cycles and their symmetric difference count each edge of the
union twice, giving support weight at least 3W/2. Both cases contradict
the weight of the walk.

Only finitely many such walks exist. Choose a prime larger than their
number and all absolute edge counts. Each vector defines just one
proper hyperplane of bad edge shifts over that field, where the walk's
shift would vanish. Their union cannot cover all assignments. A cyclic
lift using an assignment outside that union has minimum cycle weight
at least 3W, since projection of a lifted simple cycle is cyclically
nonbacktracking. It is connected since even a minimum cycle has nonzero
shift, which generates the prime-order group. Iterate and expand the
pieces to obtain the asserted finite cutoffs. This argument concerns
a sequence of different graphs. Each individual graph still contains
a forbidden cycle.

[Internal sheet changes](RINGS.md) and [their necessary frequency](DENSITY.md)
describe which more general lifts remain candidates. None of these
computations is a Lean proof of the unrestricted conjecture.
