# The odd witnesses cannot all stop at 17 away from shorter odd cycles

Let $G$ be a finite simple cubic graph of order $n$ and girth at
least ten, with no simple 32-cycle. Let $S$ be the vertices lying
on cycles of length 11, 13 or 15, and put $s=|S|$. A turn is an
unordered pair of incident edges. Write $U$ for the number of
turns on **no 17-cycle**, a different count from
[the missing ten-cycle turns](../../boundary023/README.md).

**Theorem.** We have
$$
                   3U+2s\ge n,\qquad 12U+40s\ge5n .
$$
In particular, if there are no shorter odd cycles then at least
$5n/12$ turns miss the length 17. If every turn occurs on a
17-cycle, at least half the vertices lie on shorter odd cycles.
The proof needs no assumption on 16-cycles and no minimality.

Here is the implication for a cubic [one-deficit minimum](../../../docs/TERMINAL_SELECTION.md)
of girth at least ten. **Every turn** $x,v,y$ lies on a cycle
of length $R+1$ with $R$ a power of two at least 16. Indeed,
delete $v$ and add $xy$. This new edge did not exist, and the
third neighbor of $v$ is the only vertex of degree two. By
minimality the smaller graph has a dyadic cycle, which must use
$xy$. Replacing that edge by $x,v,y$ gives a simple cycle of
length $R+1$ in the original graph. Girth gives the lower bound.

Thus every one of the $U$ turns **requires a witness of length
at least 33**, and both inequalities bound this number from
below. These turns need not coincide with the ones missing the
length ten. The first conclusion applies also to turns on
ten-cycles. The argument does not exclude many shorter odd cycles
or witnesses above the first scale.

## Matching positions on two odd cycles

Call 17-cycles faces in this proof. A turn is covered when a face
uses it. Call an edge **full** if both turns containing it at each
of its two endpoints are covered. Otherwise call it partial. The
degree assumptions give exactly two candidate turns at each end
of an edge.

Let $uv$ be a full edge with $u,v\notin S$. Make a two-by-two
table of the turns at $u$ and $v$, putting a mark whenever one
face uses both. Since no row or column is empty there are two
opposite marks. Take any two faces using opposite entries. Removing
$uv$ gives two paths of length 16 from $u$ to $v$ with different
first edges and different last edges. They share an internal vertex
or they give a simple 32-cycle.

Every common vertex has **the same position** on both paths.
Suppose its two distances along the paths from $u$ are $i,j$.
If $i,j$ have different parity, the two prefixes form an odd
closed walk of length $i+j$ and the two suffixes one of length
$32-i-j$. The shorter has length at most 15. If $i,j$ have
the same parity but differ, cross the prefix of one with the
suffix of the other and close through $uv$. The shorter choice
has odd length $17-|i-j|\le15$.

In each case the short walk contains an odd simple cycle through
$u$ or $v$. For clarity, it consists of two simple paths between
the same endpoints with distinct first edges at the specified
endpoint, one path possibly starting with $uv$. Trim their
common suffix. They now differ at both ends. A common internal
vertex would give two pairs of distinct paths, on the two sides
of that vertex. Each pair contains a cycle in its union, forcing
total length at least 20 by girth. So the trimmed paths form a
simple odd cycle of length at most 15 through the specified
endpoint. This contradicts $u,v\notin S$.

Consequently at any common internal vertex one may interchange
the final portions of the paths. Both new paths have length 16,
and neither can repeat a vertex since common positions agree.
Closing on $uv$ realizes the other two entries of the table.
All four transitions are therefore available. In particular any
given face using $uv$ admits a face with the opposite transition.

There are two further useful facts about this operation.

* Let $a,b$ be the distances from $u,v$ respectively to the first
  common internal vertex seen from that end. Then
  $a,b\ge5$ by girth, as each pair of initial arcs makes a simple
  cycle of twice that distance. Moreover $a+b\le15$. Indeed the
  common internal vertices include two consecutive ones. At a
  common vertex cubicity forces a shared edge, and agreement of
  positions rules out an edge back to $u$ or $v$ because the
  paths differ at both ends. Thus $5\le a,b\le10$.
* One can change the transition at one end of $uv$ while
  preserving the first five edges of the path from the other end,
  by the same interchange. For a face $C$ and an opposite face,
  one can also replace just the initial $a$-edge arc of $C$
  starting from $u$ away from $v$ with the other initial arc.
  The replacement has the same length and its interior avoids $C$
  by choice of first common vertex. Call such an arc a detour.

## Demands at a common endpoint

Suppose $C$ has consecutive edges $uv,vw$, both full with
endpoints outside $S$. Let $z$ be the third neighbor of $v$.
Choose opposite faces for the two edges independently. They give
detours from $v$ beginning with $vz$ in place of arcs going in
opposite directions on $C$. Write $a,b$ for their lengths and
$A,B$ for the return points on $C$. In particular $5\le a,b\le10$.
The vertex $z$ is outside $C$ by the first-return condition.

