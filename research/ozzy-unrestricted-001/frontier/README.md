# Packet 042 through 39 sheets and an obstruction at arbitrary degree

**Computer-assisted result pending review.** Every nonempty simple cubic
bipartite graph on at most 78 vertices has a simple cycle of length 4, 8
or 16. Consequently every permutation cover on 1 through 39 sheets of
the [pinned Packet 042 graph](../CONTROL_THETA16.md) has a simple cycle
of length 32, 64, 128 or 256. This includes 4,134 vertices at 39 sheets.
No transitivity, regular action or connectedness hypothesis is required.

The [Lean transfer](../ControlTheta16.lean) takes `Bound 78 16` as an
explicit input. Its evidence combines the written reductions here and
a reproducible native search. Lean also checks the physical expansion
for a mixed choice of paths on **any subset** satisfying the endpoint
conditions below. These results leave the unrestricted conjecture open.

## Reproduce

From the checkout root with the pinned Lean toolchain and Mathlib,
Python 3.10+, Bash, GNU coreutils, diff and g++ with C++17, run

```sh
p=research/ozzy-unrestricted-001
bash "$p/frontier/replay.sh"
```

The script builds `ThetaParallel`, checks the new Lean files, prints axiom
dependencies, runs the controls and compares the entire fresh search with
[counts.txt](counts.txt). The searches each use one CPU and have a
240-second timeout per cap. The output identifies the temporary directory
holding the executable and logs. No external proof files are needed.
For the quick graph checks alone run

```sh
python3 -I "$p/frontier/coverage.py"
python3 -I "$p/frontier/overlap.py"
```

## Checking the split at a 6-cycle

Work in one connected component. Degree counting gives equally many
points and lines, say v of each. Absence of a 4-cycle makes this a linear
triple system, with each point on exactly three lines. Assume there is
no simple 4-, 8- or 16-cycle.

If there is a 6-cycle, the [cap-34 normalization](../cap34/README.md)
works verbatim. Its three lines must look like 013, 124, 025 up to
labeling. The three additional points are distinct by linearity. The
third line through 0 cannot use 1, 2, 3 or 5. Of the labeled points only
4 remains. The two cases are 046 and 067 after labeling new points on
first appearance. At v = 35, for example, there are 29 and 406 legal
labeled choices before renaming. No other root is needed at any larger v.

For each target, process the least unfinished labeled point p. All its
missing lines have disjoint pairs of partners above p. Choose first the
line using the least already labeled partner, if there is one. Give new
partners consecutive labels. In another missing line at p those new
labels cannot occur by linearity. Thus when multiple lines are needed
the smaller partner q strictly increases. At point 1 the fixed line 124
comes first because 2 is already used. No other future minimum has a
fixed line with that minimum. Old/old, old/new and new/new exhaust the
possible partner pairs.

A line with a repeated pair creates C4. Otherwise, adding a line whose
points already have a simple incidence path of length 6 or 14 between
a pair creates C8 or C16. The [DFS](../cap34/audit.cpp) records visited
points and lines separately. It tests completion before the line cap.
There are exactly v lines in a target component, so a target of any
smaller size is covered too. Disconnected graphs are covered by taking
one component. Only the workspace size and accepted caps changed in
the enumerator. The archived stream reader continues to require cap 34.

[coverage.py](coverage.py) independently follows every ordered triangle
to a full labeling in cyclic systems with lines {i, i+1, i+3} modulo v,
temporarily ignoring C8 and C16. At 35 this gives 210 completions of
each root. The test also checks all legal fourth blocks through 0 at
each v from 34 to 39. The written proof provides coverage for every
target. These examples exercise the normalization.

