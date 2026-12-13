# A full interval of actual lengths between the terminals

Use the global minimum $H$ of deficit at most two, with degree-two
terminals $x,y$, completion $J=H+xy$ and interior layers
$C_1,\ldots,C_\ell$ from the [path lattice theorem](README.md).
This minimum would exist if the ordinary conjecture failed.
All statements here are written proofs. The bounds are uniform
in the degrees and number of layers.

Write $d,D$ for the minimum and maximum lengths of simple
$x$–$y$ paths in $H$. Let $a\ge2$ be an integer bounding the
orders of the individual interior layers. Put
$$
          b=3a,\qquad r=b-1,\qquad E=(3r+1)(a-1).
$$

**Interval theorem.** If $\ell\ge3r$, every integer in
$$
                              [d+E,D-E]
$$
is a simple terminal path length. The spectrum also contains
a run of at least $b+\lfloor(\ell-3r)/3\rfloor$ consecutive
integers, even if the displayed interval is empty.

**Consequence for the original edge.** For every power of two
$Q\ge 2a$, if
$$
                   Q+a+E\le d+1\le 2Q-E,
$$
then $J$ has a simple cycle of length $2Q$ using $xy$.
Thus in the branch where the completion is itself dyadic-free,
$d+1$ has to be close to a power at these scales. In general the
edge $xy$ may be artificial and a cycle using it does not contradict
the choice of $H$.

## Three consecutive layers suffice for gcd one

Take any three consecutive interior layers. Prescribe one cut edge
entering the first and one leaving the third. Consider the set $S$
of simple path lengths in their union between the two specified
attachments inside the union. Paths exist by connectedness. They
cross each of the two intervening cuts once, since a cut of size
two separating their ends is crossed an odd number of times.
Conversely any compatible choices of paths within layers concatenate
across the selected cut edges to give a simple path. They use
distinct layer vertex sets. We claim
$$
                            \gcd(S-S)=1.
$$

First the two attachments are at distance at least two. The
induced graph on the three layers has total deficit at most four,
since the four exterior cut edges are all that is lost. At each
specified attachment at least one unit is present, since the
attachments are cubic in $H$ by the
[two-edge cut result](../../boundary007/rooted/README.md)
and the terminal-neighbor condition. Add an edge between these
two attachments. The deficit drops to at most two and the graph
is smaller than $H$. A forced dyadic cycle must use the added
edge, giving an odd length in $S$. An even length exists also.
Distance two suffices directly. At greater distance identify
the two attachments. Each has degree at least two in the union,
since at most one incidence is lost at each of the two different
outer layers. There is no common neighbor or duplicate edge.
The merged degree is at least four and deficit drops by two.
Open the forced cycle at this identification. Its incident edges
must come from different preimages since $H$ is dyadic-free.
This gives a simple even path of the same length in $S$.

To see that every common divisor $g>0$ of the differences
divides two, work modulo $g$. For each possible incoming cut
edge $i$ of the middle layer choose a path inside the first
layer from the fixed attachment to that cut, of length $p_i$.
Likewise let $q_j$ be a chosen length inside the third layer
from outgoing cut $j$ to the last attachment. Trivial paths
are allowed. Every middle path of length $w$ from $i$ to $j$
then satisfies
$$
                  p_i+1+w+1+q_j = K\pmod g
$$
for the common residue $K$ of $S$. Weight the internal edges
of the middle layer by one, its incoming cut edges by $p_i+1$,
its outgoing cut edges by $1+q_j$, and all other edges of $H$
by zero. Every terminal path in $H$ has weight $K$ modulo $g$.
The middle layer contains a reversible edge. Apply the
[four-path identity](README.md) for that edge to obtain
$2=0\bmod g$. The two parities now imply the claim.

## A short sumset argument

Suppose $r=b-1$ finite integer sets each have diameter at most
$b$ and gcd of differences one. Their sum contains a run of
$b$ consecutive integers. The choices may differ completely
from one set to the next.

Indeed for any one such set $A$ the graph on $0,\ldots,b-1$
allowing steps in $A-A$ is connected. Translate $A$ to minimum
zero and write $u=\max A>0$. The step $u$ connects all
representatives of a given residue modulo $u$. On the first
$u$ points one may add any $v\in A$ cyclically, since both
$v$ and $v-u$ are allowed differences. These residues generate
the cyclic group by the gcd condition.

Start with the singleton zero. Keep a translate of the partial
sumset containing a nonempty subset of $[0,b-1]$. If some point
of the interval is still missing, connectivity for the next set
$A$ gives a step $v-w$ from a present point to a missing one,
with $v,w\in A$. Add $A-w$. This preserves every present point
and gains at least one. If the interval is full, use any $w$.
After $r$ steps undo the translations. This proves the assertion.
An additional summand of diameter at most $b$ extends such a
run by at least its diameter, by using just its two extremes.

## Joining the choices

Use the first $3r$ layers in triples and fix the cut edges
bounding the triples, including the first and last. Each triple
contributes a set of diameter at most $3(a-1)\le b$, since
the lengths of paths within each layer are between zero and
$a-1$ and the cut lengths are fixed. The sumset argument gives
a run of $b$ attainable lengths for the prefix up to and
including its outgoing cut edge. If all remaining cut edges
are fixed too, each additional full triple contributes diameter
at least one. This proves the run assertion.

For the interval assertion keep only the prefix cuts fixed.
The attainable lengths in the remaining suffix from this entry
to $y$ have successive gaps at most $2(a-1)$. Indeed, one can
move between any two suffix paths by changing one cut choice at
a time and rechoosing paths within the at most two affected
layers. Then adjust the remaining individual layer paths one
at a time. No step changes length by more than $2(a-1)$, and
all intermediate paths exist in the disjoint connected layers.
This includes the case of an empty suffix with sole length zero.

Adding the prefix run to the suffix spectrum fills an interval
between the sums of the respective endpoints. Starting with a
shortest or longest global path, one may change all prefix choices
to attain the required end of the run and adjust just the first
suffix layer to match. The total change is at most $E$ since the
number of cut edges is unchanged. This proves both claimed bounds
on the central interval.

## Locating a power within the interval

The two inequalities imply $Q\ge a+2E$ and $d+1\ge2a+3E$.
Since $d+1\le a\ell+2$ and $E=(3r+1)(a-1)$ with $a\ge2$,
they already imply $\ell\ge3r$.

Use a shortest global path and count the internal path of each
layer together with its outgoing edge as a contribution of
between one and $a$. Their sum is $d-1$. The incoming edge at
$x$ and the closing edge $yx$ give the two remaining units of
$d+1$. Under the stated inequalities take the shortest prefix
of contributions with sum $s>Q$. It exists and $s\le Q+a$.
It uses at least three layers since $Q\ge2a$.

On this union of layers add an edge from the chosen first
attachment to the chosen last one. Exactly as for the three
layers, minimality gives a path between these attachments
of length $P-1$ for a power of two $P\ge4$. Replacing the
prefix through its outgoing edge now contributes $P$. It
cannot be shorter than $s$ by the original shortest-path
choice. Thus $P\ge 2Q$, and
$$
               D+1\ge d+1-s+P\ge E+2Q .
$$
The upper bound on $d+1$ gives $d+E\le 2Q-1$. The interval
theorem therefore supplies a simple path of length $2Q-1$.
Its closure by the single edge $yx$ is a simple $2Q$-cycle.

The remaining difficulties include a single large layer, the
ends of the path spectrum and the case where $xy$ is absent
from the graph in which a cycle is needed.
