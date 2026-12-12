# Continuation record, 12 December 2026

**Open here.** For every nonempty finite simple graph $G$ of minimum
degree at least three, does some vertex $v$ have a Mathlib walk from $v$
to $v$ satisfying `IsCycle` and having length $2^k$ for some natural
$k\ge2$? In this project the conclusion is `Erdos64.HasDyadicCycle G`.
There is no verified counterexample in this work.

## Starting point and attribution

The checkout was newly cloned from Bropdrop/erdos64-lean. The only
advertised branch was main at
`1a0cebe30b611b2855070184fef9d24f4d49957c`. There were no local changes
or repository AGENTS files. The branch `research/affine-fields` started
there. The ancestor `6f1caf9a55637e175c66ab4a9fcdcd1e025ca14e` records
the earlier hosted abelian check. Later main commits preserved verification
and license work. None supplied an affine formalization.

The finite-field argument and prime solvable corollary are
[packet 004 mathematics](../research/boundary004/covers/AFFINE_ALL_FIELDS_PROOF.txt)
now proved in Lean. The choice of the normalized start $t/2$ streamlines
the original proof. The abelian theorem and its comparator remain
separate. This branch adds further structural arguments and computations.
Internal AI review does not establish historical priority or human peer
review. The [attribution record](../THIRD_PARTY_NOTICES.md) and the
notes linked below distinguish earlier work.

