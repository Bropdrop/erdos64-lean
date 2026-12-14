# Counting contacts along the outside forest

Use the setting of the [outside forest theorem](../../boundary014/forest/README.md).
In a hypothetical minimum $B$ of order $n$ for total deficit at most
one, take **any inclusion-maximal** collection $F$ of disjoint cycles
and put $A=V(F)$. Take **any inclusion-maximal** family of
vertex-disjoint links of lengths $1,2,4,8$. These are paths joining
distinct vertices of $A$, avoiding $A$ internally and using no edge
of $F$. Write $v_L$ for the number of links of length $L$, $S$ for
their union of vertices, and $s=|S|$.

**Theorem.** The family satisfies
$$
  n\le8162s=8162(2v_1+3v_2+5v_4+9v_8).
$$
Thus there are at least $n/73\,458$ disjoint links in the family,
and some **one** power-of-two length occurs on at least
$n/155\,078$ disjoint links. The bound permits arbitrary degrees.
This improves the earlier common-length denominator $157\,290\,120$.
We do not infer that a ring through these links has dyadic length.

This is a written proof with a finite recursion. Run

    python3 research/boundary015/forest/check.py

The [checker](check.py) imports the [earlier checker](../../boundary014/forest/check.py)
for its masks, hanging trees, path tracing and ordered enumeration.
It prints the hash of that source, recomputes the tree types, and
uses new units and shorter target lengths in the ordering test.

## Fewer deletions

