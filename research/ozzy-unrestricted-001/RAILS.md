# Obstructions to repairing the long paths by level matchings

Consider m+1 disjoint paths with the same n consecutive levels.
Call these paths rails. At each level the first rail has an edge to
one of the other m rails at the same level. Its mate can vary
arbitrarily. Write the choice as a word of length n on m colors.
No edges among the other rails are required. Additional edges in
the graph cannot destroy any cycle found in this subgraph.

For each m there is an explicit finite threshold B(m) above which
this construction always contains a simple cycle of power-of-two
length. The result is independent of the rest of the graph. For
m = 1 through 9 the **exact maximum lengths** without such a cycle
in this model are

    1, 6, 7, 12, 13, 18, 21, 24, 27.

There is also a test requiring just two rails to stay paired on
one parity of levels. This rules out such a repair for every size
of the [subcubic terminal examples](RIGID.md), even with arbitrary
rematching on the other parity.

## Direct application to the remote paths

Let W be the number of private joining paths of length J in the
remote construction. Orient each from its attached tree to the
separate binary tree. Match the W interiors at each common level
by a perfect matching to give those vertices degree three. Only
the interior levels 1 through J−1 are considered.

**A fixed pair on either parity is impossible.** In fact let P
be the least power of two at least 2W. Then P < 4W. The initial
combined order before adding the joining paths is at least 4W−1.
Write A for the number of attached trees. The forest on W leaves
has at least 2W−A vertices, the separate tree at least 2W−1, and the
core already contains at least A attachment sites. Thus J ≥ 4W.

On the fixed parity take two levels distance P−2 apart, starting
at 1 or 2. Their two matching edges and the intervening portions
of the two rails form a cycle of length 2P−2. If the pair is ever
repeated at an intermediate level of the opposite parity there is
a four-cycle between consecutive levels. Otherwise the P/2−1
intermediate levels of opposite parity offer at least W−1 choices
of a mate of the first rail, drawn from the remaining W−2 rails.
A repetition lets us replace the intervening segment of the first
rail by the segment at the same levels on that third rail, using
the two matching edges. This adds two edges and gives a simple
2P-cycle.

In particular repeating one perfect matching, alternating two
matchings, or keeping a single pair fixed on one parity cannot work.
More generally a single rail can use at most m different mates only
if J−1 < B(m), using the bound below, and at most nine mates only
if J−1 ≤ 27. These are obstructions already before any further
repairs at the leaves, terminals or other vertices of degree two.

## Detours and a bound for arbitrary schedules

Use zero-based levels. Assume there is no four-cycle, so adjacent
colors differ. Equal colors at i and i+d determine a rectangle of
length 2(d+1). Each disjoint interior interval with equal colors
at its two ends, different from the rectangle color, allows the
same replacement as above. Intervals here are disjoint as sets
of levels. Consequently using any h such intervals gives one
simple cycle of length 2(d+1+h), even if the detours reuse a rail
at separate levels.

Every block of 2m interior levels supplies at least one such
interval. At most m positions have the rectangle color, leaving
at least m positions among m−1 other colors. In particular, for
any power P ≥ 2 the following distances between equal colors are
forbidden.

    0 ≤ P−1−d ≤ floor((d−1)/(2m))

Here the goal is h=P−1−d detours. For a bound using no finite
search, put B(0)=1 and for m ≥ 1 define

    s = min { B(a)+B(b) : a,b ≥ 0 and a+b=m−1 }
    B(m) = least power of two at least 2+(2m+1)(s−2).

Every word on at most m colors of length B(m) contains a dyadic
cycle. For induction use the vacuous zero-color assertion. Take
minimizing a,b. Write P=B(m), and consider the first B(a) and last
B(b) positions. In a counterexample these blocks need at least a+1
and b+1 colors respectively. Thus they share a color. Any two of
its occurrences in opposite blocks are distance d in the range

    P−1−(s−2) ≤ d ≤ P−1 .

There are at least 2m(s−2) strictly intermediate levels, enough
for all required detours. This proves the bound including the case
s=2. Taking balanced splits shows B(m) ≤ exp(O(log²(m+1))).
For example to bound the maximum through m, balanced splits use
only indices at most floor(m/2) and give a factor at most 8m+4
over that previous maximum. The exact small cases below can also
replace the first nine positive values by their maxima plus one
before applying the same recurrence.

**Periodic schedules.** Suppose the first rail has period r ≥ 2.
Let P be the least power at least 2r²+r. P levels suffice regardless
of m. Take d the largest multiple of r at most P−1 and h=P−1−d.
If adjacent colors differ, the color at level one is different from
that at zero. Use its repetitions to make the h detours

    [1+2jr, 1+(2j+1)r]     for 0 ≤ j < h.

They fit strictly between 0 and d since h ≤ r−1 and d ≥ 2r².
Only the repetitions of the first two colors at those indicated
residues are needed. Period one already gives a four-cycle.

## Sharp small cases

Run the following commands in this directory. The last row of the
C++ enumeration takes longer than the others. Use 8 as its argument
for a shorter replay. Python 3.10 or newer is required for the
independent lower controls.

    build=$(mktemp -d)
    g++ -std=c++17 -O3 -Wall -Wextra check_rails.cpp -o "$build/rails"
    "$build/rails" 9
    python3 -I check_rail_witnesses.py

| m | Maximum n | Surviving prefixes including empty | Longest words under the search test |
|---:|---:|---:|---:|
| 1 | 1 | 2 | 1 |
| 2 | 6 | 7 | 1 |
| 3 | 7 | 24 | 3 |
| 4 | 12 | 95 | 1 |
| 5 | 13 | 562 | 8 |
| 6 | 18 | 3,565 | 2 |
| 7 | 21 | 20,051 | 5 |
| 8 | 24 | 111,987 | 4 |
| 9 | 27 | 803,417 | 60 |

The upper search tests cycles of lengths 4,8,16,32,64 only.
It adds one level at a time. Try all previously used colors and
at most one fresh color up to renaming. Retain the first rail and
each mate site at which a horizontal edge occurs. On each other
rail compress the segments between successive such sites to
edges weighted by their actual lengths. The unused ends of those
rails cannot be in a cycle. Every compressed cycle expands simply,
since segment interiors are disjoint.

A new cycle must use the latest horizontal edge and, if the same
color occurred earlier, the segment back to its most recent occurrence.
This adds the gap plus one to the length of an old simple path between
the previous mate site and the new primary site. Enumerate such paths,
using the change in level as a lower bound on remaining distance.
A detected cycle excludes every further extension. The search stops
with an error at a fixed storage limit rather than accept a partial
bound. The counts use first-appearance names for colors.

For the lower bound the Python test uses the uncompressed graph and
lists simple cycles by their last inserted edge. The word 010101
has exactly 14 cycles, of lengths 6, 10, 12 and 14. The word
010121232343454565050 on seven colors has 8,283 cycles, all
nondyadic. Concatenating blocks with disjoint color sets cannot
create a cycle across the join. No other rail has attachments on
both sides, so the connecting edge of the first rail is a bridge
after dropping pendant parts. The two examples and a single fresh
letter thus give the listed lower bounds, including 27 at m=9
by combining the seven- and two-color examples. In particular
3m levels are possible at every even m and every odd m ≥ 7.

These results concern horizontal repairs between disjoint paths.
They do not cover arbitrary off-level connections or arbitrary
matching between the leaves of two trees. The size bound can be
much larger than J when the number of mates grows with the width.
Neither a full counterexample nor an unrestricted proof follows.
