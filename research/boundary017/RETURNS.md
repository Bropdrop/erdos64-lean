# When a fixed link can be kept on a ring

In the [one-deficit minimum](EXCHANGES.md) let $A,B$ be disjoint
cycles, joined by a specified simple path $P=p_0\ldots p_l$ of
length $l\ge1$, internally outside both. Write $x=p_0\in A$ and
$y=p_l\in B$. Consider a second path joining the two cycles,
internally off them, **avoiding every vertex of the specified path**.

* Such a return always exists for $l=1$.
* For $l=2$ it always exists if the graph has minimum degree three,
  or if both ends are cubic. Without those hypotheses a failure
  forces the precise separation below.
* At every length, the following integer inequalities are necessary
  for failure and apply also to vertices of high degree.

With a return of length $r$, let the two arc lengths on $A$ be
$a,a'$ and on $B$ be $b,b'$. Then all four numbers
$$
             l+r+u+v,\qquad u\in\{a,a'\},\quad v\in\{b,b'\}
$$
are actual simple cycle lengths. The paths have disjoint vertices
and all the contacts on either block are distinct, so each choice
visits each vertex just once before closing. Thus they must all
avoid powers of two. The return may meet other blocks in a larger
packing.

## A necessary separation

In the absence of a return, $A-x$ and $B-y$ are in different
components of the deletion of $V(P)$. Otherwise trim a simple
connecting path at its first visit to the second cycle and last
visit to the first before that. At least one of these two components
contains no degree-two exception. Reverse the indexing if necessary
so this component $U$ contains $A-x$. Write $d_i$ for the number
of neighbors of $p_i$ in $U$. Then $d_0\ge2$. Put
$t=\max\{i:d_i>0\}$. We have $t\ge1$ since $x$ is not a cut
vertex.

For each $1\le q\le t$ take $U$ with $p_0,\ldots,p_q$. This
proper subgraph still omits $B-y$. Every lost degree in $U$
can be charged to a removed incidence. The first vertex $x$
has degree at least three and any chords only help. By order
minimality the total deficit is at least two. Therefore
$$
       \sum_{i=q+1}^{t}d_i+
       |\{1\le i<q:d_i=0\}|+(2-d_q)_+\ \ge\ 2.              \tag{1}
$$
The same argument holds simultaneously for every omission of
components leaving one ordinary side with the stated contacts,
and in reverse from the other cycle when its component is ordinary.
At $q=t$, at least one internal position before $t$ misses $U$,
and at least two miss it if $d_t\ge2$.

This rules out $l=1$. For $l=2$ it forces $d_1=0$ and $d_2=1$.
In particular $y$ has at least four neighbors, counting two
on $B$ and $p_1$. If the other component were also ordinary,
the reverse calculation would leave $p_1$ with no neighbor on
either side. There cannot be an additional ordinary component:
adding it to $U\cup V(P)$ raises the degree of $p_1$ or $y$
since it must touch at least two distinct path vertices by
absence of a cut vertex. The two possible deficits at $p_1,y$
then drop to at most one, impossible.

In fact **the other component must contain the degree-two vertex**.
If both sides are ordinary, deleting the two sides leaves
$p_1$ needing either a degree exception or an attachment to a
third, exceptional component. The latter component cannot be
excluded by the preceding ordinary-component argument alone.
Here is the extra constraint. The reverse calculation gives
exactly one neighbor of $x$ on the other side, so both $x,y$
have degree at least four. Delete $U$ and keep everything else.
The vertex $y$ still has degree at least three. The vertex $x$
has at least two neighbors left. To force deficit at least two
it must have exactly two left. Thus it cannot touch a third
component. Reversing the argument gives the same for $y$,
so there can be no third component. The only remaining possibility
with two ordinary sides is that **$p_1$ itself has degree two**.

But both neighbors of any degree-two vertex in the minimum
must be cubic. Otherwise deleting that vertex leaves deficit at
most one. This excludes the last possibility and proves the claim.

Now the other component contains the exception and there are
no further components by the ordinary-component argument. Deleting
$U$ as above shows $x$ has at most one neighbor in the opposite
component. Thus failure at length two requires, up to reversal,
exactly two components after deleting the path. The ordinary side
has exactly two neighbors of $x$, none of $p_1$ and exactly
one of $y$. The exceptional side has at most one neighbor of
$x$, at least one of $p_1$ and at least two of $y$.

For the equality at $x$, keep $U$ with $x$ alone. If $z$ is the
unique neighbor of $y$ in $U$, only $x,z$ can be deficient and
each costs at most one. Minimality forces both to cost one.
In particular $z$ is cubic in the ambient graph. The induced
graph on $U\cup\{x\}$ has deficit two and therefore at least
25 vertices by the [finite exclusion](cuts/README.md). The
[terminal cycles](cuts/README.md#restrictions-at-unrestricted-order)
apply on this same side.

This argument concerns one prescribed path at a time. For
longer links (1) permits intervening positions without contacts,
and even when a return exists the same return must be used for
the four length tests. No assertion of simultaneous disjointness
of different returns is made.
