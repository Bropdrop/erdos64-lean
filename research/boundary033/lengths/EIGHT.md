# Order eight with four detour steps

Use the cost rule and notation of the [length lemma](README.md).
Here $m=8$, $8\le k\le12$ and $s\ge k$. We distinguish two
families of even lengths on the same sequence of join widths.

* **Ordinary.** Fix just one arc, at $p$, without a shift.
  If the widths on either side are $a,c$, require its length
  $d_p\le7-a-c$. This holds when the opposite arc contains an
  unscheduled edge strictly inside it. It also holds if $p$
  needs no protection and one chooses a shorter arc. For
  $a=c=3$ the split is one and three. If $k=12$ require that
  $a,c$ are not both three.
* **With a detour start.** Keep $p$ and its prescribed length.
  In the first option fix a second arc at $u$, adding a
  constant $0\le h\le8$ and requiring $d_u+h\ge3$. In the
  second option take $k<12$ and fix two further arcs at
  consecutive positions $u,v$. Require width one at either
  outer join and width three at their common join, with
  that join paid. Here $h=0$. In either option the necessary
  even parity concerns the lengths after adding $h$.
  The orientations may change from the ordinary family.
  When exactly six free positions remain, require that both
  strings of free positions have even size, allowing zero.
  Thus at $s=8$ in the first option or $s=9$ in the second,
  the prescribed positions have odd cyclic separation after
  treating the pair $u,v$ as one position if present.

**Conclusion.** Either an ordinary length is a power of two
or the alternatives of the [length lemma](README.md) hold
for the bases with a detour start and $G=32$. Hence a common
sequence of increments from zero to at least 32 in multiples
of four with gaps at most eight, also allowing an increment
of eight, suffices to force a dyadic length. In particular
four successive detours as in the length lemma suffice.
As there, the geometric applicability and simplicity of the
corresponding cycles must be established separately.

## Long circuits

For $28\le s\le48$ use the ten-position argument with one
fixed position. Ordinary lengths include all even integers
between $2s+2k+8$ and $5s-11$. This covers 128.

For $s\ge49$ use the same argument with a detour start. In
either option the low bound, rounded down to even, is at most
$2s+44$, while the high bound plus 32 is at least $5s+13$.
This interval contains 256 for $49\le s\le75$ and reaches
twice its lower endpoint for $s\ge75$.

## The remaining orders

Run `python3 -B research/boundary033/lengths/eight.py` at
the repository root. The [checker](eight.py) imports the
[free-segment calculation](check.py). For $k\le s\le27$
cut at $p$ and use the free segment on $s-1$ positions. For
each choice of $a,c,d_p$, test all its closed masks translated
by $d_p$ giving even lengths. Discard that choice of $a,c,d_p$
only when all these masks hit powers of two. The following
orders remain for at least one choice.

| $k$ | Remaining $s$ |
|---|---|
| 8 | 8–13, 24–26 |
| 9 | 9–13, 23–26 |
| 10 | 10–13, 22–26 |
| 11 | 11–13, 21–26 |
| 12 | 12–13, 20–26 |

For each remaining case apply the two-segment calculation of
the length lemma. Orient both free segments away from $p$,
with widths $a,b$ on one and $c,d$ on the other. Take the
first no longer than the second. At six free positions try the
splits $0+6$ and $2+4$, otherwise every split. If one segment
is empty its one boundary join is counted once. The number of
unit joins in the two segments must sum to $k$, since the only
possible omitted join has width three.

Let $\ell,r$ be the smallest and largest retained values of
$d_p$ for these $a,c$. In the first option allow every additive
translation from $\ell+3$ through $r+9-b-d+8$, since the
opposite arc at $u$ has length at least one. In the second
require $b=d=1$ and allow translations from $\ell+5$ through
$r+13$. Indeed both additional arcs cost between one and
five, and the join adds three. For identical masks it suffices
to use the least lower bound and greatest upper bound among
these ranges. This enlarges the test and requires no compatibility
assumption about the original and forced segment masks.

As in the main calculation test each even translation against
powers and powers minus eight, or against the paired-length
criterion with $P-B=4,8,\ldots,36$. All 212,349 translations
in the first option and all 109,475 in the second pass.
