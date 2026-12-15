# Packet 080 — exact rooted short-distance packing

14 December 2026. Written reduction and exhaustive finite certificate; not Lean-formalized or externally reviewed. No full solution claimed.

## Provenance

Starting revisions checked through GitHub:
- odd-descent: 666770811c5f20e715207462d431ccf3a34af565
- cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
- short-arms-067: 3ff9d11db2ad718d61d22459b0fcbde7b86aae83
- packet 079 (base): 409f25c92c6480940a5aa114d6a11461c0d5fcde

The earlier Lean results are separate from the written structural results. This verifier reconstructs F and the port spectra independently of packets 068–079. Its triple counts reproduce packet 079, and the extension to four or more targets is new relative to that packet. It does not require the forced-overlap metric closure or earlier order bounds.

## Theorem

Let F be the labeled 46-vertex unequal-arm graph of packet 067, as reconstructed in build(). In a cubic graph G containing F as a subgraph and avoiding all simple power-of-two cycles of length at least 4, let H be the exterior graph retaining the ports and deleting the F edges (isolated saturated vertices may be deleted). For every port a, at most FOUR other ports have H-distance at most 16 from a.

More generally, let H be a simple exterior graph of arbitrary maximum degree, meeting F only at its degree-two ports, all of which are leaves in H whenever incident with H. If F union H has no dyadic simple cycle, at most FIVE other ports can have H-distance at most 16 from any one port. These conclusions require the stated leaf and disjoint-interior hypotheses, not simply minimum degree three. The second theorem does not assume cubicity or bound the exterior order.

Both numerical bounds are sharp for the LOCAL model F plus selected exterior geodesics. They are not established to be sharp for minimum-degree-three completions.

## Exact reduction, any number of targets

The checker enumerates all simple paths from each port in F, keeping their exact lengths, without a cutoff. It also enumerates F's simple cycles to verify dyadic-freeness. F has 26 ports. Every possible extra edge between nonadjacent ports closes an internal path into a dyadic cycle (checked exhaustively). In a cubic completion other F vertices are saturated, so F is induced. Each port has precisely one exterior edge; thus every selected port is an exterior leaf.

A distance l between distinct ports a,b in H must be at least 2. If l+s is dyadic for any internal simple a-b path of length s, concatenation with the exterior shortest path gives a genuine simple cycle. Therefore the individual distance specification is excluded. In [2,16] there are precisely 46 unordered permitted specifications, or 92 oriented specifications.

Assign edge weights 1+epsilon_e where the positive epsilon_e are distinct finite binary fractions summing to less than 1. Unweighted shortest lengths are preserved, and two distinct simple paths with the same endpoints have different total perturbations: their edge sets differ, and finite binary subset sums are unique. Consequently each pair has a unique chosen shortest path, all of whose subpaths are uniquely shortest. For any fixed root a, the paths to any finite set of distinct target leaves form a tree. In detail, two rooted paths have a common initial segment and cannot meet again after diverging. Hence any new rooted path intersects the previous union in one initial segment, and then has a fresh suffix. The union meets F only at the selected leaves. This is an actual subgraph, not a minor or an approximate routing.

Suppose the current tree is T and the new target b must have distance l from a. Its attachment vertex x is internal in T (terminals are leaves). If x has depth d from a, require d<l and attach a fresh path of exactly l-d edges. For cubic graphs require deg_T(x)<3; for an unrestricted exterior no such restriction is needed. Enumerating all eligible x covers every possible rooted union up to relabeling fresh interior vertices, by induction from the single root-to-target path. Conversely each constructed tree realizes the specified distances exactly when it is the whole exterior. Other ambient paths are immaterial to necessity.

## Exact incremental cycle test

Assume F union T is dyadic-free. Every new cycle after attaching b must traverse the new path (its new internal vertices have degree two in this union). Since the exterior is a tree meeting F only at leaves, any simple cycle using exterior edges traverses a collection of vertex-disjoint leaf-to-leaf tree paths. One must run from b to some old leaf c. Its length is l-d plus dist_T(x,c).

