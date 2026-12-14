# Independent packet 062 — chordless heptagons with exactly three factor neighbors

**Status:** A new restricted finite classification with an independently replayable Python certificate, plus a direct NetworkX cycle-enumeration cross-check on the surviving canonical graph. **Not a solution to Erdős–Gyárfás #64.** No Codex/Astra or paid compute was used.

## Theorem (conditional on the finite classification)

Let `G` be a simple cubic graph with a spanning 2-factor whose components are cycles of lengths **5 or 7**. Assume `G` has no simple cycle whose length is a positive power of two (at least 4). Let `C` be a **chordless 7-cycle** of the factor. Suppose that, in the underlying simple quotient of factor cycles, `C` has **exactly three neighbors**.

Then its neighbors are necessarily **two pentagons and one heptagon**. Exactly three of the seven links from `C` go to one pentagon, exactly two to the other pentagon, and exactly two to the heptagon. Up to a dihedral relabeling of the seven sites on `C` and independent dihedral relabeling of the three leaves, the central contacts and leaf-end matchings are:

- to pentagon `P` (three links): `C` sites `0,2,4`, with links `c0-p0`, `c2-p2`, `c4-p4`;
- to another pentagon `Q` (two links): `C` sites `1,3`, with links `c1-q0`, `c3-q2`;
- to heptagon `R` (two links): `C` sites `5,6`, with links `c5-r0`, `c6-r3`.

**Furthermore, the three neighbors of `C` are pairwise nonadjacent in the factor quotient.** Any additional link between any two of `P,Q,R` at unused factor-ring sites already creates an actual simple cycle of length **8 or 16** within those four rings.

An immediate special case: if a dyadic-free cubic graph admits a spanning 2-factor all of whose rings are **chordless heptagons**, then the underlying simple quotient has **minimum degree at least four**. More generally, a chordless heptagon with only three neighbors forces two of them to be pentagons and lies on no triangle of the quotient. Neither conclusion requires the primitive/3-connected hypothesis; only cubicity, the stated factor and exclusion of dyadic cycles. (The small-pentagon multiplicity bound used below is proved in packet 061.)

## Proof by complete small-case reduction

Since `C` is a chordless factor cycle in a cubic graph, its seven different sites carry seven off-factor links, one per site. Packet 060 proves that three-link bundles from a C7 to two distinct factor rings cannot occur together, and packet 061 proves that a C5/C7 pair cannot carry four matching links without creating a 4- or 8-cycle. Consequently, for exactly three distinct neighbors, the link multiplicities have to be `(3,2,2)`; the competing partition `(3,3,1)` is excluded.

Choose which three central sites go to the triple-linked leaf, then two of the remaining four to the first double-linked leaf; the remaining two sites go to the second double-linked leaf. There are

    binomial(7,3) * binomial(4,2) = 210

ordered central contact partitions. Independently allow each of the three leaves to have length five or seven, giving eight ordered type triples.

First eliminate any link assignment where two edges to the *same leaf* already make a 4- or 8-cycle through the two rings. Every possible assignment of the chosen central contacts to **distinct** leaf sites is enumerated, with pair distance condition

    2 + x + y not in {4,8,16}
    x in {d, 7-d},  y in {e, L-e},

where `d` and `e` are short cyclic distances on the center and leaf. For each fixed central contact set of size two or three, and each leaf length 5 or 7, all locally admissible leaf mappings lie in **at most one orbit** of its leaf's dihedral symmetry group. The standalone script explicitly constructs and verifies each complete orbit, not merely one sample.

It therefore suffices to build the four-ring graph for **1,008** admissible combinations of central sites and normalized leaf mappings. For each, enumerate **all simple cycles** of lengths 4, 8 and 16 using a canonical least-vertex/root orientation. All but 14 normalized configurations have an actual simple dyadic cycle. The only 14 surviving configurations are seven rotations of the canonical pattern above, with the two double-linked leaves allowed in either order (`C5,C5,C7` and `C5,C7,C5`). Under the center's dihedral group and independent leaf dihedral groups, they form **one** isomorphism class.

Finally, the central seven sites are fully occupied, so an additional link between neighboring *leaf rings* must use their as-yet-unused sites. For each of the 14 normalized survivors, the checker adds **every possible single leaf-to-leaf link**, then searches again for actual simple cycles of lengths 4,8 or16. There are exactly **434** normalized additions; **all** create an 8- or 16-cycle (260 find length 8 first; 174 length 16). Dihedral transport covers the corresponding labeled configurations. Hence no two of the three quotient neighbors may themselves be adjacent.

All witnesses are based on actual graph vertices and edges; no quotient-cycle length is assumed to survive contraction. Other edges of `G` cannot eliminate an already present simple cycle. QED (using the finite certificate for the 1,008 local cases).

## Honest negative control

The canonical four-ring subgraph (7+5+5+7=**24** vertices) with precisely the seven links displayed in the theorem has **no** simple cycle of lengths 4,8 or16. A second, independent enumeration using NetworkX `simple_cycles` on the undirected graph confirms its simple-cycle length spectrum to be

    {5,6,7,9,10,11,12,13,14,15,17,18,19,20}.

This is **not** a counterexample to Erdős #64: several leaf vertices have degree only two. Adding any single link directly between two different leaves creates a dyadic cycle, but linking them through further outside structure is not yet ruled out. The survivor is therefore a useful minimal local obstruction, not a globally valid counterexample.

## Reproduce and next attack

Run from this directory with Python 3 (standard library only):

    python3 -I verify_heptagon_degree3.py >verification.json

The script independently verifies orbit coverage for the locally admissible leaf assignments and exhaustively searches for actual 4-, 8- and 16-cycles in each normalized graph. The output report gives all eight type patterns, exact survivor counts, closure counts, and an explicit canonical negative control. This classification is not yet formalized in Lean or externally peer reviewed.

**Next target:** propagate the unique exceptional heptagon configuration into its radius-two quotient neighborhood. In particular, its triple-linked pentagon has only two free off-factor edges, which cannot be placed as a double connection to another C5/C7 ring without producing a short dyadic cycle. Prove a valid global contradiction using branch growth, or classify a finite recursive family preserving these boundary constraints. The unrestricted higher-degree and longer-ring cases remain open.