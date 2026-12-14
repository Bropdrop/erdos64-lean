# Contacts when turns can occur repeatedly

These local results complement [the exact-cover obstruction](FACES.md).
Suppose $g=P+2=2h$ for a power of two $P\ge8$, with no simple
$2P$-cycle. Here a face means any shortest cycle. Two faces **touch
cleanly** when their intersection is a single edge with its endpoints.

## Simultaneous choices at one vertex

Suppose a vertex $v$ and its neighbors are cubic and every turn
there is covered by a face. One can choose three faces through $v$
using the three different turns, pairwise touching cleanly.
In particular they surround a simple cycle of length $3P$.

For each edge at $v$, put the two turns containing that edge at
one end in relation with the two at the other end, recording all
pairs occurring on faces. The two-by-two relation has no empty
row or column, so contains a perfect matching. Choose one such
matching for each edge, independently. For a turn at $v$, the
two matches specify a continuation at each end of the turn.
Both specifications occur together on a face. Indeed, at least
one coordinate is constant by the [forced continuation
rule](README.md), and the other desired value is attained.

Choose such a face for each turn. Two of the three faces sharing
an edge at $v$ use different turns at both its ends. They cannot
share another vertex. Otherwise one endpoint is at distance
strictly less than $h$ from that vertex in the first face. The
corresponding short arcs in both faces must coincide, by uniqueness
of shortest paths shorter than $h$ and the fact that a cycle of
length $2h$ at girth $2h$ is isometric. This contradicts the
different turns. Deleting the three edges at $v$ now leaves three
internally disjoint arcs of length $P$ forming the asserted cycle.

## Separation by one intervening edge

Suppose the graph is cubic. Let $B,D$ each touch $A$ cleanly,
and suppose their two contacts on $A$ are separated by exactly
one intervening edge $xp$, with $x$ on $B$ and $p$ on $D$.
Then $B,D$ are disjoint. This lemma does not require every turn
to be covered.

Suppose they share a vertex, hence an edge $T$ by cubicity.
Neither $x$ nor $p$ is on $T$, since $B,D$ meet $A$ only in
their disjoint contacts. From $x$ follow $B$ to the nearer end
of $T$, and from $p$ follow $D$ to the nearer end of $T$.
Each length is at most $h-1$. Joining with $T$ if needed gives
a walk from $x$ to $p$ of length at most $2h-1$ avoiding $xp$.
Girth forces equality, opposite chosen ends of $T$, and lengths
$h-1$ for the two paths. Thus the two ends of $T$ are at
distances $h-1$ and $h$ from $x$ on $B$ and in the opposite
order from $p$ on $D$.

The intersection consists of $T$ alone. In fact a shared edge
adjacent to $T$ at its end nearer $x$ would have to lead along
$B$ to a vertex at distance $h-2$ from $x$. That same vertex
would be at distance at most $h$ from $p$ in $D$, giving an
$xp$-avoiding walk of length at most $2h-2$. The other end is
symmetric. A further common vertex would force an adjacent common
edge by the short-arc argument above.

Write the contacts as $vx$ and $pq$. The long arc of $A$ from
$v$ to $q$ has length $g-3$. We produce a complementary path
of length $g-1$.

* If both length-$h$ arms to $T$ start with their contact
  edges, omit those initial edges and join the two remaining
  arms by $T$. The length is $(h-1)+1+(h-1)=g-1$.
* Otherwise by symmetry the length-$(h-1)$ arm from $x$ to
  the nearer endpoint $s$ of $T$ starts with $xv$. Go from
  $v$ to $s$ in $h-2$ steps. On $D$ the vertex $s$ is
  antipodal to $p$, so one of its two length-$h$ arcs to
  $p$ avoids $q$. Take this arc, then $pq$. The length is
  $(h-2)+h+1=g-1$.

Both constructions are simple because $B$ and $D$ meet only
in $T$, and the portion ending at $s$ in the second case uses
only that one endpoint of $T$. Their interiors avoid the long
arc of $A$ by clean contact. The resulting cycle has length
$2g-4=2P$, a contradiction.

## A theorem with no uniqueness assumption

**Theorem.** Let $G$ be a nonempty finite simple cubic bipartite
graph of girth $g=P+2$ with $P\ge8$ a power of two. If every
turn lies on a $g$-cycle, then $G$ contains a simple cycle of
length $2P$ or $4P$.

