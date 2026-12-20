# Arbitrary degrees and shifted cycles

## Checkpoint 013 · Counterexample search

The [two explicit connected cubic graphs](LIFTS.md) on 636 and 42,612
vertices avoid every power of two through 32 and 64 respectively.
Their first forbidden cycles have lengths [64 and 128](lift_witnesses.txt).
We give exact simple-cycle spectra and a construction pushing the first
forbidden length past any fixed cutoff while retaining 28 triangles per
106 vertices. **Every graph in that construction still has a forbidden
cycle.** The unrestricted problem remains open.

* [Covers of a ring](RINGS.md) force a power of two when each local
  component has abelian action or at most seven sheets. The seven-sheet
  test considers 25,471,105 bead triples up to simultaneous conjugacy.
* [How many sheets must mix](DENSITY.md) gives three inequalities for
  any hypothetical counterexample covering the 106-vertex control in
  packet 042. At degree 402, at least 1,791 of 2,814 piece sheets must
  mix internally. [CoverDensity.lean](CoverDensity.lean) checks the
  first inequality from explicit arithmetic hypotheses.
* [Eight-sheet covers](EIGHT.md) would need group A₈ or S₈. A rank
  computation on 53 independent 32-cycles fixes the parity of all
  closed-walk permutations up to one binary choice.
* The [nine-hub test](HUBS.md) forces a 4-, 8-, 16- or 32-cycle at any
  order above 64 when deleting at most nine vertices leaves maximum
  degree two. [A short subdivision of K₄](CHAIN_K4.md) rules out
  independent path intervals [w,2w−1] on all its edges when w ≥ 4
  and the subdivision has at most 20 edges.
* [Sibling-preserving leaf matchings](CHERRIES.md) and
  [level matchings on parallel paths](RAILS.md) exclude two classes
  of attempts to repair the degree-two sites in the earlier examples.
  The latter includes sharp bounds through nine available mates.

### Reproduce checkpoint 013

The base for this update is `e9f8114e611679b69666a808171f58b294ab90eb`.
Run from the repository root with Lean 4.35.0, Python 3.10+, Bash,
GNU coreutils and a C++17 compiler supporting GCC builtins. The script
uses the output directory for generated edge lists, witnesses, compiled
programs and a replay log for the piece enumeration. The native
enumerations take several minutes. Each linked note also gives its own
smaller tests. These checks are separate from the standard Lean audit.

    build=$(mktemp -d)
    python3 scripts/verify_lean.py --output "$build/audit"
    lean research/ozzy-unrestricted-001/CoverDensity.lean
    bash research/ozzy-unrestricted-001/replay_013.sh "$build/graphs"

## Checkpoint 012 and the order-64 replay

The [order-64 native replay](REPLAY64.md) is complete.
All 194 auxiliary and 1,342 ordinary roots passed across batches, covering
19,020,293,185 decisions. This relies on the mathematical reductions and
native checker. The unrestricted Erdős–Gyárfás conjecture remains open.

* [Ordered pairs on a longest cycle](CONTACTS.md) bounds the number of
  nearby contacts with exterior components and chords without assuming any
  three-edge cut. The switching and counting steps have a standalone
  [Lean check](ContactPairs.lean) with explicit circuit hypotheses.
* [Small attachment sets](PORTS.md) raise the three-port bound from 37
  to a sharp 43 for a 2-connected exterior of order above three with
  three distinct rim contacts. For four ports, the corresponding lower
  bounds are 28, 42 and 44 at orders 6, 7 and at least 8. The checks
  exhaust ear additions and small placements, independently of Devine.
* [Losing old vertices](DROPS.md) proves that no fixed number of
  omissions suffices for a local extension rule. The
  [terminal version](TERMINAL_DROPS.md) retains the twelve-cycle
  power-path union, its ten cubic nonterminals and a shifted path to
  a vertex five steps from both terminals. The [subcubic version](RIGID.md)
  has no high vertices and no odd cycle of length at most sixteen.
  For any prescribed radius all nearby nonterminals are cubic. The
  distant degree-two vertices still prevent global minimality.

The most direct missing step for the shifted-path strategy is to exploit
the [global deficit restrictions](CHECKPOINT.md) on regions outside
the path. Proximity to both terminals and the shape of the power-path
union alone cannot force a bounded-loss extension. The packing bound
works for any number of exterior components but does not bound how
many components a minimal counterexample may have.

