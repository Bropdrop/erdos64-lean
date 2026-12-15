# Packet 078 — exact four-terminal metric closure for forced overlaps

14 December 2026. Written proof with finite exhaustive certificates, not
Lean-formalized or externally reviewed. No resolution of Erdős #64 claimed.

## Inputs and scope

The following repository revisions were retrieved for this run:
- research/odd-descent: 666770811c5f20e715207462d431ccf3a34af565
- research/cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
- research/short-arms-067: 3ff9d11db2ad718d61d22459b0fcbde7b86aae83
- research/unequal-boundary-068: 07b9c6d155b161e4079aee3a614175f74f1451d4
- research/joint-boundary-076: b3584d2fe0cb2737cf91b49626bcdaa442360e99
- research/exterior-geodesics-077: d0bbd457413de9264c75378bc5f434750d389775 (base).

Earlier Lean packing/link-chain results are distinct from the written
graph reductions and exhaustive certificates. This packet uses the five
forced-overlap conclusions of packet 077 as premises. It does not rely on
the earlier cubic completion-order estimates. The certificate reconstructs
the actual packet 067 fragment and the five overlap trees independently,
checking their dyadic-freeness at graph level.

## Setting and new theorem

Use the 46-vertex labeled fragment F of packet 067, with the labels of
068/077, in a hypothetical simple cubic dyadic-free graph G. As in 077,
F is induced, its 26 ports have one exterior edge each, and H* consists
of the exterior vertices and ports with only edges outside F. Distances
d refer to unweighted shortest paths in H*. Select consistent shortest
paths by the binary perturbation construction of 077.

Packet 077 forces a unique overlapping four-leaf tree T for each row
below. Its first selected path runs a to b, the second u to v; the
branch points x and y are adjacent. The arms a-x,u-x,b-y,v-y have
lengths i,k,j,h respectively.

| (a,u,b,v) | (i,k,j,h) |
| --- | --- |
| (42,43,44,45) | (1,13,13,1) |
| (31,36,33,32) | (7,9,8,6) |
| (33,38,37,36) | (9,7,6,8) |
| (36,43,38,37) | (7,9,8,6) |
| (38,45,44,43) | (9,7,6,8) |

The first row is triggered by d(a,b)=d(u,v)=15; the other four by
d(a,b)=d(u,v)=16. The new result is that the four additional distances
of the entire ambient H*, not merely of the selected tree, have the
following exact necessary domains:

| (a,u,b,v) | d(a,u) | d(a,v) | d(u,b) | d(b,v) |
| --- | --- | --- | --- | --- |
| (42,43,44,45) | 14 | 3 | {14,17,18,19,20,21,22,24,25,27} | 14 |
| (31,36,33,32) | 16 | 14 | {17,18} | 14 |
| (33,38,37,36) | 16 | {17,18} | 14 | 14 |
| (36,43,38,37) | 16 | 14 | {17,18} | 14 |
| (38,45,44,43) | 16 | {17,18} | 14 | 14 |

Thus in each row three of the four previously unspecified distances
are fixed, and the fourth has the stated restricted domain. This
gives 15 forced equalities (counted by row) and 18 possible complete
four-terminal distance matrices (10+2+2+2+2, counted by row). These
domains are exact for dyadic-free subcubic local controls F plus T
plus at most one exterior ear. They are necessary, not sufficient,
for a cubic completion.

## General third-geodesic lemma

Let H be a finite undirected graph of maximum degree three, and let
P and Q be two consistently selected shortest paths between four
distinct degree-one terminals, whose intersection is a nonempty
common segment. Their union T is a tree with four leaves. Assume
the branch nodes have degree three in T (as they do here).

For any two of these terminals, their ambient unweighted distance
either equals their tree distance or is attained by the graph T
together with a single new ear z--w, with the following properties:
- z and w are strictly internal vertices on exclusive arms of
  different selected paths, not the terminals or branch vertices;
- the ear's interior is disjoint from T;
- its length l satisfies 1 <= l < dist_T(z,w);
- adjoining this ear does not shorten either of the two original
  selected terminal-to-terminal distances.

