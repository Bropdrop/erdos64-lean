# Matching residual equations to switches

This is a written selection theorem for the [terminal formulation](../../../docs/TERMINAL_SELECTION.md).
It gives local certificates for one selection escaping all witnesses
and restrictions in the case of equality. The conditions are necessary
for a hypothetical minimum. No argument here forces one of the
certificates to exist in every graph.

## Setup

Fix a nonempty preselected matching $R$ and $q$ disjoint auxiliary
nonempty blocks $M_i$, also disjoint from $R$, whose union with
$R$ is an admissible matching. Let
$I=\{1,\ldots,q\}$. Use **deletion** indicators. For $Y\subseteq I$
the selection is
$$
 S(Y)=R\cup\bigcup_{i\in I\setminus Y}M_i .
$$
First consider $R$ meeting at least $t-1$ terminal incidences counted
by **edges** as in the terminal formulation. Only cycles need be
considered. This also works in an ordinary minimum counterexample.

* For every witness for $R$ alone form its mark $B\subseteq I$ of blocks
  containing a used edge or a chord. Let $\mathcal B$ be the family of
  these marks. Each such witness survives precisely when $B\subseteq Y$.
  Set $h=\min_{B\in\mathcal B}|B|$. If the family is empty, $R$ itself
  escapes. If it contains the empty set, every selection is blocked.
* For a cycle $C$ of length $P+g$ with $P\ge4$ its lower dyadic power and
  $0<g<P$, put $b=g-|E(C)\cap R|$ and $m_i=|E(C)\cap M_i|$.
  Only $b>0$ can contribute a new witness. Record the row
  $u=(m_i/b)_{i\in I}$. Equal normalized vectors are one row, even
  when supplied by different cycles. A witness using this row satisfies
  $\sum_{i\notin Y}u_i=1$. Its chord test must still hold. A row is
  **active** at $Y$ if at least one actual witness uses it there.

These statements use nonnegative entries throughout. In particular,
any witness with residual zero already witnesses $R$ when all the
auxiliary blocks are removed. Define **coverage** to mean that every
$Y$ contains a mark or has an active positive row. The matching theorem
requires coverage in a global minimum.

### When paths are still possible

The same arguments apply to the combined path and cycle family for
any nonempty $R$. For a terminal path $W$ use its length plus two
in place of the cycle length when defining the lower power, gap and
residual. Use only the allowed gaps $1\le g\le P-3$. The requirement
that endpoint classes be distinct degree-two vertices already implies
that at least two such vertices remain. In the quotient of the full
selection the deficit is $t-d$, so this also enforces $d\le t-2$.

For an $R$-alone path witness, in addition to used edges and chords,
mark every block whose selection would disqualify either endpoint.
A selected edge joining an endpoint to a nonterminal changes its class
to degree at least three. Joining it to the other endpoint identifies
the two classes. Joining it to a third terminal leaves a degree-two
class and is harmless unless the used-edge or chord test applies.
The first and last path edges are already accounted for as used edges.
Since all switches together form a matching, these endpoint effects are
individual and cannot be repaired by more selections. Thus a zero-residual
path survives exactly when its mark is deleted. The same normalized
row can now be supplied by either kind of witness.

## A local certificate for escaping every witness

Start with **any** deletion set $Y$. Choose a list of distinct positive
rows containing all rows which can be active at any $Y'\supseteq Y$.
One can overestimate it. For example, rows with
$\sum_{i\notin Y}u_i<1$ can be discarded. Chord, endpoint or subset-sum
tests can prune further if applied to all possible continuations.
Make a bipartite graph with these rows on the left and $I\setminus Y$
on the right. Join $u$ to $i$ when $u_i>0$. Let $\nu$ be its maximum
matching size.

**Theorem.** Under coverage, for at least one $B\in\mathcal B$ every
block of $B\setminus Y$ can be assigned a different adjacent row.
In particular,
$$
  \nu\ \ge\ h_Y:=\min_{B\in\mathcal B}|B\setminus Y|.
$$
In fact the following adaptive procedure must work for **every** choice
it makes.

1. If the current deletion set contains a mark, stop.
2. Find an active positive row $u$. If there is none, the current
   selection escapes.
3. Delete **any** one remaining block $i$ with $u_i>0$ and repeat.

The active row has remaining sum one, so such an $i$ exists. Immediately
after deletion its remaining sum is strictly less than one, and it can
never return. Consequently the successive pairs $(u,i)$ form a matching.
There can be at most $\nu$ further deletions. Under coverage the procedure
must therefore reach a mark, proving the theorem.

