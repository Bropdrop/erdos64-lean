# Three shared edges per ten-cycle suffice

**Theorem (written proof with finite checks).** Let $G$ be a
simple graph containing a nonempty finite family of distinct
simple ten-cycles, called faces. Assume the following.

1. Two different faces are disjoint or meet in exactly one edge
   and its endpoints. Each shared edge belongs to exactly two faces.
2. On each face, mark five alternating edges as slots. All shared
   edges must be slots, and **at least three** of the five slots
   must be shared.

Then the union of the faces contains a **simple cycle of length
$2^k$ for some integer $k\ge2$**.

**Cubic consequence.** A nonempty finite simple cubic graph of
girth ten has a dyadic cycle whenever a selection of ten-cycles
covers every edge once or twice. The [rim lemma](rim/README.md)
removes the previous perfect-matching hypothesis. In a failure
every selection without repeated turns [misses at least
$n/148$ edges](rim/count.md), where $n$ is the host order.

There is no restriction on triangles, girth, orientability, ambient
degrees or order. The three neighbors are neighbors in the face
intersection graph $H$. This degree hypothesis does not follow
from minimum degree three in $G$. We prove the theorem by assuming
the union has no such cycle.

## Why this advances the previous result

[Packet 026](../boundary026/README.md) required all five slots
and a triangle-free intersection graph. The obstacle was a
balanced triangle with no dyadic single-arc lift, even after
arbitrary increases by eight. Keeping **both** arcs resolves
that obstruction. When only three slots are present, two
triangles can share an edge and still pass local tests. We
isolate those configurations, remove them from the graph in
which we choose a circuit, then use their spacing to obtain
successive detours. We never contract edges of $G$ or transfer
a cycle without accounting for the changed length.

## Signs and the single-arc lift

The simple graph $H$ has one vertex per face and one edge per
intersection. Its degrees are between three and five. An ambient
vertex cannot occur on three faces. On each face it belongs to
only one slot and that slot can have only one other face. In
particular all different shared edges are vertex-disjoint.

Color each face alternately by bits and label each edge of $H$
by the sum modulo two of the two colors at a common vertex.
The other endpoint gives the same label. A cycle of $H$ is
balanced if its sum is zero. Flipping a face coloring preserves
cycle sums. A theta, consisting of three internally disjoint
paths with common ends, contains a balanced cycle because two
of the path sums agree.

On a circuit of $m$ distinct faces, remove from each its incoming
and outgoing shared edges. The two remaining paths have lengths
$d_i$ and $8-d_i$, where $d_i=1$ or $3$. Choose one. Between
consecutive paths identify equal contacts or use the shared edge
if the contacts differ. A change of choice switches both ends of
the path. With $b_i$ the initial join costs for the short paths
and $x_i=1$ for long, this gives
$$
 L=\sum_i((1-x_i)d_i+x_i(8-d_i))
   +\sum_i (b_i\mathbin{\rm xor}x_i\mathbin{\rm xor}x_{i+1}).
$$
The length has the parity of the circuit label sum, by counting
color changes. The lift is simple provided for every chord at
least one end avoids its slot. Indeed each internal slot lies
wholly on just one option and the other option avoids both its
endpoints. The only remaining meetings are the prescribed joins,
each involving one endpoint of each chosen path. The same fact
allows a nine-edge replacement at a shared slot when the outside
face touches the lifted cycle only along that slot.

## Isolating the diamonds

The [two-arc construction](clusters/README.md) gives a single
cycle of length $8m$ on an induced circuit of label sum $b$ when
$m+b$ is odd. In particular a balanced triangle gives 24, and
one outside neighbor touching it just once gives 32.

The [local exclusion proof](clusters/SMALL.md), including the
[four-face calculation](projection/README.md), handles multiple
contacts. It proves that every triangle is unbalanced, there is
no induced square, and every square is a **diamond**, two
triangles sharing an edge with no edge between their tips.
A diamond has four vertices of degree three in $H$. Its two
central vertices have no outside neighbors and each tip has
exactly one, different at the two tips. No other triangle meets
the diamond. The diamonds are consequently vertex-disjoint.
The [independent square calculation](pair/README.md) identifies
the 18 possible placements, including the precise two exits.