| Side cap | States | Proposals | Repeated pair | C8 | C16 | Completions |
|---:|---:|---:|---:|---:|---:|---:|
| 34 | 225,745 | 28,199,959 | 1,612,532 | 16,632,564 | 9,729,120 | 0 |
| 35 | 405,331 | 55,223,725 | 3,137,698 | 30,313,766 | 21,366,932 | 0 |
| 36 | 793,048 | 121,088,859 | 6,789,438 | 61,248,649 | 52,257,726 | 0 |
| 38 | 3,107,821 | 561,443,570 | 29,813,448 | 246,205,774 | 282,316,529 | 0 |
| 39 | 6,292,996 | 1,213,994,934 | 63,291,843 | 503,753,037 | 640,657,060 | 0 |

Rows are nested searches, with 37 covered by the last two. In each row
the remaining proposals equal states minus two roots. Each line of
`counts.txt` lists those six counters followed by the largest number of
introduced points and lines. Orbit 1 is 046, orbit 2 is 067. Both
cap-39 roots reached 39 points and 27 lines. The positive control with
both longer-cycle cuts disabled finds exactly one Fano completion on
seven points. The [archived controls](../cap34/README.md) are further
regressions for cap 34 only. No external result supplies cap 39.

## Without a 6-cycle

The old bound of 78 − 2v on lines meeting **all three** branches gives
only eight at v = 35. Eight equal bit strings meet the separate
capacities, so the previous argument requiring more than eight stops
there. This does not assert that those bit strings arise from a graph.

Fix any point x. Girth at least 10 makes the nonbacktracking tree to
depth four injective. A repeated vertex or collision would supply a
cycle of length at most eight. Levels have sizes 1, 3, 6, 12, 24,
giving 31 points and 15 lines. In each of the three branches there are
eight frontier points. Each has two remaining incidences, necessarily
with lines outside the tree since the 15 tree lines are full. One
outside line cannot use two frontier points in a single branch. Their
tree distance is at most six, which would close a cycle of length at
most eight. Thus each branch meets exactly 16 distinct outside lines.

Take **any two** branches with outside line sets A and B. Only v − 15
outside lines exist. Hence

    |A ∩ B| ≥ 16 + 16 − (v − 15) = 47 − v.

A common line has a bit in each branch given by the depth-two child
above its frontier point. Each bit value has capacity eight in that
branch. With more than eight common lines both bits vary. There must be
two lines opposite in both bits. Indeed, take two with different first
bits. If their second bits agree, take a third with the opposite second
bit and pair it with one of the first two. Opposite lines are joined by
an eight-edge path in each branch, passing through the branch root.
These paths have disjoint interiors and form a simple C16. This
settles v ≤ 38.

At **v = 39**, avoiding C16 forces equality, eight common lines for
every pair of branches at every point. Each common line gives a
ten-cycle through x by following its two frontier points back to x.
Conversely, in any ten-cycle through x the two length-four segments
starting at x are in this tree and use different branches. The line
opposite x is outside since the tree lines are full. The two branches
and this line recover the cycle uniquely, even if the line also hits
the third branch. Count unoriented cycles once. There would be exactly
3 × 8 = 24 ten-cycles through every point, and 39 × 24 = 936 incidences.
Each ten-cycle has five points, yet 936 is 1 modulo 5. This contradiction
settles the last case. At 40, intersection sizes seven and eight are both
possible from these inequalities alone.

[NoSix.lean](../cap34/NoSix.lean) checks the branch construction of a
simple C16, the union bound and the double count given the finite sets,
paths, capacities and incidence correspondence. Extraction of these
data is the written argument above. The Python stress test checks all
9⁴ two-bit tables, 1,024 ordered opposite leaf choices, and all 70 roots
of the cubic bipartite graph specified by the chord offsets in the test.
It independently enumerates every cycle through length 10 there. The
264 ten-cycles agree exactly at each root with the common-line count.
The 210 intersections have sizes 12, 13, 14 with frequencies 120, 60, 30.
The construction gives 3,045 distinct simple 16-cycles in that example.

## Partial matchings from overlapping thetas

In a hypothetical counterexample cover, each compressed component of
every 16-edge theta must have at least 40 sheets on each side. Parallel
edges give a 32-cycle and any smaller simple component is excluded above.
Consequently at degrees 40 through 79 all 10,980 compressions from 0 to
2 must be connected. Connectivity is only necessary.

