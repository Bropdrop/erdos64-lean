# Three ordered contact intervals and routes of arbitrary length

Let $G$ be a finite simple graph with no dyadic simple
cycle, where dyadic means length $2^k$, $k\ge2$. Use one
of the following as $P$, with $n=|V(P)|$.

* A longest simple path of its parity between two fixed
  terminals.
* A longest simple cycle of its parity, opened at an edge
  for ordering.

Let $A,B,C$ be three disjoint intervals on $P$. Suppose
there are $m$ different components off $P$, each attached
at exactly three positions, one on each of $A,B,C$.
Assume the three lists of positions are strictly monotone
in some common indexing of the components, with independent
directions on the three intervals. Assume further that
within each component every vertex has degree at least
three in $G$, and after deletion of any one vertex of the
component each surviving piece still has an edge to $P$.

**Theorem.** For an absolute constant $c>0$,
$$
                    m=O\!\left(n\exp(-c\sqrt{\log n})\right).
$$
Only vertices of $P$ count toward $n$. The routes inside
the components need not have bounded length or have any
prescribed lengths. In a 3-connected graph, or one with
one edge deleted, we need not check either of the last two
conditions if we discard the at most two components meeting
endpoints of a deleted edge.

For example, a positive density of such triples in the
three orders forces a dyadic cycle for sufficiently large
$n$. The theorem also applies with the components replaced
by pairwise disjoint connected sets off $P$ and the same
conditions using **only** edges within each set and from
it to its three designated contacts. Edges outside the
chosen subgraph can be ignored. A singleton set needs
just the three indicated edges.

We adapt the
[ordered contact method](../../boundary036/long/README.md).
The main problems with arbitrary route lengths are getting
an exact common step and controlling the total length of
the constructions independently of the exterior order.

## Two intervals for closure, one for changes

Relabel the intervals so $A,B$ are traversed in the same
direction in the common indexing, and reverse that indexing
if needed so both are increasing on $P$. Assume $A$ comes
before $B$, interchanging them if needed. Write $a_i,b_i,c_i$
for the contacts in the corresponding intervals and $W_i$
for the component. The $c_i$ are in either order.

After the preliminary deletions of (3) below, keep a larger
class of components according to whether
they are singletons. Reserve every fourth member of this
class, starting from the first, for closing cycles. This
leaves three fresh members between consecutive reserved
ones. In each reserved member choose one simple path of
length $l_i$ from $a_i$ to $b_i$ with interior in $W_i$.
Keep a larger class of the reserved members according to
the parity of
$$
                   l_i+\operatorname{pos}(a_i)
                          +\operatorname{pos}(b_i).
$$

For any two retained members $i<j$,
$$
             l_i+l_j\le d_A(a_i,a_j)+d_B(b_i,b_j),           \tag{1}
$$
where distances are along the intervals. Indeed replace
both indicated segments by the two chosen paths and reverse
the middle segment of $P$. The endpoints are in order
$a_i,a_j,b_i,b_j$, so this gives a simple path or cycle of
the original parity, proving (1). Summing over consecutive
retained members gives $\sum l_i\le n$ when at least two
are retained. Discard lengths exceeding $\sqrt n$, losing
at most $\sqrt n$ members. Use the remaining reserved
members as marks. Bounded lists can be absorbed in the
theorem.

## Four choices per gap

For each gap between successive marks consider the two
segments on $A$ and $B$ between those marks. We give
choices of **two disjoint paths**, each joining the ends
of its respective segment. Always allow the original
segments. There will be four choices of total length
$L_1,L_2,L_3,L_4$ satisfying
$$
                       L_1+L_4-L_2-L_3=d                     \tag{2}
$$
with the same $d=2$ or $4$ for all gaps. Repetitions are
allowed. Each change affects only one segment in its gap.

