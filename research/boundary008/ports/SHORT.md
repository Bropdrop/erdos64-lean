# Short witnesses at a blocked terminal

Continue the [blocked construction](README.md). A mark is an edge
of an auxiliary matching lying on a given witness or joining two of
its vertices. Auxiliary edges must be outside triangles in $K$, with
endpoints disjoint from the endpoints of the preselection $R$.

For quotient length four there is a dichotomy. Either all initial
witnesses avoiding the blocked terminal can be marked **at once**,
or one of them is completely unmarkable and lies in a particular
induced seven-vertex subgraph. In the latter case a different
preselection and deletion removes that witness and still forces only
cycle witnesses. This works with arbitrary degrees above three.
It need not remove every other witness.

## Classifying the length-four case

Write $xuv$ for the terminal triangle. Take $u$ cubic with unique
exterior neighbor $p$. When $v$ is also cubic let $q$ be its exterior
neighbor. Otherwise put $q=v$. Write $c=|R|$, either two or one
respectively. Every witness for $R$ avoiding $x$ contains the path
$p,u,v$ and, when $c=2$, continues through $q$. Indeed it uses all
selected edges and $uv$ by the blocked construction. This fixed arc
has length $c+1$. If the quotient cycle has length four, the other
arc is a path $p,a,b,q$ of length three with interior disjoint from
the fixed arc and from $x$.

Consider first $c=1$. The poles $p,q$ have no common neighbor apart
from $u$, by exclusion of 4-cycles. Hence no vertex internal to the
three-edge paths can occur at the opposite position in another.
Distinct paths cannot agree at the same interior position either,
since differing at the other position then gives a 4-cycle. Thus all
these paths have disjoint interiors.

Choose the middle edge $ab$ on each path where this edge is available.
A triangle blocking it would have a third vertex $z$ off the path,
since using a pole would give another common neighbor. This gives a
four-edge path $p,a,z,b,q$. At most one original path can admit
this detour. Indeed if two did, the two resulting four-edge paths
would have disjoint interiors. A detour vertex cannot lie in another
path's interior. At that position it would share a pole neighbor
with $a$ or $b$, giving a second triangle on an edge of $azb$.
Nor can two detour vertices coincide, by 4-cycle exclusion using
$p$ and their first interior vertices. The two paths would now give
an 8-cycle. For the possible unique blocked path choose $bq$ instead.
The vertex $b$ is cubic, since it is adjacent to the high vertex $q$
and is not a terminal (it has three distinct neighbors).
So a triangle on $bq$ would repeat an edge of the triangle on $ab$.
These choices are a single allowed matching.

Now suppose $c=2$. A triangle on $ab$ with a third vertex outside
the three-edge path is impossible. That vertex cannot be on the
fixed arc or be $x$ by the degrees and adjacencies in $xuv$.
The length-four detour and the arc $p,u,x,v,q$ would make an 8-cycle.
A triangle on $ab$ therefore requires $aq$ or $bp$. Both are impossible
simultaneously by 4-cycle exclusion. When neither chord occurs in
any of the paths, all middle edges can again be chosen together.
Agreement at a common interior position gives a 4-cycle, and an
interior vertex used at opposite positions would give one of the
excluded chords.

In the remaining case exchange the ends if necessary so that $aq$
is present. The configuration is exactly
$$
  xuv\text{ a triangle},\qquad u-p-a,\qquad v-q,\qquad
  abq\text{ a triangle}.
$$
No further edge is possible. The vertices $x,u,v$ are saturated,
$pb$ was excluded, and $pq$ gives a 4-cycle through $u,v$.
This is the induced gadget $H_7$ from
[packet 004](../../boundary004/gadgets/interval_theorem.txt).
On this witness the only two vertices left free by $R$ are $a,b$,
and $ab$ is blocked. Hence even a single mark on this witness is
impossible with the original preselection. This is a conditional obstruction to a positive bound for this $R$.
We have not shown that this gadget occurs in a minimum failure.

## A new preselection in the seven-vertex case

There is a remedy without assuming the gadget has only three exits.
Use $Y=\{x,u,v,p,a,b,q\}$. The vertices $a,q$ have internal
degree three and $p,b$ have internal degree two. The other terminal
$y$ is outside $Y$. Indeed $p$ shares a neighbor with $x$,
and a path of length six in $Y$ joins $x$ to $b$, so $b=y$ would
give an 8-cycle through the deleted root. The other possibilities
are excluded by degree or by the terminal triangle condition.

