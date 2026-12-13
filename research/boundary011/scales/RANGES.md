# Intervals of attainable lengths modulo four

This is the arithmetic for [the construction](RETURNS.md). Fix
integers $1\le p\le m/1000$ and $m\le H$. Use the parameters
$$
 B=\lceil H/m\rceil,\qquad J=\lceil300\log_2 H\rceil,
 \qquad P=1400B+1,\qquad K=1000BJP .
$$
Assume $m\ge10^8KB$. In particular the inequalities below involving
rounding have plenty of slack.

Use a path of distinct cycles called blocks, joined by paths of
lengths from one to $p$ called routes. The initial block has index
zero. Each block has length $M\in[m,H]$ and has at least $0.35M$
active corners. Given an arrival at a block $i\ge1$, a turn is a
choice of an active departure corner different from the arrival
corner. Write $d_i$ for the shorter circular distance between the
contacts. The two possible internal lengths are $d_i$ and $M-d_i$,
so that the increment is $q_i=M-2d_i$. Include the **incoming**
route of length $p_i$ in the weight of the turn. The lower and
upper weights are
$$
 l_i=p_i+d_i,\qquad u_i=p_i+M-d_i=l_i+q_i.
$$

We prescribe turns by the following rule. At every step at least
$M/200$ departure corners are allowed, irrespective of the location
of the active corners. The rule uses only the history of turns and
the current block and its incoming contact.

* At positions not divisible by $P$, require $d_i\le 0.33M$.
  At most $0.34M+2$ corners fail this or equal the arrival.
  Each such prescribed turn gives $u_i-2l_i\ge0.01m-p\ge0.009m$.
* At multiples of $P$ use a subset-sum rule. Group these positions
  consecutively in groups of $J$, resetting at the start of each
  group. The lower estimate $u_i-2l_i\ge-H$ holds at these turns.

## The subset-sum rule tolerates sparse sets of contacts

Set $w=\lfloor m/200\rfloor$. In each group start from $S=\{0\}$.
Update $S$ to $S\cup(S+q_i)$ at each turn in the group. Call a
window $\{x,x+4,\ldots,x+4(w-1)\}$ dense if more than $0.8w$
of its positions belong to $S$. While there is no dense window,
allow exactly the turns with
$$
                    |S\cup(S+q_i)|\ge 1.01|S|.
$$
Once a dense window exists allow all turns. Density persists.

To count the available corners, suppose fewer than $M/200$ choices
work before density. The failing choices yield a set $A$ of more
than $0.172M$ distinct increments since each increment occurs at
most twice and at least $0.35M-1$ choices are active and distinct
from the incoming corner. For $1\le j<w$ consider
$$
                     A,\qquad A+2j,\qquad A+4j.
$$
All three lie on one parity class in $[0,M+4j]$, with at most
$0.51M+1$ places. Two sets intersect. Consequently $4j$ is a
difference of elements of $A$ or twice such a difference.

Write $f(t)=|S\setminus(S+t)|$. It equals half the size of the
symmetric difference. Thus $f(-t)=f(t)$ and
$f(t+u)\le f(t)+f(u)$ by the triangle inequality for that difference.
For $a\in A$ one has $f(a)<0.01|S|$. It follows that
$|S\cap(S+4j)|>0.96|S|$ for every $1\le j<w$. But summing over
all step-four windows $V$ gives
$$
 \sum_{j=1}^{w-1}(w-j)|S\cap(S+4j)|
    =\sum_V \binom{|S\cap V|}{2}
    \le \tfrac12(0.8w-1)w|S|,
$$
since no window is dense and every element belongs to $w$ windows.
The left side is greater than $0.96w(w-1)|S|/2$, impossible.
This proves the asserted availability of choices.

By the end of each complete group the attainable subset sums have
a dense window. Otherwise $|S|\ge1.01^J>1+JH$ although
$S\subseteq[0,JH]$. For the strict numerical inequality, use
$1.01^{100}>2$, $J\ge300\log_2 H$ and $J<H$.

## The interval conclusion

For any run of $N\ge K$ consecutive prescribed turns let $l,u$
be the sums of the lower and upper weights and put
$$
                           E=810BJH.
$$
The attainable sums contain **every** integer in $[l+E,u-E]$
congruent to $l$ modulo four. Moreover
$$
                          u-2l\ge 10000BJH .
$$

For the second assertion partition into consecutive groups of $P$
and a remainder. Each full group contributes at least
$1400B\cdot0.009m-H\ge11H$ to $u-2l$, and the remainder contributes
at least $-H$. There are at least $1000BJ$ full groups.

For the first assertion, at least $1000BJ$ of the positions are
multiples of $P$. Even discarding partial groups of $J$ at the two
ends leaves at least $800B+3$ complete groups of the subset-sum rule.
Take $800B+3$ of them and choose a dense window from each. Keep
at least $800B$ groups whose window residues sum to zero modulo
four. Indeed every list of four residues contains a nonempty
zero-sum sublist, by comparing its five prefix sums. Repeatedly
take out and keep such sublists until at most three terms remain.
Pair $800B$ of the retained windows, using a single fixed occupied
position for each remaining retained window. For each pair of dense
windows the sumset of the occupied positions contains a step-four progression of span at
least $4(1.2w-2)$. In window coordinates $0,\ldots,w-1$, each
sum from $\lfloor0.4w\rfloor$ to $2w-2-\lfloor0.4w\rfloor$
has more than $0.4w$ representations before omissions, while fewer
than $0.4w$ are lost.

Summing the progressions of the $400B$ pairs gives a step-four
progression of span at least $4H$, since
$400B\cdot4(1.2w-2)\ge 4H$. The combined
progression is zero modulo four by the choice of windows. The
total of the increments in the retained groups is at most
$(800B+3)JH$.

Partition all other increments into zero-sum sublists of at most
four terms by the same prefix argument, with at most three terms
left over. Each whole sublist can be included or omitted. Its sum
is at most $4H$ and divisible by four, so adding this choice extends
the progression without gaps in its residue class. Ignore the
leftover terms. Thus the loss at either endpoint of the full range
of increments is at most $(800B+3)JH+3H\le E$. Adding $l$ proves
the conclusion.

## Combining runs

Suppose a simple cycle is assembled from one to four vertex-disjoint
runs as above and other pieces of fixed total length $0\le C\le50H$.
Assume all choices of the internal arcs in the runs preserve simplicity.
If $C+\sum l$ is divisible by four, there is a dyadic simple cycle.
Indeed the sums of $a$ progressions, $1\le a\le4$, attain every
multiple of four in
$$
 [C+\textstyle\sum l+a(E+3),\ C+\textstyle\sum u-a(E+3)].
$$
Here three allows for rounding endpoints to the prescribed residues.
This interval reaches at least twice its lower endpoint since
$10000aBJH\ge C+3a(E+3)$. It begins above four and so contains
a power of two divisible by four.
