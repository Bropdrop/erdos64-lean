# Pairing two witness types on a ten-cycle

Let $T$ be a ten-cycle in a finite simple graph of girth ten. Assume
its ten vertices are cubic and the graph has no simple cycle of length
16, 32 or 64. No degree bound elsewhere is needed for the
conclusions below. Orient $T$ and number its vertices modulo ten.

A **paired return** on a forward interval from $i$ to $i+d$,
$1\le d\le9$, consists of two simple paths between its endpoints.
Both use only edges outside $T$ and have interiors off $T$. Closing
each with that same interval gives a 17-cycle and a cycle of length
10 or 18, respectively. These are the small scales of the odd and
even witness types in [the edge repair](../../boundary024/surgery/README.md).
The label is $(i,d,s)$, with $s=1$ for 10 and $s=0$ for 18. Intersections
between the two paths are allowed.

Make one request for each turn at a vertex of $T$ involving the
edge leaving $T$. There are twenty requests. The return on the
interval above meets the forward request at $i$ and the backward
request at $i+d$. Assume the following.

* There is a collection of paired returns meeting all requests.
  No matching or injectivity of endpoints is required.
* For any two selected returns having **four distinct endpoints**,
  their paths have disjoint interiors. Intervals can alternate in
  cyclic order. Returns sharing endpoints may intersect arbitrarily.

**Theorem (computer-assisted).**

1. The collection must include all ten labels $(i,1,0)$. Thus for
   every edge there are witnesses of lengths 17 and 18 meeting
   $T$ just in that edge and its endpoints. Even one of the
   twenty requests for which a one-edge pair of these lengths
   is unavailable rules out the proposed collection.
2. Choose one such return per edge. At a vertex $i$ consider
   the four paths for the two incident edges, read from $i$.
   Suppose there is a common initial path of length $h$ such
   that **every** choice of one path from either edge meets
   the other in precisely that initial path and its vertices.
   Then $h\in\{6,7,8\}$.
3. Two adjacent vertices cannot both have the common initial
   path property in part 2. At least **five vertices of $T$**
   violate it. In particular the common arrangement in which
   one extends each vertex along a fixed path and then joins
   the corresponding tips by separate pairs of routes cannot
   supply all twenty requests.

With maximum degree three, [a second test](PREFIX.md)
excludes even different prefix lengths for different choices at
one root. Some two paths at adjacent intervals must meet again
after diverging.

These are restrictions on actual paths. In particular they apply
to choices made from larger collections. They are stronger than
a test on each pair separately. For a **missing** request in the
[ten-cycle census](../../boundary024/density/README.md), only 18
can serve as the even length in a paired return. That census forces
at least four such requests under the subcubic hypothesis. At a
missing request the odd and even cycles opening along the same
interval also prescribe the same continuation along $T$ until
their common exit. Minimality guarantees the two cycle types
separately. It does not guarantee the same interval, the scale
restrictions or disjointness for independent endpoints.

## Enumerating possible covers

A 17-cycle using the interval also gives an odd cycle of length
$27-2d$ using the complementary arc, so $d\le8$. For a 10-cycle
the analogous length is $20-2d$, requiring $d\le5$ and $d\ne2$.
This gives the 120 initial labels in [check.py](check.py).
We need only one return of any label and may take an
inclusion-minimal cover of the twenty requests.

For any set of labels with disjoint pairs of endpoints, choose
one path per label. On $T$ the endpoints in cyclic order admit
two alternating pairings by disjoint consecutive arcs. Try both.
Follow the exterior pairs and the chosen arcs alternately from
one endpoint. If this visits every exterior pair before the
first return, we get one simple cycle. Indeed the exterior paths
are disjoint, their interiors avoid $T$ and the arcs use each
endpoint exactly once. No projected path is used twice. Otherwise
we make no inference from this pairing.

With $k$ labels, $b$ of them having $s=1$, let $L$ be the sum
of the arc lengths plus $\sum(17-d)$. Choosing the alternative
path for $j$ of the short labels subtracts seven for each, and
choosing it for any of the remaining $k-b$ labels adds one.
Thus all lengths
$$
             L-7j+r,\qquad 0\le j\le b,\quad 0\le r\le k-b
$$
are attained. The function `conflict` rejects any such length
below ten or equal to 16, 32 or 64.

The recursion `covers` selects an unfulfilled request with fewest
available labels. It branches on its first selected label in sorted
order, excluding earlier labels for that request on subsequent
branches. When a label is selected, every independent subset of
the selection including it is tested, including the singleton.
We filter initial labels by the singleton test as well. Since
there are ten endpoint positions, no more than five labels can
appear in an independent subset. These conflicts persist under
enlarging the selection. In a minimal cover each label has a
request met only by itself, so the recursion checks for that
necessary property and never allows the last private request of
a selected label to be met again. A label meeting no outstanding
request is unnecessary. These steps preserve every possible
minimal cover, and the first-choice ordering counts each surviving
one just once.

The independent tests leave 17 covers with ten labels, 70 with
eleven and 85 with twelve. There are no other sizes.

## Two returns sharing an endpoint

Consider two labels sharing exactly one endpoint $x$. Their
17-cycle paths from $x$ to the distinct other endpoints $y,z$
have total length $m=34-d_1-d_2$. Both start along the third edge
at $x$. Remove their maximal common prefix of length $h\ge1$.
If the remaining paths meet only at their start, we have a simple
exterior $y,z$ path of length $m-2h$. Otherwise take an additional
meeting. The two paths from the divergence to that meeting have
different first edges, so their union contains a cycle. They cost
at least ten steps in total. The remaining parts to $y,z$ give
a walk of length at most $m-12$, which can be shortened to a
simple path. In either case the length belongs to
$$
         \{m-2h : h\ge1,\ 2h<m\}\ \cup\ \{1,\ldots,m-12\}.
$$
Its interior is outside $T$ and it is disjoint from every selected
path on a label avoiding $x,y,z$. Thus we can test each candidate
length using that joined path and any independent subset of those
other labels. At most three other labels are needed, and the same
two arc pairings and length formula apply with the joined length
added to $L$ as a fixed term. If all candidate lengths fail for
even one such pair we reject the cover.

Only the ten labels $(i,1,0)$ together survive, proving part 1.
For part 2, the same joined-path test now applies to each length
$32-2h,33-2h,34-2h$ from the four possible choices on the two
incident edges. The only $h$ passing all three tests are 6, 7
and 8. No other properties of the two individual returns are
used here.

Finally two adjacent vertices satisfying part 2 would force the
16- and 17-edge paths of their common label to share at least
six initial and six final edges. Their middle portions are
distinct paths between the same vertices, of lengths four
and five. They give a cycle of length at most nine, impossible.
This proves part 3.

Run from the repository root

~~~sh
python3 research/boundary025/overlap/check.py
~~~
