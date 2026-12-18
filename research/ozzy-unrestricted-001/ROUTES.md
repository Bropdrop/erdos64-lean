# Forcing a sum just below a power in every double theta

Assume the double theta of CHAINS.md. An exterior path uses only
edges outside its 15-vertex diagram U. Chords count as exterior
edges. The ends are ports, and the interior may visit q or Q since
these can have extra degree. The other six ports r,s,R,S,p,P have
only one exterior incidence each.

**Claim.** There exist one, two or three mutually vertex-disjoint
simple exterior paths between distinct ports with total length

    2^j − d,     j ≥ 4,    3 ≤ d ≤ 10.

Their pairing, any internally visited ports, and d must occur together
in the last column of routes.txt. In particular the total is at least
six and belongs to one of the integer intervals [6,13], [22,29],
[54,61], and so forth. This is a constraint on a system of actual
paths. It does not force a complementary route in the original graph.

## Patches

For patch r use six row vertices with neighborhoods as follows.
The columns are r,s,q,R,S,Q,i,j where i,j are new vertices.

    p   q i
    P   Q j
    A   r s q
    B   R Q i
    C   R S j
    D   r i j

For patch s replace only the final row by s,i,j. For patches R,S
interchange upper and lower case on all eight ports of r,s
respectively (and interchange new labels i,j). No other row or
column labels are shared with the exterior. Each patch has 14
vertices, no local dyadic cycle, and deficit two after counting
one exterior incidence at each port. All of the actual exterior
is retained, including chords. The patches introduce no duplicate
edge since the only port-to-port edges are the old pq and PQ.
Thus the new graphs are smaller than H by one and each has a
dyadic cycle by minimality. It cannot lie entirely outside the patch.

## Recording a forced cycle

Take maximal exterior segments around the cycle. They have disjoint
vertex sets by simplicity. Record the pairing M of their endpoints
and the subset W of q,Q visited internally. With four pairs allowed
there are 1,300 states. For each state compute all possible totals
of local edges completing the segments to one simple cycle. The
routine table walks around from the first pair, trying every order
and orientation of remaining pairs, using all simple local paths
between successive pairs. It reserves the endpoints from the start
and rejects repeated local vertices and visits to W.

Do the same for the old U and for its quotient merging x,y. The
latter has no dyadic cycle using an exterior edge, since any such
cycle would exist in H or open to a power terminal path outside U.
Thus a forced cycle uses a local total absent from both old tables.
Its pairing of the local paths is free to change in the comparison.
Patch r has 44 such states (12 single, 26 double, six triple).
Patch R gives the same counts. The other two give 49 each
(10 single, 29 double, ten triple). None uses four passages.

## Removing short outcomes

For every remaining local total d, try 4 and 8 as cycle length.
Distribute W internally along the exterior paths in all orders
and split the exterior total among the resulting segments in
every positive composition. A unit segment must be a chord.
Test these short segments with the entire prescribed chord set
in both old graphs, using fresh vertices for all nonport interiors.
Reject impossible cubic degrees and any newly formed dyadic cycle,
checking all simple paths between edge ends at each insertion.
Fresh labels are valid since the original cycle was simple.

The 22 possible chord sets from check_exits.py comprise the empty
set, sixteen one-chord sets and five two-chord sets. Choose the
first patch in order r,R,s,S that rules out all short cases for the
actual set. The check finds one for every set. The only local
totals outside [3,10] left in the tables are 11 in two states in
each of s,S. They have W empty. In every case where the patch
was selected, some endpoint with one exterior incidence has a
prescribed chord to a vertex different from its paired partner.
It cannot take that chord and continue, since W is empty. This
rules out 11 at any cycle length and proves the claim.

## Replay

    python3 -I check_routes.py > routes.txt

A row lists the patch, consecutive endpoint pairs, internally
visited set W, totals missing from the quotient and totals missing
from both old graphs. A dash means empty. Only states with some
quotient discrepancy are printed. The check is independent of the
replay of ordinary trees and remains outside Lean.
