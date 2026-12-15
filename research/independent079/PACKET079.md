# Packet 079 — rooted triple geodesics and a forced-overlap chain contradiction

14 December 2026. Written graph arguments and exact finite certificates.
No Lean formalization, external peer review, or resolution of Erdős #64
is claimed.

## Provenance and scope

Retrieved revisions for this iteration:
- research/odd-descent: 666770811c5f20e715207462d431ccf3a34af565
- research/cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
- research/short-arms-067: 3ff9d11db2ad718d61d22459b0fcbde7b86aae83
- packet 077: d0bbd457413de9264c75378bc5f434750d389775
- packet 078: 9eadd7545f700d7ec1c9d5740a62e336e8a28073 (base).

Earlier Lean-checked packing results are separate from these written
graph reductions and computational certificates. Theorem A below
does not depend on the previous completion-order bounds, metric
closure, mixed-block results, or forced-overlap classifications.
Theorem B uses the forced-overlap conclusions of packet 077.

Let F be the labeled 46-vertex fragment of packet 067. The standalone
verifier independently reconstructs it and computes complete internal
path spectra and the simple-cycle spectrum. F is dyadic-free and
has 26 degree-two ports. In a cubic dyadic-free graph containing F,
it is induced: all nonports are saturated, and every missing edge
between ports would close an internal simple path to a dyadic cycle
(checked exhaustively). Each port has precisely one exterior edge.
Write H* for the graph of exterior edges, retaining the ports, but
deleting all F edges. The ports are leaves of H*. Write d for
unweighted distance in H*.

## Theorem A — three rooted geodesics

Select consistent unique shortest paths using distinct binary edge
perturbations with total perturbation less than one. For distinct
terminals a,b,c,d that are leaves, the three selected paths from a to
b,c,d share prefixes and cannot diverge and rejoin, because each
subpath is itself the unique weighted shortest path.

Their union is a tree with four leaves a,b,c,d: each successive
path meets the union of previous paths in an initial segment, since
its intersections with each previous path are initial segments.
All nonterminal vertices have degree at least two in the union.
In maximum degree three the tree has exactly two branch vertices of
degree three (sum of degree minus two over the tree is minus two).
One branch is met first from a; after relabeling the other terminals,
the first branch leads to b and the second to c,d.

Put l=d(a,b), m=d(a,c), n=d(a,d), and let t,u be the distances from
a to the first and second branches. The five positive arm lengths
are t,l-t,u-t,m-u,n-u. The complete parameter domain is

    1 <= t < min(l,m,n),   t < u < min(m,n),

with three possible choices of the singleton b. The other terminal
passage lengths are l+m-2t, l+n-2t, m+n-2u. These are lengths of
actual simple exterior passages, not necessarily ambient distances.

Any simple cycle in F plus this tree that uses exterior edges uses
one or two vertex-disjoint leaf-to-leaf passages. This follows
because its exterior part is a disjoint collection of paths in a
tree, and every endpoint must be a leaf port. There are four leaves.
Two passages can be disjoint only in the pairing (a,b),(c,d):
both other pairings require the central tree segment twice. Thus
the exact local dyadic-cycle test consists of the six individual
leaf-pair passage tests and one joint two-passage test, using
lengths l and m+n-2u.

For the individual test enumerate all simple internal path lengths
between the two ports in F, and reject if one plus the exterior
passage length is a power of two at least four. For the joint
test start after traversing a-to-b outside F. Mark a and b visited,
traverse F edges, and permit exactly one jump c-to-d or d-to-c
to represent the second exterior passage, if the destination is
unvisited. Closing at a after the jump records the number of F
edges. Reject if that number plus both exterior passage lengths
is dyadic. The jumps represent disjoint exterior paths, so every
accepted closure is a genuine simple cycle; conversely every
simple cycle using both paths has a traversal counted this way.

The complete test is valid for arbitrarily large ambient H*.
It concerns the union of selected geodesics only and does not
assume that other exterior edges are absent in H*.

### Exact enumeration at lengths 2 through 16

The certificate independently recomputes all 46 permissible
individual unordered specifications (a,b,l) in this length
window. For each root choose three distinct targets, with their
specified lengths. There are 156 such triples.

First test every pair with the common root, enumerating the
positive shared-prefix length (Y tree). By the same path argument
the third leaf-pair passage test is necessary and sufficient for
the two-path local graph. This eliminates 27 triples. For the 129
pairwise-compatible triples enumerate the three singleton choices
and the complete t,u ranges above.

Results:
- 7316 binary profiles remain after the first two additional
  passage tests.
