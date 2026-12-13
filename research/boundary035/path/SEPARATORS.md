# Counting the places where three paths can fail

Use the [interval theorem](README.md). Let $J$ be finite, simple
and 3-vertex-connected with an edge $xy$ whose ends are cubic.
Let $H=J-xy$ be nonbipartite. Let $P=(v_0=x,\ldots,v_D=y)$ be
any longest simple terminal path, $d$ the terminal distance, and
$a\ge2$ an integer bounding every bridge span on $P$.
There is **no** restriction on internal degrees or on separators.

Mark the following indices of $P$.

* For each vertex of degree at least four belonging to a
  separating pair in $H$, mark its index if on $P$, and otherwise
  **any one** attachment of the bridge containing it. A single
  attachment can serve for all such vertices of that bridge.
* For each two-edge cut of $H$ with at least two vertices on
  either side, mark the lower index of the edge where $P$ crosses
  the cut. Every such cut separates $x,y$ and is crossed once,
  by [the layer theorem](../../boundary034/rotations/README.md#mandatory-components-and-the-two-edge-cuts).

Let $s$ be the largest size of a subset of the marked indices with
successive differences at least $a$. In particular
$s\le h_*+\ell-1$, where $h_*$ counts the specified high-degree
vertices and $\ell$ is the number of interior layers.

**Theorem.** For every choice of the marks,
$$
                          d\le D/3+8a(s+1).                  \tag{1}
$$
For any actual return of length $t$ as in the interval theorem,
a simple dyadic cycle through the return is forced if
$$
                   D\ge108a^2+48a(s+1)+3t.                  \tag{2}
$$
Consequently when $D\ge216a^2+6t$ and no such cycle exists,
$s+1>D/(96a)$. In one interior layer all the marks must come
from high-degree vertices in separating pairs. This controls
their distribution, including when there are many high-degree
vertices in one bridge.

## A segment with no central mark

Fix $[l,r]\subseteq[0,D]$ with no mark in $[l+a,r-a]$.
We show
$$
             \operatorname{dist}_H(v_l,v_r)\le(r-l)/3+8a.    \tag{3}
$$
We can assume $r-l>12a$, since otherwise $P$ suffices.
Use two bands of indices
$$
            A=[l+2a,l+3a],\qquad B=[r-3a,r-2a].
$$
All integer indices in a band represent vertices of $P$.

For each internal index $k$ there is a detour with attachments
$i<k<j$. Indeed $H-v_k$ is connected. In a path from $x$ to
$y$ avoiding $v_k$, take consecutive visits to $P$ which jump
from below to above $k$. Then $j-i\le a$. The detour and
$P[i,j]$ form a cycle, and the detour has length at most $j-i$
by maximality of $P$.

Suppose at most two vertices separate $A$ from $B$, allowing
deletions in the bands themselves. There must be two, by
2-connectivity. One is $v_k$ between the beginning of $A$ and
the end of $B$, inclusively, since otherwise that portion of
$P$ survives. Bypass $k$ on the detour just constructed in the
path from $v_l$ to $v_r$. This path still visits both bands
since its one jump has size at most $a$. After bypassing $v_k$, take the
subpath between a visit to $A$ and a visit to $B$. It must
contain the other deleted vertex, possibly as an end. All its
indices on $P$ lie between the beginning of $A$ and the end of
$B$, hence strictly between $l+a$ and $r-a$. If off $P$, it is in the
bridge of the detour. Every attachment of that bridge is
strictly between $k-a$ and $k+a$, since the bridge straddles
$k$. A high-degree pole in either location would supply a
central mark.

So both poles are cubic. Removing them leaves exactly two
components, one containing $x$, the other $y$, since restoring
$xy$ connects the remainder. Both poles touch both sides by
2-connectivity. The prefix through $v_l$ and suffix from $v_r$
survive, and in fact so do the prefix through $v_{l+a}$ and
suffix from $v_{r-a}$. Place each nonadjacent pole on the side
where it has two neighbors, or if adjacent put both poles on
one side. This yields a two-edge cut with both sides nontrivial,
crossed between $v_{l+a}$ and $v_{r-a}$. Again we have a
central mark. Thus three vertex-disjoint connections between
the bands exist.

## Joining in the right order

For each $k\in A$ take the bypass cycle above. Their union $U$
is 2-connected because cycles for consecutive indices share the
path edge joining those indices. All its indices on $P$ lie in
$[l+a,l+4a]$. Every vertex of $U$ has distance at most $4a$
from $v_l$, by following $P$ to the earlier end of its detour
and using the detour length bound. Construct $V$ in the same
way at $B$, with the same bound from $v_r$. The two unions are
disjoint, even off $P$, by the span bound on bridges.

Truncate each connection to its last visit to $U$ before its
first visit to $V$. Their interiors avoid both unions. Let $z$
be the first vertex of $U$ on $P$ and $w$ the last vertex of
$V$ there. The index of $z$ is strictly before $A$ since we
bypassed the first index of $A$. The index of $w$ is strictly
after $B$. No truncated connection can visit an index before
$A$ or after $B$, even at an end. Indeed its start is on the
left, its end on the right, and successive visits to $P$ jump
at most $a$, so a visit before $A$ would force another visit
to $U$ in $A$. If the connection ends off $P$ in $V$, its
last visit to $P$ must already be on the right, since it is an
attachment of a bridge used in $V$ and has index at least
$r-5a>l+3a$. The reverse argument works
at $B$. Thus the prefix to $z$ and suffix from $w$ are free,
and the three contacts in $U$ are distinct from $z$, likewise
in $V$ from $w$.

In any 2-connected graph on four specified distinct vertices
at least two of their three pairings can be joined by disjoint
paths. For each split into two pairs, Menger gives a disjoint
linkage across the split, realizing a pairing different from
that split. So in $U$ there are at least two choices of which
contact to join to $z$ while joining the other two disjointly.
Likewise in $V$ at $w$. Choose different connections to be
first and last. Traverse the remaining connection backwards in
between. Together with the prefix and suffix this gives one
simple terminal path.

Each truncated connection has length at least
$\operatorname{dist}_H(v_l,v_r)-8a$. Their sum is at most
$r-l$ by maximality of $P$, since everything before $v_l$
and after $v_r$ was retained. This proves (3).

## Summing

Start at $l=0$. End the current segment at the first marked
index at least $l+a$, or at $D$ if none exists. Continue from
that endpoint until reaching $D$. There is no central mark in
any of these segments. Their internal division points are
marked and separated by at least $a$. Thus there are at most
$s+1$ segments, and summing (3) by the triangle inequality
gives (1). Finally (2) implies
$$
                D-12a^2+t\ge 2(d+12a^2+t).
$$
The interval theorem now supplies a simple path closing to a
power of two at least four with the specified return.

This argument still allows many separated marks, a short
terminal path relative to the maximum bridge span squared,
or a long return. It gives no general exclusion of those cases.
