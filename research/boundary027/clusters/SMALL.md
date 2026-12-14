# Fewer shared positions at a triangle or a square

Let $G$ be a simple graph with a nonempty finite family of distinct
ten-cycles called faces. Two different faces are disjoint or meet
in exactly one edge and its endpoints. Each common edge belongs to
just two faces. On each face the shared edges are a subset of five
alternating slots. In the simple graph $H$ of face intersections
assume **minimum degree at least three**. Between zero and two slots
per face can be unused. Use the [signed labels](README.md) given by
the alternating colors of each face. No girth or degree hypothesis
on $G$ is needed.

**Theorem (computer-assisted).** If the union of the faces has no
simple cycle of length 4, 8, 16 or 32, then all of the following hold.

* Two adjacent vertices of $H$ have at most two common neighbors.
  If they have two, the two corresponding triangles cannot both
  be balanced.
* $H$ has no **chordless square**, of either parity.
* Every triangle in $H$ is unbalanced.
* Every diamond (a square with one chord) has just **two**
  edges leaving it, one from each end of the missing diagonal.
  These have distinct outside endpoints. No other triangle meets
  the diamond. On each face at an end of the missing diagonal
  the sole outside contact is in the middle slot of the shorter
  interval between the two internal contacts.

These conclusions leave open the possibility of isolated diamonds.
The chordless restriction in the second conclusion matters.

## How the local tests work

Use the [four-face result](../projection/README.md) to exclude
$K_4$. Its proof uses only the three slots shared inside those
four faces. For our other tests take a specified **induced**
subgraph of $H$ and consider the union of its faces. Mark the
common slots of that subgraph. A free slot in this proof is one
of the other slots. It need not be shared at all in $G$.

[check.py](check.py) uses the following complete representation.

1. At each face put the first specified neighbor in slot zero,
   and use the reflection making the second occur in slot one or
   two. Assign the other specified neighbors to any remaining
   slots. These choices are independent. For an extension of
   an already numbered square keep the original numbering.
2. Give each edge of the subgraph two distinct vertices,
   corresponding to the ends of its shared edge, numbered in
   traversal order at the alphabetically first face. The traversal
   order at the second face is the same or reversed according to
   a bit. These vertices are all distinct. Indeed a vertex on
   three faces would lie on two shared edges of one face or on a
   slot shared by three faces. Both are excluded. Coloring initial
   ends of slots zero, the bit is the signed label. Any other
   alternating coloring has the same sum on every circuit.
3. Keep a length-one edge between each of these vertex pairs.
   For a gap of $d$ slots cyclically between consecutive marks
   in one face, join the final vertex of the first mark to the
   initial vertex of the next by an edge of weight $2d-1$.
   Its interior is private to the arc in the selected union.
   Every simple cycle found in this smaller graph expands to
   a simple cycle of the sum of its edge lengths. The graphs
   tested have at least two marks per face, and the compressed
   edges neither repeat nor form loops.
4. Enumerate simple cycles up to weight 32 starting at their
   least vertex, never repeating vertices except to return.
   Reversal duplicates do not matter. Reject any weight in
   $\{4,8,16,32\}$. The positive weights permit pruning an
   unclosed path once it reaches 32.
5. For each 24-cycle record the set of arcs containing free
   slots that it traverses. For a free slot, its **support** is
   the collection of these records containing its arc. Records
   identical on all free slots can be merged. An additional face
   meeting this union in several slots must meet each 24-cycle
   in zero or at least two slots. Otherwise replace the unique
   slot on that cycle by the other nine edges of the additional
   face, giving a simple 32-cycle. A 24-cycle not traversing a
   given free slot avoids both of its endpoints because they
   have degree two in the selected union. This justifies the
   simplicity claim even with multiple contacts.

## Two or three triangles on the same edge

