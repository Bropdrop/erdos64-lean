# Three cycles and one parity constraint

Let $J$ be a finite simple graph, with a nonisolated start $r$.
At each vertex declare some unordered pairs of different incident
edges compatible. Call an incompatible pair a bad turn. Give
each edge any label in $\mathbb F_2$, and sum edge labels on cycles.

**Theorem.** Suppose at each vertex other than $r$, for every
incoming edge there are two other edges each compatible with
the incoming edge and incompatible with one another. Then there
is a simple cycle with

* exactly one bad turn, or
* exactly two bad turns and label sum zero.

In fact in the absence of the first outcome there are three
simple cycles with exactly two bad turns each whose edge sets
have empty symmetric difference. Thus their labels always sum
to zero. No choices of odd parity for all three can work.

## Proof

Suppose no simple cycle has exactly one bad turn. For each arrival
at a vertex other than $r$, designate one pair of exits as in
the hypothesis. Among simple paths starting at $r$ and always
taking one of the two designated exits at each internal vertex,
choose a **longest** one
$$
                         v_0,\ldots,v_t.
$$
It has at least one edge. At $v_t$ the two designated exits go
to two earlier vertices $v_i,v_j$ with $i<j\le t-2$. They
cannot go to the predecessor by simplicity, to the same vertex,
or to any new vertex by maximal length. Thus $t\ge3$.

Write $y=v_{t-1}$ and regard $v_0,\ldots,y$ as the prefix.
There are two routes $A_i,A_j$ from $y$ through $v_t$ to the
respective targets. Now use the **other** designated exit at
$y$. If it hits the prefix, it gives a route $C$ of one edge
to $v_l$ with $l\le t-3$. Otherwise it leads to a new vertex
$u\ne v_t$. Replacing $v_t$ by $u$ gives another path of the
same maximum length. Either designated exit there must hit
the prefix at some $v_l$ with $l\le t-2$. In particular going
from $u$ to the old $v_t$ would extend this new path. Choose
one such exit. This gives a route $C$ of two edges, internally
disjoint from both $A$ routes and the prefix.

Each route separately closes with the prefix from its target
to $y$ into a simple cycle. All its internal turns, including
the turn at $y$, are compatible. Thus the return contact at
its target is compatible with the forward prefix edge. Otherwise
this cycle would have exactly one bad turn.

Form the following three cycles.

1. Join $v_i$ to $v_j$ along the prefix and return through
   $v_t$. At $v_t$ the turn is bad by design. At $v_i$ it
   is compatible by the preceding observation. Only $v_j$
   is undetermined, so its turn must be bad too.
2. For each $d=i,j$, combine $A_d$ and $C$ with the prefix
   between $v_d$ and $v_l$. The turn at $y$ is bad by design.
   For different targets the earlier one uses its forward
   prefix edge, so only the later target can be bad as well.
   If the targets coincide, use just the two routes between
   them and $y$. Their common target then supplies the only
   undetermined turn. In either case that turn must be bad.

All three cycles are simple. In the second construction the
prefix segment stops strictly before $y$, and if the targets
coincide the two routes have disjoint interiors and total
length at least three. In the first construction the common
edge $yv_t$ is absent.

Each edge outside the prefix occurs twice among the three cycles.
The three prefix segments between the target pairs also cancel
modulo two, including when a segment is empty. Hence the three
cycle sums add to zero, so at least one is zero. This proves
the theorem.

Only the arrivals reachable along the designated paths need
exit pairs. More precisely it suffices to allow a nonempty
set of first edges leaving $r$ and specify a set of allowed
oriented edges containing them. Each allowed edge ending away
from $r$ must have two designated exits as above that are
themselves allowed in the departure direction. Use longest
paths satisfying these extra conditions in the same proof.
