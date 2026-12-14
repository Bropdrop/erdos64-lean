# Single links, large branches and exact paths

Resumed from `030179bdca7a15a44a3004dea94df45766f931e3`.
Erdős 64 remains open. In the cubic results $Q$ is finite,
simple, 3-connected and cubic, with every three-edge cut
isolating a vertex. A region $U$ has $m$ sites and $b$ outgoing
edges. Allow the [seven assignments](../boundary046/obstruction/README.md#seven-exact-regions),
including the original graph. The **local bound** is the
implication that absence of a simple cycle of length $2^k$,
$k\ge2$, in the expansion on $U$ forces $m\le C(1+b)$.
The absolute constant is non-effective. We use the
[disjoint path bound](../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage)
and the [four-edge packing theorem](../boundary049/packing/README.md).

## A network of rings

Take any spanning 2-factor of $Q$. Its cycles are called rings.
Contract each ring to a vertex, discard loops and keep parallel
links. The following are written proofs, with the finite input
identified below.

* [Sparse blocks](sparse/BLOCKS.md). At each cut vertex of the
  quotient, require degree at most five **within each block**.
  At vertices belonging to just one block allow degree six.
  Require each cut vertex to belong to at most eight blocks, or
  have every cut separating branches in its local graph cost
  at least five. Then a single simple cycle meets every ring,
  and the local bound holds. **All links may be single**.
  Chords are allowed.
* [Arbitrary link counts](sparse/DEFECT.md). Rooting the block
  tree permits an unlimited number of links entering a block
  if deleting the entry leaves two disjoint spanning trees.
  A recursive cut test permits more branches. An explicit
  price $P$ from dual ranks and omitted junctions gives at
  most $1+2P$ disjoint simple cycles together meeting all rings.
  The [regional version](sparse/LOCAL.md) gives
  $m\le C(1+b+P_U)$, ignoring the complexity outside $U$.
  It includes a seven-link sufficient condition on the ordinary
  vertices in each block while junction degrees can be unbounded.
* [Trees through degree four](tree/README.md). For induced rings
  and a tree after merging parallel links, maximum tree degree
  four suffices for one cycle using exactly two links per tree
  edge. The four-link minimum follows from the carrier cuts.
  The proof gives a partial extension to chords. The
  [order checker](tree/check_orders.py) verifies the 34 small
  order cases used in the proof.

## Rooted trails

**Correction.** The original degree-five extension of packet
050 fails for four parallel edges between two marks and one
pendant edge at the root. [The repair](sparse/ROOT.md) first
protects cuts isolating the root among the marks. Through eight
marks it gives the necessary and sufficient condition that each
pair of root incidences can reach other marks by disjoint edges
without returning to the root, under the stated degree and cut
hypotheses. Other marked degrees can be arbitrary. The earlier
degree-four theorem is unchanged.

* [Written proof through seven marks](trail/SEVEN.md).
  A [minimum failure](trail/README.md) has a degree-five root,
  selected incidences in triples forming a forest off the root,
  at least five further triples and unused direct edges with
  endpoints separated from that forest. A [two-link connection](trail/TWO.md)
  forces three tight six-cuts and a leaf.
* [Computer-assisted proof through eight marks](cert/README.md).
  An independent checker covers 116,552,513 labeled reduced
  instances by 25,332 representatives and 553,140 prescribed
  trails. The reduction to this finite universe is a written
  argument. In particular [the repeated failures of 049](../boundary049/packing/FAILURE.md)
  would each need **at least eight children**, since the
  exterior counts as one more mark. This works for every fixed
  minimum child order. The assertion at arbitrary order is open.

## Other constraints on a surviving sequence

* [Five paths between rings](length/README.md) bound the sites
  on cycles with many partners for **any** disjoint cycle family.
  For a 2-factor hitting all four-edge cuts, 4-vertex-connectivity
  of its quotient suffices for the local bound. At connectivity
  three a [mixed separation](length/MIXED.md) must recur linearly
  often on distinct rings. The existence of a cut-hitting factor
  is credited to [Kaiser and Škrekovski](../boundary050/joins/ALL.md).
* [Prescribing all four edges](length/PRESCRIBE.md) at one cut
  while hitting all four-edge cuts, or at many disjoint cuts in
  one factor, produces separators of order at most two.
  [Laminar families](length/LAMINAR.md) allow a distribution
  still using each edge with probability $2/3$. The pentagonal
  prism precludes these marginals for all crossing cuts.
* [High-degree vertices](general/README.md). In the general
  3-connected completion setting with few added edges and few
  high vertices, regardless of their total degree, a dyadic-free
  sequence either supplies many bounded smaller graphs of
  deficit at most two or forces the specified pieces at almost
  all contacts. They have three or four further exits. A
  deficit-two obstruction is a stronger problem than the original
  minimum-degree-three question.

## Verification

[Seven Lean theorems](../../Erdos64/LinkPacking.lean) give the
exact length along linked disjoint connected sets and transfer
disjoint path bounds to represented minors. They have an
[independent target](../../LinkPackingChallenge.lean).
They do not identify contracted lengths with original lengths.
The block, trail, factor and high-degree results above use
separate mathematical proofs. See the
[verification archive](../../verification/research051/README.md)
and [continuation](../../docs/CONTINUATION.md#after-sparse-block-routing).

```sh
python3 -I research/boundary051/tree/check_orders.py
python3 -I research/boundary051/cert/verify.py
python3 scripts/verify_comparator.py --target links
```
