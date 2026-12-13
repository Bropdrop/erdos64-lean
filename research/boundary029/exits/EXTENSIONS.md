# Simultaneous exits from a three- or four-edge stem

Assume a simple cubic graph of girth ten with neither a 16-cycle
nor a 32-cycle. Use all ten-cycles as faces and assume they cover
all edges. No multiplicity bound is imposed. The
[one-edge overlap theorem](README.md) is used throughout.
These results are written arguments with finite checks.

## Three-edge stems

Suppose two faces $A,B$ intersect exactly in the stem $u,x,y,v$.
Use the terminology of [the exit rule](README.md#two-exits).
An outward exit at $x$ is a left exit. A right exit is outward
at $y$. The overlap theorem leaves only width four for outward
exits. Thus a left exit uses $xu$ and the first three edges of
one seven-edge rail from $u$. A central exit meets $A\cup B$
only along $xy$.

**Theorem.** Suppose there is at least one outward exit.

* There is at most one outward exit per end. There are at most
  two central exits, and any central exit meets each outward one
  in three or four edges.
* Left and right exits are disjoint. If there is a central exit
  as well, it is unique. The two outward exits must use the same
  rail and each must meet the central exit in exactly three edges.
* At most three faces contain the whole stem. In order along the
  stem, the edge multiplicities are bounded by **4, 5, 4**.
  If the middle multiplicity is five only one of the outer
  multiplicities can be four.
* If no two faces meet in exactly five edges, the corresponding
  bounds are **3, 3, 3**.

### Proof by the exit pairs

At a given end, two outward exits following the same rail would
share the four initial edges and at least one further edge at each
end, impossible. For different rails the exterior six-edge paths
must share a prefix starting at the common internal stem vertex.
Only prefix length four passes the direct tests, and the coverage
test rules it out. For one outward and one central exit, the two
exterior paths have lengths six and nine. The surviving prefixes
have lengths one, three or four, and the coverage test excludes
one. For outward exits at opposite ends, the two rail segments are
disjoint even if on the same rail. The exterior paths have lengths
six each and only a disjoint placement passes the direct tests.

Consider two different central exits in the presence of a left one.
They share $xy$, at least three further edges from $x$ and at
least one from $y$. Thus they share exactly five. On leaving the
left exit at the end of any common prefix they must take the
same next edge by cubicity. So they cannot both have prefix length
three. They cannot both have prefix length four either. This
gives the bound two and the decrease to one without five-edge
overlaps. A right exit as well would force at least three common
edges on the $y$ side, excluding two central exits.

For simultaneous left, right and central exits, the nine-edge
path in the central face must begin and end with the prescribed
prefixes of lengths $h,j$ from the left and right exterior paths.
Its remaining $9-h-j$ edges form a single path with fresh
interior, by the connected intersections with each specified face.
Of the eight possibilities (same or different rails and
$h,j\in\{3,4\}$), the direct tests leave only the same rail with
$h=j=3$. In this case a sixth ten-cycle uses the one edge between
the two cuts on the rail, the last three edges of each outward
path and the three-edge connection in the central path.

### Whole-stem count

Fix a left exit $L$ following the rail of $A$.
Use the [through-edge trees](../../boundary028/multi/README.md)
at $xu$, with root labels 2 at $x$ and 3 at $u$. Label children
$2w,2w+1$. Each face through $xu$ uses four binary steps at
each root, then one middle edge joining the leaves. Normalize
the leaf labels of $A,B,L$ to $(0,0),(2,8),(8,1)$, writing each
four-bit word as an integer. Indeed $A,B$ share precisely the
first two steps $xy,yv$ at $x$ and none at $u$. The left exit
uses the other first branch at $x$ and shares exactly the first
three steps of $A$ at $u$. These conditions give the listed
labels by naming each new child when visited.

Every additional face containing the whole stem has labels
$(i,j)$ with $0\le i<4$ and $0\le j<16$. Exclude the two
occupied pairs. Test each remaining pair and each unordered
pair of such choices. The prefix lengths shared on either side
of the root edge must sum to zero, two, three or four for every
pair of faces. Then construct the graph and apply both direct
cycle tests and the overlap theorem to all ten-cycles found.
The only single additions remaining have $i\in\{0,3\}$ and
$12\le j\le15$, or are $(3,2)$ or $(3,3)$. No two additions
are possible. A new face with $i=0$ shares five edges with $A$.
So do the last two exceptional choices. The remaining additions
share five edges with $B$. This proves the whole-stem bound and
its decrease to two in the absence of five-edge overlaps.

Any face using a stem edge either contains the whole stem or leaves
by an internal third edge. Hence for $p$ whole-stem faces, $q$
central exits and $l,r$ outward exits on the respective ends, the
multiplicities are $(p+l,p+q,p+r)$. The results follow.

## Four-edge stems

Let $A,B$ meet in the stem $0,1,2,3,4$ with six-edge rails.
A left outward exit covers the third edge at 1 by using $10$
and then following one of the rails. A left central exit covers
this edge by using $12$ and leaving by the third edge at 2.
Use the reverse conventions at 3.

**Theorem.**

* The width of an outward exit, counting its first stem edge, is
  three or five. If a left outward and left central exit coexist,
  their intersection has length four and the outward exit has width
  three. Their coexistence forces some five-edge intersection in
  the graph. The reflected version holds on the right.
* If there are outward exits at both ends then the two widths
  must be three and five. They must use the same rail, ending
  their rail segments at the same vertex and sharing one edge
  outside that rail.
* If no two faces meet in five edges, there is at most **one**
  outward exit across both ends. If it is on the left, there
  is no left central exit and there must be a right central exit.

For an ordinary left outward exit at 1 the width cannot be
two and width four gives a simple cycle of length
$6+1+6+3=16$, using its complementary path, $10$, the other
rail and the unused three rail edges. Widths three and five
remain. The third edge **at 2** must be covered by a central exit of
one or the other side since continuing two steps to either
terminal gives a forbidden intersection of length two. The
assertions do not classify faces entering from 1 and crossing
all the way to 4 or the reflected case.

For a left outward and a left central exit the exterior paths
share a nonempty prefix from 1. At width three only lengths
one and four survive the direct tests. At width five only
length three survives. The coverage check excludes all but
width three and prefix length four. This last configuration
fails coverage if we also exclude all five-edge intersections.

For two opposite outward exits the rail intervals have lengths
two or four. On the same rail, two intervals of length four
would overlap in exactly two edges, impossible. Lengths two
and four on the same rail require the two exterior paths to
have a common prefix starting at the meeting vertex. Only
length one passes the direct tests. In all other cases the
rail intervals are disjoint. For two widths three, on the
same rail only disjoint exterior paths survive the direct
tests. On different rails disjoint paths and one placement
sharing one edge survive. All three cases fail coverage.
For widths three and five on different rails the only direct
survivor has disjoint exterior paths and violates the
three-edge overlap theorem. Two widths five on different
rails never survive.

In the absence of five-edge intersections all outward exits
therefore have width three and are at the same end. Two there
on the same rail would already share five edges, counting
one exterior edge at each end of the common three-edge path.
On different rails try the shared prefix from vertex 1.
Every length fails the direct tests or violates the overlap
theorem. This proves the last assertion.

## Replaying the exclusions

[extensions.py](extensions.py) uses the same fresh paths and
intersection positions as [the first check](README.md), with
the specified prefix cases whenever the two paths start at a
common vertex. Direct tests check the entire union for cycles
shorter than ten or of length 16 or 32. In cases using the
overlap theorem the program lists all simple ten-cycles
starting at their least vertex with orientation fixed by
the order of the two neighbors of that vertex. For each face
it computes all intersections of size three and tests whether
two have just one common edge.

[cover.cpp](cover.cpp) implements the
[same coverage recursion](README.md#coverage-of-the-finite-computations)
for the eight listed cores. The graph is restored after every
trial insertion. The masks in `prune` have bits one through nine
initially set, and forbid gap lengths by the same sums as the
Python `links` test. Each new face contributes at most eight
vertices and makes a requested original vertex cubic. Hence an
array of nine times the maximum original order 32 suffices.
Only the row labeled `no5` uses an additional filter. There,
reject three simple length-five paths with the same endpoints.
Girth forces the paths to be internally disjoint, since two
distinct paths with an internal meeting contain a cycle shorter
than ten. Such paths give two faces meeting in five edges.

The columns after the case name count nodes by depth.

~~~text
3LC1             1 2 6 2 2
3LL4             1 1
4LC3_1           1 5 5 3 2
no5_4LC34        1 3 7 2
4LC5_1           1 2 4 2
4same33_1        1 2 2
4different33_1   1 2 4
4different33_2   1 2
~~~

## Local controls

For the three-edge stem, [the script](extensions.py) also constructs
explicit subcubic examples for two outward exits on either choice
of rails, one outward with central overlap three or four, one
outward with two central exits, and both outward exits with a
central exit. It verifies that every edge is covered, all cycles
have length at least ten and none has length divisible by eight.
Every component of degree-two vertices is a path of order at
least two. Use the [pair and fork construction](../../boundary028/multi/controls.md)
on each, splitting an odd path into its first three vertices
and consecutive pairs on the remainder. This gives cubic vertices
out to any prescribed finite radius without any dyadic cycle.
The fork on three consecutive degree-two vertices still attaches
only through the two ends regardless of the rest of the path.

The `both33` example with both outward exits and a central
one has maximum multiplicity three and all degree-two chains
even. The checker verifies each paired edge begins with
multiplicity at most two, so the cap of three persists. The
`all4` example duplicates the central five-edge segment of
the unused rail by a fresh length-five path and attains
$(4,4,4)$. The `five` example attains $(4,5,3)$ using the
additional whole-stem face with label $(3,12)$ and two
central exits. No operation touches the stem or creates new
faces on its edges. The finite stages still have degree-two
vertices, so these sharp local bounds give no finite cubic
counterexample.

Run from the repository root with Python 3 and a C++17 compiler.

~~~sh
python3 research/boundary029/exits/check.py
python3 research/boundary029/exits/extensions.py
~~~
