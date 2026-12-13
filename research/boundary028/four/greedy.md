# Greedy detours exclude every period

Assume a periodic chain as in [the chain proof](README.md), and
no simple dyadic cycle. We may take $n\ne6$ by
[the single increase of four](short.md). Write $X_i,Y_i$ for
the arms of block $i$ on the sides through $x_{i-1},y_{i-1}$
respectively. As in [the arm lemma](arms.md) each arm consists
of the **last four** edges of a five-edge path to $z_i$.

## Capacity of one arm

A chosen arm has contacts with arms of at most two nonconsecutive
blocks. Indeed pick one contacting arm from each such block and
apply the arm lemma. More precisely, contacts with distinct blocks
use disjoint sets of vertices on this arm, by applying that argument
to every pair of representatives. Each contact uses two of the five
vertices.

Suppose one arm of block $j$ contacts **both** arms of block $i$
and also has a contact in a different nonconsecutive block. Then
the first two contacts together use at most three vertices. They
are distinct edges, since the two arms of $i$ meet only at $z_i$.
Consequently the arm of $j$ uses both incident arm edges at $z_i$.
There can be at most one such arm over all blocks nonconsecutive
to $i$. Two such arms would share a two-edge path, whereas arms
within one block meet only at their tip, consecutive blocks have
disjoint arms and faces in nonconsecutive blocks share at most one
edge. Call $j$ the **partner** of $i$ if an arm of $j$ uses those
two incident edges. The partner is unique when it exists. This
definition alone does not impose reciprocity.

## Realizing the requested increments

Consider any selection of steps, with one prescribed arm for
each selected step and no contacts between the chosen arms in
nonconsecutive blocks. Keep the direct step
$c_{i-1},x_i,c_i$ when $i$ is unselected. When selected, use
the five-edge path of the chosen arm followed by $z_i,y_i,c_i$,
entering from $c_{i-1}$ via $x_{i-1}$ or $y_{i-1}$ as appropriate.
If this would immediately retrace the last edge into $c_{i-1}$,
omit both traversals and bypass $c_{i-1}$. Compared to the
$2n$-cycle the contributions are

| Previous step | Choose $X_i$ | Choose $Y_i$ |
|---|---|---|
| Direct | $+4$ | $+6$ |
| Selected | $+6$ | $+4$ |

Indeed a detour uses eight edges instead of two before any
cancellation, and a cancellation costs exactly two at the
incoming join. This is a simple cycle. The arms avoid all centers
and side vertices, are disjoint for consecutive blocks and have
been chosen disjoint for all other pairs. At each join the two
incident side vertices used are either different, with the center
retained, or equal, with the center omitted and the side vertex
used only once. This also explains why changing the choice of arm
at a selected position does not affect the contribution at the
following position.

## All gaps except two

The center cycle settles the case when $2n$ is dyadic. Otherwise
let $p$ be the next power and put $g=p-2n$. Then $p/2\le2n-2$,
so $g\le 2n-4$. If $g\ge4$, let $r=\lceil g/6\rceil$.
It is possible to write $g$ as a sum of $r$ terms equal to four
or six. Indeed $6r-g$ is zero, two or four and the last case
requires $r\ge2$.

Leave one index out and scan the other $n-1$ in forward cyclic
order. Request the next term of this sum from the current index
using the table, skipping the index only if the indicated arm
meets a previously selected arm in a nonconsecutive block. Each
selection can cause skips at most twice. Thus we can obtain at
least $\lceil(n-1)/3\rceil$ terms if needed, which suffices for
$r$. The reserved index is direct, so all first-step choices stand.

## When the gap is two

Here $n$ is one less than a power of two and is odd. We target
$2p$ instead. The required increase is $2n+4$. Modulo three,
$n$ is either one or zero. Reserve an arbitrary index $i$ and
scan forward starting at $i+1$, initially treating $i$ as direct.

If $n=3q+1$ the target is $6(q+1)$. Request only sixes. If the
scan does not finish the task, it selects exactly $q$ positions
and skips $2q$. These skips exhaust the capacity of the selected
arms. In particular no selected arm contacts either arm at
the reserved index or at any other selected index in a
nonconsecutive block. Add the reserved position for six and
switch the first choice from $Y_{i+1}$ to $X_{i+1}$, retaining
six there since its predecessor is now selected. Both changes
are safe, including their mutual join since the indices are
consecutive.

Suppose now $n=3q$, so the target is $6q+4$. Try either of
two scans.

* Start with $X_{i+1}$ for four and then request $q$ sixes.
* Start with $Y_{i+1}$ and request sixes until $q$ steps have
  been selected, then request one four.

In each scan a failure selects exactly $q$ steps, since there are
$3q-1$ scanned positions. There are $2q-1$ skips. If the reserved
index has no contact with the selected arms, insert it. In the
first scan take four there, with the first step rising from four
to six. In the second take six there, with the first step dropping
from six to four. Both hit the target.

Otherwise the reserve accounts for the last unit of capacity.
Every selected arm contacts two distinct nonconsecutive blocks,
and the $2q$ contacts counted by **blocks per selected arm** go
to different unselected indices, including the reserve. Thus no
selected arm meets either arm of any other nonconsecutive selected
block. If even one choice at the reserve is available, use it.
The first step can use either arm safely. Make it contribute six
if the inserted step gives four, or four if the inserted step gives
six. This works with either scan since all other selected steps
contribute six.

Therefore if there is no dyadic cycle, in both scans a single
chosen arm $W$ of some block $j$ must contact both arms of the
reserve $i$. In particular $j$ is the unique partner of $i$.
As $i$ varies, the two scans start with each possible arm. Thus
**every arm contacts two distinct nonconsecutive blocks**.

Now use the first scan. Switch $W$ to its opposite arm $V$ of
the same block and insert the reserve with the arm $U$ prescribed
for six. Block $j$ is nonconsecutive to the reserve, hence is
not the first step. Its switch costs two, and the first step
now contributes six. This would attain $6q+4$. Neither new arm
can conflict with the unchanged selected arms by the exhausted
capacity count. Hence $U$ must contact $V$. But $U$ already
contacts $W$, and it has a contact in another block by the
preceding paragraph. By the capacity observation it uses both
incident arm edges at $z_j$. So $i$ is the partner of $j$.

Every index would have a unique reciprocal partner distinct from
itself, impossible since $n$ is odd. This excludes every period.
