# Continuation record, 14 December 2026

**Open here.** For every nonempty finite simple graph $G$ of minimum
degree at least three, does some vertex $v$ have a Mathlib walk from $v$
to $v$ satisfying `IsCycle` and having length $2^k$ for some natural
$k\ge2$? In this project the conclusion is `Erdos64.HasDyadicCycle G`.
There is no verified counterexample in this work.

## After sparse block routing

See [packet 051](../research/boundary051/README.md) and its
[verification](../verification/research051/README.md). Older
entries below record the situation at their own revisions.

**Local target.** For every finite simple 3-connected cubic $Q$
whose three-edge cuts all isolate a vertex, every set of $m$
sites with $b$ edges leaving and every assignment of the seven
regions, show that dyadic exclusion implies $m\le C(1+b)$ for
an absolute $C$. The all-singleton assignment remains open.
Even a proof of this asymptotic bound would still leave small
orders and the reduction from arbitrary minimum degree three.

[The oriented block calculation](../research/boundary051/sparse/LOCAL.md)
implies the following obstruction. Along any surviving sequence
with $m\to\infty$ and $b=o(m)$, the minimum $P_U$ over **all**
2-factors is $\Omega(m)$. Prove that some factor has $P_U=o(m)$
along a subsequence, or make the actual simultaneous turn cost
sublinear even when the rank deficits are large. A contraction
only transfers a path bound. All cycle lengths need their
actual internal passages.

**Concrete next test.** Every [repeated failing shore](../research/boundary049/packing/FAILURE.md)
now needs at least eight children beside its exterior. A minimum
failure of the enlarged rooted assertion has a selected forest
and unused direct outlets. [Every two-link connection](../research/boundary051/trail/TWO.md)
from the forest to an unused endpoint forces a leaf and three
tight six-cuts. Try decomposing along those cuts while passing
only the attainable boundary prescriptions. For longer direct
paths the same forced-path operation can lose more crossings
than the six-cut slack. It also leaves the case with no such path.
A degree-six root with arbitrary prescriptions already fails.
The former degree-five assertion missed the pendant-edge
example and now requires [root protection](../research/boundary051/sparse/ROOT.md).

**Another approach.** For cut-hitting factors a 4-connected
quotient suffices. A 3-connected quotient requires
[linearly many ordered separations](../research/boundary051/length/MIXED.md)
in a surviving sequence. One can prescribe all exits at many
shores for a factor hitting a laminar hierarchy. Prove a version
still hitting every crossing cut, or exploit the forced ordering
of the two remaining links after removing a split cycle.
Uniform edge probabilities on all crossing cuts are impossible
even on the pentagonal prism.

**General degrees.** In the [two-vertex formulation](../research/boundary051/general/README.md)
bound $d(z)$ for a 3-connected simple graph $J$ with nonadjacent
$z,t$ of disjoint neighborhoods, $d(t)=3$ or $4$, all other
vertices cubic and $J-\{z,t\}$ 2-connected. Here $J-t$ is
dyadic-free and every nonempty subgraph of it has total positive
degree deficit at least three. This would control the contacts
of a sparse high-degree set when the smaller deficit-two
reductions are ruled out. Dense high-degree sets and the
gap between deficit two and minimum degree three still require
arguments of their own.

## After simultaneous choices on a tree

The [new routing theorem](../research/boundary050/joins/BUNDLES.md)
allows arbitrary branching with a product bound on link
multiplicities. In primitive cubic carriers the [tree case
through degree three](../research/boundary050/joins/CHORDS.md)
also works with just four links and arbitrary internal chords.
These give new sufficient conditions for the local bound below.

**Precise open step.** Along any hypothetical dyadic-free sequence
of such carriers with $m\to\infty$ and $b=o(m)$, every spanning
2-factor requires linearly many components in every spanning forest
satisfying the product bound. Prove that one can instead choose
a factor and join a positive fraction of $m$ disjoint cycles by
$o(m)$ compatible trees or other disjoint simple paths. A proof
would contradict the path bound. Five links leaving a set do not
give five links to a single neighbor. A quotient with many single
links remains possible.

**Try next** to extend the feasible-pair induction from two to
three children at a node, or replace a full bundle with disjoint
paths through other cycles. The paths must be compatible with
every chosen excursion. The [sharp control](../research/boundary050/joins/FOUR.md)
shows why merely lowering five to four with no cut hypothesis is
false. The [Hamiltonian family](../research/boundary050/joins/CONTROL.md)
shows that a linear obstruction in both numerical tests below
at one fixed factor can coexist with compatible cyclic orders.


## After the four-edge factor

[Packet 050](../research/boundary050/README.md) starts at
`fec217f1fdba6d698dd9ed4b5d6b8a44862b2717`. The
[Lean comparison](../verification/research050/README.md) checks
the exact cycle and disjoint-path consequences of an even
subcubic selection. The [new local family](../research/boundary050/joins/SEVEN.md)
uses a published factor theorem and a written lifting proof.

**Exact open proposition.** A constant $C$ bounds $m$ by $C(1+b)$
whenever $U$ has $m$ sites and $b$ outgoing edges in a primitive
cubic carrier and the expansion on $U$ under any of the seven
assignments is dyadic-free. This includes all singletons.

**A sufficient next step.** Suppose $m\to\infty$, $b=o(m)$ in such
a sequence. Fix a spanning 2-factor crossing every four-edge cut.
Contract each cycle wholly inside $U$, and group the rest together
as one exceptional vertex if present. The quotient has all cuts
of size at least five and the exceptional degree is $o(m)$. Find
a choice of factor and connected spanning even subgraph $J$ for
which, uniformly over subsets $Y$ of nonexceptional vertices of
$J$-degree at least six,
$$
               c(J-Y)+e_J(Y)-|Y|=o(m)
               \quad\text{as an upper bound}.
$$
Here $c$ counts components, and $e_J(Y)$ counts links internal to
$Y$. [One forest of compatible turns](../research/boundary050/joins/TURNS.md)
would then produce $o(m)$ disjoint paths meeting linearly many
factor cycles, contradicting the path bound. Even a positive
fraction of retained vertices in sublinearly many components after
deleting all high-degree vertices of $J$ suffices.

