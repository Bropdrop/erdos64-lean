# Independent completeness audit of the twelve-vertex classification

15 December 2026. This is an independently authored mathematical and finite
verification record. It does not claim a Lean formalization or a proof of
the unrestricted Erdős–Gyárfás conjecture.

## Conclusion

**PASS.** The exact family has ten isomorphism classes. All ten have order
twelve already in their 2-core, with six degree-two and six degree-three
vertices. No order-eleven core survives and no twelve-vertex block has a leaf.
An independent open-ear generation agrees with the primary classifier's
**complete set of isomorphism classes**, not only its count.

The independent implementation is `independent_check.py`; its full receipt
and independent cycle certificates are in `independent_report.json`.
No code from `classify.py` or the earlier packet verifiers is imported.

## 1. All-order structural lemma

Let B be a connected simple subcubic graph of order N>=6, total cubic deficit
six, and satisfying

    3|A|-2|E(B[A])| >=5 whenever |A|>=3.

Then B is either 2-connected or a 2-connected graph with exactly one pendant
leaf attached. This eliminates whole families at arbitrary order; it is not
merely a finite enumeration filter.

Indeed |E(B)|=(3N-6)/2, so N is even and the cyclomatic number is (N-4)/2>=1.
The 2-core C is therefore nonempty. It is connected, since paths between its
vertices survive leaf pruning. Each removed vertex has degree one when it is
removed: a connected graph with a nonempty surviving core cannot acquire a
separate isolated component during this operation. If r vertices are removed,
exactly r edges are removed, hence

    D(C)=3(N-r)-2(|E(B)|-r)=6-r.

A simple nonempty 2-core has at least three vertices. Applying the local
inequality to its vertex set gives r<=1.

Suppose C has a bridge with shores U and V. Each shore has at least three
vertices: a one-vertex shore would have degree one in C, and in a two-vertex
shore the vertex not meeting the bridge would have degree at most one.
Because C is induced, the local inequality applies to both shores using
their edges in C. Their deficits sum to D(C)+2<=8, while each is at least
five. This is impossible. Thus C is bridgeless. If C had a cut vertex, each
component after its deletion would need at least two incident edges to that
vertex to avoid a bridge. Two components would require degree at least four,
contradicting the maximum degree. Therefore C is 2-connected.

When r=1, the removed vertex is a single leaf whose neighbor has degree two
in C; no other attachment is possible. A suppressed cubic kernel of C is
bridgeless and has no loop: a loop at a cubic kernel vertex leaves only one
other incidence, which would be a bridge.

## 2. Independent complete generation by open ears

For order twelve and fifteen edges, the cyclomatic number is four. The
2-core has six degree-three vertices. The structural lemma permits only
core orders eleven and twelve.

Every finite 2-connected graph can be built from a cycle by open-ear
additions. Here is the elementary existence argument used for coverage.
If the current 2-connected subgraph has a missing edge with both ends already
present, add that edge as an ear of length one. Otherwise a component outside
the current vertex set has at least two distinct neighbors in it: one neighbor
would be a cut vertex of the full graph. A path through that component between
two such neighbors is an ear whose internal vertices are fresh. Repeat until
all vertices and edges are present.

Every ear increases the cyclomatic number by exactly one. Hence a core of
cyclomatic number four has a decomposition with exactly **three ears** after
the initial cycle. Every intermediate graph has minimum degree at least two.
Because the final graph has maximum degree three, each ear's two distinct
endpoints have degree exactly two immediately before the ear is added. A
length-one ear is allowed only when those endpoints are nonadjacent.

The independent generator starts cycles of lengths 5,6,7,9,10,11,12 and adds
three ears in every way subject to order at most twelve and degree at most
three. It rejects C3, C4, and C8 after every addition; this loses no desired
graph because each intermediate graph is a subgraph of the final graph.
The local subset-cut test is applied only to final cores. Every order-eleven
core would then be completed by trying a leaf at each degree-two site.

