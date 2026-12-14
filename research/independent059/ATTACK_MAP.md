# Erdős–Gyárfás #64: independent attack map, mixed factors and four-port switch

**Date:** 14 December 2026. **Status:** Open. This is a set of rigorous *local* results, falsifiable research programs, and precise cautions. It is **not** a proof of the unrestricted conjecture.

**Conjecture.** Every nonempty finite simple graph of minimum degree at least three contains a simple cycle whose length is `2^k` for some integer `k >= 2`.

## Current external frontier, versus the project's internal evidence

- Ducoffe–Dumitru (arXiv:2609.28594, September 2026) report that a global smallest counterexample contains **more than two-thirds degree-three vertices** and is either biconnected or a balanced one-vertex sum. They report certified searches through order 40 (general), 66 (bipartite) and 48 (cubic), with independent reproducibility to be evaluated separately.
- Ali Uyar (29 November 2026, DOI:10.5281/zenodo.24765073) reports Lean theorems for graphs with no induced `P17`, diameter at most three, and certain diameter-four families. The unrestricted case is still open.
- Liu–Montgomery (JAMS 2023) proves the claim for sufficiently large **average** degree, leaving the difficult sparse case.
- The project's packets 047–051 contain extensive **written** local-bound, 4-edge-shore, path-capacity and routing results; their auxiliary Lean theorems do **not** constitute a formal proof of those global structural implications. Do not silently import the latter as established facts in an unconditional new theorem.
- Packet 058 proves conditional dyadic lifting through pentagon rings and a minimum-counterexample restriction. The results in this note extend that exact-length viewpoint.

## Theorem A — sharp mixed triangle/pentagon cycle-lifting criterion

Take a simple cycle of `r=2^k >= 4` distinct vertex-disjoint factor rings in a cubic graph. Each ring is either a 3-cycle or a 5-cycle; the ring-to-ring links of the quotient cycle use distinct contact sites (automatic in a cubic graph). Denote:

- `t`: number of triangle rings;
- `a`: number of pentagon rings whose selected two contacts are adjacent;
- `b`: number of pentagon rings whose selected contacts are at distance two;

so `t+a+b=r`. A *direct lift* uses exactly the `r` selected quotient links and chooses one of the two internal arcs at each ring. Its attainable lengths are **exactly**

\[
\mathcal L=\{\,2r+b+3x+y:0\le x\le a,\ 0\le y\le t+b\,\}.
\]

**Sharp conclusion:** some length in `L` is a power of two **if and only if**

\[
\boxed{b=0\quad\text{or}\quad a\ge t.}
\]

**Proof.** The short arc has length 1 on a triangle or adjacent-contact pentagon, and length 2 on a nonadjacent-contact pentagon. Counting the `r` quotient links gives the baseline `2r+b`. Changing a triangle arc from 1 to 2, or a nonadjacent pentagon arc from 2 to 3, adds 1; changing an adjacent pentagon arc from 1 to 4 adds 3. All choices are independent since the rings are disjoint. Hence the formula.

If `b=0`, all short arcs give `2r`, dyadic. For `b>0`, the minimum length exceeds `2r` while the maximum is `4r+a-t<8r`. Thus the **only** possible power of two is `4r`. Necessarily `a>=t`. Conversely suppose `a>=t`. To reach `4r`, we require `3x+y=2r-b=2t+2a+b`. Write `q=t+b`. If `q>=2`, intervals `[3x,3x+q]`, `x=0..a`, cover every integer from 0 through `3a+q`, and the target lies in that range exactly because `a>=t`. If `q=1` and `b>0`, then `t=0,b=1,a=r-1`. Since `r=2^k` is not divisible by 3, one of `y=0,1` makes `2r-1-y` divisible by 3, yielding `0<=x<r`. Hence `4r` occurs. QED.

**Explicit negative control.** A quotient 4-cycle with factor pattern triangle, nonadjacent pentagon, triangle, nonadjacent pentagon has direct-lift lengths exactly `{10,11,12,13,14}`—**no power of two**. The full 16-vertex, 20-edge subcubic fragment has simple-cycle spectrum `{3,5,10,11,12,13,14}` (with multiplicities checked); it has no dyadic cycle. Its degree-two boundary sites mean it is *not* a counterexample to the original conjecture. This refutes the shortcut “every dyadic cycle of any odd-ring quotient has a dyadic lift.”

