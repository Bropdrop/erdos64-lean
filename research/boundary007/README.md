# Path constraints, small separators and simultaneous selection

This packet continues [the contraction argument](../../docs/CONTRACTION.md).
The full Erdős–Gyárfás conjecture is open here. Throughout, a dyadic
cycle means a **simple** cycle of length $2^k$, $k\ge2$. Path lengths
count edges. The [verification record](../../verification/research008/README.md)
separates Lean proofs, finite certificates and mathematical arguments.

## What was proved in Lean

* [Intersection](../../Erdos64/PathIntersection.lean) is exact. A
  dyadic-free graph has no two internally disjoint simple paths of the
  same length $2^j$, $j\ge1$, between distinct endpoints, and the converse
  follows by cutting a simple cycle into halves. Unequal lengths summing
  to a power also force intersection. The [turn theorem](turns/README.md)
  bounds the possible first and last neighbors up to twice the girth.
* In an ordinary minimum-order counterexample, on an induced set $S$
  omitting at least two vertices, prescribe at least three vertices
  of internal degree at least two. If the others have internal degree
  at least three, a simple path of length $P-2$ within $S$ joins two
  prescribed vertices. [Add a center](../../Erdos64/BoundaryPath.lean)
  joined to all of them and open a forced cycle through it. With two
  nonadjacent possible exceptions on a proper set, [adding their
  edge](../../Erdos64/TerminalEdge.lean) forces $P-1$ between those
  endpoints. The same module proves the proper bipartite piece exclusion
  from the [earlier written argument](../boundary006/global/TERMINALS.md)
  for internal minimum degree two and at most two degree-two vertices.
* The [two-link theorem](../../Erdos64/ShoreSpectrum.lean) and
  [simultaneous bound](../../Erdos64/RunBound.lean) are explained below.
* The [separator inequality](../../Erdos64/Separator.lean) and
  [three-vertex connectivity theorem](../../Erdos64/SeparatorPair.lean)
  use a different criticality assumption. Every nonempty proper induced
  subgraph has total degree deficit at least three. Completing an edge
  between the only two possible exceptions to minimum degree three then
  prevents disconnection by deletion of any two vertices, for order at
  least four. The [reduction](rooted/README.md) shows where the hypothesis
  comes from. The passage from the full problem to this stronger
  prescribed-edge problem is a written argument.

## One matching against all witnesses at a two-edge cut

Let $A,B$ be the sets of all lengths of simple paths between the attachment
points on the two sides. Put $S=A+B$. Every crossing cycle uses both
links and opens to such paths. Conversely any two paths combine into a
simple cycle, since the sides are disjoint. This uses distinct endpoints
on each side and has no degree restriction.

For an ordinary minimum-order counterexample the same sumset must obey
all three rules below, with powers at least four.

| Source | Restriction |
|---|---|
| Original graph | No $s\in S$ satisfies $s+2=P$ |
| Both links contracted | Some $s\in S$ satisfies $s=P$ |
| Just one contracted | Some $s\in S$ satisfies $s+1=P$ |

Indeed any positive gap witness meeting both selected links has gap two,
and one meeting the singleton selection has gap one. Thus **absence of
any power in $S$** gives one matching, the full cut, escaping every
witness simultaneously. The theorem `TwoCut.escape` does not require
minimality or absence of dyadic cycles elsewhere.

Here is a way to check all scales together. In a consecutive run of $S$
beginning at $m$, only $m$ and $m+1$ can be witness powers for either
selection. A later power $P$ would put $P-2$ in the run. As powers
here are even, at most one of these two candidates survives. A singleton
witness requires $P=m+1$ and $s=m$. For runs in $A,B$ beginning at
$a,b$, their sum is a run segment beginning at $a+b$. Thus the only
possible full-cut splits are $(a,b)$ if $a+b$ is even, and
$(a+1,b),(a,b+1)$ otherwise. This bounds **length pairs**, with no bound
on the multiplicity of paths. Across $r,t$ maximal runs there are at
most $2rt$ such splits over every power.

## Written results and tests of the limits

* [Three links](cuts/THREE.md) give an exact seven-selection test and a
  rectangular condition from six rewirings. [Larger matching cuts](cuts/README.md)
  use disjoint path systems with specified pairings, keeping the same
  conflict constraints for different selections.
* [The prescribed-edge minimum](rooted/ROUTES.md) forces a cycle of length
  four or $P+2$ around every three-edge path with that middle edge.
  In the branch where the completion is dyadic-free, every nonadjacent
  pair admits a dyadic path longer than the girth. The matching obstruction
  survives in the open graph. A separate application treats vertices
  with two high-degree neighbors in an ordinary minimum.
* [Controls](controls/README.md) show that pairwise path intersections
  need not have one common interior vertex. A dyadic-free family with
  degree-two vertices has witnesses for **every** admissible matching.
  A different [minimum-degree-three construction](cuts/BARRIER.md) has
  no dyadic cycle crossing any matching cut, with all matchings blocked,
  but has dyadic cycles in its attached pieces. Neither is an ordinary
  counterexample.
* [The finite theorem](finite/README.md) covers simple bipartite graphs
  of order 2 through 88, maximum degree at most three and total deficit
  at most three. It uses two packing certificates and a separate spectral
  proof. Run `python3 evidence/replay_boundary007.py --full` at the
  repository root to regenerate both large trees and check the controls.

The controls explain the unresolved requirement. To contradict the
matching obstruction one must exhibit a **single** selection defeating
every possible gap at once. Knowing that some matching escapes each
individual cycle does not imply this, and a graph need not have any cut
of size two or three.
