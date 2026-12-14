# A second pivot excludes the remaining matching configuration

Use the [longest path and first-pivot analysis](README.md).
Here the selected links form a matching and any two links
between the same two ten-cycles have contact distances
in $\{3,5\}$ on both blocks. We use **no exclusion of square
profiles**. A positive turn $d$ contributes $1+d$ or $11-d$
with one link. All turns considered here are positive by
the matching, and all rings use distinct blocks. Their lifts
are simple cycles as in [the turn argument](../factor/README.md#arithmetic-and-parity).

## Input from the first pivot

Number the blocks of a longest scheduled path backwards from
its last pivot at index zero. Use $T=\{2,4\}$. The first
analysis gives the following information for **every**
longest path in a failure.

* The last pivot is the endpoint. At index two the turn
  is two. Other positive interior indices have turn one
  at odd indices and a turn in $T$ at even indices.
* All four departures at the last pivot give direct returns.
  An even return reaches index 3 at distance five from
  its contact towards the pivot, with pivot turn two.
* Three odd returns reach consecutive indices $r,r+1,r+2$
  with $r\ge7$. The middle one has pivot turn four.

Only these parts of the first analysis will be needed.

## Opening the penultimate pivot

At block 2 number the corner towards block 1 by zero
and the corner towards block 3 by two. Consider the links
at corners 6 and 8. Both make turn four from corner two.
The links lead to different blocks and neither leads to
1 or 3, since each pair among $0,2,6,8$ has distance two or
four and parallel links cannot have these contacts. At least one
avoids block 0 as well. Fix such a departure. Its turn
against corner zero is some $d\in T$.

Keep the path from its original start through block 2
and take this new departure. Either it reaches a block
of the kept prefix at index $y\ge4$ directly, or it
visits a new child outside the entire original path.
At that child use either exit at distance one. The
exit cannot lead to block 2 by the parallel-link condition. If it led
to any block outside the kept prefix, we would have
another scheduled path as long as the original, even
if this step reached block 0 or 1. Its penultimate
pivot would have turn four, contrary to the first
analysis for every longest path. Hence in this case
there is a return via the child to index $y\ge3$.

Write $h=0$ for direct and $h=1$ for via a child.
The ring closed by this new return consists of $n=y-2+h$
scheduled turns and one arbitrary turn. The scheduled
turns alternate between $T$ and one. They end in $T$
when direct, and one when via a child. At least one of
their $T$ turns is four, at block 2.

## Comparing with an old return

Let the old return reach index $x$ with pivot turn $e\in T$.
Between the two targets there are $g-1$ scheduled turns
and two uncontrolled endpoint turns for $g=|x-y|>0$.
If $g=0$ use just the turn between their two contacts
in the common target. The connecting part through blocks
2, 1, 0 and the possible child adds the turns
$$
                        d,\ 1,\ e,\quad
                \text{and }h\text{ further ones}.
$$
Indeed the two returns use the common prefix from block 2
up to the nearer target. This part cancels. The displayed
connection, the two return links and the interval of targets
form a single simple ring, since $x,y\ge3$ and the possible
child is entirely new. Its parity is the sum modulo two
of those of the two returns by the link labeling argument.
In particular equal parity requires an even comparison.

The [arithmetic check](finish.py) gives the following
necessary restrictions under dyadic exclusion.

1. If the new return is even, then $y=5$ for a direct
   return and $y=4$ or $6$ for a child return.
2. In an even comparison with $h=1$ the gap is one or two.
   With $h=0$ the gap is zero, two or four, with the sole
   additional possibility of three when $d=e=2$.

## Contradiction

An odd new return must compare evenly with the old odd
targets $r,r+1,r+2$. For $h=1$ no index is at distance
one or two from all three. For $h=0$, if $y$ lies among
the three targets one of the gaps is one. Otherwise
the gaps are three consecutive positive integers and
must be $2,3,4$ in some order. The middle target would
give gap three with $e=4$, impossible.

An even new return compares evenly with the old return
at 3. A child return at 6 has gap three and is already
excluded. For $y=4,5$, the uncontrolled turn at block 3
in the comparison is four, since the old target contact
is opposite the contact towards block 2 and the contact
towards block 4 has distance one from the latter. Let $c$
be the turn at the new target against its link towards
block 2. It is the same in the comparison and the single
return. For a direct return at 5 write $p\in T$ for the
turn at 4. The two rings would both have to survive with
the following multisets of turns.

| New return | Single | Comparison |
| --- | --- | --- |
| Direct at 5 | $4,1,p,c$ | $d,1,2,4,p,c$ |
| Child at 4 | $4,1,1,c$ | $d,1,2,4,1,c$ |

None of the 30 choices survives, completing the contradiction.

## Coverage of the arithmetic checks

Run from the repository root

```sh
python3 research/boundary042/pivot/finish.py
```

For a single return with $n$ scheduled turns, the number
of ones is $\lfloor(n+h)/2\rfloor$. The code tries every
split of the remaining turns between two and four with
at least one four. It checks every positive closing turn.
For a comparison at positive gap let $n=g-1$. The number
of ones in this interval is either $\lfloor n/2\rfloor$
or $\lceil n/2\rceil$. Try all splits between two and four,
both $d,e$ independently, both values of $h$ and every
unordered pair of positive endpoint turns. Order does
not affect a sum. The zero gap receives its own test with
a single positive endpoint turn.

The code checks $2\le n\le54$ for singles and $0\le n\le54$
for positive-gap comparisons. For $n\ge55$ the
[interval argument](../factor/README.md#uniform-bounds-on-even-rings)
applies with at most **six** additional turns.
Specifically $U-2L\ge 6a-3(n-a)-36\ge 36$ for the
number $a$ of ones satisfying $|2a-n|\le1$.
The same subset sums in half-units then fill every even
length from $L+12$ to $U-12$ on an even ring. This
interval contains a power.

For the finite range the sum mask starts with bit zero,
then takes the union of the two shifts per turn.
A surviving test requires even parity and no power in
the mask. No total exceeds $60\cdot10=600$, so the powers
through 512 suffice. The checker reports 7,420 single
tests, 142,720 comparisons and 30 final near checks. It
raises an exception if a stated necessary bound fails
or any final choice survives.
