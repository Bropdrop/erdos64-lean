# Erdős 64: graph covers, cycle certificates, and Lean proofs

[![Verify mathematical evidence](https://github.com/Bropdrop/erdos64-lean/actions/workflows/verify.yml/badge.svg)](https://github.com/Bropdrop/erdos64-lean/actions/workflows/verify.yml)

Research directed by **David Boyd (Bropdrop)**, developed with AI assistance.
This repository preserves the Erdős–Gyárfás research and its exact verification
status. **The full conjecture remains open.**

The conjecture asks whether every nonempty finite simple graph of minimum degree at
least three contains a simple cycle whose length is a power of two.

## Review branch for arbitrary degrees

[Checkpoint 013](research/ozzy-unrestricted-001/README.md) gives
[explicit cubic graphs and their exact cycle spectra](research/ozzy-unrestricted-001/LIFTS.md).
The 42,612-vertex graph avoids powers through 64 but has a 128-cycle.
A [local cover obstruction](research/ozzy-unrestricted-001/RINGS.md) and
[three necessary bounds on internal sheet changes](research/ozzy-unrestricted-001/DENSITY.md)
restrict this route to a counterexample. The graph arguments are written
and checked computationally, with a separate Lean proof for one counting step.

[Checkpoint 012](research/ozzy-unrestricted-001/README.md#checkpoint-012-and-the-order-64-replay) builds on
`961e597` from `research/gpt6-multi-root-052`. It includes the
[completed native replay through order 64](research/ozzy-unrestricted-001/REPLAY64.md),
a [packing bound on any longest cycle](research/ozzy-unrestricted-001/CONTACTS.md),
[three- and four-attachment bounds](research/ozzy-unrestricted-001/PORTS.md)
and a [subcubic obstruction to extending a shifted path](research/ozzy-unrestricted-001/RIGID.md).
The replay depends on Devine’s reductions and native readers. Neither
the computational evidence nor the local results prove the unrestricted
conjecture. The standard Lean audit and the separate checks linked in
the checkpoint cover different statements.

## Sparse connections and higher branching

In a finite simple 3-connected cubic graph with only trivial
three-edge cuts, take a spanning 2-factor and contract its cycles.
Keep parallel links and discard loops. **Single links suffice**
in the [block theorem](research/boundary051/sparse/BLOCKS.md).
Each cut vertex may have up to five links per block and up to
eight incident blocks, or more under a local cut test. The other
vertices may have six links. One simple cycle then meets every
factor cycle. Consequently every region with $m>C(1+b)$ sites
and $b$ outgoing edges contains a simple dyadic cycle under any
of the seven assignments, for a non-effective absolute $C$.

[The regional inequality](research/boundary051/sparse/LOCAL.md)
allows arbitrary link counts with an explicit additive term.
[Four-way trees](research/boundary051/tree/README.md) work with
the forced multiplicities for induced factor cycles.
[Packet 051](research/boundary051/README.md) also
[corrects a degree-five root hypothesis](research/boundary051/sparse/ROOT.md)
and certifies prescribed trails through eight marks.
[Lean verifies the path lifting results](verification/research051/README.md).
The structural arguments and finite certificates are separate.
[The open steps](docs/CONTINUATION.md#after-sparse-block-routing)
include unrestricted branching and vertices of higher degree
in the original graph.

## Simultaneous exits on a tree of cycles

For disjoint simple cycles indexed by a tree $T$, put
$a_v=\max(1,d_T(v)-1)$. If each tree edge $uv$ has at least
$a_u a_v+1$ links and all the links form a matching,
[one simple cycle meets them all](research/boundary050/joins/BUNDLES.md),
whatever the cyclic order of the contacts. The uniform five-link
bound at maximum degree three is [sharp](research/boundary050/joins/FOUR.md).

In a primitive cubic graph, if contracting a spanning 2-factor
and dropping loops and parallel copies gives a tree of maximum
degree three, [four links also work](research/boundary050/joins/CHORDS.md),
even with arbitrary chords. Every region of $m$ sites with $b$
outgoing edges and $m>C(1+b)$ then has a simple dyadic cycle under
any of the seven assignments. The absolute constant is non-effective.
The [next tree case](research/boundary051/tree/README.md)
still has restrictions on chords at multiple four-way branches.

## Routing through the cycles of one spanning factor

Let $Q$ be a finite simple 3-connected cubic graph whose only
three-edge cuts isolate a vertex. The [Kaiser–Škrekovski
theorem](research/boundary050/joins/ALL.md) gives a spanning
collection of disjoint cycles meeting every four-edge cut.

Suppose there is such a collection in which each cycle has at most
**seven** links to other cycles, and among the cycles with six or
seven links each connected component of the link multigraph has at
most one cycle. Then for an absolute non-effective $C$, every region
of $m>C(1+b)$ sites with $b$ outgoing edges [contains a simple
dyadic cycle](research/boundary050/joins/SEVEN.md) under any of the
seven assignments. A quantitative version allows exceptions.

[Simultaneous turns](research/boundary050/joins/TURNS.md) also
permit arbitrary degrees under a component inequality. [A separate
finite check](research/boundary050/ports/FINITE.md) proves the
rooted four-edge routing test through six marks. [Long passage
intervals](research/boundary050/length/README.md) now hold at
all six outlet pairs of sufficiently large surviving shores.

[Packet 050](research/boundary050/README.md) separates the written
proofs from the [Lean statements and checks](verification/research050/README.md)
about cycles and path packings. [The remaining step](docs/CONTINUATION.md#after-the-four-edge-factor)
is to force compatible turns or a different contradiction without
these restrictions.


## Five-edge routing and the four-edge obstruction

Let $Q$ be a 3-connected cubic graph whose three-edge cuts
all isolate a vertex. If $Q$ is **cyclically 5-edge-connected**,
then every region of $m$ sites with $b$ outgoing edges and
$m>C(1+b)$ [contains a simple power-of-two cycle](research/boundary049/packing/README.md).
The same conclusion holds in the actual graph under any of
the [seven substitutions](research/boundary046/obstruction/README.md#seven-exact-regions).
The absolute constant $C$ is non-effective.

Without cyclic 5-edge-connectivity, a surviving sequence with
$m\to\infty$ and $b=o(m)$ must have disjoint four-edge shores
of bounded order covering arbitrarily close to all sites.
Moreover [a bounded shore failing a prescribed routing test](research/boundary049/packing/FAILURE.md)
must occur in linearly many disjoint copies. Each failure needs
at least [**eight children**](research/boundary051/cert/README.md). The [five-edge routing theorem](research/boundary049/hyper/FIVE.md)
works with any number of terminals and arbitrary intermediate
vertices of degree at most three.

The [local limit](research/boundary049/packing/LIMIT.md)
has exactly four as the maximum number of disjoint rays.
[Ordered tripods](research/boundary049/packing/JUMPS.md)
must occur there. Uniformly bounded arm and gap lengths
would give every sufficiently large even cycle length.
[Lean](Erdos64/MinorLengths.lean) verifies the exact length
and support of simple cycles lifted from two and three rows
and columns of a complete bipartite minor.

[Packet 049](research/boundary049/README.md) separates the written
proofs, [40 checked trails](research/boundary049/ports/FOUR.md)
and [formal verification](verification/research049/README.md).
See [the next structural target](docs/CONTINUATION.md#after-the-minor-and-routing-tests).

## Large minors in primitive cubic cores

Let $Q$ be a 3-connected cubic graph whose only three-edge cuts
isolate a vertex. Choose $m$ sites with $b$ outgoing edges.
For each fixed $t$, if the induced graph excludes $K_{3,t}$
as a minor and $m>C_t(1+b)$, it [contains a bounded-length
dyadic cycle](research/boundary048/topology/README.md).
The same result holds for the actual expansion under all
[seven substitutions](research/boundary046/obstruction/README.md#seven-exact-regions).
In particular any growing sequence of surviving whole cores
must contain arbitrarily large $K_{3,t}$ minors.

Even in classes allowing all those bipartite minors, excluding
a fixed clique minor forces [at most logarithmic treewidth](research/boundary048/topology/WALLS.md)
in a surviving whole core. A [local genus theorem](research/boundary048/parallel/RIM.md)
forces linearly many disjoint bounded witnesses when boundary
plus Euler genus is sufficiently small relative to order.

Without any minor restriction, [path coverage](research/boundary048/local/CORES.md)
limits how many of the forced subregions any one cycle can
visit. A [routing theorem](research/boundary048/four/NESTED.md)
rules out sufficiently large shores with a positive density
of nested binary four-edge cuts. At the global two-deficit
minimum, [even shifted cycles](research/boundary048/shift/EDGES.md)
cover at least $(6n+2)/5$ edges without a degree ceiling.

[Packet 048](research/boundary048/README.md) distinguishes these
written proofs from the new [Lean theorems](Erdos64/ShiftedCycles.lean)
about combining two cycles into a simple cycle of the required
length. See [verification](verification/research048/README.md)
and [the remaining problem](docs/CONTINUATION.md#after-local-splitting).


## Primitive cubic graphs and two treewidth bounds

Let $Q$ be 3-connected and cubic, with only trivial three-edge
cuts. For **any** set $U$ inducing a planar graph or one of
treewidth at most five, let $b$ count the edges leaving it.
If $|U|>Cb$, [the region itself contains a simple power-of-two
cycle of length at most $W$](research/boundary047/primitive/PATCHES.md)
for absolute, non-effective $C,W$. The surrounding graph can
have arbitrary genus. In a large dyadic-free $Q$ or $Q-v$,
disjoint bounded regions that are **both nonplanar and of
treewidth at least six** must cover nearly all vertices.
They can even be required to nest to any fixed depth.

At sufficiently small linear Euler genus, the [surface theorem](research/boundary047/surface/README.md)
forces linearly many disjoint bounded-length witnesses at large
order, [including all seven substitutions](research/boundary047/surface/SEVEN.md)
and allowing one omitted site. A [separate minimum-order
argument](research/boundary047/primitive/GENERAL.md) forces
cycles of lengths $2^k+2$ through every vertex and bounds
coverage by two even length classes. These lengths alone do
not resolve the conjecture.

For all nonempty finite simple graphs of minimum degree at least
three, [a checked induction](research/boundary047/tree/README.md)
proves **4, 8, 16 or 32 at treewidth at most four** and **4, 8
or 16 at treewidth at most five without triangles**. Degrees
above three are unrestricted.

[Packet 047](research/boundary047/README.md) distinguishes the
written arguments and external certificates from the [Lean proofs](Erdos64/ExteriorTest.lean)
of the simultaneous exterior tests and exceptional passage
spectrum. See [verification](verification/research047/README.md)
and [what remains](docs/CONTINUATION.md#after-the-width-four-result).

## Cubic planar graphs and the surviving cores

**Every nonempty finite simple cubic planar graph has a simple
cycle of length 4, 8, 16, 32 or 64.** The [computer-assisted
proof](research/boundary046/wheel/README.md) requires no connectivity
assumption. The [extension to higher degrees](research/boundary046/gaps/README.md)
allows all planar graphs of minimum degree at least three
excluding two specified triangle configurations. For example,
it suffices that no vertex of degree at least four lies on a
triangle or a 5-cycle.

The [unrestricted reduction](research/boundary046/obstruction/README.md)
shows that avoiding 4, 8, 16 and 32 at minimum degree three
requires a subdivision of a 3-connected graph with only trivial
three-edge cuts. Its order is at least **20 if cubic** and
**15 otherwise**. A separate description gives the actual
passage lengths on the core with one vertex deleted. The
seven regions absorb a [counterexample to the earlier rooted test](research/boundary046/obstruction/README.md#what-failed).
A [replacement criterion](research/boundary046/obstruction/EXTERIOR.md)
accounts for all simple exterior paths at one cut simultaneously.

[Packet 046](research/boundary046/README.md) includes the
[parity and signed cost argument](research/boundary046/core/README.md),
the source comparisons and the finite checks. The [new Lean
proofs](Erdos64/CircuitCosts.lean) cover integer intervals,
charges, conditional graph implications and the three-piece
classification. The structural theorems are written proofs.
See [verification](verification/research046/README.md) and
[what remains](docs/CONTINUATION.md#after-the-seven-region-reduction).

## Triangle-free planar graphs and the remaining cubic cores

**Every nonempty finite simple triangle-free planar graph of
minimum degree at least three has a simple cycle of length
4, 8 or 16.** The [written proof](research/boundary045/planar/TRIANGLE_FREE.md)
has no order or maximum degree restriction. It also permits
total degree deficit at most three at cofacial vertices
when the graph has at least two vertices.

For cubic graphs, [a reduction at every order](research/boundary045/branching/FOUR.md)
shows that a counterexample would contain a 3-connected cubic
core with only trivial three-edge cuts, with one vertex removed
and the others replaced by pieces of orders **1, 3, 7 or 15**.
A signed cost must total at least three on each surviving core
cycle. In the planar case the [triangle expansion certificate](research/boundary045/inflate/README.md)
forces a specified seven-vertex subgraph even to avoid
just 4, 8, 16 and 32.

[Packet 045](research/boundary045/README.md) also deals with
uneven branching and proves a [weighted cycle theorem](research/boundary045/average/WEIGHTED.md)
under a global mean condition. [Lean](Erdos64/PassageScale.lean)
checks the passage-length calculation and its consequence
when the lengths are realized by simple cycles. The planar
and structural results are separate written proofs. See
[prior work](research/boundary045/README.md#prior-work),
[verification](verification/research045/README.md) and
[what remains](docs/CONTINUATION.md#after-the-planar-and-branching-results).

## When disjoint paths force a power

[Packet 044](research/boundary044/README.md) proves a new
restricted result on paper. Fix $\epsilon>0$ and a maximum
degree bound. In any sufficiently large **3-connected** graph,
vertex-disjoint simple paths of sufficiently large minimum
length covering at least $\epsilon n$ vertices force a simple
power-of-two cycle. A spanning path suffices.

For **planar** 3-connected graphs the degree bound drops out.
Under the path hypothesis there are [linearly many edge-disjoint
dyadic cycles of bounded length](research/boundary044/planar/SHORT.md).
This also holds for each fixed $s\ge2$ without the path
hypothesis if every three-vertex cut leaves a component of
order below $s$. The bounds are non-effective.

The proof [forces cheap travel and bounded closing paths](research/boundary044/speed/PAIR.md)
for repeated contacts with a second path. When contacts spread
out, it [lifts a cycle through disjoint adjustable paths](research/boundary044/speed/BLOCKS.md).
[Lean](Erdos64/BlockCosts.lean) checks the exact length selection
and the consequence given simple-cycle realization. The structural
argument is written mathematics. See the [verification record](verification/research044/README.md).

The [selected graphs from the general reduction](research/boundary044/speed/HUBS.md)
satisfy the path obstruction even with unbounded degrees. If
their orders grow, every sublinear number of disjoint paths
covers a vanishing fraction of vertices. This leaves the
[case of sparse path packings and the finite-order gap](docs/CONTINUATION.md#after-the-path-packing-theorem).

## Independent increases of two on actual cycles

[Packet 043](research/boundary043/README.md) resolves the
repetition step for hypothetical large counterexamples
of bounded degree and 3-connectivity. For any fixed $m$,
almost every edge and almost every two-edge path can
individually be prescribed on a family of simple cycles of
lengths $a,a+2,\ldots,a+2m$ with $a$ even. Each change
alters only two bounded pieces. The order bound on the
pieces can be chosen independently of $m$.

The [same construction](research/boundary043/CAPS.md)
gives all the simple cycles required by the Lean placement
criterion between **every** pair of ordered closing positions.
Travel and closing costs still have to meet the numerical
bounds. [Explicit degree-two controls](research/boundary043/CONTROL.md)
demonstrate the need for more structure. This written proof
includes a version for
[uniformly integrable degrees](research/boundary043/README.md#allowing-some-unbounded-degrees).
See the [remaining cases](docs/CONTINUATION.md#after-forcing-all-intervals).

## Forcing ordered choices on paths and cycles

[Packet 042](research/boundary042/README.md) proves the
conclusion at every order for two restricted classes.

* A nonempty simple graph of [treewidth at most three](research/boundary042/tree/README.md)
  and minimum degree at least three has a simple cycle of
  length **4, 8 or 16**. Allowing total deficit at most
  two gives 4, 8, 16 or 32.
* [Disjoint ten-cycles](research/boundary042/pivot/README.md)
  with a matching between blocks covering every vertex
  suffice when the projection is simple. Parallel links
  with contact distances three or five on each side are
  allowed. One designated block needs only a single link.

These are computer-assisted theorems with
[replayable checks](evidence/replay_boundary042.py). No
treewidth or cycle decomposition of this kind is assumed
in the general problem.

A hypothetical counterexample contains [linearly many
disjoint bounded subdivisions of $K_4$](research/boundary042/packing/README.md).
In the selected graph, [any fixed number](research/boundary042/ordered/README.md)
can be traversed in order with a common positive length
change, at sufficiently large order and arbitrary degrees.
For bounded-degree 3-connected graphs, [independent choices
on an actual cycle](research/boundary042/ordered/CYCLES.md)
are forced at almost every specified edge. Their costs
need not be uniformly small as the number of choices grows.

The [geodesic argument](research/boundary042/route/README.md)
needs just a bounded average of two bypass tests on a
sufficiently long shortest path to reach a power. This is
a written proof. [Lean](Erdos64/CapPlacement.lean) verifies
the precise choice of closing positions for bounded costs
and independent increases of two. See the [verification
archive](verification/research042/README.md) and
[remaining obstruction](docs/CONTINUATION.md#after-forcing-ordered-choices).

## Three disjoint paths and two choices of power

[Packet 041](research/boundary041/README.md) gives three
written results with no practical size cutoff.

* [Every sufficiently large connected vertex-transitive
  graph of degree at least three](research/boundary041/transitive/README.md)
  has a simple cycle of length $2^j$, $j\ge2$. This includes
  all sufficiently large finite Cayley graphs with symmetric
  generating sets of at least three nonidentity elements.
* For **arbitrary degrees**, [sufficiently large even
  girth](research/boundary041/recursive/UNIVERSAL.md) forces
  such a cycle at minimum degree three. More precisely, for
  absolute $\eta>0$ and $s\ge4$, any graph avoiding these
  powers with at most $\eta n$ vertices below degree three
  has more than $\eta n/s$ disjoint even cycles of length
  at most $s$, for $n>0$.
* A connected graph avoiding all these powers that becomes
  3-connected by adding at most one edge has
  [diameter $o(n)$ and superlinear ball growth](research/boundary041/corridor/GROWTH.md).
  The result allows unbounded degrees.

The [three-path construction](research/boundary041/corridor/README.md)
changes which two paths are used, then closes both ends.
Two repeated configurations give an actual change of two
edges. Choosing the closing positions then handles parity.
[Uniform splitting](research/boundary041/recursive/README.md)
and [placement with unbounded gaps](research/boundary041/corridor/STATIONARY.md)
supply separate applications.

[Lean](Erdos64/BoundaryLift.lean) verifies the common-power
lifting lemma and two smaller-order bounds used in counting
paths on a boundary. See the [formal verification record](verification/research041/README.md)
and [what is still needed](docs/CONTINUATION.md#after-the-three-path-construction).

## Placing a power and forcing small separators

[Packet 040](research/boundary040/README.md) proves a
[treewidth bound](research/boundary040/expansion/WIDTH.md)
for sufficiently large dyadic-free graphs in several families.
With $D_N=\exp(10^{-6}\sqrt{\log N})$, the bound on $N$
vertices is
$$
                  \operatorname{tw}(G)\le N/D_N^{1/20}.
$$
This applies to the [selected region](research/boundary039/pairs/REDUCTION.md)
of packet 039 with **arbitrary degrees**. It also applies
directly to 2-connected graphs of minimum degree at least
three with $\Delta\le D_N^{1/20}$. In particular every
sufficiently large 2-connected bounded-degree graph of minimum
degree at least three and linear treewidth has a dyadic cycle.

[The construction](research/boundary040/expansion/UNBOUNDED.md)
finds independent routes and [chooses the two return contacts](research/boundary040/expansion/PERIOD.md)
so the intervening changes reach one power. With unrestricted
degrees and no minimality, exceeding the width bound while
avoiding all powers forces [many small comparisons](research/boundary040/expansion/ALTERNATIVE.md)
of total degree shortfall at most two, assuming minimum degree
three in the original graph.

These are written proofs. [Lean checks a placement criterion](Erdos64/Placement.lean)
for a specified series of simple path alternatives and an
actual simple return, including the choice of exponent.
See the [independent verification](verification/research040/README.md)
and [remaining cases](docs/CONTINUATION.md#after-forcing-placement-at-large-treewidth).

## Choosing both contacts and changing many lengths at once

[Packet 039](research/boundary039/README.md) advances the
long-bridge argument. A hypothetical counterexample gives a
dyadic-free [region](research/boundary039/pairs/REDUCTION.md)
$K=J-e$ with $J$ 3-connected. The reduction keeps the actual
outside return lengths. The region may be smaller than the
earlier subgraph $H$.

On **every** sufficiently long longest even cycle of this
$K$, at fixed span cutoff $a\ge5$, one can pack polynomially
many [vertex-disjoint complete paths](research/boundary039/pairs/PACKING.md)
on distinct long bridges. More generally two different ends
can be assigned to all exterior components at once with
logarithmic load, except for components containing an end of
$e$. There is no upper degree bound.

For $r$ components of order at least two with exactly three
attachment edges to distinct positions and two disjoint
designated ends per component, [one cyclic order](research/boundary039/pairs/RUN.md)
allows $s\ge(r/48)^{1/8}$ independent changes. It supplies
$\lfloor(s-1)/2\rfloor+1$ consecutive even simple cycle lengths.
The [placement theorem](research/boundary039/pairs/PLACEMENT.md)
gives conditions for these choices to reach a power of two.
A [second interval theorem](research/boundary039/pairs/ODD.md)
applies to odd cycles attached directly to a common cycle.

Lean verifies the [power-length contact path](Erdos64/CollapseContacts.lean)
under the explicit one-deficit bound. The selection and
interval results are written proofs. See the
[verification record](verification/research039/README.md)
and [remaining problem](docs/CONTINUATION.md#after-choosing-both-contacts).

## A matching on different long bridges

[Packet 038](research/boundary038/README.md) removes the degree
bound from the simultaneous counting argument and gives a
polynomial matching. Let $G$ be finite, simple, 3-connected
with at most one edge deleted and have no dyadic cycle.
Take any longest even cycle on $n$ vertices. A bridge is a
chord or a component off the cycle with its attachment edges.
It is long if its attachments fit in no arc of $a$ edges.

For absolute $b,c>0$, sufficiently large $n$ and each integer
$5\le a\le\exp(b(\log n)^{1/3})$, there are at least
$\lfloor n^{c/\log a}/2\rfloor$ vertex-disjoint edges on
**distinct long bridges**, each a chord or an attachment edge.
The [written proof](research/boundary038/metric/CONSEQUENCES.md)
uses [changes at the ends of a segment](research/boundary038/metric/ENDPOINTS.md)
to correct the cycle length modulo the gcd of the available
interior savings. It includes a terminal path version under
explicit return and parity hypotheses.

Lean verifies [the quadratic packing bound](Erdos64/MixedIntervals.lean)
for one- and two-edge intervals joining different connected
sets off a longest even cycle, with no eight-cycle. The
[verification record](verification/research038/README.md)
separates the five formal theorems from the written results.
The [remaining problem](docs/CONTINUATION.md#after-the-distinct-bridge-matching)
includes choosing the second contact in each exterior component
and controlling the resulting simple cycle lengths.

## Shared components and compatible routes

[Packet 037](research/boundary037/README.md) controls how many
long-bridge contacts can concentrate in one component. Take a
dyadic-free finite simple 3-connected graph, allowing one edge
deleted, and a longest even cycle of length $D$. Fix a span
cutoff $a\ge5$. For a component $Z$ off the cycle, let $R_Z$
be its contact vertices and $W$ the vertices touching neither
$Z$ nor any bridge of span at most $a$. With no degree ceiling,
[the concentration theorem](research/boundary037/metric/UNBOUNDED.md)
gives absolute $A,c>0$ with
$$
               |R_Z|\le Aa|W|+Aa^2D^{1-c/\log a}.
$$
Thus if a positive fraction touches $Z$, a positive fraction
must lack both options for large $D$. The proof builds a
return path in $Z$ and varies length on disjoint intervals
away from it. [The terminal estimate](research/boundary037/metric/GAPS.md)
needs no exterior return.

In bounded degree [a simultaneous version](research/boundary037/metric/MANY.md)
forces $\Omega(\log D/\log\log D)$ **distinct** long bridges
at fixed cutoff, including chords. The [order bound](research/boundary037/metric/ORDER.md)
relates $D$ to the size of the subgraph in the one-deficit
reduction. A [family with degree-two positions](research/boundary037/tree/EXAMPLE.md)
shows the limitation of contact density alone.

These are written proofs. Lean verifies [simple return paths,
cycles and their length identity](Erdos64/BridgeReturns.lean)
for disjoint paths joined by arms with arbitrary landing order.
See the [verification record](verification/research037/README.md)
and [remaining problem](docs/CONTINUATION.md#after-the-shared-component-bounds).

## Counting separating pairs and forcing long bridges

[Packet 036](research/boundary036/README.md) addresses the two
structural alternatives in the preceding packet. In the
[return reduction](research/boundary034/rotations/BRIDGE.md)
write $D$ for the longest terminal path length. The
[number of all separating pairs](research/boundary036/poles/COUNT.md)
is $O(D\exp(-c\sqrt{\log D}))$ for some absolute $c>0$.
The proof includes crossing pairs and shared vertices.

The key step controls the **combined** lengths of two disjoint
paths across a piece with two vertices at each end. The
[gcd of their differences](research/boundary036/double/EIGHT.md)
belongs to $\{1,2,3,4,6\}$ under the four-terminal hypotheses.
[Joining the pieces](research/boundary036/path/README.md) and
closing the two paths at both ends produces actual simple cycles.
In particular a dyadic-free chain cannot have bounded average
maximum linkage length and arbitrarily many pieces.

The [local version](research/boundary036/path/LOCAL.md) forces
at least $n^{1-\epsilon}$ vertices touching bridges of span
above $\exp(c_\epsilon\sqrt{\log n})$ on every sufficiently long
longest even cycle of length $n$ in a dyadic-free 3-connected
graph, also allowing one edge deleted. Here $0<\epsilon<1$.
[Independent shortenings](research/boundary036/long/HAMILTON.md)
give arithmetic progressions in the Hamiltonian case.

These are written graph proofs. Lean checks
[dyadic coverage and gap counts for chains of even lengths](Erdos64/IntervalChain.lean)
under explicit simple-cycle hypotheses. See the
[verification record](verification/research036/README.md)
and the [remaining obstruction](docs/CONTINUATION.md#after-counting-separating-pairs).

## Long detours and separating pairs

[Packet 035](research/boundary035/README.md) works inside the
two-terminal graph guaranteed by the return reduction. Write $D$
for the length of any longest simple terminal path, $a\ge2$ for
a bound on the span of each of its bridges, and $t$ for the length
of any actual return. Mark the crossings of nontrivial two-edge
cuts and the positions of high-degree vertices in separating
pairs, projecting an off-path vertex to an attachment of its
bridge. Let $s$ be the maximum number of marks one can select
at mutual distances at least $a$.

* A [written proof](research/boundary035/path/SEPARATORS.md)
  forces a simple dyadic cycle using that return when
  $D\ge108a^2+48a(s+1)+3t$. The proof allows arbitrary degrees
  away from the terminals. Long bridges, many separated marks,
  or long returns can still evade the bound.
* [Every sufficiently long even cycle](research/boundary035/path/CYCLES.md)
  leaves many vertices uncovered by short chords with cubic ends.
  In a 3-connected cubic dyadic-free graph, every Hamilton cycle
  of length $n\ge160000$ has more than $n/2048$ chords of span
  greater than $\sqrt n/200$.
* The [density bound](research/boundary035/flow/CHANNELS.md)
  for ordinary and one-deficit minima improves to
  $n-3h=\Omega(n^{7/19})$, with $h$ the number of vertices
  of degree at least four.

Lean checks the [sumset theorem and its simple cycle application](Erdos64/TerminalSumset.lean)
under explicit path and arithmetic hypotheses. See the
[comparison and declaration audit](verification/research035/README.md)
and the [remaining cases](docs/CONTINUATION.md#inside-a-single-layer).

## Uniform constraints and actual returns

[Packet 034](research/boundary034/README.md) works directly with
hypothetical minimum counterexamples, allowing arbitrary degrees.

* Every [one-deficit minimum](docs/TERMINAL_SELECTION.md) contains
  a [two-terminal subgraph with an actual return](research/boundary034/rotations/BRIDGE.md).
  Adding the terminal edge gives a 3-connected graph. Deleting that
  edge leaves a nonbipartite graph with a canonical sequence of
  layers. Let $d,D$ be the shortest and longest terminal lengths.
  With at least $9a+2$ interior layers each of order at most $a$,
  every integer from $d+F$ through $D-F$ occurs, where
  $F=(9a+6)(a-1)$. Any actual return of length $t$ shifts these
  values to simple cycle lengths in the original graph.
* For both the ordinary and one-deficit minima, if $h$ counts
  vertices of degree at least four, the [density argument](research/boundary034/surgery/README.md)
  gives $n-3h=\Omega(n^{0.234})$. This improves a fixed additive
  gap at large orders. Cubic graphs satisfy the bound automatically.
* [Rank bounds](research/boundary034/matching/README.md),
  [simultaneous pairing](research/boundary034/matching/SWITCHES.md),
  [shortest-cycle bounds](research/boundary034/extremal/README.md)
  and [two incidence enumerations](research/boundary034/parity/peel.md)
  give further restrictions. The last application distinguishes
  the stronger two-deficit problem from the original conjecture.

These graph arguments are written proofs with external checks
where indicated. Lean checks [series composition](Erdos64/TerminalSeries.lean)
and [Fibonacci spacing](Erdos64/DyadicSpacing.lean), including their
criteria for simple dyadic cycles. See the [verification record](verification/research034/README.md).
The [remaining problem](docs/CONTINUATION.md#after-the-return-path-reduction)
includes a single large layer and the possible gaps near either
end of the terminal length range.


## Compatible detours through long chains and rings

[Packet 033](research/boundary033/README.md) assumes a finite
simple cubic graph of girth ten with each edge on one to three
ten-cycles and some turn missing at every vertex. Count all
ten-cycles as faces and join faces in $H$ when they meet in
a path of exactly three edges. Suppose there is no simple
power-of-two cycle.

* Keep the components of $H$ as blocks. If the graph of links
  between blocks is simple, its [girth is at most 40](research/boundary033/high/README.md).
  This allows arbitrary internal links. One may also merge
  clean components using up to two marks of each inside its
  group, including pairs joined twice.
* If the components have no internal links, group all balanced
  triangles of isolated pairs. If the link graph is simple both
  before and after grouping, there is a [circuit on four to six
  blocks](research/boundary033/clean/README.md) containing a ring
  or admitting consistent alternating colors. At four the only possibility is the chorded square Q.
  At five and six the selected route uses [at most thirteen
  faces](research/boundary033/lengths/SEVEN.md). These bounds
  concern the auxiliary graph. The proof builds simple cycles in the
  original graph when these restrictions fail.
* For two doubled links from one clean path to disjoint neighbors,
  with opposite signs in each double, [overlap on a spine edge
  forces an isolated pair](research/boundary033/doubles/README.md)
  and combined incidence order at most thirteen.

These are written proofs with external checks. The
[continuation record](docs/CONTINUATION.md#after-the-compatibility-bounds)
describes the remaining short configurations and the limits of
the reduction.

Separately, [Lean](Erdos64/TerminalIdentity.lean) proves the
four-path identity under an explicit terminal ordering with
internal degree at least three. The same four simple paths and
edge work for every additive commutative monoid of edge weights.
See the [verification record](verification/research033/README.md).

## Long chains and rings

[Packet 032](research/boundary032/README.md) investigates how
isolated pairs can coexist with longer chains. In a finite simple
cubic graph of girth ten, count all ten-cycles as faces. Assume
each edge is on one to three faces and some turn at each vertex
occurs on none. Join faces in $H$ if their intersection is exactly
a three-edge path. Suppose there is no simple dyadic cycle.

* On a chain of degree-two faces of $H$, the intervals spanned
  by extra internal links are disjoint. Consecutive intervals
  have at least five faces between them.
* Every ring in $H$ has odd order at least seven and has no
  other internal meetings. Each ring of order $m\ge87$ requires
  [at least $12m^2+10m$ vertices](research/boundary032/packing.md)
  simultaneously across all these rings.
* [Every choice](research/boundary032/mixed/README.md) of one
  representative per isolated pair avoiding balanced triangles
  forces complete deletion under the stated contact rule, even
  with all longer components initially retained.

A [construction](research/boundary032/control/README.md) shows
why the selection condition and any fixed cycle cutoff cannot
settle the question. It permits arbitrarily long chains and
an odd ring alongside isolated pairs. Every choice still leads
to complete deletion. The graph has a longer simple dyadic cycle.

For the general problem the [four-path identity](research/boundary032/terminal.md)
gives four actual terminal lengths with signed sum two, including
in the irregular branch. For the [remaining problem](docs/CONTINUATION.md#after-the-chain-and-ring-bounds)
one still needs an individual length $2^k-2$.
These structural results are written proofs with external checks.
Separately [Lean](Erdos64/DoubleReturn.lean) verifies simultaneous
replacement at two marks and the length-32 return criterion.
See the [verification record](verification/research032/README.md).

## Three-face paths and the next forced contacts

[Packet 031](research/boundary031/README.md) extends the matching
result below. In a nonempty finite simple cubic graph of girth ten,
count all ten-cycles as faces. Suppose each edge is on one to three
faces and at each vertex some pair of incident edges occurs on no
face. Form $H$ by joining faces whose intersection is exactly a path
of three edges.

**If every component of $H$ has at most three vertices, the graph
contains a simple cycle of power-of-two length.** The proof allows
arbitrary mixtures of isolated faces, isolated pairs and three-face
paths, including multiple links between pieces. It combines a
written proof with twelve external checks.

Under the same coverage and turn hypotheses a failure would require
an isolated pair and two adjacent degree-two faces in $H$ in every
connected component of the original graph. For every selection
of faces there, $n+80\le24(U+E)$, where $n$ counts vertices, $U$
counts uncovered edges and $E$ sums excess multiplicity above two.
[Four-face paths with intersecting ends](research/boundary031/chains/four.md)
each require six distinct neighbors among isolated faces and
isolated pairs. None of those neighbors can serve two such paths.

Separately, [Lean](Erdos64/MarkSelection.lean) proves that a
$K_4$-free conflict graph on at least nine marks admits three
independent marks. For distinct marked edges of a simple $n$-cycle
with alternative paths of length $d+1$ whose interiors avoid the
cycle and are disjoint for nonconflicting marks, the three changes
give a simple cycle of length $n+3d$. This includes 40 to 64.
See the [verification record](verification/research031/README.md)
and [remaining cases](docs/CONTINUATION.md#after-three-face-paths).

## When three-edge intersections form a matching

[Packet 030](research/boundary030/README.md) proves the following
by a written argument with finite checks. Let $G$ be a nonempty
finite simple cubic graph of girth ten. Count all ten-cycles.
Suppose every edge is on one to three of them, and at each vertex
some pair of incident edges occurs on none of them.

**If each ten-cycle has at most one partner with which its
intersection is exactly a three-edge path, then $G$ has a simple
power-of-two cycle.** The graph of contacts may have parallel
links. The proof groups paired faces, controls the short circuits
created by grouping, then uses simultaneous detours to obtain a
simple cycle in the original graph.

Consequently any component avoiding dyadic cycles under the
coverage and turn hypotheses needs **both** an isolated pair and
a ten-cycle with two such partners. In that setting the
[global selection inequality](research/boundary030/selection/count.md)
gives $n+70\le24(U+E)$ for every selection of ten-cycles in a
component on $n$ vertices. Here $U$ counts uncovered edges and
$E$ sums multiplicity above two. [Examples](research/boundary030/selection/control.md)
show why selecting at most one face per pair can fail to give
minimum degree three on the selected faces.

Separately, [Lean](Erdos64/JoinResidues.lean) proves that
$n-1$ nonconsecutive internal joins of width coprime to $n$
suffice to reach every residue of the forced parity modulo $2n$
for freely switchable arcs with odd join widths. See the
[verification record](verification/research030/README.md) and
[remaining mixed case](docs/CONTINUATION.md#after-grouping-isolated-pairs).

## Isolated pairs and isolated double edges

[Packet 029](research/boundary029/README.md) treats a nonempty
finite simple cubic graph of girth ten. Count all ten-cycles.
Suppose they cover every edge and at each vertex some pair of
incident edges occurs in no ten-cycle. Call an edge **an isolated
double edge** if exactly two ten-cycles use it and exactly one
uses each of the four other edges incident at its ends.

**If there is no simple dyadic cycle, every component must have
an isolated double edge.** This has no multiplicity cap. If each
edge lies on at most three ten-cycles, every component must have
at least **ten** isolated double edges. It must also contain a
pair of ten-cycles meeting in exactly three edges, neither of
which has another such partner.

Consequently the dyadic conclusion holds if any of these necessary
conditions fails under the corresponding hypotheses. The proof
combines [balanced circuits](research/boundary029/long/README.md),
finite checks of simultaneous extensions and an
[uncapped counting argument](research/boundary029/exits/count.md).
[Lean](Erdos64/OddJoins.lean) separately verifies that six free
arc choices with arbitrary odd join widths attain every residue
modulo eight of the forced parity.

## Global selection and ten-cycles sharing a three-edge path

[Packet 028](research/boundary028/README.md) proves a new
restricted case. **In a nonempty finite simple cubic graph
of girth ten, if every edge lies on a ten-cycle and no two
ten-cycles meet in exactly a three-edge path, there is a simple
cycle of power-of-two length.** There is no multiplicity cap.
The proof handles four-edge overlaps by a periodic sequence of
detours and five-edge overlaps by working with whole theta
subgraphs, including thetas that share an edge.

For an arbitrary selection of ten-cycles let $U$ count uncovered
edges and $E$ sum the edge multiplicities in excess of two.
In a cubic graph of girth ten on $n$ vertices with no dyadic
cycle, [every selection satisfies](research/boundary028/pruning.md)
$n\le190U+152E$. Without repeated turns the bound is $n\le38U$.
[Examples](research/boundary028/incidence/control.md) show why
full edge coverage alone cannot guarantee a selection beating
these bounds, even when every edge is on at most three ten-cycles.

These results use written proofs and external checks.
[Lean](Erdos64/FaceSelection.lean) separately proves a pruning
theorem for general edge families and an explicit conditional
bound. The [verification record](verification/research028/README.md)
identifies the exact hypotheses and checks.

## Three shared edges per ten-cycle suffice

[Packet 027](research/boundary027/README.md) removes the
triangle-free restriction and allows two missing contacts per face.
In any simple graph take a finite nonempty family of simple
ten-cycles. Two intersecting members must meet in just one edge
and its endpoints, and each shared edge must have exactly two
members. **If each member shares at least three of five alternating
edges, and no other edges, the union contains a simple cycle of
power-of-two length.** Equivalently it suffices that a subfamily
meets these conditions. [Odd rings](research/boundary027/sharp.md)
show two shared edges can fail.

In particular, **any nonempty finite simple cubic graph of girth
ten admitting a selection of ten-cycles covering every edge once
or twice has a dyadic cycle.** The [proof](research/boundary027/rim/README.md)
derives the needed matching or forces a 16- or 32-cycle.
In a hypothetical failure, [every selection without a repeated
turn](research/boundary027/rim/count.md) leaves at least $n/148$
edges uncovered. A turn is a pair of incident edges.

The graph proof combines written arguments and exhaustive finite
checks. The [Lean module](Erdos64/DecagonSwitch.lean) proves
two arithmetic lemmas used in it. Minimum degree three in an
arbitrary graph does not guarantee any ten-cycle.

## A power-of-two cycle from ten-cycles sharing alternate edges

[Packet 026](research/boundary026/README.md) proves an unrestricted-order
result about a configuration in any simple graph. Take a finite
nonempty collection of ten-cycles. Assume intersecting cycles
meet in just one edge and its endpoints. On each cycle exactly
five edges are shared, alternating with the other five, and every
shared edge belongs to exactly two selected cycles. **If the graph
of intersections is triangle-free, the original graph contains a
simple cycle of power-of-two length.**

The proof chooses a circuit by parity, fixes the length modulo
eight, and counts how many shared edges can simultaneously be
replaced by disjoint nine-edge paths. The triangle-free case uses
written proofs and finite integer checks. There is also a direct
proof when the intersection graph has girth at least five.
Minimum degree three alone has not been shown to force this
configuration.

## A neighborhood of ten-cycles cannot sustain equality

[Packet 025](research/boundary025/README.md) treats finite simple
cubic graphs of girth ten avoiding 16- and 32-cycles. Count a turn
as missing if no ten-cycle uses that pair of incident edges. Every
ten-cycle is within **two steps** of one with at least **five**
missing turns centered on it, where one step moves between
intersecting ten-cycles. The [extension check](research/boundary025/census/README.md)
finds a forced third edge that contradicts equality in all 66
remaining cases. The new [integer certificate](research/boundary025/charge/README.md)
gives **$46U\ge15n$** for $U$ missing turns on $n$ vertices.
Both results are computer-assisted and have no order cutoff.

The [Lean theorem](ExitChallenge.lean) `Erdos64.joint_exit`
removes the girth restriction from the all-pairs test. Given
minimum degree at least three, absence of a dyadic cycle and the
one-deficit bound on smaller orders, every distinct pair has two
simple paths of power-of-two lengths differing at **both** ends.
One length may be two. The [control family](research/boundary025/control/README.md)
shows that local repairs can all succeed at arbitrarily large
powers when degree-two vertices are allowed.

## At least four missing turns on each ten-cycle

[Packet 024](research/boundary024/README.md) proves a stronger
computer-assisted bound at girth ten. In a finite simple cubic
graph of order $n$ without 16- or 32-cycles, let $U$ count the
unordered pairs of incident edges on no ten-cycle. Assuming girth
ten, every ten-cycle contains the centers of at least four such
turns. An [integer certificate](research/boundary024/charge/README.md)
then gives **$2861U\ge729n$**, so $U>n/4$.

The [52-vertex example](research/boundary024/density/README.md)
admits both required path lengths at every missing turn while
avoiding every dyadic cycle. It has 34 vertices of degree two.
A [cubic extension](research/boundary024/exits/README.md) of girth
ten avoiding 16, 32 and 64 needs at least **1,666 vertices**.
The [surgery](research/boundary024/surgery/README.md) also forces
simultaneous conditions on the four neighbors outside an edge in
a cubic one-deficit minimum.

[Forced overlap in Lean](FanChallenge.lean) verifies the
shortest-cycle argument for all integers $0<s<P$ at girth $P+s$
when there is no $2P$-cycle. The counting results above use
separate written proofs and external checks.

## A positive fraction of turns must be missing at girth ten

[Packet 023](research/boundary023/README.md) removes the bipartite
hypothesis at girth ten. In any finite simple cubic graph on $n$
vertices of girth ten with neither a 16-cycle nor a 32-cycle, **at
least $n/21$ unordered pairs of incident edges lie on no ten-cycle**.
The proof counts how often the same pair can occur. At most five
ten-cycles can use it, and a missing pair restricts which other
pairs can occur together. The order is unrestricted.

More generally, let $P\ge8$ be a power of two. In a cubic graph of
girth $P+2$ avoiding $2P$- and $4P$-cycles, assign nonnegative weights
to the shortest cycles. If every turn has positive total weight, at
some vertex one turn has more than three times the weight of another.
These are written proofs using the five-edge calculation of packet 022.

## What the 58 missing degrees force

[Packet 021](research/boundary021/README.md) proves a computer-assisted
bound for **any** finite simple graph of minimum degree at least three
containing the 92-vertex, 17-link configuration, including either
placement of the two leaves. If the graph avoids cycles of lengths
4, 8, 16, 32, 64 and 128, **it has at least 355 vertices**.
[Two Lean theorems](BarrierChallenge.lean) prove when outgoing walks
cannot meet and how many vertices disjoint outgoing paths require.
The counts for this particular subgraph use external certificates.

For disjoint pentagons with a simple graph of two-edge links, disjoint
link interiors off the blocks and exactly four occupied positions per
block, pair the positions $12,34$ after the missing position. Each
occupied position carries one link. A [dyadic cycle is forced](research/boundary021/surround/ALL.md)
at arbitrary orders if no paired circuit visits two blocks in
alternating order $x,y,x,y$. In a failure, any repeated 17-link
circuit must [meet another circuit](research/boundary021/returns/README.md)
with at least **244 links and 23 repeated blocks** on that same circuit.

## Shortest cycles without a pentagon partition

[Packet 022](research/boundary022/README.md) gives written proofs for
cubic graphs with specified shortest-cycle coverage. For a power of
two $P\ge4$, girth $P+1$ and every edge on a shortest cycle force
a simple $2P$-cycle. For $P\ge8$, a cubic bipartite graph of girth
$P+2$ in which every pair of incident edges lies on a shortest cycle
has a simple $2P$- or $4P$-cycle. Neither theorem has an order bound.
The [continuation argument](research/boundary022/general/README.md)
also restricts shortest cycles at arbitrary degrees.

## Parallel links and missing contacts

[Packet 020](research/boundary020/README.md) removes the restriction
on parallel two-edge links between pentagons. In the
[shared-neighbor theorem](research/boundary020/HUBS.md), choose an
outside neighbor at every position on disjoint pentagons, except
possibly on one pentagon. There must be at least one assignment and
every chosen neighbor must serve at least two different pentagons.
Then the original graph has a simple dyadic cycle. Outside degrees
are unrestricted.

[Many positions may be missing](research/boundary020/missing/README.md)
under explicit spacing or girth conditions. A separate
[switching argument](research/boundary020/four/README.md)
allows one missing position on **every** pentagon for a simple
graph of two-edge links with disjoint interiors when each prescribed
circuit visits distinct pentagons. Different circuits may meet repeatedly.
[The conclusion also holds](research/boundary020/four/WORDS.md)
with self-repetitions if every circuit has at most 16 links.
[Two Lean theorems](TurnChallenge.lean) verify the exact arithmetic
and simple-cycle lift for a given ring. The arguments producing the
rings are written proofs, with finite checks for the switching theorem.
An arbitrary minimum counterexample need not have a pentagon system.

## Contacts and short cycle blocks

[Four exterior path theorems in Lean](ContactChallenge.lean) compare
one or two replacement vertices, including overlapping contact sets.
For a triangle with cubic corners in a hypothetical minimum with
total degree deficit at most one, [the application](research/boundary019/high/LOCAL.md)
forces paths of length $2^k-2$ for at least two exterior pairs,
and all three pairs with no ambient deficit. The powers may differ.

[Packet 019](research/boundary019/README.md) also gives a written
proof for [ordinary pentagons](research/boundary019/plain/README.md)
linked by two-edge paths with disjoint interiors off the pentagons.
Use at most one link per pair and one per position, with at least
one link and all positions covered except possibly on one block.
[Three cycles](research/boundary019/plain/TURNS.md) make simultaneous
failure impossible. Separately, for pentagons **after triangle
contraction**, [three simultaneous selection bounds](research/boundary019/many/POLY.md)
force a linear exterior even with unrestricted degrees.
[The larger block argument](research/boundary019/many/SCALES.md)
has no upper scale limit but needs restrictions on the contacts.
None of these hypotheses is known to hold throughout a minimum.

## Disjoint paths between different cycles

[Packet 017](research/boundary017/README.md) gives a simultaneous
choice of linearly many disjoint paths of **one common power-of-two
length joining different cycles** in a hypothetical minimum of total
degree deficit at most one. The argument works with unbounded degrees
by allowing some short cycles to change while preserving the maximum
number packed. Without a cutoff, the length is 1, 2, 4 or 8.
The [explicit version](research/boundary017/FINITE_LINKS.md) applies
also to graphs of maximum degree four with the same deficit bound
and no 4-, 8- or 16-cycle, without any minimality hypothesis.

[Packet 018](research/boundary018/README.md) gives a direct edge
and a disjoint return at each original optimized block separately.
For a triangle in a cubic minimum all three pairs of outside
contacts must admit paths whose lengths plus two are powers of
two. A checked example shows why these path lengths alone do
not settle the question when the exterior degree bound is lost.

The [finite result](research/boundary017/cuts/README.md) forces
a 4-, 8- or 16-cycle through order 24 with total deficit at most two
and through order 25 with deficit at most one. These are written
and computer-assisted proofs. The [remaining step](docs/CONTINUATION.md#continuation-after-simultaneous-replacements)
is to force compatible choices around a ring with power-of-two
total length.

## What forces the graph to provide the paths?

[Weighted descent in Lean](DescentChallenge.lean) turns compatible
shortenings of a simple cycle of length $mM$, with $M=2^s$, into a
simple cycle of length $qM$ for $0<q<m$. Each saving $d_i>0$
contributes a power of two dividing it. It suffices that the sum
of weights reach $M$. When $m=3$ this gives a dyadic cycle.
The [signed version](Erdos64/SignedDetours.lean) also permits
lengthening some paths, with different hypotheses.

**A graph supplying the input.** If every vertex of a $3M$-cycle
has a chord of span two through nine or one more than a power of
two, the graph contains a simple dyadic cycle. In particular, for
a Hamilton cycle of this length, minimum degree three suffices
when all chord spans belong to the list. The
[written proof](research/boundary012/FORCING.md) uses
[certified short paths](research/boundary012/contacts/README.md).
A run of 21 vertices with short chords on a cycle of order at
least 39 provides either a short dyadic cycle or paths with all
ten savings from zero through nine on the same segment. Longer
chords can overlap. There is also a
[sharp coverage bound](research/boundary012/CROSSING_LOG.md) for
chord arcs saving powers of two of at least four.

[Packet 012](research/boundary012/README.md) also proves a
[linked twelve-cycle theorem](research/boundary012/block/README.md).
It implies the dyadic conclusion for a nonempty graph of girth at
least twelve with a spanning twelve-cycle factor and total degree
deficit at most one. In a [minimum failure with deficit at most
two](research/boundary012/parity/MINIMUM.md), deleting any one
vertex or any two edges still leaves an odd cycle. This last
minimum is for a stronger problem.

The [current verification record](verification/research051/README.md)
covers 3,295 declarations in 133 proof modules and 40 independent
comparisons. It also records the separate graph computations.
The [remaining problem](docs/CONTINUATION.md#continuation-after-weighted-descent)
is to force compatible choices or another contradiction even
when each minimum-odd-part cycle has vertices with other contacts.

## How far can the odd part fall?

[Packet 011](research/boundary011/README.md) studies how to change a
cycle while preserving simplicity. Uniformly multiplying all edge
lengths by a power of two leaves the odd part unchanged. A
[checked cubic graph](research/boundary011/PARITY.md#a-concrete-stop-for-uniform-compression)
on 20 vertices admits no further such reduction with total degree
deficit at most one. Its shortest cycle has length six, yet it has
21 eight-cycles. [Compatible detours](research/boundary011/DETOURS.md)
give a way to decrease the odd part by changing the cycle.

**In Lean**, [two route choices per region](RouteChallenge.lean)
force an actual simple dyadic cycle under a subset-sum condition
on the path lengths. [Parity selection](ParityChallenge.lean) gives
a different test using incidences between disjoint vertex sets.
The selection itself is unconditional under its size and column
hypotheses. The graph conclusion assumes the conjecture for all
smaller nonempty graphs with total degree deficit at most one and
requires at most three incidences in each row. Both approaches
give the exact terminal path when the root deletion has no dyadic cycle.

**Written results.** In a [minimum failure](docs/TERMINAL_SELECTION.md)
with total deficit at most one, deleting a single edge cannot make
the graph bipartite, even with vertices of high degree. A cubic
minimum would require at least four deletions. The
[incidence proof](research/boundary011/POLYNOMIAL.md) uses a
polynomial count at equality and a further three-color argument.
[Hexagon factors at girth six](research/boundary011/reroute/HIGH.md)
force a dyadic cycle for deficit at most one without any minimum
assumption. [Linked twelve-cycles](research/boundary011/THREE_BLOCKS.md)
give another sufficient condition. [Uniform reduction](research/boundary011/ODD_PART.md)
bounds the least odd part in general. See the
[prior large-girth report](research/boundary011/README.md#relation-to-the-large-girth-report)
for a stronger reported bound.

## Forcing cycles and terminal paths

**Lean theorem.** Every finite nonempty simple graph with a partition
into pentagons and total degree deficit $\sum_v (3-d(v))_+\le1$ contains
a simple cycle of length $2^k$ for some $k\ge2$. Degrees are unbounded.
If deleting $r$ leaves no such cycle, two distinct neighbors of $r$
are joined in the deletion by a simple path of length $2^k-2$.
[The proof](Erdos64/PentagonCover.lean) requires no smaller-order
assumption. Even a [linked collection](research/boundary010/periodic/BUNDLES.md)
of pentagons can suffice without covering the whole graph.

**When no partition is given.** A [written decomposition theorem](research/boundary010/heptagon/ANCHORS.md)
forces every hypothetical counterexample to have a spanning set of
disjoint cycles with trees attached. The cycles have lengths
$O((\log\log n)^2)$ and [mean attachment depth](research/boundary011/DENSITY.md)
has an absolute bound.
At maximum degree three, for sufficiently large orders a constant
fraction of the cycle vertices can be paired by disjoint paths of
length $O(\log\log\log n)$. Forcing a dyadic sum of actual lengths
remains open.

The [written extraction theorem](research/boundary010/heptagon/EXTRACTION.md)
builds the required cycles and links from an upper bound on the edges
of small induced subgraphs. It allows sparse cuts, arbitrary degrees
and no prescribed girth. In particular a sufficiently large
counterexample in the cubic terminal case requires disjoint regions
of polylogarithmic size with excess edges, covering
$\Omega(n/\log\log n)$ vertices. Its numerical constants are large.

[Packet 010](research/boundary010/README.md) also gives written proofs
for cubic graphs with every vertex on a pentagon, and cubic graphs
of girth at least six with every edge on a hexagon. The
[matching argument](research/boundary010/patch/MATCHINGS.md) gives one
choice against all single-path witnesses under a port-pair bound.
Several disjoint paths can still witness the same repair.

## When minimality forces the missing terminal path

Let $B$ have total degree deficit at most one, and suppose every
smaller nonempty graph with that bound contains a dyadic cycle.
If $B-r$ is dyadic-free, the [new Lean theorem](Erdos64/TriangleReduction.lean)
forces a simple path of length $2^k-2$ between two distinct neighbors
of $r$ in $B-r$ under the following local condition.

Partition $B$ into singletons and triangles with at least one triangle.
Mark each vertex with neighbors in at least two different classes other
than its own. No edge between classes may join two marked vertices.
The [proof](research/boundary009/README.md) doubles a cycle of the smaller
quotient and then opens it at $r$. It allows arbitrarily high degrees.

This rules out a triangle partition covering every vertex of a minimum
failure. A [written extension](research/boundary009/CLUSTERS.md) allows
overlapping triangles when every vertex lies on a triangle and distinct
high vertices are at distance at least four. In the cubic case a
[separate written argument](research/boundary009/global/README.md)
requires at least seven vertices outside triangles.
The triangle-free case remains open.

See the [earlier transfer checks](verification/research010/README.md).

## One selection against all witnesses

[Packet 008](research/boundary008/README.md) gives a new test in both
terminal cases, including arbitrarily high degrees in the two-terminal
case. At most two fixed edges suffice to force cycle witnesses for
**every** admissible extension in a hypothetical minimum. In the
blocked case one further vertex is deleted first.

The [joint condition](Erdos64/TerminalCapture.lean) uses the alternating
sum over subsets. After a maximal extension with no new witness, each
remaining nonempty pool must admit **one choice** at which new witnesses
collectively contain both ends of every edge in that pool. If the
condition fails, one matching defeats every witness simultaneously.
At a matching cut [even witnesses must survive](Erdos64/EvenDeletion.lean)
even after any deletion of nonmatching edges that leaves the quotient
with total degree deficit at most one.

The [written proof and controls](research/boundary008/README.md) separate
these conditions from rank and layer counts. The degree pattern alone
still allows all matchings to be blocked. The open step is to combine
coverage with the exclusion of all $2^k-2$ terminal paths.
See [the continuation record](docs/CONTINUATION.md#continuation-after-residual-selection)
and [the residual verification archive](verification/research009/README.md).

## Paths, small cuts and three-vertex connectivity

The [path results](Erdos64/PathInvariants.lean) constrain all
witnesses for one matching at the same time. At a two-edge matching
cut, let $S$ be the sums of simple terminal path lengths on the two
sides. In a globally smallest counterexample some $s$ is a power
of two, some $s+1$ is a power of two, and **no** $s+2$ is a power
of two, taking powers at least four. Across all scales at most two
ordered length pairs per pair of consecutive intervals can witness
the full cut. The [three-edge test](research/boundary007/cuts/THREE.md)
is a written proof covering every nonempty selection.

The [exact terminal formulation](docs/TERMINAL_SELECTION.md) shows
that two path problems together are equivalent to Erdős 64. In a
connected dyadic-free graph, require a path of length $2^k-2$, $k\ge2$,
between two degree-two terminals. The two cases are exactly two terminals
with all other degrees at least three, and exactly three terminals with
all other degrees three. The proof includes a matching test that removes
all path witnesses when sufficiently many terminal edges are selected.

There is a sufficient route through **3-vertex-connected graphs**
with arbitrary degrees above three. Every ordinary counterexample
would contain a subgraph $H$ with two degree-two terminals $x,y$.
The [deficit argument](research/boundary007/rooted/README.md) chooses
$H$ so that [adding their edge](Erdos64/SeparatorPair.lean) gives a
3-vertex-connected graph in which **every dyadic cycle uses that edge**.
It remains to prove a cycle can avoid the prescribed edge, or find a
different contradiction. The new edge can create dyadic cycles.

A [computer-assisted theorem](research/boundary007/finite/README.md)
covers simple bipartite graphs on 2 through 88 vertices of maximum
degree three or less with total degree deficit at most three. Each has
a simple cycle of length 4, 8 or 16. A separate spectral proof treats
the no-six-cycle case through 234 with minimum degree two, at most
three degree-two vertices and no upper degree bound.

The [earlier verification record](verification/research008/README.md) covers
**1,713 declarations in 58 proof modules** and four independent
comparisons with three kernels. See [packet 007](research/boundary007/README.md)
for the written proofs, counterexamples to intermediate claims and
certificate coverage, and [the next target](docs/CONTINUATION.md#continuation-after-the-path-and-separator-results).

## General contraction results, 12 December 2026

[The Lean theorem](Erdos64/Contraction.lean) establishes five necessary
conditions on a **globally smallest counterexample**, allowing arbitrary
degrees above three. The [proof guide](docs/CONTRACTION.md) gives the
argument. For every nonempty matching of edges outside triangles there
must be a simple cycle meeting it in exactly the positive difference
between its length and its lower power of two.

With $d$ vertex-disjoint matching cuts, the graph must supply $d$
**different even-cycle rows**, one for each number of selected cuts.
A row consists of the gap and all the cut intersection counts. A
[shortage on any collection of sizes](Erdos64/SimultaneousCuts.lean)
gives one matching that defeats every witness. Establishing a shortage
or another contradiction for all minimal counterexamples is open.

[Packet 006](research/boundary006/README.md) includes a packing
theorem, two-terminal restrictions and [examples](research/boundary006/matching/README.md)
showing why any fixed finite cutoff can fail. A separate
[computer-assisted proof](research/boundary006/density/README.md)
gives $n-3h\ge10$ for a counterexample minimal by order and then size
with $h\ge11$ vertices of degree at least four. The published
order bound through 40 extends this inequality to all $h$.

[Earlier verification](verification/research007/README.md) passed for **1,492
declarations across 47 proof modules**, including private declarations.
The three sandboxed comparisons cover the abelian theorem, the affine
theorem and the contraction invariants. The only permitted axioms are
`propext`, `Classical.choice` and `Quot.sound`. See
[continuation](docs/CONTINUATION.md) for the unresolved selection problem.

## Finite fields and graph covers

**Every reversible K₄ cover with affine monodromy over any finite field
has a simple cycle of length 4, 8 or 16.** This is a new Lean proof of the
[packet 004 argument](research/boundary004/covers/AFFINE_ALL_FIELDS_PROOF.txt).
The [proof notes](docs/AFFINE.md) explain the square multipliers, the
five reflection collisions, the choice of start and all small-field
witnesses. [The Lean theorem](Erdos64/AffineCover.lean) permits extension
fields, disconnected covers and arbitrary initial labels. It needs no
commutativity, classification or finite graph bound. The actual cycle is
in the original graph and satisfies Mathlib's `Walk.IsCycle`.

The [subdivision transfer](Erdos64/AffineSubdivision.lean) gives lengths
16, 32 or 64 on recorded bases 1, 2 and 3 when the selected contracted
labels have affine monodromy. The [connected prime-degree corollary](Erdos64/PrimeCover.lean)
requires only solvability of monodromy. Its transitive-group input is
[proved in Lean](Erdos64/SolvablePrime.lean).

| Further result | Evidence |
|---|---|
| Simple C4, C8 or C16 when even words in the normalized non-star maps commute, when a moving squared generator is central, or in a connected action with commuting derangements | [Lean proofs and precise hypotheses](docs/EXTENSIONS.md) |
| Exact cycle period in any finite permutation cover, with dyadic lifting and a minimal-counterexample exclusion | [Lean](Erdos64/DyadicLift.lean) |
| All three normalized generators involutive, with no product restriction and no fixed bound on the dyadic length | [Written proof](docs/INVOLUTIONS.md) with [local lemmas in Lean](Erdos64/InvolutionCover.lean) |
| Solvable connected covers of power-of-two degree and transfer through suitable blocks | [Written group argument](docs/TWO_GROUPS.md) |
| Arbitrary K₄ covers through **16 sheets** have C4, C8 or C16. Through **20 sheets** the list includes C32. This settles all 13-sheet monodromies. | [Computer-assisted proof](research/boundary005/thirteen/README.md) |
| All nonempty simple cubic bipartite graphs through **128 vertices** have C4, C8 or C16. Both branches at 72 are covered. | [Computer-assisted proof](research/boundary005/bipartite/README.md) without cage classifications |
| Minimum degree at least three and girth at least nine force C16 through order 129, or 258 for bipartite graphs | [Written spectral proof](research/boundary005/bipartite/SPECTRUM.md) |
| A counterexample minimal by order and then edge count, with h vertices of degree above three, has cutwidth at most 4(n−3h)+1 | [Written proof and separate finite refinements](research/boundary005/general/README.md) |

The new finite results give a dyadic cycle on **all four** recorded
24-vertex bases through 20 sheets and on the theta base alone through
64 sheets. The K₄ witnesses expand by four, and the theta witnesses by
eight, with parallel theta paths already giving a C16. These numerical
extensions are computer-assisted. The earlier bounded Lean implications
still take `CubicBound48` explicitly.

The [earlier verification record](verification/research006/README.md)
documents that checkpoint. The [literature notes](docs/CONTINUATION.md)
include the external cubic bipartite result through 162 allowing C32.
No priority claim is made.

## Earlier Lean theorem on all finite abelian covers of K₄

**Every positive-sheet permutation cover of `K₄` with abelian monodromy
contains a simple cycle of length 4, 8, or 16.** The cover may be disconnected,
and its original edge labels need not commute. Monodromy is the subgroup
generated after normalization along the star rooted at color zero.

The main declaration is
[`Erdos64.K4Cover.exists_short_cycle_of_abelian`](Erdos64/AbelianCover.lean).
Its conclusion is Mathlib's actual `SimpleGraph.Walk.IsCycle`. Its only
substantive hypotheses are a positive sheet count, inverse-compatible edge
permutations, and commutativity of the generated monodromy subgroup.
**It has no `CubicBound48`, search, or classification hypothesis.**

The proof has three parts:

1. [Explicit translations](Erdos64/Translation.lean): short cycle words and all
   collision cases over an arbitrary additive commutative group. This lemma
   does not require the group to be finite.
2. [Star gauge and orbit quotient](Erdos64/AbelianGauge.lean): normalize the
   labels and construct an injective orbit map from the quotient by a sheet
   stabilizer.
3. [Cover transfer](Erdos64/AbelianCover.lean): embed the translation cycle into
   the original cover and preserve simplicity and exact length.

[Uniform subdivisions](Erdos64/AbelianSubdivision.lean) transfer the result to
cycles of lengths `4L`, `8L`, or `16L`. For the three recorded length-four `K₄`
subdivisions, every positive-sheet ambient cover with abelian **induced**
monodromy contains a simple cycle of length **16, 32, or 64**.

The earlier combined Lean build and dependency audit checked **740 declarations** across
the 18 owned mathematical proof modules. Their only axiom dependencies are
`propext`, `Classical.choice`, and `Quot.sound`. Exact source hashes and logs
are recorded in [the release verification](verification/release005/result.json).
Hosted checks are recorded in the repository's Actions history. Historical
priority and external peer review are not asserted.

**Hosted verification passed** for commit
[`6f1caf9a55637e175c66ab4a9fcdcd1e025ca14e`](https://github.com/Bropdrop/erdos64-lean/commit/6f1caf9a55637e175c66ab4a9fcdcd1e025ca14e).
The [successful run](https://github.com/Bropdrop/erdos64-lean/actions/runs/46481178857)
rebuilt the project, audited all 740 declarations, replayed the finite
certificates, and completed the sandboxed independent-statement comparison.
**Lean's default kernel, NanoDa, and con-ron accepted the solution.** The exact
hosted [records and original artifact](verification/hosted-6f1caf9/RECORD.json)
are preserved separately from earlier local checks.

## Historical packet 004 and the earlier Lean release

| Result | Status in this repository |
| --- | --- |
| Abelian `K₄` covers and the stated subdivision consequences | Complete Lean proofs; no external finite-bound assumption. |
| Structural cover lifting and smaller-counterexample reduction | Complete earlier Lean proofs, adapted to the current module format. |
| Exclusion through twelve sheets over the four census bases | Lean implication with the explicit published-bound hypothesis `CubicBound48`. |
| One-dimensional affine covers over finite fields | Written proof and exact checks in packet 004, now separately formalized above. |
| Cubic bipartite graphs through 70 vertices | Computer-assisted proof using search certificates and external cage theorems; not yet formalized here. |
| Partial `H₇`/`H₁₅` replacement criteria | Written proofs and finite checks; the global argument uses Edmonds' theorem. |

The historical `004` packet is preserved unchanged and is not retrospectively
relabeled as Lean-checked. Both cover formalizations are maintained separately from the original evidence.

## Reproduce the Lean verification

Install the exact release in `lean-toolchain`, then run:

```sh
python3 scripts/verify_lean.py --fetch-cache
python3 scripts/verify_comparator.py
python3 scripts/verify_comparator.py --target affine
python3 scripts/verify_comparator.py --target contraction
python3 scripts/verify_comparator.py --target paths
python3 scripts/verify_comparator.py --target residual
python3 scripts/verify_comparator.py --target transfer
python3 scripts/verify_comparator.py --target pentagon
python3 scripts/verify_comparator.py --target route
python3 scripts/verify_comparator.py --target parity
python3 scripts/verify_comparator.py --target descent
python3 scripts/verify_comparator.py --target contact
python3 scripts/verify_comparator.py --target turn
python3 scripts/verify_comparator.py --target barrier
python3 scripts/verify_comparator.py --target fan
python3 scripts/verify_comparator.py --target exit
python3 scripts/verify_comparator.py --target switch
python3 scripts/verify_comparator.py --target selection
python3 scripts/verify_comparator.py --target joins
python3 scripts/verify_comparator.py --target residues
python3 scripts/verify_comparator.py --target marks
python3 scripts/verify_comparator.py --target return
python3 scripts/verify_comparator.py --target identity
python3 scripts/verify_comparator.py --target series
python3 scripts/verify_comparator.py --target spacing
python3 scripts/verify_comparator.py --target sumset
python3 scripts/verify_comparator.py --target chain
python3 scripts/verify_comparator.py --target bridge
python3 scripts/verify_comparator.py --target crossing
python3 scripts/verify_comparator.py --target collapse
python3 scripts/verify_comparator.py --target placement
python3 scripts/verify_comparator.py --target boundary
python3 scripts/verify_comparator.py --target cap
python3 scripts/verify_comparator.py --target block
python3 scripts/verify_comparator.py --target passage
python3 scripts/verify_comparator.py --target circuit
python3 scripts/verify_comparator.py --target exterior
python3 scripts/verify_comparator.py --target shifted
python3 scripts/verify_comparator.py --target minor
python3 scripts/verify_comparator.py --target terminal
python3 scripts/verify_comparator.py --target links
```

For Linux x86-64, `scripts/bootstrap_lean.py` can install the pinned release.
It verifies the archive against the SHA-256 digest published with the official
Lean release. Add the printed `bin_directory` to your executable search path.
The verification script downloads the required pinned Mathlib cache, builds
the active project, and audits its declarations for nonstandard axioms.
Its report and logs are written to `verification/current/`.

The last 40 commands run Lean's sandboxed comparator with the release's bundled
NanoDa and con-ron kernels. On Linux it requires `bubblewrap` and a host that
supports its namespace isolation. A sandbox setup failure is reported as a
failed check, never converted to a proof-checking success.

An axiom audit does not remove explicit theorem hypotheses. Review the printed
theorem signatures as well as the dependency list.

The audit imports all owned proof modules with their private declarations and
rejects every axiom outside the three standard foundations. A clean build and
the audit are separate from the mathematical review of what a theorem states.

`Challenge.lean` is an independent statement for the submission comparator.
Its single intentional `sorry` marks the problem to be solved; the actual
proof modules and `Solution.lean` do not import it. The analogous pair for the field theorem is
`AffineChallenge.lean` and `AffineSolution.lean`. The third pair is
`ContractionChallenge.lean` and `ContractionSolution.lean`.
The fourth pair is `PathChallenge.lean` and `PathSolution.lean`, covering
both path invariants and terminal completion. The fifth pair is
`ResidualChallenge.lean` and `ResidualSolution.lean`, covering five
selection and deletion results. The sixth pair, `TransferChallenge.lean`
and `TransferSolution.lean`, covers exact doubling, triangle reduction
and terminal paths. The seventh pair, `PentagonChallenge.lean` and
`PentagonSolution.lean`, covers the linked collection, spanning partition
and terminal path. The eighth pair, `RouteChallenge.lean` and
`RouteSolution.lean`, covers the exact cycle length and two route choices.
The ninth pair, `ParityChallenge.lean` and `ParitySolution.lean`, covers
the incidence selection and its application using smaller-order minimality.
The tenth pair, `DescentChallenge.lean` and `DescentSolution.lean`,
covers the nine weighted selection and simple cycle theorems.
The eleventh pair, `ContactChallenge.lean` and `ContactSolution.lean`,
covers both replacements and the two triangle contact theorems.
The twelfth pair, `TurnChallenge.lean` and `TurnSolution.lean`,
covers turn counts and the simple-cycle lift on marked pentagons.
The thirteenth pair, `BarrierChallenge.lean` and `BarrierSolution.lean`,
covers exterior walk separation and path packing.
The fourteenth pair, `FanChallenge.lean` and `FanSolution.lean`,
covers forced continuation on two overlapping shortest-cycle segments.
The fifteenth pair, `ExitChallenge.lean` and `ExitSolution.lean`,
covers joint endpoint choices in a one-deficit minimum.
The sixteenth pair, `SwitchChallenge.lean` and `SwitchSolution.lean`,
covers the four- and eight-face arithmetic and the concrete arc definition.
The seventeenth pair, `SelectionChallenge.lean` and `SelectionSolution.lean`,
covers simultaneous pruning, the conditional obstruction and the
three definitions of gaps, excess and unique turns.
The eighteenth pair, `JoinsChallenge.lean` and `JoinsSolution.lean`,
covers six free arc choices and the definition of an odd-width join.
The nineteenth pair, `ResiduesChallenge.lean` and `ResiduesSolution.lean`,
covers residue growth modulo $2n$, the join and the total length.
The twentieth pair, `MarksChallenge.lean` and `MarksSolution.lean`,
covers independent triples and the simultaneous replacement of
three edges of a simple cycle.
The twenty-first pair, `ReturnChallenge.lean` and `ReturnSolution.lean`,
covers two returns, the definition of a return and the 32-cycle criterion.
The twenty-second pair, `IdentityChallenge.lean` and `IdentitySolution.lean`,
covers the four simple terminal paths and the weighted identity.
The twenty-third and twenty-fourth pairs, named Series and Spacing,
cover series of simple paths, Fibonacci spacing and the two
corresponding cycle criteria.
The twenty-fifth pair, `SumsetChallenge.lean` and `SumsetSolution.lean`,
covers growth of finite sums and consecutive simple cycle lengths.
The twenty-sixth pair, `ChainChallenge.lean` and `ChainSolution.lean`,
covers dyadic hits and gaps in runs of even simple cycle lengths.
The twenty-seventh pair, `BridgeChallenge.lean` and `BridgeSolution.lean`,
covers simple returns, cycles and the three-contact length identity.
The twenty-eighth pair, `CrossingChallenge.lean` and `CrossingSolution.lean`,
covers the two complementary cycles, tree parities, the switching
criterion and the mixed-interval bound.
The twenty-ninth pair, `CollapseChallenge.lean` and `CollapseSolution.lean`,
covers the power-length path between contacts, including the cycle
predicate, deficit and smaller-order bound.
The thirtieth pair, `PlacementChallenge.lean` and `PlacementSolution.lean`,
covers the subset sums, simple cycle from selected passages and
automatic choice of a dyadic length.
The thirty-first pair, `BoundaryChallenge.lean` and `BoundarySolution.lean`,
covers common-power lifting, the deficit and edge bounds, and
the cycle predicate, deficit and smaller-order assumption.
The thirty-second pair, `CapChallenge.lean` and `CapSolution.lean`,
covers the two possible powers for the closing positions and
the graph application under the specified cycle hypotheses.
The thirty-third pair, `BlockChallenge.lean` and `BlockSolution.lean`,
covers exact connector sums and their graph application under
simple-cycle realization, including two parallel connectors.
The thirty-fourth pair, `PassageScaleChallenge.lean` and
`PassageScaleSolution.lean`, covers the exact passage selection
and its simple-cycle application for bounded gaps.
The thirty-fifth pair, `CircuitCostsChallenge.lean` and
`CircuitCostsSolution.lean`, covers four-piece interval attainment,
signed charge, conditional cycle implications and the classification
of triples, including the definitions of the intervals and charge.
The thirty-sixth pair, `ExteriorTestChallenge.lean` and
`ExteriorTestSolution.lean`, covers simultaneous exterior tests,
crossing simple cycles given a passage spectrum and the concrete
eight-vertex region, including six definitions.
The thirty-seventh pair, `ShiftedCyclesChallenge.lean` and
`ShiftedCyclesSolution.lean`, checks the recombination of two
simple cycles, the forced intersection, the balanced-length
conclusion and the common-path cases, including the definition
of a dyadic cycle.
The thirty-eighth pair, `MinorLengthsChallenge.lean` and
`MinorLengthsSolution.lean`, checks five theorems on lifting
minor routes with exact lengths, including the route predicate
and the definition of a dyadic cycle.
The thirty-ninth pair, `TerminalPackingChallenge.lean` and
`TerminalPackingSolution.lean`, checks the exact simple cycles,
disjoint path packing and component bound for even subcubic
selections, including three definitions.
The fortieth pair, `LinkPackingChallenge.lean` and
`LinkPackingSolution.lean`, checks seven theorems on exact path
lengths, simultaneous path lifts and the transfer of path
capacity to minors, including the definition of `pathCapacity`.
The proof audit excludes all 40 independent challenges.
No proof module imports them. The
comparator checks the selected statement and concrete definitions, with
no definition holes.

## Replay the preserved computational evidence

```sh
python3 evidence/verify_preservation.py
python3 -I research/boundary049/ports/verify_four.py
python3 -I research/boundary050/ports/verify.py
python3 -I research/boundary050/joins/check_four.py
python3 -I research/boundary051/tree/check_orders.py
python3 -I research/boundary051/cert/verify.py
python3 evidence/replay_boundary004.py
python3 evidence/replay_boundary005.py
python3 evidence/replay_boundary005.py --full
python3 evidence/replay_boundary006.py --rebuild
python3 evidence/replay_boundary007.py --full
python3 evidence/replay_boundary008.py
python3 evidence/replay_boundary010.py
python3 evidence/replay_boundary011.py
python3 evidence/replay_boundary012.py
python3 verification/research042/check_records.py
python3 evidence/replay_boundary017.py
python3 evidence/replay_boundary019.py
python3 evidence/replay_boundary020.py
python3 evidence/replay_boundary021.py
python3 research/boundary022/general/five.py
python3 research/boundary023/five.py
python3 evidence/replay_boundary024.py
python3 evidence/replay_boundary025.py
python3 evidence/replay_boundary026.py
python3 evidence/replay_boundary027.py
python3 evidence/replay_boundary028.py
python3 evidence/replay_boundary029.py
python3 evidence/replay_boundary030.py
python3 evidence/replay_boundary031.py
python3 evidence/replay_boundary032.py
python3 evidence/replay_boundary033.py
python3 evidence/replay_boundary034.py
python3 evidence/replay_boundary042.py
python3 evidence/replay_boundary045.py
python3 evidence/replay_boundary046.py
python3 evidence/replay_boundary047.py
```

Packet 004 runs ten checks in a disposable copy. Packet 005 checks the
stored certificates and regression cases by default. The full invocation
also regenerates and verifies larger streams through degree 20 and side
64, taking several minutes and temporary disk space. The two invocations
are alternatives. See the [verification notes](verification/research006/README.md)
for checkpoint options. Packet 006 regenerates the new matching and
density certificates and checks their bytes. Packet 007 checks the
path controls and generates and verifies both cap-44 proof streams.
Packet 008 checks two specific graphs and 77,824 small systems of equations.
Packet 010 reruns eight local and arithmetic checks for the written proofs.
Packet 011 reruns seven checks of trees, incidence counts and cycle choices.
Packet 012 regenerates 35 short-chord certificates and checks linked
twelve-cycle turns and binary line configurations.
Packet 021 rebuilds both exterior certificates and checks the paired
circuits and return lengths. The two `five.py` commands check the 25 symbolic
cycle lengths in packet 022 and the subcubic five-face example in packet 023.
Packet 024 verifies the ten-cycle census, the missing-turn weights
and the exterior-growth certificate.
Packet 025 rebuilds the four-miss census and its extension tests,
verifies the improved weight bound and checks star repairs,
the control family and paired returns.
Packet 026 checks the length residues and the number of
available detours in the alternating ten-cycle family.
Packet 027 checks small circuits, diamond exits, attainable lengths,
triple contacts and the selection count for girth ten.
Packet 028 verifies the new weights and checks four-edge overlaps,
rail thetas, short circuits, chain lengths and multiplicity controls.
Packet 029 verifies the contact placements, exterior partners, length
bounds, and the additional constraints on multiple intersections.
Packet 030 checks the grouped circuits, simultaneous detours,
chain restrictions and selection arguments.
Packet 031 checks three-face paths, the resulting groups and
circuits, overlapping links and four-face paths with intersecting ends.
Packet 032 checks chain separation, rings, parallel links, the
extended deletion test and the fixed-cutoff construction.
Packet 033 checks local exits, circuit lengths, triangles, squares,
ring cuts and interactions between doubled links.
Packet 034 checks binary incidence labels and reverse peeling histories.
Packet 045 checks the short arm and marked planar cases. Packet 046
checks both plane transfer tables, the rooted graph enumerations
and the exceptional terminal paths. For the latter use Python 3.10
or later and a C++17 compiler. Packet 047 requires C++20 for
its two width inductions and also checks the surface charges,
marked faces and concrete shore control.

## Research and provenance

- [Packet 005](research/boundary005/) contains the new coverage proofs, programs and certificate records.
- `research/boundary004/`: complete written proofs, graph data, C++/Python
  checkers, and compressed search certificates.
- `evidence/`: immutable earlier evidence and its provenance records.
- `THIRD_PARTY_NOTICES.md`: upstream code and mathematical source attribution.
- [AI-Discovery](https://github.com/Bropdrop/AI-Discovery): the broader research
  history, including the Rule 30 work that motivated exact path composition.

## Submission status

The independent `Challenge.lean`, proved `Solution.lean`, comparator
configuration, and `formalization.yaml` concern the specific abelian-cover
theorem. [Submission readiness](docs/PALOMAR_READINESS.md) records the exact
checks and remaining steps. A Palomar registration and an upstream Formal
Conjectures submission will be recorded only when they actually occur. The
main Erdős–Gyárfás conjecture remains open.

AI assistance and human review are described in the provenance records.
Internal reviews by separate AI agents do not constitute external human peer
review. Original project software is MIT-licensed; third-party material keeps
its original notices and licenses.
