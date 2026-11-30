ERDOS 64: LEAN FORMALIZATION OF THE FOUR-BASE COVER REDUCTION
Version 003 — 30 November 2026

STATUS

This project contains checked Lean proofs of the finite subdivision
certificates, arbitrary-permutation cover construction, exact simple-cycle
expansion, and the reduction to smaller cubic graphs.

The finite-size conclusion for 1–12 sheets is a checked implication with one
explicit external mathematical hypothesis, Erdos64.CubicBound48. The package
does not supply a Lean proof of that published exhaustive finite-graph bound.
It introduces no axiom to assert it. It does not solve the full Erdos-Gyarfas
conjecture (Erdos Problem 64).

The all-degree reduction to a strictly smaller counterexample is unconditional:
it does not use CubicBound48. All graph-cycle conclusions use Mathlib's actual
SimpleGraph.Walk.IsCycle predicate, including its simplicity conditions.

MAIN CHECKED STATEMENTS

1. Erdos64.up_to_twelve_sheet_census_covers

   Given bound : CubicBound48, a sheet count 1 <= d <= 12, any one of the
   four explicitly encoded 24-vertex census bases, and arbitrary permutations
   on its edges, the resulting cover contains a simple cycle of length
   16, 32, 64, or 128.

2. Erdos64.eight_sheet_census_covers

   The requested d = 8 specialization, with the same explicit bound parameter.
   Its lifted graph has 192 vertices. No commuting-label, transitivity,
   connectedness, abelian-group, or restricted-monodromy hypothesis is used.

3. Erdos64.census_cover_not_counterexample_order_minimal

   For every positive d, if a cover of one of these four bases has no simple
   power-of-two cycle, it is not minimal in vertex count among counterexamples
   with minimum degree at least three. This theorem has no CubicBound48
   parameter. The proof
   exhibits a smaller simple cubic counterexample on 4*d or 2*d vertices.

4. Erdos64.UniformTheta.cycle_of_not_separated

   If two of the contracted theta matchings have the same endpoints, their
   distinct lifted paths form an actual simple cycle of length 2*L. At L=8
   this is a 16-cycle. This result also requires no finite-graph bound.

WHAT THE FINITE CERTIFICATES CHECK

Certificates.lean contains all four literal 36-edge graphs on vertices
0,...,23. Ordinary kernel `decide` proofs check the listed graph properties
and every path certificate. FiniteModel.lean independently exposes these as
actual Mathlib simple graphs and indexed uniform subdivisions.

Base     Branch vertices          Kernel          Common path length
0        0, 19                    three-path theta       8
1        2, 3, 16, 18             K4                     4
2        1, 5, 12, 19             K4                     4
3        0, 4, 17, 21             K4                     4

The checks include path endpoints, all required adjacency relations, path
injectivity, interior avoidance of every branch vertex, and pairwise
interior separation. For each K4 subdivision, all six branch pairs occur.
Only increasing endpoint pairs are used to orient these six paths.

The six original JSON inputs are included under data/. The generator is a
convenience for reconstructing Certificates.lean; Lean checks the embedded
literal data and does not need to trust the Python generator.

THE ARBITRARY-COVER MODEL

For a base graph B and a sheet type S, PermutationCover B S supplies a
permutation for each oriented base edge; reversal uses the inverse. The
cover's vertices are pairs (base vertex, sheet). Adjacency means that the
base vertices are adjacent and the specified permutation maps one sheet to
the other.

GraphCoverExamples.lean proves that completely unrestricted labels on the
actual unordered edges can be supplied to construct this model. Labels on
nonedges need not be supplied. Reconstructing any cover from its increasing
edge orientations gives exactly the same graph. The model therefore imposes
no unintended restriction through its orientation convention or diagonal
labels.

It also proves the local covering property: projection gives a bijection
between the neighbors of a lifted vertex and those of its base vertex.
Degrees are preserved, each fiber has d vertices, and the total vertex count
over a 24-vertex base is exactly 24*d.

WHY THE EXPANSION PROOF ESTABLISHES SIMPLE CYCLES