Proof. If the two terminals are endpoints of P or Q, their tree
distance is already exact. Otherwise let R be their consistently
selected shortest path in H. Its intersections with P and Q
are each contiguous by the uniqueness/subpath property (077).
As R starts on one of P,Q and ends on the other, its intersection
with their union is either the entire R, or the union of two
disjoint end segments. In the first case R is the unique tree path.
In the second case there is exactly one intervening outside ear.
Its endpoints cannot belong to the shared segment: that would make
the two intersections meet or violate their contiguity. They cannot
be leaves, which have degree one, or branch nodes, which are
already saturated in T. They therefore lie on exclusive arms of
different paths. If l >= dist_T(z,w), replacing the ear by the
tree route gives a tree walk no longer than R. Its length is at
least the tree distance between R's endpoints, contradicting a
strict shortcut. The original paths remain shortest because the
enlarged tree is a subgraph of H. This proves the lemma.

This argument allows any ambient structure, including arbitrarily
many exterior cycles and further paths. The single-ear reduction
concerns only the distance under examination, not the topology
of the full exterior. In our application the ear is in H*, so
its internal vertices are also outside F (ports are leaves).

## Exact finite certificate

For each forced tree T, construct the unweighted graph K=F union T,
with all original labels, and enumerate all simple path lengths
between each pair z,w of internal exclusive-arm vertices. A visited
vertex mask excludes repetitions, and there is no length cutoff.
Independently check that K has no dyadic cycle.

For each z,w on different selected paths, enumerate all positive
ear lengths l < dist_T(z,w). Reject candidates that shorten either
original selected path. This uses the exact distance formula in
the tree with one ear:

    D'(p,q) = min(D(p,q),
                  D(p,z)+l+D(w,q),
                  D(p,w)+l+D(z,q)),

where D is tree distance. Every displayed candidate represents a
walk, so it cannot underestimate graph distance; every shortest
path uses the ear zero or one times, so the minimum cannot
overestimate it either.

For each remaining candidate, the enlarged K has a dyadic cycle
if and only if some simple z-w path in K has length 2^k-l.
Indeed every new cycle must traverse the entire new ear, whose
interior is new and has degree two in the local model. Removing
that ear leaves a simple internal path. Conversely every such
internal path closes with the ear. Powers through 128 suffice
because the expanded graphs have fewer than 128 vertices.

The exact enumeration counts are:

| Row | Shortcuts preserving original distances | Surviving shortcuts |
| --- | ---: | ---: |
| 1 | 1300 | 76 |
| 2 | 901 | 3 |
| 3 | 901 | 3 |
| 4 | 901 | 2 |
| 5 | 901 | 2 |
| Total | 4904 | 86 |

Thus 4818 possible shortcut profiles are excluded by actual dyadic
cycles. For every survivor, explicitly expand the ear, independently
enumerate simple cycles of the entire unweighted graph, check
maximum degree three, and run BFS on the exterior graph to confirm
all six terminal distances match the displayed formula. Include
the no-ear tree in each domain. The third-geodesic lemma proves
these domains are exhaustive necessary conditions even for an
unbounded cubic ambient graph.

Each surviving control has the two designated paths shortest in
the exterior. Consistent tie-breaking can choose both tree paths:
assign distinct binary perturbations to edges, with all ear-edge
perturbations greater than the sum of all tree perturbations, and
scale their total below one. This preserves unweighted shortest
lengths and prefers a tree path to an equal-length ear detour.
Hence the listed domains are sharp in the local subcubic class.
Since only one additional distance varies in each row, each
domain also determines the full six-distance matrix of that
local control. No claim of cubic completion is made.

## Reproduction and limitations

From repository root:

    python3 -I research/independent078/verify_metric.py

Local run passed all assertions, including independent graph-level
checks of the 86 surviving shortcut profiles and the five base
trees. The exact locally executed verifier has Git blob
b1fe52e93b07c202c3b261fdb8923cd2eccbad00 and SHA256
e68ebf8b46a66c4da58960f03b68f72aeac0f42d9c886199829a55ac1c4ac274.
The committed Git blob was independently retrieved and matched.

The result chooses third-geodesic metric propagation on the five
forced overlap cases, not general triple topology enumeration
or a stronger completion-order bound. The restrictions remain
conditional on containing F and the indicated short distances.
The next attack is to combine these exact distance matrices
across overlapping terminal sets, using consistent shortest-path
branch positions to test simultaneous forced configurations.
Higher-degree vertices invalidate the saturated-branch/leaf
premises unless enforced separately. No Lean proof, historical
priority or external review is asserted.

Astra workflow 49378627091 was checked again: all three jobs
remain terminal failures, with all three artifacts still listed.
The previously established credit_balance_exhausted diagnosis
is unresolved; no new paid submission, Codex usage or merge.