For a certificate it suffices to exhibit, for each $B$, some subset of
$B\setminus Y$ with fewer possible neighboring rows than blocks. Hall's
theorem rules out the required assignment. One simpler certificate is
a vertex cover of the support graph with fewer than $h_Y$ vertices.
Given either certificate, at most $\nu+1$ successive queries for actual
witnesses suffice to **find** one escaping selection. This count concerns
queries only. Finding all eligible rows or proving that a query has
no witness may itself be expensive.

For example, take marks $\{1,2\}$ and $\{3,4\}$, and just two rows
with supports $\{1,2\}$ and $\{3,4\}$ respectively. This passes the
gross count $2=h$ and has rank two, but neither mark can be matched.
There is no coverage regardless of the positive weights on those supports.
This is an example about equations, without a graph realization claim.

## Every maximum matching image must contain a mark

Use the same support graph, including any allowed overestimate.
Suppose coverage holds. Then **every** size-$\nu$ matching has
right-side image containing $B\setminus Y$ for some actual mark $B$.
If $\nu=h_Y$ then it must equal $B\setminus Y$, with $B$ attaining
the minimum.

Here is a proof together with an arithmetic refinement. By König's
theorem take a minimum vertex cover consisting of rows $A$ and
columns $C$, with $|A|+|C|=\nu$. Write $J=I\setminus(Y\cup C)$.
Every maximum matching covers every vertex of the cover and uses
exactly one cover vertex per edge. Thus its image is $C\cup T$, where
$T$ is an image of an injection $f:A\to J$ supported by the rows.
Conversely fix the matching edges covering $C$ in one maximum matching.
Those edges avoid $A$, so any such injection extends them to a maximum
matching.

Start the procedure with $Y\cup C$ deleted. No positive row outside
$A$ can be active now or later. Given the injection $f$, always delete
$f(u)$ when row $u$ is chosen. It is still available because $f$ is
injective. The procedure can only stop at a mark under coverage,
and it never leaves $Y\cup C\cup T$. Hence this set contains a mark.
If $\nu=h_Y$ then $|C\cup T|=h_Y$, so reaching the mark requires the
entire image. Every run starting with $Y\cup C$ must then use every
row of $A$ exactly once.

A **single** maximum matching and a vertex cover of the same size
therefore give a certificate when the matching's image misses at
least one column of each $B\setminus Y$. The construction gives an
escaping selection after at most $|A|+1$ queries even when $\nu>h_Y$.
For example, use just the mark $\{1\}$ and one row supported on
$\{1,2\}$. This mark is matchable, but the maximum matching using
column 2 fails the containment test.

In particular for $Y=\varnothing$ and $\nu=h$ all maximum matching images occur as
actual minimum marks. They obey the basis exchange property. To see
this, take maximum matchings with images $T_1,T_2$. Starting at any
column of $T_1\setminus T_2$, follow their symmetric difference.
The alternating path must finish at a column of $T_2\setminus T_1$,
since otherwise it augments one matching. Exchanging along the path
gives another maximum matching image. This does not require every
minimum mark to be such an image.

## Weighted multiplicity at equality

Write each row in $A$ over a positive integer denominator $b_u$ with
nonnegative integer numerators $m_{ui}$. In the equality case above,
$$
 \boxed{\displaystyle
 \sum_{f:A\hookrightarrow J}\ \prod_{u\in A}m_{u,f(u)}
       =\prod_{u\in A} b_u .}
$$
The left side is the rectangular permanent of the numerator matrix
on $A\times J$. An unsupported injection contributes zero. The
identity is independent of how the row fractions are scaled.

To prove it, use the procedure starting at $Y\cup C$ and fix a
deterministic choice of active row at each step. Randomly delete a
remaining column $i$ with probability $m_{ui}/b_u$. This is a probability
law because the row has remaining sum one. Each run gives a supported
injection, and each such injection determines exactly one run by the
prescription above. Every row in $A$ is used once, giving the formula
by summing the probabilities. When there are exactly $h$ rows at the
start and $Y=\varnothing$, take $A$ to consist of every row and
$C=\varnothing$.

A cheap test uses only parity. For $M=(m_{ui})_{A\times J}$,
$$
   \det(MM^{\mathsf T})\equiv\prod_{u\in A}b_u\pmod 2 .
$$
Indeed Cauchy–Binet gives the sum of squares of maximal minors. Modulo
two each determinant equals its permanent and each square equals its
base. For actual rows from singleton edge switches the entries of $M$
can be taken as
zeros and ones, with denominators equal to the positive residual gaps.
If all these denominators are odd, this row Gram matrix must be
nonsingular over the two-element field.
For cut blocks, first dividing both numerators and denominator by common
factors can make the parity test stronger.

## The residual polynomial and overlapping supports

