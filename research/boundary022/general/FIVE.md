# Two triples on one face

Assume that $G$ is finite simple cubic of girth $g=P+2=2h$
for a power of two $P\ge8$, with neither a $2P$- nor a
$4P$-cycle. Use the [contact lemmas](CONTACTS.md).
This result needs **no bipartiteness and no global covering
assumption**.

**Theorem.** Let $A$ be a shortest cycle with successive edges
$$
                        yv, vx, xp, pq, qr .
$$
It is impossible to have both a clean triple $A,C,B$ at $v$
and a clean triple $A,D,E$ at $q$. Here $C,B,D,E$ touch $A$
cleanly at the displayed edges $yv,vx,pq,qr$ respectively.
The status of $xp$ is arbitrary.

Consequently, if every turn is covered by shortest cycles, the
cyclic word indicating compatibility on **each** shortest cycle
avoids $00,11011,11111$. The first exclusion is the forced
continuation rule. Either other pattern would allow choosing
both triples independently by the simultaneous choice at a
vertex. In particular some transition is incompatible on every
shortest cycle, and every five consecutive positions include
such a transition. This concerns the actual family of all
shortest cycles, without asking for a choice covering turns
exactly once.

This also counts the incompatible edges. They are isolated,
and the intervening runs of ones have length at most four.
Two consecutive runs cannot both have length at least two
since this would give $11011$. Summing over consecutive pairs
of runs gives mean length at most $5/2$. Thus at least
$\lceil2g/7\rceil$ edges of each shortest cycle are incompatible.
Each forces both turns on its sides to be multiply covered,
giving at least $2\lceil2g/7\rceil$ distinct such turns
on that cycle.

## Two applications of the directional restriction

Write $vz,qw$ for the third edges at the triple centers. Thus
$B,C$ touch cleanly at $vz$ and $D,E$ at $qw$. By the
one-edge separation lemma $B$ and $D$ are disjoint.
The two-edge gap argument in [CONTACTS.md](CONTACTS.md) applies
first to $A,C,B,D$, then in reverse to $A,E,D,B$ with
$(y,v,x,p,q,z)$ there replaced by $(r,q,p,x,v,w)$.
In particular $C,D$ touch cleanly in an edge $T=st$ and
$E,B$ touch cleanly in an edge $U=ij$.

Recall the parameters $a$ from $p$ on $D$ avoiding $q$,
$c$ from $v$ on $C$ via $z$, and $\delta$ indicating whether
these two arms end at opposite ends of $T$. We have
$\alpha=a-h$, $\gamma=c-h$. Use the corresponding parameters
for the second application. Without the evenness assumption
we retain
$$
 -2-\delta<\alpha+\gamma\le\delta,\qquad
 |\alpha-\gamma|\le2-\delta,\qquad
 |\alpha-\gamma|\ne\delta,
$$
as well as the exclusion of $(1,-1)$ by the $xz$ arc of $B$
in the first application and its counterpart in the second.
The possibilities for each pair $(\alpha,\gamma)$ are
$$
          (-1,-1),\quad(-1,0),\quad(0,-1),\quad(0,0),
          \quad(-1,1).
$$
Here $\delta=1$ precisely when the coordinates are equal.
Call the last possibility type 5 and number the others in
the order shown. For types 1 through 4, $T$ contains the
antipode of $v$ on $C$ since $c$ and $g-1-c$ are $h,h-1$
in some order. The analogous statement holds for $U$ on $E$
with respect to $q$.

## The only possible extra intersection

We must control $C\cap E$. For any vertex $k$ in this
intersection, let $l$ be its distance on $C$ from the antipode
of $v$ and $m$ its distance on $E$ from the antipode of $q$.
Then
$$
                             l+m\le 3.
$$
Indeed the complementary distances $h-l,h-m$ give a walk
between $v,q$ avoiding the interior and edges of $vxpq$, so
their sum is at least $g-3$. Also $k$ cannot be on $T$ or
$U$, because $D,E$ meet only at $qw$, disjoint from $C$,
and $B,C$ meet only at $vz$, disjoint from $E$. Indeed $T$
is at distance at least $h-1>2$ from $p$ on $D$, whereas $w$
is at distance two. The same argument with $U,x,z$ applies on
$B$.

