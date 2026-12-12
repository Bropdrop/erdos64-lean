# Complementary paths and their first and last edges

The [Lean turn theorem](../../../Erdos64/PathTurns.lean) uses simple paths
between two distinct vertices $a,b$. A turn is the ordered pair of the
neighbor after $a$ and the neighbor before $b$. Let $T_s$ collect all turns
of paths of length $s$. Assume a simple graph has no simple cycle of
power-of-two length at least four, and every cycle has length at least $g$.

If $s+t=P=2^k$ with $k\ge2$ and $P\le2g$, every turn in $T_s$ agrees in
at least one coordinate with every turn in $T_t$. Indeed, the
[intersection theorem](../../../Erdos64/PathIntersection.lean) gives an
interior vertex shared by each pair of paths. If the first and last
edges both differ, the two prefixes to that vertex contain a cycle,
as do the two suffixes. The length budgets sum to $P$. Equality at
$2g$ would require a cycle of length $P/2$, impossible since it is
either two or a forbidden power of two. See the
[formal girth argument](../../../Erdos64/PathFan.lean).

Suppose each set contains at least two different turns. Then either the
entire union shares a first or a last neighbor, or there are $x\ne y$
and $z\ne w$ with
$$
 T_s=\{(x,z),(y,w)\},\qquad T_t=\{(x,w),(y,z)\}.
$$
To see this, two turns with equal first coordinates and distinct second
coordinates force every turn opposite them to have the same first
coordinate. Applying that argument in both directions handles a shared
row or column. Otherwise two turns with both coordinates different force
the other set into the two swapped possibilities, and conversely. This
is the opposite-diagonals case in the Lean statement. For $s<t$ that
case also forces a cycle of length $2s$ through $a$, since the shorter
paths have no shared interior by the two-girth bound. The proofs below
are written extensions and examples, outside the Lean audit.

## At total length eight the opposite diagonals are impossible

Assume $g\ge5$. In this section only the absence of triangles, four-cycles
and eight-cycles is needed. For unequal positive lengths $s<t$ with
$s+t=8$, only $s=3,t=5$ can have at least two turns in each family.
A length-one path is unique and two different length-two paths give a
four-cycle. At $s=t=4$ the two sets are identical, excluding opposite
diagonals.

Any two different simple length-three paths from $a$ to $b$ are internally
disjoint. Sharing a first or last neighbor gives a four-cycle, and sharing
an internal vertex in different positions gives a triangle. Write them
as
$$
 a,x,z,b \qquad\text{and}\qquad a,y,w,b.
$$
Every simple length-five path from $a$ to $b$ must share a first or last
neighbor with each of these paths. Thus its turn can only be $(x,w)$ or
$(y,z)$. If there are three different length-three paths, their first
neighbors are all distinct and so are their last neighbors. No length-five
path can meet all three requirements in that case.

Suppose both swapped turns occur. Write the paths as
$$
 a,x,i,j,w,b \qquad\text{and}\qquad a,y,k,l,z,b.
$$
The first path already avoids $a,x,w,b$ at its two interior positions
$i,j$ by simplicity. It also avoids $y,z$ there. The following table
lists forbidden simple cycles for the four possible equalities.

| Equality | Cycle with return displayed |
|---|---|
| $i=y$ | $a,x,y,a$ |
| $i=z$ | $z,j,w,b,z$ |
| $j=y$ | $x,i,y,a,x$ |
| $j=z$ | $b,w,z,b$ |

Exchanging $x,y$ and $z,w$ gives the same exclusion for $k,l$ on the
other path. The four new vertices are mutually distinct as well. The
two paths are each simple, and the remaining equalities are impossible
by the next table.

| Equality | Cycle with return displayed |
|---|---|
| $i=k$ | $a,x,i,y,a$ |
| $j=l$ | $b,w,j,z,b$ |
| $i=l$ | $x,i,z,x$ |
| $j=k$ | $y,j,w,y$ |

It follows that
$$
 x,i,j,w,y,k,l,z,x
$$
is a simple eight-cycle. Both swapped turns cannot occur.

**Consequence.** If there are two distinct length-three paths and at
least one length-five path, then there are exactly two length-three
paths and a single length-five turn. If the latter is $(x,w)$, each
length-five path gives a length-three middle path from $x$ to $w$.
Two other such middle paths already exist, namely $x,a,y,w$ and
$x,z,b,w$. Neither is the middle of a simple length-five path from
$a$ to $b$. All these length-three paths from $x$ to $w$ are pairwise
internally disjoint by the same argument as before. Thus in a finite graph
the number of length-five paths is at most
$$
 \min(\deg x,\deg w)-2.
$$
In particular a cubic graph has at most one such path.

### A unique turn can support many paths

For any $m\ge1$ take $m+2$ internally disjoint paths of length three
with endpoints $x,w$, and no other edges. Two are $x,a,y,w$ and
$x,z,b,w$. Write the remaining paths as $x,u_i,v_i,w$ with distinct
fresh interior vertices. Every simple cycle consists of exactly two
arms and has length six. There are two length-three paths from $a$ to
$b$, via $x,z$ and $y,w$. The $m$ length-five paths are precisely
$a,x,u_i,v_i,w,b$, all with turn $(x,w)$. This attains the displayed
degree bound. For $m=2$ it already refutes path uniqueness under the
girth and cycle conditions alone. The interior vertices have degree two.

## Opposite diagonals occur at every larger dyadic total

Let $P\ge16$ be a power of two. Choose any integer $P/4<s<P/2$ and
put $t=P-s$. On the complete graph with vertices $x,y,z,w$, replace
the edges by internally disjoint paths of the lengths below.

| Edges | Length |
|---|---:|
| $xy,zw$ | $2$ |
| $xz,yw$ | $s-2$ |
| $xw,yz$ | $t-2$ |

Use $a,b$ for the midpoints of $xy,zw$. A simple cycle must traverse
every subdivided edge it uses in full, because the internal vertices
have degree two. It projects to a simple triangle or a simple square
on the four branch vertices. The triangles all have length $P-2$,
and the three squares have lengths $2s$, $2t$ and $2P-8$. The first
two numbers $P-2$ and $2s$ lie strictly between $P/2$ and $P$.
The other two lie strictly between $P$ and $2P$. Thus every cycle
has length greater than $P/2$ and none has power-of-two length.

The four paths using just one subdivided edge between the two pairs
of branch vertices realize the two opposite diagonals at $s,t$.
The classification above implies these are exactly the turn sets.
For example $P=16,s=6,t=10$ gives cycle lengths $12,14,20,24$.
This family has degree-two vertices. It shows that ruling out the
rectangle in the full problem needs hypotheses beyond the two used
here, such as minimum degree or minimality.
