# A longest paired path cannot end at an odd index

Use the [paired turns and gap calculation](SWAPS.md). Each corner
has at most one selected link. There are at most two selected links
between any two blocks, and their turn distances, in either order,
must be $A,C$ or $B,C$. Suppose a longest admissible path of distinct
blocks ends at $v_t$ with $t$ odd. Both $B$ exits there must return
to the path. They cannot both lead to the predecessor since this would
require three links. In particular $t\ge3$. Put $p=t-1$ and $Y=v_{p-1}$.

The last complete pair of turns, in $Y,v_p$, is either ordinary
$B,A$ or swapped $A,B$. Number the corners so that for a swappable
pair the ordinary link is $Y_0$ to corner $0$ of $v_p$, the other
link is $Y_3$ to corner $5$, and the **swapped departure is corner
$3$** of $v_p$, opposite its ordinary arrival. The ordinary departure
then uses corner $1$ when the other link is present.

## Returns at the endpoint

An immediate return to $v_p$ makes a $B,C$ pair and has odd length.
All other returns also have odd length. Indeed the turns after the
target, including the final $B$, are complete pairs, possibly one
additional initial turn, and that last $B$. For at least two turns
the single-return calculation in the paired argument applies. Its
only possible two-turn exception here is $B,B$ with closing turn
$C$. That requires a swapped last pair. The target would be $Y$,
and its closing contact opposite $Y_3$ would be $Y_0$, already in
use by the other link. This is impossible.

The two exits cannot have a common target. Parity of the two lifts
would make the two contacts there an even distance apart, incompatible
with the distance $B$ between the two exits. Combining the two odd
returns gives an even ring with fixed turn $B$ at $v_t$. Thus the two
target indices differ by $1,4$ or $10$.

## If any longest path ends with an immediate return

Choose such a path. It cannot end with a swapped pair since the
opposite corner to its departure $3$ is already occupied by the
ordinary arrival link. Thus the last pair is ordinary. Number $v_p$
with arrival $0$, departure $1$ and return $4$.

Let $v_s$, $s<p$, receive the other exit from $v_t$. In the even
ring combining the exits, the turns at $v_p,v_t$ are both $B$.
If $p-s=10$, the nine intervening positions are four complete pairs
and the ordinary $B$ at $Y$. The closing turn at $v_s$ must be $B$
by parity, yielding length $8\cdot5+4\cdot6=64$. For $p-s=1,4$
the closing contact at $v_s$ is opposite its forward contact.
Indeed $B$ would give odd parity and $A$ permits eight and sixteen
respectively. For distance four the intervening turns are one complete
pair and the ordinary $B$ at $Y$.

Consider the alternative departure from $v_p$ at $5$. It cannot go
to $v_t$ since two links already go there. If it goes to $Y$, its
contact there is $Y_3$, opposite the ordinary forward contact. This
rules out $s=p-1$ since the other exit from $v_t$ would then also
use $Y_3$. For $s=p-4$ replace the ordinary $Y,v_p$ link in the
combined ring by this other link. The turn in $Y$ changes from $B$
to $A$ and the turn in $v_p$ from $B$ to $A$ (corners $5,4$).
The resulting simple ring has three $A$, two $B$ and one $C$,
giving minimum length sixteen.

It remains that the alternative link at $5$ either goes directly
to a block $v_x$ with $x<p-1$, or goes to a new block from which
we can take an exit to $v_x$ with $x<p$. In the second case replacing
$v_t$ by that block is an ordinary extension of the same length,
so the two-return argument applies to it as well. Put $f=0$ for
a direct return and $f=1$ for the new block, and set $i=p-x$.

The return at $5$ is odd. In the direct case this follows from
the single-return test since the last turns are the ordinary $B,A$.
In the new-block case it was proved above. Replace its turn from
$0$ to $5$ by the edges $0,1$ and $4,5$ joined by the two links
to $v_t$ and either $B$ arc there. The two passages through $v_p$
are disjoint and $v_t$ is outside the return. This is a simple cycle
with even length. Its fixed part has weight four plus $1+f$ turns
$B$. There are also the turn at $v_x$ and $i-1$ intervening turns.

