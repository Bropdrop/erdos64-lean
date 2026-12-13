# A length-sensitive rule across different scales

The extension below improves the dependence on the ratio of the
longest to the shortest block. The main changes are to prescribe
turns separately on each length scale and to measure separation of
return positions by the sum of intervening circumferences. The
[return construction](RETURNS.md) still uses at most eight arms.
A density parameter allows for losses when iterating the theorem.

## Statement

Fix integer parameters $j\ge1$, $1\le m\le H$, $p\ge1$. Put
$$
 z=j^2,\qquad \lambda=\frac13+\frac1{60z}.
$$
Assume
$$
         p\le\frac{m}{1000z},\qquad
         m\ge10^{12}j^6\sqrt{H\log_2 H}.                       \tag{1}
$$
Let there be a nonempty finite family of pairwise vertex-disjoint
cycles of lengths in $[m,H]$ in a simple graph. Call them blocks.
Routes are specified simple paths of one to $p$ edges, between
different blocks, with interiors outside all blocks. They may be
directed. An undirected route permits both orientations. In the
directed version the directions restrict choices on the forward
path and the arms only. The graph and the desired cycle are
undirected.

**Theorem.** The graph contains a simple dyadic cycle if the
following hold.

1. Each block of length $M$ has at least $\lambda M$ active
   corners, meaning departure points of routes.
2. For a fixed block of length $M$ and another of length $N$, at most
   $8MN/m^2$ corners of the former have a route to
   the latter.
3. On each block at most one departure corner has a route meeting the interior
   of a given route in an interior vertex of both.

The [flow proposition](FLOW.md) gives this for the subcubic
shortest-first packing with the following sufficient condition.
Write $A,W$ for the numbers of vertices on packed cycles shorter
than $m$ and in $[m,H]$, respectively, and $R=n-A-W$. It suffices
that $W>0$ and
$$
            A+1+(W+A+3R)/p\le (1-2\lambda)W .                 \tag{2}
