# Perfect matching certificates for K₄ covers

**Computer-assisted theorem.** A positive-sheet reversible permutation cover
of K₄ contains a simple cycle of length 4, 8 or 16 for at most 16 sheets.
For 17 through 20 sheets it contains a simple cycle of length 4, 8, 16 or 32.
Neither conclusion assumes connectedness or restricts the monodromy group.
These are exhaustive finite checks with a mathematical coverage proof.
They use no external order bound, permutation group classification or
published graph census. They do not change the assumptions of an existing
Lean declaration.

In particular the 52-vertex target is settled for *all* triples of
normalized edge permutations, including every connected nonsolvable action.
We prove the stronger short-cycle statement there, so checking length 32 for
a surviving candidate never arises. Finding no cycles through length 16 in
a particular graph would not by itself exclude a 32-cycle.

## Why the enumeration covers every reversible assignment

At sheet count d the input consists of six arbitrary bijections between
d-element fibres, one per edge in a fixed orientation, with inverse maps
on reversed edges. Loops in the base are absent. Each vertex has exactly
one neighbour in every other fibre. For any connected component, the
matching on each base edge restricts to a bijection between the two parts
of the component. Thus the component is itself a positive-sheet cover,
with some sheet count at most d. It suffices to handle connected covers
at every count from one to the desired bound.

Choose a Hamiltonian square of the base. Following its four oriented edges
once gives a permutation of the starting fibre. A cycle of m sheets in
that permutation gives a simple 4m-cycle in the cover. Indeed, repeated
visits to the starting colour use the m different sheets, and the same
holds for the other three colours by bijectivity of partial transport.
These lifted cycles partition the vertex set. The two unused edges of K₄
supply a perfect matching of chords joining opposite colours. Conversely,
arbitrary perfect matchings between opposite colours on these cycles give
reversible assignments, since the cyclic successor, cyclic predecessor and
opposite colour account for the three required neighbours.

Consequently the cycle sizes divided by four give an unordered partition
of d. We may discard any partition with part 1, 2 or 4. Above d = 16
we also discard part 8 since we then allow length 32. At d = 13 the
remaining partitions are exactly

    13     10+3     8+5     7+6     7+3+3     5+5+3.

For d ≥ 16 we make one additional choice. Fix numberings at all four
fibres. Across the three Hamiltonian squares each base edge occurs twice,
and an inverse permutation has the same sign. The product of signs of the
three return permutations is therefore +1. Choose one with sign +1.
Its partition has k parts with (-1)^(d-k) = +1. For example, at d = 16
the seven partitions left are

    3+13     5+11     6+10     7+9     8+8     3+3+3+7     3+3+5+5.

Number the vertices consecutively around each lifted cycle, starting with
colour zero and going forward. Each such cycle occupies a consecutive
interval of 4m integers. The colour is the label modulo four. The remaining
normalizations establish the roots in [replay.py](replay.py).

* For a single lifted cycle, choose a shortest chord in cyclic distance.
  Choose its first endpoint so that the forward arc to its partner is a
  shorter arc, allowing ties. By a cyclic renaming of the base colours
  and choosing the starting vertex, the chord has endpoints 0 and y with
  y congruent to 2 modulo four and 2 ≤ y ≤ 2d. The tree for this y can
  omit any shorter chord. Every such y gets a tree.
* With several lifted cycles, designate one and put it first. The driver
  chooses a least frequent size, breaking ties by smaller size. By
  connectedness a chord runs from this cycle to another cycle. Put its first
  endpoint at 0 by choosing the cyclic base names and the start within
  the first cycle. Its partner has colour 2. Every other lifted cycle
  can independently choose which colour-zero vertex goes first, so the
  partner can be put at local position 2 on its cycle. Order the remaining
  cycles by size. Equal-sized ones can be exchanged, so only one index per
  target size is required. A tree is provided for each such size.

