# Long detours, separating pairs and consecutive cycle lengths

The [return reduction](../boundary034/rotations/BRIDGE.md) applies
if the original conjecture fails. It produces a graph $H$ with two
degree-two terminals $x,y$, other degrees at least three, an odd
cycle, a 3-connected completion $J=H+xy$, and an actual return
outside $H$. Choose any longest simple terminal path of length $D$.
A bridge is a chord or a component outside that path together with
its incident edges to the path. Bound all differences of attachment
indices of a single bridge by an integer $a\ge2$.

## What a counterexample would have to supply

For each two-edge cut of $H$ with both sides nontrivial mark the
crossing position on the path. For each vertex of degree at least
four in a separating pair of $H$, mark its position, or any one
attachment of its bridge if it lies off the path. Let $s$ count
the maximum number of marks one can select at mutual distances
at least $a$. For **every** choice of marks and every actual
return length $t$, a dyadic-free graph must satisfy
$$
                    D < 108a^2+48a(s+1)+3t .
$$
In particular if $D\ge216a^2+6t$ then $s+1>D/(96a)$. This
allows arbitrary internal degrees and any number of layers.
The proof needs no classification or search.

* [Three connections](path/SEPARATORS.md) give a short distance
  bound away from these marks. Overlapping cycles near each end
  permit two choices of how to join the connections, keeping the
  resulting path simple.
* [Crossing detours](path/README.md) and [interpolation](path/EXCHANGE.md)
  fill the entire integer interval $[d+12a^2,D-12a^2]$ for
  $D\ge24a^2$, where $d$ is the terminal distance. A sharper
  conclusion in the cubic single-layer case with return edge
  forces a bridge of span at least $\sqrt{(D-3)/114}$ for large $D$.
* [Three residues modulo four](switch/README.md) occur even without
  a span bound. [Off-path components](ports/README.md) constrain
  individual detours and the gap below the longest length.

## The part checked in Lean

[The sumset proof](sumset/README.md) gives a consecutive interval
of sums with explicit choices, and lifts the result to consecutive
lengths of Mathlib simple cycles under the stated path hypotheses.
See the [proof](../../Erdos64/TerminalSumset.lean), the independent
[statement](../../SumsetChallenge.lean) and the
[verification record](../../verification/research035/README.md).
All graph arguments in this packet beyond those statements are
written proofs. In particular the construction of compatible
regions in an arbitrary graph is outside the Lean comparison.

[Pairs of layers](sumset/PAIRS.md) improve the earlier bounds for
many small layers. The [single-layer gcd theorem](sumset/SINGLE.md)
uses the separate global **two-deficit** minimum, with distinct
selected attachments and layer order at least three. One cannot
apply that stronger minimality to the subgraph with a return.

## Other uniform restrictions

* [Every large even cycle](path/CYCLES.md) has many vertices
  missed by short chords with cubic ends. This includes cycles
  in $H$. There is also an [inequality for every partition](path/PARTITIONS.md)
  based on a [chord packing bound](path/PACKING.md).
* In ordinary and one-deficit minima of order $n$, the number
  $h$ of vertices of degree at least four satisfies
  $n-3h=\Omega(n^{7/19})$. See the [explicit estimate](flow/README.md),
  [stronger exponent](flow/CHANNELS.md) and
  [limitations of spacing alone](flow/LIMIT.md).
* The [gap below the circumference](gap/README.md) is less than
  a third of the circumference in 3-edge-connected cubic graphs
  without four- or eight-cycles. [Higher cyclic connectivity](gap/high.md)
  gives another bound under a girth hypothesis.
* [Simultaneous returns](girth/README.md) constrain the first
  dyadic scale above the girth. [Repairing the ports](girth/REPAIRS.md)
  rules out lower-scale repair witnesses in specified cubic cases.

These results do not force a dyadic total in all graphs.
[Continuation](../../docs/CONTINUATION.md) records the outstanding
cases and the distinction between an interval and a dyadic hit.
