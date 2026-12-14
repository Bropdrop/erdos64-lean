# Packet 072 — K4 block descent and universal exact terminal paths

14 December 2026. Restricted written graph arguments supported by a complete
finite certificate. No Lean formalization, external peer review, historical
priority, or resolution of the unrestricted Erdős–Gyárfás conjecture is claimed.

## Source revisions and verification status

Independently retrieved starting revisions:
- odd-descent: 666770811c5f20e715207462d431ccf3a34af565
- cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
- short-arms-067: 3ff9d11db2ad718d61d22459b0fcbde7b86aae83
- degree-three-lift-070: c16a6668f064a6d58e5f3db7472e07a98a4955c2
- saturated-square packet 071: 55218be10c84499cfe63e09be6506d3b199b4eff (branch base).

The earlier path/packing Lean results are separate from the written
structural arguments. The results here do not use packet 061's primitive
quotient-degree result or the detour argument of packet 070 as a premise.
This is a new local test and exact descent, motivated by the surviving
higher-degree quotient vertices in packet 071. In particular, there is
no requirement that any quotient vertex have degree three.

## Theorem A — four-ring K4 blocks

Let G be a finite simple cubic graph with a spanning 2-factor whose
components have size 5 or 7. Write H for the underlying simple graph
obtained by contracting the factor rings. Assume G contains no simple
cycle of length 2^k, k>=2. Call a four-vertex clique of H a K4 block.

Then:

1. Every K4 block consists of four heptagons. The subgraph they induce
   in G consists exactly of their four rings and one matching link per
   pair of rings. It has 28 vertices, 34 edges, and 16 degree-two ports.
2. For any two distinct ports a,b of any block, simple internal a-b
   paths exist of every length in {12,13,16,17,20}.
3. Any exterior vertex has at most one edge into a block. Any outside
   C5/C7 factor ring has at most one edge into a block.
4. Distinct K4 blocks are vertex-disjoint in H, and at most one edge
   of G joins the corresponding 28-vertex blocks.

These statements are local restrictions. In particular, they do not
assert the existence of such blocks in an arbitrary counterexample.

## 1. Complete finite universe of selected K4 links

Select a single actual link for each of the six edges of a clique in H.
The selected links form a matching: each original vertex has exactly
one off-factor incidence. Label the four rings 0,1,2,3 and each ring's
three contacts by its neighboring ring. The fixed order of neighbor
labels at the four rings is respectively (1,3,2), (0,2,3), (1,3,0),
(2,0,1). At each ring of odd size n, rotate the first labeled contact
to site 0 and reflect the second to a site in 1..(n-1)/2. Every
ordered triple of distinct sites is represented exactly once up to
the ring dihedral action, since an odd cycle has no antipodal pair.
There are (n-1)(n-2)/2 possibilities: 6 for C5 and 15 for C7.

Include all sixteen ordered ring-size patterns. There are exactly
(6+15)^4 = 194481 normalized profiles. Independent normalization
does not affect the matching of contacts, whose labels are retained.

For each profile test the four triangles and the three distinct
unoriented Hamiltonian cycles of K4. On any such simple quotient
cycle, the two possible internal arc lengths at a ring of size n
with oriented contact difference d are d and n-d. Charge one link
to the ring. Convolve the two contributions 1+d and 1+n-d by an
exact integer bitset. Every represented length is realized by a
simple original-graph cycle because all visited rings are disjoint
and each is visited once.

There are exactly six normalized profiles with no dyadic direct
lift; all are C7,C7,C7,C7. An actual simple cycle of a selected
fragment projects, if it uses links, to a connected nonempty even
subgraph of K4: every ring cut is crossed evenly and has just three
links available. Thus every visited ring has projected degree two,
and the projection is one of the seven tested cycles. A cycle
using no links lies inside a single odd ring. Consequently failure
of all direct lifts is also failure of all simple cycles of this
selected fragment. The verifier independently confirms this
conclusion using unrestricted graph-level DFS on the six survivors.

## 2. Exact port spectra and additional-link exclusions

