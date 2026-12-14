# Comparing both ends in the spacing obstruction

Let $\lambda$ be the unique real root greater than one of
$$
                     \lambda^4=2\lambda+1.
$$
Put $\alpha=\log_2\lambda$ and $\beta=1/(1-\alpha)$. Then
$1.395<\lambda<1.396$ by substitution and monotonicity.

**Density theorem.** For the [ordinary or one-deficit minimum](../../boundary034/surgery/README.md)
let $h$ count the vertices of degree at least four among the
$n$ vertices. Write $f=n-3h$. Then
$$
        n\le 4f+\frac{21}{2}f(43008 f)^\beta,
        \qquad n-3h=\Omega(n^\delta),
        \qquad \delta=\frac{1-\alpha}{2-\alpha}>0.341.
$$
In particular $n-3h$ grows at least as a constant times the
cube root of $n$. The exponent improves on the
[Fibonacci estimate](../../boundary034/README.md). This written
proof uses the same pair of increasing paths as before. It
takes advantage of **all** differences of the connection
positions, including differences between the inner ends of
two separated sets of positions. There is no upper degree
bound or additional girth hypothesis.

Here the ordinary minimum has minimum degree at least three.
The one-deficit minimum instead allows total positive deficit
from degree three at most one. In either case minimize order
and then number of edges among nonempty finite simple graphs
with no simple cycle of power-of-two length at least four.

## The integer estimate

Let $S$ be a finite set of integers. Suppose no positive difference
of two members lies in
$$
                           [3R/4,\ R-6]                       \tag{1}
$$
for any power of two $R\ge4$.

**Lemma.** For any power of two $Q\ge1$, if $S$ has diameter
at most $Q+64$, then
$$
                         |S|\le512 Q^\alpha-400.             \tag{2}
$$

The empty set is immediate. We use induction on $Q$.
For $Q\le 2^{14}$ the count $Q+65$
suffices, by checking the endpoints 1 and $2^{14}$ and using
concavity. For larger $Q$, put $P=Q/2$. A set of diameter
at most $Q/2^j+64$ will be said to have index $j$ in this
step, so it can use (2) at that smaller scale. The following
lists of indices suffice for the proof. For every list
$\sum_j\lambda^{-j}\le1$, counting repetitions.

| Indices | Bound on the sum |
|---|---:|
| $3,3,4$ | $1$ |
| $2,4,5$ | $0.968$ |
| $2,3$ | $0.89$ |
| $4,4,5,5$ | $0.907$ |
| $5,5,5,5,5$ | $0.947$ |
| $4,4,5,6,6$ | $0.989$ |

The first row uses $\lambda^4=2\lambda+1$. In every other
row substitution of $279/200<\lambda$ gives the stated upper
bound, rounded up. The constant 400 allows us to discard up
to 400 integers in splitting into two or more sets. Indeed the
sum of the leading terms in (2) is at most $512Q^\alpha$,
while at least two copies of 400 are subtracted.

### Initial separation

We may trim one end of a set to reduce its diameter from
at most $q+64$ to strictly below $q-6$ at cost at most
71 integers, by discarding the last 71 possible integer
positions if necessary. In the same way a diameter at most
$q+6$ costs at most 13 to reduce below $q-6$. In both cases
(1) with $R=q$ then forces diameter strictly below $3q/4$
when $q$ is a power of two in the range used here. The
trimming will always preserve the specified opposite end.

Apply the first trim at $q=Q$. Translate the remaining set so
its endpoints are $0,d$. If $d\le P+64$, use (2) at $P$,
which absorbs the 71 discarded integers since
$512(\lambda-1)P^\alpha>71$. Henceforth
$$
                 d=P+t,\qquad 64<t<P/2.
$$
Split the set as follows.

* The left set consists of the positions at distance at most
  $t+6$ from 0.
* The right set consists of those at distance at most $t+6$
  from $d$.
* The remaining middle set lies strictly between $d-3P/4$
  and $3P/4$.

Indeed the first two sets are disjoint, and the middle
positions have both distances less than $P-6$. Apply (1).
Thus the left and right diameters are at most $P/2+6$ and
the middle diameter is at most $P/2-t$. As $t>64$, (1)
at $R=P/2$ puts the middle diameter strictly below $3P/8$.

Trim each outer set at $q=P/2$, keeping the respective
endpoints $0,d$, at cost at most 13 each. Classify all three
sets by diameter. A large set has diameter greater than
$P/4+64$. Trim each remaining nonempty set at $q=P/4$ at
cost at most 71 each, still retaining 0 and $d$ in their
respective sets. Call these sets small. Hence every large
diameter is below $3P/8$, and every small diameter below
$3P/16$. In particular a large set has index 2 and a small
one index 3. The empty middle set can be treated as small.

Write $l,r$ for the left and right diameters, so $l,d-r$
are the innermost remaining positions of those sets. If the
middle is nonempty put $a,c$ for its endpoints in increasing
order and $b=c-a$. Then
$$
                 d-3P/4<a\le c<3P/4.                        \tag{3}
$$

### A large middle

If $b>P/4+64$ then both $a$ and $d-c$ are less than
$P/2-6$. By (1) both are less than $3P/8$. Thus (3) gives
$t<P/8$. Both $l,r$ are at most $P/8+6$. In particular
$d-r-l>3P/4$, so by (1)
$$
                            l+r<t+6.