For nonsingletons take two of the three fresh members
inside the gap, $i<j$. Apply the
[four-detour identity](FOUR.md) in $W_i$ from $c_i$
to $a_i$ or $b_i$. In $W_j$ fix paths from $c_j$ to
$a_j$ and to $b_j$. Only one of them will be used at a
time. For a detour ending at $a_i$, replace the segment
$a_i$ to $a_j$ by that detour in reverse, the piece of $C$
from $c_i$ to $c_j$, and the fixed path to $a_j$.
For a detour ending at $b_i$ use the corresponding change
on $B$. The contribution apart from the detour length is
a constant for each of its two possible destinations.
By endpoint balance these constants cancel in (2), giving
$d=2$.

For singletons use all three fresh members $i<j<k$.
Bypass any of the three segments on $A$ between these
members using the two corresponding routes to $C$, each
of length two, and the segment on $C$. With $L_1,L_4$
the totals for bypasses $i,j$ and $j,k$, $L_2$ the total
for $i,k$ and $L_3$ the unchanged total, (2) holds with
$d=4$. Both the $A$ and $C$ segment lengths telescope,
leaving the middle route counted twice.

All interior vertices used off $A,B$ lie in the fresh
components and between their contacts on $C$. These
supports in different gaps are disjoint by monotonicity.
No closing path uses a fresh component. Thus for any
two marks we may join their closing paths by the two
independently modified segments of $A,B$ and obtain a
**simple cycle**. The order of assignments on $C$ relative
to $A,B$ does not affect this assertion.

## A four-route switch controlling even very long detours

Here is a useful restriction on its own. Assume just three
monotone contact lists as above, with a choice of simple
routes connecting any two of the contacts of each triple.
Route interiors are off $P$ and disjoint **between triples**.
They may intersect arbitrarily within a triple. We need no
minimum degree or cycle exclusion for this restriction.

For each triple take a longest allowed route of each of
the types $AB,AC,BC$. Write $l_i^{XY}$ for its length.
After removing at most 26 triples,
$$
                        \sum_i\big(l_i^{AB}+l_i^{AC}
                                     +l_i^{BC}\big)\le 26n .   \tag{3}
$$
For $AB$ use the two parity classes and (1), discarding
singleton classes. For $AC$ partition by two bits. Each
bit is the parity of one selected route length plus the
positions of its two ends, for $AB$ and $AC$ respectively.

Take four consecutive members of one class and call them
$1,2,3,4$. Remove from $A$ the segments $[1,2]$ and $[3,4]$
between the indicated contacts, from $B$ the segment $[1,4]$
and from $C$ the segment $[2,3]$. Add the four routes of types
$$
                            AB,\ AC,\ AC,\ AB
$$
respectively. The change is even since the two bits each
occur twice. The result is connected. Temporarily link the
terminal ends if $P$ is a path. Around this circuit the
endpoints of the removed segments, labeled by route number,
read one of the following orders starting on $A$.
The second column lists the edges of the retained portions
after contracting each added route to a vertex.

| Order | Retained portions |
|---|---|
| $12341423$ | $23,41,42,31$ |
| $12342314$ | $23,42,31,41$ |
| $12341432$ | $23,41,43,21$ |
| $12343214$ | $23,43,21,41$ |

Each row is a connected four-cycle. Expanding and, if
needed, deleting the temporary link gives a single simple
path or cycle, since the routes are disjoint. Hence by
maximality
$$
 l_2^{AC}+l_3^{AC}
 \le d_A(a_1,a_2)+d_A(a_3,a_4)
                     +d_B(b_1,b_4)+d_C(c_2,c_3).
$$
Sum over sliding windows of four in the class. Each
successive spacing on any interval occurs at most three
times. Thus the sum of $AC$ lengths except the first
and last is at most $3n$ **per class**. Discard classes
of size at most three entirely. Apply the same argument
with $A,B$ exchanged to $BC$.
The two singleton classes for $AB$ cost at most two
triples, and each of the other two estimates costs at
most twelve, giving (3).

