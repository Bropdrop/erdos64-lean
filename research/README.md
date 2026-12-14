# Current research on Erdős 64

The general conjecture is open in this repository. A dyadic cycle
is simple and has length a power of two at least four.

* [Packet 051](boundary051/README.md) routes single links in a
  tree of blocks, handles four-way branching for induced rings
  and gives a regional inequality with arbitrary link counts.
  It corrects the degree-five enlargement and checks rooted
  trails through eight marks. Lean verifies lifting exact paths
  and disjoint packings. The general reduction isolates pieces
  with many contacts and just three or four further exits.
* [Packet 050](boundary050/README.md) chooses simultaneous turns
  in trees of cycles even with arbitrary cyclic orders. It proves a local bound
  with seven links per cycle under a sparsity condition and
  checks rooted routing through six marks. Lean verifies exact
  cycles and a packing inequality for even subcubic selections.
* [Packet 049](boundary049/README.md) proves the local size bound
  for primitive cubic cores at cyclic edge connectivity five.
  It forces repeated bounded four-edge routing failures and
  ordered tripods with unbounded costs in the remaining limits.
  Lean checks actual cycle lifts from complete bipartite minors.
* [Packet 048](boundary048/README.md) forces arbitrarily large
  complete bipartite minors in surviving primitive cubic cores
  and bounds treewidth logarithmically under a fixed excluded
  clique minor. It proves local splitting, four-edge routing and
  simultaneous even shifts. Lean checks exact cycle recombination.
* [Packet 047](boundary047/README.md) proves a local bound in
  primitive cubic graphs, forcing nested nonplanar subgraphs
  of treewidth at least six in any large all-singleton survivor.
  It gives two unrestricted-order treewidth theorems, a surface
  theorem for all seven regions and new minimum-order conditions.
  Lean checks the exterior tests and the eight-vertex spectrum.
* [Packet 046](boundary046/README.md) proves 4, 8, 16,
  32 or 64 for all cubic planar graphs and for planar
  graphs of minimum degree three or more excluding two
  triangle configurations. A seven-region reduction and
  an exact exterior test address unrestricted graphs.
  Lean checks interval attainment, charge and the triple
  classification. The structural arguments use written
  proofs and finite certificates.
* [Packet 045](boundary045/README.md) proves 4, 8 or 16
  for triangle-free planar graphs of minimum degree three
  or more. It reduces the cubic case to four explicit pieces
  on a core with one vertex removed. It also treats uneven
  branching and positive mean passage length surplus.
  Lean checks the numerical selection and conditional lift.
* [Packet 044](boundary044/README.md) forces a dyadic cycle from
  a positive fraction of vertices covered by long disjoint
  paths in the large 3-connected bounded-degree setting.
  It handles planar graphs and the selected graphs of the
  general reduction with unrestricted degrees. Repeated
  contacts force short closing paths at bounded mean travel.
  Dispersed contacts give a separate lifting argument.
* [Packet 043](boundary043/README.md) forces any fixed
  number of independent two-edge increases on simple
  cycles, through almost every prescribed edge or turn
  in the bounded-degree 3-connected setting. The closing
  paths work on all intervals, with a quantitative lower
  bound on travel or closing costs in a dyadic-free graph.
* [Packet 042](boundary042/README.md) forces ordered choices
  on a path and, under stronger connectivity, on actual
  cycles. Bounded mean local bypass cost on a long geodesic
  suffices. It covers treewidth at most three and matchings
  on ten-cycles under stated parallel conditions. Lean checks
  the two-power placement argument for bounded section costs.
* [Packet 041](boundary041/README.md) proves the conclusion
  for sufficiently large connected vertex-transitive graphs
  of degree at least three. It forces a linear packing of
  short even cycles in a hypothetical counterexample, and
  rules out linear diameter under 3-connectivity. Lean checks
  the common-power lift and two smaller-order bounds.
* [Packet 040](boundary040/README.md) constructs independent
  changes and selects the return contacts to reach a power in
  graphs with sufficient expansion or treewidth. It bounds
  treewidth in the selected graph with no degree ceiling.
  Lean checks a placement criterion for paths with an actual return.
* [Packet 039](boundary039/README.md) selects a region with
  disjoint complete paths on distinct long bridges and combines
  independent route changes in a single cycle for three-edge
  attachments. An odd-cycle version gives consecutive integer
  lengths. Lean checks the path forced by collapsing contacts.
* [Packet 038](boundary038/README.md) forces polynomially many
  vertex-disjoint attachment edges or chords on distinct long
  bridges of a longest even cycle, allowing arbitrary degrees.
  Lean checks the two complementary cycles and a quadratic
  packing bound for short intervals joining different sets.
* [Packet 037](boundary037/README.md) bounds the concentration
  of long contacts at one exterior component without a degree
  ceiling. With bounded degree it forces a growing number of
  distinct long bridges. Lean checks the return path, simple
  cycles and a three-contact identity in the two-path setting.
