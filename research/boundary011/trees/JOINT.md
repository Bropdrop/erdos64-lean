# When the choices really are simultaneous

Let $W$ be any set of roots meeting every component. It may be
the union of a packing of cycles. Give $v$ depth $a(v)=d(v,W)$.
A parent at a nonroot must be a neighbor one level closer to $W$.

Fix a cyclic list of distinct roots and actual inter-tree edges.
For each visit let $x_i,y_i$ be its two contacts in the original
graph. Allow a repeated contact within a visit. For two visits the
linking edges must be distinct.

**Exact test.** A list of proposed meeting vertices $z_i$ is feasible
in one parent map if and only if, for every $i$, we can simultaneously
draw the following trees.

1. Take strictly descending paths from $x_i,y_i$ to $z_i$,
   disjoint except for their common end, and continue from $z_i$
   by a descending path to the prescribed root. A zero-edge path
   is allowed.
2. The unions of these paths for different visits are disjoint.

Necessity follows by taking the two actual parent paths to the
root. For sufficiency the displayed paths prescribe a single
parent wherever needed, since the two branches merge and the
continuation is common. Depth rules out a further intersection
after merging. Give every remaining nonroot any parent. Strict
descent ensures termination, and the chosen roots and meetings
are unchanged. The linking edges join different trees, so none
is a parent edge. The internal path for the lift stops at the
meeting and omits the continuation. Its contribution including
one link is
$$
                 1+a(x_i)+a(y_i)-2a(z_i).
$$
The sum is the length of a simple cycle. For two visits a total
of two would repeat one linking edge. This is why we require two
different edges or, equivalently in this setting, total at least
three.

If only the cycle matters, the unused continuations need not even
be chosen. It is enough that the actual paths between contacts
are simple and mutually disjoint. For independent alternatives,
reserve a disjoint region for each visit and put all its alternatives
in that region. They may overlap **within** a region. The
[Lean proof](../../../Erdos64/RouteChoice.lean) then applies to actual
paths with no requirement on the parents of unused vertices.

## Two controls with identical individual distance sets

Use two disjoint pentagons with distinguished vertices $r_0,r_1$,
and let $W$ consist of their ten vertices. For $i=0,1$ put
$(d_i,e_i)=(3,4),(5,2)$ respectively. Use the following lengths,
always with fresh interior vertices.

| Ends | Length |
|---|---:|
| $r_i,a_i$ | 1 |
| $r_i,z_i$ | 2 |
| $z_i,u_i$ | $d_i-2$ |
| $a_i,u_i$ | $d_i-1$ |
| $a_i,v_i$ | $e_i-1$ |

Add the links $u_0v_1,u_1v_0$. In one graph identify $z_0=z_1$.
In the other leave them separate. In both graphs the pentagons
form a maximal packing through cutoff five. For the fixed links
require $u_i,v_i$ to reach $r_i$. They have depths $d_i,e_i$.
Their internal path has length five via $a_i$ or seven via $r_i$.
Using seven requires $z_i$ to reach $r_i$. The shared vertex
cannot do this for both roots.

| Graph | Parent maps tested | Attainable simultaneous distances | Simple cycle lengths |
|---|---:|---|---|
| Shared, 27 vertices | 18 | $(5,5),(5,7),(7,5)$ | $5,6,10,12,14$ |
| Separate, 28 vertices | 9 | the same three and $(7,7)$ | $5,6,10,12,14,16$ |

The independent sum $2+7+7=16$ is spurious in the first graph.
Both controls have minimum degree **two**. They disprove free
combination of local extrema, without deciding what minimum degree
three can force.

[The checker](joint.py) constructs the graphs edge by edge. It computes
depths by multi-source breadth-first search, takes the Cartesian
product of all allowed parents at **all** nonroots and filters by
the prescribed endpoints. For a common root, the size of the
symmetric difference of the two parent paths' vertex sets is their
tree distance. Independently, depth-first enumeration starts every
simple cycle at its smallest vertex and allows either orientation.
It also checks the exterior after deleting $W$. The outputs are
finite controls, independent of the universal proofs.
