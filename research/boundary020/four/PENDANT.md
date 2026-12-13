# Innermost loops of a straight circuit

Use the [four occupied positions](README.md), the simple graph of
links $J$, and the prescribed straight pairing $12,34$. Assume the
host has no simple dyadic cycle. There are no restrictions on other
straight circuits or on how many times they meet the one considered
here. All lengths of circuits and rings in $J$ count **links**.

Take a straight circuit visiting at least one pentagon twice. Suppose
there are no two repeated pentagons whose visits alternate in its
cyclic order. Split the circuit at the repetitions to obtain a tree
of simple rings, as described below. Call a leaf of this tree an
innermost loop. A terminal internal ring is a nonleaf with at most
one neighbor that is not a leaf.

**Theorem.** The tree has at least three vertices. At each terminal
internal ring of order $m$ there are exactly two far turns and either
one or two attached leaves. For some $a\ge2$,
$$
                        m=(4^a-1)/3.
$$
For every attached leaf of order $l$, one of $3(m+l)-1$ and
$3(m+l)-2$ is a power of two. In particular
$$
      l\equiv 6\text{ or }1\pmod {16},\qquad
      l=m+1\quad\text{or}\quad l\ge3m+2.
$$
This is a necessary condition on a single circuit. It does not rule
out every circuit with repetitions.

## Splitting and rejoining

Each pentagon has exactly two straight pairs, so it appears at most
twice. At a repetition the two portions between the two visits are
closed trails whose vertex sets intersect only at the split vertex.
Another common vertex would alternate with the chosen repetition.
Split each trail recursively. This gives simple rings since the
links are distinct and $J$ is simple. Each ring has order at least
three. The graph of intersections is a tree. Indeed at every split
only one ring on each side contains the split vertex, and this is
the only intersection across the two sides. A common pentagon
belongs to just two rings and realizes just one tree edge.

At any shared pentagon each of the two rings joins one contact of
the pair $12$ to one of $34$. The only near such turn is $23$.
At all unshared pentagons each ring uses a straight pair and hence
a near turn. By the [ring arithmetic](../chains/README.md), a
single far turn is impossible, and exactly two far turns require
order $(4^a-1)/3$ with $a\ge2$. In particular a leaf must use
$23$ at its sole shared pentagon. Two leaves therefore cannot be
neighbors, proving the size bound for the tree.

At a terminal internal ring let $t$ be its number of attached leaves
and $f$ its number of far turns. At each shared pentagon with a leaf
it uses $14$, a far turn. Thus $t\le f\le t+1$, and $f\ge2$
since $t\ge1$. Such rings exist, for instance at the endpoints
of the subtree induced by the nonleaves, or at its only vertex.

Rejoin any $j\le f-1$ of these leaves to the ring. Write $N$ for
$m$ plus the sum of their orders. At each rejoined pentagon replace
$14,23$ by the two disjoint short edges $12,34$. This gives one
simple cycle in the host. Indeed, open the chosen leaf and the
current ring at their shared pentagon and splice the two paths
crosswise using those two edges. Their other pentagons are disjoint,
and the links have disjoint interiors. Each operation uses a new
shared pentagon, so the construction can be iterated. Unchosen
rings contribute no edges or vertices of their own to this lift.

The $2j$ visits at rejoined pentagons each cost three edges including
the outgoing link. Exactly $f-j$ other turns are far and the
remaining $N-f-j$ are near. Choices at these singly visited pentagons
are independent. We therefore obtain every total
$$
      3N+f-j+3x+y,\qquad 0\le x\le N-f-j,\quad 0\le y\le f-j.
$$
This covers every power of two in $[3N+f-j,6N-5j-f]$.
Indeed if $f-j\ge2$ it covers every integer, and if $f-j=1$
it covers both nonzero residues modulo three throughout the interval.

Consequently there must be a power of two $P$ with
$$
                   3N-(5j+f)/2<P<3N+f-j.                    \tag{1}
$$
Take the largest power strictly below the lower endpoint of the
interval. Its double must exceed the upper endpoint.

## Three selections of leaves

Suppose $f\ge3$. Let $q$ be the nearest integer to $f/3$. Then
$2q\le f-1\le t$ and $3q\le f+1$. Take disjoint sets $A,B$ of
$q$ leaves each. Use (1) separately for $A,B$ and $A\cup B$,
writing subscripts $A,B,AB$ for the three selections. Since
$N_{AB}-N_A\ge3q$ and $P_A\le3N_A+f-q-1$ by integrality,
$$
                      P_{AB}-P_A>5q-3f/2+1\ge0.
$$
The final inequality follows directly for $f\equiv0,2\pmod3$.
For $f\equiv1\pmod3$ the expression is $(f-4)/6$, including zero
at four and $1/2$ at seven. The strict sign above suffices in both
cases. Similarly $P_{AB}>P_B$. Since they are powers of two,
$$
                       P_{AB}\ge2\max(P_A,P_B)\ge P_A+P_B.
$$
But $N_{AB}=N_A+N_B-m$. Using $P_{AB}\le3N_{AB}+f-2q-1$
and both strict lower bounds in (1) gives
$$
             P_{AB}-P_A-P_B<2f+3q-3m-1\le0
$$
by $3q\le f+1$ and $f\le m$. This proves $f=2$ and $1\le t\le2$.

## The remaining orders

The two far turns force $Q=3m+1=4^a$ with $a\ge2$. For any attached
leaf take $j=1$, $N=m+l$. Formula (1) gives $3N-7/2<P<3N+1$.
The only integers in this range not divisible by three are $3N-1$
and $3N-2$. Since $l\ge3$ we have $P>Q$. At $P=2Q$ the residue
modulo three forces $P=3N-1$, hence $l=m+1$. Otherwise $P\ge4Q$,
and $3l=P-3m+1$ or $P-3m+2$ gives $l\ge3m+2$ by integrality.
Finally $m\equiv5\pmod {16}$ and $16\mid P$, giving
$3l\equiv2,3\pmod {16}$ respectively and the claimed residues.

**Corollary.** The straight circuit has at least 17 links. Indeed
its length is the sum of the ring orders. If there is one nonleaf,
it contributes at least five and its two leaves at least six each.
If there are at least two nonleaves, two terminal ones each contribute
at least eleven together with a leaf of their own, giving at least
22 links. Thus equality at 17 would require a central ring of order
five and two leaves of order six.
