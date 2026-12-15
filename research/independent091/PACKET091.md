# Packet 091 — exact ten-vertex blocks and a stronger thin-chain obstruction

15 December 2026. Written conditional theorem and finite exhaustive certificate, not Lean-formalized or externally peer reviewed. No resolution of Erdős #64.

## Inputs

Fresh GitHub HEADs: odd-descent 666770811c5f20e715207462d431ccf3a34af565; cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; minimal-shore-chain-086 22812900c1c706e1b951d2ac49415b628e0da9f4; three-frontier-transfer-089 0b5556be04a37c181516bb015e0bd47003bfc466; eight-block-metric-090 b7519d83b10f8733490226356bf28e1bf7705b52 (base). Read 067 and 068, and inspected the later boundary/geodesic and metric-packing branches. The current attack extends 090, rather than duplicating earlier weaker bounds for the 46-vertex control. Earlier Lean packing implications and written structural arguments remain distinct; this iteration did not rebuild the historical Lean archive.

Use the conditional chain of packets 086–090: simple cubic core K, four distinct marked edges, exact local cut criterion, and nested nontrivial three-cuts. Intermediate regions W are unmarked, of positive even order, and both three-cuts are matchings. If |W|>=4 then no bypass exists, W is connected and its cut is six. No triangle, C4 or C8 may lie within W in the primitive dyadic-free setting of packet 090. A two-block follows the existing restricted bypass rule. These are hypotheses, not conclusions about arbitrary counterexamples.

## 1. Exact classification at order ten

An order-ten block is connected with 12 edges, internal degrees between one and three, and cyclomatic number three. Repeated deletion of leaves preserves cyclomatic number and leaves a connected nonempty core of minimum degree two and maximum degree three. Its degree sum gives exactly four degree-three vertices. Every remaining degree-two vertex is on a maximal chain with endpoints among these four vertices (possibly equal). Suppressing the chains yields a connected cubic MULTIGRAPH on four vertices with six edges, allowing loops and parallel edges. This suppression is used ONLY for enumerating shapes: every original edge length is restored before testing cycles or routing.

The verifier enumerates every multiset of six unordered pairs from the ten possible pairs with repetition on four labels. Filter by cubic degrees (loops contribute twice) and connectivity, then take the least labeling under all 24 permutations. Exactly five kernels remain. For each kernel enumerate every six-part weak composition of k=0..6, allocating k degree-two vertices to the six edges. Parallel identical edges can be ordered by assigned length without loss. Restore the chains, reject nonsimple graphs and any simple cycle of length 3,4,8, then recursively restore deleted leaves until the order is ten. Every original tree attachment admits such a leaf-addition ordering, with maximum degree three preserved. No cycle of length 16 can fit inside ten vertices. The complete local cut test additionally requires 3|A|-2e(A)>=5 for each subset A of size at least three, including the whole block (cut six). This is necessary by the packet 086 local criterion and the absence of marks meeting W.

Enumeration yields 12 distinct labeled cores at order nine and 48 at order ten, no smaller cores, and 108 distinct labeled graphs after leaf restoration. All 108 pass the local cut test. A degree-preserving backtracking bijection search checks both adjacency and nonadjacency, partitions these into exactly six isomorphism classes, and independently verifies every raw graph is covered. A separate local NetworkX isomorphism check also gave six classes. The committed verifier uses only the standard library. Counts of labeled cores are for the enumerator's normalized labels, not counts of all labeled graphs. Neither the kernel nor its unweighted cycle lengths are treated as a length-preserving minor.

Every vertex of internal degree one needs one incidence on each of the two matching cuts; every vertex of degree two needs exactly one incidence, with side chosen exhaustively; every degree-three vertex needs none. Each side must have three distinct sites. Enumerate all input permutations; output labels are arbitrary up to simultaneous permutation of the frontier. Thus the six shapes cover every possible order-ten block and its admissible interfaces.

## 2. Exact transfer through ten-vertex blocks

