# Excluding exits at a blocked terminal by replacement

Use the [one-exception minimum](../../../docs/TERMINAL_SELECTION.md)
in the two-terminal branch. Thus $B$ is a dyadic-free graph of
least order and then least edge count with total degree deficit from
three at most one. Its degree-two vertex $r$ has cubic neighbors
$x,y$. Degrees below are degrees in $B$. Call a vertex high if its
degree is at least four. Two high vertices cannot be adjacent, since
deleting their edge preserves eligibility. A power $P$ is at least
four. This is a written proof. It uses no outside finite graph census.

## The configuration and exclusions

Consider the specific induced $H_7$ that blocks an individual
length-four quotient witness in [packet 008](../../boundary008/ports/SHORT.md).
To avoid relying on the matching setup, the only hypotheses needed
here are the following incidences. The seven vertices
$$
 X=\{x,u,v,p,a,b,q\}
$$
induce the triangles $xuv$ and $abq$ and the remaining edges
$up,pa,vq$. Both $u,v$ are cubic. The terminal $y$ is outside $X$,
and its connection to $x$ goes through $r$. The four vertices
$p,a,b,q$ may have arbitrary external neighbors. In particular they
need not constitute a three-port gadget. When $p$ or $b$ is cubic,
denote its unique exterior neighbor by $p'$ or $b'$ respectively.

**Theorem.** In a minimum failure the following restrictions hold.

* If $a,q$ are cubic and $b$ is cubic, then $b'$ must also be cubic.
  This holds for every degree of $p$.
* If $a,q,p$ are cubic, $p'$ is high and $b$ has degree at least
  four, this configuration is impossible.
* If $q$ is high, $p$ must be cubic. Moreover $p',b'$ cannot both
  be high. Here $a,b$ are automatically cubic.
* If $a$ is high, $p,q,b$ are automatically cubic. If $p',b'$ are
  both high, $a$ has degree at most five.

These conclusions also apply when $y$ is blocked. In particular an
$H_7$ attached at $x$ with all its vertices cubic cannot use a
high-degree exterior neighbor at the opposite triangle port $b$.

The internal path lengths used in the proof are
$$
 xp: [2,6],\qquad xb:[3,6],\qquad xq:[2,6],\qquad pb:[2,6].
$$
Intervals here and below consist of **all integers** between the
bounds. The [explicit strings](../../boundary008/ports/SHORT.md)
give three of the four assertions. The $xq$ paths are
$xvq,xuvq,xupaq,xupabq$,
and $xvupabq$. Each interval is exact by order and distance.
In particular $p',b'$ when present are distinct from each other
and from $y$. A common exterior neighbor of $p,b$ gives an 8-cycle
using the length-six path, and an edge from either to $y$ gives an
8-cycle using the length-five path from $x$ and $x,r,y$.

## A two-contact insertion

The following replacement uses a second, fresh $H_7$, with terminals
named $x_0,p_0,b_0$ in the pattern above. Internally it has no dyadic
cycle, as it is a copy of the original induced graph. Connect it to a
retained graph at distinct vertices $s,t$. At each end either identify
the corresponding port $x_0,b_0$ with the contact or join it by one
edge. Record costs $i,j$ of zero or one respectively. The third port
$p_0$ remains a degree-two vertex. All non-port vertices are cubic.
The two used ports are not adjacent, so no edge is duplicated, even
when both operations are identifications.

The number of new vertices is $5+i+j$ and that of new edges is
$9+i+j$. The external contact gains degree two upon identification
or one upon joining. Any simple cycle using the inserted part and
the retained part traverses one simple path in each. Its contribution
from the insertion belongs to $[3+i+j,6+i+j]$, including the joining
edges. If these lengths all occur on old simple $s,t$ paths with
**interiors entirely deleted**, all such cycles transfer with unchanged
length. Disjointness of those interiors from the retained graph is
essential. An old path through a vertex still in the retained graph
could repeat that vertex in the lift.

## Proof by cases

First suppose $a,q,b$ cubic and $b'$ high. If $p$ is cubic, remove
$X$ and $r$. Only $y,p'$ can be deficient, since $b'$ loses just
one edge. Insert with contacts $p',y$ and costs $1,1$. Its interval
$[5,8]$ is contained in the old $[5,9]$ through $p',p$,
an internal $p,x$ path, and $x,r,y$. This saves one vertex.
If $p$ is high, retain $p$ and remove $(X\setminus\{p\})\cup\{r\}$.
It loses two edges and has degree at least two. Use contacts $p,y$
and costs $0,1$. The interval $[4,7]$ is contained in the old $[4,8]$.
Again one vertex is saved. Both cases give a smaller eligible graph.

