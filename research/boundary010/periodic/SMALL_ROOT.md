# One exceptional vertex, edge or triangle

**Theorem.** Let at least one pentagon and a clique $R$ of order one,
two or three be pairwise vertex-disjoint in a finite simple graph.
Allow any finite number of such pentagons. Suppose each pentagon
corner has an edge to another chosen block (a pentagon or $R$).
Then the graph contains a simple cycle of length $2^k$ with $k\ge2$.

Consequently a graph of minimum degree three with a pentagon packing
whose remaining vertices induce $K_1$, $K_2$ or $K_3$ has a dyadic
cycle. Chords already give a square, and with no chords the link
condition follows. The two remaining vertices in the $K_2$ case
must be adjacent. No degree condition is needed on $R$ for the
theorem. This is a written extension of the
[multiple-link proof](BUNDLES.md).

## Root returns

Assume there is no dyadic cycle. If $R$ has no links, apply the
pentagon theorem to the pentagons alone. There are then at least
two by the link condition. Otherwise start a longest path of
distinct blocks at $R$, prescribing far turns at positive multiples
of three and near turns everywhere else after the start. As before
the links are part of the path data. Write $t$ for the number of
steps. In fact $t\ge2$. On first entering a pentagon at corner $0$
from $w\in R$, its two near corners cannot link to another vertex
of $R$, by a square through $w$. They cannot both link to $w$
either, by a square through $0$. At least one near exit is fresh.

For any prescribed path returning to $R$ after $T\ge2$ steps
followed by a closing link, a common root contact contributes
weight $h=1$. Different contacts allow $h=2$, and for a triangle
also $h=3$. There are exactly $b=\lfloor T/3\rfloor$ far turns.
With $T=3m+r$, $0\le r<3$, and $m\ge2$, the interval of attainable
lengths at $h=1$ or $2$ is
$$
 [L,U]=[2T+b+h,5T-b+h]=[7m+2r+h,14m+5r+h].
$$
It is full by the [weight calculation](IRREGULAR.md#the-schedule-and-its-exceptional-lengths),
and $U\ge2L-2$, so the smallest power of two at least $L$ lies
inside. For the smaller cases the following sums put the root
weight first, followed by the near and far contributions.

| $T$ | Common contact | Different contacts |
|---|---|---|
| 2 | $1+2+5=8$ | possible failure |
| 3 | $1+2+2+3=8$ | $2+5+5+4=16$ |
| 4 | $1+5+5+2+3=16$ | $3+5+2+2+4=16$ for a triangle, possible failure for an edge |
| 5 | $1+5+2+2+2+4=16$ | $2+5+2+2+2+3=16$ |

In particular a prescribed return to the starting corner is always
impossible. Only $T=2,4$ can return anywhere in $R$.

## Two near exits

Consider any such path ending at $T\ge2$ with a required near turn.
Write $Y,Z$ for its last two blocks. Both are pentagons. Number the
corners at $Z$ cyclically from the incoming contact $0$. As in
[BUNDLES](BUNDLES.md#what-a-longest-path-forces), choose two
nonadjacent exit corners. Use $1,4$ when $Y$ only reaches $0$.
If it also reaches $1$ through the same departure corner, use $4,2$
by arriving at $0,1$ respectively. These are the only possibilities
up to reflection, since the pentagon-to-pentagon link analysis
applies unchanged. Neither exit leads to $Y$.

Suppose two exits from nonadjacent corners, each allowing its own
arrival but preserving the departure contact at $Y$, both lead back
to blocks strictly before $Y$. If neither returns to $R$, the two
targets must differ and fact 2 of [BUNDLES](BUNDLES.md) contradicts
the lack of a dyadic cycle. If both return to $R$, their root
contacts must differ by the square obstruction for two nonadjacent
corners with a common neighbor. Both must differ from the starting
contact. This requires $R=K_3$ and $T=2$.

If just one returns to $R$, we must have $T=4$ and $R=K_2$, since
for $T=2$ the only earlier block strictly before $Y$ is $R$. The
other return has length three in blocks, by fact 1 of BUNDLES.
Its closing contact at position two coincides with the forward
contact there, since the turn at position three is far. On the
square of blocks at positions $0,1,2,4$, the root contributes two,
positions one and two are near, and the last two exit corners are
far apart. This yields $2+5+5+4=16$. Thus the only possible double
return is the triangle case just identified.

## The triangle case at maximum length two

If $t=2$ was maximal, both near exits must return, so the path is
$R,Y,Z$, with $R$ a triangle. Denote its starting contact by $w$ and
the two return contacts by $u,v$, all different. Reverse each
chosen path segment to get two paths $R,Z,Y$, starting respectively
at $u$ and $v$. The turn at $Z$ stays near. The two arrivals at $Y$
use the same corner $p$, the original departure contact.

At $Y$ we can use two fixed nonadjacent near exit corners for both
reversed paths. Indeed, if the reversed links from $Z$ are different
then both have contact $p$ at $Y$ and $Z$ has no other contact at
$Y$. Use the two neighbors of $p$. If they are the same link,
use the preceding two-exit construction, identical for the two
paths. Fix the same two outgoing links at $Y$ in both cases.
By maximality both must return to $R$, at two distinct contacts.
Neither can hit $u$ by the first reversed path or $v$ by the second.
Only $w$ remains, impossible.

## The last two steps

Now $t\ge3$ and a required near turn would give two forbidden
returns. Thus $3\mid t$. Write $C,Y,Z$ for the last three blocks.
No prescribed far exit can return to $R$ by the table. All other
returns obey the pentagon analysis of BUNDLES. In particular both
far corners $2,3$ at $Z$ link to the departure contact of $C$ for
$Y$. The only contact for $Y$ at $Z$ is $0$, since a second arrival
would give a third far exit, impossible at the same contact of $C$.

Shorten to $C,Z$ and take the two near exits at $1,4$ using the
arrivals $2,3$. Neither exit reaches $Y$ or $C$. Two returns are
impossible by the near-exit analysis unless $t-1=2$ and $R$ is a
triangle. In that case a return to a different root contact already
gives the simple cycle through $R,C,Y,Z,R$ of length
$2+2+2+2=8$ using the original arrival at $Z$.
Thus a fresh block $X$ exists. The equally long path ending in
$C,Z,X$ forces a far exit to the same corner of $C$, giving the
simple eight-cycle through $C,Y,Z,X,C$ with weights $1,2,2,3$
exactly as in BUNDLES. This proves the theorem.
