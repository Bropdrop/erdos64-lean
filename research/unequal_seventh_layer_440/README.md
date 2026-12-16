# Selective seventh-layer separation: cubic completion order at least 440

16 December 2026. Written proof with exact finite certificates, not Lean-certified or independently reviewed. The unrestricted conjecture remains open.

## Statement and dependencies

Every finite simple cubic dyadic-free graph containing the exact 46-vertex unequal-arm fragment H of packet 067 has at least 440 vertices. This extends PR 55's 418 bound. Verified source heads: odd-descent 666770811c5f20e715207462d431ccf3a34af565; cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; packet 067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; packet 068 07b9c6d155b161e4079aee3a614175f74f1451d4; PR55 f88291ec4522e8fd77707e155997ebd0792bf3e2. The argument inherits the grouping and bounds of PR54 and PR55, whose written proofs were read; earlier Lean and search certificates were not rebuilt.

Use the labeling and notation of those packets: A,B,C,D,E,J are distance layers 1..6 from H and K is layer 7. Short path flags x,y,z refer respectively to (32,43,2), (42,45,3), (10,11,4). Their compatibility conditions are x+y<=1 and x+z<=1. PR55 gives the unrounded necessary bound
    N >= 394-18x-6y+3z + (42 if x or z else 30).
Its ordinary groups are each counted through J, with lower bounds 10 (single exclusive B child), 8 (common B with two A parents), 12 (two linked B children), 13 (two unlinked B children; the global count uses only 12 for either two-child type).

## 1. Selective seventh-layer isolation

The exact port spectrum gives 13 permissible length-14 profiles:
    (16,17),(17,18),(21,22),(22,23),(26,27),(27,28),
    (31,32),(32,33),(36,37),(37,38),(42,43),(43,44),(44,45).
All length-11,12,13 profiles are forbidden. In particular each port in
    S = {2,4,6,8,10,11,40}
has no permissible length-14 path to any distinct port. The standalone verifier independently reconstructs H and enumerates all simple paths, confirming these facts.

Call a group safe if all its possible descending-chain port endpoints belong to S. These groups are ordinary (not in the exceptional triples) and consist of a single A root with its exclusive B children, or the common B group in the z=1 case whose two possible ports are 10 and 11. The PR54 cluster separation proves that their layers C..J are individually disjoint from every other group/cluster. No J-J edge crosses from a safe group to any other cluster: choose descending geodesics to distinct ports on both sides, concatenate with the edge, and obtain a forbidden length-13 simple exterior path. The two descending chains have disjoint interiors in layers B..J by the grouping. Where a common B and an ordinary group share an A ancestor, choose the other A ancestor of the common B. All other distinct A roots are disjoint. Thus the ports can be taken distinct, and the simple-path construction is valid even for a shared A incident to the two x ports.

Now suppose a K vertex has J parents in a safe group and another group/cluster. The same choice of disjoint descending geodesics, concatenated through K, gives a simple length-14 exterior path with at least one endpoint in S. This is impossible. Every K neighbor of a J vertex of a safe group is therefore exclusive to that group, including when the safe group is the common B group. In particular K sets of distinct safe groups are disjoint. This is selective isolation, not a claim that all groups have disjoint layer-seven neighborhoods. No claim is needed about K-K edges.

All C,D,E,J vertices of a safe group have their full cubic degree represented by the group, including their K neighbors. This justifies a local enumeration through K, with no assumptions about saturation of K.

## 2. Exact local completion enumeration

Use the four PR54 rooted cores, each stopping at layer C, with omitted extraneous root edges. Enumerate every simple intralevel edge set respecting maximum degree three and dyadic-cycle exclusion; then enumerate every multiset of nonempty next-layer neighborhoods of size at most three, exhausting all residual stubs in the current layer. Sorting neighborhood lists only removes permutations of the new vertices; repeated neighborhoods are allowed. The cap applies to the number of C..K vertices, excluding template roots. Prune only on size, degree and already present dyadic cycles. Exact least-vertex visited-mask DFS tests simple cycles, not closed walks. At level 7 omit K-K and later edges. Every smaller actual safe neighborhood is represented by this relaxation. Empty layers are allowed in the enumeration.

The following searches excluded every configuration under the indicated inclusive cap; counts at levels 3,4,5,6 (zero survivors at 7):
    single cap 13:   1,2,83,15
    double cap 10:   1,1,2,22
    linked cap 15:   1,2,14,38
    unlinked cap 14: 1,82,177,40
Therefore the respective C..K bounds are 14,11,16,15. The first three thresholds have explicit local survivors at the next cap (14,11,16 respectively); unlinked sharpness at 15 is not claimed. An exploratory search for that sharper threshold exceeded the local time budget and is not used. The code verifies the three negative controls and all four exclusion claims.

## 3. Counting without double-counting

If z=0 all seven S ports correspond to ordinary two-child groups, since x and y involve none of S. For each, replace the previous globally charged 12 by min(16,15)=15. The gain is at least 21.

If z=1 the five ports in S other than 10,11 are still two-child groups, while 10 and 11 each have one exclusive B child and together have one common B group. The gain is 5*3+2*(14-10)+(11-8)=26. All additional K sets are pairwise disjoint and were not charged by PR55, which stopped at layer six. No previous contribution from a triple or nonsafe group is removed or counted again.

Hence
    N >= 394-18x-6y+3z + (42 if x or z else 30) + 21+5z.
For compatible triples (0,0,0),(0,0,1),(0,1,0),(0,1,1),(1,0,0), the rounded-up even bounds are 446,466,440,460,440, using the cubic handshake lemma. Therefore N>=440, conditional on the inherited PR54/55 grouping and local certificates. QED.

## Replay and scope

Run python3 -I research/unequal_seventh_layer_440/verify.py. Standard library only. The standalone certificate executed successfully in the local Python environment. Executed source Git blob d35941c14ae2991a1291138b08bcaa21dc3956fe. State counts are not graph isomorphism counts. This does not prove universal occurrence of H, a higher-degree reduction, or any new unconditional counterexample bound. The separate 120-vertex spanning-partition result is unchanged. No Lean rebuild, external review or merge. Chose selective separation instead of treating the 13 permitted length-14 profiles as forbidden. Next investigate the length-14 sharing components and whether compatible detours eliminate their shared K vertices.

Astra run 49378627091: all three completed jobs failed, three unexpired artifacts listed. Prior credit_balance_exhausted remains unresolved; artifact contents not reread. No new paid requests or Codex Cloud; no secrets or workflow permissions changed. Public status: https://www.erdosproblems.com/64 remains open.
