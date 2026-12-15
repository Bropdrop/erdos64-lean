# Packet 085 — exact cut budget and order-16 core exclusion

15 December 2026. Written proofs and exhaustive finite search, not a Lean proof or resolution of the conjecture.

Provenance: freshly retrieved odd-descent HEAD 666770811c5f20e715207462d431ccf3a34af565 (reported Lean matching/packing results), cycle-factor-061 HEAD 0b5b63d86bc7df568f1b9e93ec646c266eedbe46 (conditional certificates), draft PR 17 HEAD 3ff9d11db2ad718d61d22459b0fcbde7b86aae83 (read full packet 067; finite equal-arm result and unequal-arm subcubic obstruction), draft PR 33 HEAD 5444d0fb9f4e10faf488eb42bcea6f1ea6a1bfd4 (read packet 084 and verifier). Earlier packets and Lean results were not independently rebuilt in this iteration.

## A. Exact primitive-cut budget on a weighted shore

Use packet 084's hypotheses and notation: S is an all-cubic four-edge-cut shore, both shores have at least three vertices, K is its connected simple cubic suppressed core, and x_e is the number of subdivision vertices on edge e, with sum x_e=4. Every subdivision vertex has one edge to the outside of S. For A a subset of the core vertices with at least two vertices, consider all U contained in S whose intersection with the core is precisely A. The exact minimum of the size of the ambient cut delta_G(U) over these U is

    |delta_K(A)| + sum_{e internal to A} min(x_e,2).

Proof: contribution from each expanded edge path is the number of membership transitions along that path plus the number of its subdivision vertices included in U. The endpoint memberships are fixed. For both endpoints outside A, the minimum is 0 (exclude every port). For opposite endpoint memberships, the minimum is 1 (exclude every port). For both endpoints in A, including every port costs x_e; excluding at least one port creates at least two transitions, and excluding every port costs 2 if x_e>0. If x_e=0 the cost is 0. Independent choices on distinct paths achieve the sum of these minima. The formula is valid even when A is the entire core.

Thus, under the primitive condition, the displayed expression must be at least 4 for every A with at least two vertices. Conversely these inequalities suffice to exclude cuts of size at most 3 with a nontrivial shore U contained in S: if U contains zero or one core vertex, its induced graph is a forest (every cycle in S projects to a simple cycle of the simple core); for |U|>=2, its cubic degree sum gives |delta_G(U)| >= |U|+2 >=4. For other U the formula applies. This is an exact criterion for cuts localized to S, not for cuts straddling both shores.

Consequences:
1. Apply A=V(K). Since the total budget is four, every x_e<=2. No path can have three consecutive subdivision vertices. Hence the truncated sum may be replaced by the usual sum on every internal edge.
2. If a core two-edge cut separates A and B, each of size at least two, each side contains at least two units on its internal edges. Consequently each side contains exactly two and there are no units on crossing edges.
3. If a core three-edge cut has two non-singleton shores, each side contains at least one internal unit.
4. If S is inclusion-minimal among four-edge shores with at least three vertices and complements of at least three vertices, there is no core two-edge cut (each of its shores has at least three vertices by cubic simplicity, and the lift would attain a strictly smaller four-edge shore). For a nontrivial three-edge cut in this core, each side must contain at least two internal units: otherwise the exact minimum produces a proper four-edge subshore of size at least three. Thus both sides contain exactly two and crossing edges have zero units. No assertion that every counterexample has a nontrivial four-edge cut is made.

The result is valid even for mixed-degree ambient graphs provided S is all-cubic and satisfies packet 084's primitive hypotheses.

## B. Exact compatible two-shore spectrum

For a matching four-edge cut, label the cut edges 0,1,2,3 and use the same labels at both shores. For each shore X let C_X be its simple internal cycle length set, P_X(i,j) its simple path length set for the corresponding distinct terminals, and Q_X(M) the total edge-length set for two vertex-disjoint paths realizing a perfect matching M of the four terminals. A path for P_X may use unselected terminals; only Q requires mutual vertex disjointness. For sets + means Minkowski sum.

The full cycle spectrum is exactly the union of C_S, C_T,
    {2}+P_S(i,j)+P_T(i,j) for all i<j,
and
    {4}+Q_S(M)+Q_T(N) for all distinct perfect matchings M,N.
Proof: any simple cycle crosses the cut an even number of times, at most four. Zero crossings is internal. Two gives one path on each shore, and four gives two vertex-disjoint paths on each shore. Contracting each path and the cut links yields the alternating matching union on the labels, connected exactly when the matchings differ. Conversely every listed length is realized by joining the chosen paths, since shores are disjoint and selected passages within each shore are disjoint. This is the separator analogue of packet 067's endpoint compatibility argument, not an unweighted contraction.

## C. Finite certificate extends packet 084 to core order 16

The prior brute-force iteration stopped at 14. The new search tests feasibility of every four-unit increment vector by branching on currently violated cycle constraints rather than looping over all four-tuples.

At a partial multiset of d increments, for each simple core cycle of length l let c be the current number of increments on its edges. Its forbidden counts are precisely t-l in [0,4] for t in {3,4,8,16,32}. If c is forbidden and no integer in [c+1,c+4-d] is allowed, no completion exists. Otherwise any valid extension must add at least one increment on that cycle, so branch on each of its edges. If no current violation and d<4, branch on every edge. If d=4, success is exactly absence of any violation. Sorting partial multisets and memoizing them loses no extension: the constraints depend only on the multiset. By induction on remaining budget, this searches all potential completions. Cycle enumeration uses least-vertex DFS and one of the two orientations. Core generation is the same row-normalized exhaustive generator as packet 084, whose coverage proof is inherited. The search deliberately does NOT require the stronger cut budget from A, so it excludes an enlarged family.

Actual local output (order, normalized cores, connected cores, number of full multisets covered, visited partial states, cores admitting a feasible vector):
    4 1 1 126 54 0
    6 3 3 1485 277 0
    8 25 24 32760 2740 0
    10 256 250 765000 36349 0
    12 3057 2999 17949015 531121 0
    14 42509 41856 444761856 8422224 0
    16 673939 665765 11684175750 145457775 0

The final row completed in 34.249 seconds locally. Earlier rows agree with packet 084's direct enumeration. Full multiset counts are combinatorial coverage, NOT individually visited assignments or distinct isomorphism classes. Total covered across all rows 12147685992. No feasible core of order at most 16. Thus every such four-edge shore has at least 22 vertices (even core order at least 18 plus four ports); in primitive cubic graphs both nontrivial shores must satisfy this bound, so their existence requires at least 44 vertices. This is conditional, not a universal lower bound. Order 18 was not attempted. No independent second order-16 implementation or external review yet.

Replay:
    g++ -O3 -std=c++17 research/independent085/verify_cut.cpp -o /tmp/cut085
    /tmp/cut085 4 16

Executed source Git blob 7cd1137eb863a4d81b8437a65c862157e5454bc6, SHA256 a0756839b8a0966a1e94337844b860a50d736f784a333d19bc7ceb9e8efb538a.

## Limits and next step

Use the exact cut-budget criterion to prune generation at higher core orders; investigate whether compatible passage spectra force a dyadic cycle across both shores, or whether minimal four-cut shores admit a smaller exact replacement. No unconditional descent is established. The earlier 558-vertex fragment bound is not changed. No Lean executable was available locally and historical Lean files were not rebuilt. Run 49378627091 still shows three completed failed jobs and three unexpired artifacts; the prior credit_balance_exhausted diagnostic is inherited, not reread from artifact contents. No paid requests, Codex usage, secret access or merge.
