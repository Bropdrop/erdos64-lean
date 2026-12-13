# Hexagon factors with all parallel links allowed by girth six

**Theorem.** Every nonempty finite simple graph of girth at least
six, maximum degree at most three and total degree deficit at most
one, whose vertices can be partitioned into hexagons, has a simple
cycle of length $2^k$ for some $k\ge2$. In particular the conclusion
holds for every cubic graph of girth at least six with a hexagon factor.

We prove a version on selected links. Take a finite nonempty family of
disjoint hexagons. At each corner select exactly one link to another
member of the family, except in a designated starting block where
we require at least one link in total and at most one per corner.
Assume there are at most two selected links between each pair of
blocks. In case of two, the distances between contacts in the two
blocks must be one and three, or two and three, in either order.
Then there is a simple dyadic cycle. All other edges can be ignored.

Indeed this applies to the graph in the theorem. Choose the block
containing the possible degree-two vertex as the starting block,
or any block if all degrees are three. Girth excludes chords, so
take all external edges. If two link distances sum to less than
four we violate girth by using both shorter arcs. Distances two
and two give length eight using a four-edge arc and a two-edge
arc. Two threes give eight directly. Three parallel links would
then require at least two opposite pairs among three contacts
in one block, impossible.

We use the [last-link argument](README.md) with a choice of two
orders of the turns on each pair of successive blocks. This is a written proof with two small arithmetic
checks. Run from the repository root
~~~sh
python3 research/boundary011/reroute/check.py
python3 research/boundary011/reroute/swaps.py
~~~

## The paired schedule

As before $A,B,C$ mean distances one, two and three. Suppose no
simple dyadic cycle exists. Use paths of distinct blocks starting
at the designated block, writing them $v_0,\ldots,v_t$ with
specified links. There is a first edge. **Only internal turns are
required.** Group consecutive positive indices into pairs
$(1,2),(3,4),\ldots$.

* At an odd internal index use $B$ by default. At the following
  even internal index use $A$.
* Here is the only alternative. Denote the odd block by $Y$ and the
  even one by $Z$. Suppose an ordinary $B$ departure leads along
  $Y_0 Z_0$, and there is a parallel link $Y_3 Z_5$, labeling corners
  cyclically after a reflection if needed. Instead use $Y_3 Z_5$
  and depart $Z$ at **corner 3**, opposite the ordinary arrival.
  These turns are $A,B$. Indeed a corner at distance two from
  $Y_0$ is adjacent to $Y_3$.
* If the last internal turn is at an odd index, require the ordinary
  $B$ there. Thus the change is allowed only for complete internal
  pairs. To extend a path ending at even $Z$, the link into $Z$ can
  be changed as above while appending the new block.

A longest admissible path exists. It has $t\ge2$. If $t=1$, at
the last block at least one of the two $B$ exits does not return
to its predecessor since there are at most two links per pair.
Two properties will be used repeatedly.

1. At an even index with a preceding odd index, there are two
   choices of departure, at contacts distance two apart, neither
   giving an immediate return to the preceding block. If neither
   ordinary $A$ exit leads back, use both. Otherwise the above
   arrangement applies, since the parallel pair has distances
   $A,C$. Use the ordinary exit at $Z_1$ and the changed exit
   at $Z_3$. These are also the two choices when one path under
   study already uses the changed exit.
2. Parity of any lift is the sum modulo two, over its links, of
   one plus the two contact colors in independent alternating
   colorings of the blocks. Common links cancel when we combine
   two odd returns, and the two links of a changed $A,C$ pair
   cancel as well, since their two-link ring is even. In particular
   in comparing the two departure choices in part 1 we may use
   the same prefix for parity. Indeed substituting the ordinary
   link for its parallel mate does not change its parity term.
   This is a calculation of parity only. In constructing a cycle
   we use the actual specified links and their actual contacts.

## Length calculation

Use weights $A=\{2,6\}, B=\{3,5\}, C=\{4\}$ as in
[the hexagon calculation](README.md). Different links cannot share
a corner here. On any consecutive segment of scheduled turns their
counts $a,b$ satisfy $|a-b|\le2$, since only two pairs can be cut.
There is one useful refinement. If $b-a=2$, the segment starts
with a $B$ at an even index belonging to a changed pair $A,B$.
The previous block then cannot have closing turn $C$ against
its forward link in any return to it from another block. Its
opposite contact is already used by the ordinary parallel link.

