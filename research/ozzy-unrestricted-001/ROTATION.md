# Rotation endpoints and path growth

Local checkpoint 011. All graphs are finite and simple. A dyadic
cycle is one simple cycle of length 4,8,16,… . The unrestricted
Erdős–Gyárfás problem remains open in this work.

## From the shifted path to an obstruction at every power

In the hypothetical [two-deficit minimum](CHECKPOINT.md) H let x,y
be the terminals. If their neighborhoods are disjoint and the full
union U of power terminal paths has one of the three exceptional
shapes, [checkpoint 010](SEVEN.md) supplies, after exchanging x,y
if necessary, an x,z path Q avoiding y of length P−1, P a power of
two at least 16. The vertex z is within seven steps of both terminals.
Write W for its P vertices.

Fix x. If the current path ends at e, choose a neighbor p of e
on it other than the predecessor. Write the path as

    x ... p f ... e

A Pósa rotation replaces pf by pe and reverses the suffix after p.
The new endpoint is f. Allow all finite sequences, including none,
and write E for the set of resulting endpoints. Each state is still
a simple path with vertex set W and length P−1.

* A neighbor x of a reachable endpoint closes an actual P-cycle.
  A neighbor y gives an x,y path of length P, impossible under the
  three-shape hypothesis. Thus **all** of E avoid the four contacts.
* Any neighbor outside W of a reachable endpoint gives an x-rooted
  P-edge path on W plus one vertex. It avoids y and preserves the
  first edge, since x cannot be a pivot.