**Research use.** In a hypothetical global minimum cubic counterexample with a spanning C3/C5 factor and a **simple** factor quotient, every dyadic quotient cycle must have `b>0` and `t>a`; otherwise it lifts. Simplicity is an extra hypothesis: **two links between a triangle and a pentagon need not create a dyadic cycle**, unlike two links between two pentagons. The next theorem describes precisely that exception.

## Theorem B — an eight-vertex four-port gadget with a universal unit switch

Let `T0,T1,T2` form a triangle and `P0,P1,P2,P3,P4` form a pentagon. Add edges `T0--P0` and `T1--P2`; their pentagon endpoints are **nonadjacent**. The four degree-two boundary sites are

`A=T2`, `B=P1`, `C=P3`, `D=P4`.

The gadget has 8 vertices, 10 edges, and **no cycle of length 4 or 8**; its simple-cycle lengths are 3,5,6,7. Nevertheless it supports **every perfect pairing** of its four terminals by **two internally vertex-disjoint paths**, with two realizations whose total lengths differ by **exactly one edge**.

| Terminal pairing | Two possible total internal lengths | Explicit short/long changed path | Fixed other path |
|---|---|---|---|
| `AB | CD` | `4,5` | `T2-T1-P2-P1` / `T2-T1-T0-P0-P1` | `P3-P4` |
| `AC | BD` | `5,6` | `T2-T1-P2-P3` / `T2-T0-T1-P2-P3` | `P1-P0-P4` |
| `AD | BC` | `5,6` | `T2-T0-P0-P4` / `T2-T1-T0-P0-P4` | `P1-P2-P3` |

All listed paths exist and each pair is vertex-disjoint; inspection proves the lemma without enumeration. For **any** outside terminal pairing, choose one of the other two internal pairings: distinct pairings compose into one circuit on four ports. Holding that pairing fixed, replace its short version by the long version. The resulting global **simple** cycle, if the outside routes are disjoint, changes length by one without changing the topology.

For `s` vertex-disjoint such gadgets visited twice by one simple cycle, with the same terminal pairing at each and no outside interference, the `s` independent binary switches give **every** cycle length

\[
\boxed{L,L+1,\ldots,L+s.}
\]

Thus the next power of two lies in this interval precisely when `s >= 2^{ceil(log2 L)}-L` (with the equality case interpreted trivially). This is a *conditional* length-forcing criterion; it does not assert that any graph has enough compatible gadget visits or control over baseline `L`.

**Research use.** The four-port signature should preserve **simultaneous two-path states**, not just marginal terminal-to-terminal distances. Find many nonadjacent C3/C5 two-link shore gadgets, route through a positive fraction of them in one simple cycle, then show the baseline cycle falls close enough to a dyadic target or that intervals from varying routes overlap.

## A precise bridge between Theorems A and B: the length deficit

In the bad mixed-factor case `b>0` and `t>a`, the *longest* direct lift on a quotient cycle of length `r=2^k` is exactly

\[
L_{\max}=4r-(t-a).
\]

Thus `t-a` is the **exact shortfall** below the next candidate dyadic length `4r`. If a compatible global routing can produce this longest lift and, *without altering that baseline*, supply `s` independent one-edge switches elsewhere on the same simple cycle, then the switches attain `4r` whenever `s>=t-a`. This is a valid **conditional debt-payment principle**: the proof is the interval of available lengths `L_max,...,L_max+s`. It does **not** assert that such disjoint switches exist or that the quotient lift can be combined with them. A natural hard target is a linkage/packing inequality supplying one switch for each unit of `t-a`, or else a smaller reduction.

## Theorem C — exact additive-combinatorial interval criterion for arbitrary odd rings

Let a simple quotient cycle traverse vertex-disjoint rings of **odd** lengths `ell_i=2h_i+1`. For the chosen two contacts in ring `i`, put `d_i` equal to their shorter arc length (`1<=d_i<=h_i`) and `w_i=ell_i-2d_i` (a positive odd integer). Each direct lift has length

\[
A+\sum_{i\in S}w_i,\qquad A=r+\sum_i d_i,\qquad S\subseteq\{1,\ldots,r\}.
\]

If at least `D-1` of the increments equal 1, where `D=max_i w_i`, then **every integer** from `A` to `A+sum_i w_i` is attainable by a simple cycle. (For `D=1`, this is immediate.)

