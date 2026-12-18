# What the union of all power paths must contain

Use the [minimum of order n and then size](CHECKPOINT.md) among
nonempty finite simple graphs H with no dyadic cycle and total
positive deficit from degree three at most two. An ordinary
counterexample would imply existence of this auxiliary minimum.
All smaller nonempty graphs with deficit at most two have dyadic
cycles. The terminals x,y have degree two, their neighbors are
cubic, and all other vertices have degree at least three. No two
high vertices (degree at least four) are adjacent by the edge tie.

Assume the terminals have disjoint neighborhoods. Let R consist
of all simple x,y paths of power length, U their edge union and
M their maximum length. By [the long path result](CHECKPOINT.md),
M ≥ 8. U may omit edges of H between its own vertices. We allow
different lengths, repeated use of edges between paths, different
intersection positions and arbitrary orders at intersections.

## The alternatives

Suppose **neither** of the following occurs in U.

* Two distinct odd cycles with sum of lengths at most 2M.
* Two different even cycle lengths at most 2M.

Then U is bipartite and has a unique even cycle **length** c at
most 2M. One of two things happens.

1. If c > M there is a unique shorter power path of length
   c−M. All other members of R have length M and are internally
   disjoint from that shorter path.
2. If c ≤ M each block is made of at least two internally disjoint
   paths of length c/2 between two poles. The blocks form a chain
   from x to y. If there are at least two blocks, each has at least
   three arms. Its two passage endpoints are interior to different
   arms, and every intervening cut vertex is quartic in H.

At **M = 8** the only possibilities under these two exclusions are

* one twelve-cycle with x,y at distances four and eight around it,
* three internally disjoint paths of length six between two poles,
  with the terminals one step from opposite poles on the same arm,
* the two three-arm blocks specified below, meeting at one vertex z.

All three have both four- and eight-edge terminal paths. Thus if
there are only eight-edge paths in R and no such odd pair, at least
two different even lengths at most 16 occur. In fact one must be six.
The other belongs to {10,12,14}. The conclusion concerns simple cycles
in the original H. No dyadic cycle is claimed from those lengths alone.

## Two available deletions

As in [the aligned proof](LAYERS.md), merge x,y to w. The new simple
graph F has order n−1 and minimum degree three, and w has degree four.
Any dyadic cycle in F opens at w to a member of R, since otherwise
it already exists in H. No alignment is needed.

Deleting a single edge anywhere in F costs at most two deficit.
Thus no edge is common to R, and U has no bridge. Also, at any
two distinct high vertices, we can delete one incidence each.
Each vertex absorbs one loss and only two other losses remain.
At a vertex of degree at least five, we can delete any two
incidences there for the same budget. Every such test forces a
surviving member of R. These statements use actual degrees in F.

There are two paths in R differing in both first and last edges.
Pick two differing in first edges. If their last edges agree,
a path avoiding that last edge is opposite to one of them.

## Shared vertices and parity

At a common vertex of paths of lengths a,b, let i,j be the two
positions. If i,j have different parity, the symmetric differences
of the prefixes and of the suffixes are odd-sized even-degree
graphs. Each contains an odd cycle. The odd cycles are distinct.
Any edge in both differences must belong to both original paths
since each path uses every edge at most once. A common cycle would
then be contained in a simple path. The sum of the cycle lengths is
at most a+b ≤ 2M. Hence parity is consistent at every shared vertex.
Coloring by the parity of position proves U bipartite.

Every vertex in U is within distance M of x. A breadth-first tree
rooted at x has a fundamental cycle at every nontree edge. Its
endpoints have depths differing by one by bipartiteness, so its
length is at most 2M. There is such an edge by absence of bridges.
All fundamental cycles must therefore have the same length c.

## The case c > M

Two opposite paths with an interior meeting would give cycles
through x and y of total length at most 2M by [the extremal
meeting argument](SPLICE.md). Both cycles would have length c,
which is impossible. Hence some opposite pair has disjoint
interiors and lengths summing to c. The larger must be M as
two smaller powers sum to at most M. The smaller a=c−M is
strictly below M since 2M is forbidden.

For **any** two distinct members the symmetric difference is a
nonempty even-degree graph with at most 2M edges. Each cycle in
an edge-disjoint cycle decomposition has length c. Since 2c > 2M
there is exactly one. Comparing a third member of length t with
the a-path gives a+t ≥ c, so t=M. Equality forces edge-disjointness
from the a-path. An interior intersection would have degree four
in the difference, which is a single cycle. This proves part 1.