Use the exact three-terminal leaf-interface recurrence of packet 089 at cap 16, with the template scheme of 090. A cycle crossing a three-edge interface crosses exactly twice. A new simple output path can use at most one old-prefix excursion. The virtual zero-weight edge used for this excursion must be traversed, and is replaced by a simple prefix path with disjoint interior. The unfinished outgoing edge has weight one; the incoming continuation has weight zero, so suppression of the artificial degree-two vertices preserves actual lengths. Truncation loses no path weight <=16 because weights are nonnegative. No bypass may cross two successive intervening blocks. Canonicalization permutes both the path spectra and the already-bypassed index. The search begins with three isolated placeholders: this is permissive, allowing any actual consecutive run as a subgraph even when the preceding region is omitted. For each canonical state we retain ALL feasible size words, including all sizes represented by each deduplicated signature.

The standalone verifier reproduces the exact cap-16 state counts of packet 090 for maximum block order eight. Extending to ten gives 1065 raw labeled templates and 729 distinct signatures.

    depth    tested  accepted  states  size words  max total order
    1           729       729      90           5               10
    2         65609       672     207          22               16
    3        150828       463     154          53               16
    4        112179       207      73          70               16
    5         53172        79      28          56               16
    6         20392        27      11          28               16
    7          8012         7       5           8               16
    8          3641         1       1           1               16
    9           728         0       0           0                0

415290 compressed transitions tested, 2185 accepted before canonicalization. These are not counts of distinct original graphs. The sole surviving eight-block size word is eight twos, exactly as in 090. At depth five and later no order-ten block survives. Every consecutive run of blocks of order <=10 has TOTAL order at most 16. Indeed any longer run would have a nine-block prefix, impossible; all shorter words are covered by the exact search above. This improves 090's cutoff <=8 to <=10. It does not forbid a single large block.

## 3. General-order chain inequality

Let m be the number of intermediate blocks, with orders w_i. The new finite result implies every nine consecutive blocks contain one of order >=12. In particular

    sum_i w_i >= 2m + 10 floor(m/9).

For a better asymptotic bound, partition the chain into runs of r small blocks (order <=10), each terminated by one large block, with a possible final unterminated run. If r<=7, the completed group has order >=2r+12 >= (13/4)(r+1). If r=8, the small blocks are exactly eight twos. The arbitrary-size successor lemma of packet 090 applies unchanged, requiring the next block to have order >=14 (the three incoming terminal distances are >=8,9,7 and their sum is at most 2(N-1)). The group then has order >=30 >= (13/4)*9. No r>8 survives. The final run has r<=8 and order >=2r >= (13/4)r-10. Thus

    sum_i w_i >= ceil((13m-40)/4).

Take the maximum with 2m and the floor bound above. This improves the certified asymptotic slope from 3 in packet 090 to 13/4. The successor lemma is a cited dependency; this iteration did not independently reprove its state spectra. The bound does not force a finite maximum chain length or prove universal occurrence of a four-shore.

## 4. Replay and limitations

From the repository root:

    python3 -I research/independent091/verify.py 8
    python3 -I research/independent091/verify.py 10

Both configurations ran locally. The committed verifier blob is 1c04d798229fcade2629baa69c9c9d89a636272a; the exact matching local blob was rerun at maximum size ten. The isomorphism classification was cross-checked using NetworkX locally. The transition recurrence is mathematically justified and reproduces the previous benchmark, but no second independent adjacency-DFS check of all 415290 new transitions or Lean implementation is claimed. Next: exact order-twelve kernel enumeration or arbitrary-size successor obstructions, and a truly compatible length-preserving reduction across the large blocks. No merge, no complete proof, no counterexample.

Astra: freshly checked run 49378627091; all three jobs failed at API submission and all three artifacts remain unexpired. The previous terminal credit_balance_exhausted diagnosis is inherited from December 14; artifact contents were not reread. No paid request, Codex credits, secret access or permission changes.
