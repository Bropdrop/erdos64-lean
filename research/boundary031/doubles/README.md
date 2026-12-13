# Multiple links incident to a three-face path

Use the [A/B hypotheses](../../boundary029/small/README.md), excluding
simple cycles of lengths 16, 32 and 64. The graph is simple, cubic
and has girth ten. All ten-cycles are faces. Each edge lies on one
to three faces and each vertex has a missing turn.

Use the [O, T, B, U conventions](../../boundary030/doubles/README.md).
A P is the three-face path of [pieces.py](../pieces.py). Its central
face is the decagon on $0,1,\ldots,9$ in order. The two other faces
use the wide runs $0,1,2,3$ and $4,5,6,7$, continuing respectively
through $10,\ldots,15$ and $16,\ldots,21$ in order. All vertices
are distinct except as specified. The marks are in order
$(1,2),(5,6),(8,9)$, then $(i,i+1)$ for even $i$ from 10 to 20.
Only the first two marks are central, meaning the middle of a wide
run used by two faces. All three pieces O, T, P consist of whole
components of the graph joining wide partners. The B and U blocks
come from merging T pairs with two links. Different blocks have
disjoint face sets and intersect exactly at shared marks, including
their endpoints. Each free mark has endpoints of degree two within
its block and has to meet another face outside it.

