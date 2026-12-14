# Eliminating the exceptional component for matchings

Use [the vertex and component setting](MATCHING.md) on a
longest even cycle $P$ with one change. The $h$ specified
vertices are **on the cycle**. The $t$ specified long components
are arbitrary. As before, H means a long chord to a specified
vertex, Z means a contact with a specified component, and
H takes priority. Let $R$ contain all covered positions in
an interval $I$ of $N$ positions and $W$ count positions there
with neither type of coverage and no short bridge. We write
$|R|$ for the number of covered positions.

**Theorem.** For absolute $C,c>0$ we have
$$
 |R|\le Ca(W+a+(1+t+h)^2)
               +Ca^2(1+t+h)^{40}N^{1-c/\log a}.             \tag{1}
$$
There is no term for close contacts in a single component.
This is the version needed to choose disjoint long edges
from different bridges. There is no maximum degree assumption.

We use an extra option at the two ends of a variable arc.
If the interior blocks only allow savings in a large modulus,
a short chord near each end allows us to traverse part of
the endpoint block in reverse. Together with one return
through a specified vertex these options cover the required
residues.

## Local order

Use $b=20a$ and disjoint blocks of $b+1$ positions, with
a possible unused tail. Mark the specified vertices,
the $W$ uncovered inactive positions, and the opening,
deleted-edge and lengthening exceptions in the
[local theorem](../hubs/CLASSIFY.md). Apply the
[run bound](../local/RUN.md) to the inactive positions
classified H or Z. In total $O(W+a+(1+t+h)^2)$ marks
suffice. In an unmarked block we have the following facts.

* There is no run of more than 16 consecutive inactive positions.
* No two H positions among the inactive positions are two apart.
* Close pairs of inactive Z positions (spacing one or two)
  all use one designated component, and no three consecutive
  positions are inactive Z positions.

