# Four detours through a component with three contacts

Let $W$ be a finite connected vertex set of order at least
two in a simple graph without a four-cycle. Let $x,y,z$
be three distinct vertices outside $W$, each with a neighbor
in $W$. Assume every vertex of $W$ has at least three
neighbors in $W\cup\{x,y,z\}$, and after deleting any
one vertex of $W$ every remaining component of $W$ has an
edge to at least one of the three contacts. Both conditions
hold for a component off a path or cycle with exactly these
three contacts in a 3-connected graph, or after one edge was
deleted away from that component. Additional ambient edges
are harmless.

**Theorem.** Prescribe $x$ as the start. There are four
simple paths $A,B,C,D$ starting at $x$, ending at $y$ or
$z$, with all interiors in $W$, such that
$$
          |A|+|D|-|B|-|C|=2.                                 \tag{1}
$$
Lengths count edges. Moreover each of $y,z$ occurs equally
often as an endpoint on the two sides of the difference.
Repetitions of paths are allowed. Thus adding an arbitrary
constant to all path lengths for one destination and another
constant for the other preserves (1). The start can be
chosen anew for each application.

## Proof

Keep edges within $W$ and from it to the three contacts.
Merge $y,z$ into one terminal $T$, suppressing parallel
edges. Adding $xT$ gives a 2-connected graph. On deletion
of either terminal, $W$ is connected and has an edge to the
other terminal. If an interior vertex is deleted, each
component of the remaining $W$ still touches a terminal by
hypothesis and the two terminals are adjacent.

Only common neighbors of $y,z$ can have lost degree.
There is at most one such vertex since four-cycles are
excluded. If its degree is now below three, call it $u$.
As $|W|\ge2$, it has at least one neighbor in $W$. Thus it
has exactly two neighbors now, $T$ and some $d\in W$. In
particular $u$ is a leaf of the graph on $W$ and does not
touch $x$.

If $dT$ is present, say via $dy$, take a simple $x$–$d$
path using $W-\{u\}$. Extend by $dy$ or $duy$. This is a
difference of one at fixed ends and using it twice proves
(1). Otherwise suppress $d,u,T$ into an edge $dT$ of weight
two, recording $duy$ as its expansion. This preserves
2-connectivity after adjoining $xT$. Indeed deletion of any
remaining vertex still leaves paths between all other
surviving vertices by shortening any passage via $u$.
All other edges have weight one. If there was no deficient
vertex no suppression is necessary.

Apply the [four-path identity](../../boundary032/terminal.md#terminal-ordering)
to this graph with terminals $x,T$ and without the added
edge $xT$. It has at least one interior vertex and all
interior degrees are at least three. The identity gives a
signed sum of four edge vectors equal to twice a single
edge. That edge cannot touch either terminal since all
four paths have terminal degree one and the signs sum to
zero. Consequently its weight is one. Evaluating at the
weights gives (1).

For every terminal edge at $T$ fix one of the original
destinations it represents, using the recorded expansion
for a suppressed edge. Each edge at $T$ occurs equally often
with each sign. Thus the expanded paths have the required
endpoint balance. They remain simple because $u$, when
suppressed, is new to the path and the terminal is visited
only at its end.

The condition $|W|\ge2$ matters. A single vertex adjacent
to all three contacts gives only two-edge detours. The
[ordered argument](README.md) handles many such components
by a different identity.
