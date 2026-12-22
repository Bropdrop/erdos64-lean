# Packet 005 replay across the 64-bit boundary

**Audit finding.** The cap-65 computation reproduces, and the same
verification at cap 68 extends the bound through order 136. Every
nonempty finite simple cubic bipartite graph on at most 136 vertices
has a simple C4, C8 or C16, subject to the written reductions and native
verification below. Consequently the pinned Packet 042 control has no
counterexample permutation cover of degree 1 through 68. The two
conclusions have different dependencies.

The other task's `closure65.tar.gz` was absent here. This is an independent
regeneration using [Packet 005](../../boundary005/bipartite/README.md)
at checkpoint `0214e8da1ede3376675fb14eca59c470e0ef72d3`. It cannot
authenticate the absent archive. The computations use its public
predecessor's stream grammar and search heuristic. [read.cpp](read.cpp)
is a separate implementation of the verifier. No external graph census,
published order bound or solver result is needed.

## Run the checks

From the checkout root use Python 3.10+, g++ with C++17, OpenMP,
128-bit integers and GCC sanitizers. The Lean entry point uses the
repository toolchain and pinned Mathlib. For example, to keep and reuse
local streams choose a new directory outside the checkout.

```sh
p=research/ozzy-unrestricted-001/packing
out=$(mktemp -d)
python3 -I "$p/replay.py" --checkpoint "$out" --caps 64 65 --reference
python3 -I "$p/replay.py" --checkpoint "$out" --caps 68 --reference
bash "$p/lean.sh"
```

Omitting `--checkpoint` generates missing streams in temporary storage.
The default uses four producer threads with a timeout of 720 seconds
per native invocation. Adjust `--jobs` and `--timeout` on slower machines.
Existing streams must agree with the receipt and pass a full replay.
The `--reference` option adds a second replay with Packet 005's reader
modified only by changing the cap guard to 68 and its seen table to 136.
The unaltered public cap-64 entry point is

```sh
python3 -I research/boundary005/bipartite/replay.py --cap 64 --checkpoint "$out"
```

The scheduling and walk controls also run individually with
`python3 -I "$p/coverage.py"` and `python3 -I "$p/walks.py"`.
For timing, the pinned cap-64 entry point
took 253 seconds from scratch. Cap 65 used about 165 seconds to generate
all streams on three workers and 16 seconds of reader CPU time.
The small receipts contain every digest and expected counter. The
streams themselves occupy 519,696,406 and 734,602,579 bytes at caps
64 and 65 respectively. Cap 68 required 2,154,129,895 stream bytes
and 466 seconds total with the independent reader and four producer
threads. With a separate stream archive use GNU tar with zstd to unpack
the three binary files directly into the checkpoint directory before
invoking the matching cap. A single larger cap covers all smaller
components. There were no standalone runs at 66 and 67.

## Proof of the graph reduction

Take a connected component. Cubicity implies equally many vertices
v in each part, by degree sums. Regard one part as points and the other
as blocks of three points. A pair on two different blocks gives a C4.
With C4 excluded we therefore have a linear triple system. There are
two cases.

### A six-cycle exists

Name the three points in order 0,1,2. The blocks between them become
013, 124, 025. None of the third points is among 0,1,2 or equal to
another third point, by pair uniqueness. In the remaining block at 0
the only old partner still allowed is 4. The two possibilities up to
first-appearance labels are 046 and 067, roots 1 and 2.

### No six-cycle exists

If C4 and C8 are absent we have girth at least ten. Two independent
routes work here.

* **Root 3.** At girth at least twelve and with no C16, the 384
  nonbacktracking walks of length eight from a point x are simple
  paths. Two with the same endpoint and different first and last
  edges would be internally disjoint. A shared interior vertex would
  yield two different prefixes and two different suffixes, each pair
  with combined length at least twelve, exceeding the total sixteen.
  Disjoint interiors instead give C16. Thus all paths to any given y
  have a common first edge or a common last edge. If two first edges
  differ their last edges agree, and a path with a different last edge
  would have to agree with both first edges. Reverse the family if
  necessary. There are at most four three-edge prefixes with first
  edge fixed, and each has at most one five-edge continuation to the
  specified endpoint by girth. This gives at least 96 endpoints in
  addition to x, all on its own side. At caps below 97 this forces
  girth ten. Label the five points of a shortest ten-cycle in order
  0 through 4. The five blocks are {i,(i+1) mod 5,i+5}. An extra point
  on the cycle would make a chord, and coincident extra points would
  join two blocks by a two-edge shortcut. Both contradict girth ten.
  This is root 3, where six-cycle rejections are sound.