**Computer-assisted conclusion.** Among these five types a P
cannot meet B, and meets U at most once. A multiple link involving
P must be a double of type PT or PP. Such doubles form a matching.
Write E for the union of any such double. Up to the symmetries
below there are at most 47 PT and 103 PP forms, all nonbipartite.
The full necessary list is [cases.txt](cases.txt). An E meets any
further O, T or P in at most one link. This last assertion rules
out triangles on these pieces with one or more PT or PP doubles.
An E cannot meet B and meets U or another E at most once. A P
cannot meet any of the short blocks R, S, V, W, X or Q of
[packet 030](../../boundary030/short/README.md#representatives-for-merging).
The check allows other pieces elsewhere in the graph.

## Computation and coverage

Run from the repository root

~~~sh
python3 -B research/boundary031/doubles/classify.py
~~~

[classify.py](classify.py) builds the graphs, compiles [scan.cpp](scan.cpp)
with C++17 in a temporary directory, verifies the entire list against
the generated forms in order and checks the claims below. The supplied
E list is used as input to the second stage and its equality to the
first stage output is required for acceptance.

### Scanning a pair

This is the [multiple-link test of packet 030](../../boundary030/merged/README.md#checking-two-or-more-links)
with a general list of pairs. Here are the details relevant to P and E.

* For each pair of types let $(i,j,s)$ denote identification of their
  marks $i,j$ with reversal bit $s$. Try all marks and both bits.
  For two links with distinct marks on each side, take one simple
  path between the marked edges on each side, with no unused
  endpoint occurring on either path. Join the ends using a link
  edge precisely when their endpoint bits differ after the specified
  reversal. Also try two disjoint paths on each side between these
  marks using all four endpoints. Then use no joining edge and
  require the two induced endpoint permutations and the two link
  reversals to have odd total sign bit, giving one cycle.
* Reject the pair of links if this gives length at most ten or 16.
  Further links leave a cyclically non-backtracking walk. At each
  passage between blocks, the adjacent unshared edges cannot be
  identified. In girth ten such a walk shorter than twenty must
  be simple. Any path between different marks uses a private edge,
  because nonprivate components are single contacts and the marks
  are on different contacts. A ten-cycle using private edges of
  different blocks is impossible.
* All links between the given blocks must form a clique under
  the surviving pair relation. Enumerate all such cliques of
  order at least two by increasing link index, including nonmaximal
  cliques. For each chosen pair in a clique, forbid each other
  shared mark on either its left or its right copy, trying all
  choices. An internal path touching such a mark must traverse
  its edge by degree two. Excluding one copy prevents repeated
  vertices. Reject if any such protected test gives length 32.
  For these tests it suffices to generate paths or systems of paths
  of length at most 31 per side. The bit sets of lengths in
  unsigned 64-bit words keep every relevant bit through 32.
* The program requires all remaining cliques to have order two.
  At either link use a return, a simple path between the endpoints
  different from the link edge, on each side. Avoid both vertices
  of the other link on at least one side. Reject sums of 32 or 64.
  For a single link there is no other mark to avoid. Every
  block used here has fewer than 64 vertices, so its return lengths
  fit in the same bit representation. For PB the single-link
  test rejects every pair of marks.

For P against O, T, P, B, U there are no compatible triples. The columns
give labeled placements of two links before taking symmetries.

| Pair | After short tests | Protected 32 | After returns |
|---|---:|---:|---:|
| PO | 80 | 80 | 80 |
| PT | 460 | 460 | 460 |
| PP | 1,306 | 922 | 922 |
| PB | 1,544 | 808 | 0 |
| PU | 176 | 0 | 0 |

### Canonical placements

Drop matches of two central marks. Both would require two wide
owners at one triple, with four owners in all. Take the least
ordered pair of sorted triples under the following independent
symmetries.

* Reflect P by $x\mapsto 7-x$ modulo ten on its central face,
  exchanging and reversing the two remaining paths. This exchanges
  marks 0 and 1, fixes 2, reverses 3 through 8 and reverses every
  mark direction.
* Rotate or reflect O preserving its marked edges. This sends
  mark $i$ to $h\pm i$ modulo five, reversing the directions
  for the minus sign.
* Exchange the two long paths of T and independently reverse all
  three paths together. Only reversal changes mark directions.
* For PP also allow exchange of the blocks.

These are actual isomorphisms of the marked pieces. A direction
change on one side toggles the link bit. The file records one
row per retained form as `k i j s u v t` for the two triples
$(i,j,s),(u,v,t)$ between P and $k$. The first seven remaining
marks of E are those of P, followed by those of $k$, all in their
original relative orders.

For each canonical placement form its exact union by the specified
identifications. Traverse all simple cycles by depth-first search
from their least vertex in both directions. The checker confirms
the girth, the number of ten-cycles and absence of lengths 16 and
32. In every case without a 24-cycle there is an odd cycle and
there is no cycle of length divisible by eight.

| Pair | Canonical | Rejected using a 24-cycle | Retained |
|---|---:|---:|---:|
| PO | 4 | 4 | 0 |
| PT | 59 | 12 | 47 |
| PP | 112 | 9 | 103 |

### Why these 24-cycles obstruct an exterior face

The function `blocked` finds a free mark $xy$ on a simple 24-cycle,
using a simple path of length 23 from $y$ to $x$. Another face must
use this mark, either at a double edge or a triple. Its other nine
edges cannot have fresh interior, by the resulting simple 32-cycle.

Every contact of this further face with the union is exactly one
free marked edge. Even if the new face is wide at a singleton
mark, only its middle edge belongs to the union. Different
contacts must have disjoint sets of old face owners since two
faces can have only one contact. Start the new face with $xy$,
then try every cyclic list of further marks in both orientations
independently. Between visible marks are paths called gaps, with
pairwise disjoint fresh interiors. Allow all positive lengths
summing, with the marked edges, to ten. Each gap has length at
most seven since there are at least two marks and two gaps.
The recursion deducts each gap and the next mark, leaving at
least one edge for closure.

For a gap of length $w$ from $a$ to $b$, every simple old path of
length $d$ from $a$ to $b$ makes a simple cycle of length $w+d$.
Forbid sums at most ten, 16 or 32, checking old paths up to 31.
Indeed such a ten-cycle would have to be a selected face in
the union enlarged by the new face, since each ten-cycle uses
a private edge. It uses this new gap and omits a different new
gap, so it can be neither old nor the new face.

For each surviving full list of gaps, apply
[`check_new` from packet 029](../../boundary029/small/check.py).
This inserts the gaps as weighted paths successively. Each new
simple cycle is checked upon insertion of its last gap by a
simple path between the two ends, forbidding lengths below ten,
16 and 32 and requiring exactly one new ten-cycle. Only 27 full
lists need this test across the 25 excluded placements. Each
placement has at least one mark where every extension fails.
No assumption of simultaneous feasibility at different marks is
used.

### Second stage

Use all 150 E forms against O, T, P, B and U. The same pair scanner
also tests extra links from either constituent of E to the
third piece. Thus the case where the two outer pieces of a
proposed chain of doubles meet each other is included.

| Pair | Short-test doubles | Short-test triples | Doubles after 32 and returns | Single mark pairs left |
|---|---:|---:|---:|---:|
| EO | 4,550 | 0 | 30 | 10,030 |
| ET | 51,064 | 168 | 8 | 14,006 |
| EP | 215,570 | 5,796 | 0 | 18,000 |
| EB | 161,456 | 4,244 | 0 | 0 |
| EU | 55,390 | 242 | 0 | 717 |

No larger clique occurs and all triples fail the protected 32
test. With rows of E indexed from zero, the surviving doubles
are ten each at rows 1, 6 and 36 against O and four each at
rows 0 and 18 against T. In each of these 38 exact unions, the
first remaining mark fails the exterior-face test without even
reaching the full gap insertion test. This proves the claimed
one-link bound and the matching property. These tests do not
assert that any of the 150 forms occurs in a finite realization.


### Two E blocks

Each E is comprised of two pieces of types P and T or P and P.
If a second E meets it at least twice, the two links must use
different constituent pieces of the second E by the bound just
proved. Hence there are exactly two links, using distinct pieces
on both sides.

In `between_e` form ordered pairs of marks, one from each piece,
for each E. There are 13,384 such rows, including both orders.
Fix the first order on the left (the first mark index is below
seven) and allow either order on the right. Compare all
$6{,}692\cdot13{,}384 = 89{,}565{,}728$ row pairs, including
copies of the same E form. At each of the two links test returns,
avoiding the other mark in one block and allowing it in the
other. Try both choices of protected block. The 24,969 pairs
left after this step are tested with both reversal bits
independently using the one-path and two-path tests above. All
give a forbidden cycle, so the blocks meet at most once. The
single-link return test on the same ordered block pairs leaves
112,858 mark pairs.

### Meetings with short blocks

Use exactly the R, S, V, W, X and Q marked representatives of
[packet 030](../../boundary030/merged/blocks.py). For P against
each type use the same full clique scan.

| Pair | Short-test doubles | Triples | Quadruples | Doubles after protected 32 |
|---|---:|---:|---:|---:|
| PR | 7,020 | 1,200 | 0 | 3,180 |
| PS | 6,756 | 1,252 | 4 | 3,350 |
| PV | 6,700 | 1,018 | 2 | 3,644 |
| PW | 6,644 | 468 | 0 | 3,486 |
| PX | 6,682 | 654 | 0 | 3,544 |
| PQ | 400 | 2 | 0 | 0 |

No larger clique occurs, and every triple and quadruple fails
the protected 32 test. The return test eliminates all remaining
doubles as well as every single link. Thus a meeting with E can
only be via its T piece, when present. There can be at most one
such link by the [earlier multiple-link result](../../boundary030/merged/README.md).

These facts apply when the pieces in question are distinct.
In particular, if a T were itself part of one of these short
blocks, a proposed PT double involving this T would already
give a meeting between P and that block, which has been excluded.