Use the junction test and the marking argument from
[packet 014](../../boundary014/forest/README.md#marking-the-forest).
In particular $s\ge1$. For each fixed length $2,4,8$ a family of
paths joining distinct members of a set of size $h\ge1$, with
disjoint interiors outside that set, has at most $2h-1$ members.
In the forest $U=B-(A\cup S)$ mark neighbors of $A\setminus S$
by M and neighbors of $S$ by Y. Each M has a unique neighbor in
$A\setminus S$. No two M vertices are at distance two or six in
$U$.

Take into $Z\subseteq V(U)$ the possible degree-two vertex of $B$
and all vertices of $U$ with at least two neighbors in $S$. The
latter contribute at most $2s-1$. For each distance two and six
separately, hit all paths of that length in $U$ between Y vertices.
This requires at most $2s-1$ vertices per length. Indeed a disjoint
family has that bound by extension to $S$, giving lengths four
and eight. Returning to the same vertex would give a dyadic cycle.
For a family of paths in a forest the maximum disjoint count equals
the minimum number of vertices meeting all paths. Root each tree.
Take a remaining path whose vertex nearest the root is as deep as
possible. Mark that vertex and discard all paths containing it.
Any path meeting the chosen one contains the mark, by comparing the
two nearest vertices on the root path to a common vertex. The
chosen paths are therefore disjoint. This gives
$$
                    z=|Z|\le1+3(2s-1)\le6s.
$$

In $U-Z$ each mark excludes the same mark at distance two or six.
A vertex outside $Z$ has degree in $U$ plus number of marks at
least three. The M restriction still holds through $Z$.

## Using contacts on the hanging trees

Keep the E and T units on whole components avoiding $Z$ from
[the earlier recursion](../../boundary014/forest/README.md#the-checked-tree-calculation).
Use the same cores on the other components, the minimal subtrees
spanning their vertices of $Z$. Call $Z$ and all vertices of core
degree at least three special. Outside $Z$ there are at most $z$
special vertices. There are at most $2z$ chains of nonspecial
vertices between special ones.

A hanging tree has one parent edge to the core. Its 25 possible
shapes are obtained by the earlier exact recursion. A tree can
also be used as a **unit** in its own right, ignoring edges to
other units. At each M vertex $x$ list the lengths
$2+\operatorname{dist}(x,y)$ to all Y vertices $y$ of this tree.
These correspond to actual arms from the contact in $A\setminus S$
to $S$. Retain $x$ for use if its list contains at least one of
$$
                     \{2,3\},\qquad \{3,4\},\qquad \{2,5,6\}.
$$
The cost of the unit is the number of M vertices not retained.
Those vertices stay in the unit for tracing paths. The function
`install_shapes` checks each tree by tracing the unique routes.
Every unit offers at most seven M contacts.

### At the vertices of Z

Each hanging tree has a mark at depth zero or two from its own
root. If M occurs at depth zero, the unit costs at most two.
If M occurs only at depth two among these depths, the cost is at
most three. Both classes have size at most twelve per tree, and
at most one tree of each class occurs at each vertex of $Z$, by
the distance restrictions for M. Every other tree has a Y at one
of the two depths, size at most ten and zero cost. These bounds
are checked by `attachments`. The last class contributes at most
$4(s+z)$ trees. Each gives a path of length two or four from its
parent to $S$, with disjoint interiors outside $Z\cup S$. Apply
the junction test on that union. Counting each vertex of $Z$
itself as one possible lost M gives at most $6z$ lost M vertices
here and at most $25z+40(s+z)$ vertices overall.

### Other vertices of the cores

A side choice consists of the marks of a core vertex outside $Z$
and up to four hanging trees there. The cap follows from the four
mark-depth pairs available to their roots. The checker tests all
unordered multisets with repetition and rejects a pair at forbidden
distance using the depth masks. Count each hanging tree as a
separate unit, losing any M at the core vertex. If that vertex
with its trees is itself one of the 25 shapes one can instead
use the whole piece as a single unit. Take the lesser cost.
The calculation `sides` gives at most thirteen vertices and cost
at most three at each of the at most $z$ special vertices outside $Z$.

For nonspecial chain vertices require at least one mark or hanging
tree. There are just two core neighbors. The calculation `segments`
takes exact masks of the occupied depths zero through six for
each of the two marks. Starting with empty masks, prepend a vertex
with each allowed side choice. Shift the current masks by one,
drop depths above six, reject forbidden pairs across the join and
take unions. Unknown extensions beyond the segment are ignored.
This includes every possible segment because the excluded distances
are exactly two and six. For each resulting mask pair separately
maximize the total size and the total cost by adding the new
piece's contributions to the corresponding preceding maxima. Future
transitions use only the masks, so this gives both upper bounds
even if their maximizers differ.

| Chain length | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Mask pairs | 43 | 73 | 77 | 48 | 33 | 17 | 6 | 4 |
| Maximum size | 13 | 22 | 19 | 14 | 16 | 18 | 13 | 8 |
| Maximum cost | 3 | 4 | 5 | 6 | 6 | 6 | 6 | 4 |

In particular **any eight consecutive vertices** on such a chain
have no side trees. On a chain of length at least eight this applies
to every vertex. All have a mark, and positions two apart must have
different marks, so each has exactly one and the word is periodic
MMYY up to shift. Split into units P of the form YMMY, discarding
at most three vertices at each end. Thus each chain, short or long,
has at most 22 vertices outside P units and at most six lost M
vertices. All M contacts in E, T and P are retained.

With $a=|A|$, let $u_0$ count the vertices of $U$ outside E, T and P
(including the new tree units). The two bounds just established give
$$
 \begin{aligned}
 \text{lost M vertices}&\le6z+3z+12z\le126s,\\
 u_0&\le25z+40(s+z)+13z+44z\le772s .
 \end{aligned}
$$

## Ordering with the enlarged set of units

For each position on $F$ outside $S$ choose one direct edge to $S$
or one edge to a retained M in a unit, if available. These positions
are called regular. There are at most $s+1+126s\le128s$ other
positions. Apart from $S$ and the possible degree-two exception,
a position needs a noncycle edge, and no such edge can join two
positions outside $S$ by maximality at length one.

Use the [ordered-list test](../../boundary014/forest/README.md#ordering-at-the-cycle-vertices)
on five consecutive regular positions or a whole regular triangle.
The new checker uses **only 4 and 8** for target lengths in
`compatible`. Each new entry can use a fresh unit with any allowed
contact, or any previously used unit of its type with a different
allowed contact. Direct connections to $S$ are also tried. The
enumeration labels units by their first occurrence. For a pair of
positions it tests disjoint arms to $S$ with the intervening arc,
and for contacts in the same unit also the unique internal route
with that arc. The former gives a path between vertices of $S$ or
a cycle if the ends coincide. The latter gives a cycle. Unit
interiors avoid all the positions on $F$ and all of $S$.
The surviving counts at prefix lengths zero through five are
$1,117,1848,3118,6,0$. At length three testing the complementary
arcs of the triangle eliminates all survivors.

In the absence of dyadic cycles each extraction therefore gives
a length-four or length-eight path between distinct members of $S$.
Delete the at most five positions of the window, and all positions
assigned to either of the **two endpoint units** used in this path.
Only its endpoint arms use any unit vertices. At most six additional
positions per endpoint are deleted since M contacts are unique
and there are at most seven per unit. Thus a step costs at most
17 positions. The extracted paths have pairwise disjoint interiors,
so there are at most $4s$ steps. No whole cycle remains since
triangles were tested and four-cycles are absent. All remaining runs
have length at most four. Their number is at most the number of
deleted positions, by the cyclic ordering on each block. Thus
$$
                    a\le5(128s+17\cdot4s)=980s .
$$

## Counting even the unused arms

For a fixed $d=2$ or $4$, consider arms from $A\setminus S$ to
$S$ of length $d$ with disjoint interiors in $U$. The number is at
most $a+6s$. Indeed let $R$ be the set of initial vertices with
at least two such arms. Taking two there gives paths between
members of $S$ of length $2d$ with disjoint interiors for different
initial vertices. Coincident ends would give a forbidden cycle.
Thus $|R|\le2s$. Apply the length-$d$ junction test on $R\cup S$
to **all** arms starting in $R$ to bound these by $6s$. Each
remaining initial vertex contributes at most one.

Every E has two leaves and every T has four, each marked both
ways. Take all their length-two arms. Every P supplies a length-four
arm from its first M through the second M to the far Y. Take one
per P. The tests are separate at the two lengths. Hence E and T
together contribute at most $5(a+6s)/2$ vertices, and P at most
$4(a+6s)$. This proves
$$
      n\le a+s+u_0+\tfrac{13}{2}(a+6s)
         \le\tfrac{15}{2}a+812s\le8162s .
$$
Finally $s\le9\sum_L v_L$ and $s\le19\max_L v_L$, proving
both assertions.
