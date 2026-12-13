# What a component with just one private position must supply

Use the [return reduction](../../boundary034/rotations/BRIDGE.md).
A hypothetical one-deficit minimum $B$ is dyadic-free, and every
nonempty simple graph of smaller order and total degree deficit
at most one has a simple cycle of length $2^j$, $j\ge2$.
Inside $B$ fix the minimum-order subgraph $H$ of that reduction,
with degree-two terminals $s,t$, all other degrees at least
three, and an actual return joining $s,t$ outside $H$.
Write $J=H+st$. The added edge is artificial in general.
It can always be expanded to that return. Put
$$
                      D(F)=\sum_v (3-\deg_F v)_+.
$$

## Subgraph minimality while keeping the return

Every nonempty subgraph of $H$ on fewer vertices than $H$
has deficit at least three. This justifies using the induced
subgraph inequality of [packet 007](../../boundary007/rooted/README.md)
in the return setting as well. It does not imply global order
minimality among arbitrary graphs of deficit two.

It suffices to consider $F=H[S]$ for a proper nonempty vertex
set $S$. Suppose $D(F)\le2$. By minimality of $B$ we have
equality and exactly two degree-two vertices $p,q$. Indeed an
isolated vertex costs three and removing a leaf decreases
deficit. If both $s,t$ are in $S$, they are the deficient
vertices and the original return works for $F$, impossible.

Otherwise each of $p,q$ has a neighbor in $J-S$, since $J$
has minimum degree at least three and its added edge is not
internal to $S$. If one component of $J-S$ touches both $p,q$,
there is a simple return for $F$ through it, expanding the
artificial edge if used. Again this contradicts the choice of
$H$. Thus at least two components occur and at most one
contains either terminal, since $st$ is an edge of $J$.
Adjoin to $S$ a whole component touching $p$ or $q$ and
containing neither terminal. All its vertices retain all
their incidences in the enlarged induced subgraph of $H$.
At least one deficit disappears, contradicting order minimality
of $B$. This proves the assertion.

## A dichotomy for a single component

Let $P$ be a simple path or cycle in $H$ on at least four
vertices, and let $T$ be a set of positions of $P$. Take a
component $C$ off $P$ containing neither $s$ nor $t$. Assume
all its contacts lie in $T$ apart from precisely one private
position $x\notin T$. There are at least two distinct contacts
in $T$, since $J$ is 3-connected, $C$ retains all incidences
in $J$, and deleting at most two contacts leaves part of $P$.

At least one of the following holds.

1. Two distinct vertices in $T$ have a simple path of length
   $2^j$, $j\ge1$, with interior in $C\cup\{x\}$.
2. Exactly two edges from $C$ go to $T$, one each to distinct
   $u,v$. There are $m=1$ or $2$ edges from $C$ to $x$.
   Put $\epsilon=2-m$. For **each** of $u,v$ separately
   there is a simple path to $x$ of length $2^j+\epsilon$
   with $j\ge1$. Also for **each** $r=0,1,2$ there is a
   simple path from $x$ to some member of $\{u,v\}$ of length
   $$
                              2^j+\epsilon-r,                \tag{1}
   $$
   with $j\ge1$ for $r=0$ and $j\ge2$ for $r=1,2$.
   All these paths have interiors in $C$.

Thus for one private edge the shifts available in (1) are
$+1,0,-1$. For two private edges the shifts are $0,-1,-2$,
and **both** hubs separately receive a path of power-of-two
length from $x$. In either case at least one hub receives
paths of both parities. Neither the hub nor the power is
required to stay the same across the three existential tests.

### Reducing to three ports

