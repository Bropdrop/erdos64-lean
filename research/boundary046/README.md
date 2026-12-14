# Planar cycles, seven regions and the exterior replacement test

Starting revision `41ef97bbb250963634bb4ab488ac259ee45c5d30`.
The general Erdős–Gyárfás conjecture remains open here.
A dyadic cycle means a simple cycle of length $2^k$ for $k\ge2$.
Degree deficit means $\sum_v\max(0,3-\deg(v))$.

## Planar result at every order

**Every nonempty finite simple cubic planar graph has a simple
cycle of length 4, 8, 16, 32 or 64.** There is no connectivity
assumption. The [cubic wheel proof](wheel/README.md) handles
all four passage intervals of the previous reduction. Its
computer-assisted step checks a finite table of integer
transfers on the dual. It even forces these lengths avoiding
one entire prescribed site in the primitive cubic construction.

The [extension](gaps/README.md) allows arbitrary degrees in
a nonempty finite simple planar graph of minimum degree at
least three if two configurations are absent.

* A triangle through a vertex of degree at least four.
* Two vertex-disjoint triangles joined by an edge and a
  two-edge path with internal vertex of degree at least four
  outside the triangles, using distinct ends on each triangle.

In particular the conclusion holds if no high vertex is on a
triangle or a 5-cycle. The proof allows deficit at most two on
a common face. It uses the [four-piece reduction without a degree
ceiling](irregular/README.md), a [mixed cut and detour argument](irregular/NINE.md)
and a second transfer table accounting for nontriangular dual
faces. A [more restrictive version](irregular/PLANAR.md)
uses just the first table.

[Heckman and Krakovski](https://doi.org/10.37236/3252),
Electronic Journal of Combinatorics 20(2), P7 (2013),
[Theorem 1.1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i2p7/pdf)
prove the result through 128 with 3-connectivity in the
cubic planar case. Their suggested upper bound of 16 remains
open here in that setting. See [previous attribution](../boundary045/README.md#prior-work).
The [triangle-free planar proof](../boundary045/planar/TRIANGLE_FREE.md)
already gives 4, 8 or 16 in that class. We make no priority claim.

## How to use the surviving regions

1. The rooted claim proposed in packet 045 has a
   [seven-vertex counterexample](obstruction/README.md#what-failed).
   It retains three deficient ports. It cannot refute Erdős 64.
2. The [seven-region reduction](obstruction/README.md) absorbs
   the exception and two irregular ones. A graph of minimum
   degree at least three missing 4, 8, 16 and 32 must contain
   a subdivision of a 3-connected graph with only trivial
   three-edge cuts. Its order is at least **20 if cubic**, and
   **15 otherwise**. The proof also gives the actual regions
   on that core after deleting one vertex, with exact intervals
   on all simple cycles there. If 64 is missing too, a cubic
   core must be nonplanar.
3. [Cubic enumeration](small/README.md) handles every rooted
   connected triangle-free cubic graph through order 18 starting
   at eight. A [simultaneous incidence criterion](small/README.md#simultaneous-choices-on-any-family-of-these-six-cycles)
   for two types of six-cycles has no order bound. The
   [irregular check](obstruction/README.md#irregular-coverage)
   runs through order 14. These orders include the deleted
   root. They place no upper bound on the original graph.
4. For a globally minimum graph at deficit two, a
   [replacement test](obstruction/EXTERIOR.md) uses all simple
   paths in the exterior at once. It eliminates two exceptional
   regions as whole three-edge shores. The third requires
   two exterior paths with no shortening by one through five.
   There is still the case of no nontrivial three-edge cut.

## Signed costs

For a cycle with full passage interval $[a,b]$, its signed
cost $2a-b$ must be at least three in a dyadic-free expansion.
A [parity correction](core/README.md) using the Edmonds–Johnson
$T$-join theorem gives a polynomial search for any violation.
It gives both an exact finite bound and a strict asymptotic
improvement via the [path theorem](../boundary044/README.md).
For example in any sufficiently large 3-connected cubic graph
on $n$ vertices with the original four replacements, there is
a dyadic cycle whenever $3r+17w\ge(3/2-\delta)n$ for some
absolute $\delta>0$, with $r,w$ counting original regions of
order 7 and 15. The threshold is non-effective.
See [unbounded degrees](core/IRREGULAR.md), the [local form](core/LINEAR.md)
and [exact costs for the seven-region version](core/SEVEN.md).
An interval of higher cost can still meet a power.

## Proof and replay scope

[Lean](../../Erdos64/CircuitCosts.lean) checks interval attainment,
the four-piece signed identity, the conditional simple-cycle
implications and the tetrahedral triple classification.
The [independent specification](../../CircuitCostsChallenge.lean)
includes the actual graph predicate. The structural proofs,
the assignment of regions and the plane arguments are written
mathematics. They rely where indicated on finite checks by
external programs. No solver is needed for replay.

Run `python3 evidence/replay_boundary046.py` with Python 3.10+
and a C++17 compiler at the repository root. The script compares
both wheel checks, both rooted enumerations and the terminal
spectra against their exact recorded outputs. Each order can
be verified independently in the graph generators. The
[verification record](../../verification/research046/README.md)
and [continuation](../../docs/CONTINUATION.md#after-the-seven-region-reduction)
distinguish the results from the remaining proposition.
