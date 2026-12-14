# Disjoint returns on degree-two chains

Work in the [A/B setting and notation of the previous chain result](../../boundary031/chains/README.md).
Thus the graph is finite simple cubic of girth ten, has no simple
dyadic cycle, each edge belongs to one to three ten-cycles, and every
vertex has a missing turn. All ten-cycles are counted as faces. In
$H$ two faces are adjacent when their intersection is a three-edge
path.

**Theorem.** Take any interval of degree-two faces of $H$, omitting at
least two faces if on a ring. Include both outer subdivision vertices
of its incidence spine. Then **all internal links have pairwise
disjoint hulls**. Equivalently no two spans share a spine edge.
Each individual return is clean and unbalanced.

This has no order or link-count bound. It does not rule out several
disjoint returns. We give a short proof using [separation](../returns/README.md),
then an independent way to dispense with that input.

## Cancelling several inner circuits

Assume overlap, and take a shortest subinterval witnessing it. By
[packet 031](../../boundary031/chains/README.md) there is one outer
link and $r\ge3$ inner links with pairwise disjoint hulls. Each inner
circuit is clean and unbalanced. Its hull has $n_i\ge5$ faces, with
two face endpoints if $n_i=5$. If $r=3$ the shortest subinterval
has at most 19 faces. If $r=4$ the outer circuit is balanced.

Take the symmetric difference of the outer circuit with any $j$ of
the inner circuits. This is still one simple incidence circuit.
Indeed each cancellation replaces a subpath of the outer spine by
the inner link, possibly using one extra spine edge at an outer end
where a contact endpoint extends past a face endpoint of the outer
link. The replaced subpaths are disjoint, including their ends.
The extra edge, when present, runs to the exterior subdivision
vertex. The replacement paths have no other spine vertices in their
interiors. An isolated double uses a new incidence vertex unique
to its link. Thus the replacements can be made simultaneously.

The number of retained faces decreases by the sum of the independent
losses $d_i=n_i-\delta_i$, where $\delta_i$ counts the face endpoints
of the common subpath of the two spans. It is one or two since each
link has a face endpoint. Thus $3\le d_i\le n_i-1$. At each replaced
subpath at least three internal faces disappear. There is no
unscheduled wide meeting across it, since a subdivision endpoint
has lost its wide owner on the removed side. The only possible
extra meetings come from the $t=r-j$ unused links. Each used link,
including the outer link, gives one width-one join. The resulting
incidence circuit has $k=j+1$ such joins and is balanced precisely
when $j$ has the parity of the outer circuit's sign.

