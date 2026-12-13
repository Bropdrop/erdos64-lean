# Avoiding a vertex list at both ends of a close pair

Let $G$ be a finite simple graph with no simple cycle of length $2^j$
for $j\ge2$. Take a path $P$ of maximum length among simple paths
of its parity with its specified ends, or a longest simple cycle of
its parity. For an integer $a\ge5$ a short bridge is a chord or an
exterior component with its attachment edges, with all contacts in
some segment of at most $a$ edges of $P$ (a shortest covering arc
on a cycle). All other bridges are long. A long edge at a position
of $P$ is a long chord or an edge into a long component.
A position is inactive if it has no short bridge.

We use either of these hypotheses.

* $G=J$ or $J-e$ for a finite simple 3-connected graph $J$.
* There are no short exterior components. This includes an
  arbitrary graph with a Hamiltonian path or cycle taken as $P$.

Take any $N$ consecutive positions $I$ in the linear order of $P$,
opening a cycle at any edge. Let $S$ be any $h$ vertices of $G$,
on or off $P$. A position in $I$ is covered if it has a long
edge to $S$. Let $R$ be the set of covered positions. We do not
count membership in $S$ itself as coverage.

A close pair consists of two inactive positions in $I$ one or
two steps apart. Let $W$ count the positions occurring in a
close pair with **neither end covered**, and $W_*$ all positions
occurring in any close pair in $I$. Count each position once.

**Theorem.** For absolute constants $C,c>0$,
$$
 \begin{aligned}
 |R|&\le Ca(W+a+h^2)+Ca^2 h N^{1-c/\log a},\\
 W_*&\le W+5|R|.                                      \tag{1}
 \end{aligned}
$$

The second inequality follows because every endpoint counted only
by $W_*$ lies within two steps of a covered position. The first
is the point. We charge no exceptions for isolated inactive
positions or for a pair with just one uncovered end. The list
need not be independent, and there is no degree bound.
The conclusion concerns actual vertices at the other ends of
edges, without a distinct-component requirement.

## Local structure and the allowed corrections

Use blocks of $b+1$ consecutive positions, $b=20a$, discarding
a possible shorter tail. Mark the $W$ positions and all members of
$S$ on $P$ in the interval. Disregard vertices of $S$ outside $P$
unless they belong to long components. Among inactive positions
write H for covered and X for uncovered. Fix one witness in $S$
for each H. Mark $O(h^2)$ further positions to hit every interval
of two edges between two H letters. Indeed on an interval avoiding
the earlier marks, equal witnesses give a four-cycle and distinct
witnesses give a four-edge path between them. Two disjoint such
intervals for one unordered witness pair give an eight-cycle.
The witnesses avoid both intervals by the first marks. The
disjoint-family bound gives the same hitting bound by taking
the earliest right endpoint repeatedly.

Mark blocks containing a deleted-edge endpoint, or using a
short exterior component containing such an endpoint, by marking
one position in each. Here and below a block can only use bridges
all of whose attachments belong to that block. There are at most
two such blocks. In a block consider all simple traversals between
its ends on its segment and short bridges usable there. Two blocks
admitting lengthening traversals are impossible. Both traversals
would reverse parity by maximality, and together would increase
length preserving parity. The modified path or cycle stays simple
since the supports of the blocks are disjoint. Mark one position
in the sole such block if it exists.

Call blocks avoiding the marks clean. There are $O(W+a+h^2)$ marks
in total. In each clean block the savings from $b$ include zero and
lie in $[0,b]$. Every traversal in a clean block avoids all listed vertices still in consideration. An
intervening short exterior component cannot contain a listed
off-path vertex still in consideration.

