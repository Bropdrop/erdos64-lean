# A power-of-two cycle for ten-cycle intersections in paths of up to three faces

**Theorem (written proof with finite checks).** Let $G$ be a
nonempty finite simple cubic graph of girth ten. Regard all
simple ten-cycles, up to reversal and rotation, as faces. Suppose

1. each edge belongs to one, two or three faces,
2. at each vertex some two incident edges occur together on no
   face, and
3. in the graph $H$ on faces joining two when their intersection
   is **exactly** a three-edge path, every connected component
   has at most three vertices.

Then $G$ has a simple cycle of length $2^k$ for some $k\ge2$.
The order of $G$ and the numbers of each kind of component in
$H$ are unrestricted. Parallel links between the resulting
pieces are allowed. This extends [the matching theorem](../boundary030/README.md)
to arbitrary mixtures with three-face paths.

**Necessary coexistence.** Drop condition 3 and suppose there is
no dyadic cycle. Each connected component of $G$ must contain
both an isolated edge of $H$ and **two adjacent degree-two
vertices of $H$**. Indeed the isolated edge is forced by
[packet 029](../boundary029/README.md). The new theorem applied
within the component forces a component of $H$ on at least four
faces. The contact description below makes this a path or ring,
so two consecutive faces each have two distinct wide partners.
The theorem does not rule out this remaining configuration.

## Proof

