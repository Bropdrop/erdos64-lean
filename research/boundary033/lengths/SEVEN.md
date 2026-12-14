# Seven blocks and the remaining face count at five and six

Keep all the hypotheses, width notation and simple lifts of the
[clean block argument](../clean/README.md). In particular $m$
is a shortest eligible circuit order, $s$ is the number of faces
on the chosen incidence circuit and $k$ its number of unit joins.
For $m\ge5$ there is at most one chord. For the ordinary lengths
fix just $p$ as in the [eight-block calculation](EIGHT.md).
Its arc costs at most $7-a-c$ for incident widths $a,c$.

Every neighbor of a triangle group on the circuit is O or T.
For T the link is at its center, by the
[single-link test](../../boundary030/regroup/README.md#chorded-squares).
In particular this neighbor contributes just **one** face to
the chosen route. Each triangle group contributes at most four
faces, with no consecutive full wide joins.

## Seven blocks

**Theorem.** The shortest order cannot be seven.

The [chain lemma](../clean/chain.md#seven-vertices) supplies
three steps, giving $G=24$ in the [paired length test](README.md).
Here $7\le k\le10$. When $k=10$ three triangle groups occur.
All four remaining blocks neighbor one of them, since the gaps
have sizes one, one and two. Thus there are no consecutive
wide joins, and a start in a nongrouped block has just one
face. No three-position prescription is needed in this case.

For $s\ge10$ choose the start as in the clean argument. For
$s=8,9$ use a start in a block contributing one face. At most
two blocks have several faces and at most three are excluded
by $p$, chord endpoints and the designated ring. A group
contributing one face uses a single T and the same spare choices
apply. At $s=8$ choose the start at odd cyclic distance in **faces**
from $p$. There are four such positions. The only two-face block
occupies just one of them. Among the remaining single positions
one can avoid the other chord endpoint or the designated ring.
Thus the six remaining free positions split into even strings.

Run `python3 -B research/boundary033/lengths/seven.py`.
For $8\le s\le27$ use the [order-eight masks](eight.py)
with $G=24$. Exclude two incident wide joins at $p$ only for
$k=10$. Use two fixed positions throughout, checking also the
three-fixed alternative when $s\ge10$, $k<10$ and $s>k$.
The internal join of a fixed pair is paid, and its outer joins
are unit. The 252,710 and 115,799 translations all pass.
For $28\le s\le50$ ordinary lengths include 128 by the bounds
$2s+2k+8$ and $5s-11$. For $s\ge51$ the forced family has
lower bound at most $2s+40$ and upper bound plus $G$ at least
$5s+5$. These cover 256 up to $s=75$ and span a factor of two
from there. Coverage uses the ten-position argument and
paired bases as in the length lemma.

**Seven faces.** Here $k=s=m=7$. Each block uses just one face,
so the extra wide meeting on a long ring arc is impossible.
A chord, if it meets both selected faces, can be protected on
either side independently. Even at its center side the mark is
strictly inside one arc since the other wide owner is absent.
Number one end zero and the other $q$ in $\{2,3,4,5\}$. If
there is no extra meeting choose any such pair. At each end
the avoiding arc costs at most five, using a shorter arc for
an arbitrary protection.

Label the avoiding arc at zero first. Along the other six
positions choose labels so each intervening unit join is empty
exactly for equal bits. Test lengths 1 through 5 at zero and
1 through 7 for the first arc everywhere else. Second arc
lengths are complementary to eight. Propagate the two endpoint
masks by
$$
           (x,y)\mapsto
   ((x\cup(y+1))+d,\ (y\cup(x+1))+(8-d)).
$$
The closing twist is uniquely determined by even parity.
Of 588,245 words just 37 fail with the arc at zero fixed.
For each such word take the other arc at zero and test each
admissible $q$ and avoiding choice of cost at most five.
Keep the same twist, so exchanging the initial bit exchanges
which final bit pays the closing edge. All 236 tests give
a dyadic length. Only one end needs protection on any lift.
This finishes order seven.

## The residual orders five and six

**Theorem.** If $m=5$ or $6$, the chosen circuit uses $s\le13$
faces. The bound is on the selected spans. It gives no size
bound on the rest of a block.

For $s\ge28$ ordinary lengths cover 128 through $s=51$ and
256 for $54\le s\le63$, by $k\le9$. From $s=63$ the interval
$[2s+2k+8,5s-11]$ spans a factor of two. Run
`python3 -B research/boundary033/lengths/medium.py` for
$s=14,\ldots,27,52,53$ and $k=5,\ldots,9$. The same ordinary
mask test leaves only $32-k\le s\le26$. In particular $k\ge6$.

If $k=9$, then $m=6$ and the three triangle groups alternate
with their neighbors. This gives $s\le 3\cdot4+3=15$, impossible.

For $s\ge25$ a single detour suffices. Write $b$ for the number
of triangle groups on the circuit and ignore their faces.
Each remaining face offers at least one unscheduled mark
since it has at least three contacts. These marks are distinct
except at possible extra meetings. Delete the face of $p$ and
avoid the mark of any chord or extra ring meeting. This costs
at most two positions in all. Indeed $p$ protects one end when
both ends are present. A center on a scheduled wide join was
never counted. For an extra ring meeting only the two boundary
faces are involved. When no protection is needed one may lose
$p$ and at most one further position.

At a block there are at most four exterior neighbors that
meet another block of the circuit if $m=5$, and three if $m=6$.
For the latter see the [meeting argument](../../boundary030/long/README.md#meeting-restrictions).
For five, every two-step return has odd sign against the
shorter arc, and two different neighbors cannot return to the
same other vertex by the balanced square they would give.
These bounds also hold at a chord end. A flexible circuit can
be switched to zero as usual. The number of remaining marks
is at least $s-4b-2$, strictly larger than $4(5-b)$ or
$3(6-b)$ respectively. So a mark leads to a fresh neighbor.
Fix the arc containing that mark, at cost at least three,
and optionally replace the mark by nine edges in the fresh
block. For each surviving ordinary choice of widths at $p$,
the two-fixed test with no shift required (allowing the larger
translation range from order eight) passes all 25,761
translations using just zero or eight.

It remains that $s=24,k=8$. There are at least two triangle groups,
and unless $m=6$ with one nongrouped block $X$ not adjacent
to a triangle group, the count of faces is at most
$4b+(m-b)\le15$. Hence $X$ supplies at least
$24-8-3=13$ faces. Among its interior faces, at least eleven
have both widths three. Their long arcs contain distinct
singleton marks. Discard at most two positions for $p$ and
extra meetings and at most three for nonfresh neighbors.
At least six remain. On one side of $p$ within this string
there are at least three. Among three fresh neighbors two
are nonadjacent, since a clique of three with $X$ gives a
$K_4$, containing a balanced circuit of length at most four
by taking a theta. Prescribe the long arc on those two faces.
Their two independent replacements allow gains 0, 8 and 16.

To check the last case, cut at $p$ and the two prescribed
long arcs. The middle free string has only wide joins, including
its boundaries. Try all lengths $t=0,\ldots,21$ for it. The
other two free strings have lengths $i,j$ with $i+j+t=21$.
Reverse the ordering as needed to make $i\le j$. Their
boundary widths towards $p$ are the two retained ordinary
widths, and their other boundaries have width three. Try all
splits of the eight unit joins between them. Take sums of the
three closed masks and translate by the retained arc cost
at $p$ plus six. All 155,617 even tests hit a power directly
or after one or both replacements. This excludes the last
case.
