# Dyadic links between different blocks or many leaves at a small set

Work in a hypothetical [minimum with deficit at most one](../../../docs/TERMINAL_SELECTION.md)
of order $n$. Take a packing of the **maximum number** of
vertex-disjoint cycles, minimizing their total length among ties.
There is no cutoff on length. Write $W$ for the vertices of these
cycles (the blocks), $a=|W|$ and $U$ for the induced graph outside
$W$. Thus $U$ is a forest. Let $\lambda$ be its number of vertices
of degree zero or one, using the degrees **before** any deletions.

A cross link is a simple path joining vertices of **different**
blocks with all interior vertices outside $W$. Take any maximal
family of vertex-disjoint cross links restricted to lengths
$1,2,4,8$. Write $S$ for their union of vertices and $s=|S|$.

**Theorem.** With no degree ceiling,
$$
                     n\le 10^6 s+780\lambda .                  \tag{1}
$$
In particular at least one of the following holds.

1. There are at least $n/(38\cdot10^6)$ mutually vertex-disjoint
   cross links of **one** length in $\{1,2,4,8\}$.
2. There are at least $n/3200$ length-two cross links, with
   distinct interiors in $U$ and distinct ends in $W\setminus S$
   on one side. All opposite ends are in $W\cap S$, with
   $s<n/(2\cdot10^6)$. Each interior vertex has degree zero
   or one in $U$.

The second alternative allows many paths ending at one vertex.
Unlike a general contact estimate, both alternatives concern
different blocks and use only powers of two. Neither controls
the sizes of the blocks reached by the links.

## What maximality forbids

No chord of a block is possible because its shorter arc and
the chord would give a smaller replacement. A length-two path
through $U$ between distinct vertices of the same block is also
impossible. Indeed on a block of length $b$, the shorter arc
would force $b\le b/2+2$. A four-cycle is forbidden and on a
triangle the longer arc would give a four-cycle. Consequently
every vertex outside $W\cup S$ has at most one neighbor in
$W\setminus S$, by maximality at length two.

We have $s\ge1$. If no cross link is present, no vertex in $U$
has two neighbors in $W$. Thus the degrees in $U$ would be
at least two with at most one vertex of degree one, impossible
for a nonempty forest. If $U$ is empty, the absence of chords
and cross edges contradicts the degree bound.

