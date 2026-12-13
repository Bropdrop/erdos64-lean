# One absolute projection girth for arbitrarily many scales

**Theorem.** There is an absolute constant $g_0$ with the
following property. In a finite simple graph take a nonempty
collection of pairwise disjoint simple cycles of lengths
$$
                         14,18,22,26,\ldots .
$$
Select a matching of links, each an edge between different
cycles, covering at least $999/1000$ of all their vertices.
Suppose the multigraph obtained by projecting the selected
links to the cycles has girth at least $g_0$, counting
parallel pairs as digons. Then the graph has a simple cycle
of length a power of two at least four.

The projection is allowed to be disconnected. The lengths
have no upper bound or ratio bound. The cycles need not span,
and extra edges can be ignored. A block means one of the
specified cycles, and a corner one of its vertices.

The [bounded-mixture argument](../../boundary015/QUOTIENT.md)
uses a girth threshold depending on the maximum length,
with local coverage of exits. We combine its two-return
method with [positive density on long blocks](../../boundary015/DENSITY.md).
The new point is that we can shorten the long blocks, lose
contacts and still arrange both the length range and the
residue choices. This is a written proof, using those
earlier results as indicated.

## Shortening the long blocks

Let $\epsilon=1/1000$. Take an integer $B\ge20$ at least
the threshold $m_0(\epsilon,1)$ of the positive-density
theorem. Put
$$
 P=20B^2,\qquad H=1000B^4,\qquad G=H+2P+4,\qquad g_0=2G.
$$
Suppose there is no dyadic cycle. Call the blocks of length
at most $B$ short, the others long. Write $W_s,W_l$ for the
numbers of corners in these two families and $W=W_s+W_l$.

At most $\epsilon W_l$ links join two long blocks. Indeed
if $W_l>0$ the positive-density theorem applies to those
blocks at link length one, since the projection has no
parallel edges and the links are a matching. At least
$W_l-2\epsilon W_l-\epsilon W$ links therefore join long
to short blocks, so $W_s\ge W/3$.

Pair the corners of each long block by disjoint consecutive
pairs, possible since its length is even. Whenever both
members have links to short blocks, concatenate these links
with their intervening edge. This gives a path of length
three between two short blocks. Retain also every original
link between two short blocks. Call these paths the new
links. Their ends form a matching and their interiors are
pairwise disjoint and avoid all short blocks.

Projecting a new link gives a walk of one or two edges
in the original projection. Different such walks use
disjoint edges. Any cycle of $k$ new links, including a
potential loop or digon, would give a nonempty closed
trail with at most $2k$ edges there. This contains a simple
cycle. Thus the new projection is simple and has girth
at least $G$, even though different new links may have
used the same long block.

At most $4\epsilon W$ short corners lack a new link.
Original omissions cost at most $\epsilon W$. An original
short-to-long link fails only if the mate of its long
contact is unmatched or links to another long block.
Such mates number at most $\epsilon W+2\epsilon W_l$.
Consequently the number of new links is at least
$$
                  (1-12\epsilon)W_s/2 .                       \tag{1}
$$

## Paying for deleted links

In a short block of length $2h$, write $d(c,b)$ for
circular distance. For a set $C$ of active corners and
$c\in C$, call the arrival at $c$ good if

* there are at least two other corners of $C$,
* some other $b\in C$ has $d(c,b)\le D=\lfloor(2h-4)/3\rfloor$,
* the integers $h-d(c,b)$ for all $b\in C-\{c\}$ have
  greatest common divisor one.

Take $C$ at each block to be the contacts of its remaining
links. As long as some arrival is not good, remove its link,
charging that deletion to the block of this bad arrival.
This also removes the contact at the other end.

**Local bound.** A block pays for at most $19h/20$ deletions.
To prove it list the paying contacts of the block in deletion
order. At each payment all later members were still present,
so the failure at that moment also holds when only this
contact and the later ones are considered. In the gcd
condition this follows from divisibility, with a list of
fewer than two later contacts handled by the first condition.

If the first contact fails the short-distance test,
all later contacts lie among the $2h-1-2D$ positions of
the opposite interval. Thus the list has size at most
$2h-2D$. For $h=11,13$ this is at most $19h/20$ by
substitution, and for $h\ge15$ use
$2h-2D\le (2h+12)/3$.

If the gcd fails at the first contact and at least two
later contacts remain, some prime $p$ divides all their
half-increments $h-d$. At most one can be zero. For odd
$p$ the possible distances are $h,h-p,h-2p,\ldots$ down
to one or more. The distance $h$ occurs just once and the
others at most twice. Including the first contact gives
$$
                    2+2\lfloor(h-1)/3\rfloor\le19h/20.
$$
For $p=2$, since $h$ is odd, all later contacts have the
same parity around the block, opposite the first. At the
second contact the gcd cannot fail via two, since all
remaining distances are even. An odd prime now allows
only distances $h-jp$ with $j$ odd, hence at most
$2\lceil(h-1)/6\rceil$ later contacts. If instead the
second contact has no short exit, there are at most
$h-1-2\lfloor D/2\rfloor$ later contacts of its parity.
Either bound plus two is at most $19h/20$ for $h\ge7$.
For the latter inequality $D\ge3$ suffices through $h=13$,
and $D\ge(2h-6)/3$ thereafter. A failure of the number
of exits at the first or second payment costs at most
three payments in total.

