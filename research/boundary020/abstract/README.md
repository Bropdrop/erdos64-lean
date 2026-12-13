# Three kinds of turns and a seventh cycle

This is a written extension of the
[three-cycle method](../../boundary019/plain/TURNS.md).
It allows a third turn whose two available lengths differ by five.
One application mixes pentagons and heptagons, with the link length
rule below. For earlier results on heptagons, including a finite
check allowing several links at one position, see
[packet 015](../../boundary015/pivot/README.md).

## Theorem

Take a finite simple graph $J$ with a nonisolated starting vertex
$r$. At each vertex classify every unordered pair of different
incident edges as $N,F$ or $W$. These letters denote choices from
the following sets of contributions to the total on a cycle.
$$
                 N=\{3,6\},\quad F=\{4,5\},\quad W=\{2,7\}.
$$

Assume the following local rules.

* Away from $r$, every incoming edge has at least two exits making
  $N$ with it.
* At every vertex, if two different exits both make $N$ with an
  incidence, they make $F$ with each other. If they both make $W$
  with an incidence, they make $N$ with each other.

Then there is a simple cycle in $J$ and one choice at each turn
whose sum is a power of two at least four. The second rule implies
that two exits making $N,W$ with one incidence make $F$ or $W$
with each other. Otherwise the incidence and the $W$ exit would
both make $N$ with the $N$ exit, contrary to their $W$ relation.

As in the earlier path theorem, the first rule is needed only for
reachable arrivals. One can specify allowed oriented edges including
a first edge leaving $r$, and require two allowed $N$ departures
for each allowed arrival away from $r$. The second rule is unchanged.

### Graph application

In a finite simple graph take disjoint blocks. For a fixed
$a=2^s$, $s\ge0$, each block is a cycle of length $5a$ or $7a$
with five or seven positions spaced $a$ edges apart. Join positions
on different blocks by simple paths with disjoint interiors off
all blocks. Allow at most one path per block pair and one at
each position. Let $J$ have these blocks as vertices and paths
as edges. Require at least one edge and full position coverage
except possibly on one block. For every simple ring with $p$ blocks
of the first type and $h$ of the second, suppose its paths have
total length $a(2p+h)$.

**There is a simple dyadic cycle in the original graph.**
A convenient sufficient rule for the total is to use lengths
$2a,3a/2,a$ for links between two first-type blocks, mixed pairs
and two second-type blocks, respectively, when these are integers.
For instance take $a=2$, blocks of lengths ten and fourteen and
link lengths four, three and two. With $a=1$ and just one type
this gives two-edge links on pentagons or direct links on heptagons.

Indeed allocate $2a$ or $a$ units of path length per visit as
appropriate. The two arc choices plus that allocation, divided
by $a$, give the table below. Distances count steps between marked
positions along the shorter arc.

| Positions | Distance 1 | Distance 2 | Distance 3 |
|---|---|---|---|
| Five | $N$ | $F$ | — |
| Seven | $W$ | $N$ | $F$ |

The two $N$ exits are at distance two from each other on the five,
and at distance three on the seven. The two $W$ exits on the seven
are at distance two. Thus the local rules hold. Start on the
exceptional block if it has an edge, otherwise at any nonisolated
block, ignoring isolated vertices. Each choice of the theorem gives
an actual simple cycle of length $a$ times its sum. Each block
occurs once, its two contacts are different and its chosen arc
is simple. The connecting paths introduce no repeated vertices.

## Arithmetic of unsuccessful rings

Write $m\ge3$ for the number of vertices in a ring. A string of
letters lists all turns other than $N$, in any order. Call a string
unsuccessful when the ring admits no dyadic total. We will use the
following necessary conditions.

| Turns besides $N$ | Necessary condition for failure |
|---|---|
| $F$ | Impossible |
| $W$ or $FF$ | $m\equiv5\pmod{16}$ |
| $FW$ | $m\bmod 16\in\{3,10,11\}$ |
| $FFW$ | Impossible |
| $FWW$ | $m$ odd |

To prove the table, let $P$ be the least power strictly above
$3m$. Thus $3m<P<6m$ and $P$ is even. Compute offsets from
$3m$. Each $N$ gives 0 or 3, $F$ gives 1 or 2 and $W$ gives
$-1$ or 4. Put $d=P-3m$, so $1\le d\le3m-2$ and $3\nmid d$.

* A single $F$ gives every such $d$. With a single $W$ all
  such offsets except possibly 1 are available. The two residue
  classes start at $-1,4$ and end at $3m-4,3m+1$, respectively.
  In particular $3m-2$ is in the latter class.
  Two $F$ turns give the whole interval $[2,3m-2]$.
  Hence failure of $W$ or $FF$ requires $3m+1=P=4^j$.
  Since $m\ge3$, $j\ge2$ and $m\equiv5\pmod{16}$.
* For $FW$ the initial offsets are $0,1,5,6$. Include steps
  of three from the other $m-2$ turns. The only possible missing
  $d$ are 2 and $3m-2$. The former means $P=3m+2$ and the
  latter $P=6m-2$. For $P=3m+2$ we have $P\ge16$ and
  $m\equiv10\pmod{16}$. For $P=6m-2$, $P=16$ gives $m=3$,
  and $P\ge32$ gives $3m=P/2+1$, hence $m\equiv11\pmod{16}$.
