# Assigning both ends simultaneously

Take the single region $K=J-e$ in the [reduction](REDUCTION.md).
Write $\ell$ for the longest simple path length in $K$ and
$L=\lfloor\log_2\ell\rfloor$. Let $P$ be **any** simple path
or cycle in $K$ on at least four vertices. A component below
is a component of $K-V(P)$ and $A(C)$ is its set of distinct
contacts on $P$. First leave aside at most two components,
those containing an end of $e$.

**Theorem.** For every remaining component at once, one
can choose two distinct contacts and a simple path through
that component between them, meeting $P$ only at its ends,
such that each position of $P$ is used at most $32L$ times.
In particular any specified family of $r$ such components
admits at least $r/(64L)$ pairwise vertex-disjoint full
paths. There is no requirement on cyclic ordering or
maximum degree.

## Counting private positions

For any set $T$ of $t$ positions of $P$, consider components
with $|A(C)\setminus T|\le1$. If $t<2$ there are none by
3-connectivity. Otherwise let $X$ be the set of all single
positions occurring as $A(C)\setminus T=\{x\}$. Choose one
such component for each $x$. They are necessarily distinct.

By the reduction there is a simple power-length path on
$T$ through each chosen $C\cup\{x\}$. These paths have
pairwise disjoint interiors avoiding $T$. For each length
$2^j$, $1\le j\le L$, they number at most $2t-3$. Indeed
parallel paths give a simple dyadic cycle. The resulting
simple graph on $T$ is 2-degenerate. Otherwise a nonempty
subgraph of minimum degree three, smaller than $B$ because
an interior vertex was omitted, has a dyadic cycle by the
one-deficit bound. Replacing each edge by its path gives a
simple cycle of length multiplied by $2^j$, impossible in
$K$. Peeling vertices of degree at most two down to the
last two vertices proves the count. Hence
$$
          |X|\le(2t-3)L.                                      \tag{1}
$$
This controls **distinct positions**, even when many
components share the same private position. To count all
those components delete $T\cup X$. Each of the components
under consideration survives as an entire component of
$K-(T\cup X)$. By (1) of the reduction their number is at most
$$
          3(t+|X|)+13\le16tL\qquad(t\ge2,\ L\ge1).             \tag{2}
$$

## One integral choice

Use a flow network with a source having an arc of capacity
two to each component, unit arcs from each component to
its contacts, and capacity $32L$ from each position to the
sink. In a cut with exactly $T$ of the positions on the
source side, a component costs at least
$\min(2,|A(C)\setminus T|)$. By (2), at most $16tL$
components cost less than two. The total shortfall is at
most $32tL$, covered by the capacity from $T$ to the sink.
Thus an integral maximum flow saturates every source arc.
Unit incidence capacities ensure distinct ends even if
several edges reach one position. Connect the two selected
contacts inside each component, allowing a common neighbor.
The resulting paths can intersect only at their ends.
Choosing one and discarding all paths touching it removes
at most $64L$ per choice, proving the packing assertion.

The integral assignment handles repeated positions and all
components simultaneously. Chords are handled
separately below since they have no choice of ends.

## Full paths on distinct long bridges

Now let $P$ be a longest even cycle with $n$ vertices in
$K$. Use the cutoff and constants of
[packet 038](../../boundary038/metric/CONSEQUENCES.md).
Thus, for sufficiently large $n$, uniformly in
$$
  5\le a\le\exp(b(\log n)^{1/3}),\qquad
  m=\lfloor n^{c/\log a}\rfloor,\qquad M=n\exp(-C(\log a)^2),
$$
one may specify up to $m$ positions and long components
in total. At least $M$ positions touching long bridges
remain outside the specified positions, with no long
chord to them and no edge to the specified components.
Here a long bridge is a chord or exterior component with
contact span greater than $a$. Decrease $c$ if needed so
$m\log n=o(M)$ uniformly.

**Conclusion.** Every inclusion-maximal packing of
vertex-disjoint full paths on **distinct long bridges**
has more than $m/3$ members. Each is a chord or has its
entire interior in its own exterior component.

Indeed, suppose there were $k\le m/3$ members. Specify
their $2k$ ends $T$ and all at most $k$ used components.
By maximality each unused long component has at most one
position outside $T$, and every long chord meets $T$.
The $M$ surviving positions must therefore all be private
positions of unused components. At most two positions are
lost to the exceptional components. By (1),
$$
                 M\le 2+4kL=O(1+m\log n),
$$
since $\ell\le10^4n^4$. This is impossible.

The same proof works on a longest path between the two
terminals when the global [return and parity conditions
of packet 038](../../boundary038/metric/CONSEQUENCES.md)
hold. For $n$ vertices on such a path, the circumference
is at most $2(n-1)$. Indeed $K$ is 2-connected, so there
are disjoint links from the two terminals to a longest
cycle, trimmed to distinct first contacts there, with
trivial links allowed. Use the longer arc. The usual
2-connected path bound gives $\ell\le4(n-1)^2$.

By the [cycle packing argument](../distributed/README.md)
the union of the host and these paths contains
$\Omega(m/\log(2+m))$ pairwise vertex-disjoint simple
cycles. At most one uses a synthetic vertex $z$, so the
others already lie in $H$. Likewise at most one full path
uses $z$. If the host is a cycle using $z$, replace the section
$a,z,b$ of a cycle by the exterior tree route between the
two real ports. All remaining paths avoid its interior.
Here the letters $a,b$ name ports as in the reduction,
independently of the numerical span cutoff.

The proof gives no power-of-two guarantee for the lengths
of the packed cycles. The power-length paths used to bound
$X$ can have a private position in their interiors. The
two contacts chosen by the flow need neither have power
distance nor realize the entire span of a long bridge.
