# Closing the path using up to eight returns

**Theorem.** Let $G$ be a finite simple graph with pairwise disjoint
cycles called blocks, each of length in $[m,H]$. We assume at least
one block. A specified family of routes consists of simple paths
of lengths in $[1,p]$ joining different blocks, with their interiors
outside all blocks. A corner is active if it is an endpoint of some
route. Assume the following properties.

* At least $0.35M$ corners of each block of length $M$ are active.
* At most $8H/m$ corners of any block have a route to any one
  other specified block.
* At most one corner of any block has a route whose interior meets
  the interior of any one specified route.

With integer parameters
$$
 1\le p\le m/1000,\qquad B=\lceil H/m\rceil,\qquad
 J=\lceil300\log_2 H\rceil,\qquad P=1400B+1,\qquad
 K=1000BJP,\qquad m\ge10^8 KB,
$$
the graph contains a simple cycle of length $2^k$ for some $k\ge2$.

In particular [the flow argument](FLOW.md) supplies these hypotheses
on a nonempty subfamily of cycles in a shortest-first packing under
its mass condition. The proof works at unbounded degree
whenever the three stated conditions on routes hold.

## A path of blocks

Take a path $B_0,\ldots,B_t$ with all blocks distinct, specifying
one route $P_i$ from $B_i$ to $B_{i+1}$ for each step. Require that
the route interiors be disjoint and the internal turns obey the
[arithmetic rule](RANGES.md). Maximize the number of steps.
At least one step is possible. The rule depends only on the prefix
and offers at least $M/200$ active departure corners, all different
from the arrival corner.

We refer to the hit of a return to the path as follows. If the new
route first meets the interior of a previously used route $P_{s-1}$,
truncate at the first such point and give the hit index $s$.
If there is no interior meeting but the route ends on $B_s$, this
is a direct hit of index $s$. One can forbid an index in advance by
excluding departures towards $B_s$ and departures whose routes meet
the interior of $P_{s-1}$, when present. This costs at most
$8H/m+1\le9B$ corners, even if we discard a corner as soon as
**some** route from it has the forbidden property. Blocks and route
interiors can also be forbidden separately.

At $B_t$ forbid indices $0$ and $t-K-4$ through $t$, ignoring
indices outside the path. Some allowed departure remains, and its
route must hit the path, since otherwise it extends the path.
Hence a hit with $1\le s\le t-K-5$ exists and $t\ge K+6$.

## When the last four blocks all have odd length

Use the return just found. For an interior hit, complete the
return to $B_s$ along the part of $P_{s-1}$ from the hit to that
block. This part has no interior intersection with the subsequent
path or the new route before its hit. For a direct hit use the
arrival corner there. Join to the forward contact on $B_s$ by
one arc, possibly of length zero. At $B_t$ use one arc to join
the arrival and departure corners.