* **Integer walk bound.** The next proof gives v ≥ 133 without C4, C6,
  C8 or C16 and eliminates this case even without root 3.

## Independent proof of the 133-per-side bound

Let A be adjacency and N = 2v. Write Fₖ for the matrix counting
nonbacktracking k-step walks. The recurrence is

    F₀ = I,  F₁ = A,  F₂ = A² − 3I,
    Fₖ = A Fₖ₋₁ − 2 Fₖ₋₂   for k ≥ 3.

When prepending an edge, the bad walks reverse immediately. Each
remaining walk of positive length allows two choices for this detour
because its own first edge is unavailable. For zero length there are
three choices.

For even k ≥ 2, let Cₖ count cyclically nonbacktracking rooted directed
closed walks, including the last-to-first junction. Strip off matching
opposite first and last edges until the core is cyclic. A nonempty
internally nonbacktracking closed walk cannot strip to nothing because
the middle would backtrack. For a tail of length j ≥ 1 the first edge
out from the core avoids its two distinct core neighbors, hence has
one choice. Each further step has two choices. Repetitions elsewhere
on the tail are permitted. Thus

    tr Fₖ = Cₖ + sum over j = 1,...,k/2−1 of 2^(j−1) Cₖ₋₂ⱼ.
    C₁₆ = tr(F₁₆ − F₁₄ − F₁₂ − F₁₀ − F₈ − F₆ − F₄ − F₂).

If a cyclically nonbacktracking 16-walk repeats a vertex before the
final return, the two resulting closed subwalks each have no internal
backtrack. Each must contain a simple cycle, so both have length at
least ten. This is impossible. Therefore absence of C16 gives C₁₆ = 0.

Set Qₖ = Fₖ − Fₖ₋₂ − Fₖ₋₄ − ... − F₂ − I and Y = Q₈. The scalar
polynomial identity Q₈² = Q₁₆ + 512 holds by expansion. Substitution
of A is valid in the commutative subring generated by this one matrix.
Taking traces gives tr(Y²) = 511 N. The matrix Y is symmetric and
supported on same-part pairs, with diagonal −1 since no positive
closed nonbacktracking walk through length eight exists. Its row sum
is Q₈(3) = 257. Thus each off-diagonal row on the same part has v−1
integer entries summing to 258, and their squares total 510 N across
the whole graph. Every integer z satisfies

    z² ≥ 3z − 2,    since (z−1)(z−2) ≥ 0.

Consequently 510 ≥ 3·258 − 2(v−1), or **v ≥ 133**. This argument uses
cubicity. There is no assertion of sharpness or extension to arbitrary
irregular graphs. [walks.py](walks.py) checks the coefficients and
compares the trace formulas with direct cyclic walk enumeration on
K₃,₃, the Heawood graph and the Harries graph. The girth-ten control
has 123,360 rooted directed cyclic 16-walks, all simple. The girth-four
and girth-six controls have cyclic 16-walks and no simple C16.

## Why the packing search covers every target

At any state m points and n blocks have been introduced in order.
A missing block through an old point p of degree below three must use
two other deficient old points, one old and one fresh, or two fresh.
For any two deficient old points the reader can exclude a common
future block if the pair is already present or an old simple path
of length 6 or 14 connects them. Only at root 3 can a path of length
4 do the same. The new block closes the indicated cycle. Its third
incident point can be on the path, since the cycle uses just two
incidences with the new block. The reader checks these paths on actual
point and block vertices. It never treats a closed projected walk as
a simple cycle without checking vertex distinctness.

### Packing rejection

For each designated p, let R(p) contain every other deficient old point
unless excluded as above. Missing exclusions enlarge R and are safe.
Linearity requires exactly 2(3−deg(p)) distinct other partners across
the missing blocks at p. At least

    f(p) = max(0, 2(3−deg(p)) − |R(p)|)

