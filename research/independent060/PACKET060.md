# Erdős–Gyárfás attack packet 060: five- and seven-cycle factor obstructions

**Status (14 December 2026):** Two elementary restricted-family theorems with complete written arguments, explicit small witnesses, and independent finite checks. The **unrestricted Erdős–Gyárfás conjecture remains open**. No priority claim is made. These statements do not assume the handwritten asymptotic path-coverage theorem in earlier packets.

## Definitions

Let \(G\) be a simple cubic graph with a 2-factor whose selected components are disjoint pentagons and heptagons. On each selected ring, its contacts with other factor components are at *distinct sites*, since each vertex has exactly one off-factor incident edge. Other factor components and extra off-factor edges may be ignored. Multiple ring-to-ring links form a matching between the corresponding ring vertices.

A **dyadic cycle** means a simple cycle of length \(2^k\), \(k\ge2\). The conclusions below concern actual simple cycles in \(G\), not cycle lengths of a quotient after contraction.

## Theorem 1: direct dyadic lift with small odd arc increments

Suppose the factor quotient has a simple cycle on \(r=2^k\ge4\) selected rings, each of length three, five or seven. On the \(i\)-th ring write \(\ell_i\in\{3,5,7\}\) and let \(d_i\) be the shorter arc length between the two sites chosen by the quotient cycle. The two possible arcs have lengths \(d_i,\ell_i-d_i\). Set

\[
A=r+\sum_i d_i,\qquad w_i=\ell_i-2d_i\in\{1,3,5\},\qquad M=A+\sum_i w_i.
\]

Every direct lift to an actual simple cycle has length in the **exact** set

\[
 \mathcal L=\{A+\sum_{i\in S}w_i:S\subseteq\{1,\ldots,r\}\}.
\]

Suppose either **(i)** at least four of the \(w_i\)'s are one, or **(ii)** at least two \(w_i\)'s are one and another is three. If \(M\ge4r\), then \(G\) contains an actual simple cycle of length \(4r=2^{k+2}\).

**Proof.** The unit adjustments \(1,1,1,1\) represent every integer from zero to four. Alternatively, the adjustments \(1,1,3\) represent every integer from zero to five. If the existing subset sums contain the whole interval \([0,h]\) and a further increment \(w\le h+1\) is added, their union with the translate by \(w\) fills \([0,h+w]\). All remaining increments are at most five, so either initial set extends to every integer in \([0,\sum_i w_i]\). Also \(A\le4r\), because \(d_i\le3\), while \(M\ge4r\) by assumption. Therefore \(4r\in\mathcal L\). Different rings are disjoint, so independently selecting the arcs produces a simple cycle. QED.

**For the triangle-free C5/C7 family the \(M\ge4r\) requirement is automatic.** Each pentagon or heptagon contributes \(1+(\ell_i-d_i)\ge4\) to \(M\). Hence every dyadic quotient cycle with either specified set of switches forces a dyadic cycle.

In a putative dyadic-free graph with a C5/C7 factor, every dyadic cycle in the simple factor quotient must therefore have **at most one unit-adjustment ring**, or exactly two or three unit-adjustment rings and **no three-adjustment ring**. Other patterns may still lift to a dyadic cycle; this is a necessary condition only.

For triangle-containing factors, the long-lift condition has a transparent **debt/surplus** form:

\[
M\ge4r\quad\Longleftrightarrow\quad \sum_i(\ell_i-d_i-3)\ge0.
\]

A triangle contributes \(-1\), an adjacent-contact pentagon \(+1\), a separated-contact pentagon zero; heptagon contact separations one, two and three contribute \(+3,+2,+1\) respectively. This improves packet 059's sharp triangle/pentagon criterion by accommodating additional seven-cycle adjustments and allows two unit increments plus a triple increment in place of four unit increments.

**Independent check:** 391,250 ordered C5/C7 assignments for quotient-cycle lengths four and eight were evaluated by explicit subset-sum arithmetic. Of these, 348,784 met the sufficient switch condition, all successful. A total of 389,842 of the 391,250 patterns had *some* direct dyadic lift; the theorem deliberately claims less than an exact classification. Further direct graph checks tested 625 four-ring and 128 eight-ring examples by constructing every chosen arc route and verifying its edges and vertex distinctness.

**Negative control:** C5,C5,C5,C7 with contact separations 1,1,1,2 on a quotient four-cycle has direct attainable lengths \(\{9,12,15,18,21\}\), none dyadic. This four-ring subcubic graph has degree-two vertices and is **not** a counterexample to Erdős #64.

## Theorem 2: forbidden link multiplicities between heptagons

Take two vertex-disjoint ring cycles of lengths \(n,m\in\{5,7\}\) with \(k\ge2\) matching links. Any pair of links whose endpoint sites are at cyclic distances \(d\) on the first ring and \(e\) on the second gives four simple cycle lengths

\[
2+x+y,\qquad x\in\{d,n-d\},\quad y\in\{e,m-e\}.
\]

If no length four or eight occurs, the permitted two-link distance patterns are exactly:

