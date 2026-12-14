# Two simple straight circuits meet at most twice

Use the [four-position pairing](README.md) on a simple graph
of links $J$. Assume no dyadic cycle in the host. Consider **any**
two of the prescribed circuits $C,D$ that each visit distinct
pentagons, even if other circuits can repeat a pentagon. Let
$c,d$ denote their respective lengths, counted in links.

**Theorem.** They have at most two common pentagons. If they have
two, then $c,d$ are even and $c+d$ is a sum of two numbers of the
form $(4^a-1)/3$ with $a\ge2$. In particular $c+d\equiv10$
modulo 16. If also $c,d\le16$ then their lengths are 4 and 6,
and the two common pentagons occur opposite each other on both
circuits.

## Parity of an arc between consecutive contacts

Suppose the number $q$ of common pentagons is at least two.
At each common pentagon one circuit uses positions $1,2$ and
the other $3,4$. In each pair call the position at 2 or 3
*preferred*. A turn switching between circuits is near precisely
when both use their preferred positions. Straight turns staying
on one circuit are always near.

Take an arc of $C$ between two consecutive common pentagons.
Either end can be joined to the other along either arc of $D$,
giving a simple ring. Indeed the interior of the chosen $C$ arc
misses $D$ and the links are disjoint. A ring with one far turn
is impossible and one with exactly two far turns must have order
$(4^a-1)/3$ with $a\ge2$, by the
[ring arithmetic](../chains/README.md#rings-and-a-16-cycle).

If the $C$ arc used its preferred position at just one end,
close it by the $D$ arc using the preferred position at that end.
Exactly one far turn results. Consequently the $C$ arcs between
successive common pentagons alternate between preferred at both
ends and preferred at neither end, so $q$ is even.

A nonpreferred $C$ arc closes by either arc of $D$ to give
exactly two far turns. Both orders are odd, so $d$ is even.
By symmetry $c$ is even. A preferred $C$ arc also has at least
one closure with two far turns. Choose the $D$ arc failing the
preference at the first end. The other turn must be far too.
Thus **every** $C$ arc between successive common pentagons has
length opposite in parity to the distance on $D$ between its
ends. This parity is independent of which $D$ arc is used
since $d$ is even.

## Joining two consecutive arcs

If $q\ge3$, take three consecutive common pentagons $u,w,v$
in that order on $C$. The arc from $u$ to $v$ through $w$ uses
one preferred and one nonpreferred arc. Close it with the
$D$ arc from $v$ to $u$ avoiding $w$. This ring is simple,
because $w$ is the only internal common pentagon of the $C$ arc.
Its order is even. Indeed, on the even cycle $D$ the parities
of the $u,w$ and $w,v$ distances sum to that of $u,v$, and
the two parity changes on $C$ cancel.

The turn at $w$ stays on $C$ and is near. At least one of the
turns at $u,v$ is far, since one end of the $C$ arc is
nonpreferred. All other turns are near. Both possibilities,
one or two far turns on an even ring, are impossible.

## The two-contact case

Write $p_C,n_C$ for lengths of the preferred and nonpreferred
arcs on $C$, and similarly on $D$. The three sums
$$
             n_C+n_D,\qquad p_C+n_D,\qquad n_C+p_D
$$
must all have the form $(4^a-1)/3$ with $a\ge2$, hence are
all 5 modulo 16. The last two add to $c+d$.

If both lengths are at most 16, each of the last two sums differs
from the first by less than 16 since all arcs have positive length.
All three sums are then equal. Their common value is at most 16,
so it is 5. Thus $p_C=n_C$, $p_D=n_D$, and $c+d=10$. Since
both lengths are even and at least three, they are 4 and 6.
