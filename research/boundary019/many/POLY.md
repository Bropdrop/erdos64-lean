# A linear boundary with no degree ceiling

Work in the [one-deficit minimum](README.md), with $p\ge1$ pentagons
in $Q[T]$, $c$ components in their direct forest and $R$ the remaining
vertices of $Q$. Count $r=|R|$, and write $d_v$ for the number of
incidences of $v\in R$ to the pentagons. Set
$$
    E=\sum_{v\in R}(d_v-3)_+,\quad
    H=\{v:d_v\ge3\},\quad h=|H|.
$$

**Theorem.** With no upper bound on any outside degree,
$$
          r+E\ge 2p+c+1,\qquad
          r\ge \begin{cases}
                 \lceil(21p+44)/16\rceil+c & h>0,\\
                 2p+c+1 & h=0 .
                 \end{cases}
$$
In particular for $p\ge3$ there are at least $\lceil(21p+44)/16\rceil+c$
original vertices outside the $15p$ vertices of the pentagons.
Whenever each outside vertex touches at most three pentagons the
stronger $2p+c+1$ bound applies. We count uncontracted vertices
outside the blocks only once for each outside triangle, so these
lower bounds apply to the original graph too.

The argument uses three different projections. It allows a whole
collection of high vertices to be kept simultaneously, with at most
one of their incidences retained per pentagon. It strengthens the
[tree averaging estimate](BOUNDARY.md).

## The selection principle used here

In a simple incidence system with $u>0$ columns, $v$ rows and $a$
incidences, suppose every even subset at each row can be paired
to give edges among the columns. Assume the resulting graph is simple
and every simultaneous pairing chosen by the rule has deficit at
least two on every nonempty subgraph. Then
$$
                              a\le2u+v-2.                       \tag{1}
$$
There is **no row degree bound** in this formulation. We only need
one valid pairing rule for each set of marks. Here is the adaptation
of the [packet 011 argument](../../boundary011/POLYNOMIAL.md),
including its exact boundary case.

Over $\mathbb F_2$ assign a bit to each incidence. Use the factor
$1+\sum x+\sum_{i<j}x_i x_j$ on the incident bits of each column
and $1+\sum x$ at each row. The column factor vanishes at weights
one and two. Change just one factor, either omitting a row factor
or replacing a column factor by $1+\sum x$. A nonzero assignment
giving product one would suffice for a contradiction. In the first
case delete one mark at the exceptional row if its parity is odd.
All used columns had at least three marks and at most one loses one.
In the second case the exceptional column has even weight, so if used
has at least two marks. Pair at the rows. The graph on the nonempty
set of used columns has the retained mark counts as degrees, and
therefore deficit at most one.

Thus each changed product sums to one over the Boolean cube. If
$a>2u+v-1$, every monomial omits a variable and cancels, impossible.
At equality only the product of all variables contributes. Its
coefficient counts modulo two the assignments of incidences to
endpoints with demands two per column and one per row, lowered
by one at the changed vertex $z$. The number $N_z$ of such
assignments must be odd for every $z$. At any column $w$ move
one assignment of an incidence from a neighboring row to $w$
when $w$ has the lowered demand. This is reversible because a
row of lowered demand receives nothing. Hence
$$
                (\deg(w)-1)N_w=\sum_{y\sim w}N_y,
$$
impossible by parity. This proves (1).

## Three applications

Write $r_i=|\{v:d_v=i\}|$, $B=r_2$, $n=|N(H)|$ counting distinct
pentagons, and $T=\sum_{v\in H}(d_v-2)=h+E$. The total number of
incidences to the blocks is
$$
            A=r_1+2B+2h+T\ge 3p+2c-1.                       \tag{2}
$$
This uses the five positions per block, at most one missing exit
and the $p-c$ direct forest edges.

1. Use the blocks as columns. Give each direct edge its own row
   with two incidences. Give each outside vertex with at least two
   incidences a row, retaining any three incidences if there are
   more than three. Row pairings select at most one link per
   outside vertex, so the [simultaneous selection theorem](README.md#a-simultaneous-selection-test)
   applies, with no reserved vertices. One may discard unused
   direct edges. Formula (1) gives
   $2(p-c)+2B+3h\le2p+(p-c)+B+h-2$, or
   $$
                         B+2h\le p+c-2.                       \tag{3}
   $$
   From $A=r-r_0+B+2h+E$ this already gives $r+E\ge2p+c+1+r_0$.

2. Suppose $h>0$. Use $H$ as columns and their $n$ incident
   pentagons as rows, keeping all $2h+T$ incidences. Each row can
   have up to five incidences. The [dual pairing proof](CODES.md)
   handles four marks on a row, including two visits on the
   same projected cycle. Formula (1) gives
   $$
                           T\le n-2\le p-2.                   \tag{4}
   $$

3. Take **any subset** $S\subseteq H$ and let $n(S)$ count the
   blocks touching it. Use the blocks and the members of $S$ as
   columns. Keep exactly one incidence into $S$ at each of the
   $n(S)$ blocks touching it. Give each such incidence its own
   two-entry row. Keep the direct edge rows, the $B$ rows of
   degree two and the trimmed rows for $H\setminus S$ as in
   step 1. This is the reserved-vertex argument of the simultaneous
   selection theorem. After pruning, at most one reserved
   incidence can be used per block, the only disjointness
   requirement in its proof. A paired edge from a reserved
   incidence is the original incidence, so no dummy row vertex
   is used in the lift. Formula (1) gives
   $$
                B+2h+n(S)-4|S|\le p+c-2.                       \tag{5}
   $$

## Choosing which vertices to keep

When $h>0$, include each member of $H$ in $S$ independently
with probability $q=5/16$. Each of the $n$ blocks with neighbors
in $H$ has $k$ of them, where $1\le k\le5$. Its probability
of being counted by $n(S)$ satisfies
$$
                   1-(1-q)^k\ge q+(k-1)/8.
$$
Indeed the successive differences decrease, and
$11/16-(11/16)^5\ge1/2$ gives the endpoint at five.
Summing, using $\sum k=2h+T$ and (4), gives
$$
  \mathbb E n(S)\ge qn+(2h+T-n)/8
                 \ge qT+h/4+2(q-1/8).
$$
Averaging (5), since $4q=1+1/4$, gives
$$
                  B+h+qT\le p+c-2-2(q-1/8).
$$
Now $A=r-r_0+B+h+T$. Using (2) and $T\le p-2$ gives
$$
                   r\ge(1+q)p+c+11/4+r_0.
$$
This proves the claimed integer bound. When $h=0$ we have
$E=0$, so step 1 suffices.

In particular the constraints are inconsistent if the exterior
is smaller than these bounds. No argument here forces such a small
exterior or even one pentagon in a general minimum.