An even ring consisting of at least two scheduled turns and one
closing turn lifts to a dyadic cycle except possibly for the
two-turn strings $AA$ closing with $A$ and $BB$ closing with $C$.
We need returns ending in a complete pair, or ending in an ordinary
odd $B$. Neither permits a final $AA$. The $BB$ case is excluded by
the preceding refinement. Thus these returns are odd. Immediate
returns are considered separately. In particular an immediate return
at a $B$ turn uses a $B,C$ parallel pair and is odd.

The following is the full gap table for the proof. For targets at
indices $i,j$ on a common prefix, use the actual segment between
them, with $g=|i-j|$. For $g>0$ the $g-1$ interior turns are
scheduled, the two endpoint turns arbitrary subject to the refinement
above. For $g=0$ there is just one arbitrary turn at the common
target. The other turns on the ring are listed in the left column.
An extra four means four vertices used by two disjoint edges of
a further block, as explained when those cases arise. For even
lifts only the listed gaps can fail.

| Other turns | Extra | Gaps |
|---|---:|---|
| $B$ | 0 | $1,4,10$ |
| $BA$ | 0 | $3$ |
| $BB$ | 0 | $0,3,9$ |
| $BAA$ | 0 | $2$ |
| $BBB$ | 0 | $2,8$ |
| $B$ | 4 | $0,2,3,9$ |

For each check, [swaps.py](swaps.py) forms all possible sums by
starting at the extra weight, then adding one choice per turn.
It uses the two counts in place of order because addition commutes.
It tries every allowed count vector and closing turn or turns up
to 40 scheduled turns for the single return or gap 40 in the table.
The detour calculations in [ODD](ODD.md) likewise
use index differences up to 40. For larger parameters at least
40 scheduled turns contribute $2a-b\ge17$ to $U-2L$, with $L,U$
the least and greatest lengths. Indeed $2a-b=(a+b+3(a-b))/2$.
The remaining turns and possible fixed four cost at most thirteen.
There is a $B$, so increments two and four give all even lengths
from $L$ through $U$. The least power of two at least $L$ occurs.
This proves the arithmetic claims for unbounded lengths.

The [odd-index argument](ODD.md) excludes a longest path with
$t$ odd. We treat an even last index in the remainder.

## An even last index

Put $p=t-1$. The last internal turn at $v_p$ is $B$.
At $v_t$ the two departures from property 1 must return to the path
by maximality. Both give odd returns since each uses a complete pair
at the end. Their targets are different. Indeed two return links
from corners at distance two would otherwise have contacts at even
distance at the target by parity cancellation, impossible.
Their gap is $1,4$ or $10$ by row $B$.

Number the corners at $v_p$ with incoming corner $0$ and ordinary
departure to $v_t$ at $2$. Look at the link at the other $B$ exit,
corner $4$. When combining it with either return via $v_t$, the
turns at $v_p,v_t$ have multiset $BA$. Indeed the ordinary departure
at $2$ has distance two from $4$ and the terminal turn is $A$.
A changed departure replaces $2$ by the opposite corner $5$ at
distance one from $4$, and the terminal turn becomes $B$.

If this other link at $4$ leads to an earlier block, its return
is odd since it ends in an odd-indexed ordinary $B$. This includes
the possibility of an immediate return. Combining it with each
return from $v_t$ gives row $BA$. Thus both targets from $v_t$
are congruent modulo three to the same index, contradicting their
gap $1,4$ or $10$.

If the other link goes to a new final block, replacing $v_t$ by it
gives another longest path, again with two odd returns whose target
indices have distinct residues modulo three. Combine one return
from each final block. For ordinary links the turn in $v_p$ is $B$
and both terminal turns are $A$. If one link is changed, the turn
at $v_p$ becomes $A$ and the corresponding terminal turn becomes
$B$. With both changed, the contacts at $v_p$ would be $5,1$ at
distance two, and both terminal turns would be $B$. Thus every
cross gap belongs to row $BAA$ or $BBB$, so it is two or eight.
As in the [original argument](README.md), two disjoint sets of
two residues modulo three are impossible.

Finally the alternative link at $4$ may lead to $v_t$ itself.
Then both links are accounted for, with opposite contacts on
$v_t$ since they have distance two at $v_p$. Neither arrival
admits an $A,C$ change. The two pairs of ordinary exits are
handled by the [two disjoint passages](PARALLEL.md#ordinary-returns).
Specifically, one exit from each arrival gives two disjoint edges
in $v_t$ connected via $v_p$ with its turn $B$. This ring lifts
to even length and its gap is in $0,2,3,9$ by row $B$ with extra
four. The two-pair check in [check.py](check.py) excludes this
as both within-pair gaps must lie in $1,4,10$.

Both choices of parity for the last position have now been
excluded. This proves the theorem.
