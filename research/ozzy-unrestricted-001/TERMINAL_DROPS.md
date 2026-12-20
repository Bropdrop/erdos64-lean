# The terminal obstruction survives arbitrarily many allowed omissions

Use the skeletons and amplification of [DROPS.md](DROPS.md). For
nonnegative integers k,R and any power P ≥ 2048·49^(k+1), there is
a finite simple 2-connected graph G with girth six, no dyadic cycle,
and a simple path Q of length P−1 from x to z avoiding y, such that

* x,y are nonadjacent degree-two vertices with disjoint neighborhoods
  of cubic vertices. The entire edge union of power-length x,y paths
  is the exceptional twelve-cycle, with its arcs of lengths four and
  eight. Its ten nonterminals are cubic. The distance to z is five
  from each terminal. No x,z
  path avoiding y has length three or seven.
* Every vertex within distance R of Q other than x,y has degree at
  least three. The induced graph on Q together with y has maximum
  degree four.
* The minimum number of vertices of Q missed by any simple P-edge
  path is **exactly k+1**. Both ends and all positions are free.

This disproves bounded-loss growth based on the stated local information.
The graph has degree-two vertices far from Q, so it does not satisfy
the global minimum hypotheses of the conjecture or the deficit minimum.
It also has adjacent high vertices, for instance w and u below both
have degree four. In the edge-minimal two-deficit setting high vertices
are independent.

The [subcubic refinement](RIGID.md) eliminates high vertices entirely.

## Two rooted starting graphs

Use a separate root r of degree one for each side. On the left take
the ordinary cycle on 0 through 11 in order, with x=0 and y=4, and
one extra ordinary edge from 2 to a new site w. Use the wires

    r-1   3-5   6-8   7-w   9-11   10-w .

The path r,1,2,3,5,6,8,7,w,10,9,11,0 uses every wire and misses
just y. No rooted traversal covers all thirteen sites. Indeed the
ordinary edges contribute equally many incidences on the six even
sites and on the seven opposite sites (the odds together with w).
The wires contribute three on the even sites and eight on the
opposite sites. A path using all sites from r has degree two at
each except its one final site, so its total imbalance is at most
three. An escape missing zero sites is also impossible. Counting
the final tail reduces the wire imbalance by at most one and the
site degrees would now all be two.

On the right take the ordinary theta with arms A-a-b-B, A-c-d-B,
A-q-f-B, add a new vertex u with ordinary edge uq, and use wires

    r-A   a-u   u-d   c-f   b-q .

Here z=q. The path r,A,c,f,B,d,u,a,b,q is a traversal. There is
an escape missing zero sites given by r,A,c,f,B,d,u,q,b,a followed
by the interior of the wire au. The far end u has already appeared.

## Amplification and assembly

Apply t=k+1 amplifications separately to each side. For the first
step use a distinct new theta for **each incidence**, so site w on
the left and u on the right each receive two different connectors.
The amplification proof uses no matching requirement on the old wires.
The new wires are a matching after the first step. Each old nonroot
wire becomes a wire joining distinct new copies and both old skeletons
have nonroot wires. The argument excluding a prefix that stops early
therefore applies without change. The minimum escape costs are now at
least t+1 on the left and exactly t on the right. The displayed paths
lift with the same old omissions, and the right escape lifts with
one more omission per step.

The ordinary left graph remains bipartite with classes differing by
one site, and the imbalance of five in the wire incidences persists. Indeed
each new theta has four sites in each class. Color its q opposite
to the old v at its connector. Its seven wire incidences meet all
sites except B, which is in the same class as q. Their net imbalance
therefore equals that of the single old incidence at v. Summing over
the new copies restores the old imbalance. In particular a full left
traversal remains impossible at every level.

Join the halves by deleting the roots and combining the root wires
into a single central wire. Add the short ordinary edge wu. The two
displayed rooted paths now form Q. Write N for the combined number
of nonroot sites and W for the number of wires including the central
one. A step multiplies the number of nonroot wire incidences by seven
and adds eight vertices and ten ordinary edges per such old incidence.
Consequently

    N = 22 + 80(7^t−1)/3       W = 10·7^t
    ordinary edge count = 24 + 100(7^t−1)/3 .