There is a further obstruction at **any** degree. Take two common
16-edge arms inducing left-to-right bijections A and B, and two
alternatives for the third arm inducing C and D. The common arms have
disjoint interiors from each other and from either alternative.
Require every shared interior vertex of the alternatives to occur at
the same position and along a common prefix or a common suffix. For
each nonempty union S of orbits of A⁻¹B with at most 39 elements put
R = A(S) = B(S). Form a bipartite graph from S to R using the two
choices C(s) and D(s) whenever they land in R.

**Every such graph must fail to have a perfect matching** in a
counterexample. A perfect matching chooses one of C and D for each s.
Along with A and B it makes a cubic multigraph on 2|S| vertices. At
a shared prefix two coincident lifted interiors would force equal
sources by invertibility. At a shared suffix they would force equal
targets by forward transport, hence equal sources by the selected
matching. Thus distinct selected edges have disjoint physical interiors.
A parallel pair expands to a simple 32-cycle. Otherwise the finite bound
gives a 4-, 8- or 16-cycle expanding to a simple 64-, 128- or 256-cycle.
The selection need never extend to a matching on the other sheets.

[Overlap.lean](Overlap.lean) checks a concrete compatible pair by
`decide`. Its general `Selection.unique`, `Selection.lift` and
`Selection.parallel` check the disjointness and physical cycles.
`Selection.obstructs` combines them with `Bound 78 16`. The interface
accepts any two compatible options per color, injective sheet lists
on either side and the three selected bijections. The orbit test above
gives this data by numbering S and R. The [Python checker](overlap.py)
independently enumerates 199 paths, 10,980 triples and 7,944 unordered
compatible pairs differing on one arm, with 1,464 changes at first
neighbor 24, none at 97 and 6,480 at 99.

For an unbounded example class, take r ≥ 3 cyclic classes of h sheets
each on both sides, 1 ≤ h ≤ 19. Let A and B preserve classes, C advance
one class and D retreat one, with arbitrary bijections inside those
blocks. The union of classes 0 and 1 works by choosing C from class 0
and D from class 1, since 2h ≤ 39. This excludes these assignments for
unbounded r. All four paths in the concrete pair have a private edge,
so arbitrary such permutations can be realized on the base.

### Physical controls at degree 65

With sheets numbered modulo 65 use A(x) = x, B(x) = x + 5, C(x) = x + 1
and D(x) = x − 1 + 5(5 + [x mod 5 = 4]). Put these labels on 0→97,
0→99, 24→34 and 24→29 respectively. Other edges use identity and
reverse directions use inverses. The checker builds all 6,890 vertices
and 10,335 edges and reads the 260 lifted paths from adjacency.

* A⁻¹B has five orbits of size 13. The other five pair products each
  have one orbit of size 65. Both ordinary triples are connected and
  there is no dyadic alternating pair. The two third-arm choices form
  one alternating circuit, hence their only global perfect matchings are
  all C and all D.
* Of the 25 nonempty orbit unions through size 39, exactly five admit
  a mixed third matching. Each takes two neighboring residue classes
  modulo 5, with 52 tips and 1,170 distinct selected interior vertices.
  No mixed matching extends globally. Changing D to x + 6 gives zero
  hits on the same 25 unions.
* The checker excludes simple compressed 4- and 8-cycles with distinct
  consecutive colors, treating C and D as the same color. Each ordinary
  triple also has a 16-cycle. This example distinguishes the test from
  connectivity and alternating pairs. It makes no claim that the test
  is stronger than a full ordinary cycle search.
* [witness256.txt](witness256.txt) lists all vertices of a mixed simple
  256-cycle as 65 × base vertex + sheet, with closing edge implicit.
  In contrast, an eight-tip closed walk using consecutive C and D has
  128 steps but just 117 distinct physical vertices and is rejected.

The first degree outside this finite exclusion is 40. Neither existence
of a surviving cover there nor any unrestricted counterexample follows.
