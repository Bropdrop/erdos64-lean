# What rotations of a longest path must spend

Suppose a nonempty finite dyadic-free simple graph with
$D=\sum_v(3-\deg v)_+\le2$ exists. Choose one of minimum order,
then minimum size. Call it $G$. An ordinary counterexample would
give this hypothesis. By the [two-terminal reduction](../../boundary007/rooted/README.md)
there are exactly two degree-two vertices $x,y$ and every other
degree is at least three. We use the
[incidence theorem with two deficits](../parity/TWO_DEFICITS.md).
Order minimality is across **all** nonempty graphs of deficit at
most two. No such assumption on the smaller graph arising in a
selection is lost in passing to a bipartite subgraph of $G$.

Start with **any** longest simple path beginning at $x$. Allow every
Pósa rotation fixing $x$, including the rotation using a chord to
$x$ itself. For a path $v_0=x,\ldots,v_n=e$, choose any neighbor
$p=v_i$ of $e$ other than its predecessor, and replace the path by
$$
 v_0,\ldots,v_i,e,v_{n-1},\ldots,v_{i+1}.
$$
This exchanges the edge $p v_{i+1}$ for $pe$. Both endpoints are
distinct from $p$, all vertices before the rotation are visited
once, and the new edge is present. It is an involution when we
retain the pivot $p$. Every end of a resulting path has all its
neighbors on that path by maximal length. Call the resulting
family of paths the states, and let $E$ be the set of their last
vertices. Rotation at $x$ may change the first edge.

## The obstruction

An edge used by every state is *fixed*. An edge used by some states
and omitted by others is *variable*. Let

* $F$ count incidences of fixed edges at vertices of $E$, counting
  twice if both ends are in $E$,
* $R$ count **used** variable edges internal to $E$ in a state.

The count $R$ is independent of the state. Our conclusions are as
follows.

1. $|E|\ge3$. If $R=0$, then $F\ge3$ except possibly when
   $|E|\in\{3,4\}$ and $y\in E$. In those exceptional cases
   $F\ge2$. For $F=2$, the variable edges from $E$ to the outside
   form a six-cycle or three internally disjoint paths of length
   three between two vertices.
2. If $R>0$, then $R\ge2$. Each nontrivial component of the
   variable edges inside $E$ consumes at least two used edges. If
   $R=2$, there is just one such component and it is a triangle or
   a three-edge path.
3. There is an exact inequality charging the other contacts. For
   $|E|\ge5$ we have
   $$
                       F+2R\ge3+Y,                             \tag{1}
   $$
   where $Y\ge0$ below measures extra usable incidences at
   outside vertices. This applies even if $E$ is not independent
   and even if $G$ has vertices of arbitrarily high degree.
   The inequality holds also when two members of $E$ have no
   common neighbor outside $E$.

For example if no variable edge is internal to $E$ and every
endpoint can change its incident path edge, a dyadic cycle is
forced. In the other direction, the last edge being fixed in all
states **ending at a given vertex** need not make it fixed in the
whole family. The count above charges only the latter.

## The exact contact calculation

Every variable edge is toggled by some rotation, so has one
endpoint in $E$ and its other endpoint a pivot, possibly also in
$E$. Every edge incident to $E$ is fixed or variable. Indeed an
edge absent when its endpoint is last is immediately available
for rotation. Each member of $E$ is incident to at most one fixed
edge. Every rotation either exchanges two variable edges internal
to $E$ or exchanges two variable edges from $E$ to its complement,
according as its pivot belongs to $E$ or not. This proves
constancy of $R$.

For each $p\notin E$ let $b_p$ count variable edges incident to
$p$, and $a_p$ count how many of these are used. An exchange
preserves $a_p$. If $b_p>0$ then
$$
                 1\le a_p\le 2,\qquad b_p\ge a_p+1.
$$
The first bounds follow from actual use and the path degree.
Equality $b_p=a_p$ would contradict variability. In particular
an outside pivot is joined to at least two members of $E$. This
also holds if $p=x$, where $a_p=1$ when $b_p>0$.

Write $c_p=|N_G(p)\cap E|$, let $V$ be the set of outside vertices
with $c_p>0$, and set
$$
             Y=\sum_{p\in V}(\min(3,c_p)-1-a_p).