- 1294 profiles pass all six individual passage tests.
- Of those, 892 fail the joint test; 402 survive.
- 92 of the 129 triples have at least one surviving profile.
- 37 have none and are newly forbidden simultaneous distance
  specifications although each pair was locally compatible.

One expanded witness graph for each of the 92 surviving triples
was checked by independent graph-level simple-cycle DFS, with
no length cutoff. In those controls the exterior is a tree,
so the three designated distances are exact. Thus the 37 new
exclusions are exact for the three-geodesic local subcubic model,
not a claim that the other 92 can be completed to cubic graphs.

For example no cubic dyadic-free completion of F can simultaneously
have d(36,31)=d(36,38)=d(36,43)=16. Each two-distance specification
in this triple is individually compatible in the local model.

### Higher-degree extension with an explicit leaf hypothesis

The rooted-tree argument does not require a maximum-degree bound,
provided the four selected terminals are leaves of H*. With four
leaves the only alternative to two degree-three branch vertices is
one degree-four branch vertex. The latter is a subdivided star
with common root prefix t, 1<=t<min(l,m,n); its three other
leaf-pair passages have lengths l+m-2t, l+n-2t, m+n-2t.
No two exterior passages are vertex-disjoint, so the six
individual tests are sufficient. Adding the star profiles
rescues exactly 18 of the 37 newly excluded triples. Every
rescued star profile was expanded and independently checked
dyadic-free, with maximum degree four and the specified
distances in the exterior tree.

The remaining 19 triples, and the original 27 pair-excluded
triples, are therefore forbidden even without any exterior
maximum-degree bound, subject to the stated leaf and disjoint
interior hypotheses. This is not an unconditional restriction
on all minimum-degree-three graphs: when ports have several
exterior edges or can be internal vertices of routes, the
present classification need not apply.

## Theorem B — two neighboring forced overlaps cannot coexist

Use rows 3 and 4 of packet 077. The following simultaneous
exterior distances in a cubic dyadic-free completion of F are
impossible:

    d(33,37)=d(36,38)=d(37,43)=16.

Proof. Choose the three consistent shortest paths C,D,E for
these pairs and label D along its length from 36 to 38 as
D[0],...,D[16]. By packet 077 row 3, C shares exactly edge
D[8]--D[9] with D. Its arm from 37 to D[8] has length 6;
its arm from D[9] to 33 has length 9. By row 4, E shares
exactly edge D[7]--D[8] with D. Its arm from 37 to D[8]
has length 6 and its arm from D[7] to 43 has length 9.

The two arms from 37 to D[8] are the same path by uniqueness of
shortest subpaths. Neither of the remaining arms meets D except
at its specified branch point, by the exact pair overlap
classification. The 33 and 43 arms cannot intersect one another
or the shared arm away from their specified incidences: an extra
intersection of C and E would contradict contiguity of their
common subpath, or simplicity of one of the individual paths.
Consequently their union with D is exactly the five-leaf tree
with a length-9 arm from D[7] to 43, length-6 arm from D[8] to
37, and length-9 arm from D[9] to 33.

In particular the path 43 to D[7], along D to D[9], and then
to 33 is an actual simple exterior path of length 9+2+9=20.
The fragment F contains the following simple internal path:

    33,29,30,34,38,37,36,35,39,40,41,42,43

of length 12. The paths are internally disjoint, yielding a
simple 32-cycle. Contradiction.

The independent certificate expands F plus the forced tree
into 82 vertices and finds both 32- and 64-cycles, verifying
all edges and vertex distinctness of the emitted witnesses.
The 32-cycle argument above does not require any further
metric-closure hypothesis from packet 078.

## Reproduction and limitations

Run from repository root:

    python3 -I research/independent079/verify_rooted.py

Standard library only. Local run passed all assertions.
The verifier prints the 37 forbidden triples, the 18 rescued
star cases with their prefix lengths, and the two explicit
forced-overlap witnesses.
Locally executed Git blob: 82c3d7b4ffbed755969420cbf1b8557b326add1e
SHA256: ccb06236c080919c1dbd44fab5fcf86b38aad13e0a5b2fe7df1cddcf784f5f8f.
The connector confirmed the committed verifier blob matches.

The result prioritizes exact simultaneous routing over another
conditional completion-order bound. The remaining gap is that
neither the presence of F nor one of the forbidden short
distance triples is forced in a general minimal counterexample.
Next, use the rooted forbidden triples as constraints on
simultaneous short-distance packing, and test additional
three-geodesic configurations without a shared root. No
historical priority, Lean certification, or full proof claimed.

Astra workflow 49378627091 was rechecked: all three jobs remain
terminal failures and the three artifacts remain listed. The
previously established credit_balance_exhausted diagnosis is
unresolved. No new paid submission, Codex usage or merge.
