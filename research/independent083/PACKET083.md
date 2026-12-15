# Packet 083 — four-cut matching and width-three windows

15 December 2026. Restricted written proof with an exhaustive finite certificate,
not Lean-formalized or externally reviewed.

## Provenance

Heads checked on this iteration:
- research/odd-descent: 666770811c5f20e715207462d431ccf3a34af565
- research/cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
- research/short-arms-067: 3ff9d11db2ad718d61d22459b0fcbde7b86aae83
- research/thin-layer-gap-082 (base): 296ef4f77aa650a9b614906c3f079cca4fdef3fc

Packets 067, 081, and 082 were read afresh. The earlier Lean path-packing
results are distinct from the later written structural arguments and finite
certificates. The full historical Lean archive was not rebuilt. The new
result is an improvement of the primitive cubic singleton-ball argument,
not a claim about unrestricted BFS layers or all minimum-degree-three
graphs.

## 1. Four-edge cuts are matchings

Let G be a simple cubic graph with every cut whose two shores each contain
at least two vertices having size at least four. Suppose a vertex set S
and its complement both contain at least three vertices, and the cut
delta(S) has size four. Then no vertex is incident with two cut edges.

Indeed, if v in S has d >= 2 neighbors outside S, the cut of S minus v
has size 4+3-2d <= 3. Both shores still contain at least two vertices,
a contradiction. Apply the same argument to the complementary shore.
Thus the four cut edges form a matching. This is a written elementary
argument, not a finite search.

In particular this applies under the primitive cubic hypotheses of 081:
3-connectivity implies 3-edge-connectivity, and nontrivial 3-edge cuts
are excluded. In the singleton exterior ball setting of 081, B_j has
exactly one incidence into F, and t_j edges into the exterior complement.
For j>=4 both shores have at least three vertices. Hence t_j>=3,
and whenever t_j=3 all three exterior crossing edges have distinct
endpoints on both shores.

## 2. All-scale singleton layer theorem

Consider consecutive BFS layers in a triangle-free cubic graph,
with every vertex having at least one predecessor and all degree
incidences accounted for by the two adjacent cuts and internal edges.
Assume the two boundary cuts and all intermediate cuts have size >=3,
and every size-three cut in this layer model is a matching. Assume no
C4, C8 or C16. Then every layer has width >=3, and among any eight
consecutive layers at least one has width >=4.

Proof of the first assertion: for layer width m, adjacent cut sizes
u,v, and e internal edges, 3m=u+v+2e. Thus m>=2. If m=2 then
u=v=3 and e=0. A size-three matching cannot meet only two vertices,
a contradiction.

The second assertion is established by the complete finite enumeration
in Section 3. Consequently for every n>=0 consecutive layers obeying
these hypotheses, partition into floor(n/8) disjoint full windows
of eight, plus a remainder. Every full window contributes at least
25 vertices, and the remainder at least three per layer. Therefore

    total population >= 3n + floor(n/8).

This is an all-scale conclusion, with asymptotic lower width bound
25/8=3.125, improving 082's 8/3 under the stronger matching condition.
We do not claim optimality or that these narrow windows are the only
local obstructions.

## 3. Complete finite certificate for eight width-three layers

Label the vertices of each layer separately 0,1,2. Retain the incoming
degree triple inc for the current layer, but omit its internal edges
until the next extension. At the first layer all incoming degrees
are positive and their sum is at most six: the total degree sum is
nine and the outgoing cut has size at least three. Up to relabeling
there are six sorted triples (allowing even ones that do not extend).

For each extension enumerate every subset E of the three possible
internal edges other than the triangle. The outgoing degree of
vertex i must be exactly 3-inc[i]-deg_E(i). Reject if negative
or if the sum is less than three. If the sum is three the outgoing
degree triple must be (1,1,1), by the matching property.

