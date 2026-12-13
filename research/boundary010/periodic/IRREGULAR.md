# Unbounded degrees in the triangle-free case

**Theorem.** Let $G$ be finite, simple, nonempty and triangle-free,
with a partition of the vertices into pentagons. Suppose
$$
 \sum_{v\in V(G)}\max(0,3-d_G(v))\le1.
$$
Then $G$ contains a simple cycle of length $2^k$ for some $k\ge2$.

No comparison with smaller graphs or upper degree bound is needed.
This argument changes the [cubic schedule](README.md) to period
**three**. It allows a cycle to enter and leave the closing pentagon
at a single corner. That loss is included in the length calculation.

## Local weights

Assume there is no dyadic cycle. As in the cubic proof no pentagon
has a chord, and two different edges joining two pentagons cannot
have distinct endpoints on both sides. They cannot share an endpoint
either. If they did, the short pentagon arc joining their other
ends would give a triangle or a square. The simple quotient $Q$
therefore has exactly one link per neighboring pair, each endpoint
being one of the five corners.

A turn of a simple cycle in $Q$ at a pentagon can have one of three
kinds, according to the two contacts. The weights are the numbers of
vertices contributed to the lifted cycle.

| Contacts | Attainable weights |
|---|---|
| Adjacent corners | $2,5$ |
| Distinct nonadjacent corners | $3,4$ |
| Coincident | $1$ |

For coincident contacts join the two linking edges at the common
vertex without an internal step. As in the [cubic argument](README.md),
any choices give a simple cycle of length equal to the sum of the
weights, because the pentagons on this cycle are all distinct.

## The schedule and its exceptional lengths

Start a simple path $v_0,\ldots,v_t$ in $Q$ at the pentagon containing
the possible degree-two vertex, or anywhere if there is none. Always
take a first edge. Every visited pentagon after the start has at
least one exterior edge at **each** of its five corners. At internal
positions $i\ge1$, require the outgoing corner to be distinct from
the incoming one and nonadjacent to it precisely when $3\mid i$.
Take a path of maximum length under this rule. The rule always
offers two different corners at the last position $t$, hence two
different neighbors, neither equal to $v_{t-1}$. Choose one edge per
offered corner. By maximality each leads to an earlier vertex.

For such an exit to $v_s$, consider the length-$n$ quotient cycle
$v_s,\ldots,v_t,v_s$, where $n=t-s+1\ge3$. The $n-1$ consecutive
positions $s+1,\ldots,t$ satisfy the rule. Thus the count $b_0$ of
nonadjacent turns there satisfies
$$
 \lfloor(n-1)/3\rfloor\le b_0\le\lceil(n-1)/3\rceil.
$$
The remaining position $s$ is the only place a coincident turn is
possible. Let $c\in\{0,1\}$ count coincident turns and $b$ count
all turns with **distinct** nonadjacent corners. Thus
$b_0\le b\le b_0+1-c$. From the weight table the lengths realized
include
$$
   2n-c+b+3i+j,\qquad 0\le i\le n-c-b,\quad 0\le j\le b,       \tag{1}
$$
with $i,j$ integral. For $b\ge2$ these fill
$[2n-c+b,5n-4c-b]$.

**Every $n\ge7$ works.** We have $b\ge2$. For fixed $c$ the interval
is smallest at the largest allowed $b$, so the following intervals
are always included, writing $n=3m+r$.

| $r$ | $c=0$ | $c=1$ |
|---|---|---|
| 0 | $[7m+1,14m-1]$ | $[7m-1,14m-4]$ |
| 1 | $[7m+3,14m+4]$ | $[7m+1,14m+1]$ |
| 2 | $[7m+6,14m+8]$ | $[7m+4,14m+5]$ |

If $[L,U]$ missed all dyadic lengths then the largest power $P<L$
would satisfy $2P>U$. The only possibilities in the table are
$P=7m$ for $(r,c)=(0,0)$ and $P=7m+5,7m+3$ for $(2,0),(2,1)$
respectively. These are impossible because powers of two have residues
$1,2,4$ modulo seven.

For $3\le n\le6$ the following table displays the possibilities from
(1). Each entry lists $(b,\text{attainable dyadic length})$ or a dash
if neither power fits.

| $n$ | $c=0$ | $c=1$ |
|---|---|---|
| 3 | $(0,-),(1,8),(2,8)$ | $(0,8),(1,-)$ |
| 4 | $(1,16),(2,16)$ | $(1,8)$ |
| 5 | $(1,-),(2,16),(3,16)$ | $(1,16),(2,16)$ |
| 6 | $(1,16),(2,16),(3,16)$ | $(1,16),(2,16)$ |

These entries follow by substitution. In particular when $b=1$ and
$c=0$, the base $2n+1$ can be increased by $3i$ or $3i+1$, and
when $b=1$ and $c=1$ the base is $2n$ instead.

## The two exits cannot both be exceptional

If neither exit gives a dyadic cycle, their lengths must be three
and five because they have different targets. Write
$x=v_{t-4},y=v_{t-3},z=v_{t-2}$. The exits yield a square
$x,y,z,v_t,x$ of $Q$. We show that all four turns on this square
have distinct contacts.

* At $x$, the failed length-five closure must have $c=0$ by the
  table. Its two contacts at $x$ are those of the square.
* At $y$ the original path rule gives different contacts.
  At $v_t$ the two exits were selected at different corners.
* At $z$ compare the edge to $v_t$ with the edge back to $y$.
  If the length-three closure has $c=1$, the contact for $v_t$
  equals the **forward** contact for $v_{t-1}$, different from
  the backward one. Otherwise its only possible failure has $b=0$.
  The two prescribed turns at $t-1,t$ are then adjacent turns,
  so $3\mid(t-2)$. Thus the backward contact at $z$ is
  nonadjacent to the forward one. The contact for $v_t$ is
  adjacent to that forward one, and again differs from the
  backward contact.

A square with all contacts distinct lifts to length eight if all
turns are adjacent, and to length sixteen otherwise. With just one
nonadjacent turn choose two weights five, one weight two and one
weight four. With at least two, (1) gives a full interval containing
sixteen. This contradicts the assumption on $G$.

The proof uses the pentagons as a vertex partition throughout.
A maximal packing with uncovered vertices does not suffice.
