# A stationary path cannot share its component with a mark

Here marks mean **vertices** in a set $T$, distinct from the
decoration indicating path edges. Let $H$ be a random connected
infinite locally finite simple graph with at most two ends and
an oriented double ray $X=(x_i)_{i\in\mathbb Z}$. The joint
law of $H,T,X$ is stationary under moving the root one step
along $X$. Suppose almost surely

* no finite nonempty set has fewer than two external neighbors,
* $H$ is dyadic-free and $T$ contains every vertex of degree two,
* there is no simple path of length $2^k-2$, $k\ge2$, between
  distinct members of $T$.

**Theorem.** Almost surely $T$ is empty. In particular this
conclusion concerns the entire component, even vertices far
from $X$.

## How repeated operations would give a forbidden path

Suppose to the contrary that $T$ is nonempty with positive
probability and condition on this invariant event. A local
replacement of an arc of $X$ has the same ordered ends, is
simple, and misses $X$ outside the arc. Its correction is its
length minus the arc length. Include the unchanged arc among
the replacements.

We will find one of the following finite configurations.
An operation is two lists of replacements of a common arc,
of equal list size $q$, whose correction sums are $C$ and
$C+d$, respectively. A list will be used on $q$ different
copies of the arc. There is also a replacement, possibly
on another arc, with a stub of length $a$ from a vertex of
that replacement to a mark. The stub is simple and disjoint
from the modified double ray except at its start, with the
zero-length case meaning a mark on the modified ray.
The options are
$$
             d=2 \text{ and any } a,\qquad
             (d,a)=(4,1),\qquad (d,a)=(6,0).
$$
For $d=2$ simply choose the unchanged ray and a shortest
path from $X$ to $T$. For the other options we construct
the stub with the operation.

Here are details of why any one option suffices. Enlarge
the arc so the operation and the stub replacement both
have the same two ends, extending by straight travel.
The alternatives only have to work individually. Record
the finite data including the order $b$ of the connected
union of all these paths with the arc, and an upper bound
on the size of the ball of radius $2b$ at the first end.
The event that these data can be realized starting at
position zero is measurable by countable path and avoidance
tests. Its translates for countably many data cover the
event being considered. Apply the pointwise ergodic theorem
to the shift by $d$. Almost surely for some data and some
residue class of starting indices modulo $d$, occurrences
have positive limiting frequency in the positive direction.
Indeed almost surely a position satisfying any one test
has positive conditional frequency for it, by conditioning
on the invariant sigma field. Take all translates.