Every interior vertex on the short path is cubic in H. Otherwise
delete one incident short-path edge at such a high vertex and the
initial edge of the long paths at w. They all use that same first
edge because x has degree two. The deletions cost at most two,
but no member survives. The same reasoning shows every edge shared
by all long paths has cubic ends in H apart from the terminals.

At M=8 the shorter path has length four, since x,y have no common
neighbor. Now c=12. All eight-paths have the same first and last
edges, opposite to the four-path. Two distinct eight-paths share
exactly (16−12)/2=2 edges, hence just those two. Their remaining
six-edge portions form a single twelve-cycle, so meet only at their
ends. The common first neighbor is cubic, allowing at most two
such routes. This gives exactly the first two listed shapes,
including the displayed positions of x,y.

## The case c ≤ M

Put h=c/2. The girth of U is c. Two different fundamental cycles
sharing an edge have tree paths whose common part is a path.
Their nontree edges are distinct. If they share l edges, deleting
the common part leaves a simple cycle of length 2c−2l ≤ 2M.
Thus l=h, and the union consists of three h-edge arms between
the ends of that common part.

Here are details showing this structure persists. For **any**
two distinct c-cycles sharing an edge, their symmetric difference
has fewer than 2c edges and is nonempty and even-degree. All its
cycles have length at least c and at most 2M, hence exactly c.
It follows that the two cycles share precisely h edges.

Grow a connected class of fundamental cycles under edge overlap.
Once it has three or more arms, suppose a new fundamental cycle
sharing an edge is not contained in the current union. Write aᵢ
for the number of its edges on arm i. Any two arms form a c-cycle,
so each aᵢ+aⱼ is zero or h. If all aᵢ are positive, all equal
h/2 and every arm is touched. This last numerical possibility
needs a geometric exclusion. Take any maximal excursion outside the old edges with
endpoints on the old union and interior off it, splitting at each
old vertex visited. Its ends have distance at most h in the union
of equal arms. Girth 2h thus forces the excursion to have length
at least h. The new cycle uses at most h old edges. Three positive
entries would already use 3h/2. Consequently there is a zero entry
and exactly one entry h. The remaining h edges must be a single
fresh arm by the same excursion bound. A class with only one
fundamental cycle can be described as two equal arms.

Every simple cycle lies in one such class. Indeed take the symmetric
difference of the fundamental cycles for its nontree edges. The
remaining error would be even-degree and supported on a tree, so
empty. Different classes have disjoint edge sets. Their contributions
are separately even-degree, whereas a simple cycle has no nonempty
proper even-degree edge subset. Thus only one class contributes.
The classes are 2-connected and are precisely the blocks, since
any two edges in a 2-connected graph lie on a common cycle.
There are no bridges. Every edge lies on some simple x,y path,
so there are no off-route blocks in the block-cut tree.

## What two deletions force within a block

Suppose there are at least two blocks. Each internal cut vertex
has at least two neighbors in each adjacent block. It is high,
and so is the image w of each terminal. The passage endpoints
of any one block have distinct images in F. Work from x toward y.
Initially the left endpoint has degree two in the block. Whenever
this holds, each prescribed first edge must occur with at least two
different last edges in that block. Otherwise forbid the other first
edge and, if needed, the sole possible last edge at the two high
images. This would leave no surviving member.

A cycle block fails this test. In a block with at least three arms,
the left endpoint is internal to an arm. If the right endpoint is
on that arm, including either pole, one of the first edges forces
the passage directly along the arm, so its last edge is fixed.
Thus the right endpoint is internal to a different arm. Its block
degree is two and all four first-last choices are required.
A right cut vertex of degree at least five in H would allow deletion
of both last edges there. Hence it has degree four, and degree two
in the next block. This proves propagation along the whole chain.

To bound the arm count, observe that when h=3 every internal arm
vertex is adjacent to a pole. That pole is adjacent to a terminal
or to a high cut vertex and so is cubic in H. This gives exactly
three arms for h=3. For **general h** the passage endpoint can be
far from both poles. The two-deletion argument alone then gives
at least three arms and imposes no upper bound on their number.

## Short maximum and the exceptional chain