$$
One outer set thus has diameter at most $P/16+64$. The
indices $2,4,5$ suffice.

### No large set

If one of the three diameters is at most $P/8+64$, or
the middle set is empty, use $3,3,4$. Otherwise all three
are greater than $P/8+64$ and below $3P/16$. We have
$t\ge l-6>P/8+58$. Hence $d-r-l>3P/4$ and again
$l+r<t+6$. Applying (3) gives
$$
     a-l>P/4+t-l>P/4+r-6>3P/8,
     \qquad a-l<3P/4-b-l<P/2-6.
$$
This contradicts (1) at $R=P/2$.

### Exactly one large outer set

Reflect so the left is large. With no middle set use $2,3$.
Otherwise $c-l<3P/4-l<P/2-6$, hence $c-l<3P/8$.
As $a>P/4+t$, this gives
$$
                      b<P/8+l-t.
$$
Also $d-r-l\ge P-r-6>3P/4$, so $l+r<t+6$. Therefore
$b+r<P/8+6$ and $2,4,5$ suffice.

### Two large outer sets

On the left use distance from 0, on the right distance from
$d$. On each discard positions at distance in
$[P/4-6,P/4+6]$, costing at most 13 per side. The remaining
positions on each side split into an outer part and an inner
part, according to the smaller and larger distances respectively.
Both parts are nonempty since $l,r>P/4+64$. Write their
diameters as $o_L,i_L,o_R,i_R$.

A left outer position $y$ has distance $d-r-y>3P/4$ from the
innermost right point, since $r\le t+6$. Hence $d-r-y>P-6$.
It follows that
$$
                  o_L\le t-r+6,\qquad o_R\le t-l+6.          \tag{4}
$$

If the middle is empty, take an inner position on the right
at distance $v$ from $d$. Then $l+v>P/2+6>t+6$.
Thus $d-v-l<P-6$ and (1) gives $v>t+P/4-l$. Consequently
$$
  o_L+i_R\le (t-r+6)+(r-t-P/4+l)=l-P/4+6\le P/8+6 .
$$
Likewise $o_R+i_L\le P/8+6$. Each pair can use $4,5$.

If there is a middle set, each left inner position $y$ has
$c-y<P/2-6$, hence $c-y<3P/8$. Using the reflected argument
on the right,
$$
            i_L\le l-c+3P/8,\qquad i_R\le r-d+a+3P/8.
$$
Adding these bounds to (4), with $b=c-a$, yields the key
joint constraint
$$
                \max(o_L,o_R)+i_L+i_R+b\le P/8+6.            \tag{5}
$$
Indeed using $o_L$ the sum is at most $l-P/4+6$, and using
$o_R$ it is at most $r-P/4+6$.

If every term of (5) is at most $P/16+64$, use five indices
5. Otherwise only one term exceeds $P/16+64$. Give this term
index 4. The other three sum to less than $P/16$ so they
can use $5,6,6$. The maximum in (5) accounts for two sets.
Duplicating the largest allowance suffices regardless of
which term exceeded the threshold, giving $4,4,5,6,6$.

The maximum trimming cost was
$71+2\cdot13+3\cdot71+2\cdot13=336<400$. This completes
the induction.

## Using all connection positions

For clarity, the following inputs are exactly the graph
reductions proved in [packet 034](../../boundary034/surgery/README.md).

* In the auxiliary graph of the high vertices, a pair of
  adjacent cubic intermediaries permits two independent
  scale choices as described there. On an assigned cycle
  with $m$ edges and $s$ double assignments every length
  from $2m-s$ through $3m-2s$ occurs as a **simple** cycle
  of the original graph. This interval has upper end at
  least $4/3$ times its lower end.
* Removing $k\le f$ vertices and the unassigned edges gives
  a sequence of pairs of $w\le7f$ labels. Its events are
  the remaining $h-k$ vertices. If $H$ denotes the maximum
  number of vertices in an increasing path, then
  $h-k\le wH/2$. This uses the paths formed by consecutive
  occurrences of each label.
* For $H\ge2$ an integral flow selects two disjoint
  increasing paths with $g$ connecting edges in order along
  both, satisfying $2g\ge(H-1)/(w-2)$ with $w\ge4$.
  The corresponding integer positions $z_i$ are distinct
  and have total span at most $4(H-1)$. The cycle formed
  with connections $i,j$ has lower lift length between
  $z_j-z_i$ and $z_j-z_i+6$. Hence (1) holds, since a
  difference in its forbidden range would put $R$ in this
  cycle's lift interval.

Take the least power of two $Q\ge4H$. Applying (2) without
thinning the positions gives
$$
           g\le512(8H)^\alpha<1536 H^\alpha
$$
since $\lambda^3<3$. Consequently
$H^{1-\alpha}\le6144w$, using $H-1\ge H/2$.
The resulting upper bound on $H$ also holds at $H\le1$.
Substitute into $h\le f+wH/2$ and $n=3h+f$ to obtain
the density theorem.

This strengthens the count at large orders. It still allows
$c n$ high vertices for any fixed $0\le c<1/3$, including
the cubic case. Neither the spacing estimate nor the paired
triangle argument supplies the requisite flexible paths in
every cubic graph.
