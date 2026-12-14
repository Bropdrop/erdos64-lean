# Simultaneous exclusion of many components

Let $J$ be a finite simple 3-vertex-connected graph. Assume one of the following.

* $G=J$ or $J-e$, and $P$ is a longest even cycle in $G$.
* $G=J-xy$, and $P$ is a longest simple $x$–$y$ path in $G$.

Suppose $G$ has no simple cycle of length $2^m$ with $m\ge2$.
Write $D$ for the length of $P$ and fix an integer $a\ge5$.
A long bridge is a chord or an exterior component with attachments
of span greater than $a$, using shortest covering arcs on a cycle.
Let $U_a$ be the set of positions incident with a long bridge.

Choose $k\ge1$ distinct long exterior components. For each,
take one spanning tree and adjoin one leaf per distinct contact
using one edge to the component. Suppose these $k$ augmented
trees have maximum degree at most $\Delta\ge2$. Let $R$ be the
union of the contact sets of the chosen components and let $W$
be the positions outside $R$ with no short bridge. Omit the two
endpoints from $W$ in the terminal case.

**Theorem.** For constants $C,c>0$ depending only on $a,\Delta$,
$$
 |R|\le C(k+1)\left(|W|+1+
      k\exp(C(k+1))+k(D+1)^{1-c/(k+1)}\right).              \tag{1}
$$
The rest of the graph can have arbitrary degree.

**Consequence.** In the cycle case, for all sufficiently large
$D$ and $0\le k\le c'\log D/\log\log D$,
$$
                   |U_a\setminus R|\ge c''D/(k+1),          \tag{2}
$$
where $c',c''>0$ depend only on $a,\Delta$. The same consequence
holds for the terminal path given a simple $x$–$y$ return
of length $t\le D/10$ meeting $G$ just at the terminals, with
no edges in $G$, such that the union is dyadic-free and either
$D+t$ is even or a bridge of span at most $a$ provides a
parity-changing detour. No exterior return is needed for (1).

In particular in bounded-degree graphs there must be at least
$\Omega_{a,\Delta}(\log D/\log\log D)$ **distinct** long
bridges in these settings. This counts long chords too.
It does not require a bound on the size of any component.

## Repeated local choices

Open the cycle order at any edge. Use disjoint consecutive
blocks of $b+1$ vertices where $b=1000a(k+1)$, leaving at
most $b$ vertices unused. Flag any block containing a member
of $W$, and on the path also any block containing an endpoint.
There are at most $|W|+2$ flagged blocks.

For each chosen component $Z$ separately, use the other $k-1$
as repeated components in [the local theorem](../order/REPEAT.md).
In every unflagged block mark the first five and last five
contacts there of each repeated component, or all if fewer.
There are at most $10k$ marks. A run of $20a+1$ consecutive
unmarked vertices exists, since otherwise the block has at
most $10k+(10k+1)20a$ vertices. Use this run as the core.
Each repeated component touching the core has contacts in
the full block at least five positions earlier and later
than the contact in question. Every short bridge touching
the inner core has all its attachments in the block, since
that position is at distance at least $a$ from either block
end. Thus every inner position satisfies the local hypothesis.

Consequently for each $Z$ there are at most
$$
                F=10+\Delta+2k\Delta^{2b+2}
$$
additional exceptional blocks among the unflagged ones. The
others have savings sets containing zero in $[0,b]$ of gcd
one or two, avoiding $Z$. Their conflict graph has degree at
most $F$. Nonadjacent blocks have disjoint supports, so all
choices on an independent set can be used at once.

## Keeping good blocks between any two marks

For a set $E$ of block indices, remove as **possible endpoints**
the union of all consecutive index intervals with at least
one eighth of their indices in $E$. At most $24|E|$ indices
are removed. Choose a longest such interval, remove it and
all those meeting it from the list, and repeat. Each group
fits within three times its chosen length and the chosen
intervals are disjoint with total length at most $8|E|$.

Do this once for the flagged indices, in common for all $Z$,
and then separately for each $Z$ with its additional exceptions.
For fixed $Z$ take one contact per surviving endpoint block
touching $Z$. Keep a larger class by parity of position plus
leaf depth in its augmented tree. For two kept marks at
distance $d$ in the linear order, the tree route of length
$s$ has $d+s$ even and $s\le d$. Otherwise replacing the
segment would contradict longestness. The leaf construction
makes this a simple route with interior in $Z$.

Set $\lambda=1/(100b(F+1))$ and $B=4b^2$. When
$\lambda d\ge B$, the interval of block indices from the
first mark through the second contains at least $d/(b+1)$
indices. Fewer than one quarter in total are flagged or
exceptional for this $Z$. Omitting the endpoint blocks
leaves at least $d/(4b)$ usable intervening blocks.
Here we may still use blocks removed as possible endpoints.
Greedy selection gives an independent set of at least
$d/(4b(F+1))$ blocks, at least half sharing a gcd $g$.

Divide their savings sets by $g$ and reserve $b$ of them.
The [sumset theorem](../../boundary035/sumset/README.md)
gives $b+1$ consecutive sums starting at most at $b^2$.
Each further set extends the top by at least one since its
maximum is in $[1,b]$. In original units all even savings
in $[B,\lambda d]$ are available. Replacing the intervening
segments and closing by the route of length $s$ through
$Z$ gives a simple cycle of the resulting length. Choices
may depend on the pair. Thus no power of two at least four
is in $[d+s-\lambda d,d+s-B]$, also true when this interval
is empty.

## Counting contacts

Apply [the tree estimate](GAPS.md#a-metric-estimate-with-a-relative-forbidden-interval)
with $U_0=D+1$, $K=10^{14}/\lambda^2$,
$\beta=\log(1+10^{-6})/\log K$ and $U_*=K(B+1)$.
The number of kept marks is at most
$2U_*^\beta(D+1)^{1-\beta}$. Since $B+1\le K$ the prefactor
is bounded absolutely, and since $\log K=O_{a,\Delta}(k+1)$
we have $\beta\ge c/(k+1)$.

Restore both parities. Count the common discarded blocks
once, then sum over $Z$ the additional discarded blocks and
the surviving endpoint blocks touching $Z$. Charge at most
$b+1$ vertices per block and add the unused tail. This gives
(1) since $F\le\exp(O_{a,\Delta}(k+1))$.

Under the extra hypotheses for (2), the
[fixed-cutoff bound](../../boundary036/path/LOCAL.md#a-bound-simultaneous-in-the-span-cutoff)
gives $|U_a|\ge\delta_a D$ for some $\delta_a>0$. By degree
at least three except possibly at the two ends of a deleted
edge, $|W|\le |U_a\setminus R|+2$. Choose $c'$ small enough
that $c\log D/(k+1)\ge4\log\log D$ throughout the positive
range of $k$ for large $D$. Then both
$k(k+1)\exp(C(k+1))$ and $k(k+1)(D+1)^{1-c/(k+1)}$
are $o(D)$ uniformly. Use $|U_a|\le |R|+|U_a\setminus R|$
in (1) to prove (2). For $k=0$ the fixed-cutoff bound suffices.

If all long exterior components fit within this range and
admit the stated trees, choose all of them. The remaining
positions of (2) must be covered by long chords, each
accounting for at most two. Otherwise the number of long
components already gives the claimed bridge count when
the graph has maximum degree at most $\Delta$.
