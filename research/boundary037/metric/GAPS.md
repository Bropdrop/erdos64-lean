# A power saving for one long component

Let $J$ be a finite simple 3-vertex-connected graph with an edge
$xy$. Suppose $H=J-xy$ has no simple cycle of length a power of
two at least four. Fix a longest simple $x$–$y$ path $P$ in $H$
and an integer $a\ge5$. A bridge is a chord or a component off
$P$ with its edges to $P$. Call it long if its extreme attachments
are more than $a$ edges apart on $P$, short otherwise.

**Theorem.** Take one component $Z$ off $P$ and an interval
$I$ on $P$ of length $D$ edges. Suppose every position strictly
inside $I$ either attaches to $Z$ or attaches to a short bridge.
In particular this holds if $Z$ is the only long bridge touching
the interior. The number of distinct contacts with $Z$ in $I$ is
$$
                   O\big((D+1)^{1-\gamma}\big),\qquad
 \gamma=\frac{\log(1+10^{-6})}{\log(10^{18}a^2)}.             \tag{1}
$$
The constant is absolute. Neither the parity of $P$ nor any
bound on degrees, order of contacts or size of $Z$ is assumed.
One may take $I=P$. More generally, any other long bridges in
the interval are allowed as long as the stated condition holds.

We combine [local exchanges avoiding $Z$](../order/LOCAL.md)
with the [tree metric argument](README.md). Exchanges are
available in proportion to the **coordinate distance** between
marks. Thus each density increment can retain a fixed fraction
of the interval length depending only on $a$.

## A metric estimate with a relative forbidden interval

Take distinct integer marks in an interval of length $U_0\ge1$,
listed increasingly as $x_i$. Use half-open intervals. Let
$t_{ij}$ be distances of corresponding vertices in a tree, with
$t_{ij}\le |x_j-x_i|$. Write $\delta_{ij}=x_j-x_i$ for $i<j$
and $L_{ij}=\delta_{ij}+t_{ij}$. Fix $0<\lambda\le1$ and
$B\ge1$. Suppose no power of two at least four belongs to
$$
                 [L_{ij}-\lambda\delta_{ij},\ L_{ij}-B]
                       \quad\text{for any }i<j.              \tag{2}
$$
Define
$$
 K=10^{14}/\lambda^2,\quad U_* = K(B+1),\quad
 \eta=10^{-6},\qquad \beta=\log(1+\eta)/\log K .
$$
Then the number of marks is at most
$$
                         2U_*^\beta U_0^{1-\beta}.           \tag{3}
$$

To prove this, take an interval of length $U\ge U_*$ containing
$n>0$ marks of density $d=n/U$. We claim there is a subinterval
of length at least $u=U/K$ with density at least $(1+\eta)d$.
Suppose otherwise. Any subinterval of length $s$ contains at
most
$$
                       (1+\eta)d\max(s,u)                    \tag{4}
$$
marks, by extending short intervals. We may use the bound at
closed endpoints by taking limits inside the original interval.
In particular $n\ge K/(1+\eta)$ by taking an interval of
length $u$ containing a mark.

### Two uses of the crossing test

Use a working subinterval of length $V\ge\lambda U/10^6$ with
$N$ marks of density $N/V\ge0.99d$. Thus
$$
                 u/V\le10^{-8}\lambda,\qquad
                 B<\lambda V/1000 .
$$
For subintervals of length $s$ in it the count is at most
$1.011(N/V)\max(s,u)$. Hence at least $0.49N$ marks are in
its first half and at least one is in its last tenth.

Take $R$ the largest power of two at most $V/4$, so
$R>V/8$ and $R\ge4$. For each mark $x_i$ in the first half
take the first later one $x_j$ in this working interval with
$L_{ij}\ge R+B$. Such a mark exists by the last tenth.
Since $L_{ij}\le2\delta_{ij}$ we have $\delta_{ij}>V/16$.
By (2),
$$
                     L_{ij}>R+\lambda V/16 .
