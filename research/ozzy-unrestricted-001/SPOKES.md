# A short-distance obstruction for all three exceptional shapes

Checkpoint 009. All graphs are finite and simple. A dyadic cycle
has length 4,8,16,… and a power path may also have length two.
A path always means a simple path.

Use the [two-deficit minimum](CHECKPOINT.md). If the ordinary
conjecture fails, take a nonempty graph H with no dyadic cycle and
total deficit from degree three at most two. Minimize order n and
then edge count among **all** such graphs. The two degree-two
terminals x,y are nonadjacent, their neighbors are cubic and the
other vertices have degree at least three. An ordinary counterexample
would imply such a minimum. The converse is not assumed.

Assume x,y have disjoint neighborhoods. Write U for the edge union
of **all** power paths from x to y in H, and L for the induced graph
on the union of their two closed radius-six balls in H. Let K be
H minus x and y. The four contacts are their neighbors.

## The result

If U is any of the [three exceptional shapes](CHAINS.md), at least
one of these holds.

* L contains two distinct odd cycles of total length at most 16.
* There are a vertex v at distance **at most six from each terminal**
  and a choice of terminal t such that v is neither a contact nor
  a terminal and, **avoiding the other terminal**, there exists a
  t,v path of length 2^k−1 but every such path has length at least
  **15**. In particular neither three nor seven is available.

In the double theta the vertex v can be taken to be B in the display
below, or by symmetry D. In the first two shapes the search may move
off U. Distances here are in H, with no avoidance constraint on the
shortest paths. The long path is in H with the other terminal deleted.
The test does not constrain every path length between t and v.

Consequently in **every** such minimum with disjoint neighborhoods
one of the following occurs.

1. A power path from x to y reaches at least sixteen.
2. L contains the stated pair of odd cycles.
3. U contains two distinct even cycle lengths at most sixteen.
4. The long shifted path conclusion above holds.

Indeed the maximum power length is at least eight by
[the long first path argument](CHECKPOINT.md). When it is eight
all of U is within four steps of at least one terminal. With 2 and 3
absent, [the classification](CHAINS.md) therefore applies.

This is a necessary condition. There is no assumption on maximum
degree, three-edge components or the order-64 computation. It does
not force a dyadic cycle in H without further information.

## Three spokes at an arbitrary vertex

Call a pair linked if it has a path **in K** of length 2^k−2 for
k at least two. We use the following general lemma.

Suppose a dyadic-free graph K has deficit at most four, two distinct
vertices i,j have degrees at most two, and v is any third vertex.
Suppose every nonempty simple graph on at most |K|+1 vertices of
deficit at most two has a dyadic cycle. Then one of ij, iv, jv is
linked.

Join a fresh vertex to i,j,v. It is cubic and two old deficits
each drop by at least one. A forced cycle must visit the new vertex.
Removing it leaves the specified link. [ThreeSpokes.lean](ThreeSpokes.lean)
proves this in `OzzySpokes.three_spokes` and checks the bound of
fourteen on a link when ij is impossible and neither other link
can have length two or six in `long_spoke`. The finite vertex set in
Lean uses an available label h for the fresh vertex. One may reuse x.

Here |K|+1=n−1 and K has deficit four, one at each contact. Two
contacts of the same terminal cannot be linked. Closing through the
deleted terminal would give a dyadic cycle. For every v in K other
than a contact, the lemma gives a link to at least one contact of
**each** terminal. Restoring the terminal gives length 2^k−1 and
avoids the opposite terminal. Moreover, for a pair from opposite
terminals an existing link would give a power path between x and y.
Thus among the contacts *not* linked to v any two must be linked
to each other, and there are at most two of them. If the only
link pairs among contacts are ab and cd, v links to both a,b or
both c,d, by `OzzySpokes.matching`. This stronger choice holds in
the first two shapes, though the check allows all four cross pairs.

## Finite exclusion of simultaneous short links

Use these labels in [check_spokes.py](check_spokes.py).

    1    x a m b y d 5 4 3 2 1 c x
    2    c x a m b y d      c 1 2 3 4 5 d      c 6 7 8 9 0 d
    3    A x r B    A z s B    A p q B
         C y R D    C z S D    C P Q D

Assume no odd pair as above, and suppose for a contradiction that
every nonterminal noncontact v within six of both terminals has paths
of length three or seven from both, each avoiding the other terminal.
Equivalently v has links of length two or six in K to a contact of
each terminal. No restriction is placed on the order, positions or
number of intersections. The two paths may use different lengths.

Start with U, allowing additional edges anywhere compatible with the
tests. In case 1 all nonterminals of U are cubic in H. In case 2 use
only the cubic bounds at a,m,b,c,d. In case 3 use them at A,B,C,D
and r,s,R,S,p,P, as justified in [CHAINS.md](CHAINS.md). Even z is
allowed extra edges in this check. Start the search at m,m,B
respectively. Each is within six steps of both terminals.

