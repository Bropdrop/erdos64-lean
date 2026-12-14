# Two layers suffice for the interval argument

This written argument improves the [three-layer bounds](README.md).
The key is a path identity allowing a single internal vertex of
degree two, even when the last edge carries an arbitrary weight.

## A weighted path lemma

Let $K$ be a finite simple graph with distinct terminals $p,t$
and a bipolar order, meaning that $p$ is first, $t$ last and every
other vertex has an earlier and a later neighbor. Give the edges
incident to $t$ arbitrary integer weights and all other edges weight
one. Suppose one of the following.

1. There is at least one internal vertex and every internal vertex
   has degree at least three.
2. There are at least two internal vertices. All have degree at
   least three except possibly one of degree two. Also $\deg p\ge2$
   and $\deg t=2$.

**Lemma.** For every integer $m\ge3$ the weights of simple $p$–$t$
paths are not all congruent modulo $m$.

Suppose otherwise. Orient edges forward in **any** bipolar order.
Call an edge $u\to v$ a cover if there is no other directed path
from $u$ to $v$. No cover with both ends internal has
$\operatorname{outdeg}(u)\ge2$ and $\operatorname{indeg}(v)\ge2$.
Indeed take directed paths
$$
 P:p\leadsto u,\qquad Q:v\leadsto t,\qquad
 S:u\leadsto t,\qquad T:p\leadsto v
$$
with $S,T$ avoiding the edge. Those two paths are disjoint since
a common vertex would give another directed $u$–$v$ path. Hence
$PuvQ,TQ,PS,TvuS$ are simple terminal paths. Adding the weights
of the first and fourth and subtracting the others gives twice the
unit weight of $uv$, impossible modulo $m$.

Every vertex is on a directed terminal path consisting of covers.
Follow earlier and later neighbors and refine any edge which is
not a cover, preserving the original vertices. The refinement
terminates since every insertion increases the number of vertices.
Every such path has an internal vertex, since a direct edge from
$p$ to $t$ would have a directed alternative.

On such a path the first internal vertex has indegree one and the
last has outdegree one by the cover condition. Until reaching an
internal vertex of degree two, indegree one forces outdegree at least
two, which forces indegree one at the next internal vertex by the
preceding paragraph. Thus the path must contain an internal vertex
of degree two. This already excludes case 1.

In case 2 there is consequently a unique such vertex $q$, and
every directed terminal path of covers contains it. Every vertex
before $q$ other than $p$ has indegree one, by the same propagation
on a path of covers through that vertex. Reversing the argument,
every vertex after $q$ other than $t$ has outdegree one. Hence there
is a unique directed path from $p$ to $q$ and a unique one from $q$
to $t$. Their concatenation contains every vertex. In particular
**every bipolar order follows a Hamiltonian path**.

Write $u,q,v$ consecutively in the order. If $u=p$, then $v$ is
internal and has at least two incoming edges. It must receive the
edge $pv$. Using this edge instead of $pqv$ changes the total by
one, a contradiction. If $v=t$, then $u$ is internal and must
send edges to both $q$ and $t$. These last two vertices $u,q$
already supply both edges at $t$. The vertex $p$ cannot have a
second outgoing edge, since each vertex between $p$ and $t$ has
indegree one in this case. This contradicts $\deg p\ge2$.

Thus $u,v$ are internal. There is no edge $uv$, since using it
instead of $uqv$ would save one. Change the consecutive order
$u,q,v$ to $v,q,u$. The result is bipolar. The vertex $u$ had
another successor and $v$ another predecessor, and all other
required comparisons outside this triple are unchanged. If $a$
immediately preceded $u$ in the old order, the Hamiltonian path
in the new order uses $av$. In the old path replace $auqv$ by
$av$, saving exactly two. Neither portion touches $t$, proving
the lemma.

## The graph of one layer with one end fixed

Use the [reversible-edge decomposition](../../boundary034/rotations/README.md)
of a finite simple 3-vertex-connected graph $G$ at an edge $xy$.
Write $H=G-xy$. Each interior layer is connected, has at least two
vertices and meets each neighboring interior layer in the sense
of exactly two cut edges forming a matching. A terminal cut has at
least two edges, with distinct attachments by simplicity. Every
interior vertex of $H$ has degree at least three.

Consider a layer $L$ of order at least three with exactly two cut
edges on each side. Fix one entry attachment $p$. Omit the other
entry edge, and on the exit side introduce a new vertex $t$ adjacent
to both exit attachments. Let $K$ consist of $L$ and these two new
edges. Then $p$ has degree at least two, and among vertices of $L$
other than $p$ only the other entry attachment can have degree
below three, with degree at least two.