Here are internal path lengths needed below. Strings give vertices
in order, with no final return. They can also be checked by the
[packet 004 enumerator](../../boundary004/gadgets/interval_certificate.py).

| Ends | Lengths | Paths |
| --- | --- | --- |
| $p,b$ | 2 through 6 | pab, paqb, puvqb, puxvqb, puxvqab |
| $x,p$ | 2 through 6 | xup, xvup, xvqap, xvqbap, xuvqbap |
| $x,b$ | 3 through 6 | xvqb, xvqab, xuvqab, xvupaqb |
| $p,a$ | 6 | puxvqba |

It follows that a path between $p,b$ with all its interior vertices
outside $Y$ has length at least seven. The same bound holds for $x,p$
and a bound of six for $x,b$. Indeed an exterior path of any shorter
length, apart from an already excluded direct edge, closes with one
of the indicated paths to an 8-cycle. The length-two $x,b$ case
also closes with the length-six path. These bounds hold even in $B$.
For $p,a$, an exterior path of length two would also give an 8-cycle.
In particular $pa$ is available for a matching.

A cubic $p$ or $b$ has a unique exterior edge, denoted $pp'$ or
$bb'$. Each is available. For $p$, a triangle could use neither $u$
by its degree nor $a$ by the last exclusion. For $b$ it would share
an edge with $abq$. The exterior endpoints when both exist are distinct,
and neither can equal $y$ by the bounds using $x,r,y$.

In each row below delete the indicated vertices from $K$ to obtain
$F$. The listed matching covers all degree-two vertices of $F$
except $y$, in separate edges. The labels high and cubic refer
to $K$.

| Condition | Delete | Select |
| --- | --- | --- |
| $q$ high | $x,u,v$ | $pp'$ if $p$ is cubic |
| $q$ cubic and $a$ high | $x,u,v,q$ | $pp',bb'$ |
| $q,a$ cubic and $p$ high | $x,u,v,q$ | $pa$, also $bb'$ if $b$ is cubic |

For the first row, $p,q$ each lose one degree. If neither became
deficient this graph would contradict minimality already, so the
preselection is nonempty. For the next two rows $p,a,b$ each lose
one degree. In the second row $p,b$ are both cubic because neither
can be high adjacent to $a$. In the third row $p$ still has degree
at least three, and the edge $pa$ covers the new deficiency at $a$.
All edges are available by the preceding arguments.

Finally suppose $q,a,p$ are cubic. If $b$ is cubic, delete all of $Y$.
The only possible new deficiencies are $p',b'$ dropping from degree
three to two. If $b$ is high retain it and delete $Y\setminus\{b\}$.
The only possible new deficiencies are $p'$ and $b$, the latter
having lost two degrees. No other vertex except $y$ can have degree
below three. Denote this intermediate graph by $F_0$.

In $F_0$ the two possible new deficiency sites are at distance at least
five from each other, and each is at distance at least three from $y$.
Indeed joining $p'$ to $b'$ in the first case and adding the two exterior
edges gives a $p,b$ path of length at least seven. In the second case
only $pp'$ has to be added. Distances to $y$ follow by adjoining
$x,r,y$ in $B$ and using the $x,p$ and $x,b$ bounds. Disconnected
pairs can be treated as being at infinite distance.

At each new degree-two vertex $z$ perform the following local step.

* If its two remaining neighbors are nonadjacent, choose one incident
  edge to a remaining neighbor. This edge is available in $K$ too.
  For $z=p'$ or $b'$ the deleted neighbor has no other edge out of
  $Y$. For a retained $z=b$ the deleted neighbors are $a,q$, both
  cubic with all neighbors in $Y$.
* Otherwise $z$ forms a triangle with the two remaining neighbors.
  Delete $z$ too. At each of its neighbors which was cubic in $F_0$,
  choose the unique edge leaving that triangle. These two neighbors
  have unchanged degree from $K$, as only the two possible deficiency
  sites lost edges in forming $F_0$. They are not terminals of $K$.
  At least one is cubic, by the high-degree edge exclusion. The
  selected exterior edges are available and disjoint exactly as in
  the blocked construction.

