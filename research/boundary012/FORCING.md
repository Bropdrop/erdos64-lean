# Forcing the input from the chords of a cycle

**Theorem.** Suppose a simple graph has a simple cycle $C$ of
length $3M$ with $M$ a power of two. Suppose each vertex of $C$
is incident to a chord of one of the following spans, measured on
the shorter side.

* Short spans are $2,3,\ldots,9$.
* Long spans are $1+2^j$ for $j\ge4$.

Then the graph has a simple cycle of length $2^k$ for some $k\ge2$.
There is no degree ceiling. In particular this applies to a
Hamiltonian graph of minimum degree three and order $3M$ if all
chords have the listed spans. Each vertex then has a third
incident edge, necessarily a chord. Only one qualifying chord
per vertex is needed.

In fact we can count a vertex as covered by a long chord if it
lies **anywhere** on its shorter arc. We prove this stronger
form, and at the end extend the obstruction to *every* cycle
minimizing the odd part of its length.

The argument uses a [finite certificate](contacts/README.md) and
the [arc covering lemma](COVERAGE.md). The weighted selection and
descent principles are proved in Lean. The argument that the graph
provides the required paths is a written, computer-assisted proof.

## A source of consecutive lengths

Suppose there is no dyadic cycle. Along any run of 21 vertices
with short chords we can use the run together with its two
immediate neighbors as a segment of 22 edges. Provided $|C|\ge39$,
the [flexible path lemma](contacts/README.md#span-nine-and-ten-choices-of-length)
applies with nine vertices of margin on each side of the run. We
can save any number from zero through nine on the segment. The
margins are used to find the alternatives, but the paths themselves
stay inside the segment. Thus segments can share endpoints and
their margins can overlap arbitrarily.

First suppose there are no long chords. The four smaller orders
$3,6,12,24$ are covered by the cyclic tests. Otherwise take
$\lfloor3M/22\rfloor$ edge-disjoint consecutive segments.
Their savings fill an integer interval from zero to at least $M$,
since $9\lfloor3M/22\rfloor\ge M$ for $M=16,32$ by inspection
and for $M\ge64$ by rounding down by less than one. Saving $M$
gives a simple $2M$-cycle.

## Long chords and the intervening runs

Now mark the shorter arc of every long chord, including both ends.
A tie can be broken arbitrarily. The minimum odd part of a cycle
length is three. Each long chord has saving $w=2^j<M$ by the
covering lemma. In particular $M\ge32$ and $3M\ge96$.

Retain an inclusion-minimal subcover of the marked vertices. The
conflict graph joins arcs sharing edges. By the lemma its components
are paths. In component $i$ write $U_i$ for the covered interval
and $A_i$ for the maximum independent weight. Choosing maxima in
all components gives compatible shortcuts of total saving
$A=\sum_i A_i<M$. Each $A_i$ is a positive multiple of 16 and
$|U_i|\le2A_i+2$. Put $g=M-A$, a positive multiple of 16.

The intervals are edge-disjoint and may share endpoints. There
are at most as many gaps of unmarked vertices as components. In
a gap of $l$ vertices, take $\lfloor(l+1)/22\rfloor$ consecutive
segments of 22 edges between the ends of the adjacent components.
All their interior vertices have short chords. If $b$ is the total
number of segments, these choices give all savings from 0 through
$9b$. Each gap has $l\le22\lfloor(l+1)/22\rfloor+20$. Thus
$$
       3g \le 22b+\sum_i (|U_i|+20-3A_i).                       \tag{1}
$$

A component with $A_i\ge32$ contributes at most $22-A_i\le-10$.
For $A_i=16$ a singleton contributes $18+20-48=-10$. Otherwise
the component consists of exactly two arcs of length 17, since
three consecutive arcs would allow the first and third together.
With an overlap of $j$ edges, their union has $35-j$ vertices,
giving contribution $7-j$. Every positive term comes from such
a pair with $1\le j\le6$.

## Using both chords

Number the vertices of such a pair from 0 through $34-j$. Instead
of using one chord for a saving of 16 take the first chord from 0
to 17, go backwards along the shared $j$ edges to $17-j$, and
take the second chord to $34-j$. This saves $32-2j$ edges, a gain
$$
                    d=16-2j\in\{4,6,8,10,12,14\}
$$
over the baseline. The path has distinct vertices. Its interior
lies strictly inside the component interval. In any other component
we can keep the baseline or omit all its shortcuts, reducing the
saving by $A_i$. All choices, including the segment choices,
concatenate in circular order without repeating a vertex before
return. Intervals share at most junctions and the remaining edges
of $C$ fill the gaps. A gain of $g$ gives a simple $2M$-cycle.

Write $q$ for the number of positive terms in (1) and $D$ for
the sum of their gains $d$. As $7-j=d/2-1\le6$,
$$
            3g\le22b+D/2-q\le22b+6q.                          \tag{2}
$$
In particular $9b+D\ge g$. If $b\ge2$, add gains until the
remaining amount is at most $9b$, using none if already so.
There is no overshoot since each gain is at most 14. Finish
with the segments.

## Hitting the exact multiple

For $b\le1$ the following grouping gives the required divisibility.
Any eight positive components contain a nonempty group whose
extra gains sum to a multiple of 16. Two of the nine prefix sums
of $d/2$, including the empty prefix, agree modulo eight. Each
such group of at most eight has total gain between 16 and 112.

Suppose first $b=0,g\ge32$ or $b=1,g\ge48$. By (2),
$q\ge g/2-11b/3$ and $D\ge 6g+2q-44b\ge7g-52b$.
Reserve six positive components for omissions. Extract disjoint
groups from the rest until at most seven components remain there.
The groups yield at least
$$
                 D-13\cdot14\ge7g-52b-182\ge g.
$$
Use groups up to the first time their gain reaches or exceeds $g$.
The overshoot is a multiple of 16 of size at most 96. Omitting the
baseline in up to six reserved components gives the required saving.

For $b=1$ and $g=16$ or 32, order the gains in decreasing order.
Stop as soon as their sum is at least $g-9$. If the last gain is
at most ten, the sum is at most $g$, as desired. If it is larger,
all gains used are 12 or 14. Exactly one is used for 16 and two
for 32, again without overshoot. Finish with the single segment.

Finally let $b=0,g=16$. There are at least eight positive components.
Take one group from eight of them. If the total number $N$ of
components with $A_i=16$ is at least 14, six still remain for
omissions. Otherwise $8\le N\le13$. Now $A/16=M/16-1$ is one
less than a power of two and at least eight, so is at least 15.
There is at least one larger component. All larger components
together cost at most $6N-48\le30$ in negative contributions to
(1). Each of weight $16k$, $k\ge2$, costs at least $16k-22\ge5k$.
Thus $5(15-N)\le6N-48$, giving $N\ge12$, and each larger
component has $k=2$ or 3. At least four unused components of
weight 16 and one of weight 32 or 48 remain. By omitting some of
them we can pay any overshoot $0,16,\ldots,96$. This proves the
theorem.

## How many vertices must have other contacts?

Let $C$ be **any** cycle of length $n=mM$ minimizing the odd
part $m$ in a dyadic-free graph. Here $M$ is a power of two.
Count as exceptional the $h$ vertices that have no chord of span
two through nine and lie on no marked long arc. We have
$$
 h\ge1,\qquad
 h\ge\begin{cases}
       M/336-74/21 & m=3,\\
       (m-37/8)M/20 & m\ge5 .
     \end{cases}                                                 \tag{3}
$$

For $m\ge11$ we have the stronger bound
$$
                 h>(m-2-1/(m-1))M .
$$
There are no short chords, since each would give a cycle of length
at most ten. Each marked long arc gives a cycle of length $w+2$,
whose odd part $w/2+1$ must be at least $m$. Therefore each
component has $A_i\ge2(m-1)$. Summing $|U_i|\le2A_i+2$ gives
coverage at most $(2+1/(m-1))A<(2+1/(m-1))M$, as claimed.

For $m=5,7,9$ mark arcs also for span nine, so every unmarked
nonexceptional vertex has a chord of span at most eight. For
$n<36$ no marking chord is possible since its saving would be
at least $8>M$. We have $M\le4$ here, and the cyclic
certificate gives $h\ge1>(m-37/8)M/20$.

Now suppose $n\ge36$. In any gap with $r$ exceptional vertices,
each of the $r+1$ other runs has length at most 19 by the span-eight
certificate. The gap has length at most $20r+19$. If no chords
are marked, counting cyclic intervals of length 20 gives $20h\ge n$.
With $p$ marked components we instead have $8p\le A<M$ and
$$
         n\le 2A+21p+20h < (2+21/8)M+20h .
$$
This proves (3) in this case.

For $m=3$ the theorem already gives $h\ge1$. In a gap with $r$
exceptional vertices form segments in the $r+1$ other runs.
They use the two neighbors of a run as potential junctions.
With $b_i$ segments the gap has at most $22b_i+20+21r$ vertices.
Thus (1) holds with the additional term $21h$. When there are no
marked chords and $n\ge39$, break the cycle at all exceptional
vertices. This gives $3M\le22b+21h$, with $9b<M$ by simplicity
of the choices, which suffices. Smaller orders are immediate.

In the marked case include also the pairs with $j=7$ among
the usable gains, each giving $d=2$. Their contribution is zero.
Use $D$ for the new sum of gains. Every usable component contributes
$d/2-A_i/16$. Every other component contributes at most $-A_i/16$
by the preceding estimates. Consequently
$$
                3g+A/16\le22b+21h+D/2 .
$$
If $b\ge2$ we must have $9b+D<g$ by the same greedy selection.
Hence $22b+D/2\le22g/9$, giving $21h\ge M/16$. Otherwise
$D<g+182$ by the same grouping and omission argument. Indeed
if $D\ge g+182$ there are enough gains to reserve six and lose
at most seven others. It follows that
$$
           21h > M/16+(39/16)g-113\ge M/16-74 ,
$$
which proves (3).

At minimum degree three, each exceptional vertex has an incidence
leaving $C$ or a chord of span at least ten that is not one more
than a power of two. If $C$ is Hamiltonian, at least $\lceil h/2\rceil$
such chords are necessary. Finding compatible replacement paths
from those incidences remains open.