These choices require only graph isomorphisms. There is no assumption of
transitivity by a group of automorphisms of the completed graph.

## Proof trees and local witnesses

A node has the lifted cycles and a partial matching that includes the
root chord. The node names any unmatched x. Every completion must join x
to some still unmatched y of the opposite colour. The checker enumerates
those y in increasing order with the shortest-chord rule above for a
single cycle.

For d > 16 there is one further symmetry reduction. Among target cycles
of any given size that have **no incident chord yet** and do not contain x,
retain only the first eligible y of that colour and size. Such cycles
can rotate by multiples of four and be permuted among themselves, fixing
x and all chords of the partial matching. Any completion using an omitted
y can thereby be carried to one using the representative. This argument
can be repeated at each node since every earlier chord is fixed.

Each enumerated y has one of two records.

* An explicit simple path in the current partial graph joins x to y and has
  length 3, 7 or 15, with 31 also allowed above 16 sheets. The checker follows
  each step and rejects vertex repetitions. Adding the proposed edge yx
  therefore produces a simple cycle of the required length, including the
  closing edge. Such a proposal cannot extend to a counterexample.
* A child subtree is checked with the chord xy inserted.

At a completion there is no unmatched x and the checker necessarily fails.
By induction on the number of missing chords, an accepted tree rules out
every counterexample extending that root. In particular, the heuristic used
to choose x and any optimizations used to search for paths are outside
the trusted check.

Each node begins with one byte giving x, followed by one little-endian
word per enumerated y, two bytes for d ≤ 16 and four bytes thereafter.
A zero word announces a child. The child trees follow the row in increasing
partner order. For a positive word the top set bit is at the path length,
numbering bits from zero. Read the lower bits least significant first.
At each step list the cyclic predecessor, cyclic successor, and current
chord mate if present, omitting the vertex just traversed from. The bit
selects the first or second entry. The checker rejects nonexistent choices,
wrong endpoints, illegal lengths, repetitions, truncated trees and trailing
data. It never searches for a path. The separate [generator](generator.cpp)
uses incremental path enumeration and selects an unmatched vertex with
fewest currently viable partners.

## Results and replay

The columns C4 through C32 count explicit path rejections of each length
after adding the proposed edge. They count local witnesses, so they do
not count distinct cycles or isomorphism classes of complete graphs.

| Sheets | Roots | Nodes | C4 | C8 | C16 | C32 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1–12 | 52 | 57,717 | 26,068 | 58,190 | 366,606 | 0 |
| 13 | 12 | 132,558 | 56,725 | 134,555 | 969,036 | 0 |
| 14 | 15 | 713,448 | 299,139 | 698,323 | 5,734,820 | 0 |
| 15 | 19 | 3,820,628 | 1,534,469 | 3,641,176 | 33,484,805 | 0 |
| 16 | 8 | 8,795,980 | 3,493,012 | 8,606,920 | 82,990,138 | 0 |
| 17 | 16 | 80,565 | 36,877 | 67,266 | 322,055 | 592,334 |
| 18 | 12 | 243,046 | 110,654 | 208,423 | 975,593 | 2,063,664 |
| 19 | 23 | 404,391 | 184,171 | 325,566 | 1,670,895 | 3,606,022 |
| 20 | 17 | 1,134,839 | 493,972 | 975,186 | 4,537,190 | 11,694,924 |

The [result manifest](results.json) records the root chord partner, the
ordered parts, the counts and the SHA-256 digest of each uncompressed tree.
Each filename gives the degree, partner and ordered parts. All 64 trees
through 13 sheets are retained in [certificates](certificates/). For larger
degrees the replay constructs the streams locally and checks them one by
one. A matching hash alone cannot pass the replay.

Run in this directory using Python 3 and a C++17 compiler. Regeneration
uses GCC or Clang builtins and, for long paths, unsigned 128-bit integers.

```sh
python3 replay.py
python3 second_check.py
python3 test_checker.py
python3 replay.py --through 20 --cache /tmp/thirteen-certs
```

