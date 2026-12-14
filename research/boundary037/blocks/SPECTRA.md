# Two alternatives at one port suffice for the gcd

In a finite simple 2-connected graph $B$ call a vertex of
degree two in $B$ a port. For vertices $x,y$ write $L(x,y)$
for the set of simple path lengths in $B$ between them.

**First observation.** The pairs of distinct vertices for
which $L(x,y)$ is a singleton form a matching. Indeed for
$z$ distinct from both there is a simple $x$–$y$ path via
$z$, and also an $x$–$z$ path via $y$, by the two-fan lemma.
If all $x$–$y$ paths have length $d$, the first path gives
an $x$–$z$ path shorter than $d$, and the second is longer.
Thus among $r$ ports we can always keep at least $\lceil r/2\rceil$
with **each pair** admitting distinct lengths, without a
girth assumption.

**Modular observation.** Fix any distinct vertices $x,y$.
Either the gcd of differences of $L(x,y)$ divides two, or
there is a port $z\notin\{x,y\}$ such that
$$
 \gcd\big((L(x,y)-L(x,y))\cup(L(x,z)-L(x,z))\big)\mid 2.       \tag{1}
$$
Here the gcd of just zeroes is zero. The two spectra can
be translated by **unrelated** amounts before taking their
individual differences.

Take a bipolar order from $x$ to $y$. Choose a directed
terminal path of covers as in the
[frozen rail proof](../../boundary036/double/MODULAR.md#freezing-one-rail).
A cover is an edge with no other directed path between its
ends. The source is a split and the sink a merge. Take the
first merge $v$ on this path and its predecessor $z$.
If $z$ is a split, the four-path identity for the cover
$zv$ gives the first conclusion. Otherwise $z$ has just
one predecessor and one successor, so is a port.

Take a directed prefix to $z$ of length $p$, and one to
$v$ entering by another edge, of length $q$. The latter
avoids $z$, since its unique outgoing edge is $zv$.
Append a common directed suffix from $v$ to $y$ to the
first prefix extended by $zv$, and to the second prefix.
Their difference is $p+1-q$. For paths to $z$ use the
first prefix and the second followed by $vz$, giving
difference $p-q-1$. Subtract to get two, proving (1).

## A criterion for independent intervals

Let $A$ be a longest path between prescribed terminals, or
a longest cycle, of length $D$. In the path case allow a
fixed exterior return of length $t$ disjoint from all
constructions except at the terminals. In the cycle case
put $t=0$ and order the cycle by opening it at an edge
that will be retained. Suppose $D+t$ is even.

Take $m$ nonoverlapping intervals of $A$ of at most $b$
edges each, allowing common ends. In each take a 2-connected
block $B$ off $A$ with at least two ports. Fix one port $x$ as anchor. Assume there
are arms to distinct positions of that interval from all
ports, with interiors outside $B,A$. In fact one only
needs $x$, another port $y$, and, when necessary, the
port $z$ of (1). Require vertex-disjoint arms within
each family and disjointness of the used blocks and arms
off $A$ between intervals. There is no order condition
on where the ports attach.

In each interval allow the original traversal or a detour
from the position of $x$ to the position of **any** other
available port via their arms and a simple path in $B$.
Write $s_i$ for the largest saving at interval $i$.
All savings lie in $[0,b]$ by longestness. Their gcd is
one or two by (1), since for fixed ends the arm lengths
and replaced spacing cancel in differences.

If $m\ge2b$, every even saving in
$$
                 [b^2,\ \textstyle\sum_i s_i-b^2-b]
$$
is possible. Indeed reserve $b$ intervals with the same
gcd $g\in\{1,2\}$. Divide their savings by $g$ and use
the [sumset theorem](../../boundary035/sumset/README.md)
to get a run of $b+1$ sums. In the original units this
is a run of step $g$ with first term at most $b^2$.
Each remaining maximum can be added optionally. For $g=2$
pair up the odd maxima, omitting at most one unpaired
maximum. Each increment is divisible by $g$ and at most
$gb$, extending the run by that full amount. The loss
in the upper endpoint is at most $b^2$ in reserved
maxima and $b$ for the possible omission. Simplicity
holds because all detours are in separate intervals
and have disjoint supports outside $A$.

In particular any power of two at least four in
$$
  [D+t-\textstyle\sum_i s_i+b^2+b,\ D+t-b^2]
$$
is realized as a simple cycle. This tests the observed
savings. A single block with many ports does not by itself
give multiple independent intervals.
