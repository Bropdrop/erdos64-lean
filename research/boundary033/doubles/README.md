# Two doubled neighbors of one path

Assume the [contact hypotheses](../../boundary032/README.md). The
finite simple cubic graph has girth ten and no simple dyadic cycle,
every edge is on one to three ten-cycles, and every vertex has a
missing turn. All ten-cycles are faces. Join wide partners in $H$.

Let $X,Y,Z$ be three different clean path components of $H$, allowing
one-face components. Within each path there are no meetings except
the consecutive wide contacts. Assume **no meeting between $Y,Z$**.
Suppose both $XY$ and $XZ$ have two links of opposite signs within
each pair. By [parallelism](../../boundary032/parallel/) two is the
maximum, and opposite signs are automatic unless both components
of a pair have order two.

In the spine of each path insert the wide contact nodes between
successive faces. A link attaches at the face for a singleton or
at the contact node for a wide owner. Each double gives an
unbalanced incidence circuit using the two links and the intervening
spine paths. Write $m,n$ for their orders in faces and $N=m+n$.
Each circuit has two width-one joins. All other joins have width
three. The two spans on $X$ are the inclusive spine paths just used.

**Conclusions.**

* If the two spans share an incidence edge then $N\le13$ and the
  balanced circuit obtained by cancellation has order five or six.
  Its faces contain both members of some isolated pair in $H$.
  In particular, if none of $X,Y,Z$ is an isolated pair, these two
  doubles cannot overlap in an edge.
* If the spans are disjoint in faces, with $h$ intervening faces,
  then $N<4h+20$. For $N\ge12$ every even length in
  $[2N+8+4h,5N-10+4h]$ occurs as a simple cycle. The following
  necessary restrictions also hold.

| $h$ | Possible totals after the tests |
|---|---|
| 0 | 6 through 9, or 13 |
| 1 | 6 through 13 |
| 2 | 6 through 12 |
| 3 | 6 through 11, or 23, 24 |
| 4 | 6 through 10, or 21 through 23 |

This leaves open spans meeting just at a face, meetings of the other
two components, and coexistence at larger separations. We do not
assert realizability of the rows.

Run from the root

~~~sh
python3 -B research/boundary033/doubles/check.py
g++ -O3 -std=c++17 -Wall -Wextra research/boundary033/doubles/overlap.cpp -o /tmp/overlap33
/tmp/overlap33
~~~

## Cancellation

If the spans share an edge their intersection is a path $Q$.
Let $t$ count the faces strictly inside it, and $\delta$ its
face ends. The symmetric difference of the unbalanced circuits
is one balanced simple incidence circuit on
$$
                         s=N-2t-\delta
$$
faces, with four unit joins. In order it uses one outer stretch
of $X$, the arm in one neighbor, the opposite outer stretch
of $X$, and the arm in the other neighbor. Each is nonempty.
Indeed a common end of both spans must be a face as a contact
node has only one external mark. Even at such an end the two
links use that face.

All meetings are accounted for by the four links and the spines.
When $t\ge1$ the new circuit is clean. When $t=0$ the omitted
path is face-contact or face-contact-face. A face end $F$ has a
link at a singleton and an unscheduled three-edge run shared with
the opposite stretch. This run lies strictly inside an arc of
length at least five. Using the shorter arc at $F$ avoids all
extra identifications. This also works when the run is shared
with an owner at a scheduled mixed join.

