# Packet 086 — minimal four-shore marking and three-cut chain

15 December 2026. Written proofs, finite structural checks; not a Lean proof of these results or a solution of Erdős #64.

## Provenance

Freshly resolved HEADs: odd-descent 666770811c5f20e715207462d431ccf3a34af565; cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; short-arms-067 (draft PR 17) 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; four-cut-budget-085 b87de65b1650a63996baa964d6f9b554e10812fa. Read packet 067, packet 085, and earlier 048/049/050/051 routing documents. Historical Lean theorems are distinct from written structural and finite-certificate results; they were not rebuilt here. In particular packet 050 already gives the uncrossing theorem for proper four-edge cuts. We do not claim it as a new theorem.

## A. Exact criterion for an inclusion-minimal four-shore

Use the simple cubic core K and four subdivision units of packets 084–085. Each port has one exterior incidence; a shore S has boundary four. Define b(U)=3|U|-2|E(S[U])| for U contained in S. This equals the ambient cut size in an all-cubic shore, even if exterior degrees are arbitrary.

Call S locally primitive and minimal when b(U)>=4 for every U of size at least two and b(U)>=5 for every proper U of size at least three. These are necessary for an inclusion-minimal nontrivial four-edge shore in a primitive cubic graph, with exterior at least four vertices. The adjective nontrivial excludes two-vertex shores. The following criterion is exact for these localized conditions, not for ambient cuts straddling S.

**Theorem.** Local primitivity and minimality hold if and only if:

1. The four subdivisions mark four DISTINCT core edges, forming a set M of size four.
2. For every proper A contained in V(K) with |A|>=3,
   
       |delta_K(A)| + |M intersect E(K[A])| >= 5.

**Necessity.** If some core edge has x>=2 subdivision vertices, delete precisely those x ports from S. The resulting proper set has at least four core vertices and boundary 4-x+2<=4: the x exterior incidences have disappeared and two path edges now cross. This contradicts minimality. With distinct marked edges, packet 085's edgewise minimum formula is exactly |delta_K(A)|+|M intersect E(K[A])|. It is attained by retaining ports of internal marked edges and excluding the others. For proper A of size at least three, the minimizing set is proper and contains at least three vertices, so the bound five follows.

**Sufficiency.** If U meets at most two core vertices, S[U] is a forest: every cycle projects to a simple cycle of the simple core, requiring at least three core vertices. Hence for |U|>=2, b(U)>=|U|+2. If U meets a proper A of at least three core vertices, apply the minimum formula and (2). If U contains all core vertices but is proper, it omits at least one of the four distinct ports. Omitting a port removes one external incidence and creates two new path crossings; thus b(U)=4+#omitted ports>=5. For the full shore b(S)=4. This proves the equivalence.

Corollaries:
- K is 3-edge-connected. A bridge or two-edge cut in a simple cubic core has both shores of size at least three. Applying (2) to each requires respectively at least four or three internal marks per side, impossible.
- Each vertex is incident to at most two marked edges: apply (2) to its complement, of core boundary three and order at least three.
- Every nontrivial three-edge cut of K has exactly two internal marks on each side and no marked crossing edge (already a necessary restriction in packet 085).
- Every four-edge cut of K with both shores at least three has at least one internal mark on each side, so at most two marks cross it.
- For core order 18, the distinctness condition alone reduces the number of assignment candidates per core from C(30,4)=27405 to C(27,4)=17550, before the other cut and cycle tests. This is a combinatorial pruning factor, not a completed order-18 search.

## B. All nontrivial three-edge cuts form one chain

If the core has any nontrivial three-edge cuts, orient each by taking the shore containing the endpoints of a fixed marked edge e0. Then all such shores are nested, and all induce the SAME 2–2 partition of the four marked edges. In particular the marked edges lie wholly inside the two terminal regions of the chain; no intermediate region contains or touches a marked edge.

