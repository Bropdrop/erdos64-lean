# The last gap in the cycle lengths of a cubic graph

**Theorem.** Let $G$ be finite, simple, cubic and 3-edge-connected,
with no cycle of length four or eight. Let $t$ be its circumference,
the length of a longest simple cycle. Then there is a simple cycle
of length strictly between
$$
                          2t/3\qquad\text{and}\qquad t .
$$
In particular this holds for a cubic one-deficit minimum with
no nontrivial edge cut of size at most three. No assumption on
shortest cycles, their contacts or a partition into blocks is
required. This is a written proof.

For example, for a dyadic-free graph in the theorem, if $P<t<2P$
with $P$ dyadic and $t\ge3P/2$, the last dyadic interval
$(P,2P)$ must contain at least two distinct cycle lengths. The
argument does not force $P$ itself.

## Two kinds of return

Suppose there are no cycle lengths in $(2t/3,t)$. Write
$g=\lceil t/3\rceil$. A cycle shorter than $t$ has length
at most $t-g$. Fix **any** longest cycle $C$. Call a path of
length $p$ between distinct vertices of $C$ a return if it uses
no edge of $C$ and is internally disjoint from $C$. A chord is
a return of length one. Write $d$ for the shorter distance around
$C$ between its ends. The two cycles from the return have lengths
$$
                         d+p,\qquad t-d+p.
$$
Thus $p\le d$ and either $p=d$ or $d\ge g+p$.
Call two contacts close if $d\le t/3$, and far otherwise. All
returns at a close pair have the same length. Three pairwise far
contacts are impossible, by summing the three intervening arcs.

## No cyclic component outside a longest cycle

First observe a property of any finite 2-vertex-connected simple
graph $B$ without four-cycles, with at least three vertices of
degree two. Three of its degree-two vertices can be chosen so
that **each pair** has two simple paths in $B$ of different
lengths.

Indeed this holds immediately unless some two degree-two vertices
$a,b$ have all their paths of the same length $L$. Use a bipolar
ordering from $a$ to $b$, directing edges forward, as in the
[terminal ordering argument](../../boundary032/terminal.md).
Every vertex is reachable from $a$ and reaches $b$. Its rank,
the length of a directed path to it from $a$, is well defined
by appending any directed suffix to $b$. Every edge increases
rank by one.

Choose a shortest directed path $F$ of positive length from
a vertex $u$ with
at least two outgoing edges to a vertex $v$ with at least two
incoming edges. One exists since $a,b$ themselves qualify.
Its interior vertices have degree two by minimality. There must
be another directed $u$–$v$ path. Otherwise take a directed
$a$–$v$ path entering $v$ by another edge and a directed
$u$–$b$ path leaving $u$ by another edge. Neither meets the
interior of $F$ since its internal steps are forced. They are
disjoint from one another since an intersection would give a
different directed $u$–$v$ path. Joining them via the reverse
of $F$ gives a simple terminal path of length $L+2|E(F)|$,
impossible.

The other directed path has length $|E(F)|$ by rank and
misses the interior of $F$ by the forced steps. The two form
a cycle of length $2|E(F)|$, so $|E(F)|\ge3$ by simplicity
and the exclusion of length four. Take $a$ and the first two
interior vertices of $F$. For the latter pair the two cycle
arcs have different lengths. From $a$ follow a directed prefix
to $u$, which avoids the rest of this cycle by rank. Either of
the other vertices can now be reached by two arcs of different
lengths. This proves the observation.

If a component of $G-V(C)$ contains a cycle, take a maximal
2-vertex-connected subgraph $B$ there. At least three edges
leave $B$ by 3-edge-connectivity. By cubicity they leave
distinct vertices of degree two in $B$. Each leads outside $B$
to a contact on $C$, with a path avoiding the rest of $C$.
Indeed a component off $B$ inside $G-V(C)$ cannot join two
vertices of $B$ since an ear between them would enlarge $B$.
If it did not reach $C$ its only edge to $B$ would be a bridge.
The paths from different vertices of $B$ are therefore disjoint,
including their contacts by cubicity. Apply the observation and
extend the differing paths on each of the three pairs to returns.
This gives three pairwise far contacts, a contradiction.

## Every external tree has just two vertices

For any component outside $C$, now a tree, attach its edges to
$C$ and regard their ends on $C$ as leaves. They are distinct
by cubicity. The resulting tree has degree three at every
nonleaf. Siblings are two leaves with the same parent. They are
far since their return has length two and distance two would
give a four-cycle. In fact their distance on $C$ is at least
$g+2$. A three-leaf tree is therefore impossible. Siblings also
imply $t\ge12$ since $g+2\le t/2$.

Take a longest path of this tree from a leaf $x$. Its parent
$u$ has another leaf $x'$ as child, since a deeper child would
extend the path. For **every** remaining leaf $w$ the two
tree distances from $x,x'$ to $w$ are equal. At least one
pair must be close, so the common length is at most $t/3$.
It cannot be four since the corresponding short arc on $C$
would give an eight-cycle.