**Proof.** Let the nonunit increments be `v_1,...,v_m`, each at most `D`. Their *prefix subset sums* are `0,s_1,...,s_m`, with consecutive differences at most `D`. If there are at least `D-1` unit increments, the integer intervals `[s_j,s_j+q]` with `q>=D-1` touch or overlap and cover the entire range `[0,s_m+q]`. The full subset-sum set contains those intervals, hence everything between its minimum and maximum. QED.

**Research use.** Once enough nearly antipodal contact pairs provide unit adjustments, the remaining requirement is simply that `[A,A+sum w_i]` contain a power of two. This decouples **routing compatibility** from **arithmetic coverage** and works for odd rings longer than five.

**Modular obstruction.** Do not generalize packet 058 to all 7-cycles. A 7-cycle with selected contact distance two has arc choices of lengths **2 and 5**; both contribute `0 mod 3` after including the corresponding quotient link. If every ring of a quotient cycle has this contact separation, *every direct lift* has length divisible by 3. For a quotient 4-cycle the possible lengths are `{12,15,18,21,24}`, so none is dyadic. Again this is a subcubic partial network, not a cubic counterexample.

## Theorem D — antipodal contacts cannot all be avoided locally

On a ring of odd length `L=2m+1`, define the **unit-switch graph** on its sites by joining a pair when its shorter ring arc has length `m`. This graph is itself a single cycle `C_L`, since repeatedly adding `m` modulo `2m+1` visits all residues (`gcd(m,2m+1)=1`). Its independence number is `m`.

**Consequently, every collection of at least `m+1` distinct candidate contact sites includes a pair whose two arcs have lengths `m` and `m+1`**, giving a one-edge difference. For pentagons three candidate contacts suffice; for heptagons four suffice; for triangles two suffice. This is independent of the cyclic order of those candidate contacts.

**Scope:** The pair is *available as a contact pair*. The lemma does **not** prove that the two corresponding external routes can be chosen simultaneously as vertex-disjoint paths. A global attack must join this independent-set fact with a rooted linkage theorem, possibly through packet 051's corrected junction conditions. It directly addresses the seven-ring modular trap above: the trap survives only when routing forces particular bad pairs despite the availability of alternative unit-switch pairs.

## Fifteen parallel proof and falsification lanes

Priority is based on possible leverage, independence from unreviewed global lemmas, and a concrete falsifier.