Next suppose $a,q,p$ cubic with $p'$ high and $b$ high.
Keep $b$ and remove $(X\setminus\{b\})\cup\{r\}$.
The only potential deficits occur at $b$ and $y$. The insertion at
$b,y$ with costs $1,1$ contributes $[5,8]$, exactly the old interval
via $b,x$ and $x,r,y$. This time the vertex count stays the same.
However, all nine edges inside $X$ were removed as well as
$pp',xr,ry$. The insertion adds eleven edges. This contradicts
the edge tie-break.

If $q$ is high, then $a,b$ are cubic. Were $p$ also high,
deleting just $x,u,v,r$ would leave only $y$ deficient.
Suppose then that $p$ is cubic and both $p',b'$ are high.
If $q$ has degree four, let $q'$ be its only neighbor outside $X$.
This is a cubic vertex different from $p',b'$ by the high-degree
edge exclusion. It is not $y$, since $x,q$ have an internal path
of length five. Delete $X$ and $r$ and insert between $q',y$ with
costs $1,1$. The old interval is $[5,9]$ and the new one $[5,8]$,
saving one vertex. For $d(q)\ge5$, keep $q$ and delete
$(X\setminus\{q\})\cup\{r\}$. It loses three edges and retains
degree at least two. Inserting at $q,y$ with costs $0,1$ contributes
$[4,7]$ within the old $[4,8]$ and again saves one vertex.

Finally suppose $a$ is high. None of $p,q,b$ can be high.
If $p',b'$ are both high and $d(a)\ge6$, deleting
$(X\setminus\{a\})\cup\{r\}$ leaves $a$ with degree at least
three and only $y$ deficient. This finishes the exclusions.

## A compulsory path intersection when the opposite port is high

Assume $a,q$ cubic and $d(b)\ge5$. Then either $p$ is cubic and
$p'$ cubic, or $p$ has degree four. Indeed if $p$ were of degree
at least five, deleting $x,u,v,a,q,r$ would leave only $y$ deficient.
The high $p'$ case was excluded above.

