# Individual path spectra with just one spare vertex of degree two

Let $F$ be a finite simple 2-connected graph with no 4-cycle and
let $x,y$ be distinct vertices. Suppose at most one vertex of
$F$ outside $\{x,y\}$ has degree two. Let $A$ be the set of
lengths of all simple $x$–$y$ paths in $F$.

**Theorem.** The gcd of $A-A$ is two if $F$ is bipartite and
one otherwise. Thus the
[port argument](../../boundary037/blocks/SPECTRA.md) may use
just the specified pair under these hypotheses. Neither degree
upper bounds nor exclusion of longer cycles are required.

## A chain through the spare vertex

Suppose all lengths agree modulo $g$, where $g$ is four or an
odd prime. This suffices to test failure of the gcd to divide
two, including the case of a singleton spectrum.

Take a bipolar order from $x$ to $y$, directing every edge
forward. For existence, start with a simple $x$–$y$ path
and insert ears until every vertex occurs. A remaining
component has at least two distinct neighbors on the ordered
set by 2-connectivity. Insert the interior of a path through
it between two such neighbors in their order. Every vertex
other than $x,y$ has an incoming and an outgoing edge.

As in the [four-path argument](../../boundary036/double/MODULAR.md#freezing-one-rail),
no directed edge $uv$ with no alternative directed $u$–$v$
path can run from a split to a merge. Here a split has at
least two outgoing edges, and a merge has at least two incoming
edges. Indeed a directed prefix to $v$ entering by another edge
and a directed suffix from $u$ leaving by another edge are
disjoint, since a meeting would give an alternative directed
$u$–$v$ path. Join these by the reversed edge. Take also any
directed terminal path through $uv$. The sum of their lengths
minus the sum for the two directed paths obtained by switching
at $u$ and at $v$ is two, impossible modulo $g$.

Call edges without directed alternatives covers. Every vertex
lies on a directed terminal path of covers, by extending in both
directions and refining noncovers, a process that terminates
since each refinement adds vertices in the order. On such a
path the predecessor of the first merge cannot be a split and
is not a merge. It is therefore an internal vertex of degree
two, since $x$ is a split. Likewise the successor of the last
split is an internal vertex of degree two since $y$ is a merge.
Both must be the same unique spare vertex $z$.

Thus up to and including $z$ every vertex after $x$ has unique
predecessor, and from $z$ onward every vertex before $y$ has
unique successor. There is just one such path, which therefore
contains every vertex. Every edge off this path goes from
strictly before $z$ to strictly after it.

## The two sides cannot both fit

Number the vertices on the two sides by distance along the path
from $z$, using $1,\ldots,L$ on the $x$ side and $1,\ldots,R$
on the $y$ side. Denote a chord by $(i,j)$ in these coordinates.
Every index on both sides occurs in some chord by the degree
conditions, including the path ends. Taking just one chord gives
$$
                         i+j\equiv1\pmod g.                  \tag{1}
$$
For two chords $(i,j),(i',j')$ with $i<i'$ and $j>j'$ one
can start at $x$, go to left index $i'$, cross to right index
$j'$, go backwards through $z$ to left index $i$, cross to
$j$ and finish at $y$. The inequalities make this path simple.
Its length minus $L+R$ is $2+i+j'-i'-j$. By (1),
$$
       i'-i\equiv j-j'\equiv 1\pmod {g/\gcd(g,2)} .          \tag{2}
$$

If $g=4$, choose one chord $(i,f(i))$ at each left index.
Then $f(1)\ge4$. At indices two apart (2) forbids a decrease
and (1) gives an increase of at least two. Consequently
$$
              R\ge4+2\lfloor(L-1)/2\rfloor>L.
$$
By symmetry $L>R$ as well.

For odd $g$ consider consecutive left indices $i,i+1$ with
chords to $j,j'$ respectively. A decrease would have
$j-j'\equiv1\bmod g$, and the decrease cannot be one because
these two chords with the two unit edges would give a 4-cycle.
Thus $j-j'\ge g+1$. Right index $j-2$ has a chord to some
left index $h$. If $h>i$, comparison to $(i,j)$ in (2) gives
$2\equiv1\bmod g$. If $h\le i$, comparison to $(i+1,j')$
gives $-1\equiv j-2-j'\equiv1\bmod g$. Both are impossible.
So the right indices increase by at least $g-1$ at each step
by (1), starting at no less than $g$. This gives $R>L$, and
again symmetry gives $L>R$.

This proves the gcd divides two. If all terminal paths have
the same parity, then for each vertex all directed prefixes
to it have the same parity by appending a common directed
suffix. Prefix parity gives a bipartition since every edge
is directed. Conversely bipartiteness forces agreement of
parities. This proves the theorem.