* **C5–C5:** none;
* **C5–C7:** \((d,e)=(1,3),(2,1),(2,2)\);
* **C7–C7:** \((d,e)=(1,3),(2,2),(3,1)\).

It follows that in a graph without dyadic cycles:

1. Two distinct pentagonal factor components have **at most one** link.
2. A pentagon and a heptagon have **at most four** links.
3. Two distinct heptagonal factor components have **at most three** links.

**Proof for the C5–C7 bound.** If five links were present, all five pentagon sites would be used. Its five adjacent site pairs must map to heptagon contacts at cyclic distance three, by the allowed-pair table. The distance-three graph on the seven heptagon sites is itself a 7-cycle; every proper induced five-vertex subgraph has at most four edges. It cannot contain the five pentagon adjacencies. Contradiction.

**Proof for the C7–C7 bound.** Every pair must have its distance transformed by \(d\mapsto4-d\). Four sites on a 7-cycle have one of the following counts of pair distances one, two and three:
\((3,2,1),(2,2,2),(2,1,3),(1,3,2)\). The target four-set must have the first and third counts reversed. Only \((2,2,2)\) can survive this necessary test. Every four-set with that profile is dihedrally equivalent to \(\{0,1,2,4\}\). Its pairs \(\{0,4\},\{1,4\}\), both at distance three, must map to pairs at distance one. Thus the images of 0 and 1 are the two neighbors of the image of 4, whose mutual distance is two. But the original 0 and 1 are at distance one, requiring their images to be at distance three. Contradiction. The C5–C5 bound is Lemma 1 of packet 058. QED.

## Theorem 3: three-link heptagon connections form a matching in the quotient

If a dyadic-free cubic graph has a factor containing heptagonal rings, its quotient cannot have one heptagon joined by **three distinct links to each of two other heptagons**. Therefore the edges of multiplicity three between heptagonal factor components form a **matching** in that quotient.

**Step 1: classify a single three-link bundle.** For three contacts on a 7-cycle, the possible sorted pairwise-distance triples are exactly
\((1,1,2),(1,2,3),(1,3,3),(2,2,3)\). The required transformation \(1\leftrightarrow3\), \(2\mapsto2\) sends only \((1,2,3)\) to another valid triple, namely itself. All 14 sets of three heptagon sites with distance profile \((1,2,3)\) form one dihedral orbit, represented by \(\{0,1,3\}\). Once that contact set is fixed, the matching to the other heptagon is also unique up to dihedral relabeling. One canonical bundle is
\((0,0),(1,3),(3,1)\).

**Step 2: classify two disjoint triple bundles.** Fix one contact set on the central heptagon to be \(\{0,1,3\}\). The complement is \(\{2,4,5,6\}\), and exactly one three-subset has pair-distance profile \((1,2,3)\): \(\{2,4,5\}\). All ordered double-bundle configurations are therefore equivalent to the following canonical three-ring graph, with rings \(C,L,R\), each labeled at sites 0 through 6:

* \(C\!\! -\!\! L\) links: \(c_0l_0,c_1l_3,c_3l_1\).
* \(C\!\! -\!\! R\) links: \(c_2r_1,c_4r_3,c_5r_0\).

**Step 3: actual 16-cycle.** The canonical graph has the simple cycle

\[
c_0,c_1,l_3,l_2,l_1,c_3,c_2,r_1,r_2,r_3,r_4,r_5,r_6,r_0,c_5,c_6,c_0.
\]

The 16 preclosing sites are distinct and every indicated consecutive edge is a ring edge or one of the selected links. Hence a 16-cycle is forced. All other permitted configurations arise by independent dihedral relabelings of the three heptagons, preserving the witness. QED.

**Independent complete check:** 196 locally admissible ordered three-link C7–C7 matchings form a single \(D_7\times D_7\) orbit. There are 14 ordered disjoint contact-triple pairs on the middle ring. The full 2,744 labeled three-ring configurations form a single \(D_7^3\) orbit, and the explicit 16-cycle was checked in every case. The canonical 21-site subcubic configuration has no C4 or C8 but contains 11 distinct C16s. The absence of 4 and 8 demonstrates the 16-cycle is the decisive local obstruction here.

## Theorem 4: *all* triple-link factor connections form a matching (finite certificate)

The preceding three-heptagon proof extends to mixed pentagon/heptagon leaves:

> In a dyadic-free simple cubic graph with a 2-factor whose components are all pentagons or heptagons, **no factor component can have at least three matching links to each of two distinct factor components**. Equivalently, all edges of multiplicity at least three in the cycle-factor quotient form a **matching**.

For a central pentagon this is automatic from its five available off-factor incidences: two bundles of three would need six distinct contact sites. For a central heptagon, restrict to any three links to each neighbor (six distinct sites). Every pair within each bundle must satisfy Theorem 2's no-C4/no-C8 distance constraints. The remaining finite classification has the following sizes:

