# The order condition is automatic for large girth

In both [top gap theorems](README.md), the condition $D\ge16k^4$
can be omitted for every $k\ge160$. Here is an elementary
estimate, with room in the constants. It uses a nonbacktracking
walk bound, depth-first search and a cycle construction from
overlapping detours.

The graph $H$ is connected and has no bridges. This is immediate
in the cycle case and follows from 3-edge-connectivity after
deleting the completion edge in the path case. It is subcubic,
so a cut vertex would leave some component joined to it by
only one edge. Thus $H$ is 2-connected. All vertices are cubic
except possibly two of degree two.

## Expansion on small sets

Set $m=2^{\lfloor k/2\rfloor}$. No subgraph of $H$ on at
most $11m/10$ vertices can have average degree at least $5/2$.
To see this, repeatedly remove vertices of degree at most one,
which cannot decrease this average or exhaust the graph.
In the remainder of order $n$ and size $e$, the proportion
of directed edges ending at vertices of degree three is
$$
                    q=3(2e-2n)/(2e)\ge 3/5.
$$
Start with a uniform directed edge and extend to a walk of
$k$ edges, choosing uniformly among the forward edges at
each step without immediate reversal. The directed edge at
every step is uniform since the transition probabilities
into each directed edge sum to one.

Girth greater than $2k$ makes these walks simple and determines
each by its ordered endpoints. Indeed a repeat yields a shorter
cycle, and two different paths between the same endpoints also
yield a cycle of length at most $2k$. Hence there are at most
$n^2$ possible walks. A walk with $b$ internal degree-three
visits has probability $2^{-b}/(2e)$, and the expected value of
$b$ is $(k-1)q$. The expected reciprocal of the walk probability
equals the number of walks. By the arithmetic-geometric mean
inequality,
$$
          n^2\ \ge\ 2e\,\mathbb E[2^b]
               \ \ge\ 2e\,2^{(k-1)q}.
$$
This gives $n\ge(5/2)2^{3(k-1)/5}>11m/10$, a contradiction.

The graph $H$ itself has average degree at least $5/2$, since
it has order at least four and deficit at most two. Thus it
has more than $m$ vertices. Every set of $m$ vertices has more
than $m/10$ neighbors outside itself. Otherwise the set together
with all its neighbors induces a graph of order at most $11m/10$
with degree sum at least $3m-2$, contradicting the preceding
bound. Run a depth-first search until exactly $m$ vertices
are finished. All their outside neighbors must be on the
active stack, which is a simple path. The longest simple path
length $L$ is therefore at least $m/10-1\ge m/11$.

## Relating a long path to the two target lengths

Write $c$ for the circumference. We prove $L\le c^2$ directly.
On a longest path numbered $0,\ldots,L$, every internal
position $i$ is straddled by a detour with ends $a<i<b$.
Indeed a path from position $0$ to position $L$ avoiding
$i$ must cross from one side to the other on two successive
visits to the original path.

Start at $b_0=1$. While $b_{j-1}<L$, choose a detour
$[a_j,b_j]$ straddling $b_{j-1}$ with $b_j$ largest possible.
This notation records its ends, with interior outside the
original path. Stop when $b_s=L$. Then $a_1=0$, the $b_j$
strictly increase, and
$$
                  b_{j-2}\le a_j<b_{j-1}\quad(j\ge2).
$$
The first inequality is by the previous maximization. No two
detours have intersecting interiors. Otherwise their union
would give a detour from the earlier left end to the later
right end, again contradicting maximization.

There is a simple cycle using all $s$ detours. For $s=1$ close
along the path. Otherwise take two paths from $0$ to $L$, one
using the odd detours in order and one the even detours in
order, joining the intervening gaps directly on the original
path. Include the prefix to $a_2$ on the even path and the
suffix from $b_{s-1}$ on the path without the last detour.
The retained intervals in their combined order are
$$
         [0,a_2],\ [b_1,a_3],\ \ldots,\
         [b_{s-2},a_s],\ [b_{s-1},L],
$$
with the middle list empty when $s=2$. They are pairwise
vertex-disjoint even allowing zero-length gaps, since
$a_j<b_{j-1}$. Thus the two paths meet only at their ends.
This proves $s\le c$. Each $b_j-a_j$ is less than $c$ by
closing its detour alone. The intervals cover all $L$ edges,
so $L\le c^2$.

In the cycle case $D=c$. In the terminal case take two
vertex-disjoint paths from $\{x,y\}$ to a longest cycle,
using 2-connectivity and Menger's theorem. Allow trivial
paths for terminals on the cycle and truncate at the first
hit. The contacts are distinct. Joining them by the longer
arc gives a simple terminal path of length at least $c/2$.
Consequently
$$
          D\ \ge\ \tfrac12\sqrt{m/11}
             \ \ge\ 2^{k/4}/10\ >\ 16k^4 .
$$
The last inequality holds at $160$ and persists since
$(161/160)^4<2^{1/4}$.