PermutationCover.along composes edge permutations in traversal order. Every prefix
is an equivalence of sheet sets. PermutationCover.liftPath records both the base
vertex and the transported sheet at each position.

For a replacement path, the proof verifies each lifted edge, both endpoints,
and injectivity of the path. A backward traversal uses the same canonical
lifted path read backward. It does not commute or reorder permutations.

If two interiors meet, the finite base certificate first identifies their
canonical base path and position. Injectivity of the prefix permutation then
identifies their initial sheet. Thus their lifted, unordered endpoint pairs
coincide. CycleSequence.edge_index_unique proves that a simple contracted
cycle of length at least three cannot reuse such an unordered edge.

UniformPathRing.halfOpen_injective combines this separation with branch
injectivity. The expansion reads the half-open paths in cyclic order using
quotient and remainder. Every edge is checked, including transitions between
paths and the final-to-initial junction. This gives an injective cyclic
enumeration of exactly m*L vertices. The bridge to Mathlib constructs an
actual walk, proves IsCycle, and proves its exact length.

The theta parallel-edge case is handled separately by a ring of two distinct
paths. It is not treated as a length-two simple cycle in a simple graph.

HOW THE FINITE-SIZE CONCLUSION FOLLOWS

For bases 1–3, contraction yields a simple cubic graph on 4*d vertices.
Each distinct pair of branch colors has one permutation matching. Simplicity
and degree three are proved directly, even for noncommuting labels.

When d <= 12 this order is at most 48. CubicBound48 supplies a simple cycle
of length 2^k. Its injective vertex enumeration proves 2^k <= 4*d <= 48,
so k is 2, 3, 4, or 5. Expanding by four gives 16, 32, 64, or 128.

For base 0, the three paths induce three matchings on two fibers. A matching
collision gives a 16-cycle directly. Otherwise the contracted graph is
simple and cubic on 2*d vertices. For d <= 12 it has at most 24 vertices;
its dyadic cycle has length 4, 8, or 16. Expanding by eight gives 32, 64,
or 128. This proves the same displayed four-length conclusion for every base.

THE EXTERNAL HYPOTHESIS AND ITS SOURCE

CubicBound48 states that every nonempty finite simple graph with at most
48 vertices and degree exactly three at every vertex has a simple cycle
whose length is 2^k for some k >= 2. Nonemptiness excludes the vacuously
cubic empty graph. Connectedness is not assumed.

Source: Guillaume Ducoffe and Bogdan Dumitru, "Towards a more structured
search for Erdos-Gyarfas counter-examples," arXiv:2609.28594v1,
Theorem 5.1(3), 23 September 2026.
https://arxiv.org/html/2609.28594v1

The paper establishes this clause by finite computation. This package does
not replay that computation or claim that it has supplied its Lean proof.
Consequently the finite-size closure theorem remains conditional inside Lean.
The source theorem's published mathematical conclusion is the hypothesis
needed to apply the checked implication.

The structural cycle-expansion argument also explains the unconditional
minimality reduction. If the original cover had no power-of-two cycle, its
contracted graph could not have one either. In the theta case, a parallel
pair is already excluded by the direct length-16 construction. For d >= 1,
4*d < 24*d and 2*d < 24*d. This yields a strictly smaller simple cubic
counterexample without using any finite-size result. The general
subdivision/minimality principle is consistent with the same paper's
Theorem 3.8; this project checks its application to these concrete covers.

ACTUAL RULE30 REPOSITORY REUSE

Rule30RelationalCore.lean retains and recompiles the generic relation
definitions and proofs from Rule30Submission.ClockMonoid, including path,
append, and blocks. The retained declaration bodies are verbatim; unrelated
imports were replaced to avoid pulling in the cellular-automaton project.

Repository: Bropdrop/AI-Discovery
Commit: e57295288aedc6f7c39af23c80a5246b61cd1dc7
Source: studies/rule30-039/MonoidCore.lean
Git blob: 86a18c4a5cbae7d76916e600164f38583aef2d3a
Full-source SHA256:
0152ec91a4e512c5c924a0a34cb9deae6760326aba937b894aee9383d377d4c7

