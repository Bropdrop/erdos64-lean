# Oriented blocks, large entries and unrestricted link counts

Use $Q,H,U,m,b$ and the block tree of [the sparse theorem](BLOCKS.md).
We give an additive bound for **every** spanning 2-factor. It also
gives a single-cycle criterion allowing a block to receive arbitrarily
many links at its entry. All choices of root blocks are free.

## Decomposing large junctions

In the rooted trail problem of [the correction](ROOT.md), allow
any number of marks. One can apply the following recursive test.

* Accept up to eight marks with pair accessibility, or any number
  if all mark-separating cuts cost at least five.
* Split a four-edge cut with at least two marks on either side,
  contracting the opposite side to one mark in each problem.
  Keep the root on its side. On the other side use the new mark
  as root. Accept if both problems pass.
* In the absence of such four-cuts, allow the same operation
  on a five-edge cut with at least two marks on either side.

Start with the cut bound four, a root of degree four or five and
pair accessibility. In the first daughter the old accessibility
paths may be truncated on first meeting the new mark. In the
second the new root has its **full** cut bound. For degree five
a cheaper cut isolating it among the marks would lift to a
four-cut with at least two marks on each side. Thus by Menger
it also has pair accessibility. All ordinary cut bounds lift.
The number of marks decreases on both sides. The first solution
uses two or four edges at the new mark by parity. Prescribe them
with their outside pairing in the second. Substitution gives
one trail. The leaves use the corrected theorem or the
[five-edge theorem](../../boundary049/hyper/FIVE.md).
This allows arbitrarily many branches even when the original
five-edge condition fails.

## Choosing entries

Set aside any set $E$ of junctions. Delete just their junction
nodes in the incidence tree, retaining **all** blocks, and root
each remaining component at a block. For a noninitial block $B$
its entry $v$ is the incident junction towards its root. Put
$J=B-v$ in this case and $J=B$ for initial blocks.

Require the following two tests.

1. Each $J$ has two edge-disjoint spanning trees, allowing both
   trees empty for a singleton. Equivalently, every partition
   into $q$ nonempty parts has at least $2(q-1)$ crossing links.
   This is automatic for an initial block or entry degree at
   most five by [049](../../boundary049/routing/README.md).
2. At every remaining junction $u$ let $A$ be its block towards
   the root. Require $d_A(u)\le5$ and that $K_u$ from
   [the sparse theorem](BLOCKS.md) passes the preceding recursive
   test rooted at the mark for $A$. Pair accessibility is
   automatic by the same two paths on the ring as before.

These tests are always feasible with all junctions set aside.
Crucially $d_B(v)$ at a block entry can be arbitrarily large.
It is the degree of a **nonroot** mark in the preceding junction
graph. Only the reverse direction in test 2 needs the cap.

## A computable price within each block

Let $M$ be the union of two graphic matroids on $J$, of rank
$2(|V(J)|-1)$ by test 1. For an ordinary vertex (a nonjunction)
$x$ of $B$ put $f_x=(d_B(x)-5)_+$. Write $D_S$ for the edges
of $J$ touching $S$, and set
$$
 q_B=\max_{S\ \text{ordinary}}\left(\sum_{x\in S} f_x-r^*_{M}(D_S)\right),
 \qquad
 P=\sum_B q_B+\sum_{u\in E} d_H(u).