The observed counts are:

| Added ears | Candidate additions | Cycle-free additions | Isomorphism classes | Class counts by order |
|---:|---:|---:|---:|---|
| 1 | 706 | 316 | 18 | 7:1, 8:2, 9:2, 10:3, 11:4, 12:6 |
| 2 | 1,085 | 280 | 32 | 9:1, 10:3, 11:9, 12:19 |
| 3 | 966 | 98 | 10 | 12:10 |

All ten final cores pass the subset-cut test. Their exact canonical set equals
that of the ten primary representatives B12-01 through B12-10. In particular,
the absence of order-eleven cores is independently reproduced.

## 3. Independent isomorphism and cycle checks

The independent canonicalizer does **not** use the primary implementation's
individualization/refinement algorithm. In a connected minimum-degree-two
subcubic graph of these ranks, identify its at most six degree-three branch
vertices and follow every maximal degree-two chain. Record both endpoints
and the exact chain length. Try every permutation of the branch vertices
and retain the least sorted weighted-edge list. This is a complete invariant:
an isomorphism maps branch vertices and chains to matching vertices and chains;
conversely equal weighted lists give an isomorphism by mapping each path in
order. Equal parallel paths can be paired arbitrarily. A marked leaf attachment
also records its exact position along the chain, reversed when its orientation
is reversed. The rank-one case is a single cycle and is handled directly.

Forbidden C3/C4 are checked by common-neighbor bitsets. C8 is checked by
enumerating four-edge simple paths and looking for two with the same endpoints
and disjoint interiors. This is independent of the primary simple-cycle DFS.

For every representative, the complete simple-cycle spectrum is independently
computed by enumerating edge subsets and accepting precisely the nonempty
connected 2-regular subsets. Every spectrum agrees exactly with the primary
data. The independent report preserves the corresponding edge masks.

Every one of the 134 primary raw graphs independently passes connectivity,
simplicity, degree, cycle, and every-subset cut checks. Every supplied
raw-to-representative vertex map is checked as a bijection preserving the
entire edge set, and its independent canonical code is checked as well.

## 4. Independent cubic-multigraph census

As a separate upstream check, the verifier generates cubic multigraphs from
simple support graphs, rather than the primary remaining-degree recursion.

For a support vertex of degree three, all incident edges are simple. For a
support vertex of degree two, exactly one incident edge is doubled, so the
degree-two support vertices must be covered by a perfect matching in their
induced support graph. A degree-one support vertex has one loop and its simple
edge, except that an isolated two-vertex support component may instead be a
triple edge. All simple supports on six labels and all these matching/isolated
pair choices are enumerated. The construction is exhaustive and unique.

It independently gives 4,720 labelled cubic multigraphs, 3,550 connected ones,
17 connected isomorphism classes, and five bridgeless classes. The exact kernel
set agrees with the primary census. Every kernel's bridge list and complete
circuit edge-mask list are independently checked by edge deletion and
connected 2-regular edge-subset enumeration.

## 5. Reproduction and limits

From the repository root:

    python3 -I research/twelve_blocks/independent_check.py

The local run completed successfully in about 9.57 seconds. Runtime is
incidental; the exact set comparison and individual certificates are the
verification evidence.

The classification gives necessary local shapes under the chain hypotheses.
It does not prove that these shapes have globally compatible completions, that
an arbitrary counterexample contains the relevant chain, or that larger
2-connected blocks are excluded. The all-order structural lemma rules out
multiple tree attachments and internal bridges, but permits arbitrarily large
2-connected cores unless an additional metric or cycle argument excludes them.

## 6. Independent port spectra, automorphisms, and metric optimization

**PASS.** `independent_ports.py` independently reproduces all 150 distinct
port-pair simple-path spectra, all 200 three-port interfaces, all 127 marked
three-port-subset isomorphism classes, and all 121 distinct path profiles in
`family_analysis.json`. The receipts are `independent_port_paths.json` and
`independent_port_report.json`.

