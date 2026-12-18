# Switching between paths at unequal positions

Checkpoint 008, following [the fixed-position result](LAYERS.md).
Throughout, a power path has length 2,4,8,… and a dyadic cycle has
length 4,8,16,… . All graphs are finite and simple. No step needs
a three-edge component, regularity, a cycle factor or the order-64
computation.

## Results and limit

* Two arbitrary simple paths admit an exact test for whether their
  union contains a simple dyadic cycle. It uses the two orders and
  distances of common vertices, allows reversed segments, and can
  switch paths more than twice. [Splice.lean](Splice.lean) proves
  cycle construction lemmas. The counting and completeness argument
  below is written.
* In the [two-deficit minimum](CHECKPOINT.md), suppose the terminals
  have disjoint neighborhoods. Let U be the edge union of **all** power
  paths between them. If they all have length eight, U has either two
  distinct odd cycles of total length at most 16, or **both a six-cycle
  and a cycle of length 10, 12 or 14**. This allows arbitrary shifts at
  intersections. In particular at terminal distance 5–8, excluding
  these two alternatives forces a power path of length at least 16.
* If the power lengths are four and eight, the same dichotomy holds
  with the following adjustment. With no such odd pair, either U has
  at least two distinct even cycle lengths at most 16, or U is one of
  just three explicit graphs, up to relabeling. In the two-block case
  we force another power path of length at least 16 with interior
  entirely outside U. It has endpoints in U, which may differ from
  the terminals.

The structural proof is in [CHAINS.md](CHAINS.md), including the
general result for arbitrary maximum power M. The separate
[opposite-path argument](OPPOSITE.md) shows that at distance seven
a terminal itself lies on a 3-, 5- or 7-cycle unless a power path
reaches 16. The local examples do not satisfy the deficit bound.
These are necessary conditions. The unrestricted existence of a
successful switch or any other dyadic cycle remains open.

## One switch at each end of a segment

Let p and q be simple paths. Record all pairs (i,j) with p[i]=q[j],
using edge distances starting at zero. Choose two records (i,j) and
(i',j'). If no record lies in the open rectangle between them, the
two segments have disjoint interiors. Simplicity also prevents
an endpoint from appearing internally. Their union is a simple
cycle if
```
                 |i−i'| + |j−j'| ≥ 3.
```
That sum is the exact cycle length. Orient both segments from their
first common endpoint, reversing one if necessary. This is the
application of `OzzySplice.box` to the two paths starting there.
It needs no relationship between the remaining lengths.

For paths starting together with different first edges, let r be
the minimum positive sum of positions of another common vertex,
if any. Its two prefixes always satisfy the test, since any common
interior vertex would give a smaller sum. Thus if r is a power, a
dyadic cycle passes through the start. For paths x to y ending
differently too, let s be the largest sum at an interior meeting.
The two extremal choices give cycles through x and y, respectively,
whose lengths sum to
```
                    length(p) + length(q) − (s−r).
```
Neither visits the other terminal. The cycles can overlap. Lean
proves `least_hit`, `dyadic_hit` and the upper bound `two_ends` for
any two ordered internal meeting sums. Applying the minimum result
in both directions gives equality at the extrema.

## All switches

Color every edge of p red, and the remaining edges of q blue.
This convention assigns common edges exactly once. For each even
nonempty subset S of common vertices perform the following test.

1. Sort S along p and join consecutive pairs (1,2), (3,4), … by
   the corresponding red segments. Repeat along q for blue.
   Reject if a proposed blue segment uses a red edge.
2. Reject if any selected red and blue segments share an interior
   vertex. The consecutive pairing already prevents any chosen
   vertex of S being used internally.
3. Regard both pairings as edges on S, retaining multiplicities.
   Require that this graph is connected. Sum the absolute index
   differences of all pairs in both orders. Accept for the desired
   problem if this sum is a power of two at least four.

Indeed each switch has one incidence of each color. The connected
pairings form a single alternating circuit. All segment interiors
are fresh and all edges are distinct, so the lift gives one simple
cycle of the stated length. In particular this works when two
segments alone could never produce that length. In Lean,
`Segments` records each path segment by its list of arrivals
(excluding the starting vertex). The list for a new segment has
to be disjoint from the previous arrivals. Given the ordered
segments around the circuit, `switch_cycle` proves simplicity and
the exact dyadic length. Constructing that order from the two
pairings and establishing the disjointness are written steps.

Conversely any simple cycle in the union uses both colors since
neither path contains a cycle. Its changes of color give S.
The red pieces must pair consecutive switches along p, since
they have disjoint interiors, and the first switch has no partner
to its left. Repeating after each pair proves this for all of p,
and likewise for q. The tests therefore recover every cycle once.
With k common vertices there are at most 2^(k−1)−1 candidate sets.

For example take paths
```
    0 1 2 3 4
    0 1 3 2 8 9 10 11 4
```
No empty rectangle gives a dyadic cycle. Switch at 1,2,3,4.
The red pairs are 12 and 34, and the blue pairs are 13 and 24.
The resulting cycle is 1–2–8–9–10–11–4–3–1. This example tests the
general path lemma only.

## Verification

From the repository root run the normal entry point. For the separate
Lean build use the [OrdinaryEG setup](DEVINE.md#replay) and set d
to the absolute directory of this note.

    python3 scripts/verify_lean.py --fetch-cache
    cd "$d"
    build=$(mktemp -d)
    export LEAN_PATH="$build:$LEAN_PATH"
    lean -o "$build/Splice.olean" Splice.lean
    for name in box least_hit dyadic_hit two_ends short_chain consecutive switch_cycle
    do
        printf 'import Splice\n#print axioms OzzySplice.%s\n' "$name" | lean --stdin
    done
    python3 -I check_splice.py
    python3 -I check_opposite.py
    python3 -I check_exits.py

[check_splice.py](check_splice.py) independently enumerates all
simple cycles in each union and compares **edge sets** to the test,
including nonpowers. All possible partial identifications of interior
vertices were tried for the displayed pairs of lengths. The endpoint
pairs are fixed. The counts in the last two columns are numbers of
unions containing a dyadic witness, counting each union once per
labeled identification.

| Lengths | Identifications | Simple cycles | Two switches | Any switches |
|---|---:|---:|---:|---:|
| 2 and 4 | 4 | 5 | 2 | 2 |
| 2 and 8 | 8 | 13 | 4 | 4 |
| 2 and 16 | 16 | 29 | 6 | 6 |
| 4 and 8 | 358 | 1,851 | 245 | 260 |
| 4 and 16 | 3,406 | 23,075 | 2,385 | 2,520 |
| Total | 3,792 | 24,973 | 2,642 | 2,792 |

All 150 extra cases use four switches. This is a test of the
construction on paths, with no pretense that the unions are
minimum counterexamples. The 1,000 remaining identifications
actually have no dyadic cycle in their two-path union.
