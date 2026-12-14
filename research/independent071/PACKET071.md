# Packet 071 — Saturated-heptagon quotient squares and the degree-three frontier

14 December 2026. New restricted computer-assisted theorem and a conditional
minimal-counterexample exclusion. No Lean formalization, external peer review,
historical priority claim, or solution of Erdős #64 is asserted.

## Exact starting revisions

The following heads were independently retrieved during this run:
- odd-descent: 666770811c5f20e715207462d431ccf3a34af565
- cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
- short-arms-067: 3ff9d11db2ad718d61d22459b0fcbde7b86aae83
- unequal-boundary-068: 07b9c6d155b161e4079aee3a614175f74f1451d4
- boundary-expansion-069: b8521979be29a966366a7d7f7aac2ab142cfb36f
- degree-three-lift-070: c16a6668f064a6d58e5f3db7472e07a98a4955c2 (branch base).

The earlier Lean theorems of odd-descent are distinct from the written
structural arguments and exhaustive local certificates. In particular,
packet 061's quotient-degree conclusion is conditional on its local
certificates, and packet 070's all-scale lifting argument is a written
proof using finite checks at the short scale. Neither is relabeled here
as a Lean-proved theorem. Packet 070's Python verifier was freshly executed
successfully, and its local Git blob matched the committed
e0999a6d3648c51a528a966aecb960c0492c52c5.

## Theorem A — a four-ring local exclusion

Let four vertex-disjoint rings R0,R1,R2,R3, each of size 5 or 7, occur in
a simple graph. Between each pair of cyclically consecutive rings there
is a nonempty bundle of links, and all selected links together form
a matching. Write n_i for the ring sizes and m_i for the multiplicity
of the bundle R_i R_(i+1) (indices modulo four). Suppose

    m_(i-1) + m_i >= 4 whenever n_i=7.

Then the union of those rings and the selected bundles contains an
actual simple cycle of length 4, 8 or 16.

No assumption about the ambient minimum degree, other neighbors,
ring chords, or the order of the ambient graph is needed. All
unselected edges can be ignored. In particular the conclusion
does not require a detour through a fifth ring.

### Step 1 — finite domain and local restrictions

In the absence of a C4 or C8, every bundle has multiplicity at most
three, by the four-link exclusion of packets 060–061. The independent
packet 070 replay again checks all 34,200 four-link configurations.
A bundle between two pentagons has multiplicity exactly one:
for two links, the endpoint distances d,e belong to {1,2}, and one
of the four actual cycle lengths 2+x+y with
x in {d,5-d}, y in {e,5-e} equals 4 or 8.

It therefore suffices to enumerate n_i in {5,7}, m_i in {1,2,3},
with m_(i-1)+m_i <= n_i (matching contacts are distinct), the
pentagon-pentagon restriction and the lower bound on the total
heptagon contacts. We deliberately enumerate the larger domain
in which each heptagon has at least three square contacts. Under
rotations and reversal of the cyclic ring ordering there are
79 normalized size/multiplicity patterns, of which 45 satisfy
the stronger four-contact hypothesis.

For each pattern label the links of every bundle independently
by 0,...,m_i-1. At each ring a profile is an ordered injection
of its incoming and outgoing labels into its cyclic sites.
Rotate the first contact to zero and reflect the second to
the nearer half of the ring. Both operations preserve link
labels. Since n_i is odd and the two contacts are distinct,
every injection has exactly one such representative under
the dihedral group of its ring. All remaining permutations
are enumerated; no other quotienting or assumed interchangeability
of bundle labels is used. Linking equal labels of each consecutive
pair realizes the entire union. Hence independent normalization
of the four profiles loses no configuration.

### Step 2 — exact pair and turn tests

For each bundle, any two distinct links whose endpoints have
shorter distances d,e on the two rings give four simple cycles
of lengths 2+x+y, where x is d or n-d, and y is e or m-e
(n,m denote the two ring sizes here). Reject a profile combination
if any of these lengths is 4 or 8.

For each of the four bundles choose one labeled link. This selects
distinct incoming and outgoing contacts in each ring. As in
packets 060, 062 and 070, the two possible contributions of a ring
to a direct lift (including its outgoing link) are

    (2,5), (3,4), (2,7), (3,6), (4,5),

