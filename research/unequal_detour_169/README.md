# Unequal-arm completion: a detour obstruction, bound 169

16 December 2026. Written proof supported by finite certificates, not Lean-certified or externally reviewed.

**Theorem (restricted).** If a finite simple graph G of minimum degree at least three contains the exact packet 067 unequal-arm fragment H as a subgraph and has no simple cycle of length a power of two >=4, then |V(G)| >=169. No inducedness, maximum degree or parity hypothesis.

## Detour lemma

Use the selected sets Q,A,B,C, flags a,b,X,Y and actual contact counts e_p,f_p,h_p of PR58 (9aaea66850b5a4f370c597c064d66d314c4c0598), research/unequal_compatible_165/README.md. Let L_l be its permissible exterior endpoint relation on all H vertices. The exact spectrum computation gives no pair incident to a port in L_3 intersect L_4, in addition to L_2 intersect L_3 empty. 

Consider an ordinary group with r_p=2 chosen B children u,v of A_p and h_p>0. Choose a contact u--q, q in H distinct from p. Then p--A_p--u--q is an exterior simple length-three path, so {p,q} belongs to L_3.

* If u--v exists, p--A_p--v--u--q gives an exterior simple length-four path, contradicting the new spectrum exclusion.
* If p--u exists, p--u--q is a length-two exterior path, contradicting L_2 intersect L_3 empty.
* If p--v exists, p--v--A_p--u--q is a length-four exterior path, again impossible.

All listed paths have distinct vertices and interiors disjoint from H. Thus neither child is adjacent to p, and the children are nonadjacent to each other. By the earlier selected-set separation lemma, each has exactly one selected A neighbor, no edges to other B groups, and no common charged C with any other B vertex. The minimum degree obligations now require at least max(0,4-h_p) distinct C vertices rather than max(0,2-h_p). No change to the special group {10,11}, to r_p=0 or 1, or to h_p=0.

## Optimization

Use the necessary compatibility relaxation of PR58 with the revised c_p for r_p=2,h_p>0. All real hosts induce a subset of that family. For each ordinary root the saving is 4-r_p-c_p. The order is at least 46+5|Q| minus total saving.

case | feasible leaves | maximum saving | old bound | new bound
---|---:|---:|---:|---:
none | 6642 | 2 | 168 | 174
a | 1053 | 2 | 165 | 169
b | 1053 | 2 | 165 | 169
X | 81 | 1 | 166 | 170
Y | 1134 | 4 | 168 | 172

Minimum 169. QED conditional on the explicitly cited PR58 counting and lifting lemmas.

## Verification and negative result

Run python3 -I research/unequal_detour_169/verify.py. This is a standalone derivative of the previous verifier with the new spectrum assertion, revised saving formula, and expected bounds. A separate locally executed implementation reconstructed H, used degree-two chain compression with exact weights and distinct skeleton vertices, retained parallel edges, reproduced all 83 pair exclusions and the five old/new optima. It also tested the 768 triples having no excluded pair, allowing all shared/distinct B identities at the same root and distinct interiors between roots. Every such triple admitted at least one dyadic-free abstract realization, so this particular unconditional triple filter yields no extra exclusions. These are local controls, not complete host constructions. The independent implementation is separate from the uploaded derivative; do not conflate local replay with byte-identical replay of that derivative.

Verified current heads: odd-descent 666770811c5f20e715207462d431ccf3a34af565; cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; packet 067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; packet 068 07b9c6d155b161e4079aee3a614175f74f1451d4; PR58 9aaea66850b5a4f370c597c064d66d314c4c0598. Earlier Lean archives not rebuilt. The 440 cubic bound is unchanged; universal occurrence of H and the unrestricted problem remain open. No merge.

Astra run 49378627091: three completed failed jobs, three unexpired artifacts listed. Contents not reread. Prior credit exhaustion remains unresolved. No paid requests or Codex use. Public status: https://www.erdosproblems.com/64.
