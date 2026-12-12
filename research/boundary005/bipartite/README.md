# A bipartite bound without a cage classification

**Computer-assisted theorem.** Every nonempty finite simple cubic
bipartite graph through order 128 contains a simple cycle of length 4,
8 or 16. This includes both branches at order 72. The
subdivision consequence covers all positive sheet counts through 64
on the recorded theta base. The full conjecture remains open here.

The argument combines a weighted count of paths, a packing bound on fresh
point labels, and explicit local witnesses checked by a separate C++17
program. No external graph classification is needed. The separate
[normalized nonbacktracking proof](SPECTRUM.md) shows that **every
nonempty simple graph of minimum degree at least three and girth at
least nine has a C16 through order 129, or 258 in the bipartite case**.
In particular this gives another proof of the whole no-six-cycle branch
without regularity or enumeration. None of these arguments has been
formalized in Lean. No claim of historical priority is made.

### Comparison with other reports

Tranquilli and Zhuge below handle cubic bipartite orders through 58 and
68 respectively. [Jianing Zhang](https://zenodo.org/records/22728411)
reports order 70 without cage theorems. Packet 004 uses cage results
there. [Ducoffe–Dumitru, Theorem 5.1](https://arxiv.org/html/2609.28594v1)
give an order-66 bound for bipartite graphs in the broader
minimum-degree setting. [Marszałek](https://zenodo.org/records/24919568)
reports the cubic bipartite 4/8/16 conclusion through order 88.
[Adam Henriksson](https://zenodo.org/records/23924146) reports the
same through 104, extending work by Diaxy, and also uses variable
pivots and bounds on required fresh partners. Our packing argument below
uses pairwise incompatibility for sharing a fresh partner.

[Chengyi Fang, version 2](https://zenodo.org/records/25118064) reports
a cubic bipartite result through 162 allowing lengths 4, 8, 16 **or 32**,
and stronger bounds for the cubic high-girth case using integer traces.
The length set matters when comparing numerical cutoffs. These sources
are context only. We have not independently audited their computations.

## Reproduction

Run these commands from this directory with Python 3 and a C++17 compiler.

```sh
python3 replay36.py
python3 replay.py
python3 replay.py --cap 64
```

The first command checks the two [cap-36](cap36.json) triangle-root streams.
The second checks all three compressed packing streams at cap 56.
The third command reproduces the order-128 result by generating the three
larger proof streams locally and checking each. They total about 520 MB
uncompressed and are stored as hashes and reproducible code here. Allow
several minutes on a single CPU. For the smaller caps,
adding `--rebuild` to either command regenerates the corresponding
raw proof trees and checks their hashes. Each packing replay can take
`--checkpoint DIRECTORY` to reuse completed root files and retain new
ones. Interrupted partial streams are regenerated. Each recorded run
includes source and certificate SHA-256 digests, commands, exit codes,
compiler version and checker output. The generator's choices do not
enter the proof except as verified by the checker.

| Cap | Root | States | Packing rejections | Explicit paths |
| ---: | ---: | ---: | ---: | ---: |
| [56](cap56.json) | 1 | 32,372 | 14,174 | 1,666,047 |
| 56 | 2 | 348,773 | 158,975 | 17,260,827 |
| 56 | 3 | 3,305 | 1,416 | 160,925 |
| [64](cap64.json) | 1 | 374,169 | 172,645 | 20,524,664 |
| 64 | 2 | 4,116,844 | 2,039,508 | 223,144,753 |
| 64 | 3 | 18,089 | 7,530 | 1,024,575 |

Every checker completed with exit code zero. All three roots at cap
64 together required 4,509,102 states and 244,693,992 explicit paths.
Roots 1 and 2 alone suffice with the separate spectral result. The
third root keeps the main proof independent of spectral theory.

## The branch with no six-cycle

Here is a path count that also applies to graphs of minimum degree
three without any regularity or bipartiteness assumption.

**Lemma.** Let a finite nonempty simple graph have minimum degree
δ ≥ 2, maximum degree Δ and girth strictly greater than 2s for integers
1 ≤ r ≤ s < 2r. If there is no simple cycle of length 4r, then
`n ≥ 1 + Δ (δ−1)^s`. In a bipartite graph each part must have at least
`1 + δ (δ−1)^s` vertices.

Fix a vertex x. Every nonbacktracking walk of length 2r from x is a simple
path, since a shortest repeated-vertex segment would be a cycle of length
at most 2r. All paths below are of this length unless specified otherwise.

Two paths from x to y differing in both first and last edges have disjoint
interiors. Indeed, at a common interior vertex z the two prefixes x to z
are different simple paths, so their combined length is at least the girth
(their union contains a cycle). Likewise the suffixes z to y are different
simple paths, again of combined length at least the girth. This would exceed
the available 4r edges, counted with multiplicity. With disjoint interiors
the paths themselves give a simple 4r-cycle. Thus in the absence of such
cycles, all the paths for fixed x and y share a first edge or all share a
last edge. To see the quantifier, if two have different first edges they
share a last edge, and any path with a different last edge would have to
share both of their different first edges.

Give each path weight the product over its internal vertices v of
`1/(deg(v)−1)`. This weight is invariant under reversal. The total over
all paths starting at x is deg(x), since after the first step each path's
weight is distributed equally among the available next steps. For fixed
x,y orient the paths to agree on their first edge, reversing all of them
if necessary. The total weight of the distinct (2r−s)-edge prefixes,
using just their internal vertices, is at most one.
Each has at most one continuation to the specified endpoint, since two
distinct s-edge paths between the same vertices would violate girth.
The other s factors contribute at most `(δ−1)^(−s)` per prefix. Hence at
least `deg(x)(δ−1)^s` endpoints other than x are required. Take x of
maximum degree, or take x in either part for the bipartite assertion,
since 2r is even. This proves the lemma.

In a **nonregular bipartite** graph the lower bound per part improves
to `1 + (δ+1)(δ−1)^s`. A vertex of degree above δ forces its own part
to satisfy this bound. If the other were smaller, every vertex there
would have degree δ by the same path count. This contradicts equality
of degree sums on the two sides.

For any prospective counterexample to Erdős–Gyárfás with girth g, take
4r to be the least power of two greater than g and s = ⌊(g−1)/2⌋.
Since g itself is not a power of two, 2r < g < 4r, so r ≤ s < 2r.
This gives the degree constraint `Δ(δ−1)^s ≤ n−1` without bipartiteness.
The count only forces cycles in the order range stated in the lemma.

In particular, a simple bipartite graph of minimum degree three with no
C4, C6 or C8 has girth at least ten. If it has fewer than 98 vertices,
the lemma with r = s = 4 gives a simple C16. At girth at least twelve
use r = 4 and s = 5 to obtain a C16 below 194 vertices. In the latter
case only three-edge prefixes are needed because a five-edge continuation
is unique. No external cage bound or classification is used.

## Preliminary independent cap-36 search using the packet 004 programs

This check uses the triangle-rooted incidence enumeration of
[Julius Tranquilli](https://arxiv.org/abs/2608.02675) and the static
witness format and verifier of
[Yihan Zhuge](https://zenodo.org/records/21981786), as preserved in
[packet 004](../../boundary004/BIPARTITE70_PROOF.txt), with an additional
symmetry reduction. The two roots are independent checkpoints.

A connected cubic bipartite graph has equal side sizes v by edge counting.
Treat one side as points and the other as blocks of three points, given
by their neighbors. Every point is in exactly three blocks. In the absence
of C4 any two points occur together at most once. A C6 gives three blocks
`013, 124, 025` after labeling its alternating points 0,1,2 and each
third point at first occurrence. Those third points are distinct and
outside the triangle by the pair constraint. The remaining block on 0
can reuse only 4 among the old points, hence is `046` or `067`. These
are roots 1 and 2.

In a partial configuration with m points, extend the least unsaturated
point p. All missing blocks at p have form pqr with p < q < r, since
smaller points are saturated. A proposal may use two old points, one old
point with m, or the new pair m,m+1. Points are introduced in order.
At a fixed p require successive pairs (q,r) to be strictly increasing
lexicographically. Missing pairs are disjoint by the pair constraint,
so their first entries increase strictly. Any target completion can order
the remaining pairs by increasing least old point, placing all-new pairs
last and numbering new points as they occur. In the initial state 124
precedes every missing block through 1.

For a further symmetry reduction, among eligible old partners for p
strictly greater than the previous first entry at p (if any), consider
points of current degree one with the same unique incident block. Keep
only the smallest in each such class. They are interchangeable by a
permutation preserving every block built so far. A new block cannot
contain two from a class. Among all choices of these swaps in the target,
order and label the missing pairs as above and minimize the first pair
lexicographically. If either member had a smaller eligible twin, swapping
would make the least remaining pair strictly smaller. Both labels are
above the previous first entry, so no previous ordering requirement can
be lost. This proves that a target extension has a representative among
the retained proposals. The symmetry is local and can be used again
after each step, since it fixes the current configuration as a set of
labeled blocks.

Never exceed the cap on either points or blocks. With every introduced
point saturated, connectedness of a target implies a completion, since
no unseen part could attach to the current configuration. Check for a
completion before cutting off on block count. Every structurally eligible
proposal must either expand recursively or supply an explicit C8 or C16
using the proposed block. A C8 record gives three distinct old blocks,
whose four successive intersections including the new block cyclically
are checked to be distinct points. A C16 record selects two endpoints in
the new block and seven distinct old blocks on a path between them.
The endpoints and six consecutive intersections must be eight distinct
points, and the endpoint incidences must hold. Thus in each case the
alternating vertices are distinct and all required edges exist. Extra
edges are immaterial. Such a rejection is impossible inside a target
that avoids C4, C8 and C16. A checker accepting both complete streams
with no completion therefore excludes all such connected targets with
a six-cycle up to the cap.

Use `python3 replay36.py` to check the retained cap-36 streams.
Use `python3 replay36.py --rebuild` also to regenerate both raw streams
and compare hashes. The script produces temporary modified C++ sources from the preserved
[MIT-licensed originals](../../boundary004/cap35_attack/LICENSE-CODE.txt)
by raising the cap, changing the magic and adding the twin reduction.
The generator looks at the unique incident block, the checker at point
pairs of degree-one vertices. Cap 36 gave 9,305 and 44,446 states with
no completions. This and the analytic lemma already prove the result
through order 72.

## A second search with a packing bound

The two new C++ programs in this directory reuse the incidence viewpoint
and triangle roots credited above. They have their own traversal, rejection
rules, certificate format and checker. As before, the claim concerns
connected completions with at most the specified number of points. Start
at root 1 or 2 for the six-cycle case.

For the no-six-cycle case there is also a third root. In a C4-, C6- and
C8-free cubic bipartite graph with no C16 below order 194, girth is
ten by the argument above. A shortest ten-cycle normalizes to
five blocks `{i, (i+1) mod 5, i+5}`, i from 0 to 4. A third point on the
ten-cycle gives a chord. Two coincident third points give an external
two-edge shortcut between blocks on that cycle, whose shorter connecting
arc has length at most four. Either contradicts girth ten. This proves
coverage of root 3 and permits rejection of six-cycles in that root alone.

### Certified exclusions and packing

A point is *deficient* when fewer than three current blocks contain it.
At any state with m current points and cap V, let R(p) for a deficient
point p be all other deficient old points except those already paired
with p or excluded by an explicit simple path from p of length 6 or 14.
Only in root 3 also allow length 4 exclusions. A new block containing
both endpoints would close that path to a simple C8, C16, or (in root
3) C6. The third point of the new block need not be outside the path.
Not finding some exclusions can only enlarge R(p).

Each of the `3−deg(p)` missing blocks through p requires two other
points, all distinct by linearity. Consequently p needs at least

    f(p) = max(0, 2(3−deg(p)) − |R(p)|)

fresh partners, meaning points not among the m current ones. Suppose U
is a set of deficient points such that for each pair p,q in U:

* q is excluded from R(p), choosing one orientation per pair, and
* an explicit simple path from p to q of length 4 or 12 is given.

Then p and q cannot share a fresh partner z. They cannot both occur
in a single new block by the first condition. If they occur with z in
different new blocks B and D, the four edges p,B,z,D,q and the old
path from q back to p give a simple C8 or C16. The three interior
vertices B,z,D are distinct and new. It follows that

    sum of f(p) over p in U ≤ V − m.

The checker accepts a packing rejection only on a strict violation.
In particular it counts every possible old partner before any symmetry
or ordering reduction. No search assumption about which future points
will be introduced is used.

### Coverage with arbitrary choices of point

Unless rejected by a packing inequality, choose **any** deficient old
point p, keeping it until saturated. Unlike the preliminary search, p
need not be the least label. Order only the missing pairs (q,r) at p by
increasing q with q < r. On starting a new p, there is no lower bound
on q. At a continuation both partners must exceed the previous q.
The old/new labeling argument above applies unchanged, since pairs at p
are disjoint. At every state a completion satisfying those order conditions
can be labeled so its next pair uses only old partners from R(p) or
consecutive new labels. Of the old partners still eligible after the
lower bound, keep the least from every class of degree-one points with
identical incident block. These swaps leave p fixed and preserve all
current blocks, and both swapped labels exceed the previous q. Minimizing
the next pair as above proves that one representative survives. Every
old pair q,r proposed for p is also checked for an existing pairing or
a certified forbidden path before expanding.

This argument is inductive on inserted blocks. Its invariant is a
completion of the **current** labeled configuration with the sole
additional ordering constraint at p. Any past permutations of unseen
vertices, completed point choices and earlier representative choices
need not be part of the invariant. A fresh label is never skipped.
A target inside the cap has exactly as many blocks as points. Each
insertion increases the block count, and the process cannot end in a
proper saturated subconfiguration by connectedness. At a saturated state
neither a nonempty packing set nor a pivot can pass verification. Thus
acceptance proves that no such target exists for that root. For a
disconnected graph, apply the conclusion to any connected component,
which retains cubicity and bipartiteness.

### What the checker reads

Each root is an independent checkpoint. The raw stream starts with two
bytes for cap and root, then a depth-first tree. Every state starts with
one byte k. For positive k the next k records are packing set points, with
a path for the second packing condition to each earlier member in order
after each point's record. For zero k a single record gives the chosen
pivot. A point record contains a one-byte point number, then one two-byte
code per other deficient point in increasing order except already paired
points. A zero code keeps the partner, otherwise it witnesses exclusion.
In an expansion, the verifier reconstructs all pairs in increasing
lexicographic order. For two old unpaired endpoints it reads another
code, either rejecting or keeping the pair. Every kept proposal has
its own child state. No trailing bytes are allowed.

A code is little endian. For a nonzero code remove its leading one bit,
then read the remaining bits from most to least significant. Each bit
selects a neighbor in insertion order, omitting the immediate predecessor.
There are at most two choices since the start is deficient. The checker
uses the actual bipartite graph and checks length, endpoint and vertex
distinctness. It uses neither the path generator nor its bit masks.

## Transfers, and a limitation of projection

Let V be a cap established by all three roots (or by roots 1 and 2 with
the analytic no-six-cycle bound at V = 36).

**No-six-cycle result for minimum degree three.** The no-six-cycle
conclusion extends to any nonempty simple bipartite graph of minimum
degree at least three and order at most 2V for the caps V ≤ 64 here.
Suppose there is no C4, C6, C8 or C16. In particular the girth is at
least ten. If the graph were nonregular or regular of degree at least
four, the path bound with r = s = 4 would require at least 65 vertices
per part. Hence the graph would be cubic, which has already been excluded.

**Theta subdivision.** The three internally disjoint length-eight paths in base 0 of
[packet 004](../../boundary004/BIPARTITE70_PROOF.txt) induce three
matchings between the two endpoint fibers in a d-sheet cover. Suppose
1 ≤ d ≤ V. Two coincident matching edges give internally disjoint paths
of length eight, hence a simple C16. Otherwise the matching union is
simple cubic bipartite of order 2d and gives C4, C8 or C16. Replacing
its edges by their paths multiplies length by eight. Interiors of
different path types project to different base interiors. Two lifts of
the same type that meet at an interior vertex would agree back to their
start by reversibility, making them the same lifted path. No interior
lies in an endpoint fiber. Thus the expanded cycle is simple, and the
total length set is {16,32,64,128}.

**Splitting high degrees.** Another class need not exclude six-cycles.
Suppose G is a nonempty simple bipartite graph with at most 3V edges
and every degree a positive multiple of three. At each vertex group its
incident edges into triples. Replace each vertex by one vertex for each
triple, retaining each edge once, between its assigned endpoints. The
result is still simple and bipartite, now cubic on at most 2V vertices.
A C4, C8 or C16 projects to a closed trail of the same length in G,
with no repeated edge. If G has none of those three cycle lengths, at
a repeated projected vertex v the two closed subtrails have lengths at
least six each. Indeed, a nonempty closed trail contains a cycle. As
lengths are even and sum to at most 16, they are 6 and 10 (length 8 is
impossible because a nonsimple closed trail has length at least 12).
Both are simple. They are edge-disjoint and meet at v, using two
different copies of v before projection. In particular, the two edges
of the C6 at v belong to different triples.

Hence G itself has a simple C4, C8 or C16 if no edge-disjoint C6 and
C10 meet in G. Another sufficient condition is that at each vertex all
incident pairs occurring on six-cycles can be kept together by some
partition into triples. For example, it suffices that at each vertex of
degree above three at most three of its incident edges occur on any
six-cycles in total. No such grouping is required when projecting a
cycle already simple in G.

**Double cover.** Let G be a nonempty simple cubic graph with at most V
vertices. Then G contains
a simple C4, C8 or C16 **or** G has two distinct simple odd cycles of
lengths a,b at graph distance d with
`a + b + 2d ≤ 16`. In particular odd girth at least nine suffices for
the short power-of-two conclusion. The distance is the minimum between
the two vertex sets, zero if they meet.

Indeed, in the bipartite double cover the vertices are pairs (v,i) with
i in {0,1}, and an edge switches i while following an edge of G. This
simple cubic bipartite graph has a simple cycle of length L in {4,8,16}.
If projection is injective on its L vertices it gives the claimed cycle
in G. Otherwise at a repeated projected vertex the two fiber labels are
different. The two arcs between its occurrences thus project to odd
closed walks. Each contains a simple odd cycle using edges of that arc,
as seen by splitting at repeats and keeping an odd part. These cycles
cannot coincide as edge sets. If they did, both lifts of every edge of
that odd cycle would be used, since the covering cycle uses no edge
twice. Those lifts form a single simple cycle of twice the odd length,
which cannot be contained in a simple cycle of length L, a power of two.
The extracted odd cycles of lengths a,b account for distinct occurrences
of a+b edges in the walk. If their vertex sets are disjoint, tracing the
closed walk gives at least one transit from the first set to the second
and one back. Trim each transit to have no internal vertex in either
set. They use at least d additional edges each, proving the inequality.

In fact every nonempty finite simple graph of minimum degree at least
three, girth at least nine and order at most V here has a C16. Otherwise
`1 + 16Δ ≤ V ≤ 64` by the path count with r = s = 4, forcing cubicity.
Now the double-cover argument applies and the girth condition rules
out C4 and C8.

**Why projection alone fails.** One can even have a cubic graph with none
of these three lengths whose double cover has a C8. Start with a finite
simple cubic graph of girth above 16. For a self-contained construction,
take the radius-16 ball of the infinite cubic tree with edges colored
1,2,3, one of each at each vertex. For each color use the permutation
swapping the ends of every edge of that color inside the ball, fixing
unmatched vertices. The finite group generated by these three distinct
nonidentity involutions has a simple cubic Cayley graph. Every nonempty
reduced word of length at most 16 moves the tree root, as its successive
steps form a nonbacktracking path in the ball. Hence the Cayley graph
has no cycle of length at most 16.

Replace two adjacent vertices by triangles, attaching each of the three
former edges to its own vertex in the triangle. Any simple cycle other
than those triangles uses zero or two edges of each three-edge boundary.
Upon contraction it gives a simple cycle of the original graph, so has
length above 16. Yet traversing one triangle, the joining edge, the other
triangle, and the joining edge back lifts to a simple C8. Only the two
joining vertices repeat before the final return, each after an odd number
of steps. This example refutes unrestricted short-cycle transfer through
the double cover. It says nothing about absence of larger dyadic cycles.

## Next boundary

The first order left by **this** 4/8/16 computation is 130. At this
order the [spectral obstruction](SPECTRUM.md) restricts a surviving
graph to two six-cycles at distance at most two, or a six-cycle meeting
a ten-cycle. A natural next search would normalize those intersections,
with explicit treatment of shared edges, before invoking the same
packing test. The generator's masks support only 64 labels and must
be widened first. Lack of a short-cycle conclusion at a larger order
would leave the longer powers of two to test.