| Leaf types | Ordered disjoint central contact-triple pairs | Admissible labeled matching configurations | Central dihedral-orbit representatives |
|---|---:|---:|---:|
| C5 + C5 | 98 | 9,800 | 7 |
| C5 + C7 | 42 | 5,880 | 3 |
| C7 + C7 | 14 | 2,744 | 1 |
| **Total** | **154** | **18,424** | **11** |

For each central three-contact set, all admissible matchings to a pentagon (respectively heptagon) comprise one full leaf dihedral orbit, of size 10 (respectively 14). Thus it suffices to check the following **11 central configurations**. Label central heptagon vertices `0..6`; label the first leaf `7..11` or `7..13` and the second leaf immediately after it. In each row the first two columns of the bundle embeddings are generated by the independent checker and the actual cycle is reproduced there.

| Orbit | Leaves | Central contact triples | Dyadic length | Explicit simple-cycle witness (vertex indices, last closes to first) |
|---:|---|---|---:|---|
| 1 | C5+C5 | 013 / 245 | 16 | `0,1,2,12,13,14,15,16,5,4,3,11,10,9,8,7` |
| 2 | C5+C5 | 013 / 246 | 8 | `0,6,16,12,2,3,11,7` |
| 3 | C5+C5 | 013 / 256 | 8 | `0,6,16,12,2,3,11,7` |
| 4 | C5+C5 | 014 / 235 | 8 | `1,2,12,16,5,4,8,9` |
| 5 | C5+C5 | 014 / 236 | 8 | `0,6,13,14,3,4,8,7` |
| 6 | C5+C5 | 024 / 135 | 8 | `0,1,12,16,5,4,11,7` |
| 7 | C5+C5 | 024 / 156 | 8 | `0,1,12,13,5,4,11,7` |
| 8 | C5+C7 | 013 / 245 | 16 | `0,1,2,12,18,17,16,15,14,4,3,11,10,9,8,7` |
| 9 | C5+C7 | 014 / 235 | 8 | `1,2,12,13,5,4,8,9` |
| 10 | C5+C7 | 024 / 156 | 8 | `0,1,12,13,5,4,11,7` |
| 11 | C7+C7 | 013 / 245 | 16 | `0,1,10,9,8,3,2,14,15,16,17,18,19,20,5,6` |

The independently written verifier `verify_mixed_star.py` first **enumerates all** locally admissible three-link bundles, checks the leaf-dihedral orbit claim, enumerates every ordered disjoint pair of central contact triples, and reduces them to exactly these 11 orbit representatives. It then constructs actual ring-and-link graphs, validates the listed cycles as **simple cycles** against all edges, and verifies their image under all 18,424 labeled dihedral configurations. This is a finite computer-assisted certificate with complete explicitly described coverage; the eleven witness rows are part of the written record. The three-C7 row also has the direct hand proof in Theorem 3.

All these witnesses use only the three factor rings and six of their external edges. Other edges of the ambient cubic graph do not affect the forced dyadic cycle. Therefore a dyadic-free graph cannot contain the configuration. QED, conditional on the independently replayable finite classification.

## Why this matters for the general conjecture

A hypothetical dyadic-free cubic graph possessing a C5/C7 factor has a substantially constrained factor quotient:

* Every dyadic cycle in the simple quotient must avoid a prescribed threshold of simultaneously available +1/+3 arc increments (Theorem 1).
* The multiplicity of C5-C5 links is at most one; of C5-C7 at most four; and of C7-C7 at most three (Theorem 2).
* More strongly, **every quotient edge of multiplicity at least three belongs to a matching** (Theorem 4). The remaining parallel bundles are isolated from one another at their factor vertices, regardless of quotient size or genus.

Theorems 2–4 are useful even when the quotient is a multigraph, which prevents applying a simple-quotient minimality argument directly. In particular, the new matching obstruction clarifies why strengthening earlier routing theorems solely by demanding additional parallel links is not sufficient: in a dyadic-free small-odd-factor family, large link bundles are themselves forbidden by local dyadic cycles.

**Next falsifiable target:** exploit the matching of high-multiplicity links to construct a connected spanning even routing with low circuit count in a 4-edge-connected quotient, or else show that the remaining one- and two-link network forces a dyadic quotient cycle with the +1/+3 arc combination of Theorem 1. This is **not proved**. The restrictions to C5/C7 factors also leave longer odd factors, even factors and higher original degrees entirely open.

## Reproducibility

The Python 3 standard-library scripts in this directory reproduce these claims independently:

* `verify_lifting_57.py`: every C5/C7 contact-type assignment on quotient C4/C8, plus explicit graph-level arc-route checks;
* `verify_heptagon_bundles.py`: all matching bundles between pentagons/heptagons, three-link orbits, the canonical 16-cycle and all 2,744 C7/C7 dihedral images.
* `verify_mixed_star.py`: all 18,424 locally admissible double-triple stars with mixed C5/C7 leaf types, classified into 11 explicit dyadic-cycle certificates.

No graph-search result is used to claim a global proof. Theorems 1–3 have self-contained written arguments; Theorem 4 additionally relies on an exhaustive finite classification whose 11 witnesses are specified above and independently replayable. **No new theorem is yet Lean-formalized or externally peer-reviewed.**