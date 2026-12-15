# Packet 077 — exact compatibility of short exterior geodesics

14 December 2026. Restricted written graph theorem supported by exhaustive
finite computation. Not Lean-formalized or externally reviewed. No solution
of the unrestricted Erdős–Gyárfás conjecture is claimed.

## Inputs and scope

The current heads independently retrieved in this iteration were:
- research/odd-descent: 666770811c5f20e715207462d431ccf3a34af565
- research/cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
- research/short-arms-067: 3ff9d11db2ad718d61d22459b0fcbde7b86aae83
- research/unequal-boundary-068: 07b9c6d155b161e4079aee3a614175f74f1451d4
- research/boundary-expansion-069: b8521979be29a966366a7d7f7aac2ab142cfb36f
- research/mixed-block-lift-073: 6cdd7d1615f002746124d987424ab55357481b1f
- research/one-block-exact-074: 82fe3df6df6e306cfc54485baa4f5337a2c828af
- research/joint-boundary-076: b3584d2fe0cb2737cf91b49626bcdaa442360e99 (base).

Packet 075's exact commit 2e62d1a4fd9e04b8ab66f8348c7f0f5e7363d2c4
was also retrieved. A guessed branch alias for it was invalid; the
commit itself was accessible. Earlier Lean link-chain/packing theorems
are distinct from the written structural claims and finite certificates
in the subsequent packets. This packet does not depend on their
quantitative completion bounds, mixed-block density theorem, or any
unverified routing assertion.

Let F be the labeled 46-vertex unequal-arm fragment from packet 067,
with the labels of packet 068. Suppose a finite simple cubic dyadic-free
graph G contains F. The independent certificate below recomputes F and
its path spectra; it confirms that no additional edge between ports is
possible. All nonports are saturated by cubicity. Thus F is induced and
each of its 26 ports has exactly one exterior edge.

Define H* on the exterior vertices and the 26 ports by retaining the
exterior edges and the port-to-exterior edges but deleting all F edges.
Its ports are leaves. For distinct ports a,b, define d(a,b) as their
ordinary unweighted shortest-path distance in H*, or infinity if they
are disconnected.

## Theorem 1 — exhaustive two-distance compatibility through length 16

Of the possible individual distance specifications (a,b,l), a<b,
2<=l<=16, precisely 46 avoid an immediate dyadic cycle in F together
with an exterior path of length l. This is a local necessary condition,
not a claim that a distance can be realized in a cubic completion.

For two distinct specifications from these 46, the following are exact
compatibility counts in the restricted model consisting of F and the
union of two consistently chosen exterior shortest paths:

| Common ports | Compatible | Incompatible |
| --- | ---: | ---: |
| 0 | 662 | 202 |
| 1 | 151 | 9 |
| 2 | 0 | 11 |
| Total | 813 | 222 |

In particular all 211 incompatible pairs with distinct terminal pairs
are forbidden simultaneously in every cubic dyadic-free G containing F.
The remaining 11 incompatible pairs simply assign different distances
to the same two ports. The 813 compatible pairs are realizable in
dyadic-free subcubic local controls (F with the indicated exterior
forest), not necessarily in cubic graphs.

### Proof: consistently chosen shortest paths

In H*, give each edge weight 1+epsilon times a distinct power of two,
choosing epsilon so small that the sum of all perturbations is less
than 1. Every weighted shortest path is an unweighted shortest path,
and every pair in a connected component has a unique weighted shortest
path. Indeed a simple path is determined, up to reversal, by its edge
set, and different edge sets have distinct binary-weight sums. Positive
weights ensure shortest paths are simple. Every subpath is the unique
weighted shortest path between its own endpoints: a shorter or equally
short distinct alternative would contradict optimality or uniqueness.
Consequently the intersection of two such paths, if nonempty, is a
single common subpath. If two shared vertices were connected by
different subpaths, uniqueness between them would fail.

For disjoint port pairs, the paths are either vertex-disjoint or
intersect in one segment of positive edge length. A singleton interior
intersection would require four incident edges, contradicting cubicity.
No port can be an interior path vertex because it is a leaf of H*.
The overlap union is therefore a tree with four distinct leaves,
two degree-three branch nodes, and four positive-length arms. For
pairs sharing exactly one port, the paths share a positive initial
segment and then split into two disjoint arms; the union is a Y tree.
The common segment cannot be the entirety of either path, since
the other endpoints are distinct leaves. Identical endpoint pairs
must have identical unweighted distance.

This argument is essential: assuming all exterior excursions are
disjoint would give false exclusions. The consistent shortest-path
choice reduces arbitrary intersections to a finite exact universe
without assuming that arbitrary simple exterior paths have this form.

### Exact cycle tests

For each unordered pair of ports enumerate the entire simple internal
path-length spectrum in F using a visited-vertex mask, without a
length cutoff. An exterior path of length l is forbidden iff some
internal length plus l is a power of two. The union of the two
paths is a simple cycle; conversely every new simple cycle in
F plus a single exterior path has this form.