Rule30Bridge.lean directly invokes the original ClockMonoid.path theorem
with the actual lifted vertex sequence as its witness. Both Boolean labels
are interpreted by the cover adjacency relation, and a word of length L
represents exactly L successive edges. Additional bridges call append and
blocks for composition. Concrete corollaries cover every replacement path
in each of the four bases.

These relations certify walks and endpoints. The separate injectivity and
interior-separation proofs establish simplicity; the relation theorem alone
is not used to infer a simple cycle. The formalization does not transfer
Rule30-specific dynamical claims to unrelated graph problems. The main
cycle-closure proof uses the covering and simplicity lemmas directly; the
Rule30 bridge supplies separately checked supporting composition certificates.

PROJECT GUIDE

Certificates.lean         Literal census data and finite kernel checks
FiniteModel.lean          Actual graphs and indexed subdivision structures
GraphCover.lean           Arbitrary covers and prefix-bijective path lifts
GraphCoverExamples.lean   Unrestricted edge labels and covering properties
CycleTransfer.lean       Simple cycle expansion and Mathlib cycle bridges
K4Cover.lean             Simple cubic K4 covers; explicit CubicBound48
K4Lift.lean              Arbitrary K4-subdivision lifts and bounded closure
ThetaCover.lean          Three matchings; collision/separation alternative
ThetaLift.lean           Simple contracted theta cycles lift and expand
ThetaParallel.lean       Direct cycle from parallel contracted theta paths
Rule30RelationalCore.lean Pinned generic Rule30 relation proofs
Rule30Bridge.lean        Their actual application to the graph-cover paths
Main.lean                All four bases, 1–12 sheets, and eight-sheet theorem
Minimality.lean          Unconditional all-degree smaller-graph reduction
Audit.lean               Theorem signatures and transitive axiom reports
verify.py                Fresh source build and dependency audit
rule30-provenance.json    Exact Rule30 source identification
data/                    Self-contained finite-certificate inputs

PINNED REPRODUCTION

Lean: leanprover/lean4:v4.35.0
Mathlib: 56a005855ea17e0b0958f73ec801ae140b0a1679

With elan and Lake installed, from this project directory:

    python3 verify.py

The verifier performs lake update, lake exe cache get, lake build, and the
transitive axiom audit. For a source build alone, the first three Lake commands
can also be run manually.

The included lakefile and manifest pin the dependency revision. Ordinary
checking of the submitted sources is the verification criterion. Prebuilt
.olean files are not included in the distributable archive. The package's
verification report and logs record the actual completed checks. The recorded
run used the existing matching Lean/Mathlib environment and freshly rebuilt
every submitted proof module through verify.py's --runner option; it does not
claim to have performed a fresh dependency download. The portable default
workflow above obtains the pinned dependencies through Lake.

TRUST AND SCOPE

The completed fresh build passed: all 14 mathematical source modules and the
Audit module compiled. The all-declaration audit inspected 614 kernel
declarations, including definitions and generated helpers as well as
theorems. Byte-for-byte certificate regeneration from the six JSON inputs
also passed. See audit.json and verification/ for exact records and hashes.

The proof sources contain no proof placeholders, no newly declared axioms,
and no native_decide calls. The advertised declarations' transitive axiom
dependencies are checked against Lean's standard propext, Classical.choice,
and Quot.sound foundations. The explicit CubicBound48 theorem parameter
remains visible in the printed signatures; an axiom-list check alone would
not remove or prove that parameter.

The four graph labels are fixed by their supplied edge data. This project
does not claim the same result for arbitrary 24-vertex bases. Historical
five-sheet and seven-sheet enumerations, S8 search logs, and barbell orbit
enumerations are not required by this structural Lean proof. Their original
reproduction material remains in the earlier research packet.

No priority claim is attached to the underlying subdivision principle or
the external finite bound. The deliverable is a reproducible formalization
of the concrete cover reduction and an explicit accounting of what remains
outside its kernel-checked proof.
