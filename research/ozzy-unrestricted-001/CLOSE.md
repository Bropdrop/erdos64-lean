# Closing shifted paths by independent arc choices

Local checkpoint 010. A dyadic cycle is a **single simple cycle** of
length 4,8,16,… . The unrestricted conjecture is unresolved here.

## What the minimum now forces

Assume a [two-deficit minimum](CHECKPOINT.md) H exists and its
terminals x,y have disjoint neighborhoods. Suppose the entire
union U of power paths between them is one of [the three shapes](CHAINS.md).
The [new radius-seven proof](SEVEN.md) forces a nonterminal noncontact
v and a terminal t with

    dist(x,v) ≤ 7      dist(y,v) ≤ 7
    length(Q) = P−1    P a power of two ≥ 16

for a simple path Q from t to v avoiding the other terminal. The
distances are in H. **Any odd cycles in H outside U are allowed.**
The two odd cycles from [the earlier alternative](SPOKES.md) need
no longer be excluded to get this version of the path. The radius
and shortest-path conclusions in the earlier result differ.

The new theorem does not handle arbitrary power-path unions. In
particular an odd cycle *in U* precludes all three of these shapes.
The path theorem is a written deduction with finite checks.
The closing criteria below are general and use no minimality.

## A sufficient condition for an actual power cycle

Suppose Q has a return path of length d in 1,…,7 meeting Q only at
its endpoints. Their union is a simple cycle of length P+d−1. On
this cycle select edge-disjoint segments. For each choose a shorter
path with the same endpoints and otherwise off the cycle. The new
interiors must be pairwise disjoint. Let the positive savings in
some order be e₁,…,eₘ. The following two inequalities suffice.

    eᵢ ≤ 1 + ∑_{j<i} eⱼ    for every i
    ∑ eᵢ ≥ d−1

**Then H contains a simple cycle of length P.** In particular, two
unit savings and two savings of two suffice at every such d.
Two unit savings alone suffice for d at most three. The same
argument works for a cycle through only a segment of Q, taking
the actual excess of that cycle over P in place of d−1.

For the proof, the subset sums after processing each increment cover
every integer from zero through the running sum. Adding eᵢ overlaps
or abuts the old interval. Select total saving d−1. Substitute the
corresponding alternatives in the cyclic order of their endpoints.
The interior conditions ensure a single simple cycle. The numerical
order used for the subset sums can differ from the geometric order.

An odd cycle of length 2h+1 offers a unit saving if the original
route takes its h+1 arc and the other arc has free interior. It
offers a unit **increase** in the reverse situation. In particular
two internally disjoint (P−1)-paths between the same two vertices
make a cycle of length 2P−2. If two odd cycles supply independent
unit increases on it, the result is a **2P-cycle**. The odd cycles
can have different lengths. More generally use the same interval
test starting from all short alternatives and going upwards to any
power in the interval.

[CloseShift.lean](CloseShift.lean) proves these sufficient conditions
in an ordered-path formulation, building on [Splice.lean](Splice.lean).
A Route reserves the lists of arrivals of both alternatives at
each step. Its next two lists must each avoid all earlier arrivals.
The alternatives within one step may overlap. The final endpoint
counts once, including when it equals the starting point of the
circuit. These hypotheses follow in the described application by
splitting at the selected segments and absorbing each intervening
fixed piece into the preceding alternative. Fixed steps can also
be supplied separately with cost zero.

* `realize` assembles actual simple segments for each sublist of
  increments. `cover` proves the subset-sum interval.
* `close` permutes the increments independently of the walk and
  uses `switch_cycle` to return a Mathlib simple cycle.
* `close_shift`, `seven`, `close_pair` and `odd_pair` give the
  shifted and equal-length conclusions. The inputs include the
  actual Route and the numerical hypotheses. Existence of suitable
  alternatives in every minimum has not been established.

## Extending the first length

Let Q have fifteen edges and vertices 0 through 15 in order. Suppose
0 has degree two and the other fifteen vertices have degree at least
three. Either there is a dyadic cycle on these vertices, or H has
a simple path of length **sixteen** using all of them and one new
vertex, starting at 0 or 15. If no path of length three or seven
from 0 to 15 lies on these vertices, the new path can start with
**the prescribed edge 0,1**. The latter conclusion applies to the
first length in the [short-link exclusion](SPOKES.md). The new
endpoint is not prescribed. It may be the other terminal.

