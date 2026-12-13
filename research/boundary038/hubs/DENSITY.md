# A subquadratic bound for mixed close intervals

Use the [close-interval setting](CLASSIFY.md) and suppose
also that $G$ has no simple cycle of length 16 or 32.
In particular the argument applies to a dyadic-free graph.
For a family of disjoint mixed intervals we have the bounds
$$
                44t^{3/2}\quad\text{on a terminal path},
       \qquad   88t^{3/2}\quad\text{on a longest even cycle}.
$$
Thus the same bounds can replace $t(t-1)$ and $2t(t-1)$
respectively in the marking costs there. The argument uses
an ordered bipartite graph on the reserved sets. All cycles
in that auxiliary graph will be checked for compatibility
before making any simultaneous replacements.

## When does a switch give one path or cycle?

Choose one ordered pair of distinct colors for each mixed
interval as in the [two-interval proof](CLASSIFY.md#switching-two-intervals-of-different-colors).
Partition the $t$ colors randomly into rows and columns,
independently with equal probability. Keep intervals starting
at a row and ending at a column. Some partition keeps at
least a quarter. In the even-cycle case keep in addition
a larger class according to the bit from that proof, namely
the parity of interval length plus the depths of both leaves.
The retained intervals are edges of a **simple** bipartite
graph by the two-interval proof. Give them their circular
order along $P$. In the path case this just means treating
the last as followed by the first.

Select edges forming a simple bipartite cycle of length
$m=4$ or $8$. Each used row and column occurs twice.
Connect the two corresponding starts by their row tree
path, and each pair of ends by their column tree path.
These $m$ paths have pairwise disjoint interiors off $P$.
Remove the $m$ short intervals, retaining each endpoint.

Write $\sigma$ for the successor permutation of the $m$
edges in their circular order. On this set let $R$ pair
edges sharing a row and $Q$ pair edges sharing a column.
Identify each retained portion from an end to the next
start with its start. On a terminal path the last suffix
and first prefix are treated as joined by a temporary link
between the terminals. The resulting graph on the starts
has two perfect matchings
$$
                             R,\quad \sigma Q\sigma^{-1}.
$$
Indeed the end of edge $w$ is identified with the start of
$\sigma(w)$. A switch works exactly when these matchings
together are connected, since expanding the portions then
gives a single simple cycle, or a simple terminal path after
removing the temporary link.

A working switch is impossible. In the cycle case it preserves
parity, since the parity change is the sum of $m$ equal bits.
It adds at least $2m$ edges and removes at most $2m$. A
strict increase contradicts maximality. In equality the
tree paths together with the **removed** intervals form a
simple cycle of length $4m$, forbidden by hypothesis. They
form one cycle because they follow the selected bipartite
cycle, and all removed intervals were disjoint.

## The order forced on a complete two-by-many subgraph

For a four-cycle label its edges $a,b,c,d$ in cycle order,
so $R=(ab)(cd)$ and $Q=(ad)(bc)$. Up to reversal and rotation
the possible circular orders and the resulting second matching
are as follows.

| Order | $\sigma Q\sigma^{-1}$ |
|---|---|
| $abcd$ | $(ab)(cd)$ |
| $abdc$ | $(ad)(bc)$ |
| $acbd$ | $(ac)(bd)$ |

Reversal gives the same matching for four positions, since
a half-turn preserves every matching. Two distinct perfect
matchings on four vertices give a connected graph. Therefore
each four-cycle must occur in its cycle order.

In particular take two columns $c,d$ with common rows.
Write $c_i,d_i$ for their edges on row $i$. After numbering
these rows their order on the circle is
$$
               c_1,c_2,\ldots,c_l,d_l,\ldots,d_2,d_1.       \tag{1}
$$
To see this, start with any row $i$. Every other pair
$c_j,d_j$ lies entirely on one of the two arcs between
$c_i,d_i$. On the arc from $c_i$ to $d_i$ they occur with
$c_j$ first, and on the other arc with $d_j$ first. Each
assertion follows from the four-cycle order. On each arc
all pairs must be nested, since disjoint or interleaved
pairs with the same first column violate that order.
This proves (1). The identical assertion holds with rows
and columns exchanged.

## Typical pairs of columns

For two rows with $k$ common columns, number those columns
so the order reads
$$
                    A_1,\ldots,A_k,B_k,\ldots,B_1,          \tag{2}
$$
where $A_s,B_s$ are the edges on the first and second row.
Flag a pair of common columns, of ranks $v<u$, if
$$
                    v=1,\qquad u=k,\qquad\text{or}\qquad u-v\le2 .
$$
At most $4k$ pairs are flagged for these rows. Reversing
the ranks leaves the test unchanged.

Suppose two columns $c,d$ have four common rows, numbered
$0,1,2,3$ as in (1), for which the column pair is unflagged
on all six row pairs. Use (2) for rows $i<j$ among these
four, placing row $i$ first. The order $c_i,c_j,d_j,d_i$
forces $c$ to have the higher rank $u$ and $d$ the lower
rank $v$. It follows that

* for rows $0,1$ there is a column $x$ of rank above $u$,
  so $c_0,x_0,x_1,c_1$ occur in that order on the arc
  from $c_0$ to $c_1$,
* for rows $2,3$ there are at least two columns between
  ranks $v,u$. Choose one $y\ne x$. Its edge $y_2$
  lies on the arc from $d_2$ to $c_2$, and $y_3$ lies
  on the arc from $c_3$ to $d_3$.

Ranks here are local to the indicated two rows. All arcs
are taken in the fixed circular direction. The four distinct
columns give an eight-cycle with edges named as follows.

| Name | $a$ | $b$ | $c'$ | $d'$ | $e$ | $f$ | $g$ | $h$ |
|---|---|---|---|---|---|---|---|---|
| Edge | $c_0$ | $x_0$ | $x_1$ | $c_3$ | $y_3$ | $d_2$ | $d_1$ | $y_2$ |

Suppress the primes in the following calculation. We have
$R=(ab)(cg)(de)(fh)$ and $Q=(ad)(bc)(eh)(fg)$.
The order without $h$ is $abcdefg$. The edge $h$ lies
between $f$ and $d$ going through $g,a,b,c$, since
$d_2,y_2,c_2,c_3$ occur in that circular order. The
table gives every insertion slot, with a tour alternating
$R$ and $\sigma Q\sigma^{-1}$ starting at $a$.

| Order | Tour |
|---|---|
| $ahbcdefg$ | $abfhedcga$ |
| $abhcdefg$ | $abedhfcga$ |
| $abchdefg$ | $abedfhcga$ |
| $abcdefhg$ | $abedcgfha$ |
| $abcdefgh$ | $abedcghfa$ |

Every tour proves connectedness. This contradiction rules
out four such common rows.

## Counting the flags

Let $k$ range over common-column counts for unordered row
pairs, and $l$ over common-row counts for unordered column
pairs. Put
$$
           B=\sum k,\qquad T=\sum\binom{k}{2}=\sum\binom{l}{2},
$$
where the equality counts complete two-by-two subgraphs.

For two columns with $l\ge4$ common rows every four of those
rows contain a flagged pair for the columns. Since a row
pair lies in $\binom{l-2}{2}$ four-sets, at least
$\binom{l}{2}/6$ row pairs are flagged. For $l<4$ we simply
use $\binom{l}{2}\le3$. The total number of flags is at most
$4B$, so
$$
            T\le24 B+3t^2,\qquad
            B^2\le t^2\sum k^2=t^2(2T+B)\le t^2(49 B+6t^2).
$$
Thus $B\le50t^2$. If the number of retained edges is $M$,
summing the squared column degrees gives $2B+M$. By
Cauchy–Schwarz again,
$$
                         M^2\le t(2B+M),
               \qquad    M\le11t^{3/2}.
$$
Restoring the factor of four or eight proves the bounds.
Greedy interval piercing gives the corresponding marking
costs just as in the close-interval theorem.
