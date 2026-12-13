# Simultaneous placement with large gaps and a variable modulus

Finish [the geodesic theorem](README.md). Assume that a
stationary law satisfying the axis condition is supported
on dyadic-free graphs, and use [the marked extension](RAILS.md).
Condition on a value of $g$ of positive probability and,
if needed, on which of the two alternatives for the rails
occurs. The expected level size remains finite, since the
conditioning event has positive probability. All the events
conditioned on are shift invariant.

## What to repeat

Select a finite window with the following data, in order.

1. A gate on the rails with a left cap and some choices
   of right cap for the base pair, as specified below.
   When passing the gate without closing there, follow the
   two base rails unchanged.
2. A base-to-base operation with two choices differing
   in cost by $g$, after the entire cap construction.

For $g>2$ take [the caps allowing all even residues](PERIOD.md).
The left cap lies on the earlier side of the gate and each
right cap on the later side. On choosing a right cap the
later operation in that window is not used. On choosing
a left cap the paths going forward reach the operation
along the base rails.

For $g=1,2$ take a single cap for both roles. A finite
path joining the base rails exists by connectedness.
Trim to a path between them with interior missing both.
Take its ends as the occupied gate positions. Its interior
may use the third rail. At this window the unchanged travel
through the gate uses only the base rails.

For either construction take rail sections covering all
visits, and protect the overall window on both sides.
The change of size $g$ can be taken arbitrarily far after
the caps by recurrence. Thus such a finite pattern exists
almost surely. All the requirements can be expressed by
finite path witnesses, the location on the marked rails
and the two protection tests on their tails. For $g>2$
record the connection indices relative to the gate window
and the specified state transitions, so (2) and (3) of the
[cap calculation](PERIOD.md#left-and-right-closures) apply.
By countability choose a common width $a$ and upper bound
$R$ on all cap lengths so that the pattern occurs in
$[0,a-1]$ with probability $p>0$. For $g\le2$ also fix the
cap length to one value $r$ on this event. Indeed the
countable union over all locations and finite data has
probability one, and stationarity moves the left endpoint
of any chosen window to zero.

## From total size to many compatible operations

Test $m$ consecutive disjoint windows of width $a$.
The expected number of successes is $pm$, so the probability
of at least $pm/2$ successes is at least $p/2$. If the
conditional mean level size is $M$ then the entire slab
has expected order $maM$. The chance of exceeding
$4maM/p$ vertices is at most $p/4$. Thus for arbitrarily
large $m$ we may take a dyadic-free realization with
$\Omega(m)$ successes in a slab of order $O(m)$.

Keep the successful gates in order. Use the cheaper operation
in every successful window and travel straight on the two
base rails between operations. Write $z_i$ for the cumulative
total length from the first gate to gate $i$, with $z_0=0$.
They are strictly increasing and span $O(m)$, since the
two paths are simple, disjoint and contained in the slab.
All these assertions follow from the protected order,
including when the pairing of the two rail ends changes.
When $g\le2$, retain a majority parity of $z_i$ and reindex.
Intervening operations in skipped windows remain usable.

Take any two retained gates $i<j$, and let $D=z_j-z_i$.
For each even power of two $P$ we can choose a left cap
of length $\ell$ at $i$ and a right cap of length $r'$
at $j$ such that
$$
                   D+\ell+r'\equiv P\pmod g .
$$
For $g\le2$ use $\ell=r'=r$ and the chosen parity.
Otherwise this is the conclusion of the cap calculation.
All the lengths
$$
                  D+\ell+r'+gt,\qquad 0\le t\le j-i           \tag{1}
$$
occur as simple cycles in the graph. Use the higher option
in any $t$ of the at least $j-i$ complete intervening
operations. The first window contributes its operation,
the last contributes only the right cap and the path up
to its gate. Two disjoint paths between two pairs and
caps joining the ends of each pair form one simple cycle.
Any vertices on the third rail used in a cap are confined
to its reserved section. The two cap choices need no
compatibility with any other possible choice at that gate.

## A power lies in the list

Use the [shifted-bin proof](../../boundary041/corridor/STATIONARY.md#a-density-contradiction)
with the following details to accommodate (1).
The integer marks $z_i$ have positive lower density in an
enclosing half-open interval of dyadic length $L=O(m)$.
Consider such an interval containing $n\ge512(R+1)$ marks.
If a quarter has fewer than $n/8$ marks, another has at
least $7n/24$ and improves density by a factor $7/6$.
Otherwise set $P=L/2$ and take the largest power of two
$B\le n/64$. Partition the interval into bins of length
$B$. In each of the first two quarters except its first
two bins, pair each bin with the one translated by $P-2B$.
All boundaries are integral and these pairs are disjoint.

Two occupied bins in a pair give a difference
$P-3B<D<P-B$ with index gap at least $n/8$ by the
intervening full quarter. Choose the caps for $P$. Then
$$
        0<P-D-\ell-r'<3B\le3n/64,\qquad
                      g\mid(P-D-\ell-r'),
$$
since $B>n/128>2R$. Dividing by $g\ge1$ gives an allowed
choice of $t$ in (1), producing a dyadic cycle.
Consequently at most $L/(2B)+4$ bins are occupied. Their
total length is at most $9L/16$, and some bin improves
density by at least $16/9$.

The new interval in either case has length at least $n/128$.
At each step the density improves by at least $7/6$ and
the number of marks falls by at most a fixed factor depending
on the initial positive lower density. Since density is at
most one, only boundedly many steps are possible. Starting
with arbitrarily many marks contradicts this bound. This
proves the theorem.
