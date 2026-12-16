# Packet 068 extension: six-layer cubic completion bound 376

16 December 2026. Written proof plus exhaustive finite certificate, not a Lean theorem or a solution of Erdős #64.

## Statement

Let H be the exact 46-vertex packet 067 unequal-arm (2,2,2,4) fragment with the packet 068 labeling. Every finite simple cubic graph G containing H as a subgraph and having no simple power-of-two cycle has at least **376 vertices**. This improves the 302 bound of PR 53.

Source heads retrieved: odd-descent 666770811c5f20e715207462d431ccf3a34af565; cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; packet 067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; packet 068 07b9c6d155b161e4079aee3a614175f74f1451d4; PR 53 42930d5d4e35a81b47735185b08f8a6f8928dcbf (base). Earlier packets 048–061 were not comprehensively audited or rebuilt.

## 1. Boundary certificate and inherited grouping

Reconstruct H and enumerate every simple path between the 26 degree-two ports. A length-l exterior path between distinct ports (interior outside H) is excluded whenever the internal spectrum contains 2^k-l for k>=2: the paths have disjoint interiors and form an actual simple cycle.

The exact surviving new-edge/path profiles through length 14 are:
- lengths 2,3,4 respectively (32,43), (42,45), (10,11);
- length 9: (16,17),(17,18),(26,27),(27,28);
- length 10: (16,18),(26,28);
- length 14: (16,17),(17,18),(21,22),(22,23),(26,27),(27,28),(31,32),(32,33),(36,37),(37,38),(42,43),(43,44),(44,45).
All other lengths 1–14 have no survivors (existing H edges are excluded at length 1). In particular 11,12,13 are forbidden. Length 14 is an obstruction to simply continuing layer isolation. For a single attached path the spectrum test is exact, since any new simple cycle traverses the entire new path.

Use x,y,z in {0,1} for existence of the three short paths, respectively. Their unions with H for all eight subsets are checked by exact simple-cycle DFS. They necessarily have disjoint interiors whenever they coexist: the length-two path has one layer-one vertex with two ports and cannot be a layer-one vertex of either other path, which would require a second shared-port pair; the length-three path uses two layer-one vertices belonging to different ports and the length-four path uses two other layer-one vertices and one layer-two vertex. The result is x+y<=1 and x+z<=1.

Let A,B,C,D,E,J be distance layers 1 through 6 from H. No new H edges are possible, so every port has exactly one outside edge. The unique allowed shared A pair is x. The only possible A-A edge is y; the only possible common B child of different A vertices is z (the two A parents cannot be adjacent since that makes the wrong short path or a forbidden cycle). By cubic degree:
    |A|=26-x, |B|=52-3x-2y-z.
Each A has one or two exclusive B children, with x+2y+2z one-child A groups and 26-2x-2y-2z two-child A groups. If z=1 the common B has its own group with two A ancestors. B-B edges can only link siblings with the same A parent, by the length-five exclusion; the common B cannot participate (choose its other A parent to form a length-five path). Each C has exactly one B parent: otherwise parents with a shared A form a square, and parents with distinct A ancestors give a forbidden length-six path. C-C edges cannot cross groups, by the length-seven exclusion; a D cannot have C parents in distinct groups, by the length-eight exclusion. These statements reproduce the grouping in PR 53. Whenever a chain from the common B group needs an A ancestor different from another group's A ancestor, use its other A ancestor. No two distinct ordinary groups share an A. Thus the concatenated paths are simple and have distinct ports.

## 2. Sixth-layer separation (new)

The length-nine and length-ten profiles allow cross-group D-D edges and shared E vertices only within the two triples of ordinary groups rooted at ports {16,17,18} and {26,27,28}. None of these six A roots has a short exception, so each is a two-exclusive-B-child group. Merge each triple into one cluster for counting, even if some internal cross-group connections are absent. Every other group is its own cluster.

Every E has at least one D parent and all its D parents belong to the same cluster. Assign E to that cluster. If E vertices in different clusters were adjacent, choose descending chains of length five from ports to those E vertices. The two chains have distinct B,C,D,E vertices because their groups/clusters are distinct; choose distinct A ancestors as in section 1. They concatenate with the E-E edge to a simple exterior path of length 11, impossible. If a J vertex had E parents in distinct clusters, the same construction through J gives length 12, impossible. Thus every J belongs to a unique cluster and all layer 3–6 vertices in different clusters are disjoint. In addition no J-J edge crosses clusters, by the analogous length-13 construction (not needed for the count).

