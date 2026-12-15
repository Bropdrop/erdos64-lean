# Packet 090 — eight-vertex blocks and a metric obstruction to long thin chains

15 December 2026. Written structural and metric proofs plus finite exhaustive certificates; not a Lean theorem or a full proof of Erdős #64.

## Provenance

Freshly resolved branch HEADs: research/odd-descent 666770811c5f20e715207462d431ccf3a34af565; research/cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; research/short-arms-067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; research/three-frontier-transfer-089 0b5556be04a37c181516bb015e0bd47003bfc466. Read packet 089's transfer source and used its three-frontier method and the packet 086 chain criterion as hypotheses. Earlier packets 048–068 and historical Lean proofs were not comprehensively reaudited or rebuilt in this run. All results below concern the conditional minimal-shore chain, not forced occurrence of the packet 067 fragment.

## 1. Connectivity and exact eight-vertex classification

Use the simple cubic core K, the four distinct marks M and the local minimality criterion of packet 086. Intermediate blocks W are unmarked, positive even order, between consecutive nested three-cuts. The three-cuts are matchings and the no-long-bypass theorem gives no bypass for |W|>=4. In particular delta_K(W)=6. Every component U of K[W] contributes its own cut to that total; a singleton contributes 3, a two-vertex component contributes at least 4 by simplicity, and a component of order >=3 contributes at least 5 by the local criterion (no marked edges meet W). Thus W of order >=4 must be connected: two components already cost at least 7 unless both are singletons, and three or more cost at least 9. This connectivity conclusion holds at arbitrary order. The two-block is already an edge by packet 087.

For |W|=8 there are exactly nine internal edges by cubic counting, hence W is connected bicyclic with maximum degree three. Its internal minimum degree is at least one by the two matching cuts. The hypothetical primitive dyadic-free completion excludes triangles and C4 and C8, and the intermediate block has no marks, so internal cycle lengths are unchanged.

Pruning leaves gives a connected minimum-degree-two core with cyclomatic number two and maximum degree three. The identity sum(deg(v)-2)=2 yields precisely two vertices of degree three. Following degree-two chains from these vertices yields either three internally disjoint paths between them (theta), or two disjoint cycles joined by a path (barbell). The latter needs at least ten vertices since both cycles have length >=5, so is impossible. A theta with sorted path lengths a<=b<=c satisfies a+b>=5 and a+b+c<=9 (the core has a+b+c-1 vertices). The only triples are (1,4,4), (2,3,3), (2,3,4), (3,3,3); the first contains C8. Thus the only allowed eight-block shapes are:

- theta(2,3,4);
- theta(3,3,3);
- theta(2,3,3) with one leaf attached at a degree-two vertex (enumerate all five possible vertices, including isomorphic duplicates).

The first two have eight core vertices; the third has seven and must attach the remaining vertex by a single edge, since pruning removed only one vertex. In all shapes, vertices of internal degree one have an input and output incidence, vertices of internal degree two have exactly one incidence (choose its side), and vertices of internal degree three have none. Each side must have exactly three distinct ports. Exhaust all these side assignments and input permutations; output labels are arbitrary up to simultaneous frontier relabeling. The two-, four- and six-block types are as in packet 089; here even redundant reflections of the four-path are retained.

## 2. Exact finite transfer certificate

Use packet 089's transfer recurrence at cap H=16, not ordinary graph contraction. Every cycle newly crossing a three-edge frontier crosses exactly twice, and every simple output path makes at most one old-prefix excursion. Glued terminal leaves enforce compatibility. The unfinished edge weighs one and its incoming continuation weighs zero, preserving physical lengths. Nonnegative weights allow truncation without losing any length <=16. A previously bypassed edge cannot bypass again; the flag tracks its index. A two-block may choose any fresh bypass; other blocks consume all inputs. All allowed local shapes are internally C4/C8/C16-free. The initial prefix consists of three isolated placeholders, so this permissive model loses no actual induced strip. Simultaneous frontier permutations preserve exact future decisions. The classification and recurrence together prove exhaustive coverage conditional on packet 086.

Local run at cap 16, with 597 raw labelled templates reducing to 324 distinct transfer signatures:

    depth   tested  accepted  canonical states
    1          324       324       34
    2        11015       399      106
    3        34310       348      105
    4        33965       191       65
    5        21019        79       28
    6         9052        27       11
    7         3557         7        5
    8         1616         1        1
    9          323         0        0