corresponding to C5 distances 1,2 and C7 distances 1,2,3.
The exact direct lengths are the sums of one entry from each of
the four selected pairs. The ring interiors are disjoint and each
is visited once, so each sum is realized by an actual simple
cycle. The only dyadic targets in this direct length range are
8 and 16. The bitset convolution in the verifier enumerates the
sums exactly.

### Step 3 — sound pruning with compatible link labels

For a fixed size/multiplicity pattern, enumerate all profiles
of the first three rings. First check both internal bundles
for the pair obstruction. For each assignment of all four
bundle labels, record the three turn types induced by these
profiles. Temporarily permit any type of the correct fourth
ring size, independently for each assignment. If for some
assignment even this relaxed set has no bad fourth type
(a bad type is one for which both direct targets fail),
then every possible fourth profile gives a direct dyadic lift.
Discard that triple. This is a relaxation, not an assumption
that the fourth ring can realize incompatible turns.

For retained triples enumerate all fourth profiles compatible
with both remaining bundles. Test every common assignment of
the four link labels using the actual fourth turn. Discard if
at least one assignment has a direct dyadic lift. This leaves
precisely those normalized profiles for which both the pair
test and every direct lift miss the target lengths.

The replay gives the following exact finite counts:

| Stage | At least 3 contacts per C7 | At least 4 contacts per C7 |
|---|---:|---:|
| Size/multiplicity patterns | 79 | 45 |
| Pair-compatible triples | 830,183 | 687,488 |
| Triples retained by the relaxed fourth-type test | 2,931 | 1,113 |
| Compatible fourth-profile completions of retained triples | 20,703 | 7,120 |
| Completions with no successful direct lift | 116 | 12 |

These are normalized profile counts, not graph-isomorphism counts.
In particular the completion count is only for the retained
triples, not for all possible first-three profiles.

### Step 4 — independently check multi-passage cycles

For every one of the 116 direct failures, construct its actual
graph of at most 28 vertices. A separate graph-level DFS enumerates
simple cycles starting at their least-indexed vertex, maintaining
the set of visited vertices. It records a witness for each length
and validates distinct vertices and every consecutive edge.
This search does not use arc-type arithmetic or require a cycle
to visit each ring only once. It has no cycle-length cutoff.

All 12 direct failures in the four-contact domain contain a
dyadic cycle. Consequently no configuration in that domain
avoids 4,8,16. This proves Theorem A by exhaustive finite
certificate, including cases missed by direct lifting.

For an explicit multi-passage example, take sizes (5,5,7,7),
multiplicities (1,1,3,1), and the following incoming/outgoing
local contact lists (equal labels joined):

    ((0,),     (1,))
    ((0,),     (2,))
    ((0,),     (1,2,6))
    ((0,3,2),  (1,))

Number the four rings consecutively from zero, with offsets
0,5,10,17. An actual C16 is

    0,18,17,11,12,20,19,16,10,7,6,5,1,2,3,4,0.

This cycle uses all three links in the triple bundle, unlike
a direct lift. All 16 preclosing sites are distinct. The ring
edges and selected links give each stated adjacency.

## Theorem B — the weaker three-contact classification is sharp

For the larger domain with at least three contacts on every
heptagon, 84 of the 116 direct failures remain genuinely
dyadic-free as four-ring fragments. They occur in exactly
these normalized size/multiplicity patterns:

| Ring sizes | Multiplicities | Negative normalized profiles |
|---|---|---:|
| 5,5,7,7 | 1,1,2,1 | 24 |
| 5,5,7,7 | 1,1,2,2 | 8 |
| 5,5,7,7 | 1,2,1,2 | 8 |
| 5,7,5,7 | 1,2,1,2 | 8 |
| 5,7,7,7 | 1,2,1,2 | 8 |
| 7,7,7,7 | 1,2,1,2 | 28 |

The verifier emits a concrete negative representative and its
exact simple-cycle spectrum in each row. For example, sizes
(5,5,7,7), multiplicities (1,1,2,2), contact lists

    ((0,1), (2,))
    ((0,),  (1,))
    ((0,),  (1,5))
    ((0,1), (6,2))

