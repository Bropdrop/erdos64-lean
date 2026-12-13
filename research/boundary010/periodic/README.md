# Pentagons and a periodic choice of turns

**Theorem.** Let a finite nonempty simple graph have a partition of its
vertices into cycles of length five. Suppose every vertex has degree
three, with at most one exception of degree two. Then the graph has a
simple cycle of length $2^k$ for some integer $k\ge2$.

Here only the five cyclic edges on each part are prescribed initially.
We will exclude chords in the proof. No smaller-order assumption,
connectivity, classification, or hypothesis on the cycles of a quotient
is needed. Throughout, a dyadic cycle means a simple cycle with length
a power of two at least four.

## The quotient and the two turns

Assume that there is no dyadic cycle. A chord of a pentagon would
give a 4-cycle using its longer arc. Thus each vertex, except the
possible degree-two vertex, has exactly one edge to another pentagon.
Call a pentagon corner with such an edge a port. A turn between two
distinct ports has one of the following two menus of **weights**,
where the weight is the number of vertices on the chosen arc,
including both ends.

| Position of the ports | Weights |
|---|---|
| Adjacent | $2,5$ |
| Nonadjacent | $3,4$ |

There is at most one edge between any two pentagons. Two such edges
have distinct endpoints in each pentagon. Join their endpoints by
arcs in the two pentagons. The length of the resulting simple cycle
is the sum of the weights. Two adjacent turns allow $2+2=4$, mixed
turns allow $5+3=8$, and two nonadjacent turns allow $4+4=8$.

Contract the pentagons to get a finite simple graph $Q$. Its vertices
have degree five except possibly one of degree four. Every simple
cycle of $n$ vertices in $Q$ visits distinct ports at each turn. Its
length after expansion is the sum of the chosen weights, since there
is one linking edge per visited part and an arc of weight $w$ has
$w-1$ edges. All choices give simple cycles. The parts are disjoint
and no arc repeats a vertex.

## Which cycles suffice?

Let $b$ be the number of nonadjacent turns. The attainable lengths are
exactly
$$
  2n+b+3i+j,\qquad 0\le i\le n-b,\quad 0\le j\le b,
$$
for integral $i,j$. When $b\ge2$ these fill the entire integer interval
$[2n+b,5n-b]$, since successive runs start three apart. In particular
$Q$ has no 4-cycle. For $n=4$ take length eight if $b=0$, and sixteen
if $b\ge1$ (for $b=1$ use $i=2,j=1$).

We claim that **every** $n$-cycle with $n\ge6$ yields a dyadic cycle
whenever
$$
  \left\lfloor\frac{n-1}{4}\right\rfloor
  \le b\le
  \left\lceil\frac{n-1}{4}\right\rceil+1.                 \tag{1}
$$

For $6\le n\le8$ this range is $1\le b\le3$. The entries below
are attainable dyadic lengths.

| $n$ | $b=1$ | $b=2$ | $b=3$ |
|---|---:|---:|---:|
| 6 | 16 | 16 | 16 |
| 7 | 16 | 16 | 32 |
| 8 | 32 | 32 | 32 |

In the $b=1$ column the pairs $(i,j)$ are respectively $(1,0)$,
$(0,1)$ and $(5,0)$. The other columns follow from the interval.

For $n\ge9$ we have $b\ge2$. The interval contains a dyadic length
as soon as $5n-b\ge 2(2n+b)-1$, or equivalently $n\ge3b-1$.
Indeed the smallest power at least the lower endpoint is strictly
less than twice that endpoint. By (1) we have $4b\le n+6$, so
$n\ge3b-1$ follows for $n\ge14$. For $n=9$ the upper bound is
$b\le3$, and for $n=11,12,13$ it is $b\le4$, again sufficient.
For $n=10$ even the narrowest interval, $[24,46]$ at $b=4$,
contains 32. This proves the claim.

## Forcing the turns

Start a simple path $v_0,\ldots,v_t$ in $Q$ at its unique deficient
vertex if one exists and otherwise anywhere. Take any first edge.
At every internal position $i\ge1$ require the turn from $v_{i-1}$
through $v_i$ to $v_{i+1}$ to be nonadjacent precisely when $4\mid i$.
Choose such a path of maximum length. The endpoint $v_t$ differs
from $v_0$, so it has all five ports. There are **two distinct**
allowed exits from the incoming port at position $t$, whatever the
required turn. Neither goes to $v_{t-1}$ and by maximality both
lead back to earlier vertices of the path.

An exit to $v_s$ closes the simple cycle $v_s,\ldots,v_t,v_s$ of
length $n=t-s+1\ge3$. Exactly $n-1$ of its turns, at positions
$s+1,\ldots,t$, have the prescribed pattern. Among any $n-1$
consecutive integers the count of multiples of four is between the
floor and the ceiling in (1). The remaining turn at $v_s$ may add
one, explaining the extra unit in the upper bound. This works also
for $s=0$, including when the starting pentagon has a missing port.

By the preceding claim each exit can give only $n=3$ or $5$, since
$Q$ also has no 4-cycle. The two exits have different targets, so
the two lengths must be 3 and 5. Their targets are then two steps
apart on the path, making a 4-cycle together with $v_t$. This is
impossible, completing the proof.

The periodic rule is used on one simple path only. There is no
assumption that the prescribed sequence closes as a periodic cycle
or that a general graph has such a pentagon partition.
