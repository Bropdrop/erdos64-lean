# Global selection and the necessity of three shared edges

Write **dyadic** for a simple cycle of length $2^k$, $k\ge2$.
Throughout the main results $G$ is a nonempty finite simple cubic
graph of girth ten, of order $n$. A face is a ten-cycle, counted
once by its edge set. No connectivity hypothesis is needed.

## Two obstructions

**Selection.** In the absence of a dyadic cycle, for every selection
of faces, if $U$ counts edges on none of them and
$E=\sum_e\max(0,m_e-2)$ for their edge multiplicities, then
$$
                   n\le190U+152E.
$$
If the selection never uses a turn twice, $n\le38U$.
The [pruning proof](pruning.md) deletes at most $U+E$ faces to
reach one simultaneous selection with no repeated turn. The
[integer weights](weights/README.md) use compatible placements at
a hub and transfers between neighboring hubs. These bounds improve
the [earlier estimates](../boundary027/rim/count.md).

**Three shared edges.** Suppose every edge lies on a ten-cycle.
If **no two ten-cycles intersect in exactly a three-edge path**,
then $G$ contains a dyadic cycle. Equivalently, in a failure some
two ten-cycles must have exactly that intersection. There is no
multiplicity bound. The hypothesis concerns all ten-cycles. The
proof is a written graph argument with finite checks.

### Proof of the second theorem

Assume no dyadic cycle exists. Intersection of two meeting faces
is a path by cubicity and girth. Its length $k$ is at most five
and cannot be two since the remaining arcs form a simple cycle
of length $20-2k$. Under the hypothesis only one, four and five
remain.

1. The [four-edge exclusion](interlock/README.md) forces a
   successor at every four-edge path of intersection. An exit
   along an end would give either a 16-cycle or two ten-cycles
   with a three-edge intersection. A periodic orbit then gives
   compatible detours by the [arm](four/arms.md), [short
   period](four/short.md) and [two-scan](four/greedy.md)
   arguments. This excludes four. The [selected cover
   version](four/README.md) also works with just a subfamily
   if its only meetings have lengths one and four.
2. Group each theta of three length-five rails into a single
   block. The other blocks are single faces. By the
   [six-detour check](theta/README.md) and the
   [block proof](rails/README.md), the contact graph has degrees
   five and six. Its edges represent vertex-disjoint contacts.
   Two rail thetas may meet. Their whole alternating colorings
   define signs, and a shortest balanced circuit exists.
3. At orders [three and four](diamond/README.md) the direct tests
   and one exterior detour give a contradiction. At orders
   [five through eight](lifts/README.md), the two basic arcs
   may fail to give a witness. Allowing paths across a third
   rail and tracking the sets of 24-cycles using each contact
   resolves every case, including a possible chord.
4. For [all larger orders](rails/README.md#a-short-balanced-circuit-is-necessary)
   choose the circuit and a long induced path before choosing
   the constituent faces. A six-position residue calculation
   sets the starting length. Successive nine-edge replacements
   reach the next power of two without repeating vertices.

Thus no order is possible. This is a contradiction in $G$ itself.

## Why the selection direction is difficult

The [control family](incidence/control.md) has arbitrarily large
finite orders. Every edge is on one to three faces, but **every**
selection has $U+E\ge n/4$, and without repeated turns $U\ge3n/8$.
These examples have dyadic cycles. The selection inequality
$190U+152E<n$ cannot follow from coverage alone, even under a cap
of three. The alternative of directly forcing a dyadic cycle is
essential.

* The [incidence proof](incidence/README.md) and its
  [shorter-circuit extension](incidence/chain.md) handle families
  with odd contact widths and at least three usable contacts per
  face, with incidence girth at least ten and shortest balanced
  circuit of length at least 18. Lengths here count incidences.
* For [multiplicity at most three and a missing turn at every
  vertex](triple/README.md), using all faces, every component of the
  nonprivate edges is a single double edge or a double–triple–double
  path. This gives exactly such a contact system except for the
  girth and balance bounds. Hence a failure in this case has an
  incidence circuit of length at most eight or a balanced one
  of length at most 16.
* The [private-edge argument](private/forced.md) gives
  $n\le1596K+3344X$ for every full cover in a failure. Here $K$
  counts vertices with edge multiplicities $1,2,3$ and $X$
  counts those on some edge used at least four times. The
  [exchange](multi/README.md) bounds each turn by four and each
  edge by eight in every minimum-cardinality cover. The
  [private](private/README.md) and [heavy-edge](multi/controls.md)
  controls have boundary vertices of degree two.

## Verification and remaining problem

Run `python3 evidence/replay_boundary028.py`, together with the
[packet 027 replay](../../evidence/replay_boundary027.py).
The numerical certificates and enumeration algorithms are in
the linked directories. Each search is a finite local calculation
or an exact recurrence, independently replayable by directory.
There is no enumeration of all cubic graphs. The coverage and
lifting arguments are written mathematics.

The distinct [Lean result](../../Erdos64/FaceSelection.lean)
for more general edge families and the
[separate comparator statements](../../SelectionChallenge.lean)
verify pruning with $17(U+9E)$ gaps and the conditional
$2516(U+9E)$ bound. Neither the improved numerical certificate
nor the graph classification by intersection lengths is formalized.

The open case here has full edge coverage and some **exact**
three-edge intersection. Even settling it would leave other girths,
uncovered edges and higher degrees in Erdős 64.
