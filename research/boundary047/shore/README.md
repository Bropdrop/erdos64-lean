# Overlapping returns at the eight-vertex shore

Use the globally minimum graph $H$ of
[the simultaneous exterior test](../../boundary046/obstruction/EXTERIOR.md).
The forbidden set $P$ contains $4,8,16,32$ and may contain further
powers of two. Assume $B$ occurs as an entire shore there, with
ports $1,2,3$ as in the [region table](../../boundary046/obstruction/README.md#seven-exact-regions).
All three links are active. In $E=H-V(B)$ write $b,A,D$ for
the three distinct outside ends in that order. **In this note all
path lengths count edges.**

The actual passages in $B$ use $4$ through $8$ vertices at pairs
$12,13$ and $3$ through $8$ at $23$. Every exterior path on $m$
edges between the corresponding outside ends closes to a simple
cycle of length $m+1+t$ for each available vertex count $t$.
Consequently the only possible lengths up to the indicated cutoffs
are
$$
\begin{array}{c|c|c}
 \text{pair}&\text{cutoff}&\text{possible lengths}\\ \hline
 bA,bD&11&4,5,6\\
 AD&12&5,6.
\end{array}                                                    \tag{1}
$$
In particular $b,A,D$ are pairwise nonadjacent and no two have
a common neighbor in $E$. The simultaneous exterior test, by
substitution of the original seven-vertex piece, requires both a
$b$–$A$ path and a $b$–$D$ path of lengths $p-4$ for some $p\in P$,
possibly different for the two pairs.

## A restriction on short witnesses

**Theorem.** If both $bA,bD$ admit exterior paths of length six,
then at least one of these two pairs admits an exterior path of
length $p-4$ with $p\in P$ and $p\ge16$. Equivalently, if all
the required $p-4$ witnesses on these pairs are at $p=8$, then
at least one pair lacks length six.

We first derive a forced configuration from the short paths.
Assume both $bA,bD$ have paths of length four. Both are shortest,
so any common vertex is at the same distance along both paths.
Take the last common vertex at distance $i$ from $b$. Its two
suffixes make a simple $A$–$D$ path of length $8-2i$. By (1)
we must have $i=1$. This holds for **every** pair of length-four
witnesses. Thus there is a single common first edge $bc$ for
all of them. Fix two witnesses and write them
$$
                 b c u U A,\qquad b c v V D .
$$
Their suffixes from $c$ are disjoint apart from $c$ itself.

Now suppose there is a six-edge path $R$ from $b$ to $A$.
Its first contact after $b$ with the union of the fixed witnesses
must be $c$. Otherwise let the first contact be at step $t$ at
a vertex of depth $j\ge2$ along one of the witnesses.
We have $j\le t\le6$. Join the opposite endpoint to $b$ along
its fixed witness, take this prefix of $R$ and continue to the
other endpoint along the rest of the witness containing that
contact. This is a simple $A$–$D$ path of length $8+t-j$,
between eight and twelve, contradicting (1).

The prefix to $c$ has length at most three since $c$ is at
distance three from $A$. Length three would form a square with
$bc$, so its length is one or two. The suffix from $c$ has length
$s=5$ or $4$. At its last contact with $cvVD$ let $i$ be its step
from $c$ and $j$ the depth of the contact on $cvVD$ from $c$.
Then $i\ge j$ and the length $s+3-i-j$ is five or six by (1).
Thus $1\le i+j\le3$, and $j=1$ since a later return to $c$ is
impossible. This gives a path $\alpha$ from $v$ to $A$ avoiding
$b,c$, of length three or four.

If $u$ lies on $\alpha$, the portion from $v$ to $u$ has length
at most two since $u$ is at distance two from $A$. Length two
would form a square through $c$. Thus $uv$ is an edge. The
remaining portion from $u$ to $A$ has length two, since length
three would give the forbidden seven-edge path from $A$ via
$u,c,v,V$ to $D$ (three edges to $u$, then four more).
Here $V$ cannot occur on the portion from $A$, by (1). Thus
$\alpha$ has length three. The prefix of the suffix from $c$
to $v$ cannot have length two. Its middle vertex would be $u$
already on $\alpha$, or complete a square with $c,u,v$. Hence
$s=4$ and $R$ begins $bdc$ for some $d$ off the fixed witnesses.
In this case both triangles $bcd$ and $cuv$ are present.

If a six-edge path from $b$ to $D$ also exists, it similarly
gives a path $\beta$ from $u$ to $D$ of length three or four
avoiding $b,c$. If $v$ belongs to $\beta$, the same two
triangles are present by symmetry. It remains to rule out the
case where $\alpha$ avoids $u$ and $\beta$ avoids $v$.

Disjoint $\alpha,\beta$ give a simple path from $A$ to $D$
via $v,c,u$ of length eight through ten, impossible. Each
common vertex is internal, since $A,D$ have distance at least
five. Choose one minimizing the sum $i+j$ of its distances
along $\alpha,\beta$ from $v,u$. Its two suffixes to $A,D$
give a walk of length at most $8-i-j$, so $i+j\le3$. Equality
$i+j=2$ would give a square through $c$. Thus the two initial
portions make a simple three-edge path from $v$ to $u$.
It avoids $U$: its first internal vertex cannot be $U$ by
the square $v c u U v$, and if its second were $U$ on $\beta$
then $A$ and $D$ would be at distance at most four. Neither
internal vertex can be $A$ or $D$ either. The path from $b$
via $c,v$, these three edges to $u$, then $U,A$ now has
length seven, again excluded by (1).

We have proved that **both six-edge paths force the triangles
$bcd,cuv$**. In particular $c$ has degree at least four.
The high vertices of $H$ are independent by edge minimality,
so $b,d$ have degree at most three. The three neighbors of $b$
are $c,d$ and the port 1.

## Shortening at the shared edge

Contract $bd$ and merge the two copies of the edge to $c$.
There is no other common neighbor by square exclusion.
The merged vertex has degree $\deg_H(d)$, and $c$ retains
degree at least three. Hence the smaller simple graph has
total deficit at most two and contains a simple cycle of
length $p\in P$ by minimality.

It must use the merged vertex. If one neighbor on that
cycle is $c$, choose the appropriate one of $b,d$ to keep
the original cycle length, a contradiction. Otherwise
one neighbor on the cycle must be port 1 and the other
the sole possible neighbor of $d$ outside $\{b,c\}$.
Consequently restoring the edge $bd$ gives a simple
cycle of length $p+1$ using the link at 1. Its passage
in $B$ must have exactly four vertices: any larger count
could be reduced by one on the same pair, giving $p$.
Its exterior path has length $p-4$ and starts from $b$
towards $d$. This cannot be a four-edge witness, since
all those witnesses start with $bc$. Thus $p\ge16$.

If one of the two pairs lacked a four-edge path at the
outset, the existing simultaneous exterior test already
gives a witness there with $p\ge16$. This completes the
proof.

## Further simultaneous alternatives

In the same minimum the following additional statements hold.

* At least one of $AD$ of length $p$, $bA$ of length $p-1$,
  or $bD$ of length $p-1$ occurs with $p\in P$, $p\ge16$.
  Indeed identify $A,D$ in $E$ and add one edge from the
  merged vertex to $b$. This is simple by (1). The merged
  vertex has degree at least three since each of $A,D$
  had degree at least one in $E$. All other vertices have
  their old degrees in $H$, so minimality applies. The
  forced cycle either uses the added edge and opens to
  one of the two stated $p-1$ paths, or uses two different
  sides of the identification, giving the $p$ path.
  Any remaining case already gives a cycle of length $p$
  in $E$. The bound $p\ge16$ follows from (1).
* For either $T\in\{A,D\}$, with $T'$ denoting the other
  vertex, there must be a path from $T$ to one of $b,T'$
  of length $p-1$, or a path from $b$ to $T'$ **avoiding
  $T$** of length $p-2$, with $p\in P$. Add both edges
  from $T$ to $b,T'$ in $E$. Every deficit lost by removing
  the shore is repaired. The cycle forced by minimality
  uses one or both of the two new edges, giving exactly
  these alternatives.

Thus if all the $p-4$ witnesses are short, at least one
of the last two tests must use $p\ge16$. Indeed at $p=8$
they would need both six-edge paths, and $p=4$ is excluded
by (1). These statements still permit the long-witness
alternative.

## A local control

The short paths alone are consistent. Take the exterior
on nine vertices $b,c,d,u,U,A,v,V,D$ with triangles $bcd,cuv$
and the four extra edges $uU,UA,vV,VD$. Join $b,A,D$ to the
three indicated ports of $B$. All $b$–$A$ and $b$–$D$ paths
have lengths four through six, and all $A$–$D$ paths lengths
five or six. A crossing cycle therefore has length nine
through fifteen. The internal cycles are triangles or
cycles of lengths five through seven. This graph avoids
all dyadic cycles. Its five vertices $d,U,A,V,D$ have
degree two. Thus it does not refute the conjecture and
the minimum-graph contraction step is essential here.
The [checker](check.py) extends paths by every unused neighbor
and tests the closing edge at every order from three on, with
the least vertex first. It also checks the five degree exceptions
and all three exterior path spectra. See [the output](counts.txt).

## Sharp limit of a local replacement

One can also prove a rigidity statement **without any minimality
assumption**. A replacement may use many edges at any of its three
outside ends. Take a simple graph $R$ on three distinct boundary
vertices $t_1,t_2,t_3$ and a set of internal vertices. Require
each boundary vertex to have a neighbor and every internal vertex
to have degree at least three. Suppose $R$ has no cycle of length
four or eight. Require that any path between two boundary vertices
whose other vertices are internal uses at least four internal
vertices on pairs $12,13$ and at least three on pair $23$.

**Rigidity.** There are at least eight internal vertices. At equality
the graph is precisely $B$ with its three linking edges, up to
isomorphism respecting the boundary labels. In particular no strictly
smaller substitution can keep all three old lower bounds even if the
upper bounds are dropped.

There is no edge between boundary vertices. Choose internal neighbors
$x,y,z$ of $t_1,t_2,t_3$ respectively. They are distinct, each touches
just one boundary vertex, and no two are adjacent. Each therefore has
at least two internal neighbors besides these chosen vertices. The
internal neighbors of $x$ are disjoint from those of both $y,z$,
since a common neighbor would give a passage with three internal
vertices. Also $y,z$ have at most one common neighbor by square
exclusion. This gives the lower bound $3+2+2+2-1=8$.

At equality the internal neighbor sets of $x,y,z$ are respectively
$$
                     \{a,b\},\quad\{c,d\},\quad\{c,e\}.
$$
The same counting argument works after any change of the three
representatives. A second neighbor of $t_1$ must be $a$ or $b$,
since $c,d,e$ each touch $y$ or $z$. Say it is $a$. Its two internal
neighbors must then be $x,b$, since as a representative for $t_1$
it cannot meet the other two neighbor sets. This gives the square
$t_1 x b a t_1$. Thus $t_1$ has only one neighbor.

A second neighbor of $t_2$ could only be $d$. The sites $a,b$
are adjacent to $x$, and $c,e$ to $z$. Similarly the only possible
second neighbor of $t_3$ is $e$. Suppose by symmetry that $t_2d$
is present. As a representative for $t_2$, the internal neighbors
of $d$ include $y$ and exactly one of $c,e$ by the equality count.
The edge $dc$ would give a square through $t_2,y,c,d$, so $de$
is present and $d$ has no other neighbors.

Now each of $a,b$ needs at least two neighbors besides $x$, all
among $a,b,c,e$. No vertex can be adjacent to both $a,b$ except
$x$ by square exclusion. It follows that $ab$ is present, and
after relabeling we have $ac,be$. But
$$
                     t_2\, y\, c\, a\, x\, b\, e\, d\, t_2
$$
is an eight-cycle. This excludes all extra boundary edges.

It remains to determine the graph on $a,b,c,d,e$. The edge $ab$
is compulsory, since otherwise $a,b$ would need four distinct
neighbors among $c,d,e$. Each of $d,e$ needs two neighbors besides
its representative, and can have at most one among $a,b$. If $de$
is absent, both $dc,ec$ are present and $d,e$ each meet one of
$a,b$. They cannot meet the same one since they already share $c$.
If they meet different ones, say $ad,be$ are present, then
$$
                      x\, a\, d\, y\, c\, z\, e\, b\, x
$$
is an eight-cycle. Thus $de$ is present. Now $dc,ec$ are both
impossible by the squares $dczed$ and $ecyde$ respectively.
Each of $c,d,e$ must therefore meet exactly one of $a,b$. The
displayed eight-cycle again forces $d,e$ to meet the same one,
say $a$. Finally $c$ meets $b$ since $b$ still needs a third neighbor.
This is $B$ in the order $x,y,z,a,b,c,d,e$.

The rigidity statement leaves open replacements using shorter
passages on pairs where the exterior actually allows them, as
well as operations that also modify the exterior.
