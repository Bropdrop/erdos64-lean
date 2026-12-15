# Exact transfer through order twelve and an all-order chain bound

15 December 2026. Conditional on the nested three-cut chain of packets
086–091. All path lengths below are actual edge counts after restoring
subdivisions. The finite transfer excludes C4,C8,C16; this is a necessary
test for a graph excluding every power-of-two cycle.

## Local catalog and interface coverage

There are ten twelve-vertex unmarked shapes. Every shape has six degree-two
ports, so all 20 choices of three incoming ports and all six incoming
permutations are included: 1,200 new raw templates. Output relabeling is
handled by simultaneous canonicalization of the frontier. Together with
the earlier templates of orders 2,4,6,8,10, there are 2,265 raw templates
and 1,683 distinct transfer signatures. Every size represented by a
signature is retained, and every feasible size word is retained at each
canonical state.

The three-frontier recurrence is exact at cap sixteen: a simple cycle
crosses a three-edge cut exactly twice, and an output simple path uses
at most one old-prefix excursion. The bypass flag forbids a two-block
from bypassing the same frontier strand twice in succession. Nonnegative
edge weights make truncation of paths above sixteen safe. The incoming
continuations have weight zero and unfinished outgoing edges weight one,
so two half-interfaces compose to one actual joining edge.

## Exhaustive search

| Blocks in run | Tested transitions | Accepted | Canonical states | Size words | Maximum total order |
|---:|---:|---:|---:|---:|---:|
| 1 | 1,683 | 1,683 | 211 | 6 | 12 |
| 2 | 355,112 | 1,015 | 320 | 28 | 18 |
| 3 | 538,429 | 518 | 174 | 60 | 18 |
| 4 | 292,742 | 209 | 74 | 72 | 18 |
| 5 | 124,497 | 79 | 28 | 56 | 16 |
| 6 | 47,104 | 27 | 11 | 28 | 16 |
| 7 | 18,506 | 7 | 5 | 8 | 16 |
| 8 | 8,411 | 1 | 1 | 1 | 16 |
| 9 | 1,682 | 0 | 0 | 0 | 0 |

Totals: 1,388,166 tested compressed transitions; 3,539 accepted. These are
not counts of all labeled ambient graphs. No nine-block run survives. Every
consecutive run whose blocks all have order at most twelve therefore has
at most eight blocks and at most eighteen vertices. Every eight-block run
consists of eight two-blocks. No order-twelve block survives in a run of
five or more blocks; in fact at depth five the largest block order is eight.

The independent graph-side checker constructs actual adjacency graphs for
every transition and searches directly for C4,C8,C16. It checks all
1,388,166 decisions, without sampling, and all three frontier spectra on
each of the 3,539 surviving transitions: 10,617 comparisons. Its separate
weighted DFS also recomputes every raw local template signature.
The largest tested graph has thirty vertices; every surviving representative
has at most eighteen. Template enumeration and canonical state traversal
are shared; the cycle and path algorithms are separate. The classification
itself additionally has an independent complete open-ear generator.

## Combining exact spectra with arbitrary-order metric bounds

Call a block small if its order is at most twelve, and large otherwise.
For each small-run state, form its three forbidden internal path-length
sets in an arbitrary following large block. Three different optimizations
are kept separate:

1. A minimum terminal-connecting tree has pair lengths satisfying the
   triangle inequalities and an even sum. If the least allowed sum is t,
   the earlier theorem N+D>=2tau+4 gives N>=t-2 for deficit six.
2. Actual graph distances satisfy the triangle inequalities without an
   even-sum requirement. If their least allowed sum is s, the new cyclic
   theorem gives N>=2floor(s/2).
3. In a bipartite neighbor the actual sum is even, so N>=t. If all three
   terminals lie in one bipartition class, all three distances are even;
   minimizing over that stricter set gives the same-class bound.

All forbidden lengths in this cap-sixteen calculation are at most sixteen.
Triples (17,17,17), (17,17,18), and (18,18,18) give global finite upper
bounds for the three respective relaxations. Thus their arithmetic minima
are exhaustive, not searches over a limited real block order. The separately
proved homogeneous-profile equality exclusion also enforces N>=26 when
all three pair spectra are confined to {7} union [12,infinity).

The complete calculation gives these minimum necessary orders for a run
of r small blocks together with its following large block:

| r | Minimum bound on the completed group |
|---:|---:|
| 0 | 14 |
| 1 | 16 |
| 2 | 18 |
| 3 | 20 |
| 4 | 22 |
| 5 | 24 |
| 6 | 26 |
| 7 | 32 |
| 8 | 40 |

These are minima of necessary inequalities over permissive finite states.
They are not graph-existence assertions or claims that equality occurs.

## Chain inequality

Write the intermediate block orders as w_1,...,w_m. Every nine consecutive
blocks contain one of order at least fourteen, giving

    sum_i w_i >= 2m + 12 floor(m/9).

For the stronger asymptotic inequality, partition the chain into small runs
each followed by one large block, with at most one final uncompleted small
run. Every completed group with r+1 blocks has total order at least
26(r+1)/7 by the table. The final run has r<=8 and order at least 2r, hence

    2r >= (26/7)r - 96/7.

Summing yields

    7 sum_i w_i >= 26m - 96.

Retain previous bounds when stronger, and round to an even integer because
every intermediate order is even:

    sum_i w_i >= max(2m, 2m+12floor(m/9),
                      (13m-40)/4, (22m-64)/7, (26m-96)/7).

The earlier 3m-8 bound can also be retained, though it is weaker than the
listed asymptotic bounds in the main range. None of these inequalities
bounds the chain length above or forces a chain in a general counterexample.

## Reproduction

    python3 -I research/twelve_blocks/transfer.py 12 > research/twelve_blocks/transfer12.json
    python3 -I research/twelve_blocks/family_analysis.py
    python3 -I research/twelve_blocks/graph_check.py

The final command uses a temporary C++17 backend for its independent DFS;
it requires a C++ compiler in addition to Python. No downloaded Python
packages are required. Full states, size words, and arithmetic witnesses
are in `transfer12.json`.