All endpoints chosen for $z$ are within distance two of $z$ in $F_0$.
Thus the two local steps are disjoint, avoid $y$, and leave each
new terminal covered on its own edge. If there were no new deficiencies
to repair, $F_0$ itself would have contradicted the minimum.

For the resulting induced graph $F$ in **all** cases, the selected
matching is nonempty and outside triangles of $K$. Every extension
by an admissible matching **within $F$** cannot decrease the number of matching edges
incident to deficient vertices, so contraction has deficit at most one.
The quotient has a dyadic cycle, giving a simple cycle witness
entirely within $F$. Even if further admissible edges outside $F$
are selected, they can neither be used by nor be chords of this
witness. The conclusion therefore holds for every admissible
extension in $K$. In particular the former unmarkable 6-cycle
is absent from this family of compulsory witnesses.

No claim is made that the replacement cannot encounter another
obstruction elsewhere, or that all longer witnesses can be marked together.

## Individual marks for longer witnesses

In fact the seven-vertex case is the **only** source of an individually
unmarkable initial witness in the blocked construction. In $K$ there
is no simple path of five consecutive edges each lying on a triangle.
To prove this, assign each such edge its unique triangle. A change
between consecutive triangles requires a common vertex of degree at
least four, since different triangles cannot share an edge. Two
successive changes would give two distinct high-degree vertices in
the intervening triangle. They would be adjacent, contrary to the
edge minimality of $B$. Each triangle supplies at most two consecutive
edges of a simple path. This proves the bound of four edges in total.

For a witness avoiding $x$ for the original $R$ alone, the other
$p,q$ arc has length $P-1$. After removing its two end vertices it
still has $P-3$ edges whose endpoints are free of $R$. When $P\ge8$
there are at least five such edges, so one is available. More
quantitatively, divide its $P-2$ internal vertices into consecutive
groups of six, setting aside any remainder. There is a matching
of at least $\lfloor(P-2)/6\rfloor$ available marks on this one
cycle, by choosing one edge in each group.

A general bound applies to **any** preselection of $k\ge1$ edges,
including the repairs above. An initial witness of length $P+s$
uses $s$ selected edges, and each unused selected edge has at most
one endpoint on the cycle by the chord condition. Thus at most $k+s$
vertices of the cycle are occupied, in at most $k$ consecutive runs.
The free vertices number at least $P-k$ and occupy at most $k$ runs
as well. Grouping the free vertices into sixes within each run leaves
at most $5k$ vertices ungrouped, so an individual matching of marks
has size at least
$$
 \max\{0,\lceil(P-6k)/6\rceil\}.
$$
In the absence of high vertices the blocked-edge run bound drops to
two. Groups of four then give the analogous bound with $4k$ and
denominator four. These are per-witness bounds. The different
matchings need not have a common matching realizing all their marks.

### Adaptive consequence without a common marking matching

Fix any nonempty preselection of $k$ edges forcing a cycle witness at
every admissible extension. With $m$ edges currently selected, take
**any** such witness and add any available edge on it with two free
ends, if there is one. Each step permanently eliminates the current
witness. In fact it eliminates its entire normalized count row. To
see this, index the coordinates by the individual edges of the
eventual matching. For a cycle $C$ divide its vector of edge indicators
by its gap $|C|-2^{\lfloor\log_2 |C|\rfloor}$. For a witness this
gap is positive and the sum on the currently selected coordinates is
one. Adding the cycle edge makes this sum strictly greater than one
for all later steps. Thus all encountered rows, including the one
at stopping, are distinct.

The process is finite since it grows a matching. For a stopped witness
with lower power $P$, necessarily $P\le 6m$ by the free-run argument.
For example, if the girth of $K$ is $g$, set
$P_* = \max(4,2^{\lfloor\log_2 g\rfloor})$. The resulting list has
at least $\max(1,\lceil P_*/6\rceil-k+1)$ distinct normalized rows.
The denominator can be replaced by four without high vertices. These
are rows for a matching built adaptively, without requiring a fixed
family of disjoint blocks to mark every initial witness at once.
They include the preselected edges as coordinates and are distinct
from a claim about positive residuals alone.
