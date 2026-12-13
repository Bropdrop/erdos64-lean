# Overlapping links on arbitrarily long chains

Assume the [A/B hypotheses and contact terminology](../../boundary030/chains/README.md).
In particular the graph is finite simple cubic of girth ten without
a simple dyadic cycle. Its faces are **all** ten-cycles, every edge
is on one to three faces and every vertex has a missing turn.

Consider any interval of degree-two faces of the wide-contact graph
$H$. On a ring omit at least two faces. Write the subdivided spine as

$$B_0,F_0,B_1,F_1,\ldots,F_{m-1},B_m,$$

where $B_i$ denotes a wide contact. Retain both outer contacts.
An internal link joins two face nodes by an isolated double, or a
face node to a contact node as the narrow face. Its span is the spine
path between its ends. Its hull $[a,b]$ is the set of faces traversed
including any face endpoints. In particular the possible link ends are
$(F_a,F_b),(B_a,F_b),(F_a,B_{b+1})$. Say two spans overlap if
they share a spine edge.

**Result.** An interval with overlapping spans has at least 16 faces
and at least four links. In a shortest such subinterval there is an
outer link with hull the whole subinterval and $r\ge3$ remaining
links with pairwise disjoint hulls. With $m$ now the number of faces
in this shortest subinterval, the following further restrictions hold.

* If the outer circuit is balanced, $m\le17+10r$.
* Otherwise for **every** remaining hull of size $n$,
  $m-n\le10+10r$.
* For $r=3$ the outer circuit must be unbalanced and $16\le m\le19$.
  For $r=4$ it must be balanced and $m=28$.

These are necessary conditions. They do not supply an example
of such an interval or exclude all longer chains.

## Geometry

Each face has two wide runs separated by gaps of lengths one and
three. The middle edge of the longer gap is its only singleton run.
Thus the links form a matching on spine nodes, and overlaps are
equivalent to intersecting hulls. A link with hull $[a,b]$ makes
$F_a,F_b$ meet. No hull repeats by linearity. All unscheduled
meetings between faces of an interval are accounted for by its
links, since every wide contact incident with a retained face is
included. The ring convention prevents additional wraparound meetings.

