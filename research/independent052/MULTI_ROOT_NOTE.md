# Two-spanning-tree routing with simultaneous high-degree junctions

**Status:** A self-contained written conditional lemma, a finite illustrative
certificate, and a non-exhaustive nine-mark computational probe. **Not a proof
of the Erdős–Gyárfás conjecture.** This research starts independently from
`Bropdrop/erdos64-lean@572ae0ea069bc75c4ef8ca6be1353c6ada316b6b`.

## Lemma — simultaneous prescribed junction turns

Let `H` be a finite loopless multigraph and `R` a set of vertices, with
`W = V(H) \ R` nonempty. Suppose the graph `K=H[W]` has two edge-disjoint
spanning trees `T_1,T_2`. Choose a set `F` of edges each having at least one
endpoint in `R`, and partition the selected incidences at every `r in R`
into a **nonempty** collection of pairs. Form `S` by replacing each `r` with one new vertex of degree two
for each prescribed pair, and connecting the chosen edges to their respective
new vertices. Assume **every connected component of `S` contains a vertex of
`W`**; equivalently, none of the prescribed paired-turn components is
isolated from `W`.

Then `H` has a connected spanning even edge selection whose incidences at
`R` are exactly the prescribed ones, whose turns at `R` are exactly the
prescribed pairs, and which uses at most

    2(|W|-1) + |F|

edges. The selected circuit may be traversed by one closed trail in `H`.

### Proof

Work in the split-vertex graph `S`. Keep all of `F` and all edges of `T_1`.
This graph is connected on its positive-degree vertices: `T_1` joins all
of `W`, and by assumption every component of the prescribed network touches
`W`. Every split junction vertex has degree two. All odd-degree vertices
therefore lie in `W`, and there are an even number of them. Root `T_2` at
an arbitrary vertex and add each edge whose descendant side contains an
odd number of those odd-degree vertices. This unique `T_2`-join corrects
all degree parities. It uses only edges of `T_2`, disjoint from `T_1`, and
cannot disconnect the support. The result is connected and all its degrees
are even. An Euler circuit exists, and identifying each pair-copy with its
original junction vertex realizes every requested turn. `T_1` and `T_2`
have `|W|-1` edges each, establishing the claimed edge bound. QED.

**Easy useful special case:** `R` is arbitrary, each root has at least two
selected edges to `W`, no selected edge joins two roots, and the selected
edges at every root are partitioned into pairs. The attachment condition
then holds automatically, regardless of root degree, number of roots, or
chosen pairing.

**Limitation:** Having two trees *somewhere* in `H` is insufficient.
The trees must span `H-R` and every prescribed paired-turn component must
attach to it. Moreover, the conclusion is a **trail** in the quotient, not
a simple cycle of an arbitrary original graph.

## Corollary — a simple cycle through every factor ring

Let `Q` be a finite simple cubic graph with a spanning 2-factor `F_0`.
Contract each factor cycle to a vertex, retaining all links between factor
cycles, with parallel links kept distinct and chords discarded. Let the
resulting multigraph be `H`. Suppose there is a set `R` of quotient
vertices such that

1. `H-R` has two edge-disjoint spanning trees;
2. every vertex of `H-R` has **total degree in `H` at most five**; and
3. every vertex in `R` has at least two links to `H-R`.

Then there is a **simple cycle of `Q` meeting every factor cycle**.
There is no bound on the number of vertices in `R` or their degrees.

### Proof

Select two links from each `r in R` to the core `H-R`, and pair them.
Apply the lemma to the selected root links. The resulting connected even
support `J` has degree two at each root, and at every core vertex its
positive even degree is at most four (because its total degree in `H` is
at most five). Take one Euler tour of `J`. At a factor cycle with two
used links, replace its tour transition by either simple rim arc between
the two link sites. At a factor cycle with four used links, label the
four sites in cyclic order. There are two matchings realized by disjoint
rim arcs: `(1,2),(3,4)` and `(2,3),(4,1)`. Cut the current tour at this
vertex. The outside segments prescribe a perfect matching of its four
used incidences. At least one of the two rim matchings differs from the
outside matching, and their union is one four-incidence alternating
circuit. Choose that rim matching to preserve one global circuit. Earlier
choices remain valid even if a tour segment reverses. Continue through
all factor cycles. Every used rim site has degree two in the lifted
selection, all used sites are distinct because the links of a cubic
2-factor end at distinct sites, and the result is connected. It is thus
one simple cycle meeting every factor cycle. QED.

