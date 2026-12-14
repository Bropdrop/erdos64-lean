# Keeping almost all of the length choices

Consider the [same two minima](../../boundary034/surgery/README.md),
again writing $h$ for the number of high vertices and $f=n-3h$.
In this note all graphs are finite and simple. All implicit
constants are absolute.

**Theorem.** For either minimum
$$
                  n=O(f^{19/7}),\qquad
                  n-3h=\Omega(n^{7/19}).
$$
The [explicit bound](README.md) is useful separately. Its
proof uses disjoint paths in the auxiliary graph $M'$.
Here we deliberately allow the paths to meet on selected
vertices of $M'$. A meeting makes two distinct routes in
the **original** graph possible by assigning one of them
to the edge opposite the high vertex in its triangle. We
bound how often this can occur, using the spacing obstruction
first on just the meetings and then on **all** connections.

## Choosing the two paths

Use the ordered graph $M'$ of [packet 034](../../boundary034/surgery/README.md).
Recall the following properties.

* Its $h-k$ vertices have at most two incoming and at most
  two outgoing edges, directed forward. Here $k\le f$.
* Each edge of $M'$ is assigned to one endpoint. An endpoint
  can receive at most two assignments. If two, their cubic
  intermediaries in the original graph are an adjacent pair.
  Each assigned edge has such a mate even when that mate
  was removed from $M'$.
* The graph $M'$ has girth at least five by
  [triangle surgery](../../boundary034/surgery/triangle.md)
  and the doubled lift of a four-cycle.

As in packet 034 use two input and two output slots at
each event (vertex), leaving blanks when needed. Make these
choices **before** giving names to the wires.

* If there is both an assigned input and an assigned output,
  split the event into two channels, each with one input
  and one output. Pair the assigned input with the other
  output and vice versa. Travel through a channel is forced.
* Leave all other events unsplit. A path may pass from
  either input to either output.

Thus no passage in the resulting network uses two edges
assigned to its event. For the wire decomposition use the
indicated channels at each split and either fixed bijection
elsewhere. Start a label at a blank input, end one at a
blank output. The two labels at an event are distinct by
forward order. Consecutive occurrences on a wire are joined
by an edge. The number $w$ of labels, padded to at least
four, is at most $7f$ by the same slot count as before.

Use a common source and sink at the blank slots and a direct
source-to-sink edge for each padding label. Let $A$ be a path
in this network with a maximum number $H$ of events.
In particular $2(h-k)\le wH$, by summing the sizes of the
wires. We assume $H\ge2$.

Form disjoint windows of the event order. Beginning at the
first uncovered event $u$ of $A$ after the previous window,
end the new window at the first later event $v$ using
either label at $u$. If none exists, stop. Then $u$ is
the last event of $A$. Each window accounts for at most
two events of $A$ since the successor of $u$ on $A$
cannot precede $v$. There are at least $(H-1)/2$ windows.

At the cut immediately after $v$, a hit means crossing on
an edge starting at $u$ or $v$. Exactly three wires hit,
since the two events share just one label by simplicity
of $M'$. The path $A$ also hits, whether or not it visits
$v$. Send $(w-4)/(w-2)$ units on $A$ and $1/(w-2)$ on
each wire. The flow has value two. It respects capacity
one at each unsplit event and at each individual channel.
For the score
$$
                \sum_{\text{windows}}(\text{hit flow}-1)
$$
the contribution per window is $1/(w-2)$. By integral
flow rounding, there are two paths with at least this
total score. Indeed split each capacity-constrained
vertex into entrance and exit with a unit capacity edge,
and give all other edges capacity two. Fractional edges
contain an undirected cycle by integral net balances.
Perturb along that cycle in a direction of nondecreasing
linear score until some fractional edge becomes integral.
Repeating gives an integral flow, which splits into two
paths since the network is directed forward.

