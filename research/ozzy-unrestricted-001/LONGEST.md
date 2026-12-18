# A second long path at the same terminals

Use the [two-deficit minimum](CHECKPOINT.md) $H$ and its degree-two
terminals $x,y$. Let $P=(v_0=x,\dots,v_D=y)$ be any longest simple
terminal path. Then there is a simple terminal path of length $D'$ with
$$
                       D/2 < D' < D .
$$
It can be obtained by replacing a single segment of $P$ by a chord
or by one detour through a single exterior component. There is no condition on the
number of exterior components, their cut sizes, upper degrees or
girth. In particular the argument works for a spanning path.

## Local comparison

A detour joins distinct positions on $P$ with interior off $P$ and
uses no path edge. Write $p$ for its length and $s$ for the distance
of its ends in the path order. Substitution yields a simple terminal
path of length $D-s+p$, so $p\le s$. If $p$ is a power of two,
including one, equality is impossible. For $p\ge2$ the detour and
the old segment would give a cycle of length $2p$, and a chord cannot
duplicate a path edge.

Put $h=\lceil D/2\rceil$. If there is no shortening by a positive
amount below $h$, every detour at spacing at most $h$ has length
exactly its spacing. In fact this holds up to $h+1$ for detours of
length at least two. For a component $K$ off $P$, call its neighbors
on $P$ contacts. No interval of width $h+1$ contains three contacts
of $K$. Otherwise choose inner neighbors $a,b,c$ of the three
contacts in order. A shortest path in $K$ between any chosen two
extends to a detour of length two plus their distance, even if the
chosen vertices coincide. Thus the three distances equal the three
spacings minus two. This contradicts
$d_K(a,c)\le d_K(a,b)+d_K(b,c)$.

## The middle contact

Take $i=\lfloor D/2\rfloor$. This internal vertex has degree at least
three, so has an incidence outside the path edges. A chord there gives
the desired shortening immediately. Otherwise take a component $K$
it touches off the path. The two intervals from $i$ to the ends each
have width at most $h$, so together they have at most three contacts
of $K$ since both contain $i$.

There are at least three contacts incident to $K$ once or twice.
Indeed retain $K$ and every contact with at least two incidences to
$K$, retaining only edges of $K$ and these incidences. This subgraph
is vertex-proper since the terminal $x$ has at most one unused
incidence. Each omitted single incidence costs at most one deficit
in $K$, and each retained contact costs one if it has multiplicity
two and zero otherwise. Minimality forces deficit at least three.
Thus there are exactly three contacts, each incident once or twice.

Exclude one of the other two contacts, preferring one with just one
incidence. This fits the [boundary-edge deletion lemma](DEVINE.md).
With one deletion at least two incidences survive. With two deletions
both other contacts had multiplicity two, so at least three survive.
In each case the cut cost plus the new hub deficit is at most two,
all vertices of $K$ originally have degree at least three, and
$|K|+1<|H|$. The resulting power-length detour must join $v_i$ to
the remaining contact. Its spacing is at most $h$, a contradiction.
Therefore some positive shortening below $h$ occurs. The resulting
integer length is strictly above $D/2$.

## Completion edge

For $J=H+xy$ the same proof gives two distinct simple cycle lengths
through $xy$, the shorter strictly greater than half the longer plus
one half. The longer is maximum among cycles using $xy$.
If a cubic dyadic-free graph $J$ has minimum order among all
nonempty dyadic-free graphs of deficit at most two, the conclusion
holds through every edge $e$ of $J$. Indeed $J-e$ has deficit two
precisely at its two terminal ends, so the proof applies unchanged.
The only minimality used is the order comparison. Ordinary order
minimality among graphs of minimum degree three would not suffice.

The proof gives no lower gap estimate near a shortest terminal
path. A long detour there need only exceed its spacing and can
increase the path length substantially. In particular its excess
need not be small just because both ends are near the middle.
The conclusion on two path lengths does not assert a dyadic
cycle in $H$.

## The prescribed edge needs only 3-connectivity and square exclusion

