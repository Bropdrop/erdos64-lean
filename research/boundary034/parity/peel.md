# Removing the degree lower bounds and an odd-cycle consequence

Consider a finite simple bipartite graph with $u$ columns, $v$ rows
and $m$ incidences. Allow **all** column degrees and row degrees from
zero through three. Assume
$$
                         K=2u+v-m\le4 .
$$
Exclude four-cycles, eight-cycles and a doubled nonempty simple graph
of total degree deficit at most two with columns as branch vertices
and rows as middle vertices. Write *high* for a column of degree at
least four.

**Theorem (computer-assisted).**

* If $u\ge10$, repeatedly deleting rows of degree at most one and
  columns of degree at most two, clearing the low-degree rows before
  each column deletion, leaves a nonempty graph with $K=4$ and at
  least two high columns.
* If $u\ge9$, the original graph has at least two high columns.
  If $u\ge8$, it has at least one.
* If **every row has degree three** and $u\ge4$, the peeling also
  leaves a nonempty graph with $K=4$ and at least two high columns.
  In particular the original graph has minimum column degree
  at least two, since deleting a lower degree column would decrease
  $K$ strictly.

Both [the preceding check](unique.md) and the small
[reverse enumeration](peel.cpp) below are used. In particular this
does not give a general lower bound $K\ge5$ at arbitrary degrees.

## Consequence for the global minimum

Let $H$ be a least-order nonempty dyadic-free graph with total degree
deficit at most two, breaking ties by edge count. Such a graph would
exist if Erdős 64 failed. By the [prescribed-edge reduction](../../boundary007/rooted/README.md)
and the [small-order bound](../../boundary012/parity/MINIMUM.md),
$H$ has order at least nine, has two terminals of degree two and all
other vertices have degree at least three. Every bipartite subgraph
satisfies the cycle and doubling exclusions above. Indeed a doubled
graph would lift a dyadic cycle from a strictly smaller graph of
deficit at most two.

**Corollary (written proof).** At arbitrary degrees, deleting a
terminal $x$ and **any** other vertex $b$ leaves an odd cycle.
This consequence needs only the earlier orientation tests.

Suppose $H-\{x,b\}$ has a bipartition $A,C$ with $|C|\ge |A|$.
At most one terminal remains, so in case of equality choose $C$
free of terminals. Use $A\cup\{x,b\}$ as columns and $C$ as rows.
Keep all incidences in $H$ at each row, trimming to three
arbitrarily if needed. With $T_C\le1$ the number of terminals
in $C$ we have
$$
                  K=4-2(|C|-|A|)+T_C .