Only a first failure of the short-distance test at $h=7,9$
remains. The opposite interval then has exactly $h$
consecutive positions. To pay at least $h$ times, at
least $h-1$ of these must occur later in the list. At
the second payment there is another such position within
distance two, even if the second contact is an endpoint.
Its remaining $h-2$ or more companions cannot all have
opposite parity, since the interval has only $(h+1)/2$
positions of either parity. Nor can they all give a
common odd prime. Distance $h$ is absent in this interval,
so there are at most $2\lfloor(h-1)/3\rfloor<h-2$
such positions. This proves the local bound.

Summing, the total charge is at most $19W_s/40$, strictly
less than (1). At termination some link survives. Discard
isolated blocks. At every remaining contact all three
properties of a good arrival now hold simultaneously.

## A path with a prescribed residue test at each special turn

Choose a longest path of distinct remaining blocks with
turns prescribed at internal indices $i=1,2,\ldots$
as follows. The first edge is arbitrary and exists. Use
residues modulo $P$.

* At residue zero, leave the turn free.
* At residue $j$ for $1\le j\le B-1$, choose any exit
  with $h-d$ **not divisible** by $j+1$.
* Else choose any exit with $d\le D$.

These choices are available at every arrival by the three
properties just proved. The endpoint has no turn condition
until departure. The path has length at least $P$ because
a permitted departure cannot return to the preceding block
or create a cycle of length less than $G$.

Use the last positive multiple of $P$ on this path as
pivot, including the endpoint if applicable, and keep
the prefix through that pivot. Explore two different
departures at the pivot, following the rules thereafter.
As in the [two-return proof](../../boundary015/QUOTIENT.md#choosing-turns-before-closing),
each branch must reach the prefix again in at most $P$
links by maximality. Indeed visiting $P$ new blocks would
lengthen the chosen path. A repetition on a branch, a
return to the pivot, a meeting of the two branches before
the prefix or a common target would make a cycle of at
most $2P$ links. These are impossible by girth.

There are three simple rings of blocks, one per return
with its prefix segment and a third using both branches
and the segment between their targets. At least one
ring lifts to even length. Label each link modulo two
by its length plus the colors of its contacts in fixed
alternating colorings of the blocks. The sum of labels
gives the parity of every lift on a ring, and the third
ring is the symmetric difference of the first two. Every
choice of arcs in the blocks gives a simple cycle in the
original graph since the blocks on the ring are distinct
and the new links are disjoint.

Fix this even ring. It has a segment of $N\ge H$ consecutive
scheduled turns in the strict interior of the prefix
interval it uses. Indeed at most $2P+2$ blocks are outside
that interior and the ring has at least $G$ blocks. These
turns may be read in the original order along the path.

## Hitting a power

Let $L,U$ be the minimum and maximum lengths of lifts.
At a block of length $2h$ with turn $d$ and outgoing link
of length $l\le3$, the contribution to $U-2L$ is
$2h-3d-l$. It is at least one at a short prescribed turn
and at least $-B$ everywhere. At most $B(N/P+2)$ of the
$N$ turns are free or special. Thus
$$
  U-2L\ge N-(B+1)B(N/P+2)-B(2P+2)\ge N/2 .
$$

The independent length changes in half-units are $h-d$,
all between zero and $B$. Reserve the special turns from
$B$ full periods in the segment. In each such period their
increments have gcd one, since for each integer from two
through $B$ one of the increments is not divisible by it.
Among the ordinary short turns reserve also $2B^2$ copies
of one common positive increment $a$. Indeed there are
at least $N-B(N/P+2)>2B^3$ ordinary turns and their
increments are positive since $D<h$.

Using at most one special turn per reserved period, every
residue modulo $a$ is attainable. Start with zero and
process periods in order. If a nonempty set of residues
does not grow when unioned with its translates by each
increment of that period, it is invariant under all those
translations. Their gcd is one, so it is already the whole
group. Otherwise its size grows by at least one. Thus
$B$ periods suffice, and the chosen increment sum for
any residue is at most $B^2$.

Using the reserved copies of $a$ as well gives every
integer in $[B^2,2B^2a]$ in half-units. Subtract the chosen
representative of its residue and use copies of $a$ for
the difference. Each unreserved increment can be taken
or omitted, extending this interval by its value without
a gap. All reserved special turns together have total
at most $B^3$. Consequently the attained lengths include
every even integer in
$$
                    [L+2B^2,\ U-2B^3].
$$
Since $U-2L\ge N/2\ge 2B^3+4B^2$, this interval contains
a power of two, the desired contradiction.

The proof uses the oddness of $h$ in the deletion count.
It does not supply the same estimate for general even $h$,
nor for the small lengths six and ten. A short cycle in
the projection need not itself have a dyadic lift.