This check imports only the independent verifier above. Paths are enumerated
as connected edge subsets having exactly two vertices of degree one and all
other nonisolated vertices of degree two, rather than by the primary path
DFS. Automorphisms are obtained by permuting weighted-kernel branch vertices
and accounting for permutations of equal parallel chains. Marked-port orbits
record the exact marked positions along those chains, with positions reversed
when the chain orientation is reversed.

| Shape | Automorphism group order | Marked three-port subset orbits |
|---|---:|---:|
| B12-01 | 2 | 10 |
| B12-02 | 2 | 10 |
| B12-03 | 1 | 20 |
| B12-04 | 1 | 20 |
| B12-05 | 2 | 10 |
| B12-06 | 2 | 10 |
| B12-07 | 1 | 20 |
| B12-08 | 2 | 12 |
| B12-09 | 2 | 12 |
| B12-10 | 12 | 3 |

The metric arithmetic is independently optimized by fixing two coordinates
and choosing the smallest admissible third within the triangle interval.
This checks the unrestricted actual-distance sum, even-sum tree-path bound,
minimum diameter, and all-even same-bipartition bound. These quantities are
kept distinct. The finite search is complete for these profiles: all forbidden
positive lengths are at most thirteen, so (14,14,14) is feasible, and every
improving positive triple has each coordinate at most forty.

Reproduction, from the repository root:

    python research/twelve_blocks/independent_ports.py

## 7. Written mathematical review of the all-order family exclusions

The arguments in `FAMILY_EXCLUSIONS.md` Sections 1--6 have been independently
read and challenged. They are accepted with the following precise scopes.

### Universal cyclic metric inequality

For a finite connected simple subcubic graph with no C3, C4, or C8, containing
a cycle, and three distinct terminals of degree at most two, write s for the
sum of their three actual shortest-path distances and D for total cubic
deficit. The proof establishes

    N+D >= s+5, equivalently N+D >= 2 floor(s/2)+6.

The crucial equality analysis is valid. Equality in the preceding Steiner
bound would make a minimum connecting path or tripod fully isometric. Its
outside contacts cannot repeat, and equality in the degree count forces all
outside vertices into cycles matched injectively to that tree. The path and
tripod contact classifications in Section 1.1 exclude every such outside
cycle: either isometry fails or an explicit simple C8 appears. Every claimed
C8 has internally disjoint tree and outside arcs, so it is a simple cycle.

This strengthens the bound using the actual distance sum. It does **not**
establish the generally false inequality N+D>=2tau+6. A five-cycle with the
three terminals at positions 0,2,4 has N+D=10=2tau+4 and s=5; it is also a
sharp example for the stated cyclic inequality.

### Homogeneous B12-10 interfaces

The independent edge-subset certificates verify the strong within-triple
spectrum {3,4,5,6,8,9,10} for both triples {0,3,4} and {1,2,5}. Two crossing
edges then force every corresponding neighbor path into

    H = {7} union {12,13,14,...}

when C4, C8, and C16 are forbidden. Every three-port choice contains a strong
pair, so terminal diameter at most six is excluded for every choice and at
every neighbor order. The stronger conclusions requiring all three pair
constraints apply only to an entire homogeneous triple.

For that homogeneous triple, the written equality-case proof correctly gives
N>=26 for a larger D=6 intermediate neighbor satisfying the local cut
criterion, and N>=27 for an entire expanded D=5 tail whose three incoming
terminals have degree exactly two. The two-block bypass is separately ruled
out by an explicit C8. Both homogeneous complementary interfaces therefore
give the conditional shore estimate 27+12+27=66.

