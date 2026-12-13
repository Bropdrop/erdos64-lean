# One position missing on every pentagon

Here the repeated visits to pentagons are useful. A switch merges
two circuits and adds exactly one to the total length. This gives a
different way around the lack of two exits at many consecutive
arrivals. There is no minimum degree or girth assumption on the host.

Take a nonempty family of disjoint pentagons joined by two-edge
links between distinct pentagons, with disjoint interiors outside
the pentagons. Use exactly four distinct positions on every pentagon
and one link per occupied position. Require a simple graph $J$ on
the pentagons with one edge per link.

Label the four occupied positions in order $1,2,3,4$ with the missing
position between 4 and 1. Pair 1 with 2 and 3 with 4. Following these
pairs partitions the links into circuits. Each pentagon appears
twice in total, once for each pair.

**Theorem.** If each prescribed circuit visits distinct pentagons,
the host contains a simple cycle of power-of-two length at least
four. Different circuits may meet any number of times.

Let $K$ have a vertex per circuit and an edge per pentagon, joining
the two circuits that visit it. Each degree is the circuit length
in links, at least three by simplicity of $J$. No connectedness
is needed. The theorem allows parallel edges in $K$, while $J$
itself is simple.

1. In a failure, [two circuits meet at most twice](DOUBLE.md).
   Three meetings would give an even ring with one or two far
   turns. A double forces even degrees with sum 10 modulo 16.
2. [Large maximum degree](LARGE.md) uses a switch along a spanning
   tree and averages the number of positions still available.
3. [Small maximum degree](SMALL.md) eliminates triangles including
   those with a double and settles the remaining stars. This part
   uses the short-ring and star calculations below and the
   [double-pair check](small.py).

**Extension to repeated visits.** A [short repeated circuit](WORDS.md)
of at most 16 links forces a dyadic cycle by itself. Thus the
conclusion also holds if all circuits have length at most 16,
allowing arbitrary repetitions. A 17-link control shows the limit
of using a single circuit in isolation. The [contact bound](PATH.md)
rules out three crossings of a near ring by an edge-disjoint
simple near path. The [local result](REPEATS.md) covers further
cases with arbitrarily long circuits. The full problem with
self-repetitions remains open here.

## Proof for simple intersection graphs

The following special case gives the switch and the small-degree
calculations used above. Throughout the rest of this page assume
in addition that two circuits share at most one pentagon, so $K$
is simple.

## Joining circuits

For any nonempty connected vertex set of $K$, write $r$ for its size,
$N$ for the sum of its degrees in $K$ and $e$ for its number of
internal edges. Then we have simple cycles of **every** length
$$
            3N+r-1+3k,\qquad 0\le k\le N-2e.                 \tag{1}
$$
Use all links of the selected circuits. First take the short edge
for every visit within a pentagon. This gives $r$ disjoint simple
cycles, with total length $3N$. Choose a spanning tree of the
connected set. For each tree edge change the matching at its
pentagon from $12,34$ to the edge $23$ and the two-edge arc
from 4 to 1 through the missing position. These paths are disjoint.
At each step the ends of the tree edge belong to different components
of the forest of switches already made. Thus the two opened cycles
are joined into one simple cycle, increasing length by one. This is
independent of switch order. At each of the $N-2e$ pentagons visited
only once, one can now replace the short edge by the other arc of
length four, independently. All interiors there are free. This
proves (1).

## Small cycles in the intersection graph

We will also use two finite observations, checked by
[check.py](check.py). In a failure of the theorem,

* if the maximum degree of $K$ is at most eight, $K$ has no triangle,
* if it is at most five, $K$ has no chordless four-cycle.

Here is the complete arithmetic reduction. Take a chordless cycle
of length three or four in $K$. In each constituent circuit of length
$d$, the preceding and following intersections are distinct, with two
arcs of lengths $j,d-j$ in links. Each end of the circuit arc has a
preferred choice, the one using position 2 or 3 at that intersection.
This is unique since a circuit uses one of the pairs $12,34$ there.
Call the preferred choice at the first end choice zero. Enumerate
$j=1,\ldots,d-1$ and either preference at the other end.

For any vector of choices the circuit arcs form a simple ring of
pentagons. Chordlessness and the unique intersections ensure no
unwanted common pentagon, and all links are distinct. At an
intersection, the only near turn between the two pairs is $23$.
Elsewhere the turns are near by construction. For total arc length
$m$ in links and $f$ intersections where at least one preference
fails, the exact totals are
$$
       3m+f+3x+y,\qquad 0\le x\le m-f,\quad 0\le y\le f .