The graph $K$ has a bipolar order. Adding $pt$ if necessary gives
a 2-connected graph. Deleting $t$ leaves $L$ connected. After
deleting any one vertex $v$ of $L$, the surviving terminals $p,t$
are connected if both survive. Any component missing both terminals
could have contact in $G$ with the rest only through $v$ and the
single omitted entry edge. Deleting $v$ and the outside endpoint
of that edge would isolate this component from the terminal of $G$
on the exit side, contradicting 3-connectivity. To obtain the order,
start with any simple $p$–$t$ path in $K$. Each remaining component
has two distinct neighbors already ordered by 2-connectivity.
Insert the interior of a path between them through that component,
as in the [path extension proof](../../boundary034/rotations/README.md#orientations-and-simultaneous-ties).
The added $pt$ edge is never needed. The weighted lemma now applies
in case 2.

There is also a version where $L$ is an end layer and all entry
edges at the original terminal are allowed. Take that terminal as
$p$, retain all its edges into $L$ and add the same $t$ at the two
exits. This works even for a layer of order two and arbitrarily many
entry edges. All internal degrees are at least three, and the same
2-connectivity argument applies with no omitted entry edge. Use
case 1 of the weighted lemma.

## Two consecutive layers

Fix one external boundary cut choice of two consecutive layers.
We can choose the other boundary so their length set has gcd of
differences dividing two. At a free boundary incident to an original
terminal we may instead allow all choices at that terminal.
We require the fixed boundary to have two cut edges in this claim.

Indeed, if either layer has order at least three and both external
boundaries have two edges, **any** pair of fixed boundary choices
works. Use that layer as $L$, reversing direction if necessary.
For each of its two exits choose a continuation through the other
layer to its specified attachment. Give the corresponding edge at
$t$ weight one plus that continuation length, counting the
intervening cut edge. Every simple $p$–$t$ path in $K$ now has the
weight of an actual simple path in the pair, because the two layers
are disjoint. Thus the weighted lemma excludes any common modulus
$m\ge3$. In particular there are at least two different lengths.
If the free boundary has more than two edges, apply the end-layer
version with that boundary as the entry. Counting its terminal edge
changes every length by the same unit.

If both layers have order two and the boundaries each have two
edges, the two internal edges and the intervening matching form a
square. Choose the free attachment to be the matched partner of
the fixed attachment. The two path lengths are one and three.
In a four-cycle-free graph this case never arises.

## Consecutive lengths through the given edge

Suppose $H$ is nonbipartite and all interior layers have order
at most $a\ge2$. Let $s,S$ be the least and greatest cycle lengths
through $xy$. Set
$$
                   b=2(a-1),\qquad F=2b(a-1)-(b-1).
$$
If $\ell\ge2b-1$, cycles through $xy$ realize every integer in
$[s+F,S-F]$ and at least $\lceil\ell/2\rceil$ consecutive lengths.

Take the [opposite-parity segment](../../boundary034/rotations/EDGE.md#independent-choices-and-the-two-parities)
on one or two layers. The two lengths differ by at most $2(a-1)$,
hence by at most $b-1$ since the difference is odd. Translate the
two choices to obtain a seed meeting both parity classes in $[0,b)$.

Group the layers on either side into pairs, working **outwards**
from the segment. At each step the nearer boundary is prescribed
at a cut between interior layers. Choose the farther boundary by
the two-layer result, prescribing that same edge for the next pair
if any. At an original terminal the last pair may vary that terminal
edge as part of its internal choices. Each pair has diameter at most
$2(a-1)=b$ since the number of cut edges used is fixed. At most one
layer on each side is left over. The number $n$ of pairs satisfies
$$
                n\ge\lceil(\ell-4)/2\rceil\ge b-2 .
$$
The [seed theorem](README.md) with $g=2$ supplies $n+2$ consecutive
lengths. Counting all cut edges once and adding the closing edge
translates the lengths by a constant. Simplicity follows from
layer disjointness.

For the interval take just $b-2$ pairs adjoining the segment, in
one run on each side where needed. They and the segment occupy
at most $2(b-2)+2$ consecutive layers. Their $b$ consecutive sums
fill a common interval on addition of the exterior spectra, whose
gaps are at most $2(a-1)$ by the same one-cut moves as in the
[three-layer argument](README.md#through-an-actual-edge).
The comparison at either extreme changes at most two further
layers and saves the width $b-1$ of the reserved run. This gives
the stated $F$.

## The two-deficit minimum

In the global minimum with terminals $x,y$ take the usual completion
$G=H+xy$ and keep the same $a,b$. Put
$$
               r=b-1,\qquad E=(2r+1)(a-1)-r .
$$
Write $d,D$ for the extreme terminal path lengths. For $\ell\ge2r$
all integers in $[d+E,D-E]$ occur as simple terminal path lengths,
as does a run of at least $1+\lfloor\ell/2\rfloor$ consecutive lengths.

Both terminal cuts now have two edges. In successive pairs, fix
the first entry arbitrarily and choose each exit attachment
nonadjacent to the current entry. This is possible because the
intervening cut is a matching and the two possible exit attachments
are distinct. A pair of order-two layers is excluded by the square.
Hence all these spectra have gcd dividing two. They have both
parities by the [minimum-order argument](../../boundary034/rotations/INTERVAL.md#three-consecutive-layers-suffice-for-gcd-one).
Indeed the pair loses four exterior incidences and its two chosen
attachments each have degree two in the union by the cubic attachment
property. Adding an edge between them forces an odd path. For an
even path use distance two directly, or identify them at larger
distance, where there are no common neighbors. The resulting graph
is smaller, simple and has deficit at most two. As in the earlier
proof the forced dyadic cycle opens into a simple path between the
preimages.

Thus each chosen pair has gcd one. Apply the singleton-seed theorem
to all full pairs for the run and reserve the first $r$ pairs for
the interval. Only one additional layer is adjusted and the width
saving is $r$, yielding $E$.

For a power of two $Q\ge2a$, the condition
$Q+a+E\le d+1\le2Q-E$ still forces a cycle of length $2Q$
through the completion edge by the [prefix proof](../../boundary034/rotations/INTERVAL.md#locating-a-power-within-the-interval).
The layer count follows since $d+1\ge2a+3E$ and
$$
        2a+3E-\big(a(2r-1)+2\big)=6a-5+(4a-9)r>0
$$
for $a\ge2$ and $r=2a-3$. This closing edge can be artificial,
and no lower bound on the number of layers in arbitrary minima
is inferred.
