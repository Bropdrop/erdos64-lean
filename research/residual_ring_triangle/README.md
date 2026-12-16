# Exact mixed-triangle port compatibility strengthens the restricted order bound to 120

15 December 2026 (Atlantic). Written proof plus exhaustive finite local certificate, not Lean-formalized or externally reviewed. No solution of Erdős #64 is claimed.

## Scope and provenance

As in parent draft PR50 (019ee26e8f67758ff188d29e05b96c1a297fffe6), let G be a globally minimum-order counterexample among all nonempty finite simple graphs of minimum degree at least three. Assume additionally G is cubic with a spanning induced partition into pentagons P and theta(2,3,3) blocks T. Write b=P+T, N=5b+2T. The parent supplies all first/second-layer notation, corridor exclusions, exceptional port contacts, and local lower bounds; it is a dependency, not a newly audited or Lean-proved theorem. We strengthen the parent bound N>=110 to N>=120; for a residual square without chord N>=130, for m=8 N>=248, for m>=16 N>=504.

Fresh exact HEADs: research/odd-descent 666770811c5f20e715207462d431ccf3a34af565; research/cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; PR17 research/short-arms-067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; PR18 research/unequal-boundary-068 07b9c6d155b161e4079aee3a614175f74f1451d4; PR50 parent as above. Read the written packets 067–068, PR47 and PR50 and PR50 verifier. Also checked existence and heads of later branches 069, 076, 077, 093, 095; no comprehensive re-audit of those or packets 048–061, no Lean rebuild. Earlier Lean path/packing implications and finite certificates are distinct from written structural reductions.

## 1. Local triangle lemma (does not require global minimality)

In a dyadic-free host with disjoint induced pentagon/theta blocks and matching links, assume bundles have size <=2, no doubled P-P bundle, and every triangle has at most one theta, as established in PR47's inherited mixed lift theorem and its Lemma 1.

(i) Any triangle of the simple quotient contains at most one doubled bundle.
(ii) In a triangle of one theta and two pentagons with one doubled bundle, the pentagon not incident to the double has nonadjacent triangle contacts. In a mixed triangle with all singleton bundles, both pentagons have nonadjacent triangle contacts.
(iii) Any P-T double uses adjacent pentagon contacts and one of the two D pairs at the theta.

Proof: if a triangle has any double it must have a theta, and the double must meet that theta. The other blocks are pentagons and the P-P bundle is singleton. Denote the two multiplicities incident to theta by d1,d2 in {1,2}, ordered by interchanging pentagons if necessary. The script derives all charged simple path spectra (internal edges plus one link) by exact DFS of the blocks. For each injective ordered choice of 1+d1 P contacts, 1+d2 P contacts and d1+d2 theta contacts, fix the matching by their order. This is exhaustive even if additional unused ports connect elsewhere. Test both possible digons (where present), and all d1*d2 triangle cycles obtained by selecting one link in each bundle. Each sumset is exact for its selected cycle, since it uses distinct blocks and independent simple internal paths. In every rejected profile an actual simple cycle has dyadic length. No use of a repeated-block walk.

Counts (labeled port assignments, not graph-isomorphism counts):
- (1,1): 8000, 1600 survivors of these necessary tests, all first P contact pairs nonadjacent; exchange the two P roles for the other.
- (1,2): 72000, 400 survivors, all P contact pairs at the singleton-only P nonadjacent.
- (2,2): 432000, zero survivors.
- Digons: the adjacent P pair permits only theta pairs be and cd (numeric (1,4),(2,3)); the nonadjacent P pair permits none. Rotation/reflection reduces P pairs to these two cases.
This proves (i)–(iii). The nonempty survivor counts are not claims of cubic completability.

## 2. Stronger second-layer capacities

Use PR50 root, A, R, ell,s,t notation, including its exclusions of any double on a quotient square. Recall |A|=s, |R|=t, each A block has five link incidences and all its neighbors are the root, A, or R.

(a) Ordinary pentagon root with ell=3 and s=2: t>=3 (previously 2).
There is one doubled neighbor x and a singleton neighbor y. If x,y had a doubled bundle, the root-x-y triangle would contain two doubles, contradicting (i). Thus x,y share at most one link, and need respectively >=2 and >=3 links to R. They cannot share an R neighbor z: root-x-z-y-root would be a square with a doubled bundle. Bundles to R have size <=2, so x needs >=1 R neighbor and y >=2, disjoint. QED.

(b) Exceptional-chord pentagon root with ell=s=2: t>=3 (previously 2).
The two available exterior ports are adjacent: at P1 they are 3,4, at P_(m-1) they are 2,3. If its two A neighbors had a doubled bundle, the root triangle would violate (ii). Thus each neighbor has <=1 A link and requires >=3 R links. If t<=2, both A vertices need both R neighbors, and each requires a double to one. This yields a square root-x-z-y-root with a double, impossible. QED.