Suppose $a,b$ are adjacent. Their common neighbors are pairwise
nonadjacent by the $K_4$ exclusion. With two such neighbors $c,d$
we have a diamond. All $6^2\cdot 2^2\cdot 2^5=4608$ slot and
label assignments are tested. Of those avoiding a direct witness,
288 have one unbalanced triangle and 47 have two. In particular
two balanced triangles cannot share an edge.

With three such neighbors $c,d,e$, at most one of the three
triangles can be balanced. By relabeling we may assume $abd$
and $abe$ are unbalanced. The test tries all $12^2\cdot2^3$
slot orders and the $2^5$ labelings with these two constraints.
None of these 36,864 cases survives.

## A chordless square

Let $abcd$ in order be such a square. By the [two-arc lemma](README.md)
it must be balanced, since an unbalanced square gives a simple
32-cycle. The test enumerates all $2^4\cdot2^4=256$ assignments,
regardless of parity. It leaves eight. In each the following hold.

* Every free slot has nonempty support. No outside neighbor of
  the square can meet only one of its vertices.
* No free slot of $a$ has the same support as a free slot of $b$.
  Thus an outside neighbor cannot meet just $a,b$ on the square.
  By naming the square in either direction from any starting
  point this rules out all adjacent pairs.
* Call two positions near if they are consecutive in the cyclic
  order of five slots, and far otherwise. The two square positions
  are near or far together at opposite corners, and at least one
  pair of opposite corners has near positions.

Suppose an outside vertex $e$ meets four or three square vertices.
In the latter case name them $a,b,c$. Keep the numbered square.
Choose any of the three free slots at each contact, independently,
and any normalized slot order on $e$. Try all new labelings except
ones violating the exclusion of adjacent balanced triangles. With
four contacts the two-triangle test is used cyclically on the
four triangles through $e$. With three contacts it applies to
$abe,bce$. For four contacts all 46,656 tested assignments give
a direct witness. With three contacts, 54 of 7,776 remain.

In the three-contact case the five faces also give a second
chordless square $aecd$. Take a neighbor $f$ of $d$ outside
these five vertices, available by minimum degree. It cannot
meet both $b,e$, since then $b,e$ would have $a,c,f$ as common
neighbors. If it meets $b$ but not $e$, then on $aecd$ it must
meet both $a,c$, since a single contact and just two adjacent
contacts are forbidden. But then it meets all four vertices of
$abcd$, already impossible. The reverse argument rules out
meeting $e$ but not $b$. Hence $f$ meets exactly $a,c,d$ among
the five. For every one of the 54 surviving assignments the
checker tests every possible triple of free slots on $a,c,d$.
Some 24-cycle traverses exactly one of the three slots. The
support rule above gives the required contradiction.

Therefore every neighbor outside any chordless square meets just
two opposite corners. In particular opposite corners have identical
open neighborhoods in $H$. To finish, put $X=N(a)=N(c)$. By the
original square $b,d$ are nonadjacent and every other member of $X$
is disjoint from $b,d$ by the outside-neighbor rule. For any
$x\in X$ other than $b$, we thus have a chordless square
$a,b,c,x$, giving $N(x)=N(b)=Y$. This proves independence of
$X$ because adjacent vertices cannot have equal open neighborhoods.
The same reasoning from $b,d$ gives independence of $Y$ and
$N(y)=X$ for all $y\in Y$. In particular $X,Y$ are disjoint,
each with at least three vertices, and form a complete bipartite
component.

At some vertex of $X$ a pair of slots toward $Y$ is far since
three slots cannot all be pairwise consecutive. For the same
pair of vertices of $Y$ the slots are far at **every** vertex
of $X$, by the opposite-corner test on the chordless squares.
Each pair of $X$ positions at either of those vertices of $Y$
must then be near. This is impossible for three positions.
This argument uses the entire square test, including the
exclusion of *unbalanced* chordless squares. It does not assume
that three two-edge paths have the same parity by pigeonhole.

## Excluding balanced triangles at minimum degree three