The N=24 intermediate analysis uses the local cut condition to obtain at most
one leaf; deficit six alone would not justify that step. The nearest-contact
paths reach the outside before another terminal, making the C5 and C10 path
arguments simple. In the short-arm-leaf case every C10 edge forces its two
contact depths to differ by three. The resulting contact graph has components
on at most four sites, so cannot contain the ten distinct contacts required.
The N=25 tail argument correctly uses all three terminals' direct outside
attachments to exclude C11 and C5+C6.

For an actually bipartite neighbor, the distance sum is even. If the three
terminals lie in one bipartition class, all pair distances are even and at
least twelve. The cyclic inequality then gives intermediate order at least
36 and expanded tail order at least 37. The mixed-color case gives 26 and 27.
Bipartiteness of a suppressed kernel or of B12-10 is insufficient; the actual
neighbor or tail must satisfy the condition.

### Kernel-location restrictions

The all-order core lemma gives a six-unit budget consisting of subdivision
vertices and the possible leaf edge. The support edges of a strong pair
cannot coincide or share an endpoint, since that gives an explicit terminal
path of length at most six. For a homogeneous triple they form an induced
matching: an edge joining endpoints of two support edges gives one original
kernel step plus at most five available budget units, because the third
support edge contains an unused subdivision vertex.

For sigma equal to the smallest size of a connected kernel subgraph meeting
an endpoint of each support edge, expansion and partial terminal chains give
the constructive inequality tau_B<=sigma+6. Consequently sigma>=7, or
sigma>=12 for three same-class terminals in an actually bipartite neighbor.
These statements exclude arbitrary-order families with the specified port
locations; they impose no general upper bound on admissible block order.

### Infinite dyadic path windows

The same strong spectrum plus two crossing edges supplies the offsets

    S = {5,6,7,8,10,11,12}.

For every dyadic P, a neighboring simple-path spectrum must avoid all positive
values P-S. For P=2^k with k>=4 these are precisely the intervals
[P-12,P-10] and [P-8,P-5]; the lower dyadic P=8 additionally forbids 1,2,3.
For example P=32 forbids 20,21,22,24,25,26,27 and P=64 forbids
52,53,54,56,57,58,59. This is an infinite family of restrictions, not a cap
at cycle length sixteen.

If the actual simple-path spectrum contains every integer in [L,U] and
U+5>=2(L+5), the least power of two at least L+5 lies in [L+5,U+5], giving
a prohibited path length P-5. For a spectrum containing all lengths of one
parity in its interval, use offset five for odd path lengths and offset six
for even path lengths, with U+s>=2(L+s). This interval coverage must be
proved for actual simple paths; a distance bound alone does not imply it.

## 8. Bounded falsification test of the cyclic inequality

`check_cyclic_metric.py` reuses the earlier normalized small-graph and seeded
graph generators but replaces their theorem check with the new inequality
on BFS distances. It independently rechecks C3/C4/C8 avoidance with the
separate bitset/two-four-path method used in the classification audit.
The normalized exhaustive generator is isomorphism-surjective; its counts
below are not counts of all labelled graphs or of isomorphism classes.

| Order | Connected cyclic generated graphs | Eligible terminal triples | Equality cases |
|---:|---:|---:|---:|
| 3 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 |
| 5 | 2 | 20 | 20 |
| 6 | 48 | 540 | 336 |
| 7 | 954 | 14,100 | 4,962 |
| **Total** | **1,004** | **14,660** | **5,318** |

A further 2,000 seeded connected cyclic samples with orders drawn from 8--40
all passed. Of these, 1,989 have at least three eligible terminals. They
contribute 59,048 checked triples and 594 equality cases. Seed: 9112215.
The exact receipt is `cyclic_metric_check.json`.

Reproduction:

    python research/twelve_blocks/check_cyclic_metric.py

These finite checks are supporting falsification evidence. The all-order
claims rest on the written arguments above. The combined results do not
establish that every hypothetical counterexample has the chain structure,
that all larger blocks are impossible, or that a replacement preserves global
cycle constraints. No Lean formalization or unrestricted conjecture proof is
claimed.
