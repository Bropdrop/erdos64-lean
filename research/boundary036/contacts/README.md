# A top gap bound from triples of contacts

These are written results for simple finite graphs. No cycle or
terminal length is excluded in the hypotheses. Fix an integer $k\ge4$.

* **Terminal paths.** Suppose $H$ has nonadjacent terminals
  $x,y$, the completion $H+xy$ is cubic and 3-edge-connected,
  and $H$ has girth at least $2k+9$. If $D\ge16k^4$ is the
  maximum simple terminal path length, there is a simple terminal
  path of length strictly between $(1-1/k)D$ and $D$.
* **Cycles.** Suppose $H$ is cubic and 3-edge-connected and has
  girth at least $2k+3$. If $D\ge16k^4$ is its circumference,
  there is a simple cycle of length strictly between
  $(1-1/k)D$ and $D$.

For $k\ge160$ the [order estimate](ORDER.md) makes the lower
bound on $D$ automatic in both cases.

The terminal conclusion applies with arbitrarily many long bridges
of a longest path. In particular, in the cubic case of the
[return reduction](../../boundary034/rotations/BRIDGE.md) every
actual return of length $b$ gives a simple cycle of length strictly
between $(1-1/k)D+b$ and $D+b$. The cycle result removes the
cyclic edge connectivity requirement of the
[earlier girth bound](../../boundary035/gap/high.md) for the
stated range of circumferences. A new ingredient is a bound on
**all contacts with cyclic exterior components together**, even
when many three-edge cuts are allowed.

## A common setup

Suppose the respective open interval contains no such length.
Take a longest terminal path or longest cycle, of length $D$.
Use the parameters
$$
 h=\lceil D/k\rceil,\qquad
 (G,a)=
 \begin{cases}
 (2k+9,h+2k+9)&\text{for terminal paths},\\
 (2k+3,0)&\text{for cycles}.
 \end{cases}
$$
In the path case add an artificial $x$–$y$ path of length $a$
with new internal vertices. This closes the chosen path to a
circle $C$ of length $t=D+a$. In the cycle case just take the
chosen cycle for $C$. The ambient graph has girth at least $G$.
In the path case this holds since $a\ge G$. Every vertex on
the original path or cycle has one remaining edge. We call these
vertices positions and use the order along the original path or
around the original cycle.

A return is a simple path with distinct ends on $C$, internally
off $C$, using no edge of $C$. For a return of length $p$ let
$\delta$ be the spacing of its ends along the original path, or
their shorter cyclic distance in the cycle case. Replacing the
intervening segment gives a simple terminal path or cycle. Thus
$$
                 \delta=p\qquad\text{or}\qquad \delta\ge h+p .
                                                               \tag{1}
$$
If two returns at the same pair of positions differ in length,
then $\delta>h$, since otherwise both lengths equal $\delta$.
Also a return with $2p<G$ forces the second alternative by
girth. For two returns with disjoint interiors and alternating
ends, another replacement removes two disjoint arcs of $C$
and inserts both returns. If the four ends in cyclic order
are $i,i',j,j'$ with returns $ij,i'j'$, the arcs $ii',jj'$
can be removed, leaving a **single** simple cycle. We use this
replacement in the terminal case only when the removed arcs
miss the artificial path's edges. The new cycle then still
contains that path and opens to a simple terminal path.
In either case the sum of the removed arc lengths minus the
sum of the return lengths must be zero or at least $h$.

## Each exterior component has at most $k$ contacts

A component $Z$ outside $C$ attaches to positions by edges
whose ends on $C$ are its contacts. These are distinct by
cubicity. Any edge cut isolating part of $Z$ from $C$ has at
least three edges by the assumed edge connectivity, applied
in the original graph or the completion.

Every maximal 2-connected cyclic block $B$ of $Z$ has at least
three vertices of degree two in $B$, called ports. Indeed the
edges leaving $B$ leave distinct ports and there are at least
three. Each leads to a contact by an arm off $B$ that meets $C$
only at its end. No component of $Z-V(B)$ can join two ports,
since that would give an ear enlarging the block. Such a component
must reach $C$ or it would have only one edge to the rest. The
arms from different ports are therefore disjoint.