Keep the equality assumption $\nu=h_Y$ and the same cover and
matrix. With variables $z_i$ indicating further deletions in $J$, take
$$
 F(z)=\prod_{u\in A}\left(1-
        \sum_{i\in J} u_i(1-z_i)\right).
$$
Replace every positive power of a variable by its first power. The
result is exactly
$$
 \sum_{f:A\hookrightarrow J}
       \prod_{u\in A} u_{f(u)} z_{f(u)}.
$$
Indeed $F$ is zero on all binary vectors of weight below $|A|$.
Such a deletion cannot yet uncover a mark, so an active row in $A$
forces a zero factor. All coefficients of degree below $|A|$ therefore
vanish by induction, evaluating at the indicator of each set of
variables after handling its proper subsets. Only choices of distinct
columns in every factor contribute the top degree. This gives a second
proof of the weighted identity by putting every $z_i=1$.

The coefficients on the right are nonnegative. For $Z\subseteq J$
we obtain an exact constraint on the **equations**, ignoring their
chord and endpoint filters:
$$
 \text{some }u\in A\text{ has }\sum_{i\in J\setminus Z}u_i=1
 \quad\Longleftrightarrow\quad
 \text{there is no supported injection }A\hookrightarrow Z .
$$
The identity holds even for deletion sets large enough to have
uncovered a mark. For example a column belongs to every injection
image if and only if an individual row has coefficient one there,
by taking $Z$ to omit just that column.

**Unit numerators.** Suppose each $u$ has a common weight $1/b_u$
on its support $L_u\subseteq J$, where $b_u$ is a positive integer.
Every injection image $T$ must satisfy
$$
 |T\cap L_u|\ge |L_u|-b_u+1\quad\text{for every }u\in A.
$$
Otherwise choose $b_u$ elements of $L_u$ outside $T$. Removing only
those elements from $J$ gives a set $Z$ still containing $T$, but the
row equation holds, a contradiction.

In particular, if for each $u$ the other rows admit a supported
injection **outside** $L_u$, the supports must be pairwise disjoint.
Indeed adding one element of $L_u$ to such an injection gives
$|T\cap L_u|=1$. Thus $b_u\ge |L_u|$. The opposite inequality follows
because $u$ is used on every run and therefore reaches its quota.
Now the weighted identity says that the number of injections equals
$\prod_u|L_u|$, the number of all functions choosing one supported
column per row. An overlap would permit a function using the same
column twice. The outside-injection hypothesis holds, for example,
if every row has at least one column that belongs to no other row.

**Scope of equality.** The permanent and polynomial identities only
need all active positive rows up to the stage immediately before the
first possible mark, since the equality-case run reaches that stage
using all rows in $A$. In contrast the claim that a maximum matching
image actually contains a mark needs a row list valid throughout the
procedure, including the query at its last deletion. A list obtained
only from the top $h$ selection sizes need not suffice for that claim.

## A stronger parity test on column types

Put $k=|A|$, and reduce the numerator matrix $M$ on $A\times J$ and the
denominator column $b$ modulo two. A **column type** is a nonzero vector
appearing as a column, irrespective of multiplicity.

**Theorem.** At equality, if $\mathbf1+b$ lies in the column space of
$M$, there are exactly $k$ column types and they are linearly independent.
In particular this holds when every denominator is odd. In that case
**each type occurs an odd number of times**. The test only requires
binary linear algebra on the original matrix.

For any column subset $Z\subseteq J$ let $M_Z$ be the corresponding
submatrix. Evaluate the residual polynomial on the indicator of $Z$,
multiply by $\prod b_u$ over the integers and reduce modulo two.
As in the Gram test, Cauchy–Binet identifies the sum of weighted
injections into $Z$ with the determinant below. Thus
$$
 \det(M_Z M_Z^{\mathsf T})=1
 \quad\Longleftrightarrow\quad
 M\mathbf1_Z=\mathbf1+b+M\mathbf1.
$$
Indeed each cleared factor on the left of the polynomial identity
must be odd. The vector on the right is in the column space under
the hypothesis. Hence some $M_Z$ has rank $k$.

For every set of $k$ independent columns the determinant is one,
so all bases of columns have the same vector sum. Fix a basis and
take any nonzero column outside it. In its expansion pick a basis
element with coefficient one. Replacing that element by the extra
column gives another basis. Equality of the sums makes the new
column identical to the element replaced. This proves the count.
When all $b_u$ are odd, the basis sum equals the sum of **all** columns.
Independence of the types forces every nonzero type to have odd
multiplicity.

For example take every triple of four columns as a mark, with
$$
 M=\begin{pmatrix}
  1&0&1&1\\ 0&1&1&0\\ 0&0&0&1
 \end{pmatrix},
 \qquad b=(3,1,1)^{\mathsf T}.
