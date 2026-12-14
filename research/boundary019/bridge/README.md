# Bridges outside a triangle

Work in the [one-deficit minimum](../../boundary018/README.md) $G$.
Suppose $C$ is a triangle with all three vertices cubic and the
exterior $H=G-C$ has no ambient degree-two exception. Every vertex
of $G$ then has degree at least three. There is no upper degree
bound away from $C$. Write $x,y,z$ for the exterior contacts and
$a,b,c$ for their respective neighbors on $C$. All paths and
cycles below are simple, and a dyadic length is a power of two at
least four.

**Bridge test.** Let $uv$ be any bridge of $H$. Up to relabeling,
the two sides $A,B$ of its deletion contain $x,u$ and $y,z,v$,
respectively. In $B$ let $T$ be the union of the lengths of paths
from $v$ to $y$ or $z$, allowing the trivial path when appropriate.
Then
$$
                  \{0,2\}\not\subseteq T,
          \qquad \{1,3\}\not\subseteq T .
$$
In particular, if a contact $y$ separates the other two in $H$
and has degree two there, **neither of the resulting arms can have
adjacent poles**. In the cubic case these arms must each contain
at least 26 vertices. Their length spectra obey the simultaneous
restrictions below.

## A replacement at a cut of size two

We use the seven-vertex graph of García and the
[earlier replacement argument](../../boundary007/rooted/README.md#replacing-an-entire-side-by-a-smaller-gadget).
The minimization here allows one degree deficit, and the two shores
start with no ambient deficits. We give the proof for these hypotheses.

In a two-edge cut of $G$ with shores $U,V$, the endpoints on each
shore are distinct. A single common endpoint on a nonsingleton
shore would be a cut vertex, and a singleton violates minimum degree.
On either shore the sum of the positive deficits from degree three
is at most two, hence exactly two by order minimality. Thus both
endpoints have degree two in the shore. Each shore has order at
least 25 by the [finite theorem](../../boundary017/cuts/README.md).
For the seven-vertex replacement, the weaker lower bound eight
has a short independent proof. Suppose the shore has order $m\le7$.
If some vertex has degree $d\ge4$ within the shore, its neighbors
induce at most a matching and each of the $r=m-d-1$ remaining
vertices touches at most one neighbor, by square exclusion.
Thus there are at most
$d+\lfloor d/2\rfloor+r+\binom r2$ edges. For $5\le m\le7$
and $4\le d<m$ this is less than $(3m-2)/2$. Otherwise the
degrees are two twos and the rest threes, so $m$ is even.
Only four and six need consideration. At four the five edges
would contain a square. At six each cubic vertex must have a
degree-two neighbor, since its three neighbors otherwise supply
six distinct second steps among five other vertices. These four
incidences exhaust the degree-two vertices, so the four cubic
vertices induce a 2-regular graph, also a square.

The port-to-port path lengths on either shore cannot contain all of
$[2,5]$ or all of $[3,6]$, using integer intervals. Indeed take
a 7-cycle $0,1,\ldots,6$ with chords $02,35$. Its only short
cycles contained in a single end triangle have length three.
Every other cycle uses the edge $23$ and the path $5,6,0$,
and chooses one or two edges inside each triangle, giving length
5 through 7. The degree-two vertices are $1,4,6$. Between 1
and 4 a path uses either $23$ or $0,6,5$, with independent
one- or two-edge paths in the triangles. Thus the exact path
spectrum is $[3,6]$.

Replace $U$ by this graph. For the proposed interval $[3,6]$
use two joining edges from 1 and 4 to the two ports of $V$.
For $[2,5]$ identify 1 with the first port and add just one
edge from 4 to the second. The latter vertex identification
creates no duplicate edges, since the graphs were disjoint and
the other ends of the new edge are distinct from the identification.
Both constructions leave only 6 of degree two. They are smaller
than $G$, hence have a dyadic cycle. It is not internal to either
part. With one identification a crossing cycle must use the new
edge and pass once through the common vertex, since otherwise it
would either stay on one side or revisit that vertex. With two
edges it must use both. The contribution outside $V$ is therefore
in $[4,7]$ or $[5,8]$ respectively. Subtracting the original
two cut edges gives precisely a length available in $U$ under the
proposed containment. Using such a path in $U$ and the unchanged
path in $V$ now gives a dyadic cycle in $G$, impossible.

## Applying the test to a bridge

The contacts are distinct by square exclusion. Each component of
$H$ needs at least two contacts, since $G$ has no cut vertex.
Thus $H$ is connected. Neither side of a bridge in $H$ can lack a
contact since that would also make the bridge a bridge of $G$.
This proves the asserted split. The two edges $ax,uv$ form a cut
in $G$, so in particular $u\ne x$. On the shore complementary
to $A$, paths from $a$ to $v$ have exactly the lengths
$$
                             T+\{2,3\}.
$$
Indeed leave the triangle via $by$ or $cz$, with either triangle
arc, and use the indicated path in $B$. Only two edges join $C$
to $B$ here, so a simple path between them crosses once. A 0 and
a 2 in $T$ would give $[2,5]$, while a 1 and a 3 give $[3,6]$.
The two-port replacement rules out both.

The same reasoning gives a test even when an interval is missing
a single value. For $i=2,3$ and $R=T+\{2,3\}$, let
$D_i=[i,i+3]\setminus R$. For **each** $i$ some $d\in D_i$
and some actual $x,u$ path length $s$ in $A$ satisfy
$$
                              s+d+2=2^k,\qquad k\ge2 .
$$
This follows by the corresponding replacement of the complementary
shore. If $d$ were in $R$ the cycle would lift. In contrast every
$s+t+4$ and $s+t+5$ with $t\in T$ is forbidden to be dyadic.

## A second range from fifteen vertices

The missing-value test also holds with $[i,i+3]$ replaced by
$[i,i+9]$ for $i=3,4,5$. This statement uses the shore size
bound from the finite theorem. Here are the relevant details of
the [fifteen-vertex gadget](../../boundary004/gadgets/interval_theorem.txt).
Use two copies of the seven-vertex graph. Join their vertices
numbered 1 by an edge, and their vertices numbered 4 by a path
through one fresh vertex. A cycle crossing between copies must
use both connections, so its length lies in $[9,15]$. The three
degree-two vertices are the two copies of 6 and the new vertex.
From 6 to either 1 or 4 within a copy the exact spectrum is
$[2,6]$. For instance to 1 the route through 0 gives 2 or 3
and the route through 5 and the edge $32$ gives 4 through 6.
Paths between the two copies of 6 cross exactly once. Using the
direct or subdivided connection gives $[5,13]$ or $[6,14]$.

Repeat the replacement with these two copies of 6 as ports.
Use $i-3$ joining edges and $5-i$ identifications. Even two
identifications create no duplicate edge since the new ports
are nonadjacent. In this last case a crossing cycle splits at
the two shared vertices into a path on each side. The contribution
outside the retained shore is $[i+2,i+11]$, proving the extended
test. For example, $T$ cannot contain all of $3,5,7,9,11$:
their sums with 2 or 3 cover $[5,14]$. No interpolation between
unrelated path lengths is used here.

## When a contact separates the two others

Suppose $y$ has degree two in $H$ and $H-y$ separates $x,z$.
Write $A,B$ now for the two components, with edges $uy,vy$
respectively. The poles are $x,u$ on $A$ and $z,v$ on $B$.
Both pairs are distinct by the two-edge cut argument. Write
$S_A,S_B$ for their simple path length sets.
For bridge $uy$ the previous set $T$ is
$\{0\}\cup(1+S_B)$. Thus $1\notin S_B$. Reversing the roles
gives $1\notin S_A$. If $G$ is cubic each shore has even
order by the degree sum, giving size at least 26 and
$|G|\ge56$. In a cubic exterior any contact which is a cut vertex
is of this form, since each component of its deletion must contain
one of the two remaining contacts to avoid a cut vertex of $G$.

For either arm $S$ write $S'$ for the opposite spectrum.

* Every $s+4,s+5$ for $s\in S$, and every $s+t+5,s+t+6$
  for $s\in S,t\in S'$ is nondyadic. For the first two close
  via the edge from the arm to $y$, edge $yb$, an arc of the
  triangle and the other contact edge. For the mixed lengths
  use both arms, the two edges to $y$, the two outer contact
  edges and one of the two arcs from $a$ to $c$. These are
  simple cycles because the arms are in separate components.
* Each of $S+1,S+2,S+3$ contains a dyadic length. Add an edge
  between the nonadjacent poles, join them through one fresh
  vertex, or join them to two different corners of a fresh
  triangle. These graphs have deficit at most one and smaller
  order, so the crossing cycles are forced. In the last case
  the alternatives are $S+3,S+4$, and $S+4$ is forbidden.
  In particular the scale in $S+3$ is at least eight.
* $S$ itself contains a dyadic length, **even if the poles have
  a common neighbor**. Identify them, suppressing any parallel
  edge. They were nonadjacent and have at most one common
  neighbor by square exclusion. Thus the new degree is at least
  three, and only the common neighbor can lose a degree. The
  forced cycle uses the merged vertex and must open to a path
  between opposite poles. Indeed if one could choose the same
  preimage for both traversed edges, the original arm would
  already contain the cycle.
* If $2\in S'$ then $S+6$ contains a dyadic length. Indeed
  $R=\{2,3\}\cup(S'+\{3,4\})$ contains $2,3,5,6$ but
  misses 4. Apply the one-missing-value test above.
* No scale in $S+3$ can occur in $S'+2$ or $S'+3$. Two
  equal powers would sum to a dyadic mixed length. The same
  argument excludes common scales in $S+6$ and $S'$.
  Consequently if both arms have poles at distance two, each
  arm has a dyadic path of length at least 16. Length 4 is
  excluded by $S+4$ and length 8 by $2\in S'$ and the mixed
  sum with offset 6.

These restrictions use simultaneous choices of paths only across
different arms. They do not exclude all bridges or prove the
conjecture.
