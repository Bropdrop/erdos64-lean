# Packet 082 — forbidden thin-layer gaps

15 December 2026. New written general layer inequality with an exhaustive
ten-vertex certificate. Not Lean-formalized or independently reviewed.

## Provenance

Checked heads this run:
- research/odd-descent 666770811c5f20e715207462d431ccf3a34af565
- research/cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
- research/short-arms-067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83
- packet 081 (base) 92b18d0fd415ac06aa9499be49461f71d2d59fb7.

The earlier odd-descent Lean path-packing implications are distinct
from the subsequent written arguments and finite certificates. This
packet reads 067 and 081, and uses 081's radius assignments and bounds
as dependencies; it does not rerun the full earlier archive.

## Theorem (all-scale singleton layer growth)

In a triangle-free cubic graph with no C4 or C8, consider consecutive
BFS layers away from the root, each vertex having at least one
predecessor, and suppose each layer has its full cubic incidences
accounted for by edges to adjacent layers and within that layer.
Suppose every cut between these layers, including the two boundary
cuts, has at least three edges. Then for any n such consecutive
layers their total number of vertices is at least

    2n + E(n),  E(n) = min_{0<=g<=n} max(4g,n-2g-2,0).

In particular E(n)>=max(0,ceil(2(n-2)/3)). Thus the asymptotic
lower bound on average width is 8/3 instead of 7/3 from 081.
The theorem concerns these layers only, not arbitrary BFS layers
without the cut and full-incidence hypotheses.

### Proof

Write m_i for layer width, t_i for the next cut size, e_i for
the internal edge count. The identity
    3m_i=t_(i-1)+t_i+2e_i
implies m_i>=2. A width-two layer has both cuts exactly three
and no internal edges. Three consecutive width-two layers
force a C4: the middle pair shares a predecessor and a successor
because each adjacent bipartite cut has three edges.

Consider a nonempty maximal gap of widths >=3 between two runs
of width-two layers. Its first width is exactly three: the
preceding width-two cut has exactly three edges and each new
vertex needs a predecessor. Both boundary cuts of this gap
have size three. Sum the degree identity over the gap: its total
number of vertices is even, since the number of boundary edges
is six. Consequently its excess over twice its length is even
and positive. Excess two would require either a single layer
of width four (impossible by the predecessor condition) or
two layers of width three. The latter gives the pattern
2,3,3,2, excluded by the following exact certificate.
Thus every internal gap has excess at least four.

If there are g internal gaps, there are at most g+1 runs of
width two, each of length at most two. The number of layers of
width >=3 is at most the total excess E. Therefore
    E>=4g, n<=2(g+1)+E.
These inequalities also hold if there is no width-two layer,
by taking g=0. Minimizing over g gives the asserted formula;
combining the inequalities yields the stated linear bound.
No upper limit on the ambient order or BFS radius is used.

### Complete local certificate for 2,3,3,2

Use vertices (0,1), (2,3,4), (5,6,7), (8,9).
Both width-two layers have no internal edges. The first cut
has exactly three edges; every second-layer vertex has a
predecessor, and each first-layer vertex has at least one
predecessor outside the window, so at most two edges forward.
Relabel to fix the first cut to (0,2),(0,3),(1,4).
Enumerate every three-edge last cut incident to both last-layer
vertices, all subsets of possible internal edges of both
width-three layers, and all subsets of the nine possible
middle cut edges of the required size. Filter exactly for
full degree three at the six middle vertices, degree <=3
at all vertices and a predecessor at each third-layer vertex.
This includes every actual window. It may include boundary
patterns that cannot extend, which is safe for exclusion.

Enumerate every simple cycle in each remaining graph using the
least vertex as root and a visited mask, with no length cutoff.
There are 522 normalized profiles: 306 have a triangle,
192 have no triangle but a C4, and the remaining 24 have neither
a triangle nor C4 but have a C8. No survivor.

An explicit example of the last class has edges
(0,2),(0,3),(1,4),(5,9),(6,9),(7,8),(3,4),(6,7),
(2,5),(2,7),(3,6),(4,5). The C8 restriction is genuinely
needed for this certificate, not just the parity or C4 test.

## Application to packet 067

In packet 081's primitive cubic completion model, singleton
terminal balls are triangle-free and have cut size at least
three after excluding the single terminal incidence into F.
Apply the theorem to layers 6 through r, retaining the earlier
radius-five bound of 14 and the earlier pair/triple formulas.
The new singleton bound is
    f_1(4)=11,
    f_1(r)=14+2(r-5)+E(r-5), r>=5.

Use exactly the same eleven disjoint-ball radius assignments
from 081, without claiming to optimize them again. They
satisfy the previously certified cross-distance inequalities.
The new arithmetic (old -> new lower bound) is:
00000 543 -> 549
00001 537 -> 546
00010 536 -> 545
00011 564 -> 571
00100 528 -> 536
01000 521 -> 527
01001 517 -> 527
01010 516 -> 525
01011 544 -> 553
01100 507 -> 515
10000 532 -> 541

The least is 515, so even cubic order implies at least 516.
This is conditional on 069 and 081 and the specified fragment,
not a global lower bound for the conjecture.

## Replay

    python3 -I research/independent082/verify_thin.py

Actual local run: all 522 profiles excluded; all eleven old
bounds reproduced and new bounds calculated. The standalone
script uses only Python standard library. The radius arithmetic
does not independently verify the metric inequalities from 081.

Local script Git blob 7369dc593d712703c796119b9865f46e0f4ecfa8;
SHA256 5ccf5ca997fa05d68e8285dc333cec4fc714396bd2798c86aa2143182965305e.

## Limitations

The stronger all-scale growth inequality is the main result;
the modest order improvement does not close the unbounded
exterior problem. No Lean proof or external review, historical
priority claim, or unrestricted solution. The next structural
target is whether repeated narrow layers yield a reducible
separator or compatible routes rather than merely growth.
No paid API submission, Codex use or merge performed; the
recorded exhausted credit diagnosis remains unresolved.