Proof: in a 3-edge-connected graph two minimum cuts of odd size three cannot cross. For completeness, if their four corner regions I,X,Y,O are all nonempty, uncrossing gives the two identities

    6 = delta(I)+delta(O)+2 e(X,Y)
      = delta(X)+delta(Y)+2 e(I,O),

where delta denotes cut size and e counts edges between disjoint sets. Each corner cut costs at least three. Thus all four cost three and both diagonals vanish. Adjacent interface sizes must alternate a,b,a,b, with a+b=3. One of the original cuts then has size 2a or 2b, impossible. The oriented shores overlap because both contain e0. Their union cannot be all of K unless one contains the other: otherwise their disjoint complements would each contain two of the remaining three marked edges, impossible. Thus they are nested. Each contains precisely two marks; nested shores therefore contain the same pair. The terminal-region assertion follows since no marked edge crosses any cut.

**No long bypass theorem.** For distinct nested shores A properly contained in B of this chain, put W=B minus A. Both A and B have odd order by cubic cut parity. W has positive even order, and no marks touch W. Counting edges gives

    delta_K(W) = 6 - 2 e(A,V(K) minus B).

If |W|>=4, the exact criterion forces delta_K(W)>=5, and even parity improves this to >=6. Hence e(A,V(K) minus B)=0. If |W|=2, simplicity gives delta_K(W)>=4 and at most one bypass edge. In particular nonconsecutive cuts of the chain share no edge, because the difference contains at least two positive even layers. An edge crosses at most two chain cuts; if two, they are consecutive and their intervening region has exactly two vertices. This restricts exact cycle routing through the chain without suppressing lengths.

These assertions apply even in a mixed-degree ambient graph when the chosen shore is all-cubic and the localized hypotheses hold. They do not establish that a hypothetical general counterexample has such a shore.

## C. Independent local structural checks

The standalone verifier uses only Python standard library, and an independently implemented first-row-normalized labelled cubic graph generator. Fixing the three neighbors of vertex zero to 1,2,3 loses no isomorphism class. Other labelings are NOT deduplicated. Enumerate all four-unit multisets of edges, evaluate the exact criterion, and on every positive case check the chain, common split, and bypass assertions. Independently expand the graph and directly count ambient cut sizes on every subset at core orders 4 and 6; at order 8 do this on a deterministic subset of vectors only.

Actual output (order, connected first-row-normalized cores, multiset assignments, positive minimality tests, direct expanded comparisons, maximum number of oriented nontrivial three-cuts):

    4 1 126 3 126 0
    6 7 3465 117 3465 1
    8 552 753480 24408 645 2

All 4236 direct comparisons agreed; 24528 criterion-positive assignments passed chain assertions. The positive cases are structural controls, NOT dyadic-free counterexamples. No assertion of a new cycle exclusion bound follows. The chain can have two cuts in the small controls, so forbidding all nontrivial three-cuts outright would be unjustified from local minimality alone.

Replay: python3 -I research/independent086/verify_atoms.py

Executed Git blob e08531504be3e59533a106487f574e04227b0fdb; SHA256 4a30bc10f7ed61d6c41d92c710187a2c7e9b9aab7edb1d481dabbf47238a6c46.

## D. Limits and next attack

The conditional minimum nontrivial shore order 22 from packet 085 is unchanged. The new pruning applies to inclusion-minimal shores, not every four-edge shore. Next: search larger marked cores with the exact criterion, and use exact three-port passage lengths along the unmarked middle chain to seek either an unavoidable dyadic cycle or a smaller compatible replacement. The chain can have arbitrary length a priori; a primitive core may also have no four-edge shore. No universal descent, no newly compiled Lean theorem, no external review.

Astra run 49378627091 was checked again: three completed failed jobs, three unexpired artifacts. The prior credit_balance_exhausted diagnosis is inherited; artifact contents were not fetched anew. No paid requests, Codex credits, secret access, or merges.
