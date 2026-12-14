# A segment through a double link after regrouping

Use the old ten types and the list of thirty types D in
[blocksD.py](../higher/blocksD.py). Assume that we have a simple
graph of these blocks, with meetings exactly along one mark and
its endpoints, all marks paired. The marks have disjoint endpoints
within a block. The blocks are unions of ten-cycles as in the
[preceding argument](../medium/README.md). Assume there is no
simple dyadic cycle. Call a circuit eligible if it contains
a U, Q or D block or if its sign sum on bipartite blocks is even.

**Theorem (finite check).** No shortest eligible circuit of order
five through eight contains any D block.

Run `python3 -B research/boundary030/ultimate/check.py` from the
repository root. This verifies path properties in Python and
compiles and runs the integer tests in [check.cpp](check.cpp).

## Allowing detours

Let $C$ be such a shortest circuit of order $m$ and fix a
distinguished occurrence D. There is no chord. Otherwise one of
the two shorter circuits through the chord would contain D.
Each neighboring block of D outside $C$ meets the circuit only
at D, by closing any second meeting along a shorter arc and using
$2+\lfloor m/2\rfloor<m$. No two of these exterior neighbors are
adjacent, since that gives a triangle through D.

As before take a simple path at each block between the two
scheduled marks, touching their endpoints only at the start and
finish. At each join use their common endpoint if possible,
otherwise traverse the shared edge. The lifts are simple since
there are no additional meetings. Each spare mark met is used
in full because its ends have degree two within the block. At
D we may replace any subset of the spare marks used by their
exterior nine-edge alternatives. There is a ten-cycle through
each mark in its neighboring block, and by the preceding meeting
restrictions the replacements have disjoint, fresh interiors.
So a path at D using $n$ spare marks permits increases
$0,8,\ldots,8n$ in the lifted cycle length.

## Calculating paths

In [check.py](check.py) take all unordered pairs of marks at each
block. For each of the two possible starts traverse all simple
paths avoiding the other starting endpoint, stopping upon reaching
the other mark. On arrival the bit set of extra marks includes the
final mark but excludes the first, so subtract one from its size
to get $n$. For each pair we verify that there is a path of
length at most eleven, before charging either join.

Orient the circuit so that it passes the scheduled marks of the
distinguished D in increasing index order. Write its neighborhood
in the order
$$
                         W,\ X,\ D,\ Y .
$$
These are four distinct positions. Each of $W,X,Y$ can have any
of the forty types, including D. Only the distinguished position
uses the additional detours.

Each ordinary path contributes its length at the two endpoint
bits it uses. A join costs the exclusive or of the two bits
and an arbitrary twist. At the distinguished D form a matrix
indexed by the bits presented from the neighboring positions,
so each path contributes its length **including both joins** and
every allowed additional eight. A flip in the order of either
neighboring mark will be applied at the other block. The script
also verifies that both parities occur in every matrix entry.

For the three other positions, direct the paths from the outside
toward D. The script uses both orientations of the unordered
mark pair, corresponding to a matrix and its transpose. Include
the cost of the join on the outside only, for each of the two
possible bits presented to it. This gives a matrix at $X$ and
a row after fixing the external bit at $Y$ or $W$. Every twist
at an outside join is covered since both presentations are
considered. A boundary row containing another in both entries
may be dropped. Every subsequent operation preserves inclusion.
Allow interchange of entries in this comparison since both
twists will be tried at the remaining join. This pruning applies
only to rows at $Y$ and $W$, never to $X$ when it becomes
internal to the tested segment.

## All outside costs

Reserve consecutive segments of sizes $r=2,3,4$, starting with
D and $Y$ and extending toward $X$ and then $W$ as needed.
For every position outside the segment use a shortest path,
chosen consistently when the segment grows. Pay all joins
internal to this outside string. The cost $h$ is then in
$$
                     m-r\le h\le 12(m-r)-1
$$
since the string is nonempty, each path costs one to eleven
and its $m-r-1$ internal joins cost at most one each.
The tested ranges are the unions over $5\le m\le8$.

At size two, fix the outside bit at $Y$ and combine its row
with the matrix at D. More precisely, for row $y$ and twist $i$
at the D to $Y$ join, put
$$
    E_b=(P_{b,0}+y_i)\ \cup\ (P_{b,1}+y_{1-i}),\qquad b=0,1 ,
$$
where $P$ is the D matrix and addition of sets takes all pair
sums. Each $E_b$ gives attainable lengths including both boundary
joins, for a particular presentation at the $X$ side. Require for
both values of $b$ and all $3\le h\le71$ some $e\in E_b$ with
$e+h$ one of 16, 32, 64 or 128. On success there is a simple
dyadic cycle regardless of the choice at $X$.

For any failing test extend by $X$ with all possible matrices.
For each of the two twists at the $X$ to D join compute the same
union of sums using the two entries of each row of $X$ with
$E_0,E_1$. The two resulting sets must now work for $2\le h\le59$.
If this fails, extend by $W$ with all possible boundary rows in
both orders. Require the resulting set to work for $1\le h\le47$.
The fixed end at $Y$ remains unchanged throughout. Any failure
of this last test aborts.

Attainable lengths are stored as sets of bits. The C++ checker
retains lengths below 128, sufficient since $h\ge1$ and further
costs are nonnegative. To test all translations $h$, form the
union of copies of the mask shifted up by $128-P$ for
$P=16,32,64,128$. Bit $128-h$ in this union says exactly that
$P-h$ is attained for at least one target $P$.

There are 3,282 D matrices, 7,870 possible internal matrices and
14,205 different boundary rows up to interchange, with 1,430
retained. The numbers of placements tested at segment sizes
two, three and four are respectively
$$
                 9\,386\,520,\qquad 3\,179\,480,\qquad 2\,310\,880 .
$$
No case survives the last test.
