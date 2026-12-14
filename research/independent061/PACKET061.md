# Erdős–Gyárfás research packet 061 — sharp C5/C7 multiplicities and a minimum-degree quotient

**Status (14 December 2026):** A new elementary four-link theorem, a computer-assisted complete local three-ring classification, and a **conditional primitive-cubic structural consequence**. The full Erdős–Gyárfás conjecture is **not solved**. This extends packet 060. The new results use actual simple cycles in the original graph and do not assume that contraction preserves cycle lengths.

## Setup and precise scope

Let `G` be a finite simple cubic graph carrying a spanning 2-factor `F`, all of whose components are pentagons (`C5`) or heptagons (`C7`). Distinct factor rings are vertex-disjoint. Every inter-ring link is an actual edge, and because the graph is cubic, all incident link sites on each ring are distinct. Additional factor edges may be chords inside a heptagon; a pentagon chord would immediately produce a square. Throughout, a **dyadic cycle** is a *simple* cycle of length `2^k` with `k>=2`.

For the later primitive-core corollary, additionally suppose `G` is 3-connected and every three-edge cut isolates one vertex. The factor quotient is a multigraph formed by contracting its rings. Write `H` for the **underlying simple graph** after discarding loops and merging all parallel links. A quotient edge remembers an actual nonempty bundle of matching links.

## Theorem A — four C5–C7 links force a 4- or 8-cycle (hand proof)

**Theorem.** If a pentagon and a vertex-disjoint heptagon have **four or more** distinct links forming a matching between them, then their union contains a simple cycle of length **4 or 8**. In particular, the previous upper bound of four in packet 060 can be sharpened to **three**.

**Proof.** Choose any four links. If some pair already gives a 4- or 8-cycle, finish. Otherwise packet 060's elementary two-link table says that every *adjacent* pair of contact sites on the pentagon must be mapped by the links to contact sites at cyclic distance **three** on the heptagon.

Any four distinct vertices of a pentagon form a path of three consecutive pentagon edges. Name them `p0,p1,p2,p3` in that order. Their matched sites on the heptagon form a four-vertex path in the graph connecting heptagon sites at cyclic distance three. This distance-three graph is itself a 7-cycle. Since the link sites are distinct, the path must proceed consistently around that cycle. By rotating and reflecting the heptagon we may label their images `q0,q3,q6,q2`.

The following is therefore an actual **8-cycle**:

    p0, p1, q3, q2, p3, p2, q6, q0, p0.

The four `p`/`q` changes are selected links; `p0-p1`, `p3-p2`, `q3-q2` and `q6-q0` are ring edges. All eight preclosing sites are distinct. QED.

**Finite cross-check:** All `C(7,4)*C(5,4)*4! = 4,200` four-link injections were checked. In 4,130 an already-selected pair supplies a 4- or 8-cycle. In the remaining **70**, the four-link 8-cycle exists. No counterexample. The hand proof does **not** depend on the enumeration.

Together with packet 058's pentagon–pentagon bound and packet 060's heptagon–heptagon bound, the maximum multiplicities in a dyadic-free `C5/C7` factor are now:

| Pair of factor rings | Maximum number of links |
|---|---:|
| C5–C5 | 1 |
| C5–C7 | **3** |
| C7–C7 | 3 |

## Theorem B — forbidden five-link junctions (complete finite classification)

**Theorem.** In a dyadic-free graph with a `C5/C7` factor, none of the following local three-ring stars can occur:

1. A **C5** ring with three matching links to one **C7** ring and two matching links to a *different C7* ring.
2. A **C7** ring with three matching links to one **C7** ring and two matching links to a *different C7* ring.
3. A **C7** ring with four matching links to a **C5** ring and two to a different **C7** ring. Case 3 is now redundant by Theorem A, but remains independently audited.

Indeed every locally admissible configuration has an **actual simple 16-cycle** using two links to each leaf and the corresponding disjoint ring arcs, or already has a shorter dyadic cycle. This is a *finite computer-assisted theorem*: the independently replayable checker enumerates all matching-link choices and, after the elementary two-link exclusions, uses the exact two-path routing formula on the central ring. Disjoint arcs on the same ring and disjoint factor rings ensure that each length realized by that formula is a **simple** cycle, not merely a quotient walk. A separate graph-level search validates representative witnesses.