If M=8 and c ≤ M, necessarily c=6. One block alone is impossible.
A simple path in a three-edge-arm graph can use an initial partial
arm, at most one complete arm and a final partial arm, giving at
most seven edges. Thus all blocks have the structure just proved
for h=3. Up to reversal there are two cases for the passage
endpoints on their different arms.

| Neighboring poles | Four passage lengths in the four cells | Shortest |
|---|---|---:|
| Same | 2,4,6,6 | 2 |
| Different | 3,3,5,7 | 3 |

The two passages through a single pole and the two passages using
the third arm give the table directly. Every cell must be used.
Let b count blocks and D be the sum of their shortest passage
lengths. All terminal lengths in U lie in [D,D+4b], and all
lengths D+2j for 0 ≤ j ≤ 2b occur since the choices combine
independently. Thus there can be at most two powers, consecutive
if different, since D ≥ 2b. A member of R must realize a longest
cell in any prescribed block, hence M ≥ D+4. With M=8 this gives
b=2 and D=4. These two numerical deductions are the Lean lemmas
`consecutive` and `short_chain`. The application is written.

Both blocks have the same-pole form. Their entire edge union is
specified by the six rows
```
       A x r B      C y R D
       A z s B      C z S D
       A p q B      C P Q D
```
Here D in the diagram is a vertex label. The control has only
six-cycles. It admits exactly one four-path and five eight-paths
between the terminals, collectively using all its edges. All 16
paired deletions at the two images w,z leave a power path. The
control alone has deficit ten.

This proves the three shapes. If all power paths have length eight,
all three are excluded. With no short odd pair take an opposite
pair. They must meet, or they give a sixteen-cycle. The extremal
meeting argument gives two even cycles with sum at most 16. In
particular at least one has length six by dyadic exclusion.

## An exterior path forced by the two-block configuration

In the diagram A,C are cubic as neighbors of terminals. So are
r,s,R,S since they neighbor terminals or high z. The vertices p,P
must also be cubic. For example deleting x,A from H charges one at
r, no loss at quartic z, and leaves y deficient. If p were high
this would give a smaller graph of deficit at most two. Similarly
B must be cubic. Otherwise delete A in F, causing a unit at p
while w,z absorb one loss each, then delete Br at a further cost
of one. Every passage in the first block uses A or Br, so no
member of R survives, impossible. The same holds for D. The
degrees of q,Q have no ceiling.

[check_exits.py](check_exits.py) makes the following finite checks.
A new path of length l with distinct endpoints in the diagram and
interior outside is forbidden if a path in the diagram between its
ends has complementary length, or if two disjoint paths from x,y
to those ends complete it to a power path. The latter would have
to use only U edges by definition. This also works with extra
chords inside the diagram, taking the new path to be the last
chord inserted.

The only possible chord sites are r,s,q,R,S,Q and p,P. Among
26 candidate chords, the admissible single chords are all 15
pairs of the first six sites, and pP. Only five pairs of chords
survive, namely (rs,RS), (rq,RQ), (rq,SQ), (sq,RQ), (sq,SQ).
No triple has all pairs admissible. All 45 choices of an added
path of length 2,4,8 on two of the first six sites fail even
without chords. With two chords all 198 short choices at
available sites fail, allowing arbitrary degrees at q,Q.

Let K be the vertices outside U. With at most one chord, at least
four incidences from the first six sites go to K as each needs
at least one extra edge and a chord absorbs at most two. Delete
all incidences from p,P to K, at most two. The actual deficit
on K in the remaining graph is at most two and at least four
boundary incidences survive. With two chords at least four of
the eight sites still need an exterior edge. Use no deletions.
Thus K is nonempty in both cases. Apply the [robust return
lemma](DEVINE.md) with |K|+1 < n. The resulting power path has
length **at least 16** by the preceding tests. It forces at least
15 further vertices, but no path of complementary length in U
has been forced.

## Check bounds and scope

[check_splice.py](check_splice.py) enumerates all 1,234 oriented
endpoint choices with a degree-two first endpoint in graphs of
2–9 three-edge arms. Exactly 952 pass the two-last-choice test,
all in the claimed two categories. It checks all three local
controls directly. The structural proof is independent of that
finite bound. The exterior deduction uses the finite exit checks.
None of these arguments classifies all graphs when additional
short cycles are present.