(c) Ordinary pentagon with ell=s=3: each first-layer vertex needs >=2 R links. It uses one link to root. If it has both other A vertices as neighbors, any double among those two bundles lies on a quotient square through root, impossible. If it has only one A neighbor, its bundle size is <=2. In either case its weighted degree inside A is <=2. Thus at least two of its five incidences go to R.

## 3. Square theta/opposite pentagon: joint exterior cost >=12

Write theta root 0 and opposite pentagon root 2. From PR50, ell_0=s_0=3 and t_0>=4. Root 2 has ell_2=3, s_2=2 or 3. Every R_0/R_2 overlap must be reached using the middle exterior port 3 of P2, with ring contacts 0,1 (PR50 exact square-corridor certificate).

If s_2=2, a doubled P-T bundle must use adjacent contacts by (iii); among exterior contacts 2,3,4 every adjacent pair contains 3. Thus the singleton neighbor cannot be reached via port 3. Nor can the doubled neighbor reach a shared R vertex: choose its other link to root 2 to give a four-link corridor with the forbidden root contact. Hence R_0 and R_2 are disjoint. Part (a) gives t_2>=3. The joint outside cost is >=3+2+4+3=12.

If s_2=3, let x,y denote the A_2 neighbors at contacts 2,4. Every R neighbor of x or y is exclusive to R_2, by the same prescribed-contact rule. By (c), each of x,y has >=2 R links. If their combined R-neighbor set were a singleton z, each would have a doubled bundle to z. Then root2-x-z-y-root2 is a quotient square containing a double, impossible. So R_2 contains at least two vertices outside R_0. The joint cost is >=3+3+4+2=12. No disjointness of arbitrary R groups assumed.

## 4. Square count, with or without chord

PR50 establishes that the two opposite-root groups have disjoint exterior unions.

Without chord, both pentagon roots 1,3 have ell=3. Each has s>=2,t>=3 by (a) and the parent s=3 bound t>=4. Their joint outside cost is >=4+3=7, even if R_1=R_3. Hence b>=4+12+7=23; evenness gives b>=24.

With chord, both roots 1,3 have ell=2. If at least one s=2, then the combined A count is >=3 and the R union >=3 by (b), so cost >=6. If both s=1, PR50's DFF obstruction excludes overlap of R_1,R_3; each t>=2, cost >=2+4=6. Thus b>=4+12+6=22.

The inherited pentagon-only degeneracy inequality P<=5T-6 for P>=2 yields T>=ceil((b+6)/6); for P<2 the same lower bound follows from T>=b-1 in this range. Therefore N>=120 overall in the square case, N>=130 when no chord.

## 5. Arbitrary large residual rings

For m>=8 the parent proves only the special pair of P roots (1,m-1) can share R, using prescribed ports. All ordinary P roots cost s+t>=5 by (a) and parent s=3 bound. Theta D group costs >=5 and theta C group costs >=7 as in parent.

Without chord, the special pair has ell=3 at both ends. If both s=2, each t>=3 and each has at least one exclusive R neighbor by PR50's doubled-neighbor observation (the doubled neighbor needs some R neighbor, and cannot share via a single prescribed root port). So the union has >=4 vertices and the pair costs >=4+4=8. If at least one s=3, then total A>=5, R union>=4, cost>=9. With chord (only possible for C), the special contacts are occupied and R sets are disjoint, cost >=6 as in parent.

Summing mutually disjoint group unions:
- D, no chord: b>=m+5+5(m-3)+8=6m-2.
- C, no chord: b>=m+7+5(m-3)+8=6m.
- C, chord: b>=m+7+5(m-3)+6=6m-2.

All dyadic m>=8 give b>=46, with m=8 yielding T>=9 and N>=248. For m>=16, b>=94, T>=17, N>=504. Together with square case this proves b>=22, T>=5, N>=120. QED under the stated hypotheses.

## 6. Replay and remaining work

Run python3 -I research/residual_ring_triangle/verify.py. Standard library only. Local execution passed 512000 total labeled triangle assignments plus the exact digon tests. Git blob 098ddcb0b223a300504eca8ce0887b5a0a487a19 matches the executed script. The proof uses exact port constraints rather than treating quotient multiplicities as freely interchangeable. The sharper bound is conditional on inherited mixed lifting and corridor classification; it is not a complete proof, not an unconditional minimum-order bound, and not a graph enumeration up to 120. No universal pentagon/theta spanning-partition reduction or unrestricted higher-degree reduction established. This iteration deliberately attacks the latest residual-square bottleneck rather than directly extending packet 068's unequal-arm control. Next target: compatibility between overlapping residual squares and port choices at first-layer groups, especially the chord case.

Astra run 49378627091 rechecked: all three jobs completed with failure and three unexpired artifacts listed. The credit_balance_exhausted / zero visible output diagnosis is inherited from the prior sanitized log checks, not independently reread here. No paid submission, Codex Cloud, secret or permission change, or merge. Public listing https://www.erdosproblems.com/64 remains open as checked 15 December 2026.
