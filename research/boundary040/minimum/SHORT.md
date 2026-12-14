# The exact doubling test at small port distances

Keep the [star completion hypotheses](README.md), excluding
both 4- and 8-cycles in $F$. Pick **any closest pair** $x,y$
of the three ports, with distance $d$, and write $D$ for the
maximum simple $x$–$y$ path length in $F$, without requiring
a visit to the third port $z$. Then
$$
                       D+2\ \ge\ 2(d+2)                        \tag{1}
$$
unless $F$ itself is a triangle. The added two counts the two
attachment edges of a passage. The [long case](README.md)
already gives (1) for $d\ge5$.

Assume $D\le2d+1$. In the notation of the long case, choose
a longest passage **through** $z$, with branches $X,Y$ from
$z$ to $x,y$ respectively. Their lengths sum to at most $2d+1$
and each is at least $d$. Interchange $x,y$ if needed so
$X$ is geodesic of length $d$, and $Y$ has length $B=d$ or
$d+1$. Write $X_i,Y_j$ for the positions at distance $i,j$
from $z$ on the respective branches.

As before, each component off the two branches has at least
three contacts, at most two on each branch, and none at $z$.
Contacts of one component on the same branch have spacing at
least three. Indeed a detour through it has length at least
two and at most the spacing, with equality at spacing two
giving a 4-cycle. A chord on a single branch can only occur
on $Y$ when $B=d+1$, and then its span is two, since the
saving cannot exceed one.

## Distance four

In the [second-edge argument](README.md#the-two-branches-of-a-longest-passage)
we have $a=d=4$, so $a+d-B\ge3$. Consequently the second
edge from $x$ is in a triangle configuration with
$$
                 x-r-s-X_1,\qquad wr,ws,\qquad w=Y_j,
                 \qquad 2\le j\le B-2 .
$$
If $j=2$, the edges $x,r,w$ with the original path
from $x$ through $z$ to $w$ form an 8-cycle. Thus $B=5$
and $w=Y_3$.

The unused edge from $y$ cannot be a chord to $Y_3$ since
$x,r,w,y$ would have length three. A chord to $X_i$ would
give both $i+1\ge4$ and $4-i+1\ge4$ by the two distances
to $y$, impossible. Thus $y$ touches another component.
This component has just one contact on $X$ since $x$ is
already occupied and two contacts would need spacing three.
Its contacts must be
$$
                y,\quad Y_v,\quad X_i,\qquad
                v\in\{1,2\},\quad i\in\{1,2,3\}.
$$
Take a tree through this component with those three leaves.
Let the corresponding positive arm lengths be $h,k,l$.
We have $h+k\le3$ since the spacing is three or four and
equality at four would close an 8-cycle.

Use the path $x,r,s,X_1$, go along $X$ to $X_i$, then
through the tree to $Y_v$ and along $Y$ to $y$. This is
simple and gives
$$
                  3+(i-1)+k+l+(5-v)\le9 .
$$
Hence $k+l\le2+v-i$ and $i\le v\le2$.

The tree route from $X_i$ to $y$ followed by the two edges
back to $w$ has length $p=h+l+2$. If $i=1$ then
$4\le p\le6$ since $h\le k+1$ and $k+l\le3$.
The three paths from $X_1$ to $w$ via $s$, via $s,r$, and
via $z$ along the branches have lengths two, three and
four. Each avoids the interior of the route just built.
Choosing length $8-p$ gives a simple 8-cycle.

If $i=2$ then $v=2$, $k=l=1$ and $p=4$ or $5$. From
$X_2$ via $X_1$ and the triangle one gets lengths three
and four to $w$. Again one closes an 8-cycle.

## Distance three

No component has two contacts on $X$, and two on $Y$
would have to be $Y_1,y$ with $B=4$. Thus there is at
most one component, since $y$ has just one unused edge.
If $x$ has a chord to $Y_j$, then
$1+j\ge3$ and $1+B-j\ge3$, forcing $B=4$, $j=2$.
Consequently $B=4$ in all cases.

A chord from $y$ to $X_i$ would give $1+i\ge3$ and
$1+3-i\ge3$, impossible. If there is no component, the
only remaining option is a chord from $y$ to $Y_2$.
But then $x$ also has a chord to $Y_2$, violating $d=3$.
So there is a component, with contacts $Y_1,y,X_i$.
We must have $i\ne1$ since a route from $X_1$ to $Y_1$
through it, followed by $Y$ to $y$ and preceded by
$X$ from $x$ to $X_1$, has length at most seven. Thus
the route has length at most two, giving a 4-cycle with
$X_1,z,Y_1$.

Suppose $i=2$. Use the chord from $x$ to $Y_2$, follow
$Y$ backwards to $z$, take $X$ to $X_2$ and finish through
the component to $y$. The first part to $X_2$ has length
five, so the remaining route has length two. Its closure
along the two original branches gives an 8-cycle.

Thus $i=3$ and $X_2$ needs a chord to $Y_j$. Here $j=1$
would give a 4-cycle through $z$, so $j=2$ or $3$. Use any
route through the component from $x$ to $Y_1$, follow the
branches to $X_2$ via $z$, cross the chord and go to $y$.
The length after reaching $Y_1$ is $8-j$, so $j=3$ and
every such route has length two. Also every route through
the component from $Y_1$ to $y$ has length at most three.
Length three gives an 8-cycle via $y,Y_3,X_2,X_1,z,Y_1$.
Thus these routes too have length two. Their internal
vertex must be the same as for the route from $x$ to $Y_1$,
since otherwise a path inside the component between the
two internal vertices gives a longer route from $x$ to
$Y_1$. This puts $x,y$ at distance at most two.

## Distances two and one

For $d=2$ no component is possible by the spacing rule.
The extra edge from $x$ must be to $Y_2$ since a chord to
$Y_1$ gives a 4-cycle and $y$ is not adjacent to $x$.
Thus $B=3$. The edge $yX_1$ is impossible by the 4-cycle
$x,X_1,y,Y_2,x$. The vertex $X_1$ needs a third edge, so
it must meet $Y_1$ or $Y_2$. The former creates the
4-cycle $x,X_1,Y_1,Y_2,x$ and the latter the 4-cycle
$X_1,z,Y_1,Y_2,X_1$.

Finally if $d=1$ then $\operatorname{dist}(x,z)$ or
$\operatorname{dist}(y,z)$ is one, since their sum is at
most three. A port adjacent to both other ports is isolated
with the new central vertex on deleting the other two ports
in $J$. By 3-connectivity there can be no further vertices,
so $F$ is a triangle. In this exception $D=2$ and $d=1$.