$$
The maximum includes the empty set. Here $r^*_{M}$ is dual rank,
given explicitly by [the partition formula](../../boundary049/routing/README.md#a-quota-calculation).
If $d$ is the entry degree, zero for an initial block, that formula
and its lower bound on every nonempty $S$ give
$$
 q_B\le \max\left(0,\left\lfloor
 \frac{d-4+\sum_{x\ \text{ordinary}}(d_B(x)-6)_+}{2}
 \right\rfloor\right).
$$
Indeed $f_x-(d_B(x)-4)/2\le(d_B(x)-6)_+/2$.
The exact price vanishes when there are no positive quotas,
regardless of the entry degree.

**Theorem.** There is a collection of at most $1+2P$ disjoint
simple cycles in $Q$ meeting every factor cycle. In particular
$P=0$ forces one such cycle. For an absolute non-effective $C$,
dyadic exclusion on the assigned region implies
$$
                      m\le C(1+b+P).
$$

**Proof.** Reserve distinct incident edges of $J$ for all
but at most $q_B$ units of the quotas while leaving two disjoint
spanning trees. Indeed take $f_x$ copies of each star in the dual
matroid and add the same $q_B$ fresh independent elements in
a direct summand to every list. Every nonempty subfamily now
has rank at least its size by the maximum defining $q_B$.
Use Rado's theorem as in 049 and discard the fresh elements.
Take the two trees avoiding the reservations.

At an entry, **any positive even number** of specified links
and their prescribed turns can be used. Take the first tree
with these links and correct the remaining parities by the second
tree as in [the block proof](BLOCKS.md). For an initial block
there are no prescribed links. After splitting the entry according
to the prescribed pairing the resulting graph $W$ is connected
and even since the first tree spans $J$. The singleton case
uses just the prescribed links. At ordinary vertices
$$
                 \sum_x(d_W(x)-5)_+\le q_B,
$$
since each missing reservation costs at most one, even charging
every link to the entry. Junctions towards children have degree
two or four by test 2. Copies of set-aside junctions have no cap.

Use the [simultaneous turns lemma](../../boundary050/joins/TURNS.md#selecting-the-turns-together)
on $W$ with $X$ just the ordinary vertices of $W$ of used degree at
least six. It gives at most
$$
 L_B=\max_{Y\subseteq X}\left(c(W-Y)+e_W(Y)-|Y|\right)
 \ \le\ 1+2q_B
$$
circuits. Indeed after subdividing each edge once, deletion of
nonempty $Y$ leaves $c(W-Y)+e_W(Y)$ components. Each has
at least two edges to $Y$ by connectedness and parity. Thus
its contribution to the maximum is at most
$\sum_{y\in Y}(d_W(y)/2-1)\le2\sum_{y\in Y}(d_W(y)-5)$.
The empty set contributes one. The lemma applies with any number
of unrestricted vertices since its forest step only constrains
$X$. Take an Euler circuit on each resulting component, keeping
the split entry sites. At ordinary vertices of degree four choose
consecutive turns to keep the circuit connected. All ordinary
turns are now realized by disjoint arcs on their rings.

Sew along the rooted trees. At a junction cut all visits in
its parent block. The segments of all circuits meeting that
junction prescribe two or four ends and an outside pairing.
The junction solution replaces those circuits by one. At each
child mark there may now be many visits. Cutting there and
inserting the corresponding block with the given pairing
increases the count by at most $L_B-1$. Some new circuits may
avoid the entry entirely, which is allowed. In both substitutions
the split pairs are replaced by the actual segments, possibly
reversed, using each link just once.

There were $1+\sum_{u\in E}(h_u-1)$ initial blocks by the tree
identity. At each set-aside junction erase **all** its temporary
turns across all blocks and pair consecutive selected ends on
its single original ring. There are at most $d_H(u)/2$ new
passages, so this increases the count by at most that much.
Since $4h_u\le d_H(u)$, the total is bounded by $1+2P$.
Every used site has degree two and all passages within each
ring are disjoint. Every ring is met. The singleton $H$ case
uses the ring itself.

Finally, if the dyadic bound failed, take $m\to\infty$ with
$b+P=o(m)$. As in [the local consequence](BLOCKS.md#the-local-erdős-consequence)
there are linearly many whole factor cycles inside $U$. Opening
the constructed cycles where they leave $U$, or once per whole
cycle, gives at most $1+2P+b$ disjoint simple paths inside $U$
meeting them all. This contradicts the path bound of packet 048.

One may use the actual $L_B-1$ in place of $2q_B$ in the circuit
count, even for different tree choices or any connected spanning even
$W$ with the stated splitting and child degree bounds. Thus even
a large rank deficit need not preclude the conclusion.
