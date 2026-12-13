# One component cannot monopolize the long bridges, even at high degree

Let $J$ be a finite simple 3-vertex-connected graph and $G$
either $J$ or $J$ with one edge removed. Let $C$ be a longest
even cycle of $G$, of length $D$. For **any** one component
$Z$ of $G-V(C)$ write $R_Z$ for its distinct contacts on $C$.
Bridge spans are lengths of shortest covering arcs of $C$.
There is **no bound** on the degrees in $Z$ or on $C$.

Suppose $G$ has no simple dyadic cycle. For integer $a\ge5$ put
$$
 W=\{x\in V(C)\setminus R_Z:
              x\text{ has no incident bridge of span at most }a\}.
$$

**Theorem.** For absolute $A,c>0$ we have
$$
         |R_Z|\le A a |W| + A a^2 D^{\,1-c/\log a}.          \tag{1}
$$
In particular for fixed $a$, if even a fixed positive fraction
of the cycle attaches to $Z$, then a positive fraction must
touch neither $Z$ nor any short bridge. All but at most two
of these latter positions must have a different long bridge.

There are absolute constants $c_0,K>0$ such that, for sufficiently
large $D$ and
$5\le a\le\exp(c_0(\log D)^{1/3})$, the set $U_a$ of positions
incident to bridges of span greater than $a$ satisfies
$$
                 |U_a\setminus R_Z|\ge
                         D\exp(-K(\log a)^2).               \tag{2}
$$
The bounds hold for every $Z$ separately. They concern vertices,
so multiple incidences at a single position do not inflate them.

## Independent intervals between closing contacts

Take $b=20a$. We can assume $D\ge40a$, since otherwise (1)
holds by enlarging its constant. Open the order at one edge.
Mark the at most $4a+7$ exceptional positions of the
[local classification](../order/CLASSIFY.md), **without**
the degree-dependent marks for close pairs. Add these positions
to $W$ temporarily to obtain $W'$. Partition the linear order
into blocks of $b+1$ vertices, leaving fewer than $b+1$
vertices unused. A clean block is disjoint from $W'$.

In each clean block use only its path edges and short bridges
different from $Z$ with all their attachments inside the block.
The set $S$ of savings in length between its ends contains
zero, lies in $[0,b]$ and has gcd $g\in\{1,2,3,4,6\}$ by the
classification. Every choice extends using the original cycle
outside the block. Choices from different blocks are independent
and never enter $Z$.

