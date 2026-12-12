# Prescribing the ends of a path in the two-terminal minimum

Use the [minimum with deficit at most two](README.md) of order $n$,
with terminals $x,y$ and completion $J=H+xy$. All statements here
are written proofs. In particular $H$ has no simple dyadic cycle, and
*every* nonempty simple graph of smaller order and deficit at most two
has one. The second hypothesis concerns all graphs, including irregular
ones. It need not hold for a subgraph chosen only by inclusion.

## A constraint at all four turns of the prescribed edge

Write $K=H-\{x,y\}$, and take any $a\in N_H(x)$ and $b\in N_H(y)$
with $a\ne b$. Then there is a simple $a$–$b$ path **entirely in $K$**
of length one or $P-1$, with $P$ a power of two at least four.
Consequently **each simple three-edge path $a,x,y,b$ in $J$ extends
to a simple cycle of length 4 or $P+2$**.

Indeed the endpoints of each deleted incidence lose one unit of
degree from a cubic neighbor, since the terminals are nonadjacent
and have only cubic neighbors. Thus $D(K)=4$, even if some neighbor
is shared. Both $a,b$ are deficient. If they are adjacent use their edge.
Otherwise adding their edge reduces the deficit by two. The new graph
has smaller order and so has a dyadic cycle. It must use the new edge.
Removing that edge proves the path assertion. Closing along $a,x,y,b$
adds three edges and no repeated internal vertex. The same argument
with the two neighbors of $x$ gives a triangle or an odd cycle of
length $P+1$ through $x$ avoiding $y$, and conversely.

If $J$ itself is dyadic-free, $x,y$ have no adjacent opposite contacts,
since those would give a four-cycle in $J$. The same minimum argument
applies on deleting **any** edge of $J$ by the tie argument in the
[reduction](README.md). In this branch *every simple three-edge path*
of $J$ is contained in a simple cycle of length $P+2$.
No choice of a single $P$ for the different paths is asserted.

## The first edge can be prescribed at either terminal

Fix $a\in N_H(x)$ and $z\notin\{x,a\}$. There is a simple path from
$x$ to $z$ starting with $xa$ of length a power of two, allowing two.
Indeed $H-x$ has deficit three, and $a$ is one of its three degree-two
vertices. If $az$ is an edge, take $x,a,z$. Otherwise add $az$ in
$H-x$, lowering the deficit to at most two, even if $z$ already had
high degree. Open the forced dyadic cycle at $az$ and prepend $xa$.
This also works for $z=y$. Reversing the roles of the terminals gives
an analogous last-edge assertion. Thus among dyadic $x$–$y$ paths
the two-by-two table of ordered first and last neighbors has no empty
row or column. This alone need not fill every cell.

For any $z$ distinct from both terminals, there is also a simple
$x$–$z$ path of length one or $P-1$ avoiding $y$. Apply the same
missing-edge argument to $xz$ in $H-y$. These conditions use the same
smaller-order assumption as the four-turn test.

## A long dyadic path between every nonadjacent pair in the cubic branch

Assume $J$ itself is dyadic-free, so it is cubic, and let $g$ be its
girth. For **every nonadjacent pair $u,v$** there is a simple path of
power-of-two length **strictly greater than $g$** between them.

In fact $J-u$ has deficit three, with all three neighbors of $u$
deficient. As above the first neighbor can be prescribed arbitrarily
and so can the last, in separate paths. All three rows and all three
columns of the turn table are represented.

There is at most one simple $u$–$v$ path of length at most $g/2$
among paths of power-of-two length. Two different paths would contain
a simple cycle of length at most the sum of their lengths. The only
way this reaches $g$ is equality in both bounds, making $g$ itself
a power of two, which is excluded. There is at most one power of two
in $(g/2,g]$. All paths at that length have one common first edge or
one common last edge by the [fan theorem](../../../Erdos64/PathFan.lean).
Thus if all powers were at most $g$, either at most two rows or at most
two columns could be represented, a contradiction. This proves the
claim. The argument requires only the three first and three last choices,
so it works for any pair with that property, regardless of other degrees.