Delete all vertices of all diamonds from $H$, calling the induced
graph on the remaining vertices $R$. A terminal is a vertex of
$R$ adjacent in $H$ to a diamond. The [exit calculation](ports/README.md)
proves that there is no edge between distinct diamonds and that
a path of **one to five ordinary vertices** of $R$ cannot connect
two different diamond exits, even exits from the same diamond.
The one-vertex case forbids two exits at a single vertex.
Consequently $R$ is nonempty, has minimum degree at least two,
and its nonterminals have degree at least three. Different
terminals have distance at least five in $R$.

## Finding the balanced circuit in the remaining graph

Take a longest path $v_0,\ldots,v_n$ in $R$. If an endpoint
has at least three neighbors, they all lie on the path, giving
a theta from the endpoint to the middle of three such neighbors.
Otherwise $v_0$ has neighbors $v_1,v_j$ with $j\ge2$, and is a
terminal. Rotate to the equally long path
$v_{j-1},v_{j-2},\ldots,v_0,v_j,v_{j+1},\ldots,v_n$.
Its new endpoint $v_{j-1}$ is distinct from $v_0$ and within
distance two via $v_j$. It cannot be a terminal, so it has at
least three neighbors and gives the required theta.

Choose a shortest balanced cycle $C$ **in $R$**. Its order
$m$ is at least five because every triangle is unbalanced
and no square remains. If $5\le m\le8$, apply the
[short-circuit proof](isolated/README.md). To make explicit
the use of its degree hypothesis, all chord and parity tests
are in $R$, which contains the full induced graph on $C$.
Two-edge connectors between distinct corners also lie in $R$,
since a diamond vertex has at most one outside neighbor. Every
other outside neighbor touching $C$ just once is eligible for a
single replacement, including a diamond tip. Thus the slot count
uses degrees in $H$, at least three, and the argument applies
unchanged. This gives a dyadic cycle.

## Restoring the missing exits on a long circuit

Suppose $m\ge9$. Put $h=\lfloor m/2\rfloor$ and
$D=\lceil m/2\rceil-2$. We use the
[long-circuit proof](tail/README.md) in $R$ with the following
modification for terminals. That proof's sign comparisons,
chord bound and length calculation use only minimality in
$R$. In particular any exterior path returning to $C$ in
$r$ edges with $r+h<m$ is negative after making the labels
of $C$ zero. The endpoints can coincide if the path is a
simple cycle.

There are three consecutive corners of $C$ away from both ends
of the possible single chord. We can start at one such corner
$u$ with an outside neighbor $z_1$ in $R$ which is **not**
a terminal. If a corner of the triple is a terminal, either
adjacent corner in the triple is a nonterminal, has an outside
neighbor and none can be a terminal by spacing. Otherwise
all three have outside neighbors. If all were terminals these
neighbors would have to coincide by spacing, impossible because
an outside vertex cannot meet three vertices of $C$.

Fix the choices at this first contact, its possible second
attachment and a chord end as in the long-circuit proof.
That proof gives a simple starting lift of length $L$ with
$8\mid L$ and $0\le(P-L)/8\le D$ for the next power $P$.
At $m=14$ it gives a direct hit with just the chord protection.
It remains to show we can make any number of successive
eight-edge increases up to $D$.