If $a+b\le17$, omit the common first edge and go from $z$ to
$A$, along the intervening arc of $C$ of length $17-a-b$ avoiding
$v$, and back from $B$ to $z$. This is a closed odd walk of length
15. The middle arc can have length zero. Any odd closed walk of
length 15 contains a simple odd cycle of length at least 11 and
at most 15 as a subset of its traversed edges, by splitting at
repeated vertices. The distance from $z$ to that cycle is at
most two, since getting to it and back costs at least twice the
distance in addition to the cycle. Hence
$$
              \operatorname{dist}(v,S)>3\quad\Longrightarrow\quad
                       a+b\ge18.                             \tag{1}
$$
Here distance to the empty set is infinite.

We next prove that **if $v$ and all its neighbors avoid $S$ then
at most two of its incident edges are full**. Suppose all three
are full. Take a face through $uv,vw$. We may make the two
detours above leave $z$ on different edges. In fact all four
entries for $vz$ are available, so first choose faces through
$uvz$ and $wvz$ with different exits at $z$. If the first does
not have the required transition opposite to $C$ at $u$, change
that transition by interchanging paths on $uv$ while preserving
the first five edges starting at $v$ away from $u$. This preserves
the exit at $z$. Do the same at $w$ in the other face.

With these choices $a+b\le17$ is impossible. The 15-step walk
above consists of two simple paths from $z$ to $B$, one through
$A$, with distinct first edges. The suffix-trimming argument now
gives $z\in S$. Thus $a+b\ge18$.

Replace just one arc at a time on $C$ by the corresponding detour,
obtaining two faces with opposite transitions on $vz$. The two
remaining portions of $C$ have lengths $17-a$ and $17-b$ from
$v$ in opposite directions. They meet only at $v$ since the
sum is less than 17. As the detour interiors avoid $C$, the
required extra common vertex of these two faces must be internal
to both detours. Its distances from $z$ along them are equal and
at least five, by the position argument at $vz$. Write this
distance as $d$. The remaining detour tails to $A,B$ have lengths
$a-1-d,b-1-d$. Joining them by the arc from $A$ to $B$ on $C$
of length $a+b-17$ gives a closed walk of length
$$
                 2(a+b)-19-2d\le 11.
$$
To see the contradiction without assuming global odd girth, take
the **last** extra common vertex from $z$. There are at least
two consecutive extra common vertices by cubicity, so $d\ge6$.
The displayed length is then at most nine. The detour tails from
this last vertex are disjoint except for their start by agreement
of positions and avoid the interior of that arc. They therefore
give a simple cycle shorter than the girth. This proves the claim.

## Three consecutive full edges

Consider a path of three full edges $xu,uv,vy$ with
$\operatorname{dist}(u,S),\operatorname{dist}(v,S)>3$.
A face contains the path by the four entries at $uv$.
For each edge choose an opposite face and take both initial
detour lengths, one at each end. Their sum per edge is at most
15. The two lengths at $u$ sum to at least 18 by (1), as do the
two at $v$. The remaining lengths at $x,y$ are at least five
each. This requires $3\cdot15\ge 2\cdot18+2\cdot5$, impossible.

## Counting the uncovered turns

Let $z,a,m,f$ now be the numbers of vertices with exactly zero,
one, two and three covered turns. Thus
$$
             n=z+a+m+f,\qquad U=3z+2a+m .
$$
At a vertex with two covered turns, only their common edge has
both local turns covered. The other two edges each have just one.
At a vertex with exactly one covered turn, its two edges each
have just one. Thus there are $2m+2a$ incidences with just one
local turn covered.

Split $f=f_0+f_1+f_2+f_3$ by the number of incident full edges.
Each partial edge from an $f$ vertex uses one of the $2m+2a$
incidences at the far end. Hence
$$
                    3f_0+2f_1+f_2\le2m+2a.                   \tag{2}
$$
Each vertex of $S$ has at most one neighbor outside $S$, because
two of its incident edges belong to a shorter odd cycle. Thus
$|N[S]|\le2s$, and $f_3\le2s$ by the common endpoint result.
It follows that $f\le 2m+2a+2s$, proving the first bound.

Among the $f_2$ vertices let $b$ count those within distance
three of $S$. By the three-edge result the remaining $f_2-b$
vertices have both their full edges going to $f_1$, $m$, $b$ or
$f_3$ vertices. Indeed any other possibility would give three
consecutive full edges with both internal vertices at distance
greater than three. An $m$ vertex has at most one full edge.
Consequently
$$
       2(f_2-b)\le f_1+m+2b+3f_3.
$$
Together with three times (2) this gives
$$
              5f\le 7m+6a+4b+8f_3.
$$
The vertices counted by $b,f_3$ are all within distance three of
$S$, and $f_3$ lies within distance one. There are at most
$(1+1+2+4)s=8s$ vertices within distance three. Therefore
$4b+8f_3\le40s$. Substituting in $5n=5(z+a+m+f)$ gives
$5n\le12U+40s$, as claimed.
