# Short balanced circuits force four-contact faces

Use the [A/B reduction](../../boundary028/triple/README.md). Assume
a finite simple cubic graph of girth ten with no 16- or 32-cycle.
All ten-cycles count as faces. Every edge occurs in one to three faces
and every vertex has a missing turn. A contact is an isolated double
edge or a three-edge path of multiplicities 2,3,2. In the latter case
two **wide** faces use the whole path, one **narrow** face uses the
central edge alone. A face of type $F_i$ has $i$ wide runs, $5-i$
contacts and one private edge between successive runs.

**Conclusion (computer-assisted).** In any balanced simple circuit
of the bipartite incidence graph with $m=3$ or $4$ faces, **all**
$m$ faces have type $F_1$. Every contact on a balanced triangle
has both wide faces of type $F_1$. On a balanced square the two
required narrow faces are disjoint and of type $F_0$.
No shortest-circuit hypothesis is necessary.
In particular the subcase with only $F_0,F_2$ has no balanced circuit
of incidence length six or eight. This includes the case without
isolated doubles by the counting argument in the A/B reduction.

Call the union of the circuit faces the core. The only possible
patterns, up to direction and choice of origin, are as follows.

* **Triangle.** Each contact along the circuit is wide on the
  departing face and narrow on the next. On each face the two
  shared edges have gaps of four and four edges. Each gap consists
  of the outer edge of the wide run and a private edge, singleton
  run and private edge, read from the wide side.
* **Square.** The contacts alternate isolated doubles and wide-wide
  contacts. There is no diagonal. Each face has gaps of one and five
  edges between the shared intervals, with two singleton runs inside
  the long gap separated and flanked by private edges.

In both cases each face has two more contacts available outside
the circuit. Any outside face meeting the core uses just one contact
there, with one possible exception. In the square it may meet two
of the unused singleton runs on two faces joined by a wide-wide
contact. It must then have a wide run at one and a one-edge run at
the other, with gaps of four and four between the visible shared
edges. In particular each third face required at a circuit contact
meets the core only there. These statements give necessary conditions
and do not assert the simultaneous realizability of arbitrary exits.

## Coverage of the finite check

Run `python3 -B research/boundary029/small/check.py` from the repository
root. The checker uses no graph library or solver.

**Core geometry.** By the A/B reduction two different faces meet
precisely when they use a common contact. Their intersection is the
entire indicated common subpath. No pair shares two contacts. For
$m=3,4$ a circuit contact cannot contain a third circuit face, since
that face is already adjacent along the circuit to at least one of
the other two. Any further contact with two or more circuit faces
must therefore be a diagonal in the square, joining opposite faces.
There may be zero, one or two diagonals. With one, rotate it to 02.

Order the contacts by the directed perimeter $01,12,\ldots,(m-1)0$
followed by the diagonals $02,13$ present. Assign to each ordered
pair one of four letters.

| Letter | Contact | Shared length $h$ |
|---|---|---|
| U | isolated double | 1 |
| L | wide-wide | 3 |
| X | wide-narrow | 1 |
| Y | narrow-wide | 1 |

For chorded squares only, `canonical` retains the least letter word
under dihedral symmetries preserving the diagonal set, interchanging
X and Y whenever an ordered edge is reversed. Positions, gaps and
orientations are then generated afresh.

For each face start with its first listed contact. With three contacts
in the list, reverse the traversal if necessary to put them in list
order. With two, put the shorter gap first, allowing equality. At
each listed contact define $e=1$ if this face is wide at X or Y and
$e=0$ otherwise. It uses $e$ more edges on each side of the shared
interval. The gap between successive shared intervals $i,j$ has length

$$1+e_i+e_j+2t,\qquad t\ge0.$$

Indeed one private edge is required, and each additional run plus
the following private edge contributes two or four. Function
`layouts` takes all such gaps summing with the shared lengths to ten.

Name the ends of shared interval $j$ by $2j,2j+1$ in the direction
used by the first named face. Try both directions on the second
face, recording a bit for reversal. The two face colors at the
same endpoint of any shared interval differ by the sum modulo two
of their starting colors on this interval plus its reversal bit,
since the interval has odd length. Moving to the central edge
does not affect this comparison. On each face the two perimeter
intervals occur first in list order, and their starting colors
differ by one plus the first gap modulo two. Thus `candidates`
takes exactly the balanced placements by testing the sum of
perimeter reversal bits, $m$ and all first gaps for even parity.

**Cycle tests.** In the union of any selected faces, every ten-cycle
must be one of those faces. It uses some private edge since the
nonprivate components are paths. The unique face owning this edge
is selected, and all ten-cycles count towards its multiplicity.
In `graph`, shared intervals and gaps are paths of the given weights
with pairwise disjoint interiors, using one copy of each shared
interval. Contraction preserves the enumeration of simple cycles
with these weights. No two paths are parallel, since a gap connects
two different contacts and only one face can own both, with its
two gaps using opposite ends if there are just two contacts on
that face. Function `issue` traverses simple cycles from their least
vertex in both directions, rejecting lengths below ten, 16, 32,
and more ten-cycles than the known faces.

