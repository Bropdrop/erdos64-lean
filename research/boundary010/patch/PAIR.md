# Two adjacent uncovered vertices

**Theorem.** Let $G$ be a finite simple graph. Suppose that exactly
two vertices $X,Y$ lie on no pentagon, they are adjacent and each
has degree at least two. Suppose that every other vertex has degree
three. Then $G$ contains a simple cycle of length $2^k$, $k\ge2$.

This extends the [singleton proof](SINGLETON.md) to a second
uncovered vertex when the two are adjacent. Use the same
[MIXED](../shell/MIXED.md) pieces $F,T,U$, row numbers and path
rules on the covered vertices. Those pieces still partition the
covered set, since that local argument requires the upper degree
bound only on pentagon vertices. Suppose there is no dyadic cycle.

## Multiple links to the root

Call $X,Y$ together the root. For two links between the root and
a piece, there are two tests.

* With a shared root endpoint, a turn on the piece closes by adding
  one vertex. This leaves only row 0 or 3, as in
  [the parallel case](../shell/PARALLEL.md).
* With distinct root endpoints, add two vertices using $XY$.
  A turn of weight $2,3,6$ would make respectively a square,
  a pentagon covering $X,Y$, or an eight-cycle. Only row 5 remains.

In particular there are at most two such links per piece. A triple
in $F$ would have to use three pairwise adjacent contacts, and one
in $T$ would require three pairwise related by row 3 or 5, which is
impossible since these pairs form a square. There is no pair in $U$.

Suppose a piece has two such links. Merge just that piece with the
root and prescribe a first link out of the merged piece. Here is the
complete list up to symmetry. Use the labels of MIXED and number $F$
cyclically. The last column lists return contact and available row,
where $D$ stands for the extra menu $\{5,6,8,9\}$.

| Piece | Added links | First contact | Return options |
|---|---|---:|---|
| $F$ | $X0,X1$ | 2 | $3\mapsto3,4\mapsto1,X\mapsto1,Y\mapsto5$ |
| $T$ | $X1,X2$ | 0 | $3\mapsto2,4\mapsto2,X\mapsto5,Y\mapsto D$ |
| $T$ | $X1,Y4$ | 0 | $2\mapsto2,3\mapsto2,X\mapsto5,Y\mapsto5$ |

All listed weights are obtained by simple paths from the first
contact inside this merged graph. The [checker](pair.py) enumerates
them by extending paths one unused adjacent vertex at a time. The
first contact has its required external link by cubicity and the
exclusion of three links to the root.

Maximize a permitted path of distinct pieces starting with that
link. At length $t\ge2$ the ordinary closing rows in the table
always lift successfully. The only MIXED exception with closing
row 1, 2, 3 or 5 has ruled rows 12, impossible because row 1
requires at least three consecutive single pentagons. For menu
$D$ the same interval argument for $t\ge11$ applies, since the
gaps are at most three and $9-2\cdot5=-1$. For $2\le t\le10$
the checker tests all 88,569 ordered strings from SINGLETON with
this menu, finding no failures. Thus no exit can return to the
merged piece. The ordinary endpoint proof of MIXED applies.

At $t=1$ an exit with row 2 cannot return to the merged piece.
For ordinary closing rows use the parallel test, and for $D$ use
$3+5=8$. Thus $T,U$ always extend at this step. At $F$ both
permitted near exits would have to return via closing row 5,
since $2+6=8$ works for $D$. Such returns are possible only at
$X,Y$. But the two exit contacts in $F$ are nonadjacent, ruling
out a pair of links to the root by the tests above. This excludes
$t=1$ and finishes all cases of multiple links.

## At most one link from each piece to the root

Start a longest permitted path at the root, taking any first link.
There is one by the degree hypothesis. As in SINGLETON, $t\ge2$,
and at least one exit at the last piece must return to the root,
since otherwise the MIXED endpoint proof works. Only one such exit
exists. Use the actual closing weight 1 if its root contact agrees
with the departure contact and 2 otherwise. The latter uses the
edge $XY$. In either case the closure uses simple paths inside
distinct pieces, including the root.

For weight 2 the interval argument at $t\ge11$ still applies
since $2-2\cdot2=-2$. For $2\le t\le10$ the checker finds only
the following strings that could fail.
$$
   00,\quad 03,\quad 30,\quad 33,\quad
   0010,\quad 0020,\quad 0200 .
$$
For each it tests every simultaneous ordinary closure as in
SINGLETON, allowing either exit row at a theta. None can fail.
Thus a failure of weight 2 at a longest path requires the root
exit to be the only allowed exit besides links to the predecessor.

We first check that the proof against closing weight 1 is unaffected.
All reroutes in SINGLETON can change the final root contact, so they
need the following checks.

* If an ordinary exit also occurs, the joint list still gives
  $t=6$ with strings 001000 or 300100. The shorter ring for $s=4$
  uses the original root contacts. For $s=2$ the changed prefix
  of length five cannot fail at weight 2 by the displayed list.
  Nor can the new path of length six. Both paths of length six
  therefore return to their original departure vertex of the root,
  so the final ring of weights $1,2,3,2$ remains valid.
* When only the root exit is available, the switch for $t=2$
  keeps its root contacts. For $t>2$ the changed prefix in
  SINGLETON has length four or five and ends with row 2.
  Neither is in the weight-2 failure list. Neither is an extension
  of length five or six. Thus the contact-0 reroute works as before.

It remains to exclude weight 2 itself. Since no ordinary exit can
coexist, the last two rows must have the same constraints as in
the final section of SINGLETON. The penultimate piece is $T$ and
the last row is 0 or 2. This leaves only 30 and 0020.

* In 0020 switch the parallel link from the preceding theta to
  the last pentagon. The theta turn still uses contact 0, whereas
  the last turn becomes nonadjacent. Use the actual weight 2 in
  the root and take $2+2+2+6+4=16$.
* In 30 change the exit at the first theta from row 3 to row 2
  by using contact 0. This cannot return to the root, since the
  first theta already has its link there. Nor can this be a
  parallel link to the last piece. It gives another longest path
  of length two, starting with ruled row 2. Weight 1 has already
  been excluded, and no weight-2 failure starts with row 2.

This proves the theorem. For the exact finite checks run the
commands from [SINGLETON](SINGLETON.md) and also
`python3 research/boundary010/patch/pair.py`. The two exceptional
vertices are required to be adjacent. This argument leaves open
two separate uncovered vertices.

## Uncovered triangle

The same proof also allows **three** uncovered vertices forming a
triangle, each of degree at least three, and cubic vertices elsewhere.
Use the triangle as the root. Distinct root endpoints are still
connected by a single edge, so the two link tests and the exclusion
of triples are unchanged. In a merged piece with both links at $X$,
either of the other two root vertices plays the role of $Y$ at return.
The construction with links to two distinct root vertices is now
impossible. Such links require row 5, so taking its weight 5 and
the three root vertices along the two-edge route gives an eight-cycle.
The rest of the proof uses only the original departure vertex, the
availability of a first link and closure weights 1 and 2, all still
valid. Only one triangle vertex needs a neighbor outside the triangle
for this argument, so the degree condition on the triangle can be
weakened to that requirement.