* For $FFW$ the initial offsets are $1,2,3,6,7,8$. With at
  least one $N$ the steps of three cover $[1,3m-1]$. At
  $m=3$ use offset 7 for a total of 16.
* For $FWW$ and even $m\ge4$ the initial offsets are
  $-1,0,4,5,9,10$. In residue two use $-1,5$ as starting
  offsets, and in residue one use $4,10$. At least one
  step of three is available, so each residue class has no
  internal gap. These reach $3m-4$ and $3m+1$, respectively,
  and include all possible even $d$ in the two classes.

## Closing the paths

Suppose there is no successful ring. Starting at $r$, choose a
longest simple path taking only $N$ turns, with allowed directions
if specified. Denote its last two vertices by $y,x$ in order.
Each of two eligible departures from $x$ reaches an earlier
vertex strictly before $y$, and the two targets are different.
This follows from maximal length and simplicity of $J$ and
shows that the path has at least three edges.

Call the path through $y$ but excluding $x$ the prefix. We have
two routes $A,B$ from $y$ through $x$ to their respective
targets on the prefix. At $y$ take a second eligible exit.
If it meets the prefix this gives a route $C$ of length $c=1$
to a vertex at least two edges back. Otherwise it goes to a
new vertex $u$ in place of $x$. The path ending there now has
maximum length, so an eligible exit at $u$ hits the prefix
strictly before $y$. Take this route $C$, with $c=2$. In
particular the internal vertex, if any, is distinct from $x$.

Let $d_D$ denote the distance from $y$ back along the prefix
to the target of route $D$. Call larger $d_D$ earlier.
Close each route separately by the forward prefix from its
target to $y$. Each is a simple cycle, with all turns $N$
except possibly at the target. By the arithmetic table its turn
there must be $N$ or $W$. Call this letter the status of the route.

Now compare each pair of routes. For $A,B$ cancel the common
edge $yx$, joining the targets through $x$. For the other
two pairs join them through $y$. Close by the prefix between
the targets, empty if they coincide. Each cycle is simple as
in the [three-cycle proof](../../boundary019/plain/TURNS.md),
including at equal targets since only $C$ can have length one.
Their lengths in $J$ are
$$
 m_{AB}=|d_A-d_B|+2,\qquad
 m_{DC}=|d_D-d_C|+2+c\quad(D=A,B).
$$

Every comparison has a turn $F$ at the junction $x$ or $y$
because these two exits both make $N$ with the arrival there.
At distinct targets the earlier one uses the status turn, and
the later one uses its backward prefix edge and the return
edge. These two incidences make $N$ and the status, respectively,
with the forward prefix edge. Thus a later $N$ forces $F$ in
the comparison, and a later $W$ gives $F$ or $W$. For equal
targets the two returns use the same forward reference, so the
local rules apply directly to their two statuses.

* Two $N$ statuses give $FF$, even at equal targets. Hence
  they require comparison length 5 modulo 16. Not all three
  statuses are $N$, since the three comparison lengths have
  even sum.
* Two $W$ statuses are impossible. At equal targets the common
  turn would be $N$, leaving just one $F$. At different targets
  the comparison has $FFW$ or $FWW$. Its length is even since
  the two separate closures have odd lengths and their symmetric
  difference is this comparison.
* A $W$ status strictly earlier than an $N$ status would yield
  $FFW$. Thus exactly one route has status $W$ and its target is
  latest, allowing a tie. Both comparisons with it have $FF$
  or $FW$, so their lengths have residues in
  $S=\{3,5,10,11\}$ modulo 16.

## The final ordering and the seventh cycle

No difference of two members of $S$ is 3 modulo 16.
If $C$ has status $W$, then $|m_{AC}-m_{BC}|=|d_A-d_B|
=m_{AB}-2\equiv3\pmod{16}$, impossible. Relabel so $A$
has status $W$, and $B,C$ have status $N$. Thus
$d_A<d_B$ and $d_A\le d_C$.
If $d_C\ge d_B$ then
$m_{AC}-m_{AB}=m_{BC}-2\equiv3\pmod{16}$, again impossible.
If $d_C=d_A$, then $m_{AC}=2+c\in S$ forces $c=1$,
and $m_{AB}=m_{BC}-1\equiv4\pmod{16}$, also impossible.

This leaves $d_A<d_C<d_B$. Use **all three** returns in
one more cycle. Follow the prefix backwards from $y$ to
the target of $A$, go to $x$, then to the target of $B$,
follow the prefix forwards to the target of $C$ and take
$C$ backwards to $y$. The two prefix segments are disjoint
by the strict ordering and the off-prefix vertices are distinct.
The turn at the target of $A$ is $W$, at $x$ it is $F$,
at the target of $B$ it is $N$ and at the target of $C$
it is $F$ since its return and backward edges both make $N$
with the forward edge. The remaining turns including $y$ are
$N$. The resulting $FFW$ cycle must succeed, a contradiction.

This argument still requires two eligible exits and a simple
graph of blocks. It does not establish a partition into these
blocks, or a conclusion for all link lengths.
