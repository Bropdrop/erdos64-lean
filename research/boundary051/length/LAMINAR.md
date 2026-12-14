# Uniform edge probabilities with a hierarchy of four-edge cuts

**Theorem.** In a finite connected bridgeless cubic graph,
allowing parallel edges but no loops, fix any laminar family
of shores of four-edge cuts, requiring each shore and its
complement to be connected. There is a distribution on
spanning 2-factors hitting every indicated cut such that
**every edge has probability $2/3$** of being selected.

In particular every indicated cut has probability exactly
$1/3$ of being used at all four edges. One can impose *all*
the hits of the hierarchy while choosing a factor attaining
at least one third of the total nonnegative weight on any
weighted list of these all-four events. This strengthens
[the simultaneous prescription](PRESCRIBE.md#a-positive-fraction-simultaneously)
for every compatible hierarchy.

## Matching distributions on a split

Take complements, so we seek perfect matchings with all edge
marginals $1/3$ and either zero or two matches on each
indicated cut. Induct on the number of distinct cuts. For
none this follows from Edmonds' perfect matching polytope
as in [the averaging argument](PRESCRIBE.md#a-positive-fraction-simultaneously).

Split at an indicated cut, labeling its links $1,2,3,4$.
Every remaining cut is represented on one side by a shore
strictly contained in that side. Indeed the cuts do not
cross, and we may orient each by taking complements.
Within each side these chosen shores form a laminar family
since they do not cross and there is a nonempty exterior.

On a given side take distributions on matchings covering
the sites, allowing either zero or two of the four external
links and requiring all the other indicated cuts on that
side to use zero or two matches. Require marginal $1/3$
on all internal edges and the four links. The probability
of no external matches is $1/3$, by summing the four link
probabilities. For every split $\{i,j\},\{k,l\}$ the
probabilities of matching the pair $ij$ and of matching
the complementary pair $kl$ are equal, by comparing the
sum of the two marginals on each pair. Write both as
$t_{ij|kl}/3$. Thus the three coordinates $t$ are
nonnegative and sum to one. The set of attainable $t$ is a
compact convex subset of this triangle by taking the image
of the finite distribution polytope.

**Each side's set meets each edge of the triangle.**
To forbid the two complementary pairs $ij,kl$, close the
side by two new adjacent cubic sites with $i,j$ at one
and $k,l$ at the other. This connected graph is bridgeless.
A bridge away from the new central edge would lift to one
in the unsplit graph by restoring the opposite connected
side. Each new site has links to the connected retained
side, so the central edge lies on a cycle. The retained
shores and their complements remain connected, again by
replacement of a connected part by a connected part.
Induction applies to all remaining cuts there. Restrict
the resulting matching distribution to this side with its
four ports. The central edge is either used, with no
external matches, or omitted, with one external match at
each of the two new sites. In particular $t_{ij|kl}=0$.

## Gluing

Two compact convex subsets of a triangle each meeting all
three edges intersect. Otherwise strictly separate them
by a line. Every edge would contain points strictly on
opposite sides, requiring each edge to have its two
vertices strictly separated. This is impossible on a
triangle.

Choose an attainable common $t$. The two distributions
then agree on the full law of the external matching set.
Sample that set once and the two sides conditionally on
it. Restore the actual links, selecting each indicated by
the common choice once. This is a perfect matching with
all edge marginals $1/3$, respecting all the restrictions.
Taking complements proves the theorem.

## A consequence and a boundary

When the primitive carrier has no crossing pair of proper
four-edge cuts, the [many disjoint configurations](PRESCRIBE.md#a-positive-fraction-simultaneously)
can thus be obtained in one factor **hitting every four-edge
cut**. Orient all proper cuts away from a fixed site to
get a laminar family, assign unit weight to the packed
cuts and zero to the others, and use the theorem in place
of unrestricted averaging. Two-site shores are hit
automatically. More generally one may always enforce a
laminar hierarchy containing the packed cuts.

The assertion on edge probabilities cannot simply include
all crossing cuts. For example take five two-vertex sectors
in cyclic order with one internal edge each. Join successive
sectors by two parallel lanes, meaning one link per vertex
on each side. Use straight identifications throughout.
This is the pentagonal prism, a connected bridgeless cubic
graph. In a 2-factor the number of links used at every
interface has the same parity, by summing degrees in each
sector. If all counts were one, every sector would use its
internal edge, switching lanes between entry and exit.
Five switches cannot return to the starting lane. Thus
all counts are zero or two. At most one count can be zero
if all four-edge cuts are hit. Two empty interfaces bound
an interval of sectors with no selected exit. Both sides
of such a cut are connected. Consequently at least eight
of the ten links are used, contradicting the expected
$20/3$ under the proposed uniform marginals.
