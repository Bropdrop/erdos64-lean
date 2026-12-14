# Short periods and two particular arms

Use the [periodic blocks and their contact restrictions](README.md).
In block $i$ the two five-edge arms join $x_{i-1}$ and $y_{i-1}$
respectively to $z_i$. Apart from the initial vertices, the arms
use only the nine vertices of this block's exterior path, never any
$c_j,x_j,y_j$. In particular a replacement using just one block
has no accidental intersection with the center cycle of length
$2n$. The same holds for paths using two consecutive blocks, with
the prescribed common vertices accounted for.

## Increases of four and eight

Replace the three-edge segment
$$
                    x_{i-1},c_{i-1},x_i,c_i
$$
by the five-edge arm from $x_{i-1}$ to $z_i$ followed by
$z_i,y_i,c_i$. This adds four to the length.

Instead, continue from $y_i$ along the five-edge arm to $z_{i+1}$
and finish via $y_{i+1},c_{i+1}$. This replaces five edges from
$x_{i-1}$ to $c_{i+1}$ by thirteen, adding eight. The two used
arms have no common vertices, since the blocks intersect only
on $x_i,c_i,y_i$. Thus periods six and twelve force simple
cycles of lengths 16 and 32 respectively.

## A conditional disjointness lemma

Let $A$ be the five-edge arm from $y_{i-1}$ to $z_i$ and $B$ the
five-edge arm from $x_{i+1}$ to $z_{i+2}$. If they meet, then the
graph has a simple cycle of length $2n+2$.

Indeed, for a common vertex let $p,q$ be its positions counted
from $z_i,z_{i+2}$ respectively, so $0\le p,q\le4$. A walk from
$z_i$ to $x_{i+1}$ via the common vertex has length $p+5-q$.
Its interior avoids the three-edge return through $c_i,y_i$.
Removing any loops and using girth ten gives $p-q\ge2$.
Likewise a walk between $y_{i-1}$ and $x_{i+1}$ via the vertex has
length $10-p-q$ and avoids the interior of the four-edge path via
$c_{i-1},x_i,c_i$. Hence $p+q\le4$. In particular $q$ is zero
or one, and $q=1$ forces $p=3$.

If $q=1$, both arms use two edges at this vertex, so by cubicity
they share at least one. The adjacent common vertex must have
$q=0$, since $q=2$ is impossible. There is therefore a common
vertex at $q=0$, namely $z_{i+2}$. At this vertex the third
block's three neighbors are $y_{i+2}$ and the penultimate
vertices of its two arms. The arm $A$ passes through $z_{i+2}$
since $2\le p\le4$. It avoids $y_{i+2}$, so must use both
other neighbors, including the vertex of $B$ at $q=1$. It
follows that $p$ at $z_{i+2}$ is either two or four. Four is
impossible since it would make one of these two neighbors
$y_{i-1}$, excluded by the contact restrictions.

Thus $A$ joins $z_i$ to $z_{i+2}$ in two steps. Take this path,
the two two-edge paths to $c_i,c_{i+2}$ via $y_i,y_{i+2}$,
and the longer arc of the center cycle between the two centers.
Their interiors are disjoint. The length is
$$
                      2+4+(2n-4)=2n+2 ,
$$
as claimed.

## Period seven

Here $2n+2=16$, so we can assume $A$ and $B$ disjoint. Take
three consecutive detours of increase six. Specifically, from
$c_{i-1}$ use $y_{i-1}$ and $A$, then $y_i,c_i$. From $c_i$
use $x_i$ and its five-edge arm to $z_{i+1}$, then
$y_{i+1},c_{i+1}$. From $c_{i+1}$ use $x_{i+1}$ and $B$, then
$y_{i+2},c_{i+2}$. The only possible extra meeting of the
three paths was between $A$ and $B$. The rest of the center
cycle closes this to a simple cycle of length $14+18=32$.