Let M be the least power of two at least 34·7^t. Give every noncentral
wire length M and the central wire length

    C = P+2 − N − (W−1)(M−1).

Then C > P/2 since N < 27·7^t and M < 68·7^t. All wires have more
than k+1 interior vertices. The core has P+1 vertices, exactly the
vertices of Q and y. The claimed degrees follow by counting incidences.

## Why the short edge cannot be used

In either half with no endpoints of a considered core path, suppose
all wires of that half are used fully, including the central incidence.
The same statement below applies to a cycle. Every copy added last
has its seven wire incidences. Its connector is forced by parity,
since the used degree at every site is zero or two. This restores
all the wire incidences of the preceding level. Repeat through all
levels. At the original site w or u both of its two wire incidences
are thus occupied by the corresponding connectors, so wu cannot be
used. The argument does not require all ordinary sites to be visited.

Now consider a core path meeting every wire interior. Suppose it uses
wu. Each half has two boundary edges, namely wu and its first central
wire edge. If both are used then the number of endpoints there is even.
It cannot be zero. With zero endpoints in that half, each visited
noncentral wire there must be traversed completely, and the preceding
parity argument excludes wu. Thus this half contains two endpoints.
If only wu is used the half contains exactly one endpoint by parity.
These alternatives require at least one endpoint in each half and hence
exactly one in each. But then neither central incidence is used, which
disconnects the visited central interior from the path. This is impossible.

## Cycle lengths and terminal paths

The ordinary graph consists of the twelve-cycle, the right theta and
the connecting path 2-w-u-q, with further thetas attached by single
edges. Its only cycle lengths are six and twelve. Any cycle using
noncentral wires but no central wire has length jM+s with j ≥ 1
and 0 < s < M. Positivity holds since the wires form a matching.
The same argument applies to an x,y path using such wires, since
both ends have only ordinary edges. None of these lengths is a power.

A cycle using the central wire has length above P/2 and at most P+1.
At length P only one core vertex is omitted, so every wire must be
traversed fully. The cycle would have to use wu, impossible by the
preceding argument. An x,y path using the central wire can have power
length only at P, which visits every core vertex. Both endpoints
are on the left, so the right half again excludes wu. Thus the
twelve-cycle gives exactly the two power paths. Between original sites all paths of length
at most seven use only ordinary edges. From either terminal the
only such route to q is along the shorter rim arc to 2 and then
2-w-u-q, proving the distance and short-path claims.

Attach binary trees and a common distant hub at the wire interiors
exactly as in [DROPS.md](DROPS.md), taking tree depth greater than
both R+1 and k+2. The same length bounds exclude any new dyadic
cycles, power terminal paths and short routes. Single-vertex deletion
still preserves connectivity. Besides the theta argument there,
the rim after any one deletion stays connected and has routes to
wire interiors from distinct original wired sites. The right theta
has the same property, and w and u each have their own two disjoint
routes to wire interiors. Thus each surviving core component reaches the hub.

## Exact cost

A P-edge path omitting at most k vertices of Q uses at most k+1
vertices off Q. It cannot reach the hub. Its core portion is a
single path meeting every wire interior, so it avoids wu and crosses
the central wire fully. If either endpoint of the core portion is in
a wire interior, that half gives a rooted escape since every other
wire there must be traversed fully. On the right it misses at most k
sites, and on the left at most k+1 including y. Both violate the
bounds above. Otherwise the path uses no outside tree, since only
wire interiors have such incidences. It spans the core with every
wire used fully, contradicting the lack of a full left traversal.

Conversely take the left half of Q, cross the central wire and take
the lifted right escape of cost t, stopping just before the far end
of its last wire. Exactly k+1 old vertices are missing. Continue k+2
edges into the tree at that position. This attains the claimed cost.

Run `python3 -I check_terminal_drops.py` for finite checks of the
starting graphs, lengths and lifted witnesses. The general argument
is written and has not been formalized in Lean.

The starting left side has three rooted paths taking all wires and
missing one site, and no such spanning path. Its two least-cost
escapes also miss one site. The right side has nine spanning rooted
paths taking all wires and two zero-cost escapes. The checker tests
the actual lifted paths, escape traces, degrees and length formulas
through t=4 with 64,022 sites and 24,010 wires.
