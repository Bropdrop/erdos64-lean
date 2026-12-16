# Six-cycles through a turn when triangles are allowed

**Theorem.** Let G be a simple graph without a cycle of length four or
eight. Fix a path u-s-v occurring on at least one six-cycle. At one of
its ends, say u after reversing the path if necessary, there is a set
A of at most two neighbors of u such that every six-cycle through the
path uses an edge from u to A as its extension. If A has two elements
they are adjacent, so both extension edges belong to the same triangle.
The center and both ends may lie on triangles, and degrees are unrestricted.

**Proof.** For two such cycles take their complementary four-edge paths
from u to v. Write their first neighbors as a,c and their last neighbors
as b,d. If a=c or b=d, the corresponding extensions agree. Otherwise
the paths must intersect internally, since disjoint interiors make an
eight-cycle. Take an internal intersection at distances i,j from u
along the respective paths. The two prefixes use i+j edges counting
multiplicity and the two suffixes use 8-i-j. Choose the pair with total
at most four and orient it from the corresponding end. The first edges
differ. Follow one branch to its first intersection after the origin
with the other branch, then return on the other. The resulting simple
cycle contains both first edges and has length at most four. Square
exclusion makes it a triangle. Hence either a,c coincide or are adjacent,
or b,d coincide or are adjacent.

Inside the neighborhood of any vertex, maximum degree is at most one:
an inner path x-y-z would close a square through the vertex. Partition each
neighborhood into its isolated vertices and matched pairs. The preceding
argument says that the pairs of blocks used by any two cycles agree
in at least one coordinate. If the first coordinate varies, take two
pairs with distinct first coordinates. Their second coordinates agree.
Every further pair must agree with both, hence has this same second
coordinate. This proves the theorem.

**Packing consequence.** In packet 048's arbitrary-degree two-deficit
minimum, every prescribed turn has at most two extension edges at one
end that together hit *all length-six witnesses through that turn*.
Thus finding six-cycle witnesses with two nonadjacent extension choices
at each end (possibly on four different cycles) already forces a square
or octagon. This condition can be checked locally. The deletion theorem
supplies a witness through a selected center. It leaves its turn and
power unspecified, so it takes further work to force this variation.

**Sharp fixture and minimum order.** Start with 0-1-2-3-4-5-0 and add
04, 26 and 56 (here 04 denotes the edge from 0 to 4). For 0-1-2 the
two complements are 2-3-4-5-0 and 2-6-5-4-0. At end 2 the extension
choices 3 and 6 are nonadjacent; at end 0 the choices 4 and 5 are
adjacent. Neither end has a single common edge. The center 1 lies on
no triangle. Its graph's exact simple-cycle spectrum is {3,5,6}.
Seven vertices are necessary for this failure: fewer than six cannot
support the turn on a six-cycle, and the exhaustive order-six check
below finds zero failures of the single-edge conclusion. The fixture
has degree-two vertices and does not satisfy the minimum hypotheses.

**Verification.** From the repository root with the pinned Lean on PATH:

    lean research/ozzy-unrestricted-001/Turn.lean
    python3 research/ozzy-unrestricted-001/verify.py
    python3 research/ozzy-unrestricted-001/check_turn_graphs.py
    python3 scripts/verify_lean.py --fetch-cache

The independent edge-subset search fixes 0-1-2-3-4-5-0, adds edges in
lexicographic order, and prunes a branch only when its next edge closes
a square. It counts labeled graphs; every graph with a distinguished
hexagon and turn has such a labeling. It checks all extension pairs on
that turn directly. At order eight any octagon visits 0, permitting a
separate Hamiltonian-cycle filter.

| Order | Square-free extensions | Also octagon-free | Both ends lack a common edge |
|---:|---:|---:|---:|
| 6 | 7 | 7 | 0 |
| 7 | 88 | 88 | 4 |
| 8 | 1544 | 1382 | 112 |

All 1477 admissible graphs pass the triangle-pair conclusion. Separately,
Python and Lean check the two-cycle overlap types, including identification
of the actual extension edges spanning the triangle. Lean also checks the
seven-vertex spectrum, derives neighborhood blocks from the common-neighbor
form of square exclusion, and proves the arbitrary-family fixed-block step.
The reduction from walks in an arbitrary graph to the listed overlap types
is a written argument. The repository verifier passed its existing build and
3295-declaration audit; the checkpoint module was compiled separately.