In each survivor, the three link sites on each ring have degree
three and the remaining four sites have degree two, giving 16
ports in total. For each of the 6*C(16,2)=720 unordered terminal
pairs, enumerate every simple internal path by a visited-vertex
mask, with no length cutoff. Record one actual witness for each
length and verify its endpoints, distinct vertices and every
edge. The intersection of the 720 exact length spectra is

    {12,13,16,17,20}.

For every nonadjacent terminal pair, the spectrum contains some
length L such that L+1 is in {4,8,16,32}. Thus adding an edge
between the ports creates an actual simple dyadic cycle. There
are 672 such pair instances; the remaining 48 already have an
edge and cannot receive a second one in a simple graph. Cubicity
rules out any new edge incident to a saturated nonport. Hence
the block is induced in G, including exclusion of all chords.

For every terminal pair the spectrum contains a length L with
L+2 in {4,8,16,32}. This excludes two links from distinct ports
to a common exterior vertex, using the simple exterior
two-edge path. The paths have disjoint interiors.

If an outside factor ring of size n in {5,7} receives two
links, their two contacts in it are distinct by cubicity.
Let d be their shorter cyclic distance, 1<=d<=floor(n/2).
For every block port pair and each of the five possibilities
(n,d), the checker verifies that either L+d+2 or L+n-d+2 is
a power of two for some actual internal path length L.
The corresponding cycle is simple: its block path and the
chosen exterior ring arc are disjoint, with two joining links.
All 3600 combinations pass. Thus at most one link joins any
outside factor ring to the block.

For two disjoint blocks connected by at least two links,
choose any two links. Use a length-13 path joining their two
ports in the first block and a length-17 path joining their
two ports in the second. The two paths and two links form an
actual simple cycle of length 32. This is a written universal
argument from the verified port spectra, not a bounded-order
test of possible ambient graphs.

## 3. Distinct cliques cannot overlap

Two distinct K4 cliques sharing two or three factor rings would
have a factor ring outside the first clique with at least two
links into that clique (one to each of two shared rings).
Section 2 excludes this.

Suppose two cliques share exactly one factor ring. By section 1,
both selected K4 fragments must be all-heptagon survivors.
Renumber their rings separately so the common ring is ring 0.
Normalize both profiles as before. Their relative positions
on the shared heptagon are captured by the 14 dihedral
placements of the second profile; all other rings are disjoint
and can be independently normalized. Reject placements in
which the two triples of common-ring contact sites intersect,
since the six incident matching links go to six distinct
other factor rings. This enumerates all feasible arrangements,
with 36 normalized compatible configurations.

The checker constructs the actual 49-vertex union for each.
Remove the shared-ring edges temporarily and enumerate simple
paths between each pair of contact sites of a clique, using
only that clique's other three rings internally. Each such
excursion meets the common ring only at its endpoints: other
shared-ring contact sites have degree one in this restricted
graph. Choose one excursion in each clique; their interiors
are disjoint. Then enumerate the two choices of cross-pairing
of their four distinct endpoints and both possible arcs for
each matched pair on the common ring. Retain just pairs of
arcs with disjoint vertex sets. Concatenate the two excursions
and the two arcs to produce one simple cycle, validating all
adjacencies and vertex distinctness. In every one of the 36
compatible configurations there is both a C16 and a C32.
No assumption that each clique is visited only once as a
quotient vertex is made. This completes the proof of Theorem A.

## Theorem B — exact block descent at every dyadic scale

Take any collection of p distinct K4 blocks in a graph satisfying
Theorem A. Form a graph J whose vertices are the blocks and whose
edges are actual links between distinct blocks. By Theorem A
the blocks are disjoint, the graph J is simple, and each edge
has a unique corresponding actual link. If J has a simple
cycle of length r=2^k with k>=2, then G has a simple cycle of
length exactly 16r. Indeed, at each visited block the two
cycle links meet two distinct ports (cubic matching contacts).
Use the length-13 internal path in exactly r/2 of the blocks
and the length-17 internal path in the other r/2 blocks.
All choices are independently compatible because the blocks
are disjoint and each is visited only once. Counting the r
actual links gives

    r + 13(r/2) + 17(r/2) = 16r = 2^(k+4).