Now return to the theorem. Make these deletions **before**
reserving every fourth member. Each gap in the subsequent
construction uses at most one route in any fresh component
at a time. Its total length is bounded by the lengths of
its two original segments, the corresponding portion on
$C$, and the sum of all available route maxima among its
fresh members. These portions on each interval are disjoint
in edges between gaps. Thus if $M_i$ is the largest total
choice in gap $i$, including the unchanged traversal, then
$$
                             \sum_i M_i\le27n .                \tag{4}
$$

## Matching differences across gaps

Number the marks from left to right on $A$. In each gap let
$p_i=L_1-L_2$ in (2), so $L_4-L_3=d-p_i$. There are
$s=O(\sqrt n)$ distinct values of $p_i$ by (4), since
$\sum_i |p_i|\le27n$ and $s$ distinct integers have sum of
absolute values at least $\lfloor s^2/4\rfloor$.

For each value of $p_i$ pair its occurrences in order, first
with second, third with fourth and so on. In each pair use
$L_2$ at the earlier occurrence and $L_3$ at the later as
base lengths. Changing both to $L_1,L_4$ respectively adds
$d$ exactly. In unpaired gaps use the unchanged choice.
Any consecutive list of $h$ gaps contains at least
$(h-2s)/2$ whole pairs, because at most two occurrences per
value fail to belong to a whole pair in the list. All those
increments are independent.

Let $z_i$ be the cumulative sum of base lengths up to mark
$i$, starting at zero. These are strictly increasing integers
with span at most $27n$. In the case $d=2$ keep a larger
parity class of $z_i+l_i$. In the case $d=4$ keep a largest
class of $z_i$ modulo four, since every $l_i=2$ there.
Thus for retained marks $i<j$ at index gap $h$ in the
**retained** list, we have simple cycles of every multiple
of $d$ from
$$
               z_j-z_i+l_i+l_j
       \quad\text{through}\quad z_j-z_i+l_i+l_j+h-2s.         \tag{5}
$$
Indeed the first length is a multiple of $d$, and there
are at least $h$ original gaps. An unpaired member of a
pair split by the endpoints simply keeps its base choice.
The closing cost is positive and at most $2\sqrt n$.

## Density increment with variable closing costs

For completeness adapt the
[shifted-bin estimate](../../boundary036/long/DENSITY.md#density-increment).
In a half-open interval of dyadic integer length $L$ starting
at an integer, suppose there are
$q\ge1024(s+\sqrt n+1)$ retained coordinates. Their
density is $q/L\le1$. If one quarter has fewer than $q/8$
marks, another quarter gives a density gain by a factor
at least $7/6$.

Otherwise take the largest power of two $B\le q/64$ and
divide into bins of length $B>q/128$. From each of the
first two quarters except its first two bins, pair each
bin with the one shifted forward by $R-2B$, where $R=L/2$.
The pairs are disjoint. If both bins in a pair had a mark,
their difference would lie strictly between $R-3B$ and
$R-B$, and their index gap would be at least $q/8$ from
the intervening quarter. Since $B>2\sqrt n$ and
$q/8-2s\ge3B$, the multiple $R$ of $d$ lies in (5).
This would give a dyadic cycle. Hence at most $L/(2B)+4$
bins are occupied. Their total length is at most $9L/16$,
so some bin gives at least the desired density gain.

In either case the new interval has dyadic length at least
$q/128$. Start with the smallest dyadic length above $27n$
and let $\rho$ be that length divided by the initial number
$q_0$ of retained marks, assuming there is at least one.
There are at most $\log_{7/6}\rho$ increments. Each loses
at most a factor $128\rho$ in mark count since the density
never decreases. Consequently
$$
               q_0\le O(\sqrt n)(128\rho)^{\log_{7/6}\rho}.
$$
If $q_0\ge n^{3/4}$, taking logarithms gives
$\rho\ge\exp(c\sqrt{\log n})$ for a sufficiently small
absolute $c>0$ and large $n$. Otherwise the desired bound
already holds. Restoring the constant factors and the
$O(\sqrt n)$ exceptional marks proves the theorem.

A family with only two contacts per component has no third
interval for these changes. Also, monotonicity of all three
contact lists does not follow from the number of components.
The estimate concerns the indicated ordered configurations.