[check_fifteen.py](check_fifteen.py) proves the assertion by finite
exhaustion. Start with the given path and expose some additional
edges on its sixteen vertices. Look for a Hamiltonian path starting
at 0 or 15 with a last vertex of exposed degree below its lower bound.
If it has an exterior incidence, appending this edge finishes. Assuming
no extension, expose one more internal edge there, trying every
allowed nonneighbor. No additional edge at 0 is possible once it
has degree two. An insertion completing a dyadic cycle is rejected
by looking for a preexisting path of length three, seven or fifteen
between its ends.

For the prescribed version start only at 0, and reject a three-
or seven-edge 0,15 path as well. A new edge back to 0 would close
the Hamiltonian path to a sixteen-cycle. Consequently the search
never needs a second edge at 0 and all its paths start with 0,1.
Any node without an available deficient endpoint raises an error.
The checks closed 3,386 and 642 nodes respectively. This is a
statement about extension to a path, with a cycle forced if no such
extension exists. It does not convert all lengths 31,63,… to cycles.

The fixed start can fail without the short-path exclusion. Add the
edges (0,5),(2,15),(3,11),(4,14),(10,15) to Q, then attach one
private leaf to each remaining degree-two vertex other than 0. The
only endpoints reachable by Hamiltonian paths on the sixteen sites
starting at 0 are 3,4,10,11,14,15. All are already cubic before
the leaf additions. There is no dyadic cycle or 16-edge path from 0.

## Why the two odd cycles alone do not close Q

The following control has **both triangles on the long path**. Begin
with the double theta and add the two chords and the trees listed here.

    A x r B    A z s B    A p q B
    C y R D    C z S D    C P Q D
    r s        R S
    p a        P b        q c        Q d
    e a f      g b h

Give each of c,d,e,f,g,h two new children. Name one child of g
by i. Two paths of length fifteen avoiding y are

    x A p q B r s z S R D Q P b g i
    x r s B q p A z S R D Q P b g i

The distances from i to x,y are seven and five. The triangles
Brs and DRS each supply a unit shortening on the first path. Yet
the only cycle lengths are **3,5,6,7**. The paths overlap, and a
short return from i cannot avoid using the final tree edge again.
All six contact pairs have length 1,3 or 7 paths in K. All 29
eligible vertices have short shifted paths from both terminals.
Eight also have length fifteen. Every power x,y path belongs to
the original diagram.

Even requiring correct degrees arbitrarily far from the terminals
**up to any fixed distance** does not fix this local argument. For
a prescribed R ≥ 7, carry on binary branching from the six roots to
depth R+1. Join each bottom vertex by a private 3M-edge path to a
common new hub, for a power M exceeding 2(R+1)+30. The resulting
graph is 2-connected. Deleting a tree vertex leaves each separated
subtree connected to the hub. Deleting a core vertex leaves each
core component with a route to a root, including on either side
of z. Deleting an internal vertex of a long path preserves another
connection between the hub and the core. The graph without the hub
is connected.

Every new cycle or new route between old vertices using the hub has
length between 6M and 6M+2(R+1)+24, away from any power even after
adding one or two. There is no new dyadic cycle or power terminal
path. No such route affects the radius-seven tests. Descendants
at depth at least two have distance at least eight from one of the
terminals because each root has distances four and six in some
order. The graph has many degree-two vertices on the long paths,
far outside the prescribed balls, so **it fails the global deficit
hypothesis**. This is a counterexample to the local closure argument
only. It is no counterexample to Erdős–Gyárfás.

## Checks and limitations

Run the [radius-seven checks](SEVEN.md#replay) and then

    python3 -I check_close.py
    python3 -I check_fifteen.py

The direct graph tests use P=16,32,64 with odd lengths between three
and thirteen of pair sum at most sixteen. They verify 72 two-switch
examples, 144 cases with one of the switches removed and 21 interval
examples at return lengths one through seven. They also check the
double-theta control on its core and the first tree layer. The
arbitrary-depth extension above is a written argument.

Run the normal entry point from the repository root. Set up the
[OrdinaryEG dependencies](DEVINE.md#replay), set d to this directory
and use the same Lean 4.35.0 toolchain for the independent build.

    python3 scripts/verify_lean.py --fetch-cache
    cd "$d"
    build=$(mktemp -d)
    export LEAN_PATH="$build:$LEAN_PATH"
    lean -o "$build/Splice.olean" Splice.lean
    lean -o "$build/CloseShift.olean" CloseShift.lean
    for name in realize cover close close_shift close_pair seven odd_pair
    do
        printf 'import CloseShift\n#print axioms OzzyClose.%s\n' "$name" | lean --stdin
    done

The gap is a global one. We have not forced disjoint complementary
arcs in an arbitrary minimum or ruled out every other power-path
union. The order-64 certificate replay is independent.
