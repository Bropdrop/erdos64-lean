# A short return and one adjustable arc suffice

A *stationary double ray* here means a random locally finite
connected simple graph $H$ with a distinguished sequence
$X=(x_i)_{i\in\mathbb Z}$ of distinct vertices adjacent in
succession. Its law is unchanged by moving the origin from
$x_0$ to $x_1$, keeping the order. An ear from $i$ to $j$
is a simple path from $x_i$ to $x_j$ with interior disjoint
from **all** of $X$. A single edge is allowed.

**Theorem.** Assume $H$ is almost surely 3-connected and
contains no simple cycle of length $2^a$ for $a\ge2$. Almost
surely there are constants $\gamma>0,L<\infty$, possibly
depending on the realization, such that
$$
  i\le0<j,\qquad j-i\ge L
     \quad\Longrightarrow\quad
  \text{every ear from }i\text{ to }j
             \text{ has length at least }\gamma(j-i).        \tag{1}
$$
In fact for some $\gamma'>0$ almost surely in each such
realization, for every fixed $\eta>0$ and all sufficiently
large $n$,
$$
 \operatorname{dist}_H(x_i,x_j)\ge \gamma'|j-i|
 \quad (-n\le i<j\le n,\quad j-i\ge\eta n).                   \tag{2}
$$
The second conclusion also follows directly from the absence
of zero speed proved below. Neither an invariant law for a
second ray nor a bound on the order of any layer is required.

We exclude zero speed by closing one adjustable arc with
a short return. Positive speed then gives (2) and (1).

## The small pieces on the path

Use the [piece lemma](../../boundary043/PIECE.md) at each
$x_i$, including the edge to $x_{i+1}$ in the piece. If $H$
is nonbipartite include an odd cycle. Any such piece is
finite. Use as ports its first and last vertices on $X$,
in the order of $X$. Replacing the entire segment between
them by any simple passage in the piece preserves simplicity
for a single change.

We use the pointwise ergodic theorem for the shift on the
law of the marked graph, in the version with conditional
expectations on the invariant sigma field. For any countable
list of indicator events, almost surely the frequencies in
$[0,n)$ and $[-n,0)$ both converge to their respective common
conditional probabilities. Thus for each such event of
limiting frequency $p$ its count in **every** subinterval
$I$ of $[-n,n]$ is $p|I|+o(n)$ uniformly, by subtracting
prefix counts. Indeed the maximal absolute error among
prefixes of length at most $n$ is $o(n)$ if the errors are
$o(k)$ at length $k$. No ergodicity is assumed.

Record as a countable type the finite piece, its ordered
ports, the offsets of the first and last visits from $i$,
and an upper bound $B$ for its order, the absolute offsets
and the size of the radius-$2b_0$ ball at $x_i$, where
$b_0$ is the order of the piece. Here $B$ can just be an
integer in the description of the event, with $b_0$ fixed
by the piece type. These existence events are measurable
by finite subgraph tests and countable tests for visits.
They cover almost every realization. Almost surely some
type has strictly positive conditional frequency, by
countable subadditivity. In the nonbipartite case require
the chosen type to contain an odd cycle, possible by the
same argument on that invariant event.

For this type fix four passages of lengths $p_1,p_2,p_3,p_4$
with $p_1+p_2-p_3-p_4=2$. Let $\ell$ be the original ray
distance between the ports. In two copies of the type we
can add
$$
                   C=p_3+p_4-2\ell\quad\text{or}\quad C+2
$$
to the original length. The integer $C$ need not be small
or positive. In a nonbipartite type reserve one additional
copy for two passages of opposite parity. Their corrections
to the original length have absolute value at most $2B$.

Within any interval of length at least $n/8$ in $[-n,n]$
there are at least $\alpha n$ such pieces, with disjoint
vertex sets and disjoint port intervals entirely inside
the interval, for some $\alpha>0$ and all large $n$.
Indeed omit the first and last $B$ positions, and greedily
choose centers at mutual index distance greater than $2B$
and mutual graph distance greater than $2b_0$. Each choice
eliminates at most $4B+1+B$ centers. The port intervals
are disjoint, the pieces are disjoint, and no chosen
passage meets $X$ outside its own interval.

## Zero speed supplies long exterior ears

Consider the shift-invariant event
$$
              \liminf_{n\to\infty}d(x_0,x_n)/n=0,             \tag{3}
$$
where $d$ denotes graph distance in $H$. The shift changes
the numerator by at most two. We show that this event has
probability zero. On (3) the same liminf holds at every
integer starting point.