Suppose first that at least one type is not 5. By symmetry
assume $T$ contains the antipode of $v$. A common vertex
of $C,E$ gives a common edge by cubicity. A common turn
would force a common path of three edges, but on $C$ only
vertices of distances $1,2,3$ on either side of its antipode
are available. These two runs are separated since $h\ge5$.
Hence $C,E$ touch cleanly by the short-arc argument.

Their shared edge cannot have an endpoint at $l=1$. It
would be separated from $T$ along $C$ by one intervening
edge, making $E,D$ disjoint by the one-edge separation
lemma, contrary to their edge $qw$. Thus the shared edge
has endpoints at $l=2,3$. At $l=3$ we have $m=0$, so
the shared edge contains the antipode of $q$ on $E$.
The second type must be 5 since the shared edge avoids $U$.
But then the arms from $q$ to $U$ have lengths $h+1,h-2$,
so on $E$ the nearer end of $U$ to this antipode is just
one step away. This time the one-edge separation lemma on
$E$ makes $C,B$ disjoint, contrary to $vz$. We have proved
that $C,E$ are disjoint unless both types are 5.

If both types are 5, we will use only the arm of $C$ going
via $y$ and the arm of $E$ going via $r$. Each has length
$h-2$ and every vertex on the first has $l\ge2$, every
vertex on the second $m\ge2$. The two arms are therefore
disjoint. This handles even intersections consisting of
several edges in the unused portions.

## Explicit witnesses for every pair of types

Contract the following arcs to edges **with their lengths**.
On $A$ keep the five edges and give $ry$ length $2h-5$.
The edges $vz,qw,st,ij$ have length one. For the first
pair of parameters, let $s$ be the endpoint reached by the
arm through $z$. Put $(u,o)=(t,s)$ if $\delta=1$, and
$(s,t)$ otherwise. The four arcs are

| Arc | Length |
| --- | --- |
| $zs$ | $h+\gamma-1$ |
| $yt$ | $h-2-\gamma$ |
| $pu$ | $h+\alpha$ |
| $wo$ | $h-3-\alpha$ |

For example the last arm on $D$ starts at $p$ via $q,w$
so we subtract two from $g-1-a$. For the second pair replace
$(z,s,y,t,p,w)$ by $(w,i,r,j,x,z)$ and use $(j,i)$ or
$(i,j)$ for $(u,o)$ by the same rule. All lengths are positive.

In the table below rows correspond to the first type and
columns to the second. Each word lists the vertices of a
cycle, closing back to its first letter.

~~~
ijrqwsz       iwszvx         iwszvx         iwqptsz       iwszjrqptyvx
iwqpsz        ijzstw         iwtyvx         iwqpsz        iwtyrqpszvx
iwqpsz        iwtyvx         iwtyvx         iwqpsz        iwtyrqpszvx
ijrqwsz       iwszvx         iwszvx         ijrqwstyvz    iwszjrqptyvx
iwtyvxjrqpsz  iwqpszjryvx    iwqpszjryvx    iwtyvxjrqpsz  ijrqwtyvx
~~~

The contact analysis ensures every expansion is simple.
Indeed each prescribed pairwise intersection of faces is
one shared edge with its endpoints, already recorded in
the weighted graph, or is empty. The bottom-right word omits
$zs,wi$ as required to avoid the only possible extra contacts.
Direct addition gives length $4h-4=2P$ or $8h-8=4P$.
The [symbolic check](five.py) verifies the list of possible
types, positivity, edges, closure, distinct vertices and the
linear length expression for every word. Run from the root

~~~sh
python3 research/boundary022/general/five.py
~~~

This proves the theorem. These compatibility restrictions
alone leave possibilities, for example the cyclic word
$0101101011$ at girth ten. The word is a control for this
local test only. No graph realizing it is asserted.