| Central ring | First leaf / links | Second leaf / links | Labeled configurations passing all two-link checks | All force |
|---|---|---|---:|---|
| C5 | C7 / 3 | C7 / 2 | 6,860 | C16 |
| C7 | C7 / 3 | C7 / 2 | 16,464 | C16 |
| C7 | C5 / 4 | C7 / 2 | 2,940 | C16 (or shorter) |

The completed certificate covers the full set of labelings; every set of ring-link sites is included. No graph of arbitrarily large order is being enumerated.

## Theorem C — quotient-triangle obstruction to a three-plus-two junction

**Theorem (computer-assisted).** Suppose three *distinct* factor rings form a triangle in the underlying factor quotient, and at one of the three rings the incident multiplicities along the triangle are at least **three** and **two**. If every ring is a `C5` or `C7`, then the union of these three rings and their selected links contains a simple **4-, 8-, or 16-cycle**.

The C5-centered case is already covered by Theorem B or the elementary C5–C5 two-link obstruction. For a C7 center, restrict to three matching links to the first leaf, two to the second leaf, and at least one link directly between the leaves. The exact three-ring search first discards any arrangement already yielding an 8- or 16-cycle before adding the leaf-to-leaf link. All remaining arrangements are classified under independent rotations and reflections of the three rings. For every orbit representative the checker tries **every possible link between unused sites** of the two leaves and constructs an actual simple dyadic cycle.

| C7 center: leaves (multiplicities 3,2) | Labeled locally admissible stars | Stars with no C8/C16 | Dihedral orbits of survivors | Leaf-link completions without C4/C8/C16 |
|---|---:|---:|---:|---:|
| C5 + C5 | 16,800 | 10,500 | 9 | **0** |
| C5 + C7 | 23,520 | 1,960 | 2 | **0** |
| C7 + C5 | 11,760 | 1,960 | 1 | **0** |
| C7 + C7 | 16,464 | 0 | 0 | **0** |

These numbers are *labeled* counts. The orbit computation explicitly checks that each symmetry orbit is contained in the finite survivor set. Its graph-level cycle search verifies edge adjacency and absence of repeated sites for every returned witness. More links elsewhere cannot remove one of these witnesses. Therefore such a `(3,2,1)` triangle cannot occur in a dyadic-free `C5/C7` factor quotient.

## Theorem D — double-double triangles have only three exceptional local types

**Theorem (finite certificate).** Suppose three `C5/C7` factor rings form a triangle with multiplicities at least `(2,2,1)` around its three edges. Choose any two links from each of two incident bundles and one link closing the quotient triangle. Then either **that selected (2,2,1) fragment** contains a 4-, 8- or 16-cycle, or, after independent dihedral relabeling of the rings and possibly interchanging equal-sized leaves, **that selected fragment** belongs to one of **three explicitly certified exceptional types**. For larger bundle multiplicities the test must hold for every such selection; the conclusion does not say that the entire larger graph equals one of the exceptions. In every exceptional type the ring occurring in both double links is a **C7**.

In the exceptional types set the central seven-ring sites to `0..6`. For both central-to-leaf double links use sites `0,2` on the center and sites `0,2` on the first leaf, and sites `3,5` on the center and `0,2` on the second leaf. Add the single leaf-to-leaf link as follows:

| First leaf | Second leaf | Extra leaf-link ends | Total sites |
|---|---|---|---:|
| C5 | C5 | `(3,4)` | 17 |
| C5 | C7 | `(3,5)` | 19 |
| C7 | C7 | `(4,3)` | 21 |

In the last case `(6,5)` is an equivalent extra-link choice under the dihedral symmetry of the local star together with the interchange of equal leaves. The exhaustive verifier checks all four explicit representations and independently confirms that none contains a cycle of length 4, 8 or 16. They have fewer than 32 vertices, so **these are genuine dyadic-free subcubic fragments**, not counterexamples to the minimum-degree-three conjecture.

Full audit:

| Center / leaves | Stars satisfying pairwise C4/C8 avoidance | Stars with no C8/C16 | Dihedral survivor orbits | Exceptional added-link representatives |
|---|---:|---:|---:|---:|
| C5 / C7+C7 | 13,720 | 7,840 | 5 | 0 |
| C7 / C5+C5 | 21,000 | 18,200 | 16 | 1 |
| C7 / C5+C7 | 29,400 | 12,740 | 9 | 1 |
| C7 / C7+C7 | 41,160 | 8,232 | 4 | 2 (same orbit) |

**Boundary:** This theorem is deliberately sharp. Claiming that *every* double-double-single triangle forces a dyadic cycle would be **false**. The exceptional graphs above are explicit negative controls and must be preserved in any future automated search.