Call the paths $X,Y$. A meeting means they use the two
channels at the same split event. At every window where
both paths hit we can select a connection of one of the
following kinds.

1. If they meet at $u$ or $v$, use such a meeting.
2. Otherwise they use different events of $u,v$, one
   on each path, and $uv$ is a connecting edge. Neither
   path uses $uv$, since that would require a meeting at
   one of the two events.

There are $g$ selected connections with
$$
                       g\ge\frac{H-1}{2(w-2)} .              \tag{1}
$$
Indeed only windows with two hits contribute positively,
with contribution one. Their endpoints occur in strictly
increasing order on both paths.

## Routing in the original graph

At a connection use the indicated events of the two paths.
At any meeting connection the two events are identical.
For two distinct connections take the portions of $X,Y$
between them, with the connecting edges, if any. This
construction works also for any two meetings whether
selected or not. In the latter case no connecting edges
are used.

Write $m$ for the number of edges in the two portions
plus the number of connecting edges, and $r$ for the number
of events internal to **both** portions. Every such event
is a meeting. No edge is repeated since shared channels are
forbidden. At a meeting endpoint use the two arms of the
portions on the same side of that meeting. They consist of
one assigned and one other arm. An edge connection has
two distinct endpoints each used by just one path.

At each internal meeting the two assigned arms belong
to opposite channels. In the original graph join these
arms by the edge between their cubic intermediaries,
bypassing the high vertex. Join the two other arms via the
high vertex. These two routes are disjoint. They may exchange
the two paths, but always join incoming to outgoing arms.
Consequently between the connections there are still two
disjoint strands, closed to **one** simple cycle at their
ends. For a meeting endpoint the closure uses the high
vertex as usual. For an edge connection the closure uses
that edge's intermediary. No internal high vertex has
been used twice and all edge intermediaries are distinct.

Let $a$ be the number of endpoints of edge connections
receiving two assignments on the cycle, so $0\le a\le4$.
At other vertices outside the $r$ internal meetings there
are no double assignments, by the channel rule. In the
doubled lift each internal meeting now saves one edge. We
may save one further edge independently at each of the $a$
doubles by bypassing its high vertex. Each of the
$m-2r-2a$ single assignments allows an independent gain of
one by using its unused mate. That mate's intermediary is
absent from the rest of the cycle since its edge was not
used. The paired triangles are vertex-disjoint and these
choices preserve simplicity. We obtain all lengths in
$$
                        [2m-r-a,\ 3m-3r-2a].                \tag{2}
$$

### First count only the meetings

Order all meetings along the paths. For two meetings,
$a=0$. Each gap between consecutive meetings gives a
simple cycle in $M'$ by using the two portions between
them, since no interior event is shared. Thus $m\ge5(r+1)$
by girth. In particular $3m-3r\ge(4/3)(2m-r)$.

At the $j$-th meeting take the sum of the two path
distances from their first events, double it and subtract
$j$. This gives strictly increasing integer positions.
Between two meetings their difference is $2m-r-1$.
By (2) no such difference lies in $[3R/4,R-6]$ for
any power of two $R\ge4$. Thus the [integer estimate](README.md)
applies to every consecutive set of meetings. In particular,
between arbitrary connections whose two portions have in
total $s$ edges, the $r$ internal meetings satisfy
$$
                         r=O((s+1)^\alpha),\qquad \alpha<1, \tag{3}
$$
since their positions span at most $2s$. Here $\alpha$ is
the exponent defined in that estimate.

### Now count all the selected connections

For each of the $g$ selected connections use as position
twice the sum of the path distances to its endpoints.
These are strictly increasing integers of span at most
$4(H-1)$. If a positive difference is $D=2s$ then
$s\le m\le s+2$. By (2) and (3) the lower end of the
attained interval is at most $D+4$ and the upper end is
at least
$$
                      3D/2-O((D+1)^\alpha).
