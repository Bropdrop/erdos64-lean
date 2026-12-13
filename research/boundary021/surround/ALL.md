# Nonalternating repetitions, without a length bound

Use the [four occupied positions](../../boundary020/four/README.md)
with a simple graph of two-edge links. Use the prescribed pairing
$12,34$ at each pentagon.

**Theorem.** Suppose that on each prescribed circuit no two repeated
pentagons have alternating visits. Then the host contains a simple
cycle of power-of-two length. Circuit lengths are arbitrary, and
intersections between different circuits are unrestricted.

Assume failure. Call a simple prescribed circuit ordinary. If all
circuits are ordinary, the [switching theorem](../../boundary020/four/README.md)
with its [large](../../boundary020/four/LARGE.md) and
[small](../../boundary020/four/SMALL.md) cases gives the result.
Split the repeated circuits as in [TREE.md](TREE.md). Each splits
into one center of order $m$ with two far turns, both at attachments,
and two all-near leaves. Put $Q=3m+1=4^a$ with $a\ge2$. Each
leaf of order $l$ satisfies
$$
                   3(l+m)=B+\delta,\qquad
             B\ge2Q,\qquad \delta\in\{1,2\}                \tag{1}
$$
for a power of two $B$. Thus $l\ge m+1\ge6$, and
$l\equiv1$ or $6\pmod{16}$.

