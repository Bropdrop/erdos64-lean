# Detecting three ends by a sparse surface minor

Let $R$ range over simple graphs of orders $n\to\infty$ and Euler
genus $o(n)$, with uniformly integrable degrees. Suppose they
converge locally, with the root a uniform vertex, to a locally
finite rooted connected random graph $H$.

**Lemma.** Almost surely $H$ has at most two ends. Neither
hyperfiniteness nor cycle exclusion is assumed.

The limit obeys mass transport by the
[truncation proof](../../boundary043/README.md#allowing-some-unbounded-degrees).
Independent continuous uniform vertex labels may be included.
Indeed on each fixed ball they are attached by the same product
law. Use the usual equivalence on rays given by their tails
belonging to the same component after any finite vertex deletion.

## Recurring centers

If there are at least three ends with positive probability, some
fixed radius $r\ge1$ has positive probability that deleting the
ball about the root leaves at least three infinite components.
This follows by enclosing a finite separating set in the ball.
Call every vertex satisfying this test a candidate. Keep a
candidate if its random label is smallest among the candidates
within distance $2r$, including itself. The retained centers have
positive root probability $p$, since the competition is finite.
Their closed radius-$r$ balls are pairwise disjoint.

At every retained center $x$, each infinite component of
$H-B(x,r)$ contains another retained ball almost surely. Indeed,
send one unit from each vertex split equally among centers whose
retained balls are nearest to it, sending nothing if there are
none. The minimizers are finite by local finiteness. If an
infinite component contained no other ball, all its vertices
would send to $x$ alone, since any path out first hits its ball.
Infinite reception has probability zero at the root and therefore
anywhere, by mass transport applied within bounded distances with
ball sizes truncated, then increasing the bounds.

Fix an integer $a>r$ so large that with probability at least
$0.99p$ the root is a retained center and in three different
infinite components there is a retained center at distance at
most $a$. Put $S=30(a+r+1)$. For this event there are three
paths from the root ball to other retained centers, each of
length at most $a$, such that their portions outside the root
ball belong to different components even in the induced
radius-$S$ ball with the root ball deleted. Use shortest paths
from the root and trim up to their last visits to the root ball.

Use a finite approximation to the candidate test. In the
radius-$T$ ball after deleting the central radius-$r$ ball,
require three distinct components reaching distance $T$ from the
center. These indicators converge pointwise to the candidate
test as $T\to\infty$. Indeed only finitely many neighbors of
the central ball are involved. Finite components eventually
cannot reach the outer sphere, and connections among these
neighbors in the complement are witnessed at finite radii.
The approximated priority choices therefore converge on every
fixed ball as well.

With $a,S$ fixed, call a retained center good when it has the
three paths with this local separation test, without requiring
the components to be infinite. For large fixed $T$ the probability
of retention is within $0.01p$ of $p$, and of good retention at
least $0.98p$. These are finite ball tests, so for large finite
indices the expected number of good centers is at least
$0.97pn$, and the expected number retained at most $1.02pn$.
Choose labels with the number good minus $0.9$ times the number
retained at least $0.05pn$, by taking the expectation of this
difference. Thus there are $m=\Omega(n)$ retained centers, more
than $0.9m$ good.

## Preserving the three directions while removing short cycles

In the finite graph assign every vertex within distance $a$
of some retained ball to a nearest such ball, breaking ties
by a fixed ordering of centers. Each cell is connected since
shortest paths to the designated ball preserve the assignment.
It contains its own ball and is contained in the concentric
radius-$(a+r)$ ball. Form a simple minor $M$ on the $m$ cells
by deleting unassigned vertices, contracting cells and simplifying.
For adjacent cells keep a representative crossing edge.

At a good center $x$ give each incident edge of $M$ the label
of the component of
$$
                        R[B(x,S)\setminus B(x,r)]
$$
containing its neighboring cell. This is well-defined since the
neighboring cell is connected, avoids $B(x,r)$ and is within
radius $S$. In fact every vertex in a cell within eight steps
of the center cell in $M$ lies in this radius. Each cell has
internal diameter at most $2(a+r)$ by the shortest paths,
so nine such traversals plus eight crossing edges suffice.

The three paths at a good center leave its cell, since their
targets have different cells. Their vertices are assigned since
the paths have length at most $a$ from its ball. At the first
exit of each path the neighboring cell has the label of the
corresponding component. There are therefore at least three
different incident labels, even after simplifying parallel edges.

On any simple cycle of length at most eight in $M$, the two
incident edges at a good center on the cycle have the **same**
label. The other cells of the cycle, connected in succession
by their crossing edges, join the two neighboring cells outside
the central ball and inside the stipulated radius. Delete one
edge on such a cycle and repeat until no such cycle remains.
No good center loses its last edge of any label, since the
other edge on the current cycle still has that label. The
resulting simple graph has at least $3(0.9m)/2$ edges and
girth at least nine.

This contradicts the edge bound $9(m+g)/7$ for Euler genus
$g=o(n)=o(m)$. Indeed after peeling degree at most one,
each boundary walk in the remaining embedding has length at
least nine, since there is no immediate reversal and every
nonempty closed nonbacktracking walk contains a simple cycle.
Euler addition as in [the bipartite count](MINORS.md#counting-all-pieces-at-once)
gives this bound, and peeling preserves it in reverse. This
proves the lemma.
