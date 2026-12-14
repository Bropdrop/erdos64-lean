# A forbidden infinite family of contacts

**Theorem.** A connected cubic dyadic-free graph that stays
connected after removal of any two vertices cannot contain an
infinite sequence of tripods as in the [diagram](README.md)
with three disjoint rays as rails, bounded arm and gap lengths
and the arm hypothesis in [the variable-length theorem](VARIABLE.md).
In particular this holds whenever the arms have length at most
five and the gaps have any fixed bound.

Apply the [arithmetic theorem](README.md) to the prefixes.
Pass to unbounded prefix lengths with the same prime $p$.
Since the exceptional count is bounded, in a tail all arm
gcds are $p$ and all gap lengths are multiples of $p$. Each
column has a selected arm of length $p$. Drop a further
finite prefix so that either no gap is mixed or infinitely
many gaps are mixed.

Form the external graph of this infinite band exactly as in
[the volume argument](VOLUME.md#the-external-components),
with just three extreme rail points at the finite end.
Give each selected arm its own private leaf color and all
other leaves color zero. From each selected arm there is a
**finite** external path to another color by deleting the
two ends of the arm and using connectivity. For any finite
number $k$ of distinct selected arms take one such path per
arm. As in [the mixed pairing argument](VOLUME.md#counting-short-connections),
their finite union gives at least $k/(4p)$ pairwise disjoint
ears between different colors, allowing for at most three
paths discarded at the extreme rail points. Their lengths
can be arbitrarily large but each is finite.

Use [the ear construction](EARS.md) with the modifications
in [the variable-length argument](VARIABLE.md). There is no
need to bin positions or bound the ear lengths now. Discard
the bounded number of paths touching the first twenty
positions. Either three enlarged intervals are disjoint or
arbitrarily many share one stabbing position as $k$ grows.
In the latter case the same bounded exclusions, selection
of the side of the selected-arm end, and bit test when
bipartite give the required two ears. Point the left turn
outward to the left and the right turn to the right. In
both cases we have a finite simple cycle of length $L$
nonzero modulo $p$, even in the bipartite case, and room
to extend its right turn **without bound**.

Use the [prescribed-state cap](VARIABLE.md#a-cap-with-prescribed-starting-state).
Choose arbitrarily large powers $P$ in the residue of $L$
modulo $p$. With the notation there, the first $h$ for which
$M(h)\ge P-C-6B$ exists and tends to infinity as $P$ grows.
The cap has the required parity already in the bipartite
case. Otherwise, for all sufficiently large $P$ the cap
contains a mixed gap after its first gap, so parity can be
adjusted. The interval lemma puts $P$ on a simple cycle.
This contradiction proves the theorem.

In the [one-ended cubic limits of surviving singleton
cores](../../boundary048/topology/README.md#what-the-local-result-forces-together)
the connectivity hypothesis holds. After at most two vertex
deletions there is one infinite component and no finite
component, by the four-neighbor condition for nonsingletons
and cubicity for singletons. Thus recurring contacts in those
limits cannot have the stated simultaneous order and bounded
lengths. Recurrence alone does not guarantee these conditions.
