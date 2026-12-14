# Two exact three-edge intersections cannot overlap in one edge

**Theorem (computer-assisted).** Let $G$ be a simple cubic graph of
girth ten in which every edge lies on a ten-cycle, called a face.
Assume there are no simple cycles of lengths 16 or 32. Fix a face
$A$. Among its paths of length three that are exact intersections
with other faces, no two have just one edge in common.

There is no bound on how many faces may use an edge or a turn.
The proof uses only the local edge coverage around a chain of
five faces. It also works for an edge cover by a selected family
of faces, with all intersection assertions applied to that family.

## Two exits

Distinct faces that meet share an edge by cubicity, and they meet
in a single path. In fact each common vertex is within distance
four along the first face of some endpoint of a common edge. That
short segment must coincide with a shortest path on the other
face since their lengths sum to at most nine. For $k$ common
edges the two remaining arcs form a simple cycle of length $20-2k$.
Hence $k$ belongs to $\{1,3,4,5\}$.

Let $A,B$ meet exactly in the stem $u,x,y,v$, in that order.
The other two paths between $u,v$ are rails of length seven.
A face using the third edge at $x$ has the following options.

* It uses $xy$. It cannot continue to $v$, since it must then
  follow one rail and meet the other face in exactly two edges.
  Thus it uses the third edge at $y$ too. It meets the whole
  theta just in $xy$ and its endpoints. Call this a central exit.
* It uses $xu$ and continues on one rail, say that of $A$.
  Call this a left exit. It meets $B$ exactly in $xu$ and
  meets $A$ in an initial path of length $d$ from $x$ consisting
  of $xu$ and $d-1$ edges of this rail. Here $d=3$ or 4.
  Indeed $d=5$ would allow the complementary five-edge path
  to close along $xu$, the whole other rail and the remaining
  three edges of this rail, giving a simple 16-cycle.

The descriptions include **all** meetings with the theta.
The symmetric option at $y$ is a right exit. In particular if
a face has two exact three-edge intersections overlapping in
one edge, call the intersections the stem and the path of a
left exit of length three. The second path contains $xu$ and
continues on the first face's rail away from $u$.

**Forced continuation.** Given such a left exit, a central exit
is impossible. Every right exit has length three and follows
the opposite rail. Moreover the two exit faces are disjoint.

Here and below, claims of impossibility use the
[finite check](check.py) justified at the end. For each of the
five options for the face covering the third edge at $y$, the
following table gives the enumeration. The left exit outside the
theta runs from $x$ to the second rail vertex from $u$ in seven
edges. For the central exit the key is the length of the common
exterior prefix. In the other rows only disjoint exterior paths
can pass the direct tests.

| Exit at $y$ | Tested | After girth, 16, 32 | Numbers of states by depth in the coverage check |
|---|---:|---|---|
| Central | 5 | prefix 1 or 4 | 1,3,3 and 1,3,4 |
| Same rail, 3 | 79 | disjoint | 1,3,2,1 |
| Same rail, 4 | 57 | none | |
| Opposite rail, 3 | 79 | disjoint | retained |
| Opposite rail, 4 | 57 | disjoint | 1,1 |

All cases subjected to the coverage check fail. In the retained
row the two rail segments are disjoint, so disjoint exterior
paths give disjoint faces.

## Why five faces suffice

Starting with the left exit and $A,B$, use the forced continuation
and call the four faces in order $F_0,F_1,F_2,F_3$. Thus $F_1=A$
and $F_2=B$. The pair $F_2,F_3$ shares three edges, the first of
which is also the last common edge of $F_1,F_2$. Now $F_1$ is a
left exit for this new stem. Reapply the rule to obtain $F_4$.

Temporarily number the consecutive vertices of the resulting
overlaps $t_0,\ldots,t_{13}$. Each face $F_i$ consists of the
segment
$$
             t_{2i},t_{2i+1},\ldots,t_{2i+5}
$$
and a five-edge path between its ends. To see the numbering,
put the $A,B$ stem at $t_4,t_5,t_6,t_7$. The first two steps
along $A$ from $t_4$ are to $t_3,t_2$. The first two steps
along $B$ from $t_7$ are to $t_8,t_9$. The outer two exit
paths each have length seven. Use two steps on each from
$t_2$ and $t_9$ to continue the numbering in both directions.
The next application uses $t_6,t_7,t_8,t_9$ as stem and must
continue along $F_3$ on the right. Thus the numberings agree.

