# One uncovered vertex with two links to a piece

Let $G$ be finite, simple, and cubic except for a vertex $w$ of
arbitrary degree at least two. Suppose every vertex but $w$ lies
on a pentagon, and $w$ does not. Use the $F,T,U$ pieces in
[MIXED.md](MIXED.md) on the vertices other than $w$, under the
assumption of no dyadic cycle. The local proof applies since all
pentagon vertices are cubic, and $w$ can be treated as a singleton
destination for external links.

**Claim.** Two links from $w$ to one piece imply a contradiction.
This includes the possibility that several different pieces each
have two links to $w$. For the case of no such pair see
[the singleton argument](../patch/SINGLETON.md).

A path between the two contacts in that piece would close via $w$
with length equal to its weight plus one. This excludes every row
containing three or seven, leaving only row 0 at $F$ or row 3 at
$T$. In particular there cannot be three links from $w$ to one
piece, since neither adjacency on the pentagon nor the same-rail
relation on the theta admits three pairwise related contacts.

Merge $w$ into **one** of the pieces with two links. Use the merged
piece as the start $v_0$ of the path in [MIXED.md](MIXED.md) with
the first link prescribed as follows.

* For $F$ label the pentagon $0,1,2,3,4$ in cyclic order and suppose
  $w$ is joined to 0 and 1. Start via the link at 2. A cycle closing
  at this piece must use one of the remaining contacts $3,4,w$.
  From 2 to 3 we can use row 3, with the direct edge, the long
  pentagon arc and the long arc extended through $w$ across edge
  $01$. From 2 to 4 we can use row 1 on the pentagon. From 2 to
  $w$ we can also use row 1 via $2,1,w$ or $2,1,0,w$.
* For $T$ use the labeling from [MIXED.md](MIXED.md), with
  $w$ joined to 1 and 2. Start via the link at 0. The remaining
  contacts are $3,4,w$. To 3 or 4 use row 2 in the theta. From
  0 to $w$ use row 5, with paths
  $0,5,1,w$ and $0,5,1,2,w$ and $0,5,3,4,6,2,w$.

The starting contact has its link since it is cubic and all other
edges within the merged piece were accounted for. The closing
choices work even if several links leave $w$, since at most one such
link is used by a cycle containing the prescribed first link.

Maximize the simple path with this start and the same turn rules as
before. No allowed exit can go to $v_0$ when $t\ge2$. Indeed the
closing row can be chosen among $1,2,3,5$, whereas the only possible
exception in the previous arithmetic list with any of those closing
rows has $t=2$, ruled rows 12 and closing row 1. Neither of the
first two positions can use row 1, since it requires a run of three
pentagons. All other exits lead to ordinary pieces, so the argument
in [MIXED.md](MIXED.md) applies verbatim to the endpoint for $t\ge2$.
In particular an exit to the predecessor then concerns an ordinary
pair of pieces.

It remains to check that $t=1$ cannot be maximal. Test any two links
from $v_1$ to $v_0$ including the prescribed first link, using the
displayed closing choices. The same row-pair test as before applies.
At $T$ entered through contact 0, or at $U$, no further link can
return to $v_0$ since the turn uses row 2. At $T$ entered elsewhere
the exit at 0 has the same property. At $F$ the two adjacent exits
at this first position have row 0, so either could return only via
row 5 at $v_0$. That choice occurs exclusively for a return through
$w$ in the second construction. If both exits did this, their
contacts and the incoming contact on $F$, together with $w$, would
give a square. Thus a fresh extension is always available, proving
the claim.