The [two-tree obstruction](../research/boundary050/joins/EXCESS.md)
forces many cycles with at least seven links. The rank test charges
a heavy vertex for only one selected turn. Try using the **rest**
of the forced consecutive matching at the same vertex, or exchanging
the underlying factor subject to [the cut test](../research/boundary050/partial/MERGING.md#a-five-edge-connected-version-with-a-cut-test).
Three visits can genuinely fail for a fixed outside matching on
a [six-cycle](../research/boundary049/ports/ASSEMBLY.md#a-genuine-obstruction-to-the-local-claim).
Also, [saturating every mark](../research/boundary050/joins/ROOT.md)
can leave separate circuits. These facts preclude the immediate
connectivity inferences.

The alternative rooted terminal proof now needs at least seven
marks including the root by [the independent finite check](../research/boundary050/ports/FINITE.md).
With exactly six triples, focus on [two omitted direct incidences](../research/boundary050/hyper/SIX.md#two-omitted-direct-edges).
For the metric route it would suffice to contradict the
[forced diameter jumps](../research/boundary050/length/DIAMETER.md)
for just one connected exhaustion. Arbitrarily wide passage
intervals alone give no bound on their starting costs.

A uniform asymptotic bound still leaves small primitive cores,
the transfer through the other reductions, and graphs with degrees
above three. No general solution or counterexample has been verified.


## After the minor and routing tests

[Packet 049](../research/boundary049/README.md) starts at
`aff352e2348efa037596e024da8ad069f218bf22`. Its
[five compared Lean theorems](../verification/research049/README.md)
construct simple cycles in the original graph and account for
the contact edges exactly. The terminal, packing and limiting
arguments are written proofs.

**Local proposition still open.** Let $Q$ be finite, simple,
cubic and 3-connected with only trivial three-edge cuts. Take
any $U$ of $m$ sites and boundary $b$. Prove that dyadic
exclusion in its seven-region expansion implies $m\le C(1+b)$
for an absolute $C$. Even the all-singleton case remains open
at cyclic edge connectivity four. [The bound is proved](../research/boundary049/packing/README.md)
at cyclic edge connectivity at least five. The bound leaves
smaller orders and the noncubic branch of the [general
reduction](../research/boundary046/obstruction/README.md)
to be settled separately.

**The most direct remaining routing target.** In a 4-regular
hypergraph with pairs and triples, realize each triple by a
fresh degree-three center. Assume every cut separating two
or more original vertices on either side costs at least five
hyperedges and every nontrivial cut costs at least four.
Choose any original vertex $t$, two or four incident edges
and a pairing of the chosen edges. Find a closed trail through
all original vertices using exactly these incidences at $t$
with the specified turns. A proof for all orders would give
the local proposition by the [minimal obstruction reduction](../research/boundary049/packing/FAILURE.md).
The [degree-five proof](../research/boundary049/hyper/FIVE.md)
uses surplus in the sum of cut sizes which can vanish at
degree four. With at most four marks the [40 explicit trails](../research/boundary049/ports/FOUR.md)
finish the reduced cases. A failing abstract test alone gives
no counterexample. Any actual surviving sequence must repeat
a bounded failing shore with at least [six children](../research/boundary050/ports/FINITE.md) in linearly
many disjoint copies, even when we impose any fixed minimum
child size.

**A second route.** A typical limiting carrier has a unique
end of degree four and [ordered tripods on three rays](../research/boundary049/packing/JUMPS.md).
It would suffice to find a rail pair with infinitely many
bounded three-column intervals and jumps in its two gap and
closing arm lengths sublinear in the cumulative number of
those intervals. The [width-two ordering of layers](../research/boundary049/packing/LAYERS.md)
limits their topology but gives no such metric upper bound.
Uniform subdivision by three defeats a length inference from
the minor alone. The [fan argument](../research/boundary049/length/ALL.md)
breaks the residual modulus using actual contacts, but its
finite replacements can be arbitrarily long. The [six-exit
control](../research/boundary049/routing/CONTROL.md) also
prevents assuming universal routability of every larger piece.

## After local splitting

[Packet 048](../research/boundary048/README.md) starts at
`25dc6f436edc86315c73566aa027532c3e7dff81`. See the
[formal and external checks](../verification/research048/README.md).
The whole conjecture and the two-deficit strengthening remain open.

**Next local proposition.** In every finite simple 3-connected
cubic graph $Q$ with only trivial three-edge cuts, show that if the
expansion on $U$ is dyadic-free then $|U|\le C(1+b(U))$ with an
absolute $C$. Here $b(U)$ counts edges leaving $U$ in $Q$. Start
with all singletons and allow the [seven assignments](../research/boundary046/obstruction/README.md#seven-exact-regions)
for the full local version. Even the singleton case bounds the
order of surviving $Q-v$. It still leaves the orders below the
threshold and the other branches of the general problem.

**The two ways this can still fail.** Any violating sequence has
arbitrarily large [complete bipartite minors](../research/boundary048/topology/README.md),
linear Euler genus and [nested subregions](../research/boundary048/local/CORES.md)
that cannot be substantially covered by a small number of paths.
After a subsequence either the carriers have clique minors of
unbounded order or they exclude a fixed $K_t$. In the latter
case [the wall bound](../research/boundary048/topology/WALLS.md)
gives logarithmic treewidth when $b$ is bounded. More generally
[at scale $s$](../research/boundary048/topology/SCALES.md) one
gets many connected regions with only $O_t(\log^2 s)$ exits.
The [binary routing theorem](../research/boundary048/four/NESTED.md)
treats two children and four exits. The next routing question
is whether many branches or more exits force substantial path
coverage or independent variable passages around a single cycle.
In the unbounded-minor case the [recurring connections](../research/boundary048/topology/RAYS.md#a-version-without-excluding-any-minor)
must contain triangles. Exploit those three actual routes while
tracking their lengths. A minor model alone can stretch every edge.

**Failed shortcuts.** A deep planar disk can grow rapidly toward
its boundary. The wall proof uses the resulting exponential cost
and retains a logarithm. Distinct paths may land on one subdivided
grid edge. [Pair them before contraction](../research/boundary048/topology/CHAIN.md).
For two cycles, [Lean proves](../ShiftedCyclesChallenge.lean) the
precise shift balance and the extra-intersection alternative.
An additional meeting away from the removed arcs invalidates the
simple concatenation. The [simultaneous selection bounds](../research/boundary048/shift/SCALES.md)
do not prohibit all such meetings.

**Arbitrary degrees.** The [bounded reduction](../research/boundary048/local/REDUCTION.md)
uses global minimality over total deficit at most two. In this
minimum each edge is missed at an endpoint by a cycle of length
$P+2r$, $1\le r\le4$, and $r\le2$ for primitive completion.
A proper region of deficit $d\ge3$ and order above $4d-9$
has [a cycle with $1\le r\le2(d-2)$](../research/boundary048/shift/FOLD.md).
These powers $P$ need not agree. Without the stronger minimality
there remain [repeated pairs at high-degree vertices](../research/boundary048/parallel/README.md#what-survives-if-there-is-no-small-counterexample).
Joining two copies of a deficit-two obstruction twice introduces
new cycles. No transfer to all graphs of minimum degree three
has been proved.


## After the width-four result

[Packet 047](../research/boundary047/README.md) continues from
`99ba600653b16c19eb277d085039e8b78fb948c8`. See the [new
verification record](../verification/research047/README.md).
The full target and the minimum with total deficit at most
two remain open. The latter is a sufficient strengthening.
The [local theorem](../research/boundary047/primitive/PATCHES.md)
now treats primitive cubic graphs directly, without requiring
a nontrivial three-edge cut.

**First test the all-singleton case.** Take a primitive cubic
$Q$ with $Q-v$ dyadic-free. For large order the Euler genus of
$Q$ must be linear. For any fixed $\epsilon>0$ and integers
$h,r,d$ with $h,r\ge1$ and $d\ge2$, all but $\epsilon |Q|$
vertices can be covered by disjoint bounded roots of full
$d$-ary trees of height $r$ in $Q-v$. Every node $U$ induces a
connected nonplanar graph of treewidth at least six with more
than $h$ vertices and fewer than $|U|/h$ outgoing edges. The
bounds on order depend on all four parameters. The very same
sequence cannot have a positive fraction covered by $o(n)$
disjoint paths, by the splitting and path arguments. There is
no bound of three on the absolute number of outgoing edges.

**Next sufficient local statement for large singleton cores.**
Prove $|U|\le C(1+b(U))$ whenever $U$ induces a dyadic-free
region in a primitive cubic graph, with $b(U)$ outgoing edges,
also in the nonplanar high-width case. Applying this to $Q-v$
would bound $|Q|$. To attack it, take the separated child regions
above and retain the sets of *simultaneously attainable* disjoint
passages on their boundaries. Try to force a cycle with variable
passage lengths in many children or a positive density of long
disjoint paths. The [width certificates](../research/boundary047/tree/README.md)
show exactly which internal terminal uses must be recorded.
The [sparse-path control](../research/boundary044/tests/SPARSE.md)
uses nontrivial three-edge cuts and internal dyadic cycles, so
does not settle this implication. An asymptotic bound still
leaves the orders below it.

**Independent test using full minimality.** At the global
two-deficit minimum $H$, [all vertices lie on shifted cycles](../research/boundary047/primitive/GENERAL.md).
For triangle-free $H$, lengths $P+2,R+4$ with powers $P,R\ge4$
cover at least $(6|H|-4)/5$ edges. In the cubic primitive case
the uncovered edges are a matching and many turns occur also
on odd shifted cycles. Analyze the intersections at these turns.
For instance two $(P+2)$-cycles meeting exactly in a two-edge
path give a simple $2P$-cycle by deleting that path. Additional
common vertices or different powers invalidate this shortcut.
These density conclusions require the global minimum, so they
cannot simply be imposed on an arbitrary selected subregion.

**Still required for general graphs.** The target of the
[seven-region reduction](../research/boundary046/obstruction/README.md)
must also handle nonsingletons and unrestricted degrees, or
give a smaller nonempty graph of deficit at most two with a
valid dyadic-cycle transfer. The [marked normalization](../research/boundary047/plane/README.md)
gives another approach, with losses at hubs and a remaining
global charge problem even in the plane. The [rigidity proof](../research/boundary047/shore/README.md)
rules out a strictly smaller local substitute preserving all
three minimum passage counts at the exceptional eight-vertex
shore. Long exterior returns still need to be handled. Neither
unbounded size of a minimum nor a passage from arbitrary graphs
to the cubic case is assumed.

## After the seven-region reduction

[Packet 046](../research/boundary046/README.md) continues from
`41ef97bbb250963634bb4ab488ac259ee45c5d30`. The [cubic
planar case](../research/boundary046/wheel/README.md) now has
a computer-assisted proof through 64 without a connectivity
assumption. The [irregular plane case](../research/boundary046/gaps/README.md)
still allows two exceptional triangle configurations to occur
in a hypothetical counterexample. The [formal record](../verification/research046/README.md)
covers the four-piece interval calculation and its conditional
graph consequences.

**Retire the universal rooted claim below.** With the root
deleted from $K_{3,3}$, expanding just one degree-three pole
to a triangle leaves cycles only of lengths 3, 5 and 6.
The [repaired reduction](../research/boundary046/obstruction/README.md)
adds this region and two eight-vertex ones. In the resulting
primitive graph $Q$ the cubic case starts at 20 vertices and
is nonplanar if 64 is excluded. The irregular case starts
at 15. These are necessary conditions on a selected core.

**Precise sufficient target.** Work at total deficit at most
two, minimizing order globally among nonempty simple finite
graphs with no dyadic cycle, then edges, then maximizing the
number of triangles. Ruling out this stronger minimum suffices.
For its two terminals $x,y$ complete $J=H+xy$. Consider the
[smallest nonlisted shore](../research/boundary046/obstruction/EXTERIOR.md#a-choice-with-genuine-cuts-at-every-substituted-site)
away from $x$, allowing $H-x$. Prove that its expansion forces
a simple cycle whose full interval meets a power, or exhibit
a smaller nonempty simple graph of deficit at most two for
which every dyadic cycle would yield a dyadic cycle in $H$.
A substitution must handle **all** simple exterior returns
using one assignment. The [exact seven tests](../research/boundary046/obstruction/EXTERIOR.md#when-a-smaller-substitute-works)
do this for a single nontrivial cut and the listed substitutes.

**Next test.** For each surviving whole shore $B$ of order
eight the two mandatory paths outside it are simultaneously
present. They admit no shortening by one through five and
use shortest available turns at other disjoint shores they
traverse. Compare their common segments and their first
divergences, keeping the two link edges fixed. Test whether
this forces a bypass saving at most five, or a short cycle,
even with repeated visits to high-degree sites across paths.
Individual path lengths need not use the same power.

**Independent obstacle.** If $J$ is already primitive, there
can be no nontrivial shore to replace. Even the case where
all sites are singletons is unresolved. A new proof must
control that case directly or allow a different reduction.
The [exact signed costs](../research/boundary046/core/SEVEN.md)
give a global inequality and a matching algorithm for all
seven types, but large positive cost allows intervals strictly
between powers. A subdivision alone does not preserve the
desired length. The two choices of minimal region in packet
046 give different extra conditions and cannot silently be
combined.

## After the planar and branching results

[Packet 045](../research/boundary045/README.md) starts at
`59ad39a35bb0e034067f3e18e6d897a4c0f4eb0a`. The
[triangle-free planar case](../research/boundary045/planar/TRIANGLE_FREE.md)
now has a proof with lengths 4, 8 and 16 at every order.
The new [Lean comparison](../verification/research045/README.md)
covers the numerical condition for reaching a power and
a graph consequence conditional on simple-cycle realization.

**A concrete cubic target.** Take any finite simple 3-connected
cubic graph $Q\ne K_4$ with only trivial three-edge cuts.
Delete a vertex $v$ and mark each remaining site by one of
the [four pieces](../research/boundary045/branching/FOUR.md),
with arbitrary incidence assignments. Prove some cycle of
$Q-v$ has summed passage interval containing a power of
two. The lower and upper endpoints in vertex counts are
$1,1$ at a singleton, $2,3$ at a triangle, $3$ or $4$ through
$7$ at a seven-vertex piece, and $4$ or $6$ through $15$ at
a fifteen-vertex piece. The smaller starting value in the
last two cases applies to a turn using the singleton port.
The reduction proves sufficiency for **all cubic graphs**.
If this stronger rooted statement fails, test whether
the obstruction survives closing the three available ports
in an actual graph of minimum degree three.

**First attack.** Use the [signed costs](../research/boundary045/branching/FOUR.md#a-necessary-inequality-on-every-bridgeless-subgraph)
on the surviving edges. The negative edges form a forest.
Every alternative path internally disjoint from a forest
path of cost $-d$ must have length at least $d+3$. Combine
this with the interval locations. In planar cores extend
the [marked wheel check](../research/boundary045/inflate/README.md)
to the two larger pieces with their actual incidence labels.
The current check handles only singleton and triangle sites.
A trial lowering its bound to 16 failed to find local
payments. That failure does not disprove a 16 bound.

**Limits of the approach.** Even the all-singleton case
with unrestricted nonplanar cores remains. There is no
proved reduction of arbitrary minimum-degree-three graphs
to cubic graphs. For irregular graphs keep the actual
return in the [selected graph](../research/boundary044/speed/HUBS.md).
The [weighted theorem](../research/boundary045/average/WEIGHTED.md)
can tolerate arbitrarily bad local choices and a small set
meeting all short quotient cycles. It requires positive
degree-weighted mean and suitable passage spectra. Neither
is automatic. The [uneven branching argument](../research/boundary045/branching/UNEVEN.md)
gives long even intervals at linear cost for the bounded
cores there. An interval $[a,a+2k]$ with $a=O(k)$ can
still fit strictly between consecutive powers. The required
global contradiction remains open.

## After the path-packing theorem

[Packet 044](../research/boundary044/README.md) starts at
`a6af468e6940e836d37dfe930c01beba4fceb681`. The cost problem
from packet 043 is now resolved on a stationary path with
positive-frequency contacts to a fixed second path. The
[ordered construction](../research/boundary044/speed/PAIR.md)
has bounded mean travel and **all** its closing costs bounded.
If contacts are spread across many paths, a [second
construction](../research/boundary044/speed/BLOCKS.md)
lifts a cycle of $h$ connectors to an actual simple cycle
of length $hP$ at a common power $P$. The [Lean target](../BlockChallenge.lean)
formalizes the arithmetic and conditional graph consequence.
See [exact scope and checks](../verification/research044/README.md).

**What this rules out.** In growing dyadic-free sequences in
the [selected class](../research/boundary044/speed/HUBS.md)
of packets 039 and 041, every $o(n)$ vertex-disjoint paths
cover $o(n)$ vertices. This conclusion handles unbounded
degrees. After deleting the high-degree vertices the
[stationary mark lemma](../research/boundary044/speed/MARKS.md)
excludes an entire component containing both a typical path
and any former neighbor of the deleted vertices.

**What fails.** [Cubic 3-connected examples](../research/boundary044/tests/README.md)
admit arbitrarily many ordered sections but force quadratic
total travel on every long run. [Others](../research/boundary044/tests/SPARSE.md)
exclude all positive-density packings by long paths, even
when any fixed initial list of powers has been excluded by
girth. Both constructions contain dyadic cycles. The argument
must use more than minimum degree, connectivity and avoidance
of a fixed initial list in pursuing a packing.

**Next proposition.** In the selected $K=J-e$, prove either a
dyadic cycle or the existence of absolute $\epsilon>0$ and
a function $p(n)=o(n)$ allowing at most $p(n)$ disjoint paths
to cover $\epsilon n$ vertices for all sufficiently large
orders. Alternatively derive a dyadic cycle directly in the
remaining sparse case. The first proposition would bound
the possible orders by the new theorem. It would still need
an effective cutoff and a treatment of smaller orders, or
a separate argument valid at every order. A single minimum
counterexample is finite.

**A concrete place to start.** At a three-edge cut record,
for each pair of terminals separately, all simple passage
lengths on each side. Any two corresponding passages plus
the two crossing edges give a simple cycle. In nested regions
one must preserve the chosen pair at every substitution.
Try to show that repeated failure to traverse a positive
fraction of the children forces many short returns or
[nearly doubled closing ranges](../research/boundary044/lengths/README.md)
for compatible pairs. The loss of one out of nine children
in the Petersen construction is a test case. General
three-vertex separators need their own disjointness check,
and a decomposition by three-edge cuts has not been forced
in the unrestricted class. In the planar case
[the cuts](../research/boundary044/planar/CLASSES.md)
are forced at every fixed scale, and the [minimal region](../research/boundary044/planar/CORE.md)
has bounded order. No explicit bound or contradiction from
its possible exterior returns has yet been established.

## After forcing all intervals

[Packet 043](../research/boundary043/README.md) continues
from `0b5a44ba162089f3c683211669856fab18ad2d7d`.
It resolves the issue of repeating four costs in the
bounded-degree 3-connected setting of packet 042. This
is a written argument. The entire graph is still assumed
dyadic-free to obtain the limit used in the finite result.

**What changed.** The [piece lemma](../research/boundary043/PIECE.md)
supplies four paths with signed length difference two at
every pair of landings. In the [ray construction](../research/boundary043/ROUTING.md)
two copies with the same landing type allow an actual
increase of two. Only the passages change. The intervening
costs disappear in taking their difference even when
large and unrelated. The number of vertices affected
by one change can be bounded independently of the number
of changes requested.

**Exact input now forced.** Given any fixed $m$ and
arbitrarily small fixed exception fraction, in sufficiently
large graphs in this setting we can start at almost every
specified edge or two-edge path. We obtain $m+1$ actual
closing paths and all [simple cycle lengths](../research/boundary043/CAPS.md)
$$
          z_j-z_i+r_i+r_j+2t,\qquad i<j\le m,\quad 0\le t\le j-i .
$$
They are even. This gives the cycle hypothesis of
[`cap_dyadic`](../Erdos64/CapPlacement.lean). Its bounds
on $r_i$ and $z_{i+1}-z_i$ are still missing.

**Next quantitative target.** Try to find arbitrarily long
runs of $h$ sections with mean travel below
$\exp(0.01\sqrt{\log h})$ and a fixed positive fraction
of closing costs at most $\sqrt h$. The [interval
estimate](../research/boundary043/CAPS.md#either-expensive-travel-or-expensive-closing-paths)
proves this would contradict dyadic exclusion, without
requiring a uniform bound on every cost. One possible
place to look is the choice of the rays and the moves
between successive pieces. Repetition of finite patterns
alone gives no bound on their separation.

**Failed shortcut.** [Two controls](../research/boundary043/CONTROL.md)
give the whole interval family and avoid all powers. One
attains the travel lower bound up to constants in the
exponent with all closing costs one. The other has constant
travel cost and long closing paths. Both rely on degree-two
vertices. A stronger argument has to exploit the neighbors
missing from these controls or some other feature of the
ambient graph.

**Unrestricted cases.** The argument covers sequences of
the selected $K$ with uniformly integrable degrees. It
does not rule out positive incident edge mass concentrated
on $o(n)$ vertices. It also leaves individual small orders
unresolved. The return in the original graph must still
use a common pair of terminals as described below. A fixed
congruence condition cannot replace reaching an actual power.

## After forcing ordered choices

[Packet 042](../research/boundary042/README.md) starts at
`2a5fd9f51fc4eaa2165c054a65561be7c763a59e`. It separates
three steps that must work together.

**What is now forced.** In the selected $K=J-e$, of
sufficiently large order, [arbitrarily many bounded
subdivisions](../research/boundary042/ordered/README.md)
can be used in a single simple path with independent choices
at distinct entry and exit positions. This works even after
deleting $o(n)$ vertices and with no degree ceiling. At
bounded degree and with 3-connectivity up to $o(n)$ missing
edges in a 2-connected graph of minimum degree three,
[actual cycles](../research/boundary042/ordered/CYCLES.md)
carry any fixed number of independent four-choice operations
through almost every prescribed edge or two-edge turn.
Each operation has a signed difference of two.

**What would finish the length argument.** If a long
geodesic has bounded mean cost in [two local bypass tests](../research/boundary042/route/README.md),
the separate [travel and working paths](../research/boundary042/route/TRANSFER.md)
force a power on a simple cycle. Thus for each $C$ a fixed
cutoff $L(C)$ exists such that the sum of the costs truncated
at $L(C)$ exceeds $Cn$ on every sufficiently long geodesic
of length $n$ in a dyadic-free graph. Even a vanishing
fraction of exceptionally expensive detours cannot account
for this. The [two control graphs](../research/boundary042/route/CONTROLS.md)
explain the need for both tests.

**Precise obstruction.** Arbitrarily many operations do
not imply positive density relative to traversal cost.
The four choices in a block have
$c_1+c_2-c_3-c_4=2$. Only a repeated quadruple in two
separate blocks automatically converts that identity to
a usable increase of two. Unbounded cost can defeat the
repetition argument and leave large gaps between closing
positions. [A cubic control](../research/boundary042/packing/CONTROL.md)
forces quadratic travel cost while passing any prescribed
finite initial list of cycle exclusions. Its two-edge cuts
and the longer lengths left untested are important.

**Next test.** In a bounded-degree limit with connectivity
after two deletions, the [one-end argument](../research/boundary042/ordered/CYCLES.md#the-limit-has-one-end)
gives three rays from any chosen edge and a spare vertex.
Seek consecutive usable portions with a bounded ratio of
total length to the number of repeated increments. In
particular try to control the cost of returning to those
rays after bypassing a local separating pair. In arbitrary
degrees the [mixed three-path theorem](../research/boundary042/hubs/MIXED.md)
keeps two starts in a prescribed large set. The third can
be diverted to a high-degree vertex's neighborhood. A
common way to use the three arms without revisiting that
vertex remains necessary.

**Cases that cannot be lost.** For the actual $H$ or
real region $F$ in the [return reduction](../research/boundary039/pairs/REDUCTION.md)
one still needs an internal dyadic cycle or a power in
$L_{ij}+T_{ij}$ for one common terminal pair, including
at small order. The [width-three certificate](../research/boundary042/tree/README.md)
excludes treewidth at most three for any such dyadic-free
$K$ of total deficit two. The [decagon theorem](../research/boundary042/pivot/README.md)
sets no condition on triangles or squares of the projection,
but a suitable matching must exist and unrestricted parallel
links are still open. Neither result provides a universal
decomposition.

## After the three-path construction

[Packet 041](../research/boundary041/README.md) starts at
`b8fc7471999c1940a7aed244c4b2b25f96f7afeb`. The
[common-power lift and bounds](../Erdos64/BoundaryLift.lean)
are formal. The following deductions are written proofs.

**A route that now works.** It suffices to have one long
geodesic whose neighboring vertices admit
[uniform short detours](../research/boundary041/corridor/README.md)
after two deletions. Three disjoint paths allow the unused
one to change. Four total lengths with signed difference
two give an independent physical increase of two on pairing
two equal quadruples. Closing both ends removes the need
to preserve which path reaches which end. This works in
the limit for [large vertex-transitive graphs](../research/boundary041/transitive/README.md)
and, separately, when a geodesic has a
[small neighborhood](../research/boundary041/corridor/GROWTH.md)
in a graph that can be made 3-connected by adding few edges.

**The surviving graph.** In any failure, take the
[packet 039 choice](../research/boundary039/pairs/REDUCTION.md)
$K=J-e$ with $J$ 3-connected. For large order it has all
the following properties, without a degree ceiling.

* It has [uniformly small pieces after few vertex deletions](../research/boundary041/recursive/README.md).
  A linear packing of [bounded even cycles](../research/boundary041/recursive/UNIVERSAL.md)
  is required even in the original minimum.
* Its diameter is sublinear. Balls reaching radius $r$
  have order superlinear in $r$. At each fixed detour
  bound $L$ every sufficiently long geodesic segment
  encounters nearby vertices whose distance after at
  most two deletions exceeds $L$. Away from the missing
  edge these are genuine finite long detours in $J$.
* At bounded degree, [many neighborhood types](../research/boundary041/transitive/QUASI.md)
  are necessary. For each fixed $k$ the cost of reducing
  [pathwidth to $k$](../research/boundary041/corridor/PATHWIDTH.md)
  is linear. This is consistent with the small-piece upper
  bound, whose deletion fraction depends on the piece size.

**Precise remaining proposition.** Keep the actual return
in $B$ for $H$, or the three exterior routes for the real
side $F$ when $K=F+z$. Force an internal dyadic cycle
or a power in $L_{ij}+T_{ij}$ for at least one available
pair of terminals. Here $L_{ij}$ is the set of internal
simple path lengths and $T_{ij}$ consists of simple exterior
returns at the **same** two ends, with no internal vertex
or edge of the real side. The proposition includes small
$K$. There is no guarantee that its order grows with $B$.

**Next test.** Use separators from the splitting theorem to
locate disjoint short even cycles in different pieces.
Seek two simultaneous simple paths through many of the pieces,
with short connections permitting a change of which path
is unused. The [unbounded-gap argument](../research/boundary041/corridor/STATIONARY.md)
only requires a positive density of ordered operations
relative to the total length between the outer caps. A
bounded number of visits per piece has to be justified,
including where a high-degree vertex sees many pieces.
On detouring around a local two-vertex obstruction, an
excursion can consume the contacts for all later changes.
The count of cycles alone gives no ordering or cost control.

A [larger comparison family](../research/boundary041/powers/SELECTION.md)
enforces three simultaneous sums for any two sufficiently
small real regions. Its selected graph can differ from
the packet 039 choice. The comparison can even use two
copies of one region. Use [actual disjoint regions](../research/boundary041/repairs/ACTUAL.md)
when transferring both passages back. Counting only the
weights and these numerical shifts fails on a
[family with degree-two subdivisions](../research/boundary041/levels/PRIVATE.md).
It obeys all those tests and has almost $nL$ private
positions at $L$ available levels on $n$ shared positions.
It is not a minimum-degree-three counterexample.

## After forcing placement at large treewidth

[Packet 040](../research/boundary040/README.md) starts at
`e186a13dd93c72463a554f07465b3265c9566fe9`. Lean verifies
[placement](../Erdos64/Placement.lean) assuming actual
separated passage choices, a return, a subset sum gap test
and sufficient total width. The [treewidth argument](../research/boundary040/expansion/WIDTH.md)
is a separate written proof that constructs choices and
selects contacts together.

**What a failure would imply.** Keep the one-deficit
minimum $B$, real subgraph $H$ and [selected graph $K$](../research/boundary039/pairs/REDUCTION.md)
from packet 039. For $N=|K|$ sufficiently large put
$D_N=\exp(10^{-6}\sqrt{\log N})$. The graph $K$ has treewidth
at most $N/D_N^{1/20}$. In particular some set $X$ of at most
$1+N/D_N^{1/20}$ vertices leaves all components of order at
most $N/2$. No degree ceiling is assumed. This also holds
at the scale of any sufficiently large induced subgraph
with at most its order divided by its own $D^{9/10}$ outside
neighbors. The last threshold is smaller than the upper
bound on the separator, so one cannot simply iterate the
theorem on each child.

**Precise remaining proposition.** Rule out this $K$, or
use its real exterior returns in $B$ to force a dyadic
cycle. In the edge form this means hitting a power in
$L+T$, in the three-port form in
$\bigcup_{ij\in\{ab,aw,bw\}} (L_{ij}+T_{ij})$, unless a
dyadic cycle already occurs internally. Each sum uses
the same two ends for the internal path and the exterior
return. This is still required when $K$ is small.
No lower bound growing with $|B|$ is known for $|K|$.

**Next separator test.** Use the [arbitrary-set extension](../research/boundary040/expansion/PENDANT.md)
at $X$ together with the completion terminals. A component
with a specified private position can supply a power-length
path on the other positions. Paths of one common power
with disjoint interiors form a simple 2-degenerate graph on
the boundary. An argument across different components has to
control the ends and powers simultaneously. Seek a cycle of
these boundary pairs using each component at most once, with
actual length equal to a power after the choices of paths.
The [periodic construction](../research/boundary040/expansion/PERIOD.md)
requires many accessible contacts with a common return tree.
A small separator alone gives no such density. A single
component may also account for many incidences. Paths in
that component cannot be spent independently.

**Limits of the reduction.** For the original $B$, large
treewidth instead forces [many small regions](../research/boundary040/expansion/ALTERNATIVE.md)
admitting a comparison of deficit exactly two, possibly
with one added vertex. The one-deficit minimum does not
exclude them. The corresponding [global two-deficit
minimum](../research/boundary007/rooted/README.md) has a
width bound of its own, but proving that it exists does not
produce an ordinary counterexample. Also, the
[charged doubling bound](../research/boundary040/minimum/SHORT.md)
controls extreme lengths at a closest pair. It gives no
coverage theorem between them, and the most favorable pair
may not be the one used by a given exterior cycle.

## After choosing both contacts

[Packet 039](../research/boundary039/README.md) starts at
`d75f1df11713adf9749280a8b59625d5a498e9dd`. In a hypothetical
one-deficit minimum $B$ keep the [actual-return subgraph](../research/boundary034/rotations/BRIDGE.md)
$H$. A component with only one contact outside a small set
$T$ either gives a power-length path on $T$ or has a
[three-port subgraph](../research/boundary039/minimum/README.md).
Lean verifies [collapsing the contacts](../Erdos64/CollapseContacts.lean).
The local two-path spacing fact is covered by
[Chiba, Ota and Yamashita, Theorem 3](https://arxiv.org/abs/2008.09783).
We include a [direct proof and its application](../research/boundary039/minimum/SPACING.md).

**One choice of region.** The [descent](../research/boundary039/pairs/REDUCTION.md)
gives $K=H$ or $K=F+z$ for an induced $F\subset H$ with
ports $a,b,w$ and a vertex $z$ adjacent to $a,b$ only.
Here $F+z$ denotes that two-edge addition. The actual outside
tree has three arms, possibly of different lengths. In this
$K$ the shared-pair alternative of packet 038 is eliminated
for the purpose of [packing complete paths](../research/boundary039/pairs/PACKING.md).
Use the size of $K$ itself in asymptotic arguments. No lower
bound growing with $|B|$ has been shown for $|K|$.

**Outstanding proposition.** Force a simple dyadic cycle
inside the real region or in the following sets of sums.
For $K=H$ use $L+T$ with the terminal paths and actual returns
of packet 034. In the other case use
$$
                \bigcup_{ij\in\{ab,aw,bw\}}(L_{ij}+T_{ij}),
$$
where $L_{ij}$ consists of simple paths in $F$ measured in
edges, and $T_{ij}$ consists of actual simple outside return
lengths in $B$ for **that pair**, using no interior vertex
or edge of $F$. Either conclusion contradicts dyadic exclusion.
Using the artificial two-edge section as though it had that
cost in $B$ would lose the length guarantee.

**What to try next.** For a cycle with many nontrivial
three-edge attachments, the [ordering theorem](../research/boundary039/pairs/RUN.md)
gives a single cyclic order with independent changes.
Minimize the fixed cost $f$ over such orders while retaining
enough passages to reach the [placement test](../research/boundary039/pairs/PLACEMENT.md).
For total extremes $d_-,d_+$ and seed cost $b$, after the
gap test succeeds it suffices that
$$
      d_+-b\ \ge\ 2^{\lceil\log_2(\max(4,d_-+b))\rceil}.
$$
When a large gap prevents the next extension, vary the
corresponding passage first and test the translated intervals
separately. A width bound alone does not imply this inequality.

**Complementary cases.** The full-path packing may consist
of chords, singletons or components with higher incidence.
The [24-cycle control](../research/boundary039/pairs/RUN.md#why-the-incidence-condition-matters)
has two cubic outside vertices, yet a change between fixed
ends needs the shared third vertex. This rules out dropping
the incidence condition from that local argument. It leaves
21 vertices of degree two. Seek disjoint changes using
neighboring components together, for example by the
[four-detour identity](../research/boundary039/routes/FOUR.md)
or an [odd cycle of allowable pairs](../research/boundary039/pairs/ODD.md).
A proof must also cover bounded selected regions and graphs
without these attachment patterns. No general contradiction
or verified counterexample is recorded.

## After the distinct-bridge matching

[Packet 038](../research/boundary038/README.md) starts at
`29c0664ed5cba84aa533fee9826fba882f214e1f`. In the
[return reduction](../research/boundary034/rotations/BRIDGE.md)
let $L$ be the terminal path lengths in $H$ and $T$ the
actual exterior return lengths. The exact outstanding
proposition is still to force a simple dyadic cycle in $H$
or $(L+T)\cap\{2^k:k\ge2\}\ne\varnothing$ for an eligible
choice. The following restrictions apply inside $H$ even
if the exterior return is long.

On every longest even cycle $P$ of $H$ with $n$ vertices,
at fixed cutoff $a\ge5$ and sufficiently large $n$,
[the matching theorem](../research/boundary038/metric/CONSEQUENCES.md)
forces polynomially many vertex-disjoint contact edges
from **different** long bridges. No degree bound or ordering
of the contacts is assumed. The old simultaneous-coverage
obstruction for a few high-degree components is resolved.
[Changing the ends of the segment](../research/boundary038/metric/ENDPOINTS.md)
is what removes the exceptional component from the estimate.
For a longest terminal path, keep the stated return and parity
conditions when invoking the global lower bound.

**Next target.** Work with the two cases of the
[full-path alternative](../research/boundary038/metric/CONSEQUENCES.md#extending-to-full-paths).
At the first contact the matching fixes a single edge.
At the second contact it might have no freedom outside a
small set of vertices on $P$.

1. If there are many disjoint complete paths, sort their
   endpoint intervals. Disjoint intervals give separate
   cycles. A monotone list crossing one cut also gives many
   disjoint cycles by pairing consecutive entries. Their
   lengths can still miss all powers. Seek simultaneous
   changes **inside** these cycles, with the unused positions
   and short bridges retained. The matching itself does
   not provide a lower bound on the span of a chosen pair
   inside a long component.
2. Otherwise two fixed vertices $u,v$ on $P$ are adjacent
   to many distinct long components. Each has its own third
   contact $x_i$ and no other contact outside a small set
   containing $u,v$. The three arms inside each component
   can be chosen disjointly up to a median. Compare the
   possible $u$–$v$ lengths in **different** components.
   Complementary lengths adding to a power are forbidden.
   Also test the lengths of arcs between $x_i,x_j$ closed
   through $u$ or $v$, avoiding any repeated endpoint.
   The private arms and the common pair must satisfy both
   tests at once. Equal-length packing alone only forbids
   two copies of the same dyadic length.

The [treewidth argument](../research/boundary038/distributed/WIDTH.md)
gives a further test when long contacts are spread among
chords and many other exterior routes. It allows low
treewidth and many nearby positions with no short bridge.
It does not by itself contradict minimality.

## After the shared component bounds

[Packet 037](../research/boundary037/README.md) resumes from
`ae54ace3cb2851d29f87edb9d45b67b071c6032f`. Keep the
[one-deficit minimum and actual return](../research/boundary034/rotations/BRIDGE.md).
For any resulting $H=J-xy$, let $L$ be its simple terminal
path lengths, $T$ its exterior return lengths and $D$ the
length of a longest even cycle in $H$. In this section $D$
refers to the cycle. It is at least a constant times
$(\log |V(H)|)^{1/4}$ by [the order argument](../research/boundary037/metric/ORDER.md).

**What is ruled out.** At any fixed integer cutoff $a\ge5$
and sufficiently large $D$, even after deleting the contacts
of any one component from consideration, $\Omega_a(D)$ vertices
still touch long bridges. [This estimate](../research/boundary037/metric/UNBOUNDED.md)
allows high degrees. For $k\le c\log D/\log\log D$ chosen
long components admitting contact trees of bounded degree,
[the simultaneous bound](../research/boundary037/metric/MANY.md)
leaves $\Omega(D/(k+1))$ long positions outside their union.
The constants then depend on $a$ and the tree degree bound.
This holds on **every** longest even cycle. The terminal path
versions distinguish the concentration result from consequences
requiring a short return and a parity hypothesis.

**Remaining proposition.** Force a simple dyadic cycle inside
$H$ or $(L+T)\cap\{2^j:j\ge2\}\ne\varnothing$ for some
eligible choice. A concentration upper bound permits many
different long bridges, including long chords, and does not
give the required contradiction. Even a single component with
many contacts can consume all the proposed internal exchanges
on the path used to close the cycle. In the
[caterpillar control](../research/boundary037/tree/EXAMPLE.md)
this happens with a linear contact count and no dyadic cycle.
Degree two on the original rail is essential to that example.

**Next test.** For each pair of proposed closing contacts keep
only interval changes disjoint from that specific return.
The [relative tree estimate](../research/boundary037/metric/GAPS.md)
needs all even savings from a fixed threshold up to a fixed
fraction of the separation, for a sufficiently dense set of
contacts with the parity condition. First try to remove the
degree bound for several repeated components. In
[the repeated-component proof](../research/boundary037/order/REPEAT.md)
it controls the number of conflicting supports through one
tree vertex. Test whether a large family of conflicts at
several such vertices instead provides compatible closures
using two different components. Even success here leaves
sparse contacts across many components and long chords.
The [overlapping-interval matching](../research/boundary037/hubs/OVERLAP.md)
uses the ordinary minimum and controls one end of each edge.
It gives no ordering of the other ends and cannot simply be
assumed in the one-deficit minimum.

## After counting separating pairs

[Packet 036](../research/boundary036/README.md) resumes from
`42b479a84a3429b30a0be13df651432aab4118fa`. Keep the one-deficit
minimum and return subgraph $H$ below. Write $D$ for its longest
terminal length, $L$ for the set of simple terminal lengths
and $T$ for the actual return lengths. For some absolute $c>0$
we have
$$
        \#\{\text{separating pairs in }H\}
                        = O(D\exp(-c\sqrt{\log D})).
$$
This is the [new counting theorem](../research/boundary036/poles/COUNT.md).
It applies even if a longest path omits many vertices. In
particular the option of $\Omega(D)$ well-separated obstructions
from packet 035 is impossible. For $\min T\le D/6$ every
longest terminal path has a bridge of span at least
$\Omega(\exp(c\sqrt{\log D}))$, after decreasing $c$ if needed.

**Remaining proposition.** Prove that some eligible choice
satisfies $(L+T)\cap\{2^j:j\ge2\}\ne\varnothing$, or construct a
dyadic cycle wholly inside $H$. The new [local theorem](../research/boundary036/path/LOCAL.md)
forces many long-bridge attachments on a longest even cycle.
It also works on a longest terminal path with a sufficiently
short return and the stated parity condition. Multiple contacts
can still enter one large component. They need not provide
independent switches. Sparse separating pairs are also possible.

**Next test.** For a longest even cycle, separate long chords
from components with many attachments. Try to extract disjoint
paths through those components ordered along the cycle, or
prove a small separator when a large disjoint collection fails.
Control the lengths and the attachment order together.
The [ordered-contact examples](../research/boundary036/long/DENSITY.md)
show a limit of purely numerical spacing. Those examples have
degree-two vertices. Minimum degree three should enter any
stronger argument. The [Hamiltonian argument](../research/boundary036/long/HAMILTON.md)
already forces simultaneous shortenings on one cycle, but the
resulting progression can have an unsuitable stride or location.
For runs of consecutive even lengths the
[Lean criterion](../ChainChallenge.lean) isolates the exact jump
needed to miss a power. Existence of those runs at the requisite
scales is still a graph problem.

## Inside a single layer

[Packet 035](../research/boundary035/README.md) resumes from
`c1b164c2fcc1fc17c535ff9e92163c7f5aa72bfd`. Keep the minimum $B$,
the least-order subgraph $H$ with a return, its simple terminal
path lengths $L$ and the actual return lengths $T$ defined below.
The missing result is still that some eligible choice has a power
of two at least four in $L+T$. In a hypothetical failure **every**
choice of a longest terminal path $P$ and every $t\in T$ must
evade the new conclusions.

Let $D=|E(P)|$, $d=\min L$ and $a\ge2$ be the maximum bridge
span, rounded up to two if necessary. With $s$ as in the
[separating pair theorem](../research/boundary035/path/SEPARATORS.md),
we now have
$$
 \begin{aligned}
 d &\le D/3+8a(s+1),\\
 D &<108a^2+48a(s+1)+3\min T .
 \end{aligned}
$$
If $D\ge24a^2$, the full integer interval
$[d+12a^2,D-12a^2]$ lies in $L$. This is obtained from sums
of simultaneously realizable path choices. The
[Lean result](../SumsetChallenge.lean) checks the arithmetic
and the simple-cycle conclusion for suitable ordered regions.
The construction of the regions and the graph bounds are written.

**Residual alternatives.** When $D\ge216a^2+6\min T$, more than
$D/(96a)-1$ well-separated marks are forced. With only one
interior layer, these marks must all involve high-degree vertices
belonging to separating pairs. When $H$ spans and has one layer,
there are no such marks and $\min T=1$. The sharper
[cubic argument](../research/boundary035/path/README.md) requires
$D<108a^2+12a+3$. Thus even that case requires control of a
long bridge. The [global density estimate](../research/boundary035/flow/CHANNELS.md)
does not restrict cubic graphs.

**Next test.** For a long bridge with several separated contacts,
try to reserve exchanges in the gaps between contacts while
excluding that bridge itself. A useful sufficient condition is a
run of compatible choices at least as wide as the largest jump
of the remaining shortest-path interpolation. Track which bridges
the interpolating paths use. Two disjoint index intervals can
send detours through the same component, and independent choices
there can repeat a vertex. For a chain of separating pairs, seek
two disjoint paths through each successive piece whose total lengths
can be varied while preserving their endpoints. Closing such a chain
would give cycles inside $H$ even if $T$ is long. Three residues
modulo four, a short interval of lengths in the wrong place, or a
cycle using an artificial completion edge alone do not suffice.

## After the return path reduction

[Packet 034](../research/boundary034/README.md) starts from
`b76efa191775998ac23dc321e1e2064e9e6cca40`. We use the
[one-deficit minimum](TERMINAL_SELECTION.md), whose existence
is equivalent to failure of the original conjecture.

**Remaining proposition.** In that minimum choose $H,x,y$ of
least order subject to the [return condition](../research/boundary034/rotations/BRIDGE.md).
Let $L$ be the actual lengths of simple $x$–$y$ paths in $H$
and $T$ those of returns using no edge or internal vertex of
$H$. Prove that some such choice satisfies
$$
                     (L+T)\cap\{2^j:j\ge2\}\ne\varnothing .
$$
This would be a contradiction in the original graph. The
existence of the subgraph and a return is proved. The assertion
about the sumset remains open. If $H$ spans then the original
graph is cubic and $T=\{1\}$. Otherwise $L$ has a shifted power
$P-1$ and an even power of two, possibly two. These can have
different scales, and the returns need not cost one.

**What is forced.** The completion $H+xy$ is 3-connected, even
when the original graph has a separating pair. Reversible edges
of $H$ give the [integer path lattice](../research/boundary034/rotations/README.md).
For $\ell$ interior layers of orders bounded by $a\ge2$, set
$d=\min L$, $D=\max L$ and $F=(9a+6)(a-1)$. When $\ell\ge9a+2$,
any return length $t$ forces a full interval $[d+t+F,D+t-F]$
of cycle lengths. More strongly, for every power $Q\ge2a$ with
$d\ge Q+1$, the interval $[Q+a+F,2Q-F]$ cannot contain $d+t$.
This uses smaller graphs of deficit at most **one** and the
original return. Invoking global minimality at deficit two for
this $H$ would be unjustified.

**Next tests.**

1. In the many-layer case, exploit *all* return lengths together.
   The forbidden windows restrict them simultaneously. When the
   exterior also has short disjoint exchanges, quantify its span
   and largest gap, using the [separator bounds](../research/boundary034/separators/README.md).
   The present bounds allow lengths near the ends of each scale.
2. Inside a single layer, the signed four-path identities alone
   only determine a lattice. A subtraction of path vectors need
   not be a path. Seek disjoint portions with fixed ends on which
   the changes can be made independently. A sufficient input is
   the progression criterion in [TerminalSeries](../Erdos64/TerminalSeries.lean).
   Test the single-layer cubic branch first. If a cubic graph has
   no nontrivial three-edge cut, repeating the cut argument cannot
   produce the requisite layers.
3. The independent [density result](../research/boundary034/surgery/README.md)
   uses disjoint paths and a count of positions avoiding dyadic
   intervals. Deleting two paired triangles works in the
   [specified auxiliary triangle](../research/boundary034/surgery/triangle.md).
   The same shortcut on an arbitrary two-edge auxiliary path may
   require replacing three edges by four, losing exact length.
   A linear bound on the number of events in terms of the number
   of labels would improve the density exponent. Even a linear
   improvement alone would allow cubic graphs.

The previous contact restrictions below apply under their own
hypotheses. The return path argument uses none of those partitions.


## After the compatibility bounds

[Packet 033](../research/boundary033/README.md) resumes at
`f8f490bb04281a8091f979415366312d63e1b7b0`. The earlier affine
cover theorem and its independent target are unchanged. The new
Lean result `Erdos64.terminal_identity` proves the weighted identity
for four simple paths under the specified ordering. Its length
equation alone cannot force a terminal length $2^k-2$. For example
the integers $8,9,9,12$ satisfy it and none is such a length.
This is only an arithmetic example. The general task is still to
exploit path compatibility and the other constraints in the
[terminal reduction](TERMINAL_SELECTION.md). No reduction of
minimum degree three to cubic girth ten is known here.

**Restricted problem.** Under the cubic girth-ten hypotheses of
[packet 033](../research/boundary033/README.md), rule out a
dyadic-free graph when $H$ has both an isolated pair and adjacent
degree-two faces. The new proofs give the following more precise
targets.

1. When every component of $H$ is clean and the graph of links
   is simple, every eligible triangle or square uses the listed
   small components. Group the balanced triangles. If the graph
   stays simple, the shortest eligible circuit has four to
   six blocks. The [square test](../research/boundary033/square/README.md)
   excludes every eligible square involving a triangle group.
   Order four therefore requires the chorded square Q. For
   orders five and six, the [new count](../research/boundary033/lengths/SEVEN.md)
   leaves at most thirteen faces on the chosen incidence circuit.
   Classify those surviving routes with their actual neighboring
   wide partners and chord. A finite enumeration must justify
   every omitted partner, since entire blocks have unbounded size.
   At Q, try grouping the square and checking both possible
   parities of the routes through it. A proof would still need
   to account for new multiple links and shorter circuits.
2. If contacts can be parallel, the new two-double bounds leave
   spans meeting in just a face, exterior neighbors that also
   meet each other, and separated spans. The girth theorem
   permits clean groups with up to two marks per constituent
   used internally. A possible next step is to allow three.
   A one-face interval with two wide partners could lose all
   three marks to the group. One would need simultaneous
   detours through omitted wide partners, including at branches
   and positions reserved to fill the length interval.
3. For unrestricted internal links with a simple graph of whole
   components, some circuit has order at most 40. It need not
   be balanced. The proof uses a minimum theta to select a
   compatible pair of arms. At small girth, two exterior trees
   of choices can touch. A way forward is to prove that such
   a collision supplies a shorter balanced route, or otherwise
   pay for the loss of those two detours.

The previous construction realizing arbitrary long components
while passing the selection tests cannot be made dyadic-free
by merely changing its planted cycle and keeping the large
grouped girth. This follows from the new six-block bound.
The unresolved cases require genuinely different contact patterns.

## After the chain and ring bounds

[Packet 032](../research/boundary032/README.md) works under the
same girth-ten contact hypotheses as packet 031. Suppose there
is no dyadic cycle. An interval of degree-two faces has disjoint
internal return intervals with gaps of at least five. Two clean
paths without a wide partnership between them have at most two
links. Rings have no internal links, are odd and consume
quadratically many vertices. A ring of order $m\ge45$ requires
at least $3m-86$ exterior faces on any exterior path joining
distinct marks. The proof also controls parts attached at only
one mark using terminal paths.

**Target at packet 032.** Force a dyadic length for arbitrary paths
and separated odd rings alongside the required isolated pairs.
In particular, after grouping the short balanced configurations
on isolated pairs, control the shortest circuit using several
different long pieces. A path piece may have widely separated
internal returns. A chord can interfere with one of the candidate
arcs, and two possible links to the next path may have opposite
signs. Prove compatibility on the actual circuit and enough range
in the resulting integer lengths. The bound for rings permits
arbitrarily large graphs and imposes no constraint on a graph
with only path components of $H$.

**Failed strategy.** Every triangle-avoiding choice retaining
one owner per isolated pair and all longer chains must eventually
delete all faces under the [one-edge contact rule](../research/boundary032/mixed/README.md).
This is a necessary condition. Even arbitrary choices without
triangle avoidance can all have that behavior in the
[constructed examples](../research/boundary032/control/README.md).
They realize the degree, contact and coexistence requirements,
and can avoid dyadic lengths up to any fixed cutoff. They contain
an explicit longer dyadic cycle. A proof by counting available
contacts alone would have to distinguish these examples first.

For the full conjecture, [the terminal identity](../research/boundary032/terminal.md)
gives four simple terminal paths of signed total length two in
both cases R and C of the [exact reduction](TERMINAL_SELECTION.md).
In R the gcd of all length differences is one, with no maximum
degree assumption. In C it is one unless the original cubic
graph is bipartite, when it is two. One signed identity cannot
force an individual length $2^k-2$. A possible next step is to
extract many choices on disjoint parts of one terminal path and
bound both the extreme lengths and the gaps. Neither reduction
implies every minimum counterexample has the girth-ten covering.

## After three-face paths

[Packet 031](../research/boundary031/README.md) settles the
first mixed case below for arbitrary numbers of each piece.
In a finite simple cubic graph of girth ten suppose all ten-cycles
cover each edge one to three times and at each vertex some turn
is missing. Assume that there is no simple dyadic cycle. In each
connected component the graph $H$ of exact three-edge intersections
of ten-cycles must contain an isolated edge and two adjacent
degree-two vertices. Every selection must satisfy
$n+80\le24(U+E)$ in the notation below.

**Target at packet 031.** Rule out such a connected graph
with an isolated pair alongside paths on at least four faces
or rings of at least seven faces. The first target is to allow
four-face paths in any mixture with shorter ones. Four consecutive
faces admit just two situations by the [return test](../research/boundary031/chains/four.md).

* With disjoint ends the four faces have 28 vertices and eleven
  marks, three centers, two inner singletons and six outer
  singletons. Both relative positions of the short gaps matter.
  In a longer path a mark can lie inside the next wide contact.
  The grouping rules require a fresh proof at a cut of this kind.
* With intersecting ends they form a whole component on 26
  vertices. Only four twist assignments survive. Each such
  component forces six exterior neighbors among isolated faces
  and isolated pairs, with no reuse. If there are $C$ of these
  components and all others are isolated faces or pairs,
  $4T\ge3C+8+(e+h)/2$ in the selection notation. This still
  allows sufficiently many isolated pairs.

For components of order four, first control all multiple links
incident to the new pieces and the new short balanced circuits.
Counting a single promising detour per position is insufficient
when another part of the lift can meet its interior. In packet
031 the [square proof](../research/boundary031/squares/) keeps
both incident choices at the same position and the [long proof](../research/boundary031/segments/)
bounds interference with an entire chain of detours.
[Lean](../Erdos64/MarkSelection.lean) supplies a general way to
choose and realize three detours given the conflict and freshness
hypotheses. Establish those hypotheses on the actual lift.

In longer components, [overlapping link spans](../research/boundary031/chains/)
in an interval of degree-two faces require at least sixteen faces
and four links. On rings the interval must omit at least two
faces. This restriction does not cover arbitrary intervals that
include path endpoints. The general problem also requires a
separate argument outside the degree, girth and contact assumptions.

## After grouping isolated pairs

[Packet 030](../research/boundary030/README.md) closes the case
where the three-edge intersection graph $H$ on all ten-cycles
has maximum degree one. Keep the hypotheses of a finite simple
cubic graph of girth ten, with every edge in one to three
ten-cycles and a missing turn at each vertex. Assume no simple
dyadic cycle. Each connected component must now have both a
component of $H$ of order two and a face of degree two in $H$.
The latter belongs to a path on at least three faces or a ring
of length at least seven, never eight.

**Target at packet 030.** Exclude such a connected graph when $H$
has a degree-two vertex. The first mixed case is a single path
on three faces together with isolated vertices and isolated pairs.
The middle face has two disjoint wide runs and one singleton.
The length-three runs leave gaps of lengths one and three.
The two end faces each add a path of length seven.

The end faces cannot meet again. They could share only a
singleton edge, since they have no other wide run and the
two runs on the middle face are disjoint. The two length-seven
paths together with the two gaps of lengths one and three
would then give a cyclically nonbacktracking walk of length
18 with a repeated edge. At every join the incident edges are
distinct by the exact intersections with the middle face.
Splitting at a repeated vertex gives two positive closed walks
without internal backtracking, each containing a simple cycle.
This contradicts girth ten. Thus the whole path gives a
22-vertex block with nine exterior marks, the two centers, six
peripheral marks and the middle singleton. Test
meetings with this block at **each** grouping stage. Controlling
the links of a path of three does not cover arbitrary longer
paths, internal links, or rings.

The [selection inequality](../research/boundary030/selection/count.md)
requires $n+70\le24(U(S)+E(S))$ for every selection, with explicit
extra costs for longer paths and rings. The full selection
minimizes this objective. The [all-pair examples](../research/boundary030/selection/control.md)
also defeat every attempt to find a family independent in $H$
with minimum intersection degree three, even allowing both slot
parities. These examples have dyadic cycles, forced by using both
faces of a pair. Work with actual paths through the groups.
In particular, [the length theorem](../Erdos64/JoinResidues.lean)
assumes independent binary choices. It supplies no disjointness,
no bound on the first representative of a residue and no
automatic transfer of simple cycles from a contracted graph.

The conclusions still depend on degree, girth, coverage, cap
and missing turns. There is no reduction here bringing every
minimum counterexample to these hypotheses.

## After the isolated-pair theorem

In cubic girth ten, count **all** simple ten-cycles as faces. Assume
they cover every edge, every vertex has a missing turn and the
graph contains no dyadic cycle. [Packet 029](../research/boundary029/README.md)
forces an isolated double edge in each connected component, even
without a multiplicity cap. Both ends have two other incident edges
used by just one face each. With edge counts at most three there
must be at least ten such double edges per component. Moreover in
the graph $H$ joining faces with exact three-edge intersection, each
component of the original graph must contain an isolated pair.

**Target at packet 029.** Rule out finite closure
of the following contact system in the absence of a dyadic cycle.
The nonprivate edges form single double edges or paths with counts
$2,3,2$. Every face of degree $i$ in $H$ has $5-i$ contacts.
A shortest balanced incidence circuit has order three through six
and forces a component of $H$ of size two. Its two faces form a theta
with paths of lengths $3,7,7$. There are six marks on the long paths
and one central mark. The [two possible multiple links](../research/boundary029/pieces/README.md)
between such pieces are constrained simultaneously. Seek a balanced
circuit after grouping each isolated pair, accounting for both
kinds of multiple links and for the remaining paths and cycles in
$H$. A lift has to use disjoint arcs at each visit. The
[six-choice residue theorem](../Erdos64/OddJoins.lean) handles odd
widths and unrestricted binary choices. It does not guarantee such
choices after grouping.

**Failed local approach.** The [short models](../research/boundary029/small/README.md#what-local-tests-cannot-exclude)
allow a boundary of degree-two vertices at unbounded distance and
have infinite cubic extensions. Merely checking a larger fixed
neighborhood of these patterns cannot exclude them. In the other
direction, individual extensions can give false positives. All
eight exceptional six-face rows allow the two required partners
separately, but [none simultaneously](../research/boundary029/six/README.md).

**Other cases.** With missing turns but unbounded multiplicities,
the [center trees](../research/boundary029/exits/higher.md) have
groups of size one, two or four. Groups of four force isolated pairs.
Without such pairs it remains to handle centers with two groups of
two. With edge counts at most three but no missing-turn assumption,
[triple paths](../research/boundary029/mixed/README.md) and
[centers with all three turns](../research/boundary029/hubs/README.md)
are constrained without eliminating them. The absence of a
ten-cycle cover, other girths and higher degrees still require
separate arguments. No reduction from arbitrary minimum degree
three to this contact system has been proved.

## After the global selection inequality

In a nonempty finite simple cubic graph of girth ten without
a dyadic cycle, [packet 028](../research/boundary028/README.md)
improves the necessary inequality for **every** selection to
$$
                  n\le190U+152E .
$$
Here $U$ counts uncovered edges and $E$ is total excess over
two on the covered edges. With no repeated turns the new bound
is $n\le38U$. With full coverage $n\le152E$. All three are
written theorems using an integer certificate for neighboring
hubs. Lean separately checks a more general pruning argument
and the old implication conditional on the old unique-turn bound.

**Failed stronger target.** There are arbitrarily large
[cubic graphs](../research/boundary028/incidence/control.md) of
girth ten, with every edge on one to three ten-cycles, in which
every selection satisfies $U+E\ge n/4$. They have dyadic cycles.
Any argument from full coverage alone that guarantees the
strict reverse inequality everywhere is therefore false.

**A necessary overlap.** With every edge on a ten-cycle, a
failure requires two ten-cycles meeting in exactly a three-edge
path. Four-edge contacts alone lead to a periodic sequence of
forced pairs. In the remaining one- and five-edge case, choosing
just one face per theta does not preserve alternation of the
marks. The successful argument colors the whole theta, chooses
the circuit, then uses all three rails when needed. It allows
adjacent thetas and exhausts the circuit lengths.

**Next proposition.** Suppose every edge lies on a ten-cycle
and some pair meets exactly in a three-edge path. Prove a
dyadic cycle exists or find one selection with $190U+152E<n$.
This closes the full-coverage case by contradiction. The shared
path and the two complementary paths have lengths $3,7,7$.
Replacing a shared edge by nine edges still adds eight, but a
replacement across the three-edge path adds four and requires
a check on both interior vertices.

Start with the [multiplicity-three case](../research/boundary028/triple/README.md)
where all ten-cycles are counted and every vertex misses a turn.
The only shared components in a failure are single double edges
and double–triple–double paths. By the [incidence argument](../research/boundary028/incidence/chain.md)
there must be an incidence circuit of length at most eight or
a balanced one of length at most 16. The short circuits must
allow contacts shared by **three** faces, two using a whole
path and the third using the middle edge. Test all actual
intersections when joining the paths, since treating the three
faces as an ordinary triangle creates a spurious circuit.
This still leaves vertices using all turns, multiplicities above
three, uncovered edges, other girths and higher degrees.

## After the three-contact theorem

The next proposition in the previous entry is settled.
[Packet 027](../research/boundary027/README.md) allows all
triangles and just three shared slots at each ten-cycle.
A balanced triangle admits a 24-cycle using both arcs on
every face. After the finite exclusions, every remaining
square belongs to an isolated diamond. Any two exits of the
deleted diamonds have ordinary endpoints at distance at least
five. This spacing makes reselecting the last link of a blocked
detour possible. It gives the simple cycle in the original graph.

The [cubic application](../research/boundary027/rim/README.md)
requires only a selection of ten-cycles covering every edge
once or twice in girth ten. In a dyadic-free example, for
**every** selection the uncovered count $U$ and excess
$E=\sum_e\max(0,m_e-2)$ satisfy
$n\le2516(U+9E)$, with $m_e$ the number of selected cycles
on $e$. For a selection never repeating a turn the stronger
bound is $n\le148U$. Here $U$ counts edges. Earlier turn
counts in this record use a different convention.

**Next proposition.** In a nonempty finite simple cubic graph
of girth ten with every edge on a ten-cycle, prove that either
a dyadic cycle exists or one can choose ten-cycles with
$2516(U+9E)<n$. Equivalently for purposes of contradiction it
would suffice to produce a selection without repeated turns
missing fewer than $n/148$ edges. A first concrete case is
maximum multiplicity three on the full set of ten-cycles.
In an inclusion-minimal edge cover, each face has a private
edge. Every turn repeated on two selected faces then has an
incident edge of multiplicity at least three, since a face
must cover the third edge at its center. Investigate exchanges
along the resulting paths of repeated turns. The obstruction
is global control of the edges uncovered elsewhere in the
same exchange.

Two shortcuts fail. [Odd rings](../research/boundary027/sharp.md)
show that two shared slots per face alone cannot work. In
girth nine, the rim check admits a local set of six placements
meeting all requests, without proving these placements realizable.
The weaker girth assumption needs additional constraints.
Even the proposed cubic result would leave graphs with uncovered
edges, other girths and vertices of higher degree. The general
terminal or compatible-selection theorem is still needed.

## After the alternating ten-cycle theorem

[Packet 026](../research/boundary026/README.md) rules out an
entire pattern in any dyadic-free graph. Suppose a finite
nonempty family of ten-cycles meets only in individual edges
and their endpoints. Each member shares five alternating edges,
each with exactly one other member. Then three members must
intersect pairwise. In particular, the cubic girth-ten case
with one or two ten-cycles per edge and double edges forming
a perfect matching now requires a triangle in the intersection
graph. Here “double” counts ten-cycles on a simple edge.

**Next proposition.** Remove the triangle-free assumption from
the alternating ten-cycle theorem, initially allowing just one
triangle in each connected component of the intersection graph.
A shortest balanced circuit can itself be a triangle. With
short arcs all three and joining bits all one it admits lengths
12, 14 and 18, so independent increases by eight alone fail.
A different balanced circuit or a detour changing the residue
is necessary for that pattern. Even a proof allowing every
triangle would still require a separate argument in graphs
with missing contacts, longer shared paths or no such collection.

## After simultaneous extension of four-miss faces

[Packet 025](../research/boundary025/README.md) excludes a whole
radius-two neighborhood of four-miss ten-cycles. The 214 cores
reduce to 66 candidates by consistency on neighboring ten-cycles.
In every one there is a vertex on a neighboring ten-cycle whose
third edge can occur on no ten-cycle, contradicting the required
four separate centers. Thus **a face with five or more misses
is unavoidable** in each component of intersecting ten-cycles.
The [new global bound](../research/boundary025/charge/README.md)
is $46U\ge15n$ in any cubic graph of girth ten avoiding 16 and 32.

**Precise remaining proposition in this branch.** Show that a
finite simple cubic graph of girth ten with no dyadic cycle and
`OneDeficitBound` at its order cannot have $46U\ge15n$. Equivalently
for this purpose, it suffices to force **one** radius-two ball
of faces with at most four misses per face in such a minimum.
Either statement now contradicts an independently checked lower
bound. Neither has been deduced from minimality.

**Next use of the new obstruction.** Start at a face with at least
five misses. Record all six-port [star alternatives](../research/boundary025/surgery/README.md)
at its centers, with the *same* exterior ports when stars overlap.
In the case of paired returns on common intervals closing to 17
and 10 or 18, [the interval argument](../research/boundary025/overlap/PREFIX.md)
forces a meeting across four distinct endpoints or a second
meeting after divergence at a common endpoint. Cut at the first
and last such meetings and test the two reroutings against the
forbidden totals, checking simplicity. The other cases still
include higher powers, different return intervals, and disjoint
cycles satisfying the sums in the star alternative.

The [control family](../research/boundary025/control/README.md)
refutes an absolute power cutoff for all two-pair repairs under
only local cubicity. Even simultaneous success of all 384 tests
does not control the unused degrees. The [Lean endpoint theorem](../ExitChallenge.lean)
imposes choices also at pairs far from the face. The
[projection result](../research/boundary025/projection/README.md)
can avoid one specified odd cycle in every projected interval.
A useful stronger target is to exclude enough odd cycles at once
to force a simple projection at **every** possible dyadic length.
The irregular branch and other girths remain separate issues.

## After the ten-cycle census and joint path test

[Packet 024](../research/boundary024/README.md) improves the previous
$n/21$ to $729n/2861$. **An upper bound of $n/4$ now suffices** in the
cubic girth-ten branch of the one-deficit minimum. Here $U$ counts
turns missing from all ten-cycles, and minimality requires all of them
to admit both exterior lengths. The local version is also useful.
A proof that some ten-cycle has at most three missing turns centered
on it would contradict [the contact census](../research/boundary024/density/README.md).

The two exterior paths at one missing turn can coexist at the
same power. This happens at every missing turn of the 52-vertex
example, which is subcubic and fails the [all-pairs test](../research/boundary024/exits/README.md).
The 1,666-vertex lower bound applies only to extensions of that
particular example. There is no proof that all four-miss cases
contain it.

**Next joint test.** On a single ten-cycle use the four forced
misses to compare [the repairs at consecutive edges](../research/boundary024/surgery/README.md).
A repair across a pair of deleted vertices can give disjoint
paths on all four remaining contacts. Can such paths avoid
all forbidden totals while the neighboring repair also has
to work? If the disjoint alternative fails, track the common
three-edge continuations through the two-by-two tables. The
[17-cycle estimates](../research/boundary024/overlap/README.md)
also force witnesses at least 33 unless many short odd cycles
are present. They do not currently force these witnesses on
the same turns as the ten-cycle misses.

For larger girths the [two-step projection](../research/boundary024/minima/README.md)
gives a second route. A dyadic cycle in the projected graph
with no pair of consecutive middle labels on any induced cycle
would lift simply. Finding it is open. None of the counts above
eliminates the irregular case of the terminal reduction.

## Missing turns after the multiplicity bound

[Packet 023](../research/boundary023/README.md) forces
$\lceil n/21\rceil$ uncovered turns in every cubic graph of girth
ten avoiding 16 and 32, regardless of eleven-cycles. A vertex has
three turns, so these involve at least $\lceil n/63\rceil$ centers.
In a cubic one-deficit minimum each such $x,v,y$ requires two simple
$x,y$ paths outside $v$, of lengths $Q$ and $R-1$ for powers of two
$Q,R\ge16$. Can the set of turns admitting both paths but no
dyadic cycle be bounded by less than $n/21$ in such a minimum?
An upper bound would contradict the missing-turn theorem at this
girth. Each path is individually simple. Uncontrolled intersections
prevent concatenating them.

A second target, applicable beyond girth ten, is to find nonnegative
weights on shortest cycles giving positive coverage with largest
turn weight at most three times the smallest **at each vertex**.
The weighted theorem would then force a dyadic cycle at girth $P+2$
for $P\ge8$ a power of two. Missing turns already preclude those
weights. Neither test treats arbitrary girths or degrees.

## After the exterior and shortest-cycle tests

**General problem.** Can the paths forced at uncovered turns in a
minimum be made compatible? A turn is a pair of incident edges.
For a power of two $P\ge8$ and girth $g=P+2$, the
[local theorem](../research/boundary022/general/CONTACTS.md) shows
that in a cubic failure every vertex outside all $(g+1)$-cycles
lies within three steps of a turn on no shortest cycle. In a cubic
[one-deficit minimum](../research/boundary022/README.md) each such
turn is on cycles of lengths $Q+2$ and $R+1$, for powers of two
$Q,R\ge2P$. The two paths outside the turn may intersect and their
powers may differ. Test the first and last intersections against
[forced continuations](../research/boundary022/general/README.md)
on neighboring shortest cycles. A proof for this case would still
need extensions to other girths and degrees.

**The 17-link problem.** Prove that every finite simple graph of
minimum degree three containing either 92-vertex configuration has a
dyadic cycle, without a bound on its order. The isolated configuration
itself fails this conclusion and leaves 58 degrees missing.
[The ball estimate](../research/boundary021/reduce/README.md)
excludes orders below 355. To remove that cutoff, one needs an
argument about returns from the exterior beyond the guaranteed
disjoint balls. Merely counting the forced vertices permits larger hosts.

**Four occupied positions.** Under the simple two-edge link hypotheses
of [packet 021](../research/boundary021/README.md), a failure requires
a paired circuit with visits $x,y,x,y$ in cyclic order, for distinct
pentagons $x,y$. Such a circuit has at least 18 links. A repeated
17-link circuit would force an alternating one meeting it with at
least 244 links and 23 distinct repeated pentagons. The
[overlapping return test](../research/boundary021/surround/CLEAN.md)
handles a chain with otherwise disjoint interiors. The next step is
to permit intersections across the chain while retaining a **simple**
cycle of the calculated length. These link hypotheses are additional
structure and have not been deduced from minimum degree three.

## After parallel links and the circuit switch

[Packet 020](../research/boundary020/README.md) closes the parallel
two-edge case and allows outside vertices shared by arbitrarily many
blocks. Its [deletion rule](../research/boundary020/BOUNDARY.md)
applies to **every** choice of one neighbor at each position
on separated pentagons. In a triangle-free minimum, any $p\ge3$
such pentagons require at least $p+8$ distinct outside neighbors,
less one if the exceptional vertex occurs on them.

**Next local proposition.** Take disjoint pentagons, exactly four
occupied positions on each, and two-edge links between distinct
pentagons using distinct positions and disjoint interiors off the
blocks. Is a dyadic cycle forced even when the circuits formed
by pairing positions $12,34$ revisit the same pentagon? Begin
with a simple graph of links. For every connected
set of $r$ circuits of total length $N$ touching $e$ blocks twice,
[the switch](../research/boundary020/four/REPEATS.md) attains
$3N+r-1+3k$ for $0\le k\le N-2e$. The [switching theorem](../research/boundary020/four/README.md)
settles every case where each circuit visits distinct pentagons,
including repeated meetings between different circuits. Even in
the remaining graphs, two individually simple circuits can meet
at most twice in a failure. A [simple near path](../research/boundary020/four/PATH.md)
edge-disjoint from a near ring also meets it at most twice.
[Every repeated circuit](../research/boundary020/four/WORDS.md) in
a failure needs at least 17 links. At equality the nonalternating
case forces a central five-ring with two six-ring leaves. Their
isolated union fails, so use the other straight pairs at the 13
singly visited blocks to force a joint witness. A center meeting five
other circuits with lengths and multiplicities in the stated
range is already excluded. When $N=2e$ the progression is a
singleton. Look for a partial traversal of a repeated circuit
that frees positions for length changes while keeping its paths
disjoint. The [controls](../research/boundary020/control/README.md)
show that two missing positions everywhere with parallel links
can fail.

**Global obstruction.** Force suitable pieces and routes from
minimum degree and minimality. The pentagon proofs require actual
positions, a supply of usable contacts and control of intersections.
Triangle-free graphs with no pentagons still occur among the graphs
to be treated. A local exclusion cannot by itself give the global
proposition below.

## After the contact tests

[Packet 019](../research/boundary019/README.md) adds
[four Lean results](../ContactChallenge.lean) on exterior paths.
The overlapping split gives a path from **each chosen** contact
to one other contact, even with one degree deficit elsewhere.
The hypotheses include the smaller-order bound. One prescribed
path for each pair still does not force a common power or
compatible intersections. The [59-vertex extension check](../research/boundary019/control/HIGH.md)
requires at least 21 new neighbors when the control has minimum
ambient degree three on its vertices. A general minimum need
not contain that particular graph.

**A simultaneous obstruction now closed.** In the
[ordinary pentagon system](../research/boundary019/plain/README.md)
with two-edge links, the exceptional orders $(4^a-1)/3$ from the
first two returns are odd. By taking the other exit at the
penultimate vertex, the [three-cycle argument](../research/boundary019/plain/TURNS.md)
forces three comparisons of even total order. This settles that
whole system with a simple link graph and the stated coverage.
It gives no automatic partition of a minimum.

**Next global proposition.** In the one-deficit minimum force a
ring of distinct pieces of the partition below, with simultaneously
usable internal paths giving a dyadic total. The
[polynomial bound](../research/boundary019/many/POLY.md) treats
one particular small-block family after contracting triangles.
The [all-scale bound](../research/boundary019/many/SCALES.md)
still needs diameters and a supply of links on one scale.
Four near-antipodal turns on 33-position blocks miss all powers.
The minimum can also lack triangles altogether. The local proposition
would not by itself settle this global one.

## Direct returns and exterior paths

[Packet 018](../research/boundary018/README.md) proves that
every shortest cycle and every original optimized block has a
direct edge to a disjoint cycle and a return avoiding both ends
of the edge. This forces four simultaneous cycle lengths locally.
The disjoint cycles can depend on the first block. They need
not belong to one common packing.

For a shortest cycle and a component of its deletion, the
[split test](../research/boundary018/README.md#2-all-partitions-of-the-contacts-of-a-component)
is another concrete target. For a split without a central edge,
cut every dyadic extended path and avoid cutting both members
of every disjoint pair with dyadic total. An admissible split
doing this contradicts minimality. The triangle case forces one
path for each contact pair in a cubic minimum. The
[control](../research/boundary018/control.py) shows why three
different powers and the existence of returns alone do not
suffice. It loses the exterior degree bound. Even the [stronger control](../research/boundary018/TRIPLES.md)
has paths of lengths $P-2,P-1,P$ for each pair, yet its 191
cycles all miss powers of two. A next step is to use degree
three at every noncontact and degree two at the three contacts
in the deletion to constrain intersections of the prescribed paths.

## Continuation after simultaneous replacements

[Packet 017](../research/boundary017/README.md) continues from
[be86e2d](https://github.com/Bropdrop/erdos64-lean/commit/be86e2dcde3b96bdaeb49603dca588765c8a2093).
High-degree endpoints no longer prevent a linear matching of
dyadic links between distinct cycles if short cycles can be changed
while preserving the number packed. The [exchange proof](../research/boundary017/EXCHANGES.md)
does not preserve minimal total length among maximum packings.
For a fixed sufficiently large cutoff it gives disjoint linked
pairs of bounded cycles. A maximal collection of such pairs has
a spanning forest attached at its individual vertices, with an
exponential tail on tree sizes.

**Sufficient proposition still open.** In the one-deficit minimum,
choose this partition into connected pieces, each containing two
cycles and their joining path. Force a cyclic list of distinct pieces
with a connecting edge per transition and a simple path inside each
piece joining the actual incoming and outgoing contacts. Require
the edge count plus the sum of those path lengths to equal a power
of two at least four. For two pieces use different connecting edges.
All the paths will then lift simultaneously by disjointness.

**Next test.** For a fixed joining path, delete its vertices and
test connectivity between the residual cycles. The
[separation inequalities](../research/boundary017/RETURNS.md) force
a disjoint return at length one, and at length two unless a particular
separation around the exceptional vertex occurs. At lengths four
and eight the intermediate contacts can miss a whole side. Apply
the inequalities to both sides, varying the path and the replacements.
Even when a return exists, its length and its two actual contacts
must give a dyadic total for some joint choice. Taking a matching
alone gives no such ring. The [mixed-block proof](../research/boundary017/window/README.md)
uses more linked contacts per block than are currently forced.

## Continuation after weighted descent

Branch `research/odd-descent` starts at
[2c3c4d2](https://github.com/Bropdrop/erdos64-lean/commit/2c3c4d2521461087fef6efc1c902861df33a84b1).
See [packet 012](../research/boundary012/README.md) and the
[verification record](../verification/research013/README.md).

**The missing proposition.** In the [one-deficit minimum](TERMINAL_SELECTION.md)
take the specified root $r$ and terminals $N(r)$. The required
contradiction is a simple path of length $2^k-2$ for $k\ge2$
between distinct terminals in the deletion. It suffices to
force a dyadic cycle in the minimum, since any such cycle avoiding
$r$ would contradict dyadic avoidance in the deletion.
One can also work towards a stronger assertion in a minimum with
total deficit at most **two**. An ordinary counterexample would
ensure existence of both minima. Properties proved by comparing
orders with the latter allowance cannot simply be assumed for
the one-deficit minimum.

**A concrete sufficient step.** In a hypothetical minimum, choose
a cycle of least odd part $m$ and largest length $mM$ for that
odd part, with $M=2^s$. If a family of edge-disjoint arcs admits
independent simple shortenings with savings $d_i$ and
$\sum 2^{v_2(d_i)}\ge M$, the [Lean theorem](../DescentChallenge.lean)
gives a simple cycle with smaller odd part. The alternatives must
satisfy the tag and minimum length conditions. In particular,
outside interiors must be disjoint. For $m=3$ the signed theorem
also works with changes of either sign, exact weights at most $M$
totaling at least $2M-1$, and every increase at most three times
its weight. The alternative of a $6M$-cycle contradicts maximal
length at odd part three. All of these tests apply to a single
compatible family. Separate choices attaining the best lengths
at incompatible contacts cannot be combined.

**New restrictions on any failure.** On every cycle minimizing
the odd part there is a vertex with no incident chord of span
two through nine, lying outside all shorter arcs of chords of
span $1+2^j$ with $j\ge4$. There are
[quantitative lower bounds](../research/boundary012/FORCING.md#how-many-vertices-must-have-other-contacts)
on the number of these vertices. At a vertex of degree at least
three some other chord or edge leaving the cycle is compulsory.
The [sharp bound](../research/boundary012/CROSSING_LOG.md) on
coverage by chords saving powers of two of at least four is
attained with degree-two vertices. Any improvement there must
use additional information.

**Next test.** For every component off the chosen cycle, keep
all its edges to the cycle. For two contacts in one component
a simple path inside it, with the two attachment edges, offers
a replacement. Paths chosen in different components have disjoint
interiors. Optimize jointly over the arcs, those paths, direct
chords and the choice among tied cycles. If the available changes
remain below the thresholds, seek a smaller graph of the same
deficit allowance with a uniform power-of-two subdivision inside
the minimum, or force the terminal path directly. Neither the
existence of this reduction nor enough changes has been proved.
The [random construction](../research/boundary012/parity/RANDOM.md)
shows why testing only a fixed neighborhood of a short cycle or
requiring a uniform double from local avoidance cannot suffice.
Those examples do contain longer dyadic cycles.

In the [two-deficit minimum](../research/boundary012/parity/MINIMUM.md)
every bipartite subgraph of order at least ten has deficit at
least eight, and every deletion of one vertex or two edges leaves
an odd cycle. [Rotations](../research/boundary012/bridges/README.md)
give additional simultaneous constraints on longest paths starting
at a terminal, including for degrees above three. They do not yet
rule out every terminal configuration.

## Continuation after the odd part reduction

Branch `research/anchor-choices` starts at
[b6a28e5](https://github.com/Bropdrop/erdos64-lean/commit/b6a28e5b66a6fdcaaeb2aa209b6714f720369575).
[Packet 011](../research/boundary011/README.md) and the
[verification record](../verification/research012/README.md) separate
the two Lean developments from the new written arguments.

**Exact goal.** Take the [minimum with deficit at most one](TERMINAL_SELECTION.md).
After deleting its degree-two vertex, or any vertex if it is cubic,
force a simple path of length $2^k-2$, $k\ge2$, between two distinct
terminals. The alternative is to contradict the existence of this
minimum directly. A triangle or a six-cycle alone leaves odd part
three, regardless of the number of uniform doublings.

**What a minimum must avoid.** It has no bipartite subgraph on at
least two vertices with deficit at most three. A subcubic bipartite
subgraph containing a cycle has deficit at least six, with equal
part sizes required at six. Thus making a cubic minimum bipartite
needs at least four edge deletions. Making any minimum bipartite by
deleting one vertex requires degree at least seven, with the
[neighbor constraints](../research/boundary011/ONE_VERTEX.md).
This supersedes the remaining single-edge branch in older notes.
The [arbitrary-degree polynomial proof](../research/boundary011/POLYNOMIAL.md)
and the three-color step are written mathematics. The
[formal parity test](../ParityChallenge.lean) covers cubic columns
and explicitly assumes `OneDeficitBound` for its graph conclusion.

**What fails.** Minimizing the order of a graph represented by
uniform subdivisions need not make its shortest cycle dyadic,
as [the cubic control](../research/boundary011/PARITY.md#a-concrete-stop-for-uniform-compression)
shows. Also, two individual tree distances can each be attained
without being [jointly attainable](../research/boundary011/trees/JOINT.md).
These objections survive taking the best separate total. The
shared-vertex example has minimum degree two. It cannot disprove
a degree-three theorem. A six-cycle alone shows why the balanced
deficit-six boundary needs additional information.

**Next structural test.** In the minimum choose a longest cycle $C$
among cycles whose length has least odd part $m>1$, and write
$|C|=mM$ with $M$ a power of two. Examine paths between contacts
of $C$ with interior off $C$. A disjoint set of replacements of
edge-disjoint arcs, all shortening them by $d_i>0$, would contradict
minimality of $m$ if $\sum 2^{v_2(d_i)}\ge M$. The [signed
version](../research/boundary011/DETOURS.md) also allows increases.
For $m=3$ test the mixed bound first, including longer replacements
whose increment has odd part one or three. To finish this way one
would need to force sufficient **compatible** changes or show that
every failure gives a smaller graph with a uniform lift. Other
sufficient tests include the [Lean route theorem](../RouteChallenge.lean)
and [hexagon and larger block arguments](../research/boundary011/THREE_BLOCKS.md).
No result here forces that disjunction.

## Continuation after the pentagon theorem

Work began on `research/triangle-free` from
[537b60e](https://github.com/Bropdrop/erdos64-lean/commit/537b60eee1d4c09b3af030b81ee5104fbb321193).
The [formal theorem](../Erdos64/PentagonCover.lean) ultimately allows
triangles and arbitrary degrees. It forces a simple dyadic cycle
from a local system of linked pentagons. In particular it gives the
terminal path for any spanning pentagon factor and deficit at most
one when the root deletion is dyadic-free. [Packet 010](../research/boundary010/README.md)
separates this proof from additional written results.

**Exact remaining goal.** In a connected dyadic-free graph $K$ with
two degree-two terminals and all other degrees at least three, or
three degree-two terminals and all other degrees three, force a
simple path of length $2^k-2$ between some two distinct terminals,
$k\ge2$. The [equivalence](TERMINAL_SELECTION.md) explains why one
may assume the one-exception minimum for a proof by contradiction.
Writing $B$ for the graph with the root restored, every usable
decomposition must either supply a dyadic cycle in $B$ or yield a
contradiction with that minimality.

**No supplied blocks.** Under the size and local sparsity inequalities
of [extraction](../research/boundary010/heptagon/EXTRACTION.md) we
can construct the cycles and connectors in $B$ itself. Opening the
result at the root is justified by the absence of any dyadic cycle
in $K$. Applying the argument inside $K$ gives the packing constraint
in section 5. The first version used only an additive allowance on
edge excess. [Small-radius pieces](../research/boundary010/heptagon/THRESHOLD.md)
show that version was vacuous. The revised linear allowance is
[attained by typical cubic graphs](../research/boundary010/heptagon/NONVACUOUS.md).
The constants do not settle all orders below that asymptotic regime.

**Forced spanning decomposition.** [Cycles with attached trees](../research/boundary010/heptagon/ANCHORS.md)
now constructs a spanning subgraph in every hypothetical failure,
including irregular R. With $n$ vertices, each cycle has length
$O((\log\log n)^2)$ and the mean attachment depth is $O(\log\log n)$.
For sufficiently large subcubic failures a constant fraction of the
corners admit pairwise disjoint links of length $O(\log\log\log n)$.
Use the matching or the simultaneous bounded-indegree choice in that
proof. The matching is among roots of trees. Its role differs from
the simultaneous contraction test on edges of the terminal graph.

**Next sufficient step.** Record all edges between distinct trees.
Find a circuit on $m$ distinct roots (two parallel edges are allowed)
such that $m+\sum_i d_{T_i}(x_i,y_i)=2^k$, $k\ge2$, using the
actual entry and exit vertices in each tree. This gives a simple
cycle in the original graph, hence the required terminal path if the
root deletion is dyadic-free. The sum of the two depths overcounts
when their paths to the root overlap. A shortest-first packing limits
links within a cycle and between comparable cycles. The existing
selection does not ensure enough different destinations on a common
length scale. A useful next test is to account for links between
different scales using the spacing inequality in the decomposition
proof. The irregular case still requires control of links at roots
with several children.

**Small dense regions.** [Minimal violations](../research/boundary010/heptagon/CORES.md)
already give connected induced subdivisions with chain lengths
$O(\log\log n)$ in every sufficiently large failure. Each component
in the terminal graph has at least two degree-two vertices. In the
cubic case each such vertex has exactly one third edge in the graph
with the root restored. In R it may have several. For a selected pair
of attachments, use the actual set of lengths $A$ of simple internal
paths and the set $B'$ of simple exterior paths with the same ends.
Forcing any power of two in $A+B'$ gives a simple cycle. The exterior
paths must use no internal edges and meet the component only at their
ends. For multiple paths the pairing must be one circuit. A connected
cubic graph with each edge replaced by three edges shows that even a
minimal density violation can have only cycles divisible by three.
The exterior incidences are indispensable in that example.

**Other constraints.** At girth at least ten the [ball repair
test](../research/boundary010/patch/MATCHINGS.md) reduces simultaneous
coverage to the pairs supporting both shifts and to systems of
disjoint paths. A repair defeating every single record still needs
to exclude every multiple-path record at every power. At girth at
least six in C there are [more than $n$ uncovered turns](../research/boundary010/shell/STRICT.md).
They force detours of length $P\ge8$ in root deletions. Their
lengths are two too large for the desired terminal closure at that
power. The exact remaining goal therefore still requires a new argument.

## Continuation after terminal transfer

This branch starts at [3bb8f9c](https://github.com/Bropdrop/erdos64-lean/commit/3bb8f9ca73dd979917e512544d21da951228d294)
on `research/residual-selection`. The latest step uses structural
minimality directly. The [terminal theorem](../Erdos64/TriangleReduction.lean)
rules out a proper partition into triangles and singletons where
no interclass edge joins vertices that each branch to two other
classes. In that setting the simple $2^k-2$ path is forced in the
induced graph, regardless of coverage. [Packet 009](../research/boundary009/README.md)
distinguishes the formal proof from the written extensions.

**Remaining target.** For the two minimum cases in the
[terminal formulation](TERMINAL_SELECTION.md), force the path even
when every proper partition has adjacent branching vertices or no
triangle exists. No other hypothesis has replaced the missing-path
condition. The path must connect distinct terminals, be simple and
have length two less than a power of two at least four.

**Next test.** On a chosen quotient cycle, the losses from coincident
contacts can be compensated anywhere on the cycle. It suffices to
find a dyadic quotient cycle with at least as many visits admitting
a detour as visits with coincident contacts. The [signed edge
inequality](../research/boundary009/global/README.md) gives another
test after contracting a matching and deleting spare edges. A
triangle-free graph has no triangle detours. The [hexagon restrictions](../research/boundary009/hexagon/README.md)
give a concrete next case there, including simultaneous tests on
disjoint exterior paths. The case of an arbitrary nonbipartite
exterior is still open. The two controls in packet 008 continue to
rule out relying on incidence counts or local degree data alone.

## Continuation after residual selection

This work started on `research/residual-selection` from the clean
`research/path-intersections` checkpoint
[1a73b02](https://github.com/Bropdrop/erdos64-lean/commit/1a73b028732da0409b1cf7c3541fbcebd7db024a).
[Packet 008](../research/boundary008/README.md) and the independent
[residual comparison](../residual-comparator.json) are the next
results. They preserve both degree cases. No global solution or
mathematical priority claim is made.

The preselection question below is settled in the needed form.
Two fixed edges suffice in the worst case. The original count can
fail when both terminals are on triangles, but deleting a blocked
terminal first still forces cycles at every extension. The written
argument for restriction to this deletion is in [the construction](../research/boundary008/ports/README.md).

**Exact remaining proposition.** In a connected dyadic-free graph
with either two degree-two vertices and all others of degree at least
three, or three degree-two vertices and all others of degree three,
some two of the degree-two vertices admit a simple path of length
$2^k-2$, $k\ge2$. The [equivalence](TERMINAL_SELECTION.md) explains
why this would settle the general problem.

**Next sufficient step.** In both minimum cases, choose a qualifying
preselection $A$ and a containing admissible matching $U$. For every
$X$ between them with an old survivor and no new witness, find a
nonempty $T\subseteq U\setminus X$ for which every nonempty
$Y\subseteq T$ leaves some switch of $T$ untouched by all new
witnesses at $X\cup Y$. The escape theorem would then supply **one**
matching with no witness at any power. Do not allow $X=U$ to pass
silently. First show every initial witness has a mark in $U\setminus A$.

The [hexagon and terminal path cases](../research/boundary008/ports/MARKING.md)
give this first step. A concrete next test is to use both alternating
pairings on an induced hexagon at girth six. Each requires disjoint
exterior paths on $j$ pairs of ports with total length $P-j$,
$1\le j\le3$, $2j<P$. A full-cut witness can also be found missing
any prescribed hexagon vertex. Use the missing $P-2$ terminal paths
to try to rule out their coexistence, or find **one** allowed set of
edge deletions hitting all full-cut witnesses. The
[deletion theorem](../Erdos64/EvenDeletion.lean) makes the latter
sufficient even without an escaping matching. This is a restricted
case. In R the [large-block bound](../research/boundary008/routes/BLOCKS.md)
still permits a single large 2-connected block of unbounded degree.

**Failed shortcuts.** The [15-vertex graph](../research/boundary008/controls/README.md)
has all matching witnesses and the desired terminal paths. The
degree pattern and cycle exclusion inside the terminal graph alone
cannot contradict coverage. The [53-vertex graph](../research/boundary008/capture_example/README.md)
shows that rank and layer counts together can miss one escaping
choice. A clear terminal need not stay clear under arbitrary changes
of graph, and triangle compression can create 4-cycles. None of
these examples is a minimum counterexample.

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

## Continuation after the path and separator results

Branch `research/path-intersections` started at
`990a179cec0950ed605397e30ba26405d921ecf4`. See the
[dated proof and packet record](../verification/research008/README.md).
This work further constrains simultaneous witnesses. It leaves both
general selection and the original conjecture unresolved.

**A sufficient target with arbitrary degrees.** Let $H$ be finite,
simple, with exactly two nonadjacent degree-two vertices $x,y$,
all other degrees at least three, and all neighbors of $x,y$ cubic.
Suppose every nonempty proper induced subgraph has total deficit at
least three. Prove that $J=H+xy$ has a simple dyadic cycle avoiding
$xy$. The [selection of such an open graph](../research/boundary007/rooted/README.md)
from any ordinary counterexample uses only deletion, so such a cycle
would contradict the original assumption. The completion is
[3-vertex-connected](../Erdos64/SeparatorPair.lean) even at high
degrees. A counterexample to this stronger problem alone would leave
the ordinary problem open if its completion had dyadic cycles.

**What to try next.** In a minimum by order and then size among
dyadic-free graphs of deficit at most two, delete both terminals.
The four lost incidences let us [prescribe every simple three-edge
path](../research/boundary007/rooted/ROUTES.md) centered at $xy$ in a
cycle of length four or $P+2$. Also each first edge separately is
available on a dyadic path between the terminals. Find a contradiction
from these constraints on the same graph, especially when $J$ has no
nontrivial three-edge cut. One concrete sufficient step is to find
one matching of edges outside triangles in **$H$** such that for every
simple cycle of length $L$ in $H$ the number of selected edges differs
from $L-2^{\lfloor\log_2 L\rfloor}$ or a selected edge is a chord.
The open graph still obeys the matching obstruction by the deficit
calculation in the same note. If a matching cut with three links exists,
the [exact seven-selection test](../research/boundary007/cuts/THREE.md)
includes even witnesses and selected chords. At two links, apply the
[all-scale length bound](../Erdos64/RunBound.lean).

**What fails.** The [degree-two controls](../research/boundary007/controls/README.md)
block every admissible matching while avoiding all dyadic cycles. Even
the [minimum-degree-three controls](../research/boundary007/cuts/BARRIER.md)
attain the layer lower bound with interval spectra while all their
dyadic cycles stay inside attached blocks. The latter violate criticality,
and the former have too many deficient vertices. The separator theorem
explains why the block construction cannot itself be a critical completion.
Neither control rules out selection under all the required hypotheses.

**Finite frontier.** The [three-terminal result](../research/boundary007/finite/README.md)
reaches order 88 for subcubic bipartite graphs with deficit at most
three, with both roots checked. The first possible reduced order is
89. A cap-48 pilot checked only one root. The irregular case with a
six-cycle is not covered by that enumeration. The separate no-six-cycle
proof allows arbitrary degrees above three and at most three degree-two
vertices through order 234, with minimum degree at least two.

## Exact target after separating the two choices of minimum

[Terminal selection](TERMINAL_SELECTION.md) is a written equivalence
using the minimum with deficit **at most one**. It preserves both
the two-terminal irregular case and the three-terminal subcubic case.
For a connected dyadic-free graph in either class, force a simple
$2^k-2$ path between two terminals for some $k\ge2$. Failure in
either class constructs an ordinary counterexample.

The original proposal was to preselect $t-1$ admissible, disjoint
edges incident to terminals in a minimum failure, with $t$ the terminal
count. Each such **edge** saves one unit of deficit on contraction,
even one joining two terminals. This rules out path-only witnesses for
all extensions of the preselection. For a family of auxiliary blocks,
bound the number of surviving positive residual vectors on the top
$h$ layers strictly below $h$, where every original cycle witness meets
at least $h$ blocks in an edge or chord. The final section proves
why this would give one simultaneous escape. The universal construction in packet 008 addresses preselection.
The general shortfall remains open.
