# Every connected exhaustion has superlinear jumps

Consider [the limits of packet 049](../../boundary049/packing/LIMIT.md)
with the seven assignments retained. The infinite expansion
is dyadic-free, since a finite witness would be visible in a
finite ball. Choose any four disjoint rays, and **any**
nested exhaustion by finite four-edge shores
$A_0\subsetneq A_1\subsetneq\cdots$ containing their starts,
such that each layer
$$
                   L_i=A_i\setminus A_{i-1}
$$
is connected and contains all the outer ends of the preceding
cut. Write $s_i=|L_i|$. Such exhaustions exist by the cited
result. As there, each of the four rays crosses each cut once,
and inside each layer we have four disjoint rail segments,
possibly singletons.

**Theorem.** There are absolute positive nondecreasing
functions $w(s)\to\infty$ and $r(s)=o(s)$ on positive
integers and an absolute $c>0$ such that almost surely in
every such exhaustion
$$
                 r(s_i)\ \ge\ c\sum_{j<i}w(s_j)               \tag{1}
$$
infinitely often. In particular
$$
       \limsup_{i\to\infty}\frac{s_i}{\sum_{j<i}w(s_j)}
       =\infty,\qquad
       \limsup_{i\to\infty}\frac{s_i}{i}=\infty .              \tag{2}
$$
There is **no bounded contact recurrence hypothesis**.
The proof counts actual simple passages through the layers,
including those too large for any fixed bound on their order.
We give a finite consequence at the end.

## What one layer supplies

For any connected induced region of $s$ sites with at most
eight edges leaving it, in the dyadic-free setting of
[the passage theorem](README.md), the total number of
expanded vertices on lifts of at most two disjoint simple
carrier paths is at most $r(s)$, for some nondecreasing
$r(s)\ge1$ with $r(s)=o(s)$. Indeed the [local passage bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage)
gives $o(s)$ sites for these paths, and every site has
order at most 15. Take the maximum over all examples of
orders at most $s$, including 1 as a lower bound on the
function. The same bound holds for any layer, or consecutive
union of layers, by transferring this finite region with its
neighbors and decorations to late finite carriers.

By the [passage theorem](README.md) every such region of
order at least $T_k$ contains a $k$-flexible four-edge shore.
Take $T_k$ strictly increasing to infinity. Set
$$
              K(s)=\max(\{0\}\cup\{k:T_k\le s\}),\qquad
              w(s)=1+K(s).
$$
We may increase the $T_k$ to ensure $w(s)\le 2r(s)$.
Indeed $r(s)$ is unbounded if any infinite exhaustion
occurs, by applying it to arbitrarily many consecutive
layers and one rail. Alternatively enlarge $r(s)$ by
$\lceil\sqrt{s}\rceil$ throughout.

We need two disjoint paths through a connected group of
layers, each from an incoming to an outgoing incidence.
The input and output pairs are free for the moment. If the
group contains a $k$-flexible shore $D$, such paths can be
chosen with $k$ independent increments of two in their
**combined** cost.

* A rail visiting $D$ enters and leaves by distinct exits,
  counting the group's boundary incidences. At most two
  rails visit. Use the first entry and last departure on
  one visiting rail and replace everything in between by
  a passage through $D$. Keep a rail missing $D$ straight.
* If no rail visits $D$, link it by two disjoint paths to
  distinct vertices of the four rails inside the group.
  To see this, no deletion of at most one site can block
  all such paths. A remaining component containing a site
  of $D$ and avoiding the rails has no exit from the
  group, since all boundary incidences are on the rails.
  If no path survives, this would give a finite component
  after at most one deletion, impossible. Apply Menger
  and trim between last departure from $D$ and first
  arrival at the rails. Use these links and a passage in
  $D$ to go from the first contact to the second, in
  forward order if on one rail. Enter on the first rail
  and leave on the second. Keep a different rail straight
  as the other path.

For the second argument one can equally work in a
3-connected finite carrier graph $Q$ containing the group
with its boundary. In each case the two paths have disjoint
vertices. Any unused rail segments inside the group impose
no restrictions. Fix all other visited-site counts by the
turn-independent choices of the passage theorem.

