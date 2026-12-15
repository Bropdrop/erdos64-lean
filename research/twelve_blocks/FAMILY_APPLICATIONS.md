# How twelve-vertex spectra exclude whole larger-block families

15 December 2026. These statements concern the conditional three-cut chain
of packets 086–091. They are necessary conditions on adjoining blocks, not
an assertion that all larger blocks, or all counterexamples, are excluded.

## Exact path rule, without a length cap

Let P be a known block and B an adjacent block with disjoint vertex sets.
Two distinct matching cut edges join ports a,b of P to terminals x,y of B.
An internal simple a–b path of length l and an internal simple x–y path of
length d form a simple cycle of length

    l + d + 2.

The two interiors lie in disjoint blocks, so this is a genuine simple cycle,
not a closed walk obtained by suppressing a kernel. If the ambient graph
has no cycle whose length is a power of two, then every x–y simple path
must avoid

    { 2^k - l - 2 : l in L_ab, k>=2, 2^k>l+2 },

where L_ab is the exact internal path spectrum in P. In particular its
shortest distance must avoid the same set. This statement holds for every
order of B. It is stronger than a finite cap-16 transfer calculation.

## The exceptional shape B12-10

Start with K3,3. Leave a perfect matching as ordinary edges and subdivide
each of the other six edges once. The resulting graph has twelve vertices,
fifteen edges, and six degree-two ports. It is B12-10 in the exact catalog.
It has 6-, 7-, 9-, 10-, and 12-cycles; in particular it has no 3-, 4-, or
8-cycle. The unweighted kernel's 4-cycles are not 4-cycles after restoring
the subdivision lengths.

In the canonical representative, the ports split into

    A={0,3,4},       B={1,2,5}.

These are **port-spectrum groups, not bipartition classes**: B12-10 itself
is not bipartite. Each pair in either group has internal path spectrum

    L={3,4,5,6,8,9,10}.

The primary DFS, a separate iterative path search, and an independent
connected-edge-subset path enumeration all agree on these spectra.
Explicit witness paths appear in `family_analysis.json`; the independent
receipt is `independent_port_paths.json`.

After adding the two cut edges, the available contributions are

    S=L+2={5,6,7,8,10,11,12}.

The C8 and C16 constraints alone exclude neighboring path lengths

    {1,2,3,4,5,6,8,9,10,11}.

For example, d=1,2,3 combines respectively with internal old lengths
5,4,3 to make C8; d=4,5,6 combines with 10,9,8 to make C16. Thus a strong
pair permits only

    H={7} union {12,13,14,...}

as a **necessary relaxation**. Some members of H are additionally forbidden
by larger powers of two; H is not an existence or sufficiency assertion.

### Terminal clusters: exclusion independent of total order

Every choice of three of the six ports contains two in one of A,B. Hence,
for every interface choice, an adjacent connected block that receives all
three matching edges must have terminal diameter at least seven:

    max(d(x0,x1), d(x0,x2), d(x1,x2)) >= 7.

This excludes an entire family whenever its three incoming terminals have
pairwise distances at most six, even if the rest of each graph is arbitrarily
large. It also excludes every family with those terminals contained in a
ball of radius three. Adding vertices elsewhere does not remove the short
paths responsible for the obstruction.

The condition concerns distances **inside the neighboring block**, not
distances obtained by traveling back through P. A two-vertex bypass block
does not receive all three terminals internally and requires the separate
transfer rule. Under a homogeneous interface below it is explicitly ruled
out by C8; under arbitrary interfaces it must not be silently discarded.

### Homogeneous triples: 26, 27, 36, and 37

Call the interface homogeneous when its three old ports are exactly A or B.
Then all three neighboring terminal-pair spectra must lie in H. The proof
in `FAMILY_EXCLUSIONS.md` establishes:

| Neighbor type | Necessary order |
|---|---:|
| Intermediate block, deficit six and local cut bound | at least 26 |
| Entire expanded terminal tail, deficit five | at least 27 |
| Bipartite intermediate block, all three terminals in one bipartition class | at least 36 |
| Bipartite entire tail, all three terminals in one bipartition class | at least 37 |

The first two bounds do not assume bipartiteness. Their proofs exclude the
equality configurations at orders 24 and 25 in the earlier Steiner bound.
The last two follow from even terminal distances: all three must be at least
twelve, giving total distance at least 36, and the strict cyclic metric bound.

