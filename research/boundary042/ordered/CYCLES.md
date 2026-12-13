# Arbitrarily many independent operations on a single simple cycle

**Theorem.** Fix $\Delta$ and a positive integer $k$. Consider
dyadic-free finite simple 2-connected graphs of minimum degree
at least three, maximum degree at most $\Delta$ and order
$n\to\infty$ that can be made 3-connected by adding $o(n)$
edges. This includes dyadic-free 3-connected graphs at bounded
degree. After deleting any $o(n)$ vertices one can find
$\Omega_{k,\Delta}(n)$ vertex-disjoint configurations of
bounded size with the following property.

Each consists of two disjoint paths closed by two caps,
with $k$ ordered operations between the caps. In each operation
one may independently choose any of four two-path linkages of
total lengths $c_{i1},\ldots,c_{i4}$ satisfying
$$
                  c_{i1}+c_{i2}-c_{i3}-c_{i4}=2 .
$$
For some fixed $a\ge0$ **all** lengths
$$
            a+\sum_{i=1}^k c_{i,j_i},\qquad j_i\in\{1,2,3,4\}
$$
are simple cycle lengths in this same configuration.
In particular at least $k+1$ distinct lengths occur,
by moving one position at a time from its minimum to
its maximum. There is no prescribed correspondence of
linkage ends.

Moreover, given $\epsilon>0$, for all sufficiently large
$n$ **all but at most $\epsilon n$ edges** in the
remaining graph can individually serve as the first cap
of such a configuration of order bounded in terms of
$k,\Delta,\epsilon$. Configurations for different specified
edges need not be disjoint. The same statement holds
for length-two paths used as the first cap.

The size bound for the disjoint packing depends on $k,\Delta$. In particular we do
not deduce two blocks with the same quadruple, or a bound
on the gaps between successive operations independent of
$k$. The identity gives an increment of two for **a sum
of two cycles** by changing the two selections at one
position. It need not give that increment on a single cycle.

## Eliminating small cuts in the limit

Use [the limit lemma](LIMIT.md), including the assertion
that no finite nonempty set has at most two outside neighbors.
An infinite limit with this property and one end remains
connected after any two deletions. To handle two ends we
show that almost surely there is no cut of order at most
two even then.

We detail the counting principle used here. In the limit
of uniformly rooted bounded-degree finite graphs, for any
nonnegative measurable rule $f(H,u,v)$ invariant under
isomorphisms of doubly rooted graphs,
$$
               \mathbb E\sum_v f(H,o,v)
                      =\mathbb E\sum_v f(H,v,o).             \tag{1}
$$
Here $o$ is the sampled root. Indeed for pairs at bounded
distance and tests of finite marked neighborhoods the sums
agree in expectation in each finite graph, by interchanging
two summations. They are bounded by a fixed ball size for
indicator tests. Pass to the limit and extend from cylinder
sets to Borel events by uniqueness of finite measures at
each distance bound, then by monotone convergence. One may
use independent continuous vertex labels, first integrating
the labels for finite tests. Conditioning on invariant
graph events of positive probability preserves (1), by
including their indicators in $f$. Connectivity and
separation of infinite sides here are Borel by countable
tests for finite paths and unbounded components.

Suppose a small cut exists with positive probability.
Condition on having one, of least possible size $h\in\{1,2\}$,
and on the existence of such a cut of diameter at most a
fixed $b$, choosing values with positive probability.
Every such cut leaves exactly two infinite components
and no others. Both its vertices in the pair case touch
both sides by minimality. Choose an invariant nonempty
collection of these cuts at mutual distance greater than
$b$. For example give each candidate an independent
continuous priority and retain it if lower than every
conflicting priority. This has positive probability for
each candidate because conflict neighborhoods are finite
by local finiteness. The prior counting identity still
holds by integrating this isomorphism-invariant conditional
decoration, or by using independent labels on finite vertex
subsets in the same finite-test proof. Condition on at least
one retained cut. In each choose a representative by the
least of fresh independent continuous vertex labels.

