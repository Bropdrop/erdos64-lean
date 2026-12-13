# Chains of wide contacts

Assume the [A/B hypotheses](../../boundary029/README.md).
Work in a nonempty finite simple cubic graph of girth ten with
no simple dyadic cycle. Count all ten-cycles as faces. Every
edge is on one to three faces and every vertex has a missing
turn. Write $H$ for the graph joining two faces whose intersection
is exactly a three-edge path. The [contact theorem](../../boundary028/triple/README.md)
shows that $H$ consists of paths, isolated vertices and rings.
Here are restrictions on how the faces of one component may meet.
They use written arguments and [finite checks](check.py).

Subdivide each edge of $H$ at the contact where the two faces
are wide. This is a subgraph of the bipartite incidence graph.
A further **internal link** in a component means either

* an isolated double edge between two of its faces, represented
  by a two-step path in the incidence graph, or
* an incidence of one of its faces as the narrow face at one
  of its subdivision vertices.

These account for all other meetings within the component.
We measure spans in steps of the subdivided path or ring.

**Theorem.**

1. In a path component with at most two internal links, each
   link closes an unbalanced circuit and the spans of different
   links are edge-disjoint. This also applies to intervals of a
   path if the interval includes all subdivision vertices adjacent
   to its retained faces and has at most two links with both ends
   retained.
2. A ring without internal links is unbalanced. Any ring with
   internal links has at least three links and at least ten faces.
   In particular $H$ has girth at least seven and no eight-cycle.
3. More generally consider any balanced simple incidence circuit
   of $m$ faces, with $k$ joins where the two consecutive faces
   meet along a single edge. Call it clean if the scheduled joins
   are the only meetings among its faces. For a clean circuit
   with $m\ge11$ every even length in
   $[2m+2k+4,5m-6]$ occurs as a simple cycle. A clean circuit
   with $k\le2$ can only be the [balanced square](../../boundary029/small/README.md)
   made from two distinct isolated pairs of $H$. No shortestness
   hypothesis is needed.

For example the interval bound forces $4k>m-14$ on a clean
balanced circuit with $m\ge11$, since otherwise the upper bound
is at least twice the lower bound. Nothing here implies that an
arbitrary component has few links.

## The length interval

