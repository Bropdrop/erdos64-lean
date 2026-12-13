# Simultaneous returns around a cycle

Use finite simple graphs. Assume girth $g$ and no simple cycle
of length $2P$, where $P<g<2P$ and $P$ is a power of two.
Write $s=g-P$. The first results need no degree bound or
minimality. The [second part](REPAIRS.md) uses order minimality
to force witnesses above this scale in a cubic graph.
The [earlier continuation theorem](../../boundary022/general/README.md)
controls shortest cycles sharing a path of length $s$. Here
we also test multiple attachments including arcs with no common
edge, and take the base cycle beyond girth.

## Any returns at the first scale

Fix **any** cycle $C$ of length $L$. A return is a simple path
between distinct vertices of $C$, internally disjoint from $C$
and using no edge of $C$. The following simultaneous test works
even if the returns in it meet one another.

Select any nonempty set of closed intervals (arcs including
their endpoints) of $C$, pairwise vertex-disjoint. For each
interval $A$ choose any return $E_A$ between its ends. Then
$$
                    L+\sum_A (|E_A|-|A|)\ne 2P,              \tag{1}
$$
where lengths count edges. More generally, if this sum is
less than $2g$ the replacements always give a simple cycle.

Indeed traverse $C$ replacing each interval by its return. The
result is cyclically nonbacktracking. A positive portion of
$C$ separates successive returns, and no return uses a cycle
edge. Any repeated vertex before the final return would split
the walk into two nonempty closed walks without internal
backtracking. Each contains a simple cycle and thus costs
at least $g$. This proves the assertion. The same argument
applies to **any** cyclic itinerary of nonempty, vertex-disjoint
arcs of $C$ linked by returns from one end to the start of the
next, without a fixed cyclic order on $C$.

For example, for a shortest cycle $L=g$ one can take arbitrary
sets of available increments $|E_A|-|A|$ on disjoint intervals
and insert zero in every set. The sumset misses $2P-g$.
This tests the combined choices at once, without requiring even
pairwise compatibility away from the base cycle.

## Intersections and a bound on the widest attachments

At a given length $p$ call an arc of $C$ attached if some
return closes it to a cycle of length $p$. Number the vertices
of $C$ in cyclic order modulo $L$. Set $F_p(i)$ to the greatest
length of an attached arc starting at $i$ clockwise and
$B_p(i)$ to the corresponding maximum counterclockwise, using
zero when absent.

**Theorem.** If $L$ is even, take $p=q=g$. If $L$ is odd,
take $p,q$ to be the shortest odd and shortest even cycle
lengths of the graph, in either order, assuming both exist.
Put
$$
                  U=(L+p+q-2P)/2.
$$
When $U<L$, we have at every position
$$
                   F_p(i)+B_q(i+U)\le U .                   \tag{2}
$$
Further, no two such attached arcs with **four distinct ends**
have union of exactly $U$ edges. This includes disjoint arcs
as well as arcs with a common edge. For even $L$ the parameter
is $U=L/2+s<L$. For odd $L$ with $U\ge L$ the bound on
the sum still holds, as shown below.

In either parity an attached arc of type $p$ has length
strictly less than $U$. For even $L$, replacing the arc of
length $d$ in $C$ gives length $L+p-2d\ge g$, so
$d\le L/2<U$. For odd $L$, the replacement is of the other
parity and therefore has length at least $q$. Thus
$d\le(L+p-q)/2=U-(q-P)<U$, and likewise exchanging $p,q$.
For odd $L$ the two individual bounds sum to $L$, proving (2)
when $U\ge L$.

If the arcs are disjoint and the lengths sum to $U$, the
simultaneous replacement in (1) gives $L+p+q-2U=2P$.
For overlapping arcs of union length $U$, neither contains
the other and a gap remains. Write their endpoints along the
union as $a,b,c,d$, the two arcs being $ac,bd$ in this order.
Use the return from $a$ to $c$, traverse $cb$ backwards, use
the return from $b$ to $d$, and follow the gap from $d$ back
to $a$. The length is
$$
       p-|ac|+|bc|+q-|bd|+L-U=L+p+q-2U=2P.
$$
The two used arcs of $C$ are nonempty and vertex-disjoint,
so the itinerary is simple by the same nonbacktracking argument.
Finally if the left side of (2) exceeded $U$, its two arcs
would overlap in exactly this way, since both are shorter than
$U$. This proves the theorem. An equality in (2) can have
a single shared endpoint. In that situation traversing two
returns consecutively may immediately reverse an edge.

For an even shortest cycle $g=2d$ this forbids a specific
density of long attachments. With $U=d+s$, the number of
starting positions with $F_g(i)>U/2$ plus the number with
$B_g(i)>U/2$ is at most $g$ by translating one set in (2).

### More than half the antipodal pairs have exactly two shortest paths

Suppose $g=2d$ is even and let $a$ be the largest power of
two dividing $d$. On **each** shortest cycle at least
$$
                              (d+a)/2
$$
of its $d$ pairs of opposite vertices have just two shortest
paths between them in the whole graph.

Indeed a shortest cycle is isometric, since a shortcut on an
arc of length at most $d$ would contradict girth. Every shorter
arc of length less than $d$ is the unique shortest path between
its ends for the same reason. A third path of length $d$ for
an antipodal pair must avoid the cycle internally. An internal
meeting would force both subpaths to be the unique shortest
arcs from that meeting, giving an original arc. Thus a third
path attaches both arcs, in both directions.

Index the pairs modulo $d$ and mark the ones with a third path.
By (2) no marked index can have its translate by $s$ marked,
since $2d>d+s$. Now
$\gcd(d,s)=\gcd(d,P)=a$ because $s=2d-P$ and $d<P$.
Translation by $s$ has $a$ orbits, each of odd length $d/a$.
Each orbit has at most $(d/a-1)/2$ marked indices. The stated
bound follows.

This exclusion is specific to the scale just above girth.
At length at least $2g$, a cyclically nonbacktracking walk can
repeat vertices and the argument for (1) is insufficient.