$$
Indeed the symmetric undirected weight is then at least $\lambda W$.
Deleting blocks of incident weight strictly below $\lambda M$
cannot consume it all. The pair estimate in condition 2 follows
from the same diamond bound in [FLOW](FLOW.md#packing-the-possible-contacts)
using the actual two lengths, since
$8\max(M,N)/\min(M,N)\le8MN/m^2$. Condition 3 is unchanged.

## Independent schedules

Use
$$
 J=\lceil300\log_2 H\rceil,\quad P=1400z+1,\quad Q=10^8 z^2 JH .
$$
In particular $H\ge m\ge1000z$ and (1) makes $m/z$ much larger
than $10^5$. Divide block lengths into classes
$[a,2a)$ for $a=m,2m,4m,\ldots$ up to $H$. The sum of the
class lower bounds $a$ is at most $2H$.

As in [RANGES](RANGES.md), count the incoming route of length $p_i$
with turn $i$, so its two weights are $l_i=p_i+d_i$ and
$u_i=p_i+M-d_i$ for a block of length $M$ and distinct contacts
at shorter distance $d_i$. The increment is $M-2d_i$.
For each class use its own subsequence of turns along the path,
numbering from one in that subsequence. Give each class its own
subset sums and its own resets.

* Except at multiples of $P$ in its class, require
  $d_i\le (1/3-1/(300z))M$. This excludes at most
  $(1/3+1/(150z))M+2$ corners including the arrival corner,
  leaving at least $M/(200z)$ active choices. The contribution
  $u_i-2l_i$ is at least $0.009a/z$.
* At multiples of $P$ in the class, group these multiples
  successively in groups of $J$. Apply the [subset-sum
  rule](RANGES.md#the-subset-sum-rule-tolerates-sparse-sets-of-contacts)
  with step four, window size $w_a=\lfloor a/(200z)\rfloor$,
  density threshold $0.8$ and growth factor $1.01$. The lower
  estimate for $u_i-2l_i$ here is $-2a$.

The second rule also leaves $M/(200z)$ choices. Indeed, if it
did not, the failed increments would form a set $A'$ of size at
least
$$
   \tfrac12(\lambda M-1-M/(200z))
     =M/6+7M/(1200z)-1/2.
$$
For $1\le t<w_a$, the three translates by $0,2t,4t$ all lie in
one parity class on at most $M/2+M/(100z)+1$ positions. This
number is smaller than $3|A'|$. An intersection yields $4t$ as
one or twice a difference of failed increments. The symmetric
difference and window count in the cited proof then give exactly
the same contradiction. At the end of each complete group the
attainable subset sums thus have a dense window of the stated
size, since $1.01^J>1+JH$.

## Runs measured by total length

A consecutive run is long if its turns have total circumference
$T\ge Q$. Let $l=\sum l_i$ and $u=\sum u_i$ over the run. We claim
$$
  u-2l\ge300000zJH,\qquad E=1700zJH,
$$
and every integer congruent to $l$ modulo four in $[l+E,u-E]$
is attainable.

Let $n_a$ be the number of turns in class $[a,2a)$ in the run.
These are consecutive in their class, and
$\sum_a n_a a\ge T/2$. In that class each full group of $P$
consecutive turns contributes at least
$(1400\cdot0.009-2)a\ge10a$ to $u-2l$, and a remainder at
least $-2a$. Summing gives
$$
 u-2l\ge\sum_a(10n_a/P-12)a\ge T/(300z)-24H
       \ge300000zJH .
$$

There are at least $n_a/(PJ)-3$ complete groups of $J$
subset-sum turns of class $[a,2a)$, allowing for the two
ends. Choose one dense window per such group. Within the class
form packets of eight groups whose window residues agree modulo
four, losing at most 28 groups. Thus the sum of the class
parameters $a$ over the **packets** is at least
$$
          \tfrac18\bigl(T/(2PJ)-62H\bigr)>100zH.
$$
Choose packets until their cumulative sum of $a$ first reaches
$100zH$, so it is at most $101zH$.

Each packet gives an attainable progression of step four,
zero modulo four, by pairing its eight windows. Its span is
at least $16(1.2w_a-2)\ge0.08a/z$ by the dense-pair calculation
in [RANGES](RANGES.md#the-interval-conclusion). The total span
is at least $8H$. The selected groups' increments sum to at
most $16J\cdot101zH$, since each increment in a class is at
most $2a$. Partition the remaining increments into zero-sum
sublists modulo four of at most four terms each with at most
three terms left over. Each whole sublist can extend the
progression without gaps in its residue class, because its sum
is at most $4H$. This proves the claim since
$16J\cdot101zH+3H\le E$.

The [combining-runs argument](RANGES.md#combining-runs) applies
verbatim to one to four such runs with fixed other lengths totaling
at most $50H$. If the sum of the lower run weights and those fixed
lengths is zero modulo four, a simple dyadic cycle results whenever
the choices preserve simplicity. Indeed for $1\le k\le4$ the
required inequality is $300000kzJH\ge50H+3k(E+3)$.

## Placing the returns

Use the longest legal path and the definitions of hits, indices,
and truncated arms in [RETURNS](RETURNS.md). Here is the full
change to its spacing argument. At a current block of length $M$,
forbidding an index whose block has length $N$ costs at most
$$
          8MN/m^2+1\le9MN/m^2
$$
active corners, counting both that block and the associated route
interior. Individual blocked routes and single corners can always
be charged as if their cost were $9MH/m^2$ each. Thus one may
exclude any list of items with total charged circumference at
most $10^5 Q$. The lost corners are at most
$$
   9M\cdot 10^5 Q/m^2 < M/(200z)
$$
by (1) and $J\le301\log_2 H$. So a legal departure remains.

At the final block $B_t$ forbid index zero and the last five
indices, or all available ones if there are fewer. Also forbid
each $s\le t-5$ for which the intervening run from $s+1$
through $t-4$ has total circumference below $Q$, counting an
empty run as zero. This is a terminal interval of indices with
total circumference at most $Q+6H$, besides index zero.
Maximality forces a hit with $s\ge1$ and a long run from $s+1$
through $t-4$. In particular there are at least four final blocks.
If those four are odd, reserve the three odd increments at
$t-3,t-2,t-1$ and use the single return exactly as in
[the odd case](RETURNS.md#when-the-last-four-blocks-all-have-odd-length).

Otherwise use the same $4000$ arms from an even block among the
last four. For each old hit $s$ exclude that index and every
index $u$ for which the turn indices strictly between $s$ and
$u$ have total circumference below $Q$. These exclusions cost
at most $2Q+3H$ in circumference per old hit, by summing from
$s$ in each direction and including the two possible endpoint
overshoots. The other exclusions in the [arm
construction](RETURNS.md#many-returns-to-one-even-block) cost
at most $40000H$ in total. Their combined charge is below
$10^5 Q$. The arms still use at most four steps each by
maximality. Every run between successive hits is now long.
The [residue selection and alternating
pairings](RETURNS.md#combining-the-returns) preserve disjointness
and select one simple cycle just as before. The new combining-runs
estimate therefore proves the theorem.

## Why the active fraction must exceed one third

In the abstract theorem, replacing $\lambda$ by $1/3$ would be
false, even with constant route length and just one route per pair
of blocks. For any sufficiently large integer $t$, take $t+1$
disjoint cycles of length $t$. In each cycle assign its $t$ corners
bijectively to the other $t$ cycles. For each pair of cycles add
the edge between their mutually assigned corners. Now replace
**every** edge by a path of three edges, using fresh internal
vertices for every path.

The subdivided cycles are blocks of length $M=3t$. Their connecting
paths have length three, have disjoint interiors and use exactly
$t$ corners on each block. The pair bound holds since each target
uses just one corner. The intersection condition holds as well.
For any fixed $j$ take $m=H=3t$ and $p=3$. Inequality (1) holds
once $t$ is large enough. But every simple cycle uses each
subdivided edge it meets in full, because the new internal vertices
have degree two. All cycle lengths are therefore divisible by three.

This control concerns the route hypotheses alone. The internal
degree-two vertices violate the degree condition of the subcubic
packing argument. Any improvement at this threshold must exploit
additional structure.
