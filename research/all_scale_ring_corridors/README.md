# All-scale exterior corridors and larger residual-ring bounds

15 December 2026 (Atlantic). Written reduction to an exact finite certificate; not Lean-formalized, externally reviewed, or a resolution of Erdős #64.

## Statement and dependencies

Continue PR48, pinned 51eed92e4c42da7e6dee28dfa0d41cf2963fb4ba. A residual dyadic ring of m blocks, m=2^h>=4, consists of one theta(2,3,3) and m-1 induced pentagons, with matching links and E turns at pentagons. The theta turn is C for m=1 mod 3, D for m=2 mod 3. The charged simple-path spectra (internal path length plus one link) are A={3,4,6,7}, B={2,5,6}, C={3,5,6}, D={4,5,7}, E={2,5}, F={3,4}. Derive these independently from DFS over actual blocks in verify.py. In a simple quotient cycle, choices at different blocks are independent, hence all sumset members are lengths of simple host cycles.

A corridor is a simple quotient path between distinct ring vertices, with k interior blocks disjoint from the ring; its length is k+1 links. The interior blocks are pentagons or thetas, and each uses one of the six turn types. The endpoints use distinct unused ports. The following classification concerns existence of a dyadic lift on either of the two simple cycles formed by the corridor and the ring arcs:

* k=1,2: at EVERY dyadic ring size, a dyadic lift exists.
* k=3: at m>=8, precisely one type of exception: the endpoints are P1 and P_(m-1), with extra ports 2 and 4, and the interior turn multiset is DEE for m=1 mod 3, EEF for m=2 mod 3. At m=4 there are 34 reduced profiles without a dyadic lift.
* k=4: at m>=32 every profile gives a dyadic lift. At m=16 the only exception up to the reductions below has two pentagon endpoints at forward distance eight, both extra ports 3, and interior multiset DFFF. At m=4,8 there are respectively 11,20 reduced profiles without a lift.

No assertion for k>=5. The exceptions are exact failures of the two-cycle lifting test, not counterexamples to the conjecture.

## Infinite-to-finite proof

Number the ring in its orientation theta=0, P1,...,P_(m-1). At each pentagon normalize incoming/outgoing contacts to 0,1 by a dihedral symmetry. The extra contact is 2,3 or 4. At the theta, label the arms u-a-v, u-b-c-v, u-d-e-v. The ordered C pairs bd, db, ce, ec form one orbit under exchanging the long arms and reversing both arms (swap u,v); similarly D pairs be, eb, cd, dc. Thus use representative bd or be, respectively. Reordering interior corridor types does not change their independent sumset. With both endpoints pentagons, their positions enter the two spectra only via distance j-i, so i=1 suffices; with a theta endpoint take i=0. These reductions do not identify distinct host graphs; they identify exactly equal turn-profile spectra.

For each of the two cycles, write its charged sum as H+nE, where H is the sum of the two endpoint turn spectra, k interior corridor spectra, and the fixed theta turn if the theta is strictly internal to the ring arc. Thus H has at most seven terms, each bounded above by seven, so H is a nonempty subset of [0,49]. The two counts n,o of interior E turns satisfy n+o=m-2 if i=0, m-3 otherwise. The two spectra are computed by bases() in the verifier, using the orientation to choose the correct endpoint turns.

At least one of the two H bases has at least two non-E terms. If one endpoint is theta, both bases contain a theta turn, and at least one has a pentagon F turn because the new port is not adjacent to both ports 0 and 1. If both endpoints are pentagons, there are at least two F terms across the two bases (one from each endpoint), and the theta on one arc contributes a third non-E term. Pigeonhole proves the claim.

Each non-E spectrum has at least two distinct residues mod 3, so the sum of two such spectra contains all three residues (two subsets of size >=2 of Z/3Z have full sumset). Adding further nonempty spectra preserves that property. Suppose H has all residues and n>=98. The exact sum H+nE consists of h+2n+3j, h in H, 0<=j<=n. For each integer x in [49+2n,5n], choose h of the residue x-2n mod 3. Then 0<=x-2n-h<=3n, proving the entire interval lies in the spectrum. Its upper endpoint is at least twice its lower endpoint for n>=98, so it contains a power of two >=4.

It follows that when both n,o>=98 a lift exists. Otherwise for m>=1024, one arc is short (n<98) and the other has o=m-d with 2<=d<=100. The long spectrum H+(m-d)E lies strictly between m and 8m: its minimum >=2(m-d)>m and maximum <=49+5(m-d)<8m. Its only potential powers are 2m and 4m. The first is present exactly if some h in H satisfies h<=2d and h=2d mod 3; the upper progression bound is automatic. The second is present exactly if some h in H satisfies h=2m+2d mod 3, because 0<=2m+2d-h<=3(m-d) for m>=1024 and d<=100. The exact short spectrum is unchanged with m as long as its count, endpoint types and m mod 3 are fixed.

Therefore for all m>=1024 there are just two finite tail cases, m=1024 (residue 1) and m=2048 (residue 2), using the symbolic criterion, not extrapolating from sampled powers. For each representative endpoint type (theta/pentagon), all short counts 0..97 on either arc are attainable for both representatives exactly when attainable at any larger size of the same residue: n+o is m-2 or m-3 and each count can range from 0 to that total. The endpoint spectra are independent of the distance; only n,o change. The verifier exhausts those positions, all new ports and every multiset of k turns. It separately checks every dyadic m=4,8,...,512 with exact finite progression membership. This proves the stated all-scale classification, conditional only on the specified ring/port structure. No approximate interval is used for the remaining profiles.