More directly, every bipartite neighbor with terminal diameter at most eleven
is excluded under a homogeneous interface, at every graph order. Some pair
of terminals lies in one bipartition class, so its distance is even. No
positive even distance below twelve belongs to H.

The complementary old port triple is also homogeneous. Thus an expanded
four-shore containing B12-10 with this assignment has order at least

    27 + 12 + 27 = 66.

These statements apply only when the specified interface occurs. They do
not say that every occurrence of B12-10 uses homogeneous ports.

## Infinitely many excluded distance windows

The complete path rule applies to every power of two, not just 8 and 16.
For a strong pair and each k>=4, every neighboring simple path must avoid

    [2^k-12, 2^k-10] union [2^k-8, 2^k-5].

All intervals here contain integer lengths. The first examples are:

| Target cycle length | Forbidden neighboring path lengths |
|---:|---|
| 8 | 1,2,3 |
| 16 | 4,5,6,8,9,10,11 |
| 32 | 20,21,22,24,25,26,27 |
| 64 | 52,53,54,56,57,58,59 |
| 128 | 116,117,118,120,121,122,123 |

Consequently a parameterized family whose relevant terminal distance is
2^k-6 is excluded for every k>=3. Under a homogeneous interface, this test
applies to all three terminal pairs. Under an arbitrary interface, it applies
to the pair in a common old port group. If all three terminal distances lie
in the forbidden set, no permutation of the three matching edges can help.

## Families with intervals of terminal-path lengths

Suppose one strong neighboring pair has simple paths of every integer length
from L through U, with L>=1 and

    U+5 >= 2(L+5).

Choose the least power of two q>=L+5. Then q<2(L+5)<=U+5, unless q=L+5,
which is already in range. The neighboring graph has a path of length q-5.
The old block has an internal path of length three, and the two cut edges
complete a simple q-cycle. Such a neighbor is impossible. This is an
arbitrary-scale exclusion: L and U have no fixed upper bound.

For a bipartite pair, replace a complete integer interval by all lengths of
the permitted parity in [L,U]. If those lengths are odd, use contribution
c=5; if they are even, use c=6, available from an old internal length-four
path. The sufficient condition is U+c>=2(L+c), and q-c has exactly the
required parity. The conclusion follows identically.

This does not establish that arbitrary large blocks possess such intervals.
It identifies precisely which path-rich families can be discarded once
that property is proved for them. Large blocks with sparse terminal spectra
remain a possible obstruction.

## Structural families excluded independently of terminal spectra

The all-order local-cut lemma in `CLASSIFICATION.md` and `AUDIT.md` shows
that a cyclic intermediate block is a 2-connected core or that core with
one pendant leaf. Therefore the following are impossible at every order:

- two or more vertices outside the 2-core;
- multiple pendant leaves or a pendant path of length at least two;
- an internal bridge in the 2-core;
- a loop or bridge in its suppressed cubic kernel.

This structural result and the terminal-distance results are complementary.
Neither gives a complete classification of arbitrarily large 2-connected
cores or a proof of the unrestricted Erdős–Gyárfás conjecture.

## Terminal placement in arbitrarily large cubic kernels

The local-cut structure gives a stronger way to apply the homogeneous
profile. A cyclic intermediate block has exactly six subdivision vertices
in its suppressed cubic kernel, or five subdivision vertices plus one leaf.
Project each incoming terminal to its supporting kernel edge; for a leaf,
use the edge supporting its parent after pruning.

The three support edges must form an **induced matching**: they are
vertex-disjoint, and no kernel edge joins endpoints of different support
edges. Otherwise the six-unit subdivision/leaf budget produces an explicit
terminal path of length at most six, forbidden by H.

Let sigma be the fewest edges in a connected kernel subgraph reaching an
endpoint of each support edge. Restoring its subdivisions and attaching
the terminal portions costs at most six additional edges, so

    tau_B <= sigma+6.

The homogeneous profile forces tau_B>=13, hence **sigma>=7**. In a bipartite
neighbor whose three terminals lie in one part, tau_B>=18 and **sigma>=12**.

Thus all kernels with the relevant three support edges reachable within
two steps of one vertex are excluded in the general homogeneous case:
three such routes would give sigma<=6. In the bipartite same-part case,
even a radius-three cluster is impossible, since sigma<=9<12. The kernel
may otherwise be arbitrarily large. Full proofs, including leaf projection
and parallel edges, are in Section 6 of `FAMILY_EXCLUSIONS.md`.
