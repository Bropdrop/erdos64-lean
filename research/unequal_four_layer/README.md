# Packet 068 extension: four-layer cubic completion bound 244

15 December 2026 (Atlantic). Restricted theorem, written counting argument and standalone exhaustive finite certificate. No Lean formalization, external review, or complete solution claimed.

## Statement and provenance

Let F be exactly the 46-vertex unequal-arm (2,2,2,4) fragment of [packet 067](https://github.com/Bropdrop/erdos64-lean/pull/17), as labeled in [packet 068](https://github.com/Bropdrop/erdos64-lean/pull/18). Every finite simple cubic graph G containing F as a subgraph and avoiding every power-of-two simple cycle has at least **244 vertices**. This improves the previous necessary bound 118 for this specific fragment, not the separate pentagon/theta spanning-partition bound 120.

Fresh source HEADs: odd-descent 666770811c5f20e715207462d431ccf3a34af565; cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; packet 067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; packet 068 07b9c6d155b161e4079aee3a614175f74f1451d4 (base of this branch); latest residual-ring PR51 64db3cbc1b6c9165153b6ab1b41c7e770fbf115b. Earlier research 048–061 contains written structural reductions, finite certificates and separate Lean path/packing implications; no comprehensive fresh audit or Lean rebuild. This proof is independent of those structural reductions and of the PR51 bound.

## 1. Short paths and simultaneous exceptions

The script reconstructs F exactly, checks absence of dyadic cycles and enumerates every simple port-to-port path length by DFS. A path exterior to F of length l between distinct degree-two ports a,b is forbidden if the sum of l and some such interior path length is dyadic, because the paths have disjoint interiors. Among 2,586 port/path profiles of lengths 1–8 (excluding existing edges for l=1), the only allowed ones are (32,43,2), (42,45,3), (10,11,4). All paths of lengths 5–8 are forbidden. The calculation is independent of the earlier verifier.

Define layers A,B,C,D to be vertices of G at distance exactly 1,2,3,4 from V(F), respectively. Cubic saturation and the length-one exclusion make F induced. Each of its 26 ports has exactly one neighbor in A, and no other F vertex has one.

Let x indicate the sharing of an A vertex by ports 32 and 43. Let y indicate the A-A edge between the neighbors of ports 42 and 45. Let z indicate the sharing of a B vertex by the A neighbors of ports 10 and 11. These are binary variables: length-two and length-three exclusions give at most one such sharing and edge; length-four exclusion gives at most one double B, since two B vertices sharing both A neighbors would form a square. No A vertex has three F neighbors and no B vertex has three A neighbors. The three exceptions have disjoint terminal pairs; their actual exterior interiors are pairwise disjoint by the layer definitions and the exclusions just proved (the sole shared A belongs to 32,43).

The script adds all eight subsets of these three disjoint exterior paths to F and searches every simple cycle, rooting at its least vertex. Five subsets are dyadic-free; every subset containing x together with y or z contains a 32-cycle. In particular x+y <= 1 and x+z <= 1. The script prints explicit cycle witnesses. This is a genuine compatibility constraint missed by treating the single-path exceptions independently. The five surviving augmented fragments are not cubic counterexamples.

## 2. Layers A and B

Write e(A,B) for their edge count. By degree counting,

    |A| = 26-x,
    e(A,B) = 3|A|-26-2y = 52-3x-2y,
    |B| = 52-3x-2y-z.

All B vertices have a unique A parent except for the possible double B. Each ordinary A vertex has two B neighbors, except the shared A and the two ends of the possible A-A edge, which have one each. If z=1, each of the A neighbors of 10 and 11 has two B neighbors, one of which is the double B.

An edge between distinct B vertices yields a forbidden exterior path of length five whenever their A parents can be chosen distinct: concatenate a port, its A neighbor, the two B vertices, another A and its port. Thus B-B edges occur only between two B vertices with the same unique A parent. The double B cannot participate.

## 3. Partition layers C and D into independent groups

Every C vertex has exactly one B parent. If it had two B parents, either those B vertices share an A parent, giving a square, or choosing distinct A parents gives an exterior path of length six. The port endpoints are distinct in the latter case because each port has only one A neighbor.

Assign every C to the group of the unique A parent of its B parent, or to one separate double-B group if its B parent has two A parents. A C-C edge between different groups would give a forbidden exterior path of length seven: the B parents are distinct and we can choose distinct A parents. A D vertex adjacent to C vertices in different groups would similarly yield an exterior path of length eight. Hence D vertices have a unique group as well. These paths use different layers and distinct parents, so they are simple, with every interior vertex outside F. There is no assumption that two arbitrary paths sharing a group are compatible.

Every A has either one or two exclusive B children (that is, B vertices whose A parent is unique). Exactly x+2y+2z A vertices have one exclusive child; the remaining 26-2x-2y-2z have two. The possible double B contributes one additional B vertex, in its own group.

## 4. Minimum C+D counts for each group

* One exclusive B child: it has exactly two C children (it has no B-B edge). They cannot share a D neighbor, since they have the same B parent and would form a square. Each C has at most one internal C neighbor and needs at least one D neighbor. Thus C+D >= 4.
* Two exclusive B children, with a B-B edge: each has exactly one C child. Those C children cannot be adjacent (the B-B edge would complete a square). Each has two D neighbors, with at most one common D neighbor (two would form a square). Thus C+D >= 2+3=5.
* Two exclusive B children, without a B-B edge: each has two C children, all four distinct. If there were no D vertex in this group, all four C vertices would have degree two in the simple induced C graph. That graph would be a 4-cycle, forbidden. Thus C+D >= 4+1=5. No claim of tightness.
* Double B group: the double B has exactly one C child, which cannot have a C neighbor and therefore has two distinct D neighbors. Thus C+D >= 3.

These counts are additive because the groups in each layer are disjoint. In particular

    |C|+|D| >= 4(x+2y+2z)+5(26-2x-2y-2z)+3z
              = 130-6x-2y+z.

The five disjoint layers including F give

    |V(G)| >= 46 + (26-x) + (52-3x-2y-z) + (130-6x-2y+z)
             = 254-10x-4y.

The simultaneous-path certificate gives x+y <= 1, so the right side is at least 244. QED.

Note: the verifier checks the deliberately weaker arithmetic bound 254-10x-4y-z with cubic parity rounding; its minimum over the feasible subsets is also 244. The stronger written cancellation of z is exact, and avoids needing parity. The mathematical count does not rely on the weaker script formula.

## 5. Replay and remaining work

Run python3 -I research/unequal_four_layer/verify.py. Standard library only. Local execution passed all 2,586 finite path tests and all eight augmented fragments; the three rejected combinations print 32-cycle witnesses. Executed script Git blob 7e7d2d0fb2c2101c3dc055baf5ff1fb1630401f6. The exact finite certificate and written layer proof are different evidence types. No Lean build or independent review of this theorem yet.

This iteration returned to the packet 068 unequal-arm obstruction rather than extending the latest residual-square argument. A cubic completion of F is not proved impossible; the argument counts only four distance layers and cannot directly apply to higher-degree hosts, since the F saturation and exact layer degrees fail. The next target is using the surviving length-nine and ten contacts and additional local port constraints to extend the layer argument or obtain a forced dyadic cycle. The full conjecture and universal fragment occurrence remain unresolved. No merge.

Astra run 49378627091 was rechecked: all three jobs completed in failure and three unexpired artifacts were listed. The previously verified credit_balance_exhausted / zero visible output diagnosis was not reread from logs in this iteration. No paid call, Codex Cloud usage, secret access, or workflow permission change. Public catalogue https://www.erdosproblems.com/64 continues to list the problem open.