This is an all-length construction with exact simplicity and
exact length. The finite certificate concerns only the
28-vertex building blocks, not the size of the resulting cycle.

### Corollary — a new global-minimum exclusion

In addition to the hypotheses of Theorem A, suppose G minimizes
order among ALL finite nonempty simple minimum-degree-at-least-three
graphs with no dyadic cycle. Then the graph J on all its K4 blocks
is 2-degenerate. If any nonempty induced subgraph of J had
minimum degree at least three, that graph would have strictly
fewer vertices than G and would contain a dyadic cycle by global
minimality; Theorem B lifts it to G, contradiction.

In particular G cannot have a spanning factor of disjoint K4
blocks. In that case every block has exactly 16 exterior
incidences, each going to a different other block. Contracting
them yields a simple 16-regular graph of order |V(G)|/28, a
valid smaller graph to which global minimality applies.

For p>=2, 2-degeneracy gives e(J)<=2p-3 by deleting vertices of
degree at most two (the final two contribute at most one edge).
There are 16p port edges at the blocks, of which 2e(J) are
counted at both ends inside their union. Hence at least
12p+6 edges leave the union. Their exterior endpoints are
distinct: outside the blocks the spanning 2-factor supplies
two incident ring edges per original vertex, leaving only one
off-factor edge. Thus |V(G)|>=28p+(12p+6)=40p+6 for p>=2.

These are conditional restrictions on a global minimum, not
an unconditional theorem that all such cubic graphs have dyadic
cycles. A dyadic-free spanning block decomposition would
instead produce a strictly smaller dyadic-free simple
16-regular graph.

## Explicit negative control and reproduction

Use four heptagons with local contact triples, in the fixed
neighbor orders above,

    ((0,1,3),(0,1,3),(0,3,2),(0,3,1)).

Number the sites of each ring consecutively, with offsets 0,7,14,21.
The six links are (0,7),(8,14),(17,21),(1,24),(3,16),(10,22).
The exact simple-cycle length set of this fragment is
{7,9,10,12,13,14,15,17,18,19,21,22,23,24}.
In particular no dyadic cycle occurs. Its 16 ports have degree
two, so it is not a counterexample to Erdős #64.

For example between ports 4 and 5 the explicit length-13 path is
4,3,2,1,24,23,22,10,9,8,7,0,6,5,
and a length-17 path is
4,3,2,1,24,23,22,21,17,18,19,20,14,8,7,0,6,5.

Run from repository root with Python 3 standard library only:

    python3 -I research/independent072/verify_k4.py

Actual local replay output:
- 194481 normalized K4 profiles, 6 survivors.
- 720 port pairs, 672 possible additional internal edges,
  720 common-exterior-neighbor checks, 3600 two-link-to-ring tests.
- Common lengths [12,13,16,17,20].
- 36 compatible shared-ring configurations; each has C16 and C32.

The locally executed script's Git blob is
6aa08c7d26887a8bcb6e64901d4f75c1f99ebdc5 and SHA256 is
7dcb3a74c8130c738668169321dbe2a811f552cf62001498e95abd82a69b6160.
The connector confirmed the committed Git blob is identical.

## Limitations and next target

This packet chooses complete quotient subgraphs as larger exact-routing
gadgets, rather than pursuing another numerical lower bound for the
specific unequal-arm fragment of packet 067. It does not show that
arbitrary primitive cubic graphs admit a C5/C7 factor, that all such
factors contain cliques, or that their block graphs have minimum degree
three. The crucial remaining mixed-block problem is to combine ordinary
pentagon/heptagon turns with the verified 28-vertex block spectra on a
dyadic cycle of a smaller graph. The exact lifting in Theorem B applies
only to cycles entirely among the K4 blocks. Larger original degrees
and general factors remain open. No historical priority is asserted.
No merge, Codex delegation or paid API request was performed.