Put $(s,i)=(p',1)$ in the first case and $(s,i)=(p,0)$ in the second.
Keep $s,b,y$, deleting $r$ and every vertex of $X$ except $b$ and
possibly $s=p$. Denote the remaining graph by $F$. Then **there
is a simple path in $F$ from $s$ to $y$ through $b$**. Writing
$L_1,L_2$ for its successive lengths to and from $b$, one has
$$
 L_1+L_2=P-7-i,\qquad
 L_1\ge7-i,\qquad L_2\ge4,\qquad P\ge32 .
$$
Thus the configuration is impossible, for instance, if $b$ cannot
lie on any simple path between those two exterior contacts.

To prove the claim, insert between $s,y$ with costs $i,1$. The vertex
count is unchanged, since we removed $6+i$ vertices. All nine internal
edges of $X$ were lost, together with $xr,ry$ and, for $i=1$, $pp'$.
The new edge count is smaller by one. The graph is eligible by
degree, since $b$ retained degree at least three. Thus a dyadic cycle
is forced. Its inserted contribution belongs to $[4+i,7+i]$.

Here is why it is important to test intersections before transferring
a cycle. Only the first **three** lengths in this interval can be
transferred unconditionally. The $x,p$ paths
$xup,xvup,xvqap,xuvqap$ of lengths two to five all avoid $b$.
But a length-six path uses all seven vertices. Thus the inserted
contribution must be exactly $7+i$ and the exterior path must use $b$.
Otherwise transfer would give a simple dyadic cycle in $B$.

Its first segment from $s$ to $b$ can be closed by all lengths
$[2+i,6+i]$ using $p,b$ paths in $X$ and the edge $p'p$ if needed.
If $i=1$, lengths one through five on the exterior segment therefore
give an 8-cycle. If $i=0$, lengths two through six do, and length one
is excluded by absence of $pb$. For the last segment from $b$ to $y$,
close via $b,x$ and $x,r,y$, using the $x,b$ paths $xvqb,xvqab,xuvqab$.
These avoid a retained $p$ and give lengths five through seven, so
$L_2\ge4$. Adding the inequalities gives $P\ge18$, hence $P\ge32$.
The exterior path has length at least $25-i$. In particular $F$ has
at least $26-i$ vertices, so this argument excludes the configuration
at orders $|V(B)|<32$ without a census.

## Two tests at a cubic seven-vertex patch

Finally suppose $X$ consists entirely of cubic vertices. The outside
graph $F=B-(X\cup\{r\})$ has contacts $p',b',y$, with $b'$ cubic
in $B$ by the theorem. There is the following alternative in $F$.

1. A $b',y$ path has length $P-5$ for some $P\ge16$.
2. There are **both** a $p',y$ path of length $P-4$ for some
   $P\ge16$ and a $b',y$ path of length $Q-4$ for some power
   $Q\ge8$.

When $p'$ is high, the first conclusion is compulsory. When the powers
in the second conclusion are equal, the two paths must meet somewhere
besides $y$. More generally this intersection is compulsory for every
such pair at the same scale.

The old internal contributions including the boundary connections are
$$
 p'b':[4,8],\qquad p'y:[5,9],\qquad b'y:[6,9].
$$
In particular any exterior path from $p'$ to $y$ has length at least
five and one from $b'$ to $y$ at least four, by exclusion of an
8-cycle. If $p'$ is high, insert only at $b',y$ with costs $1,1$.
This saves one vertex. Among its lengths $[5,8]$ a forced dyadic
cycle can use only five. This proves the first assertion for this case.

In general use a fresh $H_7$ with **all three** ports joined by
one edge each to the three contacts, in either of two orientations.
Again this saves one vertex and restores all degrees. A forced dyadic
cycle must cross the boundary exactly twice, since there are three
boundary edges and the crossing count is positive and even. The
long turn has lengths $[5,8]$ including the two joining edges,
and the two other turns have lengths $[4,8]$.

* Assign the long turn to $b',y$. Only a contribution of five at this
  turn or four at $p',y$ can escape transfer.
* Assign the long turn to $p',y$. Only a contribution of four or five
  at $b',y$ can escape transfer.

If no $b',y$ path of length $P-5$ occurs then each test forces
its respective four. The lower bounds on powers follow from the
exterior distances. At equal powers, paths meeting only at $y$
would concatenate to a simple $p',b'$ path of length $2P-8$ in $F$.
Using the old contribution eight would close it to a simple $2P$-cycle.

The minimum has been used against all smaller graphs of deficit
at most one, including irregular graphs. The arguments do not rule
out every placement of the seven-vertex patch, or force a forbidden
terminal path at every scale. They do not assume that every blocked
terminal belongs to such a patch.

## Two blocked terminals without assuming a seven-vertex patch

Suppose the four nonterminal triangle vertices around $x,y$ are cubic.
Let $a,b$ be their two outside neighbors on the $x$ side, and $c,d$
the two on the $y$ side. These contacts can have arbitrary degrees.
Assume the triangles are disjoint, with no edges directly joining them.
Let $F$ be the graph left by deleting both triangles and $r$.
The four contacts lie in $F$ and are distinct. Sharing a contact on
one side gives a 4-cycle. Sharing one across sides gives an 8-cycle,
by taking the longer route around each triangle and the two edges
through $r$. Within either pair the deleted part offers lengths
three and four with the outside edges included. Between the pairs
it offers six, seven and eight.

**Necessary paths and linkages.**

1. Some cross pair in $F$ has a path of length $P-5$ with $P\ge8$.
2. Group the contacts into two cross pairs in either way, for instance
   $ac,bd$. At least one of the following holds in $F$:
   * a path of length $P-2$ within one of the chosen cross pairs,
   * a path of length $P-4$ in one of the other two cross pairs,
   * two vertex-disjoint paths of total length $P-4$, each joining
     one contact of the first chosen pair to one of the second.

For the first assertion suppress $r$ by replacing $x,r,y$ with $xy$.
A forced dyadic cycle must use $xy$ and exactly one exit from each
triangle. It cannot use just one exit in total since the cycle must
return. In each triangle it has a choice of the short or long route.
The contribution including the exit edges is five, six or seven.
Only five can escape transfer.

For the second, insert three vertices $s,t,w$ in $F$ with edges
$as,cs,bt,dt,sw,wt$. This smaller graph has only the new exception
$w$. A dyadic cycle using $w$ has a four-edge connector, which can
transfer for $ab$ and $cd$. The two other possible endpoint pairs
give the second outcome. Without $w$ it uses one or both of the two
remaining two-edge connectors. Removing them gives the first or
third outcome, with disjointness following from simplicity.

In particular the exterior cannot have only even paths between the
two sides. If it has only odd paths across sides, then **both** choices
of cross pairing must satisfy the disjoint-path condition. It is then
impossible for the exterior to admit at most one pairing of the four
contacts by disjoint paths unless that pairing is $ab,cd$. In fact
either grouping forbids the grouping itself as its output pairing.
This last test is conditional on the exterior parity assumption and
does not exclude all blocked pairs.