Total 115181 transitions; 1376 accepted before canonicalization; 355 states summed across nonzero depths. These are compressed transitions, not counts of distinct original graphs. Explicit unweighted adjacency-bitset DFS independently checked every one of these transitions against a representative graph for the input state, and every surviving output's three terminal-pair spectra. All assertions passed. This second implementation shares the transfer template generator and state exploration; it is not an independent full enumeration of raw graphs. At cap 32 the nine-block obstruction remains: depth two has 107 states rather than 106 and depth three tests 34634 transitions rather than 34310; all subsequent state counts agree. At maxsize 6 the distinct state counts agree with packet 089; template counts differ because this implementation retains the reflected path input-port assignment.

A separate history check carries every size word (including all sizes attached to a signature, rather than one representative). At depths 1..9 the numbers of surviving words are 4,16,44,66,56,28,8,1,0. Every surviving word has total order <=16. At depth eight the sole size word is eight twos; at depth seven only all twos or one four among six twos; at depth six no eight. Thus any consecutive run of intermediate blocks of order <=8 has at most 16 vertices IN TOTAL, not just fewer than nine blocks. This is a finite certificate for a general-order conditional theorem.

## 3. Metric obstruction for a following arbitrary-size block

The unique canonical state after eight twos has old-bypass flag 0. Its three actual prefix path spectra including two unfinished unit edges, truncated at 16, are

    pair 01: 4,6,7,9,10,11,12,13,14,15
    pair 02: 5,8,9,10,11,12,13,14,15,16
    pair 12: 3,7,8,10,11,12,13,14,15,16

For any following block B of order >=4, its three input edges are all consumed and have distinct endpoints within B. Its internal paths between these endpoints have actual length d, while the old-prefix spectrum includes both crossing edges. If d+a=4,8 or 16 for any corresponding old path length a, the two paths form an actual simple forbidden cycle. Therefore internal distances between the three incoming endpoints must be respectively at least 8,9,7. The certificate explicitly derives these minimum allowed positive values; no assumption about the size or internal topology of B was used. All three distances exist by section 1.

For any connected N-vertex graph, the sum of its three pair distances between specified vertices is at most 2(N-1): take a spanning tree, use its unique paths as upper bounds, and each edge of their union occurs exactly twice among the three paths. Hence 24<=2(N-1), so N>=13. Since the order of intermediate blocks is even, N>=14. A following two-block was excluded already by the nine-block search. Reversing the chain proves the same necessary size for the preceding intermediate block. No such claim is made for terminal regions without checking their separate hypotheses.

This is an all-order consequence of finite prefix spectra, not just another larger local enumeration.

## 4. Improved global lower bound along a chain

Let m be the number of intermediate regions. Partition the sequence into runs of blocks of order <=8 terminated by a block of order >=10, plus a possible final unterminated small run. Empty runs are allowed. A completed run of r<=7 small blocks plus the terminating large block has total order >=2r+10>=3(r+1). If r=8, the terminating block must have order >=14 by section 3, and the group has total >=16+14=30>=27. No longer small run survives. The final run has r<=8 and total >=2r>=3r-8. Summing proves

    sum |W_i| >= 3m-8.

Also every disjoint group of nine blocks contains a block >=10, so the old form strengthens to sum |W_i| >=2m+8 floor(m/9). Take the maximum of the two bounds (and 2m). The asymptotic slope is now at least 3, versus 8/3 in packet 089. This does not bound the number of large blocks, prove universal occurrence of such a chain, or solve the conjecture.

## 5. Replay and limitations

    python3 research/independent090/verify.py 8 9 16
    python3 research/independent090/check.py
    python3 research/independent090/check_words.py
    python3 research/independent090/verify.py 8 9 32

All four commands ran locally. The executed Git blobs and the connector-retrieved blobs agree exactly:
- verify.py f20c5329f6fbd97d4a3c680c4e483731ca2f9f55
- check.py aeab7bc587529b66c6b1c794c1e0d6163562a6f4
- check_words.py 6b565b93864e75e0b935e30e391b824498d98ad9

No new Lean theorem, external peer review, or general descent. The conditional lower bound 22 on nontrivial four-shore order and earlier fragment completion bound are unchanged. Next classify order-ten blocks, or use exact frontier distance exclusions to prune arbitrary large blocks and seek a truly smaller compatible replacement. The mixed-degree ambient extension still requires a selected all-cubic shore satisfying packet 086. No claim of an unrestricted higher-degree reduction.

Astra run 49378627091: all three jobs freshly confirmed completed with failure, three unexpired artifacts remain. Prior credit_balance_exhausted diagnosis inherited from December 14; no artifact contents reread, no paid requests, Codex credits, secret access or merges.