Use the [switching formula and proof of simplicity](README.md#the-available-rings).
It applies unchanged at arbitrary orders. In a connected selection
of total order $N$, let $e$ count all pentagons shared by two selected
rings, $f$ count the remaining far turns at single visits and $j$
count switches between straight pairs. Rejoin every selected
center-leaf attachment by short edges and use the switches to
complete a spanning tree. The available simple cycles have lengths
$$
     3N+j+f+3x+y,\qquad 0\le x\le N-2e-f,\quad 0\le y\le f.  \tag{2}
$$
In particular if $f\ge2$ we obtain every integer from $3N+j+f$
through $6N+j-f-6e$.

## A contact with a center

Ordinary and leaf rings are near rings. They have at most two
common pentagons per pair, with even orders summing to 10 modulo 16
if there are two, by the [two-contact argument](README.md#contacts-of-near-rings).
Here and below a *free contact* is a meeting of the two straight pairs,
away from the attachments. The only contacts between distinct
split rings of the same prescribed circuit are their attachments.

A near ring $U$ of order $s$ meeting a center $P$ of order $m$
at a free contact has at most four meetings with $P$. Cut $P$
at its two far turns into two simple near paths. Apply the
[path bound](../../boundary020/four/PATH.md) to each with $U$.
The rings have no links in common. Switch $U,P$ once, and let
$W=3(s+m)$. With $e\le4$ meetings, $j=1$ and $f=2$, formula
(2) gives $[W+3,2W-1-6e]$. Hence the largest power of two $D$
strictly below $W+3$ satisfies
$$
                        W-12\le D\le W+2.                   \tag{3}
$$

**No leaf meets another center.** Suppose $U$ is a leaf with its
own center $A$ of order $a$ and let $T=3a+1$. Use (1) at $A$,
so $W=B+\delta+Q-T$. Since $W\ge33$, (3) gives $D\ge21$.
Thus $D,B,Q,T$ are divisible by 16, and
$-11\le D-B-Q+T\le4$ forces $D=B+Q-T$.
But $D-Q=B-T>0$ is a difference of powers of two, whose smaller
power is determined by the exact power of two dividing the difference.
So $Q=T$ and $m=a$.

Now take $U,A,P$ together, rejoin $U,A$ and switch $U,P$.
All meetings besides the rejoined attachment are on the $m-2$
free positions of $P$ (counting positions along its ring), so
$e\le m-1$. Here $j=1$, $f=3$ and $3N=B+\delta+Q-1$.
The interval
$$
                 [B+\delta+Q+3,\ 2B+2\delta+2Q-4-6e]
$$
contains $2B$ by $B\ge2Q$, $Q\ge16$, a contradiction.

## The longest ordinary ring

Let $l$ be the greatest leaf order. We show that every ordinary
ring has order at most $l+3$.

Suppose an ordinary ring $U$ of order $s>l+3$ meets a center
$P$ of order $m$. Use (3) there. For either of the leaves of $P$
of order $b$ with parameters $B,\delta$ from (1) we have $D>B$.
Indeed $D\le B$ would give $3(s-b)\le12-\delta\le11$.
Thus each $B\le D/2$ and each $3b\le D/2-Q+3$.

* If $D\equiv1\pmod3$, select $U,P$ and one of those leaves.
  Rejoin that leaf and switch once between $U,P$. Now
  $3N=W+3b$, $j=f=1$, $e\le4+1+2=7$.
  Taking $y=0$ gives every number congruent to two modulo three
  in $[W+3b+2,2W+6b-6e-1]$. The lower endpoint is at most
  $D+12+D/2-Q+5\le2D$. Since $D\le W+1$ by its residue,
  the upper endpoint reaches $2D$ if $b\ge8$.
  The only smaller possibility is $b=6$, which requires $m=5$,
  so $e\le3+1+2=6$. The only possible failure is $D=W+1$ and
  $e=6$. But $D=3s+16$ would give $s\equiv0\pmod{16}$, whereas
  $e=6$ requires two meetings with the leaf, giving
  $s+6\equiv10\pmod{16}$. This is impossible.
* If $D\equiv2\pmod3$, take both leaves of orders $b,c$ with
  $U,P$, rejoining both and switching once between $U,P$.
  Here $j=1$, $f=0$, $e\le4+2+2+2=10$. Formula (2)
  gives every number congruent to one modulo three between
  $W+3(b+c)+1$ and $2W+6(b+c)+1-6e$. These bounds include
  $2D$, since $W+3(b+c)+1\le2D+19-2Q$ and $b+c\ge12$.

Thus no such ordinary ring meets a center. If one existed, take
a longest ordinary ring. Its order is at least ten, every contact
is with a near ring of at most its own order, and the local
[large-order proof](README.md#ordinary-rings-of-arbitrary-length)
applies. As there, the neighboring leaves have no selected
attachment, and the incidence bound on their other contacts needs
only their orders. This finishes the bound.

## A largest leaf with one missing neighbor

If $l=6$, all repeated circuits have a center of order five and
two leaves of order six. This case was [proved separately](README.md).
Thus take $s=l\ge17$. Use a largest leaf as the central ring of
the [large-order argument](../../boundary020/four/LARGE.md).
We detail the changes because it has only $s-1$ free contacts,
and its neighbors may be slightly larger.

All these contacts are with near rings, of orders $3\le u_i\le s+3$.
All intersections among these rings are free contacts. Their
multiplicities with the chosen leaf are $m_i\in\{1,2\}$,
$\sum m_i=s-1$, so the number $n$ of neighbors is at least
$\lceil(s-1)/2\rceil\ge8$. All doubled contacts join even orders
with odd sum of half-orders. In particular they form a bipartite
graph. For the chosen leaf and any $j$ distinct neighbors switch
each neighbor to the leaf. The lengths are given by (2) with $f=0$.

As in (2) and (3) of the large-order proof we have, for one
$L=(4^a-1)/3\ge21$ and all distinct neighbors,
$$
           L+1\le s+u_i\le2L+1,\qquad s+u_i+u_h\ge2L+1.     \tag{4}
$$
Indeed the pair proof uses only the two-contact restrictions.
The $L$ from the smallest pair works for all, because
$s+3\le2L+1$ implies $s+u_i\le2s+3\le4L-1$, still below
the next range. For triples the same five-internal-edge bound
applies, with $N\ge L+e$ as there. We now obtain $3s\ge2L-5$
from the triple bound.

Write $g_i=u_i-m_i\ge2$. For a uniform set $S$ of $j$ neighbors,
the incidence estimate stays
$$
  \mathbb E(N-e)\ge s+\left(1-\frac{j-1}{2(n-1)}\right)
                           \mathbb E\sum_{i\in S}g_i.        \tag{5}
$$
Indeed each neighbor has at most $g_i$ contacts with the others,
and these contacts are counted twice. The
[four-neighbor argument](../../boundary020/four/LARGE.md#four-neighbors)
therefore still gives
$$
              N\ge4L+1\quad(j=4),\qquad s\le(4L+3)/3.      \tag{6}
$$
To check the hypotheses, when $w=2L-s\le12$, we still have
$s\ge30$, $n\ge15$, and (4) gives both $u_i\le w+1$ and
$\sum_{i\in S}g_i\ge\max(8,2w-6)$ for $j=4$. When $w\ge13$
only the doubled-contact bound and (4) are needed.

For five neighbors $N\le10L+5-4s\le8L+1$ by $3s\ge2L-5$
and $L\ge21$. Averaging (6) gives
$N\ge(5(4L+1)-s)/4\ge14L/3+1$.
If $N-e\ge4L+1$, formula (2) reaches $24L+8$. Since $e\le24$
by bipartiteness of doubled contacts, this settles $L\ge85$.

Finally $L=21$ implies $17\le s\le29$. By the leaf residues,
$s=17$ or $22$. We have $n\ge16$ in either case.

* At 17 there are no double contacts.
* At 22 the only doubled sums are 26 and 42. Two of sum 26
  and any two further neighbors would give
  $N\le22+8+2(22+3)=80$, against (6). Five of sum 42 have
  identical orders 20, so no mutual contacts are doubled.
  They give $N=122$, $e\le20$, sufficient. This leaves at
  most five doubled neighbors, so $n\ge21-5=16$.

Apply (5) to five neighbors, using (6) averaged over the four-element
subsets and the expected sum $5(s-1)/n$ of the multiplicities.
Then
$$
 \mathbb E(N-e)\ge s+\left(1-\frac{2}{n-1}\right)
        \left(\frac{5(85-s)}4-\frac{5(s-1)}n\right)>84 .
$$
At $n=16$ the right expression gives $86+1/3$ for $s=17$
and $84+9/16$ for $s=22$, and both factors are positive and
increasing with $n$. Thus some selection has $N-e\ge85$
by integrality, proving the last contradiction.