In fact let $J$ be **any finite simple 3-connected graph with no
four-cycle**, fix an edge $xy$, and take a longest $x,y$ path $P$
in $J-xy$, of length $D$. Then some $x,y$ path has length strictly
between $D/2$ and $D$ in $J-xy$. Equivalently, if $L$ is the largest
length of a simple cycle through that edge, some such cycle has length
strictly between $(L+1)/2$ and $L$. In this generality no higher
dyadic exclusions or order minimality are required.

Repeat the local comparison and the middle-vertex argument. They
need only maximality and the absence of a duplicate edge for a chord.
As $J$ is 3-connected, $xy$ lies on a cycle, so $D\ge2$. If a
middle vertex has no chord, take a component $K$ touching it. Its
contacts number at least three by 3-connectivity since $P$ has at
least three vertices. The window argument leaves exactly three.
Write them as $a,b,c$ with $b$ the selected middle position. Every
detour from $b$ to either of $a,c$ through $K$ has length exactly
the corresponding spacing. In particular all $b,a$ paths in
$B=K\cup\{a,b\}$ retaining only $K$ and the incidences to $a,b$
have the same length. It is at least three since a detour of length
two at spacing two would close a square.

The graph $B+ab$ is 2-connected. Deleting either end leaves a
connected graph. For $v\in K$, every component of $K-v$ must meet
a neighbor of $a$ or $b$, since otherwise deleting $v,c$ disconnects
$J$. The edge $ab$ therefore connects all remaining components.
Use a bipolar ordering from $b$ to $a$ of this 2-connected graph,
orient edges forwards and remove $ab$. All vertices are still
reachable from $b$ and reach $a$. Directed prefixes to a given
vertex have the same length by appending a fixed directed suffix.
Each directed edge thus increases the prefix length by one.

Here are details of the [packet 035 split and merge argument](../boundary035/gap/README.md#no-cyclic-component-outside-a-longest-cycle)
adapted to the two possible leaves. If there is a split (at least
two outgoing edges), its two branches eventually meet. Choose a
shortest positive directed segment $F$ from any split $u$ to any
merge $v$ (at least two incoming edges). All its internal vertices
have degree two in $B$ by minimality. There must be another directed
$u,v$ path. Otherwise take a directed $b,v$ path entering by another
edge and a directed $u,a$ path leaving by another edge. Both avoid
the interior of $F$ since all internal steps are forced. The paths
are disjoint, since an intersection gives an alternative directed
$u,v$ path. Joining them along $F$ backwards makes a simple $b,a$
path longer by twice the length of $F$, a contradiction. The other
directed $u,v$ path has equal length and avoids the interior of $F$.
Their common length is at least three by simplicity and square
exclusion. Thus $F$ has two consecutive internal vertices of degree
two. If there is no split, $B$ itself is a path of length at least
three, giving the same conclusion.

These two consecutive vertices lie in $K$, so both must see $c$
to have degree at least three in $J$. Follow one directed path from
$b$ through these consecutive vertices, then exit to $c$ at either
one. The two simple detours to $c$ differ by one, contradicting the
required equality of lengths. This proves the stronger assertion.

### The shortest analogue fails under these hypotheses

Replace one vertex of the Petersen graph by a triangle, joining its
three old neighbors to different triangle vertices. The resulting
graph is 3-connected. If no triangle vertex is deleted, contract the
intact triangle and use connectivity after at most two deletions in
the Petersen graph. If at least one triangle vertex is deleted, the
old vertices remain connected since the replaced vertex and at most
one other old vertex are missing. The surviving triangle vertices
remain connected with at least one surviving edge to the old part.
There is no square, since a cycle crossing the triangle boundary
contracts to a cycle in the Petersen graph, which has girth five.

Prescribe any triangle edge and delete it to form the terminal graph.
The shortest terminal path has length $d=2$. A path strictly between
$d$ and $2d$ would have length three and close a square. This rules
out the direct reverse inequality for the 3-connected square-free
class. It says nothing about the existence of a two-deficit minimum.
