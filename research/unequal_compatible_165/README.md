# Compatible boundary attachments: arbitrary-degree completion bound 165

16 December 2026. Written proof and exact finite Python certificate, not Lean-certified or externally reviewed.

**Theorem.** If a finite simple graph G has minimum degree at least three, contains the exact packet 067 unequal-arm fragment H as a subgraph (not necessarily induced), and has no simple cycle of length a power of two at least four, then |V(G)| >= 165. This strengthens PR 57's arbitrary-degree bound 148, not PR 56's cubic-only bound 440.

## 1. Setup and selection

Use the notation and selected-neighborhood counting proof of ../unequal_mindegree_148/README.md (PR 57, 70a727aa269383398d21157d303e19e5e02c478b). P is the 26 degree-two vertices of the 46-vertex fragment H. L_l is the permissible unordered endpoint relation for an exterior simple path of length l. The new verifier reconstructs H, enumerates all simple H-paths, and rechecks the relevant L_1 through L_6 facts and six flag contradictions.

As in PR 57, a,b indicate the chords 13--44 and 35--43, X indicates a length-two exterior path 32--43, and Y indicates a length-three exterior path 42--45. At most one flag occurs. In particular the X and Y paths cannot share an interior vertex: that would produce a forbidden length-two path between their distinct endpoint sets. The other possible chord 5--13 is not used in the bound.

Take Q=P except omit 44 if a=1, and omit 43 if b=1 or X=1. For each p in Q choose one exterior neighbor A_p. If X=1 use the common exterior neighbor of 32 and 43 for A_32. If Y=1 choose A_42,A_45 to be the two interior vertices of a witnessing path. These choices are consistent since the flags are exclusive. The selected A_p are distinct by L_2. Exactly when Y=1, the edge A_42--A_45 is present; no other selected A--A edge is possible by L_3.

Let e_p count the extra H-neighbors of A_p beyond p. It is 0 or 1 by triangle-freeness of L_2. Set f_p=1 if Y=1 and p is 42 or 45, and 0 otherwise. Choose exactly r_p=2-e_p-f_p neighbors B_p of A_p outside H and the selected A set, possible by minimum degree. Let h_p count edges from B_p to H vertices other than p. These have distinct H endpoints within the group (a repeated endpoint would give a square through A_p). They are therefore represented exactly by the corresponding rooted length-three profiles. As before B sets overlap only possibly at roots 10,11; neither of those roots has an L_2 or L_3 neighbor. Choose a common B in both special sets if such a neighbor exists.

## 2. Exact necessary compatibility model

The candidate list contains 24 rooted profiles (k,p,q,k) where k=2 or 3, p is a port, and {p,q} belongs to L_k. For k=2 a candidate records p--A_p--q. For k=3 it records p--A_p--B--q. The duplicate X orientation rooted at 43 is unnecessary since that root is omitted whenever X occurs. Omit length-three profiles between 42 and 45: if such a B-path exists then Y=1, and the selected Y path gives the square A_p--B--q--A_q--A_p. Thus none can be a chosen B contact.

For different roots the interiors of any two candidate paths are disjoint: A's are distinct, B's are outside the A set, and B sets are disjoint except at the special roots which have no candidates. Endpoint coincidences in H are retained, not split. Therefore any simple dyadic cycle found in the union of H and two such freshly subdivided paths lifts exactly. Test all 266 different-root pairs by simple-cycle DFS.

Same-root candidates need different handling. Two k=2 contacts are forbidden by triangle-freeness of L_2. A k=2 and k=3 contact share A_p; test exactly that graph. Two k=3 contacts share A_p and may either have the same B or distinct B vertices. Exclude the pair only if both realizations contain a dyadic cycle. These exhaust the possibilities; extra edges in the host do not invalidate a simple-cycle witness. Together the tests yield 83 incompatible pairs among the 24 candidates.

For each flag case discard candidates rooted outside Q, require X's candidate when X=1 (otherwise forbid it), and test candidates against the fixed chord or Y path when present. A chord has no interior. A Y path has disjoint interior from candidates at roots other than 42,45; at those two roots use the exact shared-A realization instead. This is necessary compatibility only: a surviving independent set need not be jointly realizable. The DFS exhaustively enumerates independent subsets by include/exclude branching, requiring the X candidate where applicable and discarding h_p>0 when r_p=0.

## 3. Counting with actual contacts

The proof of PR 57 sections 3--4 applies with actual e_p,f_p,h_p rather than separate per-port upper bounds. For clarity, every ordinary B vertex has exactly one selected A neighbor and cannot connect to another B group (L_4 and L_5). If r=1, an edge from B to p is forbidden: when e=1 it gives the same endpoint pair in L_2 and L_3; when f=1 it gives a forbidden length-four port path. If r=2, adjacent children cannot attach to p (square), and nonadjacent children can have at most one such attachment (square). Thus for r>=1 at least max(0,2-h) distinct neighbors C outside H,A,B are needed; for r=0 charge none. Two C stubs cannot share an endpoint within one group (square) or across ordinary groups (forbidden length-six port path). For the special roots 10,11, the PR57 argument gives combined B+C>=8, whether or not the B sets overlap; their C vertices cannot coincide with ordinary groups' C, again by L_6. Briefly, when B sets are separate each root requires at least two C. When there is a shared B, the two exclusive children and shared child need 2,2,1 C respectively: additional B edges or root attachments force forbidden length-three/five paths, and repeated C endpoints force a square or forbidden length-six path.

Define c_p=max(0,2-h_p) if r_p>0, and zero otherwise. For each ordinary group define its saving s_p=4-r_p-c_p relative to four B+C vertices. The special group has no saving. Hence
    |V(G)| >= 46 + 5|Q| - sum(s_p).
Every real host induces a candidate subset enumerated by the relaxation in section 2. Maximizing the saving over the relaxed family gives a valid upper bound on actual savings.

Case (a,b,X,Y) | active profiles | leaves (before r=0 filter) | max saving | order lower bound
---|---:|---:|---:|---:
0000 | 23 | 6642 | 8 | 168
1000 | 16 | 1053 | 6 | 165
0100 | 16 | 1053 | 6 | 165
0010 | 22 | 81 | 5 | 166
0001 | 17 | 1134 | 8 | 168

The minimum is 165. No parity rounding or maximum-degree bound is used. QED.

## Replay and provenance

Run python3 -I research/unequal_compatible_165/verify.py. The standard-library verifier was run locally; the Git blob c81e68e51efc85c087474ed9faf6ca397fe410be equals the exact locally replayed bytes. The path/compatibility exclusions and optimization are finite certificates; the selected-neighborhood lifting and counting are written mathematical arguments.

Verified current heads: odd-descent 666770811c5f20e715207462d431ccf3a34af565, cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46, packet 067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83, packet 068 07b9c6d155b161e4079aee3a614175f74f1451d4, PR57 70a727aa269383398d21157d303e19e5e02c478b. Earlier Lean and certificate archives were not rebuilt. This branch extends PR57 and targets its largest remaining loss: treating boundary contact allowances independently. The maximizing subsets are relaxed profiles, not constructions of complete dyadic-free graphs. Universal occurrence of H and the unrestricted theorem remain open. No merge.

Astra run 49378627091: all three jobs failed, all three artifacts listed unexpired. Earlier credit exhaustion remains unresolved; contents not reread. No paid request, no Codex use. Public status: https://www.erdosproblems.com/64.