### Reproduce checkpoint 012

From the repository root with the pinned Lean 4.35.0 and Mathlib set up,
run the standard audit and then the independent checks. Use Python 3.10+
with assertions enabled and a C++17 compiler supporting GCC builtins.

    build=$(mktemp -d)
    python3 scripts/verify_lean.py --output "$build/audit"
    lake env lean research/ozzy-unrestricted-001/ContactPairs.lean
    cd research/ozzy-unrestricted-001
    python3 -I check_receipts.py
    python3 -I check_contacts.py
    g++ -O3 -std=c++17 -Wall -Wextra -pedantic check_ports.cpp -o "$build/ports"
    python3 -I check_port_rims.py "$build/ports"
    python3 -I check_drops.py
    python3 -I check_terminal_drops.py
    lean RigidCuts.lean
    python3 -I check_rigid.py

The standard audit checked 3,295 declarations at this checkpoint. The
six new standalone Lean theorems used only `propext`, `Classical.choice`
and `Quot.sound`. The first Python check verifies a receipt census.
See [the replay instructions](REPLAY64.md) to check the original trees.
The cumulative base is `961e597cb75ae1d762dbb2788ec79bf07c261990`.
The previous checkpoint ends at `e5165a9d91690c41dc777ad3734101edcfecf6fe`.

## Earlier checkpoints

**Checkpoint 011.** [Rotation endpoints and path growth](ROTATION.md)
gives sharp lower bounds of four and seven on trapped endpoint sets,
the latter with six-cycles excluded. Either terminal edge starts a
16-edge path avoiding the opposite terminal under disjoint neighborhoods.
[Longer examples](TRAP.md) show that even changing both ends cannot
always keep every old vertex when extending a shifted path.

**Checkpoint 010.** [Closing shifted paths](CLOSE.md) gives Lean
criteria for a dyadic cycle, a 15-edge extension test and a local
control with two triangles on a long path. [The seven-step proof](SEVEN.md)
forces a long shifted path in all three exceptional shapes while
allowing odd cycles outside the power-path union.

**Checkpoint 009.** [A short-distance obstruction](SPOKES.md)
uses a three-spoke comparison and finite checks on all three shapes.
In the absence of a local pair of odd cycles of total length at most
sixteen, a nearby vertex needs a terminal path of length 2^k−1 at
least fifteen when the opposite terminal is deleted.

**Checkpoint 008.** [Switching at unequal positions](SPLICE.md)
tests cycles in two paths of any lengths, with separate Lean
construction lemmas. [The path union](CHAINS.md) classifies three
exceptional shapes at maximum length eight under two explicit
short-cycle exclusions, with no bound on degrees.

**Checkpoint 007.** [Cycles from paths at fixed positions](LAYERS.md)
derives a cycle or a shared high-degree vertex in Lean, and treats
eight-edge paths separately. The written reduction works at arbitrary
degrees and does not require a three-edge component.

**Checkpoint 006.** [Spanning returns and long terminal paths](CHECKPOINT.md)
gives three standalone Lean theorems, two further written constraints
at separators and instructions for the resumable order-64 replay.

