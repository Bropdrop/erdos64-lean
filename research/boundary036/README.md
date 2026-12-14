# Two disjoint paths, separating pairs and long bridges

Suppose Erdős 64 fails. The
[return reduction](../boundary034/rotations/BRIDGE.md) supplies
a dyadic-free graph $H$ with terminals $x,y$, a 3-connected
completion $J=H+xy$, and a real exterior path to close simple
terminal paths. Degrees away from the terminals can be arbitrary.
Write $D$ for the longest simple terminal length.

**Main result.** For some absolute $c>0$, the number of separating
vertex pairs in this $H$ is
$$
                        O(D\exp(-c\sqrt{\log D})).
$$
This includes pairs sharing a pole and pairs that cross. It
rules out linear growth in $D$, even if the number of vertices
off a longest path is much larger than $D$.

## Why two paths help

1. In a piece with a pair at each end, take two disjoint simple
   paths across the piece and count their lengths **together**.
   Either permutation of the ends works. Under the
   [four-terminal hypotheses](double/README.md), including four
   interior vertices or more, these totals vary. The
   [modulo-four argument](double/MODULAR.md) supplies a connection
   of length two when all totals agree modulo four.
2. The [order identity](double/EIGHT.md) proves that the gcd
   of differences is in $\{1,2,3,4,6\}$. Freezing one path and
   maximizing the available graph for the other controls the
   positions of three contacts. For any surviving gcd one can
   close the two paths at the right residue for a common
   sequence of powers of two.
3. Across a [chain](path/README.md) all choices of the two
   paths in different pieces concatenate. A cap at each end
   gives **one simple cycle**. The sumset theorem and a
   density estimate bound the number of pieces by
   $O(M\exp(-c\sqrt{\log M}))$, with $M$ the sum of their
   maximum totals. In particular the average total cannot
   stay bounded along arbitrarily long chains.
4. [Counting pairs](poles/COUNT.md) gives $M\le2D$ for the
   chain extracted in the return reduction. The
   [pole and distance argument](poles/README.md) gives further
   bounds on attainable lengths, including $D\ge4d/3-20a-4$
   for shortest length $d$ and maximum bridge span $a$.

## What remains on long cycles

For $G=J$ or $G=J-e$ dyadic-free with $J$ 3-connected,
[localizing the chain bound](path/LOCAL.md) shows that for
every $0<\epsilon<1$, every sufficiently long longest even
cycle of length $n$ in $G$ has at least $n^{1-\epsilon}$
vertices incident with bridges of span greater than
$\exp(c_\epsilon\sqrt{\log n})$ for some $c_\epsilon>0$.
A bridge is a chord or a component outside the cycle together
with its incident edges to it. Span is the length of a
shortest arc covering its attachments. There are also a
uniform cutoff estimate and a terminal-path version with
explicit conditions on the return and parity.

* [Ordered contacts](long/README.md) have a
  [density bound and sharpness example](long/DENSITY.md).
  That example has degree-two vertices.
* [Partitions into induced paths](long/PARTITION.md) with
  weakly ordered contacts between interiors must have many
  paths. An [interval packing argument](long/HAMILTON.md)
  therefore forces many simultaneous independent shortenings
  in the Hamiltonian case, and gives a disjunction for cycle
  partitions. The attainable arithmetic progression can
  still miss every power of two.
* In cubic graphs with large girth, [contact triples](contacts/README.md)
  bound the gap below the longest terminal length and below the
  circumference. The [order threshold](contacts/ORDER.md)
  becomes automatic for the stated large parameters.

## Formal status

[IntervalChain.lean](../../Erdos64/IntervalChain.lean) proves three
theorems about chains of runs of **actual even simple cycle lengths**.
They ensure a specified or unspecified dyadic hit when jumps are
small and quantify the jumps required to miss successive powers.
The [independent statement](../../ChainChallenge.lean) and
[verification record](../../verification/research036/README.md)
give the exact hypotheses and audit. The earlier
[sumset theorem](../boundary035/sumset/README.md) supplies the
arithmetic interval used in the graph argument. The structural
results above are written proofs. No finite search or
classification is needed for the new arguments.

The general conjecture remains open. A large set of attachment
vertices can lead into one component. Neither disjoint interior
routes nor the requisite lengths follow from the count alone.
See [continuation](../../docs/CONTINUATION.md#after-counting-separating-pairs).
