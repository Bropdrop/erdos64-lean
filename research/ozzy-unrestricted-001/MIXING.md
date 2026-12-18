# A second return without a three-edge cut

Use the packet 048 minimum H, of order n, with no dyadic cycle and
total degree deficit at most two. Its degree-two vertices are the two
terminals. Every nonempty proper induced subgraph has deficit at
least three. A return through K has distinct endpoints outside K and
all interior vertices in K. We count lengths 2, 4, 8, ... as powers.

Take a set X of t ≥ 3 vertices. Let K be any nonempty terminal-free
set disjoint from X, with every edge leaving K going to X. Write m
for the number of these edges. No connectivity, degree ceiling or
assumption of a three-edge cut is needed.

## Counting across levels

For each power p, take a maximum family of returns of length p
through K with disjoint interiors. Denote its size by f(K,p). Write
R(K,p) for the graph of all available endpoint pairs on X, and put

    w(K,p) = max(f(K,p), 2 [R(K,p) has an odd cycle]).

If K ranges over disjoint regions, then for each p the sum of these
weights is at most c(t), where c(t) = 2t − 3 for t = 3,4 and
c(t) = 2t − 4 otherwise. Indeed when using f(K,p) take the individual
path interiors as separate regions for the fixed-level packing lemma.
When using the odd-cycle bonus leave K intact instead. All selected
regions are disjoint at this level. Nothing requires the selections at
different levels to be disjoint.

**Claim.** The sum over p of w(K,p) is at least two unless all of
the following hold.

* Every power return has one and the same length P ≥ 8, and all such
  returns pairwise intersect in K. Their endpoint graph is bipartite.
* m ≥ 4. The m interior ends T of the boundary edges are distinct,
  no two members of T have a common neighbor in K, and h = |K| − 2m
  satisfies h ≥ 1 and m ≤ 5h + 33.
* Color T by the two colors of the corresponding X endpoints in
  R(K,P). For every such coloring there are two vertex-disjoint
  paths in K between opposite colors whose lengths, after appending
  their two boundary edges each, are unequal and sum to a power. At
  least one of the lengths is a nonpower. The endpoints in X need not all be distinct.

In particular any region with |K| ≤ 2m contributes at least two
units. If s disjoint regions of this kind all have order at most b
then 2s ≤ c(t) floor(log₂(b+1)). This also applies to any regions
that have a two-edge or a four-edge return.

## Short returns

The deficit lower bound gives m ≥ 3. The boundary deletion lemma
forces a return after deleting any one boundary edge, and after
deleting any two for m ≥ 5. At m = 3 every pair works, so either
two levels occur or the single level contains a triangle. Assume
henceforth m ≥ 4 and total weight one, so a single power occurs,
the corresponding endpoint graph is bipartite and no two returns
have disjoint interiors.

If that power is two, all returns have a common center in K. Three
outside neighbors there give a triangle, and with only two outside
neighbors deleting one of their incidences kills all returns. This
rules out two. The boundary now has distinct interior ends T, since
any repeated end gives length two.

On T draw an edge for each pair that serves as the two inner ends
of a power return. This graph is bipartite by pulling back the colors
on X. Its vertex cover number is at least two, and at least three if
m ≥ 5, by the deletions above. By the bipartite matching theorem it
has a matching of that size.

Suppose the power is four. Each matching edge is realized by a triple
u,z,v in K, with u,v the matched ends. A vertex z cannot see three
members of T. If two of the three have the same outside neighbor
they make a square through z. Otherwise the three outside neighbors
give a triangle of returns. Thus distinct matched pairs have distinct
centers.

For m ≥ 5 take three matching edges. Each pair of triples intersects,
so one center must be an end of the other triple. Each center is
an end of at most one other triple, since the matched ends are all
distinct. Covering all three intersections forces a directed triangle
of these containments. Thus the centers form a triangle, all are in
T, and each sees also its other matched end in T, a contradiction.

For m = 4 every vertex of T must be cubic in H. If one is high,
deleting its boundary edge and any other leaves deficit at K at most
one and two surviving boundary edges. The return lemma forces every
pair among the other three, a triangle. Now take two matched triples.
By intersection, one center z is an end of the other triple. Its
two neighbors in K are the ends of the first triple, so the second
center w must be one of those two ends. The four vertices of T
therefore form a path a,z,w,b. They induce only this path since ab
would give a square. Both a,b need a second neighbor in K, so K − T
is nonempty. It has no terminals and only two edges leaving, contrary
to the deficit lower bound.

## A surviving single level