Use the [junction test](../../boundary013/README.md#1-a-restriction-on-every-set-of-junctions)
at any fixed length $2,4,8$ or $16$. For a set $X$ with at least
one vertex, paths of that length between distinct members and
with disjoint interiors outside $X$ number at most $2|X|$.
Indeed a repeated pair gives a dyadic cycle, and a subgraph
of minimum degree three on the projected pairs would be smaller
than the minimum. Its dyadic cycle would lift by doubling lengths
some fixed number of times.

For each length $4,8,16$ take a maximal family of such paths
between members of $S$, with disjoint interiors outside $S$.
Interiors may include block vertices. Put all their interior
vertices in $Z$. Thus
$$
                   z=|Z|\le 2s(3+7+15)=50s.
$$
In the graph outside $S\cup Z$ no simple path of length $2,6,14$
can join two different neighbors of $S$. Extending such a path
at both ends by one edge each gives a dyadic cycle if the ends
in $S$ agree, and otherwise contradicts the corresponding
maximal family.

## Localized internal links

When a forest path of length two outside $S$ has ends with
contacts in $W\setminus S$, these two contacts lie on the same
block by maximality at length four, and are distinct by
four-cycle exclusion. Let $b$ be that block's length and $d$
the shorter circular distance. We have $b\le4+d$ by optimality
and $d\le b/2$, hence $b\le8$. Neither $4+d$ nor $4+b-d$
can be eight. Excluding four- and eight-cycles, the possibilities
$(b,d)$ are precisely
$$
                       (3,1),\quad(5,2),\quad(6,3).
$$
Likewise, for forest distance six outside $S$ the contacts
in $W\setminus S$ are distinct and lie on the same block, by
eight-cycle exclusion and maximality at length eight.

Call a block damaged if it meets $S\cup Z$. Take a maximal
vertex-disjoint family of the above length-two forest paths
whose two contacts are on a damaged block. There are at most
$15(s+z)$ paths. Each damaged block involved has at most six
vertices and the same pair cannot occur twice since the two
length-four links would form an eight-cycle. Mark all vertices
of the chosen forest paths, at most $45(s+z)$. Every length-two
forest path as above on a damaged block contains a mark.

## A finite test on the chains

Declare special all vertices of $U$ with degree different from
two in $U$, those in $S\cup Z$, all just marked, and the
possible degree-two exception in the whole graph if in $U$.
The number $q$ of special vertices satisfies
$$
               q\le 2\lambda +46(s+z)+1
                 \le 2\lambda+2346s+1 .
$$
Here the number of vertices of degree at least three in a forest
is at most its number of leaves. The nonspecial vertices form
at most $q$ chains. Each chain runs between distinct special
vertices, and suppressing all these chains leaves a forest.

Each chain vertex has some neighbor in $W$ by the original degree
condition. Label it M if it has a neighbor in $W\setminus S$,
which is then unique, and Y otherwise. A Y vertex thus has
a neighbor in $S$. In particular the chain cannot have two Y
positions at distance $2,6$ or $14$.

**Claim.** Every chain of at least 15 vertices has the pattern
MMYY repeated, up to shifting the origin.

Run the independent finite calculation from the repository root.

    python3 research/boundary016/chain/check.py

Here is the coverage argument for [the code](check.py). On any
word of length at most 15 index positions from zero. Partition
the M positions into connected components by joining two indices
whose difference in absolute value is two or six. All contacts
in each such component lie on one block. Components without
a distance-two pair are ignored. For each remaining component
its block has one of the three types above and avoids $S\cup Z$
by the special vertices on the chain. Rotate and reflect the
block to put the first distance-two pair in positions $0,d$.
Try every label for each other contact on that block, including
repeated labels, subject to the circular distance requirement
at each distance-two pair. The order used to choose the next
contact only affects the running time.

For each partial labeling use the entire chain segment, just
this one block and the assigned edges from the component.
Reject a simple cycle of length 4, 8 or 16. Enumerate starting
at the least vertex of the cycle, which is on the block as
all its indices precede the chain vertices. Also reject any
simple path of length 2, 6 or 14 between distinct Y positions
in this graph. These tests are valid because the entire
subgraph avoids $S\cup Z$. The checker extends paths only to
unused adjacent vertices and tests the closing edge separately
for cycles. Rejections persist under further assignments.
The different components need not choose compatible labels
in the test, since only necessary conditions are being used.

Append both letters to each surviving prefix, keeping only
words passing all the tests above. This loses no actual word
since every prefix is itself a chain segment. The numbers
surviving at lengths one through fifteen are
$$
      2,4,6,9,15,25,34,45,39,42,45,37,19,10,4 .
$$
The final four words are the four shifts of the claimed pattern.
Overlapping windows of length 15 agree on their phase, proving
the claim for all lengths.

## Turning the chains into paths through the boundary

Split each long chain into disjoint units YMMY, leaving at most
three positions unused at each end. Leave every chain shorter
than 15 entirely unused. If there are $p$ units and $u_0$ other
vertices of $U$ (including special ones), then
$$
                         u_0\le 15q.
$$
Each M in a unit gives its contact in $W$ two possible arms to
$S$, of lengths 3 and 4, going to the near or the far Y. The
unit, including both Y positions, avoids $S\cup Z$.

At a position in $W\setminus(S\cup Z)$ choose a direct edge to
$S$ if possible, labeling the position D. Otherwise choose an
edge to a unit M if possible, labeling it P. Positions without
labels are called irregular, including all in $W\cap(S\cup Z)$.
There are at most $s+z+1+u_0$ irregular positions. Indeed, away
from $S\cup Z$ and the degree exception every position needs
a noncycle edge. There are no chords or cross edges avoiding
$S$. An unused vertex of $U$ outside $S$ can supply a contact
for at most one such position.

Within a consecutive run of labeled positions the following
pairs are impossible.

* Two D at distance two would give a length-four boundary path
  or cycle through their intervening arc.
* Adjacent P using different units would give a length-eight
  boundary path or cycle using arms of lengths three and four.
  If they use the same unit the two contacts use distinct M
  vertices, giving a four-cycle via the edge between those M's.
* A D and P at distance three or four would give a length-eight
  boundary path or cycle with the arm of length four or three,
  respectively.

All distances here run along the labeled segment. Every such
boundary path would have interior outside $S\cup Z$, impossible
by the earlier maximal families. Among four consecutive labels,
the first and last must agree. They cannot both be D, since
then the two middle positions must both be P. Thus the only
possibility is PDDP. Two overlapping runs of four offset by
one cannot both have this form. A whole labeled triangle is
also impossible, since either two P are adjacent or two D
have an arc of length two. There are no four-cycles. Each
block therefore has an irregular position, and
$$
                     a\le5(s+z+1+u_0).
$$

Use the length-four arm from the first M contact of each
unit. For each vertex in $W$ starting at least two such arms
take two, giving a path of length eight between members of $S$
or a forbidden cycle. These paths have disjoint interiors since
the units are disjoint and their starts are different. The
set $R$ of these starts therefore has size at most $2s$.
Applying the junction test at length four to $R\cup S$ bounds
all the arms from $R$ by $6s$. Each other start gives at most
one, hence $p\le a+6s$. We obtain
$$
\begin{aligned}
 n&=a+u_0+4p\le5a+u_0+24s\\
  &\le25(s+z+1)+26u_0+24s\\
  &\le916239s+780\lambda+415.
\end{aligned}
$$
Since $s\ge1$ this proves (1).

## A common length and distinct outer ends

When $s\ge n/(2\cdot10^6)$ the four lengths use
$2+3+5+9=19$ vertices for one link of each length. Thus the
first alternative follows by summing their individual counts
weighted by these sizes.

Otherwise $\lambda>n/1560$ by (1). Each vertex counted by
$\lambda$ outside $S$ and different from the degree exception
has at least two neighbors in $W$. Choose two. They are on
different blocks by the internal length-two exclusion. At
least one lies in $S$ by maximality. There are at least
$\lambda-s-1$ paths obtained this way, with distinct interiors.
Let $R'$ count the distinct ends outside $S$ among them.
Applying the length-two junction test to these ends together
with $W\cap S$ gives
$$
            R'\ge(\lambda-3s-1)/2 > n/3200,
$$
where $s\ge1$ and $s<n/(2\cdot10^6)$ were used.
Choosing one path per such end proves the second alternative.
