# Second-neighborhood separation raises restricted order bound to 110

15 December 2026 (Atlantic). Written proof with small exhaustive necessary-condition certificates. Not Lean-formalized, externally reviewed, or a solution of Erdős #64.

## Theorem and scope

Let G be a globally minimum-order counterexample among all finite nonempty simple graphs of minimum degree at least three. Assume additionally G is cubic and admits a spanning partition into induced pentagons and induced theta(2,3,3) blocks. Put b=P+T, N=5P+7T. Then

    b >= 20, T >= 5, N >= 110.

Previously PR49 gave overall N>=88. If a residual quotient ring has length m>=8, the stronger necessary bounds are b>=5m for m=2*4^j and b>=5m+2 for m=4^j. Hence m=8 implies N>=216 (previously 162), and m>=16 implies N>=440 (previously 302). All are conditional bounds, not unconditional minimum counterexample orders.

## 1. Pinned inputs

Parent PR49 at 3125df628a36ef127caea10e85891a474f8f32f6 supplies the all-scale length-two/three corridor exclusions and the unique length-four exception for m>=8: endpoints P1 port 2 and P_(m-1) port 4, numbering theta=0 and orienting each pentagon with incoming port 0 and outgoing port 1. PR48 at 51eed92e4c42da7e6dee28dfa0d41cf2963fb4ba supplies the chord theorem: no chords except a possible single link between those same ports for a power-of-four ring. PR47 at b5c29cd0f49fbb6efa498bcca89e3141b6f7885a supplies the triangle restriction and q(u)<=2 for theta u, and P<=5T-6 for P>=2. PR42 at c5c210f7c86ba3adb361657514d30c31d016a30c supplies the exact mixed lift classification and digon rule. Five-port refinement at ab43ecf3a9151c041ba03f66c9d13f6bee846841: residual C theta has all singleton bundles. These are inherited written/computational results, not newly compiled Lean proofs.

Each block has five saturated ports, bundles have size at most two, and no doubled bundle joins two pentagons. Every triangle of the simple quotient has at most one theta. Every square has exactly one theta, whose simple degree is five (so no incident doubled bundle), and each theta lies on at most two distinct squares. In particular a double on a square is impossible. The simple quotient has minimum degree >=3 and is smaller than G, so global minimality supplies a dyadic simple quotient ring. Its only residual form is one C theta (m=4^j) or one D theta (m=2*4^j) and m-1 pentagons with E turns. Its ring bundles are singleton.

## 2. Necessary local second-layer bounds

For each ring vertex i, let A_i be its distinct exterior neighbors and let R_i be all neighbors of A_i outside the ring and all first-layer sets. Write s_i=|A_i|, t_i=|R_i|, ell_i the actual link count from i to A_i. By length-two and length-three exclusion, A_i are disjoint, no edge joins distinct A_i, and no A_i meets another ring vertex. Thus all five ports of each A_i are accounted for by links to i, A_i or R_i. R_i may overlap for different i; we do not count them as disjoint without proving this.

The following local lemma is certified by verify.py, independently of the order of the host:

    root type  ell  s  lower bound t
    P          2    1  2
    P          2    2  2
    P          3    2  2
    T          3    2  3
    P          3    3  4
    T          3    3  4

Proof of exhaustiveness. For each listed ell,s and each 0<=t<the asserted bound, label root 0, s first-layer vertices and t second-layer vertices. Enumerate weights 1,2 on root-A bundles summing to ell; weights 0,1,2 independently on each A-A and A-R pair. Require weighted degree exactly five at A and degree between one and five at R. Omit R-R edges and edges leaving the patch; this only weakens the necessary conditions. Enumerate all P/T assignments with prescribed root type. Reject any doubled P-P bundle, triangle with two or more theta vertices, square without exactly one theta or with its theta incident to a double anywhere in this patch, or more than two squares through a theta. These necessary restrictions follow from the pinned results and survive deleting edges, because existing triangles and squares remain triangles and squares and an existing double cannot disappear within a retained bundle. Any actual host induces one of the enumerated labeled patterns; no assumption is made about lifting repeated-block walks or sufficiency of these tests. Every pattern below the asserted thresholds fails. The local certificate examines 6441 degree-feasible weighted patterns before type assignment (counted with root-type cases); includes positive relaxed controls at thresholds; no graph-isomorphism or host-existence enumeration claimed.

An auxiliary observation: if a normal ring pentagon has ell=3 and s=2, one neighbor a has a doubled bundle to the root. Since a has at most two links to the only other first-layer neighbor, it needs at least one R_i neighbor (5-2-2>=1). If sharing a vertex of R_i with R_j is allowed only via one prescribed root port, no such R-neighbor of a can be shared with R_j: either of the two root-a links can be chosen in the simple four-link corridor, giving two different root contacts, at least one forbidden by the prescribed-port rule.

## 3. The residual square, including its chord

Independently of PR49's reduced indexing, verify.py enumerates all six endpoint pairs of the actual square, all three unused contacts per endpoint, and 56 unordered multisets of three interior turn types. It derives all 20 local pair types by actual simple-path DFS, then forms the two exact charged-length sumsets for the corridor and either ring arc. Distinct blocks give simple host cycles, as in PR42. The 3024 profiles include precisely 34 failures of this two-cycle test. The only endpoint pairs with any failure are (0,2) and (1,3). For pair (0,2), the P2 contact must be 3. For pair (1,3) with P1 contact 4 and P3 contact 2, the sole failing internal multiset is DFF. All other profiles in these stated exclusions force a dyadic simple cycle. Ordered C pair bd represents the other orientations by the arm-swap and arm-reversal automorphisms. We deliberately do not assume the other 34 profiles are realizable saturated hosts.

