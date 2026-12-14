# One factor for every four-edge cut

The existence result for primitive cubic graphs is **previously known**.
See T. Kaiser and R. Škrekovski, [*Cycles intersecting edge-cuts of
prescribed sizes*, Theorem 3.3(b) and Corollary 3.5](https://dmtcs.episciences.org/3465/pdf)
and the [journal paper](https://doi.org/10.1137/070683635).
They prove the stronger existence statement for bridgeless cubic
graphs meeting all bonds of sizes three and four. In a primitive
carrier all cuts of size four are bonds. The proof below was
developed independently in this investigation. The applications
are the [two-tree inequality](EXCESS.md) and [simultaneous
turn criterion](TURNS.md).

**Theorem.** Let $Q$ be a finite simple 3-connected cubic graph
in which every three-edge cut isolates a vertex. There is one
spanning 2-factor using at least two edges of **every** four-edge
cut, including crossing cuts. Here a cut is the entire
edge boundary $\delta(U)$ of a nonempty proper vertex set.
No hierarchy need be chosen.

We use the [four-terminal matching lemma](README.md#a-four-terminal-matching-lemma).
For a vertex set $D$ with four edges out, call their incidences
at $D$ its ports. A supported partition of these ports into two
pairs means that each of the following choices can be realized
by a set of edges giving degree two at every site of $D$,
counting chosen ports.

* All four ports.
* Any two ports from different pairs.

We will require certain interior cuts to be hit in every
realization we use. The partition need not describe the pairing
along paths inside $D$.

Call a cut proper here if it has four edges and at least four
vertices on each side. Any four-edge cut has even sides by
cubicity. A side of order two consists of adjacent vertices
and its boundary is hit automatically by every 2-factor.
Both sides of any four-edge cut are connected, since two
components would cost at least six edges. A side of order
at least four has internal minimum degree at least two.
Otherwise deleting one vertex would give a cut of size at
most three with nonsingletons on both sides.

## When two proper cuts cross

Say two cuts cross if all four intersections of sides are
nonempty. For crossing proper cuts, each intersection has at
least two vertices. At a common vertex the two internal edge
sets each have size at least two among three, so they share
an edge. By submodularity each intersection has four edges
out. Indeed the intersection and union have boundary at
least four by primitivity, and the sum is at most eight.
Equality excludes any edge between the two differences.
Using the opposite choice of one side excludes the other
diagonal as well.

Consequently the four intersections form a cyclic partition
into sectors, with edges between sectors only at consecutive
positions, exactly two at each interface. To see the count,
adjacent interface sizes sum to four at each sector, while
opposite ones sum to four by the original cuts. Every sector
is connected.

Refine to a cyclic partition of **maximum number of sectors**
with these properties, still refining the initial four
sectors in cyclic order, with every sector of order at least
two. In the rooted use below we additionally keep a specified
nonempty exterior set together in one sector. It was together
already in the initial partition, and the further cuts we
consider do not split that set.

**Claim.** Except for a graph of order eight described below,
every proper cut under consideration has one side contained in
one sector, or has its two sides formed by consecutive sectors.

Color the sides of the proposed cut with two colors. We need
only the case where neither side is contained in a single
sector. Call a sector mixed if both colors occur in it.

A mixed sector $S$ of order at least four has at least two
vertices of each color, by the common-edge argument. If $e$
edges inside $S$ cross colors, summing the boundaries of the
two color classes within $S$ gives
$$
                            4+2e\ge8.
$$
Thus $e\ge2$. At equality each class has boundary four
and exactly two links outside $S$.

In a sector of order two each of its vertices has one link
to each adjacent sector. Otherwise adding that vertex to
one neighbor sector lowers its boundary to three, contrary
to primitivity. If such a sector is mixed, the internal edge
crosses colors. Both links of each vertex must then lead
to its own color by the minimum degree inside each side of
the proposed cut. In particular **both neighboring sectors
are mixed**.

It follows that a mixed two-vertex sector is possible only
with four mixed sectors, each of order two. Indeed if its
two neighbors both have order at least four the three already
cost five crossings. Otherwise the neighboring mixed pair
of order two forces a fourth mixed sector. Four crossings
then exhaust the budget, so all four mixed sectors have
order two and no intersector edge crosses colors. Their
neighbors must all be mixed, hence there are just these four
sectors. The graph consists of two monochromatic four-cycles
joined by the four internal sector edges in matching order.
It has a Hamiltonian cycle, by deleting a corresponding edge
in each four-cycle and joining their ends across the two
sectors. This settles the theorem in this exceptional case.
In rooted applications the exterior of order at least four
cannot be together in a sector in this case.

Otherwise there are at most two mixed sectors. If there is
only one, the other sectors must include both colors, since
neither side is confined to one sector. There are at least
two crossings at a monochromatic-to-monochromatic interface.
Thus the mixed sector has exactly two internal crossings,
no crossing along either of its interfaces, and neighbors
of opposite colors. Split it into its color classes in the
order of those neighbors. This gives a permitted refinement,
a contradiction.

If there are two mixed sectors, each has exactly two internal
crossings and there are no intersector crossings. Each has
a monochromatic neighbor since there are at least four
sectors. The two links to that neighbor use up the entire
external allowance of one color class, leaving both other
links for the other class. Again split the sector in that
order. Its classes are connected since each has boundary
four. These refinements preserve any specified exterior
because the proposed cut does not split it. This proves
that there are no mixed sectors. Exactly two interfaces
then cross colors, proving the claim.

## A chain inside the ring

Consider a consecutive chain of sectors with two left and
two right external links. Suppose at each sector we have
a supported partition of its four ports respecting all
required cuts inside that sector. We can give the entire
chain a supported partition while using **at least one
edge at every internal interface**.

For an individual sector the possibilities are as follows.

* If the partition groups the two left and the two right
  ports, any one left and one right work, as do all four.
* Otherwise each left port is paired with one right port.
  For one used port per side we can transmit a prescribed
  bijection, choosing the right port in the **other** pair.
  Also both ports on just one side work, as do all four.

If any sector has the first type, use the first type of
partition for the chain. Any specified single port at each
end can be realized using one link at every interface.
Propagate the bijections from the ends until reaching a
first-type sector, which accepts either choice on either
side. Other first-type sectors permit arbitrary transmission.
To use all four external links use both links everywhere.

If all sectors have the second type, compose their bijections,
including the actual identifications of links between sectors.
Choose the chain partition of second type whose allowed
bijection is this composition. For an external choice of
one on each side use one at every interface. For both on
just one side or all four, use both links at every internal
interface. The end sectors have the requisite choices.
The single-sector case is immediate.

Each proper interval cut strictly inside the chain or
touching one chain end crosses at least one internal
interface, unless it encloses the entire chain. Thus all
such cuts are hit. The whole chain also uses at least two
external links in every supported state.

## Induction and closure

For a side $D$ of a four-edge cut, with at least four vertices
outside, we prove by induction on its order that it has a
supported partition hitting every proper cut with a side
strictly inside $D$. This includes sides of order two as a
base case by the matching lemma.

Among the proper sides strictly inside $D$, call a side strong
if it crosses none of the other such sides. The maximal strong
sides are disjoint. Indeed they cannot cross, and two that
intersect without nesting would cross because the exterior
of $D$ is nonempty.

If every proper side strictly inside $D$ belongs to or is
contained in one of these maximal strong sides, apply induction
to them and replace each by the two-site gadget of
[the composition lemma](README.md#composition). Apply the
four-terminal matching lemma to the resulting interior of
$D$, and expand. Connectivity and bridgelessness hold by
the cited composition argument. All requested cuts are
hit, including those of the replaced sides themselves.

Otherwise take a proper side $X$ strictly inside $D$ not
contained in any maximal strong side. It is not strong, so
there is another proper side $Y$ strictly inside $D$ crossing
it. Use the maximal cyclic refinement for this pair, keeping
$V(Q)\setminus D$ together in sector $S_0$. Put
$W=V(Q)\setminus S_0$. This is a proper side since it has
at least three sectors and $S_0$ contains the exterior of
order at least four. We have $X\subseteq W\subseteq D$.
By the claim, no proper side strictly inside $D$ can cross
$W$. Thus if $W$ were strictly smaller than $D$ it would
be strong and $X$ would be contained in a maximal strong
side. Consequently $W=D$.

Now $D$ is the chain of all sectors other than $S_0$.
Apply induction to each. By the claim every required side
is inside one sector or is a consecutive interval of this
chain. Indeed a side strictly inside $D$ cannot contain
$S_0$, and if its complement is contained in a sector that
sector must contain $S_0$ and hence equal $S_0$. The chain
argument proves the desired support, finishing the induction.

Finally, if there are no crossing proper cuts anywhere in
$Q$, orient them away from a fixed vertex. These sides form
a laminar family, so [the hierarchy theorem](README.md)
applies. Otherwise use a maximal cyclic refinement of any
crossing pair, without a prescribed exterior. Except in
the order-eight case already settled, apply the induction
to every sector and request all four ports at each. Select
all links between sectors. This gives a spanning 2-factor.
Every proper cut is hit by the claim and the requirements
inside the sectors. The automatic two-site case completes
the proof.