There are linearly many mutually disjoint occurrences in
any fixed positive proportional interior window of $[0,P]$
as $P$ grows. Greedily keep disjoint unions, since any
intersecting union has its first end within the bounded
ball just specified. Their arc intervals are then disjoint.
All their replacements and stubs avoid the unchanged ray
outside their respective intervals. Counts in moving
windows of length proportional to $P$ follow by subtracting
prefix counts, as in the [speed proof](README.md#the-small-pieces-on-the-path).

Fix a first occurrence at $i$ in the residue class. Let
$P=2^k\to\infty$, with $k$ odd for $d=6$. Thus
$$
                        P-2\equiv 2a\pmod d .
$$
Choose $m$ a multiple of $d$ just below $\beta P$ with
$\beta>0$ sufficiently small. Choose a second occurrence
at $j$ in the same residue class with
$$
               j-i=P-(C+d/2)m+o(P).
$$
Such a position exists since gaps near any fixed positive
multiple of $P$ are $o(P)$ by the prefix count estimate.
We can ensure $j-i>3P/4$. At the two ends use the same
stub replacement, with the same junction offset along
the replacement. If its correction is $E$, the distance
along the modified ray between the two junctions is
$j-i+E$ before interior changes. The path runs along
the suffix of the first replacement and the prefix of
the second. Adding the stubs costs $2a$.

In $[P/4,P/2]$ use $d-1$ further copies of this replacement
without their stubs, and $qm$ copies for $m$ independent
operations. The positive frequency and bounded greedy
loss permit this by choosing $\beta$ small enough, also
discarding the bounded number meeting the two end witnesses.
Those end witnesses themselves are disjoint for large $P$
by local finiteness and the fixed size. The simple paths
between the two distinct marks now have lengths
$$
              j-i+dE+2a+Cm+dt,\qquad 0\le t\le m.
$$
Their residue is $P-2$ modulo $d$, and their midpoint
is $P+o(P)$. Their half-width $dm/2$ grows linearly,
so they include $P-2$. This proves the contradiction
provided we find the advertised finite operation.

## Ends and finite sides

If $H$ has two ends the tails of $X$ almost surely go to
different ends. Otherwise, for some fixed $R,A$ there is
positive probability that removing the radius-$R$ ball
at $x_0$ separates the ends and this ball meets $X$ only
at indices in $[-A,A]$, with both tails going to one end.
Indeed large balls separate the ends and any given ball
is finite. By recurrence the same holds at arbitrarily
large positive indices $i$, with the index bound translated.
Fix a ray from $x_0$ towards the opposite end. It misses
these balls eventually since rays to different ends are
eventually farther apart than any fixed distance, by a
finite separator and local finiteness. But the negative
tail from $x_0$ also misses them by the index bound.
The ends would still be connected through $x_0$.

A cut vertex must separate the two ends, since no finite
one-sided component is possible. It lies on $X$. If any
exist they recur on $X$ in both directions by stationarity.
Take two far apart, and take the finite middle between
them including the two poles. More explicitly remove both
poles and take all components other than the two infinite
ones, restoring the poles and the edges on the retained
vertices. Every finite component touches both poles, and
the two tails outside this middle are separated from it
by their respective cut vertices. Adding the pole edge
gives a 2-connected graph. A cut after adding the edge
would leave a finite part with at most one outside neighbor
in $H$. Every nonpole retains all its incidences. The
middle cannot be just a path of length at most three since
it contains the long segment of $X$ between the poles.

Use the [marked terminal lemma](../../boundary040/minimum/MARKED.md).
All its degree-two nonpoles are marks and no two marks have
a common neighbor, by exclusion of length two. Thus the
gcd of the differences of pole-to-pole lengths divides
two. Bézout gives an integer combination equal to two.
Reversing differences with negative coefficients and
repeating pairs gives the two lists for $d=2$. Each
passage is an admissible replacement on $X$.

Now suppose $H$ has no cut vertex. Let $U$ be a finite
component after removing distinct poles $p,q$. It must
touch both. The graph on $U$ and the poles, keeping all
edges there, is again 2-connected after adding the pole
edge by the same finite-side argument. All its passages
can be used as alternatives in a replacement on $X$.
If $X$ visits $U$ it traverses from pole to pole just once.
Otherwise take disjoint links from two distinct points of
$X$ to the poles, trivial links permitted, with interiors
off $X$, the poles and $U$. For existence use two disjoint
paths from the poles to $X$ by Menger. Already any two
specified vertices of $X$ suffice, since after deleting
at most one vertex surviving endpoints can be joined.
One may work in a finite union of a first path and paths
avoiding each vertex of it. Trim on first meeting $X$.
Neither path can enter $U$ since it cannot return through
the other pole. The two links and any passage replace the
intervening arc of $X$. Thus the marked terminal lemma
again gives $d=2$ unless the pole graph is a single path
of at most three edges.

We may consequently assume that every such finite side
consists solely of degree-two vertices. Suppress the
degree-two vertices. There are never three consecutive
ones, and all remaining vertices have degree at least
three. A returning chain is impossible by absence of a
cut vertex. Two parallel chains would already give a
finite side whose pole graph is not a single path, or
two marks with a common neighbor. Hence we have a simple
locally finite graph $S$, with edges of lengths one, two
or three, representing internally disjoint paths of $H$.
Suppression preserves connectivity after one deletion.
After any two deletions of vertices of $S$ there is no
finite component in $S$, since such a component would
come from a finite side in $H$ containing a vertex of
degree at least three. The ray projects to a double ray
$X'$ of $S$. Its tails still represent distinct ends if
there are two.

## Keeping the two infinite directions available

Protect three vertex-disjoint stars of three edges each
in $S$, and at least three consecutive vertices of $X'$
with their joining edges. Let $D$ contain their vertices.
There is a finite subgraph $L$ in which after at most
two deletions the surviving vertices of $D$ are connected
to each other, allowing **one temporary edge** between
two far points of $X'$.

For each pair of $D$ take a path and for each internal
vertex a second path avoiding that vertex. Both are
finite by connectivity after one deletion. For each
internal vertex of the second path we also need a route
avoiding both specified vertices. Take an ordinary finite
path if possible. Otherwise the surviving components are
infinite, there are just two, and each contains a tail
of $X'$. Join each surviving endpoint in its component
to that tail beyond the deleted vertices. There are
only finitely many requests. Take $s,t$ on the two tails
beyond every point of $X'$ used in these finite choices,
including $D$ and the deletions. Use the tail segments
and one common temporary edge $st$ for all outstanding
requests. In $L$ include the whole segment from $s$ to
$t$ on $X'$. Choose the ends sufficiently far out that
the temporary edge duplicates no edge used in this
finite graph. The outside tails beyond $s,t$ miss $L$.

Apply [the finite reduction](../../boundary043/PIECE.md#keeping-three-stars-intact)
to $L$ with this extra edge, protecting the stars and
the designated ray edges. It gives a subdivision of
a finite simple 3-connected graph $J$ preserving those
actual edges. Expand ordinary edges of $S$ by their
original chains. There are two cases.

* If the temporary edge occurs in the subdivision, use the
  core edge containing it as the prescribed edge of $J$.
  Any passage between the ends of the core edge avoiding
  that edge gives an $s$–$t$ path by adjoining the two
  fixed remaining portions of its model path. It replaces
  the whole corresponding arc of $X$. No outside tail
  can be hit by a chain expansion, since a degree-two
  vertex on $X$ forces its whole chain onto $X$.
* Otherwise take the first and last visits of $X$ to
  the expanded subdivision, distinct by the protected
  segment. Use the [landing construction](../../boundary043/PIECE.md#allowing-landings-inside-edges)
  for that pair. It either uses a core edge as prescribed
  edge, adding fixed portions on that edge, or splits
  at the landings as needed and adds the prescribed edge.
  Again every passage avoiding the prescribed edge gives
  a replacement.

In both cases we have a simple 3-connected graph $Q$ with
a prescribed edge $uv$, fixed exterior portions, and
actual lengths for all other edges. At least one protected
star still has a nonterminal center and all three edges
intact with their original lengths. For the landing
construction just discard the stars affected by the two
landing points, or by the two ends of the prescribed
core edge in the same-edge case. Disjointness of the
original stars and their expanded paths suffices.

## The last arithmetic possibilities

By the [reversible-edge theorem](../../boundary034/rotations/README.md)
at most two edges at that center are rigid in $Q-uv$.
Pick a reversible protected edge $f$ there. Four actual
passages give signed difference $2\ell(f)$, by pairing
them in the indicated order. Fixed exterior portions
cancel. This gives the required two lists with $q=2$.

* Length one gives $d=2$.
* Length two gives $d=4$. The middle vertex of the chain
  is a mark. There is a passage visiting the center but
  avoiding $f$. Indeed $Q-f$ is 2-connected and has a
  cycle through $uv$ and the center, by subdivision of
  $uv$ and the two-vertex cycle property. Open that cycle
  at $uv$. The unused half-chain from the center to the
  mark is a stub of length one off this modified ray.
* Length three gives $d=6$. A passage using $f$ exists
  by reversibility. Either internal vertex of the chain
  is a mark on the modified ray.

The marked interiors in these last cases are internal
to the protected chain, disjoint from every other modeled
edge and from the exterior tails. This verifies the stub
conditions and completes the proof.
