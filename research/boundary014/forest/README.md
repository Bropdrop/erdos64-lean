# The outside forest forces links of power-of-two length

**Theorem.** Let $B$ be a hypothetical [one-deficit minimum](../../../docs/TERMINAL_SELECTION.md)
of order $n$. Take **any** inclusion-maximal collection $F$ of
vertex-disjoint cycles. Put $A=V(F)$. A link joins distinct vertices
of $A$, uses no edge of $F$ and has all its interior outside $A$.
Take any maximal family of vertex-disjoint links restricted to lengths
$$
                           1,\ 2,\ 4,\ 8.
$$
Its size $v$ satisfies $n\le39\,322\,530v$. In particular, some
**one** of these lengths occurs on at least $n/157\,290\,120$ disjoint
links. Constants here are loose. Unlike the [earlier supply bound](../../boundary013/README.md),
this ensures a common length with **no odd divisor greater than one**.
It imposes no degree ceiling and does not require a spanning factor.

The proof uses the finite recursion and local enumeration in
[check.py](check.py). Run it from the repository root with

    python3 research/boundary014/forest/check.py

## Marking the forest

Use the following consequence of minimality. For a nonempty set
$X$ of $h$ vertices, a family of paths of one fixed length
$2,4,8$ or $16$ between distinct members of $X$ with disjoint
interiors avoiding $X$ has size at most $2h-1$. Two paths with
the same ends would give a dyadic cycle. The simple graph of end
pairs is 2-degenerate, since a subgraph of minimum degree three
would be smaller than $B$ and its dyadic cycle would lift uniformly.
This is [the junction test](../../boundary013/README.md#1-a-restriction-on-every-set-of-junctions)
with the same proof for the two larger lengths. When a candidate
path instead closes at one vertex of $X$, a simple cycle of length
4, 8 or 16 is already impossible.

Let $S$ be the vertices in the maximal link family and $s=|S|\le9v$.
There is at least one link of the allowed lengths. Otherwise there
is no chord or edge between blocks, and the outside forest has no
vertex with two neighbors in $A$. A nontrivial tree would have
two leaves of degree at most two in $B$ and a singleton degree at
most one. If the forest is empty, all degrees are two, also impossible.
Here $B$ has minimum degree two with at most one exception to
degree at least three. Some cycle exists by minimum degree.

Consider the forest $U=B-(A\cup S)$. Mark a vertex M if it touches
$A\setminus S$, and Y if it touches $S$. Both marks can occur.
An M vertex has a **unique** neighbor in $A\setminus S$, by
maximality of the link family at length two. No two M vertices
are at forest distance 2 or 6. Extending such a path at both ends
gives an additional link of length 4 or 8, or a dyadic cycle if
the contacts coincide. Also, no edge outside $F$ joins vertices
of $A\setminus S$.

Form a set $Z$ of vertices of $U$ as follows.

* Include the possible degree-two vertex of $B$ if present in $U$.
* Include vertices with two or more neighbors in $S$. There are
  at most $2s-1$ by the length-two test.
* For each distance 2 and 6 separately, take a maximal disjoint
  family of forest paths of that length with both ends Y. Include
  all their vertices. Extending the paths by edges to $S$ gives
  at most $2s-1$ paths in each family by the length-four and
  length-eight tests. Coincident ends in $S$ would close a
  forbidden cycle.

Thus $z=|Z|\le1+(1+3+7)(2s-1)\le22s$. In $U-Z$ neither mark
can occur at both ends of a path of length 2 or 6. At each vertex
outside $Z$ the original degree in $U$ plus the number of marks
is at least three. We retain the original degree, including edges
to $Z$. The M restriction holds even on paths passing through $Z$.

## The checked tree calculation

We give the full state description to explain why the finite test
covers trees of **unbounded** size and degree.

In a descendant tree with one parent edge left outside, record for
each mark the depths at which it occurs, from 0 through 6. Store
each set as a bit mask with the least significant bit for depth
zero. Shift both masks of each child by one, dropping depths above
six. When joining two parts at a root, reject if the same mark
occurs in the two parts at depths summing to 2 or 6. Distances of
crossing paths are exactly those sums. The root's own marks count
at depth zero. Otherwise take unions. These are the operations
named `lift` and `combine` in the checker.

**Hanging trees.** First consider trees entirely outside $Z$
having only their parent edge to the rest of $U$. A vertex with
$k$ children needs at least $2-k$ marks. The function `fringe`
starts with no shapes and closes under every unordered multiset of
up to four previously obtained child shapes, with repetitions,
and all four possible mark sets. It checks that **each** resulting
shape has some mark at depth 0 or 2. This also justifies the cap
of four children, by induction on height. Each child has one of
four mark-depth pairs at depth 0 or 2 within that child. Two with
the same pair would violate distance 2 or 6 through the parent.
Thus every realizable tree occurs. Closure is tested on shapes,
not merely masks. There are 25 shapes, 21 masks, maximum size 12.

A whole component of $U$ missing $Z$ cannot be a singleton by
the degree inequality. Root it at a leaf, necessarily marked both
ways. The remaining hanging tree must accept that leaf as parent.
The function `closed_types` compares all possibilities to the
following exact list.

* E is a single edge with both ends marked both ways.
* T has two adjacent centers. From each center two paths of
  length two lead to leaves with both marks. Of the two intermediate
  vertices at each center one is M and the other Y. The centers
  are unmarked.

The two leaf rootings of T and the one of E exhaust the test.

**Chains.** In each component meeting $Z$, take the minimal
subtree spanning its vertices of $Z$, allowing a singleton.
Call this the core. Keep as special vertices those in $Z$ and
those of core degree at least three. There are at most $2z$
special vertices and at most $2z$ chains between them with all
internal vertices nonspecial. Indeed leaves of a nonsingleton
core belong to $Z$, so the bound follows by suppressing vertices
of degree two outside $Z$ and counting tree edges.

At a nonspecial vertex of a chain there are two chain edges and
$k$ hanging trees, so at least $1-k$ marks are needed. The
function `chains` lists all choices of root marks and up to four
hanging trees using their masks. In one direction start with
the empty lower bound on the unknown continuation, then prepend
eight successive nonspecial vertices with these choices. After each
step retain only inclusion-minimal mask pairs, separately comparing
the two colors. This keeps a lower bound for every actual branch.
Deleting bits never creates a forbidden pair, and shifting and union
preserve inclusion. The four lower masks obtained are
$$
              (25,102),\ (51,76),\ (76,51),\ (102,25).
$$
For a vertex with eight such vertices on **both** sides, try
every pair of lower masks as children and every possible side
choice at that vertex. Only four possibilities remain. In each,
the vertex has exactly one mark and no hanging tree.

On the resulting middle run each position must differ from the
one two steps away. Therefore the run is a segment of the periodic
word MMYY. Split it into disjoint units P of the form YMMY,
discarding at most three vertices at each end. Edges between units
can be ignored. We keep the two middle M positions for contacts.

## Accounting for the vertices outside the units

The cores have at most $2z+(16+6)2z=46z$ vertices outside the
chosen units. All hanging trees are based there. At each such
vertex outside $Z$ there are at most four hanging trees, by the
mark-depth argument. At a vertex in $Z$ at most two hanging trees
can have an M at depth 0 or 2 within the tree, since the M
restriction still holds through $Z$. Each other hanging tree has
a Y at such a depth. This yields a path of length 2 or 4 from its
attachment in $Z$ to $S$, with interior in the tree. The junction
test on $S\cup Z$ bounds their number by $4(s+z)$ over all of $Z$.
Thus at most
$$
       46z+12(4\cdot46z+2z+4(s+z))=2326z+48s\le51220s
$$
vertices of $U$ lie outside E, T and P units.

## Ordering at the cycle vertices

Call a position of $A$ regular if outside $S$ it has either a
direct edge to $S$ (type D), or an edge to an M vertex in one
of the units. Choose just one such contact per regular position.
At most $s+1+51220s\le51222s$ positions are irregular. Indeed
except for $S$ and the one possible degree-two vertex, each
needs an edge beyond its two cycle edges. An edge outside $F$
between surviving positions is impossible, and each discarded
M can serve at most one position.

**Local test.** Five consecutive distinct regular positions, or a
whole regular triangle, give either a dyadic cycle or a path of
length 4, 8 or 16 between members of $S$ with interior avoiding
$S$. The interior uses only these positions and their assigned
units.

Here are the precise tests performed by `orders`. A direct edge
has length one to $S$. In a unit take the chosen M position $x$.
For **each** Y position $y$ we have a path to $S$ of length
$2+\operatorname{dist}(x,y)$, with interior the vertices from $x$
through $y$ in that unit. The same vertex can carry both marks.
For two positions separated by $d$ edges of the run, test all
pairs of these arms. If their interiors are disjoint, the arms
and intervening arc form a simple path between members of $S$,
or a simple cycle if the ends agree. Reject totals 4, 8 or 16.
If both contacts use the same unit, also reject a repeated M
position, and test the cycle of length $d+2+\operatorname{dist}(x,x')$
using the unique route in the unit between distinct M positions.
All these paths avoid other positions of $A$ outside their used arc.

Each position chooses D or any M position of E, T or P, with a
new unit or any earlier unit of that type. The first occurrence
of a unit names it by its index. This loses no orderings.
The remaining prefix counts for lengths zero through five are
$1,11,29,16,6,0$. At length three the checker also tests the
complementary arcs of a triangle. No assignment survives there.
Thus the finite test proves the local assertion.

Greedily take such runs or triangles. After each, delete all
its positions and all other positions whose chosen contact uses
one of its units. This costs at most 30 positions because a unit
has at most six M positions, each usable only once. The extracted
paths have disjoint interiors, and their endpoints may repeat in
$S$. There are at most $6s$ extractions by the three junction
tests. After deleting irregular and extracted positions, each
remaining run has length at most four and no whole block remains.
Indeed whole triangles were tested and four-cycles are forbidden.
The number of runs is at most the number of deletions by cyclic
order. Consequently
$$
                  |A|\le5(51222s+180s)=257010s .
$$
Finally $B-A$ is a forest, so the
[pseudoforest bound](../../boundary013/README.md#2-deleting-down-to-a-pseudoforest-costs-a-linear-number-of-vertices)
gives $n\le17|A|$. With $s\le9v$ this proves the theorem.