Use the [common trimming](UNION.md#trimming-only-once) with
these marks. Thus only $O(b(W+a+(1+t+h)^2))$ positions are
lost as possible endpoints, and sufficiently separated retained
blocks have many clean intervening blocks.

Use all simple traversals of each clean block on its arc
and its short bridges with all attachments there. The savings
are nonnegative and include zero. If any such bridge is an
exterior component, their gcd divides two by the
[attachment-ring proof](../../boundary037/order/CLASSIFY.md#a-single-available-component).
Otherwise positions of the inner $[a,19a]$ with no usable
chord are precisely the inactive ones there. A usable chord
exists with an end in $[8a,12a]$ since $4a+1>16$. The gcd
$g$ is positive, as a chord saves its span minus one.

For $g\ge3$ put $r=g/\gcd(g,2)\ge2$. Choose a chord of
least span among those inside $[7a,13a]$. Number its arc
$0,\ldots,L$ locally. Then $L\equiv1\bmod g$ and $L\ge g+1$.
Each usable chord at an interior point has its other endpoint
strictly outside this arc by minimality. Call an interior point
R if such a chord arrives from before 0 and L-type if one
goes past $L$. By the
[crossing identity](../../boundary037/order/CLASSIFY.md#crossings-and-the-first-transition)
an R is at $0\bmod r$ and an L-type at $1\bmod r$.
No point has both types, and no L-type can precede an R,
since their chords would cross at an index difference
not divisible by $r$.

After possibly reversing the block order, the first
$r-1$ interior positions are all inactive. Indeed if there
is an R, none can be earlier than index $r$, and no L-type
can precede it. If there is no R, reverse, with the same
conclusion also when there are no active interior positions.
Thus $r\le17$ and $g\le34$.

## Lists and baseline lengths

Start with the retained blocks meeting $R$ and classify by
$g$. We first give cases where the
[previous closing rules](UNION.md#the-closing-calculation-for-a-list)
or a two-edge return suffice.

* For $g=1,2$ choose one H or Z position. Group by type
  and its specified vertex or component. Use a two-edge
  return through the vertex, or a return in the augmented
  tree of the component. In the first case separate positions
  on the two sides of the vertex. Keep a larger parity class
  of position or position plus leaf depth respectively.
* For $g\ge3$ with **no inactive H in the inner range**,
  every inactive inner position is Z. The
  [local classification](../hubs/CLASSIFY.md#applying-the-local-chord-argument)
  now gives $g=3,4$, with the required close Z pair.
  Use exactly the common vertex and arm-residue construction
  in [the union proof](UNION.md#the-closing-calculation-for-a-list).
* For $g=4$ with an inactive H in the inner range, the
  [modulus-four proof](../../boundary037/order/CLASSIFY.md#modulus-four)
  still forces an inactive pair at spacing two. Indeed
  assuming there is none already excludes three consecutive
  inactive positions. If the pair is ZZ the previous arm rule
  works. Otherwise it is H and Z, since HH is excluded.
  Use the Z tree with the H correction at offset two from
  [the matching proof](MATCHING.md#aligning-a-closure-with-two-extra-chords).
  The H witness is on $P$, disjoint from the tree.
* If there is an inactive H in the inner range and $g\ge3$
  is not divisible by four, take one such H. Group by
  its witness, side and position modulo $g$. A two-edge
  return through the witness closes lengths congruent to
  $2\bmod g$. Since $r$ is odd, there is an integer
  $1\le f\le16$ with $2^f\equiv1\bmod r$, by repetition
  among nonzero residues of powers of two. Every exponent
  $j\ge2$ with $j\equiv1\bmod f$ works.

Use separate lists for each of the displayed rules. The
remaining case has $g=2r$, $r$ even and $4\le r\le16$.

## Using the chosen chord at the endpoints

In this case use the orientation giving inactive positions
$1,\ldots,r-1$ above. Group by orientation, and read an
entire list in reverse order when necessary. Group also by
the position of the local origin 0 modulo $g$ in this order,
by the word of H and Z in those $r-1$ positions, by the
witnessing vertex or component of each letter, and for each
H by which side of its vertex contains the block. The whole
arc between any two blocks of this list, including both blocks,
then avoids each of these H witnesses. All the grouping so
far costs at most $O((1+t+h)^{40})$ lists in total.

A contact at local index $s$ in an earlier block can reach
the right end $L$ of the chosen chord by going back to
0 and across the chord. Relative to just going forward the
length change is $s+1-(L-s)\equiv2s\bmod g$. In the later
block the corresponding change for reaching $s$ from $0$
by the chord and then going backward is
$1+L-s-s\equiv2(1-s)\bmod g$. Each change is confined to
its own block and preserves simplicity. The chord lengths
in the two blocks need not agree.

### When letter 2 is H

For these cases we also mark $O(h^2)$ positions before
trimming, to forbid inactive H positions at distance six
within a clean block. Once the witnesses on $P$ have been
marked, identical witnesses at that distance give an
eight-cycle. Two disjoint six-edge intervals for the same
unordered pair of distinct witnesses give a sixteen-cycle
by extending both intervals to the witnesses. Use the same
greedy piercing argument as for distance two.

Measure the resulting even lengths in units of two modulo
$r$. Closing through the H witness of letter $s$ gives one
unit before any changes, since the origins agree modulo $g$.
The two endpoint changes supply $s$ and $1-s$ additional
units independently. We need a residue of $2^{k-1}$ for an
infinite arithmetic progression of exponents $k$.

* If $r=4,8,16$, take $s=2$ and use the later change.
  The resulting zero units work for every $k\ge6$.
* If $r=6,10,14$, take $s=2$ and use both changes.
  The resulting two units work for $k\equiv2$ modulo
  the order of two modulo the odd number $r/2$, for $k\ge2$.
* For $r=12$ at least one of positions $6,7$ is H.
  Otherwise $6,7$ being Z forces 8 to be H, impossible at
  distance six from 2. For $s=7$ use the earlier change,
  giving eight units. For $s=6$ use
  the later change, giving $2-6\equiv8\bmod12$.
  Powers of two from four onward alternate between four
  and eight modulo twelve.

### All even offsets when letter 2 is Z

Use index 2 as the closing contact in each block with
that letter Z, using the tree of its component. Keep a
larger parity class of contact position plus leaf depth.
Let $\delta$ be the spacing of two contacts and $s_0$ the
tree return length. Then $s_0\le\delta$ and the baseline
$\delta+s_0$ is even. We measure any change to it in
units of two modulo $r$.

Using the chord at neither, either, or both endpoints
supplies offsets
$$
                             0,\ 2,\ -1,\ 1.
$$
For any index $j\in[3,r-1]$ with letter H we can also
get $j-1,j,j+1$ as follows.

1. Use the original arc up to the block just before the
   last in this list. Go to its position $j$, use the two
   long chords via its witness to position $j$ of the last
   block, then go back to 2. This adds $2(j-2)+2$ minus
   a multiple of $g$, giving $j-1$ units.
2. Start at 2 and proceed to $j$ in the first block.
   Go via the H witness to $j$ of the next block of this
   list, then backward to 0 there and across its chord.
   Compared with the unmodified arc this adds two edges
   for the H route, subtracts an origin spacing divisible
   by $g$, and adds $2j\bmod g$ for the chord. This gives
   $j+1$ units.
3. Make also the final-block change at position 2 in
   step 2. This subtracts one unit, giving $j$.

No three consecutive letters are Z. Thus every index from
4 to $r-2$ is within one of an H in $[3,r-1]$. Index 3
requires a little care if both 3 and 4 are Z. They cannot
be, because 2 is Z as well. When $r=4$ the four initial
offsets already suffice. This proves coverage modulo $r$.
Each choice uses at most one H witness and therefore
remains simple, independently of coincidences among witnesses.

## Savings and counting

Here are uniform constants justifying the list arguments.
Use as coordinates the chosen contact indices, except in
the common-vertex construction for Z pairs, which uses
block starts as in the union proof. Use the same reading
direction for all coordinates of one list. For each case
needing a neighboring list member, discard as endpoints
the first and last members and any member with either
neighboring **block start** spacing greater than $\sqrt N$.
This loses $O(\sqrt N)$ per list. Use the neighbors from
before this discard in the corrections. If a chord origin
is used instead of a block start the spacing is at most
$\sqrt N+b$. For the common-vertex construction discard
long arms as in the union proof at the same cost.

Thin each list to every $(40b+6)$-th remaining member.
For two retained coordinates at spacing $\delta$, put
$s_0$ equal to their tree distance in the Z tree case,
to 2 for an H closure, and to 0 for the common-vertex
construction. Thus $s_0$ comes from a tree metric with
$s_0\le\delta$ in all cases, allowing a star or coincident
tree vertices. The length before the intervening savings
is $\delta+s_0+e$ with
$$
                      |e|\le 10b+5\sqrt N .
$$
Indeed a correction can skip one neighboring spacing,
reverse portions within at most three blocks and use
two long chords. In the common-vertex case the error is
bounded by a block length plus two arm lengths.

Set $\lambda=1/(10^4b)$ and $B=5000b^2+100\sqrt N$.
Whenever $\lambda\delta\ge B$, after setting aside all
modified endpoint blocks and the part skipped by a
correction, there are at least $40b$ intervening clean
blocks of gcd $g$, plus at least $\delta/(4b)$ other
clean blocks. The first count follows from thinning since
at most one neighboring list member is used on either
side. The second follows from common trimming, starting
with at least $(\delta-b)/(2b)$ whole intervening blocks
and losing at most $40b+2(\sqrt N+3b)$ even counting
one block per skipped position.

For the first $40b$ sets divide by $g$. The
[sumset theorem](../../boundary035/sumset/README.md) gives
$40b+1$ consecutive sums starting at most at $40b^2$.
In the original units this costs at most $1360b^2$ since
$g\le34$. In each further batch of $g$ blocks a difference
of equal-residue prefix sums of positive maxima gives an
available increment in $[g,gb]$ divisible by $g$. Each
extends the run by its full value. We obtain all multiples
of $g$ between $1600b^2$ and $\delta/(200b)$. The intervening
blocks use just the original arc and short bridges with all
contacts inside each block, so none can use a specified
component, any specified vertex or the endpoint chords.

Consequently the interval
$$
              [\delta+s_0-\lambda\delta,\ \delta+s_0-B]       \tag{2}
$$
contains no power $2^k$ of the indicated exponent class,
$k\ge6$. Otherwise the interval is nonempty, so the savings
estimate applies. Choose the correction to give the residue
of that power. Subtracting it from the corrected length
gives an available saving by the bound on $e$. The result
is a simple cycle of the specified power length.

For the genuine Z tree metric, all exponents work and the
[relative tree estimate](../../boundary037/metric/GAPS.md#a-metric-estimate-with-a-relative-forbidden-interval)
gives $O(N^{1-c/\log a})$ retained marks. Its crossing
tests use powers above 64 with these parameters. As in
the union proof the factor from $B=O(a^2\sqrt N)$ only
halves the exponent saving, up to an absolute constant.

For constant $s_0=0,2$ the permissible exponents contain
a full residue class of period at most 16, above the stated
threshold. Use the [bin argument](MATCHING.md#quantitative-estimate)
with the following larger constants. For an interval of
length $U\ge10^9 B/\lambda$ take the largest such power
$Q\le U/2$. Then $Q>U/2^{17}$ and retained differences
cannot lie in $[Q+2B,Q+\lambda Q/2]$ by (2). With
$k'=\lceil 10^{10}/\lambda\rceil$ equal bins, pair each
of the first $\lfloor k'/3\rfloor$ with the bin
$\lceil(Q+2B)k'/U\rceil+1$ places later. Every pair fits
inside the interval and at most one of its bins is occupied,
since $2B+3U/k'\le\lambda Q/2$. At least $k'/7$ bins
are empty. The same recursion as in the cited argument
gives $O(N^{1-c/\log a})$ after reducing $c$.

Restoring thinning, positions per block, the list losses
and the common trimming proves (1).

## Reducing the dependence on the number of labels

In (1) the factor $(1+t+h)^{40}$ can in fact be replaced
by $(1+t)(1+h)^2$ after adjusting $C$. To see this, the
cases before the chosen-chord argument need at most
$O((1+t)(1+h))$ lists. In the case of H at letter 2 the
letter actually used as the closure is determined by the
word and $r$. Group by just that witness and side, besides
the bounded data of orientation, origin residue and word.
There are absolutely boundedly many words, since $r\le17$.

For Z at letter 2, use the same bounded data and its one
component. Split into the at most $h+1$ regions of the
linear order separated by the specified vertices. No clean
block meets a specified vertex. Keep a larger parity class
as before. We have $O((1+t)(1+h))$ lists. In one such list
of size $l$, for every H role $j$ needed for the corrections,
partition the list by the particular witness at that role.
For this role use the previous or next member of the
**same part** when making the corresponding correction.
Each such member has the requisite chord and origin residue.
No witness can be inside the spanned arc since both endpoints
belong to the same region.

For each role there are at most $2h$ first and last members
to discard as endpoints. The sum of forward gaps within the
parts, measured in positions of the full list of size $l$,
is at most $hl$. The sum measured in block-start distances
is at most $hN$. The same estimates hold for backward gaps.
Discard members where any required gap exceeds $200(h+1)$
list positions or $\sqrt N$ block-start distance. Over
at most 16 roles this loses at most $l/2+O(h\sqrt N)$
members including the missing neighbors. Keep the original
parts as the source of neighbors.

Thin the remaining members to every $(400(h+1)+40b+6)$-th
one. For any retained pair the two corrections together
could bypass at most $400(h+1)$ positions in the original
list, leaving the required $40b$ blocks. The coordinate
error estimates are unchanged. Thus the original list
had size $O((h+b+1)N^{1-c/\log a})$, by restoring the
thinning and the discarded members. Multiplying by the
list count and the cost per block gives the improved
factor. All the marks are still paid for only once.

The improved bound also applies to specified vertices off
$P$ in long components. Replace each such vertex by its
whole component, ignoring duplicates. Coverage only
increases, $W$ can only decrease, and the resulting list
factor is at most $(1+t+h)^3$. In particular there is no
need to assume the exceptional term in the preliminary
[matching estimate](MATCHING.md) is small.