$$
Each term is nonnegative. For $a_p=2$ it is zero. For $a_p=1$
it is one exactly when $c_p\ge3$. A vertex with no variable edge
contributes one or two when it touches two or at least three
members of $E$, respectively.

Counting the incidences in one state at the vertices of $E$ gives
$$
                 2|E|-1=F+2R+\sum_{p\in V} a_p.
$$
Take $E$ as columns and $V$ as rows, independently retaining
$\min(3,c_p)$ incidences at each row. With $m$ retained incidences,
$$
             2|E|+|V|-m = 1+F+2R-Y.                            \tag{2}
$$
This is an equality for every choice of the retained incidences.

In general for a set of columns $U$ and disjoint rows $V'$
containing at most three retained incidences each, put
$\lambda=2|U|+|V'|-m$. The
[orientation tests](../parity/TWO_DEFICITS.md#the-orientation-test)
give $\lambda\ge3$ for $|U|\ge2$. Indeed the contrary would
give a square or a double subdivision of a nonempty graph of
deficit at most two. That graph is strictly smaller since it
has an edge needing a distinct middle vertex, so a dyadic cycle
is forced there. The expansion uses different middle vertices
outside the branch set, hence is a simple dyadic cycle in $G$.
The same test gives $\lambda\ge4$ if two columns have no common
retained row. With five or more columns such a pair must exist
by the [pair-design argument](../parity/TWO_DEFICITS.md#the-exception-to-finding-two-separated-columns)
and the exclusion of four- and eight-cycles.

There are at least three columns here. At any last vertex $e$
the $\deg_G(e)-1$ choices of pivot have distinct successor
vertices in the path, all in $E\setminus\{e\}$. There is at
least one choice even at $y$. Hence there are at least two
endpoints and at least one of them is not $y$. That one has at
least two choices. Applying the bounds for $\lambda$ in (2)
now proves (1), and always gives $F+2R\ge 2+Y$.

## The small exception when no variable edge is internal

Suppose $R=0$ and $F=2$. Then $Y=0$, $\lambda=3$ and every
pair of columns has a common row for every choice of retained
incidences. No row can have $c_p>3$, since one member of a pair
could then be omitted at it and the pair has no other common row by
square exclusion. Ignore singleton rows, which cannot be variable.
The other rows form a pair design on three or four columns. Each
variable edge from a column goes to such a row.

For three columns the single triple is impossible. A nonterminal
endpoint needs two distinct outside pivots. Thus the rows are
three pairs, forming a six-cycle. Each nonterminal column has
at most two variable edges so must have a fixed edge. With
$F=2$ there must be exactly two nonterminal columns and the
third is $y$. Both nonterminal columns have both variable edges,
covering all three rows. Each of these rows has two variable
edges, as was proved for every outside pivot.

For four columns there is just one triple and three pairs
joining the fourth column to it. Two triples would share a pair,
and no triple would give an eight-cycle. Each of the three
columns on the triple has at most two variable edges. Again two
of these columns must be nonterminals with a fixed edge each
and both their other edges variable. Thus the remaining member
of the triple is $y$ and the fourth column, a nonterminal,
has no fixed edge. It uses all three pairs as variable contacts.
Both contacts at $y$ are variable. The resulting graph consists
of three length-three paths between the row of the triple and
the fourth column.

## Internal variable edges cannot be isolated

Consider a connected component $J$ with an edge in the graph
of variable edges internal to $E$. The count $r_J$ of its used
edges is unchanged by every rotation. Indeed any exchange
altering $J$ replaces an edge by another at the same pivot
inside $J$. For any $e\in J$, take a state ending at $e$.
Each unused edge $ep$ of $J$ gives a rotation at $p$, deleting
a used variable edge $pz$ of $J$ where $z$ is the successor
of $p$. Those deleted edges are different for different pivots,
since they point forward along the same path. None meets $e$,
since $p$ is not the predecessor of $e$. Adding any used edge
of $J$ at $e$ gives
$$
                         r_J\ge \deg_J(e).
$$
Some vertex of $J$ has degree at least two, since a rotation
toggling an edge of $J$ changes two distinct edges of $J$.

Suppose $r_J=2$. Thus $J$ is a path or a cycle. A leaf cannot be
a pivot for a rotation at an internal variable edge, since two
edges of $J$ would be exchanged there. A path has at least three
edges because some edge must be unused. In the order
$v_0,v_1,v_2,v_3,\ldots$ take a state ending at $v_1$.
The edge $v_0 v_1$ must be used, since $v_0$ cannot be the
pivot. The other incident edge $v_1v_2$ is then unused, and
rotation at $v_2$ deletes $v_2v_3$. The resulting state ends
at $v_3$ with both used edges $v_0v_1,v_1v_2$. If a vertex
$v_4$ existed, the pivot $v_4$ would need another used edge
there. This proves the path assertion.

A cycle cannot have length four. Suppose it has length at least
five and order some consecutive vertices as $p,e,q,r,s$. Take
a state ending at $e$. If it uses an incident edge in $J$,
orient the cycle so this edge is $pe$. Rotating at $q$ deletes
$qr$ and leaves $pe,eq$ used. The new end $r$ could rotate at
$s$, impossible because neither used edge meets $s$.

Otherwise both $ep$ and $eq$ are unused. Let $w$ be the other
neighbor of $p$ on $J$. The two used edges must be directed
$p\to w$ and $q\to r$ in the state. Orient the cycle so
$p$ comes before $q$ in the state. Rotating at $q$ gives end
$r$ with edges $eq$ and $pw$ used. The direction $p\to w$
is unchanged, since both $p,w$ were before $q$. The unused
edge $rs$ now requires a successor edge at $s$. But $s$ is
neither $e,q$ nor $p$, and even if $s=w$, it is the **head**
of the other used edge. This is impossible, leaving only the
triangle.

## A logarithmic price for all the endpoints simultaneously

There is a stronger form of (1) using the
[packing estimate](../parity/PACKING.md#higher-degrees). It can
be used with arbitrary degrees. Write
$$
     u=|E|,\quad v=|V|,\quad
     \lambda=1+F+2R-Y=2u+v-m .
$$
After retaining $\min(3,c_p)$ incidences at each outside row as
before, let $d_e$ be the **retained** degree of a column $e\in E$.
Define
$$
   L=\sum_{e\in E}
        \max\{0,\lceil\log_2(d_e+1)\rceil-2\}.
$$
Then for **every** such trimming,
$$
                 2^{\lambda+L}\ge 1+u+\lambda .                  \tag{3}
$$
In particular if the last vertices all have degree at most three,
then $L=0$ regardless of the pivot degrees. We get
$$
                     F+2R\ge Y-1+\log_2(u+4)
$$
since $\lambda\ge3$. Thus with no internal variable edge, a
bounded number of fixed endpoint incidences cannot support an
unbounded set of endpoints. For instance $F=3$ and $R=0$ imply
$u\le11$ when the ends are subcubic.

To prove (3), let $z_i$ count columns of degree $i$ after the
trimming, for $i=0,1,2$. If $v=0$, then $\lambda=2u$ and
$4^u\ge1+3u$ as claimed. Otherwise discard isolated columns
and use the higher-degree orientation bound (3) of
[the packing argument](../parity/PACKING.md#higher-degrees).
There is no square or doubled graph of deficit at most two by
minimality, as above. The column cost in that inequality is
$2u-2z_0-z_1+L$. Each retained row of degree $d\in\{1,2,3\}$
saves $d-1$ bits, hence the rows save $m-v$ in total. Keeping
only degree-two columns for the extra classes gives
$$
              1+v+z_2\le 2^{\lambda-2z_0-z_1+L}.
$$
On the other hand the retained incidence count satisfies
$$
              2u+v-\lambda=m\ge 3u-3z_0-2z_1-z_2.
$$
Therefore $1+v+z_2\ge1+u+\lambda-3z_0-2z_1$. Multiplication
by $2^{2z_0+z_1}$ increases $1+v+z_2$ by at least
$2(2z_0+z_1)$ since $v\ge1$. This proves (3).

The same proof of (3) works for arbitrary sets of columns in
the minimum, using the corresponding outside rows and the
definition $\lambda=2u+v-m$. Only the identity (2) requires
an actual rotation family.

## Improving the first logarithmic step by finite geometry

**Claim.** In the same minimum suppose a bipartite subgraph has
$u$ columns, $v$ rows, $m$ edges, no isolated rows, and maximum
degree at most three. If $\lambda=2u+v-m=4$, then $u\le7$.
This also applies to the crossing graph after trimming when all
endpoints have degree at most three. In particular if $R=0$ and
$F=3$ then $|E|\le7$ for subcubic endpoints. For this last
implication, $\lambda\le4$ and $\lambda\le3$ already gives
$|E|\le4$ by (3) and $\lambda\ge3$.

Here is the proof. We have $u\le11$ by (3). Suppose $u\ge6$.
Since $m=2u+v-4\le3v$ we get $v\ge u-2\ge4$. From the proof
of (3),
$$
           5\le1+v+z_2\le2^{4-2z_0-z_1}.
$$
Thus $z_0=0$ and $z_1\le1$. If $z_1=1$ then the degree sum gives
$1+v+z_2=1+u+4-2\ge9$, exceeding eight. Hence all columns have
degree two or three, and $v+z_2=u+4$.

Attach one **private row** to every degree-two column. Each
column now has three neighbors and the number of rows is $u+4$.
The enlarged incidence graph still has no eight-cycle since the
new rows are leaves. Its columns as binary incidence vectors
are independent and every nonempty sum has weight at least
three. Indeed a sum of weight at most two would choose a
nonempty set of original columns with the number of selected
degree-two columns plus the number of odd original rows at most
two. Dropping one incidence at each odd row never empties a
column. The used rows would each join two columns, giving a
forbidden double subdivision exactly as in the
[packing proof](../parity/PACKING.md#cubic-columns-and-a-hamming-bound).

The quotient by the column span has dimension four. The classes
of the $u+4$ row unit vectors are nonzero and distinct. The three
row labels at each column sum to zero, so they are a line
$\{a,b,a+b\}$ in binary projective three-space. The columns
are different lines by square exclusion. Each point occurs on at
most three chosen lines. No four different chosen lines in cyclic
order have distinct nonempty intersection points between successive
lines because such points would give an eight-cycle.

### Coverage of the line check

Run `python3 research/boundary012/bridges/lines.py`. Label nonzero
vectors by $1,\ldots,15$, with XOR as addition. The list of 35
lines takes $a<b<a+b$ in the integer ordering of these labels,
giving each unordered triple once. Since $u\ge6$, some two lines
meet by $3u>15$. They can be relabeled as $\{1,2,3\}$ and
$\{1,4,5\}$. Indeed the common point and one other point from
each are independent and hence extend to a basis. This is the
only symmetry reduction.

The checker starts with these two lines and adds the others in
increasing list order. It rejects a fourth occurrence of a point
or an eight-cycle completed by the new line. For the latter it
tries every unordered pair of earlier lines adjacent to the new
one in cyclic order, then every third earlier line as the opposite
line. The four meet labels must be different and nonzero. Both
rejections persist under extension. Every size $6\le u\le11$ is
checked for exactly $u+4$ points in the union. Requiring only these
necessary conditions suffices for an upper bound.

| Lines | Points occurring once | Sets with the two prescribed lines |
|---:|---:|---:|
| 6 | 3 | 96 |
| 6 | 4 | 320 |
| 7 | 4 | 104 |
| 8 through 11 | any | 0 |

This proves the claim. These are counts of sets of lines, not
a graph census.

### A consequence for arbitrary subcubic bipartite subgraphs

In the two-deficit minimum **every subcubic bipartite subgraph
of order at least sixteen has deficit at least ten**. To see
this, let its smaller and larger parts have orders $u\le v$,
respectively, and take the smaller as columns. Here
$$
  D=3(u+v)-2m,\qquad 2\lambda=D-(v-u),\qquad 3(v-u)\le D.
$$
If $D\le9$ then $v-u\le3$, so $u\ge7$, and $\lambda\le4$.
Deleting isolated rows only decreases $\lambda$. For the remaining
graph, $u\ge7$ forces $\lambda\ge4$ by the orientation tests.
Thus there were no isolated rows, $\lambda=4$ and $v-u\le1$.
By the claim $u\le7$, forcing $u+v\le15$, a contradiction.
The same argument for $D\le8$ excludes order at least fifteen,
since $v=u$ is then required. In particular if the minimum itself
is subcubic and of order at least fifteen, deleting three edges
cannot make it bipartite.

## Remaining issue

The count allows three or more fixed incidences, and it allows
larger components of internal variable edges. Neither alternative
guarantees the needed length. A rotation with pivot $p=v_i$ closes
a simple cycle of length $n-i+1$. Thus the positions at distances
$2^k-1$ from the last vertex remain forbidden for **every** state.
The count and the position restriction have to be imposed on one
rotation family.
