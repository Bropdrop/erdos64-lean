# Quartic poles and terminal distance levels

Use the [return reduction](../../boundary034/rotations/BRIDGE.md).
Thus $B$ is a dyadic-free one-deficit minimum. Inside it $H$ has
minimum order subject to having two degree-two vertices $x,y$,
all other degrees at least three and a return. The return is
a simple path from $x$ to $y$ meeting $H$ only at its ends,
using no edge of $H$. Fix one of length $t$. The graph
$J=H+xy$ is 3-vertex-connected and $H$ is nonbipartite.

Write $d$ for the terminal distance in $H$. Take any longest
simple terminal path $P=(v_0=x,\ldots,v_D=y)$ in $H$.
Use an integer $a\ge2$ bounding the index span of every bridge
of $P$, with the [usual convention](../../boundary035/path/EXCHANGE.md)
including chords. Set $F=12a^2$.

**Theorem.** No power of two $Q\ge6F$ can satisfy
$$
                  \frac87 Q+2F\ \le\ d,\qquad d+t\ \le\ 2Q-F .     \tag{1}
$$
More generally, the **first inequality alone** with $Q\ge6F$
forces $D\ge2Q+F$. Thus every integer in $[d+F,2Q]$ is a
simple terminal length by the interval theorem, and no power
of two can lie in $[d+t+F,2Q+t]$ for any actual return $t$.
This includes testing larger powers when the return is long.

There is no restriction on degrees, the number of interior
layers or how densely the separating pairs occur. The argument
uses the actual return and the two order minimalities.
It is a written proof.

## The form of every separating pair

The graph $H$ is 2-connected, since deleting a vertex in $J$
leaves a 2-connected graph in which deleting the edge $xy$
if still present preserves connectivity. A separating pair
$S=\{p,q\}$ of $H$ avoids $x,y$. Removing it leaves precisely
two components $X,Y$ containing $x,y$ respectively, since
restoring $xy$ connects the remainder. Both poles touch both
components.

Each pole has **at most two neighbors on each side**.
Indeed suppose $p$ has at least three neighbors in $X$.
Keep $X,p$ and also $q$ if it has at least two neighbors in
$X$, taking the induced subgraph of $H$. The total degree
deficit below three is at most two. The original terminal
$x$ costs one, retaining $p$ costs nothing, and $q$ costs
at most one either directly or at its unique neighbor when
omitted. This is a nonempty smaller graph than $B$. By order
minimality it has deficit exactly two and two distinct
degree-two vertices. A leaf would consume all the deficit and
deleting it would leave a nonempty graph of deficit at most
one. Thus the terminals are $x$ and either $q$ or its unique
neighbor in $X$. Use the original return, a path in $Y$
from $y$ to a neighbor of $q$, and the edge to $q$, extending
by the omitted incidence if necessary. This is a return for a
smaller eligible subgraph than $H$, a contradiction. Reverse
the sides and exchange poles as needed.

If the poles are adjacent, neither can have two neighbors on
one side. Otherwise retain that side and both poles. The pole
with two neighbors costs nothing thanks to the edge $pq$.
The other costs at most one, and the same return contradiction
applies. Thus adjacent poles are cubic. A pole of degree above
three is necessarily **quartic, split two and two with its
partner nonadjacent**.

There is also an order restriction. A separating pair with
a quartic pole cannot cross a disjoint separating pair, where
crossing means the second has one pole on each side of the
first. To see this write the second pair as $r\in X,s\in Y$,
with sides $X',Y'$ containing $x,y$. The first pair must split
across the second. If both belong to $X'$, the connected set
$Y'$ lies in $Y$ and cannot touch $r$, impossible. The other
case is symmetric. Say $p\in X',q\in Y'$. Then $X\cap Y'$
has all neighbors outside it in $\{q,r\}$ and contains neither
terminal. It must be empty by 3-connectivity of $J$.
Likewise $Y\cap X'$ is empty. Thus $p$ has only $s$ available
as a neighbor in $Y$ and $q$ only $r$ in $X$, as required.