$$
Use the row equations themselves as the only positive witness tests.
The matching size and $h$ are both three and every maximum image is
a mark. The three rows have distinct representatives on the three
required layers. For selection sizes four, three and two take
$\{1,2,3,4\},\{1,3,4\},\{1,4\}$ for rows one, two and three
respectively. The total permanent is $3=3\cdot1\cdot1$.
But there are **four** nonzero column types. Coverage fails, as can
also be seen by deleting only column four. The column test can thus
detect an obstruction even when the total permanent test passes.

### Graph consequence for odd residuals

Suppose the rows of $A$ are from actual cycles or terminal paths,
the blocks in $J$ are individual edges and all $b_u$ are odd, using
their original zero-one numerator rows. Let $G$ denote the underlying
graph. Form a multigraph $L$ by shrinking the components of $G-J$
and retaining the edges $J$, with loops and parallel edges allowed.
Here $G-J$ deletes just those edges, even when other blocks were fixed
or removed from the selection. If paths are in use, additionally
identify the component vertices containing terminals to one vertex.

**Then $L$ contains at least $k$ pairwise edge-disjoint odd cycles**,
counting loops as cycles of length one. In fact every nonzero column
type supports such a cycle by itself.

For each row, the edges of $J$ used by its witness have even degree
at each vertex of $L$. This follows by projecting its traversal,
which closes even in the path case by the terminal identification.
Hence at each vertex the sum of the incident columns over the
two-element field is zero, counting loops twice. By the independence
proved above, each nonzero column type separately has even degree
there. Its edges therefore split into cycles, and their total number
of edges is odd. One cycle is odd. Different types have disjoint
edge sets.

In particular any set of edges whose removal makes $L$ bipartite must
have size at least $k$. If $L$ is loopless, at least $3k$ columns
are required. These are obstructions to **tight** rank with the
stated parity. They do not assert such parity in all graphs.

## How many original witness marks are required?

In the full equality setting, put $k=|A|$. The number of distinct
marks achieving $h_Y$ is at least the number of different images of
supported injections from $A$ to $J$. When all numerators are zero or
one this is at least
$$
 \left\lceil\frac{\prod_{u\in A} b_u}{k!}\right\rceil ,
$$
because at most $k!$ injections have a given image. Thus a shortage
of *original* witnesses can also give a contradiction after the
positive residual count has met its lower bound.

If every row on $J$ has the same full support and unit numerators,
write $p=|J|$. The denominators are precisely
$p,p-1,\ldots,p-k+1$, each used once. Indeed at step $j$ from zero
the active row must take the sum of the $p-j$ remaining entries to one.
All $\binom pk$ images occur, so at least this many original marks are
necessary. The numerical statement is attained for abstract equations
by taking $C=Y=\varnothing$, including all $k$-element marks and these
$k$ rows. Smaller deletion sets are then covered by the rows and the
rest by the marks.

The case $p=k$ can occur for actual cycle selections in graphs having
dyadic cycles elsewhere. Take the [ring from packet 007](../../boundary007/cuts/BARRIER.md)
with $d$ links, $d\ge4$ a power of two larger than $2k$. Preselect $d-2k$
links. Pair the other links into $k$ auxiliary blocks. All these sets
are matching cuts. Every cycle meeting a link traverses every link
and has length between $2d+1$ and $3d+2$, with all these lengths
attained. There is no selected chord. Every original witness therefore
marks all $k$ blocks. When $j>0$ blocks are selected, the witnesses
are exactly the crossing cycles of length $2d+(d-2k)+2j$, and every
one has normalized row $(1/j,\ldots,1/j)$. Thus $q=h=\nu=k$ and the
permanent identity is sharp for arbitrarily many switches. This tests
the cycle equations, without claiming a minimum counterexample or a
type R or C realization.

## Arithmetic regression

Run `python3 research/boundary008/layers/check.py` from the repository
root. The script directly tests coverage on binary points with a positive
row active whenever its equation holds. It enumerates nonempty antichains
of nonempty marks and every subset of the following possible distinct
rows, normalizing integer fractions to lowest terms. The denominator
must be attainable by a subset of the numerator entries.

| Switches | Allowed entries | Distinct rows | Systems | Covered | Covered at equality |
|---:|---|---:|---:|---:|---:|
| 2 | 0, 1, 2 | 10 | 4,096 | 3,735 | 886 |
| 3 | 0, 1 | 12 | 73,728 | 67,938 | 3,504 |

Maximum images are computed by extending partial matchings one row
at a time. The checker verifies mark containment. At equality it
enumerates every minimum cover, checks the weighted identity by
listing injections, tests the parity constraints and compares every
column subset with the equation criterion. These are synthetic
systems for testing the arithmetic. They do not stand for a finite
graph classification or a Lean verification.
