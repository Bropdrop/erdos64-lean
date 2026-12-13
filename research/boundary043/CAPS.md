# All intervals of one ordered construction

In the [routing theorem](ROUTING.md) one can demand a
stronger conclusion. Use the same prescribed edge or
two-edge path $P$, and the same bound $b$ for each piece
involved in a change. For every positive integer $m$ there
are disjoint closing paths $C_0=P,C_1,\ldots,C_m$ with
lengths $r_i\ge1$. Between the pairs of ends of consecutive
closing paths there are two alternatives for a linkage by
two disjoint paths. Their total lengths are $d_i$ and
$d_i+2$, where $d_i\ge1$ for $0\le i<m$. The change in
one section affects just two copies of a piece of order
at most $b$. Choices are independent.

Put $z_0=0$ and $z_{i+1}=z_i+d_i$. For all $0\le i<j\le m$
and all $0\le t\le j-i$ the lengths
$$
                   z_j-z_i+r_i+r_j+2t                        \tag{1}
$$
are even and are realized by simple cycles. In particular
all the intervals starting at zero give cycles through $P$.
The [finite theorem](README.md) holds with this stronger
conclusion. The bound $M$ on the order of the whole
construction may depend on $m$.

## Connecting consecutive positions

Use as base pair the two rays starting at the ends of $P$.
Keep returning to that pair between sections. In each section
use more than $b(b-1)$ copies of $F$ with the ordinary
moves of the [routing proof](ROUTING.md#moving-the-two-occupied-rays)
before each. Choose two copies with the same ordered
landing type **within this section**. Use the two assignments
of the signed identity there, fixing all other choices.
If the graph is nonbipartite include also a passage through
the separate piece $F'$ allowing either parity. Reserve
ordinary moves to restore the base pair. Advance on both
rays with at least one spare edge before the next closing
position.

To install a closing path join the two unused base tails
in $H-S$, avoiding all previously reserved vertices and
alternatives in the protected set $S$. Trim between the last visit to
one tail and the first subsequent visit to the other.
The interior misses both base rays, although it may use
other rays. Its ends are the next two gate vertices.
Protect all visits as in the routing proof, extending the
prefixes of all rays. On the two base rays the segments
after the gate vertices up to the new prefix ends count
as the start of the **next** linkage. At a gate not used
to close, just continue along the two base rays. The
interior of its closing path is never needed for travel.

Thus the linkage alternatives in distinct sections have
no common vertices except the two gate vertices between
neighbors. They avoid all closing paths apart from their
required ends. Each pair of linkages composes in either
permutation. Two disjoint paths joining the gate pairs,
with the two closing paths at their opposite ends, give
one simple cycle. The length is the sum of the indicated
costs. This proves realizability in (1).

In a bipartite graph every such cycle is even. Otherwise,
after the next closing path is known, fix its preceding
section's choice in $F'$ so that $d_i+r_i+r_{i+1}$ is
even. This fixes a single passage throughout that piece
without changing either landing or the increase of two.
Adding these congruences along any interval counts interior
closing costs twice. This proves the simultaneous parity
assertion. Everything for fixed $m$ is witnessed by
a finite connected subgraph. Thus the same ball-event
and compactness arguments in the finite theorem apply
to this stronger property, including the bound $b$
independent of $m$.

## Either expensive travel or expensive closing paths

There is an absolute $c>0$ with the following property.
Suppose (1) holds in a dyadic-free graph. In **every**
interval of $h$ consecutive sections for all sufficiently
large $h$, either
$$
            \frac{z_{i+h}-z_i}{h}\ \ge\ \exp(c\sqrt{\log h})
$$
or at most $(h+1)\exp(-c\sqrt{\log h})$ of its $h+1$
closing paths have length at most $\sqrt h$. The logarithms
are natural. This statement only uses the arithmetic list.

Translate the interval to start at position zero. Retain
the positions with closing cost at most $\sqrt h$, writing
$q_0$ for their number. Between retained marks at index
distance $s$, the original index distance is at least $s$.
Thus every even length from their difference plus the
two closing costs up to that value plus $2s$ is realized.

We recall the [shifted-bin argument](../boundary036/long/DENSITY.md#density-increment)
to track the dependence on $h$. In an integer half-open
interval of dyadic length $L$ with $q\ge512(\sqrt h+1)$
retained marks, some subinterval of dyadic length at least
$q/128$ improves the density by a factor of at least $7/6$.

Indeed if one quarter contains fewer than $q/8$ marks,
another contains at least $7q/24$. Otherwise divide into
bins of length $B$ the largest power of two at most $q/64$.
In each of the first two quarters except for its first
two bins, pair every bin to the one translated forward by
$L/2-2B$. Both bins cannot be occupied. Their marks would
have difference $D$ strictly between $L/2-3B$ and $L/2-B$
and index gap at least $q/8$ by the full quarter between.
The closing costs sum to at most $2\sqrt h<B$. Thus
$L/2$ lies in the even list since $3B<2(q/8)$, impossible.
The disjoint pairs leave at most $L/(2B)+4$ occupied
bins, of total length at most $9L/16$. One bin gives
the gain, and $B>q/128$.

Suppose both claimed alternatives fail. Put $u=\sqrt{\log h}$.
The smallest dyadic length $L_0$ strictly exceeding the
span of the original marks satisfies $L_0\le 2h\exp(cu)$
and $q_0>(h+1)\exp(-cu)$. Put $\rho=L_0/q_0\le2\exp(2cu)$.
Each improvement can lose at most a factor $128\rho$ in
mark count since the density is always at least $1/\rho$.
There are at most $\log_{7/6}\rho$ improvements. Therefore
$$
             q_0\le512(\sqrt h+1)(128\rho)^{\log_{7/6}\rho}.
$$
Take $c=1/100$. On taking logarithms and dividing by
$\log h$, the lower bound for $q_0$ tends to one in this
normalization. The upper bound has upper limit at most
$1/2+4c^2/\log(7/6)<1$. This is impossible for large $h$.

## What remains to reach a power

The construction supplies the entire simple-cycle family
of [`Erdos64.cap_dyadic`](../../Erdos64/CapPlacement.lean).
If every $r_i,d_i$ is at most $B$ and
$64B^2\le 2^j\le m/2$, that theorem gives a dyadic cycle.
The new proof forces the family with no such upper bounds.
The interval estimate describes what every possible
placement must pay to avoid a power. It does not exclude
those costs in general.
