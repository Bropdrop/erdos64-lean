# Three paths and the least repeatable change

Use the stationary graph and axis in [the limit argument](README.md).
All statements about the random realization below are almost sure.
The graph is connected and locally finite, and all surviving axis
vertices stay connected after any two deletions.

## Obtaining three rails

Use the [stationary marking proof](../../boundary041/corridor/FLOW.md).
The only use there of full connectivity after two deletions
is to find three disjoint crossings of each finite slab
between its extreme levels. Here after two deletions choose
surviving axis vertices strictly below and above the slab.
Join them in the surviving graph, stop at the first hit of
the upper level and start at the last preceding hit of the
lower level. This works even when the deletions are in
the terminal levels. Finite vertex Menger supplies the
three crossings and in particular each level has size at
least three. The compactness, stationary averaging and
choice of one positive double ray per color in the marking
proof now apply unchanged. Call the resulting oriented
paths rails. Each goes from levels tending to $-\infty$
to levels tending to $+\infty$.

There are almost surely just two ends. At a given level
all its vertices can be joined to the axis vertex of that
level in some finite window about it. By stationarity some
fixed finite radius works at levels arbitrarily far in both
directions, as in the [two-end proof](../../boundary041/corridor/LIMIT.md#two-directions-give-exactly-two-ends).
In detail a stationary subset of $\mathbb Z$ almost surely
has no first or last element, since the probabilities of
these elements being any specified integer are constant.
Apply this to the good levels for each radius and take one
working at zero. Every tail of a rail thus reaches the
corresponding tail of the axis outside any prescribed finite
deletion. In particular after two deletions the common
surviving axis component contains tails of all three rails.

When at most one rail meets the axis replace it, or any
one fixed rail if none meets it, by the axis as in
[the gap argument](GAP.md#the-contact-set-under-a-stationary-law).
This rule preserves stationarity. Otherwise keep the original
rails. Label the resulting paths $1,2,3$, with the axis first
if used in the replacement. Use a state $u$ to mean that
rail $u$ is vacant and the other two are occupied.

## Finite operations and recurrence

A gate consists of one vertex on each rail. For two gates
ordered strictly along each rail, take the section of each
rail between its two gate vertices. An operation between
states $u,v$ consists of two vertex-disjoint simple paths
joining the occupied pair of the first gate in state $u$
to the occupied pair of the second gate in state $v$,
in either permutation. It meets the original rails only
in these sections. Use gates extended along the rails so
that no unoccupied gate vertex is touched. Its cost is
the sum of its two lengths.

Use [protected windows](../../boundary041/corridor/STATIONARY.md#finite-operations-with-protected-order).
The window contains the three sections and all vertices
used. On each rail all vertices before the sections have
height strictly below the window's upper boundary, and
all those after the sections have height strictly above
its lower boundary. One can always enlarge a finite
window for this purpose, by the directions of the rail
tails. Thus disjoint windows ordered by height occur
in the same order on every rail, even when rails reverse
direction locally. Operations with matching states can be
concatenated by using the occupied rails in the gaps.
No off-rail vertices can be shared. The gap vertices lie
between the outermost window boundaries by the two tail
conditions. These observations apply also to caps, which
join the two occupied vertices of a single gate on one
side of the construction.

A connection is a finite simple path between different
rails with interior off all three rails. At an ordinary
operation choose one vertex on each rail and connect them
in a finite connected subgraph, possible by connectedness.
Successive rail visits give a connected graph of available
connections on the three labels. A connection permits a
change of vacancy across it in either direction by following
the entering rail to it and the other rail after it. Keep
the unaffected rail straight. From any state, two successive
ordinary operations allow access to every state, since at
each step the reachable set can gain a new member and no
state is lost. This also works backwards.

Every realized finite operation pattern of a specified
window width and specified integer data can be found
arbitrarily far on either side, almost surely. Indeed the
set of its window origins is stationary and therefore has
no first or last member. We use only countably many tests,
including costs, states and simultaneous lists of alternatives.
They are measurable by checking finite path witnesses and
the two marked tails. In particular we can always put two
ordinary operations before or after any required finite
window.

## The least positive difference

Use state 3 as base. Allow any two operations on the same
gates from base to base, enlarging their common window
as needed. The set of differences of their costs is a
subgroup of $\mathbb Z$. It contains zero, is closed under
negation and is closed under addition by repeating two
patterns in disjoint ordered windows and using identical
rail gaps in both alternatives.

The subgroup is nonzero. Choose any connection of length $d$
between rails $i,j$. Fix ordinary prefixes from the base
to the two possible states $i,j$ and suffixes back from
each state, reserving the central operation for this
connection. Let $q_{uv}$ denote the total cost for entering
the center in state $u$ and leaving in state $v$.
Stay straight for equal states, otherwise change using
the connection. Splitting the affected rails at the two
attachment points gives
$$
                   q_{ij}+q_{ji}-q_{ii}-q_{jj}=2d .
$$
All four paths of travel in the center use the unaffected
rail. The prefixes, suffixes and partial rail lengths
cancel as in [the switch proof](../../boundary041/corridor/SWITCH.md#cancellation-of-all-other-costs).
Thus $2d$ belongs to the subgroup. Write the subgroup as $g\mathbb Z$
with $g\ge1$ denoting its positive generator. In particular
one finite operation has two actual choices of costs differing
by exactly $g$. The generator is a measurable shift-invariant
integer, so we may condition on any value occurring with
positive probability.

## Two rails meet the axis

Suppose distinct rails meet the axis. A finite segment of
the axis joins one rail to another with no intermediate
rail visits, by taking two successive visits to different
rails. Relabel for this paragraph so the initial rail is
called $I$ and the others $J,K$. We adapt [the central
replacement](../../boundary041/corridor/SWITCH.md#a-direct-edge-or-a-three-armed-tree).

For every consecutive $w,z$ on the segment with $z$ off
all rails, retain a path from $z$ to $J$ or $K$ avoiding
$w$, then one avoiding $w$ and each further vertex of that
first path other than $z$, one at a time. Stop at the first
visit to $J$ or $K$. These choices exist because **$z$ is
on the axis**, and its surviving component after the two
deletions contains rail tails. This is the only connectivity
needed.

Choose finite rail sections including all visits, extended
on both ends. In the graph on section $I$ and the off-rail
vertices of the segment and retained paths, let $U$ be the
union of all simple paths between the section ends. Every
component outside $U$ attaches at most once to $U$, by
the [ear argument](../../boundary041/corridor/SWITCH.md#a-direct-edge-or-a-three-armed-tree).
Take the last $w$ on the segment belonging to $U$, reroute
$I$ through it, and let $z$ be its successor. If $z$ is
on $J$ or $K$ we have a direct edge. Otherwise the retained
paths avoiding $w$ stay outside $U$ up to the first other
rail. They supply a two-fan from $z$ to $J\cup K$ by
Menger, since deleting any vertex except $z$ leaves one
of them. Two ends on one rail permit rerouting that rail
through $z$, giving a direct edge. Ends on different rails
give a three-armed tree with the unit arm $wz$.

For the edge the signed identity above gives two. For the
tree, if $i$ is the rail on the unit arm and $j,l$ the
others, use the tree paths for the changes of vacancy.
Then $q_{ji}+q_{il}-q_{jl}-q_{ii}=2$ since only the unit
arm is counted twice. Prefixes and suffixes use the
original base state throughout, regardless of relabelling.
Thus $g$ divides two. If instead the axis was taken as a
rail, [the gap proof](GAP.md) gives the same conclusion
unless every axis position has a connection to another
rail. We handle that case by [varying the caps](PERIOD.md).
