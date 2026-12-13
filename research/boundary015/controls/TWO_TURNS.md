# Two independent turns bound a modulus chosen separately for each ring

In the notation of the [density bound](README.md#a-density-bound-for-a-common-modulus-of-the-increments),
suppose a simple nonempty projection $Q$ has distinct contact offsets
within a common interval shorter than a semicircle on each block.
Write $M_w$ for the length of block $w$ and $d_w$ for its degree
in $Q$. Suppose, for some $\delta>0$, that
$$
                 d_w\ge4,\qquad d_w\ge\delta M_w
                       \quad\text{for every }w .
$$
At a turn between two contacts of distance $a$ the change in lift
length is $\Delta=M_w-2a>0$. Put $K=\lceil360/\delta^2\rceil$.

**Theorem.** There is a single simple cycle of $Q$ with two turns
at distinct vertices $u,v$ satisfying
$$
                       \gcd(\Delta_u,\Delta_v)\le K .           \tag{1}
$$
In particular the gcd of all increments of **that cycle** is at
most $K$. The same bound holds for the gcd of all its lift
lengths, since changing any one turn gives two actual simple cycles
whose lengths differ by that increment. The cycle need not have
a power-of-two number of links.

This prevents an obstruction in which every projected cycle chooses
its own large common divisor. There is no lower bound on the block
lengths. If the projection on at most $b$ blocks in a host of
order $n$ has more than $3b+\delta n$ edges, deleting vertices
violating either degree bound leaves a nonempty graph meeting both.
Indeed a deleted vertex costs at most $3+\delta M_w$ edges, and
$\sum_w M_w\le n$. Contact offsets remain valid under deletions.

## Two choices on the same simple cycle

Let $P$ be a longest simple path in $Q$, oriented toward its final
vertex $u$. All $d_u$ neighbors of $u$ lie on $P$. In path order
choose the neighbor $p$ of rank $m=\lfloor d_u/2\rfloor$, starting
at rank one. Let $v$ be the immediate successor of $p$ along $P$.
There are at least two neighbors after $p$, so $v\ne u$.
The path up to $p$, followed by $pu$ and the reversed suffix from
$u$ through $v$, is another longest path on precisely the same
vertices. Thus **all** neighbors of $v$ are also on $P$.

Discard $p$ and $u$ from the choices of a neighbor $j$ of $v$.
The remaining choices are strictly before $p$ or strictly between
$v$ and $u$. Keep a larger side, of size at least
$(d_v-2)/2\ge d_v/4$. The second choice $i$ will be a neighbor
of $u$ chosen independently on the other side.

* If $j$ is before $p$, take any neighbor $i$ of $u$ strictly
  between $v$ and $u$. There are at least $d_u-m-1$ such
  choices. Use edge $up$, run backwards on $P$ from $p$ to $j$,
  take edge $jv$, run forwards from $v$ to $i$, and close by $iu$.
  The two path intervals are disjoint because
  $j<p<v<i<u$ in path order. The fixed edges at $u,v$ are
  $up$ and the first edge of the original path after $v$,
  respectively.
* If $j$ is between $v$ and $u$, take any neighbor $i$ of $u$
  before $p$. There are $m-1$ such choices. Use edge $ui$,
  run forwards from $i$ to $v$, take edge $vj$, and continue
  forwards from $j$ to $u$. Again the intervals are disjoint,
  since $i<p<v<j<u$. The fixed edges at $u,v$ are the last
  edge of $P$ into $u$ and $pv$, respectively.

These are simple cycles, also when a variable edge is itself a
path edge. In either case the number of choices at $u$ is at
least $d_u/5$ for every integer $d_u\ge4$. Each pair of choices
gives a different cycle because the variable edge at each of
$u,v$ can be read from that cycle. Crucially, the turn at $u$
depends only on $i$ and the turn at $v$ only on $j$.

## Counting simultaneous divisibility

Choose $i,j$ independently and uniformly from the indicated
sets. At either vertex $w=u,v$, write $x$ for the fixed contact
offset and $y$ for the variable one. For any integer $t\ge1$,
$$
     t\mid\Delta_w\quad\Longleftrightarrow\quad
                    2|x-y|\equiv M_w\pmod t .
$$
For $t>M_w$ this is impossible because $0<\Delta_w<M_w$.
Otherwise on either side of $x$ the admissible offsets are in
at most one residue class modulo $t/\gcd(2,t)$. The lengths of
the two intervals on those sides add to less than $M_w/2$.
The number of choices is therefore at most
$$
              2+\frac{M_w\gcd(2,t)}{2t}
                         \le\frac{3M_w}{t}.
$$
This uses that different incident edges have distinct offsets.
Dividing by the number of choices and using $d_w\ge\delta M_w$
gives probabilities at most $15/(\delta t)$ at $u$ and
$12/(\delta t)$ at $v$.

Independence allows multiplication, so the probability that any
integer $t>K$ divides both increments is at most
$$
      \frac{180}{\delta^2}\sum_{t>K}\frac1{t^2}
              <\frac{180}{\delta^2 K}\le\frac12 .
$$
This sum ranges over **all** integers, including products of
small primes. More than half of these cycles satisfy (1).
For actual links with mutually disjoint interiors off the blocks
and all contacts distinct, every such cycle lifts simply with
independent arc choices, as in [the interval theorem](../../boundary014/WINDOWS.md).

Removing all edges of a successful cycle and repeating the
peeling and selection argument covers at least
$|E(Q)|-3b-\delta n$ edges of the original projection by
edge-disjoint successful cycles. Rings may share blocks.
A small gcd on a ring alone does not fill subset-sum gaps or
guarantee that its baseline has the required residue for a
dyadic lift.