The run at $s+1,\ldots,t-4$ has at least $K$ prescribed turns.
The three further internal turns at $t-3,t-2,t-1$ each offer an
odd increment, since each is in an odd block. Subset sums of
three odd numbers attain every residue modulo four. Indeed each
is $1$ or $-1$ modulo four, giving four consecutive signed sums
from minus the count of negative signs to the count of positive
ones. Choose these three turns to make the total length zero
modulo four when the long run uses its lower weights. All lengths
outside the long run total less than $10H$, including the return,
the three turns with their incoming links, the last incoming link
and the two end arcs. Simplicity holds for either arc at every
turn because the blocks are disjoint and the return was truncated
at the first hit. [Combining runs](RANGES.md#combining-runs)
now gives the desired dyadic cycle.

## Many returns to one even block

Otherwise fix an even block $B_r$ among $B_{t-3},\ldots,B_t$.
Only the prefix through $B_r$ will be retained. We construct
$4000$ arms, each a path from a distinct corner of $B_r$ to a hit
of the prefix with index $s$ in $[1,r-1]$. Any two indices differ
by at least $K+1$. Before their hits these arms will avoid the
prefix except at their starting corners. Their intermediate
blocks are mutually disjoint, and their route interiors are
disjoint up to the truncations.

For each arm begin again with the original prefix through $B_r$,
with its original turn history. Extend following the arithmetic
rule until a hit on the prefix. Use these exclusions at every
step.

* Forbid the indices $0,r$ and every prefix index within $K$ of
  an earlier arm's hit index. Also forbid all original blocks and
  routes beyond the prefix.
* Avoid the fresh blocks and route interiors used in any previous
  arm, including the entire original route that was truncated
  at its hit. Avoid the fresh blocks and route interiors already
  used in the current arm. At $B_r$ exclude all previous starting
  corners.

If a selected route does not hit the prefix, it goes to a fresh
block and gives a legal extension of that prefix. By the maximality
of $t$ there are at most $t-r\le3$ such steps. Thus the counts
in these exclusions are valid inductively. There are fewer than
$40000K$ forbidden items in total. Indeed each earlier arm costs
at most $2K+1$ indices, three fresh blocks, four routes and one
corner, in addition to a bounded number of items from the original
suffix and current arm. Each item costs at most $9B$ corners.
Their total cost is less than $m/200$. Consequently a further
choice is always possible, and by the fourth step at latest there
must be a hit. Stop at this first hit. Use the shorter arc at any
fresh intermediate block. This proves the assertion about the arms.
In particular each has length at most $3H+4p$.

## Combining the returns

On the original prefix fix the shorter arcs in the internal
blocks. Number the corners of $B_r$ in cyclic order by
$0,\ldots,M-1$. Write $F_i$ for the length along the prefix
from the departure on $B_0$ to the departure on $B_i$, for
$0\le i<r$. Thus $F_i-F_{i-1}=l_i$, the lower weight of
turn $i$ including its incoming route.

For each arm write $a$ for its length, $x$ for its starting
coordinate and $s$ for the hit index. There are two ways to
attach its hit to the prefix, depending on the direction
we will use.

* To go right, reach the departure corner on $B_s$. At a direct
  hit take a shorter arc there. At an interior hit first use the
  tail of $P_{s-1}$ to reach $B_s$, then its shorter arc. Write
  $b^+$ for the added length.
* To go left, reach the departure corner on $B_{s-1}$. At a direct
  hit take a shorter arc on $B_s$ to its incoming corner, followed
  by the reversed $P_{s-1}$. At an interior hit use the initial
  part of that route in reverse. Write $b^-$ for this length.

In both descriptions coincident contacts use an arc of length
zero. Record the following three residues modulo four:
$$
            x,\qquad a+b^+-F_s,\qquad a+b^-+F_{s-1}.
$$
Among the arms, at least $50$ agree on all three residues since
there are only $64$ triples. In increasing order of their hit
indices, choose eight with strictly monotone starting coordinates.
Indeed without such a subsequence, the lengths of the longest
increasing and decreasing subsequences ending at each term would
form distinct pairs in $\{1,\ldots,7\}^2$, giving at most $49$
terms. Write $z$ for the sum of the last two common residues.

For two such arms with indices $s<u$, attach the first to the
right and the second to the left. The path between the starting
corners of these arms includes the run $s+1,\ldots,u-1$, which
has at least $K$ prescribed turns. Its lower length is
$$
              a_s+b_s^+ + (F_{u-1}-F_s) + b_u^-+a_u
                \equiv z\pmod4 .
$$
Here subscripts on the arm data refer to their hit indices.
This description counts each used route or route segment exactly
once, including at interior hits.

If $z=0$, take just one pair of arms and connect their starting
corners by the nonwrapping arc on $B_r$, whose length is divisible
by four. Otherwise choose $1\le k\le4$ with $kz+M=0$ modulo four.
This is possible because an odd $z$ is invertible modulo four,
and for $z=2$ the even length $M$ permits $k=1$ or $k=2$.

In the latter construction take the first $2k$ of the monotone list. Pair
consecutive arms by the prefix intervals just described. On $B_r$
join the second corner to the third, the fourth to the fifth,
and so on, and the last to the first. Use the intervening arcs in
the cyclic order of the list, reversing the orientation of the
circle if necessary. For $k=1$ take the arc from the last back to
the first in this orientation. These arcs have disjoint vertex
sets. Their total length is $M$ modulo four, since the omitted
arcs are ordinary coordinate differences between equal residues.
Thus the full lower length is $kz+M=0$ modulo four.

The prefix intervals are disjoint, with disjoint blocks even
after the attachments. Each left attachment uses at most the
block of its hit and the preceding route, and each right attachment
at most the same pieces on its own end. Different hits are
separated by at least $K+1$. Every truncated arm avoids the
interiors of all used prefix pieces until the specified hit, and
the arms are disjoint outside the prefix and $B_r$. The two
alternating pairings form **one** cycle visiting the selected
corners in order. In particular the several arcs in $B_r$ do not
cause repeated vertices. These properties persist when any
prescribed turn in a run takes its other arc.

There are at most four runs. The remaining pieces have total
length at most $8(3H+4p+H+p)+H<50H$, including all the arcs on
$B_r$. The [combining-runs conclusion](RANGES.md#combining-runs)
therefore produces a simple dyadic cycle, proving the theorem.
