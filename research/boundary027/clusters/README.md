# Using both arcs on each selected ten-cycle

For the counting applications assume the alternating sharing hypotheses of
[packet 026](../../boundary026/README.md) **without any girth or
triangle restriction**. Thus distinct selected ten-cycles (faces)
either are disjoint or meet in just one edge and its endpoints.
Each face shares five alternating edges, each with one other
face. The intersection graph $H$ is simple and 5-regular.

The two-arc lemma itself allows **any subset** of the five
slots to be shared. It uses only the two circuit contacts on
each face and the stated disjointness and intersection rules.

Color each face alternately by bits. Label an edge of $H$ by the
difference modulo two between the face colors at either endpoint
of the shared edge. Let $C$ be an **induced** cycle in $H$ of
length $m$, and let $b$ be its label sum modulo two. A balanced
cycle has $b=0$. The colors on different faces need not agree.

## An exact length of eight per face

**Lemma.** If $m+b$ is odd, the host contains a simple cycle
of length $8m$ using every vertex of the faces of $C$. For
every independent set of $a$ outside faces in $H$ each with
exactly one neighbor on $C$, the host then contains simple cycles
of every length
$$
                     8(m+j),\qquad 0\le j\le a .
$$

On each face omit the two edges shared with its predecessor and
successor on $C$. Keep **both** remaining arcs. Each joins one
endpoint of the incoming edge to one endpoint of the outgoing
edge, and each has odd length since the shared edges alternate.
They are disjoint and their lengths sum to eight. At a junction
identify the actual common vertices with no intervening edge.

This gives a 2-regular graph. At each common vertex there is one
retained edge on each incident face. No other identifications are
possible because $C$ is induced, the two shared edges on any given
face are disjoint, and each adjacent pair meets exactly as specified.
Traversing one arc flips the bit on its face. At a junction the
change in face color is its label. Consequently one tour of $C$
changes the bit by $m+b$ modulo two. When this is odd, the tour
returns to the other endpoint of the initial shared edge. A
second tour uses exactly the other arcs, since each face gives
a bijection of its two entering endpoints with its two leaving
ones. Thus the 2-regular graph is a single simple cycle of length
$8m$. This construction would give two disjoint cycles for the
opposite parity.

Each specified outside face meets the retained cycle exactly in
its shared edge with one face of $C$, including the two endpoints.
That edge was retained because it belongs to neither junction
on this face. Replace it by the other nine edges of the outside
face. The added interiors are disjoint from the original cycle
and from one another by independence. Every subset of the
replacements therefore preserves simplicity and adds eight per
chosen face.

In particular any induced **unbalanced** cycle of power-of-two
order in $H$ gives a dyadic cycle. At order four it gives
a simple 32-cycle.

## Balanced triangles

A balanced triangle in $H$ gives a simple 24-cycle by the lemma,
even in the [configuration where the single-arc choices miss all
dyadic lengths](../../boundary026/README.md#a-limitation-at-a-triangle).
One outside face meeting just one of the three gives a simple
32-cycle. There are nine incidences from the three vertices to
the rest of $H$, since each vertex has degree five. If no outside
vertex receives exactly one incidence, some vertex must receive
three by parity. This gives a $K_4$ in $H$, handled independently
by the [four-face check](../projection/README.md). In particular
a dyadic-free host cannot have a balanced triangle.

The [minimum degree three argument](SMALL.md) allows up to two
unused slots per face. It rules out balanced triangles and all
chordless squares even when the outgoing count above is even.

## A supply of outside faces on shortest circuits

If $C$ is a shortest cycle in $H$ and $m\ge5$, there are exactly
$3m$ distinct outside neighbors, each adjacent to just one
vertex of $C$. Indeed $C$ is induced and a second attachment
would give a cycle of length at most $2+\lfloor m/2\rfloor<m$.
For $m\ge7$ those neighbors are independent. An edge between
two of them would give a cycle of length at most
$3+\lfloor m/2\rfloor<m$, including a triangle for equal
attachment vertices. At $m=5,6$ the induced graph on the outside
neighbors has maximum degree at most four. Greedily taking a
vertex and removing it with its neighbors gives an independent
set of size at least $\lceil 3m/5\rceil$.

When $m+b$ is odd this suffices to reach the next dyadic length.
For $m=5,6$ we need respectively three and two increases.
For larger $m$ fewer than $m$ increases suffice. This last
application is a direct proof of a restricted case already
covered by packet 026.
