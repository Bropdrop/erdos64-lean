# Allowing pairs of links at distances two and three

**Theorem.** In the [preceding theorem](README.md) allow two links
between a pair of blocks if the two contacts on one side have
distance two and the two on the other side have distance three.
Allow at most two links per pair. For this version require each
corner to carry at most one selected link, including in the starting
block.

This includes cubic graphs of girth at least six with a hexagon
factor, provided no two blocks have a pair of links at distances
one and three. Indeed girth excludes chords. Two links together
with the shorter arcs have length at least six. Two distances of
two give an eight-cycle using a longer arc, and two distances of
three give an eight-cycle directly. Finally three parallel links
would require at least two opposite pairs on one hexagon among
three corners, impossible.

## Ordinary returns

Use the same notation and assume there is no dyadic cycle. Each
return is odd, including any immediate return to the preceding
block. Such a pair has distances two and three. The two permitted
exits at $v_t$ cannot both return to $v_{t-1}$ since there are
at most two links between them. Nor can they both hit another
common target. Their departure contacts have distance two, and
the two odd returns would require the arrival contacts to have
even distance, which is impossible. Consequently $t\ge2$ and
the two target indices again differ by $1,4$ or $10$.

Set $p=t-1$. First suppose no longest path has an immediate return
from the last block. The argument in [README](README.md) still
works if the alternative departure at $v_p$ returns to $v_{p-1}$,
since this return is odd. A new final block works as before.
The only extra case is that the alternative departure goes to
the **same** last block $v_t$.

The two arrival contacts in $v_t$ are opposite, say $0,3$.
The two links back to $v_p$ are exhausted. For each arrival take
two exits as before, giving two pairs of return indices. For any
one index in each pair, close the segment between them using both
return links, both links between $v_t$ and $v_p$, and a turn $B$
at $v_p$. In $v_t$ connect each arrival to one of the two exits by
a single edge. This is possible even if the pairing must be
interchanged. With prescribed turn $A$ the original two joins are
disjoint edges. With $B$, the exits from $0$ are adjacent to $3$
and those from $3$ adjacent to $0$.

Thus $v_t$ contributes two disjoint edges using four vertices. There
is one simple cycle since the two passages through $v_t$ are joined
via $v_p$, and every other block occurs just once. The color
calculation still gives even parity since every retained contact is
used once. The gap calculation now uses the single extra turn $B$
plus a fixed weight four. There are no coincidences since a corner
has only one selected link. The same estimate for $g>40$ works,
with just four additional units of loss in $U-2L$. The
[checker](check.py) gives possible cross gaps $0,2,3,9$ for the
remaining cases. There are no pairs with all four cross gaps in
this set and both within-pair gaps in $\{1,4,10\}$. The checker
verifies this by translating the first pair to $0,g$ and trying
both other indices among $0,\pm2,\pm3,\pm9$.

## An immediate return at the last block

Suppose some longest path has an immediate return from $v_t$.
Then the turn there is $B$, so $t$ is odd, and $p$ has turn $A$.
Number the corners of $v_p$ so that the incoming contact is $0$,
the departure to $v_t$ is $1$, and the return is at $4$.
The alternative departure at $5$ must go to a different block
from $v_t$. It cannot go to $v_{p-1}$ because that pair would have
distance one on $v_p$.

Follow this alternative link. Either it already returns to an
earlier block $v_x$, or it yields another final block and we
take one of its returns to $v_x$ with $x<p$. Such a return exists
since at most one of the two offered exits can lead to $v_p$.
Write $f=0$ in the direct case, $f=1$ for the new final block.
Put $i=p-x\ge2-f$. The resulting return has odd length.

Modify this last return cycle by a detour from contact $0$ to $5$
of $v_p$. Use $0,1$ then the link to $v_t$, either arc between
its two contacts at distance two, then the link back to $4$ and
the edge $4,5$. This replaces the weight of the ordinary turn at
$v_p$ by $4$ plus a weight $3$ or $5$. The new cycle is simple
by disjointness of the two passages through $v_p$, and has even
length by the change of parity.

There are $i-1$ alternating turns ending in $B$ between $v_x$ and
$v_p$, plus $1+f$ turns $B$, the fixed four and the closing turn at
$v_x$. The same interval argument works for $i>40$. For $i\le40$
the checker gives only
$$
 (i,\text{closing distance})=(4-f,2)\quad\text{or}\quad(10-f,3).
$$

Let $s<p$ be the target of the non-immediate exit from $v_t$.
Combining it with the immediate exit gives gap $p-s$ in
$\{1,4,10\}$. The two turns at $v_p,v_t$ in the combination
are both $B$. For gap ten the other prescribed turns are five
$B$ and four $A$, so parity forces the closing turn $B$, giving
$8\cdot5+4\cdot6=64$. For gaps one and four, the turn at $v_s$
against the forward link must be $C$. Indeed $B$ would give odd
parity while $A$ permits eight at gap one and sixteen at gap four.

For $f=1$ apply this same observation if the new final block has
an immediate exit. Its other exit then has $i=1$ or $4$,
contradicting the detour exceptions $3,9$. If neither exit is
immediate, apply the detour to both. Their two indices would
differ by six, contradicting the gap list $1,4,10$.

For $f=0$ combine the direct return at $v_p$ with the non-immediate
one at $v_t$. Their cross gap is $0,3$ or $9$, since $v_p,v_t$
both have turn $B$ in this ring. If $p-s=4$ and $i=10$ the gap
would be six. For $p-s=i=4$, two contacts at distances three
and two from the same forward contact are adjacent. Thus the
ring has turns $B,B,A$ and lifts to eight.

Finally, if $p-s=1$, the contact from $v_t$ at $v_s$ is opposite
the forward contact there. Since $s$ is odd, its distance from
the backward contact is one. The ring from $v_x$ along the path
to $v_s$ then via $v_t,v_p$ back to $v_x$ has two $A$ and four
$B$ for $i=4$, or five $A$, six $B$ and one $C$ for $i=10$.
The minimum lengths are sixteen and thirty-two respectively.
This finishes the proof.
