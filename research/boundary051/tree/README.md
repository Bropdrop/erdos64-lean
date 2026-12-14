# A cycle through four-way branching

**Theorem.** Let $Q$ be a finite simple 3-connected cubic graph
in which every three-edge cut isolates a vertex. Suppose a spanning
2-factor consists of induced cycles and contracting these cycles
and merging parallel edges gives a **tree of maximum degree four**.
There is a simple cycle in $Q$ meeting every factor cycle, using
exactly two links per tree edge. The only multiplicity hypothesis
is the one forced by the cuts of $Q$.

As [in the degree-three case](../../boundary050/joins/PRIMITIVE.md),
links are the edges between cycles. Every site of a factor cycle
has exactly one link. All links in one tree edge form a cut of
size at least four since both sides contain whole cycles. Root
the tree at a leaf, setting aside the immediate one-vertex case.

## The induction invariant

For a nonroot tree vertex $v$, put a graph $F_v$ on the contacts
of its parent links. Call a pair feasible, or adjacent in $F_v$,
if a simple path between the two sites within the subtree of
$v$ visits every factor cycle in that subtree and uses exactly
two links per internal tree edge. Its image at the parent is
a possible excursion. We prove the following invariant.

* $F_v$ contains a clique of size four.
* Either it has at least two universal vertices, or it has a
  clique $R$ of size six such that every vertex has at least
  four members of $R$ in its **closed** neighborhood.

In particular it is connected. In the second alternative, every
vertex even has a neighbor in the clique. Completeness always
suffices since there are at least four links.

Here are the conventions for applying the induction. On the
cycle at $v$ the parent contacts have one color, and each
child has its own color. A feasible child pair supplies a
simple excursion between its two contacts. Excursions in
different children have disjoint interiors, all off this
cycle. For a prescribed pair $x,y$ of parent contacts use a
virtual edge between them. When the selected pairs, including
that edge, and one of the two alternating matchings of
consecutive selected contacts give one circuit, replace the
matching by the corresponding disjoint arcs of the cycle.
Deleting the virtual edge gives the desired simple path.

On a linear segment containing a clique of four contacts
per child for up to three children we can insert all their
excursions in order. Scan up to the first repeated color,
using just those cliques. Insert its excursion using these
two contacts and ignore the color thereafter. Begin again
strictly after that repeat. Each still needed color has lost
at most one contact at each step, so the process succeeds.
No order on the cliques is required.