Suppose $abd$ is balanced. Its two-arc cycle has length 24.
Every outside neighbor must touch exactly two of the three
corners, by the 32-cycle extension and the $K_4$ exclusion.
Each corner has an outside neighbor by minimum degree. Thus
at least two different pairs of corners have such neighbors.
Name them $c$ on $ab$ and $e$ on $ad$. These two are nonadjacent
or $b,c,e,d$ is a chordless square. We have a five-face union
with three triangles $abc,abd,ade$ of which the outer two must
be unbalanced. The 27,648 choices of slot orders and signs
with these parities give 35 cases without a direct witness.
In each, every free slot of $c$ has nonempty support.

Take a neighbor $f$ of $c$ outside these five vertices.
If $f$ meets $abd$, it must meet two corners and these cannot
be $a,b$ or $a,d$ by the common-neighbor bound on those edges.
If it meets $b,d$, then $c,f,d,a$ is a chordless square.
So it misses $abd$. It also misses $e$ or $c,f,e,a$ would be
a chordless square. Now it touches only $c$ among the five,
contrary to the last support test. This proves the theorem.

## The fan of three unbalanced triangles

Continue with the same five-face pattern with triangles $abc,abd,ade$,
this time all unbalanced. The neighbors of $a$ in this pattern
induce the path $c,b,d,e$. Only two of the 27,648 assignments
avoid direct witnesses. They have the following properties.

* At $a$, the slots for $b,d$ are far. At least one of the pairs
  $b,c$ and $d,e$ is near there.
* The supports of all free slots of $c$ are nonempty and none
  equals the support of any free slot of $a$ or $b$.

Take a neighbor $f$ of $c$ outside this pattern. It cannot meet
both $a$ and $b$, since $ab$ already has common neighbors $c,d$.
If $f$ meets $d$, the four-cycles $c,a,d,f$ and $c,b,d,f$
both require chords. Since $c,d$ are not adjacent, the chords
must join $f$ to both $a$ and $b$, impossible.

If $f$ meets $e$, the four-cycle $c,a,e,f$ requires $af$.
Thus $f$ does not meet $b$, and $c,b,d,e,f$ induce a five-cycle
on the neighbors of $a$. Each four consecutive vertices on
this five-cycle, together with $a$, give the same five-face
pattern with three unbalanced triangles. Every edge of the
five-cycle can serve as the middle edge of the four-vertex
path. The first property therefore makes its endpoints far
on $a$ for every edge, contradicting the near pair required
by that same property.

So the neighbors of $f$ among the five are $c$ alone, $c,a$
or $c,b$. The second property rules out each possibility by
the 24-cycle support test. Hence this induced fan cannot occur.

## The exact exits from a diamond

Return to $a,b$ with two common neighbors $c,d$. The two triangles
are unbalanced. Among the 47 assignments above, 29 have every
free slot traversed by some 24-cycle. In each of the other 18
the only exceptions are one slot each at $c,d$. Specifically the
two internal contacts there are at slots zero and two in our
normalization, and the exception is slot one.

Suppose $a$ has an outside neighbor $e$. It must meet another
vertex of the diamond since all free slots at $a$ have nonempty
support. It cannot meet $b$ by the common-neighbor bound. It
cannot meet both $c,d$ or $c,b,d,e$ would be a chordless square.
If it meets just $d$ besides $a$, this gives precisely the
excluded fan. Interchanging $c,d$ handles the other choice.
Thus $a$ has no outside neighbor, nor does $b$ by symmetry.

An outside neighbor of $c$ cannot meet $d$, by the chordless
square exclusion on these two vertices, $a$ and the outside
neighbor. It can therefore attach only to a free slot with
empty support. Since $c$ needs an outside neighbor, the diamond
has one of the 18 assignments and exactly one outside contact
at $c$, in slot one. The same holds at $d$ with a different
neighbor. The asserted absence of any other triangle meeting
the diamond now follows from this list of incidences.

From the repository root run both checks

~~~sh
python3 research/boundary027/projection/check.py
python3 research/boundary027/clusters/check.py
~~~
