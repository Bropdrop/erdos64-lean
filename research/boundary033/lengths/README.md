# Arithmetic for circuits with fixed arc choices

Use the [one-arc cost rule](../../boundary029/lifts/README.md#scheduled-contacts)
on $s$ cyclic positions. Each join has width one or three. Exactly
$k$ joins have width one. At a position between widths $a,b$ one
chooses one of two positive arc lengths summing to $10-a-b$.
For $a=b=3$ the lengths are one and three. Each join costs zero
or its width, and changing either incident choice toggles that
cost. The initial orientations can be arbitrary. In particular
one can reverse an incident bit at a prescribed position.

Fix the choices at $f$ positions and add a common integer
$h\ge0$ to all costs. Call these lengths the bases. Assume the
bases are even. This parity need only be checked once, since a
flip changes an even arc difference and toggles two odd widths.

**Length lemma.** Suppose $9\le m\le k\le s$ and one of the
following three sets of conditions holds.

| Fixed choices | Width-one joins | Added cost | Further restriction |
|---|---|---|---|
| $f=2$ | $k\le2m$ | $h=0$ | None |
| $f=2$ | $2k\le3m$ | $0\le h\le8$ | None |
| $f=3$ | $2k\le3m$ | $h=0$ | $s\ge10$ and two of the three fixed positions are adjacent |

Let $G=8(m-2)$. There is a base $B$ such that $B$ or $B+8$
is a power of two, **or** there are bases $B,B+4$ and a power
of two $P$ with
$$
                     4\le P-B\le G+4.
$$
All powers here are at least four. No placement relative to a
width-one join is required. In particular the adjacent prescribed
pair can share a full width-three join. The first two cases need
no adjacency assumption at all.

For the application, suppose every base is realized by a simple
cycle, and every such cycle admits a **common set** of increments
which includes eight and a sequence from zero to at least $G$
in multiples of four with gaps at most eight. Then a simple
dyadic cycle exists. Indeed the first case is immediate. In
the second, either $P-B$ or $P-B-4$ occurs in the sequence.
The two bases may use the same sequence independently. As in
[successive detours](../../boundary030/long/README.md#successive-detours),
a chain of at least $m-2$ increments from $\{8,12,16\}$ with
the option to stop after an eight at any step suffices. The
length lemma concerns the arithmetic only. Existence of that
chain and simplicity of all lifts are separate requirements.

## A long free segment

There are at most two strings of free positions. If
$s\ge20+f$, reserve ten consecutive free positions and both
boundary joins. For any outside choices the
[ten-position calculation](../../boundary030/chains/README.md#the-length-interval)
gives every block cost of the requisite parity from
$\min(40,M+4)$ through 47, where $M$ is the sum of the ten
mean arc lengths. In particular there are four consecutive
values in that parity. The outside positions form a string,
whose cost omits the boundary joins.

For a low assignment, make every outside join between free
positions empty by propagating a choice along each free
substring. Randomize uniformly between its two complementary
possibilities. For a high assignment do the same making all
such joins full. Without fixed positions, the outside means
would be at most $2s+2k-M$ for low, and at least
$5(s-10)-3$ for high. Indeed the full mean arc sum is $2s+2k$,
and adding the internal widths to the outside mean arc sum
gives $5(s-10)$ minus half the two boundary widths.

Each fixed position loses at most four in the desired direction.
With adjacent widths $a,b$, the arc loss is at most
$(10-a-b)/2-1$. A fixed-to-free join costs at most half its
width in expectation relative to the ideal, and a fixed-to-fixed
join is charged half its width at both positions. Thus the loss
per fixed position is at most $(10-a-b)/2-1+(a+b)/2=4$.

Choose assignments attaining the respective expectations or
better. The low assignment gives a base at most
$$
             L=2s+2k+4f+5+h
$$
using parity rounding on the block. The high one gives a base
at least
$$
             U=5s-7-4f+h
$$
since a block cost of at least 46 occurs. Interpolate between
the two assignments by flipping one free outside position at
a time. Each flip changes the outside cost by at most
$(8-a-b)+a+b=8$. Every block supplies the four values of
the required parity in $[40,47]$. Their translates therefore
cover without an even gap. All evens from $L$ rounded down to
even through $U$ occur whenever that interval is nonempty.
The upper endpoint of the actual coverage also has an available
base four below it, by the block calculation.

Thus any power between $L$ rounded down to even and $U+G$
proves the lemma. If above the actual high base, use the
latter as $B+4$. For $s\ge80$ such a power exists, since
$$
        U+G-2L = s+8m-4k-33-12f-h\ge0 .
$$

## Exact finite calculation

Run `python3 -B research/boundary033/lengths/check.py` from
the repository root. The [checker](check.py) uses integer bit
sets with bit $i$ recording cost $i$. Its coverage is as follows.

For $s<80$ try every $9\le k\le s$, starting at $s=10$ in
the third case. Only the smallest permissible $m$ matters since
raising it only increases $G$. Apply the long-segment test when
available for all shifts in the row. All remaining $(s,k)$
receive the exact mask test below. The finite tests use powers
through 512 as sufficient targets.

Cut the circuit into two free segments by removing the fixed
positions. For three prescribed positions remove a neighboring
pair and a singleton. A free segment includes both incident
joins. If empty, it consists of their one common join and counts
its width just once in $k$. Even for adjacent prescribed
positions we thus have two segments. Test all size splits with
the first segment no longer than the second. Reversal and
interchange impose no restrictions since all boundary widths
and orientations are tested.

The function `segments` computes a table for each size. A
key gives the first width, the next width and the number of
unit joins including both. A pair $(X,Y)$ of masks records the
costs after the latest arc, indexed by its end bit. Initially
take $(\{0\},\varnothing)$ at the first width. Given next width
$b$ and following width $c$, extend by any allowed ordered
arc lengths $d,e$ to
$$
 \left((X\cup(Y+b))+d,\ (Y\cup(X+b))+e\right)
$$
where addition translates sets. Interchanging $X,Y$ merely
interchanges the outputs and the roles of $d,e$, so the arc
orders cover either relative orientation up to a swap. End
the segment with either $X\cup(Y+b)$ or $Y\cup(X+b)$.
After each step discard componentwise supersets under a common
key, also allowing a swap of components. At closure discard
supersets under the same key. All operations are monotone
and the closed sets are nonempty of constant parity. Thus
replacing a set by a retained subset preserves its parity.

Pair any two closed masks with boundary widths $a,b$ and $c,d$.
Add all their costs by convolution of length sets. For three
fixed positions include the internal width $w=1,3$ of the
adjacent pair in the count of unit joins when applicable.
For two fixed positions put $w=0$. Keep only the required
total of $k$ unit joins. The cost of the fixed arcs together
with that internal join is between $f$ and
$$
                       9f-a-b-c-d-w .
$$
Indeed the arc opposite each chosen one costs at least one.
The internal width is subtracted at both positions and paid
at most once. All other joins are included in the two segments.
This also explains why the single join of an empty segment
appears twice in the subtracted widths.

For each sum mask try every translation from $f$ through this
upper bound plus the maximal allowed $h$, restricted only to
even translated lengths. For identical masks keep the largest
upper bound. The test therefore allows all placements of the
fixed positions, arc choices and twists, possibly more. For
each translated mask $V$ the first alternative tests $V$ against
powers and powers minus eight. The second tests
$V\cap(V-4)$ against powers minus $t$ for every positive
multiple $t$ of four at most $G+4$. At least one test succeeds
for every translation.

The largest required free segment has length 40. Across all
sizes the calculation retains 10,248 closed masks.

| Row of the lemma | Pairs needing the finite test | Translations checked |
|---|---:|---:|
| Two fixed, $k\le2m$ | 134 | 303,162 |
| Two fixed, $2k\le3m$, shift up to eight | 91 | 423,074 |
| Three fixed, $2k\le3m$ | 105 | 577,590 |

These are external arithmetic checks. They do not enumerate
graphs or certify the geometric hypotheses.
