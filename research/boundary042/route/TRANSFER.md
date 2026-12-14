# Keeping two paths of finite mean cost between the operations

**Theorem.** In the [geodesic theorem](README.md) it is
enough that
$$
                          \sum_{i=1}^{n-1} D_i\le Cn .
$$
In particular in a dyadic-free graph the average of the
finite local bypass costs tends to infinity along any
sequence of increasingly long geodesics with all tests
feasible. The threshold depends only on $C$.

Consider the [stationary limit for this first moment](MEAN.md).
The levels are almost surely finite, but their mean size
may be infinite. We have a distinguished axis and two
oriented disjoint double rays $U,V$ going from negative
to positive infinity, called the travel paths. The expected
number of their vertices at level zero is finite. All
surviving vertices of the axis belong to one component
after any two deletions.

Carry out [the three-rail construction](RAILS.md) with
the travel paths still marked. It works with finite levels
and uses no bound on their mean. When applying the marking
argument one retains the old marks as part of the stationary
graph marginal, since the new constraints do not depend on
them. Call the three new rails the working rails. There is
**no disjointness requirement between the two systems**.
Use states, operations, gates and generator $g$ on just
the working rails. The subgroup argument, [gap descent](GAP.md)
and [cap residues](PERIOD.md) continue to hold, since
they use only finite protected windows, recurrence and
the axis connectivity. The travel paths serve when two
windows have a large gap between them.

## Passing between systems

We first construct a finite linkage from the travel paths
to the two base rails (working rails 1 and 2). In the
other direction use the same argument interchanging the
two systems.

Choose an entry vertex on each travel path sufficiently
far towards the left and an exit vertex on each base rail
sufficiently far towards the right. The two outward left
tails through the entry vertices and the two outward right
tails through the exit vertices are four pairwise disjoint
paths. Indeed one can put the left tails in strictly
negative levels and the right tails in strictly positive
levels.

Take a finite union $W$ of paths joining each entry vertex
to each exit vertex. For each $w\in W$ choose an entry
and an exit for which neither outward tail contains $w$.
These two vertices can be joined avoiding $w$, since
their tails meet the same surviving axis component, by
[the two-end argument](RAILS.md#obtaining-three-rails).
Add one such path for each $w$. Extend the four end
vertices outward on their respective tails past all
visits of this finite union to those tails, including
the extensions as edges of the construction.

In this finite graph any one vertex deletion leaves a path
between the new entry set and exit set. For a deletion in
$W$ use its chosen bypass with the two unaffected extensions.
For a deletion outside $W$ use any path in $W$ between
vertices with unaffected extensions. Thus there are two
disjoint joining paths by finite Menger, even allowing
terminal deletions. The new outward tails beyond their
ends miss both paths by construction.

This transfer can be confined to a protected window.
Include all its vertices and enlarge the window so the
incoming tails have heights strictly below the upper
boundary and the outgoing tails have heights strictly
above the lower boundary, possible by their directions.
Use incoming and outgoing tails **only up to** the next
operation on that side.

## Why successive transfers are compatible

Here are details that allow the working rails to intersect
the travel paths. To guarantee strict order even with
large reversals, impose the following additional
protection at every end in either system.
On its own double ray every vertex before this end has
height below the upper boundary of its window, and every
vertex after it has height above the lower boundary of
its window. This is possible by finite enlargement, since
there are only finitely many ends. An end in the later
window occurring before an end in the first would now
contradict the first end's upper bound on its earlier tail.

The two gap paths along the common pair have heights strictly
above the lower boundary of the first window and strictly
below the upper boundary of the second. They miss the
incident transfers except at their ends by the outward-tail
condition, and miss nonincident windows by height. Two
consecutive gaps potentially use different systems. Their
only possible intersection in height lies in the common
transfer window. There they are disjoint, since the two
incoming outward tails and the two outgoing outward tails
at that transfer were chosen pairwise disjoint. At ordinary
working windows the corresponding fact follows from the
ordering of the two ends of each section on the same rail.
Nonconsecutive gaps have disjoint height ranges. This
proves that the paths remain simple and disjoint even
when systems change many times.

## Repeating the pattern

Use a finite pattern with these successive protected windows.

1. A transfer from the travel pair to the base pair.
2. The gate and cap choices of [the placement proof](PLACE.md#what-to-repeat)
   on the working rails.
3. Two base-to-base choices of costs differing by $g$.
4. A transfer from the base pair back to the travel pair.

Leave space for travel straight on the base pair between
successive working operations. The cap gate itself can be
protected separately between its earlier and later closure
operations when $g>2$. For $g\le2$ the single cap can have
its own window. Since every type of required finite operation
exists and recurs arbitrarily far on both sides, all these
windows can be chosen in order. On success record the
entire pattern, bounding both its width and its number
of vertices used in all alternatives by fixed constants.
Condition first on the fixed value of $g$ and rail case
as in the earlier proof. For $g\le2$ fix also the length
$r$ of the single cap on the event. By countability some
such choices give positive probability $p$ in a prescribed
window.
Use only the travel pair between successful windows.

All comparisons modulo $g$ are still valid. In particular
consider the two paths between two cap gates in this
construction with straight travel across any internal
cap gates. These are a base-to-base operation on the
working rails. They cannot meet either base rail before
the earlier gate or after the later gate, since the
gate windows are protected, with actual working-rail
travel next to each gate before any transfer. More
explicitly, rail vertices before the first gate lie
strictly below its window's upper boundary. Travel up
to the next working operation stays on the two rails
in forward order, and any later gaps start beyond this
upper boundary in height by their protection. The
argument at the other end is reversed. On the unoccupied
third rail one may take sections containing all visits
and extend past them at both ends. Thus the operation
satisfies [the adjusted cost rule](PERIOD.md#accounting-for-a-change-of-state)
when needed. Alternatively extend both occupied pairs
by straight working travel beyond all visits on the
outer sides. Such extensions contribute zero adjusted
cost. The caps closing the two external gates are disjoint
from this operation except for the prescribed endpoints.

Test $m$ consecutive windows as in [the density argument](PLACE.md#from-total-size-to-many-compatible-operations).
Conditioning on the fixed $g$ and the chosen rail case
preserves the finite mean of the travel count. With
positive probability there are at least $pm/2$ successes
and $O(m)$ vertices on the travel pair in the entire slab,
by the same expectation and Markov estimates. The base
cost through the successful windows is $O(m)$ by the
fixed bound per successful pattern. All gaps between
successes together cost $O(m)$ by the travel count,
since the used paths are disjoint and remain in the slab.
No mean bound on the total vertex count of the slab has
been used. The same arithmetic lists, parity restriction
when $g\le2$, and shifted-bin contradiction of
[the final placement](PLACE.md#a-power-lies-in-the-list)
complete the proof.