In fact **every** pair of ports in $B$ admits simple paths of
different lengths inside $B$. Otherwise the
[bipolar ordering argument](../../boundary035/gap/high.md#the-exterior-of-a-longest-cycle)
gives $k+1$ ports pairwise admitting different lengths. For
clarity, with a constant-length pair as source and sink, orient
a bipolar ordering forward. Ranks are well defined by directed
path length from the source, as seen by appending a common
directed suffix to the sink. Take a shortest directed path
from a split (outdegree at least two) to a later merge
(indegree at least two). Such paths exist by the source and
sink degrees. Its interior vertices have degree two. There is
a second directed path between the same split and merge.
Indeed otherwise a source prefix entering the merge by another
edge and a sink suffix leaving the split by another edge are
disjoint, since any intersection gives that second path. They
avoid the chosen interior by its forced steps. Joining them by
traversing the chosen path backwards gives a simple source–sink
path strictly longer than the directed length. The second path
thus exists and is internally disjoint from the first, again by
forced steps. They have the same length $l$ by rank and $2l\ge G$.
Use the first $k+1$ interior vertices of the first path, possible
since $l\ge k+2$. Each pair has different lengths on the two
arcs of this cycle.

Extending to contacts via the disjoint arms gives $k+1$
positions pairwise spaced more than $h$ by (1), impossible
on a path or circle of length $D\le kh$. This proves the
assertion about every pair. In particular any two contacts
whose route through $Z$ traverses a cyclic block have returns
of different lengths, by varying the part in that block.

Now adjoin the contacts as leaves to $Z$ and replace each
cyclic block by any tree joining its exiting edges, with all
internal vertices of degree three. This gives a tree since
the cyclic blocks of a subcubic graph are vertex-disjoint and
all remaining edges are bridges. Such a replacement tree exists
for any exit count at least three by iterated leaf splitting.
If there were $k+1$ or more leaves, the
[tree diameter lemma](../../boundary035/gap/high.md#the-exterior-of-a-longest-cycle)
gives $k+1$ of them at pairwise tree distances at most $k+2$.
For each pair either their route traverses a replaced block,
giving different return lengths, or it is an actual return of
length at most $k+2$. In the terminal case $2(k+2)<G$, so
all $k+1$ contacts are pairwise spaced more than $h$, impossible.
In the cycle case already **$k$** leaves are impossible. Apply
the same lemma with $k$ leaves at distances at most $k+1$,
so $2(k+1)<G$. In that case $k$ cyclic gaps greater than $h$
would exceed $D$.

Consequently each component has at most $k$ contacts, at most
$k-1$ in the cycle case. Now the entire replacement tree has
diameter at most $k-1$ since it has at most $k-2$ internal
vertices. **All** contacts in a component are therefore
pairwise spaced more than $h$ by the same argument.

## Packing triples from cyclic components

Use $2k$ consecutive boxes partitioning the $D+1$ positions
in the terminal case or $D$ positions in the cycle case,
as evenly as possible. In each box the spacing is at most
$\lfloor h/2\rfloor$, since
$\lceil(D+1)/(2k)\rceil-1=\lfloor D/(2k)\rfloor$.
Each component has at most one contact per box.

For a cyclic component with $r$ contacts fix one cyclic block.
Partition its contacts according to which of the block's ports
leads to them. Every port gives a nonempty part. Any pair
from different parts has variable return lengths. Thus at
least $r-2$ distinct triples of boxes have contacts from
three different parts. Indeed merge parts into three nonempty
groups of sizes $u,v,w$. Their product is at least
$u+v+w-2=r-2$.

Two different components cannot supply the same triple.
The two contacts in each box are distinct. In two of the
three boxes they occur in the same order by the pigeonhole
principle. The returns between those two boxes in the two
components have alternating ends and disjoint interiors.
Apply the two-return replacement, removing the two short
within-box arcs. Their total length is at most $h$, so
the saving must be zero for **every** choice of the return
lengths. This contradicts variability. Therefore the total
number $M$ of contacts with cyclic components satisfies
$$
                     M\le 3\binom{2k}{3}<4k^3.                \tag{2}
$$

## The remaining positions

We give the ordering calculation to track the lost positions
and the artificial path. At each position except the $M$
discarded ones select returns as in the
[periodic ordering proof](../../boundary035/gap/high.md#selecting-short-returns).

* Select the chord if present.
* In an exterior tree use a two-edge return to a sibling leaf
  when possible.
* Otherwise take one nearest leaf in each other branch from
  the parent. Each branch has $b\ge2$ leaves, with $b\le k-3$.
  A nearest leaf is at distance at most $1+\lfloor\log_2 b\rfloor$
  from the parent, by binary branching. Thus each selected
  return has length $p\le 2+b/2\le(k+1)/2$.

All selected lengths are at most $(k+1)/2$, and at each
retained position the sum of $G-2p$ over its selections is
at least $G-4$. For the third case use
$2(G-k-1)\ge G-4$. Both circular spacings of a selected
pair are at least $h+p$, by (1) and, if applicable, $a\ge h+p$.

Lift the indexing periodically to the integers. Take $N$
whole periods of starts, listing each selection as $(i,j)$
with
$$
                    i+h+1\le j\le i+t-h-1 .
$$
Sort by start, breaking ties by increasing end.
Consecutive terms of any nondecreasing subsequence of ends
satisfy
$$
                     i'-i+j'-j\ge h+2.                       \tag{3}
$$
Indeed for equal starts the two ends are leaves of one tree
at spacing at least $h+2$, and likewise for equal ends.
For strict increases the sum already suffices when $i'\ge j$
or $j'\ge i+t$. Otherwise the returns alternate. If (3)
fails, the removed arcs have total length at most $h+1$,
so cannot include the artificial path. The returns cannot
use the same tree since their starts would then be separated
by at least $h+2$. Thus the saving is zero or at least $h$.
The latter implies (3). Zero gives a cycle on the two removed
arcs and both returns of length $2(p+p')\le2k+2<G$.

By telescoping, a nondecreasing subsequence has at most
$1+(2Nt+t)/(h+2)$ terms. Group terms by the length of the
longest nondecreasing subsequence ending there. Each group
has strictly decreasing ends. Consecutive members of such
a group satisfy $i<i'<j'<j<i+t$ and
$$
                       i'-i+j-j'\ge G-p-p'.
$$
For different bridges this follows by girth on the cycle
using the indicated arcs. If both returns use the same tree,
each indicated arc has length at least $G-(k-1)$ by girth
and the tree diameter bound, also sufficient. The left
sides telescope to at most $t-2h-2$. Including the two
endpoint corrections, the sum of $G-2p$ over a group is
at most $t-2h+G-4$, also for singletons.

There are at least $N(t-a-M)$ retained starts. Summing,
dividing by $N$ and letting $N$ tend to infinity gives
$$
       (t-a-M)(G-4)\le \frac{2t}{h+2}(t-2h+G-4).
$$
Equivalently
$$
             G\le \frac{2t}{h}
              + \frac{M+a}{t}(G-4)(1+2/h).                  \tag{4}
$$
Since $D\ge16k^4$, we have $h\ge16k^3$ and $M/t<1/(4k)$.
In the cycle case (4) gives
$G<2k+(2k-1)(1+2/h)/(4k)<2k+3$.
In the path case $G=2k+9\le k^3$, so
$2t/h\le2k+2+1/8$. Also $h/t\le1/k$ since
$kh\le D+k\le t$, and $G/t\le1/(16k)$.
Thus the second term in (4) is at most
$$
                \frac{21}{16k}\,(4k)\,\frac{11}{10}<6 .
$$
Both cases contradict the chosen $G$.

The result locates another length near the upper endpoint.
It does not make the new path a longest path to which the
argument can simply be applied again, and it does not force
a dyadic hit.