The cuts are linearly ordered up to reversal by the two ends.
Indeed each lies on one side of any other, since a path of
length at most $b$ connects its members and misses the
other cut. The two sides are nested in the corresponding
order by connectedness and the common end. The middle
between two cuts is finite, since deleting both leaves
only finitely many components and an infinite middle
would give a third end. It follows that only finitely
many cuts intervene. A first or last cut is impossible
almost surely. Otherwise condition on this event and have
each vertex send a unit equally to the representatives
of the at most two extreme cuts. These representatives
would receive infinite mass. The root has positive probability
of being such a representative, since the event that the
root is within distance $r$ of one has positive probability
for some $r$, and (1) applied to that bounded neighborhood
count implies positive root probability. This contradicts
(1). The same neighborhood argument gives positive
probability of being a representative among all retained
cuts.

Consequently the order is that of $\mathbb Z$. A singleton
cut is impossible since the middle between cuts two steps
apart contains the intervening cut and has at most two
outside neighbors. In the pair case condition now on the
root being a representative and orient the order by a fair
choice of direction. Under this law the sequence seen from
successive representatives is stationary. Indeed for any
bounded nonnegative test at an oriented representative use
(1) with a representative sending half the test at its
successor to that successor in **each** direction, the
test there using the same direction. The incoming average
is the test at the current representative averaged over
directions. Divide by the root representative probability.

The finite middle between consecutive cuts has finite
expected order in this law. Have every middle vertex send
half a unit to each of the two adjacent representatives.
The interiors are disjoint, so (1) bounds the expectation
of the received mass conditioned on a representative by
the reciprocal of its positive probability. This is exactly
the expected middle size in the fair direction.

Use every third cut to bound consecutive pieces. Between
successive boundaries keep their middle and the two pairs,
omitting edges inside the pairs. Each piece has at least
four interior vertices from the skipped pairs. Completing
the four terminals to a clique gives 3-connectivity, since
any component missing all surviving terminals after two
deletions would be a forbidden finite side. Two disjoint
paths join the pairs by Menger, since a path after one
deletion in the entire graph can be trimmed to the piece.
There is no cut vertex. These are precisely the
[chain hypotheses](../../boundary036/path/README.md).
For any $m$ the expected sum of orders of $m$ such pieces
is $O(m)$ by stationarity. Hence arbitrarily long chains
exist with bounded average maximum linkage cost, since
this cost in a piece is at most its order. This contradicts
the chain theorem. Thus almost surely the limit remains
connected after any two deletions.

## The limit has one end

Suppose there are two ends with positive probability.
Some finite ball separates them. Fill such a ball by
including every finite component of its complement.
This gives a finite connected set with exactly two infinite
complementary components, since only finitely many
components occur. For some fixed $r,d$ we can condition
on the positive probability event that there is such a
radius-$r$ ball with filled diameter at most $d$ in the
graph metric.

Select centers among all such balls by retaining those
whose independent continuous label is least among candidate
centers at distance at most $2d$. Condition on a nonempty
selection, which again has positive probability. Use the
centers as representatives. The filled balls are disjoint
and connected, so each lies on one side of every other.
As for the small cuts, the order is linear up to reversal,
the middles are finite, and (1) excludes any extreme
representative. Conditioning at a representative with
fair direction again gives a stationary sequence with
finite mean middle size. The filled cuts themselves have
bounded order by the degree and diameter bounds.

Take one level to consist of a filled cut and the middle
following it, excluding the next cut. These levels cover
the graph. For example, from a fixed cut to a vertex a
finite path crosses only finitely many intervening cuts.
The nesting and the absence of extremes therefore place
the vertex in a cut or a consecutive middle. Edges change
level by at most one by separation. Order the vertices
within each level by fresh independent continuous labels.
This gives a stationary graph on nonempty finite levels
with finite mean level size. The preceding section gives
connectivity after any two deletions, so [stationary
placement](../../boundary041/corridor/STATIONARY.md) forces
a dyadic cycle with positive probability. This is impossible
in the limit. Thus almost surely there is just one end.

## Three rays and repeated changes in one direction

