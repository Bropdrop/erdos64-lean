# A fixed sheet from a local coloring condition

Use the graph, nonisolated start $r$ and compatible turns of the
[three-cycle theorem](TURNS.md). Let $q\ge2$. Give each vertex
a set of $q$ sheets and each oriented edge a bijection between the
sheet sets at its ends, using the inverse for the reverse edge.
A walk transports a sheet by applying these bijections in walk order.
No transitivity or commutativity is required.

For an incoming edge at a vertex other than $r$, form a local graph.
Its vertices are the other incident edges compatible with the arrival.
Two of these exits are adjacent in the local graph exactly when they
are **incompatible** with each other.

**Theorem.** Suppose every such local graph has chromatic number
at least $q$. Then the base graph has a simple cycle with

* exactly one bad turn, or
* exactly two bad turns and transport fixing some sheet.

Only the second alternative asserts a fixed sheet. In that case
the cycle lifts to a simple cycle of the same length, since its
base vertices are distinct before the return. For $q=2$ the local
condition just asks for an incompatible pair of compatible exits.
Using swaps on edges labeled one and identities on the others
recovers the parity conclusion.

## Proof

Assume no simple cycle has exactly one bad turn. Allow as exits
all nonisolated vertices of the local graph for each arrival.
Deleting its isolated vertices leaves chromatic number at least
$q$, and each allowed exit has an incompatible allowed companion.
Take a longest simple path $v_0=r,\ldots,v_t$ using allowed exits
at all internal turns. The allowed exits at $v_t$ must all hit
distinct targets $v_i$ with $i\le t-2$. There are at least two,
so $t\ge3$.

Write $y=v_{t-1}$ and use $v_0,\ldots,y$ as prefix. For each
terminal exit take the route $A_i$ from $y$ through $v_t$ to
$v_i$. At $y$ use an allowed companion incompatible with the
departure to $v_t$. As in [the path argument](TURNS.md), this
gives a route $C$ from $y$ to some $v_l$, $l\le t-2$. It either
hits the prefix directly or visits a new vertex $u$ first.
In the latter case the path ending at $u$ in place of $v_t$
is also longest, so its allowed exits must hit the prefix.

Each route closed by the forward prefix from its target to $y$
forces compatibility at the target, since all other turns are
compatible. Thus two $A$ routes whose terminal exits are adjacent
in the local graph give a simple cycle with exactly two bad turns.
Cancel their common edge $yv_t$ and use the prefix between their
targets. The turn at $v_t$ is bad, the earlier target turns
compatibly and the later target must supply the second bad turn.
Likewise each $A_i$ paired with $C$ gives a simple cycle with
exactly two bad turns. The turn at $y$ is bad and the later
target supplies the other. If the targets coincide, the two
routes alone form a simple cycle and their common target supplies
the second bad turn.

Fix one starting sheet at $r$. For every route follow the prefix
from $r$ to its target and traverse the route backwards to $y$.
Color the route by the resulting sheet at $y$. If two routes
giving one of the cycles above have the same color, that cycle
fixes a sheet. Indeed the two walks have the same starting sheet
after their common prefix. They have the same ending sheet before
any common suffix by injectivity of transport. Follow the remaining
part of one walk and reverse the remaining part of the other.
This is precisely the simple cycle just constructed.

Unless a fixed sheet has already been found, the colors of the
$A_i$ therefore give a proper coloring of the terminal local graph
with its isolated vertices removed. All $q$ colors must appear.
The color of $C$ agrees with one of them, giving a fixed sheet
after all.
