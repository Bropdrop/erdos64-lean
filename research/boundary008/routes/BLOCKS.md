# A large 2-connected block is necessary in case R

Use [the same minimum](../../../docs/TERMINAL_SELECTION.md), with
$K=B-r$ of type R and $N=|V(K)|$. In particular **every** nonempty
simple graph of order at most $N$ and deficit at most one contains a
simple cycle of power-of-two length at least four. Call such a length
dyadic. No degree upper bound, regularity, interval assumption on path
lengths or bound on the number of cut vertices is imposed.

**Theorem.** If every 2-connected block of $K$ has at most $m$ vertices,
then
$$
 N < 8 m^4 2^{\lfloor m/2\rfloor}.
$$
Thus the maximum 2-connected block order must grow at least
logarithmically with $N$. This is a written argument. It rules out
arbitrarily long chains of bounded blocks as the *minimum* obstruction.
It gives no contradiction for a graph with one large block.

## Decompose at bridges and at cut vertices

The [bridge decomposition](RINGS.md) gives a chain of disjoint bridgeless
pieces of deficit exactly two. If there is no bridge use $K$ itself.
Each piece has two degree-two vertices, called its terminals, and all
other degrees at least three.

In any such bridgeless piece a cut vertex $v$ has at least two neighbors
in every component of its deletion. In particular $v$ is not a terminal.
For a component $A$ let $t_A$ count its terminals. The graph induced on
$A\cup\{v\}$ in this piece has deficit at most $t_A+1$, and at least
two by minimality. Thus every component contains a terminal. There are
exactly two components, each with one terminal. On each side $v$ has
degree exactly two, since otherwise the deficit there would be one.
Both smaller pieces are bridgeless. Indeed every edge was on a simple
cycle, and no simple cycle can use both sides of a cut vertex.
Repeat the split until no cut vertex remains. The resulting pieces
are 2-connected since each is simple with minimum degree at least two.
They are blocks, because no larger 2-connected subgraph can cross
any of the splits.

We have obtained a list $F_1,\ldots,F_q$ of two-terminal blocks,
considered disjoint before reassembly, with terminal path spectra $S_i$.
The original $K$ joins consecutive blocks by a bridge or by identification
of the adjoining terminals. Write $b$ for the number of bridges and
$z=q-1-b$ for the number of identifications. Then
$$
 N=\sum_i |V(F_i)|-z.
$$
The complete set of lengths of cycles in $B$ passing through $r$ is
$$
 2+b+\sum_i S_i.                                             \tag{1}
$$
Each length is realizable since the terminal paths can be chosen
independently and joined into a single simple path. Conversely a simple
path through the chain has to use each piece in this way. Cycles
avoiding $r$ stay inside one block.

## Width and residues forced on a small block

Suppose for contradiction $N\ge8m^4 2^{\lfloor m/2\rfloor}$, so
$q\ge N/m\ge8m^3 2^{\lfloor m/2\rfloor}$. A block has at least four vertices, since a
triangle alone has three degree-two vertices. Write
$d_i=\min S_i$, $D_i=\max S_i$. The [repeated-copy test](RINGS.md)
gives $D_i\ge2d_i+1$, since $(4d_i+2)|V(F_i)|\le N$. In particular
the set
$$
 X_i=S_i-d_i\subseteq\{0,1,\ldots,m-1\}
$$
contains both zero and its maximum $w_i=D_i-d_i\ge2$.

Moreover $\gcd(X_i)=1$. If a prime $p$ divided every member, every
terminal path in $F_i$ would have the same residue modulo $p$.
In a ring of $m$ copies, use $j$ joining edges and $m-j$ terminal
identifications. This simple graph has minimum degree at least three
and order at most $m^2\le N$. Each cycle crossing pieces has length
congruent to $md_i+j$ modulo $p$, as in the [ring proof](RINGS.md).
Since $p\le w_i<m$, choose $0\le j\le m$ making this residue zero
for odd $p$, or one for $p=2$. No crossing cycle is then dyadic, and
none lies in a single piece. This contradicts minimality.

## The middle of the sumset fills

Put $C=m^2$ and $W=\sum_i w_i$. We claim that
$$
 [C,W-C]\cap\mathbb Z \ \subseteq\ \sum_i X_i.              \tag{2}
$$
There are fewer than $m$ possible maxima $w_i$, so at least $t=3m$
of the sets have the same maximum $w$, since $q\ge3m^2$. We do not
require these sets to be identical. Taking one element from each of
the first $w-1$ such sets realizes every residue modulo $w$.
Indeed start with the reachable residue set $R=\{0\}$ and replace
$R$ by $R+X_i$ at each step. It contains its previous value since
$0\in X_i$. Equality would mean that translation by each member of
$X_i$ preserves $R$, as translation preserves cardinality. These
translations generate the entire cyclic group by $\gcd(X_i)=1$, so
equality is possible only after every residue has been reached.

