# Short-cycle contacts and a two-terminal exclusion

This packet continues [the density and boundary arguments](../boundary015/README.md)
from [55cb94c](https://github.com/Bropdrop/erdos64-lean/commit/55cb94c).
Erdős 64 is still open in this work. A dyadic cycle is a simple
cycle of length $2^k$ with $k\ge2$. Write $D$ for the sum of
positive deficits from degree three. These are written and
computer-assisted results, separate from the Lean archive.

## What is inconsistent

**At most 23 vertices.** [The finite proof](finite/README.md)
rules out every nonempty dyadic-free simple graph with $D\le2$
in this range, with no maximum degree restriction. Equivalently
for the edge-avoidance application, after deleting **any one**
specified edge of any such minimum-degree-three graph, a cycle
of length 4, 8 or 16 remains. For the ordinary conjecture a
counterexample below order 48 would have to be 3-edge-connected,
and one below order 46 would have to be 3-vertex-connected.
This is a stronger deficit condition than the ordinary problem
at the checked orders. The published ordinary bound through 40
is not a bound for the two-deficit problem.

**Series of two-edge cuts.** In a hypothetical one-deficit
minimum, if deleting any two out of $r\ge3$ specified edges
disconnects the graph, deleting all $r$ leaves a piece of
unbounded size as $r$ grows. More precisely if the largest
piece has order $a$ then $r<20a^3 2^a$. The
[ring proof](RINGS.md) uses smaller rings of repeated pieces
to force interval width and gcd one. If the full interval still
misses every power, nearly all pieces have exact ratio two.
A second, smaller ring then restores either of two possible
powers exactly, using the shortest or the longest paths in all
deleted pieces. This closes the arithmetic obstruction in that
geometry without assuming the pieces are identical.

**Uniform factors.** The [signed sum argument](uniform/README.md)
and [eleven-cycle pivot check](uniform/ELEVEN.md) force a
dyadic cycle if a nonempty graph with $D\le1$ has girth at least
$k$ and a spanning $k$-cycle factor, for $k=11$, all odd
$k\ge1221$ and all even $k\ge2464$. The degree ceiling is
unrestricted. See also [seven and nine](../boundary015/pivot/README.md).

## Which contacts are forced without a spanning factor?

An ordinary counterexample implies a [one-deficit minimum](../../docs/TERMINAL_SELECTION.md).
Fix such a graph on $n$ vertices. It would have to obey all
the following conclusions.

* For **any** maximal packing of disjoint cycles below a sufficiently
  large cutoff, there are linearly many vertex-disjoint links of
  one common bounded power-of-two length. The
  [stationary proof](stationary/README.md) allows cycles in the
  exterior of the packing and vertices of arbitrarily high degree.
  It uses a uniform junction hypothesis supplied by minimality.
  A link in this first conclusion may stay on one block.
* Optimize this bounded packing by maximizing its cardinality
  and then minimizing its total length. [Between distinct blocks](stationary/CROSS.md)
  any vertex set meeting all links up to a fixed dyadic cap,
  testing the powers of two, must carry a positive fraction of
  the degree sum. Thus at bounded maximum degree one obtains
  linearly many mutually disjoint links of one common dyadic
  length **between different blocks**.
* With **no cutoff** on the optimized packing, the
  [chain theorem](chain/README.md) uses just lengths 1, 2, 4
  and 8. It forces a linear matching of cross links of one such
  length, or many two-edge links concentrated at a small set of
  ends. It uses the cyclic order of contacts on triangles,
  pentagons and hexagons as well as the outside forest.

The bounded and unrestricted optimizations need not select the
same cycles. The constants in the stationary theorems are
absolute and unevaluated. The bounds do not give every corner
on every block two usable exits.

## The remaining proposition

It still suffices to force [the tree-distance sum](../boundary015/README.md#continuation)
to be a power of two on one compatible circuit. The new results
force short inter-block contacts in the bounded-degree case, but
those contacts could all occur on blocks too small for the
[positive-density theorem](../boundary015/DENSITY.md).
For arbitrary degrees they may also share endpoints at hubs.
A projected cycle could use several attachment paths inside the
same tree. Their lengths cannot simply be added independently.
The series argument uses a cyclic sequence of two-terminal
pieces and does not establish that every minimum has one.

A precise intermediate target is to prove that an optimized
bounded packing has a family of **vertex-disjoint** cross links
of one common dyadic length with size at least $cn$ for absolute
$c>0$, independently of maximum degree. One would still have
to force compatible turns on the bounded blocks. Even removing
the degree dependence by itself would leave that last question.

## Reproduction

Run the following at the repository root with Python 3 and a C++17
compiler. The full replay recomputes the frontier, reruns each
subtree without saved checkpoints, compares the profiles, and
runs the independent small search and local checks.

    python3 evidence/replay_boundary016.py --output /tmp/boundary016.json

Only the two-terminal search covers a class of whole graphs by
finite exhaustion. The other checkers cover the local objects
specified in their proof documents. The proofs of the reductions,
the infinite arguments and the interpretation of the finite
results have not been checked in Lean.
