# Further restrictions for three six-edge arms

In the second exceptional case of [CHAINS.md](CHAINS.md), label
the three arms of the power-path union U as follows.

    i x a b c y j
    i d e f g h j
    i k l m n q j

The sites $i,j,a,b,c$ are cubic in H by the terminal and short-path
arguments. All other nonterminals may a priori be high. A chord is
an edge of H between vertices of U but not in U.

## At a pole

At least one of $d,k$ is cubic, and at least one of $h,q$ is cubic.
Indeed merge $x,y$ to a vertex $w$ as in the two-deletion argument.
The resulting graph has no degree deficits. If $d,k$ are high, delete
$i$. Its three neighbors $w,d,k$ all retain degree at least three.
Now delete $ab$ at cost at most two. The smaller graph must contain a
dyadic cycle. Any such cycle would have to open at $w$ to a member
of the original power-path family. Every long member uses $i$ and the
short one uses $ab$, a contradiction. The argument at $j$ is symmetric.

## Chords and stars

Test inserted paths with distinct ends on the diagram and fresh
interior vertices. A path of length l is forbidden whenever it closes
a dyadic cycle with an old path between its ends, or its insertion
creates a new dyadic terminal path. Test the latter condition using
all pairs of disjoint paths from the terminals to the two ends in
either order. The second exclusion uses that U contains **all**
power-length terminal paths. The tests work also when the vertex
set includes previous insertions.

Chords can use only the thirteen positions
$a,b,c,d,e,f,g,h,k,l,m,n,q$. Add them one at a time in a fixed
order, checking each by the insertion test. Vertices that have
reached degree four must obey independence, the cubic restrictions
and the pole condition. The counts of labeled chord sets surviving
at sizes zero through four are respectively 1,36,167,150,49.
No larger set survives. In particular at least five of the thirteen
positions are still of degree two on the augmented diagram and must
have neighbors outside U. Thus the [boundary-edge deletion lemma](DEVINE.md)
forces two exterior returns with disjoint pairs of boundary edges.
Their interiors may intersect.

Also, **no exterior vertex has five neighbors in U**. If it has four,
their set must be one of $dehl,dghn,eklq,gknq$. For this test add a
fresh vertex and insert its edges one by one on the unaugmented U.
Of the candidate stars with three, four and five leaves, respectively
26, 4 and 0 survive. A larger star would include a five-leaf star.

## Long exterior returns

For 17 of the 150 three-chord sets and 23 of the 49 four-chord sets
a simple exterior return of power-of-two length **at least 16** is
necessary, irrespective of the exterior degrees. The following is a
sufficient test, applied only to sets with at least three chords.

Let G be the diagram with all chords present in H. Let T be the
positions of degree two in G other than the terminals. Enumerate
every possible set S of high positions, including all vertices of
degree at least four in G and respecting the three degree restrictions
above. Every actual contact belongs to $T\cup S$, and each member of
$T-S$ has precisely one incidence to the exterior.

For each S form all pairs on $T\cup S$ admitting an insertion of
length two, four or eight in G. If at most two members of $T-S$ meet
every such pair, remove their exterior incidences. This costs at most
two deficit in the exterior and leaves at least three incidences,
since $|T|\ge5$. The boundary lemma forces a dyadic return avoiding
the removed edges. All three short lengths have been excluded, so
its length is at least sixteen. The sets reported pass this test
for every S. The covering pair may depend on S.

Run `python3 -I check_theta.py` to obtain the labeled sets and
reproduce the counts. These are finite local exclusions. They leave
open the remaining chord patterns and the placement of a complementary
route for a long return.
