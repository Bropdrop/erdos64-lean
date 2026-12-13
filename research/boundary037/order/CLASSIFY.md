# The exceptional intervals without a degree bound

Use the notation and assumptions of the [even-cycle theorem](EVEN.md).
Keep all its marks **except** the marks for close contacts.
This costs at most $4a+7$ positions, or $2a+3$ if $H=J$.
Take an unmarked segment $I$ of $20a$ edges such that every
position with index in $[a,19a]$ attaches to $Z$ or to an
available bridge. Here the numbering starts at zero and
available bridges are those other than $Z$ of span at most
$a$ with all attachments in $I$.

Let $S$ be the savings from $20a$ over simple paths between
the ends of $I$ using just $I$ and available bridges.
Thus $0\in S\subseteq[0,20a]$ by the final mark of the
even-cycle theorem.

**Classification.** The gcd $g$ of $S$ belongs to
$\{1,2,3,4,6\}$. The following conclusions refer to actual
attachments to the excluded component $Z$.

* If $g=3$, two consecutive positions attach to $Z$.
* If $g=4$, two positions at distance two attach to $Z$.
* If $g=6$, there are four positions $i,i+1,i+3,i+4$
  attaching to $Z$.

All these positions can be taken in $[a,19a]$. The four
in the last case form two disjoint pairs at separation
three. No ordering restriction on the attachments in $Z$
or upper degree bound is imposed.

## A single available component

If even one available bridge is an exterior component $W$,
then every common divisor of $S$ divides two. Indeed list
all its attachments in order on $I$. There are at least
three, since $W$ retains all its incidences in $J$ by the
deleted-edge marks and $J$ is 3-connected.

Keep $W$ and all its attachment edges, assigning weight
one. Join each consecutive pair of attachments by an edge
of weight equal to their spacing, representing the actual
segment. Complete this graph by an edge between the first
and last attachments, making a ring on the attachment
vertices. The completed graph is simple and 3-connected.
If at most two attachment vertices and nothing else are
deleted, the intact $W$ connects all remaining attachments.
If at most two vertices are deleted including some vertex
of $W$, the surviving ring vertices are connected, and
every surviving component inside $W$ has an edge to them.
Otherwise the same deletions separate this component in
$J$, since its only possible exits through attachment
vertices have been deleted.

Use the first and last attachments as terminals and delete
the completing edge. At any vertex of $W$ the
[reversible-edge theorem](../../boundary034/rotations/README.md#the-four-paths-at-a-prescribed-edge)
gives an incident reversible edge, since at most two incident
edges are rigid. Its weight is one. The four-path identity,
evaluated at the weights, gives a signed combination of
path differences equal to two. Each path expands to a
simple path of that exact length between the attachments.
Indeed the represented segments have disjoint interiors
with no attachment vertices there. Add the fixed prefix
and suffix in $I$. Every common divisor of the savings
must divide two, as claimed.

## Crossings and the first transition

It remains to treat segments with only chords available.
Suppose $g\notin\{1,2\}$, initially allowing $g=0$ if all
savings vanish. Every available chord has positive saving,
equal to its span minus one. Call a position active if it
is an endpoint of an available chord. Give its left end
label L and its right end label R. Multiple labels are
allowed. In the inner range $[a,19a]$ each inactive
position attaches to $Z$. No three consecutive positions
are inactive by the [three-position observation](README.md#where-other-attachments-must-occur).
In particular there is an available chord, so $g\ge3$.

Every available chord has span at least four. If an L at
$i$ and an R at $j>i$ have chords extending respectively
beyond $j$ and before $i$, the crossing replacement gives
$$
                        g\mid 2(j-i).                       \tag{1}
$$
Indeed the savings from the two individual shortcuts and
the crossing traversal are $p,q,p+q-2(j-i)$ as in the
[local argument](LOCAL.md#starting-and-ending-positions).

From an active vertex of $[9a,11a]$ take a chord and
consider its left endpoint and the first R strictly after
that endpoint. These positions lie in $[8a,12a]$. The
active position immediately preceding that R has label L.
The gap is at most three, so the chords cross and (1)
applies. This gives $g\in\{3,4,6\}$. For $g=3$ the gap
must be three, giving two consecutive inactive positions.

## Modulus four

Suppose no two inactive positions in $[a,19a]$ are spaced
two apart. All chord spans are at least five. Thus L cannot
be followed by R at distance one or three by (1). There
are no consecutive L positions in $[3a,17a]$. Indeed take
the first R after such a pair. Its predecessor must be
inactive, so the position three steps before this R is
active by the excluded distance two. That position has L,
a contradiction. This argument stays inside $[a,19a]$
since chord spans are at most $a$. Reversing gives no
consecutive R positions either.

Adjacent active positions in $[3a,17a]$ therefore have
exactly the labels R,L. Two consecutive inactive positions
in $[4a,16a]$ would have two active positions immediately
before them and two immediately after them, by the same
exclusion at distance two. The inner L and R would be
three apart, impossible. So the pattern in $[4a,16a]$
repeats R,L,inactive, up to a shift, since every three
positions contain exactly one inactive.

Choose L at $i$ in $[8a,9a]$. There is R at $i+5$.
These vertices must be joined by a chord or (1) would
hold at distance five. Likewise $i+3,i+8$ are joined.
These chords and two segments of length three give an
eight-cycle, a contradiction.

## Modulus six

All available chord spans are $1$ modulo six. Span seven
is impossible by the eight-cycle, so all are at least
thirteen. Take a chord $h,j$ within $[8a,12a]$ of least
span among available chords in this range, which exist
by the central active vertex. No available chord with
both ends in $[h,j]$ can have smaller span.

Every R strictly between $h,j$ therefore has an incoming
chord from before $h$ and is congruent to $h$ modulo
three by (1). Every L there has an outgoing chord past
$j$ and is congruent to $j$ modulo three. These two
residues differ, so no inner position has both labels.
Moreover all inner R positions precede all inner L
positions. Otherwise the outgoing and incoming chords
at an inner L followed by an inner R cross, contrary to
(1) at their different residues.

There are at least twelve inner positions, thus at least
four active ones. If at least two have label R, then
$h+1,h+2,h+4,h+5$ are all inactive. Indeed neither of
the first two R positions can be earlier than $h+3,h+6$
respectively, and all L positions must come later. If
at least two have label L, reversing the order gives
the same pattern. This proves the last assertion.