## Odd cycles persist in small-deficit regions

Every bipartite subgraph of $H$ with at least three and fewer than
$n$ vertices has deficit at least **five**. A forest on $s$ vertices
has deficit at least $s+2$. For a graph with a cycle, peel leaves and
isolates, decreasing deficit at each step while retaining a cycle.
If the remaining deficit were at most four, either it is at most two,
a contradiction, or there are three or four degree-two vertices.
Two in the same part can be joined by one edge to leave deficit at most
two. All cycles using the new edge are odd, again a contradiction.

Consequently $H-\{x,y\}$ contains an odd cycle if $n\ge5$, since its
deficit is four and a forest of order at least three costs at least five.
Both sides of every nontrivial two-edge cut in $H$ contain odd cycles.
On a side of order at least four one can even prescribe any one of its
three terminals to be avoided by an odd cycle. Deleting it leaves
deficit at most four on at least three vertices. None of these parity
conclusions alone forces a dyadic cycle.

## The same matching obstruction survives the change of minimum

For **every** nonempty matching of nontriangle edges of $H$,
simultaneously identify the endpoints of its edges. There are no
parallel edges from a matched pair to a singleton, since that would
give a triangle on a matched edge. Two different adjacencies between
two pairs either give such a triangle or a four-cycle. Thus every
unmatched vertex keeps its degree, and every merged vertex has degree
$d(u)+d(v)-2$. Since the degree-two vertices are nonadjacent this
is at least three. The quotient has deficit at most two and smaller
order. A forced simple dyadic cycle of length $P$ lifts by inserting
the internal edge of a pair exactly when its two incidences require
different representatives. Disjoint classes and simplicity of the
quotient cycle ensure the lift is simple and no selected chord occurs.
If $r$ edges were inserted, its length is $P+r$ with $0\le r\le P$.
Both endpoints of this range are impossible in $H$, which avoids
dyadic cycles. This proves the original positive-gap obstruction with
its full order of quantifiers, now on the two-terminal minimum.

It follows that the [seven-selection test](../cuts/THREE.md) must fail
there too. In particular testing only the completed graph $J$ would
miss the requirement that the witness avoid the prescribed edge.
The matching criterion is a necessary condition. There is no claim
that $H$ always admits a selection contradicting it.

## A direct application at high-degree neighbors in an ordinary minimum

Now let $G$ be a smallest ordinary counterexample, without making
the two-terminal choice of minimum. Let $v$ be cubic with neighbors
$a,b,c$, where $a$ is cubic and $b,c$ have degree at least four.
The graph $G-v$ has a single degree-two vertex $a$. For every
$z\notin\{v,a\}$ it contains both

* a simple $a$–$z$ path of length one or $P-1$, and
* a simple $a$–$z$ path of length two or $Q$,

for possibly different powers $P,Q\ge4$. The first assertion uses
the edge $az$ if present, and otherwise adds it and opens the forced
cycle. For the second use a common neighbor if there is one.
If there is none, identify $a,z$ and remove any loop. There is
no duplicated edge. The new degree is at least $2+3-2=3$ and other
degrees are unchanged. A forced simple dyadic cycle must use the
merged vertex with attachments at different preimages, yielding
the desired path after opening.

For $z=b,c$ there is no common neighbor in $G-v$, by four-cycle
exclusion in $G$. Closing the paths through $v$ therefore puts
**each** of $a,v,b$ and $a,v,c$ on a cycle of length $Q+2$ and
on an odd cycle of length three or $P+1$. The vertex $v$ and its
first edge $va$ can also be prescribed in a dyadic path to every
$z\notin\{v,a\}$, by prepending that edge to the first path.
