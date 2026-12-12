# Limits of joining two-terminal pieces at the doubling threshold

Take a connected dyadic-free simple graph $F$ with distinct terminals of
degree two and all other degrees at least three. Let $d,D$ be the
minimum and maximum lengths of simple terminal paths in $F$.
The [ring test](RINGS.md) turns $D\le 2d$ into a counterexample
using at most $4d+2$ copies. The arguments here concern the boundary
$D=2d+1$. They give necessary endpoint conditions and a limitation
of a broad class of joining arguments. They do **not** assume the
existence of a graph attaining that boundary.

## Constraints on the ends of the spectrum

Suppose $D=2d+1$ and put $a=d+1$, $f=|V(F)|$. Assume the
[one-exception minimum](../../../docs/TERMINAL_SELECTION.md)
with $N=|V(K)|$. Write $S$ for the terminal path lengths and
$X=S-d$, $Y=D-S$ for the sets of increments and decrements.

For $k\ge2$ with $kf+1\le N$, use a cyclic assembly of $k$ copies.
Join all consecutive terminals by edges, except that $r$ junctions
may be identifications instead, $0\le r\le k$. Also allow $r=-1$
for subdividing one joining edge once, with no identifications.
As in the [ring proof](RINGS.md), a dyadic length must be attained
in the resulting range
$$
 [ka-r,\ 2ka-r].
$$
If there is just one dyadic length in the range, its distances from
the two ends belong respectively to the $k$-fold sums of $X$ and $Y$.

* If $a$ is a power of two, take $k=2$ and $r=-1$. The sole dyadic
  length in $[2a+1,4a+1]$ is $4a$, so $D-1\in S$.
* If $ka=P+t$ for a dyadic $P$ and $0\le t< P-1$, $t\le k$, then
  every integer from $t+1$ to $2t+1$ belongs to the $k$-fold sum of $Y$.
  Indeed for $-1\le r\le t-1$ the only possible power in the range
  is $2P$. The first bullet uses $t=0$.
* If $ka=P-c$ for a dyadic $P$, $c\in\{1,2\}$, $P\ge8$, and
  $ka\ge 4$, take $r=1-c$. The range starts at $P-1$ and ends at
  $2P-c-1$, forcing $d+1\in S$. Such a choice of power exists for
  all $a$ with an odd divisor greater than one and $4\nmid a$,
  subject to the size allowance $kf+1\le N$. Write $a=2^u v$ for
  $u\in\{0,1\}$ and odd $v>1$. Take $c=2^u$ and $P=2^{u+j}$
  for a sufficiently large multiple $j$ of the order of two modulo
  $v$. Then $k=(P-c)/a$ is an integer at least two.

In each instance the bound $kf+1\le N$ is essential to invoke
minimality. The conclusions concern individual spectrum values or
their sums. They do not force the full interval.

## A barrier for arbitrary links and identifications

Suppose the full integer interval $[d,2d+1]$ occurs in $S$ with
$d\ge2$. Then **every** nonempty simple graph obtained by the following
assembly, subject to final deficit at most one, has a dyadic simple
cycle.

1. Take one or more disjoint copies of $F$.
2. Identify arbitrary groups of their terminals. One additional fresh
   vertex is allowed.
3. Add arbitrary edges between the resulting terminal classes and
   the optional fresh vertex, including edges between distinct terminal
   classes. Keep the copies' interiors disjoint and add no edge at an
   interior vertex. Simplify any loops and duplicates.

Even the one-exception allowance is built in here. For final minimum
degree three the same conclusion allows **two** fresh vertices.

If both terminals of a copy were identified, a dyadic terminal path
of length at least four in that copy becomes a simple cycle. Such a
length belongs to $[d,2d+1]$. So assume this identification never
occurs. On the terminal classes and fresh vertices form a loopless
multigraph with one distinguished edge for each copy joining its two
terminal classes, and one ordinary edge per actual added edge. Because
$d\ge2$, each distinguished edge at a class contributes two distinct
neighbors in the assembled graph. These neighbors are private to that
copy. Ordinary edges are simple and do not duplicate those incidences.

Under the deficit bound the multigraph has minimum degree at least two,
with at most one exception that can be a leaf incident to a single
distinguished edge. In fact the degree at a class with $p$ distinguished
and $q$ ordinary edges is $2p+q$ in the assembled graph and $p+q$
in the multigraph. Each class has $p\ge1$, and each fresh vertex has
degree at least two. If the assembled minimum degree is three there
is no leaf.

Start a walk at the leaf if present, otherwise at a fresh vertex if
one is present, otherwise anywhere. Never immediately retrace an
edge. After an ordinary edge, take a distinguished edge whenever one
is incident. This is always possible until the first repeated vertex,
since every vertex other than the possible starting leaf has degree
at least two. The segment ending at that repetition is a simple
multigraph cycle, possibly a digon with distinct edges. Inside the
segment two consecutive ordinary edges can occur only at a fresh
vertex. In cyclic order there is also the closing junction. There
are at most two ordinary-to-ordinary junctions altogether. For the
two-fresh-vertex case with no leaf, the starting fresh vertex cannot
occur internally on the segment, so at most one fresh vertex can
contribute in addition to the closing junction.

Write $k,j$ for the numbers of distinguished and ordinary edges on
this cycle. There is at least one distinguished edge. Otherwise the
ordinary edges alone would form a simple cycle with at least three
ordinary-to-ordinary junctions. Counting successors gives $j\le k+2$.
Replace each distinguished edge independently by a simple terminal
path inside its copy. All expansions are simple cycles because the
multigraph cycle uses distinct junctions, the interiors are disjoint,
and the length is at least three even for a digon. They attain all
integers from $L=kd+j$ through $k(2d+1)+j\ge2L-2$. For $L\ge3$
this interval contains a power of two at least four. Indeed, unless
$L$ itself works, the preceding power is at most $L-1$.

Thus this class of joins cannot by itself rule out the full-interval
endpoint case. No example of an actual $F$ realizing the interval, and
no bound for arbitrary new interior connections, is asserted.