Assume alternative 1 fails. No vertex of $C$ has two neighbors
in $T$, since that would give length two. If at least three
edges go from $C$ to $T$, keep $C$ alone for $m=1$, or
$C$ together with $x$ and all its edges to $C$ for $m\ge2$.
Adjoin a new vertex adjacent to all neighbors of $T$ in $C$.
It has degree at least three. When $m=1$ only the neighbor
of $x$ can have a deficit, of at most one. For $m\ge2$ only
$x$ can have one, and it is at most one. The graph is smaller
than $B$. A forced dyadic cycle must use the new vertex since
everything else is in $H$. Split that vertex back into
the original ends in $T$. Equal ends would give the same
simple dyadic cycle in $H$, so we obtain alternative 1.

Thus only the edges to $u,v$ remain on the $T$ side. If
$m\ge3$ then $C$ together with $x$ has deficit at most two,
impossible by subgraph minimality. Write $F=C$ when $m=1$
and $F=H[V(C)\cup\{x\}]$ when $m=2$. Write $a,b$ for the
neighbors in $C$ of $u,v$, respectively, and $w$ for the
neighbor of $x$ in $C$ if $m=1$, or $x$ itself if $m=2$.
In both cases $D(F)\le3$, so equality holds. Since $a,b$
are different, $F$ has at least two vertices. A leaf would
allow another deletion to reach deficit at most two. Hence
$a,b,w$ are distinct and have degree exactly two in $F$,
and all other vertices have degree at least three. In
particular the distances from $x$ to the two hubs along
routes built from paths in $F$ are obtained by adding
$1+\epsilon$ to the lengths from $w$ to $a$ or $b$.

In fact $F$ is 2-connected. Otherwise take a cut vertex
$z$ of this connected graph of order at least three. For
each component $Y$ of $F-z$, if just one edge from $Y$
goes to $z$, take $Y$ alone. If at least two edges go to
$z$, take $Y$ together with $z$. In either case the induced
graph has deficit at most one plus the number of ports
$a,b,w$ in $Y$ itself. The subgraph inequality forces at
least two ports in each $Y$, impossible.

### Repairs, including the shift below a power

For either $y=a$ or $y=b$, if $yw$ is an edge, its length
is $2^1-1$. Otherwise add that edge to $F$. Only the
unused port can have a deficit. A forced dyadic cycle
uses the new edge, proving the existence in $F$ of a
$w$–$y$ path of length $2^j-1$. This gives the separate
assertions for the two hubs, and also (1) at $r=0$.

Add a new vertex $z$ joined to $a,b$ in $F$, obtaining
$K$. This graph is dyadic-free. A dyadic cycle through
$z$ would open to a path of the same length from $u$ to
$v$, giving alternative 1. Its two degree-two vertices
are $z,w$.

For $r=1$ add the edge $zw$ to $K$. For $r=2$ instead add
a path of length two between $z,w$ through a fresh vertex.
In either case the result has deficit at most one and is
smaller than $B$. Indeed even $F$ with two extra vertices
omits at least one vertex in the order comparison, since
$P$ has at least four vertices. The forced dyadic cycle
uses the added path in full. The remaining $z$–$w$ path
has length $2^j-r$ in $K$. Replacing its first edge by
the edge from $u$ or $v$ and appending the final edge
to $x$ when $\epsilon=1$ proves (1). These paths are
simple, as their internal parts lie in $F$ and $x$ is
either the terminal $w$ itself or outside $F$.

### Independent spectra for all three pairs

In this reduction where alternative 1 fails, the $r=1$
test gives a path from $w$ to one of $a,b$ of even length,
whereas the separate $r=0$ tests give odd lengths to both.
Thus $F$ is nonbipartite. By the
[individual spectrum theorem](SPECTRA.md) the gcd of
differences of simple path lengths is one for **every**
pair among $a,b,w$. This remains true after extending any
one such pair of ends to the corresponding two of $u,v,x$
along the fixed attachment edges. No use of the third
outside position is needed. In particular both parities
are available between every chosen pair. Moreover the
[spacing theorem](SPACING.md) gives two lengths differing
by one or two for each pair separately.

## Counting the first alternative

