# Packet 068 extension: five-layer completion bound 302

16 December 2026 (Atlantic). Written counting argument and independent finite certificate; not a Lean theorem or full solution.

## Theorem

Let F be the exact 46-vertex unequal-arm (2,2,2,4) fragment of packet 067, with the labeling of packet 068. Every finite simple cubic graph G containing F and avoiding all simple power-of-two cycles has at least **302 vertices** (previous bound 244, draft PR 52).

Source HEADs checked: odd-descent 666770811c5f20e715207462d431ccf3a34af565; cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; packet 067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; packet 068 07b9c6d155b161e4079aee3a614175f74f1451d4; PR 51 64db3cbc1b6c9165153b6ab1b41c7e770fbf115b; PR 52 5611cf15cd5ab5de3e79f10a581aea4b227ebb70 (base). Earlier packets 048–061 were not comprehensively reaudited or rebuilt. This result does not rely on their broader reductions.

## 1. Boundary spectrum and prior layer structure

The standalone script reconstructs F from eight cycles and ten links, checks no dyadic cycle, and enumerates every simple port-to-port path length. An exterior path of length l between distinct ports is impossible if an interior path has length 2^k-l: their union is a simple cycle. Exactly 3236 nontrivial pair/length profiles through length 10 are checked (existing edges excluded at length 1). Only these survive:

* (32,43,2), (42,45,3), (10,11,4);
* (16,17,9), (17,18,9), (26,27,9), (27,28,9);
* (16,18,10), (26,28,10).

For short exceptions use x,y,z as in PR52, respectively. Independently checking all eight disjoint short-path subsets gives x+y<=1 and x+z<=1.

Write A,B,C,D,E for the exterior distance layers 1 through 5. F is induced and its 26 ports each have exactly one exterior edge. The PR52 counting proof gives

    |A|=26-x, |B|=52-3x-2y-z.

For clarity the needed grouping follows directly from the exclusions: B has a unique A parent except the possible double B corresponding to z; B-B edges can only join siblings with the same unique A parent (otherwise a forbidden length-five path). C has a unique B parent (two B parents sharing A give a square; otherwise they give a forbidden length-six path). Assign C to its A group, or to the separate double-B group. C-C edges between distinct groups yield length seven, and D with C parents from distinct groups yields length eight. Both are forbidden. Assign each D the common group of its C parents. The path constructions use separate distance layers and distinct parents; if one group is the double-B group choose its A parent distinct from the other group's A parent. Every A parent has at least one port. Hence the paths use distinct ports and are simple. There are x+2y+2z A groups with one exclusive B child, 26-2x-2y-2z with two, and z double-B groups.

## 2. Fifth-layer separation

If D vertices from different groups are adjacent, choose their C, B and A ancestors as above. Concatenating the two length-four paths from ports and the D-D edge yields a simple exterior path of length nine. If an E vertex has D neighbors from different groups, the analogous path has length ten. The two exterior chains are disjoint: their A ancestors are chosen distinct, their B and C vertices belong to distinct groups, and their D vertices are distinct.

The six ports S={16,17,18,26,27,28} are the only possible endpoints of these length-nine and ten exceptions. None belongs to a short exception. They therefore correspond to six distinct ordinary A groups, each with two exclusive B children. Call these six groups exceptional. All other groups are isolated with respect to D-D edges and E sharing: neither an ordinary nonexceptional A parent nor either double-B parent has a port in S. Each E neighbor of a nonexceptional group's D vertices has all D parents in that group. Consequently C,D,E contributions of nonexceptional groups are pairwise disjoint and also disjoint from C,D of exceptional groups. We do not assume the E sets of exceptional groups are disjoint; we ignore them entirely.

## 3. Exhaustive local minimum counts

For each group the following lower bounds apply:

| Type | Nonexceptional C+D+E | Exceptional C+D |
| --- | ---: | ---: |
| One exclusive B child | 7 | not needed |
| Two B children linked by B-B edge | 8 | 5 |
| Two B children without B-B edge | 10 | 6 |
| Double B group | 5 | not needed |