The first command checks the static streams with [checker.cpp](checker.cpp)
without invoking the generator. The second rechecks them in standard-library
Python with independent graph construction and root enumeration. The third
cross-checks all required root partitions and representative chords and
checks four corruptions. The last regenerates every missing shard, checks
all shards and compares with the manifest. Use an empty cache directory to
start afresh. An interruption leaves complete checked shards in the cache,
and repeating the command resumes by checking them before generating any
missing ones. Omit `--cache` to use the bundled static shards and regenerate
larger ones in temporary storage. Use `--fresh` to force regeneration.
See [verification.json](verification.json) for the specific checks run.

## Consequences and limits

For each of the [three recorded uniform length-four subdivisions](../../boundary004/base_certificates.json)
the induced K₄ cover has the same sheet count. Expand the simple cycle
above by the recorded length-four paths. Different contracted edges have
disjoint lifted interiors, and an internal vertex cannot be a branch
vertex. Even for different lifts of one base path, transport to each
interior position is bijective, so distinct lifts cannot collide there.
The contracted cycle has distinct vertices before its final return.
Consequently its expansion is simple and has length 16, 32 or 64 through
16 sheets, with 128 also possible through 20 sheets.

This computation supersedes the earlier finite affine check at degree 13
as a statement about that degree. The [earlier affine proof](../../boundary004/covers/AFFINE_ALL_FIELDS_PROOF.txt)
has different scope because it permits unbounded field size. No new
historical priority is claimed. The finite proof relies on the coverage
argument, the checker and its ordinary execution environment. It does not
settle general cubic graphs, unrestricted covers, or the full conjecture.

The next finite question is whether all 21-sheet covers have a C4, C8,
C16 or C32. The same positive-sign reduction applies. A graph avoiding
those lengths would still need to avoid a C64 to be a counterexample at
order 84. Any partial root search is excluded from the table.

## Why a fixed list cannot settle unrestricted K₄ covers

Here is a useful obstruction to extrapolating the finite result. For every
integer t ≥ 0 there is a connected finite cover of K₄ of girth 3·2ᵗ whose
shortest power-of-two cycle has length 4·2ᵗ. This is an elementary instance
of the mod-two homology cover construction.

Start with K₄. From a finite connected graph G, form a permutation cover
with one binary coordinate per undirected edge. Traversing an edge flips
precisely its coordinate, in either direction. Choose a connected component
of the new graph. It still covers G, as a path to any base vertex can
be lifted from any starting point of the component.

Every simple cycle of length s in G lifts to a simple cycle of length 2s
in this component. Going once around it adds the nonzero characteristic
vector of its edge set, and going twice adds zero. On either pass the base
vertices are distinct before return. At corresponding positions on the two
passes the sheet difference is that same nonzero vector.

Conversely, project a simple cycle of the component to G. Its projected
walk cannot immediately retrace an edge, even at the join, since there
is a unique lift of each incident edge at a vertex. Its nonempty edge
support therefore has minimum degree at least two and contains a simple
cycle. If G has girth g, the support has at least g different edges.
Every one occurs an even number of times since the lifted walk closes.
Thus the new cycle has length at least 2g. Lifting a shortest cycle attains
equality. Iterating t times gives the asserted girth, and a base square
gives the asserted dyadic cycle. The previous power 2·2ᵗ is below the
girth. Composing the covers preserves the unique-neighbour condition
for K₄, so all these examples lie in the same permutation-cover model.

In particular t = 4 excludes every length in the finite list while
guaranteeing a C64. The construction only refutes the fixed-list
generalization. It supplies no counterexample to Erdős–Gyárfás.

A second obstacle concerns transferring a result on K₄ covers to other
graphs. The [explicit cubic example](TRANSFER.md) has a 14-sheet K₄ lift
with a simple C16 projecting to edge support with no simple dyadic cycle.
