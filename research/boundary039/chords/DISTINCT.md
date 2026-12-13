# Forcing one matching even in the presence of adjacent twins

Use the [close-pair notation and hypotheses](README.md), including the
degree assumption for the disjoint-pair consequence. A close pair is
**eligible** if its endpoints admit long edges to two distinct far
vertices. Count by $V_*$ the positions in any eligible pair in $I$.
For a list $S$ of $h$ vertices of $G$ let $V$ count the positions in
an eligible pair with neither end covered. The two long edges of
such a pair automatically avoid $S$ at their far ends.

**Theorem.** For absolute $C,c>0$,
$$
 \begin{aligned}
 |R|&\le Ca(V+a+h^2)+Ca^2 h^2 N^{1-c/\log a},\\
 V_*&\le V+5|R|.                                             \tag{1}
 \end{aligned}
$$

Consequently for any maximal family of $k$ eligible pairs with
mutually disjoint supports (each interval together with its two
chosen, distinct far vertices),
$$
                V_*\le C'a(a+(k+1)^2)+C'a^2 k^2 N^{1-c/\log a}.       \tag{2}
$$
In particular the $2k$ long edges form **one matching**, with no
triangle alternative. Under the
[uniform density hypothesis](README.md#disjoint-pairs-of-long-edges)
on $V_*$ in place of $W_*$ this gives at least
$\lfloor N^{c_0/\log a}\rfloor$ pairs, after decreasing $c_0$ to
be below $c/4$. The estimates apply even when many other close
pairs are ineligible. These latter pairs, apart from low-degree
or terminal exceptions, are precisely adjacent positions having
the same sole long neighbor. Their number need not be small for
this proof. Every pair two steps apart with long edges at both
ends is eligible by four-cycle exclusion.

For (2) take $S$ to be the support vertices of the maximal family.
Any eligible pair with both ends uncovered has its interval meeting
$S$ by maximality, so $V\le5h$ with $h\le5k$. The inequality for
$V_*$ in (1) holds as before. We prove the first estimate in (1)
below.

## A further forbidden word

Use the marks of the [first proof](README.md#local-structure-and-the-allowed-corrections)
with $V$ in place of $W$. Mark also the at most four degree and
terminal exceptions. There are still no H letters two apart.
There are no X letters two apart either, by eligibility. Adjacent
X letters must now have the same sole long neighbor, the third
vertex of their triangle.

We can mark $O(h^2)$ more positions to exclude the consecutive
word HHXXHH on unmarked intervals. The two outermost H witnesses
are $u,v$ in $S$. Write $w$ for the common neighbor of the X
letters, necessarily outside $S$. It is outside the six positions
as well, since a long chord spans more than $a\ge5$.
From $u$ take its edge to the first position and follow the
segment to the first X. Go through $w$ to the second X, follow
the segment to the last position and extend to $v$. This has
length eight and is simple except for the possible equality of
its ends, since the six positions avoid $S$. Thus $u\ne v$.

In a disjoint family of such intervals for one unordered pair
$\{u,v\}$, no two can have the same $w$. Otherwise the two
four-edge paths from $u$ to $w$ make an eight-cycle. Also,
for any two intervals one of their third vertices must lie
in the other interval, or the two eight-edge paths give a
sixteen-cycle. In a family of size $m$ each third vertex can
lie in at most one other interval, so $\binom m2\le m$ and
$m\le3$. The same interval piercing rule gives at most
$3\binom h2$ extra marks.

Within every remaining run of inactive positions the letters
at distance two are opposite. Thus each run is a segment of
the periodic sequence HHXX repeated. Every nine consecutive
letters contain HHXXHH. Hence each run has at most eight
positions.

## The moduli

Clean blocks and the attachment-ring case are as in the first
proof. In the chord case there is a central active position,
and $g>0$. For $g\ge3$ put $r=g/\gcd(g,2)$. Take a least-span
chord inside $[7a,13a]$ and orient its block so that the first
$r-1$ interior positions are inactive, as in the
[least-span calculation](../../boundary038/metric/ENDPOINTS.md#local-order).
In particular $r\le9$ and $g\le18$. As before, use only those
clean endpoint blocks meeting $R$.

* For $g=1,2$ or odd $r$, use any covered position in the block
  and group by witness, side and residue modulo $g$. Returning
  through the witness gives lengths congruent to $2\bmod g$.
  For odd $r>1$ a power of two is $1\bmod r$ with exponent at
  most eight. Thus all exponents in one class of period at most
  eight suffice, as in the
  [endpoint proof](../../boundary038/metric/ENDPOINTS.md#lists-and-baseline-lengths).
* For $g=4$ absence of an inner H would imply no inactive positions
  two apart, contrary to the
  [modulus-four proof](../../boundary037/order/CLASSIFY.md#modulus-four).
  The enclosed-H argument in [the first proof](README.md#local-structure-and-the-allowed-corrections)
  still works. The first active position now occurs within nine steps,
  which fits since $a\ge5$. It only uses that $y-1$ and $y-3$ cannot both
  be X. Use the same correction there.
* For $g=12$, $r=6$ and one of the first five inactive letters
  must be H. Return through its witness and apply **both** chord
  changes of the first proof. For lists grouped also by its
  index $s$, the changes total $2s+2(1-s)=2\bmod g$. This
  gives $4\bmod12$, attained by all even exponents at least two.

This leaves $g=8,16$. An inner H enclosed by **any** usable chord
at index $s\equiv2$ or $-1\bmod r$ suffices, in either reading
direction. Use the later or earlier correction respectively.
The resulting residue is zero modulo $g$. Suppose no such H
exists. Number the least-span chord from $0$ to $L$, in the
orientation with the inactive initial segment.

For $g=16$ the initial segment of seven letters has X at 2
and 7. Letters two apart are opposite, so the segment is
HXXHHXX, in particular H at 1 and 5.

For $g=8$, $L\ge9$. Only indices congruent to $0$ or $1$
modulo four can be active strictly inside the chord. Incoming
ends have residue zero and outgoing ones residue one. Thus
2, 3, 6 and 7 are all X. Position 1 is H by its distance
two from 3. Position 5 cannot be X by the same test. If 5
is active it has an outgoing chord beyond $L$. Then 8 cannot
be active, since no incoming end follows an outgoing one
inside the chosen chord. Hence 8 is H by its distance from 6.
But it is at index three of the chord starting at 5, contrary
to the assumption. Thus again 1 and 5 are H.

## The two roles and the exact changes

Group these last blocks by orientation, origin modulo $g$, witnesses
at positions 1 and 5 and the sides of those witnesses on $P$.
Read in the indicated orientation. The whole segment joining
any two blocks of a list avoids both witnesses. In all cases
including earlier moduli the number of lists is $O(h^2)$ for $h>0$.
When $h=0$ there is no coverage to bound.

If the two witnesses are the same, start at 1 of the earlier
block and end at 5 of the later one. Use the earlier chord
by first going back to 0 and then crossing, and the later
by crossing and going back to 5. Close through the common
witness. In addition to the spacing of the two origins the
length modulo $g$ is
$$
                      (5-1)+2-8+2=0.
$$

If the two witnesses are distinct, start at 5 of the earlier
block, use the next member of the list as an auxiliary block
and finish at 5 of the later block. The auxiliary member is
strictly in between by the thinning below.

1. From 5 go forward to $L$, across its chord to 0 and forward
   to 1. The length is $L-3$ for signed displacement $-4$,
   an excess $L+1\equiv2\bmod g$.
2. Go through the witness at 1 to position 1 of the auxiliary
   member. This gives length two for a displacement divisible
   by $g$. Then go back to 0, across the auxiliary chord and
   continue forward, an additional change of two modulo $g$.
3. In the last block go from 0 across its chord and back to 5,
   a change of $-8\bmod g$. Close through the witness at 5.

The total length modulo $g$ is $2+2+2-8+2=0$. Each portion
uses distinct vertices until the final return, since the
first and auxiliary blocks are separate, no part of the
skipped segment is reused, and both witnesses avoid the
spanned portion and all intervening changes.

## Quantitative conclusion

Apply the common trimming from the first proof. Use block starts
in the chosen direction as coordinates in the two-role cases,
and contact positions in the other cases. In the two-role case
of distinct witnesses discard as possible endpoints the last
member of each list and every member whose next block start
in that list is more than $\sqrt N$ away. This loses $O(\sqrt N)$
members per list. Use the original next members as auxiliary blocks.

Now the [savings and counting argument](../../boundary038/metric/ENDPOINTS.md#savings-and-counting)
applies with its same constants and $s_0=2$ throughout. Indeed
the length before intervening savings is $\delta+2+e$ for coordinate
spacing $\delta$, with $|e|\le10b+5\sqrt N$. Only the auxiliary
correction can skip a whole neighboring gap. Thinning to every
$(40b+6)$-th remaining member leaves $40b$ clean intervening
blocks of the same gcd even after that skip. The trimming
supplies the additional $\delta/(4b)$ clean blocks for
$\delta/(10^4b)\ge5000b^2+100\sqrt N$. All exponents required
above include a class of period at most eight for exponents
at least six. Therefore that argument gives
$O(N^{1-c/\log a})$ members per thinned list. Restoring the
thinning, list losses, positions per block and common trimming
proves (1).