**Filling runs.** Function `getcores` expands all paths to unit
edges. At X and Y the full wide run includes a gap edge on each
side. After these extensions are removed each gap starts with
a private edge followed by any tiling by blocks of lengths two
and four (run plus private edge). For each tiling list all ways
a further face could meet this union at one contact. A record
gives the core owners, the interval visible in the union, and
the run length on the new face.

* At L a third face is compulsory on the middle edge. At X or Y
  a third face is compulsory on the full wide path. Each record
  has both old faces as owners.
* An unused wide run needs both a wide and a narrow partner.
* An unused one-edge run needs either a single-edge partner or
  a wide one. Asking for only one wide partner relaxes the true
  requirement of two if that alternative holds.

**Single-face test.** For a given record `possibilities` enumerates
the full intersection of one new face with the core. Additional
records must have mutually disjoint owner sets also missing the
original owners. This bounds their number by $m$ minus the initial
owner count. Fix the first record and its orientation by starting
and directing the new face there. Try every ordered list and both
directions for each other interval. Use the same gap formula with
$e$ equal to half the difference between the run length and its
visible length. All vertices of intersection are accounted for
by the contact records, so the remaining paths have fresh pairwise
disjoint interiors. Function `check_new` inserts these paths one
by one. For each, it tests all old simple paths between its ends
that close cycles of length at most 32. Each new cycle occurs on
the insertion of its last new path. Exactly one new ten-cycle is
required, and the other prohibitions are unchanged. We reject
a tiling if any mandatory record fails or if both alternatives
for any one-edge run fail.

**Pair test.** Suppose a compulsory third face at a circuit contact
can only meet the core there. Its complementary path has fresh
interior. Two such compulsory faces at different contacts must be
distinct, since either would otherwise meet the core twice. Their
prescribed intervals are vertex-disjoint. If these faces meet,
their intersection is one path of length one or three, strictly
interior to both complementary paths. Function `singleton_pair`
inserts the first path, then tests the disjoint second path and
all possible positions, lengths and orientations of this overlap,
again using `check_new`. Failure of any tested pair excludes the
tiling. Function `classify` asserts the claimed restrictions on all
survivors, including every single-face extension of each.

| $m$ | Diagonals | Balanced placements | Core passes | Tilings | Single passes | Pair passes |
|---|---|---:|---:|---:|---:|---:|
| 3 | 0 | 1372 | 12 | 28 | 8 | 8 |
| 4 | 0 | 19208 | 62 | 288 | 130 | 2 |
| 4 | 1 | 74512 | 0 | 0 | 0 | 0 |
| 4 | 2 | 537312 | 0 | 0 | 0 | 0 |

## The other wide faces on a triangle

Run `python3 -B research/boundary029/small/triangle.py` after the main
check. This strengthens the conclusion for triangles. Call the three
compulsory third faces $X,Y,Z$ in cyclic order. These are distinct
and each meets the core along its own wide run alone. Their respective
complementary paths of seven edges will be called $x,y,z$.

Direct the triangle to give the word XXX and choose the first
contact arbitrarily. There is only one balanced geometry up to
relabeling. Indeed any individual face can be reversed without
changing either gap of four, which toggles both incident reversal
bits. The toggles generate all changes preserving their sum modulo
two. Balance says this sum is odd, so use the representative with
only the last bit set. This also allows any contact to be first.

First test the possible intersections between pairs of third
faces by the same pair test, this time keeping every overlap.
Number path vertices 0 through 7 in the directions used by the
script. Only a common edge between positions 3 and 4 on both
paths survives, with one direction for each pair. Such a meeting
requires both faces to be of type $F_1$. Indeed if a face were
$F_2$, its second wide run would occupy positions 1 through 4
or 3 through 6, and the middle edge of the seven-edge path
would be an outer double of that wide run. A second face using
that edge would then share all three edges. Two $F_1$ faces
sharing their middle edges do so at an isolated double, since
a triple contact has only one narrow face.

Suppose $X$ has type $F_2$. Now $x$ is internally disjoint from
both $y$ and $z$, which can be disjoint from one another or meet
as just described. For both choices and both possible positions
of the second wide run on $x$, the script seeks the mandatory
other wide face $W$ there. It differs from all six faces so far,
since $X$ has no second meeting with the core and meets neither
$Y$ nor $Z$. The full intersection of $W$ with the six faces
is covered by the following list.

* It shares the designated three edges of $x$ and no other
  vertex with $X$.
* By the main triangle conclusion it may use at most one contact
  on the entire original core. Only the six unused singleton
  runs are available. Each allows either width on $W$.