$$
For fixed $i$ these lengths are nondecreasing in $j$ with
jump at most $2g_j$, where $g_j=x_j-x_{j-1}$, by the triangle
inequality. This works with $L_{ii}=0$. Since
$L_{i,j-1}<R+B$, the crossing gap satisfies
$$
                       g_j>\lambda V/1000 .
$$
There are at most $1000/\lambda$ distinct crossing gaps.
Write $W$ for their total length. Removing their interiors
leaves all marks in at most $1+1000/\lambda$ intervals.
By (4),
$$
            N\le (1+\eta)d\big(V-W+(1+1000/\lambda)u\big).
$$
Thus $W\le0.012V$. For the first use on the full interval,
where $V=U$ and $N=n$, this improves to $W\le0.000002U$
since $u/U=\lambda^2/10^{14}$.

The crossing index $j$ is nondecreasing in $i$ by the
triangle inequality applied at the starting end. The starts
in the first half thus form consecutive groups, one for
each crossing gap. For the first and last indices $p,q$
of a group, put $s=x_q-x_p$. Then
$$
               0\le s-t_{pq}\le L_{pj}-L_{qj}<2g_j .        \tag{5}
$$
For the upper bound use $L_{p,j-1}<R+B\le L_{qj}$.

In the first use discard groups with $s-t_{pq}>s/100$.
By (5) their combined span is at most $200W\le0.0004U$.
Also discard groups with $s<\lambda U/10^6$, whose total
span is at most $0.001U$. By (4) the discarded groups
contain at most $0.0015n$ marks, allowing $u$ extra per group.
The first half contains at least $(1-\eta)n/2$ marks.
Dropping one last mark per retained group costs at most
$1000/\lambda\le10^{-9}n$. The disjoint half-open spans
$[x_p,x_q)$ that remain have total length at most $U/2$.
One therefore has density at least $0.99d$.

Use that span for the second working interval, of length
$V=x_q-x_p\ge \lambda U/10^6$ with $V-t_{pq}\le V/100$.
Project the tree vertices from index $p$ through $q$ to
the path from $p$ to $q$ in the tree. Write $y_i$ for
the distance along this path from $p$ to the projection,
$H_i$ for the distance to the projection and $z_i=x_i-y_i$.
For $i<j$,
$$
          y_j-y_i+|H_j-H_i|\le t_{ij}\le x_j-x_i.
$$
For distinct projections the tree path traverses both heights
and the separation of the projections. For equal projections
use the triangle inequality. Thus $z_i$ is nondecreasing,
$|H_j-H_i|\le z_j-z_i$ and the total increase of $z$ is
at most $V/100$.

For each second-use crossing from $i$ to $j$, the separation
exceeds $V/16$, so $y_j>y_i$. Hence
$L_{ij}=x_j+y_j+H_j-x_i-y_i+H_i$. For a group with first
and last starts $l,r$ and crossing $j$ this yields
$$
            2(x_r-x_l)-2(z_r-z_l)
                 \le L_{lj}-L_{rj}<2g_j .
$$
The spans of all these groups total at most
$W+V/100\le0.022V$. By (4) they contain at most
$$
                1.011 N(0.022+1000u/(\lambda V))<0.03N
$$
marks, contradicting the $0.49N$ in the first half. This
proves the density increment.

Iterate until the length is less than $U_*$. This process
terminates since densities rise by a fixed factor, while
lengths stay at least one and densities are at most two by
integrality. At least $\log(U_0/U_*)/\log K$ steps are needed
when $U_0\ge U_*$. The initial density is therefore at most
$2(U_*/U_0)^\beta$, which also holds for smaller $U_0$.
This proves (3).

## Producing the relative interval of savings

