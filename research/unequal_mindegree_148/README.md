# Unequal-arm fragment: completion bound without a maximum-degree assumption

16 December 2026. Written proof plus exact finite certificate; not Lean-certified or externally reviewed.

**Theorem.** Every finite simple graph G of minimum degree at least three, containing the exact packet 067 unequal-arm fragment H as a (not necessarily induced) subgraph, either has a simple cycle of length a power of two at least four, or has at least 148 vertices. No upper bound on vertex degrees is assumed. This is independent of the later cubic layer-counting arguments. It does not replace the stronger cubic-only bound in PR 56.

Sources checked: odd-descent 666770811c5f20e715207462d431ccf3a34af565; cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; packet 067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83 (PR 17); packet 068 07b9c6d155b161e4079aee3a614175f74f1451d4 (PR 18); PR 55 f88291ec4522e8fd77707e155997ebd0792bf3e2; PR 56 c5254624bd79e2bc317d13718c7825abfb000862. Earlier Lean and finite archives were not rebuilt. This branch starts at packet 068 to make its independence explicit.

## 1. Exact all-vertex boundary data

Use the labels 0..45 of packet 068. Assume G has no dyadic cycle. Let P be the 26 degree-two vertices of H. For l=1..6 define L_l on ALL 46 vertices: an unordered distinct pair belongs to L_l iff no simple H-path between the pair has length d with d+l dyadic. Any exterior simple path of length l between distinct H vertices must have its pair in L_l, since its interior is disjoint from H. For l=1 consider only new edges.

The standalone verifier independently reconstructs H, tests its dyadic exclusion and enumerates all simple paths for all 1035 unordered pairs. It checks the following exact facts:
- The only possible new H-H edges are (5,13), (13,44), (35,43).
- L_2 contains ten edges, is triangle-free, and is disjoint from L_3 (25 edges).
- Restricted to pairs in P, L_2={(32,43)}, L_3={(42,45)}, L_4={(10,11)}, L_5=L_6=empty.
- Neither 10 nor 11 is incident to L_2 or L_3.
- For p in P put j_p=1 if incident to L_2, otherwise 0; h_p=degree in L_3. Their exact values appear in the verifier.

Define a,b as the indicators of chords (13,44),(35,43); X,Y as the existence indicators of exterior paths (32,43,length 2),(42,45,length 3). At most one of these four flags can be one. All six pairs of flags have explicit dyadic cycle witnesses in the corresponding augmented H, five of length 32 and one of length 16. The two exterior paths, if present, necessarily have disjoint interiors: a common interior vertex would yield a forbidden length-2 path between a port of {32,43} and a port of {42,45}. Chords have no interior, so every witness lifts exactly to G. The third potential chord (5,13) needs no restriction for this argument.

## 2. Select distinct first neighbors (not full distance layers)

Let Q be P with 44 removed if a=1 and 43 removed if b=1 or X=1. Every selected port needs an exterior neighbor because no additional H edge can saturate it. For each p in Q choose one exterior neighbor A_p. These are distinct: the only possible shared pair is (32,43), and if X=1 we removed 43. Write A for the selected set. We need not include every exterior neighbor.

Every A_p has at most two H neighbors, since its H neighbors form a clique in triangle-free L_2. Its number of additional H neighbors beyond p is at most j_p, and is zero for p in {32,43} if X=0. An edge A_p A_q is possible only for {p,q}={42,45} and Y=1, by the length-three profile. Let e_p be the actual number of additional H neighbors and f_p the actual number of A-neighbors. Both are 0 or 1.

Since degree_G(A_p)>=3, choose exactly r_p=2-e_p-f_p neighbors B_p outside H union A. The value r_p lies in {0,1,2}, and satisfies
    r_p >= m_p := 2 - j_p * 1[p not in {32,43} or X=1] - Y * 1[p in {42,45}].
No maximum degree is imposed. The chosen B sets are disjoint except possibly B_10 and B_11: a shared B gives a simple exterior path of length four between the respective ports. There is at most one such shared neighbor, since two would form a square with A_10,A_11. If these A vertices have a common neighbor outside H union A, choose it in both B sets (each has r=2).

## 3. Ordinary group counting, including root triangles

