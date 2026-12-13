# Simultaneous edge repairs can all succeed at unbounded scales

This is a control for the [two-pair surgery](../../boundary024/surgery/README.md).
We test every edge with both endpoints cubic. There are **three**
pairings of the four remaining neighbors and **eight** choices of
costs per pairing. The two cross pairings alone give sixteen tests
at each such edge. The third pairing reconnects neighbors on the
same side.

**Result.** For any powers of two $64\le P<Q$ there is a simple
2-connected graph of girth ten, without any simple dyadic cycle,
with the following properties.

* It has $P+Q+23$ vertices. Exactly 22 are cubic. The remaining
  $P+Q+1$ have degree two.
* Its designated ten-cycle has all ten vertices cubic. Exactly four
  turns centered on that cycle occur in no ten-cycle.
* For every turn there are cycles through the turn of lengths
  $R+1$ and $S+2$, for powers $R,S\ge16$. For every turn missing
  from all ten-cycles one can take **the same power** for both.
* All **384** edge repairs on its 16 edges with both endpoints
  cubic produce simple dyadic cycles. The least such cycle length
  in eight specified repairs is $P$. In one further repair it is $Q$.

The turn and repair tests hold simultaneously in the sense that
one fixed graph passes every test, with witnesses allowed to vary.
The many degree-two vertices prevent a counterexample. These
examples show why using the minimum degree beyond the root
ten-cycle matters. Even at its cubic edges, an absolute cutoff
on the powers in these tests can miss required witnesses.

## The 52-vertex core

Use [the edge list](../../boundary024/density/control.txt) of
[packet 024](../../boundary024/density/README.md). Write $K$
for this graph. A face is a ten-cycle and a missing turn is an
unordered pair of incident edges lying on no face. The designated
face is $0,1,\ldots,9,0$.

Take an edge $uv$ with both endpoints cubic, $u<v$. Write $a<b$
for the other neighbors of $u$, and $c<d$ for those of $v$. Delete
$u,v$ and choose a pairing

| Index | First pair | Second pair |
| --- | --- | --- |
| 0 | $a,b$ | $c,d$ |
| 1 | $a,c$ | $b,d$ |
| 2 | $a,d$ | $b,c$ |

A cost of 0 identifies the two vertices, 1 joins them by an edge
and 2 inserts a two-edge path with a fresh middle vertex. Use
ordered costs $s,t\in\{0,1,2\}$ excluding $(2,2)$. The four
ports are distinct. Their distances in the deletion are at least
seven by girth, so the repairs create no loops or parallel edges.

The core already passes every repair on every edge with cubic
endpoints touching a missing turn. These edges are
$$
   (0,9),\ (3,4),\ (5,6),\ (7,8),\ (14,18),\ (25,26).
$$
Each such repair has a dyadic cycle using just one repair.
Over all sixteen edges with cubic endpoints, the count is

| Outcome in repaired core | Tests |
| --- | ---: |
| A dyadic cycle uses just one repair | 363 |
| A dyadic cycle exists but must use both repairs | 12 |
| No dyadic cycle | 9 |

The last two rows occur only at $(4,5),(8,9),(33,34)$. Each
of these three edges has exactly the same exceptions.

* Pairing 1 and costs $(0,0),(0,2),(2,0)$ give **failure**.
* Pairing 0 and those same three costs, and pairing 2 with
  costs $(1,1)$, need **both repairs**.

In particular, the failures occur at edges for which **all four**
turns are covered by ten-cycles. At these edges the six pairs
in the displayed table have respective shift sets
$\{1\},\{1\},\{1\},\{1\},\{0,2\},\{0,2\}$ in reading order.
A shift $s$ means there is a simple path in the deletion between
the specified ports whose length plus $s$ is dyadic. Thus the
two pairs of pairing 1 individually lack the needed shifts in
each failure. No disjoint pair supplies the missing joint witness.

## Adding two paths

Keep $K$ and add two paths, with new interiors disjoint from
one another and from $K$.

| Ends | Added length | Absent simple path length in $K$ | Two available lengths in $K$ |
| --- | ---: | ---: | ---: |
| $28,44$ | $P-15$ | 15 | 16 and 17 |
| $20,50$ | $Q-12$ | 12 | 13 and 14 |

The four endpoints have degree two in $K$, as do all their
neighbors. None of the four are adjacent to each other. There
are no new edges with two cubic ends.

A cycle meeting a new path must traverse the whole path. After
the first addition there are $P+36<2P$ vertices. The path is
longer than $P/2$, so the only possible new dyadic length is
$P$. This requires the absent 15-edge return. After the second
addition there are $P+Q+23<2Q$ vertices. The analogous test
requires a 12-edge return. This cannot use the first added path,
which already exceeds 12 edges, and there is no such return in
$K$. The core contains no dyadic cycle and has girth ten, so the
enlarged graph has these properties too.

For each of the two available path lengths in its row, either
first edge at the first end is possible and either last edge at
the other end is possible. These are separate prescriptions.
Closing with the new path gives cycles of lengths $P+1,P+2$ or
$Q+1,Q+2$ for **all new turns**, including those at the four old
vertices. These turns are all missing from the ten-cycles. In
the core the 88 turns already have the claimed odd and even
witnesses, with both 33 and 34 for each of its 11 missing turns.
Every edge is on a cycle. The graph is connected and subcubic,
so a cut vertex would have an incident bridge, proving
2-connectivity.

## Exact scales for the nine failed repairs

All successful core tests remain successful. No repair deletes
or identifies any of the four new path endpoints. The repaired
graphs therefore consist of repaired cores with the same two
extra paths. Every new dyadic witness must use at least one
added path, and hence has length at least $P$.

In eight failures the repaired core has a simple path of
length 15 from 28 to 44. This closes to a simple $P$-cycle.
The exception is edge $(33,34)$ with pairing 1 and costs $(0,2)$.
Here **no** 15-edge path between those vertices exists after
repair. Without the second path the order is at most $P+35$,
so no dyadic cycle is possible. A cycle using the second path
must have length greater than $Q/2$, and a 12-edge path
from 20 to 50 in the repaired core supplies length exactly $Q$.

## Verification

From the repository root run

~~~sh
python3 research/boundary025/control/check.py
~~~

The [checker](check.py) lists simple cycles by their least vertex
and one orientation. It counts dyadic cycles in every repaired
core directly and independently via simple paths in each
deletion. A cycle using one repair opens to one path, excluding
a path that would repeat a vertex under the other identification.
A cycle using both repairs opens to two vertex-disjoint paths
in one of the other pairings. Conversely the two connections
in a different pairing join these paths in one simple cycle.
With neither repair used the cycle would already occur in $K$.
An identification is used precisely when the cycle switches
representatives. The two counts agree in all 384 cases.

The final checks use the least scales $64,128$ to evaluate
the constant return lengths in the table. They enumerate all
simple paths between the specified endpoints in the core and
the relevant repaired cores, with a fixed orientation. For the
eight restorations and the last exception the checker prints a
witness, numbering a possible new middle vertex 52 and retaining
the first representative of an identified pair. The proof above
extends these fixed checks to every $P,Q$ in the indicated range.
