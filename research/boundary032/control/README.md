# Long paths, a ring and a short balanced circuit can coexist

Fix an integer $b\ge64$, a nonempty finite list of integers at least
four, and an odd integer $t>b$.

**Control theorem (probabilistic, with finite checks).** There is a
connected finite simple cubic graph of girth ten with the following
properties. Faces are **all** ten-cycles. The graph $H$ joins two faces
when their intersection is a path of exactly three edges.

* Every edge lies on one to three faces and each vertex has a missing
  turn. The components of $H$ on at least three faces are exactly the
  prescribed paths, measured in **vertices**, and one ring of order $t$.
  They have no internal links. Isolated vertices and isolated pairs
  both occur.
* There is a balanced incidence triangle on three isolated pairs.
  It is the only simple incidence circuit using at most $b$ faces.
  After grouping that triangle, the graph on the components of $H$
  has girth greater than $b$.
* Even if every long path and ring is retained, deleting one
  member per isolated pair forces complete [peeling](../mixed/README.md)
  in **every** order. This holds even if the triangle survives
  the initial choice.
* For **every** independent set of $H$, its intersection graph on
  the selected faces is 2-degenerate. On $k\ge4$ selected faces it
  has at most $2k-4$ edges. This includes sets containing the balanced
  triangle.
* No simple dyadic cycle has length at most $b$. A specified longer
  simple dyadic cycle is present.

Thus even checking all independent selections, requiring the
[coexistence from packet 031](../../boundary031/README.md) and the
[short incidence circuit from packet 029](../../boundary029/long/README.md),
and excluding dyadic lengths up to any fixed cutoff would leave
examples. The construction is an obstruction to this combination
of tests. It makes no assertion that every graph in the remaining
family has a dyadic cycle.

## Pieces with marks

Use the [ordinary decagon O and the pair T](../../boundary029/pieces/README.md).
Their marks are disjoint edges with degree-two ends. Only T has a
central mark, the middle edge of its three-edge path. Call the other
marks peripheral. A link identifies two marks in either direction,
making their ends cubic. Never link two centers.

For a prescribed path on $a$ faces take $a-1$ disjoint rungs of
three edges. Between successive rungs connect their top ends by
one edge and their bottom ends by a fresh three-edge path. At
the first and last rung put a fresh seven-edge path joining its
ends. The $a$ faces are the consecutive cells, including both
end cells. Mark the middle edge of every rung as central. Mark
the middle edge of each three-edge bottom connection and edges
2, 4 and 6 of each seven-edge path as peripheral. For the ring use
$t$ rungs and the same top and bottom connections cyclically, with
no seven-edge paths. In each piece the mark endpoints are exactly
the degree-two vertices.

Every cycle inside a path piece has length two modulo four and
the only cycles of length at most ten are its specified faces.
Indeed a chain of cells is obtained by attaching each new ten-cycle
along a three-edge path with degree-two interior. A cycle using
both sides away from the attachment takes a complementary path
on each side. Its length is the sum of the two cycle lengths
minus six. This is at least 14 and preserves the stated residue.
The same argument covers T.

Inside the ring a cycle omitting both connections at some step
is in a chain of cells. Otherwise consider the parity of the
number of connections used at each step. The two numbers at
the sides of a rung have even sum, by summing degrees on the
rung. Thus a cycle covering every step uses either one connection
everywhere or two everywhere. In the latter case no rung is used,
leaving two disjoint circuits. In the former it has length at
least $t$ and odd parity. It uses $t$ odd connections and an even
number of switches between top and bottom. The ring is unbalanced
since taking just the top gives an odd lap.

