# Packet 089 — exact three-frontier transfer and six-vertex blocks

15 December 2026. Written proof plus finite exhaustive certificate. No Lean formalization or complete proof of Erdős #64.

## Provenance and scope

Fresh HEADs: research/odd-descent 666770811c5f20e715207462d431ccf3a34af565; research/cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; research/short-arms-067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; research/mixed-small-blocks-088 856d40bb774e9f5d286e8fdb28ce8d27f788c992 (PR 37). This iteration reads packet 086 and 088, and extends the latter. Historical proofs and certificates, including packets 048–067, have not been fully reaudited or rebuilt this run.

## 1. Exact transfer lemma

Let a prefix P have three distinct interface terminals, each a leaf or isolated. Let a disjoint local graph B have three input terminals and three output terminals, all distinct, each a leaf. Glue corresponding input terminals to the prefix terminals. All edge weights are nonnegative integers. The artificial terminals represent cut edges: give the unfinished prefix edges weight 1 and the new input edges weight 0, so their concatenation has actual length 1. The new output edges again have weight 1. A bypass connects one input terminal to an output terminal by a zero-weight edge, preserving its original unfinished edge. In this strip construction the artificial degree-two vertices can be suppressed, yielding exactly the original unweighted graph and preserving all cycle lengths; isolated external placeholders give only dead ends.

For each input pair p let A_p be the set of simple path weights between those terminals in P. Let D_p be the set of weights of simple paths in B between its input pair p. For each output pair q let E_q be the simple path-weight set in B between q, and F_qp the weights of local simple paths between q in B plus ONE virtual zero-weight edge joining p, requiring that virtual edge to be traversed. Write X+Y for the Minkowski sum of sets of integers.

All newly formed simple cycles are either local cycles of B or have lengths in the union over p of A_p+D_p. All new output pair path spectra are exactly

    A'_q = E_q union (union over p of A_p+F_qp).

Proof: a simple cycle meeting both graphs must traverse an even positive number of distinct shared terminals, each of degree at most two in the union. There are only three shared terminals, so it traverses exactly two. Its old and new parts are paths between the same pair. Conversely these paths concatenate into a simple cycle because interiors are disjoint, and neither path can contain a third shared terminal internally (all shared terminals are leaves or isolated on either side). A simple path between two output terminals likewise has either no excursion into P or exactly one, by parity and the three-terminal bound. Replace that excursion by the virtual edge to obtain a simple local path; conversely substitute an old path for the virtual edge. The old path cannot collide with local vertices or other old excursions. Thus the formulas are exact. The local graph may have arbitrary order or maximum degree as long as its interfaces satisfy the hypotheses. It is not necessary to store joint path spectra at a three-edge separator. At a four-edge separator two excursions may be needed, so pair spectra alone are not sufficient in general.

For a finite bound H, all sets can be truncated at H, since weights are nonnegative and no larger value can contribute to a smaller sum. To test avoidance of C4,C8,C16 use H=16. A state consists of the three truncated path spectra and the identity (if any) of an already-bypassed frontier edge. Local block cycles must be tested separately; none of the allowed local types has a forbidden internal cycle. Equality of states implies equality of all future bounded cycle decisions and output states by induction on extensions. Relabeling the three terminal indices gives an exact quotient provided the local transition set allows all incoming permutations. No graph-minor approximation occurs.

## 2. Exhaustive classification

Apply packet 086's locally primitive inclusion-minimal all-cubic four-shore hypotheses. The nested nontrivial three-cuts are matchings. Unmarked intermediate regions have positive even order. A two-vertex region consists of one edge with two incidences on each side and one bypass (as in packet 087), which cannot bypass a second region. Four-vertex regions have no bypass, six exterior incidences and three internal edges: star or path (packet 088).

A six-vertex region W has no bypass by packet 086, so exactly three left and three right incidences. Cubic degree accounting gives six internal edges. Every internal degree is at least one, since the two matching cuts permit at most one incidence per side at a vertex. In a hypothetical dyadic-free primitive shore there are neither triangles (local primitivity) nor four-cycles. If W were disconnected, some component would contain a cycle (there are as many edges as vertices). Such a cycle has length at least five, and another component has at least two vertices, impossible at order six. Therefore W is connected and unicyclic. Its unique cycle is of length five or six. In the former case the remaining vertex is attached by one edge to the pentagon. These are the only types:
- H: hexagon. Each vertex has one exterior incidence. Choose any three incoming vertices; the other three are outgoing.
- F: pentagon plus leaf. The attachment vertex has no exterior incidence; the leaf has one on each side. Of the four remaining pentagon vertices, choose two incoming, with the other two outgoing.