For distinct ports a,b,c,d define T(a,b;c,d) to be the exact internal
edge counts of simple cycles in F plus two disjoint exterior ears
(a,b) and (c,d), using both ears. To enumerate T, traverse the first
ear a->b, mark a and b visited, then DFS internal edges, permitting
one zero-cost jump c->d or d->c when the destination is unvisited.
A return to a through an internal edge after using that jump records
the internal edge count. The jump represents the entire second
ear, which has no other vertex in F. This enumerates precisely
the simple cycles using both ears and counts no exterior edges.
For lengths l,m the two-ear cycle test is therefore whether
T contains 2^k-l-m. Single-ear cycles are tested separately.

For shared-endpoint paths (x,y,l),(x,z,m), enumerate all common
prefix lengths t in 1..min(l,m)-1. The third path in the resulting
Y tree has length l+m-2t. Check the single-ear criterion on it.
Every simple cycle meeting the Y tree must traverse exactly one
leaf-to-leaf passage, since two such passages cannot be disjoint
in a tree with three leaves. Thus this condition is exact.

For four distinct terminals (a,b,l),(c,d,m), test the disjoint
case by T. For overlap choose the order (u,v)=(c,d) or (d,c)
on the second path. Choose positive central length t, and positive
arm lengths i,j,k,h satisfying i+t+j=l and k+t+h=m. The branches
on the first side are a,u with lengths i,k and the second side
b,v with lengths j,h. Four additional leaf-to-leaf paths have
lengths i+k, j+h, i+t+h, j+t+k. Test all four single-ear spectra.
If a simple cycle uses the central segment, both branch nodes
are used and no additional exterior passage is possible. If it
does not use the central segment, the only possible two disjoint
exterior passages are the side paths a-u and b-v. Their exact
joint test is T(a,u;b,v) with lengths i+k and j+h. These tests
exhaust all simple cycles in F plus the four-leaf tree.

Every enumerated graph has at most 46+30 exterior vertices
(and in fact at most 76 vertices total for these path lengths).
The verifier checks powers 4,8,16,32,64,128, which covers all
possible cycle lengths. All surviving topologies can be expanded
as actual forests with positive-length paths and new vertices.
Their designated paths are shortest in H* because the exterior
component is a tree. Unused ports are still leaves or isolated
in H*, and still degree two in the full local control.
This proves exactness for the local model and the claimed
necessary conditions in every cubic completion.

## Theorem 2 — five forced-overlap configurations

For the following distance pairs, vertex-disjoint shortest paths
are impossible, and exactly one normalized four-leaf tree survives.
The notation (a,u;i,k) means arms from a,u to the first branch of
lengths i,k; (b,v;j,h) describes the second branch. In every row
the central segment has length exactly one.

| First distance | Second distance | First side | Second side |
| --- | --- | --- | --- |
| d(42,44)=15 | d(43,45)=15 | (42,43;1,13) | (44,45;13,1) |
| d(31,33)=16 | d(32,36)=16 | (31,36;7,9) | (33,32;8,6) |
| d(33,37)=16 | d(36,38)=16 | (33,38;9,7) | (37,36;6,8) |
| d(36,38)=16 | d(37,43)=16 | (36,43;7,9) | (38,37;8,6) |
| d(38,44)=16 | d(43,45)=16 | (38,45;9,7) | (44,43;6,8) |

In particular the first row forces d(42,45)=3: the two unit arms
and common edge exhibit a length-three path; the only permitted
length-two pair is (32,43), and there is no new port-to-port
edge. These are exact additional structural constraints, rather
than an assumption that disjoint routes can always be chosen.

The checker enumerates 657 surviving disjoint profiles, 548
Y profiles, and 19 four-leaf overlap profiles. Every one of the
19 expanded overlap graphs is independently checked by ordinary
graph-level simple-cycle DFS, with zero dyadic cycles. For each
of the five forced-overlap rows, expanding the alternative
disjoint paths gives an independently validated dyadic cycle.
Thus the five overlap controls are explicit falsifications of
a disjoint-only compatibility test. They are subcubic with
degree-two sites, NOT counterexamples to Erdős #64.

## Replay and evidence

Run from repository root with Python 3 standard library only:

    python3 -I research/independent077/verify_geodesics.py

Executed locally successfully with 46 individual distance
candidates, all 1035 pairs, the counts above, and all five forced
overlap controls. Locally executed file:
Git blob 354f721dc9852d72258fdd2419fdde5bd0c9b7e7
SHA256 65b18b306d1ac5589a536ca0c23787d6a3ca220c7240dc80e6550f75b0f4a85f.

The proof uses no general existence of a C5/C7 factor or of this
specific fragment in a minimal counterexample. For higher-degree
ambient graphs a singleton intersection may have degree four,
and ports may no longer be leaves; the exhaustive classification
here is cubic-only. The perturbation/subpath lemma itself works
in any finite undirected graph with positive weights. No improved
completion-order bound is claimed in this packet, and no historical
priority is asserted. The next attack is simultaneous constraints
on three or more consistently chosen geodesics, including
overlaps and forced branching, and extension to higher-degree
intersection types. Pairwise local compatibility is necessary,
not sufficient for global realization.

The exact prior Astra run 49378627091 was rechecked: three
completed failed jobs and three extant artifacts. The established
credit_balance_exhausted diagnosis remains unresolved. No new paid
calls, Codex delegation, or merges performed.