* Otherwise call the endpoints trapped. Then **at least four**
  vertices can be exposed as endpoints. With exactly four, H[W]
  contains a theta of three internally disjoint arms of length
  3,3,3. With five, it contains that theta or one of lengths 1,5,5.
  With six, it contains a six-cycle. Thus **at least seven** are
  needed if H[W] has no six-cycle. Both bounds are sharp for the
  rotation hypotheses. See [the controls](TRAP.md#sharp-rotation-counts).

In particular all these endpoint bounds apply to **any** rooted
path with trapped endpoints of degree at least three in a graph
without 4- or 8-cycles. They require no order bound, no upper degree
bound, no terminal structure and no parity assumption on other cycles.
If a tested path has fewer endpoints than the relevant bound and no
exterior neighbor at them, a 4- or 8-cycle is forced under the
indicated six-cycle restriction. None of this forces entrapment.

## Two cycles made of edges that change

There is also a structural statement independent of the small finite
tests. Assume entrapment, degree at least three at every e in E, and
that x is adjacent to no member of E. Let B consist of every edge
whose presence in the path changes between states, and just the
vertices of these edges. Then B is connected and

    |edges(B)| ≥ |vertices(B)| + 1.

Every rotation changes precisely two edges through a pivot, joining
the old and new endpoint by a length-two walk in B. Every changing
edge occurs in some such step. This proves connectivity, and E meets
every edge of B. Each e in E has at least two changing edges because
every edge except the predecessor can be used for rotation when e
is exposed. Every other vertex of B is a pivot in some rotation and
has degree at least two in B as well.

The first vertex r of B in the original path is never an endpoint.
The prefix through r is permanent, since its edges each have a vertex
outside B. Also r differs from x, which is never a pivot or moving
endpoint. There are further vertices beyond r and all states must
visit them.

Suppose all degrees in B are two. At e in E, in a state ending there,
both changing edges are absent since there are at least two unused
edges and each unused edge changes under rotation. The predecessor
edge is permanent. In any state with e internal, exactly one of
its two changing edges is used. At a vertex outside E in B exactly
one is used too. Indeed it is always internal with an invariant
number of used changing edges, and some rotation there exchanges
one for the other. So the path edges in B form a matching missing
only the exposed endpoint.

In this same case every two-step walk in B starting in E ends in E.
For a nontrivial turn expose its first vertex and rotate via its middle.
The pivot has only two changing edges, so the removed edge must go
to the specified third vertex. An edge internal to E would propagate
membership to all of B by connectivity, contrary to r. Consequently B
is bipartite between E and its complement. The two parts have the
same size by counting degrees in B. The matching just obtained forces
their sizes to differ by one. This is impossible. A degree of at
least three now gives the claimed inequality by handshaking.

In particular B has two distinct simple cycles. If they meet in at
most one vertex, their total length is at most 2|E|+2 since E meets
every edge and the maximum total excess over degree two in their
union is two. Otherwise take a segment outside the first cycle
between two consecutive visits of the second to the first, using
an edge outside the first. It and the two old arcs form a theta.
Its total edge count is also at most 2|E|+2 by the same degree count.
The shortest two arms give a cycle of length at most
floor((4|E|+4)/3). This upper bound also holds in the first case.
The two cycles need not have dyadic lengths.

[Rotation.lean](Rotation.lean) proves the pivot operation on
Mathlib paths, preserving length and the permutation of the support.
It verifies the last regularity obstruction and degree sum as
`OzzyRotation.surplus`. The connected graph, cover, missed vertex,
degree lower bound and the two conditional inputs about turns and
the matching are explicit Lean hypotheses. Their extraction from the
path family and the short-cycle corollary are the written proof above.

## Checking every length through small endpoint sets

[check_tiny.py](check_tiny.py) proves the bounds on E by compressing
the **order** along Q, keeping the following vertices.

1. Keep E and all their immediate predecessors and successors on Q.
   These include every neighbor of E. To see this, a neighbor outside
   E either is the predecessor when its endpoint is exposed, or can
   be used then as a pivot. In the first case, if that edge was not
   on Q, it was inserted by a rotation at this same neighbor, since
   it is outside E. At its first use as pivot the removed edge goes
   to a new endpoint. Its incident path edges were still the original
   ones, up to direction. In either case it is adjacent along Q to E.
2. Index the first marked site by 1, retaining its predecessor as 0.
   The last site is marked. A gap between consecutive marked sites
   becomes 1, 2 or 3 according as its true length is 1, 2 or ≥3.
   Treat consecutive retained vertices as an **edge only when at
   least one is marked**. A compressed gap cannot supply a spurious
   cycle. Ignore all edges with neither end in E.
3. Start with these true edges. Close the ordered path under all
   rotations using the currently exposed edges. If a new endpoint
   outside E appears, reject the branch. Until then each rotation
   can be performed on the original path as well. For a pivot whose
   successor is in E, the compressed adjacency is genuine, and that
   switch never splits a hidden interval. If the compressed successor
   is unmarked then the actual next vertex is unmarked too, which is
   already a rejection. This proves the test even when a long gap
   has many unrecorded vertices.
4. Take the largest marked site of degree below three in the exposed
   graph and add any missing neighbor among retained sites. Check for
   new cycles of length four or eight, also six when testing six
   endpoints. Any completion must occur in at least one branch.
   If all marked sites have degree three or greater, check the stated
   theta by enumerating the three paths with common ends and mutually
   disjoint interiors. Any other leaf raises an error. Added edges
   in the actual graph cannot destroy a theta already witnessed.

| Marked sites | Search nodes | Leaves with 3,3,3 | Leaves with 1,5,5 |
|---|---:|---:|---:|
| 1 | 1 | 0 | 0 |
| 2 | 9 | 0 | 0 |
| 3 | 74 | 0 | 0 |
| 4 | 855 | 6 | 0 |
| 5 | 17,931 | 382 | 44 |
| 6, excluding six-cycles | 149,195 | 0 | 0 |

These are search nodes with multiplicities. A witness of the first
kind has priority when counting. This proof is computer-assisted
outside Lean.

## A path of length sixteen in each prescribed direction

Here only exclusion of cycles of lengths 4,8,16 is needed.
[check_grow.cpp](check_grow.cpp) verifies the following statements.

* In any graph of minimum degree at least three, **every oriented
  edge starts a simple path of length 25**. Specifically each path
  of length L from 2 through 24 can be changed into one of length
  L+1, retaining its first edge and using at most four vertices
  outside the old path.
* With two nonadjacent degree-two terminals x,y with disjoint
  neighborhoods and all other degrees at least three, **each of the
  two edges out of x starts a simple 16-edge path avoiding y**.
  Every path starting at x avoiding y of length L from 2 through 15
  can grow by one preserving its first edge, still avoiding y.
  The budget of outside vertices is ten at lengths 10 through 14
  and four otherwise. This applies before restricting U to any
  exceptional shape.

In both cases the first two steps exist by the degree bound and,
when applicable, disjoint neighborhoods. Iterate the growth rule,
with a fresh budget at each step. The first test uses 1,538,909
nodes, the second 1,956,039. Maximum exposed orders were 28 and 24.

For the proof label the given path 0 through L. In the second mode
also expose y as a separate label. Search the partial graph from
0,1, avoiding y. A path of L+1 edges within the budget ends the
branch successfully. Otherwise select a path of k edges, 2 ≤ k ≤ L,
with a last vertex of exposed degree below three. Prefer greatest
k, and require room in the budget even if all L+1−k remaining
vertices were fresh. Failure to find such a site is fatal. Expose
one more edge at the selected vertex.

If k=L, its neighbor must be in the intersection of the vertex sets
of all such paths considered to that endpoint, or equal to y when
available. Otherwise appending the edge finishes. For shorter paths
try every present nonneighbor and one fresh label, sufficient under
relabeling. The reserved y can supply a degree incidence but cannot
lie on the desired path. Enforce the terminal degree bounds and
disjoint neighborhoods. Reject a cycle by testing for old paths of
length 3,7,15 between the proposed ends. A hypothetical graph with
no required extension must survive in some child at every step. Both
searches exhausted their trees.

### Retaining the old endpoint on a 15-edge path

[check_sixteen.py](check_sixteen.py) independently tests two sharper
variants, now allowing an exceptional vertex y outside Q to occur
**only at the last position**. Start from Q = 0,…,15. In each case
a length-16 path uses at most two vertices outside Q.

* If 2,…,15 have degree at least three and their outside neighbors
  other than y have degree at least two, retain the edge 0,1 and
  the vertex 15. Its position may change.
* If 0 and 1 have degrees at most two and three respectively,
  and 3,…,15 and their outside neighbors other than y have degree
  at least three, retain the prefix 0,1,2. Vertex 15 may be omitted.

These are separate prescriptions. In the three exceptional shapes
a terminal path of length 16 is impossible, so y is avoided entirely
when 0 is the other terminal. The search is as above using lengths
14 and 15. A length-14 endpoint selected for branching is always an
old vertex. At most one non-y fresh label is needed in a recursive
call. Both facts are checked by assertions. Appending one final
vertex can therefore introduce at most two new vertices in total.
The first mode also requires vertex 15 on every candidate path.
The two checks used 4,548 and 5,204 nodes respectively.

## Reproduction and limitations

From the repository root with its pinned Lean toolchain, run

    python3 scripts/verify_lean.py --fetch-cache
    d=research/ozzy-unrestricted-001
    build=$(mktemp -d)
    export LEAN_PATH="$build:$(lake env printenv LEAN_PATH)"
    cd "$d"
    lean -o "$build/Rotation.olean" Rotation.lean
    printf 'import Rotation\n#print axioms OzzyRotation.pivot\n#print axioms OzzyRotation.surplus\n' | lean --stdin
    g++ -std=c++17 -O3 -Wall -Wextra check_grow.cpp -o "$build/grow"
    "$build/grow"
    python3 -I check_tiny.py
    python3 -I check_sixteen.py
    python3 -I check_rotation.py

The repository verification entry point excludes these
research modules. The finite tests use Python 3.10+ with assertions.
The [controls](TRAP.md) separate growth by changing the vertex set
from growth by reordering alone. No step forces a complementary
return of the required length in an arbitrary minimum. The native
order-64 certificate replay is independent of these conclusions.
