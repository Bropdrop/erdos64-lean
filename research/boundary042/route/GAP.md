# A gap in the axis contacts gives an exact two-edge difference

Let $H$ be connected with levels indexed by $\mathbb Z$, each
edge changing level by at most one. Write $X=(x_i)_{i\in\mathbb Z}$
for an axis, with $x_i$ at level $i$ and consecutive vertices
adjacent. Suppose that **after deleting any set of at most two
vertices, all surviving axis vertices belong to one component**.
There is no such assumption here for off-axis vertices.

Take three vertex-disjoint rails $X,A,B$, oriented from negative
to positive infinity in level. Put $i\in T$ when a simple path
from $x_i$ to $A$ or $B$ has interior off $X\cup A\cup B$.
This includes a single edge. We prove that a gap of at least
two between consecutive members of $T$ gives a finite central
operation with signed difference two. As in the
[switch construction](../../boundary041/corridor/SWITCH.md),
two ordinary operations before it and two after it suffice
to prescribe both outer occupied pairs of rails.

## The contact set under a stationary law

Suppose the original graph, its axis and three colored rails
have a joint law invariant under shifting the level index.
On the event that at most one of the three rails meets $X$,
discard that rail, or the first color if none meets $X$.
Take $A,B$ in color order among the other two and use $X$
as the new first rail. This event is shift invariant. If it
has positive probability, conditioning on it preserves
stationarity, as does the replacement, which commutes with
shifts. The intersection tests are measurable by checking
the countably many vertices.

Membership in $T$ has a finite path witness and commutes
with shifts. The set is nonempty in every realization under
consideration. In a path from the axis to $A$ end at the
first visit to $A$ or $B$ and start at the last preceding
visit to $X$. Thus $T$ is almost surely unbounded in both
directions. Indeed for any stationary subset of the integers
the probabilities that a given integer is its first member
are all equal and sum to at most one, so all vanish. The
same holds for a last member. Consequently if $T$ is not
the entire line, almost surely there is a gap as above.

## Shrinking a gap

For a component $C$ of $H-V(X)$, say that $i$ touches $C$
when $x_i$ has a neighbor there. Two distinct indices touching
$C$ admit a simple path between their axis vertices with
nonempty interior entirely in $C$. Call this an ear through
$C$. Also, $i\in T$ exactly when $i$ touches some component
meeting $A$ or $B$. For the forward implication use the
path defining $T$, including its last vertex. Conversely
take a path into that component and stop at the first visit
to either rail. In particular every component touched by
an index outside $T$ misses both rails.

Start with consecutive $s,t\in T$ with $t-s\ge2$. Maintain
an interval $[p,q]\subseteq[s,t]$, initially $[s,t]$, with
$p<q$ and the following certificates.

* Every index strictly between $p$ and $q$ lies outside $T$.
* Either $p\in T$ or $p$ has a forward ear to some $b>q$.
* Either $q\in T$ or $q$ has a backward ear to some $a<p$.
* If both ears are required they use distinct components
  of $H-V(X)$.

When $q-p\ge2$, delete $x_p,x_q$. Take a path from a
surviving interior axis vertex to an axis vertex outside
the interval. Stop at the first outside axis vertex $x_j$
and start at the last previous axis vertex $x_u$. Thus
$p<u<q$ and either $j<p$ or $j>q$. The resulting segment
has nonempty interior since $|j-u|\ge2$. It is an ear
through some component $C$ missing $A,B$, since $u\notin T$.

Suppose first $j<p$. Use $[p,u]$, keeping the left certificate
and the new backward ear from $u$. There is just one exception.
If the left certificate is a forward ear through this very
$C$, then $u$ and its far end $b>q$ both touch $C$. Use
$[u,q]$ instead, with a forward ear from $u$ to $b$ through
$C$, retaining the old right certificate. Any ear required
there uses a different component by the old invariant.
For $j>q$ use $[u,q]$ with the new forward ear, unless the
right certificate uses $C$. In that event use $[p,u]$ with
a backward ear from $u$ through $C$ to the old $a<p$.