No pair of members of T has a common neighbor in K. Such a neighbor
would yield either a square or a four-edge return. Their neighborhoods
in K are therefore disjoint sets of size at least two, proving
|K| ≥ 2m.

In fact put h = |K| − 2m and Y = K − T. The graph on T has maximum
degree one, so each member of T is either matched to its unique
neighbor in T or unmatched. Here “matched” refers only to adjacency
in H[T], independently of the earlier return matching. At most h
members are unmatched, since they are outside the union of those
disjoint neighborhoods. For each matched contact choose a single
representative vertex in Y adjacent to it. The chosen representatives
are distinct, have degree at least two in H[Y], and are paired by
the matching on their contacts.

Consider two different representatives joined by a two-edge path in
Y. Unless they are paired to each other, extend both ends by three
edges, via the attached contact, its mate and its mate's outside
endpoint. All interior vertices are distinct. Coincident outside
ends would yield an eight-cycle. Thus this gives an eight-edge
return, so the two mates used at the outside ends have opposite
colors. In particular any vertex of Y has at most four representative
neighbors. Within either color (assigned by the mate), any two of
them must be paired.

If h = 0, every vertex in Y is a representative. Take a cycle in
H[Y], which exists by the degree bound. On a triangle no two of the
three representatives can be paired since the edge between them
would make a square through their two contacts. The preceding
two-edge test now makes the three mates pairwise opposite, impossible.
Otherwise the cycle has length l ≥ 5. Each consecutive four-edge
segment extends via the two actual contacts and their outside edges
to an eight-edge return, since equal ends would give an eight-cycle.
Thus stepping four at a time reverses the colors of the contacts.
Consequently l/gcd(l,4) is even, i.e. 8 divides l. Dyadic exclusion
then gives l ≥ 24. But a twelve-edge segment extends in the same
way to a sixteen-edge return, contradicting the single level.
This proves h ≥ 1.

For a quantitative bound consider all the eight-edge returns just
constructed from two-edge paths in Y. If there is one, fix it. Drop
from the representatives its three vertices in Y (when represented)
and the representatives of its four contacts. The two ends of its
two-edge path occur in both lists, so at most five representatives
are lost. If no such return exists, drop nothing. Write g ≥ m − h − 5
for the remaining number. Outside the at most three fixed vertices
in Y, any two remaining representative neighbors of a single vertex
must be paired. Otherwise the construction produces a return
internally disjoint from the fixed one, or produces a first one if
none existed. A paired pair has at most one common neighbor by
square exclusion. Counting incidences in H[Y] from all vertices to
remaining representatives gives

    2g ≤ |Y| + g/2 + 9 = m + h + g/2 + 9.

Indeed count one per vertex, at most one extra per paired pair, and
at most three extras per fixed vertex. This yields m ≤ 5h + 33.

For the last assertion split T into the two color classes. Each has
at least two members by the matching. Adjoin to H[K] one fresh hub
per class, adjacent just to its members. All vertices of K have their
original degrees and the hubs together cost at most two deficit.
There are at most n − 1 vertices since t ≥ 3. A dyadic cycle is forced.
It cannot stay in K or use just one hub. The latter would open to a
monochromatic return or a forbidden dyadic cycle if the outside ends
coincided. Removing both hubs gives two disjoint paths as claimed.
A path with coincident outside ends is impossible as well, since its
two inner ends have opposite colors. The lengths cannot be equal, since
they would then both be powers and give disjoint returns. Nor can
both be powers, since two powers summing to a power must be equal.
If one is P, their sum must be at least 4P and the other length is
at least 3P. In this case |K| ≥ 4P − 2. Thus for |K| < 4P − 2
both are nonpowers.

This last split is adapted from the two-hub test of packets 018–019
to the two-deficit minimum. The count uses RETURN_PACKING.md and
the boundary-edge deletion lemma in DEVINE.md. It leaves the large
single-level case open and does not force a cycle in H unconditionally.

## Finite sanity check

Run `python3 -I check_mixing.py` in the research folder with packet
004 next to that folder. Alternatively pass the path to packet 004's
`base_certificates.json` as the first argument. The script enumerates
all simple returns for the 37,771 connected sets of sizes one through
nine in the four labelled packet 004 bases. In 37,337 cases it finds
multiple levels. Of the others, 96 and 62 have odd cycles among the
pairs at lengths two and four respectively. The remaining 262 and
14 have two internally disjoint returns at those respective lengths.
The hosts admit 16-cycles, but the tested return interiors are short.
This local check does not test the unrestricted conjecture.