Let $C_0=w(w-1)$. Any integer $s$ from $C_0$ to $tw-C_0$ has a
representative of its residue as above, with ordinary sum $a\le C_0$.
In the remaining sets choose $w$ exactly $(s-a)/w$ times and zero
elsewhere. This fits since $w-1+(tw-C_0)/w=t$. Thus the sum of these
$t$ sets contains that whole interval. Its width $tw-2C_0$ is at least
$m$. Adding each further set retains an interval with the same margin
at both ends. In fact the translates by zero and by its maximum
$w_i\le m$ overlap. Since $C_0\le C$, this proves (2).

## The missing power confines both endpoints

Assign $c_i=1$ to a piece followed by a bridge and $c_i=0$ to all
other pieces, including the last. Define
$$
 a_i=d_i+c_i,\quad e_i=w_i-a_i,\quad
 L=2+\sum_i a_i,\qquad U=L+W.
$$
Since $2d_i+1\le D_i\le m-1$, we have
$1\le a_i\le d_i+1\le\lfloor m/2\rfloor$ and $e_i\ge1-c_i\ge0$.
By (1) and (2) there
is no dyadic length in $[L+C,U-C]$. Also $U\ge2L-2$. Let $P$ be the
largest dyadic length strictly below $L+C$ and write $\delta=L-P$.
Then $2P>U-C$, so
$$
 -C<\delta < 1+C/2 \le C,\qquad
 \sum_i e_i= U-2L+2 < C-2\delta+2 <4C.                       \tag{3}
$$
Fewer than $4m^2$ pieces have positive $e_i$. Each remaining piece
has $c_i=1$ and its maximum contribution $D_i+1$ to the length is
exactly twice its minimum $a_i$. These pieces are the only ones
we will discard.

## Shorten the chain without introducing a power

Among the zero-excess pieces choose a most frequent value $a$ of $a_i$.
There are at least $m$ such pieces since there are at most $m$
values and $q-4m^2\ge m^2$. Leave each of these pieces individually
available. For each other value $j$, group pieces with $e_i=0$ and
$a_i=j$ into bundles of $a$ copies, setting aside fewer than $a$
leftovers for that value. A bundle has total minimum $aj$.
The leftovers across all values weigh at most $m^3$ and the pieces
with positive excess weigh at most $4m^3$. Hence the available total is
at least $L-2-5m^3$. Every multiple of $a$ up to this available total
is attainable. In units of $a$ there are at least $m$ single units,
and each further bundle has size at most $m$, so the interval of
attainable integers extends with no gap at each step.

There is a smaller dyadic $P'$ with $P'\equiv P\pmod a$ and
$P'\ge7m^3$. Indeed write $a=2^u v$ with $v$ odd. Choose
$1\le t\le v\le a\le\lfloor m/2\rfloor$ such that $2^t\equiv1\pmod v$, using the order of
two in the group of units for $v>1$ and $t=1$ for $v=1$.
By (3), $P>L-C\ge q-C\ge7m^3 2^{\lfloor m/2\rfloor}$. Hence $P'=P/2^t$ is dyadic
and divisible by $2^u$. The congruence follows.

Now $0<P-P'\le L-2-5m^3$, since $|P-L|<m^2$. Discard a selection
of available pieces of total minimum $P-P'$. Each is followed by a
bridge. Keep the order of the remaining pieces, using a bridge after
each retained piece with $c_i=1$ and identification at every other
junction. This is possible since the final piece is retained, and
each surviving piece has two distinct terminals. Preserve the
length-two closure through a fresh $r$. The resulting graph is simple
with just this one exception. Identifications have degree four and
linked ends have degree three. No identification was discarded, so the
order drops from $N+1$ by the sum of the orders of the discarded pieces,
giving order at most $N$.

Crossing lengths in this smaller graph range between
$L'=L-(P-P')$ and $U'=U-2(P-P')$. By (3),
$$
 L'=P'+\delta>P'/2,\qquad U'<2P'+C<4P'.
$$
The only possible dyadic lengths are $P'$ and $2P'$. A realization
of $P'$ gives one of $P$ in (1) by choosing minimum paths on every
discarded piece. A realization of $2P'$ gives one of $2P$ by choosing
maximum paths, since all discarded pieces have zero excess. Both are
impossible. Internal cycles are already excluded by the choice of $K$.
This is a strictly smaller nonempty graph of deficit one without any
dyadic cycle, the desired contradiction.