For the graph theorem take one edge into $Z$ from each
contact and add a corresponding leaf to a spanning tree of
$Z$, as in [the closing construction](BRIDGES.md). Retain
a larger class by parity of the position plus the leaf depth.
For these marks $t_{ij}\le\delta_{ij}$ by longestness and
$L_{ij}$ is even. We verify (2) for
$$
            b=20a,\qquad \lambda=1/(100a),\qquad B=4b^2 .
$$
For a pair at distance $\delta$ with $\lambda\delta\ge B$,
pack at least $\lfloor\delta/(b+1)\rfloor$ vertex-disjoint
segments of $b$ edges inside its interval. Each position
at distance at least $a$ from the ends of its segment
is strictly inside $I$. Unless it attaches to $Z$, it
has a short bridge by hypothesis, with all attachments in
that segment. Thus the [local theorem](../order/LOCAL.md)
supplies independent savings sets within $[0,b]$ containing
zero, each of gcd one or two, avoiding $Z$.

At least $\lambda\delta$ sets have a common gcd $g$.
Indeed half the number of segments is at least
$\delta/(2(b+1))-1/2\ge\lambda\delta$ in the stated range.
Divide those savings by $g$. Reserve $b$ of the sets.
By the [sumset theorem](../../boundary035/sumset/README.md)
they yield $b+1$ consecutive integers starting at most at
$b^2$. Each further set extends the upper endpoint by at
least one since its maximum is between one and $b$.
The result contains all integers from $b^2$ through
$\lfloor\lambda\delta\rfloor$, hence in the original units
all even savings between $B$ and $\lambda\delta$.

After these replacements the interval is a simple path
between the chosen contacts, disjoint from the interior of
their tree route since the replacements avoid $Z$. Closing
along that route gives a simple cycle of length $L_{ij}$
minus the saving. A power of two in (2) would therefore be
realized. For $\lambda\delta<B$ the interval is empty.

Use (3) with $U_0=D+1$ so that $K=10^{18}a^2$ and
$\beta=\gamma$. Since $B+1\le K$, $U_*^\beta\le(1+\eta)^2$.
Allowing for the two parity classes proves (1).

## Changes between long bridges

Label each position of $P$ incident with a long bridge by
**any one** such bridge. Read just the labeled positions in
order. If $m>0$ are labeled and they form $r$ maximal runs
of equal labels, then, writing $n$ for the length of $P$,
$$
               r\ \ge\ (n+1)
                     \left(\frac{m}{C(n+1)}\right)^{1/\gamma}   \tag{6}
$$
for an absolute constant $C$. Indeed the interval from the
first to the last position of each run has the required
property. A labeled position there touches the designated
bridge. An unlabeled internal vertex has an edge off $P$
by degree at least three in $H$, so touches a short bridge.
Apply (1) to each run supported by a component. A chord
can support at most two labels. The runs span disjoint
intervals with a total of at most $n+1$ vertices. By
concavity,
$$
                  m\le C r^\gamma(n+1)^{1-\gamma}.
$$
This proves (6) **for every choice of labels**.