| Priority | Route | Exact objective | Stop/go diagnostic |
|---|---|---|---|
| **1** | **Mixed odd-factor contraction** | Use Theorems A/B/C simultaneously on all dyadic quotient cycles of a C3/C5-rich 2-factor, including double links. Prove impossible bad-contact orientation or a valid smaller reduction. | Explicit C4 quotient with two triangles and two nonadjacent pentagons blocks naive lifting; any theorem must survive it. |
| **1** | **4-edge shore exact signatures** | Dynamic-program boundary matchings plus *joint* path-length sets, preserving simple paths and simultaneous visits. Prove eventual interval or dyadic hit for recursively branching four-port networks. | A state must encode a pair of vertex-disjoint routes; pairwise reachability alone is inadequate. |
| **1** | **Even-factor routing price** | For every primitive factor quotient, seek connected spanning even `J` with `min(1+beta(J),c_W+mu_R)=o(n)` or produce a valid smaller graph. | Try high-degree expander quotients and nested-four-cut gadgets; positive random examples are not a proof. |
| **1** | **Minimal-counterexample reduction** | Exploit proper-subgraph 2-degeneracy and >2/3 cubic vertices, using the small 2-deficit repairs carefully. | A global minimum counterexample need not be cubic. Cubic-only theorems do not automatically transfer. |
| **2** | **One-edge switches and ordered tripods** | Route through `s` disjoint unit-switch gadgets and obtain intervals `[L,L+s]`; construct neighboring routes with overlapping intervals. | To force dyadic target, the interval must *actually* reach the next power of two; many switches alone are insufficient. |
| **2** | **Two-spanning-tree junction decomposition** | Improve the packet-051 defect price; find two trees after deleting high-degree junctions or bound the number of missing edges and circuit mergers. | Count both edge-connectivity and degree quotas, and preserve every prescribed terminal turn. |
| **2** | **Cycle symmetric differences** | Find near-dyadic cycles with a single shared path of length `(delta_1+delta_2)/2`, so their symmetric difference has a dyadic length. | Multiple disjoint intersections generally produce multiple circuits; test connectedness and overlap. |
| **2** | **Large `K_{3,t}` minors** | Convert forced minors into *actual* disjoint routes of sufficiently diverse lengths, not merely a quotient cycle. | A minor does not preserve length; all branch-set distances and disjointness must be recorded. |
| **2** | **Factor-switching and matching polytope** | Choose a cut-hitting 2-factor with low quotient routing cost by exchanging perfect matchings; use dual cut obstructions if impossible. | Optimize over **all** factors, not a single convenient factor. |
| **3** | **Treewidth / decomposition** | Turn bounded port signatures into a formal width-parameter DP; certify that any sufficiently large dyadic-free bounded-width graph violates minimum degree. | Fixed `k` cycle detection via MSO/DP is not the same as the unbounded power-of-two conjecture. |
| **3** | **Genus / planar discharging** | Systematically find unavoidable reducible configurations in cubic planar and near-planar regions, then transplant into a minimal core. | Planarity-local certificates must survive nonplanar attachments. |
| **3** | **Girth, diameter and long induced paths** | Combine the published `P17`-free and diameter-three cases with long-path endpoint exchanges, using actual independent detour choices. | High girth/large diameter alone does not ensure a particular power-of-two length. |
| **3** | **Voltage graphs / finite covers** | Track cycle lengths in graph covers via voltage products, identify modular avoidance traps and prove extra lifts force dyadic lengths. | A cover can preserve local modular obstructions; do not infer cycle lengths from base graph alone. |
| **3** | **Verified SAT or CP-SAT counterexample hunt** | Search minimum-degree-three graphs avoiding all powers up to order, using graph canonicalization, SAT with symmetry breaking, and proof certificates. | A UNSAT claim needs replayable exhaustive coverage/DRAT, not only solver output. |
| **4** | **Probabilistic 2-factor / entropy route** | Show random perfect matching or local arc choices cannot concentrate all attainable lengths between powers without violating cut structure. | Entropy of multiple cycles is not necessarily entropy of one *simple* cycle. |

## Independent experiments in this packet

Run:

```shell
python3 verify_mixed_factors.py
python3 verify_four_port_gadget.py
python3 verify_odd_factor_interval.py
python3 verify_antipodal_contacts.py
```

The tests record:

- **2,919** triples `(t,a,b)` for quotient power-of-two lengths 4,8,16,32,64: the sharp criterion of Theorem A has zero mismatches;
- **209 explicitly built quotient-ring networks**, including every pattern of four rings and 128 seeded patterns of eight rings, with every direct lift checked as a real simple cycle against the graph edge set;
- the 16-vertex triangle/pentagon alternating quotient-4 fragment has a no-dyadic direct spectrum `{10,...,14}`; its entire simple-cycle spectrum was independently enumerated as `{3,5,10,11,12,13,14}`;
- all **three** four-port pairings of the eight-vertex C3/C5 gadget have two vertex-disjoint path solutions whose total lengths differ by one;
- **2,372** odd-increment lists satisfying the sufficient unit-count condition have fully contiguous subset-sum spectra;
- all subsets of size `m+1` on odd rings `C_(2m+1)` for `m=1,...,7` contain a unit-switch pair (8,787 independent subsets checked);
- the four-ring C7 distance-two construction has direct lengths `{12,15,18,21,24}`, all multiples of three.

No finite experiment proves the unrestricted problem. The general statements in Theorems A–C have independent written proofs above.

## The proof bridge actually missing

A global solution would follow if we could prove **one** of these exhaustive alternatives for every global minimum counterexample:

1. An admissible strictly smaller graph exists, and **every** dyadic cycle in that graph has an exact simple dyadic lift (or is transformed into one using a verified length spectrum); **or**
2. There is a simple cycle with enough compatible independent length adjustments and a rigorously bounded baseline gap to the next power of two.

All steps must be stated for **arbitrary minimum degree at least three**, not just primitive cubic graphs, or backed by a sound reduction handling higher-degree vertices. Packet 048's far-reaching path-coverage theorem is an important *candidate input* but is currently supported by a long written argument rather than a complete Lean formalization. Treat it as a separate audit obligation.

**Publication rule:** publish partial theorems with precise hypotheses, negatives and scripts; do not declare #64 solved until every general reduction and closing contradiction is independently verified.