* [Packet 036](boundary036/README.md) bounds all separating
  pairs in the return reduction and forces many long-bridge
  attachments on longest even cycles. It gives simultaneous
  shortenings under Hamiltonian and partition hypotheses.
  Lean checks dyadic coverage and jumps for chains of even lengths.
* [Packet 035](boundary035/README.md) forces long bridges or
  many separated marks when an actual return is short. It bounds
  the distribution of chords on even cycles and improves the
  density gap in ordinary and one-deficit minima. Lean checks
  the sumset theorem and its application to simple cycles.
* [Packet 034](boundary034/README.md) gives a return path in
  every one-deficit minimum, a terminal interval from sufficiently
  many bounded layers, and a polynomial gap in the number of
  high-degree vertices. Lean checks series of simple paths and
  Fibonacci spacing. Two external enumerations check the binary
  incidence labels and reverse deletion histories.
* [Packet 033](boundary033/README.md) proves the graph of whole
  components in the cubic girth-ten contact setting has girth at
  most 40 if simple and the original graph has no dyadic cycle.
  The result allows the specified groupings. For clean components
  there must be an eligible circuit on at most six blocks after
  the specified triangle grouping if the graph remains simple. The evidence also covers overlapping doubled links.
  Lean checks the four-path identity for all edge weights.
* [Packet 032](boundary032/README.md) proves disjointness and
  separation of internal returns on arbitrarily long degree-two
  intervals, and a quadratic packing bound for rings under the
  contact assumptions below. The deletion theorem now retains
  every longer component. A construction defeats all such tests
  with any fixed cycle cutoff. A separate four-path identity
  applies to the general terminal reduction. Lean checks two
  simultaneous returns and their 32-cycle application.
* [Packet 031](boundary031/README.md) extends the matching
  theorem below to all components of up to three faces.
  A failure needs an isolated pair and adjacent degree-two
  faces per connected component of the original graph.
  Every selection satisfies $n+80\le24(U+E)$. Four-face paths
  whose ends meet require six distinct isolated faces or pairs
  apiece. These are written proofs with external checks.
  Lean verifies a general independent triple and the simple
  cycle formed by three compatible detours.
* [Packet 030](boundary030/README.md) proves the dyadic conclusion
  in cubic girth ten when all edges belong to one to three
  ten-cycles, every vertex has a missing turn, and the graph
  of exact three-edge intersections of ten-cycles has maximum
  degree one. Dropping that last condition, a failure needs both
  an isolated pair and a face of degree two in every component.
  The graph proof uses finite checks. Lean verifies a separate
  residue theorem for odd joins modulo $2n$.
* [Packet 029](boundary029/README.md) proves that in cubic
  girth ten with all edges on ten-cycles and some missing turn
  at each vertex, a dyadic-free component needs an isolated
  double edge. A multiplicity cap of three forces ten such edges
  and an isolated pair in the graph of three-edge intersections.
  The graph arguments use finite checks. Lean separately proves
  the six-choice residue theorem for arbitrary odd widths.
* [Packet 028](boundary028/README.md) proves the dyadic
  conclusion for cubic girth ten with every edge on a ten-cycle
  and no pair of ten-cycles meeting along exactly three edges.
  Every selection in a failure satisfies $n\le190U+152E$.
  The graph proof uses finite checks. Lean verifies a separate
  pruning theorem and a conditional obstruction.
* [Packet 027](boundary027/README.md) proves the alternating
  ten-cycle result with three shared slots per face, including
  triangle and diamond intersections. Its cubic application
  needs just a selection covering every edge once or twice in
  girth ten. Every turn-disjoint selection in a hypothetical
  failure misses at least $n/148$ edges. The graph proof uses
  external checks. Lean verifies the switching arithmetic.
* [Packet 026](boundary026/README.md) obtains a simple dyadic
  cycle in any simple graph containing a finite nonempty family
  of ten-cycles meeting exactly along single edges, each sharing
  five alternating edges with distinct neighbors, with two cycles
  per shared edge and triangle-free intersection graph.
* [Packet 025](boundary025/README.md) forces a ten-cycle with at
  least five missing turns within two face intersections of every
  ten-cycle and $46U\ge15n$ globally in cubic girth ten without
  16- or 32-cycles. It also constrains repairs of a whole star,
  proves a second meeting is necessary for certain paired paths
  and lets the binary projection exclude any one prescribed odd
  cycle. Lean checks two simultaneous endpoint choices without
  a girth hypothesis under smaller-order minimality.
* [Packet 024](boundary024/README.md) forces four missing turns
  per ten-cycle and $2861U\ge729n$ globally in a cubic graph of girth
  ten with neither a 16- nor a 32-cycle. Exterior paths force at
  least 1,666 vertices around a particular 52-vertex example under
  the added exclusion of a 64-cycle. Further results constrain the
  odd witnesses and the two possible ways to project a binary
  adjacency solution. Lean verifies forced overlap at general girth.