In the inner range $[a,19a]$ every short bridge at a position is
usable in the block by the span bound. If a short exterior component
is usable, the gcd $g$ of the savings divides two by the
[attachment-ring proof](../../boundary037/order/CLASSIFY.md#a-single-available-component).
Indeed the component retains all its incidences from $J$, and
$P$ has at least $b+1$ positions. This is the only step needing
the hypothesis on the ambient graph.

Otherwise the usable bridges are chords. In the inner range we
have no H two apart and no two X within two steps. Thus any three
consecutive inactive positions read HHX or XHH. Four read XHHX,
and five are impossible. Some chord has an endpoint in
$[9a,11a]$, so $g>0$ by its positive saving. The
[first-transition argument](../../boundary038/metric/MATCHING.md#which-moduli-remain)
now gives
$$
                         g\in\{1,2,3,4,5,6,8,10\}.
$$
In detail, at the left end of the chosen chord or later take the
last left end before the first subsequent right end. Their gap is
at most five. If $g\ge6$ their chords cross, since all chord spans
are $1\bmod g$ and at least $g+1$. The
[crossing identity](../../boundary037/order/CLASSIFY.md#crossings-and-the-first-transition)
makes $g$ divide twice that gap.
If $g\ge3$ there must be an inner H. Otherwise all inner inactive
positions are three-separated, so the same first transition has
gap at most two and the crossing identity leaves only $g=4$.
This in turn is excluded by the
[modulus-four argument](../../boundary037/order/CLASSIFY.md#modulus-four)
in the absence of any two inactive positions two apart.

For $g=4,8$ we will need a covered position strictly **inside**
the span of a chord. This is where losing coverage at one end
of a close pair matters.

* If $g=4$, suppose no H in the inner range lies strictly inside
  a usable chord. Reverse if necessary so an inner H is in the
  left half of the inner range. Take the first active position $x$
  after it, within five steps. It cannot have an incoming chord,
  as this would enclose that H or use an inactive endpoint.
  Let $y$ be the first subsequent right endpoint. It is at most
  $a$ steps later by the chord starting at $x$, and at least five
  steps later since the chord ending there must start at $x$ or
  later. The positions strictly between $x,y$ are all enclosed by
  the chord starting at $x$. At $y-1$ there is no left end, since
  then its chord and the chord ending at $y$ would cross at gap
  one. Thus $y-1$ is inactive and must be X. Hence $y-3$ is active
  and has a left end. Its chord gives a crossing at gap three,
  also impossible since $4\nmid6$. The positions used are inner.
* If $g=8$, take a chord of least span inside $[7a,13a]$. The
  [least-span calculation](../../boundary038/metric/ENDPOINTS.md#local-order)
  shows that after possibly reversing the block its first three
  interior positions are inactive. Indeed incoming chord ends
  inside its arc have index $0\bmod4$ relative to its origin,
  outgoing ends have index $1\bmod4$, and all incoming ends must
  precede all outgoing ends. The three letters are HHX or XHH,
  so the second one is H.

For each clean block meeting $R$ choose a covered position with
witness $w\in S$. For $g=1,2$ use any such position. For
$g=3,5,6,10$ use the inner H. For $g=4,8$ use the enclosed H
just found. In the last two cases of enclosure let $s$ be its
index along the chosen chord span from the left end, reversing
the list order when required for $g=8$. For two blocks closed
through the same witness the earlier block may reach the right
end of its chord by going back to its left end and crossing the
chord. The later block may go across and then back to the contact.
Relative to the original segment these change length by
$$
                      2s,\qquad 2(1-s)\pmod g
$$
respectively, by the [endpoint calculation](../../boundary038/metric/ENDPOINTS.md#using-the-chosen-chord-at-the-endpoints).
Each change has absolute value at most $b$. Only one will be used.
For $g=4$ use the earlier change if $s$ is odd and the later
otherwise, giving offset two modulo four. For $g=8$ we have
$s=2$ and the later change gives minus two modulo eight.

## Counting the lists

Use the [common trimming](../../boundary038/metric/UNION.md#trimming-only-once)
with these marks, losing $O(b(W+a+h^2))$ positions as possible
endpoint blocks. In particular for retained start positions at
distance $\delta_0\ge100b$, at least $\delta_0/(2b)$ whole
intervening blocks are clean. This remains true if we read a list
in reverse. Group the retained blocks meeting $R$ by $g$, witness,
side of that witness when on $P$, contact position modulo $g$,
and the choice of reading direction and correction above. There
are $O(h)$ lists. The whole segment between blocks in one list,
including both blocks, avoids its witness.

For two such contacts at distance $\delta$ the original segment
and two edges through the witness give length $\delta+2$. Since
$g\mid\delta$, after the chosen correction this agrees modulo
$g$ with $2^j$ for **all** $j\ge5$ with $j\equiv1\bmod4$.
For $g=1,2,3,5,6,10$ this follows from $2^j\equiv2\bmod g$.
For $g=4,8$ the corrections give zero modulo $g$. Every resulting
cycle is simple because the correction is confined to its own
block, and intervening choices avoid the witness.

For clarity we give the quantitative parameters. Thin each list to
every $(10b+6)$-th member. Between two retained members reserve
$10b$ intervening clean blocks of that same gcd. Set
$$
                    \lambda=1/(2000b),\qquad B=300b^2.
$$
When $\lambda\delta\ge B$, since $|\delta_0-\delta|\le b$,
at least $\delta/(4b)$ further clean blocks are available.
Exactly as in the
[matching estimate](../../boundary038/metric/MATCHING.md#quantitative-estimate),
all multiples of $g$ in $[100b^2,\delta/(200b)]$ are attainable
savings there and in the reserved blocks together. Indeed after
dividing the reserved savings by $g$ the
[sumset theorem](../../boundary035/sumset/README.md)
gives $10b+1$ consecutive sums starting at most at $10b^2$.
In the original units, group the remaining blocks into batches
of $g$. Equal-residue prefix sums of positive maxima, counting
also the empty prefix, give a selectable increment of size at
least $g$ and at most $gb$ divisible by $g$ in each batch. These
extend the whole run in steps of $g$.

Consequently no power in the indicated exponent class lies in
$$
             [\delta+2-\lambda\delta,\ \delta+2-B].
$$
Otherwise the corrected length minus the power would be a
multiple of $g$ in the attainable range even allowing the
error $b$. The
[constant-distance bin argument](../../boundary038/metric/MATCHING.md#quantitative-estimate)
now gives $O(N^{1-c/\log a})$ members per thinned list.
It uses only powers at least $2^5$ since the recursion continues
only above $1000B/\lambda$. Restoring thinning and the positions
per block costs $O(b^2)$ per list, proving (1).

## Disjoint pairs of long edges

Assume now that all but at most two positions in $I$ have degree
at least three. We may make an exception also for the two
terminals of $P$ if present. At every other inactive position
there is a long edge.

A choice consists of a close pair, its entire interval, and a
long edge from each endpoint. Take two distinct far vertices if
possible, allowing a common one only if both endpoints have the
same sole long neighbor. The support consists of the interval
and the far vertices. The latter lie outside the interval because
a long chord has span greater than $a$. Take a maximal family of
choices with disjoint supports and let $k$ be its size. Then
$$
         W_*\le C'a(a+(k+1)^2)+C'a^2 kN^{1-c/\log a}.       \tag{2}
$$
Indeed take $S$ to be all support vertices, $h\le5k$.
Any remaining close pair with both ends uncovered must meet $S$
in its interval or touch one of the at most four exceptional
positions. Otherwise it would extend the family. Therefore
$W\le5(h+4)$, proving (2).

Fix $K>0$. Uniformly for all sufficiently large $N$ and
$$
      5\le a\le \exp(b_0(\log N)^{1/3}),\qquad
                 W_*\ge N\exp(-K(\log a)^2)
$$
there are at least $\lfloor N^{c_0/\log a}\rfloor$ disjoint
choices for some $b_0,c_0>0$ depending on $K$. Indeed take
$c_0<\min(c/2,(\log5)/4)$ and $Kb_0^3<c/4$ in (2), further
decreasing $b_0$ so the first term there is negligible.
For fixed $a$ this applies to any fixed positive density after
choosing $K$ large enough. A prescribed list of up to
$\lfloor N^{c_0/\log a}\rfloor/2$ forbidden vertices destroys
at most that many choices, by disjointness.

Either at least half the choices already give a matching of
two long edges per pair, or at least half give disjoint triangles
whose bases are consecutive positions and whose third vertices
are the common far vertices. Indeed a common neighbor at spacing
two gives a four-cycle. There can be at most one such triangle
with its third vertex off $P$, since two could lengthen $P$ by
two preserving parity. A triangle with its third vertex on $P$
requires degree at least four there, except possibly at the two
terminals. Thus for a graph of maximum degree three or a graph
without triangles the single matching conclusion holds after
discarding at most three choices. In general we do not exclude
the triangle alternative or assert that the far vertices are
in distinct exterior components.
