# Ordinary pentagons with links of length two

This result is about pentagons in the original graph. It assumes
neither order minimality nor triangles. The proof adapts the
[two returns method](../../boundary015/mixed/README.md) to a
different link length.

Take disjoint pentagons in any finite simple graph. A link is a
two-edge path joining different pentagons and missing all pentagons
internally. Take a family of these links with disjoint interiors,
at most one per unordered pair of pentagons. Use each pentagon
position at most once. Let $J$ be the resulting simple graph on
pentagons. In a turn, call consecutive contacts near and the other
distinct contacts far.

**Theorem.** Suppose $J$ has an edge and all positions have links,
except possibly on one pentagon. Then the original graph has a
simple dyadic cycle unless $J$ contains a cycle of length
$$
                       (4^a-1)/3,\qquad a\ge2,
$$
with exactly two far turns, at **consecutive** vertices. In
particular a bipartite $J$ suffices, as does exclusion of the
lengths $5,21,85,341,\ldots$ up to $|V(J)|$.

More locally, in a dyadic-free graph every terminal path as
constructed below forces such a ring, with the two far turns
joined by a specified closing link. In particular the two returns
must land at positions of opposite parity on the path.

## Exact arithmetic on a ring

In a ring of $m\ge3$ distinct pentagons a near turn contributes
3 or 6 edges, including its outgoing link. A far turn contributes
4 or 5. The choices are independent and give simple cycles by
disjointness of the blocks and link interiors.

* No far turn means every sum is divisible by three.
* One far turn realizes every integer not divisible by three
  strictly between $3m$ and $6m$. This includes the least
  power of two greater than $3m$, since $3m$ is not dyadic.
* Two far turns realize the whole integer interval
  $[3m+2,6m-2]$. The three choices for their sum bridge the
  step of three from every near turn. The least power above
  $3m$ is even and strictly below $6m$, so it misses the
  interval only if it is $3m+1$. Such a power is $1$ modulo
  three and therefore a power of four. Conversely when $3m+1$
  is a power of four, this interval contains no power of two.

## Forcing the two consecutive far turns

Assume there is no simple dyadic cycle. Start at the exceptional
pentagon if there is one with a link, otherwise at any nonisolated
pentagon. Follow a maximal simple path $v_0,\ldots,v_t$ of $J$
using near turns at every internal vertex. It has at least one
edge. The endpoint has both exits near its incoming contact.
They lead to distinct vertices, neither the predecessor nor a
new vertex. Write them $v_i,v_j$ with $i<j\le t-2$.

Closing separately at either target gives a ring with every
turn near except possibly at that target. Each target must also
turn near, since one far turn is impossible. Now close the path
from $v_i$ to $v_j$ by $v_j,v_t,v_i$. Its turn at $v_i$ is
unchanged. At $v_j$ the two contacts are distinct neighbors on
the pentagon of the forward contact toward $v_{j+1}$, so they
are far from each other. At $v_t$ the two exits are likewise
far from each other. The ring has exactly the two claimed far
turns. Hence $m=j-i+2$ is in the displayed list and is odd.
This proves the theorem.

The obstruction is real for the length calculation. A five-block
ring with two far turns gives only lengths 17 through 28. It has
unused positions. This example does not settle whether such rings
can coexist with all the other required returns in a full system.
