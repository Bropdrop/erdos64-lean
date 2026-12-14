# Unequal rail lengths and the parity of a closing turn

The [volume bound](VOLUME.md) still holds for arms of length
at most five and gaps of **any fixed bounded lengths**, with
constants depending on the bound $B$. More generally, permit
all the [arm gcds](README.md) in the arithmetic theorem, with
all lengths bounded by $B$. In a column of odd prime arm gcd
$p$, assume at least one arm has length exactly $p$. For
instance this extra hypothesis holds when $B<3p$ for the
prime in question. If none of the three multiples of $p$
were $p$ itself they would then all be $2p$.

Take a surviving band of $m=\Omega_B(n)$ columns with one
arm gcd $p$ and every individual length divisible by $p$.
The [global arithmetic conclusion](RIGIDITY.md#one-prime-for-the-whole-diagram)
gives this by dropping the boundedly many bad columns and
gaps. Choose one length-$p$ arm in each column and call it
selected. We now need the [ear packing bound](EARS.md)
only for ears with one end strictly inside a **selected**
arm and the other end in any different underlying edge.
Color the leaves on each selected arm privately in the
[external component argument](VOLUME.md#the-external-components).
Give all other leaves color zero. The pairing argument,
exceptional-vertex count and volume proof then work with
$\beta=1/K$ and $s-O_B(1)$ disjoint balls, using the final
band length $s$ and the constant $K$ below.
We give the changes needed for the packing bound.

## Two alternatives for the band

A gap $i$ is mixed if the three lengths
$$
                a_i^r+d_i^r+a_{i+1}^r,\qquad r=1,2,3,
$$
do not all have the same parity. A band without mixed gaps
is bipartite. Give its first center a bit, propagate to each
next center by these common parities, and extend along all
arms and gaps. These assignments agree at every point.

Fix
$$
 \gamma=\frac{1}{100\cdot 2^p},\qquad
 \delta=\frac{\gamma}{100B},\qquad
 K=\lceil 10^6 B/\gamma\rceil .
$$
If some $\lfloor\delta m\rfloor$ consecutive gaps contain
no mixed gap, use that smaller band as the whole diagram for
the volume argument. Its order in columns is still linear.
Otherwise use the original band. Writing $s$ for the resulting
column count, we have either a bipartite band or one in which
every $\lfloor\delta s\rfloor$ consecutive gaps include a mixed
one. In the latter case $s=m$.

## A cap with prescribed starting state

Suppose a constructed cycle has a closing turn that can move
out by $H=\lfloor s/10\rfloor$ gaps. Its initial length $L$
satisfies
$$
                L\le1000B\lceil s/K\rceil,\qquad p\nmid L.
$$
In the bipartite band require additionally that $L$ be even.
In the mixed alternative we need no parity condition.

Keep the used rail pair at the original turn, replacing the
turn by two paths out to a new turn $h$ gaps farther, for
$1\le h\le H$. Go straight through the original position,
so the first gap state is prescribed. Use arbitrary states
thereafter as in [the cost proof](COSTS.md). The total cycle
length is (1) there for this extension plus a fixed constant,
since the initial cap is removed from the extension formula
and the rest of the constructed cycle kept fixed. All choices
give simple cycles. The new vertices outside the original
turn are disjoint from the rest, and either order of the
two paths is allowed.

Let $M(h)$ be the minimum total length with this extension.
The proof of (3) in [the interval lemma](COSTS.md#an-interval-lemma)
applies to the total lengths with $q=2p$ and $e_u=p$.
Indeed one retains only strictly interior four-column controls,
so the first gap state is unchanged, and the additive constant
cancels from every difference. The modulus-$p$ residue of
every total is that of $L$. In a bipartite band evenness is
also fixed, since the two paths plus the new turn give a path
between the old turn ends. Otherwise, once a mixed gap other
than the first is among the $h$ gaps, we can change parity
at cost at most $6B$ from a minimum. Modulo two each gap state
contributes the sum of the two used center-to-center lengths,
by the separability calculation for (1). Thus changing just
that mixed state suffices. In either situation the reference
hypothesis holds for the unique even residue modulo $2p$
agreeing with $L$ modulo $p$.

Choose a power $P$ with
$$
              \gamma s\le P\le s/100,\qquad P\equiv L\pmod p .
$$
This is possible for large $s$ since consecutive powers with
that residue have ratio $2^{p-1}$. For the constants $C,\eta$
in the interval lemma take the first $h$ for which
$M(h)\ge P-C-6B$. For large $s$ this is possible, since
$M(H)\ge2H$, $M(1)\le L+4B$, and $L\le\gamma s/4$.
The endpoint step bound gives $M(h)\le P-C$. Moreover
$M(h)\le L+2Bh+2B$ by going straight. Hence
$h\ge\gamma s/(4B)$ for sufficiently large $s$. This more
than covers the required mixed gap after the first one if
needed. It also supplies enough controls, and
$P-M(h)\le C+6B\le\eta h$. This proves the desired placement
of a power.

## Revisiting the two ear arrangements

Use bins of width $\lceil s/K\rceil$ and ears of length at
most $s/K$. Each position has at most $6(B-1)$ possible
endpoints, so the same bounded losses apply. In the first
case of [the packing proof](EARS.md#three-separated-ears-in-one-short-part)
the endpoint whose approach is changed must be the one in a
selected arm. Its distance $\lambda$ to the rail lies in
$[1,p-1]$. Each of the two approaches still differs by a
nonzero residue modulo $p$ from the other, since all complete
edge lengths are multiples of $p$. All portions outside the
activated intervals are multiples of $p$ too. In the mixed alternative activate just
one ear giving a nonzero total residue. In the bipartite case
the unmodified cycle is even. Classify an option by the
**change** in parity from the straight option on the same
interval. Use one preserving option or two changing ones with
nonzero sum modulo $p$, as in the original proof. The changes
add since the intervals are disjoint.

In the second case of [the packing proof](EARS.md#two-ears-joining-separate-groups-of-positions)
pass first to an unbounded subfamily whose selected-arm ends
are all on the same side of the stabbing position. In the
bipartite alternative use the same bit test with the new
coloring, while the mixed alternative needs no bit test.
Join the two groups of ends as before, changing the approach
only on the group of selected-arm ends. The first endpoint
encountered from the chosen turn in that group has a length-$p$
arm, so the two choices again differ by $2\lambda$ up to sign
modulo $p$. This gives a nonzero residue in either orientation
of the turn. A suitable direction for a long extension and
the bound $L\le1000B\lceil s/K\rceil$ follow from the same
position counts as before. Apply the prescribed-state cap
argument to get the contradiction.

This proves the packing bound on the chosen band and hence
$\Omega_B(n^2\log\log\log n)$ ambient order as stated.
