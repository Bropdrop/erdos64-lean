# Simultaneous neighborhood contractions at arbitrary degrees

There is a parallel test even when a graph has no matching cut. It gives
**even** witnesses for every nonempty selection of sufficiently separated
vertices. It contracts stars, so its conclusion must be kept distinct
from selecting a matching. The one-center case is covered by the
[Lean proof](../../Erdos64/StarContraction.lean). The many-center
argument here is written.

Let $G$ have minimum degree three or more and be a globally minimum-order
counterexample. Choose vertices $U$ pairwise at distance at least four.
One may use any degrees. For every nonempty $S\subseteq U$ there is
a simple cycle $C$ in $G$ of even length $L$ satisfying

$$
 L-2^{\lfloor\log_2 L\rfloor}=2|S\cap V(C)|>0 .
$$

Moreover each selected vertex on the cycle has precisely two neighbors
on it. Each selected vertex off the cycle has at most one neighbor on it.
All three constraints refer to the **same** cycle.

## Proof

For each $v\in S$ contract its entire closed neighborhood. These sets
are disjoint with no edge between two of them. A vertex outside one
closed neighborhood has at most one neighbor inside it. Otherwise the
two neighbors would make a C4 through its center. The induced graph
on the neighbors of a center is a matching plus isolated vertices,
since a two-edge path there also gives a C4. Consequently a neighbor
of the center has at least one edge leaving the closed neighborhood,
with different neighbors reaching different exterior vertices.
Each contracted vertex thus has degree at least the original center's
degree. Uncontracted vertices lose no degree. Discarding internal edges
gives a strictly smaller simple graph of minimum degree at least three.

Take a simple quotient cycle of power-of-two length $P\ge4$. In each
visited contracted neighborhood the two attachments use neighbors of
the center. If these neighbors agree, traverse the single vertex. If
they differ, use the two-edge path via the center, even if a direct
edge is available. This gives a simple cycle because the quotient
vertices were distinct before return. The exact length is $P+2t$,
where $t$ counts the used centers. Since contracted vertices are
independent, $t\le P/2$. Both $t=0$ and $t=P/2$ are impossible by
dyadic freeness. This proves the gap formula and the attachment
conditions. Conversely those conditions and the gap formula, with
lower power at least four, give a simple quotient cycle by compression.

The layer theorem in the [global note](global/README.md) applies to
these choices with weights $2\mathbf1_{v\in V(C)}$. In particular
there are at least $|U|$ distinct even-cycle rows, assignable one to
each number of selected centers. The same argument works with blocks
of centers. A greedy choice deleting radius-three balls gives
$|U|\ge n/(1+\Delta+\Delta(\Delta-1)+\Delta(\Delta-1)^2)$ for maximum
degree $\Delta$. Large maximum degree may weaken this estimate.

A limitation matters here. A local $P+2$ cycle around one center may
avoid every other selected neighborhood. It will then witness every
larger selection containing that center, even if the other centers
are unrelated. The count alone cannot force a contradiction.
