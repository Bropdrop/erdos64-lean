# Why a purely additive local bound fails

In the [extraction argument](EXTRACTION.md), consider the tempting
stronger hypothesis
$$
 e_G(X)\le |X|+s\qquad (|X|\le4D).
$$
It is impossible under the extraction degree and size bounds. The
following elementary estimate explains the obstruction independently
of any assertion about cycle lengths. It also shows that allowing a
sufficiently small multiple of $|X|/\log n$ still cannot help.

**Proposition.** Let $G$ be a finite simple graph of order $m\le n$,
with $n\ge4$, $b=\lceil\log_2 n\rceil$ and
$\sum_v(3-\deg_G(v))_+\le m/100$. For each real $1\le s\le m/200$
there is a set $X$ with
$$
 |X|\le129bs,\qquad
 e_G(X)>\left(1+\frac{1}{200b}\right)|X|+s.
$$

## Partition into pieces of small radius

Repeatedly take a ball in the graph remaining after deleting the
previous balls. In the current graph $F$, choose any vertex $v$.
If it is isolated take its singleton. Otherwise let $B_i$ be its
closed ball of radius $i$ and put
$w_i=\sum_{x\in B_i}\deg_F(x)$. Some $i<16b$ has
$w_{i+1}\le (11/10)w_i$, since $w_0\ge1$,
$(11/10)^{16b}>4^b\ge n^2$ and the total volume is less than $n^2$.
Take $B_i$. At most $w_i/10$ edges join it to the remainder,
because each is counted at its far endpoint in $w_{i+1}-w_i$.
It has a spanning tree rooted at $v$ of depth at most $16b$.

Each edge between pieces is counted when its earlier piece is
deleted. The volumes charged over all steps sum to at most $2e(G)$.
Consequently the sum of the internal edge counts is at least
$$
 (4/5)e(G)\ge (4/5)(3-1/100)m/2>1.19m.
$$
The pieces need not have comparable sizes or degrees.

## Extract a small set with excess

Call $e_G(Y)-|Y|$ the excess of $Y$.
If some piece has excess greater than $2s$, it has at least
$\lfloor2s\rfloor+2$ edges outside its spanning tree. Choose that
many and include their endpoints and all their tree paths to the
root in $X$. The tree paths together have $|X|-1$ edges, so the
excess of $X$ is at least $\lfloor2s\rfloor+1>2s$. Also
$$
 |X|\le 1+32b(\lfloor2s\rfloor+2)\le129bs.
$$

Otherwise each piece has excess at most $2s$. Keep the pieces
whose excess is at least one tenth of their order. Together
their excess is greater than $0.09m>2s$, since the discarded
pieces contribute at most $0.1m$. Take kept pieces until their
cumulative excess first exceeds $2s$. This sum is at most $4s$,
so their union $X$ has size at most $40s$. Its excess is greater
than $2s$, as any links between pieces only add edges.

In either case $|X|/(200b)<s$, proving the proposition.

For the extraction parameters $s=h/200$, $m\ge h$ and
$D=40hK/\alpha$, the degree bound implies the one above and
$129bs<4D$. Thus the purely additive premise would already
fail on this set $X$. The proposition alone gives no dyadic
cycle and no obstruction to a local bound allowing a larger
coefficient of $|X|$.
