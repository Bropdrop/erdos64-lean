# A polynomial gap in the number of high vertices

Let a dyadic cycle be a simple cycle of length $2^k$ for $k\ge2$.
Take a nonempty finite simple graph $G$ with no dyadic cycle,
of least order and then fewest edges, for either of the
following minima.

* Ordinary minimum, with minimum degree at least three.
* [One-deficit minimum](../../../docs/TERMINAL_SELECTION.md), with
  $\sum_v(3-\deg_G v)_+\le1$.

Write $n=|V(G)|$, let $h$ count the vertices of degree at least
four and put $f=n-3h$. Define
$$
 \varphi=\frac{1+\sqrt5}{2},\qquad
 \alpha=\log_2\varphi,\qquad
 \beta=\frac1{1-\alpha}.
$$

**Theorem.** For either minimum,
$$
 n\le 4f+\frac{21}2 f(560f)^\beta.
$$
In particular $n-3h=\Omega(n^\delta)$ with
$$
          \delta=\frac{1-\alpha}{2-\alpha}>0.234.
$$
No expansion hypothesis, maximum degree bound or girth lower
bound beyond the automatic exclusions is imposed. This is a
written proof. The constants are deliberately loose.

The count improves the fixed additive bound at sufficiently
large orders. The [finite bound](../../boundary006/density/README.md)
for the ordinary minimum remains useful at smaller orders.
The issue of a *constant proportion* improvement raised in
[Ducoffe and Dumitru, section 6](https://arxiv.org/abs/2609.28594v1)
remains open by this argument.

## The auxiliary graph and the triangle choices

We recall the ingredients from the
[layout argument](../../boundary005/general/README.md), which
records the work of Carr, Ducoffe and Dumitru, Bisch and Fang.
In particular the paired triangles and their cycle interval
are earlier results. We give the details also for the second
choice of minimum. The new step will be to bound the length
of an increasing path in a suitable ordering
by using that interval on a sequence of *different* cycles.

Call the $h$ vertices high and all others low. High vertices
are independent by edge deletion. A degree-two exception, if
present, has only cubic neighbors by vertex deletion. Every
cubic vertex has a low neighbor, since otherwise deleting it
would preserve the required condition. Let $l_i$ count low
vertices with $i$ high neighbors, so only $i=0,1,2$ occur.
The case $h=0$ is immediate. Assume $h>0$ below.

Make a graph $M$ on the high vertices. For each low vertex
with two high neighbors put one edge between them. A repeated
edge would give a four-cycle. Every cycle in $M$ lifts to a
simple cycle of twice its length in $G$, using the distinct
intervening low vertices. Thus every nonempty subgraph of $M$
has a vertex of degree at most two. Otherwise the subgraph
would violate the applicable order minimum.

Use the parameters
$$
     D=2h-|E(M)|,\qquad
     \epsilon=\sum_{\deg_G v\ge4}(\deg_G v-4).
$$
Counting incidences gives $4h+\epsilon=l_1+2l_2$, so
$$
                   l_1=2D+\epsilon,\qquad
                   f=D+l_0+\epsilon.                         \tag{1}
$$
In particular $D\ge1$ by peeling vertices of degree at most
two, including a last isolated vertex.

Suppose two of the $l_2$ vertices are adjacent. They are
cubic and have no further low neighbor. Deleting both must
make a high vertex deficient, even if the exceptional vertex
is present, since its deficit is unchanged. Hence they share
a high neighbor of degree four, called their center. The
other high neighbors are distinct by four-cycle exclusion.
A center cannot belong to two such pairs. Otherwise the four
other high neighbors are distinct by simplicity of $M$, and
deleting both pairs and the center preserves the degree requirement of the respective problem.

In $M$ assign the two edges of each pair to their center.
Every edge is assigned at most once and every center has two
assigned edges. The unpaired $l_2$ vertices have a neighbor
counted by $l_0$ or $l_1$. Thus the number $u$ of unassigned
edges is at most $3l_0+2l_1$. The number of noncenters is
$h-(l_2-u)/2=(D+u)/2$.

Consider a simple cycle of $m$ edges of $M$ all of whose
edges are assigned. Let $s$ count its vertices receiving both
incident cycle edges. Exactly $m-2s$ receive one. Its simple
lifts in $G$ attain every length in
$$
             [2m-s,\ 3m-2s].                                \tag{2}
$$
Indeed at a double use omit the center by using the edge
between the two low vertices, saving one. At a single use
detour through the otherwise unvisited low partner, gaining
one. Every such choice can be made independently since the
paired triangles are vertex-disjoint. This also explains why
an assigned edge can be used if its mate is outside the part
of $M$ being studied. The interval has width $m-s\ge m/2$
and contains no power of two by hypothesis.

## A word of pairs

Here is the combinatorial lemma we need. Consider a finite
sequence of unordered pairs of distinct labels from a set of
size $w\ge4$, allowing unused labels. Call its positions events.
Make a graph on the events by joining consecutive occurrences
of any one label, including across arbitrary intervening events
with other labels. Require this construction to have no repeated
edges. Assign every edge to exactly one of its endpoints. Assume
for each simple cycle that (2), with $s$ defined by this
assignment, contains no power of two at least four.

**Lemma.** The largest number $H$ of vertices on an increasing
path in the event graph satisfies
$$
                      H\le (80w)^\beta .
$$
The word has at most $wH/2$ events, by summing the occurrence
counts of the labels. The direction along the sequence need
have no relation to the endpoint assignment.

We can assume $H\ge2$. Fix a longest increasing path $A$.
The proof produces two disjoint increasing paths with many
edges connecting them at successively later positions. The
possible distances between those edges will restrict their
number.

### Windows covering the longest path

Direct edges forward. For each label add an edge from a common
source to its first occurrence and from its last occurrence
to a common sink. For an unused label add a direct edge from
source to sink. Parallel edges here are allowed at the source
and sink. Each label gives a directed path, called its wire.
Extend $A$ by one edge at either end to a source-to-sink path.
At its first event neither label has occurred before, and
at its last event neither occurs again, by maximality.

Take the first event $u$ of $A$ and let $v$ be the first later
event containing either of the two labels at $u$. If there is
no such event, $u$ is the last event of $A$ and we stop.
Otherwise take the interval from $u$ to $v$ inclusive as one
window and repeat from the first event of $A$ after it, if any.
These windows are disjoint. They cover all but at most one
event of $A$. Each covers $m_i=1$ or 2 such events, because
the successor on $A$ of its initial event cannot occur before
the final event of the window.

The edge $uv$ is present, and $v$ uses just one of the two
labels at $u$ since a repetition of the pair would give a
repeated edge. At the cut immediately after $v$, three distinct
wires have their crossing edge starting at $u$ or $v$.
Call such a crossing a hit. These are exactly the three labels
of the two events. The extended path $A$ hits at every window,
even when its next event after $u$ is strictly later than $v$.

### An integral pair with many common hits

We seek two directed source-to-sink paths disjoint on events.
Score one unit for each visit to a covered event of $A$, and
subtract $m_i$ for each path missing the indicated cut hit at
window $i$. This score is linear in the flow. Every path crosses
each cut exactly once, so the penalty counts flow on crossing
edges starting elsewhere. A window with at least one miss
contributes at most zero to the score. Call a window good when
both paths hit.

Send $(w-4)/(w-2)$ units along $A$ and $1/(w-2)$ on each of
the $w$ wires. The value is two. Each event belongs to two
wires. Thus capacity one on events is respected, with exact
saturation at every event of $A$. At each cut the missed flow
is $(w-3)/(w-2)$. This fractional flow has score
$$
             \frac{\sum_i m_i}{w-2}\ \ge\ \frac{H-1}{w-2}.
$$

Split each event into entrance and exit with capacity one
on the connecting edge. Give other edges capacity two. Use
the visit scores and crossing penalties above as edge costs.
There is an integer flow of value two with at least this
score. Indeed if some edge flows are fractional, their edges
contain an undirected cycle, since the net balance is integral
at each vertex. This includes a possible two-edge cycle on
parallel edges. Perturb around it in the direction of
nondecreasing score, stopping at the first new integral edge
value. Capacities are integral, so repetition removes all
fractions. The network is acyclic in the forward direction,
hence the result decomposes into two paths disjoint on events.

Write $g$ for the number of good windows. Each contributes
at most two, so
$$
                         2g\ge\frac{H-1}{w-2}.                \tag{3}
$$
In particular there is a good window. Drop the source and
sink and call the two increasing paths $P,Q$. At each good
window the edge $uv$ has one end on each of $P,Q$ since they
are disjoint and both hit. In the order of the good windows
these edges give connections $x_i y_i$, with $x_i$ on $P$,
$y_i$ on $Q$, increasing along both paths.

### A distance avoiding a fixed part of each dyadic scale

At each interior vertex $a$ of $P$ or $Q$ let $b(a)$ equal
one when both path edges are assigned to $a$, zero otherwise.
Set it to zero at the ends of each path. Give a forward path
edge starting at $a$ weight $2-b(a)$. Let $z_i$ be the sum of
the weights up to $x_i$ on $P$ and up to $y_i$ on $Q$, starting
at the respective first vertices. Thus
$$
        z_{i+1}-z_i\ge2,\qquad z_g-z_1\le4(H-1).
$$

For $i<j$ take the two connecting edges at $i,j$ and the
intervening path portions. They give a simple cycle of length
$m$, since the two paths are disjoint. Write $t$ for the
number of double assignments at vertices internal to those
portions, and $a$ for the number at the four connection ends.
Then $s=t+a$ in (2). For $D'=z_j-z_i$,
$$
 \begin{aligned}
 D'&=2(m-2)-t-b(x_i)-b(y_i),\\
 (2m-s)-D'&=4+b(x_i)+b(y_i)-a\in[0,6].
 \end{aligned}
$$
Also the upper end of (2) is at least $4/3$ times the lower
end since $2s\le m$. Consequently **no two** of these positions
can differ by an amount in
$$
                       [3R/4,\ R-6]                           \tag{4}
$$
for any power of two $R\ge4$. Such a difference would place
$R$ inside (2).

### Counting the positions

Keep every sixth position starting at the first, retaining
$q=\lceil g/6\rceil$. Each successive gap is at least 12.
Define
$$
           a_0=1,\qquad a_1=2,\qquad
           a_k=a_{k-1}+1+a_{k-2}\quad(k\ge2).
$$
Every $a_k$ consecutive gaps have sum greater than $8\cdot2^k-6$.
This holds at $k=0,1$ by the gap bound. At $k\ge2$ put
$R=8\cdot2^k$. The first $a_{k-1}$ gaps sum to more than
$R/2-6$, the last $a_{k-2}$ to more than $R/4-6$, and
the intervening gap is at least 12. The total exceeds $3R/4$,
so (4) forces it to exceed $R-6$.

Take $k=\lceil\log_2 H\rceil$. The total span is at most
$4(H-1)\le8\cdot2^k-6$, so $q\le a_k$. By the Fibonacci
recurrence for $a_k+1$,
$$
    a_k+1\le2\varphi^k\le 2\varphi H^\alpha,\qquad
    g\le6q\le12\varphi H^\alpha <20H^\alpha.
$$
Combining with (3) and $H-1\ge H/2$ yields
$H^{1-\alpha}\le80w$, proving the lemma.

The spacing step with $a_k=\operatorname{Fib}(k+3)-1$
is formalized separately as
[`Erdos64.dyadic_spacing`](../../../Erdos64/DyadicSpacing.lean).
The reduction of the graph to these integer positions is a
written argument.

## Applying the lemma to the whole minimum

Order $M$ by peeling vertices with at most two remaining
neighbors. Write $b(v)$ for the number of later neighbors
of $v$. Then $\sum_v(2-b(v))=D$. Direct all edges towards
the later end. Remove all vertices with more than two earlier
neighbors. Their number $k$ is at most $D+\epsilon$, since
$$
   (\deg_M(v)-b(v)-2)_+
     \le (\deg_G(v)-4)+(2-b(v)).
$$
This removes at most $4k+\epsilon$ edges. Delete all remaining
unassigned edges. The resulting ordered graph $M'$ has at most
two incoming and two outgoing edges at each vertex, and
$$
 |V(M')|=h-k,\qquad
 |E(M')|\ge 2h-D-4k-\epsilon-u.
$$
Every cycle in it obeys (2).

Represent $M'$ by one word. At each vertex keep two input
slots and two output slots, one for each incoming or outgoing
edge respectively, leaving unused slots blank. At each blank
input start a new label. Each incoming edge carries its label
from the earlier vertex. Use the two input labels as the event
and pass them in either bijection to the two output slots.
End a label at a blank output. No label is duplicated. Thus
an edge joins consecutive occurrences of one label, and every
two consecutive occurrences are connected by such an edge.
The no-repetition requirement follows from simplicity of $M'$.

The number of labels before padding to four if necessary is
$$
  2(h-k)-|E(M')|
  \le D+2k+\epsilon+u
  \le 7D+5\epsilon+3l_0
  \le 7f,
$$
by (1) and $u\le3l_0+2l_1$. Padding still leaves $w\le7f$.
The lemma gives
$$
             h-k\le\frac{7f}2(560f)^\beta.
$$
Since $k\le f$ and $n=3h+f$, this proves the theorem.

This forces a growing number of vertices beyond the density
threshold. When $h$ is small, including the cubic case, the
bound alone supplies no contradiction. It does not eliminate
the degree-two exception.