must be fresh. Count R **before** lower bounds, representative choices
or any other ordering filter.

For each two distinct members p,q of the packing set, the reader
requires q excluded from R(p) in one orientation, plus a simple old
path of length 4 or 12 between them. A single new block serving both
is impossible by the exclusion. In different blocks B,D a common
fresh partner z would give an additional path p,B,z,D,q. Its three
internal vertices are new and distinct, so the two paths give a
simple C8 or C16. The sets of fresh partners are therefore disjoint.
Only a **strict** violation of sum f(p) ≤ V−m closes the node at cap V.
At equality a target still fits. This is true even when the actual
component has fewer than V points and regardless of the future pivot.

### Pivot, labels and twins

At an expansion the reader permits any deficient pivot p, keeping it
until saturated. Sort only its remaining partner pairs q < r by q,
with q strictly larger than the previous q at that pivot. Pairs at p
are disjoint. In a target take the pair with least already labeled
partner if one exists, otherwise any pair. Give fresh partners
consecutive labels. They cannot appear in another pair at p, so
the increasing order is always possible. On a new pivot drop the
previous bound altogether.

Among eligible old partners greater than the bound, two of degree
one on the same unique block can be exchanged. Such a transposition
fixes p and every present block as a set. They cannot be partners in
the same proposal by linearity. Minimize the next ordered pair over
these swaps in a target. A smaller eligible twin of either partner
would strictly decrease this minimum. Both swapped labels exceed the
lower bound. Any newly swapped completion still avoids every witnessed
cycle because the old incidences are unchanged. Hence keeping only the
least eligible twin is safe. The invariant concerns a completion of
the current configuration with the single active ordering constraint.
Earlier naming choices need not be reconstructed.

[read.cpp](read.cpp) generates the three kinds of pair separately in
stream order, including exactly one unused label when m+1 = V and
both fresh labels when m+2 = V. It tests the partner pair itself when
both are old. Every surviving proposal must have a child. At each
entry the reader first rejects n = m as a completion, by the degree
sum 3n. A target cannot saturate properly inside a connected component.
Insertion increases n, and n ≤ m ≤ V, so there is no infinite branch.
A finite accepted stream rules out a target. The proof only requires
one connected component from any disconnected graph.

## Implementation and trust boundary

[The producer adapter](widen.py) requires the pinned generator digest.
It uses 128-bit masks, sizes all tables to 68 and counts **both** halves
of the available-partner mask. The diagonal in the paired table is
intentional. Stale self-bits outside the active labels never count as
partners. The optional parallel transformation sends subtrees with
26 blocks to separate jobs and concatenates their bytes in DFS order.
The generator is outside the trusted proof check. False rejections,
wrong labels, ordering mistakes and unverified packing claims must
still pass the independent reader.

After the two header bytes the stream is a depth-first tree. Each
node starts with a packing size k. Positive k is followed by k point
records, each followed by one sharing witness to every earlier member.
Zero k is followed by a pivot record. A point record lists its label
and one little-endian 16-bit code for each other deficient unpaired
point in increasing order. In expansions, another code applies to
each eligible unpaired old/old pair before its possible child. Code
zero leaves the pair available. A nonzero code has a leading one,
then binary neighbor choices from most significant to least, skipping
the immediate predecessor in insertion order. At the start there
are at most two neighbors because the point is deficient. Later there
are at most two after skipping the predecessor.

The reader accepts each proposed restriction only after reconstructing
it. It decodes two physical steps at a time with separate point and
block arrays and distinct visited timestamps, checks the header,
path type, endpoint, simplicity, forced pivot, degrees, pair uniqueness,
strict budget, terminal states and exact EOF. The public verifier's
128-entry combined table could be too small at 65. The actual cap-65
runs reached at most 44 blocks, so no witness used a flattened index
at least 128. This does not excuse a fixed-size table at the new cap.
Separate synthetic tests with bounds and undefined-behavior sanitizers
exercise combined index 128 at 65 and actual block 64 at 66, 67 and 68.
They use all but the last line of {i,i+1,i+3} modulo v. Code 116 traces
a six-edge path from v−1 to 2 at v = 65,66. Code 77 goes from v−1 to 0
at v = 67,68.

