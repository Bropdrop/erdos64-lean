# What an exact local replacement cannot do

Use the two-deficit minimum of CHAINS.md in the double-theta case.
After merging x,y into w the local graph F₀ consists of the six paths

    A w r B     C w R D
    A z s B     C z S D
    A p q B     C P Q D

The 15 original vertices leave room for 14 in a comparison of
strictly smaller order. The question here is whether a replacement
can transfer cycles simply by reproducing the lengths of all its
local port-to-port paths in F₀. This is a necessary test for such
an exact local strategy, even before checking several disjoint
passages simultaneously. All cycles in the full merged graph
using an edge outside F₀ are nondyadic, by the definition of the
union of the power paths.

## The model and obstruction

Take eight different labelled ports r,s,q,R,S,Q,p,P. Allow any of
them to be omitted. A candidate G is a finite simple graph on at
most 14 vertices with the retained ports at distinct vertices.
Charge one unit for each omitted port, give one exterior incidence
to each retained port, and require

    number omitted + Σᵥ max(0,3 − deg_G(v) − [v a retained port]) ≤ 2.

This is the budget for eight individually attached ports with
one exterior edge each, counting each lost incidence at full cost.
The model is intentionally explicit. A high attachment with extra
degree to spare, more than one exterior edge at a port, or a chord
joining two ports may suggest a different budget.

**Claim.** No such G simultaneously satisfies these two conditions.

* G contains no simple four- or eight-cycle.
* For every two distinct retained ports, every simple path length
  between them in G occurs between the same two ports in F₀.

In fact, after pruning, the only tests needed beyond parity and the
cycle exclusions use distances one and two and a four-edge q,Q path.

## Reducing to bipartite graphs

Since G has at most fourteen vertices, every nonempty subgraph has
ordinary total deficit at least three. This follows by the order
minimum, since the diagram itself places at least fifteen vertices
in H, and no dyadic cycle fits in G apart from the excluded lengths.
A component with zero or one port may be dropped. The latter uses at
least two deficit after its port credit, and omission costs only one.

For a connected component with at least two ports, keep just the
union of simple paths joining its distinct ports. This consists of
whole blocks. One way to see it is to mark the port positions in
the block-cut tree (a port at a cut vertex marks the cut vertex).
Retain the smallest subtree spanning the marks. Each retained block
has a passage between two distinct vertices that can be extended
to a path between ports. This includes a block containing two ports.
In a 2-connected block every edge lies on a path between any two
specified distinct vertices, by the disjoint paths theorem applied
to the two ends of that edge and the two specified vertices.
A retained bridge simply supplies its edge.

Each discarded branch has no ports and attaches at just one
retained vertex v. Its discarded vertices cost at least one deficit
in G, since restoring v to the branch contributes at most two and
the resulting graph has ordinary deficit at least three. After the
pruning every retained vertex has degree at least two counting its
port credit, so it costs at most one. Charging an increase only at
vertices with a discarded branch shows that the budget still holds.

A retained nonbipartite block is impossible. In such a block there
are paths of opposite parity between any two distinct vertices.
Indeed connect the vertices disjointly to an odd cycle at different
positions, stopping on first contact and allowing trivial paths.
The two arcs give both parities. Extending through the fixed other
blocks would give both parities between the same retained ports,
but F₀ is bipartite. The pruned graph is therefore bipartite. Its
classes in each component can be oriented to put the retained
r,s,q,R,S,Q on the column side and p,P on the row side, as in F₀.
Every row has at least one neighbor.

## Finite classification

Run `python3 -I check_caps.py`. The checker enumerates all paths in
F₀ to get its port length sets. For each choice of omitted ports and
class sizes n,k with n+k ≤ 14, write a,b for the retained port lists
in the two classes and h for the remaining budget. There must be at
least max(3n−|a|−h, 3k−|b|−h) edges. At either side, the sum of
binomial(degree,2) cannot exceed the number of unordered pairs on
the other side, by square exclusion. Equalizing the degrees to within
one gives the smallest such sum for the lower bound on edge count,
used to skip impossible sizes.

Enumerate neighborhoods of the row vertices as nonempty bit sets.
A column pair appearing in one row must admit length two in F₀.
Keep p and P first when present and require their port neighbors to
be old neighbors. They cannot have a common neighbor since length
two between them is absent in F₀. Any two rows share at most one
column. Repeated rows of size one are impossible since each costs
at least one, a nonport costs two, and two port rows cannot overlap.
Thus one can order the remaining rows by increasing mask. The only
other early tests bound deficit or the maximum attainable edge count.

For each four rows try the three cyclic orders up to reversal.
Four different consecutive overlaps are exactly an eight-cycle,
as each overlap has size at most one. The last test looks for a
common column of a row containing q and a row containing Q. The two
rows are distinct and the common column differs from q,Q by the
length-two tests. This gives a four-edge path. The old q,Q spectrum
is exactly {6,8,10}.

| Omitted | Before eight-cycle test | After | After q,Q test |
|---|---:|---:|---:|
| 0 | 224 | 16 | 0 |
| 1 | 472 | 0 | 0 |
| 2 | 66 | 0 | 0 |

These are search patterns with labelled columns and ordered nonport
rows, not isomorphism classes. In particular every surviving candidate
before the last test introduces a four-edge q,Q path.

The obstruction does not exclude transfer arguments using information
about the exterior length spectrum, changes to exterior vertices, or
different degree accounting. It does not refute the double-theta
case itself. The proof is written and the finite check is outside Lean.

## Explicit near miss

For a concrete survivor of the eight-cycle test, take the following
row neighborhoods on columns r,s,q,R,S,Q,i,j.

    p   q i
    P   Q j
    A   r s q
    B   R Q i
    C   R S j
    D   r i j

Only s,S consume deficit, one each, after the eight port credits.
The path q,p,i,B,Q has length four. If the exterior supplies a fresh
twelve-edge path from q to Q it closes to a sixteen-cycle. In F₀
the same exterior path closes only to lengths 18,20,22. Thus even
allowing a change of dyadic exponent would not repair this particular
single-passage transfer using only the original local routes. This
exterior path is a test with fresh degree-two vertices, without a
claim that it occurs in H.
