# Research branch map

Snapshot: **15 December 2026**, 2026-12-15T21:55:09Z. Repository identity:
Bropdrop/erdos64-lean, GitHub repository ID **1478202885**.
The default branch is `main`.

The snapshot contains **61 research branches** and **46 open pull requests**,
all 46 of them drafts. Branch links are live; commit links identify
the exact observed revision. "No open PR" does not mean a branch is absent or
integrated. Research branches are often stacked on earlier research branches.

Start with [the current research status](RESEARCH_STATUS.md). The
[JSON inventory](../RESEARCH_INDEX.json) includes PR titles and exact head SHAs.
This inventory records source availability, not proof acceptance.

## Current source lines

- Primary continuation: [d35eefd](https://github.com/Bropdrop/erdos64-lean/blob/d35eefd1cf37673088d00debc54e62b8c2d9af19/research/corridor_subset_obstructions/README.md),
  compatible corridors, two-scale theta-subset restrictions, restricted small
  quotient exclusions, controls, and the PR #44 audit; [draft PR #46](https://github.com/Bropdrop/erdos64-lean/pull/46).
- Immediate parent: [PR #45 at 708d818](https://github.com/Bropdrop/erdos64-lean/blob/708d818c6a693c7ad7ed2598b72134890b193f1d/research/partial_theta_contraction/README.md),
  exact partial-theta contraction windows.
- Ancestor sources: [PR #44 at 141c228](https://github.com/Bropdrop/erdos64-lean/blob/141c228e8e88a4e2d41860633adc46faa9d54417/research/disjoint_c_exceptions/README.md),
  [PR #43 at 3bc143d](https://github.com/Bropdrop/erdos64-lean/blob/3bc143d8a6949a85d3e84adeab33cd21517aea89/research/mixed_turn_spectrum/README.md),
  and [PR #42 at c5c210f](https://github.com/Bropdrop/erdos64-lean/blob/c5c210f7c86ba3adb361657514d30c31d016a30c/research/theta_cluster_density/README.md).
  Their source files are present in the primary tree.
- Separate earlier matching/theta continuation:
  [ab43ecf](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/README.md).
  Its files remain separate; its residual five-port proof is a pinned input.
- Earlier terminal/pentagon/lifting continuation:
  [f05e8bc](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/README.md).
- Separate numbered packets 092–095 are linked from the status and index;
  their directories are absent from the primary tree.
- Formal source baseline on main: [1a0cebe, November 30](https://github.com/Bropdrop/erdos64-lean/commit/1a0cebe30b611b2855070184fef9d24f4d49957c).

The current packet contains written proofs and exact replay evidence; it has
no new Lean formalization or external peer review. No research proof branch
has been merged into main by this documentation refresh.

## Complete research branch inventory

| Research branch | Pinned head | Open PR and target at snapshot |
| --- | --- | --- |
| [`research/affine-fields`](https://github.com/Bropdrop/erdos64-lean/tree/research/affine-fields) | [`e788130`](https://github.com/Bropdrop/erdos64-lean/commit/e7881308bf74d375198f9098f63f085a9deff232) | [Draft #1](https://github.com/Bropdrop/erdos64-lean/pull/1) → `main` |
| [`research/anchor-choices`](https://github.com/Bropdrop/erdos64-lean/tree/research/anchor-choices) | [`2c3c4d2`](https://github.com/Bropdrop/erdos64-lean/commit/2c3c4d2521461087fef6efc1c902861df33a84b1) | [Draft #7](https://github.com/Bropdrop/erdos64-lean/pull/7) → `research/triangle-free` |
| [`research/astra-api-runner`](https://github.com/Bropdrop/erdos64-lean/tree/research/astra-api-runner) | [`b899710`](https://github.com/Bropdrop/erdos64-lean/commit/b899710d341cd9bff1a745dc8fd6244bc119785e) | No open PR at snapshot |
| [`research/attackmap-059`](https://github.com/Bropdrop/erdos64-lean/tree/research/attackmap-059) | [`685482f`](https://github.com/Bropdrop/erdos64-lean/commit/685482f1837e1780ac8886d63e36003657d4fe9f) | [Draft #10](https://github.com/Bropdrop/erdos64-lean/pull/10) → `research/pentagon-058` |
| [`research/boundary-expansion-069`](https://github.com/Bropdrop/erdos64-lean/tree/research/boundary-expansion-069) | [`b852197`](https://github.com/Bropdrop/erdos64-lean/commit/b8521979be29a966366a7d7f7aac2ab142cfb36f) | [Draft #19](https://github.com/Bropdrop/erdos64-lean/pull/19) → `research/unequal-boundary-068` |
| [`research/compatible-corridors-theta-subsets`](https://github.com/Bropdrop/erdos64-lean/tree/research/compatible-corridors-theta-subsets) | [`d35eefd`](https://github.com/Bropdrop/erdos64-lean/commit/d35eefd1cf37673088d00debc54e62b8c2d9af19) | [Draft #46](https://github.com/Bropdrop/erdos64-lean/pull/46) → `research/partial-theta-contraction-windows` |
| [`research/contraction-obstruction`](https://github.com/Bropdrop/erdos64-lean/tree/research/contraction-obstruction) | [`990a179`](https://github.com/Bropdrop/erdos64-lean/commit/990a179cec0950ed605397e30ba26405d921ecf4) | [Draft #2](https://github.com/Bropdrop/erdos64-lean/pull/2) → `research/affine-fields` |
| [`research/cycle-factor-061`](https://github.com/Bropdrop/erdos64-lean/tree/research/cycle-factor-061) | [`0b5b63d`](https://github.com/Bropdrop/erdos64-lean/commit/0b5b63d86bc7df568f1b9e93ec646c266eedbe46) | [Draft #12](https://github.com/Bropdrop/erdos64-lean/pull/12) → `research/heptagon-060` |
| [`research/degree-three-lift-070`](https://github.com/Bropdrop/erdos64-lean/tree/research/degree-three-lift-070) | [`c16a666`](https://github.com/Bropdrop/erdos64-lean/commit/c16a6668f064a6d58e5f3db7472e07a98a4955c2) | [Draft #20](https://github.com/Bropdrop/erdos64-lean/pull/20) → `research/boundary-expansion-069` |
| [`research/disjoint-c-exceptions-corridors`](https://github.com/Bropdrop/erdos64-lean/tree/research/disjoint-c-exceptions-corridors) | [`141c228`](https://github.com/Bropdrop/erdos64-lean/commit/141c228e8e88a4e2d41860633adc46faa9d54417) | [Draft #44](https://github.com/Bropdrop/erdos64-lean/pull/44) → `research/mixed-turn-spectrum` |
| [`research/eight-block-metric-090`](https://github.com/Bropdrop/erdos64-lean/tree/research/eight-block-metric-090) | [`b7519d8`](https://github.com/Bropdrop/erdos64-lean/commit/b7519d83b10f8733490226356bf28e1bf7705b52) | [Draft #39](https://github.com/Bropdrop/erdos64-lean/pull/39) → `research/three-frontier-transfer-089` |
| [`research/exterior-geodesics-077`](https://github.com/Bropdrop/erdos64-lean/tree/research/exterior-geodesics-077) | [`d0bbd45`](https://github.com/Bropdrop/erdos64-lean/commit/d0bbd457413de9264c75378bc5f434750d389775) | [Draft #26](https://github.com/Bropdrop/erdos64-lean/pull/26) → `research/joint-boundary-076` |
| [`research/external-path-063`](https://github.com/Bropdrop/erdos64-lean/tree/research/external-path-063) | [`eb49251`](https://github.com/Bropdrop/erdos64-lean/commit/eb49251969c3fc94a42889a1f838364392a24b7d) | No open PR at snapshot |
| [`research/four-arm-065`](https://github.com/Bropdrop/erdos64-lean/tree/research/four-arm-065) | [`bcb0c42`](https://github.com/Bropdrop/erdos64-lean/commit/bcb0c429f27fb02b9ab2aeca413d198dcda77eae) | [Draft #15](https://github.com/Bropdrop/erdos64-lean/pull/15) → `research/lift-rigidity-062` |
| [`research/four-arm-066`](https://github.com/Bropdrop/erdos64-lean/tree/research/four-arm-066) | [`bf7301e`](https://github.com/Bropdrop/erdos64-lean/commit/bf7301e9acd786f23003f965c20d7ff04bf18d9c) | [Draft #16](https://github.com/Bropdrop/erdos64-lean/pull/16) → `research/four-arm-065` |
| [`research/four-cut-budget-085`](https://github.com/Bropdrop/erdos64-lean/tree/research/four-cut-budget-085) | [`b87de65`](https://github.com/Bropdrop/erdos64-lean/commit/b87de65b1650a63996baa964d6f9b554e10812fa) | [Draft #34](https://github.com/Bropdrop/erdos64-lean/pull/34) → `research/four-cut-core-084` |
| [`research/four-cut-core-084`](https://github.com/Bropdrop/erdos64-lean/tree/research/four-cut-core-084) | [`5444d0f`](https://github.com/Bropdrop/erdos64-lean/commit/5444d0fb9f4e10faf488eb42bcea6f1ea6a1bfd4) | [Draft #33](https://github.com/Bropdrop/erdos64-lean/pull/33) → `research/primitive-width-three-083` |
| [`research/geodesic-metric-078`](https://github.com/Bropdrop/erdos64-lean/tree/research/geodesic-metric-078) | [`9eadd75`](https://github.com/Bropdrop/erdos64-lean/commit/9eadd7545f700d7ec1c9d5740a62e336e8a28073) | [Draft #27](https://github.com/Bropdrop/erdos64-lean/pull/27) → `research/exterior-geodesics-077` |
| [`research/geodesic-subsets-terminal-excess`](https://github.com/Bropdrop/erdos64-lean/tree/research/geodesic-subsets-terminal-excess) | [`4696c97`](https://github.com/Bropdrop/erdos64-lean/commit/4696c97cfa0b290c6fe934330e6041e975c2ad94) | No open PR at snapshot |
| [`research/global-gap-geodesic`](https://github.com/Bropdrop/erdos64-lean/tree/research/global-gap-geodesic) | [`165ef1f`](https://github.com/Bropdrop/erdos64-lean/commit/165ef1f1e3543958fa788124c3afb914328c7195) | No open PR at snapshot |
| [`research/gpt6-multi-root-052`](https://github.com/Bropdrop/erdos64-lean/tree/research/gpt6-multi-root-052) | [`961e597`](https://github.com/Bropdrop/erdos64-lean/commit/961e597cb75ae1d762dbb2788ec79bf07c261990) | No open PR at snapshot |
| [`research/heptagon-060`](https://github.com/Bropdrop/erdos64-lean/tree/research/heptagon-060) | [`7f1f4c9`](https://github.com/Bropdrop/erdos64-lean/commit/7f1f4c91ea5a05462d3c44389764674c8ebc4d9f) | [Draft #11](https://github.com/Bropdrop/erdos64-lean/pull/11) → `research/attackmap-059` |
| [`research/heptagon-062-independent`](https://github.com/Bropdrop/erdos64-lean/tree/research/heptagon-062-independent) | [`df2010c`](https://github.com/Bropdrop/erdos64-lean/commit/df2010c4f96f57677ce1c9b5b98a3cc0c12a4c99) | [Draft #14](https://github.com/Bropdrop/erdos64-lean/pull/14) → `research/cycle-factor-061` |
| [`research/joint-boundary-076`](https://github.com/Bropdrop/erdos64-lean/tree/research/joint-boundary-076) | [`b3584d2`](https://github.com/Bropdrop/erdos64-lean/commit/b3584d2fe0cb2737cf91b49626bcdaa442360e99) | No open PR at snapshot |
| [`research/k4-block-descent-072`](https://github.com/Bropdrop/erdos64-lean/tree/research/k4-block-descent-072) | [`fbf6b70`](https://github.com/Bropdrop/erdos64-lean/commit/fbf6b70cb4d44a071e8626d619649e6ec0a8ae83) | [Draft #22](https://github.com/Bropdrop/erdos64-lean/pull/22) → `research/quotient-square-071` |
| [`research/lift-rigidity-062`](https://github.com/Bropdrop/erdos64-lean/tree/research/lift-rigidity-062) | [`40e7ac0`](https://github.com/Bropdrop/erdos64-lean/commit/40e7ac0b61a4abafe15d0f63e61573103dc494c8) | [Draft #13](https://github.com/Bropdrop/erdos64-lean/pull/13) → `research/cycle-factor-061` |
| [`research/metric-packing-081`](https://github.com/Bropdrop/erdos64-lean/tree/research/metric-packing-081) | [`92b18d0`](https://github.com/Bropdrop/erdos64-lean/commit/92b18d0fd415ac06aa9499be49461f71d2d59fb7) | [Draft #30](https://github.com/Bropdrop/erdos64-lean/pull/30) → `research/rooted-packing-080` |
| [`research/minimal-shore-chain-086`](https://github.com/Bropdrop/erdos64-lean/tree/research/minimal-shore-chain-086) | [`2281290`](https://github.com/Bropdrop/erdos64-lean/commit/22812900c1c706e1b951d2ac49415b628e0da9f4) | [Draft #35](https://github.com/Bropdrop/erdos64-lean/pull/35) → `research/four-cut-budget-085` |
| [`research/mixed-block-lift-073`](https://github.com/Bropdrop/erdos64-lean/tree/research/mixed-block-lift-073) | [`6cdd7d1`](https://github.com/Bropdrop/erdos64-lean/commit/6cdd7d1615f002746124d987424ab55357481b1f) | [Draft #23](https://github.com/Bropdrop/erdos64-lean/pull/23) → `research/k4-block-descent-072` |
| [`research/mixed-small-blocks-088`](https://github.com/Bropdrop/erdos64-lean/tree/research/mixed-small-blocks-088) | [`856d40b`](https://github.com/Bropdrop/erdos64-lean/commit/856d40bb774e9f5d286e8fdb28ce8d27f788c992) | [Draft #37](https://github.com/Bropdrop/erdos64-lean/pull/37) → `research/two-vertex-strip-087` |
| [`research/mixed-turn-spectrum`](https://github.com/Bropdrop/erdos64-lean/tree/research/mixed-turn-spectrum) | [`3bc143d`](https://github.com/Bropdrop/erdos64-lean/commit/3bc143d8a6949a85d3e84adeab33cd21517aea89) | [Draft #43](https://github.com/Bropdrop/erdos64-lean/pull/43) → `research/theta-cluster-density` |
| [`research/multidetour-064`](https://github.com/Bropdrop/erdos64-lean/tree/research/multidetour-064) | [`ec6d23d`](https://github.com/Bropdrop/erdos64-lean/commit/ec6d23d877f8a1c446664f5ffc241cd0378c83a5) | No open PR at snapshot |
| [`research/odd-descent`](https://github.com/Bropdrop/erdos64-lean/tree/research/odd-descent) | [`6667708`](https://github.com/Bropdrop/erdos64-lean/commit/666770811c5f20e715207462d431ccf3a34af565) | [Draft #8](https://github.com/Bropdrop/erdos64-lean/pull/8) → `research/anchor-choices` |
| [`research/one-block-exact-074`](https://github.com/Bropdrop/erdos64-lean/tree/research/one-block-exact-074) | [`82fe3df`](https://github.com/Bropdrop/erdos64-lean/commit/82fe3df6df6e306cfc54485baa4f5337a2c828af) | [Draft #24](https://github.com/Bropdrop/erdos64-lean/pull/24) → `research/mixed-block-lift-073` |
| [`research/partial-theta-contraction-windows`](https://github.com/Bropdrop/erdos64-lean/tree/research/partial-theta-contraction-windows) | [`708d818`](https://github.com/Bropdrop/erdos64-lean/commit/708d818c6a693c7ad7ed2598b72134890b193f1d) | [Draft #45](https://github.com/Bropdrop/erdos64-lean/pull/45) → `research/disjoint-c-exceptions-corridors` |
| [`research/path-intersections`](https://github.com/Bropdrop/erdos64-lean/tree/research/path-intersections) | [`1a73b02`](https://github.com/Bropdrop/erdos64-lean/commit/1a73b028732da0409b1cf7c3541fbcebd7db024a) | [Draft #3](https://github.com/Bropdrop/erdos64-lean/pull/3) → `research/contraction-obstruction` |
| [`research/pentagon-058`](https://github.com/Bropdrop/erdos64-lean/tree/research/pentagon-058) | [`a925fb1`](https://github.com/Bropdrop/erdos64-lean/commit/a925fb13420f3fa5d4e904f6d2599497f6c7a207) | [Draft #9](https://github.com/Bropdrop/erdos64-lean/pull/9) → `research/odd-descent` |
| [`research/primitive-width-three-083`](https://github.com/Bropdrop/erdos64-lean/tree/research/primitive-width-three-083) | [`d0b897e`](https://github.com/Bropdrop/erdos64-lean/commit/d0b897efe1952ab4a7e35a8e70cdb0cf4ce83039) | [Draft #32](https://github.com/Bropdrop/erdos64-lean/pull/32) → `research/thin-layer-gap-082` |
| [`research/quotient-square-071`](https://github.com/Bropdrop/erdos64-lean/tree/research/quotient-square-071) | [`55218be`](https://github.com/Bropdrop/erdos64-lean/commit/55218be10c84499cfe63e09be6506d3b199b4eff) | [Draft #21](https://github.com/Bropdrop/erdos64-lean/pull/21) → `research/degree-three-lift-070` |
| [`research/radius-three-completion-093`](https://github.com/Bropdrop/erdos64-lean/tree/research/radius-three-completion-093) | [`823da2f`](https://github.com/Bropdrop/erdos64-lean/commit/823da2f2193835fdf6e207f054bb390f5fec6d0f) | No open PR at snapshot |
| [`research/residual-selection`](https://github.com/Bropdrop/erdos64-lean/tree/research/residual-selection) | [`3bb8f9c`](https://github.com/Bropdrop/erdos64-lean/commit/3bb8f9ca73dd979917e512544d21da951228d294) | [Draft #4](https://github.com/Bropdrop/erdos64-lean/pull/4) → `research/path-intersections` |
| [`research/rooted-packing-080`](https://github.com/Bropdrop/erdos64-lean/tree/research/rooted-packing-080) | [`0972e56`](https://github.com/Bropdrop/erdos64-lean/commit/0972e56f685e7186babeb192b212237e5057cd6e) | [Draft #29](https://github.com/Bropdrop/erdos64-lean/pull/29) → `research/rooted-triples-079` |
| [`research/rooted-triples-079`](https://github.com/Bropdrop/erdos64-lean/tree/research/rooted-triples-079) | [`409f25c`](https://github.com/Bropdrop/erdos64-lean/commit/409f25c92c6480940a5aa114d6a11461c0d5fcde) | [Draft #28](https://github.com/Bropdrop/erdos64-lean/pull/28) → `research/geodesic-metric-078` |
| [`research/series-balanced-compression-094`](https://github.com/Bropdrop/erdos64-lean/tree/research/series-balanced-compression-094) | [`47f7836`](https://github.com/Bropdrop/erdos64-lean/commit/47f7836dd39d43b32930b29c8e504561e4eb59b4) | No open PR at snapshot |
| [`research/sharp-mixed-density-075`](https://github.com/Bropdrop/erdos64-lean/tree/research/sharp-mixed-density-075) | [`2e62d1a`](https://github.com/Bropdrop/erdos64-lean/commit/2e62d1a4fd9e04b8ab66f8348c7f0f5e7363d2c4) | [Draft #25](https://github.com/Bropdrop/erdos64-lean/pull/25) → `research/one-block-exact-074` |
| [`research/short-arms-067`](https://github.com/Bropdrop/erdos64-lean/tree/research/short-arms-067) | [`3ff9d11`](https://github.com/Bropdrop/erdos64-lean/commit/3ff9d11db2ad718d61d22459b0fcbde7b86aae83) | [Draft #17](https://github.com/Bropdrop/erdos64-lean/pull/17) → `research/four-arm-066` |
| [`research/ten-block-transfer-091`](https://github.com/Bropdrop/erdos64-lean/tree/research/ten-block-transfer-091) | [`da2af64`](https://github.com/Bropdrop/erdos64-lean/commit/da2af64ea54daad92bb977e3d1f838bc62ea17cd) | [Draft #40](https://github.com/Bropdrop/erdos64-lean/pull/40) → `research/eight-block-metric-090` |
| [`research/terminal-necklace-decision`](https://github.com/Bropdrop/erdos64-lean/tree/research/terminal-necklace-decision) | [`cf682df`](https://github.com/Bropdrop/erdos64-lean/commit/cf682df08f9beac508f074bf16a9e2f344eae9a4) | No open PR at snapshot |
| [`research/terminal-pentagon-lifting`](https://github.com/Bropdrop/erdos64-lean/tree/research/terminal-pentagon-lifting) | [`f05e8bc`](https://github.com/Bropdrop/erdos64-lean/commit/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c) | No open PR at snapshot |
| [`research/terminal-transfer`](https://github.com/Bropdrop/erdos64-lean/tree/research/terminal-transfer) | [`537b60e`](https://github.com/Bropdrop/erdos64-lean/commit/537b60eee1d4c09b3af030b81ee5104fbb321193) | [Draft #5](https://github.com/Bropdrop/erdos64-lean/pull/5) → `research/residual-selection` |
| [`research/theta-cluster-density`](https://github.com/Bropdrop/erdos64-lean/tree/research/theta-cluster-density) | [`c5c210f`](https://github.com/Bropdrop/erdos64-lean/commit/c5c210f7c86ba3adb361657514d30c31d016a30c) | [Draft #42](https://github.com/Bropdrop/erdos64-lean/pull/42) → `research/terminal-pentagon-lifting` |
| [`research/theta-regions-matching`](https://github.com/Bropdrop/erdos64-lean/tree/research/theta-regions-matching) | [`ab43ecf`](https://github.com/Bropdrop/erdos64-lean/commit/ab43ecf3a9151c041ba03f66c9d13f6bee846841) | No open PR at snapshot |
| [`research/thin-layer-gap-082`](https://github.com/Bropdrop/erdos64-lean/tree/research/thin-layer-gap-082) | [`296ef4f`](https://github.com/Bropdrop/erdos64-lean/commit/296ef4f77aa650a9b614906c3f079cca4fdef3fc) | [Draft #31](https://github.com/Bropdrop/erdos64-lean/pull/31) → `research/metric-packing-081` |
| [`research/three-frontier-transfer-089`](https://github.com/Bropdrop/erdos64-lean/tree/research/three-frontier-transfer-089) | [`0b5556b`](https://github.com/Bropdrop/erdos64-lean/commit/0b5556be04a37c181516bb015e0bd47003bfc466) | [Draft #38](https://github.com/Bropdrop/erdos64-lean/pull/38) → `research/mixed-small-blocks-088` |
| [`research/three-terminal-steiner-bound`](https://github.com/Bropdrop/erdos64-lean/tree/research/three-terminal-steiner-bound) | [`70d579b`](https://github.com/Bropdrop/erdos64-lean/commit/70d579b5ee2ae0c5fc3b46e63eced40737b8a997) | No open PR at snapshot |
| [`research/triangle-free`](https://github.com/Bropdrop/erdos64-lean/tree/research/triangle-free) | [`b6a28e5`](https://github.com/Bropdrop/erdos64-lean/commit/b6a28e5b66a6fdcaaeb2aa209b6714f720369575) | [Draft #6](https://github.com/Bropdrop/erdos64-lean/pull/6) → `research/terminal-transfer` |
| [`research/twelve-block-families`](https://github.com/Bropdrop/erdos64-lean/tree/research/twelve-block-families) | [`e316d9c`](https://github.com/Bropdrop/erdos64-lean/commit/e316d9cb31c99e4d15a44f191dc43b62e9850f7a) | No open PR at snapshot |
| [`research/twelve-block-packing-092`](https://github.com/Bropdrop/erdos64-lean/tree/research/twelve-block-packing-092) | [`83d8e21`](https://github.com/Bropdrop/erdos64-lean/commit/83d8e2128baf977c12d193c651a2534025ddc584) | [Draft #41](https://github.com/Bropdrop/erdos64-lean/pull/41) → `research/ten-block-transfer-091` |
| [`research/two-vertex-strip-087`](https://github.com/Bropdrop/erdos64-lean/tree/research/two-vertex-strip-087) | [`320a4f0`](https://github.com/Bropdrop/erdos64-lean/commit/320a4f05ca562f9c5d34dca0f99353ec11d83ede) | [Draft #36](https://github.com/Bropdrop/erdos64-lean/pull/36) → `research/minimal-shore-chain-086` |
| [`research/unequal-boundary-068`](https://github.com/Bropdrop/erdos64-lean/tree/research/unequal-boundary-068) | [`07b9c6d`](https://github.com/Bropdrop/erdos64-lean/commit/07b9c6d155b161e4079aee3a614175f74f1451d4) | [Draft #18](https://github.com/Bropdrop/erdos64-lean/pull/18) → `research/short-arms-067` |
| [`research/variable-dyadic-scales-095`](https://github.com/Bropdrop/erdos64-lean/tree/research/variable-dyadic-scales-095) | [`dd79b20`](https://github.com/Bropdrop/erdos64-lean/commit/dd79b204e603f8a3fa81b15d5c46cb3663b9bb22) | No open PR at snapshot |

## Snapshot maintenance

The branch and PR lists were read from GitHub at the timestamp above.
Commit links remain immutable even when a live branch advances. Updating
this map does not rerun historical proofs, change their evidence scope,
merge a research branch, or establish the unrestricted conjecture.