The exact local models use the root A (two distinct A roots for double B), the B children and their C children. Each C has exactly one B parent. The number of C children is respectively 2,2,4,1 for the four listed types, by cubic degree and the B-B restriction. C-C edges are internal to the group and all remaining C degree must be supplied by D neighbors. Each D has at least one C neighbor and at most three; every possible incidence matrix is represented by a nondecreasing list of nonempty subsets of C of size at most three. Repeated identical neighborhoods are allowed. The enumeration runs over every C-C edge subset, then every such D list with the required C degree sums. D counts are capped at target minus C minus one, because a violation must have total below target.

For C+D-only bounds, a surviving local graph below target would falsify the certificate. For C+D+E bounds, enumerate all D-D edge subsets consistent with degree at most three, discarding only branches already containing a dyadic cycle. Every remaining D stub must go to an E vertex because no cross-group D-D edge is possible and all C neighbors have already been accounted for. Enumerate E neighborhoods by the same ordered-multiset construction with D as the universe, using the remaining D degree sums and the target size budget. E-E edges and later layers are omitted; this relaxes the host constraints and cannot create a false rejection. Exact DFS tests for simple cycles of any dyadic length, rooting at the least vertex. The only size pruning uses ceil(remaining stubs/3), a necessary lower bound. Local root degrees need not be saturated: unused root links are deliberately omitted, preserving subgraph containment.

The verifier rejects every below-threshold pattern in all six tests. Counts (C-D candidates, D-D recursion states, completed E lists) are:

    single 7:       5, 27, 1
    doubleB 5:      1, 2, 1
    linked 8:       5, 14, 7
    unlinked 10:  429, 203, 28
    linked CD 5:    3, 0, 0
    unlinked CD 6: 15, 0, 0

These are enumeration-stage counts, not counts of nonisomorphic cubic graphs. The checks certify exclusions, not realizability of the minima in a full host. In exploratory local tests, attempts to raise the single, linked and unlinked C+D+E bounds by one produced dyadic-free local subgraphs, so a stronger threshold needs additional information.

## 4. Counting

All six exceptional A groups have two B children, and each contributes at least five C+D vertices. The remaining ordinary two-child groups contribute at least eight C+D+E vertices (using eight even for the unlinked type). Thus

    |C|+|D|+|E| >= 7(x+2y+2z) + 8(20-2x-2y-2z) + 30 + 5z
                 = 190-9x-2y+3z.

Adding F, A and B gives

    |V(G)| >= 314-13x-4y+2z.

For the five compatible flag triples this is at least 301, attained in the arithmetic relaxation by x=1,y=z=0. A finite cubic graph has even order by the handshake lemma, so |V(G)|>=302. QED.

## Replay and limitations

Run python3 -I research/unequal_five_layer/verify.py. Standard library only. Local replay passed; Git blob of executed source 14cf0fae7ed1e49bf6b4dc823ff651c81d253b05, independently matched to uploaded source. The prior bound 244 is improved by 58 vertices. The proof is specific to F and cubic saturation, does not assume globally minimum order, and neither implies that F occurs in all counterexamples nor proves any unrestricted higher-degree reduction. The other restricted bound 120 is unchanged. No Lean compilation or external review; no merge.

I selected exact fifth-layer local completions rather than pursuing a quotient-cycle extension. Next: count the two exceptional three-port clusters jointly, use the stronger unlinked bound and examine length 11–13 exclusions for sixth-layer separation, with genuine path compatibility rather than independent endpoint tests.

Astra workflow 49378627091 rechecked: three completed failed jobs, three listed unexpired artifacts. Previously verified credit_balance_exhausted remains unresolved; diagnostic contents were not reread. No paid call, no Codex Cloud, no secret access, no changes to workflow permissions. Public problem catalogue https://www.erdosproblems.com/64 still lists the conjecture open.