**Checkpoint 005.** [Devine's finite bound and returns through a cut](DEVINE.md)
records the initial audit and a conditional return lemma allowing deleted
boundary edges. [Checkpoint 012](REPLAY64.md) supersedes its partial counts.

**Checkpoint 004.** [Simultaneous two-step projections](PROJECTIONS.md)
gives bounds on sets of incidences meeting the projected cycles at
arbitrary degree. In the subcubic case, pairwise differences in a large
binary family all give projections. The finite tests include a seven-set
example where keeping only the guaranteed number of sets loses a cycle.

**Previous checkpoint.** [A long shifted cycle through a prescribed
terminal](TERMINAL.md) uses the degree budget in the one- and
two-deficit minima to force a cycle of length at least ten, even when
there are triangles elsewhere. It includes a written proof, separate
Lean checks and independent finite tests.

## Six-cycle witnesses on an open packing

Local base `961e597cb75ae1d762dbb2788ec79bf07c261990`, branch
`research/ozzy-unrestricted-001`. The initial checkpoint concerns the first even
shift, length 4+2. All graphs below are finite and simple.

**Lemma.** In a triangle-free graph with no 4- or 8-cycle, partition the
six-cycles into components by joining pairs that share a two-edge path.
Every nonsingleton component consists precisely of the unions of pairs of
arms of a single maximal family of internally disjoint three-edge paths
between two poles. The unordered pole pair is unique. Every component's
vertex union has diameter at most three measured in the ambient graph.
Degrees are unrestricted and pentagons are allowed.

**Proof.** Fix a turn shared by two distinct hexagons. Their remaining
four-edge paths run from the same start to the same finish. Disjoint interiors
give an eight-cycle. At a shared interior vertex reached after i,j edges,
the two prefixes have total length i+j and the two suffixes total 8-i-j.
If the first edges differ and the last edges differ, each pair contains a
cycle (follow to a first reintersection). One pair has total length at most
four, impossible. Thus all hexagons using the turn agree pairwise in
at least one of their two extension edges. A family of ordered pairs with
this property has a common coordinate: once two first coordinates differ,
their common second coordinate is forced on every other pair. This gives
a common three-edge path. Distinct complementary three-edge paths sharing
an interior in the same position would create a square; sharing an interior
in opposite positions makes a triangle with a pole. Thus the paths between
these poles are internally disjoint, including the common path. Take all
three-edge paths between these poles.

To prove uniqueness on each hexagon, label it cyclically 0 through 5.
Two different antipodal pole pairs may be labeled (0,3) and (1,4) by
dihedral symmetry. Each needs an additional three-edge path, internally
off the hexagon by the preceding disjointness argument. If these two
additional paths are internally disjoint, close them with 01 and 34
to get an eight-cycle. If they meet after i,j edges from 0,1, their
prefixes with 01 contain a cycle of length at most i+j+1. Their suffixes
with 34 likewise give one of length at most 7-i-j. One bound is at most
four. Hence each shared turn on this hexagon leads to the same unordered
poles. Propagate along the component. Conversely all arm pairs belong to
one component because pairs sharing an arm share a turn, and any two pairs
are linked this way. Any two vertices on the arms have distance at most
three via a pole or along an arm. A singleton hexagon has diameter at most
three as well.

**Consequence for packet 048.** Take the triangle-free case of the
least-order nonempty dyadic-free graph of total degree deficit at most two,
with minimum-edge tie. On a set S of centers at pairwise distance at least
four, let U be the centers whose singleton deletion has a six-cycle witness.
Then the turn-sharing components of six-cycles meeting U hit exactly one
center of S each. At least |U| distinct such components are required, even
if the poles have unbounded degree. For every s in S outside U the singleton
deletion forces an actual cycle through s of length P+2 at least ten, by
[the packet's deletion theorem](../boundary048/shift/README.md).
This localizes its shortest witnesses. It does not bound the number of
components or force longer witnesses to meet in a prescribed way.

**Additional length restriction.** Write the arms as u-a_i-b_i-v. A simple
path of length h with interior outside the union, between sites on distinct
arms of a nonsingleton component, produces cycle lengths h+2,h+4,h+6 for
a_i to a_j and h+3,h+5,h+7 for a_i to b_j. Take the routes via either pole
or via both poles using a third arm. These are exactly the lengths of routes
in the arm subgraph: a simple path can use each pole at most once. Thus in
a dyadic-free graph every one of the corresponding lengths avoids powers
of two. Exterior edges that already belong to an arm do not occur for the
specified endpoint pairs.

**Negative control for the unrestricted extension.** Take the union of
0-1-2, 2-3-4-5-0, and 2-6-3-7-0. The two hexagons share the displayed turn
and differ at both ends. The center 1 is outside triangles, yet the graph's
exact cycle spectrum is {3,5,6,7}. Packet 048 permits centers outside
triangles in graphs with triangles elsewhere. That condition alone therefore
cannot force extension to a common three-edge path. The example has
degree-two vertices and does not meet the global minimality hypotheses.
The conditional obstruction leaves the conjecture open.

**Relation to earlier arguments and Lean.** Packet 010, shell/STRICT.md,
used the two-path argument for a cubic graph of girth at least six under a
turn-count equality hypothesis. Packet 035, girth/README.md, already bounds
third paths for antipodal pairs on a shortest even cycle: at girth six
there can be at most one such pair on that cycle. Here a pentagon may
be shorter than the hexagon. The crossing-poles exclusion classifies
whole overlap components without cubicity or that equality. In
Erdos64/ShiftedCycles.lean, shifted_conflict requires two cycles based at the
same vertex, positive proper prefixes with the same endpoint, a dyadic-free
graph, and the stated length balance. For lengths six and prefixes two,
it forces a shared vertex outside both prefixes. The fixture realizes this
alternative at 3. The separate shifted_dyadic theorem needs the opposite
support containment. Minimality.lean's CounterexampleOrderMinimal quantifies
over nonempty graphs of minimum degree at least three. The deficit-two
minimum used above is the stronger auxiliary written reduction. The
classification itself uses neither minimum.

**Verification.** From the base with the patch applied, run:

    python3 scripts/bootstrap_lean.py --directory ../toolchains
    export PATH="$PWD/../toolchains/lean-4.35.0-linux/bin:$PATH"
    export XDG_CACHE_HOME="$PWD/../cache"
    python3 scripts/verify_lean.py --fetch-cache
    python3 scripts/verify_comparator.py --target shifted
    lean research/ozzy-unrestricted-001/Turn.lean
    python3 research/ozzy-unrestricted-001/verify.py

Turn.lean proves the arbitrary-family coordinate lemma and computes the
fixture spectrum and the two overlap checks with kernel reduction.
The graph classification, labeling completeness and application to packet
048 have written proofs. The new file is compiled separately from the
repository's default build and audit. The Python DFS enumerates all 34
partial identifications of the three interiors of two complements, including
all 22 differing at both ends, and all seven partial identifications of two
additional three-edge detours. These exhaust shapes up to fresh labels,
since each individual path is simple. Extra graph edges preserve a found
cycle. Separate controls isolate each forbidden length. It also tests the
entire spectrum in 256 arm-family-plus-path graphs (3–6 arms, both endpoint
types, h=1–32). No search of all minimum-degree-three graphs is implied.

The follow-up [triangle-pair theorem](TRIANGLES.md) handles six-cycles
through a fixed turn even when triangles are present.

## Packet inventory

Read-only fetch of public branches and PR heads recovered all 14 requested
packet directories. To reproduce from a clone:

    git fetch origin '+refs/pull/*/head:refs/remotes/pr/*'
    git ls-tree -r --name-only aff352e -- verification/research048
    git ls-tree -rd --name-only 961e597 -- research/
    git ls-tree -rd --name-only 0b5b63d -- research/

| Packet | Directory | Source containing the directory | Subject |
|---|---|---|---|
| 048 | research/boundary048 | 961e597; archive aff352e in PR 8 | arbitrary-degree reduction and shifted cycles |
| 049 | research/boundary049 | 961e597 | four-edge cuts and routing |
| 050 | research/boundary050 | 961e597 | simultaneous turns and path lengths |
| 051 | research/boundary051 | 961e597 | sparse high vertices and single links |
| 052 | research/independent052 | 961e597 | simultaneous prescribed junctions |
| 053 | research/independent053 | 961e597 | alternating-rim penalties |
| 054 | research/independent054 | 961e597 | connected-core switching |
| 055 | research/independent055 | 961e597 | cycle-rank penalties |
| 056 | research/independent056 | d4b98cb | disconnected cores and two-edge cuts |
| 057 | research/independent057 | 961e597 | line-graph quotient routing |
| 058 | research/independent058 | 0b5b63d | pentagon reduction |
| 059 | research/independent059 | 0b5b63d | attack map and mixed factors |
| 060 | research/independent060 | 0b5b63d | bundles and mixed-star certificates |
| 061 | research/independent061 | 0b5b63d on research/cycle-factor-061, PR 12 | four-link theorem and local ring classification |

The packet inventory records fetched Git artifacts. Historic hosted CI jobs
and every archived verifier were outside the replay for this checkpoint.

## Checkpoint replay

The shifted comparator accepted all four existing shifted-cycle statements
with the default Lean, NanoDa, and con-ron kernels. It requires a Linux
host permitting bubblewrap user namespaces. Independent axiom inspection
of Turn.lean reports no axioms for fixtureSpectrum, overlapControls and
crossingControls; fixedExtension uses propext, Classical.choice and Quot.sound.
