# Forcing exits around the 17-link configuration

This research continues [packet 020](../boundary020/README.md) at
`484f436259b063b7fbadc0e6508d83f18a7cc164`. A dyadic cycle is
simple and has length a power of two at least four. The two
extension problems below have different hypotheses.

## Arbitrary finite simple hosts

Take 15 disjoint pentagons connected by 17 two-edge links with
fresh middle vertices. The links follow a central five-ring and
two six-ring leaves, as in the [92-vertex example](../boundary020/four/WORDS.md).
Allow either distance between the two leaf attachments. Extra
edges and extra vertices are allowed. No degree ceiling or
decomposition of the rest of the graph is assumed.

**If the host has minimum degree at least three and at most
354 vertices, it contains a simple cycle of length 4, 8, 16, 32,
64 or 128.** With one possible degree-two exception in the
host the conclusion holds through order 330. With minimum degree
three and all 92 control vertices cubic, it holds through order
387, or 391 for adjacent attachments.

The [contact calculation](exterior/README.md) first forces
at least 229 vertices through distance two from the control.
Many outward paths cannot meet, since joining their prefixes
would complement a path inside the control to a forbidden cycle.
The [ball argument](reduce/README.md) uses nine positions and
two simultaneous return certificates to force 126 additional
vertices, invoking the [deficit-two bound](../boundary017/cuts/README.md).
These are computer-assisted theorems. The 58 deficient vertices
of the isolated example are crucial to the argument.

## Four occupied positions everywhere

Now assume a nonempty system of disjoint pentagons, with a
simple graph $J$ on the pentagons, one two-edge link for each
edge, all link interiors distinct and off the pentagons. Each
pentagon uses exactly four positions, one link per position.
Pair consecutive occupied positions $12,34$ starting after the
missing one. The resulting circuits partition the links.

* [The nonalternating theorem](surround/ALL.md) forces a dyadic
  cycle if no circuit has two repeated pentagons visited in
  cyclic order $x,y,x,y$. This allows arbitrary lengths and
  multiple crossings between different circuits. In a failure
  [each nonalternating repeated circuit](surround/TREE.md)
  must split into just one central ring and two leaves.
* [The order-17 replay](words/README.md) eliminates alternating
  repetitions on a single 17-link circuit. Together with
  [the previous check](../boundary020/four/WORDS.md), the full
  system therefore forces a dyadic cycle whenever **every
  circuit with a repetition has at most 17 links**. Simple
  circuits have no order limit.
* [The return theorem](returns/README.md) goes further when a
  repeated 17-link circuit occurs among unrestricted circuits.
  In a failure a different circuit meeting it must have at least
  **244 links and 23 repeated pentagons together**. The system
  has at least 411 pentagons and the host at least 2,877 vertices.
  For adjacent attachments these bounds rise to 278 links, 30
  repetitions, 664 pentagons and 4,648 vertices. Restoring
  portions of the original circuit at far turns strengthens the
  bounds beyond what individual simple returns yield.
* A [chain of overlapping returns](surround/CLEAN.md) with the
  specified disjoint interiors has at most five repeated labels.
  Alternation with additional intersections remains possible in
  these tests.

## Formal scope and reproduction

[BarrierChallenge](../../BarrierChallenge.lean) gives two independent
statements proved in [ExteriorBarrier](../../Erdos64/ExteriorBarrier.lean).
In any simple graph avoiding dyadic cycles, let $u,v$ be distinct
in a region $B$. Suppose each $2\le d\le R$ admits a simple
path in $B$ between them of length $2^k-d$ for some $k\ge2$.
Then walks starting at $u,v$ with tails outside $B$ and lengths
summing to at most $R$ have disjoint supports. For a finite graph
and a family of simple paths satisfying this hypothesis pairwise
with their own sums as bounds, the order is at least the size of
$B$ plus the sum of the path lengths.

The finite checks and structural forcing arguments above are
separate from the Lean proofs. For a fresh replay run

~~~sh
python3 scripts/verify_lean.py --fetch-cache
python3 scripts/verify_comparator.py --target barrier
python3 evidence/replay_boundary017.py
python3 evidence/replay_boundary020.py
python3 evidence/replay_boundary021.py
~~~

The last command uses Python 3 and a C++17 compiler. It regenerates
both compressed certificates and checks each witness. For results
without requiring pentagons see [packet 022](../boundary022/README.md).
No argument here excludes all completions or proves the full
Erdős–Gyárfás conjecture.
