# A stronger all-order bound for the conditional three-cut chain

15 December 2026. This corollary combines the analytic theorem in
`STEINER_METRIC.md` with the exact transfer certificate of packet 090.
It retains the localized minimal four-shore hypotheses of packet 086.
It does not establish that an unrestricted counterexample contains a chain.

## Exact small-run calculation

Let W_1,...,W_m be the unmarked intermediate regions of that chain. Call a
region small when its order is at most eight, and large otherwise. Orders
are positive and even. Packet 090 classifies every small region and gives
an exact three-frontier transfer recurrence for all their concatenations.
It proves that every small run has at most eight regions and at most
sixteen vertices. A run of eight consists entirely of two-vertex regions.

For each frontier pair, an existing prefix path of length a forbids the
following block from having a corresponding internal path of length
4-a, 8-a, or 16-a when positive: the two paths would form an actual simple
cycle. These exclusions apply in particular to the three paths of a
minimum tree connecting the three input terminals of the next block.

Write their lengths x,y,z. They are positive, satisfy the triangle
inequalities, and have even sum 2*tau. Conversely those arithmetic conditions
describe a three-leaf tree metric, allowing one zero arm when a terminal is
internal. We minimize their sum over this relaxation with the forbidden
length sets. The following large block has deficit six, so its order is
at least max(10, x+y+z-2) by the new Steiner theorem.

The equality exclusion in Section 8 also gives order at least 24 whenever
the three respective shortest-distance lower bounds dominate 7,8,9 after
relabeling. It permits input terminals of internal degree one.

All forbidden lengths are at most 16, so (17,17,18) is feasible for the
relaxed tree-metric problem. Searching even sums through 52 therefore finds
the global arithmetic minimum; no upper bound on the real block order is
assumed. The script retains every possible total size of a small prefix
for each transfer signature and state. It never substitutes one selected
size history for all histories.

| Number r of small regions | Minimum bound on run plus following large region |
| ---: | ---: |
| 0 | 10 |
| 1 | 12 |
| 2 | 14 |
| 3 | 16 |
| 4 | 18 |
| 5 | 20 |
| 6 | 22 |
| 7 | 30 |
| 8 | 40 |

These are minima of necessary lower bounds in a permissive model. They
are not claims that a graph realizes equality in every row. No row with
r=9 survives. The calculation replays 115,181 compressed transitions,
1,376 accepted transitions and 355 nonempty states across depths.

## General chain inequality

Every completed group of r small regions followed by one large region
has total order at least 22(r+1)/7, by the table. Partition the chain into
such groups, leaving a final small run of length r<=8. Its order is at
least 2r, and therefore at least 22r/7-64/7. Summing gives

    7 * sum_i |W_i| >= 22m - 64.

The asymptotic coefficient increases from packet 090's 3 to 22/7. For
small m, retain all previous lower bounds as well:

    sum_i |W_i| >= max(2m, 2m+8 floor(m/9), 3m-8, (22m-64)/7).

The left side is even, so integer rounding can strengthen the numerical
form. This does not bound m or the sizes of large blocks, and it does not
give a smaller graph whose dyadic cycles automatically lift.

## Reproduce

From the repository root:

    python3 research/steiner_metric/verify_frontier_metric.py

The complete raw local templates and transfer function are inherited from
`research/independent090/verify.py`, Git blob
`f20c5329f6fbd97d4a3c680c4e483731ca2f9f55`. The separate original expanded
graph checker was also rerun on this pass and agreed on all 115,181
transitions. The new arithmetic optimization is not a Lean theorem.