Fix such a limit $H$ with all its finite rooted balls of
positive limiting probability. Prescribe any edge $uv$ of $H$. Take
three distinct fixed vertices $u,v,w$ and growing distant
spheres. Even after two
deletions a survivor can reach a surviving point of the
sphere. Finite Menger inside the ball gives three disjoint
paths to that sphere by stopping on first arrival. Take
a diagonal limit of the paths using local finiteness.
All three rays necessarily tend to the same end.

We need to be able to work beyond an arbitrary finite
set $S$ of used vertices. The following detail ensures
that the two arms of a local replacement can avoid $S$.
There is a finite set $W\supseteq S$ such that for
every $z$ outside $W$ in the direction of the chosen end,
and any set $D$ of at most two vertices missing $z$,
one can reach the tails of the three rays from $z$
in $H-(S\cup D)$. In saying “in the direction” we restrict
to the component of $H-S$ containing these tails.

To prove this assertion, suppose there are counterexamples
$z_i$ escaping all finite sets with deletions $D_i$.
Pass to a subsequence on which some members of $D_i$
are fixed and the remaining members escape all finite
sets. Include the fixed ones in $S'$, together with $S$.
By the one-end property, $H-S'$ has only one infinite
component. As only finitely many
components occur, eventually $z_i$ lies in its infinite
component $U$. Join all neighbors in $U$ of $S'$ by a
fixed finite connected subgraph of $U$. The escaping
deletions eventually miss this subgraph. Now $U-D_i$ is
connected. Any joining path in $H-D_i$ can have excursions
outside $U$ replaced in that subgraph, since the ends of
each excursion are among these neighbors. If $U$ has no
outside neighbor, no replacement is necessary. This
contradicts the choice of $z_i$.

It follows that the [finite operations](../../boundary041/corridor/STATIONARY.md#finite-operations-with-protected-order)
can be performed successively in this direction.
For precision, protect the used prefixes of all three
rays, including contacts of previous operations. Ordinary
operations joining tails by finite paths avoiding the
protected set exist by the common end. For a central
operation first join two tails outside the larger finite
set $W$ in its chosen direction. Stop on reaching a
different rail. For each successive $w,z$ with $z$ off
the rays use the preceding assertion with $D$ consisting
of $w$ and optionally one further vertex, to retain the
required paths to the other two tails avoiding the used
prefixes. The [direct-edge or three-arm replacement](../../boundary041/corridor/SWITCH.md#a-direct-edge-or-a-three-armed-tree)
and signed cost calculation now apply. Avoid also a
spare vertex just beyond each protected prefix by including
it in $S$, so sections can be extended at the start.
Extend them past all visits at the far end and add all
vertices of this operation to the protected set. Any
intervening gaps just use the rays. Each successive
operation avoids all previously used vertices and each
ray visit occurs within the reserved sections.

Use $uv$ as the first cap joining the rays starting at
$u,v$ (neither ray can visit the other start), then take $k$
blocks of two ordinary operations, one central operation
and two further ordinary operations each, returning to
vacancy 3 each time. Finish with another cap. This cap
comes from a path between the two tails trimmed to meet
them only at its ends. This constructs the claimed family
of simple cycles. All vertices involved in these choices
are in one finite ball. As in [the path proof](README.md),
positive limiting frequency and the maximal disjoint
packing argument give linearly many bounded configurations
in the finite graphs. A prescribed length-two path $u,w,v$
can replace the first cap. Start the rays at $u,v,w$,
leaving the third vacant there. Its starting vertex is
reserved for the cap and all later operations avoid it.

For the individual edge statement, otherwise pass to a
sequence where more than $\epsilon n$ edges fail for bounds
tending to infinity. Any extra $o(n)$ vertices discarded
by the limit lemma cost only $o(n)$ edges. A surviving
bad edge stays bad under deletion. Thus at least
$(2\epsilon n-o(n))/\Delta$ vertices are incident to one. The chance of being such a vertex
does not tend to zero. But whether **all** incident edges
have configurations of order at most $m$ is visible in the
radius-$(m+1)$ ball, since each configuration is connected.
In the limit every edge at the root has such a witness
for some finite $m$, by the ray argument. There are only
finitely many incident edges. Letting $m$ increase gives
probability tending to one, a contradiction. For length-two
paths use their middle vertex for the count, with at most
$\Delta^2$ such paths per vertex, and the same argument.
