# Long passages at every pair of ports

Use [packet 049's setting](../../boundary049/packing/README.md).
Thus $Q$ is simple, cubic and 3-connected, and every
three-edge cut isolates a vertex. Write $b(U)$ for the number
of edges leaving a site set $U$. On $U$ use any of the
[seven assignments](../../boundary046/obstruction/README.md#seven-exact-regions)
with arbitrary port assignments, including all singletons.
Suppose the expansion on $U$ has no simple dyadic cycle.

A passage between two outlets of a four-edge shore is a
simple path in the shore between their inner ends, lifted
using a single simple path at each visited site between
the indicated incidences. At the ends use the outlets to
specify the other incidences. Its cost is the number of
**expanded vertices** used. Thus a cyclic concatenation
of disjoint passages joined by single links has length
exactly the sum of their costs. Write $k$-flexible for a
shore on which **each** of the six passage lists contains
$$
                         a,a+2,\ldots,a+2k ,
$$
allowing different $a$ for different pairs. All $k$
increments can be required to be independent binary
choices, with the same end incidences.

**Theorem.** For each $k\ge1$ and $\epsilon>0$ there are
constants $M,N,\eta>0$ with the following consequences for
$m=|U|\ge N$, $b(U)\le\eta m$.

* At least $(1-\epsilon)m$ sites lie in $k$-flexible shores
  of order at most $M$ contained in $U$. In particular
  the same coverage can be attained **disjointly**.
* If $Q[U]$ is 2-connected, for **any** two distinct sites
  $x,y$ there are simple $x$–$y$ paths whose expanded costs
  give such a progression. For this statement use a fixed
  attainable vertex count independent of the passage at $x,y$.
  If each has a specified incidence leaving $U$, use
  those incidences for the actual passages. Otherwise at
  each end fix a further incidence distinct from its
  first link, which is fixed before choosing increments.

In particular every sufficiently large surviving four-edge
shore is $k$-flexible. The theorem strengthens a gcd
condition to intervals of unbounded width at **every**
pair, also on assigned expansions. The progression need
not start near a shortest passage. We [apply this result
to arbitrary jumps between nested shores](LAYERS.md),
including [a lower bound on actual layer diameters](DIAMETER.md).

## All six turns in one finite shore of the limit

Take a sequence with $m\to\infty$, $b(U)=o(m)$ and pass to
a uniform-root limit of the decorated carriers, retaining
the assignment and the incidences with their port labels.
These decorations have finitely many types. By [the
exhaustion theorem](../../boundary049/packing/LIMIT.md),
almost surely the carrier $H$ is infinite, one-ended and
cubic with four disjoint rays, and every finite set is
contained in a finite four-edge shore. Also $H$ stays
connected after any two vertex deletions. Indeed there is
only one infinite component, and no finite component by
the four-neighbor property for nonsingletons and cubicity
for singletons. By [the recurrence argument](../../boundary043/README.md#transfer-from-a-typical-vertex)
every undecorated finite rooted ball type that occurs
occurs infinitely often, almost surely.

Fix four disjoint rays, a finite shore containing their starts
and the root, and a starting pair of rays. Each ray crosses
the shore once and the four crossing edges are distinct.
Join the two inner ends inside the shore, then use the two
rays outwards. We maintain two disjoint paths through
successive operations on the ray tails. An operation may
change the occupied pair and interchange the paths.

Use [the spare-ray construction](../../boundary043/ROUTING.md#a-spare-path-past-each-chosen-piece).
We specify its inputs and the counts here.

* If there are infinitely many nonsingletons, take disjoint
  edges incident to them as the finite pieces, each chosen
  far enough to avoid all earlier requirements. An edge
  misses at least two rays. A passage between distinct
  landings in such a piece uses its two sites. At its
  designated nonsingleton we can independently add one
  vertex, using the two successive counts available for
  **every** pair of incidences by the assignment table.
  Two such choices together add two.
* Otherwise protect the finitely many nonsingletons in
  the initial shore. In the remaining all-singleton part
  use copies of [the four-path piece](../../boundary043/PIECE.md)
  of some fixed order $b$. Copies missing at least one
  ray are available arbitrarily far out. Indeed put one
  occurrence and all its neighbors inside a finite shore
  and repeat that finite ball far out by recurrence.
  The repeated shore still has four exits. Each ray
  visiting it has to enter and leave, so at most two rays
  can visit. At more than $(2k-1)b(b-1)$ copies with
  distinct landings, some ordered landing type occurs
  at least $2k$ times. At two copies of the same type
  the identity $p+q-r-s=2$ gives an independent increment
  of two. Passing from edge counts to vertex counts
  preserves the identity.

In either case, [moving the occupied pair and passing through
a piece](../../boundary043/ROUTING.md#moving-the-two-occupied-rays)
uses only the stated connectivity, a spare ray and arbitrarily
distant copies. In particular the piece can be visited on
one path, with two distinct landings, while the second path
runs on an untouched ray. All options are protected before
the next operation. The other sites can use any fixed counts
independent of the turn, for instance $1,3,5,7,5,5,5$ on
$1,3,7,15,K,A,B$ respectively. Thus we have two arms out of
the initial turn carrying $k$ independent increments of two
in total.

Now **reserve five further connected sections** as in that
construction. In each section the connections between the
four rays, with interiors off the rays, give a connected
graph on the four indices. Its moves on pairs are connected
because transpositions on the edges of a connected graph
generate all permutations. We can stay in place or move
one occupied index to an adjacent vacant index, the other
path continuing straight. Hence each section increases
the number of reachable pairs by at least one until all six
are reachable. The five sections suffice before specifying
the output pair.

Choose one finite outer shore containing the entire construction
and all its neighbors. The four rays cross its boundary
exactly once each. Given any two outlets, choose the final
moves to reach those rays and follow them to their exits.
Trim the exiting edges. The initial turn joined the two
paths once, so this is a **single simple passage** with
all $k$ increments for each of the six choices. In
particular the root belongs to a finite $k$-flexible shore.

## Uniformity and arbitrary poles

If the first assertion failed, take $M\to\infty$, $m\to\infty$
and $b(U)/m\to0$ in failing examples. For any fixed order
bound $L$, membership of the root in such a shore of order
at most $L$ is a finite-ball event. In the finite carriers
ignore the vanishing fraction of sites within distance $L+1$
of an outgoing edge of $U$. The shore is connected and the
ball sees all its exits. In the limit these probabilities
tend to one as $L$ grows, contradicting the failures.
For fixed $M$ a maximal disjoint selection has linear size
when $\epsilon<1$, since every covered site lies within
distance $M$ of a selected shore and the degrees are bounded.

Increase $N$ if necessary, using the first assertion with
$\min(\epsilon,1/2)$. Choose a flexible shore missing $x,y$.
By 2-connectivity two vertex-disjoint paths join $x,y$ to
distinct sites of this shore. Indeed after deleting any
one vertex a surviving pole can still reach a surviving
site, so apply Menger and stop on first entry. The entering
edges prescribe two outlets. Join the paths by the flexible
passage for that pair. Use fixed counts elsewhere, including
at $x,y$ as above. This is simple because the links avoid
the shore up to entry and avoid one another. This proves
the second assertion.

Finally, use the second assertion on individual four-edge
shores. Their boundary is four and each is 2-connected, so
all those above a fixed order $a$ are $k$-flexible. Apply
[the disjoint packing theorem](../../boundary049/packing/README.md)
with that lower bound to obtain the first assertion with
disjoint coverage, adjusting the constants as needed.

The proof establishes existence with non-effective constants.
It imposes no assumption on the distances between the small
shores or the lengths of the links to them.