Assume otherwise. Call an edge of a face $A$ compatible on $A$
if there is another face touching $A$ cleanly there. In the
two-by-two relation this means the entry for $A$ has the
opposite entry present. The proof of clean contact above
establishes this equivalence. Incompatible edges on $A$ are
isolated. Indeed a missing opposite entry forces both other
entries by nonempty rows and columns. Thus **both** turns of
$A$ on an incompatible edge allow a different continuation
across that edge. Consecutive incompatible edges would violate
the forced continuation rule on their common turn.

Any two consecutive compatible edges of $A$ can be used to
complete a triple of pairwise cleanly touching faces with $A$.
At their common vertex choose the two matchings containing
the transitions of $A$, then any matching on the third edge,
and use the simultaneous choice proved above with $A$ itself
as one of the faces.

Some face has a pair of consecutive compatible edges, by
the triple at any vertex. In some orientation and numbering,
some face $A$ therefore has compatible edges at positions
$0,1,3$ in cyclic order, allowing either status at position
$2$. Otherwise any compatible pair at $0,1$ forces $-2,3$
incompatible. This makes $-1,2$ compatible since incompatibility
is isolated. But now the pair $1,2$ forces $-1$ incompatible.

### A directional restriction on the contact across a two-edge gap

Name the four successive edges of $A$ at positions $0,1,2,3$
as
$$
                         yv,\quad vx,\quad xp,\quad pq.
$$
Choose faces $C,B$ at positions $0,1$ making a clean triple
with $A$. Write $vz$ for the edge shared by $C,B$. Take **any**
face $D$ touching $A$ cleanly at $pq$. By the one-edge
separation lemma $D$ is disjoint from $B$. It must meet $C$.
Otherwise $D$ meets the outer $3P$-cycle of the triple only
in $pq$, and replacing this edge by the other arc of $D$
gives a simple $4P$-cycle.

The intersection of $C,D$ is a single edge. They share an edge
by cubicity. They cannot share a path of three edges. For a
common path of length $m=3$, the sum of the distances along $C$
from $v$ to its two ends is at most $g-m$, by using the
complementary arc containing $v$. The corresponding sum along
$D$ from $p$ is at most $g-m$ as well. Yet at each end the
two distances sum to at least $g-2$. They give a walk from $v$
to $p$ avoiding the interior and edges of $vxp$ because $x$
belongs to neither $C$ nor $D$. This contradicts $2(g-3)<2(g-2)$.
A shared turn would force three shared edges, so there is no
shared turn either. The short-arc argument rules out another
common vertex.

Write $T$ for the shared edge. On $D$ with $T$ removed, let
$a$ be the length of the arm from $p$ to $T$ avoiding $q$,
and $b$ the length of the arm via $q$. On $C$ define $c,d$
likewise from $v$, with $c$ going via $z$ and $d$ via $y$.
Thus
$$
                a+b=c+d=g-1.
$$
Write $\delta=0$ if arms $a,c$ end at the same endpoint of
$T$, and $\delta=1$ otherwise. Set $\alpha=a-h$ and
$\gamma=c-h$. The four routes from $p$ to $v$ using one arm
on each face, joining by $T$ as required, have lengths
$$
     a+c+\delta,\quad b+d+\delta,\quad
     a+d+1-\delta,\quad b+c+1-\delta.
$$
All are at least $g-2$ and even, by girth and bipartiteness.
Consequently
$$
 -2-\delta\le\alpha+\gamma\le\delta,\qquad
 |\alpha-\gamma|\le2-\delta,\qquad
 \alpha+\gamma\equiv\delta\pmod 2.
$$

The remaining arc of $A$ from $q$ to $y$ has length $g-4$.
We cannot join these endpoints by a complementary path of
length $g$, as that would give a simple $2P$-cycle. Three
available lengths are
$$
  (1+a)+(1+c)+\delta,\quad
  (1+a)+(d-1)+1-\delta,\quad
  (b-1)+(1+c)+1-\delta.