* [Packet 023](boundary023/README.md) shows that any cubic graph of
  girth ten with no 16- or 32-cycle has at least $n/21$ turns
  on no ten-cycle, including in nonbipartite graphs. At girth
  $P+2$ for powers of two $P\ge8$, full coverage by weighted
  shortest cycles forces a local weight ratio greater than three
  unless there is a $2P$- or $4P$-cycle.
* [Packet 022](boundary022/README.md) restricts overlapping shortest
  cycles without assuming any decomposition. It proves dyadic cycles
  for cubic graphs of girth $P+1$ with all edges covered and cubic
  bipartite graphs of girth $P+2$ with all turns covered by shortest
  cycles, for powers of two $P\ge4$ and $P\ge8$ respectively.
* [Packet 021](boundary021/README.md) uses exterior path separation
  to force at least 355 vertices in any minimum-degree-three extension
  of the 17-link control avoiding the first six dyadic lengths.
  With four occupied positions per pentagon and simple two-edge links
  with separate interiors, it excludes all nonalternating systems.
  In a failure a repeated 17-link circuit forces a meeting circuit
  with at least 244 links and 23 repetitions simultaneously.
* [Packet 020](boundary020/README.md) handles parallel links,
  shared neighbors and separated missing positions on pentagons.
  A circuit switch permits a missing position at every block when
  the link graph is simple, the two-edge links have disjoint interiors
  and each paired circuit visits distinct pentagons. A separate proof
  allows self-repetitions through 16 links. The two new Lean theorems check the
  arithmetic and lift when a qualifying ring is supplied.
* [Packet 019](boundary019/README.md) formalizes four exterior
  path tests, including a degree exception. The written results
  include a three-cycle theorem for ordinary pentagons, a polynomial
  boundary estimate for pentagons after triangle contraction and
  a projection for all larger scales with explicit contact windows.
  Finite checks bound extensions of the 59-vertex control.
* [Packet 018](boundary018/README.md) gives a direct edge and a
  disjoint return at each optimized block separately, and a
  simultaneous test on partitions of exterior contacts. A triangle
  in a cubic minimum forces dyadic extensions for all three pairs.
  The control shows the role of degrees outside the triangle.
* [Packet 017](boundary017/README.md) obtains disjoint paths of one
  bounded power-of-two length joining different cycles after
  simultaneous short-cycle replacements. Maximum packing cardinality
  is preserved. The [uncapped proof](boundary017/FINITE_LINKS.md)
  allows lengths 1, 2, 4 and 8. It also gives an unconditional version
  for maximum degree four with three short cycle lengths excluded.
  [Mixed blocks](boundary017/window/README.md) permit some missing
  contacts, and [finite exhaustion](boundary017/cuts/README.md)
  advances the two-deficit bound through order 24.
* [Packet 016](boundary016/README.md) excludes arbitrary-degree
  dyadic-free graphs with total degree deficit at most two through
  order 23. Its [finite certificate](boundary016/finite/README.md)
  replays 852 subtrees. A stationary walk argument forces bounded
  dyadic links even with cycles outside the packing. The
  [inter-block bound](boundary016/stationary/CROSS.md) controls
  the degree sum of every set meeting all such cross links.
  New results also cover series of two-edge cuts and uniform factors.
* [Packet 015](boundary015/README.md) proves that a fixed positive
  density of disjoint links of a common power-of-two length between
  sufficiently long cycles, with bounded multiplicity per pair, forces
  a simple dyadic cycle. A minimum failure must contain many bounded
  cycles in every region with a small external boundary. The new
  [contact bounds](boundary015/CONTACTS.md) and the
  [remaining problem](boundary015/README.md#continuation) concern
  simultaneous choices through short cycles and their attached trees.
  The heptagon and nonagon factor cases at the corresponding girth
  bounds are settled by written proofs and finite checks.
* [Packet 014](boundary014/README.md) addresses cyclic order. It
  forces many vertex-disjoint links of one length in the set
  1, 2, 4, 8. Choosing the most disjoint cycles and minimizing
  their total length forces compatible arc choices above an explicit
  threshold. Failure of the projection test at that density would
  contradict order minimality. The [theta identity](boundary014/THETA.md)
  eliminates a common odd divisor under a further density condition.
  The [remaining cases](boundary014/README.md#what-still-fails)
  concern the actual subset sums and the case of many small blocks.
* [Packet 013](boundary013/README.md) establishes a linear supply
  of links of bounded length in every maximal cycle collection of
  a hypothetical one-deficit minimum, without a degree ceiling.
* [Packet 012](boundary012/README.md) gives the weighted descent
  mechanism and separate results for chords and linked twelve-cycles.

The [formal verification archive](../verification/research013/README.md)
covers the Lean statements through weighted descent. The
[ordered-link replay](../verification/research014/README.md) is
separate computer-assisted evidence for packet 014. The universal
graph arguments of packets 013 and 014 are written proofs.