For even $i$ these intervening turns consist of complete pairs and
the ordinary $B$ at $Y$. For odd $i\ge3$ they have the same counts
as an alternating string ending in $B$, except that its initial
$A$ may be replaced by $B$. For $i=1$ there are none. The
[finite check](swaps.py) with these counts gives
$$
\begin{array}{c|c}
 f & \text{possible }(i,\text{closing distance})\\ \hline
 0 &(4,2),(10,3)\\
 1 &(3,1),(3,2),(3,3),(9,2),(9,3)
\end{array}
$$
Here $2-f\le i\le40$ suffices. For $i>40$ at least 40 intervening
turns with $|a-b|\le2$ contribute $2a-b\ge17$ to $U-2L$.
The remaining terms cost at most $4+2+4=10$, and a $B$ turn
ensures the progression of step two.

For $f=1$, if the new block has an immediate return then its
other return has $i=1$ or $4$ by the earlier argument, impossible.
Otherwise the two returns would use distinct indices with $i=3,9$,
a difference of six, also impossible.

For $f=0$, combine the direct return at $5$ and the return to $v_s$
from $v_t$. Both extra turns are $B$, so $|x-s|$ is $0,3$ or $9$.
If $p-s=4$, this requires $i=4$. The two contacts at $v_s$ are at
distances two and three from its forward contact, hence adjacent.
The resulting $B,B,A$ ring realizes eight. If $p-s=1$, the return
contact at $Y$ is opposite its forward contact, hence adjacent to its
backward one. The positions strictly between $x$ and $s$ are complete
pairs. The combined ring has two $A$ and four $B$ when $i=4$, or
five $A$, six $B$ and one $C$ when $i=10$. Its minimum is sixteen or
thirty-two respectively. This finishes all immediate returns.

## If no longest path ends with an immediate return

There are always two choices of departure at $v_p$ separated by
distance $B$. If both ordinary $A$ exits are available away from
$Y$, take those. Otherwise one leads back to $Y$ and gives exactly
the parallel arrangement described above. Take the ordinary and
swapped departures $1,3$. The same two options apply if the path
initially used the swapped pair. Neither of these departures can
go to $Y$ since both links to $Y$ are accounted for.

When comparing departures that use different $Y,v_p$ links,
parity cancellation still works. The two different links form an
even $A,C$ ring, so one can cancel their pair modulo two. More
explicitly, the two cycles closed using these departures have the
same initial path up to $Y$ when viewed from the start. Include
the parallel pair in their symmetric difference whenever exactly
one of those links must be changed to use the same prefix. This
changes no parity. The resulting ring uses only the segment between
the targets and the selected outgoing branches from $v_p$.

If the alternative departure goes directly to an earlier block, the
resulting return is odd. It has at least two prescribed turns and
ends in one complete pair. Its combination with either endpoint
return gives extra turns $B,B$. Thus both targets from the endpoint
have the same residue modulo three as the direct target. This
contradicts their gap $1,4$ or $10$.

Otherwise replacing the final block and, if needed, switching the
preceding link gives a second longest admissible path. For a
different final block combine any one return from each path.
Both targets are strictly before $v_p$, and the fixed turns are
$B,B,B$. All cross gaps are two or eight. The two sets of two
distinct residues modulo three would have to be disjoint.

If the final block is the same, the two arrivals there are opposite
by the parallel link condition. The [two disjoint passages](PARALLEL.md)
use four vertices of this block, pairing each arrival to the exit
from the other arrival by a single edge. Together with the turn $B$
at $v_p$ and the segment between the two targets this is one simple
cycle. The gap row for $B$ plus four in [the paired checker](swaps.py) and the
[two-pair test](check.py) exclude this case as well.