$$
Here the first alternative on $D$ uses $qp$ and arm $a$,
the other uses arm $b$ shortened by $qp$. On $C$ we do
the same with $yv$. These paths are simple and avoid the
interior of the remaining arc, since $C,D$ meet only in $T$
and touch $A$ cleanly. Excluding length $g$ gives
$$
      \alpha+\gamma\ne-2-\delta,
      \qquad |\alpha-\gamma|\ne\delta.
$$
If $\delta=1$, the difference is odd of absolute value at
most one, impossible. Thus $\delta=0$, the sum is zero and
the absolute difference is two.

The possibility $\alpha=1,\gamma=-1$ gives a different
$2P$-cycle. Use the $xz$ arc of $B$ avoiding $v$ of length
$g-2$, the portion of arm $c$ from $z$ to $T$ of length
$h-2$, then $T$, the portion of arm $b$ to $q$ of length
$h-3$, then $qp,px$. These pieces meet just at their
prescribed junctions by the contact rules for the triple
and $D$. The lengths sum to $2g-4$.

We have therefore proved the asymmetric requirement
$$
           \delta=0,\qquad a=h-1,\qquad c=h+1.
$$

### Reversing the two-edge gap

Since $b=h$ and $d=h-2$ end at the same endpoint of $T$,
the two arms $b,d$ and the path $vxp$ form another simple
$g$-cycle. It contains $xp,pq$ but leaves $q$ differently
from $A$, because $D$ touches $A$ cleanly. By the forced
continuation rule the turn $xp,pq$ cannot have two different
continuations at $x$. In particular $xp$ cannot be incompatible
on $A$.

Now all four edges are compatible. Keep the triple at positions
$0,1$ and **choose afresh** the face $D$ at $3$ as part of
a clean triple with $A$ at $3,2$. The directional restriction
applies to the original triple with this choice of $D$, and
also in reverse to the new triple with the original $C$ at
position $0$. The arm of $D$ from $p$ to $T$ avoiding $q$
would have length both $h-1$ and $h+1$. This contradiction
proves the theorem.

The proof uses bipartiteness only for the parity of the four
routes from $p$ to $v$. Without it the inequalities also permit
$\delta=1$ with $\alpha=\gamma\in\{-1,0\}$, or $\delta=0$
with $\{\alpha,\gamma\}=\{-1,0\}$. Thus reversing the gap
alone has not excluded the nonbipartite case. Even in bipartite
graphs the theorem need not apply when turns are missing.

## Local form without bipartiteness

**Theorem.** In any finite simple cubic graph of girth $g=P+2$
as above with no $2P$- or $4P$-cycle, fix a vertex $o$. If all
turns at all vertices at distance at most **three** from $o$
are covered by shortest cycles, then $o$ belongs to a simple
cycle of length **$g+1$**.

Start with a clean triple centered at $o$ and call the compatible
pair on one face $e_0,e_1$ in order. Consider $e_3$ on the same
face, or $e_{-2}$ in the other direction. If either is compatible
we have the pattern used in the proof, with $v=o$. Otherwise
$e_{-1}$ and $e_2$ are compatible, by isolation of incompatible
edges. Use the four successive edges
$e_2,e_1,e_0,e_{-1}$ in that order, with $x=o$. All tests of
incompatibility here concern edges with both endpoints within
distance three. The two triples needed in the argument are
centered at $v,p$, both within distance two, so all the
necessary matchings are available.

Suppose $o$ belongs to no $(g+1)$-cycle. In either direction
of the gap argument, the four routes in $C,D$ from $p$ to
$v$ have the same parity, since $a+b=c+d=g-1$ is odd.
Their lengths sum to $4g-2$. If odd, then the shortest is at
most $g-1$, hence exactly $g-1$ by the girth bound $g-2$.
The route is simple, and with $vxp$ would give a simple
$(g+1)$-cycle containing $o$. Thus the parity used in the
directional restriction is available, and the same contradictory
reversal proves the local theorem.

In particular if there is also no $(g+1)$-cycle, then at least
$n/22$ vertices have an uncovered turn. Their radius-three balls
cover the graph and have size at most $1+3+6+12=22$. More
generally, the number of vertices outside all $(g+1)$-cycles
is at most 22 times the number having an uncovered turn.
A cubic graph with missing turns or plentiful odd cycles need
not violate this bound. No conclusion about arbitrary minimum
counterexamples follows yet.
