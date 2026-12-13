# Cyclic order and simultaneous choices

Work from [f430d8b](https://github.com/Bropdrop/erdos64-lean/commit/f430d8b2d7d4223e220e57d2fb89af4b6b6ae3fb).
This packet gives new written arguments, including finite checks.
The [previous Lean results](../../verification/research013/README.md)
supply arithmetic and simple-cycle criteria. No new Lean theorem
is claimed here. The general Erdős–Gyárfás conjecture remains open.

## How minimality forces compatibility

Take a [minimum failure with total deficit at most one](../../docs/TERMINAL_SELECTION.md)
of order $n$. An ordinary counterexample would ensure its existence.
Choose the most vertex-disjoint cycles possible, then minimize
their total length. Write $b$ for their number. This choice is
permitted in [the supply theorem](../boundary013/README.md).

1. [Switching cycles](orders/README.md) limits any vertex-disjoint
   family to three links internal to one block and eight per pair.
   Among length-$L$ links there are no internal links on blocks
   longer than $2L$ and at most four between blocks whose lengths
   sum to more than $10L$. For direct edges the bound per pair
   improves to three.
2. [Selecting short intervals](WINDOWS.md) then forces a ring
   whenever $f>(5L+288)b$ disjoint length-$L$ links are available.
   The ring uses a power-of-two number $k\ge4$ of distinct blocks.
   There are two arc choices at each turn, and **all $2^k$ choices**
   lift to simple cycles. The largest resulting length exceeds
   twice the smallest. For direct edges $f>54b$ suffices with a
   weak factor-two bound. If the ring is absent above the relevant
   threshold, the chosen intervals produce a smaller dyadic-free
   graph of minimum degree three, contradicting minimality.
3. Without a supplied link family, either such a ring exists
   with $1\le L\le337$ or $n<16\,643\,170b$. In the second case
   there are more than $n/33\,286\,340$ disjoint cycles of length
   at most $33\,286\,340$. The constants are deliberately loose.
   The general form permits prescribing a divisor for every short
   turn distance and increasing the ratio of extreme lengths.

## A power-of-two link length and the common-divisor obstruction

The [outside forest theorem](forest/README.md) forces at least
$n/157\,290\,120$ disjoint links of one length in $\{1,2,4,8\}$
for **every maximal** cycle collection. The proof uses a finite
tree recursion and contact check with no degree ceiling.

For the optimized collection this gives a [stronger alternative](THETA.md).
If $n\ge51\,591\,159\,360 b$, the compatible rings can be
chosen in one system with that power-of-two link length $L$.
Three actual simple cycle lengths satisfy $x+y-z=2L$ for every
common choice of the internal turns of a theta. This rules out
a common odd divisor of all lift lengths. Distinct odd divisors
can still occur.

## Exact successes beyond the interval test

* [Crossing links](CROSSINGS.md) allow independent two-link changes
  even when no pair of shorter arcs can be used together. On a
  $3M$-cycle, $M\ge8$ a power of two, the sharp sufficient number
  of pairwise crossing chords of a common directed odd span is
  $M/2-1$. The proof includes the examples just below threshold.
* [Alternating gaps](CIRCUITS.md) turn arbitrary orders with even
  contact counts into a bipartite incidence graph of circuits.
  Induced trees and cycles with inconsistent orientations support
  independent additions. This forces dyadic cycles for specified
  infinite families of Hamiltonian graphs with a chord matching.
* [Two ordered paths](bands/README.md) give finite sufficient
  conditions at arbitrary graph orders. For a direct matching,
  every permutation interval of size two through thirteen forces
  a simple cycle of length 4, 8, 16 or 32. There are separate
  certificates for links of lengths two and three, repeated
  targets, and contacts across a single cut.

## What still fails

Even the unique maximum packing can have a long compatible ring
with all lifted lengths divisible by three, as shown by the
[control](WINDOWS.md#a-control-even-with-a-unique-maximum-packing).
Its degree-two vertices violate the minimum hypothesis.
In a minimum, an incidence at each ordinary vertex outside the
selected links remains available, possibly leaving the block.

Two issues remain. For the large-ring alternative one must force a
power in the actual subset sums, or use the other incidences to
contradict failure for **every** admissible interval selection.
In the many-block alternative, a linear packing of short cycles
does not say how they connect. One must still obtain a suitable
ring, a terminal path or another contradiction from those contacts.
No argument here discards either case.

## Verification

Run the following from the repository root with Python 3 and a
C++17 compiler.

    python3 evidence/replay_boundary014.py --output /tmp/boundary014.json

The [forest checker](forest/check.py) exhausts the rooted tree states\nand the local orderings of up to five contacts.\nThe [order check](orders/check.py) exhausts the specified symmetry
classes. The [path checker](bands/check.py) regenerates and verifies
20 certificate streams. As a regression check,
[crosscheck.py](crosscheck.py) compares the crossing formulas to
direct enumeration on every base order 4 through 12, taking every
even-sized subset of at least four contacts, paired in opposite
positions in their cyclic order, with link length one or two.
It starts paths at their least vertex, extends only to unused
larger vertices and tests closure. It also checks the sharp
examples and the next chord count at $M=8,16,32$. This finite
comparison is separate from the proof for all orders.