$$
The checker tries all ordered circuit lengths and preferences, and
requires some choice with a dyadic total. This finite step concerns
only the two stated degree ranges.

## Forcing a suitable connected set

Assume no dyadic cycle exists. Take a vertex of maximum degree $s$
in $K$. For a neighbor of degree $u$, (1) for the pair would hit
a power of four in $[3(s+u)+1,6(s+u)-5]$. Hence for some
$L=(4^a-1)/3$ the sum $t=s+u$ satisfies
$$
                            L+1\le t\le 2L+1 .                 \tag{2}
$$
Indeed take $4^a$ to be the largest power of four below $3t+1$.
Then $6t-5<4^{a+1}$ since that next power has the right residue.
The same $L$ works for all neighbors. If the smallest sum is at
most $2L+1$, the largest is at most $2s\le4L-4$ since the smallest
is at least $s+3$. The next possible band starts at $4L+2$.
We have $L\ge5$ since $t\ge6$.

For the center and any two neighbors, $N\ge L+4$ and $e\le3$.
If $N\le2L$, (1) attains $2\cdot4^a=6L+2$. Consequently
$$
                   s+u+v\ge 2L+1                             \tag{3}
$$
for every neighbor pair. In particular $3s\ge2L+1$.

### Large degrees

First take $L\ge21$. There are at least five neighbors. For the
center and **four** neighbors, (1) attains $4^{a+1}=12L+4$ if
$$
                       2L+e\le N\le4L .
$$
If $s\ge2L-7$, every neighbor has degree at most eight by (2),
so the graph on the neighbors has maximum degree at most seven.
There are at least 35 neighbors. Greedily choose four mutually
nonadjacent ones, losing at most eight candidates per choice.
Now $e=4$, $N\ge 2L+1+6$ by (3), and
$N\le s+32\le2L+30\le4L$, impossible.

Otherwise $s\le2L-8$. By applying (3) twice to disjoint pairs,
$N\ge4L+2-s\ge2L+10$ for every choice of four neighbors.
Since $e\le10$, every such set must have $N\ge4L+1$.
Using $u\le2L+1-s$ gives $s\le(4L+3)/3$.

Choose five neighbors which do not form a clique. This is possible
since $s>(2L+1)/2$ would exclude a clique on all neighbors by (2).
When $s\le(2L+1)/2$ a clique is harmless for the estimate below,
and in this case choose any five. Write $N,e$ for the counts of
the resulting six vertices. Averaging over the five ways to omit
one neighbor yields
$$
             N\ge(5(4L+1)-s)/4\ge14L/3+1.
$$
This gives $N\ge4L+1+e$ when $L\ge85$ since $e\le15$.
For $L=21$ it gives $N\ge99$, sufficient when $e\le14$.
In the remaining clique case $s\le21$ the first lower bound
already gives $N\ge101$. Finally
$$
           N\le s+5(2L+1-s)=10L+5-4s\le8L+1
$$
by $3s\ge2L+1$. These are exactly sufficient for (1) to
attain $2\cdot4^{a+1}=24L+8$, a contradiction.

### Small degrees

This leaves $L=5$ and $s\le8$. By the triangle check, the
neighbors are independent. For each $s=3,\ldots,8$ enumerate
all multisets of $s$ degrees between 3 and $s$. For every choice
of a center and $j=1,2,4,5$ of its neighbors, when available,
test (1) with $r=j+1,e=j$. The [finite check](check.py) leaves
just $s=5$ with five neighbors all of degree four. This applies
at **every** degree-five vertex. Since $K$ is triangle-free, the
second small-cycle check now gives girth at least five.

No degree-four vertex can meet two degree-five vertices. Otherwise
take one of the latter as center, the common neighbor and three
other neighbors of that center, and the second degree-five vertex.
There are exactly five internal edges by girth. Now $r=6,N=26$
and (1) gives 128.

Take a degree-four neighbor of a degree-five vertex. Its other
three neighbors have degree three or four. If any has degree
three, this star of five vertices has $18\le N\le20$, $e=4$,
and (1) gives 64. Otherwise retain the four degree-four vertices
and add one more vertex of degree three or four next to one of
the outer three. Such a vertex exists because it has at most
one degree-five neighbor, and no two of the outer three are
adjacent. This connected set has $19\le N\le20$ and $e\le10$.
In fact $e\le5$ by girth, since the added vertex can be adjacent
to at most one of the four. Again (1) gives 64.

This proves the special case with $K$ simple.
