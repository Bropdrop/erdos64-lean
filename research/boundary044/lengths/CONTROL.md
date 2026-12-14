# Nearly twice the length is not automatically enough

Use the [long-closing construction](../../boundary043/CONTROL.md#cheap-travel-and-long-closings)
with $m\ge1$ sections, bottom lengths two and the very
same pair of wheel subdivisions per top section. Thus
the travel choices are 102 and 104. Retain the first
closing edge. For every other closing path begin with
length $Q+1$, where $Q>2000m$ is a power of two.

In each of these paths take $(Q-1000m)/2$ successive
two-edge segments, sharing ends only. Across each segment
install a fresh path of length four, internally disjoint
from everything else. Every even increment from zero
through $Q-1000m$ is available. Hence at each noninitial
position
$$
       \min S_i=Q+1,\qquad \max S_i=2Q+1-1000m,
       \qquad 2\min S_i-\max S_i=1000m+1.
$$
Every step changes only a path of length two into one of
length four. In particular $G=1$ in the [finite test](README.md).

There is no dyadic cycle. Inside a closing network the
only cycles are six-cycles, since its segments form a
series chain. Any simple cycle using the network and its
exterior must traverse it between its two endpoints, since
these are its only attachments. Cycles confined to wheel
subdivisions are excluded by the
[original piece argument](../../boundary043/CONTROL.md#a-fixed-piece-with-the-full-four-path-property).
After replacing traversals by edges, every remaining cycle
projects to a ladder interval as in the original proof.
Its travel contribution is positive and at most $870m$,
including **all** possible top passages.

If the first closing edge is used, the length is strictly
above $Q$ and at most $2Q+2-1000m+870m<2Q$. Otherwise it
is strictly above $2Q$ and at most
$4Q+2-2000m+870m<4Q$. This covers all cycles.

Thus for bounded mean travel the linear dependence on
absolute shortfall in the theorem is necessary.
Even requiring $\max S_i\ge(2-\epsilon)\min S_i$ at every
noninitial position for arbitrarily small fixed $\epsilon>0$
is insufficient, by taking $Q$ large enough. These are
controls for placement only. Their many degree-two vertices
prevent any conclusion against the minimum-degree-three
conjecture.

At the other end, with $B=G=1$, the
[unit-closing example](../../boundary043/CONTROL.md#short-closings-and-nearly-sharp-mean-travel)
already attains mean cost $\exp(O(\sqrt{\log m}))$.
