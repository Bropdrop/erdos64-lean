# Contacts and simultaneous choices on short cycles

This packet continues [018](../boundary018/README.md) from
`c23b48f14396b7f7fec4728d318fd4f2d1429fbd`. The new Lean proofs
are at `70f7c3ccf07323b3225275930cd1aee12f8953f3`. A dyadic
cycle is a simple cycle of length a power of two at least four.
The general conjecture remains open.

A **minimum** here means a nonempty finite simple dyadic-free graph
of least order with $D=\sum_v(3-\deg v)_+\le1$. Some arguments
also minimize the number of edges, as indicated. An ordinary
counterexample would give such a minimum. The
[terminal reduction](../../docs/TERMINAL_SELECTION.md) explains
why the degree-two exception matters.

## Four Lean statements

The [independent statements](../../ContactChallenge.lean) specify
the actual path predicates, endpoints and degree sums. The exterior
$H$ is finite, simple and dyadic-free. The smaller-order hypothesis
is `OneDeficitBound` at $|H|+2$ for the first result and $|H|+3$
for the other three. It asserts the dyadic conclusion for all
nonempty graphs of deficit at most one of order strictly below
that argument. It holds in particular for a triangle deletion
from a minimum. All powers $P$ below may differ.

* [contact_star_path](../../Erdos64/ContactStar.lean) joins one
  new vertex to $A$. If the resulting deficit is at most one,
  $H$ has a simple path of length $P-2$ between distinct members
  of $A$. Open the smaller graph's cycle at the inserted vertex.
* [contact_split_paths](../../Erdos64/ContactSplit.lean) uses
  two new vertices on possibly overlapping $A,B$, with an
  optional edge between them and the same deficit budget.
  A cycle using one insertion gives a within-set path as above.
  Using their edge gives a cross path of length $P-3$. Otherwise
  removing both gives two cross paths with disjoint vertex sets
  and lengths summing to $P-4$. A cross path can be trivial.
* [triangle_contact_pair](../../Erdos64/ContactTriangle.lean)
  assumes distinct $x,y,z$, degrees at least two, at least three
  off those contacts, and no path from $x$ or $y$ to $z$ of
  length $P-3$. Then $x,y$ have a simple path of length $P-2$.
  Use the joined split on $\{x,y\}$ and $\{z\}$. Two disjoint
  cross paths are impossible.
* [triangle_contact_at](../../Erdos64/ContactTriangle.lean) uses
  the joined split on $\{x,y\}$ and $\{x,z\}$ for distinct
  contacts, with the explicit deficit budget. Exclude cross
  paths between distinct contacts of length $P-3$ and paths
  from $y$ to $z$ of length $P-4$. Then $x$ has a simple path
  of length $P-2$ to $y$ or $z$. In the disjoint case the shared
  contact forces a trivial path and the forbidden $y,z$ path.

For a triangle with three cubic corners in a minimum these
exclusions follow by closing through one of its two arcs.
Every exterior contact must participate in a successful pair,
so **at least two pairs** work even when the degree-two exception
lies elsewhere. All three work with no exception. The application
from the ambient triangle is a [written proof](high/LOCAL.md).
The four exterior statements are formalized. The independent
challenge placeholders are outside the proof imports.

## What the graph must supply

These are written arguments, with finite checks where specified.

* [Ordinary pentagons](plain/README.md) with disjoint two-edge
  links covering the positions except possibly on one block,
  one link at most per pair, force a dyadic cycle. The
  [three-cycle theorem](plain/TURNS.md) rules out simultaneous
  failure of the three comparisons, including on graphs of links
  with odd cycles. There is also a [permutation version](plain/PERMUTATIONS.md)
  using a local coloring hypothesis.
* [Pentagons of contracted triangles](many/README.md) are
  disjoint and their direct links form a forest. The
  [dual projection](many/CODES.md) allows two simultaneous
  turns in one pentagon without repeating a vertex.
  [Three polynomial counts](many/POLY.md) force at least
  $\lceil(21p+44)/16\rceil+c$ vertices outside $p\ge3$
  such pentagons with $c$ forest components in a minimum.
  There is no degree ceiling. If each outside vertex touches
  at most three blocks the bound is $2p+c+1$.
* [Nine and ten](many/LONGER.md) use finite sumsets.
  [All higher scales](many/SCALES.md) use an analytic argument
  for links of bounded relative cost with contacts in stated
  distance ranges. A ring on $m$ distinct blocks with dyadic
  $m$ lifts to length $2Dm$ at scale $D$. Four links need
  not improve an optimal packing, even locally.
* [Triangle groups](high/GROUPS.md) and [links at high vertices](high/LINKS.md)
  rule out additional covers, including the fully linked groups
  with at least three triangles at every center. The
  [matching formula](high/MATCHINGS.md) accounts for every degree
  lost in simultaneous contractions including triangle edges.
  [Bridge tests](bridge/README.md) compare actual path spectra
  with smaller two-port replacements.
* [Forced contact paths](turn/README.md) have many wide returns
  or disjoint four-edge departures. The proof uses finite searches.
  The [59-vertex control](control/README.md) requires 26 distinct
  outside neighbors when its vertices have ambient degree three,
  and [21 with arbitrary larger degrees](control/HIGH.md), under
  the five listed cycle exclusions. These are local computer-assisted
  bounds on a specified subgraph.

Run `python3 evidence/replay_boundary019.py` to rebuild the finite
checks. Its source inventory, logs and exit codes cover the computations.
The arithmetic at large scales is proved separately for all scales.
The [continuation record](../../docs/CONTINUATION.md) distinguishes
the outstanding structural step from these exclusions.