Every hull has size at least five. Indeed an inclusion-minimal hull
gives a clean circuit. The incidence girth and three- and four-face
tests from [the minimum span argument](../../boundary030/chains/README.md#rings)
apply unchanged. Furthermore a five-face hull must have both ends
at face nodes. The mixed case has arc pairs $(2,4),(1,5)$ at the
wide and narrow sides of its width-one join and $(1,3)$ elsewhere.
The extension check below excludes this case.

Take a shortest interval with an overlapping pair. Any two
intersecting hulls must cover it. If neither is the whole interval
they are $[0,b],[c,m-1]$ with $0<c\le b<m-1$. A third hull
meeting either has to reach the opposite boundary, so meets both
and must be the whole interval. There cannot be only two links
by the [two-link theorem](../../boundary030/chains/README.md#internal-links-in-a-path).
Hence there is an outer link $g$ and at least two other links.
These others have disjoint hulls or are precisely the crossing
pair just described. In both cases each of their circuits is clean
and therefore unbalanced.

## A length bound allowing many extra contacts

Use a balanced simple incidence circuit on $s$ faces with $k$ joins
of width one and the others of width three. In the applications below
the extra meetings arise from unused links. For each such link choose
one singleton end and fix the shorter arc there. This avoids the
whole unused singleton run including its vertices, even when its
partner is a contact with both wide owners present. These protected
faces are distinct. Indeed when the singleton is unused, each
scheduled join at this face traverses a wide run in full or uses its
central edge. The shorter arc goes through the one-edge gap. At
an unprotected face a width-one join can also use the singleton.
Consequently all possible arc pairs are among

| Adjacent widths | Arc pairs |
| --- | --- |
| 3, 3 | 1 and 3 |
| 3, 1 or 1, 3 | 1 and 5, or 2 and 4 |
| 1, 1 | 2 and 6, or 3 and 5 |

By the [one-arc construction](../../boundary029/lifts/README.md#scheduled-contacts)
all remaining assignments yield simple even cycles. A length at most
ten is impossible since each arc contains a private edge and a face
cannot use the private edges of different faces.

With $t\ge1$ protected positions and $s>10t$, ten consecutive
positions are free. Use the [ten-position lemma](../../boundary030/chains/README.md#the-length-interval)
there. The block, including its boundary joins and of mean arc sum
$M$, supplies every cost of required parity from $\min(40,M+4)$
through 47. On the outside choose all joins between consecutive free
positions empty. For each free string choose uniformly between its
two complementary assignments. Its arcs have their mean costs and
a join to a fixed position has mean half its width. A join between
fixed positions costs at most its full width. Charging half of
each such incident width per fixed position bounds expected outside
cost by $2s+2k-M+3t$.

Conversely make every join between consecutive free positions full
and randomize the two complementary assignments again. Before losses
the sum of mean arc costs and full internal widths on the outside
is at least $5(s-10)-3$. At a fixed position with shorter arc $d$
between widths $a,b$ the expected loss is at most
$5-(a+b)/2-d+(a+b)/2=5-d\le4$. This accounts even for two
consecutive protected positions. Move between assignments attaining
the two bounds by single flips of free choices. Each move costs at
most eight in absolute value, and the block always covers the required
parity in $[40,47]$. Translating its intervals therefore covers
every even length from $2s+2k+4+3t$ through $5s-6-4t$.
In particular a dyadic cycle is forced whenever $s\ge14+4k+10t$.

For smaller sizes the mask check below gives the following additional
sufficient conditions, with exceptions left undecided.

| $k$ | $t$ | $s$ at least | Exceptions |
| --- | --- | --- | --- |
| 1 | 2 | 9 | none |
| 1 | 3 | 15 | none |
| 1 | 4 | 20 | 28 |
| 2 | 1 | 8 | none |
| 2 | 2 | 11 | 12, 13, 14 |
| 2 | 3 | 15 | none |
| 2 | 4 | 21 | 27, 28 |

## Applying the bounds

If the outer circuit is balanced, take $s=m,k=1,t=r$. Otherwise
cancel the outer circuit with any of the unbalanced inner circuits
by symmetric difference. Their spans have a common path of at least
three edges, leaving a balanced simple incidence circuit with $k=2$.
As in the two-link theorem, the omitted common path creates no extra
meeting. The balanced square exception requires distinct components
of $H$, so is inapplicable.

First dispose of crossing inner hulls $[0,b],[c,m-1]$.
In the balanced outer case the table forces $m\le8$, excluded by
the crossing check below. In the unbalanced outer case cancel with
the left link. This omits faces 1 through $b-1$, and also $F_b$
if that link ends at $B_{b+1}$. For $c<b$ the right link creates
no extra meeting. Its left end is either omitted or a contact whose
two wide owners are omitted. The only potential exception $B_1$
would make $F_0$ meet $F_{m-1}$ a second time and is impossible.
If $c=b$, at least one of the two links uses a contact instead of
$F_b$. Cancel with that one, reflecting the order if needed.
This omits $F_b$, the other link's endpoint if it is a face.
If both used contacts they would have their other ends at
$F_0,F_{m-1}$, leaving no possible outer link. Thus cancellation
always gives a forbidden clean balanced circuit.

Now the inner hulls are disjoint and $m\ge5r$. For an unbalanced
outer circuit cancel with an inner link of hull size $n$. Exactly
the faces internal to the common path disappear. Thus
$s=m-n+\delta$, where $\delta$ counts the face ends of the common
path, either one or two. A face end of the inner link always counts.
An end at a contact also counts if it extends beyond the outer span.
All other inner hulls survive, so $t=r-1$. The general bounds now
give the two stated inequalities.

For $r=2$ the balanced outer case is excluded by the table.
Otherwise cancel with a shortest inner link. We have
$s\ge\lceil m/2\rceil+1$. At $m=10$ both inner links use both
face ends, leaving no outer link. At $m=11$ the shorter link has
size five, so $\delta=2$ and $s=8$. At $m=12$ only two size-six
mixed links could fail to give $s\ge8$. These fill the interval.
At least one exterior end of the outer span is a face, so the inner
link on that side extends beyond it and gives $\delta=2$. Hence
the table excludes $r=2$.

For $r=3$ the table forces an unbalanced outer circuit. At $m=15$
all three inner links have size five and again no outer link is
possible. At $m\ge20$ cancellation with a shortest inner link gives
$s\ge\lceil 2m/3\rceil+1\ge15$, excluded. For $r=4$ an unbalanced
outer circuit would give $s\ge16$ by the same choice. The balanced
outer case leaves only $m=28$. This proves the result.

## Reproduction and coverage

Run `python3 -B research/boundary031/chains/spans.py` at repository
root. This is an external finite verification.

* `short_mixed` uses the eight surviving five-face tilings.
  The [core and partner checks](../../boundary030/chains/README.md)
  try all twists and retain a second wide run at the narrow face.
  Each tiling fails extension at some unused singleton run, both for
  a double and for a new wide owner at its middle edge. The initial
  visible site is one edge in either case.
* `crossing` tries all three-link crossing hulls of sizes allowed
  above at orders six through eight. Each contact is a path on four
  vertices. Orient the first so the shorter gap is at its first
  vertex, and each subsequent contact so its first vertex ends the
  preceding short gap. Try either direction for the next short gap
  independently, then both identifications for every link joining
  middle edges. The matching restriction makes these identifications
  disjoint. All 28,160 placements violate cubicity, girth, a forbidden
  length or the ten-cycle count. An extra ten-cycle within the union
  could have no private edge.
* `masks` rotates a protected position to the start. Store first
  and next width, count of width-one joins already charged, number
  of protections, and two length masks indexed by the last arc.
  Initially the shorter arc alone is allowed. Across width $a$ to
  arcs $d,e$ the transitions send $x,y$ to
  $((x\cup(y+a))+d,(y\cup(x+a))+e)$ or the same after swapping
  $x,y$, with addition translating lengths. Also allow deletion of
  the second mask to protect the new position. Both closing twists
  are tested. Componentwise supersets for equal keys can be dropped
  because all operations preserve inclusion, and each closed mask
  is nonempty and of constant parity. Every relevant even mask must
  hit a forbidden length. The table checks through size 61, after
  which the general argument applies for $k\le2,t\le4$.
