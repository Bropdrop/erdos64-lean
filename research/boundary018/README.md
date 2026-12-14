# A direct return at every optimized block and a simultaneous contact test

See also the [stronger three-length test and its control](TRIPLES.md).

These are written consequences of [order minimality](../../docs/TERMINAL_SELECTION.md)
and the [return lemma](../boundary017/RETURNS.md). The final
control has an independent finite check. These arguments have
not been formalized in Lean. Work in a finite
nonempty simple graph $G$ of least order having no dyadic cycle
and total deficit $D=\sum_v(3-\deg_G v)_+\le1$. A dyadic cycle
is simple, of length a power of two at least four. There is no
maximum degree bound.

## 1. A direct edge which stays on a ring

**Theorem.** Take any shortest cycle $C$ of $G$. Alternatively
take **any one block** in a packing of the maximum number of
cycles of length below a cutoff, minimizing total length among
ties. The cutoff may be infinite. There is a cycle $F$ disjoint
from $C$ with an edge $xy$ from $x\in C$ to $y\in F$. Moreover
there is a path between $C$ and $F$, internally outside them,
that avoids both $x$ and $y$.

Consequently, if the return length is $r$ and the two pairs of
arc lengths are $a,a'$ and $b,b'$, **all four** lengths
$$
                 1+r+u+v,\quad
       u\in\{a,a'\},\qquad v\in\{b,b'\}
$$
are attained by simple cycles. This fixes the initial edge in
every lift. The second block and the return may depend on $C$.
They need not fit together with those obtained for other blocks.

**Proof.** For a packing block, a direct edge to another block
already suffices, by the [length-one return](../boundary017/RETURNS.md).
Otherwise $C$ is chordless and each exterior vertex touches
$C$ at most once. Indeed two contacts at a vertex outside the
packing would give a shorter replacement at cycle length $g\ge5$,
since $2+\lfloor g/2\rfloor<g$. At $g=3$ they make a square
using the longer arc. The same argument works for a shortest
cycle. Chords give shorter replacements directly.

Write $H=G-V(C)$, and call vertices of $H$ adjacent to $C$
contacts. It is nonempty by degrees. Each vertex has degree at
least two in $H$, except possibly one of degree at least one.
Consider **any component** $Y$ of $H$. Delete its bridges and
contract the resulting connected parts to form a tree. Each
nonsingleton part has every vertex on a cycle in that part,
since each remaining edge lies on a cycle. If the tree has
only one node, the part cannot be a singleton by degrees.
It contains at least two contacts. Indeed $G$ is connected
without a cut vertex, so $Y$ touches at least two distinct
vertices of $C$ and no contact accounts for two.

Otherwise choose a leaf part avoiding the possible ambient
degree-two vertex. This is possible because there are at least
two leaves. Such a part cannot be a singleton by the degree
bound in $H$. It must contain a contact, since without one
only its one bridge leaves it in $G$. Its induced graph would
then have deficit at most one at smaller order. This gives a
contact on a cycle in $Y$, and two such contacts in different
leaf parts if $Y$ avoids the exception. The contact edge gives
$xy$, and the length-one return lemma gives the required second
path. The four cycles use disjoint connecting paths and disjoint
blocks, proving simplicity.

In particular if one chooses the minimum-total-length maximum
packing below the fixed cutoff of the [local bound](../boundary015/LOCAL.md),
there are linearly many choices of the first block. One can
choose a direct edge per block with distinct first vertices.
This statement alone does not guarantee disjoint second cycles.

## 2. All partitions of the contacts of a component

Now take **any** chordless cycle $C$ such that every vertex off
$C$ touches it at most once. This includes every shortest cycle.
Take a component $Y$ of $H$ and denote its contacts by $N$.
Use $d$ for the total deficit at vertices of $Y$ in the ambient
graph. For a simple path $Q$ in $Y$ between distinct contacts
define its extended length
$$
                           e(Q)=|E(Q)|+2.
$$
This adds the two contact edges. If their ends on $C$ coincide,
the extension is a simple cycle. Otherwise it is a simple path.
In particular an extension of dyadic length must have **distinct**
ends on $C$. For every such path with distinct ends, adding either
arc length on $C$ to $e(Q)$ must avoid dyadic values.

**One new vertex.** Choose $A\subseteq N$, and let $f$ count
the omitted contacts having ambient degree at most three. If
$$
                      d+f+(3-|A|)_+\le1,
$$
then there is a $Q$ with ends in $A$ and dyadic extended length.
Keep $Y$ and join a fresh vertex precisely to $A$. The displayed
left hand side is its total deficit, since each omitted contact
loses one incidence. This is a smaller simple graph. A dyadic
cycle given by minimality must use the new vertex and opens to
$Q$. Thus in an ordinary component ($d=0$) with at least four
contacts one can avoid any specified contact **as an end**, even
when no bound on degrees is known.