* On each of $y,z$ it may meet a singleton run starting at 1,
  3 or 5, or a wide run starting at 1 or 3. At a wide run it
  shares either all three edges or the central edge alone.
  If $y,z$ meet, only the singleton runs starting at 1 and 5
  remain available on each.

There are therefore four owner classes for the single-face test,
grouping the original core into one. No contact available to $W$
belongs to more than one class. The enumeration allows some
inconsistent unused positions, which only enlarges the search.
All four tests have zero surviving extensions. Thus $X$ and by
cyclic symmetry also $Y,Z$ have type $F_1$. In particular **both
short circuit orders force at least one wide-wide pair of type
$F_1,F_1$**.

## The narrow faces on a square

Run `python3 -B research/boundary029/small/square.py` after the main
check. Call the two required third faces at the wide-wide contacts
$X,Y$. Each meets the core only in its prescribed central edge.
In particular they are distinct. Write $x,y$ for their other paths,
both of length nine. Number the vertices of each path 0 through 9
in the direction used by the checker. A singleton run on either path
starts at 1, 3, 5 or 7, and a wide run starts at 1, 3 or 5.
Rotating the square lets us use the perimeter word ULUL and choose
which third face is $X$. The function `bases` rechecks that for this
word and the established gap sizes only one oriented core with
its tiling survives the main test.

Suppose first that the third faces intersect. The entire intersection
lies strictly inside both paths. It must be one of the following,
interchanging $X,Y$ if necessary.

* A three-edge path, wide on both faces.
* An edge, a singleton run on both.
* An edge at the center of a wide run on $X$ and a singleton on $Y$.

Add $x$ to the core and insert the two complementary paths of $y$
for both orientations of each potential overlap. By the single-face
cycle test only the last case survives, in eight positions. The
shared edge starts at $i=2,4,6$ on $x$ and $j=1,3,5,7$ on $y$,
with $i=4$ or $j$ in $\{3,5\}$, always in the same direction.

A further face $W$ must run wide with $X$ at that contact.
It meets $X,Y$ exactly there, in the full three-edge interval
of $x$ starting at $i-1$ and its central edge, respectively.
It cannot be a core face because $X$ has no other contact there.
The only further possible intersections with the existing union
are on the unused singleton runs of the core. There are at most
two such contacts by the main square result. Calling `possibilities`
with a bound of four, including two owners of the required contact,
tests every such extension. All eight positions fail.

Thus $X,Y$ are disjoint. If either has a wide run, call that face
$X$ and again require its wide partner $W$ on that run. The
additional contacts of $W$ with the union can be on the unused
core singletons or on $y$. On $y$ test an overlap with any singleton
run, of either width on $W$, or any wide run, visible as either the
whole run or its central edge. There is at most one contact on $y$
by linearity. Since $W$ has at least one wide run, it has at most
four contacts in total. Here the bound of four in `possibilities`
includes only one owner at the required contact, leaving at most
three further contacts. All three possible wide positions on $x$
give zero extensions. This proves that both $X,Y$ have type $F_0$.

Consequently in a component containing a balanced square the counts
satisfy $2F_0+F_1\ge8$ from these two faces and the four square faces
alone. A balanced triangle gives six distinct $F_1$ faces, hence
the same bound since $2F_0+F_1$ is a multiple of four by the
[A/B count](../../boundary028/triple/README.md#counting-the-two-kinds-of-contacts)
applied in the component.

## What local tests cannot exclude

Run `python3 -B research/boundary029/small/control.py`. This independent
script builds one explicit core of each pattern, adds the compulsory
third faces with fresh complementary paths, and lists all simple
cycles by increasing minimum vertex with a direction tie-break.
The resulting graphs have 42 and 44 vertices, respectively. Each
has exactly the six specified ten-cycles, girth ten, and no cycle
of length divisible by eight. All cubic vertices already have
type A or B, every vertex of degree two belongs to exactly one
face, and the latter vertices admit a pairing along edges.

At every paired edge add a fresh nine-edge path between its ends.
The two endpoints become type A and the eight fresh internal vertices
can be paired consecutively. Each new simple cycle is either an
added ten-cycle or shortens to an old simple cycle by replacing
each used new path by its paired edge. Indeed a simple cycle
using a new path and its own paired edge is the corresponding
ten-cycle. Otherwise the contracted edges have distinct ends
and no vertices repeat. The shortening is by a multiple of eight,
so there is still no cycle of length divisible by eight and there
are no further ten-cycles. Each new face adds a leaf through one
isolated double in the incidence structure.

Iterating moves the degree-two boundary arbitrarily far from the
core. The infinite union is cubic and every finite cycle occurs
at a finite stage. Thus bounded neighborhoods alone admit both
patterns. The finite stages have vertices of degree two and the
limit is infinite. Neither gives a finite cubic counterexample.