* [Ducoffe and Dumitru](https://arxiv.org/abs/2609.28594) give general,
  bipartite and cubic bounds through 40, 66 and 48, respectively, and
  the dyadic subdivision exclusion for minimal counterexamples. Only the
  older bounded implications here take `CubicBound48` as a parameter.
  [Garcia](https://arxiv.org/abs/2609.04686) treats small orders and
  replacement constructions.
* The historical 70-vertex proof used the published girth-ten lower bound
  and classification. [Zhang](https://zenodo.org/records/22728411)
  reports the same order without cages. See the [bipartite comparison](../research/boundary005/bipartite/README.md)
  for Tranquilli, Zhuge, Henriksson and others. [Fang's v2 manuscript](https://zenodo.org/records/25118064)
  reports the cubic bipartite result through 162 **allowing 32**, and
  proves component and pathwidth estimates relevant to the
  [layout argument](../research/boundary005/general/README.md).
  We did not replay Fang's computations. Our cap 64 proves the
  **4, 8 or 16** conclusion through 128 by separate witnesses.
* [Culus](https://arxiv.org/abs/2610.26403) handles 3-connected cubic
  projective graphs of face-width at least three and edge-width at
  least 48. [Burkhart](https://arxiv.org/abs/2611.05060) treats
  odd-order and nilpotent Cayley graphs. A general permutation cover is
  not assumed to be Cayley or projectively embedded.
  [The large-girth report](https://zenodo.org/records/24635956) claims
  a sufficiently-large-girth theorem. None of these reports is used
  to discharge a new Lean hypothesis. This was a targeted source check,
  not a comprehensive priority search.

## What remains after the cover results

**Unrestricted covers.** Prove that for all $d\ge1$ and every reversible
assignment $\sigma$, `HasDyadicCycle (K4Cover.graph σ)` holds.
The [finite reduction](../research/boundary005/thirteen/README.md)
closes the 13-sheet case without relying on any list of groups. In
particular this encompasses all projective actions, and all other
nonsolvable actions in that degree. The earlier degree-13 packet covered
affine assignments, with the disconnected case relying on the published
order bound. No further unrecorded group search is used here. The first
degree outside the new unconditional finite range is 21. At 84 vertices
an avoidance test must exclude 4, 8, 16, 32 **and 64**. A fixed length
list cannot handle all degrees, by the iterated edge-bit covers proved
in the same note.

A minimal unresolved cover may be taken connected by restriction to a
component. For every star choice at least one incident triangle transport
has noncentral square, by [central squares](CENTRAL_SQUARE.md) and
[the involution theorem](INVOLUTIONS.md). Its even subgroup is
nonabelian and cannot have a 2-group as its commutator subgroup.
Any invariant blocks admitting the [dyadic transfer](TWO_GROUPS.md)
give a smaller cover. In particular a least-degree counterexample
has no nontrivial normal 2-subgroup. A soluble prime-degree case and
even a single affine invariant subset are excluded in Lean.

A concrete next target is a simple dyadic cycle when **exactly two**
of the three non-star transports are involutions. The simple sheet-cycle
proof uses matched transpositions in both orientations. A longer orbit
of the third label need not supply either a stationary edge or a paired
fresh detour. One can still use any subgraph of matched transpositions
of minimum degree two with independent degree-two vertices. The missing
step is a substitute for these detours on the other sheet components.

**Cubic bipartite.** The first order beyond the new short-cycle proof
is 130. For the length set 4, 8, 16 at orders through 258 the
[normalized trace obstruction](../research/boundary005/bipartite/SPECTRUM.md)
forces a C6 meeting a C10 or two distinct C6s at distance at most two
in any survivor. Rooting the search at such a pair is a concrete way
to avoid the independent growth of the two triangle trees. Include
intersecting cycles, and prove coverage before using any reduced list.
The separate short-cycle target at 130 is stronger than the general
dyadic assertion there. For the latter Fang's external bound reaches
162. In the present repository the theta-base consequence reaches
64 sheets, and the three uniform K₄ bases reach 20 sheets with no
group restriction. Larger sheets still have the structural implications.

## The general obstruction

Let a counterexample minimize order and then size. The
[exact-period theorem](../Erdos64/DyadicLift.lean) rules out nontrivial
permutation covers of smaller simple bases when dyadic cycle returns
have power-of-two order. The proof retains minimum degree, and the
first return in the lift is a simple cycle. The block argument weakens
the required return condition. These are exclusions, with no assertion
that every graph has such a quotient.

The next branch `research/contraction-obstruction` continues from
`e7881308bf74d375198f9098f63f085a9deff232`. The [formal invariants](CONTRACTION.md)
apply to global minimum order. If edge count is also minimized, the
[layout bound](../research/boundary005/general/README.md) gives
cutwidth at most $4(n-3h)+1$, with $h$ vertices of degree above three.
The [new finite proof](../research/boundary006/density/README.md)
closes the six residual degree-count cases and gives $n-3h\ge10$
for $h\ge11$. The external general bound through 40 handles $h\le10$.
This does not prove the conjecture at all orders 41 through 48.

Two false shortcuts matter. A [14-vertex properly edge-colored cubic
graph](../research/boundary005/thirteen/TRANSFER.md) has a simple C16
in its associated K₄ lift whose projected support has only cycles of
lengths 6, 10 and 14. And an [explicit cubic construction](../research/boundary005/bipartite/README.md)
has a simple C8 in its bipartite double cover and no simple C4, C8
or C16 downstairs. Projection can repeat vertices. There is still no
proved bridge from these cover families to all cubic graphs, or from
all cubic graphs to the full minimum-degree problem.

## Next step after the simultaneous theorem

Given a hypothetical global minimum, construct **one nonempty admissible
matching** for which every simple cycle either has zero gap, misses the
required intersection count, or has a selected chord. This contradicts
the proved obstruction. The raw equation asks to eliminate even the
chord cases. The [four-edge control](../research/boundary006/matching/ESCAPE.md)
does that in a test graph which itself has C16s. The [negative controls](../research/boundary006/matching/README.md)
show that excluding any fixed list of powers cannot by itself make
selection possible. [Even an unbounded-degree vertex and subgraph
minimality](../research/boundary006/matching/IRREGULAR.md) can coexist
with witnesses for every matching.

A precise sufficient target for a cut family is a set of sizes $J$
on which fewer than $|J|$ different even-cycle rows are realizable.
The [packing bound](../research/boundary006/PACKING.md) supplies such
families of choices when the high vertices and their neighbors are
sparse. It supplies no upper bound on realizable rows. A next step is
to track actual path intersections across several cuts. For fixed ends
and fixed power $P\ge2$, any two simple paths of length $P$ must share
an interior vertex, or their union gives a simple $2P$-cycle. For two
distinct vertices, the pair theorem forces at least one dyadic length,
at least four unless they have a common cubic neighbor. The missing
argument is a bound across different pairs and scales, with
disjointness checked before closing each cycle. A counting argument
that forgets the paths can lose exactly this information.

For graphs without matching cuts, use the
[separated-star test](../research/boundary006/STARS.md) and the
[small bipartite side restrictions](../research/boundary006/global/TERMINALS.md).
The latter imply odd cycles on both sides of every two-edge cut. The
[one-exception problem](../research/boundary006/rooted/README.md)
permits stronger statements under a different minimization. No argument
here excludes every graph with many high vertices or proves the
existence of a matching cut in that regime.
