# Research status — 15 December 2026

**The unrestricted Erdős–Gyárfás conjecture remains unresolved in this repository.**
The question is whether every nonempty finite simple graph of minimum degree
at least three contains a simple cycle of power-of-two length.

This page is the current navigation and evidence summary. It does not replace
the full hypotheses and proofs in the linked packets. The source snapshot was
checked at 2026-12-15T18:40:18Z. The [complete branch map](RESEARCH_BRANCHES.md)
and [machine-readable index](../RESEARCH_INDEX.json) include the separate
numbered continuations.

## Current continuation: theta regions and matching compatibility

- Branch: [research/theta-regions-matching](https://github.com/Bropdrop/erdos64-lean/tree/research/theta-regions-matching).
- Preserved commit: [`ab43ecf3a9151c041ba03f66c9d13f6bee846841`](https://github.com/Bropdrop/erdos64-lean/commit/ab43ecf3a9151c041ba03f66c9d13f6bee846841).
- [Packet overview](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/README.md), [independent internal reviews](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/REVIEW.md), and [verification manifest](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/verification_manifest.json).
- Immediate parent: [core theta-region packet at `577ea127`](https://github.com/Bropdrop/erdos64-lean/commit/577ea127e170286d5536cc108c4cff518350b8f1).
- Earlier dependency: [terminal exclusion, pentagon matchings, and weak dyadic lifting](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/README.md).
- Concurrent source: [theta-cluster density and mixed pentagon lifting](https://github.com/Bropdrop/erdos64-lean/blob/c5c210f7c86ba3adb361657514d30c31d016a30c/research/theta_cluster_density/README.md), at `c5c210f7c86ba3adb361657514d30c31d016a30c`, separately preserved in draft PR #42.

The current packet has written proofs, five replayed Python verification
programs, and separate internal reviews. It has **no new Lean formalization
or compilation**, and no external peer review is claimed. Its theta-region
proof explicitly uses Yeo's properly colored cycle separator theorem
(JCTB 69, 1997, 222–225; DOI 10.1006/jctb.1997.1728).
The concurrent packet proves the same theta-density bound and additional
mixed-block statements; it remains a separate source line.

### Theta-region boundary theorem

A theta(2,3,3) block has seven vertices and three internally disjoint paths
of lengths 2, 3, and 3 between two branch vertices. Its five degree-two
vertices are ports. For a collection of t vertex-disjoint induced blocks
in a finite simple subcubic graph, let:

- q count direct links between these blocks.
- c count components of their loopless link multigraph, including isolated blocks.
- beta count edges leaving their union.
- D_T be the total cubic degree deficit on their vertices.

If the union contains no power-of-two simple cycle, then

```text
2q + beta + D_T = 5t
q <= 2(t-c) + floor(2t/5)
t <= 5(beta + D_T) - 20c.
```

The result applies to any chosen theta region. A fixed global cycle cap is
not enough at unbounded t; excluding dyadic lengths up to 7t suffices for
a particular region. In a cubic graph partitioned entirely into these
blocks, beta=D_T=0, contradicting the inequality for t>0. Thus **every
nonempty finite simple cubic all-theta graph has a dyadic simple cycle**.

The proof computes exact local path spectra, classifies compatible
macrocycle sums at all orders, and applies Yeo's separator theorem after
deleting one edge from each exceptional deterministic circuit.
Parallel quotient links and shared block vertices between distinct
exceptional circuits are explicitly handled.
See [THETA_REGIONS.md](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/THETA_REGIONS.md).

### Improved eligible-edge bound

Let G be finite, simple, triangle-free, cubic, and avoid **every** dyadic
cycle length. Let F consist of its edges lying on no pentagon; n_0 counts
vertices on no pentagon. With c as above for all theta clusters,

```text
36|F| >= 13n + 26n_0 + 20c
|F| >= ceil(13n/36).
```

This improves the earlier coefficient 5/14 by 1/252 under the stronger
all-scale hypothesis. It does not assert a reduction of arbitrary
counterexamples to cubic triangle-free graphs, an improvement of the
matching coefficient 5/26, or sharpness of 13/36.
The source gives an explicit subcubic degree-deficit extension.

### Why a fixed short-cycle cap cannot settle the coefficient

For **every fixed B>=6**, there are arbitrarily large connected simple
cubic graphs with no dyadic cycle of length at most B attaining:

- |F|=5n/14, in one family;
- maximum matching size nu(F)=5n/26, in a different family.

The construction uses finite high-girth covers with a complete existence
argument. The quantifiers are "for every cap there exists a graph," not
"one finite graph avoids every dyadic length."
An explicit 6,526-vertex graph has 9,789 edges, no C3/C4/C8/C16, exactly
1,255 edges in a maximum eligible matching, and a verified C32.
The graph, matching, vertex cover, cycle witness, macro-girth certificate,
and independent replay are preserved together.
See [FINITE_CAP_SHARPNESS.md](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/sharpness/FINITE_CAP_SHARPNESS.md).

### Contraction compatibility and controls

The new [chord analysis](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/global_descent/MATCHING_CHORD_COMPATIBILITY.md)
tracks a witness cycle C whose contraction has dyadic length P.
If an unselected matching chord splits its arcs into quotient lengths
q_1 and q_2, then q_1+q_2=P. Either dyadic q_i produces a smaller-scale
witness; both are dyadic exactly when q_1=q_2=P/2.

Explicit subcubic graphs show that maximum eligible matchings, positive
matching density, and all-subset witness obligations on one matching
can coexist without a dyadic cycle before contraction.
Controls at P=8,16,32 check all 2,117 nonempty subsets.
Their positive degree deficits are essential: these are not
minimum-degree-three counterexamples. Additional
[shared-cycle controls](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/pairs/SHARED_CYCLE_CONTROLS.md)
show why witnesses cannot be assumed disjoint or forced to use every
jointly contracted edge.

## Concurrent continuation: mixed pentagon/theta lifting

The [concurrent packet](https://github.com/Bropdrop/erdos64-lean/blob/c5c210f7c86ba3adb361657514d30c31d016a30c/research/theta_cluster_density/README.md) at `c5c210f` has written arguments,
an exact finite induction base, and actual-graph control checks.
Its source files are not part of the primary continuation tree.
Its theta-density theorem overlaps the theorem above.

For vertex-disjoint induced pentagon and theta blocks with matching
port links, a simple dyadic quotient cycle of length m>=4 has a
dyadic simple lift except in exactly two passage profiles:

| Quotient cycle length | Theta passage costs (internal path plus outgoing link) | Other passages |
| --- | --- | --- |
| m is a power of four | Exactly one theta, costs {3,5,6} | Every other block is a pentagon entered and exited at adjacent ports, costs {2,5}. |
| m is twice a power of four | Exactly one theta, costs {4,5,7} | The same adjacent pentagon passages. |

The proof reduces general profiles to 231 pure and 738 mixed finite
induction bases. The source also checks all 21 two-turn profiles.
In a cubic host with a spanning partition and no dyadic host cycle,
every dyadic simple cycle in the underlying simple quotient must have
one of these exceptional profiles. Its two edges at the theta belong
to singleton link bundles; that theta has quotient degree at least four.

The current packet's [five-port follow-up](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/pairs/MIXED_RESIDUAL_PORTS.md)
sharpens this conditional route classification. The {3,5,6} residual requires
theta quotient degree five. A degree-four theta on such a cycle must have
one doubled {4,5,7} port pair; the cycle uses its complementary {4,5,7}
singleton pair and leaves the middle port of the length-two branch unused.
Degree-three thetas and degree-four thetas with a {2,5,6} double lie on no
dyadic simple quotient cycle. This does not exclude those blocks elsewhere.
The local check enumerates all 26 bundle partitions and the seven allowed
ones; a separate review rechecks the concurrent mixed induction bases.

Global minimum order, compared against **all** minimum-degree-three graphs,
guarantees some dyadic quotient cycle because the smaller simple quotient
has minimum degree at least three. The packet does not prove that arbitrary
counterexamples have such a spanning partition, or eliminate the residual
exceptional routes. Explicit deficient rings on 22 and 42 vertices prevent
an unjustified claim that local passage sums alone remove the exceptions.

## Previous continuation: terminal exclusion and weak lifting


- Branch: [research/terminal-pentagon-lifting](https://github.com/Bropdrop/erdos64-lean/tree/research/terminal-pentagon-lifting).
- Preserved commit: [`f05e8bc2efb4aac80919dfce88c3563d8c4fb74c`](https://github.com/Bropdrop/erdos64-lean/commit/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c).
- [Packet overview](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/README.md).
- [Independent internal review](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/REVIEW.md).
- [Verification manifest and exact source hashes](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/verification_manifest.json).
- Parent: [full-tree contractions and terminal excess](https://github.com/Bropdrop/erdos64-lean/blob/4696c97cfa0b290c6fe934330e6041e975c2ad94/research/contraction_next_20261215/README.md).

The earlier terminal packet has written mathematical proofs, seven replayed Python
verification programs, and separate internal reviews. It has **no new Lean
formalization or compilation**, and no external peer review is claimed.
Its earlier dependencies retain their own evidence status.

### Terminal results

Let G be finite, connected, simple, and subcubic, with no C3, C4, or C8.
Let three distinct terminals have degree at most two. Every simple path between
every terminal pair must have length in H = {7} union {12,13,14,...}.
Set N = |V(G)| and D = sum_v(3-deg(v)).

Under those hypotheses, D <= 7 implies **N+D >= 38**. The proof excludes the
parent's last equality case, a minimum terminal-connecting tree with arms
(3,4,9). See [the full proof](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/neighbors/STEINER_349_EXCLUSION.md).

For the inherited homogeneous B12-10 interface and bypass hypotheses:

| Quantity | Twelve-block packet | Parent continuation | Current bound |
| --- | ---: | ---: | ---: |
| Intermediate neighbor, D=6 | 26 | 30 | **32** |
| Whole expanded terminal tail, D=5 | 27 | 31 | **33** |
| B12-10 with two homogeneous expanded tails | 66 | 74 | **78** |

The first column is preserved in the
[twelve-block source](https://github.com/Bropdrop/erdos64-lean/blob/e316d9cb31c99e4d15a44f191dc43b62e9850f7a/research/twelve_blocks/README.md).
The middle column is preserved in the
[parent continuation](https://github.com/Bropdrop/erdos64-lean/blob/4696c97cfa0b290c6fe934330e6041e975c2ad94/research/contraction_next_20261215/README.md).
These historical files remain unchanged. The current 78 is a conditional
configuration bound, **not** an unconditional lower bound on every possible
counterexample.

For the particular minimum-tree shape (3,4,9), a stronger all-order inequality
is **3N+5D >= 134**. It gives N >= 36 for D=6 and N >= 37 for D=5.
Those fixed-shape values do not replace the general 32/33 bounds.
See [FIXED_349_BOUND.md](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/neighbors/FIXED_349_BOUND.md).
The same-part bipartite estimates in older packets have different hypotheses.

### Pentagon edges and matchings

For a finite simple subcubic C3/C4/C8-free graph, the components formed by
pentagons are single pentagons or seven-vertex theta graphs with path lengths
2,3,3. A third pentagon cannot meet such a theta.

For such a cubic graph of order n, let F contain the edges lying on no pentagon.
Then **|E(F)| >= ceil(5n/14)** and **nu(F) >= ceil(5n/26)**, where nu is the
maximum matching size. A sharper form tracks single-pentagon components;
the written proof also handles degree deficits in general subcubic graphs.

The endpoints of an eligible edge may lie on pentagons. The property concerns
the edge itself. Explicit graphs on 224 and 130 vertices attain the two
coefficients; both contain verified C16 cycles and are not counterexamples
to the conjecture. See [PENTAGON_CLUSTERS.md](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/pentagons/PENTAGON_CLUSTERS.md)
for the proof, deficit extension, prior-work attribution, and controls.

The contraction consequence assumes a cubic triangle-free counterexample
that is minimum among **all** finite simple minimum-degree-three graphs.
Every edge of F then requires a cycle of length 9,17,33,... through it.
Different edges may share witnesses. The matching bound does not prove that
all required witnesses are incompatible or that every minimum counterexample
is cubic and triangle-free.

### The weaker lifting requirement

Positive integer edge weights describe the lengths of replacement paths.
Only quotient cycles whose unweighted length is a power of two must have
power-of-two total weight.

| Quotient | Current result | Evidence boundary |
| --- | --- | --- |
| K3,3 | Complete classification into two families, including nonuniform weights. | Analytic proof with no exponent cap. The bounded check through rectangle weight 256 corroborates the proof. |
| K4,4 | Requiring power-of-two weights on every C4 and C8 forces one common power-of-two edge weight. | Analytic reduction and conclusion plus a complete normalized 512-sign lemma, independently implemented twice. |
| K_m,n, m,n >= 4 | The same uniformity follows by restriction to K4,4 subgraphs. | Consequence of the K4,4 theorem. |

A topological K4,4 needs degree-four branch vertices. Its theorem constrains
the mixed-degree route; it does not directly close the primitive cubic case.
See [WEAK_DYADIC_LIFTING.md](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/lifting/WEAK_DYADIC_LIFTING.md).

## Separate numbered continuations

The following four directories are **not present** in the preserved
`f05e8bc` or `ab43ecf` source trees. They must remain separately indexed.
Their claims retain the hypotheses in their own source files.

| Packet | Immutable source | Contribution and evidence status |
| --- | --- | --- |
| 092 | [PACKET092.md](https://github.com/Bropdrop/erdos64-lean/blob/83d8e2128baf977c12d193c651a2534025ddc584/research/independent092/PACKET092.md) | Twelve-vertex classification, bounded transfer, and terminal-ball packing. Conditional written arguments and finite certificates; not Lean. |
| 093 | [PACKET093.md](https://github.com/Bropdrop/erdos64-lean/blob/823da2f2193835fdf6e207f054bb390f5fec6d0f/research/independent093/PACKET093.md) | Radius-three completion exclusions under the primitive-block model. Conditional written reduction and exhaustive local certificate; the source does not claim a second independent implementation of its enumeration. |
| 094 | [PACKET094.md](https://github.com/Bropdrop/erdos64-lean/blob/47f7836dd39d43b32930b29c8e504561e4eb59b4/research/independent094/PACKET094.md) | Exact fixed-component all-cycle scaling via series classes and a compatible-model descent. Written proofs with finite independent checks; not Lean. |
| 095 | [PACKET095.md](https://github.com/Bropdrop/erdos64-lean/blob/dd79b204e603f8a3fa81b15d5c46cb3663b9bb22/research/independent095/PACKET095.md) | Variable scales under a stronger condition on every cycle, including K4 and complete-bipartite classifications. Analytic proofs with bounded cross-checks; not Lean. |

Packet 093 has distance/ball hypotheses that differ from the homogeneous
full-path-spectrum hypothesis above; its results are not automatically
superseded by 32/33. Packet 095's all-cycle rigidity also differs from the
weaker dyadic-cycle-only condition in the terminal/pentagon/lifting continuation.

## Other current and historical entry points

- [Exact twelve-block families](https://github.com/Bropdrop/erdos64-lean/blob/e316d9cb31c99e4d15a44f191dc43b62e9850f7a/research/twelve_blocks/README.md):
  ten unmarked shapes, 127 marked classes, and 121 path-spectrum profiles.
- [All-order geodesic bounds and global reduction controls](https://github.com/Bropdrop/erdos64-lean/blob/165ef1f1e3543958fa788124c3afb914328c7195/research/global_gap_20261215/README.md).
- [Full-tree subset contraction and three-terminal excess](https://github.com/Bropdrop/erdos64-lean/blob/4696c97cfa0b290c6fe934330e6041e975c2ad94/research/contraction_next_20261215/README.md).
- [Earlier research catalog through packet 051](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/README.md).
  Its “current” heading is historical; use this page for the December 15 frontier.
- [Historical formal and structural continuation log](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/docs/CONTINUATION.md).
  It is a preserved source, not the current repository-wide status.
- [All 57 research branches and 42 draft pull requests at this snapshot](RESEARCH_BRANCHES.md).

The older default-branch formal source baseline is
[`1a0cebe`](https://github.com/Bropdrop/erdos64-lean/commit/1a0cebe30b611b2855070184fef9d24f4d49957c), dated November 30.
Its 740-declaration, 18-module audit and recorded independent-kernel acceptance
apply to that specific abelian-cover release. They do not certify later
branch-only claims. [RESULTS.json](../RESULTS.json) preserves that record and
points to this current index; later packets provide their own receipts.

## Remaining mathematical obligations

The unrestricted conjecture has not been proved or refuted here.
The theta-region theorem eliminates the pure theta case; it does not
establish the universal reduction.

1. Use degree saturation to eliminate the exceptional mixed pentagon/theta
   routes, or prove the additional global conditions they must satisfy.
2. Handle vertices outside pentagon clusters and unbounded primitive cubic
   cores; a spanning pentagon/theta partition is not known in general.
3. Constrain simultaneous contraction witnesses across eligible edges and
   different trees, including overlapping witnesses and chord descendants.
   One maximum matching and a fixed finite exclusion cap are insufficient
   by the preserved controls.
4. Retain the mixed-degree comparison class: contraction can create
   degree-four vertices, and inclusion-minimality alone does not reduce
   arbitrary counterexamples to cubic graphs.
5. Establish the existence and compatibility of any topological model
   before applying a lifting theorem to it.

## Reproduction and maintenance

The current [packet README](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/README.md) lists five replay programs;
its [manifest](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/verification_manifest.json) fixes the source hashes,
dependencies, and verification scopes. These programs were replayed for
this continuation. The concurrent mixed packet has its own two commands
and explicit finite-base evidence.

The previous terminal packet's [README](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/README.md) gives all seven replay
commands; its [manifest](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/verification_manifest.json) fixes the
source hashes and scopes. This documentation refresh did not rerun or promote
the historical proof archives. It verified navigation, source identity, JSON
structure, and preservation of existing proof and evidence files.

After preserving a new continuation, update the current summary, immutable
source links, branch/PR snapshot, and RESEARCH_INDEX.json in a documentation
change. Keep historical receipts dated, retain distinct branch lines, and
state exactly which proof or verification status changed. A source branch
being present is not itself mathematical acceptance.

