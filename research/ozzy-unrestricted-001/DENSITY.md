# Necessary changes inside a cover of the 106-vertex graph

Consider **any** positive n-sheet permutation cover of the
[106-vertex graph](LIFTS.md). Assume the cover contains no simple cycle
of power-of-two length. It need not be connected. Call a sheet of a
piece mixed if its component in the restriction to that piece has
degree greater than one. Equivalently some walk inside that piece
returns to its starting base vertex on a different sheet. Transport along any path in the
piece gives the same counts at all starting sites.

Let M count mixed sheets over the seven 15-vertex pieces F, out of 7n.
Count a component of degree d with multiplicity d. Let B count the sheets
among those 7n in components of degree at least eight **and** nonabelian
internal action. Let T count mixed sheets over the individual seven-vertex
beads, out of 14n. Then

    22 M ≥ 97 n + 21
    16 B ≥ 11 n + 15 + 15 (7 n − M)
     8 T ≥ 23 n + 42.

In particular, more than 97/154 of all piece sheets must mix internally.
Changing the permutations on edges between pieces cannot suffice.
This is a constraint on one family of potential counterexamples.
The first inequality and the third for n ≥ 8 use elementary paths
in the small graphs. The second uses the [computer-assisted ring
analysis](RINGS.md), which also excludes n < 8.

## Counting on a circuit

Use the eight-vertex quotient from [the construction](LIFTS.md). A word
such as 04325 denotes a simple quotient cycle with the closing edge
understood. A turn selects a pair of ports in one piece. At each turn,
in each component, choose one family of simple base paths realizing
all **vertex counts** in an integer interval [a,b]. Require the
transport from entry to each common site to agree on all paths using
that site, as a map on sheets of the component. This includes the exit.
A single shortest path used uniformly is always admissible. Count the
singleton as [1,1].

As in [the ring proof](RINGS.md#closing-a-lift), one lap permutes the n
sheets. An orbit of m laps gives simple cycles of every length between
the sum L of the lower endpoints and the sum U of the upper endpoints
along these laps. One outgoing edge per turn accounts for using vertex
counts. The transport condition prevents collisions between laps. The
families may be chosen afresh for each circuit. Within a circuit choose
them uniformly per component and turn, before following the orbits.

The slack of a turn is b−2a. Hence the total on one orbit is U−2L.
If no power occurs then U is strictly less than the smallest power P
at least L. In these circuits L≥3, so P≤2L−2. Indeed P/2<L and P/2
is integral. The slack is at most −3. If L=20m, P/2 and L are
multiples of four, giving slack at most −9. If L=18m, both are even,
giving at most −5.

Sum over **all** orbits. Each turn in the circuit then uses every
entry sheet exactly once, since every partial lap is a bijection.
There is at least one orbit, so the sum is at most the corresponding
negative bound for one orbit.

## Whole pieces

Take 04325, 05216 and 13476. Each F occurs twice, each turn in F uses
port 14 and the third circuit alone uses the singleton. An intact
degree-one piece offers [4,15], slack 7. On a mixed component take
a fixed shortest path [4,4], slack −4. The three lower lengths per
lap are 20, 20 and 17. The total over all circuits therefore satisfies

    7 · 14n − 11 · 2M − n = 97n − 22M ≤ −9 − 9 − 3.

The standalone [Lean proof](CoverDensity.lean) derives the stronger

    22 M ≥ 97 n + 9|X| + 9|Y| + 3|Z|,

where X,Y,Z are the lists of orbits for these three circuits. It assumes
positive lap counts, n total laps on each circuit, the intact-turn count
identity, and absence of a power of two in each supplied interval. The
graph construction and the proof that all these lengths occur are written.
Run `lean CoverDensity.lean` with Lean 4.35.0 from this directory.

For a sharper finite bound define D(c,0)=0 and, for n≥1,

    D(c,n) = max over 1 ≤ m ≤ n of
             D(c,n−m) + floor((P(cm)−1−cm)/11),

where P(x) is the least power at least x. Each intact turn adds 11
to the width of the available interval, so D bounds the total number of
intact turns in a circuit with lower length c per lap, by partitioning
its sheet count among the orbits. Thus

    M ≥ 7n − D(20,n) − floor(D(17,n)/2).

For instance a 402-sheet counterexample would need at least 1,791
mixed sheets of F out of 2,814. The 42,612-vertex graph has none.

## Large nonabelian components

Take 04316, 0475, 0523476, 123 and 12576. Every unordered turn at every
quotient vertex occurs exactly once. At a fixed F the three slacks sum
to 17 for an intact piece, using [6,15], [4,15], [4,15]. The sum is
at least two on a mixed component that is abelian or has degree at
most seven, by [the local interval tests](RINGS.md). On the remaining
components, using fixed shortest paths gives −6−4−4 = −14. The singleton
contributes −3 per sheet. Hence

    17(7n−M) + 2(M−B) − 14B − 3n ≤ −15.

This yields the stated bound on B. In particular B cannot be zero.

## Individual beads

Use 0475, 0476, 0576 and two copies of 123. On a turn between 6 and 13
use the join between sites 2 and 9. For turns using 14 go directly to
14 from the relevant bead's site 5 (or the reverse). These routes
use each bead exactly twice. Each intact bead
contributes [3,7], slack 1, and each mixed bead [3,3], slack −3.
Choose these families per bead component. The fixed joins are
bijections, so the same transport argument applies. Each use of site
14 or the singleton contributes [1,1]. There are two visits to 14
and three to the singleton across the five words. The lower lengths
per lap are 17, 19, 17, 18 and 18.

Here U−L is divisible by four. Write L = P/2 + d for the same P as
before, so d ≥ 1. Then U−L ≤ P/2 − d − 1. Since P/2 is divisible by
four, this gives U−L ≤ P/2 − 4 and slack at most −4−d. For L=18m
the difference d is even. Summing gives

    28n − 8T − 5n ≤ −5 − 5 − 5 − 6 − 6.

One can sharpen the constant. The bound on B already implies n ≥ 8.
Call the negative of total slack the loss. For each of the five
circuits the loss is at least twice its per-orbit minimum if it has
two or more orbits. Even for a single orbit it is at least twice
that minimum if d ≥ 8, since 4+d ≥ 12. The only exception could be
a single n-lap orbit with cn−7 ≤ P/2 < cn for c in {17,18,19}.
These three windows are disjoint for n ≥ 8 and their union lies in
[17n−7,19n), which contains at most one power of two. So only one
value of c can be exceptional. Doubling the total minimum of 27
and allowing at most two exceptions costing at most six each gives
a total loss of at least 42. This proves the final bound.

Run [check_density.py](check_density.py) with `python3 -I check_density.py`
to check the three circuit lists against the original input, enumerate
the short path ranges and reproduce the numerical recurrence through
402 sheets. It also computes the least total loss allowed by the integer widths for
the bead test through the same bound and checks the two final 64-cycles
from the ring enumeration. The three displayed inequalities hold for all n.
