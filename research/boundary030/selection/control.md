# A limit on the global selection strategy

**Proposition (with a rational numerical certificate).** There are
arbitrarily large finite simple cubic graphs of girth ten with all
edges covered by one to three ten-cycles and a missing turn at
every vertex, having the following properties.

* The three-edge intersection graph $H$ is a perfect matching.
  All pieces are of type T. The graph on these pieces is simple
  and can have arbitrarily large girth.
* **Every** independent family of faces in $H$ has a 2-degenerate
  intersection graph. This allows both slot parities, as in the
  [new selection theorem](README.md).

Thus a proof that selects at most one ten-cycle of each pair
and seeks minimum degree three among the selected faces cannot
follow just from the stated coverage and contact conditions.
The examples themselves have simple dyadic cycles.

## Random marked pieces

Take $N$ labeled [theta pieces](../../boundary029/pieces/README.md)
for even $N$. Each has one central and six peripheral marks.
Pair all $7N$ marks uniformly subject to no two central marks
being paired. The resulting multigraph on the pieces has an
edge per pair and degree seven, counting a loop twice. We
will require girth greater than a prescribed fixed $g\ge20$,
counting loops and double edges as circuits of orders one
and two. Below we prove this event has probability bounded
away from zero as $N$ grows. In particular no such loop or
double edge then occurs.

