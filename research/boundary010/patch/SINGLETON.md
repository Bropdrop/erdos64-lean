# Overlapping pentagons with one uncovered vertex

**Theorem.** Let $G$ be finite and simple. Suppose every vertex
except $w$ has degree three and lies on a pentagon. Suppose $w$
lies on no pentagon and has degree at least two. Then $G$ has a
simple cycle of length $2^k$ with $k\ge2$.

This includes triangles and arbitrary overlaps of the pentagons.
We use the pieces, row numbers, turn rules and ordinary exit analysis
of the [mixed proof](../shell/MIXED.md). Under the assumption of
no dyadic cycle those pieces partition $V(G)\setminus\{w\}$, since
the local proof uses the degree bound only on pentagon vertices.
The [parallel case](../shell/PARALLEL.md) shows that $w$ cannot
have two links to a single piece. Assume from now on that it has
at most one per piece.

## Returns to the start

Regard $w$ as the initial piece $v_0$. Extend an arbitrary first
link to a longest permitted simple path $v_0,\ldots,v_t$ of pieces.
At $v_1$ no second link leads to $w$, so $t\ge2$. An allowed exit
at $v_t$ goes to the predecessor or to an earlier piece. If no
allowed exit goes to $w$, the ordinary exit proof in MIXED applies
unchanged. Thus at least one exit goes to $w$, and only one can.
Call this the singleton exit. An ordinary exit means an exit to
$v_s$ with $1\le s\le t-2$.

The singleton exit closes a ring with ordered rows $r_1,\ldots,r_t$
on the ordinary pieces, and weight one at $w$. Lifting is simple
because the path pieces and $w$ are disjoint and the two incident
links at $w$ are distinct. For $t\ge11$ the interval proof in MIXED
applies with closing minimum and maximum $l=u=1$, since then
$u-2l=-1\ge-2$. Hence $2\le t\le10$.

Here are the exact short checks, implemented in [singleton.py](singleton.py).
Generate the row strings from left to right. If the current trailing
run of single pentagons has length $j$, appending a pentagon gives
row 1 for $j\equiv2\pmod4$, row 0 otherwise. Appending either row 2
or 3 resets the run to zero. This includes all permitted paths,
using row 2 also for $U$. For each row list compute all sums starting
with zero and adding one possible vertex count per row. A singleton
closure adds one. An ordinary closure at $v_s$ uses the suffix
$r_{s+1},\ldots,r_t$ followed by row 0 or 1 if $r_s\le1$, or any
of rows 2 through 5 otherwise. Allowing extra rows even for $U$
only enlarges the cases tested.

Among $\sum_{t=2}^{10}3^t=88{,}569$ strings, singleton closure
misses all powers only for 4 strings at $t=2$, 24 at $t=5$ and 7
at $t=6$. We separate two cases.

## An ordinary exit is available too

At a pentagon, the regular and singleton exits use the same row.
At a theta we test either row 2 or 3 for the ordinary exit, even
if this changes $r_t$. Checking every ordinary closure described
above, the complete list in which **both** miss all powers is
$$
  r=001000\quad\text{or}\quad r=300100,\qquad
  s=2\quad\text{or}\quad s=4.
$$
In all four cases the ordinary closing row and last row are 0.

In particular $v_6$ is a pentagon with exits to $w,v_s$ at the two
neighbors of its arrival corner. The turn between those exits is
row 1. For $s=4$ take the shorter ring
$w,v_1,v_2,v_3,v_4,v_6,w$. At $v_4$ either pentagon row can be
used according to the actual contacts. The sum test gives a dyadic
length for both possibilities and either prefix. For example one
can take $1+5+2+3+2+3=16$ for prefix 001 and row 0 at $v_4$.
The checker verifies all four choices.

Now $s=2$. At $v_5$ try the other near exit, in place of the step
to $v_6$. Neither $v_4$ nor $v_6$ is possible, since all three are
single pentagons and there are no parallel links between these.
The prefix of five rows closes successfully at $w$. An ordinary
failure could only return to $v_1$ or $v_3$ at a single pentagon,
as verified by the same suffix test. Either would give a square
of single pentagons using $v_5,v_6,v_2$ and the return piece.
Such a square always lifts by the mixed proof. So the other near
exit gives a new piece $X$ and another longest path.

The new endpoint must again have a singleton exit and an ordinary
exit. Indeed it cannot have only a singleton exit besides links to
the predecessor. At $F$ there is no parallel link to $v_5$, and at
$T$ a parallel pair to $v_5$ would use opposite rails, leaving both
the same-rail and the contact-0 exits available. With incoming
contact 0 at $T$ or at a piece $U$ there are always two or more
exits besides the predecessor. The joint list now forces $X$ to be
another single pentagon with a near exit to $w$. The ring
$w,v_6,v_5,X,w$ has weights $1,2,3,2$, since at $v_5$ the two
outgoing corners are nonadjacent. This is a simple eight-cycle.

## Only the singleton exit remains

All other allowed exits would have to meet the predecessor. By the
parallel-link test there are just two possibilities.

* A final pentagon has row 0 and a parallel pair to a preceding
  theta. A row 1 exit cannot meet the predecessor.
* A final theta entered at a nonzero contact has the other contact
  on its rail linked to the predecessor, also a theta. The singleton
  exit is at contact 0 and gives row 2.

Thus $r_{t-1}\in\{2,3\}$ and $r_t\in\{0,2\}$. At $t=2$ the only
failing strings passing this test are 20 and 32. Switch to the
other parallel link. For 20 the preceding turn stays row 2 since
it uses contact 0, and the final turn becomes row 1. Use
$3+4+1=8$. For 32 the preceding turn changes from same-rail to
cross-rail, since the parallel pair uses row 5 there. The final turn
stays row 2. For preceding rows 4 and 5 use respectively
$3+4+1=8$ and $4+3+1=8$.

For $t>2$ the only remaining strings end in 30, seven at $t=5$
and one at $t=6$. At the preceding theta change the row 3 turn to
row 2 by exiting at contact 0. This link cannot meet the predecessor,
nor can it be another link to $v_t$. For each of those eight strings
the checker verifies that the changed prefix
$r_1,\ldots,r_{t-2},2$ lifts on returning to $w$ or to any ordinary
earlier piece. Hence contact 0 leads to a fresh piece and another
longest path. Its last row must be 0, 2 or 3 by the reset. Appending
any of these to the changed prefix now lifts on returning to $w$,
as checked for all eight prefixes. This contradicts the necessity
of a singleton exit at every longest path and completes the proof.

Run the following from the repository root.

~~~sh
python3 research/boundary010/patch/check.py
python3 research/boundary010/shell/mixed.py
python3 research/boundary010/patch/singleton.py
~~~

The finite tests certify only the arithmetic described above. The
graph reductions and use of the tests are written arguments.
