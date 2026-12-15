# Theta regions and matching-witness compatibility

15 December 2026. Continuation from commit
`f05e8bc2efb4aac80919dfce88c3563d8c4fb74c` in Bropdrop/erdos64-lean.

**Status: new partial results, not a solution of the unrestricted conjecture.**
This packet contains written proofs, internal independent reviews, exact
standard-library checks, and graph controls. No new Lean formalization,
external peer review, or historical-priority claim is made.

## 1. A positive theorem: dense theta regions force a dyadic cycle

Take t vertex-disjoint induced theta(2,3,3) pieces in a finite simple subcubic
graph. Each piece has seven vertices and five ports. Let q count edges
directly joining two pieces, c count components of their macrograph, beta
count edges leaving their union, and D_T be their total cubic deficit.

If the graph has no simple power-of-two cycle, then

    q <= 2(t-c)+floor(2t/5),
    t <= 5(beta+D_T)-20c.

The proof classifies every simple port passage, uses an all-scale sumset
argument, applies Yeo's published properly colored cycle theorem through an
explicit local-color reduction, and counts the remaining exceptional cycles.
It also handles parallel macroedges and disconnected regions. A violation
forces a dyadic cycle among the selected 7t vertices.

**Consequently, every nonempty finite simple cubic graph partitioned into
induced theta(2,3,3) pieces has a power-of-two cycle.** This closes the
all-theta equality configuration behind the previous 5n/14 edge bound.

For a finite simple triangle-free cubic graph avoiding every dyadic length,
let F consist of edges on no pentagon, n0 count vertices outside all
pentagons, and c count components of the inter-theta-cluster macrograph.
The new necessary bound is

    36|E(F)| >= 13n+26n0+20c,
    |E(F)| >= ceil(13n/36).

The old coefficient was 5/14; the new coefficient is larger by 1/252.
No sharpness claim for 13/36 is made. The matching bound remains ceil(5n/26).
The proof also retains an exact degree-deficit extension for subcubic graphs.

Read [THETA_REGIONS.md](THETA_REGIONS.md) and the separate
[THETA_REGION_REVIEW.md](pairs/THETA_REGION_REVIEW.md).

## 2. Why no fixed cycle cutoff can give that improvement

For every fixed integer B>=6 there are arbitrarily large connected simple
cubic graphs whose only cycles of length at most B are the internal C5 and
C6 cycles of theta gadgets, attaining respectively

    |E(F)|=5n/14,                 nu(F)=5n/26.

These are separate families. The first replaces a high-girth 5-regular graph
by theta pieces. The second replaces the degree-five side of a high-girth
(5,3)-biregular graph. A self-contained finite permutation-cover construction
supplies arbitrary girth. A host cycle projects to a closed trail; repeated
gadget visits are explicitly allowed and do not invalidate the girth bound.

The quantifier is 'for every finite cap, a corresponding finite graph'. It
does not give one finite graph avoiding all dyadic lengths. It therefore
agrees with the positive all-scale theorem above and explains why adding
C16-freeness alone cannot improve either earlier coefficient.

### Explicit matching-sharp C16-free control

| Property | Verified value |
| --- | ---: |
| Cubic host vertices | 6,526 |
| Host edges | 9,789 |
| Macro girth | 12 |
| Edges on no pentagon | 3,765 |
| Maximum matching in F | 1,255 = 5n/26 |
| Excluded cycle lengths | 3,4,8,16 |
| Explicit later dyadic cycle | 32 |

The verifier checks the actual macrograph from every vertex, derives the
short host-cycle exclusion using the proved projection inequality, and
checks the C32 vertex-by-vertex. It certifies the maximum matching by a
matching and a vertex cover of equal size. This graph is not a counterexample
to Erdős–Gyárfás and is not claimed to have minimum possible order.

Read [FINITE_CAP_SHARPNESS.md](sharpness/FINITE_CAP_SHARPNESS.md), its
[independent audit](global_descent/FINITE_CAP_SHARPNESS_AUDIT.md), and the
[explicit graph](sharpness/sharp_control_graph.json).

## 3. What simultaneous matching contractions really require

For a matching M and an original cycle C, write A for its selected-eligible
cycle edges and B for matching chords. A selection S projects C to a simple
dyadic cycle exactly when

    |S intersect A| = |C| - preceding_power_of_two,
    S intersect B = empty.

Selecting an unselected matching chord splits a current dyadic quotient
cycle of length P into simple cycles q1 and q2 with q1+q2=P. Every dyadic
descendant gives a forced witness at a smaller scale. Both descendants are
dyadic exactly in the balanced case q1=q2=P/2. An unbalanced split may still
give one dyadic descendant, such as 4+12=16. The proof records exact counts
of selections that satisfy the required arc equations.

