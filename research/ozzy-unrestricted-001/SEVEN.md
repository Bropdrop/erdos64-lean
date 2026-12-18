# Seven steps from both terminals, allowing arbitrary odd cycles

This is the finite part of [checkpoint 010](CLOSE.md). Use the
hypothetical minimum of [SPOKES.md](SPOKES.md). The two degree-two
terminals x,y have disjoint neighborhoods. U denotes the edge union
of **all** power-length paths between them. H can have other edges on
these same vertices. There is no upper bound on its degrees.

**Theorem.** For each of the three exceptional shapes of U there is
a nonterminal noncontact v within distance at most seven in H of **both**
terminals, and a choice of terminal t, with a simple t,v path of length
2^k−1, k ≥ 4, avoiding the other terminal. No exclusion of an odd
cycle pair in H is needed. Shorter paths of the same form may coexist.

This changes two features of [checkpoint 009](SPOKES.md). The radius
has increased from six to seven. We force existence of a long path,
without claiming all the paths of this form to v are long. The result
covers the three specified U. They are bipartite, so this does not
settle a different case where U itself contains odd cycles.

## The first two shapes

    1    x a m b y d 5 4 3 2 1 c x
    2    c x a m b y d      c 1 2 3 4 5 d      c 6 7 8 9 0 d

Write K for H minus x,y. The four contacts are a,c at x and b,d at y.
A link in K has length 2^k−2 with k ≥ 2. Call a vertex eligible if
it is neither a terminal nor a contact and lies within both distances
of seven. Assume the theorem fails.

1. **No fourteen-edge link.** No contact has a path of length fourteen
   in K to any eligible v. Prepending the terminal gives length fifteen.
   The same applies to every longer link, but only fourteen is tested.
2. **Matching pairs of short links.** Each eligible v has links of
   length two or six to both a,b or to both c,d. Indeed ac and bd
   cannot be linked since the corresponding terminal would close a
   dyadic cycle. Neither ad nor bc can be linked, since the resulting
   power path between terminals would not lie in U. For each of these
   four absent pairs apply the three-spoke lemma in K, which has
   deficit four. At least one member of each pair links to v. The
   resulting four disjunctions force one of the two stated pairs.
   This is the application of `OzzySpokes.matching`. Every such link
   must be short by the assumption that the theorem fails.
3. **All six contact pairs.** For any distinct contacts i,j, there
   must be a simple path in K between them of length **1, 3 or 7**.
   For an edge this is immediate. Otherwise insert ij. It repairs
   two deficits in K. Order minimality forces a dyadic cycle, which
   must use ij. Opening gives length P−1, with P a power at least
   four. This is the [one-edge repair](../boundary007/rooted/ROUTES.md)
   applied to all six pairs.

   The important additional step in 3 is to rule out P ≥ 16. In
   that case prepend the terminal at i and omit the last edge into
   j. This gives length P−1 to the predecessor w of j, avoiding the
   other terminal. If w is a contact of the starting terminal, its
   incident edge closes a dyadic cycle. If w is a contact of the
   opposite terminal, we obtain a power path between terminals longer
   than eight. Otherwise w is eligible, since it is two steps from
   the terminal at j and the terminal distance is at most four.
   This contradiction forces the three short possibilities.

No argument here asserts a general degree-three component exists.
The shorter-order comparisons apply among all simple graphs with
the specified deficit.

## Search and proof of completeness

[check_seven.cpp](check_seven.cpp) starts with just the displayed
edges. The numeric labels are the positions in `xyabcdm12345` or
`xyabcdm1234567890`, starting at zero. In shape 1 the nonterminals
of the diagram are cubic. In shape 2 use cubicity of a,b,c,d,m
and the [pole condition](THETA6.md) that neither 1,6 nor 5,0 are
both high. We also use that high vertices are independent by minimal
edge count. Here high means degree at least four.

At each node recompute the intersection of the two seven-step balls
in the exposed graph. Each eligible site found this way stays eligible
in any completion. Apply tests 1–3 in order. Test 1 simply rejects.
If test 2 has an unmet site, choose the first and branch over both
possible pairs, exposing each required link if still absent. Test 3
likewise branches over 1,3,7 at the first unmet contact pair. Finally
require each nonterminal within **six** steps of both terminals to
have degree at least three. At the first deficient vertex expose an
extra neighbor. If all requirements hold the program raises an error.
It may only succeed by exhausting all branches.

Each unknown neighbor is either an allowed present nonneighbor or a
fresh vertex. One fresh label suffices up to relabeling because no
incidences to undiscovered vertices have yet been recorded. When
exposing a path also try every already recorded edge. Never use a
terminal in K or repeat a path vertex. Short paths can overlap in
any order. If a required path already exists, no further edges are
needed for that requirement. Unexposed edges remain available.

Test each inserted edge between present vertices by closing every old
simple path between its ends, both in the actual graph and after
merging x,y. A new dyadic cycle in the quotient either lifts to a cycle
in H or opens to a power terminal path using the new edge. The latter
would contradict U. Conversely a new power terminal path gives such
a cycle in the quotient. The original graph test is also needed since
a cycle through both terminals need not survive merging. With
`--direct` replace just the quotient test by enumerating simple x,y
paths using the candidate edge in either direction.

A fresh leaf creates neither forbidden object. Every rejection applies
to **all** completions of the current choices. For any hypothetical
completion each demanded neighbor and each demanded path have a
branch realizing them. There is no bound on its order. Running out
of labels or recursion depth is a fatal error. Before 62 exposed
vertices all possible dyadic lengths fit in 4,8,16,32. The 14-link
test needs at least 17 exposed vertices counting the two terminals.

| Shape | Search nodes | Nodes rejected by a 14-link | Largest order at a node | Maximum depth |
|---|---:|---:|---:|---:|
| Twelve-cycle | 38,238 | 15,255 | 37 | 23 |
| Three arms of six | 5,548 | 3,443 | 38 | 8 |
| Double theta | 158 | 54 | separate Python search | 15 |

These are recursion nodes including the initial diagram, not counts
of distinct graphs. Other branches fail because no allowed extension
exists. Both versions agree at every depth. The [double theta
argument](TEN.md) uses just the two short links, one on either side,
without test 3. An independent [radius-six construction](LOCAL.md)
illustrates why the distinction between the two radii matters.

## Replay

    g++ -O3 -std=c++17 -Wall -Wextra check_seven.cpp -o "$build/seven"
    "$build/seven" > "$build/merged"
    "$build/seven" --direct > "$build/direct"
    cmp "$build/merged" "$build/direct"
    python3 -I check_ten.py
    python3 -I check_ten.py --quotient
    python3 -I check_local.py
    python3 -I check_frontier.py

The three-spoke lemma is in Lean. The structural application and
these finite exhaustions have not been formalized.
