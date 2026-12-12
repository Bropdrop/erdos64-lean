# Third-party notices and mathematical sources

These notices describe material retained in the research evidence and the
origins of the existing Lean foundations. The license for newly written project
files does not replace notices attached to incorporated third-party material.

## Cubic bipartite search and certificate code

The code under `research/boundary004/cap35_attack/src/` builds on:

- Julius Tranquilli, *A 60-Vertex Lower Bound for Cubic Bipartite Counterexamples
  to the Erdős–Gyárfás Conjecture* (2026),
  [arXiv:2608.02675](https://arxiv.org/abs/2608.02675), and the
  [upstream repository](https://github.com/floor-licker/erdos-gyarfas-cubic-bipartite),
  reference commit `67adc92d31d5d1edfbd0a7b845dc232e31c412cd`.
- Yihan Zhuge's cap-34 reproducibility artifact,
  [Zenodo record 21981786](https://zenodo.org/records/21981786).

The retained copyright notices name Yihan Zhuge and Julius Tranquilli for the
upstream portions. The complete existing MIT license text is preserved in
`research/boundary004/cap35_attack/LICENSE-CODE.txt`. The accompanying original
`THIRD_PARTY_NOTICES.md` is also retained without changes; its relative paths
refer to the upstream artifact layout.

The cap-35 source changes, original and modified source hashes, original
downloaded archive hash, generation logs, and checker logs are recorded in
`research/boundary004/cap35_attack/`. The retained `EG70TRI1` magic identifies
the upstream certificate format; it is not a claim that the upstream artifact
already established the new cap-35 conclusion.

## Graph data

The four 24-vertex graph records originate from the
[cubic-frontier census data](https://raw.githubusercontent.com/chriss1245/erdos-gyarfas-cubic-frontier/master/data/markstrom-class/n24_no-c4c8_survivors.g6).
The original packet records SHA-256
`ce744beeed503233766e67d798bfd28ad4bb44e05e5c16d190c83a712bbd046b`
and Git blob `f528bda5c32d624450f9423250438fbb037dd007` for the supplied census
bytes. The four graph numbers refer to the line order of that exact input.

The factual LCF definitions for the Balaban, Harries, and Harries–Wong graphs
were extracted from the
[official Sage small-graph definitions](https://doc.sagemath.org/html/en/reference/graphs/sage/graphs/generators/smallgraphs.html).
The source URL and retrieved source hash are recorded in
`research/boundary004/cages/source_identity.json`. Sage's implementation is not
vendored; the packet contains extracted graph data and its own checks.

## Rule 30 relation proofs

The existing `Rule30RelationalCore` foundation adapts generic relation
declarations from `Bropdrop/AI-Discovery`, source commit
`e57295288aedc6f7c39af23c80a5246b61cd1dc7`, path
`studies/rule30-039/MonoidCore.lean`. The source Git blob is
`86a18c4a5cbae7d76916e600164f38583aef2d3a`.

The original packet's `rule30-provenance.json` identifies the full-source and
extracted-declaration SHA-256 hashes. The original declaration bodies were
retained, unrelated imports were replaced, and cellular-automaton sections
were omitted. These are supporting walk-composition lemmas; the graph proofs
establish simple-cycle properties separately.

## Published mathematical inputs

The proof notes identify these dependencies rather than representing them as
new theorems of this project:

- Guillaume Ducoffe and Bogdan Dumitru,
  [*Towards a more structured search for Erdős–Gyárfás counter-examples*,
  arXiv:2609.28594v1](https://arxiv.org/html/2609.28594v1), Theorem 5.1(3).
  The existing bounded-sheet Lean theorem takes its conclusion as the explicit
  `CubicBound48` parameter.
- M. O'Keefe and P. K. Wong (1980),
  [*A smallest graph of girth 10 and valency 3*](https://www.sciencedirect.com/science/article/pii/0095895680900465).
- P. K. Wong (1983),
  [*On the smallest graphs of girth 10 and valency 3*](https://www.sciencedirect.com/science/article/pii/0012365X83900298).
- Jack Edmonds (1965),
  [*Maximum Matching and a Polyhedron With 0,1-Vertices*](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p125_A1b.pdf).
- The (H_7) and (H_{15}) gadget data described in
  [*Small graphs without power-of-two cycles*, arXiv:2609.04686v1](https://arxiv.org/html/2609.04686v1),
  which builds on Exoo's construction. Pair-path spectra are independently
  enumerated from the included edge data.

Lean and Mathlib are external pinned dependencies. Their licenses and notices
remain with their respective distributions. This notice does not assert
historical priority for the new research arguments.

## Packet 005

The [side-36 replay](research/boundary005/bipartite/replay36.py) derives
temporary sources from the credited Tranquilli–Zhuge material in packet
004. The original sources, notices and their
[MIT terms](research/boundary004/cap35_attack/LICENSE-CODE.txt) remain
unchanged. The separate packing generator and checker use the same
incidence interpretation and triangle roots. See the
[method comparison and references](research/boundary005/bipartite/README.md)
for related searches, including Henriksson and Fang.

The [spectral proof](research/boundary005/bipartite/SPECTRUM.md)
identifies the preceding nonbacktracking arguments. The
[layout proof](research/boundary005/general/README.md) distinguishes
the component, triangle and density facts due to Carr, Ducoffe and
Dumitru, Bisch and Fang from the whole-graph cutwidth argument and
finite refinements here. The [continuation record](docs/CONTINUATION.md)
lists other primary reports checked on 12 December 2026.