Two controls prevent incorrect shortcuts:

- A theta with branch lengths (1,P,P+1) can pass every raw matching-count
  equation while a selected chord makes the actual joint contraction fail.
  Here the selected edges form a matching and lie on no pentagon.
- A pentagon-chain construction has a **maximum** matching in F of density
  above 5/26, and every nonempty matching subset has a genuine dyadic quotient
  witness, although the original subcubic graph has no dyadic cycle. Its
  degree deficit is P+1. Thus density, maximality, and one complete matching
  cube do not replace the missing cubic-degree condition.

The maximum-matching controls have (N,D,nu(F)) equal to (13,9,3), (27,17,6),
and (53,33,11). All 2,117 nonempty selected subsets were checked with explicit
simple quotient cycles. The arbitrary-parameter proof is in
[MATCHING_CHORD_COMPATIBILITY.md](global_descent/MATCHING_CHORD_COMPATIBILITY.md).
Its [independent review](global_descent/MATCHING_CONTROL_REVIEW.md) checks both
the chord descent and maximum-matching construction. Additional
[small pair and triple controls](pairs/SHARED_CYCLE_CONTROLS.md) show that
witnesses can share long paths or have disconnected intersections.

## 4. Sharpened residual routes in mixed pentagon/theta partitions

A concurrent continuation at
[`c5c210f7c86ba3adb361657514d30c31d016a30c`](https://github.com/Bropdrop/erdos64-lean/blob/c5c210f7c86ba3adb361657514d30c31d016a30c/research/theta_cluster_density/README.md)
proves an exact mixed lifting theorem, with a finite computer-assisted
induction base. It independently overlaps our theta-density result and
identifies two exceptional profiles for dyadic quotient cycles. Its files
remain on their own branch; the present follow-up explicitly depends on its
Section 4. The two packets use different passage-type letters, so the new
note fixes its labels and charged spectra explicitly.

In a cubic dyadic-free host partitioned into induced pentagon/theta blocks,
every dyadic simple cycle of the underlying simple link quotient contains
exactly one theta, all other turns are adjacent pentagon passages, and its
two cycle bundles at the theta are singletons. The residual theta must be:

- degree five in the simple quotient if its charged spectrum is {3,5,6};
- degree four or five if its spectrum is {4,5,7}. At degree four, the sole
  doubled bundle uses the complementary {4,5,7} port pair and the unused
  singleton is the middle port of the length-two branch. The quotient cycle
  length is twice a power of four.

A degree-three theta, or a degree-four theta whose doubled bundle uses a
{2,5,6} pair, lies on no dyadic simple quotient cycle. Such a block is not
claimed to be impossible elsewhere. Global minimality is needed only to
guarantee that some dyadic quotient cycle exists, not for the conditional
local classification. The spanning partition itself remains an assumption.

See [MIXED_RESIDUAL_PORTS.md](pairs/MIXED_RESIDUAL_PORTS.md). This refinement
was independently reviewed and its finite local port cases replayed.

## 5. Reproduction and proof status

From this packet directory:

```sh
python3 -I pairs/verify_theta_passage_arithmetic.py
python3 -I sharpness/verify_sharp_control.py
python3 -I global_descent/verify_matching_controls.py
python3 -I pairs/verify_shared_cycles.py
python3 -I pairs/verify_mixed_residual_ports.py
```

All five use only the Python standard library. The theta checker recovers
all ten passage spectra, checks the 48 bases in the independent alternative
induction, and corroborates all 12,337 count profiles for cycle lengths 2–40.
The main proof uses the analytic unlimited sumset argument. The finite-cap
existence theorem also has a complete written proof; the 6,526-vertex control
is an additional explicit example.

The voltage-search script and its recorded matrix are discovery provenance;
an unsuccessful finite search is not used as an impossibility certificate.
The [consolidated review](REVIEW.md) records what was checked. The hash
manifest fixes source files and verification receipts. Historical
Lean archives were not rebuilt or relabeled by this continuation.

## 6. Remaining target

The all-theta cubic class is now excluded, and theta-dominated regions must
pay a quantified boundary or deficit cost. The remaining configurations can
contain isolated pentagon clusters and vertices outside the pentagon union.
The universal reduction, the unbounded primitive cubic case, shared-witness
compatibility, triangles, and mixed degrees are not closed.

The next structural target is to eliminate the refined degree-four/five
mixed routes using the unused ports and global degree saturation, while also
handling vertices outside the pentagon union. Contraction witnesses must
retain actual cycle simplicity and degree saturation. A claim that many
witness rows or a maximum matching alone forces a contradiction is ruled
out by the controls.
