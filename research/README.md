# Research navigation

Updated **15 December 2026**. The unrestricted Erdős–Gyárfás conjecture
remains unresolved.

## Start with the current work

- [Current results, evidence status, and open obligations](../docs/RESEARCH_STATUS.md).
- [Research branches and open pull requests](../docs/RESEARCH_BRANCHES.md).
- [Machine-readable source index](../RESEARCH_INDEX.json).
- [Compatible corridors and theta-subset obstructions](https://github.com/Bropdrop/erdos64-lean/blob/d35eefd1cf37673088d00debc54e62b8c2d9af19/research/corridor_subset_obstructions/README.md), preserved in [draft PR #46](https://github.com/Bropdrop/erdos64-lean/pull/46).
- [Parent: exact partial-theta contraction windows](https://github.com/Bropdrop/erdos64-lean/blob/708d818c6a693c7ad7ed2598b72134890b193f1d/research/partial_theta_contraction/README.md).
- [Ancestor: disjoint exceptional circuits, corridors, and the 3/8 edge bound](https://github.com/Bropdrop/erdos64-lean/blob/141c228e8e88a4e2d41860633adc46faa9d54417/research/disjoint_c_exceptions/README.md).
- [Ancestor: exact mixed-turn spectra and balance criterion](https://github.com/Bropdrop/erdos64-lean/blob/3bc143d8a6949a85d3e84adeab33cd21517aea89/research/mixed_turn_spectrum/README.md).
- [Separate earlier matching, fixed-cap sharpness, and five-port continuation](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/README.md).
- [Earlier terminal, pentagon, and weak-lifting packet](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/README.md).
- [Separate numbered packets 092–095](../docs/RESEARCH_STATUS.md#separate-numbered-continuations).

The primary branch includes PRs #42–45 and the new packet. The older
`ab43ecf` matching/theta continuation and numbered packets 092–095 remain
separate source lines. Immutable links identify the exact contents;
their directories are not all present on main.

## Evidence and historical sources

- [Current internal review](https://github.com/Bropdrop/erdos64-lean/blob/d35eefd1cf37673088d00debc54e62b8c2d9af19/research/corridor_subset_obstructions/REVIEW.md) and [verification manifest](https://github.com/Bropdrop/erdos64-lean/blob/d35eefd1cf37673088d00debc54e62b8c2d9af19/research/corridor_subset_obstructions/verification_manifest.json):
  21 packet files and six successfully executed programs, with written
  universal arguments and explicitly scoped finite checks.
- [boundary004/](boundary004/): the original written-proof and certificate
  archive retained on this branch.
- [Historical research catalog through packet 051](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/README.md).
- [Full-tree contraction parent](https://github.com/Bropdrop/erdos64-lean/blob/4696c97cfa0b290c6fe934330e6041e975c2ad94/research/contraction_next_20261215/README.md).
- [Earlier matching packet's review](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/REVIEW.md) and [manifest](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/verification_manifest.json).
- [Earlier terminal packet's review](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/REVIEW.md).

Each result retains its hypotheses, proof method, dependencies, and dated
verification record. The new packet has no Lean formalization or external
peer review. Main's historical Lean sources and RESULTS.json retain their
existing contents and evidence scope.