Consider a family of such distinct components with distinct
private positions outside the same $T$. For each giving
alternative 1 choose one witnessing path. Their interiors
are disjoint and avoid $T$, even allowing a path to use
its own private position. For each fixed exponent there
are at most $2|T|-3$ chosen paths when $|T|\ge2$, by the
[equal-length test](../../boundary037/hubs/README.md).
Indeed parallel paths would give a dyadic cycle, and any
subgraph on their end pairs of minimum degree at least
three is smaller than $B$, hence supplies a dyadic cycle,
lifting at this common scale. This test uses precisely
order minimality at deficit at most one.

For a family all using the very same pair $u,v$, a given
power occurs at most once in alternative 1. In general the
number of these alternatives is $O(|T|\log |V(B)|)$.

Suppose now $P$ is a longest terminal path or a longest
even cycle in $H$, and let $n=|E(P)|$. In either setting
the count improves to
$$
                          O(|T|\log(2+n)).
$$
Indeed split each chosen path at its private position if
used internally. Each of at most two pieces has its ends on
$P$ and interior outside $P$. In the terminal path case
replacement shows each length is at most $n$. In the cycle
case a piece with an interior vertex closes to a simple
cycle along an arc of $P$, so has length at most $100n^2$
by the [circumference bound](../../boundary037/metric/ORDER.md).
This also bounds a single edge. Moreover on a longest even
cycle, for a repeated pair in alternative 1 two chosen paths
together give a simple even cycle, bounding their **sum**
by $n$ whether or not either uses its private vertex.

## Common lengths in a repeated pair

Take $q$ components with distinct private positions all
giving the second alternative for a fixed pair $u,v$, with
$P,n$ as above. At least
$$
                           \Omega(q/\log^3(2+n))
$$
of them have the following common data. Their private
positions are in a single interval of $P$ avoiding $u,v$,
have the same parity of index there, and have the same
$m$. They have the same choice of hub and power for each
of the three tests (1), with tests $r=0,1$ using one
common hub $u_0$.

Indeed choose the witness at $r=1$ first and then use the
separate assertion for that hub at $r=0$. Each of the
three powers is at most $100n^2+2$ by the same path bounds.
Thus there are $O(\log^3(2+n))$ possibilities, including
the choices of interval and parity.

Write $p,p'$ for the actual lengths to $u_0$ in the first
two tests. They have opposite parity. Between any two
retained positions at spacing $d$ one obtains simple cycles
of lengths
$$
                  d+2p,\qquad d+p+p',\qquad d+2p'.
$$
Use their intervening segment and close via $u_0$, with
the two paths chosen independently since their components
are distinct. The segment can itself be replaced by any
simple path avoiding $u_0$ and both components. When $P$
is a longest even cycle we get $d+2\max(p,p')\le n$ from
the two even cycles with the original segment. Even with
these common lengths a power-of-two cycle need not follow
from this numerical test alone.

## Saturation by a common pair

In alternative 2, assume the hubs $u,v$ each have degree
at least four in $H$, as happens for a large family using
the same pair. If $x$ is internal to the path or on the
cycle, it has exactly $m+2$ neighbors in $H$. Indeed it
already has that many, and any larger degree would give
$D(H-V(C))\le2$, contradicting subgraph minimality.
Consequently these positions have **no** other exits in
$H$ beyond the given component and the two edges of $P$.

More generally consider an interval on $P$ disjoint from
$\{s,t\}$ and a set of hubs $U$ disjoint from that interval.
Suppose every position of the interval has a component
of alternative 2 with that position private and both hubs
in $U$, all these components distinct. If every hub in $U$
is used at least three times, retain the interval, all
these components, their attachment edges to the interval
and their hub edges. Interior positions keep degree at
least three, and each endpoint has degree at least two
for an interval of at least one edge. Each hub keeps
degree at least three. The union would therefore have
deficit at most two, impossible since both terminals are
outside it. Thus some hub must be used at most twice.
In particular, three consecutive such positions supported
by the same pair are impossible.

This still permits widely separated private positions.
The three shifts need not be available through a common
hub or with the same power, so the assertions do not give
a general dyadic cycle.
