# Independent packet 055 — cycle-rank penalty at high-degree junctions

**Status:** A written constructive routing theorem with independent
computational tests. It is conditional and **does not solve**
Erdős–Gyárfás. It sharpens independent packet 054, replacing
the requirement that the high-degree junction graph be a forest
by an explicit *cycle-space rank penalty*.

## Theorem

Let \`J\` be a connected loopless Eulerian multigraph with at
least two vertices, supplied with arbitrary cyclic orders of
its incident links. Partition \`V(J)=R disjoint union W\`, where
\`W\` is nonempty and induces a connected subgraph, and where
\`deg_J(w)\` belongs to \`{2,4}\` for every \`w in W\`.
Let

    mu_R = |E(J[R])| - |R| + components(J[R])

be the dimension of the binary cycle space of the induced
**multigraph** on \`R\`, with loops absent but parallel pairs
counting as cycles.

At every quotient vertex choose one of the two perfect
matchings of consecutive incident link ends. There is a
simultaneous choice producing **at most 1+mu_R circuits**.

If the quotient comes from disjoint simple factor rings
whose link endpoints are distinct, these circuits lift to
at most \`1+mu_R\` pairwise vertex-disjoint **simple cycles
in the original graph**, collectively meeting every ring.
No bound is required on degrees of vertices of \`R\`.

## Proof — switch only at the connected low-degree core

Start with arbitrary consecutive matchings at all vertices,
giving a decomposition of all selected links into edge-disjoint
closed trails. While a vertex \`w in W\` is traversed by
different circuits, its selected degree is four. Change its
current consecutive matching to the other one. This switches
the two distinct circuits crosswise, merging them into one.
It does not change any other circuit or any previously
fixed matching at another vertex. The number of circuits
strictly decreases, so this process terminates.

In the final decomposition **each** vertex of \`W\` belongs
to exactly one circuit (not two different ones). Since
\`J[W]\` is connected, the circuit label is the same for
every vertex of \`W\`: each edge of \`J[W]\` belongs to a
single circuit and connects vertices with the same label.
Call that circuit the *main circuit*.

Every other circuit avoids \`W\` and is therefore a closed
trail using **only edges of \`J[R]\`**. Each is a nonempty
binary Eulerian edge set. These edge sets are pairwise
disjoint and therefore linearly independent over GF(2):
each contains an edge not present in any of the others.
The number of such circuits is at most the dimension
\`mu_R\` of the cycle space. Hence there are at most
\`1+mu_R\` circuits total.

As in packet 054, every consecutive transition pairing is
realized by vertex-disjoint actual rim arcs on the original
factor cycle. Link endpoints are distinct, so the resulting
subgraph is 2-regular at every used original site. Each
circuit is therefore an actual simple cycle. QED.

The forest case \`mu_R=0\` is packet 054's single-cycle
theorem. The proof also provides a polynomial-time greedy
construction.

## Comparison with the degree-penalty theorem

Independent packet 053 holds for any connected spanning even
selection \`J\` without requiring a connected low-degree core.
It bounds the number of lifted cycles by

    1 + beta(J),
    beta(J) = sum_v floor((deg_J(v)-2)/4).

When \`J[W]\` is connected and all vertices of \`W\`
have selected degrees two or four, we can choose the
better of the two algorithms, giving at most

    1 + min(beta(J), mu_R)

simple cycles meeting every ring.

In a hypothetical dyadic-free primitive cubic sequence,
packet 048's separately written path-coverage theorem
then forces \`min(beta(J),mu_R)=Omega(n)\` for any
connected spanning even selection \`J\` of this kind;
otherwise a sublinear number of paths visits a positive
fraction of factor rings. In particular, a low-degree
connected core together with *sublinear cycle rank* among
the high-degree junctions cannot survive asymptotically.

This is a necessary condition only. The difficult open
step is proving that every primitive quotient admits
a suitable connected even selection or providing a
replacement mechanism when its low-degree core disconnects.

## Independent checks

The script \`cycle_rank_switch.py\` generates quotients
with a 4-regular connected low-degree core and a simple
cycle on three to six high-degree junctions, replacing
core edges by genuine detours to preserve degrees.
It checks the actual port pairings and constructs the
lifted disjoint simple cycles in a cycle-inflated cubic
graph. Of 600 seeded candidates, **521** met the
connected-core condition; **all 521** obeyed the theorem,
with max junction degree ten and up to six merging
switches. The resulting cycle count was **one in 520
instances** and **two in one instance**, consistent
with \`mu_R=1\`. These are non-exhaustive tests.
The theorem itself is the written proof above.

## Further target

Study how to change the connected spanning even selection
\`J\` or the underlying factor so that (a) the
low-degree core becomes connected, and (b) the high-degree
subgraph has sublinear cycle rank. A universal construction
would close the large primitive cubic branch **conditional**
on packet 048's path theorem, but finite-order exceptions
and the unrestricted degree-three conjecture would still
need separate proof.