Fix rational $\lambda>0$ and an integer $A>1$. Call the
cut at $i$ uncovered if no ear with endpoints $s\le i<t$,
span $t-s\ge A$ and length at most $\lambda(t-s)$ exists.
A path from $x_0$ to $x_n$ splits at successive visits
to $X$ into ears. Each ear of span $d'$ that crosses an
uncovered cut has length at least
$\min(\lambda,1/A)d'$. Since every intervening cut must
be crossed, the path costs at least $\min(\lambda,1/A)$
times the number of uncovered cuts in $[0,n)$. Hence on
(3) their conditional frequency is zero. By invariance of
(3), almost surely on this event the origin is covered,
simultaneously for all these countably many tests. We have
ears $Q$ with endpoints $x_a,x_b$, $a\le0<b$, of spans
$n=b-a\to\infty$ and lengths $o(n)$.

## Compressing just the final part

On (3), for every rational $\epsilon>0$ we have the
following property for all large $n$. For any
$-n\le u<v\le n$ we can get from $x_u$ to $x_v$ by a
walk of length at most $\epsilon n$, meeting $X$ only
at indices at least $u-A_0$, for a fixed finite $A_0$
depending on the realization and $\epsilon$.

Indeed put $\delta=\min(1/4,\epsilon/8)$. At index $i$
test whether for some $1\le h\le A_0$ a path of length
at most $\delta h$ reaches $x_{i+h}$ from $x_i$, visiting
$X$ only between indices $i-A_0$ and $i+A_0$.
As $A_0$ increases these events increase to an event
of probability one conditional on (3), since any one
short path has only finitely many visits to the ray.
Almost surely there choose $A_0$ with conditional failure
frequency less than $\delta$. Starting at $u$, whenever
at least $A_0$ steps remain use a successful path if
possible, advancing the current index by $h$. On failure
advance one along $X$. Finish the last fewer than $A_0$
steps on $X$. The cost is at most
$\delta(v-u)+2\delta n+o(n)+A_0\le\epsilon n$.
The selected starting indices strictly increase. The
interiors of these short paths need not be disjoint.

## Hitting a power on the untouched part

Fix a realization on (3) satisfying the preceding almost
sure conclusions. For a long ear $Q$ as above choose the
largest power $P\le3n/4$, so $3n/8<P\le3n/4$. Fix a
positive rational $\beta$ so small that
$$
           4\beta<\alpha,\qquad (|C|+2)\beta<1/32 .
$$
Put $k=\lfloor\beta n\rfloor$, $s=P-(C+1)k$.
In particular $n/4<s<7n/8$. Keep the initial arc of
$X$ from $x_a$ to $x_{a+s}$.

Use the compression property with $\epsilon<\beta/10$,
starting at $u=a+s+A_0+1$ and ending at $b$. Reach $x_u$
first by the $A_0+1$ forward ray edges from $x_{a+s}$.
Then follow the walk and finally $Q$ backwards to $x_a$.
No internal vertex of this walk from $x_{a+s}$ to $x_a$
belongs to the kept arc. Erase loops to get a simple
return of length $R\le A_0+1+\epsilon n+o(n)<k/2$.
In particular, even if the compressed walk meets $Q$,
we still have the required disjoint return.

Choose the disjoint pieces in a subinterval of the kept
arc of length at least $n/8$ away from its endpoints.
Drop any touching the return. At most $R+1$ pieces are lost.
Use $2k$ others in pairs, and one more for parity if needed.
Because the passages avoid the rest of $X$ and the return,
**every** assignment gives a simple cycle. Its possible
lengths include
$$
         s+R+Ck+e+2t=P-k+R+e+2t,\qquad 0\le t\le k,
$$
where $e=0$ for bipartite $H$, and otherwise $|e|\le2B$
is fixed to make the base even. In the bipartite case
the base is already even. For large $k$ the list contains
$P$. This contradiction excludes (3).

## Positive speed and arbitrary intervals

For completeness, apply Kingman's subadditive ergodic
theorem to $d(x_i,x_j)$, bounded between zero and $j-i$
for $i<j$. It gives an invariant almost sure limit
$v=\lim d(x_0,x_n)/n>0$ by the preceding proof. The
backward limit is the same. The conditional expectations
of both normalized distances agree at each $n$ by shift
invariance, so their invariant limits agree by bounded
convergence.

Positions $u$ satisfying
$d(x_u,x_{u+h})\ge(v/2)h$ for every $h\ge A$ have
conditional frequency tending to one as $A\to\infty$.
For any $\eta>0$ choose a positive rational
$\tau<\min(1/4,v\eta/32)$. Choose $A$ making the bad
frequency less than $\tau$. For all large $n$, every
$i<j$ in $[-n,n]$ with $j-i\ge\eta n$ has a good
$u\in[i,i+4\tau n]$, since in the full interval only
$2\tau n+o(n)$ positions are bad. Hence
$$
 d(x_i,x_j)\ge (v/2)(j-u)-(u-i)
                  \ge(v/4)(j-i).
$$
This proves (2) with $\gamma'=v/4$ and gives (1) by
taking $n=j-i$. All probability arguments use only the
classical pointwise and subadditive ergodic theorems.