Use the [one-arc rule](../../boundary029/lifts/). Between widths
$a,b$ the arc lengths are positive with sum $10-a-b$, excluding
$2,2$ when both widths are three. A join costs zero or its width.
Number arc choices so equal successive bits give empty joins,
except at closure. A lift without unintended intersections is
simple. Length at most ten is forbidden by girth and the private
edges on the selected arcs. Balance gives even length. For order
$s\ge44$ fix a shorter arc at one unit join, using $F$ if needed.
The [ten-position argument](../lengths/README.md#a-long-free-segment)
with one fixed position and four unit joins gives all even lengths
from $2s+16$ through $5s-11$, reaching a power of two. This
argument uses only the free segment and the mean and flip costs.

For finite computations bit $i$ represents cost $i$. Across width
$a$ to ordered lengths $d,e$ extend the two masks by
$$
       ((x\cup(y+a))+d,\ (y\cup(x+a))+e)
$$
with addition denoting translation. At closure use the even one
of $x\cup(y+a), y\cup(x+a)$ for the starting width $a$.
Both arc orders are allowed. [check.py](check.py) tracks the next
width and unit count, trying both possible next widths. Under
one key componentwise supersets may be dropped even up to
interchange since all extensions are monotone, both orders
are tried, and the nonempty even closure is forced.
For orders 14 through 43, start with incoming width one,
outgoing $b$ and a shorter choice $1\le d\le(9-b)/2$,
using masks $(2^d,0)$. All four-unit closures hit a forbidden
length.

### Orders seven to thirteen

[overlap.cpp](overlap.cpp) uses the [shared search and core
test](../short/diagonal.cpp). For a clean circuit start at a
position between width one and three, which exists. Use the
shorter choice first. For the extra meeting start at $F$ with
incoming width one and take $1\le d\le4-b$ since the other
arc needs five edges. In either case enumerate all remaining
ordered lengths and widths as above. The closing twist is the
parity of the sum of the zero-choice lengths. A prefix is
memoized only if every continuation hits 16, 32 or 64. The
key records both masks, remaining size, remaining unit count,
next width and parity so far. All costs are at most $8s$.

For each miss recover the second initial choice. Suffix masks
$R$ include the closing join with the opposite twist, and the
join preceding each suffix. On a clean circuit this always
finds a hit. Otherwise test every possible second site of the
extra run. Count unit joins from just after face zero. The
opposite $X$ stretch lies between the second and third of them.

* For a face site try every strictly internal three-edge subpath
  of either arc on that stretch. Omit a site only when a hit
  uses the other arc there, by adding prefix and suffix costs.
* At the entering or leaving unit join take the central edge
  and its two lateral edges on the $X$ side. Each adjacent arc
  must have room for a lateral and a private edge.

Identify with each strictly interior three-edge subpath of the
long arc at zero in both directions. Keep a simple union of
maximum degree three. Traverse simple cycles through length 32
from their least vertex in both directions. Reject girth below
ten, 16, 32 or more than $s$ ten-cycles since another would
lack a private edge.

At a scheduled width-three join the narrow partner is external.
If it meets the core only there, a simple path of length 23 or
55 between the middle endpoints gives 32 or 64 with the partner.
Otherwise one of its two fresh gaps from this edge has length
one through four since another site uses at least one edge.
Its other end has degree two in the union. Test both starts
and every such endpoint against all old simple paths to depth
31. Forbid sums through ten or equal to 16 or 32. Equality to
ten is excluded because the gap and old path between distinct
contacts use private edges of different faces. If neither kind
of partner is possible reject the core.

| Order | Clean initial misses | Extra initial misses | Gluings tested | Reaching partner test |
|---|---:|---:|---:|---:|
| 7 | 794 | 932 | 3844 | 1 |
| 8 | 62 | 62 | 40 | 0 |
| 9 through 11 | 0 | 0 | 0 | 0 |
| 12 | 133934 | 8 | 16 | 0 |
| 13 | 45648 | 22822 | 89688 | 2377 |

None survives.

### Bounding the omitted path

Order four contradicts the [square classification](../../boundary029/small/).
At five and six the circuit is shortest balanced among its
own faces. The only possible shortcut is the omitted $Q$ for
$t=0$, giving the two original unbalanced circuits. Thus the
[restricted short-circuit lemma](../../boundary032/mixed/)
forces an isolated pair. It remains to bound $t$ when positive.

If $\delta>0$ use the arc containing the unscheduled run at
a face end. Its cost is between five and $8-b$ for incoming
width one and outgoing $b$. Replacing the run by seven edges
of the first omitted face adds four. The replacement contains
the next run, so one can add $4j$ for $1\le j\le t-1$,
leaving one face unused to avoid the far end.

Otherwise at an end contact use the two scheduled arcs giving
an empty mixed join. Choose the cheaper complementary pair.
With outer widths $a,b$ their sum lies between two and
$9-(a+b)/2$. At the shared run $abcd$ (here letters denote
vertices), the lift uses only a lateral edge, say $ab$,
and misses $c,d$. Replacing that edge by the other nine edges
of the first omitted face adds eight. As before one can use
$j$ omitted faces for any $1\le j\le t-1$, adding $4j+4$.
All replacements are simple by cleanliness and the complete
list of links.

In `overlap` start the masks with the specified arc or pair,
charging the middle unit join of the pair as empty. Test every
even closure with the indicated increments including zero.
With a face end, three available steps at order five or two
at six suffice. With two contact ends two steps suffice.
Thus $t\le3$ at five and $t\le2$ at six, giving $N\le13$.

## Separated spans

Open each unbalanced double toward the other as in
[packet 032](../../boundary032/returns/#opening-an-unbalanced-circuit).
On the first face the incoming unit link either uses a singleton
or shares the center of the bridge's first wide run $abcd$.
In the first case take the arc containing this run and delete
the run. In the second case take a shorter arc using, say,
$ab$, delete $ab$, toggle $bc$ and add $cd$. This gives simple
even terminal paths from $a$ to $d$. The other faces meet this
run at most on $bc$ in the mixed case. The first contribution
excluding joins is two if the following width is three, by the
two-wide face pattern. Otherwise it lies between one and four.
When the order is three and the following width is one,
the contribution must be four. Indeed the
[triangle lemma](../../boundary032/mixed/#a-triangle-with-a-wide-wide-join)
gives gaps four and four on this face. Thus a separate unscheduled
wide run could not fit and the link must be mixed.

Use both rails of each intervening face, adding $4h$ to
the two path lengths. They form one simple cycle since they
give two disjoint connections between terminal pairs. At
$h=0$ at most one end uses the common center so the two paths
meet only at the terminals. All other intersections are
excluded by the hypotheses.

Use the same masks with two unit joins and the indicated first
contributions. The opening determines the even closing twist.
Test the displayed interval by adding every pair of masks of
orders three through nineteen whose total is at least twelve.
To justify this finite range use the following induction.

Write each larger size as $s+2k$, $s=18,19$. Follow the
[normalization proof](../../boundary032/returns/#finite-induction-on-two-further-faces)
with cut $p=2s+27$, retaining $[2s-4,5s+5]$. Below $p$
translate by $4k$, at or above by $10k$, filling the middle
interval in that parity. Every stored coordinate contains its
parity throughout $[p-14,p+14]$. Two further steps translate
by some $2\le j\le16$. Normalize an output at low index $i$
by taking its bit $i+4$, at high index $i$ by taking $i+10$.
The low source is at most $p+1$, the high at least $p-6$,
so the dense band permits the required translations even
across the cut. The shifted band fills the new middle interval
as well. Closure adds at most one and preserves this argument.
The deterministic rows repeat after six and seven distinct
families respectively. Include every family's closed masks.

For clarity, expansion also lifts the interval test on **sums**.
Every retained closed mask has gaps at most eight, checked
directly. Expansion preserves this property by the dense band.
When expanding one summand, each value $y$ of the other gives
a filled interval around $p+y$ from at least thirteen below
the low translate to thirteen above the high translate in
even steps. These intervals overlap across all $y$. Below this
common coverage every old sum can be translated at the low
rate, and above it at the high rate. Thus the lower bound
increases by $4k$ and the upper by $10k$. Apply twice if
needed.

Set $L=2N+8+4h$, $U=5N-10+4h$. If $N\ge4h+20$ then
$U\ge2L-6$. For even $N$ the lower endpoint is a multiple
of four, so the next power at or above it is at most $2L-8$.
For odd $N$ this bound becomes $2L-4$. At $N\ge4h+23$
this suffices. At $N=4h+21$ the only possible obstruction
would be $2L-4=24(h+4)$, which is divisible by three.
This proves $N<4h+20$. For $h\le4$ it suffices to test totals
through 35. The checker also computes the actual unnormalized
rows up to that size and tests sums shifted by $4h$ against
16 through 256 in powers of two. The table records the remaining
totals. All tests here are external calculations.