For a pairing satisfying this girth condition, identify the
two marks of each pair along their edges, in either direction.
The [marked-piece argument](count.md#why-allowing-both-slot-parities-matters)
applies unchanged. The graph is simple cubic and has exactly
the two constituent ten-cycles per piece. Its contacts are
the centers with their two lateral edges, and isolated doubles
at peripheral-peripheral links. This proves the required coverage,
turn counts and description of $H$.

To see the dyadic conclusion, suppose otherwise. In the
[incidence graph](../../boundary029/README.md#proof) of faces and
contacts, contract each two-edge path from one constituent face
through the center to the other. Suppressing the remaining
degree-two contact vertices gives precisely the graph on the
pieces. A circuit projects to a nonempty closed trail since
the contracted paths are disjoint trees, and a suppressed
vertex is traversed on both its edges or neither. Thus no
incidence circuit of length at most $g$ exists. This contradicts
[the short balanced circuit bound](../../boundary029/long/README.md).

## Why large girth has positive limiting probability

Write $P(j)=(j-1)!!$ for the number of pairings of $j$ objects
when $j$ is even, including $P(0)=1$. The total number of allowed
pairings is
$$
       D_N=\frac{(6N)!}{(5N)!}P(5N)
$$
by choosing the peripheral partners of the labeled centers.
A prescribed set of $p$ center-peripheral pairs and $q$
peripheral-peripheral pairs on distinct marks occurs with
probability
$$
  \frac{(6N-p-2q)!}{(5N-2q)!}\frac{P(5N-2q)}{D_N}
  \sim 6^{-p-2q}5^q N^{-p-q}
$$
for fixed $p,q$, by cancellation of factorials.

Consider all possible short circuits, of length one through $g$,
with exact paired marks prescribed and without forbidden pairs.
Count each just once as a set of pairs. Each is an event that
all its prescribed pairs occur. The sum of their probabilities
has a finite limit $\lambda$. Indeed for each fixed type with $j$
vertices there are a fixed constant times $(N)_j$ choices,
where $(N)_j=N(N-1)\cdots(N-j+1)$, and $j$ pairs are prescribed.
There are only finitely many types. For each fixed $k$ the sum
of the joint probabilities over ordered tuples of $k$ distinct
such circuits tends to $\lambda^k$. For vertex-disjoint tuples
the asymptotic probabilities multiply by the displayed formula,
and requiring distinct vertices between different circuits
changes their labeling counts by factors tending to one. For
overlapping tuples discard incompatible prescriptions. The
union of the remaining prescribed pairs has more edges than
vertices, since some connected component has two distinct
circuits and every component has at least one. Each type thus
contributes $O(N^{-1})$ or less. Applying the two adjacent
inclusion-exclusion truncations for the probability of no
short circuit, then taking their orders to infinity, gives
the limit $\exp(-\lambda)>0$.

## Selecting a subfamily

Select $k$ distinct pieces and one constituent face on each.
Its four selected marks are the center and the three marks
on the chosen rail. In the high-girth case, the selected
faces have intersection degree at least three exactly when
at most one selected mark per chosen piece is paired outside
the set of selected marks. This includes the possibility of
an omitted piece. We will bound the probability of **any**
nonempty choice with this mark property in the random pairing,
even before imposing girth. This suffices for 2-degeneracy
because the same choices include all subfamilies.

### Small selections

If $1\le k\le10^{-8}N$, at least $j=\lceil 3k/2\rceil$
pairs lie entirely among the $4k$ selected marks. Any prescribed
$j$ such disjoint pairs occur with probability at most $N^{-j}$.
Indeed by the exact pairing formula, after fixing $p$ central
and $q$ other pairs the next central pair has probability
$1/(6N-p-2q)$ and the next peripheral pair has probability
$(5N-2q)/[(6N-p-2q)(6N-p-2q-1)]$. Both bounds hold throughout
this range. There are at most $2^{4k}(4k)^j$ choices of the
pairs, by choosing their endpoints and then pairing them.
The union bound over $\binom Nk2^k\le(6N/k)^k$ selections is
at most
$$
                   (768\sqrt{k/N})^k .
$$
Summing gives $o(1)$, since for fixed $k$ the term tends to
zero and the entire range is dominated by the geometric
sequence $0.0768^k$.

### Larger selections

Let $s=k/N$. Use variables normalized by $N$ throughout.

* $xN$ selected centers pair outside.
* $lN$ selected peripheral marks pair outside.
* $yN$ of the latter have an unselected center as partner.

Thus $x,l\ge0$, $x+l\le s$, $0\le y\le l$ and $y\le1-s$.
Use the abbreviations $A(t)=(Nt)!$ and
$B(t)=P(Nt)$, counting only integral parameters and even
pairing arguments. For each feasible quadruple $(s,x,l,y)$,
the count of choices with their pairings is
$$
\begin{aligned}
 &\frac{A(1)\,2^{Ns}3^{Nl}}
 {A(x)A(l)A(s-x-l)A(1-s)}
 \frac{A(l)}{A(y)A(l-y)}
 \frac{A(1-s)}{A(1-s-y)}
 \frac{A(6-3s)}{A(6-3s-x-l+y)}\\
 &\quad{}\cdot
 \frac{A(3s-l)B(2s+x-l)}{A(2s+x-l)}
 \frac{A(6-3s-x-l+y)B(5-2s-x-l+2y)}
      {A(5-2s-x-l+2y)} .
\end{aligned}
$$
The first factor partitions the pieces by the type of missing
mark, with two rail choices per selected piece and three choices
of the missing peripheral mark where applicable. The next three
factors assign the outside partners. Of the $lN$ peripheral marks
choose those paired to unselected centers, then assign distinct
centers to these and distinct unselected peripheral marks to
all other crossing marks. Finally, separately inside and outside
the selected marks, send each remaining center to a distinct
remaining peripheral mark and pair the residual peripheral marks.

Put $h(t)=t\log t$ with $h(0)=0$, using natural logarithms.
After dividing by $D_N$, Stirling's formula gives a logarithm of
$N R+O(\log N)$ uniformly over the parameters, where
$$
\begin{aligned}
 R={}& s\log2+l\log3-h(x)-h(y)-h(l-y)-h(s-x-l)\\
     &-h(1-s-y)+h(6-3s)+h(3s-l)-\tfrac12h(2s+x-l)\\
     &-\tfrac12h(5-2s-x-l+2y)-h(6)+\tfrac12 h(5).
\end{aligned}
$$
The uniform error follows by using the factorial estimate with
error $O(\log(N+1))$ for each factorial, including zero, and
$P(j)=j!/[2^{j/2}(j/2)!]$.

### Certificate for the rate

The [checker](control.py) proves $R/s<-1/100$ for
$10^{-8}\le s\le1$. Run
`python3 -B research/boundary030/selection/control.py`.
Write $a=x/s,b=l/s,c=y/s$, in the simplex
$a\ge0,\ 0\le c\le b,\ a+b\le1$. The normalized rate equals
$$
\begin{aligned}
 &\tfrac12(2-a-b)\log s+\log 2+b\log 3+Q(a,b,c)\\
 &+\frac1s\big[
 -h(1-s(1+c))+h(6-3s)
 -\tfrac12 h(5-s(2+a+b-2c))-h(6)+\tfrac12 h(5)\big],
\end{aligned}
$$
where
$$
 Q=-h(a)-h(c)-h(b-c)-h(1-a-b)+h(3-b)
       -\tfrac12 h(2+a-b).
$$
This $Q$ is concave. For the only convex summand,
the curvature $(db)^2/(3-b)$ is dominated by
$(dc)^2/c+(db-dc)^2/(b-c)$, since the latter is at least
$(db)^2/b$ by Cauchy-Schwarz. The other summands are concave.
This proves concavity in the interior and continuity gives
the boundary cases.

Each certificate row supplies an interval and a tangent point
$(u,v,w)$ in the simplex. Bound $\log s$ from above by its
value at the upper endpoint, using $2-a-b>0$. Bound $Q$ by
its tangent plane there in the simplex at $(u,v,w)$. In the
square brackets replace each negative multiple of $h$ by
its tangent at the argument obtained using the midpoint
of the interval and $(u,v,w)$. Replace $h(6-3s)$ by its
secant on the interval. All tangents have positive arguments.
For example, the tangent to $-h$ at $t$ evaluated at $z$ is
$-z\log t+t-z$. The resulting expression is affine in
$1/s,a,b,c$. Thus we can maximize over the two endpoints
and the four simplex vertices. Even vertices where a negative
entropy argument would have been infeasible are safe since
we evaluate only the affine extension of the upper bound.
The secant is exact at both endpoints.

The checker uses only rational arithmetic. For logarithms it
reduces to $1\le t\le2$ by powers of two, then takes 24 terms
of $2\sum_{j\ge0} w^{2j+1}/(2j+1)$ with $w=(t-1)/(t+1)$,
bounding the omitted part by $2w^{49}/[49(1-w^2)]$.
It rounds the bounds outwards before combining with coefficients
of either sign. All 200 tests over 25 intervals pass.
Since there are polynomially many quadruples and $s$ is bounded
below, the expected number of these larger selections tends to
zero. The probability of any nonempty selection with the mark
property therefore tends to zero. This proves the proposition
by intersecting the complementary event with the positive
limiting probability of the required girth.
