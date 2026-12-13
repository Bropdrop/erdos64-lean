# The centers with three different turns

Use all ten-cycles as faces under the hypotheses of the
[mixed case](../mixed/README.md). In particular all edges lie
on one to three faces and there are no 16- or 32-cycles.
At a type C vertex $v$ three faces use the three different
turns. Each incident edge belongs to two faces. Call the
three pairwise paths of intersection the arms at $v$. They
start at $v$ and are disjoint away from $v$, since any common
vertex would belong to all three faces and hence lie on
the intersection paths starting in different directions on
the same face. Those paths have total length below ten unless
both have length five. Treat the length-five case separately.

**Results.** The possible lists of arm lengths, up to order,
are restricted to
$$
 113,\quad 114,\quad 134,\quad 144,\quad 333,\quad 334,
 \quad 555.
$$
Each digit denotes one length. In the last case the three
faces form a theta with five-edge rails. In particular C
vertices induce a disjoint union of paths and cycles. If
$N_J$ counts the C vertices with list $J$ and $N_B,N_D$
count vertices of the indicated types, then
$$
 N_B\ \ge\ N_D + N_{113}+N_{114}+2(N_{134}+N_{144})
                +3(N_{333}+N_{334}+N_{555}).
$$

## The three single-edge meetings cannot persist

For list $111$ the three faces form a rim of length 24
with three spokes to the center. Each of the three segments
left after removing the spokes has length eight and there
are no extra common vertices. Label the rim cyclically from
0 to 23, with the spokes ending at 0, 8 and 16 and center 24.

Already the vertices
$$
                 1,23,7,9,15,17
$$
cannot all have their third edges covered. The extra case
in the [mixed checker](../mixed/check.cpp) starts with precisely
this graph. The three spokes are capped at two, since their
center has type C. Every other edge has cap three. The
[edge insertion and coverage proof](../mixed/README.md#the-finite-exclusions)
applies unchanged. In particular different requested faces
may meet one another, and a single face may cover several
requests. The counts by depth are
$$
                1,10,57,108,18,2,0.
$$
Run the command in that proof. The final output line is
`C 1 1 1 | 1 10 57 108 18 2 0`.

If one arm has length five, its two faces form a rail theta
with terminal $v$. By the [rail lemma](../../boundary028/theta/README.md#the-multiplicity-three-case)
no exterior face can visit a terminal, so the third face
is the remaining constituent of that theta. Otherwise the
arms have lengths in $\{1,3,4\}$ by the girth and 16-cycle
tests. Writing $s$ for their sum, the other three arcs form
a simple cycle of length $30-2s$. Hence $s\le10$ and $s\ne7$.
This gives the claimed list.

An arm longer than one gives a repeated turn at the next
vertex, using a double edge. Thus that vertex is B. Conversely
a B neighbor along an arm forces it to continue there since
both faces using the double edge continue together. There
is at least one such neighbor, leaving at most two neighbors
of type C. Each B has only one double edge. Counting these
arms together with the [double edges from D](../mixed/README.md#reading-off-the-components)
proves the inequality.

## Two adjacent centers

Let $x,y$ be adjacent C vertices. The faces $F,G$ on $xy$
meet in just that edge, since both ends have all different
turns. Let $H,K$ be the other faces at $x,y$. Write $a,b$
for the intersection lengths of $H$ with $F,G$, and $c,d$
for the corresponding lengths of $K$. Up to reversing the
edge and exchanging $F,G$, the necessary possibilities for
$abcd$ are
$$
 1313,\ 1331,\ 1341,\ 1414,\ 1441,\ 1434,\ 1444,\ 3434.
$$
In all cases $H$ and $K$ are disjoint.

Here is the finite verification. The unordered pair at
either end is one of $13,14,34,44$ by the list above.
Choose two of these with repetition in sorted order, sort
the first pair, and try both orders for the second.
On $F$ the arms of lengths $a,c$ are disjoint since
$a+c\le8$, leaving a gap of length $9-a-c$ opposite $xy$.
The same holds on $G$. Thus $H,K$ are different faces.
The complementary arcs on $H,K$ have lengths $10-a-b$
and $10-c-d$ and have interiors off $F,G$. Any meeting
between them must lie strictly inside these arcs. Try
disjoint arcs or a shared path of length one, three, four
or five in either orientation at every strictly interior
position. This records all identifications.

[check.py](check.py) enumerates these 228 weighted graphs.
Each weighted edge expands to a path with fresh interior.
Their simple cycles correspond exactly to those of the
weighted graphs, since the internal vertices have degree two
in this union. The program starts at the least vertex and
chooses the orientation with smaller second vertex than last.
It rejects lengths below ten, 16 and 32 and counts **all**
ten-cycles on each edge. The cap is two for the edges incident
to either center and three elsewhere. The only survivors are
the eight listed disjoint cases. These are necessary tests,
without any claim of global extendibility. Replay with
`python3 research/boundary029/hubs/check.py`.

## A restriction on paths of C vertices

Suppose five consecutive vertices $v_0,\ldots,v_4$ on a face
$F$ are type C. Suppose also that each has a four-edge arm
leaving $F$, with the other two arms single edges. Write $w_i$
for the far end of the four-edge arm at $v_i$. The second face
on each $v_iv_{i+1}$ uses both adjacent four-edge arms. Its
remaining edge is $w_iw_{i+1}$. These four joining edges
cannot backtrack, since the two faces on either side of a
four-edge arm would then share a fifth edge. Thus the top
path $w_0,\ldots,w_4$ is simple by girth.

The two end arms, top path and original path form a simple
16-cycle. Indeed consecutive pieces of this closed walk
cannot backtrack by their defining faces. If it repeated a
vertex before closure, one of the resulting two closed
subwalks would have length at most eight, without immediate
backtracking internally. That subwalk contains a simple cycle
of length at most eight, a contradiction. This excludes the
configuration. It does not bound all C components, since
successive vertices can change which face goes straight
or have a different list of arm lengths.