The argument does not assume independent paths can be realized simultaneously. Each path is extracted from the actual host edges, with disjoint interiors guaranteed by the layer and cluster assignments.

## 3. Local degree-completion certificate (new)

For a nonexceptional group, all remaining C,D,E stubs must be filled by same-layer edges or next-layer edges within its own cluster. The following lower bounds count only C,D,E,J (not A,B roots):
    
    one exclusive B child: 10
    two A parents of a common B: 8
    two linked exclusive B children: 12
    two unlinked exclusive B children: 13

The four cores contain respectively 2,1,2,4 C vertices, with unique B parents. In the double-B core two A roots are included but their other edges are omitted. In all cores unused root links are omitted, preserving a subgraph of the host.

The enumeration starts with a core at level 3. For each level 3,4,5 it enumerates all possible simple intralevel edge sets, subject only to degree at most 3 and absence of dyadic cycles. Next it enumerates all multisets of nonempty neighborhoods of size at most 3 for the next layer, with exact residual degree sums for the current layer. Labeling the new vertices by sorted neighborhood lists loses no incidence configuration, including repeated identical neighborhoods. Size pruning uses only the total vertex budget and ceil(sum of remaining degree deficits/3). Check actual simple cycles by visited-mask DFS with least vertex as root. An already found dyadic cycle persists after further additions, so pruning it is sound. At level 6 stop, omitting all J-J edges and later layers. This is a relaxation of any host; every smaller host neighborhood would occur as an enumerated graph. Even a neighborhood terminating early is represented by empty next-layer lists.

All four below-bound searches returned no survivor. Surviving-state counts at levels 3,4,5,6:
    single 10:   [1,2,22,0]
    double 8:    [1,1,2,0]
    linked 12:   [1,2,7,0]
    unlinked 13: [1,82,32,0]
Each threshold increased by one returns a concrete dyadic-free local graph of exactly the stated minimum size. These are negative controls for this relaxed enumeration, not cubic counterexamples.

For each of the six exceptional groups, the same certificate stopped at layer 4 yields C+D >=5 for linked and >=6 for unlinked. Cross-group D-D edges and all E,J vertices are omitted in these tests. Count only 5 C+D per exceptional group, discarding every E,J contribution to those two clusters.

## 4. Global counting

There are x+2y+2z ordinary one-child groups and 20-2x-2y-2z nonexceptional ordinary two-child groups, plus z common-B groups and six exceptional groups. The separation theorem permits adding their disjoint contributions:
    |C|+|D|+|E|+|J|
       >=10(x+2y+2z)+12(20-2x-2y-2z)+8z+30
       =270-14x-4y+4z.
Adding |H|,|A|,|B| gives
    |V(G)| >=394-18x-6y+3z.
The five compatible triples give even lower bounds 394,398,388,392,376 respectively in lexicographic order after excluding incompatible triples. Cubic order is even by the handshake lemma. Hence |V(G)|>=376. QED.

## Replay and scope

Run python3 -I research/unequal_six_layer/verify.py. Standard library only. Local execution passed all boundary, compatibility, exclusion and negative-control checks. Executed source Git blob fb07f1f2a52b860395b2c6dc4b0b6cd79d92838a matched uploaded file. Counts are search states, not nonisomorphic graphs. The theorem is specific to H and cubic saturation; the separate 120-vertex restricted spanning-partition result is unchanged. No Lean rebuild, no external review, no merge. Chose cluster isolation and recursive exact degree completion rather than a quotient attack this iteration. The length-14 exceptions and local negative controls block the same unrestricted extension to further layers; a next attack is to combine actual cluster-sharing path configurations with local degree certificates, or exploit global minimum-order assumptions to rule out local closed components.

Workflow 49378627091 was rechecked: all three completed jobs failed, three unexpired artifacts listed. Prior credit_balance_exhausted diagnosis remains unresolved; diagnostic contents not reread. No new paid calls, no Codex Cloud, no secret access or changes to workflow settings. Public status: https://www.erdosproblems.com/64 remains open.
