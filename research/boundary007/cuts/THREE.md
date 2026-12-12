# Exact selection at three links and the six ways to identify their ends

These are written arguments. The first is an exact test for one matching
supported on the specified cut. The second uses ordinary global order
minimality and is independent of degree regularity.

Let $G$ be a finite simple graph. The only edges between $X$ and $Y$ are
three independent links $x_i y_i$, indexed by $I=\{1,2,3\}$. Each link
is outside all triangles because a cycle must cross evenly. Thus every
nonempty subset is admissible. A crossing simple cycle uses exactly two
links. For a pair $e=\{i,j\}$ write $A_e,B_e$ for the sets of lengths of
simple internal paths between the corresponding two terminals in $X,Y$.
They may be empty. A crossing cycle of type $e$ has length $a+b+2$ for
$a\in A_e,b\in B_e$, and every such pair of paths gives a simple cycle.

## A table that decides all seven selections

Call a pair of paths **clean** if the two paths do not both contain
the respective terminals of the remaining link. Thus the unused link
is not a chord of the resulting cycle. For each $e$ form four flags,
taking the union over **all** powers $P=2^k$ with $k\ge2$.

| Flag | Length test | Restriction |
|---|---|---|
| $O_e$ | $a+b+1=P$ | any paths |
| $E_e$ | $a+b=P$ | any paths |
| $O'_e$ | $a+b+1=P$ | clean paths |
| $E'_e$ | $a+b=P$ | clean paths |

These tests can use ordinary spectra and spectra avoiding one vertex.
For example to test $E'_e$ use the union of the sums with the third
terminal forbidden on the left and those with it forbidden on the
right. There is no requirement to avoid that terminal on both sides.

**Theorem.** Some nonempty subset of the links defeats every positive
gap witness if and only if at least one of the following tests succeeds.

1. Some $i$ is in no pair flagged $O$. Take just link $i$.
2. Some pair $e$ has $E_e$ false and every *other* pair has $O'$ false.
   Take exactly the links in $e$.
3. Every $E'$ is false. Take all three links.

Indeed a witness for $S$ must use $r=|S\cap e|\in\{1,2\}$ selected
edges. Its length is $P+r$ and the unused link must not be a chord if
selected. Conversely, such a cycle has exactly gap $r$, since $r<P$.
It gives a cyclic enumeration satisfying the project's no-chord
condition by cutting at an unselected cycle edge. For a singleton only
the incident pairs with $r=1$ matter. For a pair selection the same pair
has $r=2$, and the two other pairs have $r=1$ with their unused link
selected. For the full selection $r=2$ and cleanliness is necessary.
This lists all possible witnesses in both directions. No order or
minimum degree assumption is used in the test.

In an ordinary smallest counterexample all three tests must fail by
[simultaneous contraction](../../../Erdos64/MatchingObstruction.lean).
Hence at least two pairs have $O$, and at least one has $E'$.
If no pair has $O'$ then **all three** pairs have $E$. If just one
pair has $O'$ it must itself also have $E$. This accounts for even
witnesses even when singleton tests all fail.

## A rectangular obstruction from rewiring

Make a three by three Boolean matrix. Its row $e$ is a terminal pair
in $X$, and its column $f$ is a terminal pair in $Y$. Put a one if
some $a\in A_e,b\in B_f$ have dyadic sum $a+b\ge4$, realized by paths
that do not both use their respective third terminal.

**Theorem.** In an ordinary smallest counterexample this matrix contains
a full row, a full column, or an all-one two by two submatrix. In
particular it has at least three ones. Its diagonal consists of the
three $E'$ flags.

To prove this, remove the links. Identify the terminals on the two
sides in **any** bijection, simplifying duplicated edges. There are no
loops and the order drops by three. The endpoints in each triple have
internal degree at least two. No pair of labels may be adjacent on
both sides under the *original* labeling, since that would give a
four-cycle with the original links. Therefore the total number of
internal edges of the two triples is at most three. At least one
triple has at most one edge. Under **every** bijection at most one
edge can be duplicated, so each merged vertex has degree at least
$2+2-1=3$. Other degrees are unchanged.

A forced simple dyadic cycle in the smaller graph must use both sides.
Label each of its edges by a side supplying it, choosing either label
for any duplicated edge. If a single side supplied the whole cycle
it would already occur there, since that side embeds injectively.
The number of changes of label is positive and even. They occur at
distinct identified terminals, so there are exactly two. Cutting there
gives two simple paths, and the third identified vertex cannot occur
on both. Thus each bijection hits a one of the matrix.

Index a terminal pair by its omitted label. Then the six terminal
bijections induce all six permutations of the pairs. The zero entries
therefore have no perfect matching. By Hall's theorem some $r$ rows
have zero entries in at most $r-1$ columns together. The complementary
columns give an all-one $r$ by $4-r$ rectangle, as claimed.

A full row or column can meet every permutation, so the conclusion
does not require all nine entries. A stronger nine-pair result in the
[deficit-two minimum](../rooted/README.md) uses different hypotheses.
No argument here forces an arbitrary graph to possess a three-edge
matching cut.
