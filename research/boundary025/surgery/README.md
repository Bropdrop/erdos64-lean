# Repairing all three branches at once

Let $G$ be a cubic [one-deficit minimum](../../../docs/TERMINAL_SELECTION.md)
of girth **at least ten**. Thus $G$ is a finite simple cubic graph with
no dyadic cycle, and every smaller nonempty finite simple graph with
total positive degree deficit from three at most one has such a cycle.
The smaller graphs need not be cubic. All paths and cycles below are
simple. The letters $P,Q,R,T$ denote powers of two at least four.
Different witnesses may use different powers.

Choose **any vertex** $v$. Write $x,y,z$ for its neighbors. At each
of those three neighbors name the two remaining neighbors as follows.
$$
       x:\{a,a'\},\qquad y:\{b,b'\},\qquad z:\{c,c'\}.
$$
These are six distinct vertices by girth. Call them ports and the
three indicated pairs arms. A cross pair uses two different arms.

## The star alternative

At least one of the following occurs.

1. Some **one four-edge path centered at $v$**, say $a,x,v,y,b$,
   lies on both a $(P+1)$-cycle and a $(Q+2)$-cycle. We can
   require both cycles to avoid the unused neighbor $z$. Thus
   the choices of the exits at $x$ **and** $y$ are the same
   in the two witnesses. Here $P\ge16$ and $Q\ge8$. If the
   turn $x,v,y$ is missing from ten-cycles, $Q\ge16$.
2. A cycle of length $T-1$ through one or two of $x,y,z$ avoids
   $v$, with $T\ge16$. For two neighbors $T\ge32$.
3. Two or three **vertex-disjoint cycles** avoiding $v$, each
   through at least one of $x,y,z$, have lengths adding to $T$
   or $T-1$, with $T\ge32$. With three cycles the sum is $T$.
4. For some $w\in\{x,y,z\}$, there is a cycle with $vw$ as a
   chord, or two vertex-disjoint cycles joined by $vw$, of
   total length $R+1$ or $R+2$, with $R\ge32$.
5. Two ten-cycles meet in exactly one edge incident with $v$
   and its endpoints. This requires two turns at $v$ on ten-cycles.

The first conclusion goes beyond a common continuation at just
one end in the [edge repair](../../boundary024/surgery/README.md).
It need not be on a prescribed one of the three turns. In the
other cases we exhibit complete cycles with the indicated **total**
length and the stated contacts. In particular the fifth case
cannot occur at a vertex with two or more missing turns.

## Two long even witnesses in the absence of a clean contact

**At every vertex $v$ where conclusion 5 fails, at least two
distinct cycles through $v$ have lengths $Q+2$ with $Q\ge16$.**
This holds regardless of which other conclusions apply. In
particular it applies when the girth is greater than ten.

Indeed every turn in the graph is on some $(Q+2)$-cycle.
Delete its center and identify the endpoints. Girth ensures
simplicity and the only degree deficit is at the third neighbor.
The forced dyadic cycle must use both representatives of the
merged vertex, since otherwise it lifts unchanged. Restoring
the turn gives the claimed simple cycle.

Read the four-edge segment centered at $v$ on each such cycle
through $v$ as a cross pair. Here we allow the unused neighbor
of $v$ anywhere else on the cycle. All three choices of two
arms must appear, by applying the preceding argument at $v$.
Moreover all **six ports** must appear. For example the turn
$a,x,v$ requires a cycle through $v$ with port $a$.

Consider just those cross pairs coming from ten-cycles. Any two
must intersect. Otherwise the ten-cycles use the same two arms or
they have just one arm in common. In the first case delete their
common two-edge turn at $v$, in the second their common edge
there. The two complementary paths differ on both first and last
edges in either case. An interior meeting would split the paths
into two pairs of distinct paths with common ends. Each pair
contains a cycle in its union, requiring total length at least
twenty by girth. Hence the complementary paths are internally
disjoint. This gives a 16-cycle in the first case and conclusion
5 in the second.

A pairwise intersecting family of pairs is contained in a star
or a triangle. Indeed if $ij,ik$ occur, the only possible pair
avoiding $i$ is $jk$, after which all pairs lie on those three
vertices. The empty and singleton cases fit a star. A triangle
leaves three ports unused, and each further cycle can use only
two. For a star centered at $a$, the mate $a'$ is unused and no
pair between the arms at $y$ and $z$ appears. These two demands
require different further cycles. All further witnesses in either
argument have $Q\ge16$ by girth and the exclusion of length ten
for the indicated demands.

## The six-port choice

Delete $v,x,y,z$ to obtain $H$. Only the ports drop to degree two.
Inside $H$ the minimum length of a path between two ports is at
least eight within an arm and at least six across arms, by closing
the path through the deleted tree.

Call a cross pair **blue** if $H$ supplies a path of length $Q-2$
between them and **red** if it supplies a path of length $P-3$.
Closing through the deleted tree gives the two types $Q+2$ and
$P+1$ in conclusion 1. Conversely a witness of that conclusion
avoiding the unused neighbor opens to the corresponding path in $H$.
Thus a doubly colored pair proves conclusion 1.

A repair attaches disjoint groups of ports to fresh vertices called
hubs, by an edge from each port to its assigned hub. A port belongs
to at most one group. Use one of the following templates.

| Template | Group sizes in order | Edges among hubs | Ports omitted |
| --- | --- | --- | ---: |
| I | $3,3$ | none | 0 |
| II | $3,1,2$ | second to third | 0 |
| III | $2,2,2$ | second to third | 0 |
| IV | $2,1,2$ | first to second to third | 1 |

In IV forbid the two ports of any arm from lying in opposite end
groups. Call a choice successful when no blue cross pair is placed
together and no red cross pair is placed at adjacent hubs.

**Lemma.** If no pair has both colors then there is a successful
choice.

**Proof.** Assign either color arbitrarily to every uncolored cross
pair. A success for the enlarged lists suffices. Within one arm
there is still no color.

Suppose first that some port together with the two ports of
another arm forms a triple containing no blue pair. Use that
triple as the first group. Among the remaining three ports,
two form an arm and the third is in a different arm. If there
is no blue pair, use I. Otherwise choose a port of the remaining
intact arm with a blue pair to the singleton. Use this chosen
port as the one-element group in II. If the other port of that
arm also has a blue pair to the singleton, use the singleton
as the one-element group instead. In both cases the two-element
group has no blue pair and the adjacent groups have no red pair.

Otherwise every port has a blue neighbor in both other arms.
In the red graph on the ports, every vertex therefore has at
most one neighbor in each other arm. If a port has no red
neighbor, use it as the middle group in IV, omit its mate
from the same arm, and take the intact arms as the two end
groups. If all ports have red degree two, each two arms are
joined by a red matching of size two. Isolate one intact arm
as the first group in III and use the red matching of the
other two arms as the other groups.

It remains to consider a port of red degree one, say $a$, whose
sole red neighbor is $b$. If $a'b'$ is red, put $a$ in the
middle of IV, omit $b$, and take $a',b'$ and $c,c'$ as the
end groups. Otherwise $a'$ and $b'$ must each have a red
neighbor in the third arm, as there are no isolated ports.
There are two cases.

* Both have red neighbor $c$. Then $c'$ must have red neighbor
  $b$. Isolate $a,a'$ in III and use $b,c'$ and $b',c$ as the
  other groups.
* The red pairs are $a'c,b'c'$, after relabeling. The only
  possible further red pair besides these two and $ab$ is
  $bc$. If present, isolate $a,a'$ in III and use $b,c$ and
  $b',c'$ as the other groups. If absent, isolate $a,b$ instead
  and use $a',c$ and $b',c'$.

Each listed placement satisfies both restrictions. This proves
the lemma.

## What the forced cycle supplies

A template adds at most three vertices in place of the four
deleted. It gives a smaller nonempty simple graph with deficit
at most one. In II and III just one hub has degree two, in IV
only the omitted port has degree two, and I has no deficit.
Choose a dyadic cycle of length $R$ by minimality.

The cycle uses at least one hub since $H$ has no dyadic cycle.
Its maximal segments through the hubs connect distinct ports.
There are $k$ such segments for some $1\le k\le3$. Each has length
one more than its number of hubs. Cutting them out leaves $k$
vertex-disjoint paths in $H$ with $2k$ distinct ends. Indeed
each port has just one new edge, and the original cycle is simple.
No zero-length path can occur. Write $j$ for the total length of
the removed segments. The exterior paths have total length $R-j$.

### One segment

A two-edge segment within one arm transfers at exactly the same
length through its original neighbor of $v$. Across arms it would
give a blue pair placed together. A three-edge segment across arms
would give a red pair placed at adjacent hubs. A four-edge segment
is possible only in IV and transfers across arms via $v$ at exactly
the same length. The transfers preserve simplicity since $H$ omits
the original tree. The sole remaining option is a three-edge
segment within one arm. Restoring that arm by its two original
edges gives conclusion 2 with $T=R$.

### Two segments

Now $j=4$ or $5$ since at most three hubs occur. If the four
ends occupy **two arms**, join the two ports of each arm through
their original neighbor of $v$. This adds four edges. If the
result is connected it is a cycle of length $R+4-j$. The case
$j=4$ is forbidden, and $j=5$ gives conclusion 2. If disconnected
it consists of two vertex-disjoint cycles of total length $R$ or
$R-1$, giving conclusion 3. In this last case $R\ge32$ by girth.
For $j=5$ we have $R\ge17$ since both exterior paths have length
at least six, so again $R\ge32$.

If the ends occupy **three arms**, one arm occurs twice. Let $w$
be its neighbor of $v$. Restore this arm through $w$, and connect
the other two ends by the four-edge route through $v$. These
routes are mutually disjoint and avoid $H$ internally. This adds
six edges and gives a cycle chorded by $vw$ or two disjoint cycles
joined by $vw$. The total length is $R+6-j$. Thus we have
conclusion 4 unless $R=16$ and $j=4$. In that exceptional case
both exterior paths have length six. Each pairs different arms.
They must use different ports of the doubled arm, one per path.
Closing each separately through the deleted tree gives ten-cycles
meeting exactly in $vw$ and its endpoints, proving conclusion 5.

### Three segments

All six ports occur, and $j=6$. Restore all three arms through
their respective neighbors of $v$. The result is a union of
vertex-disjoint simple cycles of total length $R$. There must be
at least two since a single one would be dyadic. Each uses at
least one restored arm. This is conclusion 3.

All the reconnections above give simple cycles because the
exterior paths are disjoint, their endpoints are distinct, and
the restored paths have no shared vertices or interior vertices
in $H$. The exceptional pair in conclusion 5 was instead obtained
by separate closures, sharing just the specified edge.

## When there is only one common pair

There is a further computer-assisted conclusion. Suppose conclusions
2 through 5 fail and **exactly one** cross pair has both colors,
say $ab$. Then the following demands all hold.

* $a'b'$ and **all four** of $ac,ac',bc,bc'$ are blue only.
  In particular both choices of exit at $z$ work for the $Q+2$
  witnesses with fixed entrance $a$ or $b$, while neither works
  at those same entrances for $P+1$.
* Among $a'c,a'c',b'c,b'c'$, every row and column of the
  $\{a',b'\}\times\{c,c'\}$ table has a red pair.

**Consequences.** Every three-edge path with middle edge incident
with $v$ lies on some cycle of one of the two types $P+1,Q+2$.
At least ten of these twelve paths lie on a cycle of the second
type. Indeed on $vx$ the blue cells realize both continuations
towards $y$ and the one via $a$ towards $z$, while the other
towards $z$ occurs in red. Likewise on $vy$. On $vz$ all four
occur in blue.

There are at least **three distinct cycles of length $Q+2\ge18$
through $v$**, even without assuming any particular missing turn
at $v$. Group the six compulsory blue pairs as
$$
                  (ab,a'b'),\quad (ac,bc'),\quad (ac',bc).
$$
For each group, if both witnesses had length ten, remove the
shared central path. Its length is two in the first group,
and one in each of the others. The two complementary paths
differ on their first and last edges. They have disjoint interiors.
Otherwise splitting them at an interior meeting gives two pairs
of different paths with common ends. Each pair contains a cycle,
so the total length would be at least twenty. In the first group
the complementary paths now give a 16-cycle. In the others the
two ten-cycles meet in just $vz$ and its endpoints, giving the
excluded conclusion 5. Thus each group requires at least one
long witness. The three cycles are distinct since a cycle through
$v$ determines a unique four-edge path centered there. There are
also at least three distinct $(P+1)$-cycles through $v$ of length
at least 17, one through each turn, from the red cells.

### Checking the unique-pair restrictions

Here is an exhaustive check of the color constraints. There are
twelve cross pairs. Keep $ab$ double and assign one color to
each of the other eleven, choosing either color for an uncolored
pair. A successful template for any such completion would be
successful for the original colors. The cycle proof would then
give one of conclusions 2 through 5. Thus **every** completion
must forbid all four templates.

[check.py](check.py) labels $a,a',b,b',c,c'$ by $0,1,2,3,4,5$.
It enumerates all assignments by permuting the six template
positions, treating the omitted port of IV as a position. It
skips assignments splitting one arm across the two end groups
of IV. A test consists of the cross pairs placed together and
those at adjacent hubs. The code retains all distinct tests,
and checks every binary mask of colors. As a cross-check on
the written lemma there are no surviving masks without a double
pair. With $ab$ double, exactly 28 of the 2,048 masks survive.
The checker verifies that they are precisely the ones imposing
the five blue entries and the four red row and column conditions
above, with no restriction on $ab'$ and $a'b$. To pass back to
the original colors, if a forced blue cell were uncolored we
could color it red, and if a row or column lacked a red entry
we could color every uncolored cell in it blue. Both contradict
the check.

Run from the repository root with Python 3

~~~sh
python3 research/boundary025/surgery/check.py
~~~

This is a local alternative at every center. It still permits
many common pairs and permits the cycles in conclusions 2 through
5. The alternatives at different centers need not have disjoint
witnesses. No upper bound on missing turns is claimed here.
