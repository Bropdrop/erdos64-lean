# Independent packet 056 — disconnected-core circuit bound

**Status:** New written and computationally tested conditional routing theorem.
**Not** a proof of Erdős–Gyárfás; **not** yet formalized in Lean.
It extends [054](../independent054/CONNECTED_CORE_SWITCHING.md) and
[055](../independent055/CYCLE_RANK_PENALTY.md).

## Theorem (arbitrary disconnected low-degree core)

Let `J` be a finite, connected, loopless, spanning Eulerian
multigraph with at least two vertices. Every vertex has positive
even degree. Partition its vertices into `W` and `R` with
`W != empty`, and assume **only** that each `w in W` has
selected degree 2 or 4 in `J`. No bound on degree in `R`,
no connectedness of `J[W]`, and no bound on the number of
components of `J[R]` is assumed.

Define

    c_W = components(J[W]), counting isolated W vertices
    mu_R = |E(J[R])| - |R| + components(J[R]).

Parallel pairs in `J[R]` contribute to the cycle-space rank.

For every cyclic order of the incident edge ends at every
vertex there exists a choice of the two matchings of
**consecutive ends** producing at most

    c_W + mu_R

circuits over all edges of `J`.

If `J` is a connected spanning even subgraph of a link
quotient of disjoint simple cycles, and each link uses a
distinct site on its two endpoint rings, then these circuits
lift to at most `c_W+mu_R` *vertex-disjoint actual simple
cycles* collectively meeting every factor ring. Unused
chords do not invalidate the statement.

### Proof

Start with arbitrary consecutive-pair matchings at all
vertices. They partition the edges of `J` into closed
trails. At a vertex `w in W` that belongs to two **different**
trails, `deg_J(w)=4` and one current pair of its ends
belongs to each of those two trails. Switching to the other
matching of consecutive ends cross-connects the trails,
decreasing the total count by exactly one. Repeat until no
such vertex remains. Termination is guaranteed since each
switch strictly decreases the nonnegative circuit count.

In the final decomposition every vertex of `W` belongs
to **one** circuit. Every edge in `J[W]` is assigned to
the same circuit as its two endpoints, so all vertices of
any connected component of `J[W]` share a circuit label.
Hence at most `c_W` circuits contain vertices of `W`.

Every remaining circuit uses only edges of `J[R]`.
Such a circuit is a nonzero Eulerian edge set. The circuits
have pairwise disjoint edge supports, so their mod-2
incidence vectors are linearly independent in the binary
cycle space of `J[R]`, of dimension `mu_R`.
Thus at most `mu_R` circuits avoid `W`.

The total is at most `c_W+mu_R`. Since selected link
ends on each factor ring are at distinct sites, consecutive
pairing arcs are internally disjoint, so replacing the
abstract turns by actual arcs in the rings converts each
closed trail into a 2-regular connected subgraph, i.e. a
simple cycle in the original graph. Every factor ring is
met because the even selection is connected and spanning.
QED.

## Relation to missing-tree-edge accounting

If `J[R]` is a forest (`mu_R=0`) and `J[W]`
has `c_W` components, the bound is **`c_W` cycles**.
Relative to connected `W`, each additional component
costs at most **one** extra circuit. This is analogous to
Astra's reported missing-tree-edge result but has **different
hypotheses**: this statement assumes an existing connected
spanning even `J` and freely selectable local consecutive
pairings; it does not prove the general prescribed-turn
two-tree deficiency theorem.

Combining with [053](../independent053/CYCLIC_MATCHING_BOUND.md)
gives the stronger available bound

    number_of_cycles <= min(1 + beta(J), c_W + mu_R),
    beta(J) = sum_v floor((deg_J(v)-2)/4).

This is a choice of two valid constructions, not a statement
that either one is canonical.

## Conditional application to primitive cubic counterexamples

Under the **separately written** packet-048 disjoint-path
coverage bound, if a hypothetical dyadic-free primitive
cubic sequence has `n` sites and a factor quotient admitting
a connected spanning even selection `J` with

    min(1+beta(J), c_W+mu_R) = o(n),

then the resulting `o(n)` disjoint simple cycles meet
all factor rings. The factor itself must have `Omega(n)`
cycles by opening each as a path. Opening the new cycles
gives `o(n)` disjoint paths meeting `Omega(n)` sites,
contradicting packet 048. This implication assumes the
validity of that written theorem; it does not close the
unrestricted conjecture.

## Independent testing

A randomized test generated 20,000 seeded Eulerian
cycle-union multigraph candidates of orders 6 to 44,
admitting arbitrary parallel links and random cyclic orders.
11,553 had a nonempty low-degree set `W` and were checked
by the constructive switching algorithm:

- 11,553/11,553 obey the theorem;
- 6,831 have `J[W]` disconnected;
- 9,602 have positive high-degree cycle rank;
- 6,727 have **both** phenomena;
- maximum six core-switching steps; maximum selected
  order 44 and maximum high-degree cycle rank 372.

This testing is non-exhaustive and does not establish
existence of the required even selections in general.

## Next obstacle

Find, or quantitatively approximate, a connected spanning
even `J` in every large primitive cubic factor quotient
for which `c(J[W]) + mu(J[R])` is sublinear, where `W`
consists of selected-degree-two-or-four vertices. Otherwise,
classify the minimal quotients forcing a linear penalty for
**every** Eulerian selection and relate their cut structure
to packet 051's eight-mark obstruction and tight six-cuts.