give the exact cycle-length set
{5,6,7,9,10,11,12,13,14,15,17,18,19,20,21,22,23}.
One heptagon has three square contacts and the other has four,
so it is not sufficient to permit even one deficient heptagon
under only these local assumptions. Such a fragment has degree-two
vertices: it is NOT an Erdős #64 counterexample. All the other
negative profiles likewise have at least one heptagon with
unused sites. Additional ambient edges may create further cycles.

## Corollary C — close the square case of packet 070

Let G be finite simple cubic with a C5/C7 spanning 2-factor and
let H be its underlying simple factor quotient. If H has a
square all of whose factor rings are chordless and whose heptagon
vertices have degree exactly three in H, then G has a dyadic
cycle. No restriction on the quotient degrees of the square's
pentagon vertices is needed.

Proof: If a C4 or C8 exists already, finish. A chordless heptagon
has seven off-factor links at distinct sites. On a quotient square
it has two distinct cycle neighbors and, under degree three,
only one remaining neighbor. At most three links lead to that
neighbor by the four-link exclusion. Therefore at least four of
its links lead to the two cycle neighbors, and Theorem A applies.
QED.

More generally, in a dyadic-free G, every quotient square whose
heptagon rings are chordless must have a heptagon with at most
three links to its two square neighbors. That heptagon has at
least four links to other neighbors, requiring at least two
other distinct neighbors since a bundle has size at most
three. Thus every such square meets a heptagon of quotient
degree at least four.

Combining Corollary C with packet 070 yields:
every dyadic quotient cycle consisting entirely of
quotient-degree-three vertices with chordless rings forces an
actual dyadic cycle in G, for every dyadic length >=4.
Equivalently the subgraph of H induced by such degree-three
vertices cannot contain any dyadic cycle in a dyadic-free G.

## Corollary D — exclusion of the cubic simple quotient of a global minimum

Under the hypotheses of the primitive cubic C5/C7 factor result
in packet 061, additionally assume G is a globally minimum-order
counterexample among ALL finite simple graphs of minimum degree
at least three. The factor quotient H has minimum degree >=3
by packet 061 and strictly fewer vertices than G. Therefore H
has some dyadic cycle, by the definition of global minimum.

All rings are chordless in G: a pentagon chord gives C4; a
heptagon chord gives C4 or a triangle. A triangle in a primitive
cubic graph of this order gives a forbidden nontrivial 3-edge
cut. If H were cubic, all vertices of the dyadic cycle would
have degree three. Corollary C or packet 070 then gives a
dyadic cycle in G, contradiction.

Thus any such minimum counterexample must have a simple
factor quotient with some vertex of degree >=4, and EVERY
dyadic quotient cycle must meet a vertex of degree >=4.
If the dyadic quotient cycle is a square, at least one of
these high-degree vertices must specifically be a heptagon
with at most three square contacts.

This conclusion is conditional on the primitive cubic C5/C7
factor hypotheses and global minimum; it does not prove the
conjecture for all cubic graphs or all possible factors.

## Reproduction and next target

From repository root:

    python3 -I research/independent071/verify_square.py

The exact committed script was locally executed with Python's
standard library, independently of the earlier square
exploration. Its Git blob is
c15545867fdf04aabdd37476be7e2062e01da7e6.
The code uses exact integer bitsets and exhaustive graph DFS.
It reproduces all stated profile and exception counts.

This run chose the four-ring square classification instead of
continuing order-bound estimates for the particular packet 067
fragment. The precise remaining quotient-selection obstruction
is a dyadic cycle meeting a vertex of degree >=4; in the square
case the six negative pattern classes give explicit boundary
conditions for the next external-link routing search. No claim
is made that the globally minimum counterexample is primitive
cubic or admits this small-odd factor. Longer factor rings and
higher-degree original graphs remain unresolved.

The new theorem is a written coverage argument plus executable
finite certificate, not a kernel-checked Lean theorem. No merges
or paid API calls were performed. The earlier Astra terminal
credit_balance_exhausted outcome remains unresolved.