**Two new vertices.** Partition $A$ into two nonempty classes
$A_0,A_1$. Choose $b\in\{0,1\}$ subject to
$$
                 d+f+\sum_{i=0}^1(3-b-|A_i|)_+\le1.
$$
For every such choice at least one of the following occurs.

1. A path within $Y$ between contacts of the same class has
   dyadic extended length.
2. Two **vertex-disjoint paths in $Y$**, each between opposite
   classes, have extended lengths summing to a dyadic value.
3. When $b=1$, a path between opposite classes has $e(Q)+1$
   dyadic.

Indeed connect a new vertex $z_i$ to each member of $A_i$ and
include $z_0z_1$ exactly when $b=1$. Again this is the exact
deficit. The graph has at most $|G|-|C|+2<|G|$ vertices.
A forced dyadic cycle uses one new vertex, both without the
joining edge, or both with that edge. Opening it gives the three
cases, respectively. In the second case the two paths are
disjoint including their contacts in $Y$. Their contact edges
can still end at the same vertex of $C$. There is no assumption
that an arbitrary split respects those original endpoints.

For instance if $|N|\ge6$, **every** split of the whole contact
set into classes of size at least three must pass test 1 or 2.
The same alternatives apply to a two-three split with $d=0$.
Thus a coloring which cuts every dyadic extension would still
need to cut both paths of some disjoint pair with dyadic total.
To contradict minimality it suffices to find one admissible
split avoiding all applicable alternatives simultaneously.

## 3. A triangle forces a path for each pair

Suppose $C$ is a triangle, $Y$ is ordinary and has exactly three
contacts, one per vertex of $C$. In particular this situation
holds at every triangle of a cubic minimum. In that case the
three outside neighbors are distinct by square exclusion, and
every component of the deletion needs at least two contacts,
so there can be only one component.

Choose any two contacts as $A_0$, take the third as $A_1$ and
use $b=1$. The deficit equals one. Case 2 needs four distinct
contacts. Case 3 would already give a dyadic cycle by using the
edge of the triangle between the original endpoints. Therefore
**each of the three contact pairs** has an extended path of
length $P$ a power of two at least four. For each pair the two
original triangle arcs give simple cycles of lengths $P+1$ and
$P+2$ using the very same exterior path. The power may depend on
the pair. The three paths have no guaranteed mutual disjointness.

## Remaining obstruction

A direct return establishes two compatible turns. It does not
force any of the four totals to hit a power of two. An exterior
path supplied by a replacement graph need not be a return for a
chosen pair of cycles. A next target is to force one admissible
split with none of the listed witnesses, or prove that covering
all admissible splits forces a dyadic total on the original
cycles. This has not been proved.

## A sharp obstruction to using just the three paths

In the triangle case, two paths for different pairs with the
same extended length $P$ cannot meet only at their shared
contact. Otherwise joining them there gives a simple path of
length $2(P-2)$, which with two contact edges and the two-edge
triangle arc makes a simple $2P$-cycle. More generally, orient
paths of extended lengths $P,Q$ from their shared contact. At
any intersection at distances $i,j$ from that start where the
two remaining suffixes meet only at the intersection, the two
actual totals
$$
                   P+Q-i-j-1,\qquad P+Q-i-j
$$
must both avoid powers of two. This follows by the same
concatenation, and requires the stated disjointness of suffixes.

Here is an infinite control family. Choose any three powers of
two $P,Q,R\ge4$. Mark three vertices of an outside cycle with
successive gaps $P-2,Q-2,R-2$. Join the three vertices of a
disjoint triangle to the three marks by a matching. All three
prescribed extensions now exist, with paths even internally
disjoint. The triangle and the marks have degree three. The
other vertices of the outside cycle have degree two.

**This graph is dyadic-free exactly when the three powers are
pairwise different.** The two original cycles have lengths 3
and $P+Q+R-6$, the latter at least six and congruent to two
modulo four. Any other simple cycle crosses the three-edge cut
exactly twice by parity. For a single gap with power $P$ the
two totals are $P+1,P+2$. For two consecutive gaps with powers
$P,Q$ they are $P+Q-1,P+Q$. Apply the formulas in cyclic order.
Only a sum of two equal powers can be dyadic. The direct edges,
their disjoint returns and all the contact-pair extensions can
therefore coexist with complete avoidance in this weakened
problem. The extra degree-two vertices prevent it from being
a counterexample to Erdős 64.

[The independent traversal](control.py) enumerates actual
simple cycles in the smallest distinct example $(4,8,16)$
and the repeated example $(4,4,8)$, with no length cutoff. Run

    python3 research/boundary018/control.py
