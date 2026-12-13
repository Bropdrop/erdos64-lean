# Two forced narrow faces at the five-face circuit

Use the [A/B structure](../../boundary028/triple/README.md)
with all ten-cycles as faces. Suppose that a shortest balanced
incidence circuit $C$ has five face positions and no extra
meetings between them. Consider the following particular
[core](../lifts/README.md), with join $i$ between positions
$i$ and $i+1$ modulo five. The join widths and shorter arc
lengths are respectively
$$
                 w=(1,3,1,1,3),\qquad d=(1,1,1,4,1).
$$

**Lemma (finite check).** If the graph has no 16- or 32-cycle,
the narrow faces at joins 1 and 4 are distinct, and neither is
of type $F_2$. In particular each has at most one wide run.

**Component bound.** The five core faces already contain at least
three $F_1$ faces. This is the bit count in every row of
[the tiling results](../lifts/counts.txt) beginning with
`tilings 11141 18` and having shortcut type zero. Both narrow
faces are outside the circuit since there are no extra meetings.
They lie in the same component. Consequently, writing $F_i$
also for the component count of faces with $i$ wide runs,
$$
                         2F_0+F_1\ge5 .
$$
By the [contact counts](../../boundary028/triple/README.md#counting-the-two-kinds-of-contacts)
this equals $4c/5$, where $c$ counts isolated doubles in that
component. It follows that $c\ge10$ and $2F_0+F_1\ge8$.

## Construction and coverage

Run from the repository root

~~~sh
python3 research/boundary029/five/check.py
~~~

The checker builds the five prescribed joins, numbering each
along its path, then the two remaining arcs at each position.
As in the [six-face check](../six/README.md), the short and long
arcs end at the first and last vertices of the outgoing join.
At the incoming join their ends are in this order or reversed
according to the bit of that join in a mask $b$. The all-short
lift has length $8+\sum_i w_i b_i$. By balance and odd join
widths we must try all masks of even parity. Eight of these
pass the graph test. In order they are $3,6,10,15,17,20,24,29$.
The core has vertices 0 through 35.

For a face outside the core, at most two contacts meet the core.
Indeed trace a leg from this face through each such contact to
the incidence circuit, stopping at the contact if scheduled,
otherwise at a core face. Legs of distinct contacts have disjoint
interiors and different ends by linearity. Each has length at
most two. After switching labels on the circuit to zero, each
pair sum is one. Otherwise the two legs and the shorter circuit
arc give a balanced circuit of length at most $4+5<10$.
Three such pair sums are impossible.

A site is the part of one such contact visible both on the
external face and in the core. It is a single edge or a
three-edge path, according to whether just the middle edge
or the whole wide run is common. Its ends have degree two
in the core since the exterior face uses a further edge there.
All common vertices are accounted for since meeting faces
share a contact.

For the narrow face $N$ at each width-three join, take the
middle edge of that join first. If there is no other site
the remaining nine edges have fresh interior. Otherwise try
every one- or three-edge site in the core with degree-two
ends, disjoint from the initial edge, in both directions and
with every positive split of the remaining budget between
the two connecting paths. Their interiors are fresh and
mutually disjoint. Of the 92 surviving narrow placements,
none meets the middle edge of the other width-three join,
proving distinctness.

Number the vertices of $N$ from zero in traversal order with
the initial edge $01$. If $N$ has type $F_2$, its other two
runs are wide, on vertices $2,3,4,5$ and $6,7,8,9$. Thus the
additional site, if any, uses one entire such run or just its
middle edge. This leaves 36 possibilities. In each there is
at least one wide run entirely off the core.

## The required second wide face

For each untouched run the contact requires a second wide
face $M$ using all three edges. It cannot be in the core.
Its intersection with $N$ is exactly that path by linearity.
Besides this initial site it has at most **two** sites meeting
the core by the same leg argument. Therefore with the base
now enlarged by $N$ try zero, one or two further sites, again
of one or three edges, with endpoints of degree two in the
enlarged base. Try them in all orders and directions with
positive gaps, forbidding repeats in the traversal. This
even permits a site in the enlarged base without checking
its compatibility with the run structure. The base vertices
exhaust all possible intersections, so all gaps have fresh,
disjoint interiors.

The initial graph test traverses all simple cycles up to length
32 from their least vertex. At an insertion of a gap of length
$k$, every new cycle uses that gap with an old simple path
between its ends. The routine `possible` tries all such paths
up to total length 32, rejecting lengths below ten, 16 and 32.
It checks the two free incidences as well. Earlier inserted
gaps remain in the graph during each test. All 52 requests for
a second wide face fail. Thus neither narrow face can be $F_2$.