Each quartic pole $p$ has at most two partners. In $H-p$
the partners are cut vertices separating $x,y$, appearing in
a fixed order on any simple $x$–$y$ path. Indeed removing each
such vertex puts every other partner on a specified side, fixing
the order. For any two partners $q,r$ in this order, the left
component at $q$ is contained in the left component at $r$.
It already contains two neighbors of $p$, so no vertex in
between can touch $p$. More precisely the intersection of the
right component at $q$ with the left component at $r$ has
boundary contained in $\{q,r\}$ even in $J$. It is empty by
3-connectivity. Thus $q,r$ are consecutive on the path and
adjacent in $H$. Three partners are impossible.

## A boost at any separating pair

Every separating pair meets $P$. If both poles are on $P$,
their index difference is at most $a$. Indeed at least one
pole has its two path neighbors on opposite sides unless
the poles are consecutive. A bypass of that pole jumping
strictly across its index exists by 2-connectivity, by taking
a path avoiding it and considering consecutive visits to $P$
as in [the segment proof](../../boundary035/path/SEPARATORS.md).
The jump is at most $a$. If the other pole were farther away,
the bypass would join opposite sides without either pole.
When just one pole lies on $P$, a bypass of that pole has
to use the other. Its bridge therefore has all attachments
within $a$ indices of the pole on $P$.

Take the **last** pole $p=v_k$ on $P$. For any power of two
$M\ge4$ we claim
$$
  \operatorname{dist}_H(x,p)\ge M+1
       \quad\Longrightarrow\quad
  \text{an $x$–$p$ path of length at least $2M-1$ in $X\cup S$}.   \tag{2}
$$
Keep $X$ and the poles with two neighbors in $X$. The deficit
is at most three, counting $x$ and one charge per pole. Use
$z=p$ if retained, otherwise its unique neighbor in $X$.
Then $z$ is distinct from and nonadjacent to $x$. Adding
$xz$ leaves deficit at most one. Indeed $x$ costs at least
one before addition, and either $z$ is deficient too or the
omitted $p$ cost nothing. In the latter case the deficit
before addition was at most two. A retained $p$ has degree
two here, since adjacent poles have only one neighbor apiece
in $X$.

By order minimality of $B$ a forced simple dyadic cycle uses
the added edge. Opening it gives a simple path of length
$R-1$ for some power $R\ge4$. Append $zp$ if $p$ was omitted.
The resulting length is $R-1$ or $R$, hence $R\ge 2M$ by
the distance assumption. This proves (2). The rest of $P$
after $p$ lies in $Y$, so the prefix can be replaced without
any collision. The reverse rule replaces the suffix starting
at the **first** pole of a pair.

Two replacements, first a prefix and then a suffix, can be
made together if their respective pairs have indices on $P$
at distance more than $2a$, the prefix index earlier. All
on-path poles of the second pair lie after those of the first,
on the first pair's right side. An off-path pole lies there
too, since its bridge has an attachment after the first pair
and cannot contain a pole of that pair by the span bound.
The reverse statement holds on the left. Thus the left
component of the first pair and the right component of the
second are disjoint. Indeed the former is connected to $x$
without meeting the second pair. The middle segment of $P$
between the last pole of the first and first pole of the
second lies, apart from its ends, on the unused side of each
replacement. This proves simplicity.

## Three intervals of distance levels

Suppose $Q\ge6F$ satisfies the first inequality in (1).
If $D\ge2Q+F$ then $D\ge24a^2$, so the
[interval theorem](../../boundary035/path/README.md)
gives the claimed interval. Closing with the specified return
gives simple cycles. In particular the second inequality of
(1) would give a $2Q$-cycle. It therefore suffices to rule out
$$
                         D<2Q+F.                              \tag{3}
$$

Write $f_i=\operatorname{dist}_H(x,v_i)$, so $f_0=0,f_D=d$,
and successive levels differ by at most one. Mark **every**
index of $P$ which is a pole of a separating pair in $H$.
Put $w=\min(d-Q,Q/2)$, so $w\ge Q/7+2F$ by (1) and $Q\ge6F$.
Consider three level intervals, disjoint except possibly
for endpoints,
$$
            [0,w],\qquad [Q/2,Q/2+w],\qquad [d-w,d] .
$$

In the first interval there are no marked levels in
$[F+a+1,w-a-1]$. Indeed from a marked $i$ there, take the
first pole $v_j$ of the corresponding pair. Then $|j-i|\le a$,
so $f_j\ge F+1$ and
$\operatorname{dist}_H(y,v_j)\ge d-f_j\ge Q+1$.
The suffix rule with $M=Q$ gives length at least
$F+1+2Q-1$ after keeping the original prefix, contradicting
(3). For the last interval the corresponding cleared levels
are $[d-w+a+1,d-F-a-1]$. There the last pole has distance
at least $Q+1$ from $x$ and the remaining suffix has length
at least $F+1$, so the prefix rule gives the same contradiction.