Protect one singleton end of every unused link by choosing the
shorter arc there. The protections are at distinct positions.
As in [the previous length argument](../../boundary031/chains/README.md#a-length-bound-allowing-many-extra-contacts)
this avoids all extra meetings and gives simple cycles for every
choice of the other arcs. With $s$ retained faces all lengths on
a balanced circuit are even. The [one-arc formula](../../boundary029/lifts/README.md#scheduled-contacts)
charges one arc at each face and either zero or the width at each
join. The two arcs between widths $a,b$ sum to $10-a-b$.
At a protection their shorter length is at least one below their
mean, by the degree-two gap pattern.

## Five free positions

Suppose five consecutive unprotected positions all have incoming
and outgoing widths three. The balanced circuit then gives every
even length in
$$
[L,U]=[2s+2r+7,\ 5s-4t-5].
$$

Count both boundary joins with this block. Whatever the exterior
choices, the block supplies every cost of the required parity from
15 through 23. To verify this, run

~~~sh
python3 -B research/boundary032/spans/check.py
~~~

The function `block` tries all six twist bits, absorbing the fixed
exterior choices in the two boundary bits. It tests all 32 choices
of arcs of length one or three, charging three for every full join.

On the outside first make joins between free positions empty, choosing
uniformly between complementary choices on each free string. The
mean of all arc lengths before fixing any positions was $2s+2k$.
Subtract ten for the block, save at least one per protection, and
charge at most three per protection for its incident joins in
expectation. A free-to-fixed join costs half its width on average
and a fixed-to-fixed join is charged at both ends. The outside has
an assignment costing at most $2s+2k-10+2t$.

Conversely make joins between free positions full and randomize
complementary assignments as before. The outside mean arc sum plus
all its internal widths is $5(s-5)-3$. A protected shorter arc
of length $d$ loses at most $5-d\le4$ including the two incident
half-widths. This gives outside cost at least $5(s-5)-3-4t$.
Between the two outside assignments flip one free choice at a time.
The cost change is at most eight. The translated block intervals,
restricted to even totals, overlap or are consecutive in the even
integers. Using $k+t=r+1$ proves the displayed bounds.

## Two overlapping length intervals

Let $h$ be a lower bound on the number of intervening faces between
consecutive inner hulls. We use the weaker bound $h=4$ from [the two-return lemma](../returns/README.md).
It applies because the subinterval consisting of any two consecutive
inner hulls and their gap has exactly those two links, even with the
two exterior subdivision vertices included. A third inner hull lies
outside, so this subinterval cannot contain the outer link.

This already rules out $r=3$, which would require at least
$15+2h=23$ faces. Start with $j=0$ for a balanced outer circuit and
otherwise $j=1$, cancelling the leftmost inner circuit. Now
$t=r-j\ge4$. We have
$$
s\ge5t+j+h(r-1).
$$
Among the remaining consecutive inner hulls compare the first two
and the last two. Cancel the pair of smaller total loss $D$. Since
the two candidate pairs are disjoint,
$$
6\le D\le (s-5t-j+16-h(r-1))/2.
$$
Indeed the four candidate hulls lose at most their total size minus
four, every other unused hull occupies at least five faces, and
the $j$ previous shortcuts and every intervening gap survive.

Both before and after the operation at least two consecutive unused
inner hulls remain. Choose one of them that was neither first nor
last among the original $r$. It retains a gap of at least four
faces on each side. Protect at one end of that hull. The other
four or more consecutive positions and one adjacent gap position
supply the five free positions with both widths three.

The second interval has endpoints $L'=L-2D$, $U'=U-5D+8$.
By the bounds on $s,D$,
$$
U'-L=3s-5D-6t-2j-4\ \ge\ 9t+j-44+3h(r-1)>0.
$$
Thus the two intervals cover all even integers from $L'$ through
$U$. But
$$
U-2L'=s-4t-4r-19+4D\ \ge\ r+1
$$
for $h=4$. This forces a simple dyadic cycle, a contradiction.
Finally, with all hulls disjoint an individual circuit is clean,
so unbalanced by [the clean circuit theorem](../../boundary030/chains/README.md).

## Independent proof without separation

This section removes any dependence on the two-return lemma. Use the
same packet 031 inputs as above. The additional checks are external
finite calculations. Replay with

~~~sh
python3 -B research/boundary032/spans/check.py --independent
~~~

**Four or more inner links.** Set $h=0$. Four consecutive unused
hulls suffice for five free positions. If either middle hull has
size at least six, protect at one end and use the remaining positions.
Otherwise both have two face endpoints, so protect at the outer ends
and use the consecutive free positions in between. No join adjacent
to either middle hull has width one, since both neighbors are unused.

While $t\ge6$, again cancel the cheaper end pair. The calculation
above gives $U'-L\ge9t+j-44>0$. Each step lowers $L$ by at least
twelve and leaves at least four consecutive unused hulls. Back in
the initial notation $j\in\{0,1\}$, we thus cover every even
integer in
$$
[2s+2r+7-12\lfloor(t-4)/2\rfloor,\ 5s-4t-5].
$$
The upper endpoint is at least twice the lower if $s\ge8r+19$.
This also holds for $t\ge19$ since the difference is at least
$-3r-19+24\lfloor(t-4)/2\rfloor$. The function `exceptions`
checks the remaining integer ranges with $s\ge5t+j$. Its only
exceptions are as follows.

| $j$ | $t$ | $s$ |
| --- | --- | --- |
| 0 | 4 | 25–29 |
| 0 | 5 | 25–30 or 56 |
| 0 | 6 | 30 or 31 |
| 1 | 4 | 24–29 |
| 1 | 5 | 26–30 or 55–56 |
| 1 | 6 | 31 |

For $t=4$ only 27 and 28 need checking. Packet 031 gives 28
for $r=4$, and its $(k,t)=(2,4)$ row leaves only 27 and 28 for
the other case. The final row $(1,6,31)$ would attain equality
in $s\ge5t+j$. Every unused hull then has size five and both
ends faces. The initial leftmost shortcut retains only one face
of its hull, with no gaps. The rightmost inner link ends at the
last face, so the outer link ends at the rightmost contact.
It therefore starts at the first face. The leftmost inner link
must then start at the leftmost contact, retaining the first face
as well as its other face endpoint, a contradiction.

In each remaining case cancel the two unused links of smallest
losses, regardless of position. Their loss sum is between six
and $2(s-j-t)/t$ by averaging. For $t=5$ and $s\ge55$ the
new size is between 35 and 50, with three protections and at most
four width-one joins. The [ten-position estimate](../../boundary031/chains/README.md#a-length-bound-allowing-many-extra-contacts)
therefore includes 128. For the lower sizes the resulting parameters
are in the following ranges.

| New protections | New width-one joins | New size |
| --- | --- | --- |
| 2 | 3 or 4 | 16–22 |
| 3 | 3 or 4 | 17–24 |
| 4 | 3 | 22–25 |

The function `words` checks these 34 parameter rows by the
[protected mask recursion](../../boundary031/chains/README.md#reproduction-and-coverage).
Each bit represents a length. Start at a protected position with
only the shorter option. Given masks $x,y$ indexed by the previous
choice, move across width $a$ to arcs $d,e$ by taking
$((x\cup(y+a))+d,(y\cup(x+a))+e)$, with addition translating
lengths. Try both orders of $x,y$ and both closing twists. Delete
the second mask when the next position is protected. For equal first
and next widths, counts of width-one joins and protections, a
componentwise superset may be discarded because every continuation
preserves inclusion. Each closed mask is nonempty and of constant
parity. Every even mask hits a length at most ten or a dyadic
length. The former is impossible since the arcs contain private
edges of distinct faces.

**Three inner links.** Packet 031 gives an unbalanced outer circuit
on $16\le m\le19$ faces. Cancelling any one inner link leaves
$k=t=2$ and at least eleven faces, so by the earlier table each of
the three resulting sizes must be 12, 13 or 14. The function
`triples` distributes $m-15$ among the three hulls above size five
and the four gaps, including both exterior gaps. Try every choice
of face or contact endpoints, requiring a face endpoint on every
link and both for size five. Require distinct endpoints. With even
spine indices for contacts and odd ones for faces, the common
subpath from $p$ to $q$ loses exactly
$\lfloor(q-p-1)/2\rfloor$ faces. After the three size filters
there are respectively 4, 46, 13 and 4 placements.

For each placement try the three possible single cancellations.
The function `single_word` traverses from the outer left endpoint
to the chosen left endpoint, through the chosen link, along the
spine to the outer right endpoint, then back through the outer
link. A dummy contact represents each isolated double. The
width-one joins are exactly the dummy contacts and contact
endpoints of the two used links. At a face the shorter arc has
length one plus the number of its two incident joins using the
center of one of its own wide runs. This follows from the one-edge
gap between wide runs and the singleton in the middle of the
other gap. Protect the first available face endpoint of each
unused link. The function `forces_hit` performs the same mask
recursion with these fixed data. For every placement at least
one cancellation succeeds for all balanced twists. This finishes
the alternative proof.
