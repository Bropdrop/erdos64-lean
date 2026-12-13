# Multiple links after grouping the short circuits

Assume cubic girth ten, with all ten-cycles counted as faces.
Each edge lies on one to three faces, each vertex has a missing
turn, no face has two wide runs and there is no simple dyadic
cycle. Start with the [O, T, B and U blocks](../doubles/README.md).
Their graph is simple. Merge all the balanced triangles and
squares. This operation is well-defined since none contains B
or U and the [short-circuit classification](../short/README.md)
gives disjointness. Its [six representatives](../short/README.md#representatives-for-merging)
give the triangle types R, S, V, W, X and the square type Q.
In this note a triangle block always means one of R, S, V, W, X.

**Theorem (finite checks).**

* Two blocks in this new graph have at most two links. A double
  link joins a triangle block to O and is unbalanced. The
  [complete necessary list](cases.txt) has 1,190 rows.
* No two of R, S, V, W, X, Q meet, even singly. B cannot meet
  any of these six types, another B or a U. Two U blocks cannot
  meet either.
* The new double links form a matching, including when the
  opposite ends of two proposed doubles also meet.

Merge each double into a block D. With the additional exclusion
of triangles having a doubled side from the
[regrouping test](../regroup/), the resulting graph is simple.
The test below for links between two D blocks uses all 1,190
placements before any further exclusions on D.

## Reproduction

Run from the repository root

~~~sh
python3 -B research/boundary030/merged/blocks.py
~~~

[blocks.py](blocks.py) constructs the six representatives from
the O and T markings, using the order O, T, B, U, R, S, V, W,
X, Q for the list of graphs. Mark 0 in T is oriented from vertex
1 to 2 in the [double-link code](../doubles/check.py). Since
the [short-circuit code](../short/check.cpp) takes it from 2
to 1, toggle the identification bit for every occurrence of
this mark in a link. At each merger retain the mark orders on
each piece, list the pieces in circuit order and delete the
marks already used. This gives fifteen available marks per
triangle block and twelve per Q. The script compiles and runs
[links.cpp](links.cpp) in a temporary directory, compares all
rows with the archived list and tests the further D mergers.

All contacts between two blocks are exactly the shared marks,
including their endpoints. Indeed every mark is linked just
once, and the complete internal contacts of each merged block
have been specified. Any two blocks before these last triangle
and square mergers already meet at most once. Thus every new
pair with multiple links must include one of the six new types.

## Checking two or more links

For each unordered pair of block types involving a new type,
enumerate all individual links, matching any mark $i$ on one
side with any mark $j$ on the other and trying both orientations.
The link is $(i,j,s)$ with $s=1$ for reversal. Two different
links in the same realization must use disjoint marks.

Consider first two candidate links $(i,j,s),(u,v,t)$. The
routine `Block::read` generates all simple paths of length at
most 31 between ordered distinct marks within each block,
avoiding unused endpoints of the marks. For one path per
block, take the sum of lengths and join the paths along the
shared marks when needed. If $p,q$ are the two-bit indices
of the endpoints on the two sides, the added cost equals the
number of set bits in the exclusive or of $p,q,2s+t$.

Alternatively, take two vertex-disjoint paths per side, covering
both ends of both marks, with total length at most 31 on each
side. A side now gives a permutation of the two ends, of sign
bit $z=0$ for identity and $z=1$ for transposition. With the
other side's bit $z'$, the paths make a single simple cycle
before further identifications precisely when
$$
                 z+z'+s+t=1\pmod 2 .
$$
No link edge is then added. The checker computes both length
sets in `cycles`. In the bit sets only lengths through 32 are
needed for these tests.

As in the [first double-link lemma](../doubles/README.md),
further identifications preserve cyclic non-backtracking. At each
join the edges adjoining the link are outside the shared marks
and cannot collapse, and a path in a block remains simple.
Consequently a length below twenty would already give a simple
cycle. Reject lengths at most ten and length 16. Length ten
is excluded since the paths go between distinct contacts
on each side and so use private edges in different blocks.
Every ten-cycle owns all private edges it uses. Apply this
test between every two links.

A proposed complete set of links must now be a clique of the
remaining pair relation. Enumerate all cliques in increasing
index order, including nonmaximal ones. For each clique of size
at least two, select each pair of links in turn. Try every way
of forbidding each other shared mark on at least one side by
choosing its left or right copy to avoid. A path between the
selected marks touches an additional mark only by traversing its
edge, since the endpoints have degree two. Hence a tested length
32 after these exclusions gives a simple cycle. Reject on any
such hit.

| Links | Cliques | Remaining after the 32 test |
|---:|---:|---:|
| 2 | 520,607 | 305,390 |
| 3 | 1,044,772 | 0 |
| 4 | 223,249 | 0 |
| 5 | 2,621 | 0 |
| Larger | 0 | 0 |

The remaining pairs avoid both U and Q. Both blocks are
therefore bipartite, since the triangle blocks are built on
balanced triangles. The checker finds an odd cycle length in
the computed set for every remaining pair. Hence their two
links cannot have consistent colors. No conclusion of existence
is intended for the retained cases.

## Returning along one link

For a marked edge $xy$ inside a block, a return is a simple path
from $x$ to $y$ other than the edge itself. Taking one return
from each side of a shared mark gives a simple cycle of the
summed length provided the two paths meet nowhere else.
`return_paths` computes the sets of return lengths by depth-first
enumeration between the endpoints with no repeated vertex.
It records both the unrestricted lengths and those avoiding
both vertices of each specified other mark.

For a single link the returns are always compatible. At least
one sum of 32 or 64 is found at **every** pair of marks for two
blocks of types R, S, V, W, X, Q in any combination. The same
test works for B against each of these, for BB, BU and UU.
For a double, try the two links in turn, avoiding the other
link on one side and varying which side is protected. After
excluding sums 32 and 64, the only remaining pairs are

| Pair | RO | SO | VO | WO | XO |
|---|---:|---:|---:|---:|---:|
| Placements | 660 | 80 | 110 | 160 | 180 |

The file [cases.txt](cases.txt) gives the two types followed
by the two triples $i,j,s$ and $u,v,t$ after the word `CASE`.
Each unordered pair of links is listed once with $i<u$.

## Two adjacent doubles

Take the middle block and two distinct terminal blocks. Choose
one of the retained double placements at each terminal, ordered
by increasing mark number within each pair at the middle.
The two pairs must be disjoint there. To exclude these placements
we use simple cycles built as follows.

* In the middle block connect the two pairs across by two
  vertex-disjoint paths. Each path runs from a mark of the first
  pair to one of the second, avoiding all other endpoints of
  the four marks. Try both matchings and all such paths of
  length at most 31 individually.
* In each terminal take a single path of length at most 31 between
  its two marks. For each of the four choices of endpoints in
  the middle block, add the necessary join edges at the terminal's
  two links. These four sets of possible lengths form a row in
  `arm`. Equal rows may be identified since only their length
  sets are used. When a terminal is O we also keep all its
  corresponding rows avoiding one specified free mark.

If the terminals are disjoint, these paths give a simple cycle.
When the middle block is O the terminals are triangle blocks
and always disjoint by the return test. Otherwise both terminals
are O pieces and may also meet in one shared mark. For each
choice of that mark on the terminals, it suffices to avoid it
in at least one of their two paths. Trying every reduced row
on one terminal against every reduced row on the other covers
all such choices, even after uniting terminal records with
the same full row.

For each middle path pair of total length $a$ and first terminal
length $b$ with the prescribed endpoint choices, `goal` tests
whether the second length completes $a+b$ to at most ten or to
16, 32 or 64. Terms at least 64 dropped by the unsigned shifts
cannot contribute since the second terminal length is positive.
The same private-edge argument excludes length ten. All trials
give a forbidden cycle, including every protected case in the
last column.

| Middle | Rows | Pairs tested | Extra-mark cases |
|---|---:|---:|---:|
| O | 230 | 9,555 | 0 |
| R | 66 | 1,239 | 3,774 |
| S | 8 | 9 | 34 |
| V | 11 | 27 | 94 |
| W | 16 | 76 | 254 |
| X | 18 | 91 | 308 |

## Simplicity after merging each remaining double

Call the two parts of D the triangle block and the ordinary
piece. A rotation or reversal of the O piece puts the first
listed link at its mark zero without reversal. For marks
$j,v$ of O, with reversal bits $s,t$, the other link now has
mark $(-1)^s(v-j)$ modulo five and reversal bit $s+t$ modulo
two. This leaves 119 representatives. List the thirteen free
marks of the triangle block first and the three free marks of
O last.

A D and any block outside the new doubles cannot have two links.
If both were to the same part of D this would violate the matching
just proved. Otherwise the outside block would form a triangle
with the two parts of D, excluded by the
[single doubled side argument](../regroup/).
Similarly if two D blocks have two or more links between them,
these must use distinct parts on each side. The two triangle
parts cannot meet. Therefore the only possible two links are
crossed, each from a triangle part to an ordinary part.

The final check in `blocks.py` now tests a return at one of
these links, avoiding the other on the first D only. For each
D, collect the return lengths at a free triangle mark avoiding
one specified free ordinary mark. These give 507 different
sets. The unrestricted ordinary marks give 54 different sets.
In every pairing of a set of the first kind with one of the
second kind there is a sum 16, 32 or 64. Thus two crossed links
also force a simple dyadic cycle, proving simplicity.