In the middle interval restrict attention to
$$
                 [Q/2+a+1,Q/2+w-a-1].
$$
Any two marked indices there differ by less than $F+2a+2$.
Otherwise, at the earlier mark the last pole has distance
at least $Q/2+1$ from $x$. At the later mark the first pole
has distance at least $Q/2+1$ from $y$, using $w\le d-Q$.
Make both replacements with $M=Q/2$. They have lengths at
least $Q-1$ each and the retained middle segment has length
at least $F+2$. This again violates (3). Hence the marked
**levels** there lie in a single interval of width at most
$F+2a+1$, by the unit step bound.

We now have at most four closed intervals of integer levels
free of all marks, counting width by differences of endpoints.
In the middle interval, if marks occur, keep only the levels
strictly below the least and strictly above the greatest
marked level in the restricted interval. Discard any empty
intervals. The total width retained is at least
$$
         2(w-F-2a-2)+(w-2a-2)-(F+2a+3)
                         =3w-3F-8a-9 .                      \tag{4}
$$

For each retained interval $[u,v]$ of positive width take the
segment on $P$ ending at the first occurrence of level $v$
and starting at the last occurrence of level $u$ before it.
All its levels are in $[u,v]$. These segments occur in order
with disjoint interiors. For its endpoint indices $l,r$ we
have
$$
                  v-u\le\operatorname{dist}_H(v_l,v_r)
                                 \le (r-l)/3+8a.
$$
For the upper bound use the
[segment argument](../../boundary035/path/SEPARATORS.md#a-segment-with-no-central-mark).
Here there is no on-path pole at all in $[l,r]$. In that
argument a separator of size at most two between the bands
would already have a pole on $P$ between the bands' outer
ends. This is excluded directly, so neither the degree test
nor the two-edge-cut test is needed.

Consequently each segment contributes at least $2(v-u)-24a$
to the excess of its length over the change in level.
All intervening segments have nonnegative excess. By (4),
$$
 D\ge d+6w-6F-112a-18\ge d+6w-12F\ge 2Q+2F ,
$$
where $112a+18\le6F$ since $a\ge2$. This contradicts (3).

The theorem leaves distances near a power, large bridge
spans relative to terminal distance, and long returns. The
quartic-pole restrictions alone give no order-independent
upper bound on the number of separating pairs.

## Uniform width even near a power

In fact
$$
                          D\ge 4d/3-20a-4 .
$$
Take $R\le d<2R$ with $R$ a power of two and write
$p=d-R,\ c=D-d$. We can assume $R\ge8$ since otherwise
the inequality is immediate. For $M=R$ or $R/2$, consider
the two reflected level intervals
$$
                    [D-2M,d-M],\qquad [M,2M-c]
$$
clipped to $[0,d]$. Remove $a+2$ units at each end of each.
The remainder is unmarked. Indeed a mark in the first would
give a first pole of level at least $D-2M+2$ and distance
at least $M+1$ from $y$. The suffix replacement would beat
$D$. In the second, the last pole has distance at least
$M+1$ from $x$ and the remaining suffix has length at least
$d-(2M-c-2)=D-2M+2$, again impossible.

If the original clipped union has total width $W$ (sum over
its disjoint component intervals), the trimmed union has width at least $W-4a-8$. Use its at most
two component intervals as above to obtain
$c\ge 2W-C$, with $C=56a+16$.
At $M=R$ the interiors are disjoint and each width is
at least $\min(p,R-c)$. Hence
$$
                     c\ge 4\min(p,R-c)-C .
$$
If the minimum is $R-c$, then $5c\ge4R-C$ suffices
since $d<2R$.
Otherwise $c\ge4p-C$. At $M=R/2$ the intervals are
$[p+c,p+R/2]$ and $[R/2,R-c]$.
Their overlap has width at most $p$, so
$W\ge R-2c-p$, even for empty intervals. Thus
$5c\ge 2R-2p-C$. Adding gives $3c\ge R+p-C=d-C$.
Finally $C\le60a+12$ since $a\ge2$, proving the bound.