A connected layer also allows any single move along the
edges of a connected graph on the four rail indices. Indeed
the successive contacts between different rails on paths
in the layer give connections internally off the rails, and
their index graph is connected. The moving path follows
one such connection to a vacant rail, the other stays on
its rail. As in [the five sections argument](README.md#all-six-turns-in-one-finite-shore-of-the-limit),
five connected layers allow changing any input pair to
any output pair, using straight travel whenever needed.

## Fixed boundaries for a selected block

Choose a fixed pair of occupied rails. Join them by a simple
initial passage in a fixed starting shore. We may absorb
finitely many initial layers to make parity harmless.

* If any assigned site is a nonsingleton, include it in the
  starting shore. Join the desired ports by a path through
  that site, possible by 2-connectivity and the two-fan
  lemma, or just connectedness if the site is one of the
  two prescribed ports.
  At that site either parity of cost is available.
* If all are singletons and an odd cycle exists, include it
  in the starting shore. Two disjoint links from the ports
  to distinct cycle vertices, possibly trivial, and either
  cycle arc give passages of both parities.
* Otherwise every cycle has even length.

Here shores are 2-connected by [the four-edge boundary
argument](../../boundary048/four/README.md), which uses
only the finite-set boundary inequality. The initial
passage can thus correct parity at a fixed bounded cost.
Dropping a finite prefix in (1) makes no difference after
possibly reducing the constant, since $w\ge1$.

Split the remaining layers into successive blocks of a
fixed length $d\ge\max(5,T_1)$. Use the first block as a
margin; number subsequent blocks $1,2,\ldots$. Put
$$
                    W_h=\sum_{i\text{ in block }h}w(s_i).
$$
A selected block $h$ supplies at least $W_h/(2d)$
independent increments of two, using its neighboring blocks
as margins. Indeed, if a layer in it has positive $K$, use
one maximizing $K$, extending through the rest of the
block straight on the relevant pair at each end. If all
have $K=0$, use the entire block as a connected group of
order at least $T_1$. The preceding block moves the fixed
pair to the required input, and the following one restores
the fixed pair from the output. Fix these choices once
per possible selected block, with its low-cost settings
for the increments. Triples of blocks centered at indices
separated by at least three are disjoint and therefore
independent. All untouched blocks use the fixed pair
straight through.

## Choosing selections as the endpoint moves

After processing indices $1,\ldots,h$ we require a selection
with mutual separations at least three and total weight at
least $\sum_{q=1}^h W_q/10$. We also require that adding an
index changes only a bounded final part of the construction.

Process each index in order. If it has no selected neighbor
at distance one or two, select it. Otherwise there is just
one such neighbor. Replace that neighbor if the new weight
is at least twice the neighbor's weight, and skip the new
index otherwise. To check the bound, charge each skipped
weight to the selection causing that skip. Each index while
selected receives at most two such charges of size below
twice its own weight. The replaced selections form chains
ending at surviving selections, with weights at least
doubling forward. The weight of a chain including all its
skip charges is at most ten times the final weight. This
proves both requirements.

After processing $h$ use the selected triples, traveling
through block $h+1$, and close in the **first layer** of
block $h+2$ by a simple path between the two incoming ends
there. This is possible by connectivity. Together with the
initial passage the two through paths form one simple cycle,
regardless of their final permutation. At each visited site
choose its internal simple passage as prescribed. Increments
in different blocks are independent, and parity can be
corrected by the initial passage without changing any of
them. Let $a_h$ be the even cycle length with all increments
at their low settings. Then we realize
$$
                 a_h+2t,\qquad
                 0\le t\le\frac1{20d}\sum_{q=1}^h W_q
                 \quad(t\text{ integral}).                   \tag{3}
$$
The lengths count vertices on the simple expanded cycles.
No length is inferred from a cycle in a contracted graph.

## The first crossing

We have $a_h\to\infty$, since every block before the closing
layer is crossed. When processing $h$ only blocks from $h-3$
through $h+2$ can change, apart from the fixed initial
passage. Indeed a replaced selection is at worst $h-2$
and uses the preceding block as a margin. In each block the
cycle uses at most two disjoint through paths or one closing
path. Even a path passing through several layers by an
external link to $D$ stays inside its own block. Thus, writing
$b_q$ for the total order of block $q$,
$$
              a_h-a_{h-1}\le O(1)+\sum_{q=h-3}^{h+2}r(b_q).
                                                                    \tag{4}
$$

For a sufficiently large power $P$ of two take the first $h$
with $a_h\ge P$. Then $h\to\infty$. By (3) and dyadic
exclusion, $P-a_{h-1}$ exceeds
$2\lfloor\sum_{q<h}W_q/(20d)\rfloor$. Consequently (4)
gives, for large $P$,
$$
              r(d s_i)\ge \frac1{120d}\sum_{q<h}W_q
$$
where $s_i$ is a largest layer order in those six blocks.
Here the constant absorbs the fixed cost and rounding.
All weights preceding layer $i$ sum to at most
$\sum_{q<h} W_q+6d\cdot2r(d s_i)$ apart from a fixed
initial amount. The index $i$ tends to infinity. Replacing
$r(s)$ by $r(ds)$, still nondecreasing and sublinear,
and reducing the constant proves (1). Since the right side
of (1) diverges and $r(s)=o(s)$, both assertions of (2)
follow.

## A finite consequence

For every fixed positive integer $C$ there is a finite bound
on the length of the following chains in a dyadic-free
assigned region of a primitive carrier. The initial four-edge
shore has order at most $C$. Each successive four-edge
shore adds a connected layer containing all the previous
outer ends, and layer $i$ has order at most $Ci$. We do
not require a bound on the size of the ambient carrier.

Otherwise take chains of lengths tending to infinity. In
each chain send four edge-disjoint paths from the contraction
of the initial shore to the contraction of the exterior
of the last. This is possible since a smaller separating cut
would lift to a cut of size below four with nonsingletons on
each side. Each route crosses every intermediate cut once,
and the routes are vertex-disjoint between contractions by
cubicity. Record them as four labeled through paths together
with all incidences, sites and assignments. Every fixed
number of initial layers has bounded total order, hence
finitely many marked types. Diagonal extraction yields an
infinite nested union with all these data, in which every
finite prefix with its exits occurs in finite examples.
Every cycle in the expansion is finite and hence dyadic-free.
The layer bounds and the two-link argument transfer by
finite occurrence, and the starting shores are 2-connected.
All hypotheses used in the proof of (2) thus hold. But the
limit still has $s_i\le Ci$, a contradiction.