Each step decreases the positive length, preserves the
certificates and makes a nonmember of $T$ an endpoint.
There is at least one step. We end with $q=p+1$ and at most
one of $p,q$ in $T$.

## Four routes at the final edge

Use two incoming paths $L_p,L_q$ ending at $x_p,x_q$
and two outgoing paths $R_p,R_q$ starting there, as follows.
These are alternatives, so only one incoming and one
outgoing path are used at a time.

* If $q\notin T$, let $L_p$ run along $X$ from $x_a$ to
  $x_p$ and let $L_q$ follow the backward ear in reverse
  from $x_a$ to $x_q$. If $q\in T$, let $L_p$ be the trivial
  path at $x_p$ and let $L_q$ come from a contact vertex
  of a side rail $D\in\{A,B\}$ to $x_q$ by a path as in
  the definition of $T$.
* If $p\notin T$, let $R_q$ run along $X$ from $x_q$ to
  $x_b$ and let $R_p$ follow the forward ear from $x_p$
  to $x_b$. If $p\in T$, let $R_q$ be trivial at $x_q$
  and let $R_p$ go from $x_p$ to a contact vertex on a
  side rail $D$ by the definition of $T$.

When neither endpoint belongs to $T$ take $D=A$ for
definiteness. Use the side rail other than $D$ straight
through in all choices. The other route has four options
in this order, with an indicated edge traversed only in
the first two.
$$
 \begin{array}{ll}
 L_p\, (x_p x_q)\, R_q, & L_q\, (x_q x_p)\, R_p,\\
 L_p\, R_p,             & L_q\, R_q .
 \end{array}
$$
Each route is simple. Any left axis segment stays at or
before $p$ and any right one at or after $q$. The two
ears when present have disjoint interiors in distinct
components missing both side rails. A contact path has
all its off-axis vertices, including its end on $D$, in
a component meeting $D$, so it cannot meet an ear away
from $X$. It touches $X$ only at the prescribed endpoint
and touches the side rails only at the chosen contact.
There is at most one contact path.

## Entry, exit and cancellation

Take finite rail sections extending past all these visits
in both directions. Extend each incoming choice backward
to the start of its rail section, and each outgoing choice
forward to the end of its section. On $X$ these extensions
stop before the internal route and resume after it. On $D$
there is at most one such extension, meeting the route
only at the contact. The straight companion rail is disjoint.
Hence the occupied input pair depends just on $L_p$ or
$L_q$, and the occupied output pair just on $R_p$ or $R_q$.

Use [ordered windows](../../boundary041/corridor/STATIONARY.md#finite-operations-with-protected-order)
for the central section and the ordinary operations. The
central witness uses only finitely many vertices, and
the two tail directions allow both protecting inequalities
by enlarging the window. Ordinary operations exist by
connectedness. Under the stationary law there are almost
surely protected ordinary windows arbitrarily far to both
sides. Indeed at each index some finite radius works, and
for each integer radius the set of such indices is stationary.
Apply the no-first-or-last argument for all radii and take
one working at zero. Thus one can choose two disjoint
ordinary windows before and two after the central window.

Choose the outer occupied pairs arbitrarily. The
[vacancy changes](../../boundary041/corridor/SWITCH.md#choosing-the-vacant-rail)
give a fixed prefix for each required input pair and a fixed
suffix for each required output pair, including the gaps.
The protected order makes the concatenations disjoint
simple paths. Their permutation between the two outer
pairs need not be prescribed. Including the prefixes and
suffixes, write $\ell_p,\ell_q$ for the incoming costs,
$d_p,d_q$ for the outgoing costs, and $c$ for the common
straight companion in the central section. The four total
linkage lengths are
$$
 c_1=c+\ell_p+1+d_q,\quad c_2=c+\ell_q+1+d_p,\quad
 c_3=c+\ell_p+d_p,\quad c_4=c+\ell_q+d_q .
$$
Thus $c_1+c_2-c_3-c_4=2$. In particular both outer pairs
may be fixed to $X,A$ for the
[stationary placement argument](../../boundary041/corridor/STATIONARY.md#a-single-repeated-pattern).