[coverage.py](coverage.py) stress-tests every root on known full targets
with cycle and packing cuts disabled. The sampled schedules perform
66,800 insertions, 5,340 actual twin exchanges and 391 pivots at point
64. This is a regression check. The universal coverage argument is
the induction above. The eleven negative controls include interpreting
the cap-65 proof at 66 with its header changed accordingly, omitting a
sharing witness, altering the first point-64 path, changing its length,
repeating a point or block, invalid labels, wrong root, oversized cut,
truncation and trailing data. All must be rejected for the anticipated
reason.

[Bounds.lean](Bounds.lean) proves the disjoint-set packing inequality,
the walk polynomial identity, tail count inversion, integer bound and
matrix estimate given their finite input data. The interpretations in
terms of graph walks, derivation of the fresh sets, root normalization,
exhaustion and the native runs remain outside Lean. Axiom reports show
only standard Lean axioms for the checked statements. Neither native
reader alone verifies the written reductions.

### Packet 042 transfer

The [checked theta](../ControlTheta16.lean) has three internally
disjoint 16-edge paths from 0 to 2 on the specified 106-vertex base.
Each induces a matching between branch fibers of a d-sheet permutation
cover. A shared lifted interior on one path type forces equal position
by simplicity, hence equal starting sheet by prefix invertibility.
Different path types have disjoint base interiors. Parallel edges
therefore give a simple 32-cycle. Otherwise the compressed graph is
simple cubic bipartite of order 2d. Each C4, C8 or C16 expands to a
simple 64-, 128- or 256-cycle on physical vertices. The finite input
is explicit in Lean. No general projection rule for arbitrary walks
is needed. The result is confined to the indicated graph class and
cover family. It does not solve the unrestricted conjecture.

## Receipts

| Cap | Root | States | Packing cuts | Path witnesses | Using point 64 |
|---:|---:|---:|---:|---:|---:|
| 64 | 1 | 374,169 | 172,645 | 20,524,664 | 0 |
| 64 | 2 | 4,116,844 | 2,039,508 | 223,144,753 | 0 |
| 64 | 3 | 18,089 | 7,530 | 1,024,575 | 0 |
| 65 | 1 | 530,426 | 245,579 | 29,096,788 | 93,265 |
| 65 | 2 | 5,778,587 | 2,898,076 | 315,642,450 | 1,158,731 |
| 65 | 3 | 23,430 | 9,213 | 1,313,740 | 4,908 |
| 68 | 1 | 1,583,793 | 764,022 | 87,908,075 | 2,111,286 |
| 68 | 2 | 16,416,822 | 8,482,858 | 925,571,395 | 23,294,912 |
| 68 | 3 | 47,849 | 19,221 | 2,787,532 | 64,881 |

The unmodified cap-64 replay matched its published hashes. The widened
serial producer regenerated the same bytes, including every path code,
confirmed by byte comparison for all three streams. Both readers accepted
them. At 65 the independent reader verified 6,332,443 states, 3,152,868
packing cuts and 346,052,978 paths with zero completions. Among the cuts
1,494,589 exceeded the budget by just one. There were 1,256,904 paths
through point 64, including 2,618 with that point internal. The last
label was introduced 877,993 times and chosen as pivot 122 times.
These checks cover the 65th label in addition to using the larger cap
in the budget. All counts are over the three roots, with overlap between
the classes of labeled systems. They count proof events, not graphs up
to isomorphism. See [cap64.json](cap64.json) and [cap65.json](cap65.json).

The [cap-68 run](cap68.json) visited 18,048,464 states with 9,266,101
packing cuts and 1,016,267,002 path witnesses, with zero completions.
The separate widened Packet 005 verifier matched each root at 65 and 68.
Each root reached 68 introduced points. The largest number of blocks
was 49. All three streams use 32-bit-safe lengths individually, while
their combined byte count exceeds signed 32-bit range. The reader
uses 64-bit event counters and offsets. This cap covers all components
of orders 132, 134 and 136. The first order left by this audit is 138,
or 69 sheets for this transfer. In a prospective counterexample cover
of degree 69 through 137, every compressed component would need at
least 69 sheets per side, forcing each such compression to be connected.
This necessary condition supplies no existence result.