In the path setting of the
[fixed-cutoff lower bound](../../boundary036/path/LOCAL.md#a-bound-simultaneous-in-the-span-cutoff),
assume also the stated short exterior return, dyadic
exclusion for the union and the required parity condition
(or its short-detour alternative). For all
$n\ge\exp(C_1(\log a)^2)$ that bound gives
$m\ge n\exp(-C_2(\log a)^2)$ after enlarging absolute
constants. Since $1/\gamma=O(\log a)$, (6) implies
$$
                         r\ge n\exp(-C_3(\log a)^3).
$$
In particular, fixed cutoff forces linearly many runs.
This still permits frequent alternation between a few
components.

## Trimming intervals with too many exceptions

The following local version permits failures of the coverage
hypothesis. It works also on longest even cycles using the
[cycle exchange theorem](../order/EVEN.md).

**Lemma.** On the path in (1), take any interval $I$ of
$D$ edges. Let $W$ be its internal positions that touch
neither $Z$ nor any short bridge. The number $m_I$ of
contacts of $Z$ in $I$ satisfies
$$
          m_I\le 300a|W|+C(D+1)^{1-\gamma}                   \tag{7}
$$
for an absolute $C$. For a longest even cycle in a dyadic-free
graph $J$ or $J-e$ with $J$ 3-vertex-connected, open the
order at an edge and take any interval in this order. Use
cyclic bridge spans. If the cycle has at least $40a$ edges,
(7) holds on adding to $W$ all exceptional positions of
[the cycle theorem](../order/EVEN.md) lying in $I$, at most
$4a+7+3\Delta$. Here $\Delta$ bounds the degree of the
spanning tree in $Z$ augmented with one leaf per contact,
as there. A tree through just the selected neighbors suffices
also. The marking proof uses only the paths between the
selected leaves and the branches containing them, so needs
no other tree vertices. The endpoints of $I$ need to be
included in $W$ only if exceptional.

Call an interval of positions in $I$ bad if more than
$1/(100a)$ of its vertices are in $W$. The union of all bad
intervals contains at most $300a|W|$ positions. Indeed take
a longest bad interval, set it aside and remove all bad
intervals meeting it. Repeat until none remain. The intervals
removed at one step, together with the chosen interval, fit
in a span of at most three times the chosen vertex count.
The chosen intervals are disjoint and their total vertex
count is at most $100a|W|$.

Retain contacts outside that union, then take the larger
parity class as before. For the cycle use the same augmented
tree as in the exceptional-position theorem. The metric
inequality holds since replacing a segment between two retained
contacts preserves parity and gives a simple cycle. Between
any pair at spacing $\delta$ there are at most
$(\delta+1)/(100a)$ positions of $W$, since the interval
containing both ends was not bad. From the packing of
$\lfloor\delta/(20a+1)\rfloor$ segments discard those touching
$W$. Whenever $\lambda\delta\ge B$ we retain at least
$$
          \frac{\delta}{20a+1}-1-\frac{\delta+1}{100a}
                  \ \ge\ 2\lambda\delta
$$
segments, using $\lambda=1/(100a)$ and $B=4(20a)^2$.
They obey the same local exchange hypotheses, in the cycle
case by the exceptional marks. The earlier sumset proof of
(2) still works, proving (7).

### Larger cutoffs for the concentration bound

In the settings of the [concentration bound](CONCENTRATION.md),
including its return and parity assumptions for terminal paths,
write $n$ for the full length, $U_a$ for positions incident
with long bridges, and $R_Z$ for the contacts of $Z$.
Set $E=1$ in the path case and $E=a+\Delta$ on a cycle.
For absolute constants $c_0,C_0>0$ and all sufficiently large
$n$, we obtain
$$
 |U_a\setminus R_Z|+E\ \ge\ n\exp(-C_0(\log a)^2)
 \qquad(5\le a\le\exp(c_0(\log n)^{1/3})).
$$
Indeed take the whole linear order in (7).
Then $|W|\le |U_a\setminus R_Z|+O(E)$, by minimum degree
at internal positions, allowing the two ends of a deleted
edge on the cycle. Also $|U_a|\le m_I+|U_a\setminus R_Z|$.
The [fixed-cutoff estimate](../../boundary036/path/LOCAL.md#a-bound-simultaneous-in-the-span-cutoff)
gives $|U_a|\ge n\exp(-C_2(\log a)^2)$ in this range.
Since $\gamma\ge c_1/\log a$ for an absolute $c_1>0$,
choose $c_0$ small enough that
$c_1\log n\ge2 C_2(\log a)^3$ throughout. Then
$n^{1-\gamma}=o(|U_a|)$ uniformly, by retaining at least
half the exponent $\gamma\log n$. Applying (7) and absorbing
the factor $O(a)$ into the constant in the exponent proves
the claim.

[The cycle argument with no degree bound](UNBOUNDED.md) removes
the dependence on $\Delta$ in the last conclusion.