Take a longest admissible chain $z_1,\ldots,z_k$ in $R$ from
this fixed first contact, truncated at $D$. Admissible means
induced, off $C$, with no contact to $C$ after $z_1$. Any
prefix gives the corresponding number of replacements. Suppose
$k<D$. We can arrange that the last vertex is a terminal.
Indeed if the tip is a nonterminal the blocked-tip argument
in [the chain proof](tail/README.md#extending-the-contact)
uses only degree three at the tip until it exchanges the tip.
If the exchanged tip is also a nonterminal, that argument gives
a shorter balanced cycle. Otherwise keep the terminal tip after
the exchange. The exchange only occurs at $k=D-1$ and leaves
$z_1$ unchanged.

If $k\ge D-2$, take one or two more steps as needed using the
adjacent diamond. First replace the unused outgoing slot by the
other nine edges of the tip face, then use a central face at
its shared slot with that tip. The central face has no external
contacts. Neither step visits the other tip or either endpoint
of its outside slot. Hence these are simple replacements even
if the other exit contacts an earlier face of the chain or $C$.

### Why an earlier stop is impossible

Suppose $k\le D-3$. Since $z_1$ is not a terminal, $k\ge2$.
Write $a=z_{k-1}$ and $t=z_k$. Any other legal child of $a$
in place of $t$ would be within distance two of $t$, hence a
nonterminal. The blocked-tip argument at this depth guarantees
an extension from that child. Indeed the only mixed obstruction
there requires $k+3+h\ge m$, whereas here $k+5+h\le m$.
So no such child exists.

The terminal $t$ has an ordinary neighbor $y$ other than $a$
by minimum degree two in $R$. It is off the chain and $C$ and
must attach again to the chain or to $C$. It cannot meet $a$.
Otherwise it would be a legal alternative child unless it also
met $C$ or an earlier chain vertex. With a further contact
to $C$, the returns through $a,y$ and through $a,t,y$ have
opposite signs by the negative triangle $aty$, yet both have
length at most $k+2$ and must be negative. With a further
contact on the earlier chain there is a theta formed by the
edge $ay$, the route via $t$, and the route back along the
chain to the contact and then $y$. It has fewer than $m$ edges.

If $a=z_1$ has two contacts on $C$, these two legs and the
leg through $t,y$ back to $C$ give three pairwise negative
sums, impossible. Otherwise $a$ has degree at least three in
$R$ by spacing and has a neighbor $w$ other than $t$ and its
predecessor. This is off $C$ and the chain. Since no alternative
child exists, $w$ also meets $C$ or an earlier chain vertex.
The two routes starting $a,w$ and $a,t,y$ thus return in two
and three edges, with disjoint interiors since $y$ misses $a$.

* If both return to $C$, add the original leg of length $k-1$
  from $a$ to $C$. Every pair gives a negative path or cycle
  since $\max(5,k+2)+h<m$, impossible.
* If both return to the earlier chain, their union with the
  chain back to the earlier target contains a theta on at most
  $k-2+5<m$ edges.
* Otherwise one route goes back to $z_i$, $i\le k-2$, and the
  other to $C$. Take the original path from its first contact on
  $C$ through $a$ and out to $C$ by the latter route. Replace
  the part from $z_i$ to $a$ by the former route in reverse.
  The two paths differ by a short unbalanced cycle. But their
  lengths are at most $k+3$, so both must be negative.

This contradiction finishes the supply of replacements and
proves the theorem.

## Consequences and limits

* The theorem applies as soon as $H$ has a nonempty **3-core**.
  Retain just those faces. Former shared slots may be left unused.
  Thus in a failure $H$ is 2-degenerate. In particular every
  subfamily of $n\ge2$ faces has at most $2n-3$ shared edges,
  by successively deleting a face of degree at most two.
* In a finite simple cubic graph of girth ten, if every edge
  lies on one or two ten-cycles and the double edges form a
  perfect matching, a dyadic cycle is forced with **no**
  condition on triangles of the intersection graph. The
  [incidence argument](../boundary026/README.md#theorem) gives
  all five slots. More generally just a 3-core with the stated
  intersection and slot conditions suffices.
* The [odd rings](sharp.md) show why a 2-core alone cannot
  suffice. These examples have degree-two vertices in the host.

Reproduce the finite parts with
`python3 evidence/replay_boundary027.py`. The graph arguments
are written proofs with finite Python checks. The
[Lean module](../../Erdos64/DecagonSwitch.lean) verifies the
four-switch residue and eight-face supply lemmas separately.
It does not formalize the graph theorem or settle the full
Erdős–Gyárfás problem.