Let $v$ be the next vertex after $u$ on the longest path.
The branch off this path at $v$ has depth at most two from $v$
by longestness. Depth two would give a leaf at distance four
from $x$. Thus there is a leaf $z$ adjacent to $v$. If
$t=12$, every remaining leaf is at distance three from $x$,
so $v$ has two leaf children. Assume $t>12$ below.

Relabel the siblings so that $x,z$ are close, necessarily at
distance three on $C$. Any other leaf $w$ beyond $v$ on its
remaining branch has tree distance $p\le t/3$ from $x$ and
$p-1$ from $z$. If $x,w$ were close, then the distance on $C$
from $z$ to $w$ would be at most $p+3<g+p-1$. Hence it must
equal $p-1$. But the three circle distances $3,p,p-1$ satisfy
strict triangle inequalities and sum to $2p+2<t$. This is
impossible since on a circle the largest of three distances
equals the sum of the others unless the three sum to the
circumference. Thus all leaves beyond $v$ are far from $x$.
There can only be one such leaf, since with two or more the
branch would contain siblings, giving a far triple.

Consequently the only possible component outside $C$ is one
edge $uv$ with two leaves $x,x'$ at $u$ and two leaves $z,z'$
at $v$. Call this configuration a double star.

## Reversals forced by the gap

For a double star with $t>12$ the close pairs across its two
sides form a matching. Each leaf has a close partner since
the two opposite leaves are far apart, and at most one since
two partners would be within six of each other whereas
$g+2>6$. Label these pairs $x,z$ and $x',z'$.
At $t=12$ the siblings are antipodal and the same labeling
with both pairs close is possible, since translating one pair
by six gives the other.

Use indices modulo $t$ in cyclic order, putting $x=0,z=3$
and $x'=j$, with $g+2\le j\le t-g-2$. Then $z'=j-3$.
Indeed $z'=j+3$ would give a cycle of length $t-2$ using the
two returns of length two between siblings together with the
complement of the two three-edge arcs. This violates the gap.
This also excludes $t=12$, where an antipodal pair of pairs
has the forbidden order. For $t>12$ the pair $z,x'$ is far
and has a return of length three, so
$$
                       g+6\le j\le t-g-2.                    \tag{1}
$$

We shall use the following elementary comparison. From consecutive
positions $i,i+1$ take two internally disjoint returns of total
length $h$ with distinct distant ends in **the same order**
$j<k$, using representatives $i+1<j<k<i+t$. The cycle through
both returns using the two complementary arcs has length
$$
                             t-1-(k-j)+h .
$$
Hence
$$
                 1+k-j=h\quad\text{or}\quad 1+k-j\ge h+g .  \tag{2}
$$
A smaller sum would make a longer cycle, and an intermediate
sum would violate the gap.

If every off-cycle edge at $C$ is a chord, let $f(i)$ denote
the integer representative of the mate of position $i$ with
$i+g+1\le f(i)\le i+t-g-1$. These bounds follow from the
return rule for a chord. If $f(i)<f(i+1)$ then
$1+f(i+1)-f(i)\le t-2g\le g$.
This contradicts (2) for $h=2$ since equality to two would
give a four-cycle on the two shorter arcs and the chords.
Thus $f(i+1)<f(i)$ everywhere, impossible since
$f(i+t)=f(i)+t$.

## Switching two three-edge arcs

It remains to exclude a double star. Choose $C$ among longest
cycles to maximize the number of chords. With indices as above
replace $0,1,2,3$ by $0,u,v,3$. This gives another simple
longest cycle $C'$ with new chords $u x'$ and $v z'$. At
most two old chords are lost, at positions 1 and 2. Thus
**both** of these positions had chords and $C'$ is also a
maximizer. Number $C'$ in the same positions with $u,v$ at
indices 1 and 2.

On $C'$ the old vertices 1 and 2 now give a double star,
with the same close pair 0 and 3. Thus the two old chords in
$C$ must run from 1 to $k$ and from 2 to $k-3$, with
$$
                      g+6\le k\le t-g-2 .
$$
This reasoning applies on any maximizing cycle to either
three-edge arc of a close pair, in either direction.

We have $j\ne k$ by cubicity. If $j<k$, use the sibling return
from 0 to $j$ and the chord from 1 to $k$. They have total
length three. The bounds on $j,k$ give $1+k-j<3+g$ since
$t\le3g$. Hence (2) gives $k-j=2$. If $k<j$, apply the
same reasoning to the chord from 2 to $k-3$ and the sibling
return from 3 to $j-3$, giving $j-k=2$. Reverse the indexing
via $i\mapsto3-i$ if needed so that $k=j+2$.

On $C'$ the other close pair of the new double star is now
at $j-1,j+2$. Apply the switch conclusion to this three-edge
arc. The two internal positions $j,j+1$ have chords whose
mates in order differ by **minus three**. At $j$ the mate is
$u$, of index 1. Hence position $j+1$ has mate $-2$ modulo
$t$. This last edge also belongs to the original graph off $C$,
since neither endpoint was moved by the first switch.

In $C$ take the arc from $-2$ through $0$ to $2$, the old
chord from $2$ to $k-3=j-1$, the arc of length two from $j-1$
to $j+1$, and the edge back to $-2$. The two arcs have disjoint
vertices by (1). The length is $4+1+2+1=8$, a contradiction.
This exhausts all cases.