Discard from consideration as **marked starting blocks** any
block whose first position belongs to an interval with more than
$1/(100b)$ of its vertices in $W'$. Here and below we use
linear intervals in the opened order. This discards at most
$O(b|W'|)$ vertices of $C$. Indeed the union of the bad
intervals extends to whole blocks at cost at most $O(b|W'|)$.
Select a longest bad interval, remove all intersecting ones and
repeat. Each set removed fits in at most three times the
selected length, then needs at most $2b$ extra positions to
include all blocks with starts there. The selected intervals
are disjoint, have total order at most $100b|W'|$ and number
at most $|W'|$. All remaining blocks are clean. In fact a
single mark in a block already makes that block bad.

Use as candidates all remaining blocks containing a contact of
$Z$. We will bound their number for each $g$. For two candidates
whose first positions differ by $\delta_0$, there are at most
$(\delta_0+1)/(100b)$ marks of $W'$ between these positions.
Thus at least $\delta_0/(2b)$ entire intervening blocks are
clean when $\delta_0\ge100b$. This count includes blocks
with any gcd and blocks without a contact.

In the sequel select a list of candidates of a fixed gcd $g$,
then thin the list by keeping every $(6b+2)$-nd member starting
with the first. Any two kept members have at least $6b$ clean
intervening blocks with that gcd. If $\delta$ is their separation
measured at a designated position in each of the two blocks,
$|\delta-\delta_0|\le b$. We claim that for $\delta\ge 10^4 b^2$
the clean intervening blocks realize every saving divisible by
$g$ in
$$
                      [36b^2,\ \delta/(100b)].               \tag{3}
$$
Reserve $6b$ intervening sets with gcd $g$. On dividing by $g$,
the [sumset theorem](../../boundary035/sumset/README.md) gives
$6b+1$ consecutive sums starting at most at $6b^2$. In original
units the run has step $g$ and starts at most at $36b^2$.
At least $\delta/(4b)$ clean intervening sets remain. In each
batch of $g$ remaining sets take their positive maxima in order.
Among the $g+1$ prefix sums including zero two agree modulo $g$.
The intervening maxima give an available positive increment
divisible by $g$ and at most $gb$. Adding the choice of zero
or this increment extends the run by at least $g$. Thus the
top reaches at least $\delta/(4b)-g\ge\delta/(100b)$.
This proves (3) including the case of mixed gcds.

## Producing the correct residue in $Z$

Fix a spanning tree in $Z$ and adjoin leaves for the chosen
contact edges. For $g=1,2$ take as designated position any
one contact in each candidate. Keep a larger class by parity
of position plus leaf depth. For two representatives their
tree distance $t_{ij}$ is at most their separation $\delta$
by longestness, and $\delta+t_{ij}$ is even. Closing the
intervening arc with this tree path will work with (3).

For each of $g=3,4,6$ work separately. Select the
[close pairs](../order/CLASSIFY.md) inside each candidate.

* For $g=3$ select two consecutive contacts.
* For $g=4$ select two contacts two edges apart.
* For $g=6$ select contacts at $i,i+1,i+3,i+4$, viewed as
  two pairs of consecutive contacts.

All the short arcs in this family are disjoint. The
[intersection argument](../order/EVEN.md#separating-close-contacts)
gives one common vertex $v$ in $Z$ on all their tree paths.
The first leaves of the pairs use distinct branches of the
tree minus $v$, and so do the last leaves. In particular at
most two used leaves are in any branch. Retain a subfamily
of blocks of at least a fifth of the size whose used branches
are disjoint **between** blocks. Indeed each block conflicts
with at most four others. Denote by $p$ the length of the arm
from a leaf to $v$, and by $x$ its position on $C$. Call the
parity of $x+p$ its color. Within a close pair the two colors
are opposite. Otherwise the detour would preserve parity and
lengthen $C$, since equality at length two makes a square.

Retain a largest class according to the ordered list of
$(x\bmod 12,p\bmod 12)$ for all selected leaves in the block.
This costs only an absolute factor. Within each role in this
list the arms have total length $O(D)$ if there are at least
two blocks. Indeed between successive blocks the two arms
of that role meet only at $v$, and their combined length
is at most the coordinate separation by longestness and equal
colors. Sum over successive blocks. Discard blocks having any
selected arm longer than $\sqrt D$, at a cost of $O(\sqrt D)$
blocks. A family of size at most one needs no estimate.

There are roles $s,t$ (possibly identical) such that starting
at role $s$ of an earlier block and ending at role $t$ of a
later one gives
$$
             x_t-x_s+p_s+p_t\equiv 2^k\pmod g               \tag{4}
$$
for all sufficiently large $k$ of one prescribed parity.

* For $g=3$, if a role has $p$ nonzero modulo three, use
  it twice. Otherwise take the two roles in order. The
  position difference is one modulo three. Either nonzero
  residue works by choosing the parity of $k$.
* For $g=4$ one arm of the distance-two pair is even, since
  the sum is odd. Use that role twice to obtain residue zero.
* For $g=6$ a role with arm length not divisible by three
  again works twice, giving residue two or four. Otherwise
  seek two roles of the same color with different positions
  modulo three. These work since (4) then has even value
  not divisible by three. If there are no such roles, each
  color determines a position residue. The two consecutive
  positions in the first pair have opposite colors and distinct
  residues, so the two colors determine **different** residues.
  The two first leaves, three positions apart, must therefore
  have the same color. They use different branches and both
  arms have positive lengths divisible by three. Their route
  through $v$ has length at least six, giving a longer even
  cycle. This is impossible.

The role argument takes place before the thinning for (3).
For this case use the first position of the block as the
designated coordinate, and set $t_{ij}=0$. These distances
are realized by mapping all the coordinates to one tree
vertex. The actual closing calculation is $\delta+e_{ij}$,
where $|e_{ij}|\le b+2\sqrt D$ by the block size and the
arm bound. The two arms used in different blocks meet just
at $v$ and their interiors lie in $Z$.

## Applying the tree estimate

For each class take the thinned list and use
$$
              \lambda=1/(1000b),\qquad B=100b^2+10\sqrt D.
$$
No power $R=2^k\ge4$ of the chosen exponent parity lies in
$$
         [\,\delta+t_{ij}-\lambda\delta,\ \delta+t_{ij}-B\,].
                                                               \tag{5}
$$
Indeed if the interval is nonempty, $\delta$ is large enough
for (3). For $g\le2$ subtract $R$ from $\delta+t_{ij}$.
For $g>2$ subtract it from $\delta+e_{ij}$. In each case
the difference is divisible by $g$ and belongs to (3).
The required savings are achieved away from $Z$ and away
from the two endpoint blocks. Join the modified arc by the
chosen tree route to get one **simple** cycle of length $R$.
Individual savings may change parity. It is the final total
that has to equal the prescribed power.

Use the [relative density estimate](GAPS.md#a-metric-estimate-with-a-relative-forbidden-interval)
with (5). Its proof also works for powers whose exponents
have one fixed parity. Take $R$ largest of those at most
$V/4$ in each crossing test. Then $R>V/16$ and the crossing
separation is greater than $V/32$ instead of $V/16$.
The bound $g_j>\lambda V/1000$ still holds since
$B<\lambda V/1000$, and projection at the second crossing
still gives $y_j>y_i$ since $V/32>V/100$. No other estimate
changes.

Consequently the number of retained coordinates is at most
$2(K(B+1))^\beta D^{1-\beta}$ with
$K=10^{14}/\lambda^2$, $\beta=\log(1+10^{-6})/\log K$.
Here $(K(B+1))^\beta=O(D^{\beta/2})$ with an absolute
constant, since $K$ and $b$ are polynomial in $a$ and
$\beta=O(1/\log a)$. Therefore the number is
$O(D^{1-c/\log a})$ for an absolute $c>0$.
Restoring the thinning costs a factor $O(b)$, and counting
all vertices in each candidate costs another $O(b)$.
Restoring the discarded long arms costs $O(b\sqrt D)$
vertices. The discarded positions from the initial trimming
number $O(b|W|+b^2)$. This proves (1).

Finally the [local bridge bound](../../boundary036/path/LOCAL.md#a-bound-simultaneous-in-the-span-cutoff)
gives $|U_a|\ge D\exp(-C_2(\log a)^2)$ throughout the
stated range for sufficiently large $D$. Every member of $W$
except at most two belongs to $U_a\setminus R_Z$. Apply
(1) to $|U_a|\le |R_Z|+|U_a\setminus R_Z|$. Choosing $c_0$
small enough makes $a^2D^{-c/\log a}=o(\exp(-C_2(\log a)^2))$
uniformly in that range. Absorb the factor $1+Aa$ and constants
by enlarging $K$ in (2). This proves the claim.