The four-vertex star uses its three leaves on both sides. The path uses its endpoints on both sides, and one middle vertex on each side (up to reflection). For a two-block choose any input to bypass that has not already bypassed a block. The two fresh output indices may absorb the permutation of its new vertices. Other types enumerate all incoming permutations. The output labels may be fixed arbitrarily, since all future incoming permutations are allowed, and states are quotiented by simultaneous permutation of terminal labels and bypass index. The initial empty prefix has three isolated terminals and no old flag, allowing a superset of boundary possibilities. Every actual strip is represented.

## 3. Certificate

The transfer coefficients are computed by exhaustive local simple-path DFS. The 171 raw templates (3 two-block, 6 star, 6 path, 120 hexagon, 36 pentagon-leaf) reduce to 102 distinct signatures including type and bypass metadata (3,6,6,51,36). State transitions compute bitset Minkowski sums and reject an intersection with {4,8,16}. Keep one representative per canonical state. The supplementary word checker retains ALL type words for each state to avoid drawing history conclusions from a single representative.

Actual local output at H=16 (depth, transitions tested, accepted before canonicalization, distinct states):

    1   102 102 10
    2  1019 175 44
    3  4475 175 55
    4  5581 112 36
    5  3649  56 19
    6  1926  22 11
    7  1115   6  5
    8   506   1  1
    9   101   0  0

Total 18474 tested, 649 accepted transitions, 181 states summed over depths. These are counts of compressed transitions, not distinct graphs or all labelled strips. An independent implementation of unweighted graph DFS in check_expanded.py explicitly reconstructs one graph representative per state, expands every retained local signature, checks newly created cycles directly, and compares all surviving actual terminal path spectra (adding 2 for unfinished edges). All 18474 comparisons passed, including the exact zero survivors at depth nine. This cross-check shares the template generation and state exploration with the transfer implementation; it is not independent full raw graph enumeration. H=32 produced the same aggregate results; restricting to two-/four-blocks recovered packet 088's nine-block obstruction.

Retaining all words gives 5,21,52,71,57,28,8,1,0 distinct surviving words by depth. At depth seven the only words are all twos and exactly one P among six twos; at depth eight only all twos. Thus seven consecutive blocks of order at most six must in fact all have order <=4 and at most one has order 4 (a path). Eight such blocks must all be twos. Nine cannot occur. This is stronger than just the state-count result.

Replay (standard Python 3; bit_count required):
    python3 -I research/independent089/verify_transfer.py 6 9 16
    python3 -I research/independent089/check_expanded.py
    python3 -I research/independent089/check_words.py

Local Git blobs:
- verify_transfer.py 08c07464b7cce9be3192b33fa034ccdfbb7da382
- check_expanded.py 9c52a96a6237294df8fe618cfd740524d3dc515a
- check_words.py f93fcbdbd2332b8a6776a4ac829f43be8b00a3b3

## 4. All-order consequence

Every nine consecutive intermediate regions include a region of order at least eight. Partition an m-region chain into disjoint nine-block groups and a remainder. All sizes are even and at least two. Hence

    sum |W_i| >= 2m + 6 floor(m/9).

The higher-degree ambient extension is the same as packet 086: the selected shore is entirely cubic and satisfies the localized hypotheses. No universal chain occurrence, no bound on the sizes of large blocks and no order-independent contradiction have been proved. The finite search closes only the specified small-region class. The exact three-frontier recurrence can next be applied to order-eight regions, to terminal-region gluing, or to replacement tests preserving all lengths. It is not an unrestricted descent theorem. No new Lean theorem or external review.

Astra run 49378627091: freshly confirmed all three jobs completed with failure and three existing unexpired artifacts. The earlier credit_balance_exhausted diagnosis remains the recorded reason; artifact contents were not reread. No paid requests, Codex credits, secret access or merges.