Check all such single passages using the internal spectra. For a second passage between other old leaves p,q, the two exterior paths are disjoint exactly when the T-path x-to-c has no vertex in common with the T-path p-to-q. The exact joint test marks b and c visited, starts at c, explores F edges and permits exactly one jump p-to-q or q-to-p with no counted F edge. Closing at b after that jump records the internal edge count. The total simple cycle length adds the lengths of the two exterior passages. Distinctness of all original vertices and disjointness of the exterior passages ensure every tested sum corresponds to a simple cycle; every cycle using these two passages can be traversed in this way.

With at most five leaves there can be at most two exterior passages, so these tests are necessary and sufficient. With six or more leaves the checker additionally performs complete graph-level simple-cycle DFS on the expanded graph after the tests, with no length cutoff. This covers three or more passages without any disjointness approximation. Therefore induction retains exactly the dyadic-free rooted-tree possibilities.

Every root/target specification is tested, with distinct targets and one allowed distance per target. If a smaller subset has no possible tree, the larger specification is impossible. The maximum number of distinct candidate targets at one root is seven, so degree bound eight on these trees is equivalent to having no degree bound (an internal tree vertex of degree d separates at least d leaves).

## Results of actual local execution

Each row lists the total number of specifications, number surviving in the cubic model, and number surviving in the arbitrary-degree leaf model:
- 2 targets: 160, 151, 151.
- 3 targets: 156, 92, 110.
- 4 targets: 107, 9, 31.
- 5 targets: 46, 0, 2.
- 6 targets: 13, 0, 0.
- 7 targets: 2, 0, 0.

In the cubic four-target row, 83 are excluded by a smaller subset, 15 NEW exclusions pass every three-target restriction but have no compatible joint rooted tree, and 9 survive (13 tree profiles). All 46 five-target specifications already contain a forbidden four-target subset.

In the unrestricted-degree four-target row, 64 fail a smaller subset, 12 NEW exclusions fail despite passing all three-target tests, and 31 survive (77 tree profiles). For five targets 44 fail a smaller subset, and the remaining two survive with three profiles in total. All six-target specifications already fail a smaller subset.

For example, in the cubic model the simultaneous four distances from port 40 to ports 42,43,44,45 equal to 16,15,15,16 respectively are impossible although all four three-target restrictions are locally feasible. In the arbitrary-degree leaf model, distances from 45 to 38,40,42,43 all equal to 16 are impossible although all three-target restrictions are locally feasible.

For every surviving specification with at least four targets, one expanded witness was independently tested by full simple-cycle DFS and exact tree path lengths. There were 9 cubic and 33 unrestricted-degree witnesses (including the two five-target specifications). All checks passed. These are subgraphs with degree-two vertices, not counterexamples to the conjecture.

## Reproduction

    python3 -I research/independent080/verify_rooted4.py

Python standard library only. Locally executed blob: c508b77967f145806b0f6413330522306a9c360f. SHA256: de0b438fc0cd86036f2db3339850c63e2142b5c266f25934790844ff706c25ca. The connector confirmed the committed blob is identical. The verifier prints all counts and newly excluded four-target specifications.

## Remaining gap and resource status

The 16-distance cutoff is intentional: it is not a bound on ambient distance or graph order. The theorem does not force the presence of F in a general counterexample or force short exterior distances in its completion. The useful next step is to combine these rooted short-distance packing restrictions at distinct roots with disjoint neighborhood expansion or a new exact routing argument. No Lean run was performed (Lean/lake not installed locally), no historical priority or independent review is claimed. No merge or Codex use.

Astra workflow 49378627091 was rechecked: all three jobs completed with failure and three unexpired artifacts are listed. The previous credit_balance_exhausted diagnosis remains unresolved; no additional paid requests.
