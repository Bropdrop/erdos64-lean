# Keeping prescribed segments while shortening

The [small even changes](SHORTEN.md) can preserve several
specified parts of the route at once. This allows separated
length choices and, for a path, an actual exterior return of
any cost.

Use the same graph and order hypothesis, with $n$ sufficiently
large. Take a simple path or cycle $P$ on at least $999n/1000$
vertices. Specify $p$ disjoint nonempty segments of it, with
union of vertex sets $F$. For a cycle suppose an opening edge
lies outside the segments. Use these assumptions, with $c,T$
from the small-change theorem.

* $p\le\exp(c\sqrt{\log n})$ and $|F|\le n/1000$.
* A set $Z$ outside $P$ may be set aside, with $|Z|\le n/1000$.
  In the induced graph $G-(F\cup Z)$ at most $n/1000$ vertices
  have degree below three.

There is a descending sequence starting at $P$ and shortening
by at least $n/400$ in total in even steps of size at most
$T(n)$. Each member of the sequence avoids $Z$ and contains
**every prescribed segment** intact, possibly reversed.
The segments may change order. The terminals of a path stay
fixed.

To prove this, work with a current member $P'$ preserving the
segments, with total decrease so far less than $n/400$. Thus
$h=n-|V(P')|\le n/1000+n/400<n/200$. The following are the
changes needed in the small-change proof.

1. Make each prescribed segment a separate part and use
   the initial cell division only on the remaining runs.
   This makes $O(n/T(n)+p)=O(n/T(n))$ free cells. If there
   is no allowed even shortening, the entire refinement by
   piercing applies among these cells. Every deleted interval
   is in a free cell. Reversal of an intervening portion
   preserves every prescribed segment meeting it in full.
   The same is true for the two-switch case.
2. In the refined free parts consider only chords avoiding
   $F$. At a free position without such a chord, unless its
   degree in $G-(F\cup Z)$ is below three there is a neighbor
   outside $P'$ and outside $Z$. Assign one as before.
   All one- and two-route exchanges used to order the
   projections still have their deleted intervals inside free
   parts and their interior route vertices outside $P'\cup Z$.
   The count of parts remains $O((n/T(n))^2)$.
3. Include $F$ in the final covering set. Apply the same
   ordered-triple count only in free parts. With $e\le n/1000$
   free positions of insufficient degree, the resulting bound
   is
   $$
            n-h\le81h+27e+9|F|+o(n).
   $$
   This contradicts the hypotheses. Thus an allowed shortening
   exists at every step until the required total decrease.

In particular allow simple replacements of the prescribed
segments with the same ends, supported on the segment itself
and vertices of $Z$. The replacement choices for distinct
segments must have disjoint vertex sets when used together.
Write $d$ for the original cycle length or the original path
length plus a fixed exterior return. Such a return must meet
the entire graph used here only at the terminals and use no
edge of it. If the total replacement savings include
$$
                      B,\ B+2,\ldots,B+2\lceil T(n)\rceil,
$$
then every length
$$
                       d-B-2j,\qquad
                  j\in\mathbb Z,\quad 0\le2j\le n/400
$$
is realized by a simple cycle in the graph with the return
when needed. For each $j$ use the last cumulative decrease
at most $2j$ and fill the remainder by replacements, as in
the [single-arc test](PLACEMENT.md). Reversals cause no issue
because each replacement is traversable in either direction.
If the return is external, dyadic exclusion for this last
conclusion requires it also for the enlarged graph.