Write B for the union of chosen B sets. For p other than 10,11, each B_p vertex has exactly one neighbor in the selected A set: an additional one would give a forbidden length-four profile. Edges between B_p and any other B group are forbidden by a simple exterior path of length five, including when the other group has a shared B. Each ordinary B vertex needs at least two neighbors beyond A_p.

At most h_p total edges from B_p lead to H vertices other than p: any such endpoint must be a distinct L_3-neighbor of p, and two B vertices with the same H endpoint would form a square through A_p. An attachment to p itself is not automatically forbidden (it is a triangle), so account for it explicitly.

- If r_p=1, then either e_p=1 or f_p=1. An edge from the chosen B to p would, in the first case, give a length-three exterior path from p through B and A_p to the additional H neighbor, contrary to L_2 disjoint L_3. In the second case it gives a length-four exterior path to the other port of {42,45}, contrary to L_4. Thus no such edge to p is possible. The single B requires at least max(0,2-h_p) neighbors outside H union A union B.
- If r_p=2 and the two B vertices are adjacent, their internal edge consumes two stubs but neither can attach to p (that would give a square through A_p and the other B). At least max(0,2-h_p) stubs remain for neighbors outside H union A union B.
- If r_p=2 and the two B vertices are nonadjacent, at most one can attach to p (otherwise a square). At least max(0,3-h_p) stubs remain, which is at least max(0,2-h_p).
- If r_p=0 no extra vertices are charged.

All those charged neighbors, called C, are distinct for distinct B vertices in the same ordinary group (otherwise a square), and distinct across groups (otherwise the descending chains form a simple exterior path of length six). They are also outside H union A union B by construction. The total B+C contribution of an ordinary group is thus at least m_p + c_p, where c_p=max(0,2-h_p) for m_p>=1 and 0 otherwise, by monotonicity in r_p. This argument permits extra unselected first or second neighbors: they are counted only when outside the selected sets. There is no identification of C with an actual distance-three layer.

## 4. Special group {10,11}

Both ports have e=f=0 and r=2. No chosen B can attach to a distinct H vertex, by L_3; there are no edges from this group to other B groups and no additional A parents except the possible common B. If there is no shared B, the ordinary two-child argument applies to each root and yields at least two C per root. Hence B+C>=4+4=8.

If there is a common B, there are three chosen B vertices: shared w and exclusive u,v. No edge w-u or w-v is possible, since it gives a length-five exterior path between 10 and 11. Nor can u and v be adjacent. No B can attach to a root in H: for w this would give a forbidden length-three path to the other root; for u or v the attachment would give a length-five path by detouring through the exclusive B, its A, w, and the other A. The two exclusive B vertices each have one selected A parent and need at least two C neighbors. The shared w has two A parents and needs at least one C neighbor. These five C neighbors are distinct (a square if two B have a common A parent, otherwise a length-six exterior path). As before no charged C coincides with another group's C, by choosing distinct ports and distinct descending chains. Thus B+C>=3+5=8. This treats the only possible B overlap exactly.

## 5. Arithmetic

The disjoint union of H, selected A, and charged B+C proves
    |V(G)| >= 46 + |Q| + sum(m_p over Q) + sum(c_p over Q minus {10,11}) + 4.
The extra 4 replaces the four nominal special B slots by their combined B+C lower bound of eight.

The five possible flag assignments (a,b,X,Y) give:
    (0,0,0,0): 152
    (0,0,0,1): 149
    (0,0,1,0): 148
    (0,1,0,0): 149
    (1,0,0,0): 150

Therefore |V(G)|>=148. No cubic parity argument is used. QED.

## Replay and scope

Run python3 -I research/unequal_mindegree_148/verify.py. Standard library only, locally executed. The finite certificate proves the exact path/chord data, explicit incompatibility witnesses and arithmetic; the group lifting and degree count are the written proof above. This does not assert a minimum-degree-three completion exists at order 148, a universal occurrence theorem for H, or a solution of the general conjecture. A simple port-only extension of cubic counting would be invalid: new edges may reach originally cubic vertices, extra exterior neighbors may exist, and root triangles must be handled. Chose all-vertex boundary data and selected sets to avoid these issues.

No Lean rebuild, merge or paid model use. Astra run 49378627091 was rechecked: all three jobs failed, three artifacts listed unexpired. Prior credit_balance_exhausted remains unresolved; diagnostic contents not reread. No new requests. Public status: https://www.erdosproblems.com/64 remains open.