A crossing edge matrix to the next layer has three nonempty binary
columns because every next-layer vertex needs a predecessor. Each
column is represented by a mask from 1 to 7. Sort the columns:
the next-layer labels can be freely permuted without changing any
earlier edges. Enumerate all multisets of three columns, keeping
exactly those with row sums equal to the required outgoing degrees.
For a size-three cut this also ensures one edge per column, so it
is a matching on both sides. Column popcounts give the next
incoming degrees. All genuine windows are represented: initial
relabeling sorts the first degree triple, and each subsequent
relabeling sorts the columns independently. No isomorphism
assumption or pruning based on numerical cycle-length estimates
is used.

Add the current internal edges and the crossing edges. Any newly
created cycle must meet the current or next layer. Use exact
visited-vertex DFS from those six vertices to test for cycles of
the forbidden lengths. Every cycle is simple by the visited mask.
The DFS checks closing adjacency at the exact target depth. Stop
a branch if it contains a forbidden cycle, since all later
extensions retain that cycle as a subgraph.

At the eighth layer we do not even require its internal edges or
outgoing cut to be filled in. This deliberately relaxes the
constraints, so exclusion of every such prefix suffices to exclude
every actual eight-layer window.

Actual counts of normalized prefixes, NOT graph isomorphism counts:

 layers                  1  2  3  4  5  6  7  8
 avoid C3,C4,C8           6 16 33 51 54 52 52 52
 avoid C3,C4,C8,C16       6 16 33 51 54 40  8  0

For all 52 eight-layer prefixes surviving the C3/C4/C8 test, a
second unrestricted least-root DFS enumerates the full simple-cycle
spectrum and verifies absence of C3,C4,C8 and presence of C16.
Thus C16 genuinely supplies additional leverage in this relaxed
finite model. This does not assert the 52 prefixes can be completed
to primitive cubic graphs. No ambient size bound is imposed.

## 4. Conditional 558-vertex order bound

Use 081's exterior model for the labeled 46-vertex fragment F of 067.
For a singleton part, the radius-four exterior ball contains at least
11 vertices by 069. The radius-j cut for j>=4 has size t_j+1>=4
in the full graph, and if t_j=3 its three exterior edges form a
matching by Section 1. The absence of other port incidences out to
the chosen radius is inherited from 081's verified cross-distance
packing. The hypotheses of Section 2 therefore apply to layers
5 through r, with the two requisite boundary cuts. The new bound is

    f_1(r) = 11 + 3(r-4) + floor((r-4)/8), r>=4.

Keep the earlier pair/triple lower bounds of 081 and all eleven
radius assignments of 082 without further optimization. The script
reproduces the old numbers and calculates the new numbers:

 pattern    082    083
 00000      549    597
 00001      546    586
 00010      545    585
 00011      571    608
 00100      536    581
 01000      527    571
 01001      527    565
 01010      525    564
 01011      553    587
 01100      515    557
 10000      541    584

The minimum is 557; cubic order is even, so |V(G)|>=558.
This is conditional on the earlier 069 initial ball certificates,
081 activity/metric exclusions and radius assignments, and the
specific primitive cubic completion hypothesis. The script checks
the inherited arithmetic, not the earlier metric inequalities
or ball certificates independently. No universal order bound is
claimed.

## Replay and verification

    python3 -I research/independent083/verify_width.py

Locally executed standard-library-only Python certificate passed.
Git blob 16222aa80fbd6b68eefaf6b21f5784334c32fa62.
SHA256 7a1b7ffbd28c92cfe61f4f760b7b260eb45bb0c8076e8580862d97fec1c33f49.
The GitHub connector returned the identical committed blob SHA.

## Limits and next target

The improvement comes from a structural matching property omitted
from the previous primitive singleton analysis and a new 16-cycle
certificate. It does not force a bounded exterior diameter, the
presence of F, or a length-preserving reduction in arbitrary
minimum-degree-three graphs. In particular the cut matching
argument uses cubicity. Next investigate exact passage spectra
across the remaining four-edge cuts, with care not to substitute
a minor for a length-preserving lift. No historical priority,
Lean formalization, independent peer review, or complete proof
is claimed.

Astra workflow 49378627091 was rechecked: three completed failed
jobs and three unexpired artifacts listed. The previously established
credit_balance_exhausted diagnosis remains unresolved; no new paid
request, Codex use, secret inspection or merge was performed.