For the current v try both contact choices on each side and both
lengths independently. Extend a simple path from v one step at a time.
Every next vertex either follows an existing edge, uses a new edge
to a present vertex, or is a fresh vertex. Only one fresh label is
needed at each such step since undiscovered vertices have no recorded
incidences. The second path can use any vertices and edges exposed by
the first. Neither uses x,y. A path is discarded if it repeats a
vertex, reaches the target early or exceeds a prescribed degree.

On adding an edge between present vertices, try all old simple paths
between its ends. Each closes one new simple cycle. Reject a dyadic
cycle or a pair of distinct odd cycles with sum at most sixteen.
Keeping just the shortest odd length seen suffices, updating it
after each new odd cycle including those closed by this same edge.
Also reject any new power path between x,y using an edge outside U.
This last test can instead use [switching](SPLICE.md) at the merged
terminal w. In H/(x=y) a new dyadic cycle using this edge either
already has a lift to a cycle in H or opens to a forbidden new power
path. The alternative checker tests every old path between the new
edge's ends in the quotient. These checks enforce simplicity even
when both paths see the same vertices in different orders.

These exclusions are valid using the **local** L. In a successful
extension, every vertex on a requested link is within six steps of
the terminal at its contact, except possibly the initial v, which
was already close to both. Every initial diagram lies in L. Thus
any rejection during a partial extension would also be valid in
its proposed completion. The one extra neighbor tested below lies
within six of both.

After each pair of paths, any exposed eligible vertex still missing
a short link on either side can be chosen next. The code chooses
one by probing counts. A probe cap of 50 is used only for ordering.
If that cap is reached for the selected vertex the code regenerates
its **entire** list. A subgraph witnessing eligibility suffices since
extra edges only decrease distances. If the test would leave an
unexplored branch or run out of vertices to test, it raises an error.

In case 1 from the second pair onward, also test sites 2 and 4
when they still have degree two. Each requires another neighbor.
Try every edge to a present nonneighbor subject to the insertion
tests. If even one works, skip this pruning test for that site.
Otherwise give it a fresh neighbor. This neighbor is eligible by
the rim distances, so try all its short link pairs. Reject the
branch only if none exists. This use of the actual degree hypothesis
matters.

| Shape | First pair | Second pair | Third pair | Branches excluded by the extra degree test |
|---|---:|---:|---:|---:|
| Twelve-cycle | 26 | 19 | 6 | 11 |
| Three six-edge arms | 29 | 4 | 0 | 0 |
| Double theta | 0 | 0 | 0 | 0 |

The columns count extensions at each depth, including multiplicities,
not isomorphism classes. The final column is a subset of those nodes.
No fourth pair is needed along the main recursion. There is no limit
on the order of H. The finite claim is computer-assisted outside Lean.

## A control and other constraints

Start with the twelve-cycle in row 1 and add the paths

    m E F G H 1       H 5       G J 3       E L K H

Letters in this display are vertex names. The resulting 19-vertex
graph has only the original two terminal power paths. It has cycle
lengths 6,9,10,11,12,13,14,18, and every nonterminal noncontact
has a three- or seven-edge path from each terminal avoiding the other.
The total deficit is twelve. The checker verifies these facts separately
by direct enumeration. Thus the root shape and all these short paths
alone do not force the desired cycle.

Separate constraints apply even if there is a local odd pair.

* [Rim chords](RIM.md) force long exterior routes in the twelve-cycle
  with three chords. [Three-arm chords](THETA6.md) restrict high
  vertices and force long power returns in 40 labeled chord sets.
* In the double theta, [replacement and reconnection](ROUTES.md)
  forces one to three mutually disjoint exterior paths with total
  length 2^j−d for j at least four and d from three through ten.
  [Exact-transfer obstruction](CAPS.md) explains why one strategy
  for eliminating this case omits a possible four-edge path.

## Verification

From the repository root run the standard entry point. For the
standalone Lean build follow the [OrdinaryEG setup](DEVINE.md#replay)
and set d to this directory.

    python3 scripts/verify_lean.py --fetch-cache
    cd "$d"
    build=$(mktemp -d)
    export LEAN_PATH="$build:$LEAN_PATH"
    lean -o "$build/ThreeSpokes.olean" ThreeSpokes.lean
    printf 'import ThreeSpokes\n#print axioms OzzySpokes.three_spokes\n#print axioms OzzySpokes.matching\n#print axioms OzzySpokes.long_spoke\n' | lean --stdin
    python3 -I check_spokes.py
    python3 -I check_spokes.py --quotient
    python3 -I check_rim.py
    python3 -I check_theta.py
    python3 -I check_caps.py
    python3 -I check_exits.py
    python3 -I check_routes.py > "$build/routes.txt"
    cmp routes.txt "$build/routes.txt"

The three-spoke argument forces a power cycle in the comparison graph.
It may use a new edge. Transferring a cycle of the same length to H,
or excluding all remaining structures by other means, is open.