Consequently R_i can overlap only for opposite ring roots. The unions R_0 union R_2 and R_1 union R_3 are disjoint. All R_i are disjoint from ring and A sets by definition.

For pair (0,2): root 0 is a C theta with ell=s=3, hence t_0>=4. Root 2 is a pentagon with ell=3.
* If s_2=2, t_2>=2 and the doubled neighbor of root 2 needs an exclusive R_2 vertex by the auxiliary observation: sharing with R_0 requires its root contact to be 3. Thus |R_0 union R_2|>=5; s_0+s_2=5.
* If s_2=3, s_0+s_2=6 and |R_0 union R_2|>=4.
In both cases the outside cost of this pair is at least ten distinct blocks.

For pair (1,3) without a chord, each ell=3, s>=2, t>=2; the combined cost is at least 4+2=6, even if the R sets coincide.

With the exceptional chord P1 port 2 to P3 port 4, each ell=2. If at least one s=2, the combined A size is >=3 and the R union has >=2, hence cost >=5. If both s=1, their sole first-layer neighbors are theta (each has a doubled bundle to a pentagon). If R_1 and R_3 shared a vertex, choose the four-link corridor using root contacts P1 port 4 and P3 port 2, both available because each root has one doubled exterior bundle on its two unoccupied ports. The three interior blocks include two distinct theta blocks, so their turn multiset cannot be DFF, which has exactly one theta type. The exact square certificate then forces a dyadic lift. Thus R_1 and R_3 are disjoint in this case and the cost is >=2+4=6.

The ring contributes four blocks, so b>=4+10+5=19 with the chord, or >=20 without it. Since the five-regular link multigraph has even order, b>=20 in either case. This improves the previous square bottleneck rather than merely improving the large-ring cases.

## 4. Arbitrary residual ring m>=8

For m>=8 the only possible overlap of R_i,R_j for distinct roots is the special pair (1,m-1), and any sharing uses P1 port 2 and P_(m-1) port 4, by PR49's length-four classification: a shared R vertex gives the simple corridor i-A_i-R-A_j-j. Every ordinary pentagon has ell=3, with s=2,t>=2 or s=3,t>=4, so its own cost s+t>=4. The D theta has ell=3 and cost >=5, while the C theta has ell=s=3 and cost >=7. None of these ordinary groups outside the special pair share any R vertices.

If no chord, the special pair has ell=3 at both ends. If both s=2, the auxiliary observation gives an exclusive R neighbor at each end. Thus their R union has >=3 and the combined cost >=4+3=7. If one s=3, then their A size is >=5 and the R union has >=4, so their cost >=9. Thus the special pair costs at least seven.

If a chord exists, its endpoints are precisely the prescribed contacts for an exceptional corridor, already occupied, so no R overlap is possible. Each endpoint has ell=2, s>=1,t>=2, cost >=3. The special pair costs >=6. A chord requires C theta.

Now count all distinct groups:
* D theta, no chord: b>=m+5+4(m-3)+7=5m.
* C theta, no chord: b>=m+7+4(m-3)+7=5m+2.
* C theta, chord: b>=m+7+4(m-3)+6=5m+1; parity rounds to 5m+2.

For every case b>=20. The inherited pentagon-degeneracy inequality gives T>=ceil((b+6)/6) when P>=2, and this follows directly from T>=b-1 when P<2. Therefore N=5b+2T>=110. For m=8, b>=40 and T>=8, N>=216. For m=16, b>=82 and T>=15, N>=440; all larger m give at least this bound. QED.

## 5. Verification and limitations

Run: python3 -I research/residual_ring_second_layer/verify.py

Local execution PASS. SHA-256 of executed verifier dbb0df0df89900bfe573827a46696f7879f86ca93ea99c1660ee94bf776d2e30; Git blob 82ce9bdf2ec6ec664ccaf7a0fa8d20c706e8ded6. Counts: 6441 degree-feasible local weighted patterns, zero feasible type assignments below stated thresholds; 3024 square corridor profiles, 34 failures classified by endpoint/contact. These are exact finite necessary-condition tests, not random experiments, Lean theorems or enumeration of completed host graphs.

Fresh HEAD checks: research/odd-descent 666770811c5f20e715207462d431ccf3a34af565; research/cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; PR17 research/short-arms-067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; PR18 research/unequal-boundary-068 07b9c6d155b161e4079aee3a614175f74f1451d4; PR49 parent as above. PR17/18 contain finite certificates and written arguments. Earlier Lean archives/packets 048–061 were not rebuilt; no new Lean result. Chose the second-layer square bottleneck rather than direct extension of unequal-arm packet 068; still no universal spanning-partition or cubic reduction, no unrestricted higher-degree result. The next possible refinement is exact port realization of the remaining local weighted patterns, including compatible multiple corridors and third-layer separation.

Astra run 49378627091: rechecked three failed jobs, three unexpired artifacts, and sanitized log lines for each job: terminal failed, credit_balance_exhausted, visible output parts 0. No paid submissions, no Codex Cloud, no permission/secret changes, no merge. The result does not depend on any Astra output.