$$
Fix any sufficiently small $\eta>0$. For all sufficiently
large powers of two $R$ no difference can lie in
$$
                     [(2/3+\eta)R,\ (1-\eta)R].             \tag{4}
$$
Otherwise the interval contains $R$. The threshold depends
only on $\eta$, independently of the graph.

## A count at ratio three halves

Here is a self-contained integer estimate for (4). Set
$\theta=5/12$ and
$$
               \kappa=(2\cdot4^{-5/7}+7^{-5/7})^{7/12}<1 ,
$$
where $4^{-5/7}<0.372$ and $7^{-5/7}<0.250$ by taking
seventh powers.

**Lemma.** For sufficiently small fixed $\eta>0$, if a
nonempty finite set of integers avoids the differences
(4) for all powers of two above a fixed threshold, its
cardinality is at most $C(d+1)^\theta$ where $d$ is the
diameter. Here $C$ depends only on $\eta$ and the threshold.

Induct on $d$, using the trivial count at bounded diameters
and translating the endpoints to $0,d$. Take the largest
power of two $P$ with $(1-\eta)P<d$. For large $d$ the
rule (4) applies at $P/2,P,2P$. Write $d=P+t$.
Since $d\le(1-\eta)2P$, applying (4) to the endpoints gives
$$
                 -\eta P<t<(1/3+2\eta)P .
$$
Take left and right parts at distance at most $t+\eta P$
from $0,d$ respectively. The other points form a middle
part in
$$
                ((1/3-\eta)P+t,\ (2/3+\eta)P)
$$
by using (4) at $P$ on both distances to the endpoints.

Remove from each outer part the points at distance at
least $(1/3-2\eta)P$ from its respective endpoint. This
gives two discarded sets of diameter at most $5\eta P$.
For the remaining outer diameters $l,r$,
$$
                     d-r-l>(2/3+\eta)P
$$
since $r\le t+\eta P$ and $l<(1/3-2\eta)P$.
The innermost two points therefore give $l+r<t+\eta P$.

Every middle point $x$ has $x-l>(1/3-2\eta)P$ and the
same lower bound for $d-r-x$. From the middle remove all
points where either distance is at most $(1/3+\eta/2)P$,
giving two more discarded sets of diameter at most
$3\eta P$ each. For the remaining middle points both
distances must exceed $(1-\eta)P/2$ by (4) at $P/2$.
Writing $b$ for the remaining middle diameter, zero if
empty, we have
$$
                 l+r+b\le t+\eta P,
                 \qquad b\le(1/3+2\eta)P-t .
$$
Multiplying the first by four and the second by three
gives
$$
                   4l+4r+7b\le d+10\eta P .
$$

All parts have diameter smaller than $d$. Apply the
induction hypothesis to the three retained and four
discarded parts, ignoring empty parts. By Hölder with
exponents $1/\theta$ and $1/(1-\theta)$,
$$
 (l+1)^\theta+(r+1)^\theta+(b+1)^\theta
       \le \kappa (d+10\eta P+15)^\theta.
$$
Add $4(5\eta P+1)^\theta$ for the discarded parts.
After division by $(d+1)^\theta$ the resulting upper
bound has limit superior at most
$$
  \kappa\left(1+\frac{10\eta}{1-\eta}\right)^\theta+
         4\left(\frac{5\eta}{1-\eta}\right)^\theta .
$$
Choose $\eta$ sufficiently small that this is less than
one. Large diameters then satisfy the induction step.
Increasing $C$ for the bounded cases proves the lemma.

## Consequence

The integer lemma gives $g=O(H^{5/12})$. Equation (1)
forces $H=O(w^{12/7})$. Since $w\le7f$ and $k\le f$,
$$
        h\le k+wH/2=O(f^{19/7}).
$$
The theorem follows from $n=3h+f$. Its assumptions do
not include the presence of any triangles in the original
graph. Its strength comes from near saturation of the
high-vertex count, so the cubic case still requires a
different idea.
