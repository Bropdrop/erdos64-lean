# Acyclic overlaps force more uncovered edges

In a finite simple graph of girth five and minimum degree at
least two suppose no two high vertices (degree at least four)
are adjacent. Use $I$ for the number of edges on no pentagon,
$R$ for the number of degree-two vertices, $Z$ for cubic
vertices on no pentagon, and $n$ for the order.

**Theorem.** If the graph has no simple dyadic cycle, then
$$
                    36I+18R\ \ge\ 7n+47Z .
$$
This improves the [local bound](README.md) under the stronger
cycle exclusion. In particular the earlier sharpness examples
must have simple dyadic cycles beyond the prescribed cutoff.
For a [one-deficit minimum](../../../docs/TERMINAL_SELECTION.md)
of girth five we may take $R\le1$. At least
$\lceil(7n+47Z-18)/36\rceil$ edges then require a simple
cycle of length $Q+1$ for a power of two $Q\ge8$, by the
single-edge contraction argument.

## The blocks

Use the [turn forests and shared pairs](README.md#pentagon-turns)
at girth five. Recall that any shared edge belongs to a unique
two-edge path, a shared pair, used in full by all its pentagons.
The two ends branch while at the middle vertex its two incidences
form an isolated pair in the turn forest. As before $M,A$ count
cubic vertices with three or two covered edges respectively.
Each $M$ vertex is an end of exactly one shared pair, on exactly
two pentagons. The other two edges of that vertex are private.

Consider a shared pair with both ends counted by $M$. Its two
pentagons give a block consisting of the three paths
$$
                  x,0,y;\qquad x,1,2,y;\qquad x,3,4,y .
$$
These paths are internally disjoint since two pentagons cannot
share a third consecutive edge, and a common internal vertex
of the two three-edge paths would give a triangle or square.
All edges on the three-edge paths are private as proved in
the [charging argument](README.md#charging-the-fully-covered-cubic-vertices).
The five numbered vertices are called contacts. Every contact
uses an isolated pair in its turn forest, so any low contact
is counted in $A$ or $R$ and belongs to no other such block.
The ends $x,y$ also belong to no other block. Thus distinct
blocks meet only at high contacts. There are at most three
such contacts per block, at most one on each of its three paths.

## The incidence forest

Form the bipartite incidence graph between these blocks and the
high vertices they contain. It is a forest.

Suppose there is a shortest incidence cycle, involving $j\ge2$
blocks and $j$ distinct high vertices. There are no other meetings
among those blocks. For $j\ge3$ an additional common vertex or
incidence would shorten the cycle, by using a chord or a two-edge
path between block vertices. For $j=2$ there cannot be a third
common vertex. That would make the centers (contact 0) of both
blocks common vertices. Choose two common vertices including
both centers, or the common center and a second vertex if the
centers coincide. They are joined by two-edge paths via distinct
cubic ends in the two blocks. This gives a square.

For each visited block the paths between its two scheduled
contacts offer at least these lengths, counted in edges.

| Two high contacts | Available lengths |
|---|---|
| 0 and any other | $2,3,5,6$ |
| $1,3$ or $2,4$ | $2,4,5$ |
| $1,4$ or $2,3$ | $3,4,6$ |

The table follows by taking the two paths through just one of
$x,y$, or going through both via the third branch. It is also
the [theta path table](../../boundary010/shell/MIXED.md#pieces)
minus one since each connection is at a common vertex.
Every choice gives a simple cycle because there are no other
meetings.

Let $L,U$ be the sums of the minima and maxima. We have
$U\ge2L$. When there are two different rows, their sumset is
an interval of span at least six by direct addition. All
remaining rows preserve such an interval through both extremes
since their gaps are at most two. The same holds with only
the first row, starting with any two copies. With just the
second row the only omission is $L+1$, and with just the third
it is $U-1$. Indeed subtracting the minimum in the second case,
or reflecting about the maximum in the third, gives $j$ copies
of $\{0,2,3\}$ whose sums are $0,2,3,\ldots,3j$ by induction.
Both possible omissions are odd. Thus the power of two at or
above $L\ge4$ can be attained, proving the forest claim.

## The remaining shared pairs

Write $t$ for the number of blocks, $s$ for the number of shared
pairs with just one cubic end, and $h$ for the number of high
vertices. Then $M=2t+s$. Put
$$
 a=A+R,\quad X=a-M,\quad
 W=\sum_{v\ \mathrm{high}}(d(v)-4).
$$
Let $h_0$ count high vertices used in the blocks. Write $b$ for
the number of edges and $c$ for the number of components of
the incidence forest, counting isolated blocks. Thus
$b=t+h_0-c$. The blocks account for $5t-b$ distinct low contacts.
Each of the $s$ pairs has a low middle vertex because its high
end has only low neighbors. These are $s$ further distinct
members counted in $a$.

**Claim.** At least $s/2$ further members counted in $a$ are
required. To see this take a pair with high end $v$ and
cubic end $x$. Its direction in $T_v$ has degree exactly two,
since its two pentagons come from the two private edges at
$x$. Consider the forest induced in $T_v$ by all branching
directions.

* If the chosen direction has degree at most one in this
  forest, one of its pentagons leaves $v$ along a nonbranching
  edge. That edge is private since its incidence is paired with
  a branching one. The complementary three-edge path from $v$
  to $x$ now has private end edges, hence all three are private.
  Use the first internal vertex, low because adjacent to $v$.
  Its turn of private edges puts it in $A$ or $R$ and this
  pentagon is its unique pentagon. The only shared pair on the
  pentagon is the original one. These choices are therefore
  distinct and disjoint from the previous counts.
* Otherwise the direction has two neighbors in the induced
  forest. At least one has degree one there, since a component
  has diameter at most three. Take such a neighbor. It represents
  another shared pair with end $v$. If its other end is cubic,
  use the low vertex chosen for that pair by the first rule.
  Only the unique neighbor of this leaf can reuse its choice.
  If its other end is high, use the middle vertex of this
  high-to-high pair. That vertex is low with an isolated turn.
  It has not been counted earlier, and can be chosen at most
  once from each of the two ends, by the degree-one condition.

Thus no new low vertex is used more than twice, proving the claim.

At a high vertex $v$ of degree $d$ there are at most $d-2$
branching directions since its turn graph is a forest. If the
vertex is among the $h_0$, remove its block's isolated pair
first, leaving at most $d-4$ branching directions. Hence
$$
                    s\le W+2(h-h_0).
$$
Combining all the low counts gives
$$
\begin{aligned}
 X &\ge (5t-b+s+s/2)-(2t+s)\\
   &=M-s/2-h_0+c\ \ge\ M-h-W/2+c .                        \tag{1}
\end{aligned}
$$

## Summation

At least $M$ covered edges have both ends low. For each of
the $s$ pairs use the edge incident with its cubic end.
In each block use, on each three-edge path, an edge from a
cubic end to a low internal contact, which exists by independence
of the high vertices. These are all distinct. The uncovered
edges have at least $A+3Z$ low incidences, so at least
$A+3Z-I$ of those edges also have both ends low.

Counting incidences at low vertices and subtracting twice the
low-low edges gives the bound
$$
 4h+W\le 3(M+A+Z)+2R-2(M+A+3Z-I)
        =M+a-3Z+R+2I.
$$
Using $n=M+a+Z+h$ yields both
$$
       5h+W\le n-4Z+R+2I
$$
and
$$
 4n+W\le5M+5a+Z+R+2I
       \le22I+11R-29Z-5X ,
$$
where $a\le2I+R-3Z$. By (1),
$n=2M+X+Z+h\le3h+3X+W+Z-2c$. Substituting the bound for $5h$
gives
$$
           2n+7Z+10c\le3R+6I+15X+2W .
$$
Adding three times the bound for $4n+W$ gives
$$
             14n+94Z+10c+W\le 72I+36R ,
$$
which proves the assertion.

When the maximum degree is three there are no high contacts.
Then $M=2t$ and $a\ge5t$, giving the stronger
$14I+7R\ge5n+16Z$ by direct substitution. The underlying
cubic decomposition into individual pentagons and overlapping
pairs was already used in the [mixed proof](../../boundary010/shell/MIXED.md).
