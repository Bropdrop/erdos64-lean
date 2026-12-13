# Both alternatives really occur at the level of the construction

Here are two families with all the interval choices of the
[closing theorem](CAPS.md) and **no** simple dyadic cycle.
The first has unit closing costs and attains the travel
lower bound up to the constant in the exponent. The second
has constant travel costs and large closing costs. Both
have vertices of degree two and separating pairs. Neither
is a counterexample to Erdős 64.

## A fixed piece with the full four-path property

Start with a wheel on a nine-vertex rim labelled $0$ through
$8$ cyclically, with hub $v$. Keep the three edges at each
of $0,3,6$ as unit edges. They form a tree on all ten
vertices. Replace every other edge by a path of length 48,
using separate new interiors. The resulting piece $F$
has $10+9\cdot47=433$ vertices. The wheel is 3-connected
since deleting the hub and at most one rim vertex leaves
a connected rim path or cycle, and a surviving hub joins
all remaining vertices. Thus the [landing argument](PIECE.md#allowing-landings-inside-edges)
applies at every pair in $F$.

Every simple cycle in $F$ traverses whole edge paths and
has length $48q+s$ with $q\ge1$ and $0\le s\le9$.
For $s=0$ it has factor three. Otherwise it exceeds 16
and is not divisible by 16. For the particular landings
$v,1$ use the following paths, written before expansion.

| Path | Length |
| --- | ---: |
| $v,0,1$ | 2 |
| $v,2,1$ | 96 |
| $v,1$ | 48 |

In two copies we can choose $48+48$ or $2+96$, giving an
actual increase of two and changing both copies.

Run `python3 -I research/boundary043/check_piece.py`
from the repository root for an independent check of the
piece. It enumerates all 73 wheel cycles and all simple
paths from the hub to vertex 1 before expansion, with
the edge weights above. The argument for arbitrary
numbers of pieces follows below.

## Common graph and complete cycle classification

Use vertices $x_j,y_j$ for $0\le j\le m$ and join each
$x_j$ to $y_j$ by a closing path of length $r_j$. Join
$y_j$ to $y_{j+1}$ by a bottom path of length $L_j$.
Between $x_j$ and $x_{j+1}$ use two new pieces $F$ in
series, each traversed between $v$ and rim vertex $1$.
Use a single edge into the first piece, a path of length
two between pieces and a single edge out of the second.
All interiors and copies are fresh. There are no other edges.

The smaller chosen linkage cost in section $j$ is
$L_j+100$, the larger $L_j+102$. These choices work for
every interval and use just the two fixed pieces per change.
We will take the $L_j$ even and the $r_j$ odd, with $r_0=1$.

A simple cycle confined to a copy of $F$ was already
classified. Any other simple cycle meeting that copy
traverses one simple passage between its two ports, since
the only two edges leading outside must both be used.
Suppress these passages and the ordinary path interiors.
The projection is a simple cycle on a ladder. If its extreme
columns are $p<q$, every intervening two-edge cut must be
crossed evenly and positively, hence in both edges. This
saturates both vertices of every interior column. The two
extreme closing paths complete the cycle. Thus for $h=q-p$
the length lies in
$$
  \left(\sum_{j=p}^{q-1}L_j+r_p+r_q,\ \
         \sum_{j=p}^{q-1}L_j+r_p+r_q+868h\right] .
$$
Indeed each top passage uses at most $4+2\cdot432$ edges.
This estimate allows every possible passage in the two
copies, including choices outside the displayed table.

## Short closings and nearly sharp mean travel

Adapt the [digit construction](../boundary036/long/DENSITY.md#sharpness-on-three-intervals-of-one-path).
For $k\ge24$ put $B=2^k$, $u=B/4096$. List in increasing
order all $k$-digit base-$B$ integers using only the
digits $0,3,\ldots,3(u-1)$, allowing leading zeroes.
Multiply each by $B$ to get $0=w_0<\cdots<w_m$, where
$m+1=u^k$. Use $L_j=w_{j+1}-w_j$ and $r_j=1$.

If the highest differing digit of the two endpoint
numbers is at position $i$ counting from zero, then
$$
  D=w_q-w_p=B^{i+1}(3a+e),\qquad a\ge1,\qquad
  |e|\le 3(u-1)/(B-1)<1/3 .
$$
The distance from $D$ to any power of two is greater than
$2B^{i+1}/3$. After scaling by $B^{i+1}$ every power at
least one is an integer power of two, at distance at
least one from $3a$, and smaller powers are farther away.
But $h<u^{i+1}$ by the common higher digits. The total
extra length $2+868h$ is at most $870u^{i+1}<2B^{i+1}/3$.
This excludes every remaining dyadic cycle.

The mean travel cost is
$$
               100+w_m/m\le100+2B\,4096^k
                            =\exp(O(\sqrt{\log m})),
$$
since $\log(m+1)=k(k-12)\log 2$. With all closing costs
one, the [interval lower bound](CAPS.md#either-expensive-travel-or-expensive-closing-paths)
has the same scale up to constants in the exponent.

## Cheap travel and long closings

For any $m\ge1$ use $L_j=2$ throughout. Take a power of
two $Q>1000(m+1)$ and put $r_j=Q+1$ for $j>0$, keeping
$r_0=1$. All lower travel costs are 102. A cycle spanning
columns has length $Q+e$ if it starts at zero and $2Q+e$
otherwise, with $0<e\le870m+2<Q$. Neither interval contains
a power of two. This proves the other alternative.

Consequently forcing repeated small supports, even at
every position with the full family of simple cycles,
cannot on its own force the cost bounds. The long paths
in these controls have no third incident edge at internal
vertices. Any attempt to complete their degrees would
have to recheck cycles through the new contacts.