Use the [one-arc formula](../../boundary029/lifts/README.md#scheduled-contacts).
Between joins of widths $a,b\in\{1,3\}$ the two arc lengths
are positive with sum $10-a-b$. If $a=b=3$ they are one and
three by the run pattern. The cost of a join is zero or its
width, toggled by changing either incident arc. All assignments
on a balanced circuit give even length. On a clean circuit all
of them are simple. A length at most ten is impossible since
each chosen arc contains a private edge and no face can use
private edges of two different faces.

Reserve ten consecutive positions, counting both boundary
joins with this block. Let $M$ be the sum of the mean arc
lengths in the block. Whatever the choices just outside it, the
block realizes every length of the forced parity from
$\min(40,M+4)$ through 47. This is the first finite calculation
below. There are always at least four consecutive lengths of
that parity.

The mean arc sum on the whole circuit is $2m+2k$. On the
remaining string of $m-10$ positions make every internal join
empty. Between the two complementary assignments take the one
of smaller arc sum. Its contribution outside the block is at
most $2m+2k-M$. Alternatively make all those joins full,
taking the larger sum. The mean arc sum plus those widths is
$5(m-10)-(a+b)/2$, where $a,b$ are the boundary widths, so
we obtain at least $5(m-10)-3$. The two outside assignments
can be connected by changing one choice at a time. Each such
move changes the outside cost by at most eight, since the arc
difference is at most eight minus the two adjacent widths.
The block realizes all even totals in the corresponding translated
interval at each step. These intervals cover without an even gap
as they contain the translates of $[40,47]$.
This proves the interval bound.

For $k\le2$ and $14\le m\le21$ the interval contains 64.
For $m\ge22$ it spans a ratio of at least two. Below order
14 a direct calculation leaves only $(m,k)=(4,2),(6,2)$.
The square was already classified. The six-face test below
rules out the other case.

## One extra meeting

An extra meeting here is a single further incidence of a
circuit face at a scheduled contact, or one further contact
joining two circuit faces. Only one such extra identification
is allowed. Two more conclusions hold.

* If $k\le1$ no balanced circuit is possible even with this
  extra meeting.
* For $k=2$ the same impossibility holds when the extra meeting
  is a wide run on a face between a width-one and a width-three
  join, and this face is wide at the extra meeting and narrow
  or on a double at the width-one join. The other end of the
  extra meeting must be a wide face sharing the full run or
  a scheduled width-one join whose wide face shares the full run.

At a face where the extra run is unscheduled, using the arc
avoiding that run restores simplicity. For $k\le1$ we can take
a shorter arc, breaking a tie as needed. Indeed at two wide
joins only the arc of length three has space. Between a wide
and a one-edge join the arcs are one and five, two and four,
or three and three. The extra run needs at least one edge
before and after it. In the second conclusion the arcs are
one and five with the wide run on the latter.

For $m\ge15$ put the protected face immediately outside the
reserved block. On the rest of the outside string use the
complementary choices as before. The join to the protected
face contributes half its width on average, losing at most
$3/2$ in either bound. Fixing the shorter arc improves or keeps
its mean for the lower bound and loses at most two in the upper
bound. The same single-choice interpolation thus covers every
even total from $2m+10$ through $5m-10$. This includes 64 for
$15\le m\le27$, includes 128 for $28\le m\le29$, and spans
a ratio of at least two thereafter. The protected finite tests
for smaller orders are below.

## Verification of the length calculations

Run `python3 -B research/boundary030/chains/check.py` at the
repository root. Bit $i$ in a mask represents length $i$.
In `block` start with masks $(1,0)$ and either next width $a$.
Given the two masks $x,y$ indexed by the last choice, form
$p=x\cup(y+a)$ and $q=y\cup(x+a)$, writing addition for
translation of a set. For either next width $b$ and each allowed
pair $d\le e$ produce $(p+d,q+e)$ and $(q+d,p+e)$.
This covers both twists. Advance the mean by $5-(a+b)/2$.
Given equal mean and next width, componentwise supersets may
be discarded as every transition and closure preserves inclusion.
The checker only applies this rule within buckets of equal least
lengths. After ten steps there are 47,288 retained states. Test
both $p$ and $q$ at closure against the required interval.

For `circuit`, index width $w_i$ immediately **before** face $i$,
starting at zero. Order the arcs at zero by length, then at each
following face number the arcs so equal choices give an empty
join to the previous face. Hence either order of the two lengths
must be tried. Only the closing join has an arbitrary twist.
Carry an ordered pair of mask pairs for both initial choices,
discarding duplicate states. Try both twists at closure and
check each even set for a length at most ten or a power of two.
The targets through 128 suffice since every length is at most
$8m$ and $m\le14$.

* `short` uses all circular words with at most two one-edge
  joins up to rotation and reversal, represented by their
  separation when there are two. At orders three through
  thirteen only eight misses at $(4,2)$ and nineteen at
  $(6,2)$ remain.
* `protect` uses only the first arc of face zero. For $k\le1$
  use every possible location of the one-edge join. For
  $k=2$ take $w_0=1,w_1=3$ after reversing if necessary and
  fix the arc lengths at zero as one and five. For $m=3$
  through 14 the only misses have $m=4,6,7$. Order four has
  no extra meeting by the square classification.
* At orders six and seven, `shortcuts` generates the full words
  in the same convention with the closing twist forced by
  balance. When $k=1$ put $w_0=1$ by rotation, without fixing
  the location of the protected face. Enumerate all hits
  before imposing the extra identification. At each possible
  face end of the extra meeting every hit must use the same
  longer arc, allowing a tie. Otherwise one hit avoids the run.
  All such forced arcs have length three in the remaining words.
  Hence the run is the middle edge, which can meet another such
  run or the middle of a scheduled three-edge join. A scheduled
  one-edge join can only take a further wide face. It cannot
  take this singleton.
* When $k=2$ the extra wide run occupies the middle three edges
  of the five-edge arc on face zero. Retain words on which no
  hit avoids that arc. Try every three-edge subpath strictly
  internal to an arc of another face used by all hits. Also
  try the other scheduled one-edge join extended at each end
  by a lateral edge on its wide face, trying both possible
  owners when their arcs have room. A face cannot meet another
  consecutive face again. A face $i$ meeting a scheduled join
  $j$ requires $3\le j-i\le m-2$ modulo $m$, since either
  scheduled owner coinciding with or adjacent to $i$ would
  violate linearity.

For each candidate, identify the paths in both directions
and leave every other vertex fresh. Reject degrees above
three and test all simple cycles through length 32 by the
prior [core test](../../boundary029/small/README.md#coverage-of-the-finite-check).
The tests exclude lengths below ten, 16, 32 and more than
$m$ ten-cycles in the union. There are 46 and 8 identifications
at orders six and seven for $k=1$, and 48 and 8 for $k=2$.
None survives.

## Six clean faces and the ring tests

The `six` routine uses the same prior core test with four
wide-wide contacts and two others. Fix the separation of the
two others as 1, 2 or 3. Each may be a double or either kind
of mixed meeting. Use the [previous enumeration](../../boundary029/small/README.md#coverage-of-the-finite-check)
of ordered gaps, endpoint twists and tilings, here without
diagonals. Of 5,568 balanced placements, 44 pass the cycle
test, giving 60 tilings.

At every wide-wide contact a narrow partner is required. The
routine `partner` tests a face with a specified initial shared
edge against the whole union. Follow the face from that edge.
Additional sites are chosen in any order and orientation from
the tiling records, with pairwise disjoint owners by linearity.
A site of visible length $l$ and run length $r$ has an extra
$e=(r-l)/2$ edges at each end. The gaps between sites with
extras $e,f$ have length $1+e+f+2t$ for $t\ge0$. This accounts
for one private edge and any further runs with following private
edges. All such gaps are tried within the remaining budget of
ten. Each has fresh interior because all meetings are recorded.
`possible` tests a single gap against the original graph,
rejecting a length below ten, 16 or 32. At closure `check_new`
tests all gaps together, including the allowance for exactly one
new ten-cycle. Any other ten-cycle would lack a private edge.
Every tiling fails at some wide-wide contact. No restriction
to only two sites on the exterior face is used.

## Internal links in a path

In the subdivided $H$ path each link together with its span is
a fundamental circuit with $k=1$. A link to a subdivision vertex
uses exactly one of that contact's two wide owners on the span.
With at most two links in the component the circuit can have at
most one extra meeting, from the other link. This still holds
on the stated intervals since the two outermost subdivision
vertices incident with the retained faces are included. The
circuit is unbalanced by the one-extra-meeting result.

Suppose two spans share a nonempty path of $D$ edges. Their
fundamental circuits have symmetric difference a simple circuit,
obtained by omitting the common path and using the two links.
This holds also when they share one endpoint. Different links
cannot have both endpoints equal by linearity. The new circuit
is balanced and has $k=2$. It cannot be the balanced square,
since that square uses two distinct components of $H$.

The only possible extra meeting comes from the omitted common
path. Indeed all links are accounted for, so another meeting
can only come from a missing incidence along $H$ at a scheduled
contact or two missing incidences via the same unscheduled
contact. In particular the circuit is clean if $D\ge3$.
If $D=2$ and the two ends are subdivision vertices, the face
between them was omitted and there is again no extra meeting.
In the remaining cases $D=1$ or $D=2$ with both ends faces,
a face end at the omitted path has an unscheduled wide run.
The original spans each have length at least four by incidence
girth, so they cannot share an endpoint in these short cases.
This face therefore uses one link at a singleton run and one
other wide contact. The omitted run is shared with the wide
owner at a scheduled width-one join for $D=1$, or with another
circuit face at an unscheduled wide-wide meeting for $D=2$.
This is exactly the second one-extra-meeting test. All cases
give contradictions.

## Rings

In a ring every face has type $F_2$ and can end only one link.
Each subdivision vertex can also end only one link. An internal
link thus joins two distinct unused nodes of the subdivided
ring, at least one a face. Each ring arc between its ends,
together with the link, gives a circuit with $k=1$.

**Minimum span.** Both such arcs have length at least eight.
Indeed take a shortest span over all links. By incidence girth
it has length at least four between faces, or five between
a face and a subdivision vertex. Length four or five would
give an incidence triangle, automatically clean by linearity.
For lengths six or seven the circuit has four faces and is
again clean, as we now check.

At length six number the arc nodes 0 through 6 starting at
a face. The only possible extra links would have ends among
these nodes and the immediately adjacent subdivision vertices
$-1,7$. Each already linked node is unavailable. An unused
face is at 2 or 4 and cannot reach distance six in this range.
At length seven number the nodes 0 through 7 starting at a face.
Use the range $-1$ through 7. With 0 and 7 unavailable, the
only possible extra link is from $-1$ to 6. But this makes
faces 0 and 6 share a second contact besides 7. There is
no further meeting along the ring itself, since the omitted
ring arc is at least as long as the chosen one.

For these triangles and squares, between successive three-edge
joins the gaps are one and three. At a singleton end of the
link they are one and five since the third run on that face
is wide. At a subdivision end the wide owner has gaps two
and four because only its middle edge is shared with the
narrow face. The `rings` check uses the same gap construction
as `six`, trying all endpoint twists with these two possible
kinds of link and without imposing balance. All 16 triangle
and 32 square placements fail the core cycle test. This proves
the minimum span.

**Few links.** With no links a balanced ring is impossible
by the clean result. With one or two links, for each link
the circuits formed with either ring arc each have at most
one extra meeting. The omitted ring arc has length at least
eight. Therefore both circuits are unbalanced, and their sum
shows the whole ring is balanced. For one link this already
contradicts the one-extra-meeting test applied to the ring.

For two links, if their endpoints do not alternate, omit the
two disjoint ring arcs spanned by the links and containing no
other link endpoint. Replace them by the links. This gives a
balanced circuit since the ring was balanced and each change
reverses sign. Both omitted arcs have length at least eight,
so it is clean. For alternating endpoints, the two links
together with either pair of opposite gaps form a balanced
circuit. For instance sum the fundamental circuits along two
arcs, one for each link, overlapping on just one gap. Choose
the opposite gaps to **omit** so one is a longest gap. It
has length at least four, since the ring has at least sixteen
steps. The other omitted gap either leaves the circuit clean
or gives exactly the short omission treated for paths. Again
we have two width-one joins and cannot have the balanced square
since this is a single $H$ component.

**Orders up to nine.** For a ring of order $m<8$ the minimum
span excludes all links. In a clean unbalanced ring take both
arcs at every face, omitting the common three-edge paths and
joining the strands at both ends. The [two-strand calculation](../../boundary029/short/README.md#using-both-arcs-of-each-face)
applies directly by cleanliness. There are two odd cycles of
total length $4m$ for odd $m$, or one cycle of length $4m$
for even $m$. The former requires $4m\ge22$ by girth, and
the latter excludes $m=4,8$.

At $m=6$ use all 64 endpoint twists on gaps one and three.
The `rings` routine finds 26 cores passing the cycle test.
At every spare singleton on a face, some further face must
use the edge. The `partner` test above tries both a singleton
and a wide partner. In the latter case the first and last gaps
each include one extra lateral edge, just as for any other site.
Every core fails at some singleton. This excludes order six.

Finally suppose $m=8$ or 9 and there are at least three links.
At order eight every link joins opposite face nodes. At order
nine a link either joins faces at separation eight or joins a
face to the opposite subdivision vertex. Call the latter kind
a diameter.

For a diameter the two fundamental circuits are clean. Number
either arc 0 through 9 with face 0. Another meeting would
require a link within $-1$ through 9 with endpoints apart by
at least eight, avoiding 0 and 9. Only $-1$ to 8 works by
distance, and that would give faces 0 and 8 a second contact.
If there is no diameter, all ends are faces and both arcs for
any link are clean. Indeed each arc has at most ten steps and
the other available face nodes inside it are at most six apart.
Thus the ring is balanced as before. For any face-to-face link
in the presence of diameters its eight-step arc is clean too,
since the two available outer nodes $-1,9$ are both subdivision
vertices, and each inner face is at distance at most seven from
them. Hence each link reverses sign relative to either ring arc.

Choose two closest link endpoints around the ring. Their gap
has length $\delta\le3$. The other ends lie within one step
of the antipodes. Each of the two gaps between these clusters
has length at least $8-\delta\ge5$, and the opposite cluster
spans at most $\delta+2\le5$ steps. Using the two cluster
intervals and these two links gives a balanced circuit. This
follows by switching to zero on the balanced ring, so both links
have sum one.

For $\delta\ge2$ it is clean. No other link can touch an outer
node immediately next to the ends of the two intervals by
minimal spacing. No link endpoint is inside the first interval
and no link spans a distance as short as the second interval.
For $\delta=1$ we have order nine and may number the adjacent
ends as face 0 and subdivision vertex 1. Vertex 1 links to
face 10. Face 0 cannot link to 10 again, or to subdivision
vertex 9 since that gives another contact with 10. Thus it
links to face 8. This gives a balanced triangle, automatically
clean. Both cases contradict the clean result for two width-one
joins.

The conclusions leave open paths with several links, longer
rings, and the simultaneous compatibility of different components.