A leaf gives all pairs. With one child, one open arc between
$x,y$ contains at least two of the four clique contacts, so
again all pairs work. With two children, the
[two-child argument](../../boundary050/joins/PRIMITIVE.md#where-a-pair-can-fail)
applies. In detail, if one child has contacts on both open
arcs then its connected graph supplies a feasible pair
interlacing $x,y$. With any feasible pair for the other
child one of the two matchings works. Otherwise both children
on one arc can be visited by the linear scan. Thus a failure
separates the two entire child sets on opposite arcs.
Within each arc the interval spanning that child's contacts,
together with the entire child subtree, has just two rim edges
out and the parent links in that interval. Each side of the
cut has a whole cycle, hence at least two parent contacts
are strictly inside each interval. These four are universal,
because a parent site inside either interval cannot separate
the child sets by pairing with any other site. Here the two
intervals are fixed by the two child sets alone, ignoring
parent sites.

## Three children and a failed pair

Now suppose there are three children. Write $P$ for the two
prescribed parent contacts $x,y$. Say a child is split if it
has contacts on both open $x,y$ arcs. When a child splits,
its connected graph supplies a feasible pair across the arcs.
Call such a pair a crossing pair. Suppose that $x,y$ fail.

We give the small cyclic-order checks explicitly. For four
pairs of contacts, a consecutive matching fails to give a
single circuit exactly when there is a nonempty proper set
of colors all of whose ends are matched within that set.
This follows by identifying each pair, giving a 2-regular
multigraph on the four colors. In particular it suffices
to check single colors and partitions into two pairs of
colors.

There is at most one split child. Otherwise take crossing
pairs for two children $A,B$ and an unsplit pair for $C$
from its clique of four. Up to reversal and exchange of
$A,B$, the cyclic words and a working matching are below.
In this table and throughout, the matching numbered 0
uses positions $(1,2),(3,4),(5,6),(7,8)$ and the matching
numbered 1 uses $(2,3),(4,5),(6,7),(8,1)$.

Take the shorter selected arc to have the order $PABP$,
interchanging the two split children if necessary. A working
choice for each possible suffix is

| Suffix | ABCC | ACBC | ACCB | BACC | BCAC | BCCA | CABC | CACB | CBAC | CBCA | CCAB | CCBA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Matching | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |

For the remaining cases, ignore all parent contacts in reading
the cyclic order of the three child sets. Call a child a
**block** when its contacts are consecutive in this order.
Its interval on the actual cycle includes all sites from the
first to the last contact in this run, including intervening
parent sites. This interval is independent of the failed pair.

If no child splits, the three cannot all be on the same arc,
by the linear scan. Hence one child forms a block on one side
and the other two are on the other side.

Suppose just $C$ splits and use a crossing pair of $C$.

### The other two children on opposite arcs

Say $A$ lies on $X$ and $B$ on $Y$, orienting **both** open
arcs from $x$ to $y$. The two ends of the crossing pair must
either both precede all $A,B$ contacts on their respective arcs
or both follow them. Indeed the table gives a working matching
for each order of two feasible pairs and the crossing pair,
with a dash if neither works. Rows give the order on $X$,
columns on $Y$. The full word starts at $x$, traverses $X$,
passes $y$, then traverses $Y$ in **reverse**.

| | CBB | BCB | BBC |
|---|---|---|---|
| CAA | — | 1 | 1 |
| ACA | 0 | 0 | 1 |
| AAC | 0 | 0 | — |

In particular if the end on $X$ separates two $A$ contacts,
connectivity of the child's graph gives a feasible $A$ pair
straddling it, impossible. The same holds on $Y$. Thus the
claim about all contacts follows from the table.

If $A$ is not a block, there is a $C$ contact strictly
between two $A$ contacts. It has no neighbor in $Y$ in the
feasibility graph of $C$. We claim that **all** $C$ contacts
on $Y$ lie on the same side of the $B$ contacts. If the
feasibility graph has a universal vertex, it must be on $X$.
Every $C$ contact on $Y$ forms a crossing pair with this
vertex, proving the claim. Otherwise take the six-clique $R$
from the invariant. At least four members of $R$ are on $X$,
by the contact between the $A$ contacts. If $R$ meets $Y$,
all its members on $X$ lie on the same side of the $A$ contacts
by the crossing-pair rule, and every $C$ contact on $Y$ has a
neighbor among them. If $R$ is entirely on $X$, any two $C$
contacts on $Y$ have a common neighbor there by the four-of-six
bound. This proves the claim in either case.

Consequently $B$ is a block. Moreover at one end of $Y$ there
are **no** other child contacts between that end and the $B$
block. The same reasoning with $A,B$ exchanged applies if $B$
is not a block.

### The other two children on the same arc

Let $X$ contain both $A,B$ and $Y$ contain only $C$. The $X$
end $c$ of **each** crossing pair must separate the entire $A$
set from the entire $B$ set along $X$. Here is a short check.
If a feasible $A$ pair straddles $c$, take any feasible $B$
pair. Up to exchanging the names $A,B$ the possible orders
on $X$ with a straddling $A$ pair and working matchings are
as follows. The full word is $P$ followed by this order and
then $PC$.

| Order | ACABB | ACBAB | ACBBA | ABCAB | ABCBA | ABBCA | BACAB | BACBA | BABCA | BBACA |
|---|---|---|---|---|---|---|---|---|---|---|
| Matching | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |

Thus neither $A$ nor $B$ can have contacts on both sides of $c$,
by connectivity. If both sets were on one side, the linear
scan there would give consecutive pairs, with order $CAABB$
or $AABBC$ up to names. Matching 1 or 0 respectively works.
This proves the separation. Write $A$ before $B$.

Neither block can have a $C$ contact buried between its first
and last sites. Such a contact $s$ would have no neighbor in
$Y$ in the feasibility graph of $C$. In the six-clique case
at least four members of that clique would then lie on $X$,
allowing a linear scan of all three colors on $X$. Otherwise
there is a universal vertex on $X$, necessarily an end $c$ of
a crossing pair. Use the feasible pair $s,c$ instead. If $s$
is between $A$ sites, choose a feasible $A$ pair straddling
$s$ and any feasible $B$ pair. The resulting order is
$PACACBBP$, for which matching 0 works. Reverse the order
and exchange the names for $s$ between $B$ sites. Thus both
$A$ and $B$ are blocks.

## Recovering the invariant from the cuts

Every failure produces at least one block. Each block interval
contains at least two parent contacts in its interior. Indeed,
take the interval and the whole subtree of that child. Its
boundary is the two rim edges plus the parent links inside,
and both sides contain whole cycles.

A parent contact strictly inside a block $A$ can be in a
failed pair only if **all three** children are blocks and
the other parent contact is between the other two blocks.
To see this, if the other contact is also inside $A$, then
either all child contacts are on one arc, or $A$ splits
and all of its contacts on the arc carrying $B,C$ are at
the ends of that arc. Neither permits failure by the scan
and the same-arc case. If the other contact is outside
$A$, then $A$ splits. Again if $B,C$ lie on the same arc,
no crossing end of $A$ can separate them there. Thus $B,C$
must lie on opposite arcs. As $A$ is a block, the other
child contacts on each arc form a single block adjoining
the other parent contact, as claimed.

If there are exactly two blocks, their four interior parent
contacts are therefore universal. If there are three, take
two such contacts per block for a six-clique. Every parent
site between blocks is adjacent to all four chosen sites
of its neighboring blocks, and sites within blocks have
all six in their closed neighborhoods.

Finally suppose there is only one block, say $A$. The two
interior parent contacts there are universal. On the linear
complement of this block take the interval from the first
to the last $B$ or $C$ contact. It too contains at least
two parent contacts, by taking this interval together with
both child subtrees and counting the exits. They are all
mutually adjacent. Indeed any failed pair must have at least
one site outside this interval. With no child split this
follows from the separation of the two sides. With a split
child only the opposite-arcs case is possible, and there
the unique block has no other child contacts between it and
one of the failed sites on its arc. Thus this site is in the
gap immediately next to $A$. This proves the assertion.
Together with the two universal contacts we have a four-clique.

This completes the induction. Choose any feasible pair at the
only child of the root leaf and close its excursion by either
arc on the root cycle. The required cycle is simple by the
disjointness of all lifted arcs and excursions.

## Allowing chords

There is a stronger version. Permit arbitrary chords at vertices
of tree degree at most three and at **one** further tree vertex
of our choice. In particular a single four-way branch can have
any chords. Moreover at all other four-way branches no chord
restriction is necessary if none of the three children form a
block in the cyclic order of the child contacts.

To see this, root at the distinguished vertex if present, deleting
loops as well as merging parallel edges when forming the tree.
At a rooted two-child node the
[interval argument](../../boundary050/joins/CHORDS.md#an-interval-lemma)
allows chords. It requires exactly connectivity of the child
feasibility graphs and a pair available on one of the two sides
of any position among a child's contacts. The latter follows by
splitting a four-clique. For clarity, enlarge the interval of one
child toward every chord leaving it, using a linear cut at a
fixed contact of the other child. If a chord first goes to the
opposite open arc of a failed parent pair, the interval lemma
routes an excursion through the first child to the chord.
On the other side, one of the two directions from the chord
contains two of the four clique contacts for the other child,
giving the second excursion. This contradicts failure, so the
chord-closed intervals again give at least four universal contacts.

At a nonroot three-child node, read the order ignoring all
chord endpoints. Chords may be ignored completely until
[the cut counts](#recovering-the-invariant-from-the-cuts).
In fact they are harmless whenever each block interval and,
in the one-block case, the interval spanning the other two
child sets each contain at least two parent contacts.
One sufficient condition is that no chord leaves any interval
being counted. With no blocks, every pair already works.

At the root with two to four children apply the
[circle selection lemma](../../boundary050/joins/BUNDLES.md#a-selection-lemma-on-a-circle)
to a four-clique of each child, with all pairs accepted on
that clique. Four sites per color suffice and we ignore all
chords. The cases of zero or one child at the root hold as
before.

## Consequence for assigned regions

Under any of these tree hypotheses, the same
[local bound](../../boundary050/joins/CHORDS.md#consequence-for-dyadic-cycles)
holds. For every set $U$ of $m$ sites with $b$ outgoing
edges, if its expansion with any of the seven assignments
is dyadic-free then
$$
                         m\le C(1+b)
$$
for an absolute non-effective constant $C$. Otherwise take
$m\to\infty$ and $b=o(m)$. The portions in $U$ of factor
cycles leaving $U$ form at most $b$ disjoint simple paths.
They cover only $o(m)$ sites by
[packet 048](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage).
The factor cycles wholly inside $U$ therefore number
$\Omega(m)$, since opening $o(m)$ of them could cover
only $o(m)$ sites by the same bound. But the simple cycle
meeting them all, restricted to $U$ and opened if necessary,
gives at most $1+b$ paths meeting them all. This contradicts
the bound. No inference uses a contracted cycle length.

The [short checker](check_orders.py) verifies the tables above
directly from the eight selected contacts, including coverage
of the required cyclic orders. It does not enumerate graphs.