Also use one [triangle R](../../boundary030/short/README.md#representatives-for-merging)
as a unit. Number T as in that proof. For three T pieces indexed
cyclically, identify $(6,7)$ of each with $(2,1)$ of the next.
These identifications preserve the parity coloring. The first
rail face at each T is narrow at the next center and wide at
its own center, giving a balanced incidence triangle. R retains
fifteen peripheral marks. The [local checker](check.py) visits
each simple cycle from its least vertex, retaining the direction
with smaller second vertex than last. It checks the free marks,
the six given ten-cycles, girth ten and absence of any cycle of
length divisible by eight.

## A prescribed part of the graph

The units for this step are R, O, T and the path and ring pieces.
We prescribe a fixed connected assembly $W$.

1. Grow a tree from R by attaching a new O at every free mark,
   and continuing at all new free marks, through $b$ layers of O.
2. Take a power of two $m>b$ sufficiently large for step 3.
   Arrange $m$ further O pieces in a circuit. In each O use marks
   $(0,1),(2,3)$, in cyclic vertex numbering. Identify $(2,3)$
   with $(0,1)$ of the next in that order. The edge from 1 to 2
   of each O followed by the shared edge to 1 of the next gives
   a **simple $2m$-cycle**.
3. Use distinct unused marks of this circuit to attach one outer
   leaf of the tree and all the path and ring pieces, each by one
   link. Choose peripheral marks on the latter pieces.

The graph of units in $W$ is unicyclic. If R is opened into its
three T pieces it has two cycles, the original triangle and the
$m$-circuit. Write $c,p$ for the remaining numbers of central
and peripheral marks. These are constants for the rest of the
proof, even when the prescribed assembly is large.

Add $N$ separate T pieces, taking $N$ arbitrarily large with
$5N+p-c$ even. Pair the remaining marks uniformly subject to no
center-center pair. Temporarily count $W$ as one vertex, with the
$N$ new pieces as other vertices. Demand that this multigraph has
girth greater than $b$, treating loops and parallel pairs as cycles
of lengths one and two. We show below that this event and the
selection property occur simultaneously. Retain the connected
component containing $W$.

## Checking the resulting graph

No new link joins two marks of $W$, and no two units are joined
twice. Any cycle of the unit graph using a new link gives a
nonempty closed trail after contracting $W$ and dropping its
internal links. So this graph has girth greater than $b$. Its
paired marks have disjoint ends before pairing. All old vertices
of degree two become cubic. The only shared edges are the paired
marks, since another shared edge would require another identification
between the same units. In particular the graph is simple, and the
planted cycle stays simple.

A cycle of length at most $b$ is covered by at most $b$ units,
choosing one per edge. A minimal such cover induces a tree, since
successive edges have a common vertex and the unit graph has girth
greater than $b$. At any leaf of a nonsingleton cover the cycle
uses a path between both ends of the attaching mark, omitting
the mark. Indeed it uses edges on both sides away from that mark
and has no other vertices at which to cross. Replacing the leaf
path by the mark gives a simple cycle on the remaining tree, and
the leaf path with the mark is a cycle in the leaf. Repeating this
decomposes the length as a sum of cycle lengths minus two per
attachment.

Consequently every such cycle has length at least ten, and equality
requires just one unit and a specified face. Without R, all its
constituent cycles have length two modulo four, since the odd
ring circuits exceed the cutoff. The resulting length is two
modulo four. If R occurs, all other units of the tree are O by
the buffer of $b$ layers. The resulting length is a cycle length
in R plus a multiple of eight. Neither case gives a dyadic length.

The lists of all ten-cycles now justify the claimed contacts.
Two peripheral marks paired give an isolated double. Pairing a
central and a peripheral mark gives a three-edge contact of
multiplicities $2,3,2$. At its inner vertices the two wide faces
use the same turn, and the narrow face uses one other. Its ends
and endpoints of isolated doubles use just two turns as well.
All other edges are private. This gives exactly the prescribed
$H$ together with isolated vertices and pairs. For the incidence
graph, view each wide contact node as a subdivision of its edge
in $H$, leaving its narrow incidence as a link. Suppress the
degree-two contact nodes on the isolated doubles. Apart from the
subdivided $t$-ring, any circuit projects to a nonempty closed
trail in the graph of units with R opened into three T pieces.
With at most $b$ faces it can project only to the triangle. In
each T the internal path between the specified contact incidences
is unique, so this gives just the stated incidence triangle.

## Positive probability of the girth requirement

Put $P(j)=(j-1)!!$ for even $j$, including $P(0)=1$.
With $A=6N+p$ peripheral marks and $B=5N+p-c$ left after
partnering all centers, the number of allowed pairings is
$$
                   D_N=\frac{A!}{B!}P(B).
$$
A fixed prescription of $u$ center-peripheral and $v$ peripheral
pairs on distinct marks occurs with probability
$$
  \frac{(A-u-2v)!}{(B-2v)!}\frac{P(B-2v)}{D_N}
       \ \sim\ 6^{-u-2v}5^vN^{-u-v}.
$$
This is the same leading term as in the
[all-T calculation](../../boundary030/selection/control.md#why-large-girth-has-positive-limiting-probability).
In particular prescribed circuits through $W$ of orders at most
$b$ have total probability $O(1/N)$, since one label is fixed.
For circuits avoiding $W$, the sum of their probabilities tends
to the same finite $\lambda$ as in that calculation. Each fixed
ordered tuple of pairwise vertex-disjoint circuit types has the
product limit after summing over labelings. Overlapping distinct
circuits have more edges than vertices in their union and contribute
$o(1)$ in total at each fixed tuple size. Thus the successive
inclusion-exclusion bounds tend to $\exp(-\lambda)>0$ as before.

## All choices on isolated pairs at once

We prove the stronger property that for **every** nonempty
family of faces retaining at most one member per isolated pair,
some face has at most two contacts with a one-edge neighbor
in the family. Thus every allowed peeling process exhausts
the family. Long paths and rings may be retained in full.

First suppose all selected faces are in $W$. Call a component
of $H$ occupied if it supplies at least one selected face.
View R as three separate T pieces. At a given face, different
contacts with one-edge neighbors require different links to
other occupied components. Indeed the only meetings within
a component are wide-wide, and the supplying narrow face of
such a triple is in another component. The same link may
make a contact available to **both** wide owners, but counts
only once at any single face. If every selected face had
three available contacts, every occupied component would
therefore have degree at least three in the induced graph on
occupied components. This is impossible since the simple graph
of components in $W$ is a tree plus two edges. On $k$ occupied
components it has at most $k+1$ edges, while minimum degree
three would require $k\ge4$ and at least $3k/2>k+1$ edges.

### The independent special case

In an $H$-independent selection a new T contributes at most one
face. That face uses exactly four marks. Each selected meeting
uses exactly one link between components of $H$, and two such
meetings cannot use the same link. In particular inside $W$ the
induced intersection graph on any $k$ selected faces has at most
$k+1$ edges. To see this, map the faces to their components of
$H$, using R as three separate T pieces. The $W$ graph on these
components consists of a tree and two additional edges. Even if
several selected faces map to one component, the link map is
injective on edges. Hence minimum degree three inside $W$ is
impossible, since a simple graph of that minimum degree would
have $k\ge4$ and at least $3k/2>k+1$ edges.

### Selections using new pairs

Now suppose some family retaining at most one member per isolated
pair had at least three available contacts at every selected face,
using $k\ge1$ of the new T pieces. Mark the
four selected marks of each of these pieces and **all** $L=c+p$
free marks of $W$. At most one of the four at each chosen T
can be paired outside these $4k+L$ marks. We show that even
before imposing girth the probability of any such choice tends
to zero.

For $k\le10^{-8}N$, at least $j=\lceil3k/2\rceil$ pairs must
lie among the $4k+L$ marks. Prescribing any $j$ disjoint pairs
has probability at most $N^{-j}$ for large $N$. Indeed after
prescribing $u,v$ pairs as above the next probabilities are
$1/(A-u-2v)$ and
$(B-2v)/[(A-u-2v)(A-u-2v-1)]$ respectively. Choose the endpoints
of the pairs and pair them. Including the piece and rail choices
gives the bound
$$
        (6N/k)^k 2^{4k+L} ((4k+L)/N)^j.
$$
For each fixed $k$ it tends to zero. For $k\ge L$ it is at most
$(192\cdot5^{3/2}\sqrt{k/N})^k$, bounded by the summable sequence
$0.22^k$. This settles the small range.

For the larger range let $x,l$ count chosen T centers and chosen
T peripherals paired outside, $u,v$ the corresponding counts at
$W$, and $y$ the number of marked peripherals paired to unmarked
centers. Thus $x+l\le k$, $y\le l+v$ and $y\le N-k$. For each
feasible tuple the number of choices with their pairings is
$$
\begin{aligned}
 &\frac{N!\,2^k3^l}{x!\,l!\,(k-x-l)!\,(N-k)!}
  {c\choose u}{p\choose v}{l+v\choose y}
  (N-k)_y (6N-3k)_{x+u+l+v-y}\\
 &\qquad{}\cdot
    \frac{(3k+p-l-v)!}{I!} P(I)
    \frac{(6N-3k-x-u-l-v+y)!}{J!} P(J),\\
 & I=2k+p-c+x+u-l-v,\qquad
 J=5N-2k-x-u-l-v+2y .
\end{aligned}
$$
Here $(z)_w=z!/(z-w)!$. The first fraction chooses pieces,
rails and outgoing marks, with three choices for an outgoing
peripheral. The binomials choose the outgoing marks at $W$ and
the marked peripheral partners of unmarked centers. The falling
factorials assign the outside partners. Within each of the two
remaining sides assign all centers to distinct peripherals and
pair the residual peripherals, giving the last two factors.

After dividing by $D_N$, the logarithm of this term is
$$
 N R(k/N,x/N,l/N,\min(y,l)/N)+O(\log(N+1)),
$$
where $R$ is the [rate in the all-T proof](../../boundary030/selection/control.md#larger-selections).
Indeed the factorial arguments differ from the old ones by
bounded amounts depending only on $W$. For $P(j)$ use the leading
term $(j\log j-j)/2$ in the logarithm. This comparison is between
the Stirling expressions, so it does not require parity of the
old arguments. Bounded perturbations cost $O(\log(N+1))$ even
at zero, using $0\log0=0$. The truncation of $y$ changes it by
at most $p$ and ensures the normalized tuple is in the old domain.
The [rational certificate](../../boundary030/selection/control.py)
gives $R<-(k/N)/100$ here. Polynomially many tuples therefore
contribute $o(1)$ in total.

Intersecting the complementary event with the girth event proves
the assertion for every selection at once, since any subfamily
of an independent family is another such selection. This proves
2-degeneracy. Also a simple four-cycle in the selected graph
would project to a closed trail of four distinct links in the
component graph with R opened. None exists. Four selected faces
therefore have at most four meetings, and removing vertices of
degree at most two gives $2k-4$ for every $k\ge4$.

## Implications for the counts

The [global counting argument](../../boundary030/selection/count.md)
now applies directly. Its only cycle-theoretic input to the edge
estimate is supplied here by the stronger selection property.
There are no multiple links between isolated pairs, and there are
at least $m$ isolated faces. The distribution on representatives,
the matching gain and the private-edge argument are unchanged.
Thus for every selection $S$ in the retained component,
$$
 n+40+10r+15s+5(e+h)/2+15F_2-5q
                \le 24(U(S)+E(S)).
$$
Here $r,s$ count odd and even path lengths of at least two,
$e,h$ are the peripheral links and matching from that argument,
$F_2$ counts degree-two faces of $H$ and $q$ counts odd rings.
In particular $n+80\le24(U(S)+E(S))$. The four-face end-meeting
count is vacuous since no path has an internal link.

Run the finite checks from the repository root.

~~~sh
python3 -B research/boundary032/control/check.py
~~~

The checker verifies the local R graph and replays the rational
rate certificate. The existence argument is asymptotic. No finite
random trial or assumption of independence between selections is
used to infer it.