## Sharp four-link obstruction (all m>=8)

Take corridor endpoints P1 port 2 and P_(m-1) port 4. The all-pentagon arc uses m-1 E terms. For m=1 mod 3 use internal types D,E,E; the long sum is D+(m+1)E, with min 2m+6>2m, max 5m+12<8m (m>=16 in this residue class). Its residues are 0,2, missing 4m=1 mod 3. The short sum C+F+F+D+E+E lies in [17,31]. For m=2 mod 3 use E,E,F; the long sum F+(m+1)E has min 2m+5>2m, max 5m+9<8m for m>=8, residues 0,1, missing 4m=2 mod 3. The short sum D+F+F+E+E+F lies in [17,29]. Neither sum hits a power of two. The residual ring itself has no dyadic lift (PR48/pinned mixed-turn theorem).

These exceptions can be realized by actual disjoint blocks and matching links, in an unsaturated subcubic graph: realize each internal turn on its own block and link the designated ports. Every block has at most three selected exterior links. A simple host cycle crossing the boundary of a block uses a positive even number of links there and cannot repeat a link; hence it uses exactly two. Its quotient is a simple cycle (the ring or one of the two corridor/arc cycles). Internal cycles have length five or six. Thus the exception genuinely gives a dyadic-free deficient subgraph for every m>=8, not merely an overapproximation or a conjecture counterexample. In particular no blanket ban on length-four corridors is possible, even at arbitrary scale.

## Stronger size bounds when m>=8

Now add the hypotheses of PR47/48: G is a globally minimum-order counterexample among all finite nonempty simple graphs of minimum degree >=3, is cubic, and has a spanning induced pentagon/theta(2,3,3) partition. Let b=P+T, n=5b+2T. Inherit the exact mixed-turn classification and singleton residual theta links, bundle multiplicity <=2, no doubled pentagon-pentagon edge, no quotient triangle with two thetas, the all-scale chord theorem (at most one singleton chord), and P<=5T-6 for P>=2. These are previous written/certificate results, not recompiled Lean theorems.

For residual ring m>=8, write c=0 or 1 for the possible chord. It can exist only for m a power of four, at the prescribed pentagon endpoints. Every ring block has three actual external links except the two chord endpoints, which have two. No repeated ring bundles exist (theta ring links singleton, pentagon-pentagon singleton). Let ell_i be the count of actual exterior links at ring block i and A_i its distinct exterior neighbors, s_i=|A_i|. By the all-scale length-two corridor theorem, the A_i are disjoint; by length-three exclusion, no cross edge joins them. Let R be the remaining exterior blocks. At most e(s) actual links lie inside a group of size s, with e(1)=0, e(2)=2, e(3)=5: if a pair is absent at most four, otherwise a triangle has at most one theta so at least one singleton pair. Each group therefore requires at least max(0,5s_i-ell_i-2e(s_i)) ports of R. Since R has five ports per block, counting gives

    b >= m + sum_i (s_i + max(0,5s_i-ell_i-2e(s_i))/5).

For ell=3 the possible sizes are 2,3, with costs 13/5,17/5. For ell=2 the sizes are 1,2 with costs 8/5,14/5. Thus

    b >= 18m/5 - 2c,

rounded upward to an even integer. For m=8, c=0, b>=30, T>=6 and n>=162 (PR48 had n>=130). For m>=16, c<=1, b>=56, T>=11 and n>=302 (PR48 had n>=142). Here T>=ceil((b+6)/6) follows from pentagon degeneracy when P>=2; when P<2 it follows directly from T>=b-1. Larger m yields stronger scale-specific bounds. The overall restricted bound remains 88, because the m=4 chord case is not eliminated. These bounds are not unconditional counterexample orders.

## Provenance and replay

Rechecked exact HEADs: research/odd-descent 666770811c5f20e715207462d431ccf3a34af565; research/cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; PR17 research/short-arms-067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; PR18 research/unequal-boundary-068 07b9c6d155b161e4079aee3a614175f74f1451d4; PR48 parent as above. PR17/18 are finite certificates with written arguments, not new Lean theorems. Earlier Lean archives, packets 048–061 and unequal-arm completion not rebuilt or extended in this iteration; chose later quotient routing as the attack.

Run python3 -I research/all_scale_ring_corridors/verify.py. Executed locally: 20 local port pairs and 5,266,800 reduced exact profiles (including symbolic tail bases and profiles with known exceptions); PASS. Git blob c96e42d96ac5eafd57b4704deaa4f815f844bbd8 matches the locally executed source. This is not graph isomorphism enumeration. No new Lean compilation or independent external review.

Astra run 49378627091: rechecked all three failed jobs and three unexpired artifacts. Previous terminal diagnostic credit_balance_exhausted, zero visible output, remains controlling. No paid request, Codex Cloud, workflow/permissions/secrets edits, or merges. Next: exploit the rigid length-four corridor exception and length-five exclusion to count a second exterior layer; independently attack the small residual square or unrestricted higher-degree case.