Every four consecutive faces in this description have exactly
the indicated intersections. In either window the central pair
forms the original theta, and the first and last faces add paths
with interiors off this theta and disjoint from each other.
In particular positions in the two windows cannot be assumed
independent. Only $F_0,F_4$ might have extra meetings. They
are distinct, for $F_0$ meets $F_1$ and $F_4$ is disjoint from
$F_1$.

Use $F_1,F_2,F_3$ as a core. This leaves two seven-edge paths
with interiors off the core, from $t_2$ to $t_5$ and from $t_8$
to $t_{11}$. If they are disjoint, the following cycle of length
32 is simple. In the display a double arrow denotes the
five-edge path on the corresponding face, and the other arrows
use the numbered segment.
$$
 t_0\to t_2\Rightarrow t_7\to t_6\Rightarrow t_{11}
 \to t_{13}\Rightarrow t_8\to t_9\Rightarrow t_4
 \to t_5\Rightarrow t_0 .
$$
Its length is $5\cdot5+2+1+2+1+1=32$.

To include every possible intersection, test all 79 placements
of these two seven-edge paths. Eight pass the direct tests.
All eight have just one common edge. In every case an original
vertex of degree two has **no** way to cover its third edge.
The check stops at depth zero. Thus the five faces cannot
occur, proving the theorem.

## Coverage of the finite computations

The checker uses ordinary unweighted graphs and the following
complete construction.

1. For the first test start with the theta. For the second
   start with $t_2,\ldots,t_{11}$ and the three corresponding
   five-edge paths, all interiors distinct. The two new paths
   have lengths $d,f$. If they have a common endpoint, they
   share a nonempty prefix through the forced third edge.
   Only the central row uses this case, with $x$ the only
   shared vertex in the core portions of these two faces.
   The prefix has length one through five. Otherwise include
   disjoint paths and all placements of a shared path of length
   $k\in\{1,3,4,5\}$ internal to both, in either orientation.
   All other interior vertices are new. These cases exhaust the
   possibilities by connectedness of the face intersections.
2. Search simple cycles in each union starting at their least
   vertices, not revisiting vertices before closure. Reject
   lengths below ten, 16 and 32. Reversal causes no issue,
   and positive edge lengths allow stopping at 32.
3. For each union to which coverage is applied, every original
   vertex still of degree two needs a face using its third edge.
   The recursive check `exclude` chooses one such vertex $x$
   and tries every extension supplying that face. Each extension
   makes $x$ cubic, so the depth is bounded by the original
   number of vertices. A state at which all requests have been
   met would be a failure of this proof. No such state occurs.
   To reduce branching choose a vertex with the fewest extensions,
   stopping the count at a competing vertex once it cannot
   improve the current choice.
4. At any stage the current union has minimum degree two. A face
   through the requested third edge consists of paths of new
   edges with fresh interiors between vertices of degree two,
   alternating with nonempty paths of old edges. A single new
   edge between old vertices counts as a new path of length one.
   Two such new paths cannot run consecutively through an old
   vertex since that would require degree four. Start with the
   new path at $x$, forbid repeated old vertices except the final
   return, and use every possible positive length and every
   possible next old neighbor, requiring a total of ten. This is
   `covers`. An actual face in a putative extension is represented
   by taking all its visits to the current union, including any
   meetings with paths inserted at earlier stages.
5. Before using any new path, `links` checks all simple paths
   of length $d\le31$ between its ends in the current union,
   forbidding new lengths $k$ with $d+k<10$ or $d+k$ equal to
   16 or 32. These restrictions persist on further insertion.
   For an extension with several new paths, `extend` inserts them
   successively and repeats the check at each subsequent insertion
   to catch cycles using more than one. Every newly forbidden
   cycle uses the last inserted path in full. These tests can
   never remove the branch tracing a genuine example.

Reproduce the tables and all eight five-face cases with

~~~sh
python3 research/boundary029/exits/check.py
~~~