Assume there is no simple dyadic cycle. Use the
[contact theorem](../boundary028/triple/README.md) under 1 and 2.
The nonprivate edges form disjoint contacts covering the vertices.
Each is an isolated double edge or a path with multiplicities
$2,3,2$. In the latter two faces are wide, using the entire
path, and one is narrow, using its middle edge alone. A pair
of faces meets in at most one contact, in the common subpath.
A face with $i$ wide runs has $5-2i$ singleton runs, with runs
alternating with single private edges. Its degree in $H$ is
$i\in\{0,1,2\}$. A ring in $H$ has at least seven faces by
[the chain argument](../boundary030/chains/README.md#rings).

### The new piece

By 3 each component is a single face O, two faces T, or a
three-face path P. The middle face in P has two wide runs
separated by gaps of lengths one and three. Each end face adds
a path of length seven. The end faces are disjoint. Otherwise
their added paths share a singleton edge. Traversing the two
added paths and the two gaps gives a closed walk of length
18 with no immediate reversal even at closure, by the exact
intersections with the middle face. Splitting at a repeated
vertex would give two positive closed walks without internal
backtracking, each containing a simple cycle, contradicting
girth ten.

Thus P has 22 vertices. Its nine **marks** are the two middle
edges of the wide runs, the middle edge of the longer gap and
the second, fourth and sixth edges of each added path. The
[constructor](pieces.py) uses this numbering. As for
[O and T](../boundary029/pieces/README.md), the marks have disjoint
ends of degree two inside the piece. An isolated double joins
two singleton runs. At a triple the wide owners belong to
the same piece, and the narrow face to another piece by
the intersection restrictions just proved. Every mark
therefore meets exactly one partner. Distinct pieces meet
precisely on their paired marks including the endpoints.
Call each such pairing a link.

### Grouping the contacts

Work in the auxiliary graph whose vertices are pieces and
whose edges are links. Whenever a group is made, specify
all its internal links and keep all the original edges in
the union, removing only the internal marks from its list.
The meeting rule is preserved. Alternately color each bipartite
block by two bits. A link sign is the difference between colors
at a common endpoint, independent of the endpoint. An eligible
circuit has even sign sum or contains a block designated flexible.

1. Among O,T the [old multiple-link theorem](../boundary030/doubles/README.md)
   applies even with other pieces outside. Merge each doubly
   linked T pair as B or U. P cannot meet B and meets U at
   most once. The [new multiple-link theorem](doubles/README.md)
   permits only PT and PP doubles involving P. They form a
   matching. Merge them as E. There are 47 PT and 103 PP
   marked representatives. E meets any O,T,P,B,U or other
   E at most once. Thus the first graph on O,T,P,B,U,E is
   simple. Designate U and E flexible.
2. Group every eligible triangle or square on the remaining
   O,T pieces, using [the old disjointness result](../boundary030/short/README.md).
   Include the specified chord in a square group. This gives
   the five triangle types R,S,V,W,X and the flexible square
   type Q. P cannot meet any of these six groups even singly
   by [the link calculation](doubles/README.md#meetings-with-short-blocks).
   In particular no T inside an E could have belonged to such
   a circuit. E can meet such a group only via its T part.
   That T has at most one link to the group by the
   [old pair calculation](../boundary030/merged/README.md),
   which only uses the full intersection of the two blocks.
3. Among the ten older types, the [same calculation](../boundary030/merged/README.md)
   leaves only unbalanced doubles from a triangle group to
   O. They form a matching. A triangle with just one doubled
   side always has an eligible choice of that side, because
   the two link signs differ. It is impossible by the
   [earlier test](../boundary030/regroup/README.md#one-doubled-side)
   if the third block has an older type. P cannot meet the
   triangle group, and for E use [the doubled-side test](flexible/README.md).
   This last test uses no classification of D. Merge these
   doubles as flexible D blocks. No additional double is
   created, by the [crossed-link exclusion](../boundary030/merged/README.md#simplicity-after-merging-each-remaining-double).

The [40-cycle reduction to thirty D forms](../boundary030/higher/README.md)
still applies. For clarity one can use the older induced graph
before absorbing T into E. The triangle group has no neighbor P.
Its nine required neighbors are still distinct O,T,U pieces,
including any T later absorbed into E. None meets the O side of
the double by the older doubled-side test. Any balanced O,T
triangle or square would already have been grouped, since P
cannot touch such a group. No triangle through U on the old
pieces is possible. In the [last-mark argument](../boundary030/doubles/README.md#the-last-free-mark-of-u)
at U's mark 9 the exterior neighbor cannot be P by the
[single-link check](short/README.md#single-links-and-u-triangles).
Thus the same proof on the older pieces works before absorbing
any T into E. These nine neighbors contain no clique of four.
Three are pairwise disjoint, and their ten-cycles supply the
three detours extending 40 to 64. This proves the reduction
without using any result on circuits through D.

### All circuit orders

The final simple graph $J$ has eleven individual types, thirty
D forms and 150 E forms. The numbers of exterior marks are

| Types | O | T | P | B,U | R,S,V,W,X | Q | D | E from PT | E from PP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Degree | 5 | 7 | 9 | 10 | 15 | 12 | 16 | 12 | 14 |

Each component has an eligible circuit. Assign arbitrary signs
at flexible vertices. An endpoint of a longest path has three
earlier neighbors. The endpoint and the middle of the three
neighbors are joined by three internally disjoint paths. Two
have equal sign sum. Take a shortest eligible circuit, of
order $m$. By [the signed meeting argument](../boundary030/long/README.md#meeting-restrictions)
it has at most one chord for $m\ge5$, and none at any order
when a flexible position occurs. At order four chords on signed
circuits are treated explicitly.

For the lift, at each position take one simple path between the
two scheduled marks, avoiding the unused endpoints. At a link
use the common endpoint if possible, otherwise traverse the
link edge. Any additional meeting is on a chord and can be
protected by avoiding its mark at one end. These choices give
a simple cycle of the sum of the path lengths and the join
costs in **the original graph**. A spare mark touched is used
in full. If its partner's block meets the lift only there, a
ten-cycle in that block allows the replacement of one edge by
nine with fresh interior. Simultaneous replacements require
disjoint interiors, proved separately in each case.

For orders three and four use the following tests in order.

* A triangle through E is impossible by [all-E](all_e/) and
  [mixed](flexible/) tests. Then [the two-direction square test](squares/)
  excludes every square through E. It restores the actual
  incoming and outgoing marks at the **same** occurrence of E
  before testing simultaneous detours.
* The [D test](higher/) allows P on either side or opposite D.
  It uses both halves of a 56-cycle to force a fresh detour.
* For P use the [short circuit test](short/). Its U square
  argument uses the E exclusions in the first simple graph
  before the short O,T circuits were grouped. Those exclusions
  apply there independently, since they allow any combination
  of the listed types and the E triangle tests precede the
  E square tests.
* The remaining old circuits were grouped or are excluded
  by [packet 030](../boundary030/README.md#obtaining-a-simple-graph-with-no-eligible-triangle-or-square).
  The only exterior issue for the first old short circuits,
  the mark-9 extension at U, was addressed above.

For orders five to eight with P or E use the
[medium-order proof](medium/). If neither occurs on the
circuit, the [earlier cases](../boundary030/README.md#finding-the-contradiction-at-every-larger-order)
apply with the same minimality and exterior conditions. For
**all** orders at least nine use [the segment proof](segments/).
Its checker verifies the exterior conditions on all 191 types.
It permits simultaneous detours on flexible positions as
well as a long chain of successive detours. In every case
there is a contradiction. This proves the theorem.

## More general restrictions

Without condition 3 the [global count](../boundary030/selection/count.md#what-the-grouping-theorem-adds)
now gives, for **every** selection $S$ of faces in a component
of order $n$ without a dyadic cycle,
$$
                       n+80\le24(U(S)+E(S)).
$$
Here $U(S)$ counts uncovered edges and $E(S)$ sums multiplicity
above two. Indeed the count already charges 40 plus a further
$10r+15s+15F_2-5q$. Here $r,s$ count odd and even path lengths
at least two in $H$, $F_2$ counts degree-two faces and $q$
counts odd rings. A path on at least four faces contributes at
least $10+2\cdot15=40$ and any ring contributes at least 100.
Other contributions are nonnegative.

The [chain theorem](chains/) also applies without condition 3.
An interval of degree-two faces with two interior links whose
spans share a spine edge needs at least sixteen faces and four
links. On a ring the interval must omit at least two faces.
This limits possible extra meetings. It does not exclude long
paths or rings.

For any four consecutive faces the first and last are disjoint
unless they form the ends of a [four-face path component whose ends meet](chains/four.md).
Write $C$ for the number of these components. Each of the $C$
pieces forces six distinct neighbors among isolated faces and
isolated pairs. No such neighbor is used by two pieces. Thus
$F_0+T\ge6C$ and the total number of faces is at least $13C$.
The proof uses actual disjoint returns summing to 24 on an
exterior ten-cycle to prevent reuse.

## Verification

Run `python3 evidence/replay_boundary031.py` for twelve external
checks, with a C++17 compiler supporting 128-bit unsigned
integers. The linked proofs give their enumeration universes
and reductions. The [record](../../verification/research031/README.md)
also includes the earlier replays. Separately,
[MarkSelection.lean](../../Erdos64/MarkSelection.lean) verifies
the independent triple and the general simple-cycle construction
used in the 40 to 64 argument. It assumes the base cycle,
sufficient marked positions and compatible alternative paths.
The classification and other graph arguments here remain
written proofs with external calculations. There is no
reduction of the general minimum-degree-three problem to
these hypotheses.
