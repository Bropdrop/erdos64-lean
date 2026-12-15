# Twelve-vertex blocks and arbitrary-order terminal exclusions

15 December 2026. Research continuation for Bropdrop/erdos64-lean.

## Results

- Exactly **ten** underlying twelve-vertex block shapes under the existing
  unmarked intermediate-region hypotheses. All have six degree-two and six
  degree-three vertices and no leaves.
- **127** marked cases when the incoming three-port set is specified up to
  graph automorphism; **121** distinct three-pair path-spectrum profiles.
  Equal spectra are not treated as graph isomorphism.
- A complete exact transfer through orders at most twelve: every such run
  has at most eight blocks and at most eighteen vertices. An independent
  actual-graph checker verifies every one of **1,388,166** transitions.
- A new cyclic metric inequality, valid at arbitrary order:
  **N+D >= s+5**, where s is the sum of three terminal distances and the
  terminals have degree at most two in a connected C3/C4/C8-free subcubic
  graph containing a cycle.
- The exceptional K3,3 subdivision B12-10 excludes every neighboring family
  with terminal diameter at most six. A homogeneous interface forces an
  intermediate neighbor of order at least **26**, or an entire tail of
  order at least **27**. Bipartite neighbors whose three terminals are in
  one bipartition class require **36** and **37**, respectively.
- The exact spectra give infinitely many forbidden distance windows near
  every power of two and exclude specified families with intervals of
  terminal-path lengths, with no bound on their order.
- Under a homogeneous interface, incoming support edges in any larger
  cubic kernel form an induced matching and require a connecting kernel
  subgraph of at least seven edges; the bipartite same-part bound is twelve.
- Under the conditional chain hypotheses:
  **7 sum_i |W_i| >= 26m-96**.

## Read the evidence

| File | Content |
|---|---|
| `CLASSIFICATION.md` | Exact hypotheses, all-order core pruning, kernel enumeration, ten presentations |
| `representatives.json` | Exact edge sets and cycle spectra of all ten shapes |
| `classification.json` | Every normalized raw graph, provenance, and explicit isomorphism maps |
| `AUDIT.md` | Independent complete open-ear and kernel census; cut/cycle/isomorphism checks |
| `FAMILY_EXCLUSIONS.md` | Analytic cyclic inequality and 26/27/36/37 proofs |
| `FAMILY_APPLICATIONS.md` | Terminal clusters, all powers of two, and arbitrary-scale path-interval families |
| `TRANSFER_RESULTS.md` | Exact search table, metric relaxations, and chain inequality |
| `family_analysis.json` | Every terminal assignment, automorphism orbits, spectra, and path witnesses |
| `transfer12.json` | Every canonical state, size history, and successor metric witness |
| `graph_check_result.json` | Independent actual-graph transfer receipt |
| `independent_report.json` | Independent classification receipt |
| `independent_port_paths.json` | Independent edge-subset terminal-path spectra |
| `independent_port_report.json` | Independent marked-graph orbits and metric minima |
| `cyclic_metric_check.json` | Bounded falsification check of the cyclic inequality |
| `block_atlas_12.svg` | Exact labeled drawings of all ten shapes |
| `B12-10.svg` | Exceptional shape with its two port-spectrum groups |

## Dependencies and preservation

This work starts from the written Steiner theorem on branch
`research/three-terminal-steiner-bound`, commit
`70d579b5ee2ae0c5fc3b46e63eced40737b8a997`, which retains packet 090 and
the earlier chain framework. It also imports the exact packet-091 files
from `research/ten-block-transfer-091`, commit
`da2af64ea54daad92bb977e3d1f838bc62ea17cd`. Their original Git blob hashes are:

- `research/independent091/PACKET091.md`: `f59e5249854e0f569aa9a00414f1d5886f0a1df5`.
- `research/independent091/verify.py`: `1c04d798229fcade2629baa69c9c9d89a636272a`.

The new results are preserved on a separate research branch. No merge is
part of this work. The project artifacts belong in the existing repository;
they are not duplicated into a separate Library copy.

## Reproduce

From the repository root, with Python 3 and a C++17 compiler:

    python3 -I research/twelve_blocks/classify.py
    python3 -I research/twelve_blocks/independent_check.py
    python3 -I research/twelve_blocks/transfer.py 12 > research/twelve_blocks/transfer12.json
    python3 -I research/twelve_blocks/family_analysis.py
    python3 -I research/twelve_blocks/independent_ports.py
    python3 -I research/twelve_blocks/graph_check.py
    python3 -I research/twelve_blocks/check_cyclic_metric.py

The graph and path data are exact integer calculations. All core verification
programs use the Python standard library; the graph-side transfer check
compiles its embedded independent DFS temporarily. Optional figures use
Matplotlib and are not inputs to any proof.

## Scope

These are conditional local theorems, written analytic proofs, and independently
checked finite certificates. They are not Lean-formalized or externally peer
reviewed. They do not prove that an unrestricted minimum-degree-three
counterexample has the required four-shore/chain, nor that every large
2-connected core falls into an excluded terminal family. The unrestricted
Erdős–Gyárfás conjecture is not claimed solved.
