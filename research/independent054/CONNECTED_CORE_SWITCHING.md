# Independent packet 054 — connected-core switching theorem

**Status:** A self-contained structural routing theorem with a constructive
proof and non-exhaustive randomized tests. This does **not** resolve
Erdős–Gyárfás. It extends independent packet 053 on the branch
\`research/gpt6-multi-root-052\` after Astra's packet 051.

## Theorem — one circuit despite arbitrarily high junction degrees

Let \`J\` be a finite connected loopless Eulerian multigraph with at
least two vertices, and fix any cyclic ordering of the incident links
at every vertex. Split its vertex set into \`R\` and nonempty \`W\`
such that:

1. the subgraph \`J[R]\` is a **forest as a multigraph** (parallel
   edges count as two-edge cycles);
2. \`J[W]\` is connected;
3. each vertex in \`W\` has degree **two or four in the full J**.

At each vertex of positive even degree select one of the two
perfect matchings of **consecutive incident links** in its cyclic
ordering. Then there is a simultaneous choice for which all links of
\`J\` lie on **one circuit**.

The degrees and number of vertices in \`R\` are unrestricted.
In a graph obtained by replacing each vertex of \`J\` with a
disjoint simple ring and giving the links distinct endpoints,
the resulting circuit lifts to **one genuine simple cycle meeting
every ring**, regardless of their cyclic orders or unused chords.

## Constructive proof

Choose any of the two consecutive matchings at every vertex.
They determine a partition of the selected links into closed
trails. Among all such choices minimize the number of trails
\`c\`; equivalently, start with arbitrary choices and apply
the merging rule below.

Assume \`c>1\`. Because \`J[R]\` is a forest, no closed trail
consisting of distinct links can stay entirely in \`R\`. Thus
**every** circuit visits a vertex of \`W\`.

Suppose that no vertex of \`W\` belonged to two different
circuits. Then each vertex of \`W\` would have one circuit
label. Every link in \`J[W]\` joins vertices with the same
label, because both endpoints of a selected link lie on its
unique circuit. As \`J[W]\` is connected, *all* vertices of
\`W\` would have the same label. Since every circuit meets
\`W\`, we would have \`c=1\`, a contradiction.

Consequently some \`w in W\` belongs to two distinct circuits.
Its degree cannot be two; hence \`deg_J(w)=4\`. Its two pairs
of consecutive used incidences belong to two distinct
circuits. **Switch** to the other pairing of consecutive
incidences at \`w\`. This pairs the two circuits crosswise
and merges them into one without affecting any other circuit.
Thus \`c\` falls by exactly one, contradicting minimality.

Repeated switching therefore reaches a single circuit.
Because each local pairing is realized by pairwise disjoint
arcs of the corresponding original ring, and link endpoints
on each ring are distinct, its lift is a connected graph with
degree two at every used site: one **simple cycle**. Each ring
is visited since \`J\` is connected and spanning. QED.

**Algorithm:** Start with either allowed matching at every
vertex. While several circuits remain, find a degree-four
vertex of \`W\` used by two circuits and flip its local matching.
The proof guarantees such a vertex, and every flip strictly
decreases the circuit count. A straightforward disjoint-set
implementation is polynomial time.

## Consequences and careful scope

* If \`J\` is the full factor quotient of a cubic graph and all
  factor cycles are induced, every ring site participates in
  a link. The constructed single simple cycle is therefore
  **Hamiltonian**. Chords do not break the general visiting
  theorem, but could leave some sites unused.
* The theorem permits **arbitrarily many** high-degree
  junctions, including junctions joined by a tree of links.
  It does not require two edge-disjoint spanning trees in
  \`J[W]\`: *connectedness alone* suffices **once a connected
  spanning even \`J\` has been supplied**.
* As in packets 048 and 051, if one can find this configuration
  in a hypothetical large dyadic-free primitive cubic
  counterexample, the existing path-coverage bound rules
  out the asymptotic sequence. It does not settle finite
  exceptions or arbitrary minimum degree three.
* The remaining hard task is **constructing an appropriate
  connected spanning even selection \`J\`** from a general
  sparse-link quotient. Neither connectivity of the full
  quotient nor an even 2-factor automatically supplies one.

## Computer checks and controls

The proof does not depend on computation. Separate scripts
construct literal cycle expansions, choose arbitrary cyclic
orders, and flip allowed turns until a Hamiltonian cycle
is reached. All tested examples passed:

* 883 accepted independent-junction quotients from 1,000
  seeded candidates; one to three high roots, maximum root
  degree ten, no construction failures.
* 645 accepted **tree-junction** quotients from 700 seeded
  candidates; two to five high roots with induced root graph
  a nonempty tree, maximum root degree fourteen, up to nine
  circuit-merging flips, no construction failures.
* One 90-vertex test and one 148-vertex test are **primitive
  cubic graphs**: each is 3-vertex-connected, and exhaustive
  three-edge-cut audits find exactly \`n\` three-edge cuts
  on \`n\` vertices, all isolating one vertex. The selected
  cycles from the switching algorithm are Hamiltonian.
* Two controls explain why the hypotheses matter: if \`J[W]\`
  is disconnected, a single six-port hub can have three
  incompatible returns; if \`J[R]\` has a cycle, a closed
  trail can live entirely among the high junctions and
  need not meet the switching core.

Reproduction scripts and results are preserved separately
in the conversation's independent research kit. These are
non-exhaustive tests; the theorem's proof is written above,
not Lean-formalized.

## Next falsifiable target

Find a *sufficient criterion* for a four-edge-connected
factor quotient to contain a connected spanning even
selection \`J\` such that \`J[W]\` is connected, \`J[R]\`
is acyclic and \`deg_J(w) in {2,4}\` on the remaining
vertices. Or classify minimal failures using the
eight-mark rooted constraints and the tight six-edge cuts
from packet 051. A universal assertion is NOT proved.
