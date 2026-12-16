# Packet 068 extension: detour obstruction and cubic completion bound 418

16 December 2026. Written proof with exact finite certificates; not Lean-certified or independently peer reviewed.

## Statement and dependencies

Let H be the specific 46-vertex unequal-arm fragment of packet 067, with the labeling of packet 068. Every finite simple cubic dyadic-free graph G containing H has at least **418 vertices**.

Source heads checked: odd-descent 666770811c5f20e715207462d431ccf3a34af565; cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; packet 067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; packet 068 07b9c6d155b161e4079aee3a614175f74f1451d4; PR54 (base) 37f165ccdde8d94390ba575b4738eff8f18e1751. PR17 and PR18 diffs and PR54 proof were read. This extends PR54, relying on its grouping, local six-layer minima, and short-path compatibility constraints. Earlier Lean modules and PR54's full recursive search were not rebuilt.

Use the PR54 notation A,B,C,D,E,J for exterior distance layers 1..6 and x,y,z for the existence of the permitted short paths (32,43,2), (42,45,3), (10,11,4) respectively (last entry is length). The earlier compatibility conditions are x+y<=1 and x+z<=1. Each of the six exceptional roots 16,17,18,26,27,28 has one A and two exclusive B children; they have no short exceptions. The B children are either adjacent ("linked") or not ("unlinked"). Each C has a unique B parent, C-C edges cannot cross groups, and D parents cannot belong to different groups. The earlier calculation counts only 5 C+D vertices for each of these six groups, discarding all E,J vertices there. Its total bound before even-order rounding is 394-18x-6y+3z.

## 1. Cross-group contacts require detour-free endpoints

Within the two exceptional triples, the only possible cross-group D-D edges connect consecutive roots (16,17), (17,18), (26,27), (27,28): a descending geodesic from each D endpoint to its port gives an exterior path of length 9. The only possible E vertices with D parents from different groups connect extreme roots (16,18), (26,28), with exterior path length 10. All other profiles of lengths 9 through 13 are forbidden by the exact boundary spectrum. Additionally, for each permitted length l in {9,10}, increasing that same pair's exterior length by any of 1,2,3,4 is forbidden. This last assertion includes length 14 for the two extreme pairs. The new verifier independently enumerates the internal port path spectra and checks these assertions.

Consider one endpoint D vertex v of such a contact, in group rooted at p. Retain the local subgraph on p,A,B,C,D, omitting D-D edges. If a simple p-v path in this subgraph has length d in {5,6,7,8}, concatenate it with the cross D-D edge and an opposite geodesic of length 4 (total d+5), or with the two edges through the shared E and the opposite geodesic (total d+6). In each case the interiors of the two group paths are disjoint: the A,B,C,D vertices of distinct exceptional groups are disjoint, the ports are distinct, and E lies outside the two local subgraphs. The resulting path is simple and forbidden by the exact boundary spectrum. Therefore v must have no local p-v simple path of length 5,6,7,8, and degree at most 2 in the retained local subgraph (one incident edge is needed for the contact).

In a linked group, every v in D has a geodesic p,A,B,C,v of length 4. Inserting the other B child between A and the first B gives an actual simple path of length 5 using the B-B edge. Thus **no linked group can have any cross-group D-D edge or shared E vertex**.

## 2. Exact local certificate for unlinked groups

For an unlinked group retain p, one A, its two B children, their four distinct C children, all D children of C, and all C-C and C-D edges. Ignore D-D edges. All C vertices must have degree three in this subgraph. Enumerate C-C edges subject to degree bounds and no dyadic cycle, then every multiset of nonempty C-neighborhoods of D vertices of size at most three, exhausting all C deficits. Ordering the D vertices by neighborhood removes only relabelings. A cap on C+D is the only size restriction; incidence pruning uses ceil(remaining stubs/3). Every actual smaller local graph is covered. Enumerate simple paths and cycles directly by visited-mask DFS.

The surviving state counts by C+D size 6,7,8,9,10 are 8,12,23,24,10 respectively; no state below 6. Of these, none with C+D below 10 has an unsaturated D vertex lacking all four forbidden detour lengths. Two states at size 10 do have such a vertex (negative controls only, not certified host completions). Thus any cross-active unlinked group has **C+D>=10**.

An inactive group (no cross D-D edge or shared E) is individually isolated through layer six, even inside its exceptional triple. Indeed each of its E vertices has D parents only in the group. If an E-E edge reaches a different group, choose a descending chain from the other E to a different root; the disjoint chains give a forbidden length-11 path. If a J vertex has E parents in the inactive group and another group, the same argument gives length 12. These arguments use distinct A,B,C,D vertices and distinct E endpoints; the other E may be shared by two other groups, but any descending chain to a different root suffices. For contacts with ordinary groups outside the triple, PR54 already gives cluster isolation. Hence the PR54 individual six-layer certificates apply: linked inactive groups contribute at least 12, unlinked inactive groups at least 13. For every active group count only its own C+D>=10, not any possibly shared E,J. The disjoint inactive contributions and the active C+D contributions imply that the six exceptional groups contribute at least 60, replacing the previous 30.

## 3. Short-path incompatibility eliminates all triple sharing in two cases

The new verifier adds each of the six individually permitted length-9/10 paths to H, together with either the length-2 x path or length-4 z path, with distinct new vertices for each path. All twelve resulting graphs have an explicit simple 32-cycle, checked for adjacency and distinctness.

In the actual cubic host, the length-2 x path uses one A belonging only to ports 32,43. The length-4 z path uses A vertices rooted at 10 and 11 and their common B. A cross-group geodesic of length 9 or 10 within either exceptional triple uses only its own A,B,C,D vertices, plus a possible shared E. These interiors are therefore disjoint from either short path by the inherited grouping and layer assignments. The union is exactly a subgraph of the type tested, irrespective of extra edges. Thus x=1 or z=1 excludes every cross-group D-D edge and shared E in either triple. All six groups become inactive and each contributes at least 12 through layer six, giving at least 72 instead of 30.

## 4. New order bound

Replace the old 30 by 60 in the general bound, or by 72 when x or z is present. For compatible x,y,z,
    |V(G)| >= 394-18x-6y+3z + (42 if x or z else 30).
The even-rounded bounds for (0,0,0),(0,0,1),(0,1,0),(0,1,1),(1,0,0) are 424,440,418,434,418. Cubic graphs have even order. Hence |V(G)|>=418. QED, conditional on the inherited PR54 lemmas and finite certificates.

## Replay and limitations

Run python3 -I research/unequal_cross_418/verify.py (standard library). Local execution passed; uploaded verifier blob e5e67a4206dbc52f1ef001da61a6b951959fdbc0 matches the executed source. The local state counts are not graph isomorphism counts. No universal fragment occurrence or higher-degree reduction is proved. This does not improve the separate 120-vertex conditional partition result. No Lean proof, external review, or merge. Chose to strengthen six-layer compatibility instead of assuming that independent longer paths could be concatenated. Next: the size-10 active local states and simultaneous cross contacts; the x=1 case is also a bottleneck at 418.

Astra run 49378627091: all three jobs completed with failure; three artifacts listed and unexpired. Prior credit_balance_exhausted remains unresolved; artifact contents not reread this iteration. No paid requests, no Codex Cloud, no secret access, no workflow or branch protection changes. Public conjecture remains open: https://www.erdosproblems.com/64.