$$
If the difference is at least two, $K\le1$ and there are at least
two columns. The [first orientation test](../../boundary012/parity/TWO_DEFICITS.md#the-orientation-test)
is impossible under the exclusions. If the difference is one,
$K\le3$ and $u=|A|+2\ge5$ since $|H|\ge9$.

At equality $K=4$ and $u\ge6$. Both neighbors of $x$ cannot lie
in $C$ since placing $x$ in $A$ would make $H-b$ bipartite, contrary to
the [single-vertex exclusion](../../boundary012/parity/MINIMUM.md).
Hence column $x$ has degree at most one. Remove it, keeping all
rows. This reduces $K$ to at most three and leaves at least five
columns.

In both remaining cases the [pair-design argument](../../boundary012/parity/TWO_DEFICITS.md#the-exception-to-finding-two-separated-columns)
gives two columns sharing no row, even allowing row degrees zero
and one. The second orientation test again contradicts the
exclusions.

**Corollary (computer-assisted).** If $H$ has at most one vertex
of degree above three, deleting **any two vertices** leaves an odd
cycle. Also, if it has at most three vertices of degree above three,
deleting **any two cubic vertices** leaves an odd cycle.

Use the earlier [order bound through 24](../../boundary017/cuts/README.md),
an external enumeration, so $|H|\ge25$. For the first assertion
suppose deleting $s,t$ leaves a bipartition $A,C$. We may assume
neither is a terminal by the written proof, and take $s$ cubic.
Again use $C$ as rows and $A\cup\{s,t\}$ as columns, trimming
to at most three incidences in each row. Take $|C|\ge|A|$.
The same formula for $K$ holds with $T_C\le2$. A difference of
at least two gives $K\le2$, impossible by the first orientation
test. A difference of one gives $K\le4$ with at least nine columns.

For equal part sizes, if both terminals are together choose $C$
avoiding them. This gives $K=4$. If the terminals are split choose
$C$ with at most one neighbor of $s$, possible since $s$ is cubic.
Here $K=5$, but removing column $s$ reduces it to at most four.
In all remaining cases there are still at least nine columns.
The theorem would give two high columns, a contradiction.

For the second assertion we show more generally that any bipartite
subgraph of $H$ of order at least 20 and deficit at most eight
has at least four vertices of degree above three. Write $u\le v$
for the part sizes and $T_U,T_V$ for their contributions to the
deficit. If $u\le1$ then $T_V\ge2v>8$. For $2\le u\le4$ use the
larger side as rows, trimming degrees as above. Then
$K=2(u-v)+T_V\le2$, impossible. Both sides therefore have size
at least five. By the orientation tests in either direction,
$$
        2(u-v)+T_V\ge4,\qquad 2(v-u)+T_U\ge4 .
$$
Their sum is at most eight, so both are equalities. Thus
$v-u\le2$ and each side has at least nine vertices. Applying the
theorem in both orientations gives at least two high vertices
in each part. Deleting two cubic vertices from $H$ leaves deficit
at most eight, since at most six edges to remaining vertices are
lost. The second assertion follows.

## Peeling

Deleting a row of degree $d$ changes $K$ by $d-1$. Deleting a column
of degree $d$ changes it by $d-2$. Thus $K$ never increases in the
specified process, including on isolated vertices. All exclusions
persist under deletion.

If the process stops with vertices, every remaining column has at
least three neighbors, each row has two or three, and there must
be a column. Each of its incident rows contains a different other
column by four-cycle exclusion, so at least four columns remain.
With just four, every column needs the three other columns in
three different rows, forcing the complete pair design, which gives
an eight-cycle. Thus at least five remain. As above the orientation
test and the pair-design argument rule out $K\le3$. At $K=4$ the
[binary-label theorem](unique.md) applies, giving two high columns.

## Exhaustive check when the process empties the graph

First remove all original rows of degree at most one. Number
the columns in reverse deletion order, beginning at zero. In the
prefix of $n$ columns retain only the rows having at least two of
these columns. This is exactly the state just before deleting
column $n-1$ in the forward process, since deleted rows never regain
incidences in forward order.

In reverse order each new column appears in at most two retained
rows. Each such row is either a new pair with one old column or an
extension of a retained pair to a triple. A row previously missing
from the prefix had at most one old column. A row already a triple
cannot gain an incidence. Distinct retained rows have distinct
column sets by four-cycle exclusion. Thus the verifier needs only
two choices, each the empty placeholder, a singleton column or a
currently retained pair. Taking them in numerical bit-mask order
just forgets their order. Each nonempty choice can occur only once.
Each contributes one unit to the increase in $m-v$, so the increase
in $K$ is the number of empty placeholders. Starting at zero,
discard a branch as soon as $K>4$.

Two nonempty choices $a,b$ must be disjoint to avoid a four-cycle.
For an eight-cycle through the new column, the two other rows
$r,s$ must be distinct unchanged rows. They must meet $a,b$
respectively and meet each other at some column outside $a\cup b$.
This last condition follows since otherwise one of $r,s$ and its
corresponding new row would share two columns. Conversely those
intersections give four distinct columns and four distinct rows
in cyclic order. This is the entire test in `legal`.

The program counts histories, allowing isomorphic graphs to occur
many times. No history reaches ten columns, hence no larger history
exists either. The column degrees are nondecreasing during assembly.
The counts at nine and eight therefore prove the stated bounds on
the original number of high columns. When all original rows have
degree three no initial row was removed, and the last count column
rules out every order from four to nine in the empty case.

## Replay

```sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic research/boundary034/parity/peel.cpp -o /tmp/erdos64-peel
/tmp/erdos64-peel
```

The verifier returns zero for the following counts. It returns
nonzero if any bound used in the proof fails.

```text
columns visits at_most_one_high no_high all_rows_three
0 1 1 1 1
1 1 1 1 1
2 2 2 2 1
3 5 5 5 1
4 24 24 24 0
5 132 132 111 0
6 486 486 195 0
7 1737 1737 153 0
8 3267 891 0 0
9 6534 0 0 0
10 0 0 0 0
```
