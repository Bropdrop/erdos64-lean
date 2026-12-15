# Packet 095 — variable dyadic scales: K4 classification and complete bipartite rigidity

15 December 2026. Written proofs with bounded independent arithmetic enumeration. Not Lean-formalized, externally peer reviewed, or a resolution of Erdős #64. No historical-priority claim.

## Sources and scope

Freshly retrieved HEADs:
- odd-descent 666770811c5f20e715207462d431ccf3a34af565
- cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
- short-arms-067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83 (draft PR #17, verified)
- unequal-boundary-068 07b9c6d155b161e4079aee3a614175f74f1451d4
- k4-block-descent-072 fbf6b70cb4d44a071e8626d619649e6ec0a8ae83
- global-gap-geodesic 165ef1f1e3543958fa788124c3afb914328c7195
- radius-three-completion-093 823da2f2193835fdf6e207f054bb390f5fec6d0f
- series-balanced-compression-094 47f7836dd39d43b32930b29c8e504561e4eb59b4 (branch base).
Read 061, 067, 068, 072 and 094. The older packets 048–061 and Lean path/packing archive are inherited dependencies/context, not all independently rebuilt; 061's quotient degree assertion is conditional on a primitive cubic C5/C7 factor, and its enumerations are finite certificates. Packet 094 has a written fixed-factor characterization by series classes. Its theta control does not have minimum degree three. This packet resolves the variable-all-cycle-factor question on K4 and K3,3, two 3-edge-connected cubic quotients. The uniform subdivision result is discussed in Ducoffe–Dumitru, arXiv:2609.28594v1 (23 September 2026), Theorem 3.8. No reliance on the earlier finite ring-routing certificates is needed for the proofs below.

## 1. Definitions and elementary facts

Give every edge e of a simple quotient Q a positive integer weight w(e). Write w(C) for the sum along a simple cycle C. The strong variable-scale condition is:

    w(C) = 2^j(C) |C| for EVERY simple cycle C, j(C) >= 0 an integer.

Unlike packet 094, j need not be constant on a cycle-component. If Q is realized by actual paths with pairwise disjoint interiors avoiding other branch vertices, every cycle lifts exactly to its weighted length. Thus the strong condition suffices for length-preserving dyadic descent, as does the weaker condition imposed only on dyadic quotient cycles. Neither weight condition supplies the compatible topological model in an arbitrary counterexample.

Fact A: if three positive powers of two satisfy strict triangle inequalities, the largest two are equal (otherwise the largest is at least twice the second, hence at least the sum of the others). For triples (x,y,y) with x<=y both powers of two, the sum x+2y uniquely determines x,y, by the two distinct binary bits. Fact B: the positive difference of two powers of two uniquely determines the ordered pair: the smaller power is the exact 2-adic factor of the difference. These facts hold with a common positive scaling factor canceled.

## 2. Theorem A: complete classification on K4, at all scales

A positive integer weighting on K4 satisfies the strong variable-scale condition if and only if, up to relabeling, it is either uniform with weight t, or has weights

    w(01)=10t, w(23)=4t,
    w(02)=w(03)=w(12)=w(13)=t,

where t is an integer power of two. In particular the second case has distinct cycle factors on a single 3-edge-connected cubic block, with singleton series classes.

Proof. Partition the six edges into the three opposite-edge pairs. Let Q_i be the weight of the square omitting pair i and let T_v be the weight of the triangle omitting vertex v. Each Q_i is a power of two >=4 and each T_v is 3 times a power of two. The sum of the Q_i equals twice the total edge weight, as does the sum of the T_v. Each Q_i is the sum of the weights of two of the three opposite pairs, so the Q_i satisfy strict triangle inequalities. By Fact A they are (m,M,M), m<=M. The total edge weight is M+m/2.

Each triangle has weight strictly smaller than M+m/2 <= 3M/2, by positivity of the omitted edges. Therefore each T_v <= 3M/4 (the next available value is 3M/2). If m=M, the sum of the four T_v is 3M and each is exactly 3M/4. For any edge e in pair i, its two incident triangles T_u,T_v obey

    T_u+T_v = 2w(e)+Q_i.                 (1)

This identity holds because the triangles share e, and their other four edges form the square omitting the opposite pair. Thus w(e)=M/4 uniformly, a power of two.

Now m<M. Each triangle contains one edge from each opposite pair, hence contains edges from the two pairs whose omitted squares have weight M. Applying (1) on one such edge and using positivity and the upper bound on the other triangle gives T_v>M/4 for every v. The only possible triangle weights are 3M/8 and 3M/4. Let r be the number at 3M/4. The sum identity gives

    (3/2)M + (3/8)r M = 2M+m,
    r = (4+8m/M)/3.

Since 0<m/M<=1/2 and r is an integer, r=2 and m=M/4. The two smaller triangles share an edge from the pair omitting the square m: their sum 3M/4 is too small to satisfy (1) on any other edge. The two larger triangles share its opposite edge. Equation (1) now gives their weights M/4 and 5M/8, respectively. Each of the other four edges joins one small and one large triangle in (1), and has weight M/16. Set t=M/16. It is a positive integer by the four small edges and hence an integer power of two. Conversely the exceptional family has triangle weights (6t,6t,12t,12t) and square weights (4t,16t,16t), which meet the strong condition. This also verifies the uniform family. QED.

At t=1 a topological expansion of K4 with these weights has 16 vertices and 18 edges, and exact simple cycle length multiset (4,6,6,12,12,16,16). Its degree-two vertices make it a transfer control, not an Erdős counterexample. It falsifies the conjectured all-cycle fixed-factor rigidity even under simplicity, minimum degree three of the quotient, cubicity, and 3-edge-connectivity.

## 3. Corollary: complete graphs K_n, n>=5, are rigid

Every positive integer weighting of K_n satisfying the strong condition is uniform dyadic. Each K4 restriction has Theorem A's classification. Suppose an exceptional K4 has vertices a,b,c,d with ab=10t, cd=4t and all four other weights t. For any fifth vertex e, the K4 on a,b,c,e contains triangle abc with weights 10t,t,t. It cannot be uniform; the exceptional classification forces its base weight t and forces ce=4t, ae=be=t. Likewise the K4 on a,b,d,e forces de=4t. But a,c,d,e then has three edges of weight t and three of weight 4t, impossible in either K4 classification. So every K4 is uniform. Any two edges of K_n occur in one K4, hence all weights coincide, and are dyadic. QED.

## 4. Theorem B: K3,3 is rigid, at all scales

The strong condition on K3,3 forces all nine weights to equal one integer power of two.

Proof. Regard weights as a 3 by 3 positive matrix W, indexing the two parts. Let E be the sum of all entries of W. Let R_ij be the weight of the rectangle omitting row i and column j. All R_ij are powers of two >=4. Let H_pi be the weight of the Hamiltonian cycle complementary to the permutation matching pi; H_pi=E-sum_i W_i,pi(i), and each H_pi is 6 times a power of two. Every row or column of R consists of pair sums of three positive numbers, so satisfies strict triangle inequalities. The same is true of the three H_pi for even permutations, and of the three for odd permutations: in each parity class the three matchings partition all nine edges, so the three complementary cycles are pair sums of positive matching weights. Moreover both parity triples sum to 2E.

By Fact A and uniqueness of the sum x+2y, the two parity triples have identical multisets, of form (6a,6b,6b) with a<=b dyadic.

Case a=b. All permutation matching sums of W agree. Subtract the equalities for two permutations that exchange assignments of any pair of rows in any two columns. All 2 by 2 alternating sums vanish, so W_ij=u_i+v_j (e.g. choose u_i=W_i0, v_j=W_0j-W_00). Therefore R also has additive form r_i+c_j. If two columns differ, the nonzero difference is identical in every row. Fact B forces the entries of those two columns to be constant down the rows, hence all row offsets are equal. All rows of R are then identical. If no columns differ, every column is identical instead. In either case R is three repetitions of a triple (x,y,y), up to permutation, by Fact A. Its total sum is S=4E=36a. Thus x+2y=12a=3*(4a), forcing x=y=4a by uniqueness. R is constant; the relation R=(J-I)W(J-I), with J the all-ones 3 by 3 matrix and I the identity, is invertible because (J-I)^(-1)=J/2-I. Hence W is constant a. This settles the uniform case.

Case a<b. The unique low H in each parity corresponds to matchings of opposite parity, sharing exactly one edge (two permutations differing by a transposition agree in one row). Relabel so this shared edge is (0,0). These are exactly the two matchings using that edge. Put D=6(b-a)>0. The low-H matching sums are larger than the other matching sums by D. Subtract D from W_00. All six matching sums now agree, hence the resulting matrix is additive by the same alternating-sum argument. In particular W has additive form plus D at (0,0), and R has the form

    R_ij = r_i + c_j + D * [i!=0 and j!=0].

We show columns 1 and 2 of R agree. Otherwise their difference is a nonzero constant over all rows. Fact B makes both of those columns constant down the rows. This forces r_1=r_2=r_0-D, so column 0 has the form (x,x-D,x-D). Its unique largest power contradicts Fact A. Thus columns 1 and 2 agree. Applying the identical argument with rows and columns exchanged shows that rows 1 and 2 agree too.

Write

    R = [ x y y
          z t t
          z t t ].

By Fact A on its rows and columns, x<=y,z<=t and x<=z,y<=t. All four numbers are powers of two. Also t-y-z+x=D>0.

For any permutation pi, the sum of R on its matching equals E plus the corresponding matching weight of W (each W entry appears once, plus once more if it is on that matching). Therefore H_pi=S/2-sum_i R_i,pi(i) with S=4E. A matching avoiding (0,0) selects y,z,t. Its H value is high, 6b, and

    6b = (x+2y+2z+4t)/2 - (y+z+t) = x/2+t.

Since t>=x and x,t are powers of two, x/2 and t are distinct binary bits. Their sum can be 6b only if those bits are adjacent, as 6b=2b+4b. This requires t=x. The inequalities force y=z=x as well, contradicting D>0. Thus the nonuniform case is impossible. QED.

The same rigidity follows on every complete bipartite K_{m,n} with m,n>=3, since any two edges are contained in a K3,3. Uniform weights there satisfy the strong condition. This gives a higher-degree family for which variable all-cycle scaling offers no extra freedom over uniform scaling.

## 5. The exact needed weaker condition is different

A K3,3 can satisfy dyadic-cycle-only scaling nonuniformly. Give one edge weight 5 and the other eight weight 1. Its only dyadic unweighted cycles are squares; those containing the special edge weigh 8 and the rest weigh 4. Its Hamiltonian cycles have weight 6 or 10, so it fails the strong condition. This confirms that Theorem B cannot be used to exclude arbitrary nonuniform dyadic lifting on bipartite quotients. For K4 the weaker condition simply requires the three square sums to be powers of two, equivalently the three opposite-pair totals to be (m/2,m/2,M-m/2) in some order, with m<=M powers of two >=4. Indeed the square sums are (m,M,M) by Fact A, and conversely the stated totals give those sums. Individual positive integer weights splitting each pair sum are unrestricted. The strong theorem is deliberately about all cycles only.

The remaining global obstruction is to find a smaller compatible minimum-degree-three model with the weaker cycle-dependent property, or another valid descent. A local classification of weights on a preselected quotient is not a proof that such a quotient exists. Packet 067's unequal-arm fragment still has degree-two ports, and its full suppression gives parallel pairs with total weights 5 or 7 (packet 094); nothing here claims that those pairs can be removed or that the mixed-degree case has been solved.

## 6. Reproducible finite verification

Run from repository root:

    python3 -I research/independent095/verify.py

Standard library only. The K4 check enumerates all ordered square weights in powers of two from 4 through 1024 and all possible triangle weights below total edge weight, tests their sum identity, reconstructs the six edges using (1), and recomputes the actual seven cycle sums. It found 315 sum-consistent profiles, 9 uniform positive integral weightings, and 42 exceptional positive integral weightings (labeled, across seven scales); no other solutions.

The K3,3 check enumerates every rectangle matrix of powers from 4 through 256 with minimum exactly 4 and with each row and column satisfying Fact A. The normalization by the minimum rectangle is valid: scaling it to 4 makes all R entries divisible by 4 and inversion yields integral W; positive W implies any dyadic cycle ratio is at least one. It checks 6364 row/column profiles, finds 2440 with positive reconstructed weights, and explicitly recomputes all nine rectangle and six Hamiltonian weights. Exactly one satisfies the strong condition, the all-ones matrix. These are bounded checks, not a replacement for the unlimited proofs above. No general graph enumeration or new Lean compile is claimed. Local executed verifier Git blob 54d1d3b2c5e956870b4dd7a218782a470a602655, SHA256 312e6e1d8d8557e7270d68f249d05dfa451b69f07cdd94f04deee2b7d9e6dfb1.

## Astra and branch policy

Freshly checked exact run 49378627091: all three jobs failed; filtered sanitized logs confirm terminal failed / credit_balance_exhausted / zero visible output. Three artifacts listed, all unexpired. No additional paid request, Codex delegation, secret access, permission change, or main merge. The research remains open.
