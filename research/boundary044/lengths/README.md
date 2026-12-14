# A four-position test for variable closing lengths

The [interval construction](../../boundary043/CAPS.md) has positions
$0=z_0<z_1<\cdots<z_m$ in integer travel distance. Write
$D_{ij}=z_j-z_i$ for $i<j$. A short cap is useful for
placing a power of two. **A cap of arbitrary length is also
useful if its available lengths reach nearly twice their
minimum**, even when most intermediate lengths are missing.

## Finite theorem

At position $i$ take a nonempty finite list $S_i$ of positive
integer closing lengths with one parity. Put $r_i=\min S_i$.
Assume that for each $i<j$, each $s\in S_i$, $s'\in S_j$,
and $0\le t\le j-i$ integral, the lengths
$$
                     D_{ij}+s+s'+2t                             \tag{1}
$$
are even and realized by simple cycles. The choices for
different pairs need not coexist on one cycle.

Fix nonnegative integers $B$ and $G$, with $G\ge1$. Count
$q$ positions satisfying both tests
$$
          2r_i-\max S_i\le B,\qquad
          \text{each consecutive gap in }S_i\text{ is at most }2G .
$$
The gap test is automatic on a singleton. One may discard
options before applying the tests. Put $H=B+G+1$,
$N=z_m+1$ and, for $q>0$, $\rho=N/q\ge1$. In a dyadic-free
graph we have
$$
           q\ \le\ 1024(R+1)(512\rho)^{\log_{7/6}(4\rho)},
       \qquad R=\lceil1024H\rho^2\rceil .                       \tag{2}
$$
In particular $q\le H\exp(O(\log^2(2\rho)))$ with an
absolute constant. The theorem applies on any subinterval
by translating positions.

For example, if mean travel is bounded and a fixed positive
fraction of positions pass the tests, then $B+G=\Omega(m)$.
Thus even gaps growing sublinearly in $m$ are allowed
when forcing a power with sublinear shortfall from doubling.
For fixed $B,G$ and a fixed positive passing fraction,
mean travel is at least $\exp(\Omega(\sqrt{\log m}))$.
These conclusions require no bound on any $r_i$.
Taking only one option recovers the short-cap case.

## The four-position obstruction

Take two passing positions $i<j$ separated by at least $G$
indices. For $L_{ij}=r_i+r_j+D_{ij}$, all even lengths
from $L_{ij}$ through the following even upper bound occur
whenever the bound is at least the lower endpoint.
$$
                  2L_{ij}-D_{ij}+2(j-i)-2B .
$$
Indeed start at both minima and move through the first
list and then the second, by steps at most $2G$. At every
step the travel choices in (1) fill an even interval of
width $2(j-i)$, so these intervals overlap.

Restrict now to passing marks with $r_i\ge R$ within
one travel interval of length $R/16$. Let $P_{ij}$ be
the largest power of two strictly below $L_{ij}$. It is
at least $R$, since $L_{ij}>2R$. Dyadic exclusion puts
$2P_{ij}$ strictly above the displayed upper bound. Hence
$$
           0< e_{ij}=L_{ij}-P_{ij}
                       < D_{ij}/2+B-(j-i) .                    \tag{3}
$$

Take four such positions $a<b<c<d$ with $b-a,d-c\ge G$.
Compare pairs $ac,bd$ with $ab,cd$. The difference of the
two sums of lower lengths equals $2D_{bc}$, since the four
closing costs cancel. The corresponding difference of the
two sums of powers is a multiple of the smallest of the
four powers, hence either zero or of absolute value at least
$R$. Yet its absolute value is at most
$$
                    2R/16+4(R/32+B)<R
$$
by (3) and the choice of $R$. Thus the two power sums
are **exactly equal**. It follows that
$$
  2D_{bc}=e_{ac}+e_{bd}-e_{ab}-e_{cd}
         < (D_{ad}+D_{bc})/2+2B,
   \qquad D_{bc}<D_{ad}/3+4B/3 .                               \tag{4}
$$
No comparability of the four cap lengths was used.

Whenever at least $2G+2$ such marks remain, take the two
extremes and the positions $G$ marks in from each end.
Removing $G$ marks from each end leaves a span bounded
by (4). After $k=\lceil\log_3(R/H)\rceil$ removals the
span is at most $R/3^k+2B\le3H$, or we stopped earlier
with at most $2G+1$ marks. Integer spacing bounds the
original count by
$$
                       2Gk+3H+1\le24\rho H .
$$
Here $R/H\le1025\rho^2$, so $k\le 8+2\log\rho\le10\rho$
with natural logarithm in the last estimate.