## Lemma E — no two-neighbor C7 with a chord (finite certificate)

Let `G` be primitive cubic and dyadic-free with a `C5/C7` factor. A C7 ring cannot have more than one chord, since two chords would leave at most three outgoing links and give a **nontrivial three-edge cut** separating an entire 7-vertex factor cycle from other factor cycles. Any permitted chord must join sites at cyclic distance two (a distance-three chord itself produces a square).

If a C7 ring has one chord, five off-factor incidences remain. By Theorem A and the C7–C7 multiplicity bound, no other ring receives more than three of those incidences. Thus if there were only two neighboring rings, the multiplicities would be **3+2**. Their five link sites leave exactly two unused C7 sites, namely the endpoints of the chord.

The complete finite `3+2` table in Theorem C also covers stars **before** the leaf-to-leaf link. Of its **14,420** labeled stars without C8/C16, the independent dihedral classification has **12 orbits**. In each orbit, either the two unused central sites are adjacent (so they cannot form an additional distinct chord), or they have separation three (the chord gives a 4-cycle), or their separation is two and **adding that chord forces a simple 4- or 8-cycle**. See `verify_chords.py` for the direct graph-level witnesses. Therefore a chorded heptagon has **at least three distinct neighboring factor components**.

## Corollary F — the simple C5/C7 factor quotient has minimum degree three

**Corollary (conditional on the finite certificate above).** Let `G` be a dyadic-free **primitive cubic** graph (finite, simple, 3-connected, with only trivial three-edge cuts) with a spanning C5/C7 2-factor `F`. Let `H` be the **underlying simple graph** of its factor quotient (merge parallel links and delete chord loops). Then

\[
\boxed{\delta(H)\ge3.}
\]

**Proof.** A pentagon has no chord (it would produce a square), so it has five off-factor links. Each neighbor receives at most three (Theorem A and packet 060). If it had only two neighbors, the multiplicities would be `3+2`, ruled out by Theorem B; if it had only one, multiplicity five would contradict the local bound. Hence every pentagon has at least three distinct factor neighbors.

A heptagon without a chord has seven off-factor links. Every neighboring factor ring receives at most three by Theorem A and packet 060, so two neighboring rings can account for at most six; thus it has at least three neighbors. A heptagon with one chord has five outgoing links, and Lemma E rules out one or two neighboring rings. Therefore every heptagon has at least three. QED.

**Minimality consequence.** If, in addition, `G` were a **globally minimum-order counterexample** among all finite simple graphs of minimum degree at least three, then the strictly smaller simple graph `H` would contain a power-of-two cycle. For every choice of its actual inter-ring links along that quotient cycle, the C5/C7 lifting theorem of packet 060 forces the available arc-adjustment data to *avoid* its sufficient unit-switch conditions. This is a genuinely strong restriction, but **does not prove a dyadic lift exists for all choices**. A quotient power-of-two cycle need not itself have a dyadic lift; packet 060 contains explicit subcubic modular negative controls.

## Research significance, verification, and unresolved step

The main new conceptual bridge is that, for this restricted family, **the quotient itself again has minimum degree three**. This supplies a valid smaller graph under global minimality, without falsely assuming that quotient cycle lengths are preserved by contraction. The missing theorem is **length-aware quotient-cycle selection**: show that *some* power-of-two cycle in `H` has a selection of actual links providing sufficient independent `+1/+3` rim-arc choices, or else that an unsatisfactory selection induces a strictly smaller counterexample or a globally incompatible cut arrangement.

The work does **not** eliminate the primitive cubic case without a C5/C7 factor, nonprimitive cubic graphs, graphs with larger factor cycles, or arbitrary minimum-degree-three graphs. It does not claim a complete solution to Erdős #64.

### Independent reproducibility

Run using only Python 3's standard library:

```bash
python3 -I verify_stars.py
python3 -I verify_chords.py
```

The first script enumerates the complete labeled small-factor star universes for `(3,2)`, `(4,2)` and `(2,2)` junctions, computes the exact two-path ring spectra, covers every symmetry orbit, and checks actual simple-cycle witnesses after each possible leaf-to-leaf link. The second independently checks **all 4,200** four-link C5–C7 matchings and all 12 chord-survivor orbit representatives, including actual cycles after adding the chord. The fixed JSON summaries and CI logs can be replayed and compared with the recorded counts. These are finite, auditable proofs **only for the stated local families**, and have not yet been independently peer reviewed or formalized in Lean.