**Important:** This **does not** assert that the cycle length is a power of
two. If the carrier satisfies packet 048's separately written uniform
path-coverage theorem, then the usual asymptotic argument gives a dyadic
cycle in sufficiently large primitive cubic graphs within this class.
That last implication uses the unformalized path-coverage theorem and is
not independently Lean-checked here.

## Independently checked concrete example

Take the 4-regular circulant core `C_16(1,2)` with vertices `0,...,15`
and edges of circular differences 1 and 2. Its first spanning tree is the
path `0-1-...-15`. A disjoint second spanning tree consists of two length-7
paths through the even and odd labels using difference-2 edges, plus
edge `15-0`. Add roots `A,B`, connect `A` to core vertices `0,...,7`,
and `B` to `8,...,15`. Every core vertex has degree five, and the roots
have degree eight. Replace each quotient vertex by a cycle of order equal
to its incident link count, assigning the link incidences injectively.
The resulting graph `Q` has **96 vertices**, is cubic and has verified
vertex connectivity three and **no nontrivial three-edge cut**.
The bridge-after-two-deletions audit exhaustively finds exactly 96
three-edge cuts, all isolating a single vertex. This is therefore an
explicit **primitive** cubic example.

`multi_root_lemma.py` constructs the two spanning trees, makes the parity
correction, checks connectedness and all degrees, explores the possible
cyclic arc pairings, and independently checks a lifted simple cycle.
It finds **73 connected pairing patterns** and cycle lengths covering
**every integer from 63 through 93**, including an explicit 64-cycle.
`multi_root_example.json` records all 64 distinct vertices of one such
cycle. This is an example, not evidence that every graph in the family
has an exact dyadic cycle at this finite order.

## Separate 9-mark rooted routing probe

`rooted9_fast.cpp` enumerates *every even edge selection* of each
supplied reduced marked-graph instance, checks all 2-edge and all
4-edge root prescriptions, splitting the root for the four-edge cases,
and verifies that the selected support remains connected and includes
all nine marks. It is a different implementation from the previous
Python solver `rooted9_probe.py`.

`generate9_instances.py` constructs a **non-exhaustive** nine-mark
family by taking all even-cardinality subsets of the twelve lines of
the affine plane over `F_3`, selecting one deterministic half-factor
of the remaining line-edge graph, and optionally replacing a root
triple by two root links to make degree five. Every input separately
passes a six-crossing-hyperedge cut test on all nontrivial bipartitions.
The sample contains **1,979 degree-four-root instances** and
**3,998 degree-five-root instances**, all passing their **nine or 25**
prescriptions under the C++ checker. An additional 300 random ordinary
4-regular nine-mark inputs passed the Python checker.

This is **not** an exhaustive nine-mark certificate and does not extend
packet 051's eight-mark theorem to nine marks. The generators cover only
one particularly structured family of reduced hypergraphs.

### Reproduce

```sh
python3 generate9_instances.py
g++ -std=c++20 -O2 rooted9_fast.cpp -o rooted9_fast
./rooted9_fast < nine_mark_instances.txt
python3 multi_root_lemma.py
```

## Next falsifiable targets

- Determine whether removal of a **sublinear** collection of factor
  junctions can leave two disjoint spanning trees without allowing too
  many outside vertices to exceed link degree five. This would feed
  directly into packet 051's linear routing-cost obstruction.
- Generalize the two-tree lemma to a core with a bounded number of
  components using a quantified penalty for connecting those components;
  do not silently assume connectedness of the parity join.
- Independently enumerate the remaining nine-mark reduced hypergraphs;
  the current affinity-derived sample does not establish the universal
  rooted routing theorem.
- Keep exact path lengths and the distinction between a quotient closed
  trail and a simple lifted cycle explicit at every stage.