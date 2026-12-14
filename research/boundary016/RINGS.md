# Series classes cannot consist of arbitrarily many bounded pieces

This is a written consequence of minimality. Work in a
[one-deficit minimum](../../docs/TERMINAL_SELECTION.md), a nonempty
finite simple graph $B$ of least order $n$ among graphs having no
simple dyadic cycle and total deficit $\sum_v(3-\deg v)_+\le1$.
An ordinary counterexample would guarantee the existence of such a
minimum. No maximum degree is imposed.

**Theorem.** Suppose $r\ge3$ edges form a series class in the
following sense. Deleting any two of them disconnects $B$.
After deleting the $r$ edges, suppose every remaining component
has order at most $a$, where $a\ge2$ is an integer. Then
$$
                            r < 20 a^3 2^a .                    \tag{1}
$$
Thus a large such class must have a piece of order
$\Omega(\log r)$. The pieces can be different. A single exceptional
vertex of degree two is allowed anywhere, even as a piece by itself.
We do not need maximality of the class.

The proof uses the freedom to assemble **new** smaller rings, first
with multiple copies of one piece and then with a carefully chosen
subset of the original pieces. It does not assume the conjecture for
graphs of the original order.

## 1. Pieces and their possible path lengths

By the [no-cut-vertex argument](../../docs/TERMINAL_SELECTION.md#two-cases-exactly-equivalent-together-to-the-conjecture),
$B$ is connected without a cut vertex. It has minimum degree at least
two, so no edge is a bridge. Any simple cycle using one of the
specified edges uses every one. Indeed removal of each pair
disconnects the graph, and neither edge is a bridge, so the two
form a cut which a cycle crosses evenly.

Contract each component after the deletion to a point, retaining
the $r$ edges, provisionally allowing loops and parallel edges.
Every cycle in this connected multigraph lifts by using a simple
path in each component visited, allowing length zero for coincident
ports. This also holds for a loop or parallel pair, with an actual
simple cycle in $B$ since $B$ is simple. The multigraph has a
cycle since each retained edge still has an alternate route.
Thus one cycle contains all $r$ edges, and the multigraph is just
an $r$-cycle.

Each component is a piece with two attachment vertices called ports.
They are distinct unless the piece is a singleton, since a common port
would otherwise be a cut vertex. A singleton has degree two in $B$.
At most one piece contains a degree-two vertex. Call such a piece
exceptional and the rest ordinary. For piece $i$ let
$$
       S_i=\{1+\ell:\text{a simple internal port-to-port path
                     has length }\ell\},\qquad
       m_i=\min S_i,\quad M_i=\max S_i .
$$
Use $S_i=\{1\}$ for the singleton. Always $1\le m_i\le M_i\le a$.
The one added edge per piece accounts for the link to the next piece.

In any ring of at least three pieces, each with the indicated two
ports, a simple cycle containing a link uses every link, by the cut
condition. Conversely any independent choice of one path per piece
concatenates with the links to such a cycle. Each piece is visited
once. In particular all sums in $\sum_i S_i$ occur in $B$, and
none is dyadic. We may also form rings with just **two** copies of
an ordinary piece since their ports are distinct, so the two
connecting edges are distinct. The same length formula holds.
When joining copies we always use separate vertices and give each
port its original number of incident links.

## 2. Repetition forces width and aperiodicity

Assume for contradiction $r\ge20a^3 2^a$. In particular $n\ge r$.
For each ordinary piece, writing $S,m,M$ without subscripts, we have
$$
                     M\ge2m,\qquad \gcd(S-S)=1,                \tag{2}
$$
where the gcd refers to all differences of elements of $S$.

Take a power of two $P$ in $[2a^2,4a^2)$, and put
$t=\lfloor P/m\rfloor+1$. A ring of $t$ copies has order
at most $ta<n$, minimum degree at least three, and no dyadic
cycle inside an individual piece. Hence some sum of $t$ members
of $S$ must be dyadic. If $M\le2m-1$, all sums lie strictly
between $P$ and $2P$ since
$$
              tm>P,\qquad tM\le (P/m+1)(2m-1)<2P .
$$
Here $P/m\ge2m$. This proves the width assertion.

If all members of $S$ have the same parity, take two copies
and subdivide exactly one connecting edge once. This adds
one degree-two vertex and gives a smaller graph of deficit one.
Every crossing cycle has length $s_1+s_2+1$ for $s_1,s_2\in S$,
which is odd. This again contradicts minimality. Finally if an
odd prime $p$ divides every difference, then $p\le M-m\le a$
and all choices are congruent modulo $p$. A ring of $p$ copies
has at most $a^2<n$ vertices, yet all crossing lengths are
divisible by $p$. This proves (2).

## 3. Two elementary interval arguments

Put $T=a^2$, $A=\sum_i m_i$, $C=\sum_i M_i$.
The sum of the sets $S_i$ contains **every integer** in
$$
                              [A+T,C-T].                        \tag{3}
$$
To prove this translate each set by its minimum, so it starts
at zero and ends at its width. At least $a$ ordinary sets have
the same positive width $w\le a$ by pigeonhole. Reserve $a$
such sets and choose $w-1$ other ordinary sets. The latter have
sums covering every residue modulo $w$. Indeed each contains zero
and generates the entire residue group by (2). Adding that set to
a nonempty proper residue set increases its size, since otherwise
the old set would be invariant under the generated group.
Start with residue zero. The claim includes $w=1$.

A representative of each residue thus lies in $[0,a(w-1)]$.
The reserved sets supply all multiples of $w$ from zero through
$aw$ by using their extremes. Adding gives the whole interval
$[a(w-1),aw]$. This interval has width $a$. Adding any remaining
set gives the whole interval from the old lower endpoint to the
old upper endpoint plus its width, by using just zero and the
width, since the latter is at most $a$. The initial loss at either
end was at most $a(w-1)$, proving (3) upon translation back.

We need a second version for **coins**, where each summand can
be used once or omitted. Suppose a list of positive integers at
most $a$ has each distinct value appearing at least $2a$ times.
Let $g$ be their gcd and $V$ their sum. Its subset sums contain
every multiple of $g$ in
$$
                          [gT,V-gT].                            \tag{4}
$$
Divide the coins by $g$. Choose a denomination $w$ of the
normalized coins and reserve $a$ copies. Until all residues modulo
$w$ are attainable, choose a remaining coin whose addition enlarges
the residue set. Such a coin exists because all denominations are
still available and their gcd is one. At most $w-1$ coins are
needed, so the multiplicities suffice. Now use the reserved coins
and then all remaining coins as in (3), and scale back. This proves
(4) even if some of the original denominations had a large common
factor.

## 4. Removing pieces while preserving both possible target scales

Let $P$ be the largest power of two strictly below $A+T$.
By (2) and the possible one exception we have $C\ge2A-a$.
Since $2P\ge A+T$ and no power occurs in (3), we must have
$C<2P+T$. Consequently
$$
                     |P-A|\le T,\qquad C-2A<3T .              \tag{5}
$$
Indeed $P>A-(a+T)/2$ and $P<A+T$. The ordinary pieces have
nonnegative excess $M_i-2m_i$. Their excesses sum to less than
$3T+a\le4T$. Thus at most $4T$ of them have positive excess.

Use as coins the minima of the ordinary pieces with **exact**
ratio $M_i=2m_i$. Discard from the list all denominations occurring
fewer than $2a$ times. This discards at most $2a^2$ further pieces.
The remaining list has sum
$$
                         V\ge A-a(6T+1).
$$
In particular it is nonempty. Let $g\le a$ be its gcd.

There exists $1\le j\le a$ such that for $P'=P/2^j$ the
difference $P-P'$ is divisible by $g$. Indeed write $g=2^h u$
with $u$ odd. Use $j=1$ if $u=1$, and otherwise take the
multiplicative order of two modulo $u$, at most $u$. We have
$$
               P'\ge (r-T)/2^a\ge19a^3 ,
$$
so $P'$ is an integer power of two divisible by $2^h$, and
$P-P'=P'(2^j-1)$ has the claimed divisibility.

We can use (4) to remove pieces whose minima sum exactly to
$P-P'$. In fact $P-P'\ge P'\ge gT$, and
$$
                V-(P-P')\ge P'-T-a(6T+1)>gT .
$$
These are original pieces, each removed at most once. Their
maxima sum to $2(P-P')$. Rewire the remaining pieces in cyclic
order, connecting the ports across each deleted run by a single
edge. The new graph is simple since the remaining minimum sum
$A'=A-(P-P')\ge P'-T$ exceeds $2a$ and hence at least three
pieces remain. It is smaller and still has deficit at most one.
No remaining piece has gained an internal edge.

By minimality the new ring has a simple dyadic cycle. It must
cross the links. All crossing lengths lie between $A'$ and
$C'=C-2(P-P')$, and
$$
          A'\ge P'-T>P'/2,\qquad C'<2P'+T<4P' .
$$
The only possibilities are $P'$ and $2P'$. In the first case
restore every removed piece with a minimum-length path. In the
second case restore each with a maximum-length path. A restored
run of $t$ pieces replaces one edge by $t+1$ links and the
chosen paths. Thus the increases are exactly the translated
sums $P-P'$ and $2(P-P')$ respectively. The paths lie in
disjoint pieces and avoid the retained graph, so either restoration
gives a simple dyadic cycle in $B$. This contradiction proves (1).

## Scope

This rules out long cyclic series of bounded pieces by using
minimality at two different scales. It does not handle arbitrary
two-edge cuts or a region whose boundary grows with its order.
In particular the [short cycles forced locally](../boundary015/LOCAL.md)
need not be pieces of this kind.