## Counting all passing positions

If $N\le R$ the result is immediate. Otherwise cover
$[0,N)$ by at most $17N/R$ intervals of length $R/16$.
The number of passing marks of minimum length at least $R$
is at most
$$
                  17(N/R)\,24\rho H < q/2.
$$
For the remaining $q_0>q/2$ use the minima alone. The
[shifted-bin proof](../../boundary043/CAPS.md#either-expensive-travel-or-expensive-closing-paths)
works verbatim with $R$ replacing $\sqrt h$. In detail,
in an interval of dyadic length $L$ with
$n\ge512(R+1)$ such marks, if any quarter has fewer than
$n/8$ then some quarter has at least $7n/24$. Otherwise
partition into bins of dyadic length $A$ with
$n/128<A\le n/64$. Translate bins from the first half
by $L/2-2A$, omitting the first two bins of each quarter.
The two bins in each pair lie two quarters apart. If both were
occupied, the travel difference would be strictly between
$L/2-3A$ and $L/2-A$, with index gap at least $n/8$.
Since $2R<A$ and $3A\le2(n/8)$, (1) would include $L/2$.
So the occupied bins have total length at most
$L/2+4A\le9L/16$.

Either way there is a subinterval of dyadic length at
least $n/128$ with density increased by a factor $7/6$
or more. Start with a dyadic length at most $2N$ covering
the marks. The density begins above $1/(4\rho)$ and cannot
exceed one. Each step retains at least a $1/(512\rho)$
fraction of the marks, and at most $\log_{7/6}(4\rho)$
steps are possible. The stopping count is below $512(R+1)$,
which proves (2).

## How to use bypasses on actual caps

Keep the two-path linkages of packet 043. Each closing
path may be replaced by simple paths with the same endpoints
whose interiors avoid all travel alternatives and all
options at other positions. At a gate the enclosing two paths
and two selected caps are then one simple cycle, independently
of a permutation of the two travel paths. Alternatives for
the **same** cap may intersect freely.

For instance, take a cap of length $r$ with disjoint
subpaths admitting private detours. Suppose replacing
all those subpaths adds at least $r-B$ edges, with each
increase positive and at most $G$. Assume every combination
is simple and satisfies the preceding disjointness conditions,
as holds for detours with mutually disjoint interiors off
the cap and off the rest of the construction. Group odd
increases in pairs, discarding at most one. Apply each
group and each even increase in succession. The successive
lengths have the original parity, gaps at most $2G$ and
reach at least $2r-B-G$. Thus the theorem applies with
shortfall bound $B+G$. More generally one only needs a
sequence of same-parity reroutings with absolute length
change at most $2G$ per step between two lengths $r$ and
at least $2r-B$. Sorting the lengths cannot leave a larger
gap. This version does not require independent detours.

[Examples](CONTROL.md) show the linear shortfall at bounded
mean travel is sharp, even with local moves of size two.
The existence of sufficiently many such moves in caps of
minimum-degree-three graphs is open.

## Polynomial strengthening for extra travel choices

Suppose in addition that there are $0<\delta\le1$ and
an integer $K\ge1$ such that for $j-i\ge K$ all lengths
$$
              D_{ij}+r_i+r_j+u,\qquad
              u\text{ even},\quad 0\le u\le\delta D_{ij}
$$
occur as simple cycles. Then
$$
 q\le 2048(R+K+1)\delta^{-1}
                (128/\delta)^{\log_{7/6}(4\rho)} .
$$
Thus for fixed $\delta,B,G,K$ and a fixed positive fraction
of passing positions, mean travel must grow at least as a
positive power of $m$.

Indeed the long-cap estimate is unchanged. For the short
marks run the same quarter argument while the count is at
least $1024(R+K+1)/\delta$. This time choose a dyadic
bin length $\delta L/128<A\le\delta L/64$. Then $A>2R$.
Two occupied paired bins give gap at least $K$ in indices
and travel difference $D>L/2-3A>L/4$. The extra even
increase needed to hit $L/2$ is positive and less than
$3A<\delta D$. The same density gain now keeps a fraction
at least $\delta/128$ of the marks at each step, giving
the stated inequality.

One sufficient input uses the two original travel lengths
per section and further same-parity options with gaps at
most $K$ and total gain at least $\delta D$ above the lower
costs. Require these further gains to be simultaneously
available with the original binary changes, independently
between sections, at the fixed gates. Increase the further
options one at a time to their maxima. The original changes
supply overlapping even intervals of width $2(j-i)$ at
every step. Only intervals with $j-i\ge K$ are needed.
