# Packet 087 — nine consecutive two-vertex blocks force C8 or C16

15 December 2026. Written structural proof and explicit finite cycle witnesses; not a Lean theorem or a solution of Erdős #64.

## Scope and provenance

Freshly resolved odd-descent HEAD 666770811c5f20e715207462d431ccf3a34af565, cycle-factor-061 HEAD 0b5b63d86bc7df568f1b9e93ec646c266eedbe46, packet 067 draft PR 17 HEAD 3ff9d11db2ad718d61d22459b0fcbde7b86aae83, and packet 086 draft PR 35 HEAD 22812900c1c706e1b951d2ac49415b628e0da9f4. Read packet 067 diff and packets 085 and 086. Historical Lean results were not rebuilt. This attack uses the minimal-shore chain from 086 rather than the unequal-arm fragment itself.

## A. Structural reduction (exact, unweighted)

Let K be the simple 3-edge-connected cubic core from packet 086, with four distinct marked edges, and take its nested chain of oriented nontrivial 3-edge cuts. Every marked edge is wholly in an end region. Consider t consecutive two-vertex intermediate blocks W_i = A_i minus A_(i-1), i=1,...,t, between nested three-cut shores A_0,...,A_t. We show that the induced subgraph on these blocks is a binary strip.

For each block W={u,v}, write L=A_(i-1), R=V(K) minus A_i. Packet 086's cut identity gives delta(W)=6-2e(L,R). Each vertex outside L has at most one neighbor in L: otherwise adding it to L decreases the cut from 3 to at most 2, contrary to 3-edge-connectivity (both resulting sides nonempty). Similarly every vertex outside R has at most one neighbor in R. Since e(L,W)<=2 and delta(L)=3, there is at least one edge L--R. Since W has two vertices in a simple cubic graph, delta(W)>=4, so the identity forces exactly one bypass L--R, delta(W)=4, the edge uv, and exactly one edge from each of u,v to L and one to R.

No edge crosses three of the chain cuts: for two nonconsecutive cuts the intervening region has at least four vertices, so packet 086's no-long-bypass theorem applies. Therefore for each triple of consecutive blocks W_i,W_(i+1),W_(i+2), the unique bypass of W_(i+1) joins W_i to W_(i+2). For each neighboring pair W_i,W_(i+1), the cut between them contains the distinct bypasses of W_i and W_(i+1), neither of which joins those two blocks directly. The third cut edge must directly join the two blocks: any other placement would bypass one of them again. No edges can join blocks more than two apart. Thus the strip has the rung in each block, one direct link between consecutive blocks, and one skip link between blocks two apart.

In each internal block, label its incoming direct endpoint 0 and its incoming skip endpoint 1 when both are within the strip. If the skip is outside, label the other vertex 1 anyway; similarly for any absent outgoing link. Incoming and outgoing endpoints on each side are distinct by the argument above. Let the bit b_i=1 mean that outgoing direct uses endpoint 0, and b_i=0 mean that outgoing direct uses endpoint 1. The outgoing skip uses the other vertex. The first block can be relabeled so outgoing direct uses 0; the last so incoming direct uses 0. Only t-2 internal bits matter. Edges of this normalized strip are precisely those generated in verify_strip.py (vertices of block i numbered 2i,2i+1 for zero-based i). Normalization does not contract or subdivide anything. No marked edge touches these blocks, so every cycle found in this strip is a cycle of identical length in the original expanded shore and ambient graph.

## B. Nine-block theorem

Every such run of nine two-vertex intermediate blocks contains a simple 8- or 16-cycle. The following tiny certificate is enough without exhaustive DFS.

Any three consecutive internal bits define a five-block substrip, up to harmless relabeling of its end blocks. Five of the eight triples have the following 8-cycle witnesses in normalized vertex numbering. Close each list with its first vertex.

    000: 0 1 5 4 9 8 7 2
    011: 0 1 5 9 8 6 7 2
    101: 0 1 5 6 8 9 4 2
    110: 0 1 5 4 6 7 3 2
    111: 0 1 5 4 6 7 3 2

Thus every triple of internal bits must be 001,010,100 if C8 is absent. The word is forced to be a fragment of the period-three word 001001... (each three-bit window has exactly one 1; subtract adjacent window sums). Nine blocks give seven internal bits, hence only the following three cases. Each has an explicit 16-cycle:

    0010010: 0 1 5 6 7 11 10 15 14 12 13 8 9 4 3 2
    0100100: 0 1 5 4 6 11 10 12 17 16 15 14 13 8 7 2
    1001001: 0 1 5 4 9 8 10 15 14 13 12 11 6 7 3 2

All vertices in each list are distinct and successive pairs (including closure) are edges under the stated normalization. This proves the claimed result by explicit finite witnesses. The cycle need not project to a simple cycle of the block quotient: some blocks are visited twice, through distinct vertices. Exact graph-level routing is essential.

Corollary: if a chain has m intermediate blocks, each has positive even order. Every consecutive group of nine contains a block of at least four vertices. Total intermediate population is at least 2m+2 floor(m/9). Also any run of five or more two-vertex blocks has period-three internal orientation if C8 is absent. Neither result bounds the total chain length independently of the ambient graph order.

## C. Standalone exhaustive check

The Python standard-library verifier independently enumerates all 254 binary words of lengths 1 through 7 and searches actual simple cycles of length 4,8,16. For each length the output is (bits, words, first-hit C4/C8/C16, survivor words):

    1 2   0/0/0    0,1
    2 4   0/1/0    00,01,10
    3 8   0/5/0    001,010,100
    4 16  0/13/0   0010,0100,1001
    5 32  0/29/0   00100,01001,10010
    6 64  0/61/2   010010
    7 128 0/125/3  none

Eight blocks can survive in this isolated local model (word 010010); there is no claim that this strip extends to a primitive dyadic-free cubic graph. Nine blocks cannot survive even before terminal regions are added. The eight explicit witnesses above were also computed and checked for simplicity and closure.

Replay: python3 -I research/independent087/verify_strip.py

Local execution passed. Local Git blob hash 3ffbf2b89e436ab8fc207add8f7a9bc9bc7831d2 differs from connector-reported blob SHA 74220fad1a6fac09dfa80628605d1e0f9ab92eda; fetched source appears textually identical, but byte-for-byte identity is NOT established. Explicit witnesses are included here so the theorem does not depend on the hash discrepancy or on exhaustive execution.

## D. Limits

The earlier conditional minimum shore order 22 and conditional fragment completion order 558 remain unchanged. The theorem assumes the packet 086 chain hypotheses; it neither excludes arbitrary 4- or larger intermediate blocks nor proves such a chain exists in every counterexample. Mixed-degree ambient extension only for an all-cubic shore meeting those hypotheses. No new Lean theorem or external review. Next: exact passage signatures across larger unmarked intermediate blocks and their compatibility with the forced period-three strips.

Astra workflow run 49378627091 again has three completed failed jobs and three unexpired artifacts. The credit_balance_exhausted diagnostic is inherited, not reread. No paid requests, Codex usage, secret access or merges.
