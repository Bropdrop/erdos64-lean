# Closing at the small end of an unbalanced family

This completes the [positive-density theorem](DENSITY.md).
The links all have length $L$. Left blocks have circumference
$M\in[m,2m)$, all in the same residue modulo $4L$. Each right
sector is a path on at most $h$ vertices, with contact coordinates
all equal modulo $D$. Distinct such sectors are disjoint even
when they lie on the same block. Travel within one uses the
ordinary interval of length at most $h$, hence of length zero
modulo $D$. We will never use a whole right block.

## 5. A longest path ending on the left

Use a longest alternating path
$$
                  B_0,S_1,B_1,\ldots,S_t,B_t
$$
of distinct left blocks $B_i$ and distinct right sectors $S_i$,
with a retained link at each step. At internal left blocks follow
the [turn rule](DENSITY.md#4-a-rule-for-turns-on-the-left).
At a sector one may depart by any other retained link. A path
with $t\ge1$ exists since $\rho>1$ and a sector has at most one
link to any given left block. Write $R=B_t$ for the pivot.
At $R$ the next left turn still has at least $\gamma h$
possible departures. They lead to distinct right sectors.

There are two cases. In one case at least half of these
departures go to sectors already on the path. Keep the links
themselves as arms ending in $S_i$, with index $i$. In the
other case at least half go to fresh sectors. An arm then uses
its departure link, travels in that fresh sector and follows any
other link there. The latter must go to an earlier left block
$B_i$ by maximality, since it cannot go back to $R$. Give this
arm index $i$. Each such fresh sector offers at least $\rho-1$
distinct possible indices. The fresh sectors of the different
arms are disjoint.

In either case we can take as many arms as any prescribed
constant depending on $\delta,L$, all of the same type, with
$1\le i\le t-1$ and indices separated by at least
$H=\lceil\sqrt m\rceil$. For old sectors, start with at least
$\gamma h/2$ distinct indices. For fresh sectors, choose the
index greedily for each arm. Excluding $0,t$ and the indices
within $H$ of each earlier choice costs only $O(H)$ indices,
whereas both $\gamma h/H$ and $\rho/H$ tend to infinity.
In particular the bounds on $m$ are uniform in $t$ and in
the number of blocks.

## 6. The return residue

Take the short arc of length $d_i$ at each internal $B_i$, and
write $q_i=M_i-2d_i$ for the increment. Let $F_i$ be the path
length from the departure on $B_0$ to the departure on $B_i$,
for $0\le i<t$. Thus
$$
                      F_i-F_{i-1}\equiv 2L+d_i\pmod D .
$$
Call the incoming and outgoing contacts at $B_i$ the arrival
and departure. For every arm record its pivot contact coordinate
modulo $D$ and $F_i,d_i,q_i$ modulo $D$.

**Fresh sector.** Its arm has length $2L$ modulo $D$ and ends
at a third contact $y_i$ of $B_i$. Take the unique one of the
two arrival-to-departure arcs through $y_i$. Split it at $y_i$,
with lengths $a_i$ from the arrival and $b_i$ to the departure.
Record $a_i,b_i$ modulo $D$ and the bit $e_i$ such that
$$
                    a_i+b_i=d_i+e_iq_i .
$$
Here $e_i$ is local to this section. An earlier arm at index
$i$ and a later one at $j$ join their pivot contacts by going
through $b_i$, then the forward path to the arrival on $B_j$,
then $a_j$ and the second arm in reverse. With identical records
this length is
$$
    4L+b_i+(F_j-d_j-F_i)+a_j
           \equiv 4L+e_iq_i\pmod D .                           \tag{1}
$$

**Old sector.** The first arm at $S_i$ continues along its
interval toward $B_i$ and reaches the departure on $B_i$ at
cost $2L+d_i$ modulo $D$ from the pivot. The other arm at $S_j$
can reach the departure on $B_{j-1}$ going backwards at cost
$2L$ modulo $D$. With identical records the joined length is
$$
  2L+d_i+(F_{j-1}-F_i)+2L
                  \equiv 2L\pmod D .                           \tag{2}
$$
These paths use only the indicated parts of the two sectors.
The untraversed parts of the original through-path are discarded.

There are at most $2D^6$ records. Start with at least
$2D^6(D+1)((2D-1)^2+1)$ spaced arms. Among those with one common
record in increasing index order retain every $(D+1)$-st, so
between any two retained arms are at least $D$ of the same
record. Of the retained arms choose $2D$ whose actual pivot
coordinates are strictly monotone. Indeed, without such a
subsequence the longest increasing and decreasing subsequence
lengths ending at each entry would be distinct pairs in
$\{1,\ldots,2D-1\}^2$. The coordinates are distinct because
the links are disjoint.

Pair consecutive chosen arms. In (1) when $e_i=1$, switch the
arcs on $D-1$ of the intervening blocks of the same record.
These are genuine internal turns of the joined path, and their
unused arms play no part in it. This adds $(D-1)q_i$ modulo $D$.
Thus each joined path has length congruent to
$$
                  z=4L \text{ for (1)},\qquad
                  z=2L \text{ for (2)} .                       \tag{3}
$$
The ability to split the arc through a third contact, *then*
cancel its excess on other blocks, is what fixes the odd
residue. Arbitrary return lengths would not give (3).

## 7. Correcting the power of two in the modulus

Write $D=2^v b$ with $b$ odd and $z=2^s$. Fix a residue $r$
modulo $D$ given by
$$
                  r\equiv0\pmod {2^v},\qquad r\equiv z\pmod b .
$$
All sufficiently large powers $2^a$ with $a\equiv s$ modulo
the order of two modulo $b$ have this residue. For $b=1$ take
the order to be one. This period is at most $D$ by finiteness
of the group of units.

* If the pivot circumference $M_t$ is divisible by $4L$, take
  $1\le k\le D$ with $kz+M_t\equiv r\pmod D$. This is possible
  because $z\mid 4L\mid D$ and $z$ divides $r-M_t$.
  Use the first $k$ pairs. On the pivot join contact two to
  three, four to five and so on, and the last back to the first,
  in the cyclic direction given by the monotone list. These
  arcs total $M_t$ modulo $D$ since the omitted intervals from
  each odd to its following even contact do not wrap and have
  length zero modulo $D$.
* Otherwise take just one pair and close on the nonwrapping
  interval on the pivot, of length zero modulo $D$. Write
  $u=\nu_2(M_t)<\nu_2(4L)$. Every internal left increment
  $q_i$ is congruent to $M_t$ modulo $4L$, because all left
  circumferences agree and $4L\mid d_i$. Thus
  $\nu_2(q_i)=u\le s$. Among the at least $H-1$ strict internal
  turns, even after removing at most $D-1$ earlier switches, at least $D$ have the
  same residue $q$ modulo $D$ for large $m$. Now
  $\gcd(q,D)\mid r-z$. Its odd part divides $b$, and its
  power-of-two part divides $2^s$. Choose $0\le l<D$ with
  $lq\equiv r-z\pmod D$ and switch $l$ of those turns.

In either case we now have **one simple cycle** congruent to
$r$ modulo $D$. Each joined path visits an interval of the
original path in order, with distinct blocks and disjoint
sector intervals. Its two end pieces use only the hit entities
and the specified arms. Intervals for separate pairs are
disjoint, fresh sectors are distinct and avoid all old sectors,
and no link can be reused. The pivot is outside these paths
except for their distinct endpoints. In the first case the
chosen pivot arcs are vertex-disjoint and the alternating
pairings visit the contacts successively in one circuit. In the
second case a single arc closes the path. Interior turns can
still take either arc independently. Blocks and links not used
by the cycle impose no restriction on simplicity.

## 8. Hitting a power exactly

Let $N$ be the total number of left turns **strictly** between
the two indices in each used pair, summed over pairs. Thus
$N\ge H-1$. Freeze the at most $D^2+D$ switches above and both
ends of every interval. Use the short arc at all other turns
for the baseline length $A$. Let $Q$ sum the remaining free
increments on those $N$ turns, excluding frozen ones. Then
$$
 A\equiv r\pmod D,\qquad
 A\le N(2h+2L)+O_D(m),\qquad
 Q\ge (N-D^2-D)(m-2h).
$$
Indeed charge each strict internal turn its short arc and the
incoming two links and sector, apart from a bounded number of
end pieces and switches. Even the longest left arc is below
$2m$ and no right interval exceeds $h$.

The free increments attain every multiple of $D$ in
$[E,Q-E]$ for some $E=O_{\delta,L}(m\log m)$, uniformly in $N$.
To see this, there are arbitrarily many complete runs of $J$
free turns from section 4 as $m$ grows. At most two partial runs
per pair and a bounded number of runs with switches are lost,
and $N/J\to\infty$. Select $2P+D$ complete runs where
$P=\lceil 200/(\alpha\varepsilon)\rceil$, and choose one dense
window per run. Keep at least $2P$ runs whose window residues
sum to zero modulo $D$. Repeatedly take a nonempty zero-sum
sublist of length at most $D$ by comparing $D+1$ prefix sums,
until fewer than $D$ residues remain.

Pair $2P$ of the kept windows and take any one occupied value
in each additional kept window. In window coordinates
$0,\ldots,w-1$ the sum of the two occupied sets in each pair
contains every integer from $\lfloor0.4w\rfloor$ to
$2w-2-\lfloor0.4w\rfloor$. Each such integer had more than
$0.4w$ representations before losing fewer than $0.4w$
positions in total. Thus each pair gives a progression of
span at least $Dw$ for large $w$. Together the progressions
give consecutive multiples of $D$ over span at least
$PDw\ge2mD$. All increments in these kept runs sum to at
most $2m(2P+D)J$.

For every remaining free increment, including those in discarded
runs, use the same prefix-sum argument to group all but at most
$D-1$ into sublists of at most $D$ summing to zero modulo $D$.
Each whole sublist can be optionally added and shifts by at most
$2mD$. The progression therefore extends with no holes. The
endpoint loss is at most $E=2m((2P+D)J+D)$, as asserted.

Finally $E/(Nm)\to0$ uniformly. For large $m$,
$$
 A+E\le 4\varepsilon Nm,\qquad
 A+Q-E\ge Nm/2 .
$$
Their ratio exceeds $2^D$. Starting above $A+E$ we therefore
meet a power of two with the prescribed exponent residue before
$A+Q-E$. The exponent is at least $\max(2,v)$ for large $m$.
Its difference from $A$ is an attainable multiple of $D$.
The simple cycle with those arc choices proves the theorem.
